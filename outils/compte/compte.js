/* Compte — connexion avec Google et synchronisation de la progression entre appareils.
   Commun à tous les sites (même origine) : une seule connexion vaut pour tous.
   Source : outils/compte/compte.js ; copié dans commun/compte/compte.js par outils/compte/build.py.

   - Connexion : Firebase Authentication (fenêtre Google), SDK chargé seulement quand il sert
     (commun/compte/firebase-auth.js, construit depuis le paquet npm « firebase », voir build.py).
   - Données : Cloud Firestore par son API REST, un document par appli :
     users/{uid}/donnees/{cle} = { json : l'état de l'appli en texte, maj : date des derniers réglages, appareil }.
     Les règles de la base n'autorisent chaque compte qu'à ses propres documents.
   - Hors ligne, tout continue sur l'appareil ; la synchronisation reprend au retour du réseau.

   Une appli se branche ainsi :
     Compte.brancher("wordsmith", { lire: () => etat, appliquer: (e) => {…}, regles: {…} });
     Compte.modifie("wordsmith");        // après chaque enregistrement local
     Compte.carte(element);              // affiche la carte « Compte » (connexion, état, déconnexion…)
   Règles de fusion (regles) : items (cartes ou mots, la révision la plus récente gagne, champ t),
   jours (maximum par champ), compteurs (XP… : on ajoute ce que l'autre appareil a gagné depuis la
   dernière synchronisation), max, union ; tout le reste (réglages) vient de l'état modifié en dernier.

   Profil (nom et photo, choisis par l'élève) : document users/{uid}/donnees/profil, synchronisé comme une appli ;
   photo recadrée en carré 192 px (JPEG) dans le document même. Compte.profil() → { nom, photo } ou null.

   Tests : window.COMPTE_SIMULATION = { uid, email, nom } avant le chargement remplace la connexion
   Google par un faux compte (l'API REST reste appelée : la simuler côté test). */
