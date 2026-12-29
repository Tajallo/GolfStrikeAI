// Uso sin conexión. La app se pide siempre a la red primero, para que una versión nueva llegue sola;
// las librerías (con versión fija) y la tipografía se guardan la primera vez que se usan.
const APP = 'golfstrike-app-v1', LIBS = 'golfstrike-libs-v1';
const SHELL = ['./', 'index.html', 'landing.html', 'manifest.webmanifest', 'icons/icon-180.png'];
const HOSTS = ['cdn.jsdelivr.net', 'fonts.googleapis.com', 'fonts.gstatic.com'];

self.addEventListener('install', e => e.waitUntil(caches.open(APP).then(c => c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('golfstrike-') && k !== APP && k !== LIBS).map(k => caches.delete(k)))).then(() => self.clients.claim())
));

async function networkFirst(req) {
  const cache = await caches.open(APP), net = fetch(req, { cache: 'no-cache' }).then(r => { if (r.ok) cache.put(req, r.clone()); return r; });
  net.catch(() => {});
  try {
    // con mala cobertura no se espera más de 4 s si hay copia guardada
    return await Promise.race([net, new Promise((_, no) => setTimeout(() => no(Error('lento')), 4000))]);
  } catch (err) {
    return (await cache.match(req, { ignoreSearch: true })) || net;
  }
}
async function cacheFirst(req) {
  const cache = await caches.open(LIBS), hit = await cache.match(req.url);
  if (hit) return hit;
  const r = await fetch(req.url, { mode: 'cors', credentials: 'omit' });
  if (r.ok) await cache.put(req.url, r.clone());
  return r;
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || e.request.headers.has('range')) return;
  if (HOSTS.includes(u.hostname)) e.respondWith(cacheFirst(e.request));
  else if (u.origin === location.origin && !/\.(mp4|mov)$/i.test(u.pathname)) e.respondWith(networkFirst(e.request));
});
