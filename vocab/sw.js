var CACHE = "vocab-v18";
var PREFIXE = "vocab-";   /* à l'activation, seuls les anciens caches de CE site sont effacés : les autres sites (même origine) gardent les leurs */
var ASSETS = [/* compte */ '../commun/compte/compte.js?v=749b491d', '../commun/compte/firebase-auth.js?v=46f4ac77' /* fin compte */, "./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "assistant.js?v=10", "grammaire.js?v=3", "polices/lilita-one.woff2", "polices/nunito-600.woff2", "polices/nunito-800.woff2", "polices/nunito-900.woff2", "polices/fraunces-600.woff2", "polices/fraunces-700.woff2", "polices/fraunces-600-italic.woff2"];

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
  if (/(^|\.)(googleapis|firebaseapp|google)\.com$/.test(new URL(e.request.url).hostname)) return;   /* compte : services Google, jamais en cache */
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

/* ---------- rappel quotidien (Chrome Android, appli installée) ----------
   La page écrit dans IndexedDB : rappel actif, heure, dernier jour fini, série.
   Le navigateur réveille ce service worker de temps en temps (periodicsync) :
   si la séance du jour n'est pas faite et que l'heure est passée, une notification. */
function jourNum(d) { return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }
function base() {
  return new Promise(function (ok, ko) {
    var r = indexedDB.open("wordsmith-rappel", 1);
    r.onupgradeneeded = function () { r.result.createObjectStore("kv"); };
    r.onsuccess = function () { ok(r.result); };
    r.onerror = function () { ko(r.error); };
  });
}
function lire(db) {
  return new Promise(function (ok) {
    var q = db.transaction("kv").objectStore("kv").get("etat");
    q.onsuccess = function () { ok(q.result || null); };
    q.onerror = function () { ok(null); };
  });
}
function ecrire(db, v) {
  return new Promise(function (ok) {
    var tx = db.transaction("kv", "readwrite");
    tx.objectStore("kv").put(v, "etat");
    tx.oncomplete = ok; tx.onerror = ok;
  });
}
function verifierRappel() {
  return base().then(function (db) {
    return lire(db).then(function (v) {
      var now = new Date(), j = jourNum(now);
      if (!v || !v.actif || v.fini === j || v.notifie === j) { db.close(); return; }
      var p = (v.heure || "18:30").split(":"), m = (+p[0] || 0) * 60 + (+p[1] || 0);
      if (now.getHours() * 60 + now.getMinutes() < m) { db.close(); return; }
      var s = v.fini === j - 1 ? (v.serie || 0) : 0;
      var corps = s > 0 ? "Ta série de " + s + (s > 1 ? " jours" : " jour") + " t'attend : une dizaine de minutes pour la garder."
                        : "Tes mots du jour t'attendent : une dizaine de minutes, et la série commence.";
      v.notifie = j;
      return ecrire(db, v).then(function () {
        db.close();
        return self.registration.showNotification("Wordsmith", { body: corps, icon: "icon-192.png", badge: "icon-192.png", tag: "rappel" });
      });
    });
  }).catch(function () {});
}
self.addEventListener("periodicsync", function (e) {
  if (e.tag === "wordsmith-rappel") e.waitUntil(verifierRappel());
});
self.addEventListener("notificationclick", function (e) {
  e.notification.close();
  var cible = new URL("./", self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(function (cs) {
    for (var i = 0; i < cs.length; i++) if (cs[i].url.indexOf(cible) === 0 && "focus" in cs[i]) return cs[i].focus();
    return self.clients.openWindow(cible);
  }));
});
