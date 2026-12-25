/* ============================================================
   DONNÉES — chapitres (injectés par outils/medecine/build.py depuis
   outils/medecine/contenu/<id>.json ; ne pas modifier ici à la main)
   ============================================================ */
/*DONNEES*/

var MAT = {
  bc:  { nom: "Biologie cellulaire", court: "Bio cell", coul: "#14968E", ic: "cellule" },
  bio: { nom: "Biochimie", court: "Biochimie", coul: "#7656E0", ic: "molecule" },
  ana: { nom: "Anatomie et physiologie", court: "Anatomie", coul: "#E04F4F", ic: "coeur" },
  chim: { nom: "Chimie générale et organique", court: "Chimie", coul: "#D97706", ic: "molecule" }
};
var ORDRE_MAT = ["bc", "bio", "ana", "chim"].filter(function (m) { return CHAPITRES.some(function (c) { return c.mat === m; }); });

/* ---------- index ---------- */
function h36(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); }
var LECONS = [], LECON = {}, CARTES = [], CARTE = {}, CHAP = {};
CHAPITRES.forEach(function (c) {
  CHAP[c.id] = c;
  c.num = CHAPITRES.filter(function (x) { return x.mat === c.mat; }).indexOf(c) + 1;
  c.lecons.forEach(function (l, li) {
    l.id = c.id + "-" + h36(l.titre); l.ch = c; l.n = li;
    LECONS.push(l); LECON[l.id] = l;
    l.cartes.forEach(function (k) { k.id = h36(c.id + "|" + k.q); k.l = l; CARTES.push(k); CARTE[k.id] = k; });
    l.vf = [];
    l.qcm.forEach(function (q) { q.p.forEach(function (p) { l.vf.push({ t: p[0], v: p[1], e: p[2], q: q.q }); }); });
  });
});
/* Texte brut des leçons (recherche) et lexique : fichiers à part, chargés au premier besoin et précachés.
   FICHIERS = {recherche: "lecons/recherche.bin?v=…", lexique: "lecons/lexique.bin?v=…"}, posé par build.py. */
/* Fichiers chiffrés (AES-GCM, 12 octets d'IV puis le chiffré) avec la clé de la construction, POULS_CLE, posée par le verrou. */
function lireChiffre(url) {
  return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); })
    .then(function (b) { return crypto.subtle.decrypt({ name: "AES-GCM", iv: new Uint8Array(b, 0, 12) }, window.POULS_CLE, new Uint8Array(b, 12)); })
    .then(function (p) { return JSON.parse(new TextDecoder().decode(p)); });
}
var charges = {};
function charger(nom) {
  if (!charges[nom]) charges[nom] = lireChiffre(FICHIERS[nom])
    .catch(function (e) { delete charges[nom]; throw e; });
  return charges[nom];
}
function texteDe(l) { return l.t || ""; }
/* Le HTML des leçons est chargé chapitre par chapitre (lecons/<id>.bin, chiffré), précaché par le service worker. */
var chargements = {};
function chargerChapitre(c) {
  if (c.lecons.every(function (l) { return typeof l.html === "string"; })) return Promise.resolve();
  if (!chargements[c.id]) chargements[c.id] = lireChiffre("lecons/" + c.id + ".bin?v=" + c.v).then(function (t) { c.lecons.forEach(function (l, i) { l.html = t[i]; }); })
    .catch(function (e) { delete chargements[c.id]; throw e; });
  return chargements[c.id];
}
function minutesDe(l) { return l.m; }   /* durée estimée, calculée par build.py */

/* ============================================================
   LEXIQUE — mots soulignés dans les leçons, bulle de définition,
   index alphabétique (onglet Cours). Données LEXIQUE injectées par build.py
   depuis outils/medecine/lexique/<mat>.json.
   ============================================================ */
var LEX = {}, LEX_FORMES = {}, LEX_RE = null, lexPret = false;
function chargerLexique() {
  if (lexPret) return Promise.resolve();
  return charger("lexique").then(function (liste) {
    if (lexPret) return;
    liste.forEach(function (e) {
      if (!CHAP[e.ch]) return;
      e.mat = CHAP[e.ch].mat; LEX[e.id] = e;
      (e.mots || []).forEach(function (m) { LEX_FORMES[m.toLowerCase()] = e.id; });
    });
    lexPret = true;
  });
}
function lexRegex() {
  var f = Object.keys(LEX_FORMES).sort(function (a, b) { return b.length - a.length; });
  if (!f.length) return null;
  var src = "(" + f.map(function (x) { return x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join("|") + ")";
  try { return new RegExp("(?<![\\p{L}\\p{N}])" + src + "(?![\\p{L}\\p{N}])", "giu"); }
  catch (e) { return new RegExp("\\b" + src + "\\b", "gi"); }
}
var LEX_SAUF = "h1,h2,h3,h4,summary,figure,svg,button,.cles,.gl,.puce,.f-ctx";
function souligner(racines, mat) {
  if (LEX_RE === null) LEX_RE = lexRegex() || false;
  if (!LEX_RE) return;
  var compte = {};
  racines.forEach(function (root) {
    if (!root) return;
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function (n) {
      return n.nodeValue.trim() && !n.parentElement.closest(LEX_SAUF) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT; } });
    var noeuds = []; while (w.nextNode()) noeuds.push(w.currentNode);
    noeuds.forEach(function (node) {
      var txt = node.nodeValue, m, dernier = 0, frag = null;
      LEX_RE.lastIndex = 0;
      while ((m = LEX_RE.exec(txt)) !== null) {
        var id = LEX_FORMES[m[1].toLowerCase()];
        if (!id || (mat && (LEX[id].hors || []).indexOf(mat) >= 0)) continue;
        compte[id] = (compte[id] || 0) + 1;
        if (compte[id] > 2) continue;
        frag = frag || document.createDocumentFragment();
        if (m.index > dernier) frag.appendChild(document.createTextNode(txt.slice(dernier, m.index)));
        var sp = document.createElement("span");
        sp.className = "gl"; sp.setAttribute("data-g", id); sp.setAttribute("role", "button"); sp.tabIndex = 0;
        sp.textContent = m[1];
        frag.appendChild(sp);
        dernier = m.index + m[1].length;
      }
      if (frag) { if (dernier < txt.length) frag.appendChild(document.createTextNode(txt.slice(dernier))); node.parentNode.replaceChild(frag, node); }
    });
  });
}
function lexLecon(e) { var c = CHAP[e.ch]; return c && c.lecons.filter(function (l) { return l.titre === e.lecon; })[0]; }
function lexContenu(e) {
  var l = lexLecon(e);
  var h = '<button class="glclose" aria-label="Fermer">' + ic("croix") + '</button>' +
    '<div class="glmot">' + esc(e.mot) + '</div><div class="gldef">' + esc(e.def) + '</div>';
  if (e.place) h += '<div class="glsec"><span class="lbl">Où ça intervient</span>' + esc(e.place) + '</div>';
  if (e.piege) h += '<div class="glsec glpiege"><span class="lbl">Attention</span>' + esc(e.piege) + '</div>';
  var v = (e.voir || []).filter(function (x) { return LEX[x]; });
  if (v.length) h += '<div class="glsec"><span class="lbl">Voir aussi</span><div class="glvoir">' + v.map(function (x) { return '<button data-v="' + x + '">' + esc(LEX[x].mot) + '</button>'; }).join("") + '</div></div>';
  if (l) h += '<div class="glou">' + esc(MAT[e.mat].court) + ' · chap. ' + l.ch.num + ' · ' + esc(l.titre) + '</div>';
  return h;
}
var glAncre = null;
function glOuvrir(id, ancre) {
  var e = LEX[id], pop = document.getElementById("glpop");
  if (!e) return;
  pop.innerHTML = lexContenu(e);
  if (ancre) glAncre = ancre;
  document.querySelectorAll(".gl.act").forEach(function (x) { x.classList.remove("act"); });
  if (glAncre) glAncre.classList.add("act");
  var deja = pop.classList.contains("on");
  pop.classList.add("on");
  glPlacer();
  if (!deja) apparait(pop, 160);
  pop.querySelector(".glclose").onclick = glFermer;
  pop.querySelectorAll(".glvoir button").forEach(function (b) { b.onclick = function (ev) { ev.stopPropagation(); glOuvrir(b.getAttribute("data-v")); }; });
}
function glPlacer() {
  var pop = document.getElementById("glpop");
  if (!glAncre || !pop.classList.contains("on")) return;
  var r = glAncre.getBoundingClientRect(), vw = window.innerWidth, vh = window.innerHeight;
  var haut = 70, bas = (document.getElementById("pied") || document.querySelector("nav.bas")) ? 100 : 16;
  var dessous = (vh - r.bottom - bas) >= (r.top - haut);
  pop.style.maxHeight = Math.max(160, Math.min(420, dessous ? vh - r.bottom - bas - 14 : r.top - haut - 14)) + "px";
  var w = pop.offsetWidth, hg = pop.offsetHeight;
  var left = Math.min(Math.max(10, r.left + r.width / 2 - w / 2), Math.max(10, vw - w - 10));
  pop.style.left = left + "px";
  pop.style.top = (dessous ? r.bottom + 10 : Math.max(haut, r.top - 10 - hg)) + "px";
  pop.classList.toggle("dessous", dessous); pop.classList.toggle("dessus", !dessous);
  pop.style.setProperty("--cx", Math.min(Math.max(16, r.left + r.width / 2 - left), w - 16) + "px");
}
function glFermer() {
  glAncre = null;
  var pop = document.getElementById("glpop"); if (pop) pop.classList.remove("on");
  document.querySelectorAll(".gl.act").forEach(function (x) { x.classList.remove("act"); });
}
document.addEventListener("click", function (ev) {
  var t = ev.target.closest(".gl");
  if (t) { ev.stopPropagation(); if (glAncre === t) glFermer(); else glOuvrir(t.getAttribute("data-g"), t); return; }
  if (!ev.target.closest("#glpop")) glFermer();
});
document.addEventListener("keydown", function (ev) {
  var t = ev.target.closest && ev.target.closest(".gl");
  if (t && (ev.key === "Enter" || ev.key === " ")) { ev.preventDefault(); glOuvrir(t.getAttribute("data-g"), t); }
  if (ev.key === "Escape") glFermer();
});
document.addEventListener("scroll", function (ev) {
  /* Défiler dans la bulle ne la ferme pas ; défiler la page la fait suivre son mot,
     et ne la ferme que si le mot sort de l'écran. */
  if (!glAncre || (ev.target.closest && ev.target.closest("#glpop"))) return;
  var r = glAncre.getBoundingClientRect();
  if (r.bottom < 60 || r.top > window.innerHeight - 60) glFermer(); else glPlacer();
}, true);
window.addEventListener("resize", glPlacer);

/* ============================================================
   RÉPÉTITION ESPACÉE — boîtes de Leitner pour les cartes
   une bonne réponse fait monter d'une boîte, une erreur renvoie
   en boîte 1. Intervalles en jours. Pas de séance imposée : les
   cartes dues attendent qu'on ouvre l'appli.
   ============================================================ */
var INTERVALLES = [0, 1, 3, 7, 14, 30, 60];
var MAITRISE = 4;   /* boîte à partir de laquelle une carte compte comme acquise */

/* ============================================================
   PROGRESSION — enregistrée toute seule sur l'appareil
   (localStorage, clé « pouls » ; exception à la règle du projet
   demandée pour cette appli, 01/12/2026). Export / import d'un
   fichier JSON pour changer d'appareil.
   ============================================================ */
