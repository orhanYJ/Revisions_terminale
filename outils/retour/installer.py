"""Pose le lien « Toutes les matières » (retour à la page d'accueil commune), le lien « Profil » (compte, installation de l'appli)
et le lien « Ressources » (sites qui ont un commun/ressources/<site>.json, contrôlé ici) dans la navigation de chaque site.

Copie outils/retour/retour.js dans commun/retour.js (habillage propre à chaque site : table STYLES du script), puis écrit dans chaque page (et dans les gabarits des
sites générés, pour qu'une reconstruction le garde) le bloc :
    <!-- retour:debut --><script src="../commun/retour.js?v=N" data-site="…" data-dans="…" data-ou="…" [data-dans2="…" data-ou2="…"] defer></script><!-- retour:fin -->
juste avant </head>. Rejouable : le bloc est remplacé s'il existe. N = empreinte du fichier, donc un changement
de retour.js est servi tout de suite malgré le cache des service workers.

Nouveau site : une ligne dans SITES (sélecteur d'un élément de sa navigation, position du lien, et au besoin un second
emplacement pour l'affichage où le premier est masqué), et son habillage dans STYLES de retour.js.
Usage : python3 outils/retour/installer.py
"""
import hashlib
import os
import re

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# site : (sélecteur, position, gabarit éventuel du site généré[, sélecteur 2, position 2])
# Le lien va dans la navigation du site (menu latéral ou tiroir, barre d'outils, barre du haut). Le second emplacement
# sert quand le premier est absent ou masqué (PC : barre latérale sur ordinateur seulement, pied de page sinon ;
# philo : barre latérale sur ordinateur, menu déroulant sur téléphone).
SITES = {
    "svt": ("#side", "debut", None),
    "pc": (".el-side .el-logo", "apres", None, "body > footer", "debut"),
    "dnl": (".sidebar > .brand", "apres", None),
    "philo": ("aside.sidebar .navsec", "debut", None, ".mob-nav .navsec", "debut"),
    "acl-ecrit": (".topbar .tools", "debut", None),
    "acl-lughnasa": (".topbar .tools", "debut", None),
    "acl-bricklane": (".topbar .tools", "debut", None),
    "acl-oral": ("nav.rail > .brand", "apres", None),
    "acl-oral-1984": ("nav.rail > .brand", "apres", None),
    "acl-oral-butler": ("nav.rail > .brand", "apres", None),
    "italien": ("#indice", "debut", None),
    "redpen": ("#themeToggle", "avant", None),
    "vocab": ("#v-progres > .profil", "apres", None),
    "medecine": ("#v-profil > .profil", "apres", "outils/medecine/modele/tete.html"),
    "maths": ("#menu", "debut", "outils/specialites/maths/src/shell.html"),
    "ses": ("#lat .nav", "debut", "outils/specialites/ses/src/shell.html"),
    "hggsp": ("#nav > h2", "avant", "outils/specialites/hggsp/src/shell.html"),
    "hlp": ("#menu .m-tete", "apres", "outils/specialites/hlp/src/shell.html"),
    "nsi": ("nav.lat .titre-lat", "apres", "outils/specialites/nsi/src/shell.html"),
    "par-coeur": ("#par-coeur >>> .barre .pastilles", "apres", "outils/par-coeur/appli/page.html"),
}

# capte tôt la proposition d'installation de Chrome (le bouton « Installer » du panneau Profil s'en sert)
CAPTE = ('addEventListener("beforeinstallprompt",function(e){e.preventDefault();window.__installer=e;'
         'dispatchEvent(new Event("installer-pret"))})')

BLOC = re.compile(r"<!-- retour:debut -->.*?<!-- retour:fin -->\n?", re.S)


def attr(sel):
    return sel.replace("&", "&amp;").replace('"', "&quot;").replace(">", "&gt;")


def poser(chemin, site, places, v):
    t = open(chemin, encoding="utf-8").read()
    deux = ' data-dans2="%s" data-ou2="%s"' % (attr(places[2]), places[3]) if len(places) > 2 else ""
    bloc = ('<!-- retour:debut --><script>' + CAPTE + '</script><script src="../commun/retour.js?v=%s" data-site="%s" data-dans="%s" data-ou="%s"%s defer></script>'
            '<!-- retour:fin -->\n' % (v, site, attr(places[0]), places[1], deux))
    t2 = BLOC.sub("", t)
    assert t2.count("</head>") == 1, chemin
    t2 = t2.replace("</head>", bloc + "</head>", 1)
    if t2 != t:
        open(chemin, "w", encoding="utf-8").write(t2)
        return True
    return False


NATURES = {"site", "pdf", "video", "chaine", "article", "livre", "outil", "donnees", "images", "annales"}
# noms à ne jamais publier, encodés pour ne pas les écrire en clair dans le dépôt
NOMS = __import__("base64").b64decode("cGhpbGlwfGJlbGxvbnxiZ2lsYmVydHxvcmhhbnxjZW5naXo=").decode()
INTERDITS = re.compile(r"padlet|\b(" + NOMS + r")\b|\bros\b|ton prof|vu en classe", re.I)


def ressources():
    """Contrôle commun/ressources/<site>.json (format : outils/ressources/CAHIER.md) et rend {site: empreinte}."""
    import json
    dossier = os.path.join(RACINE, "commun/ressources")
    res = {}
    if not os.path.isdir(dossier):
        return res
    for nom in sorted(os.listdir(dossier)):
        if not nom.endswith(".json"):
            continue
        site, chemin = nom[:-5], os.path.join(dossier, nom)
        brut = open(chemin, "rb").read()
        d = json.loads(brut)
        assert site in SITES, "ressources d'un site inconnu : " + nom
        vus = set()
        for g in d["groupes"]:
            assert g["t"] and g["l"], (nom, g.get("t"))
            for e in g["l"]:
                assert set(e) <= {"t", "u", "d", "k", "s"}, (nom, e)
                assert e["t"] and e["u"].startswith("https://"), (nom, e)
                assert e.get("k", "site") in NATURES, (nom, e)
                assert e["u"] not in vus, ("adresse en double", nom, e["u"])
                vus.add(e["u"])
                assert "\u2014" not in e.get("d", ""), ("tiret cadratin", nom, e["t"])
                assert not INTERDITS.search(e["t"] + " " + e.get("d", "") + " " + e["u"]), ("mention interdite", nom, e)
        res[site] = hashlib.sha1(brut).hexdigest()[:8]
        print("%-48s %d liens" % ("commun/ressources/" + nom, len(vus)))
    return res


def main():
    import json
    src = open(os.path.join(RACINE, "outils/retour/retour.js"), encoding="utf-8").read()
    assert src.count("/*RES*/{}/*FIN-RES*/") == 1
    src = src.replace("/*RES*/{}/*FIN-RES*/", json.dumps(ressources(), sort_keys=True))
    v = hashlib.sha1(src.encode()).hexdigest()[:8]
    os.makedirs(os.path.join(RACINE, "commun"), exist_ok=True)
    open(os.path.join(RACINE, "commun/retour.js"), "w", encoding="utf-8").write(src)
    for site, (sel, ou, gabarit, *autre) in SITES.items():
        for chemin in [os.path.join(site, "index.html")] + ([gabarit] if gabarit else []):
            ch = poser(os.path.join(RACINE, chemin), site, [sel, ou] + autre, v)
            print("%-48s %s" % (chemin, "posé" if ch else "inchangé"))
    print("retour.js v=%s" % v)


if __name__ == "__main__":
    main()
