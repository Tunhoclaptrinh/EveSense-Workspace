/* eslint-env node */
const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const files = {
  '/dashboard': ['index.html', 'text/html; charset=utf-8'],
  '/dashboard.js': ['dashboard.js', 'text/javascript; charset=utf-8'],
  '/dashboard.css': ['dashboard.css', 'text/css; charset=utf-8'],
};

function serveDashboard(req, res, prefix = '', preview = false) {
  if (req.method !== 'GET') return false;
  const pathname = req.url.split('?')[0];
  if (prefix && !pathname.startsWith(prefix + '/')) return false;
  const file = files[pathname.slice(prefix.length).replace(/\/$/, '')];
  if (!Array.isArray(file)) return false;
  if (pathname.endsWith('/dashboard/')) {
    res.writeHead(308, { Location: prefix + '/dashboard' });
    res.end();
    return true;
  }
  const html = file[0] === 'index.html';
  const content = readFileSync(join(__dirname, 'dashboard', file[0]), 'utf8');
  res.writeHead(200, {
    'Content-Type': file[1],
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff',
    'Referrer-Policy': 'no-referrer',
    'Content-Security-Policy': "default-src 'none'; script-src 'self'; style-src 'self'; img-src data:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
  });
  res.end(html ? content.replace('data-mode="live"', preview ? 'data-mode="preview"' : 'data-mode="live"') : content);
  return true;
}

module.exports = { serveDashboard };
