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
/* Par cœur — service worker de l'appli à part (écrit par outils/par-coeur/appli.py depuis outils/par-coeur/appli/sw.js).
   Page : réseau d'abord (une nouvelle version arrive dès le prochain lancement), cache en secours.
   Le reste : cache d'abord. Les cartes de chaque matière (../<site>/par-coeur-data.js?v=…, adresse versionnée) et les
   polices des sites ne sont pas précachées : elles entrent dans le cache la première fois que la matière est choisie. */
var CACHE = "par-coeur-v33";
var ASSETS = [/* compte */ '../commun/compte/compte.js?v=e1d4c6d4', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, "./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "par-coeur.js?v=04caca75", "polices/bricolage-grotesque-latin-600-normal.woff2", "polices/bricolage-grotesque-latin-800-normal.woff2", "polices/figtree-latin-400-italic.woff2", "polices/figtree-latin-400-normal.woff2", "polices/figtree-latin-600-normal.woff2", "polices/figtree-latin-800-normal.woff2"];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ASSETS); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== CACHE && k.indexOf("par-coeur-") === 0; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); })
  );
});

self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(e.request.url).hostname)) return;   /* compte : services Google, jamais en cache */
  if (/(^|\.)cloudflareinsights\.com$/.test(new URL(e.request.url).hostname)) return;   /* compteur : jamais en cache */
  if (new URL(e.request.url).origin !== location.origin) return;
  var isPage = e.request.mode === "navigate" || e.request.destination === "document";
  if (isPage) {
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
    e.respondWith(
      caches.match(e.request).then(function (r) {
        return r || fetch(e.request).then(function (resp) {
          if (resp.ok) { var copy = resp.clone(); caches.open(CACHE).then(function (c) { c.put(e.request, copy); }); }
          return resp;
        });
      })
    );
  }
});

/* ---------- rappel quotidien (Chrome Android, appli installée) ----------
   La page écrit dans IndexedDB (par-coeur-rappel / kv / etat) : rappel actif, heure, dernier jour où la dose du jour a
   été faite, cartes à revoir. Le navigateur réveille ce service worker de temps en temps (periodicsync) : si la dose du
   jour n'est pas faite et que l'heure est passée, une notification, au plus une par jour. Un clic ouvre l'appli. */
function jourNum(d) { return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }
function baseRappel() {
  return new Promise(function (ok, ko) {
    var r = indexedDB.open("par-coeur-rappel", 1);
    r.onupgradeneeded = function () { r.result.createObjectStore("kv"); };
    r.onsuccess = function () { ok(r.result); };
    r.onerror = function () { ko(r.error); };
  });
}
function lireRappel(db) {
  return new Promise(function (ok) {
    var q = db.transaction("kv").objectStore("kv").get("etat");
    q.onsuccess = function () { ok(q.result || null); };
    q.onerror = function () { ok(null); };
  });
}
function ecrireRappel(db, v) {
  return new Promise(function (ok) {
    var tx = db.transaction("kv", "readwrite");
    tx.objectStore("kv").put(v, "etat");
    tx.oncomplete = ok; tx.onerror = ok;
  });
}
function verifierRappel() {
  return baseRappel().then(function (db) {
    return lireRappel(db).then(function (v) {
      var now = new Date(), j = jourNum(now);
      if (!v || !v.actif || v.fait === j || v.notifie === j) { db.close(); return; }
      var p = (v.heure || "18:30").split(":"), m = (+p[0] || 0) * 60 + (+p[1] || 0);
      if (now.getHours() * 60 + now.getMinutes() < m) { db.close(); return; }
      var n = +v.dues || 0;
      var corps = n > 0 ? "Dose du jour : " + n + (n > 1 ? " cartes à revoir." : " carte à revoir.") : "Dose du jour pas encore faite.";
      v.notifie = j;
      return ecrireRappel(db, v).then(function () {
        db.close();
        return self.registration.showNotification("Par cœur", { body: corps, icon: "icon-192.png", badge: "icon-192.png", tag: "par-coeur-rappel" });
      });
    });
  }).catch(function () {});
}
self.addEventListener("periodicsync", function (e) {
  if (e.tag === "par-coeur-rappel") e.waitUntil(verifierRappel());
});
self.addEventListener("notificationclick", function (e) {
  e.notification.close();
  var cible = new URL("./", self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(function (cs) {
    for (var i = 0; i < cs.length; i++) if (cs[i].url.indexOf(cible) === 0 && "focus" in cs[i]) return cs[i].focus();
    return self.clients.openWindow(cible);
  }));
});
