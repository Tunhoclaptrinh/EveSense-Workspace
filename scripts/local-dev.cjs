#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const http = require('node:http');
const { spawn, execFile } = require('node:child_process');
const { promisify, parseEnv } = require('node:util');
const { setTimeout: delay } = require('node:timers/promises');
const exec = promisify(execFile);
const MODES = ['all', 'app', 'server', 'metro', 'docker', 'services', 'doctor'];

function port(value, name) {
  if (!/^\d+$/.test(String(value)) || Number(value) < 1 || Number(value) > 65535) {
    throw new Error(`${name} phải là số nguyên trong khoảng 1–65535.`);
  }
  return Number(value);
}

function parseArgs(args, env = {}) {
  const tokens = [...args];
  const mode = tokens[0] && !tokens[0].startsWith('-') ? tokens.shift() : 'all';
  const result = { mode, avd: env.EVESENSE_AVD, noEmulator: false, help: false, androidArgs: [], hostAudio: env.EVESENSE_HOST_AUDIO === '1' };
  if (env.EVESENSE_HOST_AUDIO && !['0', '1'].includes(env.EVESENSE_HOST_AUDIO)) throw new Error('EVESENSE_HOST_AUDIO chỉ nhận 0 hoặc 1.');
  if (!MODES.includes(mode)) throw new Error(`Chế độ không hợp lệ: ${mode}. Dùng --help.`);
  for (let i = 0; i < tokens.length; i++) {
    const [key, inline] = tokens[i].split(/=(.*)/s);
    if (key === '--') { result.androidArgs.push(...tokens.slice(i + 1)); break; }
    if (['--help', '-h'].includes(key)) { result.help = true; continue; }
    if (key === '--no-emulator') { result.noEmulator = true; continue; }
    if (['--avd', '--gateway-port', '--n8n-port'].includes(key)) {
      const value = inline ?? tokens[++i];
      if (!value || value.startsWith('--')) throw new Error(`Thiếu giá trị cho ${key}.`);
      result[key === '--avd' ? 'avd' : key === '--gateway-port' ? 'gatewayPort' : 'n8nPort'] = value;
    } else result.androidArgs.push(tokens[i]);
  }
  const defaultGatewayPort = ['docker', 'services'].includes(mode) ? '4000' : '4001';
  result.gatewayPort = port(result.gatewayPort ?? env.GATEWAY_PORT ?? defaultGatewayPort, 'Gateway port');
  result.n8nPort = port(result.n8nPort ?? env.N8N_PORT ?? '5678', 'n8n port');
  const index = result.androidArgs.findIndex(arg => arg === '--port' || arg.startsWith('--port='));
  result.metroPort = port(index < 0 ? env.RCT_METRO_PORT ?? '8081' : result.androidArgs[index].split('=')[1] ?? result.androidArgs[index + 1], 'Metro port');
  if (['all', 'docker'].includes(mode) && result.metroPort === result.gatewayPort) {
    throw new Error('Metro và Gateway phải dùng hai cổng khác nhau.');
  }
  if (['services', 'docker'].includes(mode) && (result.n8nPort === result.gatewayPort || (mode === 'docker' && result.n8nPort === result.metroPort))) {
    throw new Error('n8n phải dùng cổng riêng, khác Gateway/Metro.');
  }
  return result;
}

function parseDevices(output) {
  return output.split(/\r?\n/).map(line => line.trim().split(/\s+/))
    .filter(([, status]) => status === 'device').map(([id]) => id);
}

function parseComposeRows(output) {
  const text = output.trim();
  if (!text) return [];
  return text.startsWith('[') ? JSON.parse(text) : text.split(/\r?\n/).map(line => JSON.parse(line));
}

function probe(url, identity, timeout = 1200) {
  return new Promise((resolve, reject) => {
    const request = http.get(url, response => {
      let body = '';
      response.setEncoding('utf8');
      response.on('data', chunk => { body += chunk; if (body.length > 65536) response.destroy(new Error('Response quá lớn.')); });
      response.on('error', reject);
      response.on('end', () => {
        try {
          if (response.statusCode !== 200 || !identity(body, response.headers)) throw new Error(`Cổng của ${url} đang được dịch vụ khác sử dụng.`);
          resolve(true);
        } catch (error) { reject(error); }
      });
    });
    request.setTimeout(timeout, () => request.destroy(new Error(`Timeout khi kiểm tra ${url}.`)));
    request.on('error', error => error.code === 'ECONNREFUSED' ? resolve(false) : reject(error));
  });
}

