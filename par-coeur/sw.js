/* Par cœur — service worker de l'appli à part (écrit par outils/par-coeur/appli.py depuis outils/par-coeur/appli/sw.js).
   Page : réseau d'abord (une nouvelle version arrive dès le prochain lancement), cache en secours.
   Le reste : cache d'abord. Les cartes de chaque matière (../<site>/par-coeur-data.js?v=…, adresse versionnée) et les
   polices des sites ne sont pas précachées : elles entrent dans le cache la première fois que la matière est choisie. */
var CACHE = "par-coeur-v2";
var PREFIXE = "par-coeur-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = [/* compte */ '../commun/compte/compte.js?v=3fbfdd52', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, "./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "par-coeur.js?v=fd0f8691", "polices/bricolage-grotesque-latin-600-normal.woff2", "polices/bricolage-grotesque-latin-800-normal.woff2", "polices/figtree-latin-400-italic.woff2", "polices/figtree-latin-400-normal.woff2", "polices/figtree-latin-600-normal.woff2", "polices/figtree-latin-800-normal.woff2"];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ASSETS); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== CACHE && k.indexOf(PREFIXE) === 0 && k.indexOf("par-coeur-") === 0; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(e.request.url).hostname)) return;   /* compte : services Google, jamais en cache */
  if (new URL(e.request.url).origin !== location.origin) return;
  var isPage = e.request.mode === "navigate" || e.request.destination === "document";
  if (isPage) {
    e.respondWith(
      fetch(e.request.url, { cache: "no-cache" }).then(function (r) {
        var copy = r.clone();
        caches.open(CACHE).then(function (c) { c.put("./", copy); });
        return r;
      }).catch(function () {
        return caches.match("./").then(function (r) { return r || caches.match("index.html"); });
      })
    );
  } else {
    e.respondWith(
      caches.match(e.request).then(function (r) {
        return r || fetch(e.request).then(function (resp) {
          if (resp.ok) { var copy = resp.clone(); caches.open(CACHE).then(function (c) { c.put(e.request, copy); }); }
          return resp;
        });
      })
    );
  }
});
