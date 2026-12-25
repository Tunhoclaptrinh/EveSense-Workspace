'use strict';

const { describe, it } = require('node:test');
const assert = require('node:assert/strict');
const {
  normalizeGatewayUrl,
  readEnvValue,
  renderConfigFile,
} = require('./set-gateway-url.cjs');

describe('set-gateway-url', () => {
  it('normalizes valid HTTPS and local HTTP Gateway URLs and strips trailing slashes', () => {
    assert.equal(normalizeGatewayUrl('https://gateway.example.com/'), 'https://gateway.example.com');
    assert.equal(normalizeGatewayUrl('https://gateway.example.com/team/'), 'https://gateway.example.com/team');
    assert.equal(normalizeGatewayUrl('  https://Gateway.Example.com  '), 'https://gateway.example.com');
    assert.equal(normalizeGatewayUrl('http://10.0.2.2:4001/'), 'http://10.0.2.2:4001');
    assert.equal(normalizeGatewayUrl('http://127.0.0.1:4001'), 'http://127.0.0.1:4001');
    assert.equal(normalizeGatewayUrl('http://192.168.1.10:4001/team/'), 'http://192.168.1.10:4001/team');
  });

  it('rejects insecure, credentialed, query, hash, or invalid URLs', () => {
    for (const bad of [
      '',
      'http://gateway.example.com',
      'https://user:pass@gateway.example.com',
      'https://gateway.example.com?foo=bar',
      'https://gateway.example.com#hash',
      'https://gateway.example.com/bad path',
      'not-a-url',
    ]) {
      assert.throws(() => normalizeGatewayUrl(bad), `expected error for ${bad}`);
    }
  });

  it('reads quoted and unquoted env values while ignoring comments', () => {
    const sample = [
      '# GATEWAY_PUBLIC_URL=https://commented.example.com',
      'PORT=4000',
      'GATEWAY_PUBLIC_URL="https://real.example.com/api/"',
    ].join('\n');
    assert.equal(readEnvValue(sample, 'GATEWAY_PUBLIC_URL'), 'https://real.example.com/api/');
    assert.equal(readEnvValue(sample, 'MISSING_KEY'), undefined);
  });

  it('renders a valid accountGatewayConfig module string', () => {
    const out = renderConfigFile('https://gateway.example.com');
    assert.match(out, /export const ACCOUNT_GATEWAY_URL = 'https:\/\/gateway\.example\.com';/);
  });
});
