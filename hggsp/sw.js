var CACHE = 'hggsp-v24';
var PREFIXE = 'hggsp-';   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = [/* compte */ '../commun/compte/compte.js?v=749b491d', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, './', 'index.html', 'manifest.json', 'icon-192.png', 'icon-512.png', 'assistant.js?v=10', /* par-coeur */ './par-coeur.js?v=4277ec38', './par-coeur-data.js?v=bcd3490b'];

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
  var isPage = e.request.mode === 'navigate' ||
    url.pathname.endsWith('/') || url.pathname.endsWith('.html');

  if (isPage) {
    /* Réseau d'abord, cache en secours (hors ligne). La page d'accueil sous 'index.html' ; une vidéo (serie/*.html,
       montée en iframe : c'est une navigation) sous sa propre adresse, jamais sous celle de l'accueil */
    var accueil = url.pathname.endsWith('/') || url.pathname.endsWith('/index.html');
    var cle = accueil ? 'index.html' : url.origin + url.pathname;
    e.respondWith(
      fetch(e.request.url, { cache: "no-cache", credentials: "same-origin" }).then(function (r) {
        var copia = r.clone();
        caches.open(CACHE).then(function (c) { c.put(cle, copia); });
        return r;
      }).catch(function () {
        return caches.match(cle, { ignoreSearch: true }).then(function (m) {
          return m || caches.match('index.html');
        });
      })
    );
  } else {
    /* Cache d'abord, réseau en secours */
    e.respondWith(
      caches.match(e.request).then(function (m) {
        return m || fetch(e.request).then(function (r) {
          var copia = r.clone();
          caches.open(CACHE).then(function (c) { c.put(e.request, copia); });
          return r;
        });
      })
    );
  }
});
