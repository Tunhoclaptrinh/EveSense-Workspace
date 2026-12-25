'use strict';
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

test('all bundled draft forms match the canonical workflow schema table without writing files', () => {
  const root = path.resolve(__dirname, '..');
  const target = path.join(root, 'app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/chat/templateFields.json');
  const before = fs.readFileSync(target, 'utf8');
  const python = process.platform === 'win32' ? 'python' : 'python3';
  const result = execFileSync(python, ['-X', 'utf8', '-B', 'scripts/gen_capture_fields.py', '--check'], { cwd: root, encoding: 'utf8' });
  assert.match(result, /30 template forms match/);
  assert.equal(fs.readFileSync(target, 'utf8'), before);
});

const root = path.resolve(__dirname, '..');
const legacyServerInitialized = fs.existsSync(path.join(root, 'server/.git'));
test('generated n8n flows validate corrections and apply them after model extraction', {
  skip: !legacyServerInitialized && 'Initialize the NestJS submodule with setup --with-legacy to test n8n deployments.',
}, () => {
  const workflow = JSON.parse(fs.readFileSync(path.join(root, 'server/deploy/n8n/workflows/evesense_ai_utility_bill.json'), 'utf8'));
  const prepCode = workflow.nodes.find(node => node.name === 'Kiểm tra đầu vào').parameters.jsCode;
  const checkCode = workflow.nodes.find(node => node.name === 'Kiểm tra kết quả').parameters.jsCode;
  const execute = (code, input, prepared) => new Function('$input', '$', '$getWorkflowStaticData', code)(
    { first: () => ({ json: input }) }, () => ({ first: () => ({ json: prepared }) }), () => ({}),
  );
  const body = { eventId: 'qa-fields', templateId: 'utility_bill', capturedAt: '2026-12-11T00:00:00Z',
    geminiParts: [{ inlineData: { mimeType: 'image/jpeg', data: 'fixture' } }],
    data: { fields: { amount: 72000, provider: null, workflow: [{ key: 'amount', edited: true }, { key: 'provider' }] } } };
  const prepared = execute(prepCode, { body })[0].json;
  assert.deepEqual(prepared.confirmedFields, { amount: 72000 });
  const result = execute(checkCode, { candidates: [{ content: { parts: [{ text: JSON.stringify({ message: 'Đã đọc', data: { amount: 65000, provider: 'Nhà cung cấp QA', due_date: '2026-12-20' } }) }] } }] }, prepared)[0].json;
  assert.equal(result.data.amount, 72000);
  assert.equal(result.fieldSchema.find(field => field.key === 'amount').type, 'number');
  const invalid = execute(prepCode, { body: { ...body, data: { fields: { amount: 'not a number', workflow: [{ key: 'amount', edited: true }] } } } })[0].json;
  assert.deepEqual(invalid.confirmedFields, {});
});
