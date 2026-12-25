/* eslint-env node */
const { randomUUID } = require('node:crypto');
const { readFileSync, writeFileSync, renameSync } = require('node:fs');
const { dirname, join } = require('node:path');
const { isIP } = require('node:net');

const workflowId = '[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}';
const idPattern = new RegExp('^' + workflowId + '$');
const pathPattern = new RegExp('^/workflows/(' + workflowId + ')(?:/|$)');

function parseWorkflow({ name, webhookUrl, webhookKey }) {
  const label = typeof name === 'string' && name.trim();
  const key = typeof webhookKey === 'string' ? webhookKey.trim() : '';
  let url;
  try { if (typeof webhookUrl === 'string' && webhookUrl.length <= 2048) url = new URL(webhookUrl.trim()); } catch { /* validated below */ }
  if (!label || label.length > 80 || /[\r\n]/.test(label) || !url || url.protocol !== 'https:' ||
      url.username || url.password || url.hash || isIP(url.hostname.replace(/^\[|\]$/g, '')) ||
      !url.hostname.includes('.') || url.hostname.endsWith('.localhost') || key.length > 512 || /[^\x21-\x7e]/.test(key)) return null;
  return { name: label, webhookUrl: url.href, webhookKey: key };
}

function createWorkflowCatalog({ base, prefix, statePath, createScoped }) {
  const directory = dirname(statePath);
  const catalogPath = join(directory, 'workflows.json');
  let stored;
  try { stored = JSON.parse(readFileSync(catalogPath, 'utf8')); }
  catch (error) { if (error.code !== 'ENOENT') throw error; stored = []; }
  if (!Array.isArray(stored)) throw new Error('Invalid workflow catalog');
  const workflows = new Map();

  function build(config) {
    const publicUrl = base + '/workflows/' + config.id;
    return { config, publicUrl, handler: createScoped({ publicUrl, label: config.name,
      webhookUrl: config.webhookUrl, webhookKey: config.webhookKey, workflowConfig: config,
      statePath: join(directory, 'workflow-' + config.id + '.json') }) };
  }

  for (const row of stored) {
    const config = row && parseWorkflow(row);
    if (!config || typeof row.id !== 'string' || !idPattern.test(row.id) || workflows.has(row.id)) {
      throw new Error('Invalid workflow catalog entry');
    }
    workflows.set(row.id, build({ ...config, id: row.id }));
  }

  const summary = ({ config, publicUrl }, access) => ({ id: config.id, name: config.name, access,
    dispatchUrl: publicUrl + '/v1/tasks/dispatch' });

  return {
    route(path) {
      const match = path.startsWith(prefix + '/') && pathPattern.exec(path.slice(prefix.length));
      return match ? workflows.get(match[1])?.handler : undefined;
    },
    list(user, isOwner) {
      const visible = [];
      for (const workflow of workflows.values()) {
        const access = isOwner ? 'owner' : workflow.handler.workflowAccess(user);
        if (access) visible.push(summary(workflow, access));
      }
      return visible;
    },
    devicesFor(user) {
      return Array.from(workflows.values()).flatMap(workflow => workflow.handler.accountDeviceIds(user)
        .map(deviceId => ({ deviceId, dispatchUrl: workflow.publicUrl + '/v1/tasks/dispatch' })));
    },
    save(id, body) {
      const config = parseWorkflow(body);
      if (!config) return { error: 'invalidWorkflow', status: 400 };
      const existing = id && workflows.get(id);
      if (id && !existing) return { error: 'workflowNotFound', status: 404 };
      const nextConfig = { ...config, id: id || randomUUID(),
        webhookKey: body.webhookKey === undefined && existing ? existing.config.webhookKey : config.webhookKey };
      const next = existing || build(nextConfig);
      const rows = Array.from(workflows.values(), item => item.config).filter(row => row.id !== nextConfig.id);
      const temporary = catalogPath + '.tmp';
      writeFileSync(temporary, JSON.stringify([...rows, nextConfig]), { mode: 0o600, flush: true });
      renameSync(temporary, catalogPath);
      if (existing) Object.assign(existing.config, nextConfig);
      else workflows.set(nextConfig.id, next);
      return { workflow: summary(next, 'owner') };
    },
  };
}

module.exports = { createWorkflowCatalog };