var CLE = "pouls";
var Stockage = {
  lire: function () {
    try { var t = localStorage.getItem(CLE); return t ? Stockage.valider(JSON.parse(t)) : null; }
    catch (e) { return null; }
  },
  ecrire: function (etat) {
    try { localStorage.setItem(CLE, JSON.stringify(etat)); return true; }
    catch (e) { return false; }
  },
  valider: function (e) {
    if (!e || e.app !== "pouls" || typeof e.cartes !== "object") throw new Error("format");
    e.lecons = e.lecons || {}; e.examens = e.examens || {}; e.jours = e.jours || {}; e.badges = e.badges || {};
    return e;
  },
  exporter: function (etat) {
    var blob = new Blob([JSON.stringify(etat, null, 1)], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "pouls-progression-" + dateISO(new Date()) + ".json";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  }
};
if (navigator.storage && navigator.storage.persist) { try { navigator.storage.persist(); } catch (e) {} }

var params = new URLSearchParams(location.search);
var DECALAGE = parseInt(params.get("decalage") || "0", 10) || 0;   /* pour tester : ?decalage=3 avance de 3 jours */
function dateISO(d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
function jourNum(d) { return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }
function aujourdhui() { return jourNum(new Date()) + DECALAGE; }
function semaine(d) { return Math.floor((d + 3) / 7); }   /* semaines du lundi au dimanche */

function etatNeuf() { return { app: "pouls", v: 1, cartes: {}, lecons: {}, examens: {}, jours: {}, xp: 0, seances: 0, badges: {}, mat: "bc" }; }
var etat = Stockage.lire() || etatNeuf();
var stockageOk = true;
function enregistrer() { stockageOk = Stockage.ecrire(etat); }
function suivi(id) { return etat.cartes[id] || { b: 0, due: 0, ok: 0, ko: 0 }; }

function cartesDues() {
  var d = aujourdhui();
  return CARTES.filter(function (k) { var s = etat.cartes[k.id]; return s && s.b > 0 && s.due <= d; })
    .sort(function (a, b) { var x = suivi(a.id), y = suivi(b.id); return (x.due - y.due) || (x.b - y.b); });
}
function cartesVues() { return CARTES.filter(function (k) { return etat.cartes[k.id]; }); }
function nbAcquises() { return CARTES.filter(function (k) { return suivi(k.id).b >= MAITRISE; }).length; }
function nbLecons() { return LECONS.filter(function (l) { return etat.lecons[l.id]; }).length; }
function leconsChap(c) { return c.lecons.filter(function (l) { return etat.lecons[l.id]; }).length; }
function prochaineLecon() {
  var der = etat.derniere && LECON[etat.derniere];
  if (der) { var nx = der.ch.lecons.filter(function (l) { return !etat.lecons[l.id]; })[0]; if (nx) return nx; }
  var m = etat.mat || "bc";
  return LECONS.filter(function (l) { return l.ch.mat === m && !etat.lecons[l.id]; })[0] || LECONS.filter(function (l) { return !etat.lecons[l.id]; })[0] || null;
}
/* série : en semaines (on n'ouvre pas l'appli tous les jours) */
function serie() {
  var act = {}; Object.keys(etat.jours).forEach(function (k) { act[semaine(+k)] = 1; });
  var w = semaine(aujourdhui()); if (!act[w]) w--;
  var n = 0; while (act[w]) { n++; w--; }
  return n;
}
function marquerJour() { var d = aujourdhui(); etat.jours[d] = (etat.jours[d] || 0) + 1; }

/* ---------- outils ---------- */
function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
function norm(s) { return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’‘]/g, "'").replace(/\s+/g, " ").trim(); }
function melange(t) { t = t.slice(); for (var i = t.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = t[i]; t[i] = t[j]; t[j] = x; } return t; }
function annonce(t) { var a = document.getElementById("annonce"); a.textContent = ""; setTimeout(function () { a.textContent = t; }, 30); }
function pluriel(n, s, p) { return n + " " + (n > 1 ? (p || s + "s") : s); }
function pick(t) { return t[Math.floor(Math.random() * t.length)]; }
function ic(id, cls) { return '<svg class="' + (cls || '') + '" aria-hidden="true"><use href="#i-' + id + '"/></svg>'; }
function etoiles(n) { var h = '<span class="etoiles" aria-label="' + n + ' étoile' + (n > 1 ? 's' : '') + ' sur 3">'; for (var i = 1; i <= 3; i++) h += ic("etoile", i <= n ? "" : "e-off"); return h + '</span>'; }

/* ============================================================
   JEU — Globule (la mascotte), XP, niveaux, badges, sons, confettis.
   Tout ce qui bouge est rangé sous html.mo.
   ============================================================ */
var TITRES = ["Cellule souche", "Globule curieux", "Apprenti", "Carabin en herbe", "Lecteur assidu", "Tête bien faite", "Habitué de la BU", "Machine à cartes", "As du QCM", "Mémoire vive",
  "Externe", "Interne", "Major de promo", "Anatomiste", "Biochimiste", "Cytologiste", "Chef de clinique", "Agrégé", "Légende de l'amphi", "Prix Nobel"];
var ACCESSOIRES = [
  { niv: 3, nom: "un stéthoscope" },
  { niv: 6, nom: "une charlotte de bloc" },
  { niv: 10, nom: "des lunettes" },
  { niv: 15, nom: "une toque de diplômé" },
  { niv: 20, nom: "une couronne" }
];
function seuil(n) { return 50 * n * (n - 1); }
function niveau(xp) { var n = 1; while (xp >= seuil(n + 1)) n++; return n; }
function titre(n) { return n <= TITRES.length ? TITRES[n - 1] : "Prix Nobel ★" + (n - TITRES.length); }

function chapitreFini() { return CHAPITRES.some(function (c) { return leconsChap(c) === c.lecons.length; }); }
var BADGES = [
  { id: "premiere", nom: "Premier pas", txt: "Finir une première leçon", test: function () { return nbLecons() >= 1; } },
  { id: "lecons10", nom: "Dix leçons", txt: "Finir 10 leçons", test: function () { return nbLecons() >= 10; } },
  { id: "chapitre", nom: "Chapitre bouclé", txt: "Toutes les leçons d'un chapitre", test: chapitreFini },
  { id: "trois", nom: "Touche-à-tout", txt: "Une leçon dans chaque matière", test: function () { return ORDRE_MAT.every(function (m) { return LECONS.some(function (l) { return l.ch.mat === m && etat.lecons[l.id]; }); }); } },
  { id: "examen", nom: "Trois étoiles", txt: "3 étoiles à un examen de chapitre", test: function () { return Object.keys(etat.examens).some(function (k) { return etat.examens[k].et >= 3; }); } },
  { id: "cartes100", nom: "Cent cartes", txt: "Découvrir 100 cartes", test: function () { return cartesVues().length >= 100; } },
  { id: "acquis50", nom: "Bien ancré", txt: "50 cartes acquises (boîte 4)", test: function () { return nbAcquises() >= 50; } },
  { id: "semaines4", nom: "Régulier", txt: "4 semaines d'affilée", test: function () { return serie() >= 4; } },
  { id: "parfait", nom: "Sans faute", txt: "Une séance à 100 % (8 questions ou plus)", test: function () { return S && S.total >= 8 && S.bons === S.total; } },
  { id: "niv10", nom: "Niveau 10", txt: "Atteindre le niveau 10", test: function () { return niveau(etat.xp || 0) >= 10; } }
];
function nouveauxBadges() {
  var n = [];
  BADGES.forEach(function (b) { if (!etat.badges[b.id] && b.test()) { etat.badges[b.id] = aujourdhui(); n.push(b); } });
  return n;
}

/* ---------- Globule : un globule rouge (disque biconcave) ---------- */
function globuleSVG(niv) {
  niv = niv || niveau(etat.xp || 0);
  var acc = "";
  if (niv >= 3) acc += '<g class="b-stetho" fill="none" stroke-linecap="round"><path d="M40 104 q-6 14 6 20 q14 6 22 -6" stroke="#2b3440" stroke-width="3"/><path d="M80 104 q6 12 -4 18" stroke="#2b3440" stroke-width="3"/><circle cx="70" cy="117" r="5" fill="#c9d2da" stroke="#2b3440" stroke-width="2.4"/></g>';
  if (niv >= 6 && niv < 15) acc += '<g class="b-charlotte"><path d="M30 44 q30 -30 60 0 q-30 -8 -60 0z" fill="#7fd3c8" stroke="var(--trait)" stroke-width="2.4" stroke-linejoin="round"/><path d="M33 44 q27 -5 54 0" fill="none" stroke="var(--trait)" stroke-width="2"/></g>';
  if (niv >= 10) acc += '<g class="b-lunettes" fill="none" stroke="#22172e" stroke-width="2.6"><circle cx="47" cy="76" r="11"/><circle cx="73" cy="76" r="11"/><path d="M58 75 h4"/></g>';
  if (niv >= 15 && niv < 20) acc += '<g class="b-toque"><path d="M34 34 L60 23 L86 34 L60 45z" fill="#22172e"/><path d="M47 39 v7 q13 6 26 0 v-7" fill="#22172e"/><path d="M84 35 v13" stroke="#e3a03a" stroke-width="2"/><circle cx="84" cy="50" r="2.6" fill="#e3a03a"/></g>';
  if (niv >= 20) acc += '<g class="b-couronne"><path d="M42 40 l4 -16 l8 10 l6 -14 l6 14 l8 -10 l4 16z" fill="#f0b453" stroke="#c98a1e" stroke-width="1.5"/><circle cx="60" cy="30" r="2.2" fill="#e05a7a"/></g>';
  return '<svg class="blot-svg" viewBox="0 0 120 132" aria-hidden="true">' +
    '<ellipse class="b-ombre" cx="60" cy="126" rx="30" ry="4"/>' +
    '<g class="b-corps">' +
    '<g class="b-bras-g"><path class="b-bras" d="M24 88 q-12 0 -16 -12"/><path class="b-bras-in" d="M24 88 q-12 0 -16 -12"/></g><g class="b-bras-d"><path class="b-bras" d="M96 88 q12 0 16 -12"/><path class="b-bras-in" d="M96 88 q12 0 16 -12"/></g>' +
    '<ellipse class="b-pied" cx="46" cy="119" rx="10" ry="5.5"/><ellipse class="b-pied" cx="74" cy="119" rx="10" ry="5.5"/>' +
    '<ellipse class="g-corps-disque" cx="60" cy="80" rx="40" ry="37"/>' +
    '<ellipse class="g-creux" cx="60" cy="82" rx="25" ry="22"/>' +
    '<ellipse class="g-reflet" cx="36" cy="62" rx="5.5" ry="9" transform="rotate(30 36 62)"/>' +
    '<g class="b-yeux"><ellipse cx="48" cy="77" rx="8" ry="9.5" fill="#fff" stroke="var(--trait)" stroke-width="2.6"/><ellipse cx="72" cy="77" rx="8" ry="9.5" fill="#fff" stroke="var(--trait)" stroke-width="2.6"/>' +
    '<circle class="b-pup" cx="49.5" cy="79" r="4.2"/><circle class="b-pup" cx="73.5" cy="79" r="4.2"/>' +
    '<circle cx="51.2" cy="77" r="1.5" fill="#fff"/><circle cx="75.2" cy="77" r="1.5" fill="#fff"/></g>' +
    '<path class="b-yeux-joie" d="M41 80 q7 -9 14 0M65 80 q7 -9 14 0"/>' +
    '<path class="b-yeux-dort" d="M41 78 q7 6 14 0M65 78 q7 6 14 0"/>' +
    '<ellipse class="b-joue" cx="33" cy="92" rx="5.5" ry="3.2"/><ellipse class="b-joue" cx="87" cy="92" rx="5.5" ry="3.2"/>' +
    '<path class="b-bouche b-sourire" d="M53 93 q7 7 14 0"/>' +
    '<path class="b-bouche b-ouverte" d="M51 91 q9 14 18 0z"/><path class="b-langue" d="M55.5 97.5 q4.5 -3.5 9 0 q-4.5 4.5 -9 0z"/>' +
    '<path class="b-bouche b-moue" d="M53 97 q7 -5 14 0"/>' +
    acc + '</g>' +
    '<g class="b-zzz"><text x="94" y="40">z</text><text x="103" y="28">z</text><text x="110" y="18">z</text></g>' +
    '</svg>';
}
function blot(humeur, taille, extra) {
  return '<div class="blot ' + (humeur || "") + ' ' + (extra || "") + '" style="width:' + (taille || 96) + 'px">' + globuleSVG() + '</div>';
}
function animerBlot(el, classe) {
  if (!el) return;
  el.classList.remove("saute", "secoue", "fete");
  void el.offsetWidth;
  el.classList.add(classe);
}

