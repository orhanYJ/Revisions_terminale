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
// Network-first for pages, cache-first for static assets.
// The page must never go stale: a published change has to appear on next load.
const CACHE = 'acloral-v57';
const PREFIXE = 'acloral-';   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
const ASSETS = [/* analyse */ '../commun/analyse/analyse.js?v=b6de9967' /* fin analyse */, /* compte */ '../commun/compte/compte.js?v=e1d4c6d4', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, './', './index.html', './manifest.json', './icon-192.png', './icon-512.png', /* par-coeur */ './par-coeur.js?v=8af2eff2', './par-coeur-data.js?v=395cc323'];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE)
      .then(c => c.addAll(ASSETS))
      .catch(() => null)
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE && k.indexOf(PREFIXE) === 0).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

function isPage(req) {
  return req.mode === 'navigate' ||
         (req.headers.get('accept') || '').includes('text/html');
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(req.url).hostname)) return;   /* compte : services Google, jamais en cache */
  if (/(^|\.)cloudflareinsights\.com$/.test(new URL(req.url).hostname)) return;   /* compteur : jamais en cache */

  // Pages: network first, cache only as an offline fallback.
  if (isPage(req)) {
    e.respondWith(
      fetch(req)
        .then(res => {
          if (res && res.status === 200) {
            const copy = res.clone();
            caches.open(CACHE).then(c => c.put('./index.html', copy));
          }
          return res;
        })
        .catch(() => caches.match('./index.html').then(hit => hit || caches.match('./')))
    );
    return;
  }

  // Everything else: cache first, refreshed in the background.
  e.respondWith(
    caches.match(req).then(hit => hit || fetch(req).then(res => {
      if (res && res.status === 200 && res.type === 'basic') {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(req, copy));
      }
      return res;
    }))
  );
});
