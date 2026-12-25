/* eslint-env node */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { mkdtemp, readFile, writeFile, rm } = require('node:fs/promises');
const { tmpdir } = require('node:os');
const { join } = require('node:path');
const { createServer } = require('node:http');
const { createHash } = require('node:crypto');
const { once } = require('node:events');
const { PNG } = require('pngjs');
const decodeQr = require('jsqr');
const { createGateway } = require('./gateway.cjs');

test('verified Firebase Gmail grants management only when it matches the configured owner', async t => {
  const dir = await mkdtemp(join(tmpdir(), 'evesense-firebase-'));
  const clientFetch = globalThis.fetch;
  const apiKey = 'AIza' + 'x'.repeat(35);
  const projectId = 'evesense-test';
  const ownerEmail = 'owner@gmail.com';
  const signInToken = (sub, project = projectId) => 'header.' + Buffer.from(JSON.stringify({
    aud: project, iss: `https://securetoken.google.com/${project}`, sub, firebase: { sign_in_provider: 'password' },
  })).toString('base64url') + '.signature';
  const firebase = t.mock.method(globalThis, 'fetch', async (url, options) => {
    assert.equal(url, `https://identitytoolkit.googleapis.com/v1/accounts:lookup?key=${apiKey}`);
    const { idToken } = JSON.parse(options.body);
    if (idToken === signInToken('verified')) return Response.json({ users: [
      { localId: 'verified', email: ownerEmail, emailVerified: true, displayName: 'Verified member' },
    ] });
    if (idToken === signInToken('unverified')) return Response.json({ users: [
      { localId: 'unverified', email: ownerEmail, emailVerified: false },
    ] });
    if (idToken === signInToken('other')) return Response.json({ users: [
      { localId: 'other', email: 'other@gmail.com', emailVerified: true },
    ] });
    return Response.json({}, { status: 400 });
  });
  const server = createServer(createGateway({ publicUrl: 'https://gateway.example',
    google: { clientId: 'google-client', clientSecret: 'server-only', ownerEmail },
    firebase: { apiKey, projectId }, webhookUrl: 'https://hooks.example/test',
    statePath: join(dir, 'devices.json'), workflowsEnabled: true })).listen(0, '127.0.0.1');
  t.after(async () => {
    server.closeAllConnections();
    await new Promise(resolve => server.close(resolve));
    await rm(dir, { recursive: true, force: true });
  });
  await once(server, 'listening');
  const base = 'http://127.0.0.1:' + server.address().port + '/v1';
  const finish = async idToken => (await clientFetch(base + '/auth/email/finish', { method: 'POST',
    headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ idToken }) })).json();

  assert.deepEqual(await (await clientFetch(base + '/auth/email/config')).json(), { apiKey });
  assert.deepEqual(await finish(signInToken('verified', 'other-project')), { status: 'failed' });
  assert.equal(firebase.mock.callCount(), 0);
  assert.deepEqual(await finish(signInToken('invalid')), { status: 'failed' });
  assert.deepEqual(await finish(signInToken('unverified')), { status: 'verifyEmail' });
  const session = await finish(signInToken('verified'));
  assert.equal(session.status, 'complete');
  assert.deepEqual(session.user, { id: 'firebase:evesense-test:verified', email: ownerEmail,
    name: 'Verified member', owner: true });
  const headers = { Authorization: `Bearer ${session.token}` };
  const workflows = await clientFetch(base + '/workflows', { headers });
  assert.equal(workflows.status, 200);
  assert.equal((await workflows.json()).workflows[0].access, 'owner');
  assert.equal((await clientFetch(base + '/admin/devices', { headers })).status, 200);
  const startDashboard = token => clientFetch(base + '/auth/dashboard/start', { method: 'POST',
    headers: { Authorization: `Bearer ${token}` } });
  const other = await finish(signInToken('other'));
  assert.equal(other.user.owner, false);
  assert.equal((await clientFetch(base + '/admin/devices', {
    headers: { Authorization: `Bearer ${other.token}` },
  })).status, 403);
  assert.equal((await startDashboard(other.token)).status, 403);
  const start = await startDashboard(session.token);
  assert.equal(start.status, 201);
  const { code } = await start.json();
  const redeemed = await clientFetch(base + '/auth/dashboard/finish', { method: 'POST',
    headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ code }) });
  const browser = await redeemed.json();
  assert.equal(browser.status, 'complete');
  assert.equal(browser.user.email, ownerEmail);
  assert.equal(browser.user.dashboardOnly, true);
  assert.equal((await clientFetch(base + '/admin/devices', { headers: { Authorization: `Bearer ${browser.token}` } })).status, 200);

  const sync = (token, changes = []) => clientFetch(base + '/auth/account/connections', {
    method: 'POST', headers: { 'Content-Type': 'application/json', ...(token && { Authorization: `Bearer ${token}` }) },
    body: JSON.stringify({ changes }),
  });
  const profile = { id: 'expenses', name: 'Sổ thu chi', provider: 'make' };
  assert.equal((await sync(undefined)).status, 403);
  assert.equal((await sync(browser.token)).status, 403);
  const saved = await sync(session.token, [{ id: profile.id, profile: { ...profile, authHeaderValue: 'never-store',
    webhookUrl: 'https://example.com/private-hook' } }]);
  assert.deepEqual(await saved.json(), { connections: [profile] });
  assert.deepEqual(await (await sync(other.token)).json(), { connections: [] });
  const signedInAgain = await finish(signInToken('verified'));
  assert.deepEqual(await (await sync(signedInAgain.token)).json(), { connections: [profile] });
  assert.doesNotMatch(await readFile(join(dir, 'account-connections.json'), 'utf8'), /never-store|private-hook/);
  assert.deepEqual(await (await sync(signedInAgain.token, [{ id: profile.id, profile: null }])).json(), { connections: [] });
});

