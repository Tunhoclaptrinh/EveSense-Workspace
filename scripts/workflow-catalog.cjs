#!/usr/bin/env node
// Run with installed server development dependencies; no new package manager/dependency.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { createRequire } = require('node:module');
const root = path.resolve(__dirname, '..');
const server = path.join(root, 'server');
const fromServer = createRequire(path.join(server, 'package.json'));
fromServer('ts-node').register({ project: path.join(server, 'tsconfig.json'), transpileOnly: true });
const { loadWorkflowCatalog } = require('../server/src/modules/workflows/catalog.service.ts');
const source = path.join(server, 'src/modules/workflows/catalog');
const catalog = loadWorkflowCatalog(source);
const snapshot = path.join(root, 'app/src/services/evesense/workflows/catalog.snapshot.json');
const mode = process.argv[2] || 'check';
if (!['check', 'sync'].includes(mode)) throw new Error('Use check or sync');
// The phone carries each workflow file so it can be copied without a Gateway.
const bundled = {};
for (const workflow of catalog.workflows) {
  if (!workflow.artifact) continue;
  const canonical = path.join(server, workflow.artifact.path);
  const bytes = fs.readFileSync(canonical);
  const hash = crypto.createHash('sha256').update(bytes).digest('hex');
  if (hash !== workflow.artifact.sha256) throw new Error(`Update artifact hash for ${workflow.id}`);
  JSON.parse(bytes);
  if (/https:\/\/hook\.[a-z0-9]+\.make\.com\/[a-z0-9]{20,}/.test(bytes.toString()))
    throw new Error(`Personal webhook detected in ${workflow.id}`);
  bundled[workflow.id] = { file: path.basename(canonical), text: bytes.toString('utf8') };
  const asset = path.join(server, 'src/modules/workflows/blueprints', path.basename(canonical));
  if (mode === 'sync') fs.writeFileSync(asset, bytes);
  else if (!fs.readFileSync(asset).equals(bytes)) throw new Error(`Blueprint snapshot drift for ${workflow.id}`);
}
const output = `${JSON.stringify(catalog, null, 2)}\n`;
const filesSnapshot = path.join(path.dirname(snapshot), 'blueprints.snapshot.json');
const filesOutput = `${JSON.stringify(bundled)}\n`;
if (mode === 'sync') fs.writeFileSync(filesSnapshot, filesOutput);
else if (!fs.existsSync(filesSnapshot) || fs.readFileSync(filesSnapshot, 'utf8') !== filesOutput)
  throw new Error('Mobile workflow files drift; run workflows:sync');
if (mode === 'sync') {
  fs.mkdirSync(path.dirname(snapshot), { recursive: true });
  fs.writeFileSync(snapshot, output);
} else if (fs.readFileSync(snapshot, 'utf8') !== output) throw new Error('Mobile catalog snapshot drift; run workflows:sync');
process.stdout.write(`PASS: ${catalog.workflows.length} validated workflows; artifacts and mobile snapshot ${mode === 'sync' ? 'synced' : 'match'}\n`);
