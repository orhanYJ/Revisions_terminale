// Service worker — L'Index raisonné (PWA)
// Stratégie : réseau d'abord pour la page (HTML), cache d'abord pour les assets.
const CACHE = "philo-v84";
const PREFIXE = "philo-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const CORE = [/* compte */ '../commun/compte/compte.js?v=749b491d', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, 
  "./",
  "./index.html",
  "./manifest.json",
  "./icon-192.png",
  "./icon-512.png"
, /* par-coeur */ './par-coeur.js?v=7ba5e92c', './par-coeur-data.js?v=ef456e18'];

// Installation : pré-cache des ressources de base.
self.addEventListener("install", function (event) {
  event.waitUntil(
    caches.open(CACHE).then(function (cache) {
      return cache.addAll(CORE);
    }).then(function () {
      return self.skipWaiting();
    })
  );
});

// Activation : nettoyage des anciens caches.
self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(
        keys.filter(function (k) { return k !== CACHE && k.indexOf(PREFIXE) === 0; })
            .map(function (k) { return caches.delete(k); })
      );
    }).then(function () {
      return self.clients.claim();
    })
  );
});

// Requêtes : on ne gère que le même origine et le GET.
self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.method !== "GET") return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(req.url).hostname)) return;   /* compte : services Google, jamais en cache */

  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // laisser passer les polices Google, etc.
  // séries vidéo : le son est lu par plages (Range), le navigateur s'en charge seul
  if (/\.mp3$/.test(url.pathname)) return;
  // pages des épisodes (iframe) : réseau d'abord, rangées sous leur propre adresse
  if (/\/serie\/[^/]+\.html$/.test(url.pathname)) {
    event.respondWith(
      fetch(req.url, { cache: "no-cache" }).then(function (res) {
        var copy = res.clone();
        caches.open(CACHE).then(function (c) { c.put(url.pathname, copy); });
        return res;
      }).catch(function () { return caches.match(url.pathname); })
    );
    return;
  }

  var isDoc = req.mode === "navigate" ||
              (req.headers.get("accept") || "").indexOf("text/html") !== -1;

  if (isDoc) {
    // Réseau d'abord pour la page : contenu à jour, repli sur le cache hors ligne.
    event.respondWith(
      fetch(req).then(function (res) {
        var copy = res.clone();
        caches.open(CACHE).then(function (c) { c.put("./index.html", copy); });
        return res;
      }).catch(function () {
        return caches.match(req).then(function (m) {
          return m || caches.match("./index.html");
        });
      })
    );
  } else {
    // Cache d'abord pour les assets : rapide et disponible hors ligne.
    event.respondWith(
      caches.match(req).then(function (cached) {
        return cached || fetch(req).then(function (res) {
          var copy = res.clone();
          caches.open(CACHE).then(function (c) { c.put(req, copy); });
          return res;
        });
      })
    );
  }
});
