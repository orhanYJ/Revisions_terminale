#!/usr/bin/env python3
"""Construit medecine/index.html (appli « Pouls ») à partir de :
- outils/medecine/modele/ : tete.html, base.css, themes.css, ajouts.css, app.js ;
- outils/medecine/contenu/<id>.json : un fichier par chapitre (voir CAHIER.md).
Rejouable. Usage : python3 outils/medecine/build.py"""
import json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
M = os.path.join(ICI, "modele")
ORDRE = ["bc", "bio", "ana"]

def lire(n):
    return open(os.path.join(M, n), encoding="utf-8").read()

def chapitres():
    fs = [f for f in os.listdir(os.path.join(ICI, "contenu")) if f.endswith(".json")]
    def cle(f):
        m = re.match(r"([a-z]+)(\d+)\.json", f)
        return (ORDRE.index(m.group(1)), int(m.group(2)))
    out = []
    for f in sorted(fs, key=cle):
        d = json.load(open(os.path.join(ICI, "contenu", f), encoding="utf-8"))
        out.append({k: d[k] for k in ("id", "mat", "titre", "intro", "prerequis", "lecons", "examen")})
    return out

def main():
    base = lire("base.css")
    i, j = base.index("/* ---------- Thèmes"), base.index(":root{\n  --titre")
    css = base[:i] + lire("themes.css") + "\n" + base[j:]
    css = css.replace('[data-theme="minuit"]', '[data-theme="garde"]') + "\n" + lire("ajouts.css")
    data = json.dumps(chapitres(), ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/")
    js = lire("app.js").replace("/*DONNEES*/", "var CHAPITRES = " + data + ";", 1)
    html = lire("tete.html").replace("/*CSS*/", css, 1).replace("/*JS*/", js, 1)
    sortie = os.path.join(RACINE, "medecine", "index.html")
    open(sortie, "w", encoding="utf-8").write(html)
    print("medecine/index.html : %d Ko" % (len(html.encode("utf-8")) // 1024))

if __name__ == "__main__":
    main()
