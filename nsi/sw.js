var CACHE = 'nsi-v19';
var PREFIXE = 'nsi-';   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = [/* compte */ '../commun/compte/compte.js?v=749b491d', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, './', 'index.html', 'manifest.json', 'icon-192.png', 'icon-512.png', 'assistant.js?v=10', /* par-coeur */ './par-coeur.js?v=3492598d', './par-coeur-data.js?v=e8ac2b85'];

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ASSETS); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== CACHE && k.indexOf(PREFIXE) === 0; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET') return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(e.request.url).hostname)) return;   /* compte : services Google, jamais en cache */
  var url = new URL(e.request.url);
  /* Vidéos des chapitres (serie/) : le son est lu par plages, le service worker le laisse passer */
  if (url.pathname.endsWith('.mp3')) return;
  /* Une vidéo (serie/*.html, montée en iframe : c'est une navigation) se range sous sa propre adresse, jamais sous la page d'accueil */
  var serie = url.pathname.indexOf('/serie/') >= 0 && url.pathname.endsWith('.html');
  var isPage = serie || e.request.mode === 'navigate' ||
    url.pathname.endsWith('/') || url.pathname.endsWith('index.html');
  var cle = serie ? url.origin + url.pathname : e.request;

  if (isPage) {
    /* Réseau d'abord (sans la copie de 10 min du navigateur), cache en secours (hors ligne) */
    e.respondWith(
      fetch(serie ? e.request.url : e.request, { cache: 'no-cache' }).then(function (r) {
        var copie = r.clone();
        caches.open(CACHE).then(function (c) { c.put(cle, copie); });
        return r;
      }).catch(function () {
        return caches.match(cle, { ignoreSearch: serie }).then(function (m) {
          return m || (serie ? Response.error() : caches.match('./'));
        });
      })
    );
  } else {
    /* Cache d'abord, réseau en secours */
    e.respondWith(
      caches.match(e.request).then(function (m) {
        return m || fetch(e.request).then(function (r) {
          if (r.ok && url.origin === location.origin) {
            var copie = r.clone();
            caches.open(CACHE).then(function (c) { c.put(e.request, copie); });
          }
          return r;
        });
      })
    );
  }
});