class LocalLauncher {
  constructor(root, options, env = process.env, dependencies = {}) {
    this.root = root; this.options = options; this.children = new Set(); this.monitors = new Set();
    this.stopping = false; this.controller = new AbortController(); this.dockerOwned = [];
    this.log = dependencies.log ?? (message => console.log(`[local] ${message}`));
    this.exec = dependencies.exec ?? exec; this.spawn = dependencies.spawn ?? spawn;
    this.probe = dependencies.probe ?? probe;
    this.kill = dependencies.kill ?? process.kill.bind(process);
    this.onExit = dependencies.onExit ?? (() => {});
    this.env = { ...env, GATEWAY_PORT: String(options.gatewayPort), N8N_PORT: String(options.n8nPort), RCT_METRO_PORT: String(options.metroPort) };
    const properties = path.join(root, 'app/android/local.properties');
    const sdkProperty = fs.existsSync(properties) ? fs.readFileSync(properties, 'utf8').match(/^sdk\.dir=(.+)$/m)?.[1].trim() : undefined;
    this.sdk = env.ANDROID_HOME || env.ANDROID_SDK_ROOT || sdkProperty || (process.platform === 'win32' && env.LOCALAPPDATA ? path.join(env.LOCALAPPDATA, 'Android/Sdk') : path.join(os.homedir(), 'Android/Sdk'));
    const suffix = process.platform === 'win32' ? '.exe' : '';
    const sdkAdb = path.join(this.sdk, 'platform-tools', `adb${suffix}`);
    const sdkEmulator = path.join(this.sdk, 'emulator', `emulator${suffix}`);
    this.adb = fs.existsSync(sdkAdb) ? sdkAdb : 'adb';
    this.emulator = fs.existsSync(sdkEmulator) ? sdkEmulator : 'emulator';
    this.env.ANDROID_HOME = this.sdk;
    this.env.ANDROID_SDK_ROOT = this.sdk;
    this.composeFile = path.join(root, 'server/deploy/docker-compose.yml');
    this.gatewayUrl = `http://127.0.0.1:${options.gatewayPort}/health`;
    this.nodeGatewayDir = path.join(root, 'gateway-node');
    this.nodeGatewayEnvFile = path.join(this.nodeGatewayDir, '.env');
    const localGateway = readEnv(this.nodeGatewayEnvFile);
    this.nodeGatewayPublicUrl = env.GATEWAY_PUBLIC_URL || localGateway.GATEWAY_PUBLIC_URL;
    const prefix = this.nodeGatewayPublicUrl ? new URL(this.nodeGatewayPublicUrl).pathname.replace(/\/$/, '') : '';
    this.nodeGatewayUrl = `http://127.0.0.1:${options.gatewayPort}${prefix}`;
  }

  async capture(command, args, extra = {}) {
    return this.exec(command, args, { cwd: this.root, env: this.env, timeout: 15000, maxBuffer: 1024 * 1024, signal: this.controller.signal, ...extra });
  }

  launch(label, command, args, cwd, options = {}) {
    if (this.stopping) throw new Error('Phiên đang dừng.');
    const child = this.spawn(command, args, { cwd, env: { ...this.env, ...options.env }, stdio: 'inherit', detached: process.platform !== 'win32' && !options.handlesSignals });
    const entry = { label, child, handlesSignals: options.handlesSignals };
    this.children.add(entry);
    child.on('error', error => { this.log(`${label}: ${error.message}`); this.stop(1); });
    child.on('exit', (code, signal) => {
      this.children.delete(entry);
      if (!this.stopping) { this.log(`${label} đã dừng (${signal || code}). Dừng các phần do phiên này mở.`); this.stop(code || 1); }
    });
    return child;
  }