/* ---------- sons (petits, synthétisés, coupables) ---------- */
var audio = null;
function son(type) {
  if (etat.son === false) return;
  try {
    audio = audio || new (window.AudioContext || window.webkitAudioContext)();
    if (audio.state === "suspended") audio.resume();
    var NOTES = { ok: [[660, 0], [990, .09]], ko: [[247, 0], [196, .12]], niveau: [[523, 0], [659, .1], [784, .2], [1047, .32]],
                  fin: [[523, 0], [659, .12], [784, .24], [1047, .4], [784, .55], [1047, .7]], badge: [[880, 0], [1175, .1], [1568, .2]],
                  tourne: [[440, 0]] }[type];
    var t0 = audio.currentTime + .02;
    NOTES.forEach(function (n) {
      var o = audio.createOscillator(), g = audio.createGain();
      o.type = type === "ko" ? "sine" : "triangle";
      o.frequency.value = n[0];
      g.gain.setValueAtTime(0, t0 + n[1]);
      g.gain.linearRampToValueAtTime(type === "ko" ? .09 : type === "tourne" ? .05 : .12, t0 + n[1] + .015);
      g.gain.exponentialRampToValueAtTime(.0008, t0 + n[1] + (type === "ko" ? .32 : .28));
      o.connect(g); g.connect(audio.destination);
      o.start(t0 + n[1]); o.stop(t0 + n[1] + .35);
    });
  } catch (e) {}
}
function vibre(ms) { try { if (etat.son !== false && navigator.vibrate) navigator.vibrate(ms); } catch (e) {} }

function mouvementOk() { return document.documentElement.classList.contains("mo"); }
function confettis(n) {
  if (!mouvementOk()) return;
  var box = document.createElement("div"); box.className = "confettis"; box.setAttribute("aria-hidden", "true");
  var couleurs = ["#E8473F", "#0067B1", "#00A88E", "#7656E0", "#F07D1A", "#F0C24A"];
  for (var i = 0; i < (n || 70); i++) {
    var s = document.createElement("i");
    s.style.setProperty("--x", (Math.random() * 100) + "vw");
    s.style.setProperty("--dx", (Math.random() * 30 - 15) + "vw");
    s.style.setProperty("--r", (Math.random() * 900 - 450) + "deg");
    s.style.setProperty("--d", (1.6 + Math.random() * 1.6) + "s");
    s.style.setProperty("--t", (Math.random() * .4) + "s");
    s.style.background = couleurs[i % couleurs.length];
    if (i % 3 === 0) s.style.borderRadius = "50%";
    box.appendChild(s);
  }
  document.body.appendChild(box);
  setTimeout(function () { box.remove(); }, 3800);
}
function plusXP(n, ancre) {
  if (!mouvementOk() || !ancre || !n) return;
  var r = ancre.getBoundingClientRect();
  var s = document.createElement("div"); s.className = "xp-vol"; s.textContent = "+" + n + " XP";
  s.style.left = (r.left + r.width / 2) + "px"; s.style.top = (r.top - 6) + "px";
  document.body.appendChild(s);
  setTimeout(function () { s.remove(); }, 1300);
}
function compter(el, de, a, ms) {
  if (!el) return;
  if (!mouvementOk()) { el.textContent = a; return; }
  var t0 = performance.now();
  (function pas(t) {
    var k = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - k, 3);
    el.textContent = Math.round(de + (a - de) * e);
    if (k < 1) requestAnimationFrame(pas);
  })(t0);
}

/* ---------- ce que dit Globule sur l'accueil ---------- */
function messageGlobule(dues, pro) {
  var h = new Date().getHours(), s = serie(), xp = etat.xp || 0, n = niveau(xp), reste = seuil(n + 1) - xp;
  var salut = h >= 5 && h < 18 ? "Bonjour." : "Bonsoir.";
  var m = [];
  if (dues.length) m.push(salut + " " + pluriel(dues.length, "carte à revoir", "cartes à revoir"));
  if (s >= 2) m.push("Série : " + s + " semaines d'affilée");
  if (reste <= 120) m.push(reste + " XP avant le niveau " + (n + 1));
  if (pro) m.push(salut + " Prochaine leçon : « " + pro.titre + " »");
  if (!m.length) m.push(salut + " Rien à revoir pour l'instant");
  return pick(m);
}

/* ---------- thèmes (préférence gardée avec la progression) ---------- */
var THEMES = [
  { id: "auto", nom: "Auto" },
  { id: "clinique", nom: "Clinique", fond: "#F2F5F8", pri: "#0067B1", acc: "#00A88E" },
  { id: "garde", nom: "Garde", fond: "#0C1620", pri: "#4BA3E6", acc: "#2CC5A8" },
  { id: "menthe", nom: "Menthe", fond: "#EAFBF1", pri: "#17A46C", acc: "#FF8A3D" },
  { id: "ocean", nom: "Océan", fond: "#EAF6F8", pri: "#0A7E9E", acc: "#F2A23A" },
  { id: "lavande", nom: "Lavande", fond: "#F5F1FF", pri: "#7B4FD6", acc: "#FFB547" },
  { id: "sable", nom: "Sable", fond: "#FBF4E8", pri: "#C0562F", acc: "#2C9C8F" }
];
function themeReel(t) {
  if (!t || t === "auto") return (window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches) ? "garde" : "clinique";
  return t;
}
function appliquerTheme() {
  var t = themeReel(etat.theme);
  document.documentElement.setAttribute("data-theme", t);
  var m = document.querySelector('meta[name="theme-color"]');
  var d = THEMES.filter(function (x) { return x.id === t; })[0];
  if (m && d) m.setAttribute("content", d.fond);
}
if (window.matchMedia) { try { matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function () { if (!etat.theme || etat.theme === "auto") appliquerTheme(); }); } catch (e) {} }

/* ---------- barre du haut ---------- */
function majBarre() {
  var s = serie(), xp = etat.xp || 0;
  var f = document.getElementById("st-feu");
  f.querySelector("span").textContent = s; f.classList.toggle("eteint", !s);
  f.title = pluriel(s, "semaine") + " d'affilée";
  document.querySelector("#st-xp span").textContent = xp;
  document.querySelector("#st-niv span").textContent = niveau(xp);
}

/* ---------- médailles des badges ---------- */
var COUL_BADGE = { premiere: "#2FA968", lecons10: "#0E8F87", chapitre: "#7656E0", trois: "#E04F4F", examen: "#E0A800", cartes100: "#1F7BE0", acquis50: "#17A46C", semaines4: "#FF7A2E", parfait: "#22B8AA", niv10: "#FF8A5B" };
var GLYPHE = {
  premiere: '<path d="M27 44c-3 0-5-3-4.5-7s3-7 6-7 4 3 3.6 6.5S30 44 27 44zM41 34c-3 0-4.6-3-4.2-6.5s2.8-6.5 5.6-6.5 4 3 3.6 6.4S44 34 41 34z" fill="#fff"/>',
  lecons10: '<path d="M20 22c5-2 10-2 15 1 5-3 10-3 15-1v22c-5-2-10-2-15 1-5-3-10-3-15-1z" fill="#fff"/><path d="M35 23v22" stroke="#0E8F87" stroke-width="2.5"/>',
  chapitre: '<path d="M24 18h22v6a11 11 0 0 1-22 0zM24 21h-5a5 5 0 0 0 6 7M46 21h5a5 5 0 0 1-6 7M35 35v6M28 46h14" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
  trois: '<circle cx="26" cy="30" r="7" fill="#fff"/><circle cx="44" cy="30" r="7" fill="#fff" opacity=".85"/><circle cx="35" cy="44" r="7" fill="#fff" opacity=".7"/>',
  examen: '<path d="m35 16 5 10.3 11.3 1.6-8.2 8 2 11.2-10.1-5.3-10.1 5.3 2-11.2-8.2-8 11.3-1.6z" fill="#fff"/>',
  cartes100: '<rect x="19" y="22" width="22" height="26" rx="3" fill="#fff" opacity=".7" transform="rotate(-10 30 35)"/><rect x="29" y="19" width="22" height="26" rx="3" fill="#fff"/><text x="40" y="37" text-anchor="middle" font-family="Archivo P,sans-serif" font-weight="800" font-size="11" fill="#1F7BE0">100</text>',
  acquis50: '<path d="M22 46h26M24 42h22M26 26h18v16H26zM22 26l13-8 13 8z" fill="#fff"/><path d="M30 28v12M35 28v12M40 28v12" stroke="#17A46C" stroke-width="2.5"/>',
  semaines4: '<path d="M35 14c1.5 6 7.5 9 10 14 3 6-.5 15-10 17-9.5-2-13-11-10-17 1.3-2.4 3-3.8 4-6.3 1 2.4.8 4.2 0 6.3 3-2 5.3-6.3 6-14z" fill="#fff"/><text x="35" y="40" text-anchor="middle" font-family="Archivo P,sans-serif" font-weight="800" font-size="13" fill="#FF7A2E">4</text>',
  parfait: '<text x="35" y="42" text-anchor="middle" font-family="Archivo P,sans-serif" font-weight="800" font-size="19" fill="#fff">100</text>',
  niv10: '<path d="M14 36h10l5-11 7 22 6-15 3 4h11" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
};
function medaille(id) {
  var c = COUL_BADGE[id] || "#0E8F87";
  return '<svg class="medaille" viewBox="0 0 70 70" aria-hidden="true"><path d="M35 3 61 18v34L35 67 9 52V18z" fill="' + c + '" stroke="var(--trait)" stroke-width="3" stroke-linejoin="round"/>' +
    '<path d="M35 9 56 21v28L35 61 14 49V21z" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="2.5"/>' + (GLYPHE[id] || "") + '</svg>';
}
function badgeHTML(b, on, neuf) {
  return '<div class="badge' + (on ? ' on' : '') + (neuf ? ' neuf' : '') + '">' + medaille(b.id) + '<b>' + esc(b.nom) + '</b><small>' + esc(b.txt) + '</small></div>';
}

/* ============================================================
   ACCUEIL
   ============================================================ */
