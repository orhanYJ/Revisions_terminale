#!/usr/bin/env python3
"""Pose dans pc/index.html le lexique (lexique.json, lexique.js, lexique.css) et la reprise des QCM express (reprise.js).

Bloc <!-- lexique:debut --> … <!-- lexique:fin --> juste avant </body> (rejouable).
Contrôles : identifiants et formes uniques, renvois « Voir aussi » existants, chapitres connus,
et chaque définition recopiée du site (comme les cartes DEFS de « Par cœur » : {…} = mots ajoutés,
ignorés au contrôle). Monte le cache de pc/sw.js quand le bloc change.
Usage : python3 outils/pc-lexique/installer.py
"""
import hashlib, json, os, re, sys
from bs4 import BeautifulSoup

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
PAGE = os.path.join(RACINE, "pc", "index.html")
SW = os.path.join(RACINE, "pc", "sw.js")
DEBUT, FIN = "<!-- lexique:debut -->", "<!-- lexique:fin -->"


def plat(t):
    return re.sub(r"\s+", "", t).lower().replace("\u2019", "'")


def segments(r):
    t = BeautifulSoup(re.sub(r"\{[^}]*\}", "…", r), "html.parser").get_text("")
    return [s.strip(" .;:,") for s in t.split("…") if len(s.strip(" .;:,")) > 2]


def main():
    html = open(PAGE, encoding="utf-8").read()
    sans = re.sub(re.escape(DEBUT) + r".*?" + re.escape(FIN) + r"\n?", "", html, flags=re.S)
    soup = BeautifulSoup(sans, "html.parser")
    for s in soup(["script", "style"]):
        s.decompose()
    chapitres = {p["id"][5:] for p in soup.select("div.page[id^=page-ch]")}
    texte = plat(soup.get_text(""))

    entrees = json.load(open(os.path.join(ICI, "lexique.json"), encoding="utf-8"))
    ids, formes, erreurs = set(), {}, []
    for e in entrees:
        if e["id"] in ids:
            erreurs.append("identifiant en double : " + e["id"])
        ids.add(e["id"])
    for e in entrees:
        i = e["id"]
        if e["ch"] not in chapitres:
            erreurs.append(i + " : chapitre inconnu " + e["ch"])
        for c in e.get("seul", []):
            if c not in chapitres:
                erreurs.append(i + " : chapitre inconnu " + c)
        for f in e["mots"]:
            k = f.lower()
            if k in formes:
                erreurs.append("forme « %s » dans %s et %s" % (f, formes[k], i))
            formes[k] = i
        for v in e.get("voir", []):
            if v not in ids:
                erreurs.append(i + " : renvoi inconnu " + v)
        for s in segments(e["def"]):
            if plat(s) not in texte:
                erreurs.append(i + " : le site ne dit pas « %s »" % s)
        for champ in ("def", "place", "piege", "mot"):
            if "\u2014" in e.get(champ, ""):
                if not re.search(r"[A-Z][a-z]?\u2014[A-Z]", e[champ]):
                    erreurs.append(i + " : tiret cadratin dans " + champ)
    if erreurs:
        print("\n".join(erreurs))
        sys.exit(1)

    donnees = {}
    for e in entrees:
        d = {"m": e["mot"], "f": e["mots"], "c": e["ch"],
             "d": re.sub(r"\{([^}]*)\}", r"\1", e["def"]).strip()}
        d["d"] = d["d"][0].upper() + d["d"][1:]
        if e.get("place"):
            d["p"] = e["place"]
        if e.get("piege"):
            d["a"] = e["piege"]
        if e.get("voir"):
            d["v"] = e["voir"]
        if e.get("seul"):
            d["s"] = e["seul"]
        if e.get("parties"):
            d["k"] = e["parties"]
        if e.get("sauf"):
            re.compile(e["sauf"])
            d["x"] = e["sauf"]
        donnees[e["id"]] = d

    css = open(os.path.join(ICI, "lexique.css"), encoding="utf-8").read().strip()
    js = open(os.path.join(ICI, "lexique.js"), encoding="utf-8").read().strip()
    rep = open(os.path.join(ICI, "reprise.js"), encoding="utf-8").read().strip()
    data = json.dumps(donnees, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    bloc = (DEBUT + "\n<style id=\"lexique-css\">\n" + css + "\n</style>\n"
            "<script id=\"lexique-js\">\nvar LEXIQUE_PC=" + data + ";\n" + js + "\n</script>\n"
            "<script id=\"qcm-reprise-js\">\n" + rep + "\n</script>\n" + FIN + "\n")
    assert sans.count("</body>") == 1
    neuf = sans.replace("</body>", bloc + "</body>")
    if neuf == html:
        print("pc/index.html inchangé (%d termes)" % len(entrees))
        return
    open(PAGE, "w", encoding="utf-8").write(neuf)
    sw = open(SW, encoding="utf-8").read()
    m = re.search(r'(["\'])pc-v(\d+)\1', sw)
    assert m, "nom de cache introuvable dans pc/sw.js"
    sw = sw.replace(m.group(0), "%spc-v%d%s" % (m.group(1), int(m.group(2)) + 1, m.group(1)), 1)
    open(SW, "w", encoding="utf-8").write(sw)
    print("pc/index.html : %d termes, cache pc-v%d" % (len(entrees), int(m.group(2)) + 1))


if __name__ == "__main__":
    main()
