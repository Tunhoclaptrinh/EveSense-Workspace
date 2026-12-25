/* eslint-env node */
const { createHash, randomBytes, timingSafeEqual } = require('node:crypto');

const randomToken = () => randomBytes(32).toString('base64url');
const digest = value => createHash('sha256').update(value).digest('base64url');
const tokenPattern = /^[\w-]{43}$/;
const loginLifetime = 5 * 60_000;
const sessionLifetime = 8 * 60 * 60_000;
const dashboardLifetime = 30 * 60_000;
const handoffLifetime = 60_000;

function createGoogleAuth({ clientId, clientSecret, ownerEmail, redirectUri, dashboardAdminKey }) {
  if (!clientId || !clientSecret || !/^[^\s@]+@gmail\.com$/i.test(ownerEmail ?? '')) {
    throw new Error('Configure Google OAuth client ID, client secret and the owner Gmail address');
  }
  const owner = ownerEmail.toLowerCase();
  const attempts = new Map();
  const sessions = new Map();
  const dashboardHandoffs = new Map();
  const keyPattern = /^[\x21-\x7e]{32,128}$/;
  if (dashboardAdminKey && !keyPattern.test(dashboardAdminKey)) {
    throw new Error('GATEWAY_ADMIN_TOKEN must be a random key of 32 to 128 visible ASCII characters');
  }
  const keyDigest = dashboardAdminKey && Buffer.from(digest(dashboardAdminKey), 'base64url');
  let keyFailures = [];
  const purge = entries => {
    for (const [key, entry] of entries) if (entry.expiresAt <= Date.now()) entries.delete(key);
  };
  const attemptFor = handle => {
    purge(attempts);
    return typeof handle === 'string' && tokenPattern.test(handle) ? attempts.get(digest(handle)) : undefined;
  };
  function issue(user, lifetime = sessionLifetime, expiresAtLimit = Infinity) {
    purge(sessions);
    if (sessions.size >= 1000) return { status: 'failed' };
    const token = randomToken();
    const expiresAt = Math.min(Date.now() + lifetime, expiresAtLimit);
    sessions.set(digest(token), { user, expiresAt });
    return { status: 'complete', token, expiresAt, user };
  }

  function issueAccount(user, expiresAtLimit) {
    return issue({ ...user, owner: user.email === owner }, sessionLifetime, expiresAtLimit);
  }

  function sessionEntry(token) {
    purge(sessions);
    return typeof token === 'string' && tokenPattern.test(token) ? sessions.get(digest(token)) : undefined;
  }

  const canOpenDashboard = entry => entry && !entry.user.dashboardOnly && entry.user.email === owner;

  return {
    issueAccount,
    accountSession(token) {
      const entry = sessionEntry(token);
      return entry && !entry.user.dashboardOnly ? entry : undefined;
    },
    startDashboardHandoff(token) {
      const source = sessionEntry(token);
      if (!canOpenDashboard(source)) return { status: 'denied' };
      purge(dashboardHandoffs);
      if (dashboardHandoffs.size >= 300) return { status: 'busy' };
      const code = randomToken();
      dashboardHandoffs.set(digest(code), { sourceId: digest(token), expiresAt: Date.now() + handoffLifetime });
      return { status: 'ready', code };
    },
    finishDashboardHandoff(code) {
      purge(dashboardHandoffs);
      purge(sessions);
      if (typeof code !== 'string' || !tokenPattern.test(code)) return { status: 'failed' };
      const hash = digest(code);
      const handoff = dashboardHandoffs.get(hash);
      dashboardHandoffs.delete(hash);
      const source = handoff && sessions.get(handoff.sourceId);
      if (!canOpenDashboard(source)) return { status: 'failed' };
      return issue({ ...source.user, owner: true, dashboardOnly: true }, dashboardLifetime);
    },
    dashboardKeyLogin(key) {
      if (!keyDigest) return { status: 'disabled' };
      const now = Date.now();
      keyFailures = keyFailures.filter(time => time + 60_000 > now);
      if (keyFailures.length >= 20) return { status: 'busy' };
      if (typeof key !== 'string' || !keyPattern.test(key) ||
          !timingSafeEqual(keyDigest, Buffer.from(digest(key), 'base64url'))) {
        keyFailures.push(now);
        return { status: 'failed' };
      }
      return issue({ id: 'dashboard-admin-key', owner: true, dashboardOnly: true }, dashboardLifetime);
    },
    start(dashboard = false) {
      purge(attempts);
      if (attempts.size >= 300) return null;
      const handle = randomToken();
      const state = digest(handle);
      const verifier = randomToken();
      attempts.set(state, { verifier, dashboard, status: 'pending', expiresAt: Date.now() + loginLifetime });
      const url = new URL('https://accounts.google.com/o/oauth2/v2/auth');
      url.search = new URLSearchParams({ client_id: clientId, redirect_uri: redirectUri,
        response_type: 'code', scope: 'openid email profile', state,
        code_challenge: digest(verifier), code_challenge_method: 'S256', prompt: 'select_account' });
      return { handle, authorizationUrl: url.href };
    },

    async complete(state, code) {
      purge(attempts);
      const attempt = attempts.get(state);
      if (!attempt || attempt.status !== 'pending') return { success: false, dashboard: false };
      const dashboard = attempt.dashboard;
      if (!code) { attempt.status = 'failed'; return { success: false, dashboard }; }
      attempt.status = 'processing';
      try {
        const options = { redirect: 'error', signal: AbortSignal.timeout(8000) };
        const exchanged = await fetch('https://oauth2.googleapis.com/token', {
          ...options, method: 'POST', body: new URLSearchParams({ code, client_id: clientId,
            client_secret: clientSecret, redirect_uri: redirectUri, grant_type: 'authorization_code',
            code_verifier: attempt.verifier }),
        });
        if (!exchanged.ok) throw new Error();
        const { access_token: accessToken } = await exchanged.json();
        if (typeof accessToken !== 'string' || !accessToken) throw new Error();
        const response = await fetch('https://openidconnect.googleapis.com/v1/userinfo', {
          ...options, headers: { Authorization: 'Bearer ' + accessToken },
        });
        if (!response.ok) throw new Error();
        const { sub, email, email_verified: verified, name } = await response.json();
        if (verified !== true || typeof sub !== 'string' || !sub || typeof email !== 'string' ||
            !/^[^\s@]+@gmail\.com$/i.test(email) || attempts.get(state) !== attempt ||
            attempt.expiresAt <= Date.now()) throw new Error();
        const gmail = email.toLowerCase();
        attempt.user = { id: sub, email: gmail, name: typeof name === 'string' ? name.slice(0, 120) : gmail };
        attempt.status = 'complete';
        return { success: true, dashboard };
      } catch {
        attempt.status = 'failed';
        return { success: false, dashboard };
      }
    },

    finish(handle) {
      const attempt = attemptFor(handle);
      if (!attempt) return { status: 'expired' };
      if (attempt.status === 'failed') return { status: 'failed' };
      if (attempt.status !== 'complete') return { status: 'pending' };
      const result = issueAccount(attempt.user);
      if (result.status === 'complete') attempts.delete(digest(handle));
      return result;
    },

    session(token) {
      return sessionEntry(token)?.user;
    },

    logout(token) {
      if (typeof token === 'string' && tokenPattern.test(token)) sessions.delete(digest(token));
    },
  };
}

module.exports = { createGoogleAuth };
