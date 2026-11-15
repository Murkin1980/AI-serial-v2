const TEAM = 'winter-silence-e8b7.cloudflareaccess.com';
const OWNER = 'muriktl@gmail.com';
const POLICY = 'd93d489f-b277-47ec-96ad-0d722520bccd';
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
let keyCache = { keys: [], until: 0 };

function json(value, status = 200) {
  return new Response(JSON.stringify(value), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' } });
}
function decode(s) {
  const normalized = s.replace(/-/g, '+').replace(/_/g, '/');
  return Uint8Array.from(atob(normalized.padEnd(Math.ceil(normalized.length / 4) * 4, '=')), c => c.charCodeAt(0));
}
async function identity(request, aud) {
  const token = request.headers.get('Cf-Access-Jwt-Assertion');
  if (!token || !aud) return null;
  const parts = token.split('.');
  if (parts.length !== 3) return null;
  let header, claims;
  try { header = JSON.parse(new TextDecoder().decode(decode(parts[0]))); claims = JSON.parse(new TextDecoder().decode(decode(parts[1]))); }
  catch { return null; }
  if (header.alg !== 'RS256' || !Array.isArray(claims.aud) || !claims.aud.includes(aud) ||
      claims.iss !== 'https://' + TEAM || claims.exp <= Date.now() / 1000 ||
      (claims.nbf && claims.nbf > Date.now() / 1000)) return null;
  if (keyCache.until < Date.now()) {
    const response = await fetch('https://' + TEAM + '/cdn-cgi/access/certs');
    if (!response.ok) return null;
    keyCache = { keys: (await response.json()).keys || [], until: Date.now() + 300000 };
  }
  const jwk = keyCache.keys.find(k => k.kid === header.kid);
  if (!jwk) return null;
  try {
    const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
    const valid = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, decode(parts[2]), new TextEncoder().encode(parts[0] + '.' + parts[1]));
    return valid && typeof claims.email === 'string' ? claims.email.toLowerCase() : null;
  } catch { return null; }
}
async function policy(env) {
  if (!env.CF_ACCESS_POLICY_TOKEN || !env.CF_ACCOUNT_ID) throw Error('Admin API is not configured');
  const url = 'https://api.cloudflare.com/client/v4/accounts/' + env.CF_ACCOUNT_ID + '/access/policies/' + POLICY;
  const headers = { Authorization: 'Bearer ' + env.CF_ACCESS_POLICY_TOKEN, 'Content-Type': 'application/json' };
  const response = await fetch(url, { headers });
  const data = await response.json();
  if (!response.ok || !data.success || data.result.id !== POLICY) throw Error('Could not read access policy');
  return { url, headers, value: data.result };
}
function addresses(value) {
  if (value.decision !== 'allow' || !Array.isArray(value.include) ||
      value.include.some(x => !x.email || Object.keys(x).length !== 1 || !EMAIL.test(x.email.email))) {
    throw Error('Unexpected policy shape; refusing to change it');
  }
  return [...new Set(value.include.map(x => x.email.email.toLowerCase()))];
}
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    let email;
    try { email = await identity(request, env.ACCESS_AUD); }
    catch { return json({ error: 'Authentication unavailable' }, 503); }
    if (!email) return json({ error: 'Google sign-in required' }, 401);
    if (url.pathname !== '/api/access') return env.ASSETS.fetch(request);
    if (email !== OWNER) return json({ error: 'Owner access required' }, 403);
    if (!['GET', 'POST', 'DELETE'].includes(request.method)) return json({ error: 'Method not allowed' }, 405);
    if (request.method !== 'GET' &&
      (request.headers.get('Origin') !== 'https://studio.salamat-mebel.kz' ||
       !request.headers.get('Content-Type')?.startsWith('application/json'))) {
      return json({ error: 'Invalid request origin or content type' }, 403);
    }
    try {
      const { url: endpoint, headers, value } = await policy(env);
      const current = addresses(value);
      if (request.method === 'GET') return json({ owner: OWNER, emails: current.sort() });
      const input = await request.json();
      const target = typeof input.email === 'string' ? input.email.trim().toLowerCase() : '';
      if (!EMAIL.test(target) || target.length > 254) return json({ error: 'Invalid email' }, 400);
      if (target === OWNER && request.method === 'DELETE') return json({ error: 'Owner cannot be removed' }, 400);
      let next;
      if (request.method === 'POST') next = [...new Set([...current, target])];
      else next = current.filter(x => x !== target);
      if (next.length > 100) return json({ error: 'Email list limit reached' }, 400);
      if (next.length === current.length && next.every(x => current.includes(x))) return json({ owner: OWNER, emails: current.sort() });
      const updated = await fetch(endpoint, { method: 'PUT', headers, body: JSON.stringify({
        name: value.name, decision: 'allow', include: next.map(x => ({ email: { email: x } })),
        session_duration: value.session_duration || '24h'
      }) });
      const result = await updated.json();
      if (!updated.ok || !result.success || result.result.id !== POLICY) throw Error('Could not update access policy');
      return json({ owner: OWNER, emails: addresses(result.result).sort() });
    } catch (err) {
      return json({ error: err.message || 'Access management unavailable' }, 503);
    }
  }
};
