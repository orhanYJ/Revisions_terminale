// Service worker de la page d'accueil commune (Révisions Terminale)
// Portée « / » : il ne s'occupe que de la page d'accueil et des pages de la racine.
// Une matière dont le service worker est déjà installé (/philo/, /pc/…) garde le sien :
// le navigateur choisit toujours l'inscription la plus précise, celle-ci ne voit donc pas ses requêtes.
// Pour une matière jamais ouverte sur l'appareil, il laisse passer la page et, hors ligne,
// répond par une courte page d'explication au lieu de l'erreur du navigateur.
// Le manifest de l'accueil a pour portée la seule page « ./index.html » (19/12/2026) : installée, l'application
// d'accueil n'englobe pas les matières, qui s'installent chacune de leur côté. L'« id » garde son identité.
const CACHE = "accueil-v2";
const PREFIXE = "accueil-";   /* à l'activation, seuls les anciens caches de la page d'accueil sont effacés */
const PAGES = ["./", "./apropos.html", "./confidentialite.html", "./mentions-legales.html"];
const CORE = PAGES.concat([
  "./manifest.json", "./icon-192.png", "./icon-512.png",
  /* polices des cartes */
  "./hlp/polices/ebg-it.woff2", "./hlp/polices/ebg.woff2", "./hlp/polices/titrage.woff2",
  "./medecine/polices/archivo-latin.woff2", "./par-coeur/polices/bricolage-grotesque-latin-800-normal.woff2",
  "./pc/polices/instrument-serif-i.woff2", "./pc/polices/instrument-serif.woff2", "./pc/polices/jb-mono-400.woff2",
  "./pc/polices/jb-mono-600.woff2", "./pc/polices/plex-cond-700.woff2", "./pc/polices/space-grotesk-700.woff2",
  "./svt/serie/fonts/archivo-latin.woff2", "./svt/serie/fonts/caveat-700-latin.woff2",
  "./svt/serie/fonts/spectral-600-latin.woff2", "./svt/serie/fonts/spectral-it-500-latin.woff2",
  /* icônes des matières (dock, accès direct) */
  "./svt/icon-192.png", "./pc/icon-192.png", "./maths/icon-192.png", "./ses/icon-192.png", "./hggsp/icon-192.png",
  "./hlp/icon-192.png", "./nsi/icon-192.png", "./philo/icon-192.png", "./dnl/icon-192.png",
  "./acl-ecrit/icon-192.png", "./acl-lughnasa/icon-192.png", "./acl-bricklane/icon-192.png",
  "./acl-oral/icon-192.png", "./acl-oral-1984/icon-192.png", "./acl-oral-butler/icon-192.png",
  "./redpen/icon-192.png", "./vocab/icon-192.png", "./italien/icon-192.png", "./par-coeur/icon-192.png"
]);
const BASE = new URL("./", self.location.href).pathname;
const GARDES = new Set(CORE.map(function (u) { return new URL(u, self.location.href).pathname; }));

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) {
      /* une icône qui manque ne doit pas empêcher l'installation */
      return Promise.all(CORE.map(function (u) { return c.add(new Request(u, { cache: "no-cache" })).catch(function () {}); }));
    }).then(function () { return self.skipWaiting(); })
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

function horsLigne() {
  var html = '<!doctype html><html lang="fr"><head><meta charset="utf-8">' +
    '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">' +
    '<title>Hors ligne</title><style>' +
    ':root{color-scheme:light dark;--f:#F6F3EC;--t:#1D1B16;--d:#5D584C;--a:#1D1B16}' +
    '@media (prefers-color-scheme:dark){:root{--f:#14161B;--t:#ECEAE4;--d:#A9A69D;--a:#ECEAE4}}' +
    'body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--f);color:var(--t);' +
    'font:16px/1.5 system-ui,sans-serif;padding:24px;box-sizing:border-box;text-align:center}' +
    'h1{font-size:1.25rem;margin:0 0 .5rem}p{margin:0 0 1.5rem;color:var(--d);max-width:30ch}' +
    'a{display:inline-block;padding:.7rem 1.2rem;border:2px solid var(--a);border-radius:999px;color:var(--a);' +
    'text-decoration:none;font-weight:600}</style></head><body><div>' +
    '<h1>Pas encore sur ce téléphone</h1>' +
    '<p>Ouvre cette matière une fois avec une connexion pour pouvoir la retrouver hors ligne</p>' +
    '<a href="' + BASE + '">Toutes les matières</a></div></body></html>';
  return new Response(html, { status: 503, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
}

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;   /* compte, compteur, médias : jamais en cache */
  var chemin = url.pathname;
  var navigation = req.mode === "navigate";

  /* pages de la racine : réseau d'abord, copie gardée sous leur propre adresse, repli hors ligne */
  if (navigation && (chemin === BASE || chemin === BASE + "index.html" || GARDES.has(chemin))) {
    var cle = chemin === BASE + "index.html" ? BASE : chemin;
    e.respondWith(
      fetch(req.url, { cache: "no-cache" }).then(function (res) {
        if (res.ok) { var copie = res.clone(); caches.open(CACHE).then(function (c) { c.put(cle, copie); }); }
        return res;
      }).catch(function () {
        return caches.match(cle).then(function (m) { return m || horsLigne(); });
      })
    );
    return;
  }

  /* page d'une matière dont le service worker n'est pas encore installé : réseau seulement */
  if (navigation) {
    e.respondWith(fetch(req).catch(horsLigne));
    return;
  }

  /* icônes et polices de la page d'accueil : cache d'abord */
  if (GARDES.has(chemin)) {
    e.respondWith(
      caches.match(chemin).then(function (m) {
        return m || fetch(req).then(function (res) {
          if (res.ok) { var copie = res.clone(); caches.open(CACHE).then(function (c) { c.put(chemin, copie); }); }
          return res;
        });
      })
    );
  }
  /* tout le reste (fichiers des matières, medecine/acces.json…) passe sans être touché */
});