test('one account session opens a configured Gateway while keeping each token scoped', async t => {
  const dir = await mkdtemp(join(tmpdir(), 'evesense-account-directory-'));
  const clientFetch = globalThis.fetch;
  const home = 'https://directory.example/home';
  const peer = 'https://operations.example/team';
  const apiKey = 'AIza' + 'x'.repeat(35);
  const projectId = 'evesense-test';
  const claims = { aud: projectId, iss: `https://securetoken.google.com/${projectId}`, sub: 'alice',
    firebase: { sign_in_provider: 'password' } };
  const idToken = 'header.' + Buffer.from(JSON.stringify(claims)).toString('base64url') + '.signature';
  const google = { clientId: 'google-client', clientSecret: 'server-only', ownerEmail: 'admin@gmail.com' };
  const options = { google, webhookUrl: 'https://hooks.example/test', workflowsEnabled: true };
  const homeHandler = createGateway({ ...options, publicUrl: home, accountPeers: [peer],
    firebase: { apiKey, projectId }, statePath: join(dir, 'home.json') });
  const peerHandler = createGateway({ ...options, google: { ...google, ownerEmail: 'alice@gmail.com' },
    publicUrl: peer, accountIssuer: home, statePath: join(dir, 'peer.json') });
  const server = createServer((req, res) => (req.url.startsWith('/home/') ? homeHandler : peerHandler)(req, res))
    .listen(0, '127.0.0.1');
  t.after(async () => {
    server.closeAllConnections();
    await new Promise(resolve => server.close(resolve));
    await rm(dir, { recursive: true, force: true });
  });
  await once(server, 'listening');
  const local = 'http://127.0.0.1:' + server.address().port;
  t.mock.method(globalThis, 'fetch', async (url, request) => {
    if (url.includes('identitytoolkit.googleapis.com')) {
      assert.equal(JSON.parse(request.body).idToken, idToken);
      return Response.json({ users: [{ localId: 'alice', email: 'alice@gmail.com', emailVerified: true }] });
    }
    assert.equal(request.redirect, 'error');
    const path = new URL(url).pathname;
    if (path.endsWith('/redeem')) {
      const payload = JSON.parse(request.body);
      assert.equal((await clientFetch(local + path, {
        ...request, body: JSON.stringify({ ...payload, destination: home }),
      })).status, 403);
      const result = await clientFetch(local + path, request);
      assert.equal((await clientFetch(local + path, request)).status, 403);
      return result;
    }
    assert.equal(url, peer + '/v1/auth/account/exchange');
    assert.deepEqual(Object.keys(JSON.parse(request.body)), ['code']);
    return clientFetch(local + path, request);
  });
  const post = (path, body, token) => clientFetch(local + path, { method: 'POST', body: JSON.stringify(body),
    headers: { 'Content-Type': 'application/json', ...(token && { Authorization: 'Bearer ' + token }) } });
  const workflows = (prefix, token) => clientFetch(local + prefix + '/v1/workflows',
    { headers: { Authorization: 'Bearer ' + token } });
  const primary = await (await post('/home/v1/auth/email/finish', { idToken })).json();
  assert.equal(primary.user.owner, false);
  assert.equal((await post('/home/v1/auth/account/gateways', {})).status, 403);
  const directory = await (await post('/home/v1/auth/account/gateways', {}, primary.token)).json();
  assert.equal(directory.pending, false);
  assert.equal(directory.sessions.length, 1);
  const linked = directory.sessions[0];
  assert.equal(linked.base, peer);
  assert.equal(linked.user.id, primary.user.id);
  assert.equal(linked.user.owner, true);
  assert.ok(linked.expiresAt <= primary.expiresAt);
  assert.equal((await workflows('/team', primary.token)).status, 401);
  assert.equal((await workflows('/home', linked.token)).status, 401);
  assert.equal((await (await workflows('/team', linked.token)).json()).workflows[0].access, 'owner');
});

