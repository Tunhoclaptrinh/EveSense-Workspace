/* eslint-env node */
const { createHash, randomBytes, randomUUID } = require('node:crypto');

const hash = value => createHash('sha256').update(value).digest('hex');
const token = () => randomBytes(32).toString('base64url');
const validToken = value => typeof value === 'string' && /^[\w-]{43}$/.test(value);
const normalizeEmail = value => typeof value === 'string' && value.length <= 254 && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim())
  ? value.trim().toLowerCase() : '';
const RESUME_SECONDS = 7 * 24 * 60 * 60;

function membership({ getState, save, fail }) {
  const now = () => Math.floor(Date.now() / 1000);

  function inviteFor(code) {
    const codeHash = validToken(code) && hash(code);
    const invite = codeHash && getState().invites.find(item => item.codeHash === codeHash && item.approval === 'google' && item.email);
    const request = invite && getState().devices.find(row => row.deviceId === invite.deviceId);
    if (!invite || (request ? invite.exp + RESUME_SECONDS : invite.exp) <= now()) {
      fail(410, 'inviteExpired');
    }
    if (request?.revokedAt) fail(403, 'membershipBlocked');
    if (request?.status === 'denied') fail(403, 'membershipDenied');
    return { invite, request };
  }

  function availableInvite(user) {
    return getState().invites.findLast(item => item.approval === 'google' && item.email === user.email && !item.deviceId && item.exp > now());
  }

  function accountDevices(user) {
    return getState().devices.filter(item => item.accountId === user.id && !item.revokedAt);
  }

  function requestDevice(body, invite, user, sessionToken) {
    const preapproved = invite?.preapproved === true;
    if (!preapproved && accountDevices(user).filter(row => row.status === 'pending').length >= 10) fail(429, 'workflowPendingLimit');
    const requestToken = token();
    // eslint-disable-next-line no-control-regex
    const name = typeof body.deviceName === 'string' && body.deviceName.replace(/[\x00-\x1f\x7f]/g, ' ').trim().slice(0, 64);
    const deviceId = randomUUID();
    const deviceKind = ['phone', 'tablet', 'computer'].includes(body.deviceKind) ? body.deviceKind : undefined;
    const requestedAt = new Date().toISOString();
    const record = { deviceId, deviceName: name || 'EveSense Mobile', deviceKind, accountId: user.id,
      claimSessionHash: hash(sessionToken),
      email: user.email, status: preapproved ? 'approved' : 'pending', requestedAt,
      ...(preapproved && { pairedAt: requestedAt }), proofHash: hash(requestToken) };
    const state = getState();
    save({ ...state, devices: [...state.devices, record],
      invites: state.invites.map(item => item === invite ? { ...invite, deviceId } : item) });
    return { deviceId, requestToken, status: record.status };
  }

  return {
    deviceIds(user) {
      return accountDevices(user).filter(row => row.status === 'approved' && row.tokenHash).map(row => row.deviceId);
    },

    mint(emailValue, ttl, preapproved) {
      const email = normalizeEmail(emailValue);
      if (!email) fail(400, 'emailRequired');
      if (!email.endsWith('@gmail.com')) fail(400, 'gmailRequired');
      const state = getState();
      const invites = state.invites.filter(item => item.approval === 'google' &&
        item.exp + (item.deviceId ? RESUME_SECONDS : 0) > now());
      if (invites.filter(item => !item.deviceId).length >= 100) fail(429, 'inviteLimit');
      const inviteCode = token();
      const exp = now() + ttl;
      save({ ...state, invites: [...invites, { codeHash: hash(inviteCode), email, exp, approval: 'google',
        ...(preapproved && { preapproved: true }) }] });
      return { inviteCode, exp };
    },

    verifyGoogle(body, user, sessionToken) {
      const { invite, request } = inviteFor(body.inviteCode);
      if (invite.email !== user.email || (request && request.accountId !== user.id)) fail(403, 'googleEmailMismatch');
      if (request) fail(409, 'inviteAlreadyUsed');
      return requestDevice(body, invite, user, sessionToken);
    },

    access(user) {
      if (!user) return undefined;
      const devices = accountDevices(user);
      if (devices.some(row => row.status === 'approved')) return 'active';
      if (availableInvite(user)) return 'invited';
      if (devices.some(row => row.status === 'pending')) return 'pending';
      return undefined;
    },

    listAccounts() {
      const state = getState();
      const accounts = new Map();
      const entryFor = email => {
        if (!accounts.has(email)) accounts.set(email, { email, invitations: 0, pending: 0, approved: 0 });
        return accounts.get(email);
      };
      for (const row of state.devices) {
        if (row.email && !row.revokedAt && (row.status === 'approved' || (row.status === 'pending' && row.accountId))) {
          entryFor(row.email)[row.status]++;
        }
      }
      const current = now();
      for (const invite of state.invites) {
        if (invite.approval === 'google' && invite.email && !invite.deviceId && invite.exp > current) entryFor(invite.email).invitations++;
      }
      return [...accounts.values()].sort((a, b) => a.email.localeCompare(b.email));
    },

    join(body, user, sessionToken) {
      const devices = accountDevices(user);
      const sessionHash = hash(sessionToken);
      const pending = devices.find(row => row.claimSessionHash === sessionHash &&
        (row.status === 'pending' || (row.status === 'approved' && !row.tokenHash)));
      if (pending) {
        const requestToken = token();
        const state = getState();
        save({ ...state, devices: state.devices.map(row => row === pending ? { ...row, proofHash: hash(requestToken) } : row) });
        return { deviceId: pending.deviceId, requestToken, status: pending.status };
      }
      const invite = availableInvite(user);
      if (!invite && !user.owner && !devices.some(row => row.status === 'approved')) {
        fail(403, 'workflowInviteRequired');
      }
      return requestDevice(body, invite, user, sessionToken);
    },

    status(body, user) {
      const record = getState().devices.find(row => row.deviceId === body.deviceId);
      if (!record?.accountId || !validToken(body.requestToken) || record.proofHash !== hash(body.requestToken)) fail(401, 'requestInvalid');
      if (user.id !== record.accountId) fail(401, 'googleLoginRequired');
      if (record.revokedAt) fail(403, 'membershipBlocked');
      if (record.status !== 'approved') return { status: record.status };
      if (record.tokenHash !== record.proofHash) {
        const state = getState();
        save({ ...state, devices: state.devices.map(row => row === record ? { ...row, tokenHash: row.proofHash } : row) });
      }
      return { status: 'approved', deviceId: record.deviceId, deviceToken: body.requestToken };
    },

    decide({ deviceId, action }) {
      const state = getState();
      const record = state.devices.find(row => row.deviceId === deviceId);
      if (!record) fail(404, 'deviceNotFound');
      if (!['approve', 'deny'].includes(action)) fail(400, 'invalidDecision');
      if (record.status === 'pending' && !record.accountId) fail(409, 'requestClosed');
      const status = action === 'approve' ? 'approved' : 'denied';
      if (record.status === status && !record.revokedAt) return { status };
      if (record.status !== 'pending' || record.revokedAt) fail(409, 'requestClosed');
      const pairedAt = status === 'approved' ? new Date().toISOString() : undefined;
      save({ ...state, devices: state.devices.map(row => row === record ? { ...row, status, pairedAt } : row) });
      return { status };
    },

    removeDevices({ email: value }) {
      const email = normalizeEmail(value);
      if (!email) fail(400, 'invalidMember');
      const state = getState();
      const removed = new Set(state.devices.filter(row => row.email === email).map(row => row.deviceId));
      const invites = state.invites.filter(item => !removed.has(item.deviceId) && item.email !== email);
      if (removed.size || invites.length !== state.invites.length) {
        save({ ...state,
          devices: state.devices.filter(row => !removed.has(row.deviceId)),
          invites,
        });
      }
      return { removed: removed.size };
    },
  };
}

module.exports = { membership };
