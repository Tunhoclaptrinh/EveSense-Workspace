'use strict';
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const { createHash, randomUUID } = require('node:crypto');

const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'server/deploy/make/interactions/Code.gs'), 'utf8');
const json = value => JSON.parse(JSON.stringify(value));

/** Emulate Google service ports; execute the unchanged deployed .gs source. */
function runtime() {
  const state = { properties: {}, sheets: new Map(), cache: new Map(), writes: 0, aiCalls: [],
    busy: false, failWrite: false, failFlush: false, aiStatus: 200,
    aiBody: { candidates: [{ finishReason: 'STOP', content: { parts: [{ text: 'Bạn có thể bắt đầu bằng một việc nhỏ.' }] } }] } };
  const book = { getId: () => 'test-spreadsheet',
    getSheetByName: name => state.sheets.get(name),
    insertSheet(name) {
      const sheet = { rows: [], getLastRow() { return this.rows.length; },
        getRange(row, column, count, width) {
          return {
            getValues: () => Array.from({ length: count }, (_, i) =>
              Array.from({ length: width }, (_, j) => sheet.rows[row - 1 + i]?.[column - 1 + j] ?? '')),
            setValues(values) {
              if (state.failWrite) throw new Error('simulated storage failure');
              for (let i = 0; i < count; i += 1) {
                sheet.rows[row - 1 + i] ??= [];
                for (let j = 0; j < width; j += 1) sheet.rows[row - 1 + i][column - 1 + j] = json(values[i][j]);
              }
              state.writes += 1;
            },
          };
        },
      };
      state.sheets.set(name, sheet);
      return sheet;
    },
  };
  const context = vm.createContext({
    PropertiesService: { getScriptProperties: () => ({
      getProperty: key => state.properties[key] ?? null,
      setProperty: (key, value) => { state.properties[key] = value; },
    }) },
    SpreadsheetApp: { create: () => book, openById: () => book, flush() {
      if (state.failFlush) { state.failFlush = false; throw new Error('response lost after commit'); }
    } },
    Utilities: { getUuid: randomUUID, DigestAlgorithm: { SHA_256: 'sha256' }, Charset: { UTF_8: 'utf8' },
      computeDigest: (algorithm, value) => [...createHash(algorithm).update(value).digest()] },
    ContentService: { MimeType: { JSON: 'application/json' }, createTextOutput: text => ({
      text, setMimeType() { return this; },
    }) },
    LockService: { getScriptLock: () => ({ tryLock: () => !state.busy, releaseLock() {} }) },
    CacheService: { getScriptCache: () => ({ get: key => state.cache.get(key) ?? null,
      put: (key, value) => state.cache.set(key, value) }) },
    UrlFetchApp: { fetch(url, options) { state.aiCalls.push({ url, options }); return {
      getResponseCode: () => state.aiStatus,
      getContentText: () => typeof state.aiBody === 'string' ? state.aiBody : JSON.stringify(state.aiBody),
    }; } },
  });
  vm.runInContext(source, context);
  context.setupInteractions();
  state.writes = 0;
  const send = (flowId, payload, key = state.properties.EVESENSE_SECRET) => JSON.parse(context.doPost({
    postData: { contents: JSON.stringify({ key, flowId, payload }) },
  }).text);
  const event = (fields = {}, note = '') => ({ event: 'evesense.task.triggered', eventId: randomUUID(),
    triggerSource: 'voice_wake', note, data: { fields } });
  return { state, context, send, event, book };
}

test('interaction setup is repeatable and preserves rows and the secret', () => {
  const r = runtime();
  const secret = r.state.properties.EVESENSE_SECRET;
  r.send('inventory', r.event({ item: 'Sạc', location: 'Bàn' }));
  const writes = r.state.writes;
  r.context.setupInteractions();
  assert.equal(r.state.properties.EVESENSE_SECRET, secret);
  assert.equal(r.state.writes, writes);
  assert.equal(r.state.sheets.get('Ghi nhớ đồ').rows.length, 2);
});

