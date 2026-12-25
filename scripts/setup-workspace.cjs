#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { execFileSync } = require('node:child_process');

function git(root, args) {
  return execFileSync('git', args, { cwd: root, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim();
}

function setup(root, { skipInstall = false, withLegacy = false } = {}) {
  const [major, minor] = process.versions.node.split('.').map(Number);
  if (major < 22 || (major === 22 && minor < 11)) throw new Error('Cần Node.js >=22.11.');
  if (!fs.existsSync(path.join(root, '.gitmodules'))) throw new Error('Hãy clone repo workspace rồi chạy npm run setup tại thư mục gốc.');

  // Check every declared child, including optional workshops, before checkout.
  const modules = git(root, ['config', '--file', '.gitmodules', '--get-regexp', '^submodule\\..*\\.path$']);
  for (const row of modules.split('\n')) {
    const name = row.replace(/^\S+\s+/, '');
    const child = path.join(root, name);
    if (!fs.existsSync(path.join(child, '.git'))) continue;
    if (git(child, ['status', '--porcelain'])) throw new Error(`${name}/ có thay đổi local. Commit hoặc stash trước khi setup.`);
    const pin = git(root, ['rev-parse', `HEAD:${name}`]);
    if (git(child, ['rev-parse', 'HEAD']) !== pin) throw new Error(`${name}/ khác commit workspace đang ghim. Xem docs/TEAM_SETUP.md trước khi đồng bộ.`);
  }
  const standalone = fs.existsSync(path.join(root, 'gateway-node/package.json'));
  execFileSync('git', ['submodule', 'update', '--init', '--recursive', ...(standalone && !withLegacy ? ['--', 'app'] : [])], { cwd: root, stdio: 'inherit' });
  const env = path.join(root, '.env.local');
  if (!fs.existsSync(env)) {
    fs.copyFileSync(path.join(root, '.env.local.example'), env, fs.constants.COPYFILE_EXCL);
    fs.chmodSync(env, 0o600);
  }
  if (!skipInstall) {
    const options = { stdio: 'inherit', shell: process.platform === 'win32' };
    execFileSync('corepack', ['pnpm', 'install', '--frozen-lockfile'], { ...options, cwd: path.join(root, 'app') });
    if (standalone) execFileSync('npm', ['ci'], { ...options, cwd: path.join(root, 'gateway-node') });
    if (!standalone || withLegacy) execFileSync('npm', ['ci'], { ...options, cwd: path.join(root, 'server') });
  }
  console.log('Workspace sẵn sàng. Chạy npm run dev:doctor, rồi npm run dev. Trước khi sửa repo con, checkout nhánh theo docs/TEAM_SETUP.md.');
}

if (require.main === module) {
  const args = process.argv.slice(2);
  if (args.includes('--help')) console.log('npm run setup [-- --skip-install] [-- --with-legacy]\nKhởi tạo app/, cài app và Gateway Node theo lockfile, tạo .env.local nếu chưa có. Thêm --with-legacy để khởi tạo cả submodules cũ. Cần Git, Node >=22.11 và Corepack.');
  else {
    try {
      if (args.some(arg => !['--skip-install', '--with-legacy'].includes(arg))) throw new Error('Tham số không hợp lệ. Dùng --help.');
      setup(path.resolve(__dirname, '..'), { skipInstall: args.includes('--skip-install'), withLegacy: args.includes('--with-legacy') });
    } catch (error) {
      console.error(`[setup] ${error.message}`);
      process.exitCode = 1;
    }
  }
}

module.exports = { setup };
