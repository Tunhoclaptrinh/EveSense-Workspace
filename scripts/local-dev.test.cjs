'use strict';
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { EventEmitter } = require('node:events');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { LocalLauncher, parseArgs, parseDevices, parseComposeRows } = require('./local-dev.cjs');
const root = path.resolve(__dirname, '..');

function fixture(overrides = {}, mode = 'server') {
  const calls = []; const spawned = []; const killed = []; const exits = [];
  const launcher = new LocalLauncher(root, parseArgs([mode], {}), {}, {
    log: () => {},
    exec: async (command, args) => { calls.push({ command, args }); return { stdout: '', stderr: '' }; },
    probe: async () => true,
    spawn: (command, args, options) => {
      const child = new EventEmitter(); child.pid = 123456; child.exitCode = null; child.signalCode = null;
      child.kill = signal => { killed.push({ pid: child.pid, signal }); child.signalCode = signal; child.emit('exit', null, signal); };
      spawned.push({ command, args, options, child }); return child;
    },
    kill: (pid, signal) => {
      killed.push({ pid, signal });
      for (const { child } of spawned) { child.signalCode = signal; child.emit('exit', null, signal); }
    },
    onExit: code => exits.push(code),
    ...overrides,
  });
  const exec = launcher.exec;
  launcher.exec = async (command, args, options) => {
    if (command !== 'taskkill') return exec(command, args, options);
    const pid = Number(args[1]);
    killed.push({ pid, command, args });
    const { child } = spawned.find(entry => entry.child.pid === pid);
    child.exitCode = 1;
    child.emit('exit', 1, null);
  };
  return { launcher, calls, spawned, killed, exits };
}

test('one-command defaults and custom Android arguments remain separate from workspace options', () => {
  assert.equal(parseArgs([], {}).mode, 'all');
  const options = parseArgs(['all', '--avd', 'Phone', '--gateway-port=4100', '--port', '8082', '--mode', 'debug'], {});
  assert.equal(options.avd, 'Phone'); assert.equal(options.gatewayPort, 4100); assert.equal(options.metroPort, 8082);
  assert.deepEqual(options.androidArgs, ['--port', '8082', '--mode', 'debug']);
  assert.equal(parseArgs(['app'], { RCT_METRO_PORT: '8090' }).metroPort, 8090);
});

test('invalid modes, missing values and port conflicts fail before launching processes', () => {
  for (const args of [['bad'], ['all', '--avd'], ['all', '--gateway-port', 'x'], ['all', '--gateway-port', '8081'], ['docker', '--n8n-port', '4000'], ['app', '--port=0']]) {
    assert.throws(() => parseArgs(args, {}));
  }
});

test('only online Android devices are reused', () => {
  assert.deepEqual(parseDevices('List of devices attached\nemulator-5554 device\nusb unauthorized\nold offline\n'), ['emulator-5554']);
});

test('launcher resolves both direct and nested project layouts', t => {
  const testRoot = fs.mkdtempSync(path.join(os.tmpdir(), 'evesense-launcher-'));
  t.after(() => fs.rmSync(testRoot, { recursive: true, force: true }));
  for (const [app, gateway] of [
    ['app/App-CrossPlatform', 'server/EveSense-Gateway'],
    ['app', 'server'],
  ]) {
    for (const relative of [app, gateway]) {
      const dir = path.join(testRoot, relative);
      fs.mkdirSync(dir, { recursive: true });
      fs.writeFileSync(path.join(dir, 'package.json'), '{}');
    }
    const launcher = new LocalLauncher(testRoot, parseArgs(['all']), {});
    assert.equal(launcher.appDir, app);
    assert.equal(launcher.gatewayDir, gateway);
    assert.equal(launcher.composeFile, path.join(testRoot, gateway, 'deploy/docker-compose.yml'));
  }
});

test('Docker inventory supports Compose array and newline JSON output', () => {
  assert.deepEqual(parseComposeRows('[{"Service":"n8n"}]'), [{ Service: 'n8n' }]);
  assert.deepEqual(parseComposeRows('{"Service":"n8n"}\n{"Service":"evesense-gateway"}').map(row => row.Service), ['n8n', 'evesense-gateway']);
});

test('reusing a live Gateway starts no process and Ctrl+C leaves it untouched', async () => {
  const f = fixture(); await f.launcher.startGateway(); await f.launcher.stop(130);
  assert.equal(f.spawned.length, 0); assert.equal(f.killed.length, 0); assert.deepEqual(f.exits, [130]);
});

test('a conflicting health endpoint prevents starting or taking over that port', async () => {
  const f = fixture({ probe: async () => { throw new Error('Different service'); } });
  await assert.rejects(f.launcher.startGateway(), /Different service/);
  await f.launcher.stop(); assert.equal(f.spawned.length, 0);
});

