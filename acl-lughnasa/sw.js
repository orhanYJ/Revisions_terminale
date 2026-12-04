const CACHE = 'acl-lughnasa-v34';
const PREFIXE = 'acl-lughnasa-';   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const ASSETS = [/* compte */ '../commun/compte/compte.js?v=749b491d', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, './', './index.html', './manifest.json', './icon-192.png', './icon-512.png', /* par-coeur */ './par-coeur.js?v=2349d64a', './par-coeur-data.js?v=925056bd'];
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
  const url = new URL(e.request.url);
  // vidéos résumé-analyse : les MP3 sont lus par plages (réponses 206, impossibles à mettre en cache) ; on les laisse passer
  if (url.pathname.endsWith('.mp3') || e.request.headers.has('range')) return;
  // une page serie/*.html est chargée en iframe (navigation) : elle garde sa propre adresse, jamais celle de la page d'accueil
  const page = e.request.mode === 'navigate' && !url.pathname.includes('/serie/');
  e.respondWith(
    fetch(e.request, { cache: 'no-cache' }).then(r => {
      if (r.ok && r.status === 200) {
        const copy = r.clone();
        caches.open(CACHE).then(c => c.put(e.request, copy));
      }
      return r;
    }).catch(() => caches.match(e.request).then(r => r || (page ? caches.match('./index.html') : undefined)))
  );
});
