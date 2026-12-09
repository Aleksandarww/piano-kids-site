/* Keeps the page available without a network connection. Network first for the page's own files, cached copy as fallback; animal photos are kept after the first load. */
const CACHE = 'ewj1-v1';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-180.png', './icon-512.png', './dog.jpg'];
const PHOTOS = ['2025/08/64668a74940a25758.25612887-768x512.jpg', '2025/08/67568a4cb7aa513d4.52663954-768x512.jpg', '2026/02/903699238bb7e9b10.31797682-768x576.jpeg', '2024/10/656670007871b6e85.06741687-768x432.jpg', '2022/02/302620e9231367a27.49942830-768x512.jpeg', '2026/08/9706a8328d3bf44d0.56219221-768x512.jpg', '2026/12/9946b0f992fd41e35.09560539-768x1024.jpg', '2026/11/5586afa0bcca56f04.62714613-768x1024.jpeg', '2024/08/67366b502277ce356.99477126-768x512.jpg'].map((p) => 'https://pd.w.org/' + p);
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES).then(() => Promise.allSettled(PHOTOS.map((u) => fetch(new Request(u, { mode: 'no-cors', referrerPolicy: 'no-referrer' })).then((rs) => c.put(u, rs)))))).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.indexOf('ewj1-') === 0 && k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const rq = e.request;
  if (rq.method !== 'GET') return;
  const url = new URL(rq.url);
  if (url.hostname === 'upload.wikimedia.org') {
    e.respondWith(caches.match(rq.url).then((m) => m || fetch(rq).then((rs) => { if (rs && rs.ok) { const copy = rs.clone(); caches.open(CACHE).then((c) => c.put(rq.url, copy)); } return rs; })));
    return;
  }
  if (url.hostname === 'pd.w.org') {
    e.respondWith(caches.match(rq.url).then((m) => m || fetch(rq).then((rs) => { const copy = rs.clone(); caches.open(CACHE).then((c) => c.put(rq.url, copy)); return rs; })));
    return;
  }
  if (url.origin !== self.location.origin) return;
  if (url.searchParams.has('c')) return;
  const key = url.origin + url.pathname;
  e.respondWith(fetch(url.href, { cache: 'no-store' }).then((rs) => { if (rs && rs.ok) { const copy = rs.clone(); caches.open(CACHE).then((c) => c.put(key, copy)); } return rs; }).catch(() => caches.match(key).then((m) => m || caches.match('./index.html'))));
});
