#!/usr/bin/env python3
"""Assemble nsi/index.html à partir de src/ (feuille de style, données des chapitres, moteur).

Usage : python3 outils/specialites/nsi/build.py
"""
import json
import pathlib
import re
import subprocess

import traces

# Chapitres « en travaux » (identifiants de CH) : leur contenu reste écrit dans src/ (et vérifié par verifier_code.js),
# mais n'est pas publié : ni cours, ni exercices, ni QCM, ni cartes, ni animations, ni traces, ni recherche, ni
# entraînement. L'explorateur, l'accueil et la carte du programme les montrent à leur place, avec l'étiquette
# « En travaux », sans lien. Pour remettre un chapitre en ligne, retirer son identifiant de cette liste et relancer build.py.
EN_TRAVAUX = ["dpr", "hist", "ch7", "ch8", "dyn", "texte", "calc", "para", "soc", "proc", "rout", "crypto"]

ICI = pathlib.Path(__file__).resolve().parent
SRC = ICI / "src"
SORTIE = ICI.parent.parent.parent / "nsi" / "index.html"
DONNEES = ["base.js", "anim_algo.js", "ch1_poo.js", "ch2_recursivite.js", "ch3_lineaires.js", "ch4_mise_au_point.js", "ch5_dictionnaires.js", "ch_dpr.js", "ch_dyn.js", "ch_texte.js", "ch_calc.js", "ch_para.js", "ch_hist.js", "ch6_bases_de_donnees.js", "ch_soc.js", "ch_proc.js", "ch_rout.js", "ch_crypto.js", "ch7_arbres.js", "ch8_graphes.js", "programme.js", "pages.js", "videos.js"]


def lire(nom):
    return (SRC / nom).read_text(encoding="utf-8")


# Ce qu'il faut des chapitres en travaux pour le sommaire (id, numéro, nom court, fichier, titre) : on évalue les données
# complètes (comme traces.py), sans rien publier d'autre.
FICHE = r"""
const fs = require("fs");
const fichiers = JSON.parse(process.argv[1]), ids = JSON.parse(process.argv[2]);
const ctx = {};
new Function("ctx", fichiers.map(f => fs.readFileSync(f, "utf8")).join("\n") + "\nctx.CH = CH;")(ctx);
process.stdout.write(JSON.stringify(ids.map(id => {
  const c = ctx.CH.find(x => x.id === id);
  if (!c) throw new Error("chapitre en travaux inconnu : " + id);
  const o = { id: c.id, court: c.court, fichier: c.fichier, titre: c.titre, enTravaux: true };
  if (c.n) o.n = c.n;
  return o;
})));
"""


def fichier_de(nom):
    m = re.search(r'CH\.push\(\{\s*id: "([\w-]+)"', lire(nom))
    return m.group(1) if m else None


def sans_widgets(src, publie):
    """anim_algo.js réduit aux animations qu'appelle un texte publié ([[w-nom]]) : une section par animation."""
    parts = re.split(r"(?=\n/\* =====================)", src)
    garde, retire = [], []
    for p in parts:
        m = re.search(r'WIDGETS_EXT\["([\w-]+)"\]\s*=', p)
        if m and "[[w-" + m.group(1) not in publie:
            retire.append(m.group(1))
            continue
        garde.append(p)
    return "".join(garde), retire


def main():
    shell = lire("shell.html")
    travaux = {}
    for n in DONNEES:
        i = fichier_de(n)
        if i in EN_TRAVAUX:
            travaux[i] = n
    assert sorted(travaux) == sorted(EN_TRAVAUX), ("chapitre en travaux inconnu", sorted(set(EN_TRAVAUX) - set(travaux)))
    publies = [n for n in DONNEES if n not in travaux.values()]
    texte_publie = "\n".join(lire(n) for n in publies if n != "anim_algo.js") + lire("app.js")
    morceaux = []
    for n in publies:
        t = lire(n)
        if n == "anim_algo.js":
            t, retire = sans_widgets(t, texte_publie)
            if retire:
                print("animations retirées :", ", ".join(retire))
        morceaux.append(t)
    donnees = "\n".join(morceaux)
    r = subprocess.run(["node", "-e", FICHE, json.dumps([str(SRC / n) for n in DONNEES]), json.dumps(EN_TRAVAUX)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit(r.stderr)
    donnees += "\nvar CH_TRAVAUX = " + json.dumps(json.loads(r.stdout), ensure_ascii=False).replace("</", "<\\/") + ";\n"
    if EN_TRAVAUX:
        print("en travaux :", ", ".join(EN_TRAVAUX), "(" + str(len(EN_TRAVAUX)) + " chapitres sur " + str(len(EN_TRAVAUX) + sum(1 for n in publies if fichier_de(n))) + ")")
    # traces d'exécution réelles (sys.settrace) des extraits marqués trace: true, chapitres publiés seulement
    donnees += "\nvar TRACES = " + json.dumps(traces.calculer([SRC / n for n in publies]), ensure_ascii=False).replace("</", "<\\/") + ";\n"
    for marque, contenu in (("/*STYLE*/", lire("style.css")), ("/*DATA*/", donnees), ("/*APP*/", lire("app.js"))):
        assert shell.count(marque) == 1, marque
        assert "</script" not in contenu.lower() or marque == "/*STYLE*/", "balise </script> dans " + marque
        shell = shell.replace(marque, contenu)
    SORTIE.write_text(shell, encoding="utf-8")
    print(SORTIE, round(len(shell.encode("utf-8")) / 1024), "Ko")


if __name__ == "__main__":
    main()
    # « Par cœur » et le compte : blocs posés dans la page par leurs propres outils (voir ../reposer.py)
    import os as _os, sys as _sys
    _sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
    import reposer
    reposer.reposer("nsi")
