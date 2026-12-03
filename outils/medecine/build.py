#!/usr/bin/env python3
"""Construit medecine/index.html (appli « Pouls ») à partir de :
- outils/medecine/modele/ : tete.html, base.css, themes.css, ajouts.css, app.js ;
- outils/medecine/contenu/<id>.json : un fichier par chapitre (voir CAHIER.md).
Rejouable. Usage : python3 outils/medecine/build.py"""
import hashlib, html as htmlmod, json, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
M = os.path.join(ICI, "modele")
ORDRE = ["bc", "bio", "ana", "chim"]

def lire(n):
    return open(os.path.join(M, n), encoding="utf-8").read()

def chapitres():
    fs = [f for f in os.listdir(os.path.join(ICI, "contenu")) if f.endswith(".json")]
    def cle(f):
        m = re.match(r"([a-z]+)(\d+)\.json", f)
        return (ORDRE.index(m.group(1)), int(m.group(2)))
    out = []
    exclure = [m for m in os.environ.get("MEDECINE_EXCLURE", "").split(",") if m]   # ex. MEDECINE_EXCLURE=chim : matière pas prête
    fs = [f for f in fs if re.match(r"([a-z]+)", f).group(1) not in exclure]
    for f in sorted(fs, key=cle):
        d = json.load(open(os.path.join(ICI, "contenu", f), encoding="utf-8"))
        out.append({k: d[k] for k in ("id", "mat", "titre", "intro", "prerequis", "lecons", "examen")})
    return out

def texte_brut(h):
    h = re.sub(r"<(svg|figure)\b.*?</\1>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", h))).strip()

def empreinte(b):
    return hashlib.sha1(b).hexdigest()[:10]

def main():
    base = lire("base.css")
    i, j = base.index("/* ---------- Thèmes"), base.index(":root{\n  --titre")
    css = base[:i] + lire("themes.css") + "\n" + base[j:]
    css = css.replace('[data-theme="minuit"]', '[data-theme="garde"]') + "\n" + lire("ajouts.css") + "\n" + lire("identite.css")
    chaps = chapitres()
    med = os.path.join(RACINE, "medecine")
    dl = os.path.join(med, "lecons")
    os.makedirs(dl, exist_ok=True)
    garder = set()
    rech = {}
    for c in chaps:
        contenu = json.dumps([l["html"] for l in c["lecons"]], ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        open(os.path.join(dl, c["id"] + ".json"), "wb").write(contenu)
        garder.add(c["id"] + ".json")
        c["v"] = empreinte(contenu)
        rech[c["id"]] = []
        for l in c["lecons"]:
            t = texte_brut(l.pop("html"))
            rech[c["id"]].append(t)
            l["m"] = max(3, round(len(t) / 1000 + len(l["cartes"]) * 0.3 + len(l["qcm"]) * 1.2))
    data = json.dumps(chaps, ensure_ascii=False, separators=(",", ":"))
    lex = []
    dlx = os.path.join(ICI, "lexique")
    for f in sorted(os.listdir(dlx)) if os.path.isdir(dlx) else []:
        if f.endswith(".json"):
            lex += [{k: e[k] for k in ("id", "mot", "mots", "def", "place", "piege", "voir", "ch", "lecon", "hors") if e.get(k)}
                    for e in json.load(open(os.path.join(dlx, f), encoding="utf-8"))]
    ids_ch = {c["id"] for c in chaps}
    lex = [e for e in lex if e.get("ch") in ids_ch]
    fichiers = {}
    for nom, obj in (("recherche", rech), ("lexique", lex)):
        b = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        open(os.path.join(dl, nom + ".json"), "wb").write(b)
        garder.add(nom + ".json")
        fichiers[nom] = "lecons/%s.json?v=%s" % (nom, empreinte(b))
    for f in os.listdir(dl):
        if f not in garder: os.remove(os.path.join(dl, f))
    data += ";\nvar FICHIERS = " + json.dumps(fichiers) + ";\nvar NB_LEXIQUE = " + str(len(lex))
    data = data.replace("</", "<\\/")
    js = lire("app.js").replace("/*DONNEES*/", "var CHAPITRES = " + data + ";", 1)
    html = lire("tete.html").replace("/*CSS*/", css, 1).replace("/*JS*/", js, 1)
    sortie = os.path.join(RACINE, "medecine", "index.html")
    open(sortie, "w", encoding="utf-8").write(html)
    # service worker : liste de précache et nom de cache tirés du contenu (plus de numéro à monter à la main)
    imgs = sorted(f for f in os.listdir(os.path.join(med, "img"))) if os.path.isdir(os.path.join(med, "img")) else []
    assets = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "assistant.js?v=11"] + \
        ["polices/" + f for f in sorted(os.listdir(os.path.join(med, "polices"))) if f.endswith(".woff2")] + \
        ["lecons/%s.json?v=%s" % (c["id"], c["v"]) for c in chaps] + list(fichiers.values()) + ["img/" + f for f in imgs]
    h = hashlib.sha1(html.encode("utf-8"))
    for f in imgs: h.update(open(os.path.join(med, "img", f), "rb").read())
    sw = os.path.join(med, "sw.js")
    t = open(sw, encoding="utf-8").read()
    t = re.sub(r'var CACHE = "[^"]*";', 'var CACHE = "pouls-%s";' % h.hexdigest()[:8], t, count=1)
    t = re.sub(r'var ASSETS = \[[^\]]*\];', "var ASSETS = " + json.dumps(assets, ensure_ascii=False) + ";", t, count=1)
    open(sw, "w", encoding="utf-8").write(t)
    print("medecine/index.html : %d Ko ; lecons/ : %d Ko" % (len(html.encode("utf-8")) // 1024,
          sum(os.path.getsize(os.path.join(dl, f)) for f in os.listdir(dl)) // 1024))

if __name__ == "__main__":
    main()
