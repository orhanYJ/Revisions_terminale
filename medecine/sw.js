var CACHE = "pouls-6dba858c";
var PREFIXE = "pouls-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "assistant.js?v=11", "polices/archivo-latin-ext.woff2", "polices/archivo-latin.woff2", "polices/plex-mono-600.woff2", "lecons/bc1.bin?v=8131a1e390", "lecons/bc2.bin?v=c8b0dedcbc", "lecons/bc3.bin?v=8e0edc4832", "lecons/bc4.bin?v=4368c01fb3", "lecons/bc5.bin?v=2d5829264d", "lecons/bio1.bin?v=1bb7e784d3", "lecons/bio2.bin?v=2f8d8b40bc", "lecons/bio3.bin?v=c1b364ad46", "lecons/bio4.bin?v=134665e1d9", "lecons/bio5.bin?v=fad2858846", "lecons/ana1.bin?v=b2147cdeb3", "lecons/ana2.bin?v=453be6ae53", "lecons/ana3.bin?v=fad5dc120d", "lecons/ana4.bin?v=8ed2847ec9", "lecons/ana5.bin?v=5431e6342d", "lecons/chim1.bin?v=236d0635b5", "lecons/chim2.bin?v=6b0f35b5cb", "lecons/chim3.bin?v=53d80da488", "lecons/chim4.bin?v=8e361098b1", "lecons/chim5.bin?v=30cf61e8af", "lecons/recherche.bin?v=89b7cefed9", "lecons/lexique.bin?v=b8360543e6", "img/ana1-echo-calcul.webp", "img/ana1-scanner-plans.webp", "img/ana2-genou-enfant.webp", "img/ana2-osteons.webp", "img/ana3-cordages.webp", "img/ana3-coronarographie.webp", "img/ana4-alveoles.webp", "img/ana4-pneumothorax.webp", "img/ana5-glomerule.webp", "img/ana5-urographie.webp", "img/bc1-hes-foie.webp", "img/bc1-immunofluo.webp", "img/bc1-met-pancreas.webp", "img/bc2-echinocytes.webp", "img/bc3-golgi.webp", "img/bc4-bordure-brosse.webp", "img/bc4-cils-meb.webp", "img/bc5-mitochondrie-met.webp", "img/bio1-cristal-glycine.webp", "img/bio1-drepanocytes.webp", "img/bio2-amylose.webp", "img/bio2-myoglobine.webp", "img/bio2-sds-page.webp", "img/bio3-amidon.webp", "img/chim1-scinti-thyroide.webp", "img/chim1-tep-fdg.webp", "img/chim2-flocons.webp", "img/chim2-halite.webp", "img/chim4-polarimetre.webp"];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ASSETS); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== CACHE && k.indexOf(PREFIXE) === 0; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  var isPage = e.request.mode === "navigate" || e.request.destination === "document";
  if (isPage) {
    /* page : réseau d'abord, cache en secours */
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
    /* assets : cache d'abord, réseau en secours */
    e.respondWith(
      caches.match(e.request).then(function (r) {
        return r || fetch(e.request).then(function (resp) {
          var copy = resp.clone();
          caches.open(CACHE).then(function (c) { c.put(e.request, copy); });
          return resp;
        });
      })
    );
  }
});

