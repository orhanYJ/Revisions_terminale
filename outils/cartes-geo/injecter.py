#!/usr/bin/env python3
"""Régénère les cartes du chapitre G1 (DNL) et les injecte dans dnl/index.html.

Usage : python3 outils/cartes-geo/injecter.py ne_50m_admin_0_countries.geojson

Lance g1.js, g2.js et g3.js, puis remplace les constantes G1_VB, G1_FOND, G1_MAPS, G2_MAPS et G3_MAPS.
Fond Natural Earth : https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson
Ensuite : node outils/fiches-dnl/cartes-geo.js puis node outils/fiches-dnl/generer.js G1 (fiches PDF),
et monter le cache de dnl/sw.js."""
import json
import os
import re
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
PAGE = os.path.join(RACINE, "dnl", "index.html")


def generer(nom, geo, dossier):
    sortie = os.path.join(dossier, nom + ".json")
    subprocess.run(["node", os.path.join(ICI, nom + ".js"), geo, sortie], check=True)
    with open(sortie, encoding="utf-8") as f:
        return json.load(f)


def remplacer(html, nom, valeur):
    motif = re.compile(r"\nconst " + nom + r" = .*?;\n", re.S)
    trouve = motif.findall(html)
    assert len(trouve) == 1, (nom, len(trouve))
    js = json.dumps(valeur, ensure_ascii=False)
    return motif.sub(lambda m: "\nconst " + nom + " = " + js + ";\n", html, count=1)


def main():
    geo = os.path.abspath(sys.argv[1])
    with tempfile.TemporaryDirectory() as d:
        g1 = generer("g1", geo, d)
        g2 = generer("g2", geo, d)
        g3 = generer("g3", geo, d)
    for k in g3:
        g3[k].pop("h", None)
    with open(PAGE, encoding="utf-8") as f:
        html = f.read()
    html = remplacer(html, "G1_VB", g1["vb"])
    html = remplacer(html, "G1_FOND", g1["fond"])
    html = remplacer(html, "G1_MAPS", g1["maps"])
    html = remplacer(html, "G2_MAPS", g2)
    html = remplacer(html, "G3_MAPS", g3)
    with open(PAGE, "w", encoding="utf-8") as f:
        f.write(html)
    print("cartes injectées :", g1["vb"])


if __name__ == "__main__":
    main()
