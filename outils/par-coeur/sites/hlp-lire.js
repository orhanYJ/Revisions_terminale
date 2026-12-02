// Lit les données de hlp/index.html (« Ex libris ») : le premier script de la page, qui commence par
// « window.HLP = », ne contient que des données (entrées, frise, notions, citations de « Qui a écrit ? »).
// Il est évalué seul dans un bac à sable (vm, sans accès au disque ni au réseau) : l'application du site
// (second script) n'est jamais exécutée. Sortie : JSON { ENTREES, QUI, NOTIONS, FRISE } réduit aux champs utiles.
// Usage : node hlp-lire.js < hlp/index.html
"use strict";
const vm = require("vm");

let src = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", d => { src += d; });
process.stdin.on("end", () => {
  const scripts = [...src.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  const data = scripts.filter(s => /^\s*window\.HLP\s*=/.test(s));
  if (data.length !== 1) throw new Error("script de données introuvable (window.HLP = …)");
  const ctx = {};
  ctx.window = ctx;
  vm.createContext(ctx);
  vm.runInContext(data[0], ctx, { timeout: 5000 });
  const H = ctx.HLP;
  if (!H || !H.ENTREES || !H.ENTREES.length) throw new Error("HLP.ENTREES vide");
  const garder = ["id", "sem", "num", "titre", "accroche", "essentiel", "notions", "reperes", "textes", "retenir", "cartes", "cours"];
  const out = {
    ENTREES: H.ENTREES.map(e => {
      const o = {};
      garder.forEach(k => { if (e[k] !== undefined) o[k] = e[k]; });
      o.textes = (e.textes || []).map(t => ({ id: t.id, auteur: t.auteur, oeuvre: t.oeuvre, ref: t.ref, extrait: t.extrait, contexte: t.contexte }));
      o.cours = (e.cours || []).map(c => ({ id: c.id, titre: c.titre, html: c.html }));
      return o;
    }),
    QUI: H.QUI, NOTIONS: H.NOTIONS, FRISE: H.FRISE,
  };
  process.stdout.write(JSON.stringify(out));
});
