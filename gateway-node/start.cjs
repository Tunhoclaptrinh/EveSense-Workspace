/* eslint-env node */
const http = require('node:http');
const https = require('node:https');
const { readFileSync, mkdirSync } = require('node:fs');
const { resolve, join } = require('node:path');
const { createGateway } = require('./gateway.cjs');
const { serveDashboard } = require('./dashboard.cjs');

const env = process.env;
const data = resolve(env.GATEWAY_DATA_DIR || join(__dirname, 'data'));
const port = Number(env.PORT || 4000);
if (process.argv.includes('--preview')) {
  http.createServer((req, res) => {
    if (serveDashboard(req, res, '', true)) return;
    res.writeHead(404);
    res.end();
  }).listen(port, '127.0.0.1', () => console.log('EveSense dashboard preview: http://127.0.0.1:' + port + '/dashboard'));
} else {
  startGateway();
}

function startGateway() {
  const directTls = Boolean(env.GATEWAY_TLS_CERT && env.GATEWAY_TLS_KEY);
  const google = { clientId: env.GOOGLE_OAUTH_CLIENT_ID, clientSecret: env.GOOGLE_OAUTH_CLIENT_SECRET,
    ownerEmail: env.GATEWAY_OWNER_EMAIL };
  if (!directTls && (env.GATEWAY_TLS_CERT || env.GATEWAY_TLS_KEY)) throw new Error('Set both TLS files');
  mkdirSync(data, { recursive: true, mode: 0o700 });
  const handler = createGateway({
    publicUrl: env.GATEWAY_PUBLIC_URL,
    webhookUrl: env.DEFAULT_FORWARD_WEBHOOK,
    webhookKey: env.MAKE_API_KEY,
    label: env.GATEWAY_NAME || 'EveSense Gateway',
    statePath: join(data, 'devices.json'),
    workflowsEnabled: true,
    accountPeers: env.GATEWAY_ACCOUNT_PEERS?.split(',').map(value => value.trim()).filter(Boolean),
    accountIssuer: env.GATEWAY_ACCOUNT_ISSUER?.trim(),
    google,
    dashboardAdminKey: env.GATEWAY_ADMIN_TOKEN,
    firebase: { apiKey: env.FIREBASE_AUTH_API_KEY, projectId: env.FIREBASE_AUTH_PROJECT_ID },
  });
  const server = directTls
    ? https.createServer({ cert: readFileSync(env.GATEWAY_TLS_CERT), key: readFileSync(env.GATEWAY_TLS_KEY) }, handler)
    : http.createServer(handler);
  server.requestTimeout = 20_000;
  server.listen(port, directTls ? (env.GATEWAY_HOST || '0.0.0.0') : '127.0.0.1', () => {
    console.log('EveSense Gateway listening on port ' + port);
  });
}