var ouverts = {};   /* chapitres dépliés dans le parcours */
function rendreAccueil() {
  var dues = cartesDues(), pro = prochaineLecon(), vues = cartesVues();
  var h = '<div class="heros">' + blot(!pro && !dues.length ? "dort" : "", 104, "accueil") +
    '<div class="bulle" role="status">' + esc(messageGlobule(dues, pro)) + '</div></div>';
  if (pro) {
    var c = pro.ch;
    h += '<div class="jour" style="--pri:' + MAT[c.mat].coul + '">' +
      '<h1 id="t-accueil">' + (etat.lecons[pro.id] ? "Leçon suivante" : (leconsChap(c) ? "Leçon suivante" : "Nouvelle leçon")) + '</h1>' +
      '<p class="lecon-s">' + esc(MAT[c.mat].nom) + ' · Chap. ' + c.num + ', leçon ' + (pro.n + 1) + ' / ' + c.lecons.length + '<b>' + esc(pro.titre) + '</b></p>' +
      '<div class="compteurs">' +
      '<div><b>' + minutesDe(pro) + '</b><span>minutes</span></div>' +
      '<div><b>' + pro.cartes.length + '</b><span>cartes</span></div>' +
      '<div><b>' + pro.qcm.length + '</b><span>QCM</span></div></div>' +
      '<button class="btn large" data-lecon="' + pro.id + '">Commencer la leçon</button>' +
      (!stockageOk ? '<div class="alerte" role="status">Ce navigateur n\'enregistre rien (navigation privée ?) : ta progression sera perdue à la fermeture</div>' : '') +
      '</div>';
  } else {
    h += '<div class="jour"><h1 id="t-accueil">Toutes les leçons sont vues</h1><p>Restent les révisions et les examens de chapitre</p></div>';
  }
  if (dues.length) {
    h += '<div class="carte revoir">' + ic("cerveau") + '<div class="l-txt"><b>' + pluriel(dues.length, "carte à revoir", "cartes à revoir") + '</b>' + (dues.length > 20 ? '<span>Par paquets de 20</span>' : '') + '</div><button class="btn safran" data-reviser>Réviser</button></div>';
  } else if (vues.length >= 4) {
    h += '<div class="carte revoir">' + ic("cible") + '<div class="l-txt"><b>Rien à revoir pour l\'instant</b><span>Cartes et vrai / faux, boîtes inchangées</span></div><button class="btn sec" data-libre>S\'entraîner</button></div>';
  }
  h += '<div class="seg mats" role="group" aria-label="Matière">' + ORDRE_MAT.map(function (m) {
    return '<button data-mat="' + m + '" aria-pressed="' + ((etat.mat || "bc") === m) + '">' + esc(MAT[m].court) + '</button>';
  }).join("") + '</div>' + parcoursHTML(etat.mat || "bc", pro);
  document.getElementById("v-accueil").innerHTML = h;
  brancherAccueil(dues, pro);
  majBarre();
}
function brancherAccueil(dues, pro) {
  var v = document.getElementById("v-accueil");
  v.querySelectorAll("[data-lecon]").forEach(function (b) { b.onclick = function () { demarrerLecon(LECON[b.getAttribute("data-lecon")]); }; });
  v.querySelectorAll("[data-reviser]").forEach(function (b) { b.onclick = demarrerRevision; });
  v.querySelectorAll("[data-libre]").forEach(function (b) { b.onclick = demarrerLibre; });
  v.querySelectorAll("[data-mat]").forEach(function (b) { b.onclick = function () { etat.mat = b.getAttribute("data-mat"); enregistrer(); rendreAccueil(); }; });
  v.querySelectorAll("[data-chap]").forEach(function (b) {
    b.onclick = function () { var id = b.getAttribute("data-chap"); ouverts[id] = !estOuvert(CHAP[id], prochaineLecon()); rendreAccueil(); var e = document.getElementById("chap-" + id); if (e) e.scrollIntoView({ block: "start", behavior: mouvementOk() ? "smooth" : "auto" }); };
  });
  v.querySelectorAll("[data-noeud]").forEach(function (b) { b.onclick = function () { ouvrirDepart(b.getAttribute("data-noeud")); }; });
  v.querySelectorAll("[data-exam]").forEach(function (b) { b.onclick = function () { ouvrirDepartExamen(b.getAttribute("data-exam")); }; });
  var g = v.querySelector(".heros .blot");
  if (g) g.onclick = function () { animerBlot(g, "saute"); son("ok"); var bu = v.querySelector(".bulle"); if (bu) bu.textContent = messageGlobule(dues, pro); };
}
function estOuvert(c, pro) {
  if (ouverts[c.id] !== undefined) return ouverts[c.id];
  if (pro && pro.ch.mat === c.mat) return pro.ch === c;
  return c === CHAPITRES.filter(function (x) { return x.mat === c.mat && leconsChap(x) < x.lecons.length; })[0];
}

/* ---------- le parcours : un chapitre = une unité, une leçon = un nœud ---------- */
var DECALAGES = [0, 62, 88, 62, 0, -62, -88, -62];
function parcoursHTML(m, pro) {
  var h = "";
  CHAPITRES.filter(function (c) { return c.mat === m; }).forEach(function (c) {
    var faits = leconsChap(c), ouvert = estOuvert(c, pro), ex = etat.examens[c.id];
    h += '<button class="chap' + (ouvert ? ' ouvert' : '') + '" id="chap-' + c.id + '" data-chap="' + c.id + '" aria-expanded="' + ouvert + '" style="--mc:' + MAT[m].coul + '">' +
      '<span style="flex:1;min-width:0"><span class="c-n">Chapitre ' + c.num + '</span><span class="c-t">' + esc(c.titre) + '</span>' +
      '<span class="c-p">' + faits + ' / ' + c.lecons.length + ' leçons' + (ex ? ' · examen ' + etoiles(ex.et) : '') + '</span></span>' +
      '<span class="c-ic">' + (faits === c.lecons.length ? ic("check") : Math.round(faits / c.lecons.length * 100) + '%') + '</span></button>';
    if (!ouvert) return;
    var noeuds = c.lecons.map(function (l) { return { l: l }; }).concat([{ exam: true }]);
    var H = 112, n = noeuds.length, pts = [], html = "", masc = "";
    noeuds.forEach(function (nd, i) {
      var x = DECALAGES[i % 8], y = i * H + H / 2 + 14;
      pts.push((150 + x) + "," + y);
      var cote = x > 30 ? "gauche" : x < -30 ? "droite" : "";
      if (nd.exam) {
        var e = etat.examens[c.id];
        html += '<div class="noeud palier ' + (e ? "n-fait" : faits === c.lecons.length ? "courant" : "dispo") + ' ' + cote + '" style="top:' + (y - 36) + 'px;left:calc(50% + ' + (x - 36) + 'px)">' +
          '<button class="n-btn" data-exam="' + c.id + '" aria-label="Examen du chapitre ' + c.num + '">' + ic("coffre") + '</button>' +
          '<span class="n-lib">Examen du chapitre' + (e ? '<br>' + etoiles(e.et) : '') + '</span></div>';
        return;
      }
      var l = nd.l, fait = !!etat.lecons[l.id], cour = pro === l;
      html += '<div class="noeud ' + (fait ? "n-fait" : cour ? "courant" : "dispo") + ' ' + cote + '" style="top:' + (y - 36) + 'px;left:calc(50% + ' + (x - 36) + 'px)">' +
        (cour ? '<span class="bulle-go">Commencer</span>' : '') +
        '<button class="n-btn" data-noeud="' + l.id + '" aria-label="Leçon ' + (l.n + 1) + ' : ' + esc(l.titre) + (fait ? ', faite' : '') + '">' + (fait ? ic("check") : cour ? ic("etoile") : '<span style="font-family:var(--titre);font-size:1.5rem">' + (l.n + 1) + '</span>') + '</button>' +
        (cour ? '' : '<span class="n-lib">' + esc(l.titre) + '</span>') + '</div>';
      if (cour) masc = '<div class="chemin-blot" style="top:' + (y - 56) + 'px;left:calc(50% + ' + (x + (x >= 0 ? -1 : 1) * 104 - 42) + 'px)">' + blot("", 80) + '</div>';
    });
    var hauteur = n * H + 30;
    var faitsPts = Math.min(n, faits + 1);
    h += '<div class="chemin" style="height:' + hauteur + 'px;--mc:' + MAT[m].coul + '">' +
      '<svg class="chemin-trace" viewBox="0 0 300 ' + hauteur + '" width="300" height="' + hauteur + '" aria-hidden="true">' +
      '<polyline points="' + pts.join(" ") + '" class="t-fond"/>' +
      (faits > 0 ? '<polyline points="' + pts.slice(0, faitsPts).join(" ") + '" class="t-fait"/>' : '') +
      '</svg>' + html + masc + '</div>';
  });
  return h;
}


/* ---------- transitions entre les écrans (comme Wordsmith) ----------
   transition(type, maj) : la mise à jour passe dans une transition de vue (data-vt sur <html> le temps
   du passage, styles dans ajouts.css) ; en mode léger ou sous « réduire les animations », jamais de
   coupure : la nouvelle vue monte en fondu (LEGER.fondu de leger.js) ; navigateur sans transition de
   vue : elle se fait tout de suite, les animations d'entrée des écrans prennent le relais. */
function calmeMv() { var R = document.documentElement; return !R.classList.contains("mo") || R.classList.contains("leger"); }
var fonduEnCours = false;
function fonduPossible() { return !!(window.LEGER && window.LEGER.fondu) && !document.hidden && !fonduEnCours; }
function fondu(maj, el) {
  if (!fonduPossible()) { maj(); return; }
  fonduEnCours = true;
  var t = null;
  try { t = window.LEGER.fondu(maj, { el: el }); } catch (e) { fonduEnCours = false; throw e; }
  function fin() { fonduEnCours = false; }
  if (t && t.finished) t.finished.then(fin, fin); else fin();
}
/* petit élément (fenêtre, pied de la séance, bulle du lexique) : un fondu d'opacité, seulement en mode calme */
function apparait(el, ms, de) {
  if (!el || !el.animate || !calmeMv() || document.hidden || fonduEnCours) return;
  try { el.animate([{ opacity: de || 0 }, { opacity: 1 }], { duration: ms || 180, easing: "ease-out" }); } catch (e) {}
}
function transition(type, maj) {
  var R = document.documentElement;
  if (!type) { maj(); return; }
  if (calmeMv()) { fondu(maj); return; }
  if (document.hidden || !document.startViewTransition) { maj(); return; }
  R.setAttribute("data-vt", type);
  var vt;
  try { vt = document.startViewTransition(maj); } catch (e) { R.removeAttribute("data-vt"); maj(); return; }
  vt.ready.catch(function () {});
  function fin() { if (R.getAttribute("data-vt") === type) R.removeAttribute("data-vt"); }
  vt.finished.then(fin, fin);
}

/* ---------- feuille du bas : départ d'une leçon ou d'un examen ---------- */
var modale = document.getElementById("modale"), jetonModale = 0;
function ouvrirModale(html) {
  jetonModale++;
  document.getElementById("m-corps").innerHTML = html;
  modale.classList.add("on");
  apparait(modale, 200);
  document.body.classList.add("sans-ia");
  history.pushState({ fiche: 1 }, "");
  modale.querySelector(".fermer").focus();
}
function fermerModale(retour) {
  if (!modale.classList.contains("on") || modale._ferme === jetonModale) return;
  var j = modale._ferme = jetonModale;
  transition("fiche", function () {
    if (j !== jetonModale) return;   /* une autre feuille s'est ouverte entre-temps */
    modale.classList.remove("on");
    if (!S) document.body.classList.remove("sans-ia");
  });
  if (!retour) history.back();
}
modale.addEventListener("click", function (e) { if (e.target === modale || e.target.classList.contains("fermer")) fermerModale(); });
function ouvrirDepart(id) {
  var l = LECON[id], c = l.ch, fait = etat.lecons[id];
  var acq = l.cartes.filter(function (k) { return suivi(k.id).b >= MAITRISE; }).length;
  ouvrirModale('<div class="depart" style="--mc:' + MAT[c.mat].coul + '"><span class="d-tag">Chap. ' + c.num + ' · leçon ' + (l.n + 1) + ' / ' + c.lecons.length + '</span>' +
    '<h3>' + esc(l.titre) + '</h3><p class="muted petit" style="margin:0">' + esc(c.titre) + '</p>' +
    '<div class="d-info"><span class="puce">≈ ' + minutesDe(l) + ' min</span><span class="puce">' + pluriel(l.cartes.length, "carte") + '</span><span class="puce">' + l.qcm.length + ' QCM</span>' +
    (fait ? '<span class="puce">déjà faite · ' + acq + ' carte' + (acq > 1 ? 's' : '') + ' acquise' + (acq > 1 ? 's' : '') + '</span>' : '') + '</div>' +
    '<div class="actions"><button class="btn large" id="d-go">' + (fait ? "Refaire la leçon" : "Commencer") + '</button>' +
    '<button class="btn sec large" id="d-lire">Seulement relire le cours</button></div></div>');
  document.getElementById("d-go").onclick = function () { fermerModale(); setTimeout(function () { demarrerLecon(l); }, 30); };
  document.getElementById("d-lire").onclick = function () { fermerModale(); setTimeout(function () { ouvrirLecture(l); }, 30); };
}
function ouvrirDepartExamen(cid) {
  var c = CHAP[cid], e = etat.examens[cid], faits = leconsChap(c);
  ouvrirModale('<div class="depart" style="--mc:' + MAT[c.mat].coul + '"><span class="d-tag">Examen · chapitre ' + c.num + '</span>' +
    '<h3>' + esc(c.titre) + '</h3>' +
    '<p>' + c.examen.length + ' QCM type concours : cinq propositions, de une à cinq vraies. Barème : 1 point sans erreur, 0,5 pour une erreur, 0,2 pour deux, 0 au-delà</p>' +
    (e ? '<p class="muted petit">Meilleur score : ' + fmt(e.best) + ' / ' + c.examen.length + ' ' + etoiles(e.et) + '</p>' : '') +
    (faits < c.lecons.length ? '<p class="muted petit">Leçons du chapitre faites : ' + faits + ' / ' + c.lecons.length + '</p>' : '') +
    '<div class="actions"><button class="btn large" id="d-go">' + (e ? "Repasser l'examen" : "Passer l'examen") + '</button></div></div>');
  document.getElementById("d-go").onclick = function () { fermerModale(); setTimeout(function () { demarrerExamen(c); }, 30); };
}
function fmt(x) { return String(Math.round(x * 10) / 10).replace(".", ","); }