for (const flow of ['inventory', 'expense', 'conversation']) {
  test(`${flow}: ping never writes a row or calls AI`, () => {
    const r = runtime();
    const reply = r.send(flow, { event: 'evesense.ping', event_id: 'ping-1' });
    assert.equal(reply.status, 'PING_OK');
    assert.equal(reply.eventId, 'ping-1');
    assert.equal(r.state.writes, 0);
    assert.equal(r.state.aiCalls.length, 0);
  });
}

test('unknown secrets, events, flows and unsafe event IDs fail without effects', () => {
  const r = runtime();
  for (const reply of [r.send('expense', r.event(), 'wrong'),
    r.send('other', r.event()), r.send('expense', { event: 'other', eventId: 'one' }),
    r.send('expense', { event: 'evesense.task.triggered', eventId: '=A1' }),
    r.send('expense', { event: 'evesense.task.triggered' })]) assert.equal(reply.status, 'ERROR');
  assert.equal(r.state.writes, 0);
  assert.equal(r.state.aiCalls.length, 0);
});

test('missing inventory fields ask back; a confirmed form completes the same event', () => {
  const r = runtime(), request = r.event({}, 'Ghi nhớ sạc');
  const question = r.send('inventory', request);
  assert.equal(question.status, 'REVIEW_REQUIRED');
  assert.deepEqual(question.missing, ['item', 'location']);
  assert.equal(question.fieldSchema[0].type, 'text');
  assert.equal(r.state.writes, 0);
  request.data.fields = { item: 'Sạc "USB-C"\nnhỏ', location: 'Ngăn kéo' };
  const done = r.send('inventory', request);
  assert.equal(done.status, 'SUCCESS');
  assert.equal(done.eventId, request.eventId);
  assert.match(done.aiReply, /USB-C/);
  assert.equal(r.state.writes, 1);
});

test('shake capture extracts item/location and later search reads the latest location', () => {
  const r = runtime();
  const first = r.event({}, 'Cất sạc dự phòng ở ngăn kéo bàn làm việc');
  first.triggerSource = 'shake_gesture';
  assert.equal(r.send('inventory', first).status, 'SUCCESS');
  assert.equal(r.send('inventory', r.event({ item: 'Sạc dự phòng', location: 'Túi đen' })).status, 'SUCCESS');
  const writes = r.state.writes;
  const found = r.send('inventory', r.event({}, 'tìm sac du phong'));
  assert.equal(found.status, 'SUCCESS');
  assert.ok(found.aiReply.indexOf('Túi đen') < found.aiReply.indexOf('ngăn kéo'));
  assert.equal(r.state.writes, writes);
  assert.equal(r.send('inventory', r.event({ action: 'find', query: '' })).status, 'REVIEW_REQUIRED');
  assert.match(r.send('inventory', r.event({ query: 'sạc' })).aiReply, /Túi đen/);
});

test('speaker expense understands an unambiguous Vietnamese amount', () => {
  const r = runtime();
  const result = r.send('expense', r.event({}, 'chi tiêu 50 nghìn ăn sáng'));
  assert.equal(result.status, 'SUCCESS');
  assert.equal(result.fields.amount, 50000);
  assert.equal(result.fields.description, 'ăn sáng');
  assert.match(result.aiReply, /50\.000 đồng/);
  assert.equal(r.state.sheets.get('Chi tiêu loa').rows[1][4], 50000);
});

test('confirmed fields override spoken guesses; explicit invalid fields are never replaced by guesses', () => {
  const r = runtime();
  const done = r.send('expense', r.event({ amount: '90000', description: 'Ăn trưa' }, 'chi tiêu 50k ăn sáng'));
  assert.equal(done.fields.amount, 90000);
  assert.equal(done.fields.description, 'Ăn trưa');
  for (const amount of ['', 0, -1, '1e8', '50k', false, 3.1, 1e13]) {
    const review = r.send('expense', r.event({ amount, description: 'Bữa ăn' }, 'chi tiêu 50k ăn sáng'));
    assert.equal(review.status, 'REVIEW_REQUIRED', String(amount));
    assert.ok(review.missing.includes('amount'));
  }
  assert.equal(r.state.writes, 1);
});

