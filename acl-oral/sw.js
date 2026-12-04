// Network-first for pages, cache-first for static assets.
// The page must never go stale: a published change has to appear on next load.
const CACHE = 'acloral-v37';
const PREFIXE = 'acloral-';   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const ASSETS = [/* compte */ '../commun/compte/compte.js?v=749b491d', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, './', './index.html', './manifest.json', './icon-192.png', './icon-512.png', /* par-coeur */ './par-coeur.js?v=5e7b3187', './par-coeur-data.js?v=7948a3d7'];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE)
      .then(c => c.addAll(ASSETS))
      .catch(() => null)
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE && k.indexOf(PREFIXE) === 0).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

function isPage(req) {
  return req.mode === 'navigate' ||
         (req.headers.get('accept') || '').includes('text/html');
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(req.url).hostname)) return;   /* compte : services Google, jamais en cache */

  // Pages: network first, cache only as an offline fallback.
  if (isPage(req)) {
    e.respondWith(
      fetch(req)
        .then(res => {
          if (res && res.status === 200) {
            const copy = res.clone();
            caches.open(CACHE).then(c => c.put('./index.html', copy));
          }
          return res;
        })
        .catch(() => caches.match('./index.html').then(hit => hit || caches.match('./')))
    );
    return;
  }

  // Everything else: cache first, refreshed in the background.
  e.respondWith(
    caches.match(req).then(hit => hit || fetch(req).then(res => {
      if (res && res.status === 200 && res.type === 'basic') {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(req, copy));
      }
      return res;
    }))
  );
});
