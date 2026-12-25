'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { spawn } = require('node:child_process');

const ROOT = path.resolve(__dirname, '..');
const AUTH_GATEWAY_DIRS = [
  'server/auth-gateway',
  'server/EveSense-Gateway/auth-gateway',
];
const FALLBACK_ENV_FILES = [
  'server/.env',
  'server/EveSense-Gateway/.env',
];
const MODES = new Set(['start', 'preview', 'test']);

function resolveAuthGatewayDir(root = ROOT) {
  const dir = AUTH_GATEWAY_DIRS
    .map(rel => path.join(root, rel))
    .find(candidate => fs.existsSync(path.join(candidate, 'package.json')));
  if (!dir) {
    throw new Error(
      'Không tìm thấy thư mục auth-gateway (đã kiểm tra server/auth-gateway và server/EveSense-Gateway/auth-gateway).',
    );
  }
  return dir;
}

function resolveEnvFile(authGatewayDir, root = ROOT) {
  const primary = path.join(authGatewayDir, '.env');
  if (fs.existsSync(primary)) return primary;
  return FALLBACK_ENV_FILES
    .map(rel => path.join(root, rel))
    .find(candidate => fs.existsSync(candidate));
}

function buildNodeArgs(mode, authGatewayDir, root = ROOT) {
  if (!MODES.has(mode)) {
    throw new Error(`Chế độ không hợp lệ: "${mode}". Dùng start, preview hoặc test.`);
  }
  if (mode === 'preview') return ['start.cjs', '--preview'];
  if (mode === 'test') return ['--test', 'gateway.test.cjs'];
  const envFile = resolveEnvFile(authGatewayDir, root);
  if (!envFile) {
    throw new Error(
      `Chưa có file .env. Sao chép ${path.join(authGatewayDir, '.env.example')} thành ${path.join(authGatewayDir, '.env')} và điền cấu hình.`,
    );
  }
  return [`--env-file=${envFile}`, 'start.cjs'];
}

function main(argv = process.argv.slice(2)) {
  const mode = argv[0] || 'start';
  const authGatewayDir = resolveAuthGatewayDir();
  const nodeArgs = buildNodeArgs(mode, authGatewayDir);
  if (mode === 'start' && path.dirname(nodeArgs[0].slice('--env-file='.length)) !== authGatewayDir) {
    console.warn(`[auth-gateway] Đang dùng file env dự phòng: ${nodeArgs[0].slice('--env-file='.length)}`);
  }
  const child = spawn(process.execPath, nodeArgs, {
    cwd: authGatewayDir,
    stdio: 'inherit',
  });
  for (const signal of ['SIGINT', 'SIGTERM']) {
    process.on(signal, () => {
      if (!child.killed) child.kill(signal);
    });
  }
  child.on('error', error => {
    console.error(error.message);
    process.exitCode = 1;
  });
  child.on('exit', (code, signal) => {
    process.exitCode = signal ? 1 : (code ?? 0);
  });
}

if (require.main === module) {
  try {
    main();
  } catch (error) {
    console.error(error instanceof Error ? error.message : String(error));
    process.exitCode = 1;
  }
}

module.exports = { resolveAuthGatewayDir, resolveEnvFile, buildNodeArgs };