/* ============================================================
   ONGLET COURS : tout relire, chercher
   ============================================================ */
var filtre = "", vueCours = "lecons";
function rendreCours() {
  var v = document.getElementById("v-cours");
  if (!v.querySelector("#filtre")) {
    v.innerHTML = '<h2 id="t-cours" style="margin-top:6px">Le cours</h2>' +
      (NB_LEXIQUE ? '<div class="seg" role="group" aria-label="Affichage" style="margin-bottom:10px"><button data-vc="lecons">Leçons</button><button data-vc="lexique">Lexique</button></div>' : '') +
      '<label class="sr" for="filtre">Chercher</label><input id="filtre" class="filtre" type="search" autocomplete="off" spellcheck="false">' +
      '<div id="biblio" class="biblio"></div>';
    var f = v.querySelector("#filtre");
    f.value = filtre;
    f.addEventListener("input", function () { filtre = f.value; rendreBiblio(); });
    v.querySelectorAll("[data-vc]").forEach(function (b) { b.onclick = function () { vueCours = b.getAttribute("data-vc"); rendreBiblio(); }; });
  }
  rendreBiblio();
}
function rendreBiblio() {
  var v = document.getElementById("v-cours");
  v.querySelectorAll("[data-vc]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-vc") === vueCours); });
  document.getElementById("filtre").placeholder = vueCours === "lexique" ? "Chercher un mot (ATP, néphron, chiral…)" : "Chercher (mitochondrie, ATP, valve…)";
  var q = norm(filtre), h = "", el = document.getElementById("biblio");
  if (vueCours === "lexique") {
    if (lexPret) return rendreLexique();
    el.innerHTML = '<p class="muted">Chargement du lexique…</p>';
    return chargerLexique().then(function () { if (vueCours === "lexique") rendreLexique(); }, function () { el.innerHTML = '<p class="muted">Le lexique n\'a pas pu être chargé : il faut une connexion la première fois</p>'; });
  }
  if (q.length >= 3 && !LECONS[0].t) {
    el.innerHTML = '<p class="muted">Chargement de la recherche…</p>';
    return charger("recherche").then(function (t) {
      CHAPITRES.forEach(function (c) { c.lecons.forEach(function (l, i) { l.t = (t[c.id] || [])[i] || ""; }); });
      rendreBiblio();
    }, function () { el.innerHTML = '<p class="muted">La recherche n\'a pas pu être chargée : il faut une connexion la première fois</p>'; });
  }
  if (q.length >= 3) {
    var res = [];
    LECONS.forEach(function (l) {
      var t = texteDe(l), nt = norm(t), i = nt.indexOf(q), dansTitre = norm(l.titre).indexOf(q) >= 0;
      if (i < 0 && !dansTitre) return;
      var a = Math.max(0, i - 60), extrait = i >= 0 ? (a ? "…" : "") + t.slice(a, i + q.length + 90) + "…" : "";
      res.push({ l: l, x: extrait, p: dansTitre ? 0 : 1 });
    });
    res.sort(function (a, b) { return a.p - b.p; });
    h = res.length ? '<p class="petit muted">' + pluriel(res.length, "leçon trouvée", "leçons trouvées") + '</p>' + res.slice(0, 40).map(function (r) {
      return '<button class="resultat" data-lire="' + r.l.id + '"><small>' + esc(MAT[r.l.ch.mat].court) + ' · chap. ' + r.l.ch.num + '</small><b>' + esc(r.l.titre) + '</b>' + (r.x ? '<span>' + esc(r.x) + '</span>' : '') + '</button>';
    }).join("") : '<p class="muted">Rien trouvé pour « ' + esc(filtre) + ' »</p>';
  } else {
    ORDRE_MAT.forEach(function (m) {
      h += '<p class="mat-t">' + esc(MAT[m].nom) + '</p>';
      CHAPITRES.filter(function (c) { return c.mat === m; }).forEach(function (c) {
        h += '<details class="carte liste" style="--mc:' + MAT[m].coul + '"><summary><div class="liste-t"><b>' + c.num + '. ' + esc(c.titre) + '</b><small>' + leconsChap(c) + ' / ' + c.lecons.length + '</small></div></summary>' +
          '<ul class="lecons-l"><li><button class="l-li" data-prereq="' + c.id + '"><span class="l-ok">' + ic("livre") + '</span>Les bases du lycée</button></li>' +
          c.lecons.map(function (l) {
            return '<li><button class="l-li" data-lire="' + l.id + '"><span class="l-ok' + (etat.lecons[l.id] ? ' on' : '') + '">' + (etat.lecons[l.id] ? ic("check") : '') + '</span>' + (l.n + 1) + '. ' + esc(l.titre) + '<small>' + minutesDe(l) + ' min</small></button></li>';
          }).join("") + '</ul></details>';
      });
    });
  }
  el.innerHTML = h;
  el.querySelectorAll("[data-lire]").forEach(function (b) { b.onclick = function () { ouvrirLecture(LECON[b.getAttribute("data-lire")]); }; });
  el.querySelectorAll("[data-prereq]").forEach(function (b) { b.onclick = function () { ouvrirPrerequis(CHAP[b.getAttribute("data-prereq")]); }; });
}
/* index alphabétique du lexique */
function cleTri(s) { return norm(s).replace(/^[^a-z0-9]+/, ""); }
function rendreLexique(cible) {
  var q = norm(filtre), el = document.getElementById("biblio");
  var tous = Object.keys(LEX).map(function (id) { return LEX[id]; }).sort(function (a, b) { return cleTri(a.mot) < cleTri(b.mot) ? -1 : 1; });
  var liste = q ? tous.filter(function (e) { return norm(e.mot + " " + (e.mots || []).join(" ") + " " + e.def).indexOf(q) >= 0; }) : tous;
  var lettres = []; tous.forEach(function (e) { var L = cleTri(e.mot).charAt(0).toUpperCase(); if (lettres.indexOf(L) < 0) lettres.push(L); });
  var h = '<p class="petit muted">' + pluriel(tous.length, "mot") + '</p>';
  if (!q) h += '<div class="lettres">' + lettres.map(function (L) { return '<a href="#lx-' + L + '">' + L + '</a>'; }).join("") + '</div>';
  var lettre = "";
  h += liste.length ? liste.map(function (e) {
    var L = cleTri(e.mot).charAt(0).toUpperCase(), t = "";
    if (!q && L !== lettre) { lettre = L; t = '<p class="lx-lettre" id="lx-' + L + '">' + L + '</p>'; }
    var l = lexLecon(e), v = (e.voir || []).filter(function (x) { return LEX[x]; });
    return t + '<details class="carte lx" id="lx-' + e.id + '" style="--mc:' + MAT[e.mat].coul + '"' + (cible === e.id ? ' open' : '') + '><summary><b>' + esc(e.mot) + '</b><span class="lx-mat">' + esc(MAT[e.mat].court) + '</span></summary>' +
      '<p class="lx-def">' + esc(e.def) + '</p>' +
      (e.place ? '<p class="lx-sec"><span class="lbl">Où ça intervient</span>' + esc(e.place) + '</p>' : '') +
      (e.piege ? '<p class="lx-sec glpiege"><span class="lbl">Attention</span>' + esc(e.piege) + '</p>' : '') +
      (v.length ? '<div class="lx-sec"><span class="lbl">Voir aussi</span><div class="glvoir">' + v.map(function (x) { return '<button data-lxv="' + x + '">' + esc(LEX[x].mot) + '</button>'; }).join("") + '</div></div>' : '') +
      (l ? '<button class="lien" data-lire="' + l.id + '">Lire la leçon : ' + esc(l.titre) + ' →</button>' : '') + '</details>';
  }).join("") : '<p class="muted">Aucun mot ne correspond</p>';
  el.innerHTML = h;
  el.querySelectorAll("[data-lire]").forEach(function (b) { b.onclick = function () { ouvrirLecture(LECON[b.getAttribute("data-lire")]); }; });
  el.querySelectorAll("[data-lxv]").forEach(function (b) { b.onclick = function () {
    var id = b.getAttribute("data-lxv");
    if (q) { filtre = ""; document.getElementById("filtre").value = ""; }
    rendreLexique(id);
    var d = document.getElementById("lx-" + id); if (d) d.scrollIntoView({ block: "center", behavior: mouvementOk() ? "smooth" : "auto" });
  }; });
  if (cible) { var d0 = document.getElementById("lx-" + cible); if (d0) d0.scrollIntoView({ block: "center" }); }
}

/* ============================================================
   PROFIL
   ============================================================ */
