/* eslint-env node */
const { readFileSync, writeFileSync, renameSync } = require('node:fs');
const { dirname, join } = require('node:path');

const providers = new Set(['make', 'n8n', 'gateway', 'zapier', 'custom', 'device']);
const validId = id => typeof id === 'string' && id.length > 0 && id.length <= 100;

function isPublicDispatch(value) {
  if (typeof value !== 'string' || value.length > 400) return false;
  try {
    const url = new URL(value);
    return url.protocol === 'https:' && !url.username && !url.password && !url.search && !url.hash &&
      /^(?:\/[\w-]+)*\/v1\/tasks\/dispatch$/.test(url.pathname) && value === url.href;
  } catch {
    return false;
  }
}

function parseProfile(profile, id) {
  if (!profile || profile.id !== id || typeof profile.name !== 'string' ||
      !profile.name.trim() || profile.name.length > 100 || !providers.has(profile.provider) ||
      (profile.dispatchUrl !== undefined && (profile.provider !== 'gateway' || !isPublicDispatch(profile.dispatchUrl)))) return undefined;
  return { id, name: profile.name, provider: profile.provider,
    ...(profile.dispatchUrl && { dispatchUrl: profile.dispatchUrl }) };
}

function createAccountConnections(statePath) {
  const path = join(dirname(statePath), 'account-connections.json');
  return function update(email, changes) {
    if (!Array.isArray(changes) || changes.length > 200) return null;
    let saved = {};
    try {
      saved = JSON.parse(readFileSync(path, 'utf8'));
    } catch (error) {
      if (error.code !== 'ENOENT') throw error;
    }
    const rows = new Map((saved[email] ?? []).map(profile => [profile.id, profile]));
    for (const change of changes) {
      if (!change || !validId(change.id)) return null;
      if (change.profile === null) {
        rows.delete(change.id);
        continue;
      }
      const profile = parseProfile(change.profile, change.id);
      if (!profile) return null;
      rows.set(change.id, profile);
    }
    if (rows.size > 200) return null;
    const connections = [...rows.values()];
    if (changes.length) {
      const temporary = path + '.tmp';
      if (connections.length) saved[email] = connections;
      else delete saved[email];
      writeFileSync(temporary, JSON.stringify(saved), { mode: 0o600, flush: true });
      renameSync(temporary, path);
    }
    return connections;
  };
}

module.exports = { createAccountConnections };
