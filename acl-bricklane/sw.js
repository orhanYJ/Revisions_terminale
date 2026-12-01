const CACHE = 'acl-bricklane-v17';
const PREFIXE = 'acl-bricklane-';   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const ASSETS = [/* compte */ '../commun/compte/compte.js?v=3fbfdd52', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, './', './index.html', './manifest.json', './icon-192.png', './icon-512.png', /* par-coeur */ './par-coeur.js?v=efece986', './par-coeur-data.js?v=82686d71'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(
    ks.filter(k => k !== CACHE && k.indexOf(PREFIXE) === 0).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(e.request.url).hostname)) return;   /* compte : services Google, jamais en cache */
  e.respondWith(
    fetch(e.request).then(r => {
      const copy = r.clone();
      caches.open(CACHE).then(c => c.put(e.request, copy));
      return r;
    }).catch(() => caches.match(e.request).then(r => r || caches.match('./index.html')))
  );
});
