/* Keeps the page available without a network connection. Network first, cached copy as fallback. */
const CACHE = 'ewj-v4';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-180.png', './icon-512.png', './dog.jpg'];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const rq = e.request;
  if (rq.method !== 'GET' || new URL(rq.url).origin !== self.location.origin) return;
  e.respondWith(fetch(rq).then((rs) => { if (rs && rs.ok) { const copy = rs.clone(); caches.open(CACHE).then((c) => c.put(rq, copy)); } return rs; }).catch(() => caches.match(rq, { ignoreSearch: true }).then((m) => m || caches.match('./index.html'))));
});