function rendreProfil() {
  var xp = etat.xp || 0, n = niveau(xp), bas = seuil(n), haut = seuil(n + 1);
  var compte = [0, 0, 0, 0, 0, 0];
  CARTES.forEach(function (k) { var b = suivi(k.id).b; if (b > 0) compte[Math.min(6, b) - 1]++; });
  var max = Math.max.apply(null, compte.concat([1]));
  var noms = ["1 j", "3 j", "7 j", "14 j", "30 j", "60 j"];
  var tot = 0, ok = 0;
  CARTES.forEach(function (k) { var s = suivi(k.id); tot += s.ok + s.ko; ok += s.ok; });
  var prochain = ACCESSOIRES.filter(function (a) { return a.niv > n; })[0];
  var parChap = ORDRE_MAT.map(function (m) {
    return '<p class="mat-t">' + esc(MAT[m].nom) + '</p><ul class="par-chap" style="--mc:' + MAT[m].coul + '">' + CHAPITRES.filter(function (c) { return c.mat === m; }).map(function (c) {
      var nk = 0, a = 0; c.lecons.forEach(function (l) { l.cartes.forEach(function (k) { nk++; if (suivi(k.id).b >= MAITRISE) a++; }); });
      var e = etat.examens[c.id];
      return '<li><span><span>' + c.num + '. ' + esc(c.titre) + '</span><span>' + a + ' / ' + nk + (e ? ' ' + etoiles(e.et) : '') + '</span></span><div class="jauge"><i style="width:' + Math.round(a / Math.max(1, nk) * 100) + '%"></i></div></li>';
    }).join("") + '</ul>';
  }).join("");
  var h = '<div class="carte profil" style="margin-top:18px">' + blot("joie", 92) + '<div style="flex:1"><div class="p-t" id="t-profil">Niveau ' + n + '<br>' + esc(titre(n)) + '</div>' +
    '<div class="niv" style="margin:8px 0 6px"><span class="niv-xp">' + (xp - bas) + ' / ' + (haut - bas) + ' XP</span></div>' +
    '<div class="jauge"><i style="width:' + Math.round((xp - bas) / (haut - bas) * 100) + '%"></i></div>' +
    (prochain ? '<p class="petit muted" style="margin:8px 0 0">Niveau ' + prochain.niv + ' : Globule gagne ' + prochain.nom + '</p>' : '') + '</div></div>' +
    '<h2>Statistiques</h2><div class="tuiles">' +
    '<div class="tuile">' + ic("feu", "c-feu") + '<div><b>' + serie() + '</b><span>semaines d\'affilée</span></div></div>' +
    '<div class="tuile">' + ic("livre") + '<div><b>' + nbLecons() + ' / ' + LECONS.length + '</b><span>leçons faites</span></div></div>' +
    '<div class="tuile">' + ic("cerveau") + '<div><b>' + nbAcquises() + '</b><span>cartes acquises</span></div></div>' +
    '<div class="tuile">' + ic("cible") + '<div><b>' + (tot ? Math.round(ok / tot * 100) + ' %' : '—') + '</b><span>de réussite</span></div></div></div>' +
    '<h2>Tes boîtes de révision</h2><div class="carte">' +
    '<div class="boites" role="img" aria-label="Répartition des cartes par boîte">' +
    compte.map(function (c) { return '<div class="boite"><b>' + c + '</b><div class="barre" style="height:' + Math.round(c / max * 108) + 'px"></div></div>'; }).join("") +
    '</div><div class="boites-l">' + noms.map(function (x, i) { return '<span>boîte ' + (i + 1) + '<br>' + x + '</span>'; }).join("") + '</div>' +
    '<p class="petit muted" style="margin:12px 0 0">Une carte est acquise à partir de la boîte 4 (revue tous les 14 jours ou plus). ' + pluriel(cartesVues().length, "carte vue", "cartes vues") + ' sur ' + CARTES.length + '</p></div>' +
    '<h2>Cartes acquises par chapitre</h2><div class="carte">' + parChap + '</div>' +
    '<h2>Badges</h2><div class="carte"><div class="badges">' + BADGES.map(function (b) { return badgeHTML(b, etat.badges[b.id]); }).join("") + '</div></div>' +
    '<h2>Thème</h2><div class="themes" role="group" aria-label="Choisir un thème">' + THEMES.map(function (t) {
      var reel = t.id === "auto" ? null : t;
      var ap = reel ? 'background:' + reel.fond : 'background:linear-gradient(135deg,#F2F5F8 50%,#0C1620 50%)';
      return '<button class="theme" data-theme-choix="' + t.id + '" aria-pressed="' + ((etat.theme || "auto") === t.id) + '"><span class="apercu" style="' + ap + '">' +
        (reel ? '<span style="position:absolute;left:8px;top:8px;width:16px;height:16px;border-radius:5px;background:' + reel.pri + ';border:2px solid rgba(0,0,0,.6)"></span><span style="position:absolute;left:28px;top:8px;width:16px;height:16px;border-radius:5px;background:' + reel.acc + ';border:2px solid rgba(0,0,0,.6)"></span>' : '') +
        blot("", 44) + '</span>' + esc(t.nom) + '</button>';
    }).join("") + '</div>' +
    '<h2>Réglages</h2><div class="carte reglage"><label class="actif" style="margin-top:0"><input type="checkbox" id="son"' + (etat.son === false ? '' : ' checked') + '> Sons et vibrations</label></div>' +
    '<details class="carte aide" style="margin-top:14px"><summary><h2>Comment ça marche</h2></summary><ol class="methode">' +
    '<li><b>Une leçon</b> (5 à 15 minutes) : les bases du lycée à avoir en tête, le cours à lire, l\'essentiel en quelques phrases, puis ses cartes et deux ou trois QCM</li>' +
    '<li><b>Les cartes</b> : une question, tu réponds dans ta tête, tu retournes la carte, tu dis si tu savais</li>' +
    '<li><b>Les révisions</b> : chaque carte revient après 1, 3, 7, 14, 30 puis 60 jours. Une erreur la fait revenir le lendemain. Pas de séance quotidienne : les cartes attendent</li>' +
    '<li><b>Les QCM</b> sont au format des concours de santé : cinq propositions, de une à cinq vraies, 1 point sans erreur, 0,5 avec une erreur, 0,2 avec deux, 0 au-delà</li>' +
    '<li><b>L\'examen</b> de fin de chapitre : une dizaine de QCM sur tout le chapitre, noté en étoiles</li>' +
    '<li><b>Le contenu</b> : le début de la première année de santé, commun à toutes les facultés (biologie cellulaire, biochimie, anatomie et physiologie, chimie générale et organique). Il ne remplace pas les cours de faculté</li></ol></details>' +
    '<details class="carte aide" style="margin-top:14px"><summary><h2>Changer de téléphone</h2></summary>' +
    '<div class="actions"><button class="btn sec" id="exporter">Exporter ma progression</button><button class="btn sec" id="charger">Importer un fichier</button></div>' +
    '<p class="petit muted" id="msg-imp" style="margin:10px 0 0" aria-live="polite"></p></details>' +
    '<details class="carte aide" style="margin-top:14px"><summary><h2>Accès</h2></summary><p>Pouls s\'ouvre ici sans mot de passe. Verrouiller ne touche pas à ta progression</p>' +
    '<div class="actions"><button class="btn sec" id="verrouiller">Verrouiller sur cet appareil</button></div></details>';
  document.getElementById("v-profil").innerHTML = h;
  document.getElementById("verrouiller").onclick = function () {
    if (!confirm("Verrouiller Pouls ? Le mot de passe sera redemandé à la prochaine ouverture")) return;
    try { localStorage.removeItem("hub-reserve"); } catch (e) {}   /* retire aussi Pouls de la page d'accueil commune */
    (window.poulsOublier ? window.poulsOublier() : Promise.resolve()).then(function () { location.reload(); });
  };
  document.getElementById("exporter").onclick = function () { Stockage.exporter(etat); annonce("Progression exportée"); };
  document.getElementById("charger").onclick = function () { document.getElementById("f-import").click(); };
  document.getElementById("son").onchange = function () { etat.son = this.checked; enregistrer(); if (this.checked) son("ok"); };
  document.querySelectorAll("[data-theme-choix]").forEach(function (b) {
    b.onclick = function () {
      etat.theme = b.getAttribute("data-theme-choix"); enregistrer(); transition("theme", appliquerTheme);
      document.querySelectorAll("[data-theme-choix]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
      animerBlot(b.querySelector(".blot"), "saute"); son("ok");
    };
  });
  majBarre();
}
document.getElementById("f-import").addEventListener("change", function (e) {
  var f = e.target.files[0]; if (!f) return;
  var r = new FileReader();
  r.onload = function () {
    var m = document.getElementById("msg-imp");
    try {
      var nouv = Stockage.valider(JSON.parse(r.result));
      if ((Object.keys(etat.cartes).length || Object.keys(etat.lecons).length) && !confirm("Remplacer la progression de cet appareil par celle du fichier ?")) { e.target.value = ""; return; }
      etat = nouv; enregistrer(); appliquerTheme(); rendreTout(); montrer("accueil"); annonce("Progression importée");
    } catch (err) { if (m) m.textContent = "Ce fichier n'est pas une progression Pouls"; }
    e.target.value = "";
  };
  r.readAsText(f);
});

function rendreTout() { rendreAccueil(); rendreCours(); rendreProfil(); majBarre(); }
var ORDRE_VUES = ["accueil", "cours", "profil"], vueCourante = "accueil";
function montrer(v) {
  var a = ORDRE_VUES.indexOf(vueCourante), b = ORDRE_VUES.indexOf(v);
  vueCourante = v;
  document.documentElement.setAttribute("data-vt-sens", b < a ? "arriere" : "avant");
  transition(a === b || S ? "" : "onglet", function () { montrerVue(v); });
}
function montrerVue(v) {
  document.querySelectorAll(".vue").forEach(function (s) { s.classList.toggle("on", s.id === "v-" + v); });
  document.querySelectorAll("nav.bas button").forEach(function (b) {
    if (b.getAttribute("data-vue") === v) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
  });
  if (v === "accueil") rendreAccueil(); else if (v === "cours") rendreCours(); else rendreProfil();
  window.scrollTo(0, 0);
}
document.querySelectorAll("nav.bas button").forEach(function (b) { b.onclick = function () { montrer(b.getAttribute("data-vue")); }; });

/* ============================================================
   SÉANCES
   - leçon : bases du lycée (première leçon du chapitre), lire,
     l'essentiel, les cartes de la leçon, ses QCM, bilan ;
   - révision : les cartes dues (20 au plus) et quelques vrai / faux ;
   - entraînement libre : cartes et vrai / faux déjà vus, boîtes inchangées ;
   - examen : les QCM de fin de chapitre ;
   - lecture : le cours seul, sans exercice.
   Une carte ratée revient une fois, à la fin de la séance.
   ============================================================ */
var S = null;
var seanceEl = document.getElementById("seance"), corps = document.getElementById("s-corps");

/* l'écran de séance monte par-dessus l'accueil ; le contenu de la première étape est déjà en place */
function ouvrirSeance() {
  majCombo();
  history.pushState({ seance: 1 }, "");
  corps.textContent = "";
  var s0 = S;
  transition("seance", function () {
    if (S !== s0 || !S) return;
    jetonModale++;
    modale.classList.remove("on");
    seanceEl.classList.add("on");
    document.body.classList.add("sans-ia", "en-seance");
    document.body.style.overflow = "hidden";
    etape();
  });
}
function nouvelleS(type, etapes, extra) {
  var s = { type: type, etapes: etapes, j: 0, reprises: {}, bons: 0, total: 0, rates: [], xp: 0, combo: 0, comboMax: 0, xpAvant: etat.xp || 0, points: 0, nq: 0 };
  for (var k in (extra || {})) s[k] = extra[k];
  return s;
}
function demarrerLecon(l) {
  var c = l.ch, et = [];
  if (l.n === 0 || !c.lecons.some(function (x) { return etat.lecons[x.id]; })) et.push({ k: "prerequis" });
  et.push({ k: "lire" }, { k: "retenir" });
  l.cartes.forEach(function (k) { et.push({ k: "carte", id: k.id, nouveau: !etat.cartes[k.id] }); });
  melange(l.qcm).forEach(function (q) { et.push({ k: "qcm", q: q }); });
  S = nouvelleS("lecon", et, { l: l });
  etat.derniere = l.id; if (etat.mat !== c.mat) etat.mat = c.mat;
  enregistrer();
  ouvrirSeance();
}
var PAQUET = 20;
function vfDe(lecons, n) {
  var pool = []; lecons.forEach(function (l) { pool = pool.concat(l.vf); });
  return melange(pool).slice(0, n).map(function (x) { return { k: "vf", x: x }; });
}
function leconsVues() { return LECONS.filter(function (l) { return etat.lecons[l.id]; }); }
function demarrerRevision() {
  var dues = cartesDues().slice(0, PAQUET);
  if (!dues.length) return;
  var et = melange(dues).map(function (k) { return { k: "carte", id: k.id }; });
  var lec = []; dues.forEach(function (k) { if (lec.indexOf(k.l) < 0 && etat.lecons[k.l.id]) lec.push(k.l); });
  var vf = vfDe(lec, Math.min(5, Math.floor(dues.length / 4)));
  vf.forEach(function (v) { et.splice(Math.floor(Math.random() * (et.length + 1)), 0, v); });
  S = nouvelleS("revision", et);
  ouvrirSeance();
}
var LIBRE_N = 14;
function demarrerLibre() {
  var d = aujourdhui();
  var vues = cartesVues().map(function (k) { var s = suivi(k.id); return { k: k, p: (7 - s.b) * 1.2 + Math.max(0, s.ko * 2 - s.ok) + Math.random() * 4 }; })
    .sort(function (a, b) { return b.p - a.p; }).slice(0, 10).map(function (x) { return { k: "carte", id: x.k.id }; });
  var et = melange(vues.concat(vfDe(leconsVues(), LIBRE_N - vues.length)));
  if (!et.length) return;
  S = nouvelleS("libre", et);
  ouvrirSeance();
}
function demarrerExamen(c) {
  S = nouvelleS("examen", melange(c.examen).map(function (q) { return { k: "qcm", q: q }; }), { c: c });
  ouvrirSeance();
}
function ouvrirLecture(l) {
  S = nouvelleS("lecture", [{ k: "lire" }, { k: "retenir" }], { l: l });
  ouvrirSeance();
}
function ouvrirPrerequis(c) {
  S = nouvelleS("lecture", [{ k: "prerequis" }], { l: c.lecons[0], seulPrereq: true });
  ouvrirSeance();
}

function progres() {
  document.getElementById("s-prog").style.width = Math.min(100, Math.round(S.j / Math.max(1, S.etapes.length) * 100)) + "%";
}
function etape() {
  progres();
  seanceEl.scrollTop = 0;
  document.body.classList.add("sans-ia");   /* le bouton IA ne revient que pour lire ou après une correction */
  if (S.j >= S.etapes.length) return S.type === "lecture" ? quitter() : bilan();
  var it = S.etapes[S.j];
  ({ prerequis: etPrerequis, lire: etLire, retenir: etRetenir, carte: etCarte, qcm: etQCM, vf: etVF })[it.k](it);
}
function suivant() { S.j++; etape(); }
function pied(btns, id) { return '<div class="pied" id="pied"><div id="retour"></div><div class="ligne-btn" id="btns">' + btns + '</div></div>'; }
function entete(txt) { return '<div class="etape">' + txt + '</div>'; }
function nomSeance() {
  if (S.type === "lecon") return "Leçon " + (S.l.n + 1) + " / " + S.l.ch.lecons.length;
  if (S.type === "revision") return "Révisions";
  if (S.type === "libre") return "Entraînement libre";
  if (S.type === "examen") return "Examen · chap. " + S.c.num;
  return "Le cours";
}
function bouton(id, txt, cls) { return '<button class="btn ' + (cls || "large") + '" id="' + id + '">' + txt + '</button>'; }
function surClic(id, f) { var b = document.getElementById(id); if (b) { b.onclick = f; b.focus({ preventScroll: true }); } }

/* ---------- étapes de lecture ---------- */
function etPrerequis() {
  var c = S.l.ch;
  corps.innerHTML = entete(nomSeance() + ' · Avant de commencer') +
    '<p class="consigne">Les bases du lycée à avoir en tête</p>' +
    '<p class="muted" style="margin:-6px 0 14px">Pour « ' + esc(c.titre) + ' »</p>' +
    '<ul class="prereq">' + c.prerequis.map(function (p) {
      return '<li><b>' + esc(p.t) + '</b>' + esc(p.x) + (p.site ? '<br><a href="../' + p.site + '/" target="_blank" rel="noopener">Revoir sur le site ' + (p.site === "svt" ? "SVT" : "de physique-chimie") + ' ↗</a>' : '') + '</li>';
    }).join("") + '</ul>' +
    pied(bouton("suite", S.seulPrereq ? "Fermer" : "Lire le cours"));
  surClic("suite", suivant);
}
function etLire() {
  var l = S.l, c = l.ch;
  if (typeof l.html !== "string") {
    corps.innerHTML = entete(nomSeance() + ' · Lire') + '<p class="muted" style="margin-top:40px;text-align:center">Chargement du cours…</p>';
    var s0 = S;
    chargerChapitre(c).then(function () { if (S === s0) etape(); }, function () {
      if (S !== s0) return;
      corps.innerHTML = entete(nomSeance() + ' · Lire') + '<p class="consigne">Le cours n\'a pas pu être chargé</p><p class="muted">Il faut une connexion la première fois que l\'appli s\'ouvre après une mise à jour</p>' + pied(bouton("suite", "Réessayer"));
      surClic("suite", etape);
    });
    return;
  }
  corps.innerHTML = entete(nomSeance() + ' · Lire') +
    '<p class="sous-lecon">' + esc(MAT[c.mat].nom) + ' · ' + esc(c.titre) + '</p><h1 class="titre-lecon">' + esc(l.titre) + '</h1>' +
    (l.n === 0 && c.intro ? '<div class="cours">' + c.intro + '</div>' : '') +
    '<div class="cours">' + l.html + '</div>' +
    pied(bouton("suite", S.type === "lecture" ? "L'essentiel à retenir" : "J'ai lu : l'essentiel"));
  surClic("suite", suivant);
  document.getElementById("suite").blur();
  document.body.classList.remove("sans-ia");
  var s0 = S, j0 = S.j;
  chargerLexique().then(function () { if (S === s0 && S.j === j0) souligner([].slice.call(corps.querySelectorAll(".cours")), c.mat); }, function () {});
}
function etRetenir() {
  var l = S.l;
  corps.innerHTML = entete(nomSeance() + ' · L\'essentiel') +
    '<p class="consigne">À retenir de « ' + esc(l.titre) + ' »</p>' +
    '<ol class="essentiel">' + l.retenir.map(function (r) { return '<li>' + esc(r) + '</li>'; }).join("") + '</ol>' +
    (S.type === "lecture" ? pied('<button class="btn sec" id="faire">Faire la leçon</button>' + bouton("suite", "Fermer", ""))
      : pied(bouton("suite", "À mes cartes (" + l.cartes.length + ")")));
  surClic("suite", suivant);
  var f = document.getElementById("faire");
  if (f) f.onclick = function () { var x = S.l; quitter(); setTimeout(function () { demarrerLecon(x); }, 60); };
  var s0 = S, j0 = S.j;
  chargerLexique().then(function () { if (S === s0 && S.j === j0) souligner([corps.querySelector(".essentiel")], l.ch.mat); }, function () {});
}

/* ---------- carte mémoire ---------- */
function etCarte(it) {
  var k = CARTE[it.id], l = k.l, s = suivi(k.id);
  var n = S.etapes.filter(function (e) { return e.k === "carte"; }).length, i = S.etapes.slice(0, S.j + 1).filter(function (e) { return e.k === "carte"; }).length;
  corps.innerHTML = entete((it.reprise ? "Encore une fois" : nomSeance()) + ' · Carte ' + i + ' / ' + n) +
    '<div class="flash" id="flash"><div class="f-ctx">' + esc(MAT[l.ch.mat].court) + ' · ' + esc(l.titre) + (s.b ? ' · boîte ' + s.b : (it.nouveau ? ' · nouvelle' : '')) + '</div>' +
    '<p class="f-q">' + esc(k.q) + '</p><div id="f-rep"></div></div>' +
    pied(bouton("voir", "Voir la réponse"));
  surClic("voir", function () {
    son("tourne");
    var f = document.getElementById("flash"); f.classList.remove("tourne"); void f.offsetWidth; f.classList.add("tourne");
    document.getElementById("f-rep").innerHTML = '<div class="f-r">' + esc(k.r) + '</div>';
    document.getElementById("btns").innerHTML = '<button class="btn ko" id="non">Pas su</button><button class="btn ok" id="oui">Je savais</button>';
    document.getElementById("oui").onclick = function () { repondreCarte(it, true, this); };
    document.getElementById("non").onclick = function () { repondreCarte(it, false, this); };
    document.getElementById("oui").focus({ preventScroll: true });
  });
}
function repondreCarte(it, bon, ancre) {
  var g = noterCarte(it, bon);
  son(bon ? "ok" : "ko"); vibre(bon ? 12 : [30, 40, 30]);
  if (bon) plusXP(g, ancre);
  suivant();
}
function noterCarte(it, bon) {
  var d = aujourdhui(), s = etat.cartes[it.id] || { b: 0, due: 0, ok: 0, ko: 0 };
  S.total++; marquerJour();
  var g = 0;
  if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); g = S.type === "libre" ? 2 : it.reprise ? 2 : 5; }
  else S.combo = 0;
  majCombo();
  if (!it.reprise) {
    if (S.type === "libre") { if (!bon) s.due = Math.min(s.due || d + 1, d + 1); }
    else if (S.type === "lecon" && s.b === 0) { s.b = 1; s.due = d + 1; }
    else if (bon) { if (S.type !== "lecon") { s.b = Math.min(6, s.b + 1); s.due = d + INTERVALLES[s.b]; } }
    else { s.b = 1; s.due = d + 1; }
    if (bon) s.ok++; else s.ko++;
  }
  if (!bon) {
    var k = CARTE[it.id];
    if (S.rates.indexOf(k.q) < 0) S.rates.push(k.q);
    if (!S.reprises[it.id]) { S.reprises[it.id] = 1; S.etapes.push({ k: "carte", id: it.id, reprise: true }); }
  }
  etat.cartes[it.id] = s;
  S.xp += g; etat.xp = (etat.xp || 0) + g;
  enregistrer();
  return g;
}

