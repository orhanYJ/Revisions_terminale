/* Assemble les données du site HGGSP sans les thèmes « En travaux » (liste EN_TRAVAUX de build.py).
   Usage (appelé par build.py) : node travaux.js <src> <cartes.json> '["t4", …]' data-commun.js data-…js …
   Les fichiers de données sont évalués dans un bac à sable (vm), dans l'ordre de build.py ; puis :
   - un thème en travaux ne garde dans THEMES que son numéro, son titre, son volume horaire et « Écrit 2027 » ;
   - ses chapitres (CHAPS), son dossier (DOSSIERS) et ses vidéos disparaissent ;
   - les animations (ANIMS) et les cartes (CARTES.cartes) que seuls ses chapitres ou son dossier montraient disparaissent,
     ainsi que les scènes de carte (CARTES.anims) de ces animations.
   Sortie (JSON) : { data: texte JS des constantes, cartes: CARTES allégé, rapport }.
   Le texte commence par l'en-tête « Conteneurs communs » que lit outils/par-coeur/sites/hggsp-lire.js. */
"use strict";
const vm = require("vm"), fs = require("fs"), path = require("path");
const [src, cartesF, liste, ...fichiers] = process.argv.slice(2);
const T = JSON.parse(liste);
const CARTES = JSON.parse(fs.readFileSync(cartesF, "utf8"));
const ctx = {};
vm.createContext(ctx);
for (const f of fichiers) vm.runInContext(fs.readFileSync(path.join(src, f), "utf8"), ctx, { filename: f });
const globales = vm.runInContext("Object.keys(this)", ctx);
const G = {};
globales.forEach(k => { G[k] = vm.runInContext(k, ctx); });
const { THEMES, CHAPS, DOSSIERS, ANIMS } = G;

const inconnus = T.filter(t => !THEMES.some(x => x.id === t));
if (inconnus.length) throw new Error("EN_TRAVAUX : thèmes inconnus : " + inconnus.join(", "));
const travaux = t => T.includes(t);

/* qui montre quoi : chapitres (viz des sections), dossiers (cartes), animations (scène « carte:nom ») */
const vizAnim = {}, vizCarte = {}, scene = {};
function noter(o, cle, qui) { (o[cle] = o[cle] || []).push(qui); }
for (const [id, c] of Object.entries(CHAPS)) for (const s of c.secs || []) for (const v of [].concat(s.viz || [])) {
  if (v.indexOf("anim:") === 0) noter(vizAnim, v.slice(5), c.th);
  if (v.indexOf("carte:") === 0) noter(vizCarte, v.slice(6), c.th);
}
for (const [t, D] of Object.entries(DOSSIERS)) for (const c of D.cartes || []) noter(vizCarte, c, t);
for (const [a, A] of Object.entries(ANIMS)) if (typeof A.scene === "string" && A.scene.indexOf("carte:") === 0) noter(scene, A.scene.slice(6), a);

const rapport = { chapitres: [], anims: [], cartes: [], scenes: [] };
/* une chose montrée seulement par des thèmes en travaux disparaît ; une chose montrée par personne reste */
const seulTravaux = l => l && l.length && l.every(travaux);
for (const a of Object.keys(ANIMS)) if (seulTravaux(vizAnim[a])) { delete ANIMS[a]; rapport.anims.push(a); }
for (const c of Object.keys(CARTES.cartes || {})) if (seulTravaux(vizCarte[c])) { delete CARTES.cartes[c]; rapport.cartes.push(c); }
for (const s of Object.keys(CARTES.anims || {})) if (scene[s] && scene[s].every(a => !ANIMS[a])) { delete CARTES.anims[s]; rapport.scenes.push(s); }
for (const id of Object.keys(CHAPS)) if (travaux(CHAPS[id].th)) { delete CHAPS[id]; rapport.chapitres.push(id); }
for (const t of T) delete DOSSIERS[t];
if (G.LEXIQUE_FC) for (const k of Object.keys(G.LEXIQUE_FC)) if (!CHAPS[k]) delete G.LEXIQUE_FC[k];
if (G.VIDEOS) for (const v of Object.keys(G.VIDEOS)) if (travaux(v.split("-")[0])) delete G.VIDEOS[v];
G.THEMES = THEMES.map(t => travaux(t.id) ? { id: t.id, n: t.n, titre: t.titre, h: t.h, statut: "travaux", ecrit27: t.ecrit27,
  intro: {}, axes: t.axes.map(() => ({})), otc: {} } : t);

/* contrôle : rien de ce qui reste ne renvoie à une chose retirée */
for (const [id, c] of Object.entries(CHAPS)) for (const s of c.secs || []) for (const v of [].concat(s.viz || [])) {
  if (v.indexOf("anim:") === 0 && !ANIMS[v.slice(5)]) throw new Error(id + " : animation retirée " + v);
  if (v.indexOf("carte:") === 0 && !CARTES.cartes[v.slice(6)]) throw new Error(id + " : carte retirée " + v);
}
for (const [a, A] of Object.entries(ANIMS)) if (typeof A.scene === "string" && !CARTES.anims[A.scene.slice(6)]) throw new Error(a + " : scène retirée");

let js = "/* ===== Conteneurs communs : constantes du site, assemblées par build.py sans les thèmes en travaux (" + T.join(", ") + ") ===== */\n";
for (const k of globales) {
  const v = G[k];
  js += typeof v === "function" ? String(v) + "\n" : "var " + k + " = " + JSON.stringify(v) + ";\n";
}
process.stdout.write(JSON.stringify({ data: js, cartes: CARTES, rapport: rapport }));
