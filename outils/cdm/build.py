#!/usr/bin/env python3
"""Construit cdm/index.html, le dossier CDM protégé par le mot de passe de l'espace réservé (10/12/2026).

La source en clair est outils/cdm/source.html (GitHub Pages ne publie pas outils/) : c'est elle qu'on modifie.
La page publiée ne contient qu'un écran de mot de passe et la source chiffrée :
- la source entière est chiffrée en AES-GCM par une clé neuve à chaque construction ;
- cette clé est chiffrée par la clé publique RSA de Pouls (outils/medecine/cle/publique.json) ;
- la clé privée, chiffrée par le mot de passe (outils/medecine/cle/privee.json), est posée dans la page.
Le mot de passe est celui de Pouls et de l'espace réservé de la page d'accueil. « Se souvenir » range la clé
privée dans IndexedDB (pouls-cle) : un appareil déjà ouvert par Pouls ou la page d'accueil ouvre le CDM sans rien demander.
Une fois déchiffrée, la source remplace la page (document.write) : ses scripts, sa langue et ses liens marchent comme avant.

Usage : python3 outils/cdm/build.py      (après toute modification de source.html, et après cle.py creer ou changer)
Monte aussi le cache de cdm/sw.js quand la page change."""
import hashlib, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
sys.path.insert(0, os.path.join(RACINE, "outils", "medecine"))
from build import chiffreur, B64   # noqa: E402  (outils/medecine/build.py)

SOURCE = os.path.join(ICI, "source.html")
PAGE = os.path.join(RACINE, "cdm", "index.html")
SW = os.path.join(RACINE, "cdm", "sw.js")

