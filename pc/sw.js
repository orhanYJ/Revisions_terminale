/* demenagement:debut — posé par outils/demenagement/installer.py, à conserver en tête du fichier.
   Quand l'ancienne adresse (sur github.io) redirige vers revisions-terminale.com,
   ce service worker, resté sur l'ancienne adresse, sert à la place de la page une page de transfert :
   elle lit la progression gardée sur l'appareil (localStorage de l'ancienne adresse) et l'emporte
   vers https://revisions-terminale.com/transfert.html (dans le fragment de l'adresse, jamais envoyé au serveur).
   Avant la bascule, rien ne change : la page est demandée comme d'habitude. */
(function () {
  var BASE = "/" + self.location.pathname.split("/")[1], NOUVEAU = "https://revisions-terminale.com";
  if (!/\.github\.io$/.test(self.location.hostname) || typeof self.fetch !== "function") return;
  var origine = self.fetch.bind(self);
  function transfert(url) {
    var u = new URL(url), chemin = u.pathname.indexOf(BASE) === 0 ? u.pathname.slice(BASE.length) : "/";
    var vers = (chemin || "/") + u.search;
    var html = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
      '<title>Nouvelle adresse</title><style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#14161B;color:#ECEAE4;' +
      'font:16px/1.5 system-ui,sans-serif;padding:24px;box-sizing:border-box;text-align:center}a{color:#8EAAFF}</style></head><body><div>' +
      '<p><b>Les révisions changent d’adresse :</b><br>revisions-terminale.com</p><p id="m">Transfert de ta progression…</p></div><script>' +
      '(function(){if(window.top!==window)return;var N=' + JSON.stringify(NOUVEAU) + ',V=' + JSON.stringify(vers) + ';' +
      'function b64(a){var s="";for(var i=0;i<a.length;i+=8192)s+=String.fromCharCode.apply(null,a.subarray(i,i+8192));return btoa(s).replace(/\\+/g,"-").replace(/\\//g,"_").replace(/=+$/,"");}' +
      'function aller(f){location.replace(N+"/transfert.html#"+f+"&vers="+encodeURIComponent(V));}' +
      'if(!navigator.onLine){document.getElementById("m").textContent="Reviens en ligne pour terminer le transfert.";return;}' +
      'var d={};try{for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);d[k]=localStorage.getItem(k);}}catch(e){}' +
      'var o=new TextEncoder().encode(JSON.stringify({v:1,ls:d}));' +
      'if(window.CompressionStream){new Response(new Blob([o]).stream().pipeThrough(new CompressionStream("gzip"))).arrayBuffer()' +
      '.then(function(b){aller("z="+b64(new Uint8Array(b)));},function(){aller("j="+b64(o));});}else aller("j="+b64(o));' +
      '})();<\/script></body></html>';
    return new Response(html, { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
  }
  self.fetch = function (entree, init) {
    var u;
    try { u = new URL(typeof entree === "string" ? entree : entree.url, self.location.href); } catch (e) { return origine(entree, init); }
    if (u.origin !== self.location.origin || !/(\/|\.html?)$/.test(u.pathname)) return origine(entree, init);
    var opts = {}, k;
    if (init) for (k in init) opts[k] = init[k];
    opts.redirect = "manual";
    return origine(typeof entree === "string" ? u.href : entree, opts).then(function (r) {
      return r.type === "opaqueredirect" ? transfert(u.href) : r;
    });
  };
})();
/* demenagement:fin */
const CACHE = 'pc-v113';
const PREFIXE = 'pc-';   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
/* Les animations (anim/*.html) sont des pages à part : elles ont leur propre
   entrée de cache, pour ne jamais écraser la page d'accueil. */
const ANIMS = ['photon', 'photoelec', 'cellule', 'acidebase', 'beerlambert', 'conductivite', 'titrage', 'lunette', 'diffraction', 'interferences', 'sonore', 'doppler', 'forceacide', 'equilibre', 'pile'];
const ASSETS = [/* compte */ '../commun/compte/compte.js?v=e1d4c6d4', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, './', './index.html', './manifest.json', './icon-192.png', './icon-512.png',
  './anim/moteur.css?v=4', './anim/moteur.js?v=4', './elements.css?v=2', './elements.js?v=5', './lumiere.css?v=1',
  './polices/plex-sans-400.woff2', './polices/plex-sans-400i.woff2', './polices/plex-sans-600.woff2', './polices/plex-sans-700.woff2',
  './polices/plex-cond-500.woff2', './polices/plex-cond-700.woff2', './polices/plex-mono-400.woff2', './polices/plex-mono-600.woff2',
  './polices/instrument-serif.woff2', './polices/instrument-serif-i.woff2', './polices/space-grotesk-400.woff2', './polices/space-grotesk-500.woff2',
  './polices/space-grotesk-700.woff2', './polices/jb-mono-400.woff2', './polices/jb-mono-600.woff2', './serie/fonts/stixtwotext-400-latin.woff2', './serie/fonts/stixtwotext-400-greek.woff2', './serie/fonts/stixtwotext-400-it-latin.woff2', './serie/fonts/stixtwotext-400-it-greek.woff2', /* par-coeur */ './par-coeur.js?v=a7e7b3c3', './par-coeur-data.js?v=325b418b'].concat(ANIMS.map(function (a) { return './anim/' + a + '.html'; }));

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ASSETS); }).then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== CACHE && k.indexOf(PREFIXE) === 0; }).map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (e) {
  if (e.request.method !== 'GET') return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(e.request.url).hostname)) return;   /* compte : services Google, jamais en cache */
  if (/(^|\.)cloudflareinsights\.com$/.test(new URL(e.request.url).hostname)) return;   /* compteur : jamais en cache */
  var url = new URL(e.request.url);
  // Vidéos de cours (serie/) : le son est lu par plages, le service worker le laisse passer
  if (url.pathname.endsWith('.mp3')) return;

  // Pages : reseau d'abord, cache en secours (hors ligne).
  // La page d'accueil sous la cle './index.html', une animation ou une vidéo (serie/*.html) sous sa propre adresse (sans parametres).
  if (e.request.mode === 'navigate' || url.pathname.endsWith('.html')) {
    var accueil = url.pathname.endsWith('/') || url.pathname.endsWith('/index.html');
    var cle = accueil ? './index.html' : url.origin + url.pathname;
    // « no-cache » : toujours revalider auprès du serveur, sans réutiliser la copie
    // que le navigateur garde 10 minutes (GitHub Pages envoie max-age=600)
    e.respondWith(
      fetch(e.request.url, { cache: 'no-cache', credentials: 'same-origin' }).then(function (r) {
        var copie = r.clone();
        caches.open(CACHE).then(function (c) { c.put(cle, copie); });
        return r;
      }).catch(function () {
        return caches.match(cle, { ignoreSearch: true });
      })
    );
    return;
  }

  // Assets : cache d'abord, reseau en secours (puis mise en cache)
  e.respondWith(
    caches.match(e.request).then(function (hit) {
      return hit || fetch(e.request).then(function (r) {
        var copie = r.clone();
        caches.open(CACHE).then(function (c) { c.put(e.request, copie); });
        return r;
      });
    })
  );
});