test('Google account invitations require the invited Gmail and owner approval without Resend', async t => {
  const dir = await mkdtemp(join(tmpdir(), 'evesense-google-'));
  const clientFetch = globalThis.fetch;
  const ownerEmail = 'owner@gmail.com';
  const memberEmail = 'member@gmail.com';
  const publicUrl = 'https://office.example/team';
  const dashboardAdminKey = 'test-dashboard-key-'.padEnd(43, 'x');
  const clientId = 'google-client';
  const accountProfiles = {
    owner: { sub: 'owner-id', email: ownerEmail, email_verified: true },
    member: { sub: 'member-id', email: memberEmail, email_verified: true },
    other: { sub: 'other-id', email: 'other@gmail.com', email_verified: true },
    unverified: { sub: 'unverified-id', email: memberEmail, email_verified: false },
  };
  const destinations = [];
  t.mock.method(globalThis, 'fetch', async (url, options) => {
    if (url === 'https://oauth2.googleapis.com/token') {
      assert.equal(options.body.get('client_id'), clientId);
      assert.equal(options.body.get('redirect_uri'), publicUrl + '/v1/auth/google/callback');
      assert.match(options.body.get('code_verifier'), /^[\w-]{43}$/);
      return Response.json({ access_token: options.body.get('code') });
    }
    assert.equal(url, 'https://openidconnect.googleapis.com/v1/userinfo');
    return Response.json(accountProfiles[options.headers.Authorization.slice(7)]);
  });
  const server = createServer(createGateway({ publicUrl,
    google: { clientId, clientSecret: 'server-only', ownerEmail }, webhookUrl: 'https://hooks.example/test',
    statePath: join(dir, 'devices.json'), workflowsEnabled: true, dashboardAdminKey,
    workflowForward: async (url, options) => {
      destinations.push({ url: url.href, headers: options.headers });
      return Response.json({ success: true });
    } })).listen(0, '127.0.0.1');
  t.after(async () => {
    server.closeAllConnections();
    await new Promise(resolve => server.close(resolve));
    await rm(dir, { recursive: true, force: true });
  });
  await once(server, 'listening');
  const base = 'http://127.0.0.1:' + server.address().port + '/team/v1';
  const post = (path, body, token) => clientFetch(base + path, { method: 'POST', body: JSON.stringify(body),
    headers: { 'Content-Type': 'application/json', ...(token && { Authorization: 'Bearer ' + token }) } });
  async function signIn(code, dashboard = false) {
    const start = await (await post('/auth/google/start' + (dashboard ? '?return=dashboard' : ''), {})).json();
    const authorize = new URL(start.authorizationUrl);
    assert.equal(authorize.hostname, 'accounts.google.com');
    assert.equal(authorize.searchParams.get('code_challenge_method'), 'S256');
    const state = authorize.searchParams.get('state');
    assert.notEqual(state, start.handle);
    assert.deepEqual(await (await post('/auth/google/finish', { handle: state })).json(), { status: 'expired' });
    const callback = await clientFetch(base + '/auth/google/callback?' + new URLSearchParams({ code, state }), { redirect: 'manual' });
    if (dashboard) {
      assert.equal(callback.status, 303);
      assert.equal(callback.headers.get('location'), '/team/dashboard?google=complete');
    } else {
      assert.equal(callback.status, code === 'unverified' ? 400 : 200);
    }
    const result = await (await post('/auth/google/finish', { handle: start.handle })).json();
    if (code !== 'unverified') {
      assert.equal(result.status, 'complete');
      assert.deepEqual(await (await post('/auth/google/finish', { handle: start.handle })).json(), { status: 'expired' });
    }
    return result;
  }
  const owner = await signIn('owner', true);
  const member = await signIn('member');
  const wrong = await signIn('other');
  assert.equal((await signIn('unverified')).status, 'failed');
  assert.equal((await post('/auth/dashboard/start', {}, member.token)).status, 403);
  const startDashboard = await post('/auth/dashboard/start', {}, owner.token);
  assert.equal(startDashboard.status, 201);
  const { code } = await startDashboard.json();
  assert.match(code, /^[\w-]{43}$/);
  assert.notEqual(code, owner.token);
  const browser = await (await post('/auth/dashboard/finish', { code })).json();
  assert.equal(browser.user.email, ownerEmail);
  assert.notEqual(browser.token, owner.token);
  assert.deepEqual(await (await post('/auth/dashboard/finish', { code })).json(), { status: 'failed' });
  const getAdmin = token => clientFetch(base + '/admin/devices', { headers: { Authorization: 'Bearer ' + token } });
  assert.equal((await getAdmin(browser.token)).status, 200);
  assert.equal((await getAdmin(dashboardAdminKey)).status, 403);
  const keyLogin = (key, origin) => clientFetch(base + '/auth/dashboard/key', { method: 'POST',
    headers: { 'Content-Type': 'application/json', Origin: origin }, body: JSON.stringify({ key }) });
  assert.equal((await keyLogin(dashboardAdminKey, 'https://other.example')).status, 403);
  assert.deepEqual(await (await keyLogin('wrong-key', 'https://office.example')).json(), { status: 'failed' });
  const keyBrowser = await (await keyLogin(dashboardAdminKey, 'https://office.example')).json();
  assert.equal(keyBrowser.status, 'complete');
  assert.equal((await getAdmin(keyBrowser.token)).status, 200);
  assert.equal((await post('/pair/claim', { action: 'googleJoin' }, keyBrowser.token)).status, 401);
  assert.equal((await post('/auth/dashboard/start', {}, keyBrowser.token)).status, 403);
  assert.equal((await post('/pair/invite', { email: memberEmail }, 'o'.repeat(43))).status, 403);
  const invitation = { email: memberEmail };
  assert.equal((await post('/pair/invite', invitation, member.token)).status, 403);
  const { inviteCode, pairingUrl } = await (await post('/pair/invite', invitation, owner.token)).json();
  assert.equal(JSON.parse(Buffer.from(pairingUrl.split('d=')[1], 'base64url')).approval, 'google');
  const claim = { inviteCode, action: 'google', deviceName: 'Test phone' };
  assert.equal((await post('/pair/claim', { ...claim, action: 'sendCode' })).status, 400);
  assert.equal((await post('/pair/claim', claim)).status, 401);
  assert.equal((await post('/pair/claim', claim, wrong.token)).status, 403);
  const request = await (await post('/pair/claim', claim, member.token)).json();
  assert.equal(request.status, 'pending');
  assert.equal((await post('/pair/claim', claim, member.token)).status, 409);
  const status = { action: 'status', ...request };
  assert.equal((await post('/pair/claim', status, wrong.token)).status, 401);
  assert.deepEqual(await (await post('/pair/claim', status, member.token)).json(), { status: 'pending' });
  assert.equal((await post('/admin/devices/decision', { deviceId: request.deviceId, action: 'approve' }, owner.token)).status, 200);
  const approved = await (await post('/pair/claim', status, member.token)).json();
  assert.ok(approved.deviceToken);
  const ownedDevices = async token => (await (await clientFetch(base + '/auth/devices', {
    headers: { Authorization: 'Bearer ' + token },
  })).json()).devices;
  assert.equal((await clientFetch(base + '/auth/devices')).status, 401);
  assert.deepEqual(await ownedDevices(member.token), [{ deviceId: approved.deviceId, dispatchUrl: publicUrl + '/v1/tasks/dispatch' }]);
  assert.deepEqual(await ownedDevices(owner.token), []);
  const dispatchHeaders = { 'Content-Type': 'application/json', 'x-evesense-device-id': request.deviceId, 'x-evesense-token': approved.deviceToken };
  const ping = () => clientFetch(base + '/tasks/dispatch', { method: 'POST', headers: dispatchHeaders,
    body: JSON.stringify({ event: 'evesense.ping', event_type: 'ping' }) });
  assert.equal((await ping()).status, 200);
  const unused = await (await post('/pair/invite', invitation, owner.token)).json();
  assert.equal((await post('/admin/members/remove-devices', invitation, owner.token)).status, 200);
  assert.equal((await ping()).status, 401);
  assert.equal((await post('/pair/claim', { ...claim, inviteCode: unused.inviteCode }, member.token)).status, 410);

  const workflowInput = { name: 'Sổ thu chi', webhookUrl: 'https://hooks.example/finance', webhookKey: 'finance-only' };
  assert.equal((await post('/admin/workflows', workflowInput, member.token)).status, 403);
  assert.equal((await post('/admin/workflows', { ...workflowInput, webhookUrl: 'https://127.1/test' }, owner.token)).status, 400);
  const finance = (await (await post('/admin/workflows', workflowInput, owner.token)).json()).workflow;
  const stock = (await (await post('/admin/workflows', { name: 'Kho', webhookUrl: 'https://hooks.example/stock' }, owner.token)).json()).workflow;
  const scope = workflow => base.replace(/\/v1$/, '/workflows/' + workflow.id + '/v1');
  const sendTo = (workflow, path, body, token, headers = {}) => clientFetch(scope(workflow) + path, {
    method: body === undefined ? 'GET' : 'POST', body: body && JSON.stringify(body),
    headers: { 'Content-Type': 'application/json', ...(token && { Authorization: 'Bearer ' + token }), ...headers },
  });
  const listWorkflows = async token => (await (await clientFetch(base + '/workflows', {
    headers: { Authorization: 'Bearer ' + token },
  })).json()).workflows;
  assert.deepEqual((await listWorkflows(owner.token)).map(row => row.id), ['default', finance.id, stock.id]);
  assert.ok(!(JSON.stringify(await listWorkflows(owner.token))).includes(workflowInput.webhookUrl));
  assert.deepEqual(await listWorkflows(member.token), []);
  for (const email of [memberEmail, wrong.user.email]) {
    assert.equal((await sendTo(finance, '/pair/invite', { email }, owner.token)).status, 201);
  }
  const stockInvite = (await (await sendTo(stock, '/pair/invite', { ...invitation, preapproved: true }, owner.token)).json()).inviteCode;
  assert.deepEqual((await listWorkflows(member.token)).map(row => [row.id, row.access]), [[finance.id, 'invited'], [stock.id, 'invited']]);
  assert.deepEqual((await listWorkflows(wrong.token)).map(row => row.id), [finance.id]);
  assert.equal((await sendTo(stock, '/pair/claim', { action: 'googleJoin' }, wrong.token)).status, 403);
  assert.equal((await sendTo(finance, '/pair/claim', { action: 'google', inviteCode: stockInvite }, member.token)).status, 410);
  const memberFinance = (await (await sendTo(finance, '/pair/claim', { action: 'googleJoin' }, member.token)).json());
  assert.equal(memberFinance.status, 'pending');
  const resumed = (await (await sendTo(finance, '/pair/claim', { action: 'googleJoin' }, member.token)).json());
  assert.equal(memberFinance.deviceId, resumed.deviceId);
  const otherFinance = (await (await sendTo(finance, '/pair/claim', { action: 'googleJoin' }, wrong.token)).json());
  const memberStock = (await (await sendTo(stock, '/pair/claim', { action: 'google', inviteCode: stockInvite }, member.token)).json());
  assert.equal(memberStock.status, 'approved');
  assert.equal((await sendTo(stock, '/admin/devices/decision', { deviceId: resumed.deviceId, action: 'approve' }, owner.token)).status, 404);
  async function approveWorkflow(workflow, pending, token) {
    assert.equal((await sendTo(workflow, '/admin/devices/decision', { deviceId: pending.deviceId, action: 'approve' }, owner.token)).status, 200);
    const result = await (await sendTo(workflow, '/pair/claim', { action: 'status', ...pending }, token)).json();
    assert.equal(result.status, 'approved');
    return { 'x-evesense-device-id': result.deviceId, 'x-evesense-token': result.deviceToken };
  }
  const financeHeaders = await approveWorkflow(finance, resumed, member.token);
  const otherHeaders = await approveWorkflow(finance, otherFinance, wrong.token);
  const stockDevice = (await (await sendTo(stock, '/pair/claim', { ...memberStock, action: 'status' }, member.token)).json());
  assert.equal(stockDevice.status, 'approved');
  assert.deepEqual(await ownedDevices(member.token), [
    { deviceId: resumed.deviceId, dispatchUrl: finance.dispatchUrl },
    { deviceId: stockDevice.deviceId, dispatchUrl: stock.dispatchUrl },
  ]);
  assert.deepEqual(await ownedDevices(wrong.token), [{ deviceId: otherFinance.deviceId, dispatchUrl: finance.dispatchUrl }]);
  const stockHeaders = { 'x-evesense-device-id': stockDevice.deviceId, 'x-evesense-token': stockDevice.deviceToken };
  assert.equal((await sendTo(stock, '/tasks/dispatch', {}, undefined, financeHeaders)).status, 401);
  assert.equal((await sendTo(finance, '/tasks/dispatch', {}, undefined, financeHeaders)).status, 200);
  assert.equal((await sendTo(stock, '/tasks/dispatch', {}, undefined, stockHeaders)).status, 200);
  assert.deepEqual(destinations.map(row => [row.url, row.headers['x-make-apikey']]), [
    ['https://hooks.example/finance', 'finance-only'], ['https://hooks.example/stock', undefined],
  ]);
  const updated = await post('/admin/workflows', { id: finance.id, name: 'Thu chi mới', webhookUrl: 'https://hooks.example/finance-v2' }, owner.token);
  assert.equal(updated.status, 200);
  assert.equal((await sendTo(finance, '/tasks/dispatch', {}, undefined, financeHeaders)).status, 200);
  assert.deepEqual([destinations.at(-1).url, destinations.at(-1).headers['x-make-apikey']], ['https://hooks.example/finance-v2', 'finance-only']);
  assert.equal((await sendTo(finance, '/admin/members/remove-devices', invitation, owner.token)).status, 200);
  assert.equal((await sendTo(finance, '/tasks/dispatch', {}, undefined, financeHeaders)).status, 401);
  assert.equal((await sendTo(finance, '/tasks/dispatch', {}, undefined, otherHeaders)).status, 200);
  assert.equal((await sendTo(stock, '/tasks/dispatch', {}, undefined, stockHeaders)).status, 200);
  assert.deepEqual((await listWorkflows(member.token)).map(row => [row.id, row.access]), [[stock.id, 'active']]);
  const saved = JSON.parse(await readFile(join(dir, 'workflows.json'), 'utf8'));
  assert.deepEqual(saved.find(row => row.id === finance.id), { id: finance.id, name: 'Thu chi mới',
    webhookUrl: 'https://hooks.example/finance-v2', webhookKey: 'finance-only' });
  const stockRegistry = JSON.parse(await readFile(join(dir, 'workflow-' + stock.id + '.json'), 'utf8'));
  assert.deepEqual(stockRegistry.devices.map(row => row.accountId), [member.user.id]);
  await post('/auth/logout', {}, owner.token);
  assert.equal((await post('/pair/invite', invitation, owner.token)).status, 403);
});