test('ambiguous per-item or multiple amounts ask for total without writing', () => {
  const r = runtime();
  for (const text of ['2 ly mỗi ly 50k', 'chi 50k và 60k', 'chi 50k']) {
    assert.equal(r.send('expense', r.event({}, text)).status, 'REVIEW_REQUIRED', text);
  }
  assert.equal(r.state.writes, 0);
});

test('amounts support grouped VND and decimal million amounts', () => {
  const r = runtime();
  assert.equal(r.send('expense', r.event({}, 'chi tiêu 1,5 triệu mua bàn')).fields.amount, 1500000);
  assert.equal(r.send('expense', r.event({}, 'chi tiêu 50.000 đồng tiền ăn')).fields.amount, 50000);
});

test('same successful event writes exactly once, and changed content with the same ID is rejected', () => {
  const r = runtime(), request = r.event({ amount: 50000, description: 'Bữa ăn' });
  const first = r.send('expense', request);
  assert.deepEqual(r.send('expense', request), first);
  request.data.fields.amount = 60000;
  assert.equal(r.send('expense', request).code, 'EVENT_CONFLICT');
  assert.equal(r.state.writes, 1);
});

test('write failure does not claim success; retry after a lost acknowledgement does not append twice', () => {
  const r = runtime(), request = r.event({ item: 'Chìa khóa', location: 'Bàn' });
  r.state.failWrite = true;
  assert.equal(r.send('inventory', request).status, 'ERROR');
  assert.equal(r.state.writes, 0);
  r.state.failWrite = false;
  r.state.failFlush = true;
  assert.equal(r.send('inventory', request).status, 'ERROR');
  assert.equal(r.state.writes, 1);
  assert.equal(r.send('inventory', request).status, 'SUCCESS');
  assert.equal(r.state.writes, 1);
});

test('busy locks and modified headers prevent writes', () => {
  const r = runtime(), request = r.event({ item: 'Chìa', location: 'Bàn' });
  r.state.busy = true;
  assert.equal(r.send('inventory', request).code, 'BUSY');
  r.state.busy = false;
  r.state.sheets.get('Ghi nhớ đồ').rows[0][0] = 'wrong header';
  assert.equal(r.send('inventory', request).code, 'SHEET_HEADERS_CHANGED');
  assert.equal(r.state.writes, 0);
});

test('spreadsheet formulas are neutralised while replies preserve the original text', () => {
  const r = runtime();
  const reply = r.send('inventory', r.event({ item: '=HYPERLINK("x")', location: ' +SUM(A1)' }));
  const row = r.state.sheets.get('Ghi nhớ đồ').rows[1];
  assert.equal(reply.status, 'SUCCESS');
  assert.equal(row[4], '\'=HYPERLINK("x")');
  assert.equal(row[5], '\'+SUM(A1)');
  assert.equal(JSON.parse(row[7]).fields.item, '=HYPERLINK("x")');
});

test('invalid field shapes and unsupported corrections never silently append', () => {
  const r = runtime(), correction = r.event({ amount: 123, description: 'x' });
  correction.data.correction = true;
  assert.equal(r.send('expense', correction).code, 'CORRECTION_NOT_SUPPORTED');
  const malformed = r.event();
  malformed.data.fields = [];
  assert.equal(r.send('expense', malformed).status, 'ERROR');
  assert.equal(r.send('inventory', r.event({ item: {}, location: 'Bàn' })).code, 'INVALID_FIELDS');
  assert.equal(r.state.writes, 0);
});

test('chat asks for a question and reports missing credentials without inventing a reply', () => {
  const r = runtime();
  assert.equal(r.send('conversation', r.event()).status, 'REVIEW_REQUIRED');
  assert.equal(r.send('conversation', r.event({}, 'Xin chào')).code, 'AI_NOT_CONFIGURED');
  assert.equal(r.state.aiCalls.length, 0);
});

function configureAi(r) {
  r.state.properties.GEMINI_API_KEY = 'private-test-api-key';
  r.state.properties.GEMINI_MODEL = 'gemini-configured-test-model';
}

