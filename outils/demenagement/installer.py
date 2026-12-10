"""Pose (ou met à jour) le bloc « demenagement » en tête de chaque service worker.

    python3 outils/demenagement/installer.py

Rejouable. Le bloc vient de outils/demenagement/sw-bloc.js ; voir son commentaire de tête.
Le gabarit du service worker de l'appli Par cœur (outils/par-coeur/appli/sw.js) le reçoit aussi."""
import glob, os, re

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BLOC = open(os.path.join(RACINE, "outils", "demenagement", "sw-bloc.js"), encoding="utf-8").read().strip() + "\n"
MOTIF = re.compile(r"/\* demenagement:debut.*?/\* demenagement:fin \*/\n?", re.S)

fichiers = sorted(glob.glob(os.path.join(RACINE, "*", "sw.js"))) + [os.path.join(RACINE, "outils", "par-coeur", "appli", "sw.js")]
for f in fichiers:
    t = open(f, encoding="utf-8").read()
    n = MOTIF.sub("", t)
    n = BLOC + n
    if n != t:
        open(f, "w", encoding="utf-8").write(n)
        print("mis à jour :", os.path.relpath(f, RACINE))
