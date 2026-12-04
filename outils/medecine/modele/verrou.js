/* ============================================================
   VERROU — Pouls est réservé : le code de l'appli et son contenu sont chiffrés par build.py
   (clé AES neuve à chaque construction, elle-même chiffrée par la clé publique RSA de cle/publique.json).
   La clé privée RSA (POULS_PRIVEE) est chiffrée par une clé tirée du mot de passe (PBKDF2-SHA256, AES-GCM).
   « Se souvenir » garde la clé privée dans IndexedDB, non exportable : l'appareil n'a plus à redonner
   le mot de passe, même après une nouvelle construction. Voir outils/medecine/cle.py.
   POULS_ENV = {cle, iv, app} et POULS_PRIVEE = {sel, iter, iv, chiffre} sont posés juste avant par build.py.
   ============================================================ */
(function () {
  var S = window.crypto && window.crypto.subtle;
  function b64(s) { var t = atob(s), u = new Uint8Array(t.length); for (var i = 0; i < t.length; i++) u[i] = t.charCodeAt(i); return u; }
  function idb(mode, f) {
    return new Promise(function (ok, ko) {
      var r = indexedDB.open("pouls-cle", 1);
      r.onupgradeneeded = function () { r.result.createObjectStore("k"); };
      r.onerror = function () { ko(r.error); };
      r.onsuccess = function () {
        var db = r.result, tx = db.transaction("k", mode), q = f(tx.objectStore("k"));
        tx.oncomplete = function () { db.close(); ok(q && q.result); };
        tx.onerror = tx.onabort = function () { db.close(); ko(tx.error); };
      };
    });
  }
  function essai(f) { try { return f().catch(function () { return null; }); } catch (e) { return Promise.resolve(null); } }
  var lireCle = function () { return essai(function () { return idb("readonly", function (s) { return s.get("privee"); }); }); };
  var garderCle = function (k) { return essai(function () { return idb("readwrite", function (s) { s.put(k, "privee"); }); }); };
  window.poulsOublier = function () { return essai(function () { return idb("readwrite", function (s) { s["delete"]("privee"); }); }); };

  function ouvrir(priv) {
    return S.decrypt({ name: "RSA-OAEP" }, priv, b64(POULS_ENV.cle))
      .then(function (brut) { return S.importKey("raw", brut, "AES-GCM", false, ["decrypt"]); })
      .then(function (k) { window.POULS_CLE = k; return S.decrypt({ name: "AES-GCM", iv: b64(POULS_ENV.iv) }, k, b64(POULS_ENV.app)); })
      .then(function (code) {
        var v = document.getElementById("verrou");
        if (v) v.remove();
        document.documentElement.classList.remove("ferme");
        var s = document.createElement("script");
        s.textContent = new TextDecoder().decode(code);
        document.body.appendChild(s);
      });
  }
  function depuisMdp(m) {
    var P = POULS_PRIVEE;
    m = m.trim().toLowerCase();
    if (m.normalize) m = m.normalize("NFC");
    return S.importKey("raw", new TextEncoder().encode(m), "PBKDF2", false, ["deriveKey"])
      .then(function (base) {
        return S.deriveKey({ name: "PBKDF2", salt: b64(P.sel), iterations: P.iter, hash: "SHA-256" }, base,
          { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
      })
      .then(function (k) { return S.decrypt({ name: "AES-GCM", iv: b64(P.iv) }, k, b64(P.chiffre)); })
      .then(function (pkcs8) { return S.importKey("pkcs8", pkcs8, { name: "RSA-OAEP", hash: "SHA-256" }, false, ["decrypt"]); });
  }

  function ecran() {
    var v = document.createElement("div");
    v.id = "verrou";
    v.innerHTML =
      '<form class="vr-carte" autocomplete="on">' +
      '<svg class="vr-logo" viewBox="0 0 40 40" aria-hidden="true"><rect x="2" y="2" width="36" height="36" rx="11" fill="var(--masc)"/><path d="M7 21h7l3-8 5 15 4-10 2 3h5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>' +
      '<h1>Pouls</h1><p class="vr-sous">Accès réservé</p>' +
      '<input type="text" name="username" value="Pouls" autocomplete="username" hidden>' +
      '<label for="vr-mdp">Mot de passe</label>' +
      '<div class="vr-champ"><input id="vr-mdp" type="password" autocomplete="current-password" autocapitalize="none" autocorrect="off" spellcheck="false" required>' +
      '<button type="button" class="vr-voir" aria-label="Afficher le mot de passe" aria-pressed="false">Voir</button></div>' +
      '<label class="vr-garder"><input type="checkbox" id="vr-garder" checked> Se souvenir sur cet appareil</label>' +
      '<button class="btn large" type="submit">Ouvrir</button>' +
      '<p class="vr-msg" role="alert" aria-live="assertive"></p></form>';
    document.body.appendChild(v);
    var f = v.querySelector("form"), ch = v.querySelector("#vr-mdp"), msg = v.querySelector(".vr-msg"), bt = f.querySelector("button[type=submit]");
    var voir = v.querySelector(".vr-voir");
    voir.onclick = function () {
      var o = ch.type === "password";
      ch.type = o ? "text" : "password"; voir.textContent = o ? "Cacher" : "Voir"; voir.setAttribute("aria-pressed", o); ch.focus();
    };
    if (!S) { msg.textContent = "Ce navigateur ne permet pas d'ouvrir Pouls (page à ouvrir en https)."; bt.disabled = true; return; }
    setTimeout(function () { ch.focus(); }, 50);
    f.onsubmit = function (e) {
      e.preventDefault();
      if (!ch.value.trim()) return;
      bt.disabled = true; msg.textContent = ""; bt.textContent = "…";
      var cle;
      depuisMdp(ch.value).then(function (k) {
        cle = k;
        if (!v.querySelector("#vr-garder").checked) return null;
        try { localStorage.setItem("hub-reserve", "1"); } catch (x) {}   /* Pouls apparaît aussi sur la page d'accueil commune */
        return garderCle(k);
      }).then(function () { return ouvrir(cle); }).catch(function () {
        bt.disabled = false; bt.textContent = "Ouvrir";
        msg.textContent = cle ? "Pouls n'a pas pu s'ouvrir. Recharge la page." : "Mot de passe incorrect.";
        ch.select();
        if (f.animate && document.documentElement.classList.contains("mo"))
          f.animate([{ transform: "translateX(0)" }, { transform: "translateX(-8px)" }, { transform: "translateX(8px)" }, { transform: "translateX(0)" }], { duration: 260 });
      });
    };
  }

  if (!S) { ecran(); return; }
  lireCle().then(function (k) {
    if (!k) return ecran();
    return ouvrir(k).catch(function () { return window.poulsOublier().then(ecran); });
  });
})();