  async stop(code = 0) {
    if (this.stopPromise) return this.stopPromise;
    this.stopping = true; this.exitCode = code; this.controller.abort();
    this.onExit(code);
    for (const timer of this.monitors) clearInterval(timer);
    this.stopPromise = (async () => {
      const children = [...this.children];
      for (const { child, handlesSignals } of children) {
        if (!child.pid) continue;
        try {
          if (process.platform === 'win32') {
            await this.exec('taskkill', ['/pid', String(child.pid), '/T', '/F'], { timeout: 5000 });
          } else if (handlesSignals) child.kill('SIGTERM');
          else this.kill(-child.pid, 'SIGTERM');
        } catch (error) { if (error.code !== 'ESRCH') this.log(`Không dừng được tiến trình: ${error.message}`); }
      }
      await Promise.all(children.map(({ child }) => child.exitCode !== null || child.signalCode !== null ? Promise.resolve() : Promise.race([
        new Promise(resolve => child.once('exit', resolve)),
        delay(3000),
      ])));
      for (const { child, handlesSignals } of children) {
        if (child.exitCode !== null || child.signalCode !== null) continue;
        try {
          if (process.platform !== 'win32') this.kill(handlesSignals ? child.pid : -child.pid, 'SIGKILL');
        } catch (error) { if (error.code !== 'ESRCH') this.log(`Cleanup: ${error.message}`); }
      }
      if (this.dockerOwned.length) {
        try {
          await this.exec('docker', [...this.composeArgs(), 'stop', '--timeout', '5', ...this.dockerOwned], { cwd: path.join(this.root, 'server/deploy'), env: this.env, timeout: 30000 });
          this.log('Đã dừng container do phiên này mở; giữ volume và dịch vụ đã có sẵn.');
        } catch (error) { this.log(`Chưa dừng được Docker: ${error.message}. Dùng lệnh dev:services:stop trong hướng dẫn.`); }
      }
    })();
    return this.stopPromise;
  }

  async waitFor(check, label, seconds) {
    const deadline = Date.now() + seconds * 1000;
    while (!this.stopping) {
      if (await check()) return;
      if (Date.now() >= deadline) throw new Error(`${label} chưa sẵn sàng sau ${seconds} giây.`);
      await delay(1000, undefined, { signal: this.controller.signal });
    }
    throw new Error('Phiên đã dừng.');
  }

  checkNode() {
    const [major, minor] = process.versions.node.split('.').map(Number);
    if (major < 22 || (major === 22 && minor < 11)) throw new Error('Cần Node.js >= 22.11 theo app/package.json.');
  }

  requireFile(relative, hint) {
    if (!fs.existsSync(path.join(this.root, relative))) throw new Error(`${relative} chưa có. ${hint}`);
  }

  async gatewayReady(legacy = false) {
    if (legacy) return this.probe(this.gatewayUrl, body => {
      const data = JSON.parse(body);
      return data.service === 'evesense-gateway-nestjs' && data.status === 'ok';
    });
    if (!await this.probe(this.nodeGatewayUrl + '/health', body => JSON.parse(body).ok === true)) return false;
    return this.probe(this.nodeGatewayUrl + '/v1/auth/email/config', body => {
      const config = JSON.parse(body);
      return config.available === false || typeof config.apiKey === 'string';
    });
  }

  monitor(check, label) {
    let busy = false; let failures = 0;
    const timer = setInterval(async () => {
      if (busy || this.stopping) return;
      busy = true;
      try { if (!await check()) throw new Error('Dịch vụ ngừng phản hồi.'); failures = 0; }
      catch (error) { if (++failures >= 5) { this.log(`${label}: ${error.message}`); this.stop(1); } }
      finally { busy = false; }
    }, 3000);
    this.monitors.add(timer);
  }

  async startGateway() {
    if (await this.gatewayReady()) {
      this.log(`Dùng lại Gateway tại ${this.nodeGatewayUrl}; không dừng dịch vụ này khi Ctrl+C.`);
    } else {
      this.requireFile('gateway-node/node_modules/qrcode/package.json', 'Chạy npm ci --prefix gateway-node.');
      if (!this.nodeGatewayPublicUrl) throw new Error('Cấu hình GATEWAY_PUBLIC_URL trong gateway-node/.env.');
      const args = fs.existsSync(this.nodeGatewayEnvFile) ? ['--env-file=.env', 'start.cjs'] : ['start.cjs'];
      this.launch('Gateway Node', process.execPath, args, this.nodeGatewayDir, { env: { PORT: String(this.options.gatewayPort), NODE_ENV: 'development' } });
      await this.waitFor(() => this.gatewayReady(), 'Gateway Node', 90);
    }
    this.log(`Dashboard: ${this.nodeGatewayUrl}/dashboard`);
    this.monitor(() => this.gatewayReady(), 'Gateway Node');
  }

