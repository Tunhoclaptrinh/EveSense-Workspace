/* eslint-env node */
const { createHash, timingSafeEqual } = require('node:crypto');
const { readFileSync, writeFileSync, renameSync } = require('node:fs');
const QRCode = require('qrcode');
const { membership } = require('./membership.cjs');
const { serveDashboard } = require('./dashboard.cjs');
const { createGoogleAuth } = require('./google-auth.cjs');
const { firebaseEmailAuth } = require('./firebase-email.cjs');
const { createWorkflowCatalog } = require('./workflows.cjs');
const { sendWorkflowWebhook } = require('./workflow-webhook.cjs');
const { createAccountDirectory } = require('./account-directory.cjs');
const { createAccountConnections } = require('./account-connections.cjs');

const digest = value => createHash('sha256').update(value).digest('hex');
const MAX_BYTES = 16 * 1024 * 1024;

class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

function send(res, status, value) {
  res.writeHead(status, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' });
  res.end(JSON.stringify(value));
}

async function readJson(req, maxBytes = MAX_BYTES) {
  if (!/^application\/json(?:\s*;|$)/i.test(req.headers['content-type'] ?? '')) {
    throw new HttpError(415, 'Expected JSON');
  }
  const chunks = [];
  let bytes = 0;
  for await (const chunk of req.iterator({ destroyOnReturn: false })) {
    bytes += chunk.length;
    if (bytes > maxBytes) {
      req.resume();
      throw new HttpError(413, 'Request too large');
    }
    chunks.push(chunk);
  }
  try {
    const value = JSON.parse(Buffer.concat(chunks).toString('utf8'));
    if (value === null || typeof value !== 'object' || Array.isArray(value)) throw new Error();
    return value;
  } catch {
    throw new HttpError(400, 'Invalid JSON object');
  }
}

function createGateway({ publicUrl, webhookUrl, webhookKey, label, statePath, google,
  firebase, dashboardAdminKey, workflowsEnabled = false, sharedAuth, workflowConfig, dashboardPath,
  accountPeers, accountIssuer, workflowForward = sendWorkflowWebhook }) {
  const origin = new URL(publicUrl);
  const upstream = new URL(webhookUrl);
  if (origin.protocol !== 'https:' || origin.username || origin.password || origin.search || origin.hash ||
      !/^(?:\/[\w-]+)*\/?$/.test(origin.pathname) ||
      upstream.protocol !== 'https:' || upstream.username || upstream.password || upstream.hash) {
    throw new Error('Configure valid HTTPS URLs for the Gateway and webhook');
  }
  const prefix = origin.pathname.replace(/\/$/, '');
  const base = origin.origin + prefix;
  const googleAuth = sharedAuth ?? createGoogleAuth({ ...google, dashboardAdminKey, redirectUri: base + '/v1/auth/google/callback' });
  const emailAuth = firebaseEmailAuth(firebase);
  const accountDirectory = !workflowConfig && createAccountDirectory({ base, peers: accountPeers, issuer: accountIssuer, auth: googleAuth });
  const accountConnections = !workflowConfig && createAccountConnections(statePath);
  let state;
  try {
    state = JSON.parse(readFileSync(statePath, 'utf8'));
    if (!Array.isArray(state.devices) || !Array.isArray(state.invites)) throw new Error('Invalid device registry');
  } catch (error) {
    if (error.code !== 'ENOENT') throw error;
    state = { devices: [], invites: [] };
  }

  function save(next) {
    const temporary = statePath + '.tmp';
    writeFileSync(temporary, JSON.stringify(next), { mode: 0o600, flush: true });
    renameSync(temporary, statePath);
    state = next;
  }

  // Discard legacy deny entries after clearing any credentials they invalidated.
  if ('blocked' in state) {
    const { blocked: legacyBlocked, ...registry } = state;
    const removedEmails = new Set(legacyBlocked);
    save({
      ...registry,
      devices: registry.devices.filter(row => !removedEmails.has(row.email)),
      invites: registry.invites.filter(row => !removedEmails.has(row.email)),
    });
  }

  const members = membership({ getState: () => state, save,
    fail: (status, message) => { throw new HttpError(status, message); } });

  const bearer = req => /^Bearer (.+)$/i.exec(req.headers.authorization ?? '')?.[1];
  const session = req => googleAuth.session(bearer(req));
  const account = req => {
    const user = session(req);
    return user?.dashboardOnly ? undefined : user;
  };

  function isOwner(req) {
    return session(req)?.owner === true;
  }

  function owner(req) {
    if (!isOwner(req)) throw new HttpError(403, 'Owner access required');
  }

  function device(req) {
    const id = req.headers['x-evesense-device-id'];
    const token = req.headers['x-evesense-token'];
    const record = state.devices.find(row => row.deviceId === id);
    if (!record || record.status !== 'approved' || !record.email ||
        record.revokedAt || !record.tokenHash || typeof token !== 'string' ||
        !timingSafeEqual(Buffer.from(digest(token), 'hex'), Buffer.from(record.tokenHash, 'hex'))) {
      throw new HttpError(401, 'Device authorization refused');
    }
    return record.deviceId;
  }

  const catalog = workflowsEnabled && createWorkflowCatalog({ base, prefix, statePath,
    createScoped: options => createGateway({ ...options, sharedAuth: googleAuth,
      dashboardPath: prefix + '/dashboard?workflow=' + options.workflowConfig.id, workflowForward }) });

  const handler = async (req, res) => {
    try {
      const pathname = req.url.split('?')[0].replace(/\/$/, '');
      const scoped = catalog && catalog.route(pathname);
      if (scoped) return scoped(req, res);
      if (dashboardPath && req.method === 'GET' && pathname === prefix + '/dashboard') {
        res.writeHead(303, { Location: dashboardPath, 'Cache-Control': 'no-store' });
        return res.end();
      }
      if (serveDashboard(req, res, prefix)) return;
      const route = req.method + ' ' + pathname;
      if (route === 'GET ' + prefix + '/health') return send(res, 200, { ok: true });
      if (accountConnections && route === 'POST ' + prefix + '/v1/auth/account/connections') {
        const user = account(req);
        if (!user || user.delegated) throw new HttpError(403, 'Account access required');
        const { changes } = await readJson(req, 144 * 1024);
        const connections = accountConnections(user.email, changes);
        if (!connections) throw new HttpError(400, 'Invalid account connections');
        return send(res, 200, { connections });
      }
      if (accountDirectory && route === 'POST ' + prefix + '/v1/auth/account/gateways') {
        await readJson(req, 1024);
        const result = await accountDirectory.sessions(bearer(req));
        return send(res, result ? 200 : 403, result ?? { status: 'denied' });
      }
      if (accountDirectory && route === 'POST ' + prefix + '/v1/auth/account/redeem') {
        const result = accountDirectory.redeem(await readJson(req, 1024));
        return send(res, result ? 200 : 403, result ?? { status: 'denied' });
      }
      if (accountDirectory && route === 'POST ' + prefix + '/v1/auth/account/exchange') {
        const result = await accountDirectory.exchange(await readJson(req, 1024));
        return send(res, result ? 200 : 403, result ?? { status: 'denied' });
      }
      if (!workflowConfig && route === 'POST ' + prefix + '/v1/auth/dashboard/start') {
        const result = googleAuth.startDashboardHandoff(bearer(req));
        return send(res, result.status === 'ready' ? 201 : result.status === 'busy' ? 429 : 403, result);
      }
      if (!workflowConfig && route === 'POST ' + prefix + '/v1/auth/dashboard/finish') {
        const { code } = await readJson(req, 1024);
        return send(res, 200, googleAuth.finishDashboardHandoff(code));
      }
      if (!workflowConfig && route === 'POST ' + prefix + '/v1/auth/dashboard/key') {
        if (req.headers.origin !== origin.origin) throw new HttpError(403, 'Invalid dashboard origin');
        const { key } = await readJson(req, 1024);
        return send(res, 200, googleAuth.dashboardKeyLogin(key));
      }
      if (route === 'GET ' + prefix + '/v1/auth/email/config') {
        return send(res, 200, emailAuth?.config ?? { available: false });
      }
      if (route === 'POST ' + prefix + '/v1/auth/email/finish') {
        if (!emailAuth) throw new HttpError(503, 'Email authentication unavailable');
        const { idToken } = await readJson(req, 10 * 1024);
        const user = await emailAuth.identify(idToken);
        if (!user) return send(res, 200, { status: 'failed' });
        if (user === 'verifyEmail') return send(res, 200, { status: user });
        return send(res, 200, googleAuth.issueAccount(user));
      }
      if (catalog && route === 'GET ' + prefix + '/v1/workflows') {
        const user = account(req);
        const administrator = isOwner(req);
        if (!user && !administrator) throw new HttpError(401, 'googleLoginRequired');
        const access = administrator ? 'owner' : members.access(user);
        const workflows = catalog.list(user, administrator);
        if (access) workflows.unshift({ id: 'default', name: label, access, dispatchUrl: base + '/v1/tasks/dispatch' });
        return send(res, 200, { workflows });
      }
      if (catalog && route === 'POST ' + prefix + '/v1/admin/workflows') {
        owner(req);
        const body = await readJson(req);
        if (body.id !== undefined && typeof body.id !== 'string') throw new HttpError(400, 'invalidWorkflow');
        const result = catalog.save(body.id, body);
        if (result.error) throw new HttpError(result.status, result.error);
        return send(res, body.id ? 200 : 201, result);
      }
      if (route === 'POST ' + prefix + '/v1/auth/google/start') {
        const dashboard = new URL(req.url, origin.origin).searchParams.get('return') === 'dashboard';
        const attempt = googleAuth.start(dashboard ? dashboardPath ?? prefix + '/dashboard' : false);
        return attempt ? send(res, 201, attempt) : send(res, 429, { message: 'googleBusy' });
      }
      if (route === 'GET ' + prefix + '/v1/auth/google/callback') {
        const query = new URL(req.url, origin.origin).searchParams;
        const { success, dashboard } = await googleAuth.complete(query.get('state'), query.get('code'));
        if (dashboard) {
          res.writeHead(303, { Location: dashboard + (dashboard.includes('?') ? '&' : '?') + 'google=' + (success ? 'complete' : 'failed'),
            'Cache-Control': 'no-store', 'Referrer-Policy': 'no-referrer' });
          return res.end();
        }
        res.writeHead(success ? 200 : 400, { 'Content-Type': 'text/html; charset=utf-8',
          'Cache-Control': 'no-store', 'Referrer-Policy': 'no-referrer',
          'Content-Security-Policy': "default-src 'none'; frame-ancestors 'none'; base-uri 'none'" });
        return res.end(success
          ? '<!doctype html><meta charset="utf-8"><title>EveSense</title><p>Đã xác thực / Verified.</p><a href="evesense://auth">Quay lại EveSense / Return to EveSense</a>'
          : '<!doctype html><meta charset="utf-8"><title>EveSense</title><p>Không thể xác thực / Could not verify. Quay lại EveSense để thử lại / Return to EveSense to retry.</p>');
      }
      if (route === 'POST ' + prefix + '/v1/auth/google/finish') {
        const { handle } = await readJson(req);
        return send(res, 200, googleAuth.finish(handle));
      }
      if (route === 'POST ' + prefix + '/v1/auth/logout') {
        googleAuth.logout(bearer(req));
        return send(res, 200, { ok: true });
      }
      if (route === 'GET ' + prefix + '/v1/auth/devices') {
        const user = account(req);
        if (!user) throw new HttpError(401, 'googleLoginRequired');
        return send(res, 200, { devices: [
          ...members.deviceIds(user).map(deviceId => ({ deviceId, dispatchUrl: base + '/v1/tasks/dispatch' })),
          ...(catalog ? catalog.devicesFor(user) : []),
        ] });
      }
      if (route === 'GET ' + prefix + '/v1/admin/devices') {
        owner(req);
        const devices = state.devices
          .map(({ tokenHash: _tokenHash, proofHash: _proofHash, claimSessionHash: _claimSessionHash, accountId, ...row }) => ({
            ...row, status: !accountId && row.status === 'pending' ? 'legacy' : row.status ?? 'legacy',
          }));
        return send(res, 200, { devices, accounts: members.listAccounts() });
      }
      if (route === 'POST ' + prefix + '/v1/pair/invite') {
        owner(req);
        const { ttlSeconds = 900, email, preapproved = false } = await readJson(req);
        if (!Number.isInteger(ttlSeconds) || ttlSeconds < 60 || ttlSeconds > 3600) {
          throw new HttpError(400, 'Invite expiry must be between 60 and 3600 seconds');
        }
        if (typeof preapproved !== 'boolean') throw new HttpError(400, 'invalidInvitation');
        const { inviteCode, exp } = members.mint(email, ttlSeconds, preapproved);
        const payload = {
          v: 1, provider: 'gateway', name: workflowConfig?.name ?? label, exp,
          invite_code: inviteCode, claim_url: base + '/v1/pair/claim', approval: 'google',
          webhook_url: base + '/v1/tasks/dispatch',
        };
        const pairingUrl = 'evesense://pair?d=' + Buffer.from(JSON.stringify(payload)).toString('base64url');
        const qrDataUrl = await QRCode.toDataURL(pairingUrl, {
          errorCorrectionLevel: 'M', margin: 4, scale: 6,
        }).catch(() => undefined);
        return send(res, 201, { inviteCode, pairingUrl, qrDataUrl, expiresAt: new Date(exp * 1000).toISOString() });
      }
      if (route === 'POST ' + prefix + '/v1/pair/claim') {
        const body = await readJson(req);
        if (['google', 'googleJoin', 'status'].includes(body.action)) {
          const user = account(req);
          if (!user) throw new HttpError(401, 'googleLoginRequired');
          const result = body.action === 'status' ? members.status(body, user)
            : body.action === 'googleJoin' ? members.join(body, user, bearer(req)) : members.verifyGoogle(body, user, bearer(req));
          return send(res, 200, result);
        }
        throw new HttpError(400, 'approvalRequired');
      }
      if (route === 'POST ' + prefix + '/v1/admin/devices/decision') {
        owner(req);
        return send(res, 200, members.decide(await readJson(req)));
      }
      if (route === 'POST ' + prefix + '/v1/admin/members/remove-devices') {
        owner(req);
        return send(res, 200, members.removeDevices(await readJson(req)));
      }
      if (route === 'POST ' + prefix + '/v1/admin/members/block') {
        owner(req);
        const body = await readJson(req);
        if (typeof body.block !== 'boolean') throw new HttpError(400, 'invalidMember');
        // Older builds use this endpoint for expulsion and re-invitation.
        if (body.block) members.removeDevices(body);
        return send(res, 200, { blocked: false });
      }
      if (route === 'POST ' + prefix + '/v1/admin/devices/revoke') {
        owner(req);
        const { deviceId } = await readJson(req);
        const record = state.devices.find(row => row.deviceId === deviceId);
        if (!record) throw new HttpError(404, 'Device not found');
        if (!record.revokedAt) {
          const revokedAt = new Date().toISOString();
          save({ ...state, devices: state.devices.map(row => row === record ? { ...row, revokedAt } : row) });
        }
        return send(res, 200, { deviceId, revoked: true });
      }
      if (route === 'POST ' + prefix + '/v1/tasks/dispatch') {
        device(req);
        const payload = await readJson(req);
        // Authorization may have changed while a request body was being uploaded.
        const id = device(req);
        if (payload.event === 'evesense.ping' && payload.event_type === 'ping') return send(res, 200, { ok: true });
        if (payload.protocol === 'evesense-aead-v1' || req.headers['x-evesense-encrypted']) {
          throw new HttpError(400, 'This Gateway uses HTTPS JSON pairing');
        }
        const destination = workflowConfig ? new URL(workflowConfig.webhookUrl) : upstream;
        const key = workflowConfig ? workflowConfig.webhookKey : webhookKey;
        const headers = { 'Content-Type': 'application/json', 'x-evesense-device-id': id };
        if (key) headers['x-make-apikey'] = key;
        const eventId = req.headers['x-evesense-event-id'];
        if (typeof eventId === 'string') headers['x-evesense-event-id'] = eventId;
        try {
          const forward = workflowConfig ? workflowForward : fetch;
          const response = await forward(destination, {
            method: 'POST', headers, body: JSON.stringify({
              ...payload, context: { ...payload.context, deviceId: id },
            }),
            redirect: 'error', signal: AbortSignal.timeout(8000),
          });
          if (!response.ok) {
            await response.body?.cancel();
            return send(res, 502, { success: false, upstreamStatus: response.status });
          }
          const text = await response.text();
          if (text.includes(destination.href) || text.includes(encodeURIComponent(destination.href)) ||
              (key && text.includes(key))) {
            return send(res, 200, { success: true, eventId: payload.eventId });
          }
          try {
            return send(res, 200, JSON.parse(text));
          } catch {
            return send(res, 200, { success: true, eventId: payload.eventId });
          }
        } catch {
          return send(res, 502, { success: false, message: 'Webhook delivery failed' });
        }
      }
      return send(res, 404, { message: 'Route not found' });
    } catch (error) {
      return send(res, error.status ?? 500, { message: error.status ? error.message : 'Gateway error' });
    }
  };
  handler.workflowAccess = members.access;
  handler.accountDeviceIds = members.deviceIds;
  return handler;
}

module.exports = { createGateway };