/* ---------- QCM type concours ---------- */
var LETTRES = "ABCDE";
function etQCM(it) {
  var q = it.q;
  if (!it.ordre) it.ordre = melange([0, 1, 2, 3, 4]);
  var nq = S.etapes.filter(function (e) { return e.k === "qcm"; }).length, i = S.etapes.slice(0, S.j + 1).filter(function (e) { return e.k === "qcm"; }).length;
  corps.innerHTML = entete(nomSeance() + ' · QCM ' + i + ' / ' + nq) +
    '<p class="enonce">' + esc(q.q) + '</p>' +
    '<p class="bareme">Coche toutes les propositions exactes (au moins une)</p>' +
    '<div class="props" role="group" aria-label="Propositions">' + it.ordre.map(function (o, j) {
      return '<button class="prop" data-o="' + o + '" aria-pressed="false"><span class="lettre">' + LETTRES[j] + '</span><span class="p-txt">' + esc(q.p[o][0]) + '</span></button>';
    }).join("") + '</div>' +
    pied(bouton("valider", "Valider"));
  var props = corps.querySelectorAll(".prop");
  props.forEach(function (b) { b.onclick = function () { b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true"); }; });
  document.getElementById("valider").onclick = function () {
    var choix = [].filter.call(props, function (b) { return b.getAttribute("aria-pressed") === "true"; });
    if (!choix.length) { annonce("Coche au moins une proposition"); var p = corps.querySelector(".bareme"); p.textContent = "Coche au moins une proposition : il y en a toujours une d'exacte"; p.style.color = "var(--ko-d)"; return; }
    var disc = 0;
    props.forEach(function (b) {
      var o = +b.getAttribute("data-o"), pr = q.p[o], coche = b.getAttribute("aria-pressed") === "true", vrai = pr[1] === 1, juste = coche === vrai;
      if (!juste) disc++;
      b.disabled = true;
      b.classList.add(juste ? "p-bien" : "p-erreur");
      b.querySelector(".p-txt").innerHTML += '<span class="p-etat">' + (vrai ? "Vraie" : "Fausse") + (juste ? "" : coche ? " · tu l'as cochée" : " · tu l'as oubliée") + '</span>' + (pr[2] ? '<span class="p-exp">' + esc(pr[2]) + '</span>' : '');
    });
    var pts = disc === 0 ? 1 : disc === 1 ? .5 : disc === 2 ? .2 : 0, bon = disc === 0;
    S.points += pts; S.nq++; S.total++; marquerJour();
    var g = Math.round(pts * (S.type === "libre" ? 5 : 10));
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); } else S.combo = 0;
    if (!bon && S.rates.indexOf(q.q) < 0 && S.type !== "examen") S.rates.push(q.q);
    S.xp += g; etat.xp = (etat.xp || 0) + g;
    majCombo(); enregistrer();
    document.getElementById("retour").innerHTML = retourHTML(bon ? "ok" : pts ? "presque" : "ko",
      bon ? pick(BRAVO) : disc === 1 ? "Une erreur : 0,5 point" : disc === 2 ? "Deux erreurs : 0,2 point" : disc + " erreurs : 0 point",
      '');
    colorerPied(); reagir(bon);
    document.body.classList.remove("sans-ia");
    document.getElementById("btns").innerHTML = bouton("cont", "Continuer");
    surClic("cont", suivant);
    if (g) plusXP(g, document.getElementById("cont"));
  };
}

/* ---------- vrai ou faux ---------- */
function etVF(it) {
  var x = it.x;
  corps.innerHTML = entete(nomSeance() + ' · Vrai ou faux') +
    '<p class="ctx-q">' + esc(x.q.replace(/\s*:\s*$/, "")) + '</p>' +
    '<p class="affirm">' + esc(x.t) + '</p>' +
    '<div class="vf-btns"><button class="btn sec" id="vf-f">Faux</button><button class="btn sec" id="vf-v">Vrai</button></div>' +
    pied("");
  function rep(dit) {
    var bon = dit === (x.v === 1);
    document.getElementById("vf-v").disabled = document.getElementById("vf-f").disabled = true;
    (x.v === 1 ? document.getElementById("vf-v") : document.getElementById("vf-f")).classList.add("ok");
    if (!bon) (dit ? document.getElementById("vf-v") : document.getElementById("vf-f")).classList.add("ko");
    S.total++; marquerJour();
    var g = bon ? (S.type === "libre" ? 1 : 3) : 0;
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); } else S.combo = 0;
    S.xp += g; etat.xp = (etat.xp || 0) + g;
    majCombo(); enregistrer();
    document.getElementById("retour").innerHTML = retourHTML(bon ? "ok" : "ko", (bon ? pick(BRAVO) : "C'était " + (x.v ? "vrai" : "faux")), x.e ? '<p>' + esc(x.e) + '</p>' : '');
    colorerPied(); reagir(bon);
    document.getElementById("btns").innerHTML = bouton("cont", "Continuer");
    surClic("cont", suivant);
    if (g) plusXP(g, document.getElementById("cont"));
  }
  document.getElementById("vf-v").onclick = function () { rep(true); };
  document.getElementById("vf-f").onclick = function () { rep(false); };
}

