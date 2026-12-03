"""Pose le lien « Toutes les matières » (retour à la page d'accueil commune) sur la page d'accueil de chaque site.

Copie outils/retour/retour.js dans commun/retour.js (habillage propre à chaque site : table STYLES du script), puis écrit dans chaque page (et dans les gabarits des
sites générés, pour qu'une reconstruction le garde) le bloc :
    <!-- retour:debut --><script src="../commun/retour.js?v=N" data-site="…" data-dans="…" data-ou="…" defer></script><!-- retour:fin -->
juste avant </head>. Rejouable : le bloc est remplacé s'il existe. N = empreinte du fichier, donc un changement
de retour.js est servi tout de suite malgré le cache des service workers.

Nouveau site : une ligne dans SITES (sélecteur d'un élément de sa page d'accueil, et position du lien).
Usage : python3 outils/retour/installer.py
"""
import hashlib
import os
import re

RACINE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# site : (sélecteur, position, gabarit éventuel du site généré)
SITES = {
    "svt": ("#view > .hero", "debut", None),
    "pc": ("#page-accueil .hero", "debut", None),
    "dnl": (".home .frontis-text", "debut", None),
    "philo": (".main .hero", "debut", None),
    "acl-ecrit": ("header.board .board-in", "debut", None),
    "acl-lughnasa": ("header.board .board-in", "debut", None),
    "acl-bricklane": ("header.board .board-in", "debut", None),
    "acl-oral": ("#hub .hero", "debut", None),
    "acl-oral-1984": ("#hub .hero", "debut", None),
    "acl-oral-butler": ("#hub .hero", "debut", None),
    "italien": ("body > header", "debut", None),
    "redpen": ("header.hero", "debut", None),
    "vocab": ("#v-jour", "debut", None),
    "medecine": ("#v-accueil", "debut", "outils/medecine/modele/tete.html"),
    "maths": ("#page .hero", "debut", "outils/specialites/maths/src/shell.html"),
    "ses": (".une", "debut", "outils/specialites/ses/src/shell.html"),
    "hggsp": ("section.une", "debut", "outils/specialites/hggsp/src/shell.html"),
    "hlp": ("section.frontispice", "debut", "outils/specialites/hlp/src/shell.html"),
    "nsi": (".heros", "debut", "outils/specialites/nsi/src/shell.html"),
    "par-coeur": ("#par-coeur >>> .ap-tete", "avant", "outils/par-coeur/appli/page.html"),
}

BLOC = re.compile(r"<!-- retour:debut -->.*?<!-- retour:fin -->\n?", re.S)


def poser(chemin, site, sel, ou, v):
    t = open(chemin, encoding="utf-8").read()
    bloc = ('<!-- retour:debut --><script src="../commun/retour.js?v=%s" data-site="%s" data-dans="%s" data-ou="%s" defer></script>'
            '<!-- retour:fin -->\n' % (v, site, sel.replace('"', "&quot;").replace(">", "&gt;"), ou))
    t2 = BLOC.sub("", t)
    assert t2.count("</head>") == 1, chemin
    t2 = t2.replace("</head>", bloc + "</head>", 1)
    if t2 != t:
        open(chemin, "w", encoding="utf-8").write(t2)
        return True
    return False


def main():
    src = open(os.path.join(RACINE, "outils/retour/retour.js"), encoding="utf-8").read()
    v = hashlib.sha1(src.encode()).hexdigest()[:8]
    os.makedirs(os.path.join(RACINE, "commun"), exist_ok=True)
    open(os.path.join(RACINE, "commun/retour.js"), "w", encoding="utf-8").write(src)
    for site, (sel, ou, gabarit) in SITES.items():
        for chemin in [os.path.join(site, "index.html")] + ([gabarit] if gabarit else []):
            ch = poser(os.path.join(RACINE, chemin), site, sel, ou, v)
            print("%-48s %s" % (chemin, "posé" if ch else "inchangé"))
    print("retour.js v=%s" % v)


if __name__ == "__main__":
    main()
