'use strict';

const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const { setup } = require('./setup-workspace.cjs');

function fixture(t, names = ['app', 'server']) {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'evesense-workspace-'));
  t.after(() => fs.rmSync(temp, { recursive: true, force: true }));
  const git = (cwd, ...args) => execFileSync('git', ['-c', 'protocol.file.allow=always', ...args], { cwd, encoding: 'utf8', stdio: 'pipe' }).trim();
  function init(dir) {
    fs.mkdirSync(dir);
    git(dir, 'init', '-b', 'main');
    git(dir, 'config', 'user.name', 'Workspace test');
    git(dir, 'config', 'user.email', 'workspace@example.invalid');
  }
  const parent = path.join(temp, 'parent'); init(parent);
  for (const name of names) {
    const child = path.join(temp, name); init(child);
    fs.writeFileSync(path.join(child, 'README.md'), name);
    git(child, 'add', 'README.md'); git(child, '-c', 'commit.gpgsign=false', 'commit', '-m', 'fixture');
    git(parent, 'submodule', 'add', child, name);
  }
  fs.writeFileSync(path.join(parent, '.gitignore'), '.env.local\n');
  fs.writeFileSync(path.join(parent, '.env.local.example'), 'EVESENSE_HOST_AUDIO=0\n');
  git(parent, 'add', '.'); git(parent, '-c', 'commit.gpgsign=false', 'commit', '-m', 'workspace');
  const clone = path.join(temp, 'clone'); git(temp, 'clone', parent, clone);
  // Permit only this fixture's local submodule URLs, never change global config.
  const old = process.env.GIT_ALLOW_PROTOCOL;
  process.env.GIT_ALLOW_PROTOCOL = 'file';
  t.after(() => { if (old === undefined) delete process.env.GIT_ALLOW_PROTOCOL; else process.env.GIT_ALLOW_PROTOCOL = old; });
  return { clone, git };
}

test('fresh clone initializes both pinned repos and protects personal configuration on repeated setup', t => {
  const { clone, git } = fixture(t);
  setup(clone, { skipInstall: true });
  assert.equal(git(clone, 'submodule', 'status').split('\n').length, 2);
  assert.ok(!git(clone, 'submodule', 'status').split('\n').some(line => /^[-+U]/.test(line)));
  const env = path.join(clone, '.env.local');
  fs.writeFileSync(env, 'PERSONAL_SETTING=preserve\n');
  setup(clone, { skipInstall: true });
  assert.equal(fs.readFileSync(env, 'utf8'), 'PERSONAL_SETTING=preserve\n');
  if (process.platform !== 'win32') assert.equal(fs.statSync(env).mode & 0o777, 0o600);
});

test('standalone setup initializes the app and leaves the legacy server optional', t => {
  const { clone, git } = fixture(t);
  const gateway = path.join(clone, 'gateway-node');
  fs.mkdirSync(gateway);
  fs.writeFileSync(path.join(gateway, 'package.json'), '{}');
  setup(clone, { skipInstall: true });
  assert.ok(fs.existsSync(path.join(clone, 'app', 'README.md')));
  assert.match(git(clone, 'submodule', 'status', 'server'), /^-/);
  setup(clone, { skipInstall: true, withLegacy: true });
  assert.ok(fs.existsSync(path.join(clone, 'server', 'README.md')));
});

test('setup refuses uncommitted changes without modifying files', t => {
  const { clone } = fixture(t); setup(clone, { skipInstall: true });
  const file = path.join(clone, 'app', 'README.md'); fs.writeFileSync(file, 'local work');
  assert.throws(() => setup(clone, { skipInstall: true }), /app\/ có thay đổi local/);
  assert.equal(fs.readFileSync(file, 'utf8'), 'local work');
});

test('setup preserves local commits when a child differs from the workspace pin', t => {
  const { clone, git } = fixture(t); setup(clone, { skipInstall: true });
  const child = path.join(clone, 'server');
  git(child, '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', '-c', 'commit.gpgsign=false', 'commit', '--allow-empty', '-m', 'local commit');
  const head = git(child, 'rev-parse', 'HEAD');
  assert.throws(() => setup(clone, { skipInstall: true }), /server\/ khác commit/);
  assert.equal(git(child, 'rev-parse', 'HEAD'), head);
});

test('setup checks an additional workshop before touching submodule checkouts', t => {
  const { clone, git } = fixture(t, ['app', 'server', 'skills']);
  setup(clone, { skipInstall: true });
  const appHead = git(path.join(clone, 'app'), 'rev-parse', 'HEAD');
  const file = path.join(clone, 'skills', 'README.md');
  fs.writeFileSync(file, 'unfinished workshop edits');
  assert.throws(() => setup(clone, { skipInstall: true }), /skills\/ có thay đổi local/);
  assert.equal(fs.readFileSync(file, 'utf8'), 'unfinished workshop edits');
  assert.equal(git(path.join(clone, 'app'), 'rev-parse', 'HEAD'), appHead);
});
