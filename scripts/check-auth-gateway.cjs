'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { resolveAuthGatewayDir, resolveEnvFile } = require('./run-auth-gateway.cjs');
const { normalizeGatewayUrl, readEnvValue } = require('./set-gateway-url.cjs');

const ROOT = path.resolve(__dirname, '..');
const APP_CONFIG_CANDIDATES = [
  'app/src/screens/Auth/accountGatewayConfig.ts',
  'app/App-CrossPlatform/src/screens/Auth/accountGatewayConfig.ts',
].map(rel => path.join(ROOT, rel));

const pass = (label, info = '') => console.log(`[OK]   ${label}${info ? ` — ${info}` : ''}`);
const fail = (label, info = '') => {
  console.log(`[FAIL] ${label}${info ? ` — ${info}` : ''}`);
  return 1;
};

async function fetchJson(url, options = {}) {
  try {
    const response = await fetch(url, {
      ...options,
      redirect: 'manual',
      signal: AbortSignal.timeout(8000),
    });
    const text = await response.text();
    let json = null;
    try { json = JSON.parse(text); } catch { /* non-JSON body */ }
    return { ok: response.ok, status: response.status, json, location: response.headers.get('location') };
  } catch (error) {
    return { ok: false, status: 0, error: error instanceof Error ? error.message : String(error) };
  }
}

async function checkEndpoint(label, base) {
  let errors = 0;
  const health = await fetchJson(`${base}/health`);
  if (health.ok && health.json?.ok === true) {
    pass(`${label} /health`, 'auth-gateway đang chạy');
  } else if (health.json?.service === 'evesense-gateway-nestjs') {
    errors += fail(`${label} /health`, 'ĐANG TRỎ NHẦM SANG NESTJS GATEWAY (không phải auth-gateway)');
    return errors;
  } else {
    errors += fail(
      `${label} /health`,
      health.status ? `HTTP ${health.status}${health.location ? ` -> ${health.location}` : ''}` : health.error,
    );
    return errors;
  }

  const mode = await fetchJson(`${base}/v1/auth/mode`);
  if (mode.ok && mode.json?.mode === 'local' && mode.json?.emailPassword === true) {
    pass(`${label} /v1/auth/mode`, 'Gmail + mật khẩu (local accounts.json)');
  } else {
    errors += fail(
      `${label} /v1/auth/mode`,
      mode.status ? `HTTP ${mode.status}` : mode.error,
    );
  }
  return errors;
}

async function main() {
  let errors = 0;
  const authDir = resolveAuthGatewayDir();
  const envFile = resolveEnvFile(authDir);
  if (!envFile) {
    fail('File .env', `Chưa thấy ${path.join(authDir, '.env')}`);
    process.exitCode = 1;
    return;
  }
  pass('File .env', path.relative(ROOT, envFile));
  if (path.dirname(envFile) !== authDir) {
    console.log(`[WARN] Nên chuyển file .env về ${path.relative(ROOT, path.join(authDir, '.env'))}`);
  }

  const content = fs.readFileSync(envFile, 'utf8');
  const get = key => readEnvValue(content, key)?.trim() || '';
  const port = Number(get('PORT') || '4000');
  let publicUrl = '';
  try {
    publicUrl = normalizeGatewayUrl(get('GATEWAY_PUBLIC_URL'));
    pass('GATEWAY_PUBLIC_URL', publicUrl);
  } catch (error) {
    errors += fail('GATEWAY_PUBLIC_URL', error.message);
  }

  const requiredChecks = [
    ['DEFAULT_FORWARD_WEBHOOK', value => value.startsWith('https://')],
    ['GATEWAY_OWNER_EMAIL', value => /^[^\s@]+@gmail\.com$/i.test(value)],
  ];
  for (const [key, valid] of requiredChecks) {
    const value = get(key);
    if (value && valid(value)) pass(key, 'hợp lệ');
    else errors += fail(key, value ? 'sai định dạng' : 'đang trống');
  }

  const appConfigFile = APP_CONFIG_CANDIDATES.find(file => fs.existsSync(file));
  if (appConfigFile && publicUrl) {
    const match = /ACCOUNT_GATEWAY_URL\s*=\s*['"]([^'"]+)['"]/.exec(fs.readFileSync(appConfigFile, 'utf8'));
    if (match?.[1] === publicUrl) {
      pass('App ACCOUNT_GATEWAY_URL', 'khớp GATEWAY_PUBLIC_URL');
    } else {
      errors += fail(
        'App ACCOUNT_GATEWAY_URL',
        `đang là "${match?.[1] || ''}" != "${publicUrl}". Chạy: pnpm run auth-gateway:sync-url`,
      );
    }
  }

  if (Number.isInteger(port) && port >= 1 && port <= 65535) {
    errors += await checkEndpoint(`Local (127.0.0.1:${port})`, `http://127.0.0.1:${port}`);
  } else {
    errors += fail('PORT', `Giá trị không hợp lệ: "${get('PORT')}"`);
  }

  if (publicUrl && !publicUrl.startsWith(`http://127.0.0.1:${port}`) && !publicUrl.startsWith(`http://10.0.2.2:${port}`)) {
    errors += await checkEndpoint('Public URL', publicUrl);
  }

  console.log('\nHướng dẫn nhanh:');
  console.log(`  - Tài khoản Gmail + mật khẩu lưu tại: ${path.relative(ROOT, path.join(authDir, 'data', 'accounts.json'))}`);
  console.log(`  - Danh sách Gateway theo Gmail lưu tại: ${path.relative(ROOT, path.join(authDir, 'data', 'account-connections.json'))}`);
  console.log(`  - Test local trên emulator: đặt GATEWAY_PUBLIC_URL=http://10.0.2.2:${port} (hoặc http://127.0.0.1:${port} kèm adb reverse) rồi chạy pnpm run auth-gateway:sync-url`);
  console.log(`  - Dùng điện thoại thật qua internet: dùng HTTPS Cloudflare Tunnel (cloudflared tunnel --url http://127.0.0.1:${port})`);
  console.log(`  - Mở dashboard: ${publicUrl ? `${publicUrl}/dashboard` : `http://127.0.0.1:${port}/dashboard`}`);

  process.exitCode = errors ? 1 : 0;
}

main().catch(error => {
  console.error(error instanceof Error ? error.message : String(error));
  process.exitCode = 1;
});