test('a new Gateway waits for readiness and its process group is stopped on cancellation', async () => {
  let probes = 0;
  const f = fixture({ probe: async () => ++probes > 1 });
  await f.launcher.startGateway();
  assert.equal(f.spawned.length, 1);
  assert.ok(f.spawned[0].args.includes('--watch'));
  assert.equal(f.spawned[0].options.cwd, path.join(root, f.launcher.gatewayDir));
  assert.equal(f.spawned[0].options.env.PORT, '4000');
  await f.launcher.stop(130);
  if (process.platform === 'win32') {
    assert.deepEqual(f.killed[0].args, ['/pid', '123456', '/T', '/F']);
  } else {
    assert.deepEqual(f.killed, [{ pid: -123456, signal: 'SIGTERM' }]);
  }
});

test('an unexpected child exit propagates failure and cancels the session', async () => {
  const f = fixture();
  const child = f.launcher.launch('test child', 'node', ['fake.js'], root);
  child.exitCode = 2; child.emit('exit', 2, null);
  await f.launcher.stop();
  assert.equal(f.launcher.exitCode, 2); assert.deepEqual(f.exits, [2]);
});

test('Android runner handles its own Metro cleanup when signalled', async () => {
  const f = fixture(); f.launcher.launch('Android', 'node', ['android.js'], root, { handlesSignals: true });
  await f.launcher.stop(130);
  if (process.platform === 'win32') {
    assert.deepEqual(f.killed[0].args, ['/pid', '123456', '/T', '/F']);
  } else {
    assert.deepEqual(f.killed, [{ pid: 123456, signal: 'SIGTERM' }]);
  }
});

test('Docker reuse starts only missing services and cleanup never stops the reused one or removes volumes', async () => {
  const calls = [];
  const f = fixture({ exec: async (command, args) => {
    calls.push(args);
    return { stdout: args.includes('ps') ? '[{"Service":"n8n"}]' : '', stderr: '' };
  } }, 'services');
  await f.launcher.startDocker(); await f.launcher.stop(130);
  const up = calls.filter(args => args.includes('up'));
  assert.equal(up.length, 1); assert.equal(up[0].at(-1), 'evesense-gateway');
  const stop = calls.find(args => args.includes('stop'));
  assert.equal(stop.at(-1), 'evesense-gateway'); assert.ok(!stop.includes('n8n'));
  assert.ok(calls.every(args => !args.includes('down') && !args.includes('-v')));
});


test('new AVD boots with virtual cameras and ignores incompatible saved hardware snapshots without wiping data', async () => {
  let checks = 0;
  const f = fixture({ exec: async (_command, args) => {
    if (args.includes('devices')) return { stdout: checks++ === 0 ? 'List of devices attached\n' : 'List of devices attached\nemulator-5554 device\n' };
    if (args.includes('-list-avds')) return { stdout: 'Small_Phone_20_9\n' };
    if (args.includes('getprop')) return { stdout: '1\n' };
    return { stdout: '', stderr: '' };
  } });
  f.launcher.requireFile = () => {};
  await f.launcher.prepareAndroid();
  const emulator = f.spawned[0];
  assert.ok(emulator.args.includes('-no-snapshot-load'));
  assert.equal(emulator.args[emulator.args.indexOf('-camera-back') + 1], 'emulated');
  assert.equal(emulator.args[emulator.args.indexOf('-camera-front') + 1], 'emulated');
  assert.ok(!emulator.args.includes('-wipe-data'));
  await f.launcher.stop();
});


test('host microphone input requires an explicit local opt-in', () => {
  assert.equal(parseArgs(['app'], {}).hostAudio, false);
  assert.equal(parseArgs(['app'], { EVESENSE_HOST_AUDIO: '0' }).hostAudio, false);
  assert.equal(parseArgs(['app'], { EVESENSE_HOST_AUDIO: '1' }).hostAudio, true);
  assert.throws(() => parseArgs(['app'], { EVESENSE_HOST_AUDIO: 'yes' }));
});


test('development compiles only the connected device architecture and preserves explicit/prebuilt choices', async () => {
  for (const [args, expected] of [[[], true], [['--extra-params', '-PreactNativeArchitectures=arm64-v8a'], false], [['--binary-path', 'app-debug.apk'], false]]) {
    const f = fixture({}, 'app');
    f.launcher.options.androidArgs = args;
    f.launcher.prepareAndroid = async () => {};
    await f.launcher.startAndroid(false);
    assert.equal(f.spawned[0].options.cwd, path.join(root, f.launcher.appDir));
    assert.equal(f.spawned[0].args.includes('--active-arch-only'), expected);
    for (const arg of args) assert.ok(f.spawned[0].args.includes(arg));
    await f.launcher.stop();
  }
});
