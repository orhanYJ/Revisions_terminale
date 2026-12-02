"""Après la régénération d'un index.html de spécialité par son build.py : repose les blocs que d'autres outils
écrivent dans la page et que shell.html ne contient pas (« Par cœur » : outils/par-coeur/build.py ; compte Google :
outils/compte/build.py). Appelé à la fin de chaque build.py de spécialité ; rejouable (les deux outils n'écrivent que
ce qui a changé, et « Par cœur » refait ses cartes avec le contenu à jour)."""
import os, subprocess, sys

OUTILS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def reposer(site):
    if os.path.exists(os.path.join(OUTILS, "par-coeur", "sites", site + ".py")):
        subprocess.run([sys.executable, os.path.join(OUTILS, "par-coeur", "build.py"), site], check=True)
    subprocess.run([sys.executable, os.path.join(OUTILS, "compte", "build.py")], check=True)
