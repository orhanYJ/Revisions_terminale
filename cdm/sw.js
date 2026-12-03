/* Service worker — CDM Terminale
   Stratégie : réseau d'abord pour la page (mises à jour immédiates),
   repli cache hors ligne. Assets : cache d'abord. */
const CACHE = "cdm-v12";
const PREFIXE = "cdm-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const ASSETS = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(ASSETS)));
  self.skipWaiting();
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE && k.indexOf(PREFIXE) === 0).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const isPage = req.mode === "navigate" || req.url.endsWith("/") || req.url.endsWith("index.html");
  if (isPage) {
    // réseau d'abord : la nouvelle version arrive dès qu'il y a du réseau
    e.respondWith(
      fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put("./", copy));
          return res;
        })
        .catch(() => caches.match("./"))
    );
  } else {
    // assets : cache d'abord, complété au fil de l'eau
    e.respondWith(
      caches.match(req).then(
        (hit) =>
          hit ||
          fetch(req).then((res) => {
            const copy = res.clone();
            caches.open(CACHE).then((c) => c.put(req, copy));
            return res;
          })
      )
    );
  }
});
