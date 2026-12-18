#!/usr/bin/env python3
"""Construit l'appli à part « Par cœur » (par-coeur/ à la racine) : une seule séance quotidienne,
les cartes « Par cœur » de toutes les matières réunies.

Lit la liste des sites qui ont « Par cœur » (sites/<site>.py, comme build.py), leur identité (CONFIG["skin"] :
une identité = une matière ; les trois sites d'ACL écrit en forment une, de même pour l'ACL oral), le nombre de
cartes et la version de leur <site>/par-coeur-data.js (même empreinte que build.py : l'appli et le site
partagent le même fichier et le même cache). Une matière ajoutée plus tard entre en relançant ce script.

Écrit, dans par-coeur/ :
- par-coeur.js  = moteur.js (le même que dans les sites) + style.css de base + appli/style.css + le code de
                  l'appli (appli/appli.js, à la place du repère APPLI-CODE) + CONFIG de l'appli
                  (sources = un fichier de cartes par site, chargé seulement si la matière est choisie ;
                  mascottes autonomes de appli/mascottes/, faites par mascottes.js) ;
- index.html    = appli/page.html (le bloc <!-- compte:debut … compte:fin --> posé par outils/compte/build.py est gardé) ;
- manifest.json, sw.js (précache de l'appli ; fichiers de cartes des matières et polices des sites mis en cache
                  au premier usage ; le passage sans cache des services Google et le précache du compte sont gardés) ;
- icon-192.png et icon-512.png ne sont pas écrits ici : node outils/par-coeur/icones.js.
Rejouable : le nom du cache du sw.js ne monte que si quelque chose a changé.

Ordre après une modification d'un site : python3 outils/par-coeur/build.py <site>, puis ce script.
Après une modification d'une mascotte ou de l'identité d'une matière : node outils/par-coeur/mascottes.js, puis ce script.
Usage : python3 outils/par-coeur/appli.py
"""
import hashlib, importlib, json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
APP = os.path.join(ICI, "appli")
SORTIE = os.path.join(RACINE, "par-coeur")
sys.path[:0] = [ICI, os.path.join(ICI, "sites")]
import build  # noqa: E402  (mêmes outils : lire, ecrire, empreinte, js, sites)

EPREUVE = "2027-06-25"   # « fin juin » par défaut ; réglable dans l'appli
# une matière = une identité (skin) ; nom affiché, nom dans une phrase (« te conseille … »), étiquette des cartes, groupe
# (« Mon parcours » : spe = spécialité, montrée si l'élève l'a choisie ; commun = tout le monde ; gb = section internationale
# britannique) ; ordre. Une identité inconnue prend le nom de son site et compte comme commune.
MATIERES = {
    "pc": ("Physique-chimie", "la physique-chimie", "Physique-chimie", "spe"),
    "dnl": ("Histoire-géo (DNL)", "l'histoire-géo", "Histoire-géo", "gb"),
    "svt": ("SVT", "la SVT", "SVT", "spe"),
    "philo": ("Philosophie", "la philo", "Philo", "commun"),
    "acl-ecrit": ("ACL écrit", "l'ACL écrit", "ACL écrit", "gb"),
    "acl-oral": ("ACL oral", "l'ACL oral", "ACL oral", "gb"),
    "maths": ("Mathématiques", "les maths", "Maths", "spe"),
    "ses": ("SES", "les SES", "SES", "spe"),
    "hggsp": ("HGGSP", "l'HGGSP", "HGGSP", "spe"),
    "hlp": ("HLP", "la HLP", "HLP", "spe"),
    "nsi": ("NSI", "la NSI", "NSI", "spe"),
}
COULEUR_DEFAUT = "#8A84A0"
# couleur de la médaille de chaque matière : l'accent de son site (couleurs.json, lu par mascottes.js), sauf quand deux
# matières se ressembleraient trop (DNL et ACL écrit ont le même bleu marine, ACL oral et PC le même orange) ou quand
# l'accent du site n'est pas une couleur simple (HGGSP : light-dark())
COULEUR_MATIERE = {"dnl": "#2F5DB8", "acl-ecrit": "#A8832C", "acl-oral": "#4E4640",
                   # spécialités (02/12/2026) : trois bleus (DNL, maths, NSI) et deux rouges (HGGSP, HLP) à séparer
                   "maths": "#6D3FD0", "ses": "#0B7285", "hggsp": "#B3241B", "hlp": "#8A5A2B", "nsi": "#5C940D"}


