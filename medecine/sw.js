var CACHE = "pouls-e4fbb2d4";
var PREFIXE = "pouls-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "assistant.js?v=11", "polices/archivo-latin-ext.woff2", "polices/archivo-latin.woff2", "polices/plex-mono-600.woff2", "lecons/bc1.bin?v=c4f8b9540d", "lecons/bc2.bin?v=fa1ba43da8", "lecons/bc3.bin?v=725efb2f18", "lecons/bc4.bin?v=355cbcd2c3", "lecons/bc5.bin?v=bf0f4c7329", "lecons/bio1.bin?v=07bb92189b", "lecons/bio2.bin?v=4040c2f48e", "lecons/bio3.bin?v=e1f5e4ea11", "lecons/bio4.bin?v=d423627c95", "lecons/bio5.bin?v=884d0407a0", "lecons/ana1.bin?v=77360952e6", "lecons/ana2.bin?v=0227bbe1cf", "lecons/ana3.bin?v=d10be502b6", "lecons/ana4.bin?v=ab39914b07", "lecons/ana5.bin?v=3e4e7059b6", "lecons/chim1.bin?v=8b9c716e5e", "lecons/chim2.bin?v=c0eb348d74", "lecons/chim3.bin?v=10a935116d", "lecons/chim4.bin?v=8544e7e0fd", "lecons/chim5.bin?v=bb819d5e54", "lecons/recherche.bin?v=63cf2618f7", "lecons/lexique.bin?v=54f302026a", "img/ana1-echo-calcul.webp", "img/ana1-scanner-plans.webp", "img/ana2-genou-enfant.webp", "img/ana2-osteons.webp", "img/ana3-cordages.webp", "img/ana3-coronarographie.webp", "img/ana4-alveoles.webp", "img/ana4-pneumothorax.webp", "img/ana5-glomerule.webp", "img/ana5-urographie.webp", "img/bc1-hes-foie.webp", "img/bc1-immunofluo.webp", "img/bc1-met-pancreas.webp", "img/bc2-echinocytes.webp", "img/bc3-golgi.webp", "img/bc4-bordure-brosse.webp", "img/bc4-cils-meb.webp", "img/bc5-mitochondrie-met.webp", "img/bio1-cristal-glycine.webp", "img/bio1-drepanocytes.webp", "img/bio2-amylose.webp", "img/bio2-myoglobine.webp", "img/bio2-sds-page.webp", "img/bio3-amidon.webp", "img/chim1-scinti-thyroide.webp", "img/chim1-tep-fdg.webp", "img/chim2-flocons.webp", "img/chim2-halite.webp", "img/chim4-polarimetre.webp"];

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

