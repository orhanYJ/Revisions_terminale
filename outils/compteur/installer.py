#!/usr/bin/env python3
"""Compteur de visites anonyme (Cloudflare Web Analytics, 13/12/2026).

Pose avant </head> des pages publiques le bloc
<!-- compteur:debut --> ... <!-- compteur:fin -->, qui charge la balise de
Cloudflare seulement sur revisions-terminale.com (pas en essai local).
Sans cookie ni identifiant : Cloudflare compte les pages vues, les pays,
les appareils et les pages d'où l'on vient.

Le jeton est public par nature (il est dans chaque page) : ce n'est pas un secret.

Dans chaque sw.js des sites comptés, ajoute une ligne qui laisse passer sans
cache les requêtes vers cloudflareinsights.com.

En tête et non en fin de page : des extracteurs (Par cœur) cherchent le
dernier script juste avant </body>.

Rejouable. Nouveau site public : l'ajouter à SITES de outils/apercu/installer.py
(ou à AUTRES ci-dessous), puis relancer ce script.
Jamais : medecine, cdm, fenuareo, commentaires-recus, transfert, 404.
"""
import os
import re
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RACINE, "outils", "apercu"))
from installer import SITES, PAGES  # noqa: E402

JETON = "15bb51d0c7274d56bee418e28a6bc747"
HOTE = "revisions-terminale.com"

BLOC = (
    "<!-- compteur:debut -->\n"
    "<script>(function(){if(location.hostname!==\"" + HOTE + "\")return;"
    "var s=document.createElement(\"script\");s.type=\"module\";"
    "s.src=\"https://static.cloudflareinsights.com/beacon.min.js\";"
    "s.setAttribute(\"data-cf-beacon\",'{\"token\": \"" + JETON + "\"}');"
    "document.head.appendChild(s);})();</script>\n"
    "<!-- compteur:fin -->\n"
)
MOTIF = re.compile(r"<!-- compteur:debut -->.*?<!-- compteur:fin -->\n?", re.S)

AUTRES = ["italien"]  # publics mais hors du plan du site
PAGES_SEULES = PAGES + ["commentaire.html"]

LIGNE_SW = "if (/(^|\\.)cloudflareinsights\\.com$/.test(new URL({r}.url).hostname)) return;   /* compteur : jamais en cache */"
GOOGLE = re.compile(r"\n([ \t]*)if \(/\(\^\|\\\.\)\(googleapis\|firebaseapp\|google\)\\\.com\$/\.test\(new URL\(([\w.]+)\.url\)\.hostname\)\) return;[^\n]*\n")


def lire(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ecrire(p, t):
    if lire(p) == t:
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    return True


def poser(chemin):
    t = MOTIF.sub("", lire(chemin))
    assert t.count("</head>") == 1, "</head> absent ou multiple : " + chemin
    i = t.index("</head>")
    return ecrire(chemin, t[:i] + BLOC + t[i:])


def sw(chemin):
    t = lire(chemin)
    if "/* compteur :" in t:
        return False
    m = GOOGLE.search(t)
    assert m, "ligne du compte introuvable : " + chemin
    ligne = m.group(1) + LIGNE_SW.replace("{r}", m.group(2)) + "\n"
    return ecrire(chemin, t[:m.end()] + ligne + t[m.end():])


def main():
    pages, sws = [], []
    for dossier, (_, _, gabarit) in SITES.items():
        pages.append(os.path.join(dossier, "index.html") if dossier else "index.html")
        if gabarit:
            pages.append(gabarit)
        if dossier:
            sws.append(os.path.join(dossier, "sw.js"))
    for d in AUTRES:
        pages.append(os.path.join(d, "index.html"))
        sws.append(os.path.join(d, "sw.js"))
    pages += PAGES_SEULES
    sws.append("outils/par-coeur/appli/sw.js")
    for p in pages:
        print("%-45s %s" % (p, "posé" if poser(os.path.join(RACINE, p)) else "inchangé"))
    for p in sws:
        print("%-45s %s" % (p, "mis à jour" if sw(os.path.join(RACINE, p)) else "inchangé"))


if __name__ == "__main__":
    main()