def donnees(site):
    """Le fichier de cartes du site : (texte, objet)."""
    t = build.lire(os.path.join(RACINE, site, "par-coeur-data.js"))
    m = re.search(r"window\.PAR_COEUR_DATA\[[^\]]+\]=(.*);\s*$", t, re.S)
    assert m, "fichier de cartes illisible : " + site
    return t, json.loads(m.group(1))


def polices_sites(site, d):
    """@font-face des polices nommées par le CSS des cartes d'un site (ex. « PC Formules »), adresses réécrites vers le site."""
    css = d.get("css") or ""
    noms = set(n for decl in re.findall(r"font-family:([^;}]*)", css) for n in re.findall(r'\\?"([^"\\]+)\\?"', decl))
    if not noms:
        return []
    html = build.lire(os.path.join(RACINE, site, "index.html"))
    out = []
    for bloc in re.findall(r"@font-face\{[^}]*\}", html):
        m = re.search(r'font-family:\s*"([^"]+)"', bloc)
        if m and m.group(1) in noms:
            out.append(re.sub(r"url\((['\"]?)(?![a-z]+:|/|\.\./)", lambda x: "url(" + x.group(1) + "../" + site + "/", bloc))
    return out


def main():
    couleurs = json.load(open(os.path.join(APP, "mascottes", "couleurs.json"), encoding="utf-8"))
    sources, mats, masc, polices, css_m = [], {}, {}, [], []
    mods = {s: importlib.import_module(s) for s in build.sites()}
    ordre = list(MATIERES)
    def rang(s):   # par matière, le site qui porte le nom de l'identité d'abord (le hub), puis les autres
        skin = mods[s].CONFIG.get("skin") or s
        return (ordre.index(skin) if skin in ordre else len(ordre), skin, s != skin, s)
    for site in sorted(mods, key=rang):
        mod = mods[site]
        skin = mod.CONFIG.get("skin") or site
        texte, d = donnees(site)
        n = sum(len(p["cartes"]) for u in d["unites"] for p in u["paquets"])
        n_pub = sum(1 for u in d["unites"] for p in u["paquets"] for c in p["cartes"] if not c.get("rs"))
        sources.append({"site": site, "url": "../" + site + "/par-coeur-data.js?v=" + build.empreinte(texte), "nom": d["nom"]})
        if skin not in mats:
            nom, court, etiquette, groupe = MATIERES.get(skin, (d["nom"], d["nom"], d["nom"], "commun"))
            mats[skin] = {"id": skin, "nom": nom, "court": court, "etiquette": etiquette, "g": groupe, "sites": [], "url": "../" + skin + "/", "total": 0, "publiques": 0}
        m = mats[skin]
        if mod.CONFIG.get("reserve_seul"):
            m["reserve"] = True
        m["sites"].append(site)
        m["total"] += n
        m["publiques"] += n_pub   # cartes visibles sans l'espace réservé (sans « rs »)
        # mascotte autonome (styles inscrits dans le SVG par mascottes.js), la même pour tous les sites d'une matière
        f = os.path.join(APP, "mascottes", skin + ".svg")
        assert os.path.exists(f), "mascotte autonome absente : lancer node outils/par-coeur/mascottes.js (" + skin + ")"
        svg = re.sub(r">\s+<", "><", build.lire(f)).strip()
        info = json.load(open(os.path.join(ICI, "skins", skin, "mascotte.json"), encoding="utf-8"))
        masc[site] = {"nom": info["nom"], "svg": svg}
        coul = COULEUR_MATIERE.get(skin) or (couleurs.get(skin) or {}).get("acc") or COULEUR_DEFAUT
        css_m.append('[data-s="%s"]{--m:%s}' % (site, coul))
        polices += [p for p in polices_sites(site, d) if p not in polices]
    for m in mats.values():   # le site de la matière : celui qui porte le nom de l'identité, sinon le premier
        if not os.path.isdir(os.path.join(RACINE, m["id"])):
            m["url"] = "../" + m["sites"][0] + "/"
    liste = sorted(mats.values(), key=lambda m: ordre.index(m["id"]) if m["id"] in ordre else len(ordre))

    config = "\n".join([
        "/* ---------- CONFIG de l'appli à part (écrit par outils/par-coeur/appli.py) ---------- */",
        '  var SITE = "par-coeur";',
        '  var NOM = "Toutes les matières";',
        "  var DONNEES = null;",
        "  var COULEURS = " + build.js({"fond": "var(--ap-carte)", "fond2": "var(--ap-fond)", "encre": "var(--ap-encre)", "encre2": "var(--ap-encre2)",
                                         "trait": "var(--ap-ligne)", "acc": "var(--ap-acc)", "acc-fonce": "var(--ap-acc-fonce)", "sur-acc": "var(--ap-sur-acc)",
                                         "vert": "var(--ap-vert)", "rouge": "var(--ap-rouge)"}) + ";",
        "  var POLICES = " + build.js({"texte": '"PQ Texte", system-ui, sans-serif', "titre": '"PQ Titre", "PQ Texte", system-ui, sans-serif'}) + ";",
        "  var BOUTON = {};",
        "  var LIENS = [];",
        '  var CSS_HOTE = "";',
        "  var MASCOTTE = null;",
        "  var REGLAGES = null;",
        "  var APPLI = " + build.js({"sources": sources, "matieres": liste, "epreuve": EPREUVE}) + ";",
        "  var MASCOTTES = " + build.js(masc) + ";",
        "  /* ---------- fin CONFIG ---------- */",
    ])
    moteur = build.lire(os.path.join(ICI, "moteur.js"))
    css = build.lire(os.path.join(ICI, "style.css")) + "\n" + build.lire(os.path.join(APP, "style.css")) + "\n" + "".join(css_m)
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\n\s*", "\n", css).strip()
    for rep in ("/*CONFIG*/", "/*CSS*/", "/*APPLI-CODE*/"):
        assert moteur.count(rep) == 1, rep
    moteur = (moteur.replace("/*CONFIG*/", config, 1).replace("/*CSS*/", "var CSS = " + build.js(css) + ";", 1)
              .replace("/*APPLI-CODE*/", build.lire(os.path.join(APP, "appli.js")).strip(), 1))
    v_js = build.empreinte(moteur)
    os.makedirs(SORTIE, exist_ok=True)
    change = build.ecrire(os.path.join(SORTIE, "par-coeur.js"), moteur)

    # page : le bloc du compte (outils/compte/build.py) est gardé tel quel
    ip = os.path.join(SORTIE, "index.html")
    page = build.lire(os.path.join(APP, "page.html")).replace("__V_JS__", v_js).replace("__POLICES_SITES__", "\n".join(polices))
    if os.path.exists(ip):
        m = re.search(r"<!-- compte:debut.*?<!-- compte:fin -->\n", build.lire(ip), re.S)
        if m:
            page = page.replace("<!-- par-coeur:debut", m.group(0) + "<!-- par-coeur:debut", 1)
    change |= build.ecrire(ip, page)

    manifeste = {
        "name": "Par cœur — Révisions Terminale", "short_name": "Par cœur",
        "description": "Apprendre par cœur, toutes matières réunies : une dose de 10 à 30 minutes par jour, les cartes à revoir d'abord, puis des cartes nouvelles.",
        "lang": "fr", "start_url": "./", "scope": "./", "display": "standalone",
        "background_color": "#F4F2F7", "theme_color": "#C2255C",
        "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
                  {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}],
    }
    change |= build.ecrire(os.path.join(SORTIE, "manifest.json"), json.dumps(manifeste, ensure_ascii=False, indent=2) + "\n")

    # service worker
    sp = os.path.join(SORTIE, "sw.js")
    ancien = build.lire(sp) if os.path.exists(sp) else ""
    m = re.search(r"CACHE = \"par-coeur-v(\d+)\"", ancien)
    n_cache = int(m.group(1)) if m else 1
    compte = re.search(r"/\* compte \*/ .*? /\* fin compte \*/, ", ancien)
    polices_app = sorted(f for f in os.listdir(os.path.join(SORTIE, "polices")) if f.endswith(".woff2"))
    assets = ["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "par-coeur.js?v=" + v_js] + ["polices/" + f for f in polices_app]
    gabarit = build.lire(os.path.join(APP, "sw.js"))
    def sw_avec(n):
        return gabarit.replace("__CACHE__", "par-coeur-v%d" % n).replace("__ASSETS__", (compte.group(0) if compte else "") + ", ".join(json.dumps(a) for a in assets))
    sw = sw_avec(n_cache)
    if ancien and sw != ancien:
        sw = sw_avec(n_cache + 1)
    change |= build.ecrire(sp, sw)

    total = sum(m["total"] for m in liste)
    print("par-coeur : %d matières, %d sites, %d cartes ; par-coeur.js %d Ko%s" % (
        len(liste), len(sources), total, len(moteur.encode()) // 1024, " (mis à jour)" if change else " (inchangé)"))
    for m in liste:
        print("  %-10s %-20s %4d cartes  %s" % (m["id"], m["nom"], m["total"], ", ".join(m["sites"])))


if __name__ == "__main__":
    main()
