var CACHE = "pouls-8bc178c7";
var PREFIXE = "pouls-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "assistant.js?v=11", "polices/fraunces-600-italic.woff2", "polices/fraunces-600.woff2", "polices/fraunces-700.woff2", "polices/lilita-one.woff2", "polices/nunito-600.woff2", "polices/nunito-800.woff2", "polices/nunito-900.woff2", "lecons/bc1.json?v=d1017129d6", "lecons/bc2.json?v=72b60850f8", "lecons/bc3.json?v=418bc44606", "lecons/bc4.json?v=0a20f6bd8c", "lecons/bc5.json?v=aa54a74f01", "lecons/bio1.json?v=ee4630313d", "lecons/bio2.json?v=97b23982ea", "lecons/bio3.json?v=77d097eabd", "lecons/bio4.json?v=af7b43e4c0", "lecons/bio5.json?v=b0f98243e9", "lecons/ana1.json?v=ab26334b1f", "lecons/ana2.json?v=8d7121a322", "lecons/ana3.json?v=0befd427e4", "lecons/ana4.json?v=5c9db6d602", "lecons/ana5.json?v=7b80ea05e4", "lecons/chim1.json?v=c5e29b9b33", "lecons/chim2.json?v=7c2f7b1984", "lecons/chim3.json?v=e54ecec444", "lecons/chim4.json?v=c193588840", "lecons/chim5.json?v=8ff642c6ca", "lecons/recherche.json?v=a59bcb9f36", "lecons/lexique.json?v=a978fe51b0", "img/ana1-echo-calcul.webp", "img/ana1-scanner-plans.webp", "img/ana2-genou-enfant.webp", "img/ana2-osteons.webp", "img/ana3-cordages.webp", "img/ana3-coronarographie.webp", "img/ana4-alveoles.webp", "img/ana4-pneumothorax.webp", "img/ana5-glomerule.webp", "img/ana5-urographie.webp", "img/bc1-hes-foie.webp", "img/bc1-immunofluo.webp", "img/bc1-met-pancreas.webp", "img/bc2-echinocytes.webp", "img/bc3-golgi.webp", "img/bc4-bordure-brosse.webp", "img/bc4-cils-meb.webp", "img/bc5-mitochondrie-met.webp", "img/bio1-cristal-glycine.webp", "img/bio1-drepanocytes.webp", "img/bio2-amylose.webp", "img/bio2-myoglobine.webp", "img/bio2-sds-page.webp", "img/bio3-amidon.webp", "img/chim1-scinti-thyroide.webp", "img/chim1-tep-fdg.webp", "img/chim2-flocons.webp", "img/chim2-halite.webp", "img/chim4-polarimetre.webp"];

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

