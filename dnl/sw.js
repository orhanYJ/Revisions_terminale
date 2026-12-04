/* Service worker — DNL Histoire-Géo Terminale BFI
   Stratégie : réseau d'abord pour la page (mises à jour immédiates),
   repli cache hors ligne. Assets : cache d'abord. */
const CACHE = "dnl-v119-videos";
const PREFIXE = "dnl-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const ASSETS = [/* compte */ '../commun/compte/compte.js?v=749b491d', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, "./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", /* par-coeur */ './par-coeur.js?v=769dfc6d', './par-coeur-data.js?v=7dd5616d'];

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
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(req.url).hostname)) return;   /* compte : services Google, jamais en cache */
  const url = new URL(req.url);
  // voix des vidéos de chapitre : lues par plages, le navigateur les gère seul
  if (url.pathname.indexOf("/serie/") >= 0 && url.pathname.endsWith(".mp3")) return;
  const isPdf = url.pathname.endsWith(".pdf");
  const isCarte = (url.pathname.indexOf("/cartes/") >= 0 || url.pathname.indexOf("/serie/") >= 0) && url.pathname.endsWith(".html");
  const isPage = !isPdf && !isCarte && (req.mode === "navigate" || url.pathname.endsWith("/") || url.pathname.endsWith("index.html"));
  if (isCarte) {
    // carte animée ou vidéo de chapitre ouverte dans une iframe : c'est une navigation, mais elle a sa propre clé de cache
    // (ne jamais la ranger sous "./", elle remplacerait la page d'accueil)
    const cle = url.origin + url.pathname;
    e.respondWith(
      fetch(cle, { cache: "no-cache" })
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(cle, copy));
          return res;
        })
        .catch(() => caches.match(cle))
    );
  } else if (isPdf) {
    // fiches imprimables : réseau d'abord (une fiche régénérée s'affiche tout de suite), copie pour le hors-ligne
    e.respondWith(
      fetch(req.url, { cache: "no-cache" })
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy));
          return res;
        })
        .catch(() => caches.match(req))
    );
  } else if (isPage) {
    // « no-cache » : toujours revalider auprès du serveur, sans réutiliser la copie
    // que le navigateur garde 10 minutes (GitHub Pages envoie max-age=600)
    e.respondWith(
      fetch(req.url, { cache: "no-cache", credentials: "same-origin" })
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put("./", copy));
          return res;
        })
        .catch(() => caches.match("./"))
    );
  } else {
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
