// Password gate for the whole site (Vercel Routing Middleware, runs before every request).
// The client proposal at /proposals/AWIW/1/ stays open so the link sent to AWIW keeps working;
// everything else (the draft agency site, templates, other proposal versions, the Duco proposal at
// /proposals/DUCO/) asks for the password. Add a proposal to PUBLIC when its link is ready to send.
//
// Environment variables (set these in Vercel, Project Settings, Environment Variables):
//   SITE_GATE_SECRET         Required in production. Signs the sign-in cookie (HMAC-SHA256).
//                            Any long random string, for example `openssl rand -hex 32`.
//                            Without it the middleware falls back to a secret generated per
//                            instance: the gate still holds, but people sign in again more often.
//   SITE_GATE_PASSWORD_HASH  Optional. sha256('pg-site-gate:v1:' + password) in hex, which lets the
//                            password be rotated without a deploy. Falls back to the value below.
//
// The cookie holds a signed expiry, not the password hash, so knowing the hash (which is in this
// file and in the repository) is no longer enough to get in.

const env = (typeof process !== 'undefined' && process.env) || {};
const PASSWORD_HASH = env.SITE_GATE_PASSWORD_HASH || '7974bb4feeae3916a73696bf45d410b5e23b71a40e8616f3e05522c134fc67df';
// Falls back to a random secret so a missing variable can never make the cookie forgeable.
const SECRET = env.SITE_GATE_SECRET || crypto.randomUUID() + crypto.randomUUID();
const COOKIE = 'pg_site_gate';
const LOGIN_PATH = '/__site-login';
const MAX_AGE = 60 * 60 * 24 * 30; // 30 days

// Paths anyone can open without the password.
const PUBLIC = [/^\/proposals\/AWIW\/1(\/.*)?$/, /^\/favicon(-32)?\.(ico|svg|png)$/, /^\/apple-touch-icon(-precomposed)?\.png$/, /^\/robots\.txt$/, /^\/gate\/[a-z0-9-]+\.(png|svg)$/];

export const config = { matcher: '/:path*' };

// Same as next() from @vercel/functions: let the request continue to the static file.
const next = () => new Response(null, { headers: { 'x-middleware-next': '1' } });

const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');

async function sha256(text) {
  return hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));
}

// Signed session cookie: "v2.<expiry seconds>.<hmac>", so it cannot be forged from anything in this file.
async function sign(payload) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(SECRET), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode('pg-site-gate:v2:' + payload)));
}

// Compares two strings in constant time, so a wrong value cannot be guessed byte by byte.
function sameString(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

async function makeCookieValue() {
  const expiry = String(Math.floor(Date.now() / 1000) + MAX_AGE);
  return 'v2.' + expiry + '.' + (await sign(expiry));
}

async function cookieIsValid(value) {
  const parts = String(value || '').split('.');
  if (parts.length !== 3 || parts[0] !== 'v2') return false;
  const expiry = Number(parts[1]);
  if (!Number.isFinite(expiry) || expiry * 1000 < Date.now()) return false;
  return sameString(parts[2], await sign(parts[1]));
}

function readCookie(request, name) {
  const raw = request.headers.get('cookie') || '';
  for (const part of raw.split(';')) {
    const [k, ...v] = part.trim().split('=');
    if (k === name) return decodeURIComponent(v.join('='));
  }
  return '';
}

// Only allow redirects back to a path on this site.
function safePath(p) {
  return typeof p === 'string' && p.startsWith('/') && !p.startsWith('//') && !p.startsWith('/\\') ? p : '/';
}

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);

// The Duco proposal gets its own gate: both logos and "Protected document", so the link Jason
// opens looks like part of the proposal rather than a locked agency site. The two logo files are
// in PUBLIC above, because the gate is served at every other path.
const isDuco = (p) => /^\/proposals\/DUCO(\/|$)/i.test(String(p || ''));