  async prepareAndroid() {
    this.requireFile('app/node_modules/react-native/package.json', 'Chạy: cd app && pnpm install');
    await this.capture('java', ['-version']);
    const devices = parseDevices((await this.capture(this.adb, ['devices'])).stdout);
    if (devices.length) { this.log(`Android đã sẵn sàng: ${devices.join(', ')}`); return; }
    if (this.options.noEmulator) throw new Error('Không có Android device online. Cắm USB/bật USB debugging hoặc bỏ --no-emulator.');
    const avds = (await this.capture(this.emulator, ['-list-avds'])).stdout.trim().split(/\r?\n/).filter(Boolean);
    const avd = this.options.avd || avds[0];
    if (!avd || !avds.includes(avd)) throw new Error(`Không tìm thấy AVD ${avd || ''}. Tạo máy ảo trong Android Studio hoặc truyền --avd <tên>.`);
    this.log(`Khởi động AVD ${avd}; đợi Android boot (tối đa 180 giây)...`);
    this.launch('Emulator', this.emulator, ['-avd', avd, '-no-snapshot-load', '-no-snapshot-save', '-camera-back', 'emulated', '-camera-front', 'emulated', ...(this.options.hostAudio ? ['-allow-host-audio'] : [])], this.root);
    await this.waitFor(async () => {
      const online = parseDevices((await this.capture(this.adb, ['devices'])).stdout);
      for (const id of online.filter(value => value.startsWith('emulator-'))) {
        const boot = await this.capture(this.adb, ['-s', id, 'shell', 'getprop', 'sys.boot_completed']).catch(() => ({ stdout: '' }));
        if (boot.stdout.trim() === '1') return true;
      }
      return false;
    }, 'Android Emulator', 180);
  }

  async startAndroid(withGateway) {
    await this.prepareAndroid();
    if (withGateway && this.options.mode === 'docker') {
      const devices = parseDevices((await this.capture(this.adb, ['devices'])).stdout);
      for (const id of devices) await this.capture(this.adb, ['-s', id, 'reverse', `tcp:${this.options.gatewayPort}`, `tcp:${this.options.gatewayPort}`]);
      this.log(`Trong app, Gateway Docker qua adb reverse: http://127.0.0.1:${this.options.gatewayPort}/v1/tasks/dispatch`);
    } else if (withGateway && this.nodeGatewayPublicUrl) {
      this.log(`Đăng nhập app qua ${this.nodeGatewayPublicUrl.replace(/\/$/, '')}/dashboard.`);
    }
    const androidArgs = [...this.options.androidArgs];
    const explicitArchitecture = androidArgs.some(arg => arg === '--active-arch-only' || arg.includes('reactNativeArchitectures'));
    const prebuilt = androidArgs.some(arg => arg === '--binary-path' || arg.startsWith('--binary-path='));
    if (!explicitArchitecture && !prebuilt) androidArgs.push('--active-arch-only');
    this.launch('Android + Metro', process.execPath, [path.join(this.root, 'app/scripts/android.js'), ...androidArgs], path.join(this.root, 'app'), { handlesSignals: true });
  }

  async startMetro() {
    this.requireFile('app/node_modules/@react-native-community/cli/package.json', 'Chạy: cd app && pnpm install');
    const ready = () => this.probe(`http://127.0.0.1:${this.options.metroPort}/status`, (body, headers) => body === 'packager-status:running' && path.resolve(headers['x-react-native-project-root'] || '') === path.join(this.root, 'app'));
    if (await ready()) this.log('Dùng lại Metro đúng project; log ở terminal đã mở Metro.');
    else {
      const cli = require.resolve('@react-native-community/cli/build/bin.js', { paths: [path.join(this.root, 'app')] });
      this.launch('Metro', process.execPath, [cli, 'start', '--host', '127.0.0.1', '--port', String(this.options.metroPort), '--no-interactive'], path.join(this.root, 'app'));
      await this.waitFor(ready, 'Metro', 120);
    }
    this.monitor(ready, 'Metro');
  }

  composeArgs() { return ['compose', '--project-name', 'evesense-local', '-f', this.composeFile]; }

  async startDocker() {
    await this.capture('docker', ['info', '--format', '{{.ServerVersion}}']);
    const before = parseComposeRows((await this.capture('docker', [...this.composeArgs(), 'ps', '--status', 'running', '--format', 'json'])).stdout).map(row => row.Service);
    for (const service of ['n8n', 'evesense-gateway']) {
      if (before.includes(service)) { this.log(`Dùng lại container ${service}.`); continue; }
      this.dockerOwned.push(service);
      await this.capture('docker', [...this.composeArgs(), 'up', '-d', '--build', '--no-deps', '--wait', '--wait-timeout', '180', service], { cwd: path.join(this.root, 'server/deploy'), timeout: 600000, maxBuffer: 8 * 1024 * 1024 });
      this.log(`${service} đã healthy.`);
    }
    await this.waitFor(() => this.gatewayReady(true), 'Gateway Docker', 30);
    this.log(`Gateway Docker: http://localhost:${this.options.gatewayPort} | n8n: http://localhost:${this.options.n8nPort}`);
    this.log('n8n cần thiết lập tài khoản/import workflow riêng; launcher không tự bật workflow ngoài.');
    this.monitor(() => this.gatewayReady(true), 'Gateway Docker');
    this.monitor(() => this.probe(`http://127.0.0.1:${this.options.n8nPort}/healthz`, body => JSON.parse(body).status === 'ok'), 'n8n');
  }

