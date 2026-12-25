"""Pose le mode léger commun (outils/leger/leger.js) tout en haut du <head> de chaque site,
avant tout autre script, et dans les gabarits des sites générés (pour qu'une reconstruction le garde).
Le bloc porte aussi outils/leger/pages.js (transition de vue entre les pages), seul posé dans les pages de la racine
(bloc <!-- vt-pages:debut --> … <!-- vt-pages:fin -->).

Bloc écrit en ligne (pas de fichier à charger, rien à attendre) :
    <!-- leger:debut --><style>…</style><script>…</script><!-- leger:fin -->
Rejouable : le bloc est remplacé s'il existe. Liste des sites : celle de outils/retour/installer.py.
La page d'accueil commune a son propre mode léger (index.html), qui lit et écrit les mêmes clés.
Usage : python3 outils/leger/installer.py
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", ".."))
sys.path.insert(0, os.path.join(RACINE, "outils", "retour"))
from installer import SITES  # noqa: E402

# Animations et transitions ramenées à leur état final, flous d'arrière-plan retirés.
CSS = ("html.leger *,html.leger *::before,html.leger *::after{animation-duration:1ms!important;animation-delay:0s!important;"
       "animation-iteration-count:1!important;transition-duration:1ms!important;transition-delay:0s!important;"
       "-webkit-backdrop-filter:none!important;backdrop-filter:none!important;scroll-behavior:auto!important}"
       # LEGER.fondu (leger.js) : la nouvelle vue monte en fondu par-dessus l'ancienne, opacité seule
       "html[data-fondu]::view-transition-group(*),html[data-fondu]::view-transition-image-pair(*){animation:none!important}"
       "html[data-fondu]::view-transition-old(*){animation:none!important;mix-blend-mode:normal}"
       "html[data-fondu]::view-transition-new(*){animation:lg-fondu .2s ease-out both!important;mix-blend-mode:normal}"
       "@keyframes lg-fondu{from{opacity:0}}")

BLOC = re.compile(r"<!-- leger:debut -->.*?<!-- leger:fin -->\n?", re.S)
TETE = re.compile(r"<head(\s[^>]*)?>\n?")
CHARSET = re.compile(r"\s*<meta charset=[^>]*>\n?", re.I)


def minifier(js):
    js = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    return "\n".join(l.strip() for l in js.splitlines() if l.strip())


def poser(chemin, bloc):
    t = open(chemin, encoding="utf-8").read()
    t2 = BLOC.sub("", t)
    m = TETE.search(t2)
    assert m, chemin
    c = CHARSET.match(t2, m.end())
    if c: m = c   # le jeu de caractères reste dans les premiers octets
    t2 = t2[:m.end()] + bloc + t2[m.end():]
    if t2 != t:
        open(chemin, "w", encoding="utf-8").write(t2)
        return True
    return False


# Pages de la racine : la page d'accueil a son propre mode léger ; elles ne reçoivent que la transition entre les pages.
PAGES = ["index.html", "apropos.html", "confidentialite.html", "mentions-legales.html", "commentaire.html"]
BLOC_PAGES = re.compile(r"<!-- vt-pages:debut -->.*?<!-- vt-pages:fin -->\n?", re.S)


def poser_pages(chemin, bloc):
    t = open(chemin, encoding="utf-8").read()
    t2 = BLOC_PAGES.sub("", t)
    m = TETE.search(t2)
    assert m, chemin
    c = CHARSET.match(t2, m.end())
    if c: m = c
    t2 = t2[:m.end()] + bloc + t2[m.end():]
    if t2 != t:
        open(chemin, "w", encoding="utf-8").write(t2)
        return True
    return False


def main():
    js = minifier(open(os.path.join(ICI, "leger.js"), encoding="utf-8").read())
    pages = minifier(open(os.path.join(ICI, "pages.js"), encoding="utf-8").read())
    assert "</script" not in js and "</script" not in pages
    bloc = "<!-- leger:debut --><style>%s</style><script>%s</script><script>%s</script><!-- leger:fin -->\n" % (CSS, js, pages)
    for site, (sel, ou, gabarit, *autre) in SITES.items():
        for chemin in [os.path.join(site, "index.html")] + ([gabarit] if gabarit else []):
            ch = poser(os.path.join(RACINE, chemin), bloc)
            print("%-48s %s" % (chemin, "posé" if ch else "inchangé"))
    bloc_p = "<!-- vt-pages:debut --><script>%s</script><!-- vt-pages:fin -->\n" % pages
    for chemin in PAGES:
        ch = poser_pages(os.path.join(RACINE, chemin), bloc_p)
        print("%-48s %s" % (chemin, "posé" if ch else "inchangé"))


if __name__ == "__main__":
    main()
