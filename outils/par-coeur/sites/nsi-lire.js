// Lit les données du site NSI dans nsi/index.html : le premier script de la page (CODE, CH, PROG… ; assemblé
// par outils/specialites/nsi/build.py depuis outils/specialites/nsi/src/) est évalué seul dans un bac à sable
// (vm, sans document ni fenêtre) : il ne fait que déclarer des données et des fonctions de schéma, jamais appelées ici.
// Sortie : JSON { CH: [chapitres sans les fonctions], PROG: [rubriques], CODE: {id: source} }.
// Usage : node nsi-lire.js < nsi/index.html
"use strict";
const vm = require("vm");
let src = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", d => { src += d; });
process.stdin.on("end", () => {
  const scripts = [...src.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  const data = scripts.find(s => /var CODE = \{\};/.test(s) && /CH\.push\(/.test(s));
  if (!data) throw new Error("script de données introuvable dans nsi/index.html");
  const ctx = {};
  vm.runInNewContext(data + "\n;this.__ = { CH: CH, PROG: PROG, CODE: CODE };", ctx, { timeout: 10000 });
  const code = {};
  for (const k of Object.keys(ctx.__.CODE)) code[k] = ctx.__.CODE[k].src;
  const garder = ["id", "titre", "court", "fichier", "rubrique", "essentiel", "idees", "intro", "retenir", "cartes"];
  const ch = ctx.__.CH.map(c => { const o = {}; for (const k of garder) if (k in c) o[k] = c[k]; return o; });
  const prog = ctx.__.PROG.map(r => ({ n: r.n, t: r.t, items: r.items.map(it => ({ ch: it.ch || null, t: it.t })) }));
  process.stdout.write(JSON.stringify({ CH: ch, PROG: prog, CODE: code }));
});