/* ---------- retours ---------- */
var BRAVO = ["Exact", "Juste", "Bonne réponse"];
function retourHTML(classe, titreTxt, corpsTxt) {
  var humeur = classe === "ok" ? "joie" : (classe === "ko" ? "triste" : "");
  return '<div class="retour ' + classe + '" role="status"><div class="r-tete">' + blot(humeur, 46, "mini") + '<b class="titre">' + titreTxt + '</b></div>' + corpsTxt + '</div>';
}
function reagir(bon) {
  animerBlot(corps.querySelector(".retour .blot"), bon ? "saute" : "secoue");
  son(bon ? "ok" : "ko"); vibre(bon ? 12 : [30, 40, 30]);
}
function colorerPied() {
  var p = document.getElementById("pied"), r = corps.querySelector(".retour");
  if (p) p.className = "pied " + (r ? (r.classList.contains("ok") ? "ok" : r.classList.contains("ko") ? "ko" : "presque") : "");
  if (p && r) apparait(p, 180, 0.35);
}
function majCombo() {
  var c = document.getElementById("combo");
  if (!c) return;
  if (S && S.combo >= 3) {
    c.innerHTML = ic("feu") + S.combo; c.classList.add("on");
    c.classList.remove("pop"); void c.offsetWidth; c.classList.add("pop");
  } else c.classList.remove("on");
}

/* ---------- bilan ---------- */
function bilan() {
  var titreB = "Séance terminée", sous = "", bonus = 0, extraHTML = "", btnSuite = "";
  if (S.type === "lecon") {
    var l = S.l, deja = !!etat.lecons[l.id];
    etat.lecons[l.id] = { d: aujourdhui(), n: (deja ? etat.lecons[l.id].n : 0) + 1 };
    bonus = deja ? 5 : 20;
    titreB = deja ? "Leçon refaite" : "Leçon terminée";
    sous = "« " + l.titre + " » : cartes à revoir demain";
    var nx = prochaineLecon();
    if (nx) btnSuite = '<button class="btn sec" id="b-suite">Leçon suivante</button>';
    S.suite = nx;
  } else if (S.type === "examen") {
    var c = S.c, sur = c.examen.length, et = S.points / sur >= .85 ? 3 : S.points / sur >= .65 ? 2 : S.points / sur >= .4 ? 1 : 0;
    var e = etat.examens[c.id] || { best: 0, et: 0, n: 0 };
    var record = S.points > e.best;
    e.best = Math.max(e.best, S.points); e.et = Math.max(e.et, et); e.n++;
    etat.examens[c.id] = e;
    bonus = 10 + et * 10;
    titreB = et >= 2 ? "Examen réussi" : "Examen terminé";
    sous = "Note : " + fmt(S.points) + " / " + sur + " points" + (record && e.n > 1 ? " · nouveau record" : "");
    extraHTML = '<div style="font-size:2rem;margin:6px 0">' + etoiles(et) + '</div>' + (et < 2 ? '<p class="petit muted">Deux étoiles à partir de 65 %, trois à partir de 85 %</p>' : '');
  } else if (S.type === "revision") {
    bonus = 10;
    var reste = cartesDues().length;
    sous = reste ? "Encore " + pluriel(reste, "carte à revoir", "cartes à revoir") : "Toutes tes cartes sont à jour";
    if (reste) btnSuite = '<button class="btn sec" id="b-encore">Encore ' + Math.min(PAQUET, reste) + '</button>';
  } else {
    titreB = "Entraînement terminé";
    sous = "Boîtes inchangées ; cartes ratées à revoir demain";
    btnSuite = '<button class="btn sec" id="b-libre">Encore un tour</button>';
  }
  etat.seances = (etat.seances || 0) + 1;
  S.xp += bonus; etat.xp = (etat.xp || 0) + bonus;
  etat.record = Math.max(etat.record || 0, serie());
  var nAvant = niveau(S.xpAvant), nApres = niveau(etat.xp), badges = nouveauxBadges();
  enregistrer();
  document.getElementById("s-prog").style.width = "100%";
  var taux = S.total ? Math.round(S.bons / S.total * 100) : 100;
  var bas = seuil(nApres), haut = seuil(nApres + 1);
  var depart = nApres > nAvant ? 0 : Math.max(0, Math.round((S.xpAvant - bas) / (haut - bas) * 100));
  var acc = ACCESSOIRES.filter(function (a) { return a.niv > nAvant && a.niv <= nApres; })[0];
  corps.innerHTML = '<div class="bilan">' + blot("joie", 140, "fete") +
    '<h1>' + titreB + '</h1><p class="muted" style="margin:0">' + esc(sous) + '</p>' + extraHTML +
    '<div class="gains"><div class="gain g1"><span>XP GAGNÉS</span><b>' + ic("eclair") + '<span id="g-xp" style="all:unset">0</span></b></div>' +
    '<div class="gain g2"><span>RÉUSSITE</span><b>' + taux + ' %</b></div>' +
    '<div class="gain g3"><span>MEILLEURE SÉRIE</span><b>' + ic("feu") + S.comboMax + '</b></div></div>' +
    '<div class="niv"><div class="niv-t">Niveau ' + nApres + ' · ' + esc(titre(nApres)) + '</div><div class="niv-xp">' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP</div></div>' +
    '<div class="jauge"><i id="g-jauge" style="width:' + depart + '%"></i></div>' +
    (badges.length ? '<div class="nouv-badges">' + badges.map(function (b) { return badgeHTML(b, true, true); }).join("") + '</div>' : '') +
    (S.rates.length && S.type !== "examen" ? '<div class="carte revient"><b>À revoir bientôt :</b><ul style="margin:6px 0 0;padding-left:1.2em">' + S.rates.slice(0, 8).map(function (r) { return '<li>' + esc(r) + '</li>'; }).join("") + '</ul></div>' : '') +
    '</div><div class="pied"><div class="ligne-btn">' + btnSuite + '<button class="btn safran" id="b-fin">Terminer</button></div></div>';
  compter(document.getElementById("g-xp"), 0, S.xp, 1100);
  setTimeout(function () { var g = document.getElementById("g-jauge"); if (g) g.style.width = Math.round((etat.xp - bas) / (haut - bas) * 100) + "%"; }, 350);
  son("fin"); if (taux >= 70 || S.type === "lecon") confettis(S.type === "lecon" ? 80 : 40);
  document.getElementById("b-fin").onclick = function () { quitter(); };
  var bs = document.getElementById("b-suite"); if (bs) bs.onclick = function () { var x = S.suite; quitter(); setTimeout(function () { demarrerLecon(x); }, 60); };
  var be = document.getElementById("b-encore"); if (be) be.onclick = function () { quitter(); setTimeout(demarrerRevision, 60); };
  var bl = document.getElementById("b-libre"); if (bl) bl.onclick = function () { quitter(); setTimeout(demarrerLibre, 60); };
  document.getElementById("b-fin").focus({ preventScroll: true });
  if (nApres > nAvant) setTimeout(function () { montrerNiveau(nApres, acc); }, 1500);
  else if (badges.length) setTimeout(function () { son("badge"); }, 1300);
}
function montrerNiveau(n, acc) {
  var o = document.createElement("div");
  o.className = "niveau-up"; o.setAttribute("role", "dialog"); o.setAttribute("aria-label", "Niveau supérieur");
  o.innerHTML = '<div class="nu-carte">' + blot("joie", 140, "fete") + '<div class="etape">Niveau supérieur</div><div class="nu-n">' + n + '</div><p class="nu-t">' + esc(titre(n)) + '</p>' +
    (acc ? '<p>Globule gagne ' + esc(acc.nom) + '</p>' : '') + '<button class="btn large safran">Continuer</button></div>';
  document.body.appendChild(o);
  apparait(o, 200);
  son("niveau"); confettis(120); vibre([20, 60, 20]);
  var b = o.querySelector("button"); b.focus();
  b.onclick = function () {
    /* l'écran s'efface au lieu de disparaître d'un coup */
    if (o._part) return;
    o._part = true;
    var a = null, carte = o.querySelector(".nu-carte");
    try {
      if (o.animate && !document.hidden) {
        a = o.animate([{ opacity: 1 }, { opacity: 0 }], { duration: calmeMv() ? 180 : 260, easing: "ease-in", fill: "forwards" });
        if (!calmeMv() && carte && carte.animate) carte.animate([{ transform: "none" }, { transform: "translateY(14px) scale(.94)" }], { duration: 260, easing: "cubic-bezier(.4,0,1,1)", fill: "forwards" });
      }
    } catch (e) { a = null; }
    if (!a) { o.remove(); return; }
    a.onfinish = a.oncancel = function () { o.remove(); };
    setTimeout(function () { o.remove(); }, 700);
  };
}
function quitter(retour) {
  if (!S) return;
  S = null;
  if (!retour) history.back();
  transition("quitte", function () {
    if (S) return;   /* une nouvelle séance a commencé entre-temps */
    seanceEl.classList.remove("on");
    document.body.classList.remove("sans-ia", "en-seance");
    document.body.style.overflow = "";
    rendreTout();
  });
}
document.getElementById("s-quitter").onclick = function () {
  if (S && S.type !== "lecture" && S.j > 0 && S.j < S.etapes.length && !confirm("Quitter ? Les réponses déjà données sont enregistrées" + (S.type === "lecon" ? ". La leçon ne sera comptée comme faite qu'à la fin" : ""))) return;
  quitter();
};
window.addEventListener("popstate", function () {
  if (modale.classList.contains("on")) fermerModale(true);
  else if (S) quitter(true);
});
document.addEventListener("keydown", function (e) {
  if (e.key === "Escape") { if (modale.classList.contains("on")) fermerModale(); }
});

/* mode calme : l'étape suivante de la séance monte en fondu au lieu d'apparaître d'un coup */
(function () {
  var desc = Object.getOwnPropertyDescriptor(Element.prototype, "innerHTML");
  if (!desc || !desc.set) return;
  Object.defineProperty(corps, "innerHTML", { configurable: true,
    get: function () { return desc.get.call(this); },
    set: function (v) {
      desc.set.call(this, v);
      if (seanceEl.classList.contains("on") && this.firstElementChild) apparait(this, 200);
    } });
})();
/* les listes repliables (cours, lexique, aide) s'ouvrent et se referment en douceur ; en mode calme, en fondu */
document.addEventListener("click", function (e) {
  if (document.hidden) return;
  var s = e.target.closest ? e.target.closest("summary") : null;
  if (!s || e.target.closest("a, button, input")) return;
  var d = s.parentElement;
  if (!d || d.tagName !== "DETAILS" || !d.animate) return;
  if (calmeMv()) {
    if (!fonduPossible()) return;
    e.preventDefault();
    fondu(function () { d.open = !d.open; }, d);
    return;
  }
  e.preventDefault();
  if (d._mv) d._mv.cancel();
  var ouvrir = !d.open, h0 = d.offsetHeight;
  if (ouvrir) d.open = true;
  var cs = getComputedStyle(d), hs = s.offsetHeight + (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.paddingBottom) || 0) + (parseFloat(cs.borderTopWidth) || 0) + (parseFloat(cs.borderBottomWidth) || 0);
  var h1 = ouvrir ? d.offsetHeight : hs;
  var k = 0;
  if (ouvrir && !d.classList.contains("lx")) [].forEach.call(d.children, function (el) { if (el !== s && k < 6) el.animate([{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }], { duration: 300, delay: 40 + 40 * k++, easing: "cubic-bezier(.2,.8,.2,1)", fill: "backwards" }); });
  if (Math.max(h0, h1) > innerHeight * 2.2) { if (!ouvrir) d.open = false; return; }   /* très longue liste : pas de glissé de hauteur */
  var ov = d.style.overflow; d.style.overflow = "clip";
  var a = d.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(440, 200 + Math.abs(h1 - h0) * .3), easing: "cubic-bezier(.2,.8,.2,1)" });
  d._mv = a;
  a.onfinish = function () { d._mv = null; d.style.overflow = ov; if (!ouvrir) d.open = false; };
  a.oncancel = function () { d._mv = null; d.style.overflow = ov; };
}, true);

appliquerTheme();
rendreTout();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(function () {});
