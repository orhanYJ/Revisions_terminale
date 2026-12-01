// Lit des constantes de données dans philo/index.html (React précompilé : les données sont des littéraux
// JavaScript posés par « const NOM=[…] » ou « var NOM={…} »). Pour chaque nom demandé, le littéral est
// délimité par appariement des crochets (chaînes et commentaires sautés), puis évalué seul dans un bac à
// sable (vm) : rien du site n'est exécuté. Sortie : un objet JSON { NOM: valeur }.
// Usage : node philo-lire.js NOM1,NOM2,… < philo/index.html
"use strict";
const vm = require("vm");

function litteral(src, nom) {
  const re = new RegExp("(?:^|[^A-Za-z0-9_$.])(?:const|var|let)\\s+" + nom + "\\s*=\\s*", "g");
  const m = re.exec(src);
  if (!m) throw new Error("constante introuvable : " + nom);
  let i = m.index + m[0].length;
  const debut = i, ouvre = src[i];
  if (ouvre !== "[" && ouvre !== "{") throw new Error(nom + " n'est pas un littéral");
  let prof = 0;
  for (; i < src.length; i++) {
    const c = src[i];
    if (c === '"' || c === "'" || c === "`") {
      for (i++; i < src.length && src[i] !== c; i++) if (src[i] === "\\") i++;
      continue;
    }
    if (c === "/" && src[i + 1] === "/") { while (i < src.length && src[i] !== "\n") i++; continue; }
    if (c === "/" && src[i + 1] === "*") { i = src.indexOf("*/", i + 2) + 1; continue; }
    if (c === "[" || c === "{" || c === "(") prof++;
    else if (c === "]" || c === "}" || c === ")") { prof--; if (prof === 0) return src.slice(debut, i + 1); }
  }
  throw new Error("littéral non fermé : " + nom);
}

let src = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", d => { src += d; });
process.stdin.on("end", () => {
  const out = {};
  for (const nom of process.argv[2].split(",")) {
    out[nom] = vm.runInNewContext("(" + litteral(src, nom) + ")", {}, { timeout: 5000 });
  }
  process.stdout.write(JSON.stringify(out));
});