(function () {
  "use strict";
  if (window.Compte) return;

  var CONFIG = {
    apiKey: "AIzaSyDhOU-9paOh9KGlwyXa51KO4NcT97gqxiw",
    authDomain: "revisions-terminale-4d225.firebaseapp.com",
    projectId: "revisions-terminale-4d225",
    storageBucket: "revisions-terminale-4d225.firebasestorage.app",
    messagingSenderId: "994192262762",
    appId: "1:994192262762:web:42b078398aded23cc92c13"
  };   /* configuration web : publique par nature (la sécurité vient des règles de la base) */
  var SDK = "firebase-auth.js?v=__V_SDK__";
  var ICI = (document.currentScript && document.currentScript.src) || location.href;
  var DOSSIER = new URL("./", ICI).href;
  var CONFIDENTIALITE = new URL("../../confidentialite.html", ICI).href;
  var BASE = "https://firestore.googleapis.com/v1/projects/" + CONFIG.projectId + "/databases/(default)/documents";
  var SIMU = window.COMPTE_SIMULATION || null;

  /* ---------- petit stockage local (session, appareil, état de synchronisation) ---------- */
  function lireLS(k) { try { var t = localStorage.getItem(k); return t ? JSON.parse(t) : null; } catch (e) { return null; } }
  function ecrireLS(k, v) { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function clone(x) { return x === undefined ? undefined : JSON.parse(JSON.stringify(x)); }
  /* texte stable (clés triées) : deux états égaux donnent le même texte, quel que soit l'ordre des clés */
  function stable(x) {
    if (Array.isArray(x)) return "[" + x.map(stable).join(",") + "]";
    if (x && typeof x === "object") return "{" + Object.keys(x).sort().map(function (k) { return JSON.stringify(k) + ":" + stable(x[k]); }).join(",") + "}";
    return JSON.stringify(x === undefined ? null : x);
  }
  var appareil = lireLS("compte-appareil");
  if (!appareil) { appareil = Math.random().toString(36).slice(2, 10) + Date.now().toString(36); ecrireLS("compte-appareil", appareil); }

  var session = lireLS("compte");   /* { uid, email, nom } tant qu'on est connecté sur cet appareil */
  var E = { statut: session ? "attente" : "deconnecte", email: session ? session.email : "", nom: session ? session.nom : "",
            derniere: 0, enCours: 0, horsLigne: false, erreur: "" };
  var abonnes = [], cartes = [], user = null, lib = null, auth = null, chargement = null;

  function signaler() {
    abonnes.forEach(function (f) { try { f(E); } catch (e) {} });
    cartes = cartes.filter(function (el) { return el.isConnected; });
    cartes.forEach(function (el) { if (!el.__edit) rendreCarte(el); });
  }

  /* ---------- SDK Firebase Authentication (chargé à la demande) ---------- */
  function chargerSDK() {
    if (SIMU) return Promise.resolve();
    if (chargement) return chargement;
    chargement = new Promise(function (ok, ko) {
      var s = document.createElement("script");
      s.src = DOSSIER + SDK; s.async = true;
      s.onload = function () {
        try {
          lib = window.FirebaseAuthLib;
          var app = lib.initializeApp(CONFIG);
          auth = lib.initializeAuth(app, {
            persistence: [lib.indexedDBLocalPersistence, lib.browserLocalPersistence],
            popupRedirectResolver: lib.browserPopupRedirectResolver
          });
          lib.onAuthStateChanged(auth, surUtilisateur);
          ok();
        } catch (e) { ko(e); }
      };
      s.onerror = function () { chargement = null; ko(new Error("reseau")); };
      document.head.appendChild(s);
    });
    return chargement;
  }
  function surUtilisateur(u) {
    if (u) {
      user = u;
      session = { uid: u.uid, email: u.email || "", nom: u.displayName || "", photo: u.photoURL || "" };
      ecrireLS("compte", session);
      E.statut = "connecte"; E.email = session.email; E.nom = session.nom; E.erreur = "";
      signaler();
      synchroniser();
    } else {
      user = null;
      if (E.statut !== "connexion") { session = null; ecrireLS("compte", null); E.statut = "deconnecte"; E.email = E.nom = ""; }
      signaler();
    }
  }
  function messageErreur(e) {
    var c = (e && e.code) || "";
    if (c === "auth/popup-closed-by-user" || c === "auth/cancelled-popup-request" || c === "auth/user-cancelled") return "";
    if (c === "auth/popup-blocked") return "La fenêtre de connexion a été bloquée. Autorise les fenêtres pop-up pour ce site, puis réessaie.";
    if (c === "auth/network-request-failed" || (e && e.message === "reseau")) return "Pas de connexion internet : réessaie quand tu auras du réseau.";
    if (c === "auth/unauthorized-domain") return "Cette adresse n'est pas autorisée dans Firebase (domaines autorisés).";
    if (c === "auth/operation-not-supported-in-this-environment" || c === "auth/web-storage-unsupported")
      return "La connexion ne marche pas ici. Ouvre le site dans Chrome (pas en navigation privée), connecte-toi, puis reviens dans l'appli.";
    return "La connexion a échoué" + (c ? " (" + c + ")" : "") + ". Réessaie.";
  }

  function connecter() {
    E.erreur = "";
    if (SIMU) { surUtilisateur(utilisateurSimule()); return Promise.resolve(); }
    return chargerSDK().then(function () {
      var p = new lib.GoogleAuthProvider();
      p.setCustomParameters({ prompt: "select_account" });
      E.statut = "connexion"; signaler();
      return lib.signInWithPopup(auth, p);
    }).catch(function (e) {
      E.statut = user ? "connecte" : "deconnecte";
      E.erreur = messageErreur(e); signaler();
    });
  }
  function oublier() {
    if (session) { Object.keys(apps).forEach(function (cle) { ecrireLS("compte-vu:" + session.uid + ":" + cle, null); }); ecrireLS("compte-profil:" + session.uid, null); }
    user = null; session = null; ecrireLS("compte", null);
    E.statut = "deconnecte"; E.email = E.nom = ""; E.derniere = 0; E.erreur = "";
    signaler();
  }
  function deconnecter() {
    if (SIMU || !auth) { oublier(); return Promise.resolve(); }
    return lib.signOut(auth).then(oublier, oublier);
  }
  function supprimer() {
    if (!user) return Promise.resolve();
    var u = user;
    var etape = SIMU ? Promise.resolve() : lib.reauthenticateWithPopup(u, new lib.GoogleAuthProvider());   /* Firebase exige une connexion récente */
    E.enCours++; signaler();
    return etape.then(function () { return jeton(); }).then(function (tok) {
      return fetch(BASE + "/users/" + u.uid + "/donnees?pageSize=100", { headers: { Authorization: "Bearer " + tok }, cache: "no-store" })
        .then(function (r) { if (!r.ok) throw erreurHttp(r); return r.json(); })
        .then(function (liste) {
          return Promise.all((liste.documents || []).map(function (d) {
            return fetch("https://firestore.googleapis.com/v1/" + d.name, { method: "DELETE", headers: { Authorization: "Bearer " + tok } });
          }));
        });
    }).then(function () { return SIMU ? null : lib.deleteUser(u); })
      .then(function () { E.enCours = 0; oublier(); E.erreur = ""; signaler(); return true; })
      .catch(function (e) { E.enCours = 0; E.erreur = (e && e.code) ? messageErreur(e) : "La suppression a échoué. Réessaie."; signaler(); return false; });
  }
  function utilisateurSimule() {
    return { uid: SIMU.uid, email: SIMU.email, displayName: SIMU.nom || "", photoURL: SIMU.photo || "", getIdToken: function () { return Promise.resolve("simulation"); } };
  }
  function jeton() { return SIMU ? Promise.resolve("simulation") : user.getIdToken(); }

  /* ---------- fusion de deux états (cet appareil et la copie en ligne) ---------- */
  function plusRecente(x, y) {
    if (!x) return y; if (!y) return x;
    var tx = x.t || 0, ty = y.t || 0;
    if (tx !== ty) return tx > ty ? x : y;
    var nx = (x.ok || 0) + (x.ko || 0), ny = (y.ok || 0) + (y.ko || 0);
    if (nx !== ny) return nx > ny ? x : y;
    return (x.due || 0) >= (y.due || 0) ? x : y;
  }
  function fusionItems(a, b) {
    var r = {};
    Object.keys(a || {}).concat(Object.keys(b || {})).forEach(function (id) { if (!(id in r)) r[id] = clone(plusRecente((a || {})[id], (b || {})[id])); });
    return r;
  }
  function fusionMax(a, b) {
    if (a === undefined) return clone(b);
    if (b === undefined) return clone(a);
    if (typeof a === "number" && typeof b === "number") return Math.max(a, b);
    if (typeof a === "boolean" && typeof b === "boolean") return a || b;
    if (a && b && typeof a === "object" && typeof b === "object" && !Array.isArray(a)) {
      var r = {};
      Object.keys(a).concat(Object.keys(b)).forEach(function (k) { if (!(k in r)) r[k] = fusionMax(a[k], b[k]); });
      return r;
    }
    return clone(a);
  }
  function union(a, b) {
    if (Array.isArray(a) || Array.isArray(b)) { var t = (a || []).slice(); (b || []).forEach(function (x) { if (t.indexOf(x) < 0) t.push(x); }); return t; }
    return Object.assign({}, clone(b) || {}, clone(a) || {});
  }
  /* L = cet appareil, D = en ligne, vu = compteurs en ligne déjà comptés ici, lRecent = réglages d'ici plus récents */
  function fusionner(L, D, vu, lRecent, R) {
    if (!D) return clone(L);
    if (!L) return clone(D);
    var res = clone(lRecent ? L : D), autre = lRecent ? D : L;
    Object.keys(autre).forEach(function (k) { if (!(k in res)) res[k] = clone(autre[k]); });
    (R.items || []).forEach(function (k) { res[k] = fusionItems(L[k], D[k]); });
    (R.jours || []).forEach(function (k) { res[k] = fusionMax(L[k] || {}, D[k] || {}); });
    (R.union || []).forEach(function (k) { res[k] = union(L[k], D[k]); });
    (R.max || []).forEach(function (k) { res[k] = Math.max(+L[k] || 0, +D[k] || 0); });
    (R.compteurs || []).forEach(function (k) {
      var l = +L[k] || 0, d = +D[k] || 0;
      res[k] = vu && typeof vu[k] === "number" ? Math.max(l, l + d - vu[k]) : Math.max(l, d);
    });
    return res;
  }
  function compteurs(e, R) { var r = {}; (R.compteurs || []).forEach(function (k) { r[k] = +(e && e[k]) || 0; }); return r; }

  /* ---------- synchronisation ---------- */
  var apps = {}, file = Promise.resolve();
  function brancher(cle, def) {
    def.regles = def.regles || {};
    apps[cle] = def;
    if (user) planifier(cle, 300);
  }
  /* Une appli signale chaque enregistrement ; la synchronisation part au plus tard 2 minutes après la première
     modification non envoyée (pas à chaque réponse : quota d'écritures de la base), et tout de suite quand on quitte
     la page ou l'appli (visibilitychange). Le profil, modifié rarement, part après 5 s. */
  var DELAI = 120000;
  function modifie(cle) {
    ecrireLS("compte-modif:" + cle, Date.now());
    var a = apps[cle];
    if (!user || !a) return;
    var ms = cle === "profil" ? 5000 : DELAI;
    if (!a.attend || (a.prevue && a.prevue > Date.now() + ms)) planifier(cle, ms);
  }
  function planifier(cle, ms) {
    var a = apps[cle];
    clearTimeout(a.minuteur);
    a.attend = true;
    a.prevue = Date.now() + ms;
    a.minuteur = setTimeout(function () { synchroUne(cle); }, ms);
  }
  function synchroUne(cle) {
    var a = apps[cle];
    if (a) { clearTimeout(a.minuteur); a.attend = false; }
    file = file.then(function () { return faire(cle, 0); }).catch(function () {});
    return file;
  }
  function synchroniser() { Object.keys(apps).forEach(synchroUne); return file; }
  function erreurHttp(r) { var e = new Error("http " + r.status); e.status = r.status; return e; }

  function faire(cle, essai) {
    var a = apps[cle];
    if (!user || !a) return;
    if (navigator.onLine === false) { E.horsLigne = true; signaler(); return; }
    var uid = user.uid, url = BASE + "/users/" + uid + "/donnees/" + cle, vuCle = "compte-vu:" + uid + ":" + cle;
    E.enCours++; signaler();
    var tok;
    return jeton().then(function (t) {
      tok = t;
      return fetch(url, { headers: { Authorization: "Bearer " + tok }, cache: "no-store" });
    }).then(function (r) {
      if (r.status === 404) return null;
      if (!r.ok) throw erreurHttp(r);
      return r.json();
    }).then(function (doc) {
      var D = doc ? JSON.parse(doc.fields.json.stringValue) : null;
      var majD = doc && doc.fields.maj ? +doc.fields.maj.integerValue : 0;
      var majL = +(lireLS("compte-modif:" + cle) || 0);
      var L = clone(a.lire());
      var res = fusionner(L, D, lireLS(vuCle), majL >= majD, a.regles);
      var maj = Math.max(majL, majD);
      if (stable(res) !== stable(L)) a.appliquer(clone(res));
      ecrireLS("compte-modif:" + cle, maj);
      if (D && stable(res) === stable(D)) { ecrireLS(vuCle, compteurs(res, a.regles)); return; }
      ecrireLS(vuCle, D ? compteurs(D, a.regles) : null);
      var cond = doc ? "currentDocument.updateTime=" + encodeURIComponent(doc.updateTime) : "currentDocument.exists=false";
      return fetch(url + "?" + cond, {
        method: "PATCH",
        headers: { Authorization: "Bearer " + tok, "Content-Type": "application/json" },
        body: JSON.stringify({ fields: { json: { stringValue: JSON.stringify(res) }, maj: { integerValue: String(maj) }, appareil: { stringValue: appareil } } })
      }).then(function (r) {
        if (r.ok) { ecrireLS(vuCle, compteurs(res, a.regles)); return; }
        return r.text().then(function (t) {
          if ((r.status === 400 || r.status === 409) && /FAILED_PRECONDITION|ALREADY_EXISTS|ABORTED/.test(t) && essai < 3) { E.enCours--; return "encore"; }
          throw erreurHttp(r);
        });
      });
    }).then(function (x) {
      if (x === "encore") return faire(cle, essai + 1);
      E.enCours = Math.max(0, E.enCours - 1); E.derniere = Date.now(); E.horsLigne = false; E.erreur = "";
      signaler();
    }).catch(function (e) {
      E.enCours = Math.max(0, E.enCours - 1);
      if (e && e.status === 401) { E.erreur = "Ta session a expiré : déconnecte-toi puis reconnecte-toi."; }
      else if (e && e.status === 403) { E.erreur = "La base en ligne a refusé l'accès (règles de sécurité)."; }
      else if (e && e.status) { E.erreur = "La synchronisation a échoué (erreur " + e.status + "). Elle sera retentée."; }
      else { E.horsLigne = true; }
      signaler();
    });
  }

  /* ---------- profil (nom, photo) ---------- */
  function cleProfil() { return "compte-profil:" + (session ? session.uid : ""); }
  function profilLocal() { return lireLS(cleProfil()) || {}; }
  function profil() {
    if (!session) return null;
    var p = profilLocal();
    return { nom: p.nom || session.nom || (session.email || "").split("@")[0], photo: p.photo !== undefined ? p.photo : (session.photo || "") };
  }
  function enregistrerProfil(nom, photo) {
    var p = profilLocal();
    p.nom = String(nom || "").trim().slice(0, 30); p.photo = photo || "";
    ecrireLS(cleProfil(), p);
    modifie("profil");
    signaler();
  }
  brancher("profil", { lire: profilLocal, appliquer: function (e) { ecrireLS(cleProfil(), e); signaler(); }, regles: {} });
  function reduirePhoto(f) {
    return new Promise(function (ok, ko) {
      var u = URL.createObjectURL(f), i = new Image();
      i.onload = function () {
        var T = 192, c = document.createElement("canvas"), x = c.getContext("2d"), cote = Math.min(i.naturalWidth, i.naturalHeight);
        c.width = c.height = T;
        x.fillStyle = "#fff"; x.fillRect(0, 0, T, T);
        x.drawImage(i, (i.naturalWidth - cote) / 2, (i.naturalHeight - cote) / 2, cote, cote, 0, 0, T, T);
        URL.revokeObjectURL(u);
        ok(c.toDataURL("image/jpeg", 0.82));
      };
      i.onerror = function () { URL.revokeObjectURL(u); ko(new Error("image")); };
      i.src = u;
    });
  }
  function avatar(p, cls) {
    var nom = (p && p.nom) || E.email || "?";
    return '<span class="cpt-avatar' + (cls ? " " + cls : "") + '" aria-hidden="true">' +
      (p && p.photo ? '<img src="' + esc(p.photo) + '" alt="" referrerpolicy="no-referrer">' : esc(nom.charAt(0).toUpperCase())) + '</span>';
  }

  /* ---------- réglages d'affichage des sites (clés de localStorage déclarées par chaque site) ----------
     Un seul document « reglages » pour tous les sites : { r: { clé: { v: valeur, t: date du changement } } } ;
     pour chaque clé, le changement le plus récent gagne. Un site déclare ses clés et une fonction qui
     applique les valeurs venues d'un autre appareil : Compte.reglages(["pc-mode", …], function (changes) {…}). */
  var REG = { cles: [], fns: [] };
  function lireReglages() {
    var vus = lireLS("compte-reglages") || { r: {} }, ch = false;
    REG.cles.forEach(function (k) {
      var v = null; try { v = localStorage.getItem(k); } catch (e) {}
      var a = vus.r[k];
      if (!a) { vus.r[k] = { v: v, t: v === null ? 0 : 1 }; ch = true; }   /* valeur déjà là avant : âge inconnu */
      else if (a.v !== v) { vus.r[k] = { v: v, t: Date.now() }; ch = true; }
    });
    if (ch) ecrireLS("compte-reglages", vus);
    return vus;
  }
  brancher("reglages", {
    lire: lireReglages,
    appliquer: function (e) {
      var chg = {}, n = 0;
      Object.keys(e.r || {}).forEach(function (k) {
        var v = e.r[k].v, cur = null; try { cur = localStorage.getItem(k); } catch (x) {}
        if (cur !== v) { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (x) {} chg[k] = v; n++; }
      });
      ecrireLS("compte-reglages", e);
      if (n) REG.fns.forEach(function (f) { try { f(chg); } catch (x) {} });
    },
    regles: { items: ["r"] }
  });
  function reglages(cles, fn) {
    (cles || []).forEach(function (k) { if (REG.cles.indexOf(k) < 0) REG.cles.push(k); });
    if (fn) {
      REG.fns.push(fn);
      /* une synchronisation a pu écrire ces réglages avant que le site ne se déclare : les appliquer maintenant */
      var cur = {}, n = 0;
      (cles || []).forEach(function (k) { var v = null; try { v = localStorage.getItem(k); } catch (e) {} if (v !== null) { cur[k] = v; n++; } });
      if (n) try { fn(cur); } catch (e) {}
    }
    if (user) planifier("reglages", 800);
  }

  /* ---------- carte « Compte » (affichée par chaque appli, stylée par elle : classes cpt-*) ---------- */
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  var G = '<svg class="cpt-g" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9 3.5l6.7-6.7C35.6 2.4 30.2 0 24 0 14.6 0 6.6 5.4 2.6 13.3l7.8 6C12.3 13.5 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.1 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.4c-.5 2.9-2.2 5.3-4.6 6.9l7.5 5.8c4.4-4 6.8-10 6.8-17.2z"/><path fill="#FBBC05" d="M10.4 28.7c-.5-1.4-.8-3-.8-4.7s.3-3.3.8-4.7l-7.8-6C1 16.6 0 20.2 0 24s1 7.4 2.6 10.7l7.8-6z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.5-5.8c-2.1 1.4-4.8 2.3-8.4 2.3-6.3 0-11.7-4-13.6-9.6l-7.8 6C6.6 42.6 14.6 48 24 48z"/></svg>';
  function heure(t) { var d = new Date(t); return String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0"); }
  function rendreCarte(el) {
    var h, lien = '<a class="cpt-lien" href="' + esc(CONFIDENTIALITE) + '" target="_blank" rel="noopener">Confidentialité</a>';
    if (el.__edit && E.statut === "connecte") {
      var d = el.__edit;
      h = '<b class="cpt-titre">Mon profil</b>' +
        '<div class="cpt-edit">' + avatar(d, "cpt-grand") + '<div class="cpt-act">' +
        '<label class="cpt-btn">Changer la photo<input type="file" accept="image/*" data-cpt="fichier" hidden></label>' +
        (session.photo && d.photo !== session.photo ? '<button type="button" class="cpt-btn" data-cpt="photo-google">Photo Google</button>' : '') +
        (d.photo ? '<button type="button" class="cpt-btn" data-cpt="sans-photo">Sans photo</button>' : '') + '</div></div>' +
        '<label class="cpt-champ">Prénom ou pseudo<input type="text" maxlength="30" autocomplete="nickname" data-cpt-nom value="' + esc(d.nom) + '"></label>' +
        '<p class="cpt-txt">Ton nom et ta photo s\'affichent sur tes appareils, dans les sites de révision ; ils ne sont montrés à personne d\'autre.</p>' +
        '<div class="cpt-act"><button type="button" class="cpt-btn" data-cpt="annuler-profil">Annuler</button><button type="button" class="cpt-btn cpt-prim" data-cpt="enregistrer-profil">Enregistrer</button></div>';
    } else if ((E.statut === "deconnecte" || E.statut === "connexion") && el.__consent) {
      h = '<b class="cpt-titre">Avant de te connecter</b><ul class="cpt-liste">' +
        '<li>Ta progression (cartes, mots, XP, réglages) sera enregistrée en ligne, chez Google Firebase, en Europe, pour la retrouver sur tes autres appareils.</li>' +
        '<li>Ton compte est lié à ton adresse e-mail Google. Le responsable du site peut voir la liste des comptes (adresses e-mail), pas ce que tu révises.</li>' +
        '<li>Rien n\'est vendu ni partagé, il n\'y a pas de publicité. Tu peux tout supprimer à tout moment, ici même.</li></ul>' +
        '<p class="cpt-txt"><a class="cpt-lien" href="' + esc(CONFIDENTIALITE) + '" target="_blank" rel="noopener">Lire la page de confidentialité</a></p>' +
        '<div class="cpt-act"><button type="button" class="cpt-btn" data-cpt="annuler">Annuler</button>' +
        '<button type="button" class="cpt-btn cpt-prim" data-cpt="connecter"' + (E.statut === "connexion" ? ' disabled' : '') + '>' + G + (E.statut === "connexion" ? 'Connexion…' : 'J\'accepte et je me connecte') + '</button></div>';
    } else if (E.statut === "deconnecte") {
      h = '<div class="cpt-tete">' + G + '<div><b class="cpt-titre">Compte</b><p class="cpt-txt">Connecte-toi avec Google pour retrouver ta progression sur tous tes appareils : téléphone, tablette, ordinateur.</p></div></div>' +
        '<div class="cpt-act"><button type="button" class="cpt-btn cpt-prim" data-cpt="ouvrir">' + G + 'Se connecter avec Google</button></div>';
    } else {
      var etat = E.statut === "attente" ? "Reconnexion…" : E.enCours ? "Synchronisation…" : E.horsLigne ? "Hors ligne : ce sera synchronisé au retour du réseau." :
        E.derniere ? "Synchronisé à " + heure(E.derniere) + "." : "Connecté.";
      var p = profil();
      h = '<div class="cpt-tete">' + avatar(p) +
        '<div><b class="cpt-titre">' + esc((p && p.nom) || "Connecté") + '</b><p class="cpt-txt">' + esc(E.email) + '</p></div></div>' +
        '<p class="cpt-etat' + (E.horsLigne ? ' cpt-hl' : '') + '" aria-live="polite">' + esc(etat) + '</p>' +
        '<div class="cpt-act"><button type="button" class="cpt-btn" data-cpt="synchro"' + (E.statut !== "connecte" ? ' disabled' : '') + '>Synchroniser maintenant</button>' +
        '<button type="button" class="cpt-btn" data-cpt="profil"' + (E.statut !== "connecte" ? ' disabled' : '') + '>Modifier mon profil</button>' +
        '<button type="button" class="cpt-btn" data-cpt="deconnecter">Se déconnecter</button></div>' +
        '<details class="cpt-plus"><summary>Supprimer mon compte</summary><p class="cpt-txt">Efface ton compte et ta progression en ligne. Ce qui est enregistré sur cet appareil reste.</p>' +
        '<button type="button" class="cpt-btn cpt-danger" data-cpt="supprimer"' + (E.statut !== "connecte" ? ' disabled' : '') + '>Supprimer définitivement</button></details>' +
        '<p class="cpt-txt">' + lien + '</p>';
    }
    if (E.erreur) h += '<p class="cpt-err" role="alert">' + esc(E.erreur) + '</p>';
    if (el.__msg) h += '<p class="cpt-err" role="alert">' + esc(el.__msg) + '</p>';
    el.innerHTML = h;
  }
  function clicCarte(e) {
    var b = e.target.closest("[data-cpt]"), el = e.currentTarget;
    if (!b) return;
    var a = b.getAttribute("data-cpt");
    if (a === "ouvrir") { el.__consent = true; E.erreur = ""; rendreCarte(el); chargerSDK().catch(function () {}); var c = el.querySelector("[data-cpt=connecter]"); if (c) c.focus(); }
    else if (a === "annuler") { el.__consent = false; rendreCarte(el); }
    else if (a === "connecter") connecter().then(function () { el.__consent = false; signaler(); });
    else if (a === "synchro") synchroniser();
    else if (a === "profil") { var p = profil(); el.__edit = { nom: p.nom, photo: p.photo }; el.__msg = ""; rendreCarte(el); var ch = el.querySelector("[data-cpt-nom]"); if (ch) ch.focus(); }
    else if (a === "photo-google") { el.__edit.photo = session.photo; rendreCarte(el); }
    else if (a === "sans-photo") { el.__edit.photo = ""; rendreCarte(el); }
    else if (a === "annuler-profil") { el.__edit = null; el.__msg = ""; rendreCarte(el); }
    else if (a === "enregistrer-profil") { var d = el.__edit; el.__edit = null; el.__msg = ""; enregistrerProfil(d.nom, d.photo); }
    else if (a === "deconnecter") { if (confirm("Te déconnecter sur cet appareil ? Ta progression reste ici et en ligne.")) deconnecter(); }
    else if (a === "supprimer") { if (confirm("Supprimer ton compte et ta progression en ligne ? C'est définitif.")) supprimer(); }
  }
  function carte(el) {
    if (!el) return;
    if (cartes.indexOf(el) < 0) {
      cartes.push(el);
      el.addEventListener("click", clicCarte);
      el.addEventListener("input", function (e) { if (el.__edit && e.target.hasAttribute("data-cpt-nom")) el.__edit.nom = e.target.value; });
      el.addEventListener("change", function (e) {
        if (!el.__edit || e.target.getAttribute("data-cpt") !== "fichier" || !e.target.files[0]) return;
        reduirePhoto(e.target.files[0]).then(function (url) { if (el.__edit) { el.__edit.photo = url; el.__msg = ""; rendreCarte(el); } },
          function () { el.__msg = "Cette image n'a pas pu être lue. Essaie une photo en JPEG ou PNG."; rendreCarte(el); });
      });
    }
    el.classList.add("cpt");
    rendreCarte(el);
  }

  /* ---------- démarrage et réveils ---------- */
  if (SIMU && session) setTimeout(function () { surUtilisateur(utilisateurSimule()); }, 0);
  else if (session) {
    var go = function () { chargerSDK().catch(function () { E.horsLigne = true; signaler(); }); };
    if (document.readyState === "complete") setTimeout(go, 200); else window.addEventListener("load", function () { setTimeout(go, 200); });
  }
  document.addEventListener("visibilitychange", function () {
    if (!user) return;
    if (document.hidden) Object.keys(apps).forEach(function (cle) { if (apps[cle].attend || (cle === "reglages" && REG.cles.length)) synchroUne(cle); });
    else if (Date.now() - E.derniere > 60000) synchroniser();
  });
  window.addEventListener("online", function () { if (user) { E.horsLigne = false; synchroniser(); } });

  window.Compte = {
    brancher: brancher, modifie: modifie, carte: carte, synchroniser: synchroniser,
    connecter: connecter, deconnecter: deconnecter, supprimer: supprimer,
    etat: function () { return clone(E); }, surChange: function (f) { abonnes.push(f); }, profil: profil, reglages: reglages,
    confidentialite: CONFIDENTIALITE, _fusionner: fusionner
  };
})();
