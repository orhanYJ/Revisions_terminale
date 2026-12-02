// Lit les données du site HGGSP dans hggsp/index.html : le bloc des fichiers de données (de « Conteneurs communs »
// au « moteur du site ») est évalué seul dans un bac à sable (vm), sans DOM : rien du moteur du site n'est exécuté.
// Sortie : un objet JSON { THEMES, CHAPS, DOSSIERS } (les animations ne sont pas reprises).
// Usage : node hggsp-lire.js < hggsp/index.html
"use strict";
const vm = require("vm");
let src = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", d => { src += d; });
process.stdin.on("end", () => {
  const a = src.indexOf("/* ===== Conteneurs communs");
  const b = src.indexOf("/* ===== Ligne rouge — moteur du site");
  if (a < 0 || b < a) throw new Error("bloc des données introuvable dans la page");
  const ctx = { CARTES: { cartes: {}, anims: {}, fonds: [] } };
  vm.runInNewContext(src.slice(a, b) + "\n;this.__d = {THEMES: THEMES, CHAPS: CHAPS, DOSSIERS: DOSSIERS};", ctx, { timeout: 10000 });
  process.stdout.write(JSON.stringify(ctx.__d));
});