test('chat forwards bounded history, uses a server-side key, and caches correlated replies', () => {
  const r = runtime(); configureAi(r);
  const request = r.event({}, 'Tôi nên bắt đầu từ đâu?');
  request.history = Array.from({ length: 10 }, (_, i) => ({ role: i % 2 ? 'assistant' : 'user', text: 'Lượt ' + i }));
  const reply = r.send('conversation', request);
  assert.equal(reply.eventId, request.eventId);
  assert.equal(reply.status, 'SUCCESS');
  assert.match(reply.aiReply, /việc nhỏ/);
  const ai = r.state.aiCalls[0];
  assert.equal(ai.options.headers['x-goog-api-key'], 'private-test-api-key');
  const body = JSON.parse(ai.options.payload);
  assert.equal(body.contents.length, 7);
  assert.equal(body.contents[0].parts[0].text, 'Lượt 4');
  assert.match(body.systemInstruction.parts[0].text, /không có công cụ/);
  assert.deepEqual(r.send('conversation', request), reply);
  assert.equal(r.state.aiCalls.length, 1);
  request.note = 'Câu hỏi khác';
  assert.equal(r.send('conversation', request).code, 'EVENT_CONFLICT');
  assert.equal(r.state.aiCalls.length, 1);
  assert.equal(r.state.writes, 0);
});

test('AI HTTP failures, invalid JSON, blocked or truncated outputs return ERROR without exposing provider details', () => {
  for (const [status, body] of [[503, 'private-test-api-key'], [200, 'not JSON'],
    [200, { candidates: [{ finishReason: 'MAX_TOKENS' }] }], [200, { promptFeedback: { blockReason: 'SAFETY' } }]]) {
    const r = runtime(); configureAi(r); r.state.aiStatus = status; r.state.aiBody = body;
    const reply = r.send('conversation', r.event({}, 'Câu hỏi'));
    assert.equal(reply.status, 'ERROR');
    assert.ok(!JSON.stringify(reply).includes('private-test-api-key'));
    assert.equal(r.state.cache.size, 0);
  }
});

test('AI thought parts are excluded from the answer', () => {
  const r = runtime(); configureAi(r);
  r.state.aiBody = { candidates: [{ finishReason: 'STOP', content: { parts: [
    { text: 'internal provider thought', thought: true }, { text: 'Câu trả lời công khai' },
  ] } }] };
  assert.equal(r.send('conversation', r.event({}, 'Xin chào')).aiReply, 'Câu trả lời công khai');
});

test('all three blueprints preserve full JSON, handle transport failures, and echo processed JSON', () => {
  for (const [filename, flow] of [['11_shake_inventory.json', 'inventory'],
    ['12_voice_conversation.json', 'conversation'], ['13_smart_speaker_expense.json', 'expense']]) {
    const blueprint = JSON.parse(fs.readFileSync(path.join(root, 'server/deploy/make/workflows', filename), 'utf8'));
    assert.deepEqual(blueprint.flow.map(item => item.module), [
      'gateway:CustomWebHook', 'json:TransformToJSON', 'http:ActionSendData', 'http:ActionSendData', 'gateway:WebhookRespond',
    ]);
    assert.equal(blueprint.flow[1].mapper.object, '{{1}}');
    assert.ok(blueprint.flow[2].mapper.data.includes('"flowId": "' + flow + '"'));
    assert.ok(blueprint.flow[2].mapper.data.includes('"payload": {{2.json}}'));
    assert.equal(blueprint.flow[2].mapper.followRedirect, false);
    assert.match(blueprint.flow[3].mapper.url, /location/);
    assert.equal(blueprint.flow[4].mapper.body, '{{toString(4.data)}}');
    for (const http of blueprint.flow.slice(2, 4)) {
      const failure = JSON.parse(http.onerror[0].mapper.body);
      assert.equal(failure.status, 'ERROR');
      assert.match(failure.eventId, /1\.eventId/);
    }
    assert.equal(blueprint.metadata.scenario.confidential, true);
  }
});

module.exports = { runtime };
