#!/usr/bin/env python3
"""Construit l'appli « Par cœur » de chaque site.

Pour chaque site déclaré dans SITES :
- <site>/par-coeur.js       = moteur.js + style.css + bloc CONFIG du site ;
- <site>/par-coeur-data.js  = cartes tirées du site par sites/<site>.py ;
- <site>/index.html         = bloc <!-- par-coeur:debut --> … <!-- par-coeur:fin --> posé ou mis à jour
                               (avant <!-- assistant:debut -->) ;
- <site>/sw.js              = fichiers ajoutés au précache, nom de cache incrémenté si quelque chose a changé.

Rejouable : à relancer après toute modification du contenu d'un site, du moteur ou du style.
Usage : python3 outils/par-coeur/build.py [site …]
"""
import hashlib, importlib, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
sys.path[:0] = [ICI, os.path.join(ICI, "sites")]

SITES = {
    "pc": {
        "couleurs": {
            "fond": "var(--surface, #FFFFFF)", "fond2": "var(--bg, #FBF8F4)",
            "encre": "var(--ink, #24170C)", "encre2": "var(--ink-2, #5C4A39)", "trait": "var(--ink, #24170C)",
            "acc": "var(--orange, #E45C10)", "acc-fonce": "var(--orange-deep, #A33E00)", "sur-acc": "var(--surface, #FFFFFF)",
            "vert": "var(--ok, #2E7D32)", "rouge": "var(--ko, #B3261E)",
        },
        "polices": {"texte": 'var(--f-sans, system-ui, sans-serif)', "titre": 'var(--f-cond, var(--f-sans, system-ui, sans-serif))'},
        "bouton": {"avant": "#btnCherche", "classe": "btn-theme btn-cherche", "libelle": "Par cœur"},
        # le bouton en plus ne doit pas faire déborder l'en-tête sur un téléphone de 360 px
        "css_hote": "@media (max-width:400px){header{gap:6px}header .pq-ouvrir{padding-left:7px;padding-right:7px}header #btnTheme{padding-left:9px;padding-right:9px}}@media (max-width:340px){header{gap:4px;padding-left:10px;padding-right:10px}}",
    },
}


def lire(p):
    return open(p, encoding="utf-8").read()


def ecrire(p, t):
    ancien = lire(p) if os.path.exists(p) else None
    if ancien != t:
        open(p, "w", encoding="utf-8").write(t)
        return True
    return False


def empreinte(t):
    return hashlib.sha1(t.encode("utf-8")).hexdigest()[:8]


def js(v):
    return json.dumps(v, ensure_ascii=False).replace("</", "<\\/")


def construire(site):
    cfg = SITES[site]
    mod = importlib.import_module(site)
    dossier = os.path.join(RACINE, site)
    donnees = mod.extraire(lire(os.path.join(RACINE, mod.SOURCE)))
    for u in donnees["unites"]:
        for p in u["paquets"]:
            for k in p["cartes"]:
                for ch in ("k", "q", "r"):
                    assert k.get(ch), "%s : carte sans « %s » dans %s" % (site, ch, u["id"])
    liens = [{"ancre": u["ancre"], "unite": u["id"], "texte": u["lien"]} for u in donnees["unites"] if u.get("ancre")]
    for u in donnees["unites"]:
        u.pop("ancre", None); u.pop("lien", None)
    data = "window.PAR_COEUR_DATA=window.PAR_COEUR_DATA||{};window.PAR_COEUR_DATA[" + js(site) + "]=" + js(donnees) + ";\n"
    v_data = empreinte(data)
    config = "\n".join([
        "/* ---------- CONFIG (propre à chaque site, écrit par outils/par-coeur/build.py) ---------- */",
        "  var SITE = " + js(site) + ";",
        "  var NOM = " + js(donnees["nom"]) + ";",
        "  var DONNEES = " + js("par-coeur-data.js?v=" + v_data) + ";",
        "  var COULEURS = " + js(cfg["couleurs"]) + ";",
        "  var POLICES = " + js(cfg["polices"]) + ";",
        "  var BOUTON = " + js(cfg["bouton"]) + ";",
        "  var LIENS = " + js(liens) + ";",
        "  var CSS_HOTE = " + js(cfg.get("css_hote", "")) + ";",
        "  /* ---------- fin CONFIG ---------- */",
    ])
    moteur = lire(os.path.join(ICI, "moteur.js"))
    css = re.sub(r"/\*.*?\*/", "", lire(os.path.join(ICI, "style.css")), flags=re.S)
    css = re.sub(r"\n\s*", "\n", css).strip()
    assert moteur.count("/*CONFIG*/") == 1 and moteur.count("/*CSS*/") == 1
    moteur = moteur.replace("/*CONFIG*/", config, 1).replace("/*CSS*/", "var CSS = " + js(css) + ";", 1)
    v_js = empreinte(moteur)
    change = ecrire(os.path.join(dossier, "par-coeur-data.js"), data)
    change |= ecrire(os.path.join(dossier, "par-coeur.js"), moteur)

    # bloc de chargement dans index.html
    ip = os.path.join(dossier, "index.html")
    html = lire(ip)
    bloc = ("<!-- par-coeur:debut — appli « Par cœur » maintenue à part (par-coeur.js, par-coeur-data.js ; outils/par-coeur/build.py) ; à conserver lors des mises à jour -->\n"
            '<script src="par-coeur.js?v=' + v_js + '" defer></script>\n'
            "<!-- par-coeur:fin -->\n")
    m = re.search(r"<!-- par-coeur:debut.*?<!-- par-coeur:fin -->\n", html, re.S)
    if m:
        html = html[:m.start()] + bloc + html[m.end():]
    else:
        ancre = "<!-- assistant:debut"
        assert html.count(ancre) == 1, "ancre absente dans " + ip
        html = html.replace(ancre, bloc + ancre, 1)
    change |= ecrire(ip, html)

    # service worker : précache des deux fichiers, cache incrémenté si besoin
    sp = os.path.join(dossier, "sw.js")
    sw = lire(sp)
    fichiers = "'./par-coeur.js?v=" + v_js + "', './par-coeur-data.js?v=" + v_data + "'"
    m = re.search(r"\s*/\* par-coeur \*/ '[^\n]*?'(?=\])", sw)
    if m:
        sw2 = sw[:m.start()] + " /* par-coeur */ " + fichiers + sw[m.end():]
    else:
        m2 = re.search(r"(const ASSETS = \[.*?)(\])", sw, re.S)
        assert m2, "ASSETS introuvable dans " + sp
        sw2 = sw[:m2.end(1)] + ", /* par-coeur */ " + fichiers + sw[m2.end(1):]
    if sw2 != sw or change:
        sw2 = re.sub(r"(const CACHE = '[a-z-]+?-v)(\d+)", lambda x: x.group(1) + str(int(x.group(2)) + 1), sw2, count=1) if change or sw2 != sw else sw2
        ecrire(sp, sw2)
    n = sum(len(p["cartes"]) for u in donnees["unites"] for p in u["paquets"])
    print("%s : %d cartes, %d paquets ; par-coeur.js %d Ko, par-coeur-data.js %d Ko%s" % (
        site, n, sum(len(u["paquets"]) for u in donnees["unites"]),
        len(moteur.encode()) // 1024, len(data.encode()) // 1024, " (mis à jour)" if change else " (inchangé)"))


if __name__ == "__main__":
    for s in (sys.argv[1:] or list(SITES)):
        construire(s)