function loginPage(nextPath, failed) {
  const duco = isDuco(nextPath);
  const title = duco ? 'Protected document | Purple Giraffe' : 'Password required | Purple Giraffe';
  const head = duco
    ? `<div class="lockup">
<img class="pg" src="/gate/pg-logo.png" alt="Purple Giraffe" width="88" height="83">
<span class="rule" aria-hidden="true"></span>
<img class="duco" src="/gate/duco-logo.svg" alt="Duco" width="120" height="44">
</div>
<p class="kicker">Protected document</p>
<h1>Duco website proposal</h1>
<p>Prepared by Purple Giraffe. Please enter the password to continue.</p>`
    : `<p class="brand">Purple Giraffe</p>
<h1>This site is private</h1>
<p>Please enter the password to continue.</p>`;
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>${title}</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;padding:24px;background:#F4F1F6;color:#2E1A47;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.card{width:100%;max-width:400px;background:#fff;border-radius:20px;padding:36px 32px;box-shadow:0 30px 80px -40px rgba(46,26,71,.45)}
.brand{font-weight:700;font-size:15px;letter-spacing:.02em;color:#2E1A47;margin:0 0 28px}
.lockup{display:flex;align-items:center;gap:18px;margin:0 0 26px}
.lockup .pg{width:52px;height:auto;display:block}
.lockup .duco{width:112px;height:auto;display:block}
.lockup .rule{width:1px;align-self:stretch;min-height:34px;background:#E2DCE9}
.kicker{margin:0 0 10px;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#6B4E91}
h1{margin:0 0 8px;font-size:24px;line-height:1.2}p{margin:0 0 22px;color:#545454;font-size:15px;line-height:1.5}
label{display:block;font-size:13px;font-weight:600;margin:0 0 8px}
input{width:100%;font-size:16px;padding:13px 14px;border:1px solid #D9D3E0;border-radius:12px;outline:none;color:#2E1A47}
input:focus{border-color:#2E1A47;box-shadow:0 0 0 3px rgba(46,26,71,.12)}
button{width:100%;margin-top:14px;border:0;border-radius:999px;padding:14px;background:#2E1A47;color:#fff;font-size:16px;font-weight:600;cursor:pointer}
button:hover{background:#3d2660}.err{margin:12px 0 0;color:#a1281b;font-size:14px}
</style></head><body><main class="card">
${head}
<form method="post" action="${LOGIN_PATH}">
<input type="hidden" name="next" value="${esc(nextPath)}">
<label for="pw">Password</label>
<input id="pw" name="password" type="password" autocomplete="current-password" required autofocus>
${failed ? '<p class="err" role="alert">That password is not right. Please try again.</p>' : ''}
<button type="submit">Continue</button>
</form></main></body></html>`;
  return new Response(html, {
    status: 401,
    headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex, nofollow' },
  });
}

export default async function middleware(request) {
  const url = new URL(request.url);
  const path = url.pathname;

  if (PUBLIC.some((re) => re.test(path))) return next();

  // Password form submitted.
  if (path === LOGIN_PATH && request.method === 'POST') {
    let password = '';
    let nextPath = '/';
    try {
      const form = await request.formData();
      password = String(form.get('password') || '');
      nextPath = safePath(String(form.get('next') || '/'));
    } catch (e) { /* treat as a wrong password */ }
    if (sameString(await sha256('pg-site-gate:v1:' + password), PASSWORD_HASH)) {
      return new Response(null, {
        status: 303,
        headers: {
          location: nextPath,
          'set-cookie': `${COOKIE}=${await makeCookieValue()}; Path=/; Max-Age=${MAX_AGE}; HttpOnly; Secure; SameSite=Lax`,
          'cache-control': 'no-store',
        },
      });
    }
    return loginPage(nextPath, true);
  }

  if (await cookieIsValid(readCookie(request, COOKIE))) {
    if (path === LOGIN_PATH) return new Response(null, { status: 303, headers: { location: '/' } });
    return next();
  }

  return loginPage(path === LOGIN_PATH ? '/' : path + url.search, false);
}
