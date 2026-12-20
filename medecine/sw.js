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
var CACHE = "pouls-95c7b931-a16";
var PREFIXE = "pouls-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "assistant.js?v=16", "polices/archivo-latin-ext.woff2", "polices/archivo-latin.woff2", "polices/plex-mono-600.woff2", "lecons/bc1.bin?v=d9e8631afa", "lecons/bc2.bin?v=064ee0f80c", "lecons/bc3.bin?v=b9aba4260b", "lecons/bc4.bin?v=023f210b59", "lecons/bc5.bin?v=1fb6a3bb6a", "lecons/bio1.bin?v=fff7dea92e", "lecons/bio2.bin?v=0ffe6628fa", "lecons/bio3.bin?v=ae0a28f166", "lecons/bio4.bin?v=3a038a6c66", "lecons/bio5.bin?v=3d3a6dc842", "lecons/ana1.bin?v=19cf264b2b", "lecons/ana2.bin?v=5c9d4e5da1", "lecons/ana3.bin?v=8aebad2541", "lecons/ana4.bin?v=971764eb03", "lecons/ana5.bin?v=ce70003f12", "lecons/chim1.bin?v=6d434ad760", "lecons/chim2.bin?v=c9e62de140", "lecons/chim3.bin?v=ddb8eb870b", "lecons/chim4.bin?v=9af7e8381f", "lecons/chim5.bin?v=361606dc64", "lecons/recherche.bin?v=1c415989ae", "lecons/lexique.bin?v=e168a85397", "img/ana1-echo-calcul.webp", "img/ana1-scanner-plans.webp", "img/ana2-genou-enfant.webp", "img/ana2-osteons.webp", "img/ana3-cordages.webp", "img/ana3-coronarographie.webp", "img/ana4-alveoles.webp", "img/ana4-pneumothorax.webp", "img/ana5-glomerule.webp", "img/ana5-urographie.webp", "img/bc1-hes-foie.webp", "img/bc1-immunofluo.webp", "img/bc1-met-pancreas.webp", "img/bc2-echinocytes.webp", "img/bc3-golgi.webp", "img/bc4-bordure-brosse.webp", "img/bc4-cils-meb.webp", "img/bc5-mitochondrie-met.webp", "img/bio1-cristal-glycine.webp", "img/bio1-drepanocytes.webp", "img/bio2-amylose.webp", "img/bio2-myoglobine.webp", "img/bio2-sds-page.webp", "img/bio3-amidon.webp", "img/chim1-scinti-thyroide.webp", "img/chim1-tep-fdg.webp", "img/chim2-flocons.webp", "img/chim2-halite.webp", "img/chim4-polarimetre.webp"];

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

