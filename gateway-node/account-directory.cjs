/* eslint-env node */
const { randomBytes } = require('node:crypto');

const exchangePath = '/v1/auth/account/exchange';
const redeemPath = '/v1/auth/account/redeem';
const validCode = /^[\w-]{43}$/;

function normalizedBase(value) {
  const url = new URL(value);
  if (url.protocol !== 'https:' || url.username || url.password || url.search || url.hash ||
      !/^(?:\/[\w-]+)*\/?$/.test(url.pathname)) throw new Error('Invalid account Gateway URL');
  return url.origin + url.pathname.replace(/\/$/, '');
}

async function post(url, body) {
  const response = await fetch(url, { method: 'POST', redirect: 'error', signal: AbortSignal.timeout(5000),
    headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  if (!response.ok) return null;
  return response.json();
}

function createAccountDirectory({ base, peers = [], issuer, auth }) {
  const destinations = [...new Set(peers.map(normalizedBase))].filter(peer => peer !== base);
  const trustedIssuer = issuer && normalizedBase(issuer);
  if (destinations.length > 12 || trustedIssuer === base) throw new Error('Invalid Gateway account directory');
  const grants = new Map();
  const active = new Set();

  return {
    async sessions(token) {
      const source = auth.accountSession(token);
      if (!source || source.user.delegated) return null;
      if (active.has(token) || active.size >= 25) return { sessions: [], pending: true };
      active.add(token);
      try {
        const peers = await Promise.all(destinations.map(async destination => {
          const code = randomBytes(32).toString('base64url');
          grants.set(code, { destination, token, expiresAt: Date.now() + 10_000 });
          try {
            const session = await post(destination + exchangePath, { code });
            if (session?.status === 'complete' && auth.accountSession(token)) {
              return { ...session, base: destination };
            }
          } catch { /* A peer may be temporarily unreachable. */ }
          finally { grants.delete(code); }
          return null;
        }));
        return { sessions: peers.filter(Boolean), pending: peers.some(peer => !peer) };
      } finally {
        active.delete(token);
      }
    },
    redeem({ code, destination }) {
      const grant = typeof code === 'string' && grants.get(code);
      if (!grant || grant.destination !== destination || grant.expiresAt <= Date.now()) return null;
      grants.delete(code);
      const source = auth.accountSession(grant.token);
      if (!source) return null;
      const { id, email, name } = source.user;
      return { id, email, name, expiresAt: source.expiresAt };
    },
    async exchange({ code }) {
      if (!trustedIssuer || typeof code !== 'string' || !validCode.test(code)) return null;
      const user = await post(trustedIssuer + redeemPath, { code, destination: base });
      if (!user || typeof user.id !== 'string' || !user.id || typeof user.email !== 'string' ||
          !/^[^\s@]+@gmail\.com$/i.test(user.email) || typeof user.name !== 'string' ||
          !Number.isFinite(user.expiresAt) || user.expiresAt <= Date.now()) return null;
      return auth.issueAccount({ id: user.id, email: user.email.toLowerCase(), name: user.name, delegated: true },
        user.expiresAt);
    },
  };
}

module.exports = { createAccountDirectory };