GABARIT = """<!DOCTYPE html>
<html lang="fr" class="ferme">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Le modèle australien</title>
<!-- apercu:debut -->
<meta name="robots" content="noindex, nofollow">
<!-- apercu:fin -->
<meta name="theme-color" content="#26202E">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-192.png">
<link rel="icon" href="icon-192.png">
<style>
:root{--nuit:#26202E;--carte:#322A3B;--ivoire:#F3EADD;--bas:rgba(243,234,221,.68);--ambre:#E8A34F;--rouge:#E58A7A;
  --hum:Optima,"Gill Sans","Gill Sans MT","Avenir Next",Avenir,"Trebuchet MS",sans-serif}
html,body{margin:0;background:var(--nuit);color:var(--ivoire);font:16px/1.5 var(--hum)}
#verrou{min-height:100vh;min-height:100dvh;display:flex;align-items:center;justify-content:center;padding:24px 16px;box-sizing:border-box}
.vr-carte{width:100%;max-width:380px;background:var(--carte);border:1px solid rgba(243,234,221,.12);border-radius:16px;padding:28px 22px 22px;
  display:flex;flex-direction:column;gap:10px;box-sizing:border-box}
.vr-carte img{width:56px;height:56px;border-radius:14px;align-self:center}
.vr-carte h1{margin:6px 0 0;text-align:center;font-weight:500;font-size:1.5rem;letter-spacing:-.005em}
.vr-sous{margin:0 0 8px;text-align:center;color:var(--bas);font-size:.95rem}
.vr-carte label[for]{font-size:.92rem;color:var(--bas)}
.vr-champ{display:flex;gap:8px}
.vr-champ input{flex:1;min-width:0;font:inherit;font-size:1.05rem;padding:11px 12px;border-radius:10px;border:1px solid rgba(243,234,221,.25);
  background:var(--nuit);color:var(--ivoire)}
.vr-champ input:focus{outline:2px solid var(--ambre);outline-offset:1px}
.vr-voir{font:inherit;font-size:.9rem;padding:0 12px;border-radius:10px;border:1px solid rgba(243,234,221,.25);background:transparent;color:var(--ivoire);cursor:pointer}
.vr-garder{display:flex;align-items:center;gap:8px;font-size:.92rem;color:var(--bas);margin:2px 0 6px}
.vr-garder input{accent-color:var(--ambre);width:18px;height:18px}
.vr-ouvrir{font:inherit;font-weight:600;font-size:1.02rem;padding:12px;border-radius:10px;border:0;background:var(--ambre);color:#26202E;cursor:pointer}
.vr-ouvrir:disabled{opacity:.6;cursor:default}
.vr-msg{min-height:1.4em;margin:2px 0 0;text-align:center;color:var(--rouge);font-size:.92rem}
:focus-visible{outline:2px solid var(--ambre);outline-offset:2px}
html:not(.ferme) #verrou{display:none}
</style>
</head>
<body>
<div id="verrou" hidden>
<form class="vr-carte" autocomplete="on">
<img src="icon-192.png" alt="">
<h1>Le modèle australien</h1>
<p class="vr-sous">Accès réservé</p>
<input type="text" name="username" value="Pouls" autocomplete="username" hidden>
<label for="vr-mdp">Mot de passe</label>
<div class="vr-champ"><input id="vr-mdp" type="password" autocomplete="current-password" autocapitalize="none" autocorrect="off" spellcheck="false" required>
<button type="button" class="vr-voir" aria-label="Afficher le mot de passe" aria-pressed="false">Voir</button></div>
<label class="vr-garder"><input type="checkbox" id="vr-garder" checked> Se souvenir sur cet appareil</label>
<button class="vr-ouvrir" type="submit">Ouvrir</button>
<p class="vr-msg" role="alert" aria-live="assertive"></p>
</form>
</div>
<script>
var CDM_ENV = __ENV__;
var CDM_PRIVEE = __PRIVEE__;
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
  var oublier = function () { return essai(function () { return idb("readwrite", function (s) { s["delete"]("privee"); }); }); };

  function ouvrir(priv) {
    return S.decrypt({ name: "RSA-OAEP" }, priv, b64(CDM_ENV.cle))
      .then(function (brut) { return S.importKey("raw", brut, "AES-GCM", false, ["decrypt"]); })
      .then(function (k) { var d = b64(CDM_ENV.doc); return S.decrypt({ name: "AES-GCM", iv: d.subarray(0, 12) }, k, d.subarray(12)); })
      .then(function (html) {
        html = new TextDecoder().decode(html);
        document.open();
        document.write(html);
        document.close();
      });
  }
  function depuisMdp(m) {
    var P = CDM_PRIVEE;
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
    var v = document.getElementById("verrou");
    v.hidden = false;
    var f = v.querySelector("form"), ch = v.querySelector("#vr-mdp"), msg = v.querySelector(".vr-msg"), bt = v.querySelector(".vr-ouvrir");
    var voir = v.querySelector(".vr-voir");
    voir.onclick = function () {
      var o = ch.type === "password";
      ch.type = o ? "text" : "password"; voir.textContent = o ? "Cacher" : "Voir"; voir.setAttribute("aria-pressed", o); ch.focus();
    };
    if (!S) { msg.textContent = "Ce navigateur ne peut pas ouvrir la page (il faut l'adresse en https)"; bt.disabled = true; return; }
    setTimeout(function () { ch.focus(); }, 50);
    f.onsubmit = function (e) {
      e.preventDefault();
      if (!ch.value.trim()) return;
      bt.disabled = true; msg.textContent = ""; bt.textContent = "…";
      var cle;
      depuisMdp(ch.value).then(function (k) {
        cle = k;
        if (!v.querySelector("#vr-garder").checked) return null;
        try { localStorage.setItem("hub-reserve", "1"); } catch (x) {}
        return garderCle(k);
      }).then(function () { return ouvrir(cle); }).catch(function () {
        bt.disabled = false; bt.textContent = "Ouvrir";
        msg.textContent = cle ? "La page n'a pas pu s'ouvrir. Recharge-la" : "Mot de passe incorrect";
        ch.select();
      });
    };
  }

  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(function () {});
  if (!S) { ecran(); return; }
  lireCle().then(function (k) {
    if (!k) return ecran();
    return ouvrir(k).catch(function () { return oublier().then(ecran); });
  });
})();
</script>
</body>
</html>
"""


def main():
    source = open(SOURCE, encoding="utf-8").read()
    chiffrer, enveloppe = chiffreur()
    privee = json.load(open(os.path.join(RACINE, "outils", "medecine", "cle", "privee.json")))
    env = {"cle": enveloppe, "doc": B64(chiffrer(source.encode("utf-8")))}
    page = GABARIT.replace("__ENV__", json.dumps(env)).replace("__PRIVEE__", json.dumps(privee))
    ancienne = open(PAGE, encoding="utf-8").read() if os.path.exists(PAGE) else ""
    # la clé AES change à chaque construction : on ne réécrit la page que si la source ou la clé privée a changé
    trace = "<!-- cdm:%s -->\n" % hashlib.sha1((source + json.dumps(privee, sort_keys=True)).encode()).hexdigest()[:12]
    if ancienne.endswith(trace):
        print("cdm/index.html à jour")
        return
    open(PAGE, "w", encoding="utf-8").write(page + trace)
    sw = open(SW, encoding="utf-8").read()
    m = re.search(r'const CACHE = "cdm-v(\d+)";', sw)
    assert m, "cache introuvable dans cdm/sw.js"
    sw = sw.replace(m.group(0), 'const CACHE = "cdm-v%d";' % (int(m.group(1)) + 1))
    open(SW, "w", encoding="utf-8").write(sw)
    print("cdm/index.html écrit (%d Ko), cache cdm-v%d" % (len(page) // 1024, int(m.group(1)) + 1))


if __name__ == "__main__":
    main()
