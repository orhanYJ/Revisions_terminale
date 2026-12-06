// Données publiées de la HLP : évalue les fichiers de données de src/ (dans un bac à sable vm), retire tout ce qui
// relève d'une entrée « en travaux », et rend le script de données de la page (window.HLP = {…} en JSON).
// Appelé par build.py : node publier.js '{"src": "…/src", "fichiers": [...], "travaux": {"e4": "data-e4.js", …}, "app": "…/app.js"}'
//
// Ce qui est retiré pour une entrée en travaux :
// - l'entrée elle-même (son fichier n'est pas évalué : cours, textes, sujet, QCM, cartes, fiche, et ce qu'elle ajoute
//   à « Qui a écrit ? ») ; il en reste une ligne dans HLP.TRAVAUX (id, semestre, numéro, titre) pour le sommaire ;
// - ses animations (champ anims et <div data-anim> de l'entrée), sauf si une autre page s'en sert ;
// - les événements de la frise qui lui sont rattachés ([date, texte, id]) ;
// - son étiquette dans le tableau des notions (la notion disparaît si elle ne relevait que d'entrées en travaux) ;
// - sa vidéo ;
// - tout objet d'un tableau qui porte travaux: ["e4", …] (citations de « Qui a écrit ? », étapes d'animation…) ;
// - dans un texte HTML, tout passage entre <!--travaux:e4,e5--> et <!--/travaux--> (les marques sont toujours ôtées) ;
// - la présentation du semestre 2 (HLP.S2) d'une entrée rédigée, publiée ou non.
// Un objet est retiré dès qu'une des entrées qu'il nomme est en travaux.
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm");
const opt = JSON.parse(process.argv[2]);
const T = new Set(Object.keys(opt.travaux));
const lire = f => fs.readFileSync(path.join(opt.src, f), "utf8");
const enTravaux = l => Array.isArray(l) && l.some(x => T.has(x));
const retire = { entrees: [], anims: [], frise: [], notions: [], objets: 0, passages: 0 };

function evaluer(fichiers, H) {
  const ctx = {};
  ctx.window = ctx;
  if (H) ctx.HLP = H;
  vm.createContext(ctx);
  vm.runInContext(fichiers.map(lire).join("\n"), ctx, { timeout: 10000 });
  return ctx.HLP;
}
const refsAnims = s => [...String(s).matchAll(/data-anim=\\?"([\w-]+)\\?"/g)].map(m => m[1]);

// 1. les entrées en travaux, chacune évaluée seule : ce qu'il en faut pour le sommaire, et leurs animations
const animsTravaux = new Set();
const stubs = [];
for (const id of Object.keys(opt.travaux)) {
  const H = evaluer([opt.travaux[id]], { ENTREES: [], ANIMS: {}, QUI: [], NOTIONS: [], FRISE: [] });
  const e = H.ENTREES.find(x => x.id === id);
  if (!e) throw new Error("entrée " + id + " introuvable dans " + opt.travaux[id]);
  stubs.push({ id: e.id, sem: e.sem === 2 ? 2 : 1, num: e.num, titre: e.titre, enTravaux: true });
  (e.anims || []).concat(refsAnims(JSON.stringify(e))).forEach(a => animsTravaux.add(a));
  retire.entrees.push(id);
}

// 2. le reste du site
const H = evaluer(opt.fichiers);
const sem = e => (e.sem === 2 ? 2 : 1);

function html(s) {
  return s.replace(/<!--travaux:([\w,\s]+)-->([\s\S]*?)<!--\/travaux-->/g, (m, ids, c) => {
    if (ids.split(",").map(x => x.trim()).some(x => T.has(x))) { retire.passages++; return ""; }
    return c;
  });
}
function nettoyer(v) {
  if (typeof v === "string") return html(v);
  if (Array.isArray(v)) return v.filter(x => {
    const non = x && typeof x === "object" && !Array.isArray(x) && enTravaux(x.travaux);
    if (non) retire.objets++;
    return !non;
  }).map(nettoyer);
  if (v && typeof v === "object") {
    const o = {};
    for (const k of Object.keys(v)) if (k !== "travaux") o[k] = nettoyer(v[k]);
    return o;
  }
  return v;
}

H.FRISE.forEach(p => {
  p.evts = p.evts.filter(ev => { if (T.has(ev[2])) { retire.frise.push(ev[0]); return false; } return true; });
});
H.NOTIONS = H.NOTIONS.filter(n => {
  n.e = n.e.filter(x => !T.has(x));
  if (!n.e.length) retire.notions.push(n.n.replace(/<[^>]+>/g, ""));
  return n.e.length > 0;
});
if (H.VIDEOS) for (const id of T) delete H.VIDEOS[id];
const toutes = H.ENTREES.concat(stubs);
H.S2 = (H.S2 || []).filter(p => !toutes.some(e => sem(e) === 2 && e.num === p.num));
H.TRAVAUX = stubs;

const sortie = nettoyer(H);
// animations : on retire celles des entrées en travaux, sauf si une page publiée (ou l'application) les appelle
const sansAnims = Object.assign({}, sortie, { ANIMS: {} });
const utilisees = new Set(refsAnims(JSON.stringify(sansAnims)).concat(refsAnims(fs.readFileSync(opt.app, "utf8"))));
sortie.ENTREES.forEach(e => (e.anims || []).forEach(a => utilisees.add(a)));
for (const a of Object.keys(sortie.ANIMS)) {
  if (animsTravaux.has(a) && !utilisees.has(a)) { delete sortie.ANIMS[a]; retire.anims.push(a); }
}
for (const a of utilisees) if (!sortie.ANIMS[a] && !/^id$/.test(a)) throw new Error("animation appelée mais absente : " + a);

// contrôle : plus aucun lien vers une entrée en travaux
const json = JSON.stringify(sortie);
for (const id of T) {
  const re = new RegExp('href=\\\\?"#' + id + '[/"\\\\]');
  if (re.test(json)) throw new Error("lien vers l'entrée en travaux " + id + " dans les données publiées");
}
process.stdout.write(JSON.stringify({
  js: "window.HLP = " + json.replace(/<\//g, "<\\/").split(String.fromCharCode(0x2028)).join("\\u2028").split(String.fromCharCode(0x2029)).join("\\u2029") + ";\n",
  logo: sortie.LOGO,
  retire
}));
