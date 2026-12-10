#!/usr/bin/env python3
"""Construit l'appli « Par cœur » de chaque site.

Pour chaque site déclaré dans SITES :
- <site>/par-coeur.js       = moteur.js + style.css + identité de la matière (skins/<skin>/ : style.css,
                               mascotte.svg, mascotte.json {nom}) + bloc CONFIG du site ;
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

def sites():
    """Les sites qui ont un extracteur dans sites/<site>.py (avec CONFIG et extraire())."""
    return sorted(f[:-3] for f in os.listdir(os.path.join(ICI, "sites")) if f.endswith(".py") and not f.startswith("_"))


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


def verifier(site, donnees):
    """Contrôle le format des cartes (voir CAHIER.md)."""
    cles = set()
    for u in donnees["unites"]:
        assert u.get("id") and u.get("titre") and u.get("court") and u.get("paquets"), "%s : unité incomplète %r" % (site, u.get("id"))
        for p in u["paquets"]:
            assert p.get("titre") and p.get("cartes"), "%s : paquet vide dans %s" % (site, u["id"])
            for k in p["cartes"]:
                for ch in ("k", "q", "r"):
                    assert k.get(ch), "%s : carte sans « %s » dans %s : %r" % (site, ch, u["id"], k.get("k"))
                assert k["k"] not in cles, "%s : clé en double %r" % (site, k["k"])
                cles.add(k["k"])
                if "date" in k:
                    assert isinstance(k["date"], (int, float)), "%s : date non numérique %r" % (site, k["k"])
                if "pts" in k:
                    assert isinstance(k["pts"], list) and len(k["pts"]) >= 2, "%s : pts trop courts %r" % (site, k["k"])
                if "cit" in k:
                    assert isinstance(k["cit"], str) and len(k["cit"].split()) >= 2, "%s : cit trop courte %r" % (site, k["k"])
                for ch in k:
                    assert ch in CHAMPS, "%s : champ inconnu « %s » (%r)" % (site, ch, k["k"])


CHAMPS = {"k", "t", "q", "qq", "r", "x", "g", "fr", "inv", "qqi", "date", "dl", "ev", "cit", "pts", "qc", "rc", "rs", "xrs"}


def skin(nom):
    """Identité de la matière : feuille de style et mascotte (facultatives)."""
    d = os.path.join(ICI, "skins", nom or "")
    css = lire(os.path.join(d, "style.css")) if nom and os.path.exists(os.path.join(d, "style.css")) else ""
    masc = None
    if nom and os.path.exists(os.path.join(d, "mascotte.svg")):
        svg = re.sub(r"<!--.*?-->", "", lire(os.path.join(d, "mascotte.svg")), flags=re.S)
        svg = re.sub(r"<\?xml[^>]*>", "", svg)
        svg = re.sub(r">\s+<", "><", svg).strip()
        info = json.load(open(os.path.join(d, "mascotte.json"), encoding="utf-8"))
        masc = {"nom": info["nom"], "svg": svg}
    return css, masc


# Clés d'avant une réécriture du texte d'un site (tirets cadratins retirés le 03/12/2026) : la carte garde son
# identifiant, donc la progression de l'élève. { site: { clé actuelle: ancienne clé } }
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cles-anciennes.json")
CLES_ANCIENNES = json.load(open(_p, encoding="utf-8")) if os.path.exists(_p) else {}


def construire(site):
    mod = importlib.import_module(site)
    cfg = mod.CONFIG
    dossier = os.path.join(RACINE, site)
    donnees = mod.extraire(lire(os.path.join(RACINE, mod.SOURCE)))
    anciennes = CLES_ANCIENNES.get(site, {})
    for u in donnees["unites"]:
        for p in u["paquets"]:
            for c in p["cartes"]:
                c["k"] = anciennes.get(c["k"], c["k"])
    verifier(site, donnees)
    liens = list(donnees.pop("liens", []))
    for u in donnees["unites"]:
        if u.get("ancre"):
            liens.append({"ancre": u["ancre"], "unite": u["id"], "texte": u["lien"]})
        u.pop("ancre", None); u.pop("lien", None)
    data = "window.PAR_COEUR_DATA=window.PAR_COEUR_DATA||{};window.PAR_COEUR_DATA[" + js(site) + "]=" + js(donnees) + ";\n"
    v_data = empreinte(data)
    css_skin, masc = skin(cfg.get("skin"))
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
        "  var MASCOTTE = " + js(masc) + ";",
        "  var REGLAGES = " + ("{ cles: " + js(cfg["reglages"]["cles"]) + ", appliquer: " + cfg["reglages"]["js"] + " }" if cfg.get("reglages") else "null") + ";",
        *(["  if (!window.RESERVE) return;   /* site masqué sans l'espace réservé (CONFIG reserve_seul) */"] if cfg.get("reserve_seul") else []),
        "  /* ---------- fin CONFIG ---------- */",
    ])
    moteur = lire(os.path.join(ICI, "moteur.js"))
    css = re.sub(r"/\*.*?\*/", "", lire(os.path.join(ICI, "style.css")) + "\n" + css_skin, flags=re.S)
    css = re.sub(r"\n\s*", "\n", css).strip()
    assert moteur.count("/*CONFIG*/") == 1 and moteur.count("/*CSS*/") == 1
    moteur = moteur.replace("/*CONFIG*/", config, 1).replace("/*CSS*/", "var CSS = " + js(css) + ";", 1)
    assert moteur.count("/*APPLI-CODE*/") == 1
    moteur = moteur.replace("/*APPLI-CODE*/", "/* (code de l'appli à part par-coeur/ : absent des sites) */", 1)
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
    # le bloc n'est pas forcément en fin de liste (le mouvement des spécialités pose le sien après)
    m = re.search(r"\s*/\* par-coeur \*/ '\./par-coeur\.js\?v=[^']*', '\./par-coeur-data\.js\?v=[^']*'", sw)
    if m:
        sw2 = sw[:m.start()] + " /* par-coeur */ " + fichiers + sw[m.end():]
    else:
        m2 = re.search(r"((?:const|var) (?:ASSETS|CORE) = \[.*?)(\])", sw, re.S)
        assert m2, "ASSETS introuvable dans " + sp
        sw2 = sw[:m2.end(1)] + ", /* par-coeur */ " + fichiers + sw[m2.end(1):]
    if sw2 != sw or change:
        sw2 = re.sub(r"(CACHE = ['\"][a-z-]+?-v)(\d+)", lambda x: x.group(1) + str(int(x.group(2)) + 1), sw2, count=1)
        ecrire(sp, sw2)
    n = sum(len(p["cartes"]) for u in donnees["unites"] for p in u["paquets"])
    print("%s : %d cartes, %d paquets ; par-coeur.js %d Ko, par-coeur-data.js %d Ko%s" % (
        site, n, sum(len(u["paquets"]) for u in donnees["unites"]),
        len(moteur.encode()) // 1024, len(data.encode()) // 1024, " (mis à jour)" if change else " (inchangé)"))


if __name__ == "__main__":
    for s in (sys.argv[1:] or sites()):
        construire(s)
