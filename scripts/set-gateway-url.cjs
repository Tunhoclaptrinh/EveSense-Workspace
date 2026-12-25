'use strict';

const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');
const APP_CONFIG = 'src/screens/Auth/accountGatewayConfig.ts';
const CONFIG_FILE = ['app', 'app/App-CrossPlatform']
  .map(dir => path.join(ROOT, dir, APP_CONFIG))
  .find(file => fs.existsSync(file));
const ENV_FILES = [
  'server/auth-gateway/.env',
  'server/EveSense-Gateway/auth-gateway/.env',
  'server/.env',
  'server/EveSense-Gateway/.env',
].map(file => path.join(ROOT, file));

function isPrivateHost(host) {
  const name = String(host || '').replace(/^\[|\]$/g, '').toLowerCase();
  if (name === 'localhost' || name.endsWith('.local') || name === '::1') return true;
  const parts = name.split('.');
  if (parts.length !== 4 || !parts.every(part => /^(0|[1-9]\d{0,2})$/.test(part) && Number(part) <= 255)) {
    return false;
  }
  const [a, b] = parts.map(Number);
  return a === 10 || a === 127 || (a === 172 && b >= 16 && b <= 31) || (a === 192 && b === 168);
}

function normalizeGatewayUrl(raw) {
  if (typeof raw !== 'string') {
    throw new Error('Missing GATEWAY_PUBLIC_URL');
  }
  const trimmed = raw.trim();
  let parsed;
  try {
    parsed = new URL(trimmed);
  } catch {
    throw new Error(`Invalid Gateway URL: "${trimmed}"`);
  }
  const allowedProtocol =
    parsed.protocol === 'https:' || (parsed.protocol === 'http:' && isPrivateHost(parsed.hostname));
  if (
    !allowedProtocol ||
    parsed.username ||
    parsed.password ||
    parsed.search ||
    parsed.hash ||
    !/^(?:\/[\w-]+)*\/?$/.test(parsed.pathname)
  ) {
    throw new Error(
      `Gateway URL must be https:// or a local/private http:// URL without credentials, query, or hash (got "${trimmed}")`,
    );
  }
  return parsed.origin + parsed.pathname.replace(/\/$/, '');
}

function readEnvValue(content, key) {
  for (const line of content.split(/\r?\n/)) {
    const match = /^\s*(?:export\s+)?([A-Z0-9_]+)\s*=\s*(.*)\s*$/.exec(line);
    if (!match || match[1] !== key) continue;
    let value = match[2].trim();
    if (
      (value.startsWith('"') && value.endsWith('"')) ||
      (value.startsWith("'") && value.endsWith("'"))
    ) {
      value = value.slice(1, -1);
    }
    return value;
  }
  return undefined;
}

function renderConfigFile(url) {
  return [
    '// Public EveSense account Gateway endpoint.',
    '// To reconfigure: edit GATEWAY_PUBLIC_URL in the Gateway .env and run:',
    '//   pnpm run auth-gateway:sync-url',
    '// (or pass a URL directly: pnpm run auth-gateway:sync-url -- https://gateway.example.com)',
    `export const ACCOUNT_GATEWAY_URL = '${url}';`,
    '',
  ].join('\n');
}

function main(argv = process.argv.slice(2)) {
  const checkOnly = argv.includes('--check');
  const explicitUrl = argv.find(arg => arg !== '--check' && arg !== '--');
  if (!CONFIG_FILE) throw new Error('Cannot find the app account Gateway configuration.');

  let rawUrl = explicitUrl;
  if (!rawUrl) {
    const envFile = ENV_FILES.find(file => fs.existsSync(file));
    if (!envFile) {
      throw new Error(
        'No Gateway .env found. Set GATEWAY_PUBLIC_URL in the Gateway .env ' +
          'or pass a URL: pnpm run auth-gateway:sync-url -- https://gateway.example.com',
      );
    }
    rawUrl = readEnvValue(fs.readFileSync(envFile, 'utf8'), 'GATEWAY_PUBLIC_URL');
  }

  const normalized = normalizeGatewayUrl(rawUrl);
  const nextContent = renderConfigFile(normalized);
  const currentContent = fs.readFileSync(CONFIG_FILE, 'utf8');

  if (checkOnly) {
    if (currentContent === nextContent) {
      console.log(`ACCOUNT_GATEWAY_URL is in sync: ${normalized}`);
      return 0;
    }
    console.error(
      `ACCOUNT_GATEWAY_URL differs from ${normalized}. Run: pnpm run auth-gateway:sync-url`,
    );
    return 1;
  }

  fs.writeFileSync(CONFIG_FILE, nextContent, 'utf8');
  console.log(`Updated ${path.relative(ROOT, CONFIG_FILE)} -> ${normalized}`);
  return 0;
}

if (require.main === module) {
  try {
    process.exitCode = main();
  } catch (error) {
    console.error(error instanceof Error ? error.message : String(error));
    process.exitCode = 1;
  }
}

module.exports = { normalizeGatewayUrl, readEnvValue, renderConfigFile };
