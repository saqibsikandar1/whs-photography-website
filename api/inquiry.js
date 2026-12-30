/* Relays the inquiry form to FormSubmit. Their domain was put on "client hold" by its registrar
   (2026-12-30), so its name often doesn't resolve; we fall back to the server's known address. */
const https = require('node:https');
const dns = require('node:dns');
const HOST = 'formsubmit.co', FALLBACK = '104.21.1.51', STUDIO = 'wajahearts@gmail.com';
const FIELDS = ['_subject', '_honey', 'name', 'email', 'phone', 'wedding date', 'venue', 'service', 'package', 'message'];

const lookup = (host, opts, cb) => dns.lookup(host, { ...opts, family: 4 }, (err, addr, fam) => {
  if (!err) return cb(null, addr, fam);
  return opts.all ? cb(null, [{ address: FALLBACK, family: 4 }]) : cb(null, FALLBACK, 4);
});

const send = body => new Promise((resolve, reject) => {
  const req = https.request({
    host: HOST, path: `/ajax/${STUDIO}`, method: 'POST', lookup, timeout: 9000,
    headers: {
      'Content-Type': 'application/json', Accept: 'application/json', 'Content-Length': Buffer.byteLength(body),
      Origin: 'https://wajahearts.com', Referer: 'https://wajahearts.com/', 'User-Agent': 'Mozilla/5.0 (wajahearts.com inquiry form)'
    }
  }, res => {
    let out = ''; res.on('data', c => { out += c; });
    res.on('end', () => {
      try { const j = JSON.parse(out); resolve({ ok: res.statusCode === 200 && String(j.success) === 'true', message: j.message }); }
      catch { reject(new Error(`FormSubmit replied ${res.statusCode}`)); }
    });
  });
  req.on('timeout', () => req.destroy(new Error('timeout'))); req.on('error', reject);
  req.end(body);
});

module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ success: false });
  const data = { _template: 'table' };
  for (const f of FIELDS) data[f] = String((req.body || {})[f] || '').slice(0, 5000);
  if (!data.name || !/^\S+@\S+\.\S+$/.test(data.email)) return res.status(400).json({ success: false, message: 'Name and email are required' });
  if (data._honey) return res.status(200).json({ success: true });
  try {
    const out = await send(JSON.stringify(data));
    res.status(out.ok ? 200 : 502).json({ success: out.ok, message: out.message });
  } catch (err) {
    console.error('Inquiry relay failed:', err.message);
    res.status(502).json({ success: false, message: err.message });
  }
};
