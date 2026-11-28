/* PDF 编辑器 offline: keep the whole editor (one HTML file) on the device.
   Online: always load the newest version from the site (and keep a copy). Offline or very slow: use the copy.
   PDFs never pass through here. */
const CACHE = 'pdf-editor-v3';

/* Saving on Android: a page-made (blob:/data:) download often ends up as an empty 0 B file. The page hands the
   PDF to this worker, then opens save/<id>/<name>; the worker answers that like a real file from the site
   (Content-Disposition: attachment), which Chrome downloads properly. Kept for 5 minutes, only in memory. */
const saves = new Map();
self.addEventListener('message', e => {
  const d = e.data;
  if (d && d.type === 'save' && d.id && d.bytes) {
    saves.set(d.id, d);
    setTimeout(() => saves.delete(d.id), 300000);
    if (e.ports && e.ports[0]) e.ports[0].postMessage({ ok: true, size: d.bytes.byteLength });
  }
});
const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './icon-maskable-512.png'];

self.addEventListener('install', e => {
  // fill the cache straight from the site (not the browser's HTTP cache, which may hold an older page)
  e.waitUntil(caches.open(CACHE)
    .then(c => Promise.all(CORE.map(u => fetch(new Request(u, { cache: 'reload' })).then(r => r.ok ? c.put(u, r) : null).catch(() => null))))
    .then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('pdf-editor-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const base = new URL('./', location).pathname;
  if (url.origin !== location.origin || !url.pathname.startsWith(base)) return;
  const sv = url.pathname.slice(base.length).match(/^save\/([A-Za-z0-9]+)\//);
  if (sv) {
    const d = saves.get(sv[1]);
    if (!d) { e.respondWith(new Response('这个文件已经过期，请重新保存。', { status: 404, headers: { 'Content-Type': 'text/plain; charset=utf-8' } })); return; }
    const ascii = d.name.replace(/[^\x20-\x7e]/g, '_').replace(/["\\]/g, '_');
    e.respondWith(new Response(d.bytes, { headers: {
      'Content-Type': 'application/pdf',
      'Content-Disposition': `attachment; filename="${ascii}"; filename*=UTF-8''${encodeURIComponent(d.name)}`,
      'Content-Length': String(d.bytes.byteLength),
      'Cache-Control': 'no-store',
    } }));
    return;
  }
  const isPage = req.mode === 'navigate' || url.pathname === base || url.pathname === base + 'index.html';
  const key = isPage ? './index.html' : './' + url.pathname.slice(base.length);
  e.respondWith(caches.open(CACHE).then(async c => {
    const net = fetch(req, { cache: 'no-cache' }).then(r => { if (r && r.ok) c.put(key, r.clone()); return r; });
    const slow = new Promise(res => setTimeout(res, 8000, null));
    try {
      const r = await Promise.race([net, slow]);
      if (r) return r;
    } catch (_) { /* offline */ }
    const hit = await c.match(key, { ignoreSearch: true });
    if (hit) { e.waitUntil(net.catch(() => null)); return hit; }
    try { return await net; } catch (_) {
      return new Response('离线：这个文件还没有缓存。请联网打开一次。', { status: 503, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
    }
  }));
});
