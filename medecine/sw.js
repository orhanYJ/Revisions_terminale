var CACHE = "pouls-0e7a3438";
var ASSETS = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "assistant.js?v=11", "polices/fraunces-600-italic.woff2", "polices/fraunces-600.woff2", "polices/fraunces-700.woff2", "polices/lilita-one.woff2", "polices/nunito-600.woff2", "polices/nunito-800.woff2", "polices/nunito-900.woff2", "lecons/bc1.json?v=77e847cfbf", "lecons/bc2.json?v=40ca7a3829", "lecons/bc3.json?v=8be0521bcf", "lecons/bc4.json?v=4dc8cf9550", "lecons/bc5.json?v=e2e2a10f13", "lecons/bio1.json?v=77d95831b8", "lecons/bio2.json?v=98f3e34c37", "lecons/bio3.json?v=5d60cea5e7", "lecons/bio4.json?v=b2eb6e2451", "lecons/bio5.json?v=2f9d335d40", "lecons/ana1.json?v=fe2b74d9b7", "lecons/ana2.json?v=f81d25a712", "lecons/ana3.json?v=0befd427e4", "lecons/ana4.json?v=8030ee2620", "lecons/ana5.json?v=b21dd93a24", "img/ana3-cordages.webp", "img/ana3-coronarographie.webp"];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ASSETS); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== CACHE; })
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