test('Gateway requires an OAuth configuration to accept device invitations', () => {
  assert.throws(() => createGateway({ publicUrl: 'https://gateway.example.test',
    webhookUrl: 'https://hooks.example.test/path' }), /Configure Google OAuth client ID/);
});

test('expulsion removes a member’s devices and allows rejoining through a fresh approval', async t => {
  const dir = await mkdtemp(join(tmpdir(), 'evesense-gateway-'));
  const servers = [];
  t.after(async () => {
    for (const server of servers) {
      server.closeAllConnections();
      await new Promise(resolve => server.close(resolve));
    }
    await rm(dir, { recursive: true, force: true });
  });
  const ownerEmail = 'owner@gmail.com';
  const sessions = new Map();
  let now = Date.now();
  t.mock.method(Date, 'now', () => now);
  const options = {
    publicUrl: 'https://office.example/team', label: 'Office',
    webhookUrl: 'https://hooks.example/secret', webhookKey: 'upstream-only',
    statePath: join(dir, 'devices.json'),
    google: { clientId: 'test-client', clientSecret: 'mock-secret', ownerEmail },
  };
  const clientFetch = globalThis.fetch;
  const forwarded = [];
  t.mock.method(globalThis, 'fetch', async (url, outbound) => {
    if (url === 'https://oauth2.googleapis.com/token') {
      return Response.json({ access_token: outbound.body.get('code') });
    }
    if (url === 'https://openidconnect.googleapis.com/v1/userinfo') {
      const email = outbound.headers.Authorization.slice(7);
      return Response.json({ sub: 'subject-' + email, email, email_verified: true });
    }
    assert.equal(url.href, options.webhookUrl);
    forwarded.push(outbound);
    const { eventId } = JSON.parse(outbound.body);
    return Response.json({ eventId, status: 'COMPLETED', ...(eventId === 'still-allowed' && { url: options.webhookUrl }) });
  });
  async function boot(config = options) {
    const server = createServer(createGateway(config)).listen(0, '127.0.0.1');
    servers.push(server);
    await once(server, 'listening');
    return (path, body, headers = {}) => clientFetch(
      'http://127.0.0.1:' + server.address().port + '/team/v1' + path,
      { method: body === undefined ? 'GET' : 'POST',
        body: JSON.stringify(body), headers: { 'Content-Type': 'application/json', ...headers } },
    );
  }
  const call = await boot();
  const admin = await login(call, ownerEmail);
  const dashboardUrl = new URL('/team/dashboard', (await call('/admin/devices', undefined, admin)).url);
  const dashboard = await clientFetch(dashboardUrl);
  assert.equal(dashboard.status, 200);
  assert.match(dashboard.headers.get('content-security-policy'), /frame-ancestors 'none'/);
  const page = await dashboard.text();
  assert.match(page, /Quản lý thiết bị/);
  assert.match(page, /Tiếp tục với Google/);
  assert.doesNotMatch(page, /id="token"|Dùng khóa quản trị Gateway/);
  assert.ok(!page.includes(admin.Authorization) && !page.includes(options.webhookUrl));
  const script = await clientFetch(new URL('./dashboard.js', dashboardUrl));
  assert.equal(script.status, 200);
  assert.match(await script.text(), /location\.protocol !== 'https:'/);
  const aEmail = 'a@gmail.com';
  const bEmail = 'b@gmail.com';
  async function login(client, email) {
    if (!sessions.has(client)) sessions.set(client, new Map());
    const accounts = sessions.get(client);
    if (!accounts.has(email)) {
      const start = await (await client('/auth/google/start', {})).json();
      const state = new URL(start.authorizationUrl).searchParams.get('state');
      const query = new URLSearchParams({ state, code: email });
      assert.equal((await client('/auth/google/callback?' + query)).status, 200);
      const signedIn = await (await client('/auth/google/finish', { handle: start.handle })).json();
      assert.equal(signedIn.status, 'complete');
      accounts.set(email, { Authorization: 'Bearer ' + signedIn.token });
    }
    return accounts.get(email);
  }
  const claim = async (body, client = call, email) => client('/pair/claim',
    { deviceName: 'Pixel 8 · Android 16', ...body }, email ? await login(client, email) : {});
  async function mint(email) {
    const result = await call('/pair/invite', { ttlSeconds: 900, email }, admin);
    assert.equal(result.status, 201);
    return result.json();
  }
  const invite = await mint(aEmail);
  const payload = JSON.parse(Buffer.from(invite.pairingUrl.split('d=')[1], 'base64url').toString());
  assert.equal(payload.claim_url, options.publicUrl + '/v1/pair/claim');
  assert.equal(payload.webhook_url, options.publicUrl + '/v1/tasks/dispatch');
  assert.equal(payload.approval, 'google');
  const png = PNG.sync.read(Buffer.from(invite.qrDataUrl.split(',')[1], 'base64'));
  const qr = decodeQr(new Uint8ClampedArray(png.data), png.width, png.height);
  assert.equal(qr?.data, invite.pairingUrl);
  assert.ok(!JSON.stringify(payload).includes(options.webhookUrl));
  assert.ok(!JSON.stringify(payload).includes(aEmail));
  assert.equal((await claim({ inviteCode: invite.inviteCode })).status, 400);
  async function request(inviteCode, email, client = call) {
    await login(client, email);
    const body = { action: 'google', inviteCode, email: 'pretender@gmail.com', deviceKind: 'phone' };
    const claims = await Promise.all([claim(body, client, email), claim(body, client, email)]);
    assert.deepEqual(claims.map(response => response.status).sort(), [200, 409]);
    return { ...(await claims.find(response => response.ok).json()), email };
  }
  const checkStatus = ({ deviceId, requestToken, email }, client = call) =>
    claim({ action: 'status', deviceId, requestToken }, client, email);
  async function approve(pending, client = call) {
    assert.equal((await checkStatus(pending, client).then(response => response.json())).status, 'pending');
    assert.equal((await client('/tasks/dispatch', {}, {
      'x-evesense-device-id': pending.deviceId, 'x-evesense-token': pending.requestToken,
    })).status, 401);
    assert.equal((await client('/admin/devices/decision', { deviceId: pending.deviceId, action: 'approve' }, await login(client, ownerEmail))).status, 200);
    return checkStatus(pending, client).then(response => response.json());
  }
  const a = await approve(await request(invite.inviteCode, aEmail));
  const b = await approve(await request((await mint(bEmail)).inviteCode, bEmail));
  assert.notEqual(a.deviceId, b.deviceId);
  assert.notEqual(a.deviceToken, b.deviceToken);
  const auth = (phone, id = phone.deviceId) => ({
    'x-evesense-device-id': id, 'x-evesense-token': phone.deviceToken,
  });
  const member = { Authorization: 'Bearer ' + a.deviceToken };
  assert.equal((await call('/admin/devices', undefined, member)).status, 403);
  assert.equal((await call('/pair/invite', {}, member)).status, 403);
  assert.equal((await call('/admin/devices/revoke', { deviceId: b.deviceId }, member)).status, 403);
  assert.equal((await call('/admin/devices/decision', { deviceId: b.deviceId, action: 'approve' }, member)).status, 403);
  assert.equal((await call('/admin/members/remove-devices', { email: bEmail }, member)).status, 403);
  const otherOwner = 'other-owner@gmail.com';
  const other = await boot({ ...options, google: { ...options.google, ownerEmail: otherOwner }, statePath: join(dir, 'other.json') });
  assert.equal((await other('/admin/devices', undefined, admin)).status, 403);
  assert.equal((await other('/admin/devices', undefined, await login(other, ownerEmail))).status, 403);
  assert.deepEqual((await (await other('/admin/devices', undefined, await login(other, otherOwner))).json()).devices, []);
  assert.equal((await other('/tasks/dispatch', {}, auth(a))).status, 401);
  const list = await (await call('/admin/devices', undefined, admin)).json();
  assert.equal(list.devices.length, 2);
  assert.ok(list.devices.every(row => row.deviceName === 'Pixel 8 · Android 16' && !('tokenHash' in row) && !('proofHash' in row)));
  assert.ok(list.devices.every(row => row.deviceKind === 'phone'));
  assert.equal((await call('/tasks/dispatch', {}, auth(a, b.deviceId))).status, 401);
  const ping = { event: 'evesense.ping', event_type: 'ping' };
  assert.equal((await call('/tasks/dispatch', ping, auth(a))).status, 200);
  assert.equal(forwarded.length, 0);
  for (const phone of [a, b]) {
    assert.equal((await call('/tasks/dispatch', { eventId: phone.deviceId }, auth(phone))).status, 200);
  }
  assert.equal((await call('/admin/devices/revoke', { deviceId: a.deviceId }, admin)).status, 200);
  now += 61_000;
  const aSecond = await approve(await request((await mint(aEmail)).inviteCode, aEmail));
  now += 61_000;
  const waiting = await request((await mint(aEmail)).inviteCode, aEmail);
  const unused = await mint(aEmail);
  const expel = await call('/admin/members/remove-devices', { email: aEmail }, admin);
  assert.equal(expel.status, 200);
  assert.deepEqual(await expel.json(), { removed: 3 });
  assert.deepEqual(await (await call('/admin/members/remove-devices', { email: aEmail }, admin)).json(), { removed: 0 });
  const afterExpulsion = await (await call('/admin/devices', undefined, admin)).json();
  assert.deepEqual(afterExpulsion.devices.map(row => row.deviceId), [b.deviceId]);
  const registry = JSON.parse(await readFile(options.statePath, 'utf8'));
  assert.ok(registry.devices.every(row => row.email !== aEmail));
  assert.ok(registry.invites.every(item => item.email !== aEmail));
  assert.ok(!('blocked' in registry));
  const restarted = await boot();
  const restartedAdmin = await login(restarted, ownerEmail);
  assert.equal((await restarted('/tasks/dispatch', { eventId: 'blocked' }, auth(a))).status, 401);
  assert.equal((await restarted('/tasks/dispatch', ping, auth(a))).status, 401);
  assert.equal((await restarted('/tasks/dispatch', {}, auth(aSecond))).status, 401);
  assert.equal((await checkStatus(waiting, restarted)).status, 401);
  assert.equal((await claim({ action: 'google', inviteCode: invite.inviteCode }, restarted, aEmail)).status, 410);
  const allowed = await restarted('/tasks/dispatch', {
    eventId: 'still-allowed', context: { deviceId: a.deviceId },
  }, auth(b));
  assert.equal(allowed.status, 200);
  assert.ok(!(await allowed.text()).includes(options.webhookUrl));
  assert.equal(forwarded.length, 3);
  assert.deepEqual(forwarded.at(-1).headers, {
    'Content-Type': 'application/json', 'x-evesense-device-id': b.deviceId, 'x-make-apikey': 'upstream-only',
  });
  assert.equal(JSON.parse(forwarded.at(-1).body).context.deviceId, b.deviceId);
  now += 61_000;
  const freshInvite = await restarted('/pair/invite', { email: 'A@GMAIL.COM' }, restartedAdmin);
  assert.equal(freshInvite.status, 201);
  const fresh = await approve(await request((await freshInvite.json()).inviteCode, aEmail, restarted), restarted);
  assert.notEqual(fresh.deviceId, aSecond.deviceId);
  assert.equal((await restarted('/tasks/dispatch', {}, auth(fresh))).status, 200);
  assert.equal((await restarted('/tasks/dispatch', {}, auth(aSecond))).status, 401);
  now += 61_000;
  assert.equal((await claim({ action: 'google', inviteCode: unused.inviteCode }, restarted, aEmail)).status, 410);
  const decliningInvite = await restarted('/pair/invite', { email: 'c@gmail.com' }, restartedAdmin);
  const declined = await request((await decliningInvite.json()).inviteCode, 'c@gmail.com', restarted);
  assert.equal((await restarted('/admin/devices/decision', { deviceId: declined.deviceId, action: 'deny' }, restartedAdmin)).status, 200);
  assert.deepEqual(await (await checkStatus(declined, restarted)).json(), { status: 'denied' });
  const disk = await readFile(options.statePath, 'utf8');
  for (const secret of [admin.Authorization.slice(7), a.deviceToken, b.deviceToken, invite.inviteCode, options.webhookUrl]) {
    assert.ok(!disk.includes(secret));
  }
  const legacyPath = join(dir, 'legacy.json');
  const pendingLegacy = { deviceId: 'legacy-pending', email: bEmail, status: 'pending',
    proofHash: createHash('sha256').update('p'.repeat(43)).digest('hex') };
  await writeFile(legacyPath, JSON.stringify({
    blocked: [aEmail], devices: [{ deviceId: a.deviceId, email: aEmail },
      { deviceId: b.deviceId, email: bEmail, status: 'approved',
        tokenHash: createHash('sha256').update(b.deviceToken).digest('hex') }, pendingLegacy],
    invites: [{ email: aEmail }, { email: bEmail }],
  }));
  const migrated = await boot({ ...options, statePath: legacyPath });
  const migratedAdmin = await login(migrated, ownerEmail);
  const migratedRows = await (await migrated('/admin/devices', undefined, migratedAdmin)).json();
  assert.deepEqual(migratedRows.devices.map(row => [row.deviceId, row.status]), [[b.deviceId, 'approved'], ['legacy-pending', 'legacy']]);
  assert.equal((await migrated('/tasks/dispatch', ping, auth(b))).status, 200);
  assert.equal((await migrated('/admin/devices/decision', { deviceId: pendingLegacy.deviceId, action: 'approve' }, migratedAdmin)).status, 409);
  assert.equal((await checkStatus({ deviceId: pendingLegacy.deviceId, requestToken: 'p'.repeat(43), email: bEmail }, migrated)).status, 401);
  const migratedRegistry = JSON.parse(await readFile(legacyPath, 'utf8'));
  assert.ok(!('blocked' in migratedRegistry));
  assert.ok(migratedRegistry.invites.every(item => item.email !== aEmail));
  assert.equal((await migrated('/pair/invite', { email: aEmail }, migratedAdmin)).status, 201);
});
