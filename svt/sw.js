/* Service worker — SVT Terminale
   Stratégie : réseau d'abord pour les pages (mises à jour immédiates),
   repli cache hors ligne. Assets : cache d'abord.
   Les animations (anim/*.html) sont des pages à part : elles ont leur propre
   entrée de cache, pour ne jamais écraser la page d'accueil. Même chose pour les
   vidéos des chapitres (serie/*.html) ; leurs MP3 passent par le réseau. */
const CACHE = "svt-v50";
const PREFIXE = "svt-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const ANIMS = ["mitose", "replication", "expression", "enzyme", "globe", "tectonique",
  "ecosysteme", "immunite", "anticorps", "clonal", "meiose", "nondisj", "coinegal", "globines",
  "thg", "insuline", "endosymbiose"];
const ASSETS = [/* compte */ '../commun/compte/compte.js?v=3fbfdd52', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, "./", "index.html", "manifest.json", "icon-192.png", "icon-512.png",
  "anim/moteur.css?v=7", "anim/moteur.js?v=7", "carte-mentale.js?v=7", /* par-coeur */ './par-coeur.js?v=8f22c553', './par-coeur-data.js?v=c7602ba6'].concat(ANIMS.map((a) => "anim/" + a + ".html"));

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
  // vidéos des chapitres (serie/voix/*.mp3) : lues par plages, laissées au réseau
  if (url.pathname.endsWith(".mp3")) return;
  const isHtml = req.mode === "navigate" || url.pathname.endsWith(".html") || url.pathname.endsWith("/");
  if (isHtml) {
    // page d'accueil sous la clé "./", animations sous leur propre adresse (sans paramètres)
    const isIndex = url.pathname.endsWith("/") || url.pathname.endsWith("/index.html");
    const key = isIndex ? "./" : url.origin + url.pathname;
    // « no-cache » : toujours revalider auprès du serveur, sans réutiliser la copie
    // que le navigateur garde 10 minutes (GitHub Pages envoie max-age=600)
    e.respondWith(
      fetch(req.url, { cache: "no-cache", credentials: "same-origin" })
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(key, copy));
          return res;
        })
        .catch(() => caches.match(key, { ignoreSearch: true }))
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
