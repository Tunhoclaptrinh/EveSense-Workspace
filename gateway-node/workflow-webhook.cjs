/* eslint-env node */
const { request } = require('node:https');
const { lookup } = require('node:dns');
const { BlockList } = require('node:net');

const reserved = new BlockList();
for (const [address, bits] of [
  ['0.0.0.0', 8], ['10.0.0.0', 8], ['100.64.0.0', 10], ['127.0.0.0', 8], ['169.254.0.0', 16],
  ['172.16.0.0', 12], ['192.0.0.0', 24], ['192.0.2.0', 24], ['192.88.99.0', 24], ['192.168.0.0', 16],
  ['198.18.0.0', 15], ['198.51.100.0', 24], ['203.0.113.0', 24], ['224.0.0.0', 3],
]) reserved.addSubnet(address, bits, 'ipv4');
for (const [address, bits] of [['2001::', 23], ['2001:db8::', 32], ['2002::', 16], ['3fff::', 20]]) {
  reserved.addSubnet(address, bits, 'ipv6');
}
const globalV6 = new BlockList();
globalV6.addSubnet('2000::', 3, 'ipv6');

function publicLookup(host, options, callback) {
  lookup(host, { all: true }, (error, addresses) => {
    if (error) return callback(error);
    const publicAddresses = addresses.filter(({ address, family }) => {
      if (family === 4) return !reserved.check(address, 'ipv4');
      return family === 6 && globalV6.check(address, 'ipv6') && !reserved.check(address, 'ipv6');
    });
    const selected = publicAddresses.filter(item => !options.family || item.family === options.family);
    if (!selected.length || publicAddresses.length !== addresses.length) return callback(new Error('Webhook must resolve to public IPs'));
    return options.all ? callback(null, selected) : callback(null, selected[0].address, selected[0].family);
  });
}

// Pass DNS results directly to the TLS connection so a second lookup cannot change the target.
function sendWorkflowWebhook(url, { headers, body, signal }) {
  return new Promise((resolve, reject) => {
    const outgoing = request(url, { method: 'POST', headers, signal, agent: false, lookup: publicLookup }, response => {
      const status = response.statusCode;
      if (status < 200 || status >= 300) {
        response.destroy();
        resolve({ ok: false, status });
        return;
      }
      const buffers = [];
      let bytes = 0;
      response.on('data', chunk => {
        bytes += chunk.length;
        if (bytes > 4 * 1024 * 1024) response.destroy(new Error('Webhook response too large'));
        else buffers.push(chunk);
      });
      response.on('error', reject);
      response.on('end', () => resolve({ ok: true, status, text: async () => Buffer.concat(buffers).toString('utf8') }));
    });
    outgoing.on('error', reject);
    outgoing.end(body);
  });
}

module.exports = { sendWorkflowWebhook };
