'use strict';

const { describe, it } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const {
  resolveAuthGatewayDir,
  resolveEnvFile,
  buildNodeArgs,
} = require('./run-auth-gateway.cjs');

describe('run-auth-gateway', () => {
  it('resolves both direct and nested auth-gateway layouts', t => {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'evesense-auth-gw-'));
    t.after(() => fs.rmSync(tmp, { recursive: true, force: true }));

    const nested = path.join(tmp, 'server/EveSense-Gateway/auth-gateway');
    fs.mkdirSync(nested, { recursive: true });
    fs.writeFileSync(path.join(nested, 'package.json'), '{}');
    assert.equal(resolveAuthGatewayDir(tmp), nested);

    const direct = path.join(tmp, 'server/auth-gateway');
    fs.mkdirSync(direct, { recursive: true });
    fs.writeFileSync(path.join(direct, 'package.json'), '{}');
    assert.equal(resolveAuthGatewayDir(tmp), direct);
  });

  it('prefers auth-gateway/.env and falls back to server .env', t => {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'evesense-auth-env-'));
    t.after(() => fs.rmSync(tmp, { recursive: true, force: true }));

    const dir = path.join(tmp, 'server/EveSense-Gateway/auth-gateway');
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'package.json'), '{}');
    assert.equal(resolveEnvFile(dir, tmp), undefined);
    assert.throws(() => buildNodeArgs('start', dir, tmp), /\.env/);

    const fallback = path.join(tmp, 'server/EveSense-Gateway/.env');
    fs.writeFileSync(fallback, 'PORT=4001\n');
    assert.equal(resolveEnvFile(dir, tmp), fallback);
    assert.deepEqual(buildNodeArgs('start', dir, tmp), [`--env-file=${fallback}`, 'start.cjs']);

    const local = path.join(dir, '.env');
    fs.writeFileSync(local, 'PORT=4001\n');
    assert.equal(resolveEnvFile(dir, tmp), local);
    assert.deepEqual(buildNodeArgs('start', dir, tmp), [`--env-file=${local}`, 'start.cjs']);
    assert.deepEqual(buildNodeArgs('preview', dir, tmp), ['start.cjs', '--preview']);
    assert.deepEqual(buildNodeArgs('test', dir, tmp), ['--test', 'gateway.test.cjs']);
    assert.throws(() => buildNodeArgs('invalid', dir, tmp));
  });
});