  async doctor() {
    const checks = [
      ['Java', () => this.capture('java', ['-version'])],
      ['App dependencies', () => this.requireFile('app/node_modules/react-native/package.json', 'cd app && pnpm install')],
      ['Gateway Node dependencies', () => this.requireFile('gateway-node/node_modules/qrcode/package.json', 'npm ci --prefix gateway-node')],
      ['ADB', () => this.capture(this.adb, ['devices'])],
      ['Android AVD', () => this.capture(this.emulator, ['-list-avds'])],
      ['Docker daemon', () => this.capture('docker', ['info', '--format', '{{.ServerVersion}}'])],
      ['Docker Compose', () => this.capture('docker', ['compose', 'version'])],
    ];
    let failed = 0;
    for (const [label, check] of checks) {
      try { await check(); this.log(`OK: ${label}`); }
      catch (error) { failed++; this.log(`FAIL: ${label} — ${error.message}`); }
    }
    this.log(`SDK: ${this.sdk}`);
    if (failed) throw new Error(`${failed} kiểm tra môi trường chưa đạt. Chế độ app không cần Docker, server không cần ADB.`);
  }

  async start() {
    this.checkNode();
    const mode = this.options.mode;
    if (mode === 'doctor') return this.doctor();
    this.log(`Chế độ ${mode}. Ctrl+C dừng phần do phiên này khởi động.`);
    if (['docker', 'services'].includes(mode)) await this.startDocker();
    if (['all', 'server'].includes(mode)) await this.startGateway();
    if (['all', 'app', 'docker'].includes(mode)) await this.startAndroid(mode !== 'app');
    if (mode === 'metro') await this.startMetro();
  }
}

function readEnv(file) {
  return fs.existsSync(file) ? parseEnv(fs.readFileSync(file, 'utf8')) : {};
}

function help() {
  console.log(`EveSense local launcher (chạy tại thư mục chứa app/ và gateway-node/)
  npm run dev                 App Android + Metro + Gateway Node
  npm run dev:app             Chỉ Android + Metro
  npm run dev:server          Chỉ Gateway Node
  npm run dev:metro           Chỉ Metro
  npm run dev:docker          Android + Metro + Gateway Docker + n8n
  npm run dev:services        Chỉ Gateway Docker + n8n
  npm run dev:doctor          Kiểm tra môi trường
  npm run dev -- --avd Small_Phone_20_9
  npm run dev -- --no-emulator
  npm run dev -- --gateway-port 4100 --port 8082
  npm run dev:app -- --device <tên-thiết-bị>

Cấu hình riêng: .env.local ở workspace (xem .env.local.example).
Lệnh không tự cài dependencies, không bật scenario Make hay gửi dữ liệu Cloud.
Ctrl+C giữ container/Metro/Gateway đã có sẵn và không xóa volume Docker.`);
}

if (require.main === module) {
  let launcher;
  try {
    const root = path.resolve(__dirname, '..');
    const envFile = path.join(root, '.env.local');
    if (fs.existsSync(envFile)) {
      const local = parseEnv(fs.readFileSync(envFile, 'utf8'));
      for (const [key, value] of Object.entries(local)) if (process.env[key] === undefined) process.env[key] = value;
    }
    const argv = process.argv.slice(2);
    const legacy = ['docker', 'services'].includes(argv[0]);
    const defaults = legacy ? readEnv(path.join(root, 'server/deploy/.env')) :
      { GATEWAY_PORT: readEnv(path.join(root, 'gateway-node/.env')).PORT };
    const options = parseArgs(argv, { ...defaults, ...process.env });
    if (options.help) help();
    else {
      launcher = new LocalLauncher(root, options, process.env, { onExit: code => { process.exitCode = code; } });
      const shutdown = code => launcher.stop(code).then(() => { process.exitCode = launcher.exitCode; });
      process.once('SIGINT', () => shutdown(130));
      process.once('SIGTERM', () => shutdown(143));
      launcher.start().catch(async error => {
        if (!launcher.stopping) console.error(`[local] ${error.message}`);
        await shutdown(1);
      });
    }
  } catch (error) { console.error(`[local] ${error.message}`); process.exitCode = 1; }
}

module.exports = { LocalLauncher, parseArgs, parseDevices, parseComposeRows, probe };
