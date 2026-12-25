'use strict';

const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');
const DEFAULT_ENV_FILE = path.join(ROOT, 'server/auth-gateway/.env');
const DEFAULT_CONFIG_FILE = path.join(ROOT, 'app/src/screens/Auth/accountGatewayConfig.ts');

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
  if (
    parsed.protocol !== 'https:' ||
    parsed.username ||
    parsed.password ||
    parsed.search ||
    parsed.hash ||
    !/^(?:\/[\w-]+)*\/?$/.test(parsed.pathname)
  ) {
    throw new Error(
      `Gateway URL must be https:// without credentials, query, or hash (got "${trimmed}")`,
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
    '// To reconfigure: edit GATEWAY_PUBLIC_URL in server/auth-gateway/.env and run:',
    '//   pnpm run auth-gateway:sync-url',
    '// (or pass a URL directly: pnpm run auth-gateway:sync-url -- https://gateway.example.com)',
    `export const ACCOUNT_GATEWAY_URL = '${url}';`,
    '',
  ].join('\n');
}

function main(argv = process.argv.slice(2)) {
  const checkOnly = argv.includes('--check');
  const explicitUrl = argv.find(arg => arg !== '--check' && arg !== '--');

  let rawUrl = explicitUrl;
  if (!rawUrl) {
    if (!fs.existsSync(DEFAULT_ENV_FILE)) {
      throw new Error(
        `No URL provided and ${path.relative(ROOT, DEFAULT_ENV_FILE)} not found. ` +
          'Copy server/auth-gateway/.env.example to server/auth-gateway/.env first, ' +
          'or pass a URL: pnpm run auth-gateway:sync-url -- https://gateway.example.com',
      );
    }
    rawUrl = readEnvValue(fs.readFileSync(DEFAULT_ENV_FILE, 'utf8'), 'GATEWAY_PUBLIC_URL');
  }

  const normalized = normalizeGatewayUrl(rawUrl);
  const nextContent = renderConfigFile(normalized);
  const currentContent = fs.existsSync(DEFAULT_CONFIG_FILE)
    ? fs.readFileSync(DEFAULT_CONFIG_FILE, 'utf8')
    : '';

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

  fs.writeFileSync(DEFAULT_CONFIG_FILE, nextContent, 'utf8');
  console.log(`Updated ${path.relative(ROOT, DEFAULT_CONFIG_FILE)} -> ${normalized}`);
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
