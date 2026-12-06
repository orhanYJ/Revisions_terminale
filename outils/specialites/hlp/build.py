#!/usr/bin/env python3
"""Assemble hlp/index.html à partir des sources de src/ (CSS, données, application)."""
import json, os, re, subprocess

# Entrées « en travaux » : leur contenu reste écrit dans src/ mais n'est pas publié (ni cours, ni QCM, ni cartes,
# ni animations, ni sujet, ni recherche) ; le sommaire les montre à leur place, avec l'étiquette « En travaux ».
# Pour remettre une entrée en ligne, retirer son identifiant de cette liste, puis relancer build.py.
EN_TRAVAUX = ["e4", "e5", "e6"]

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "src")
RACINE = os.path.normpath(os.path.join(ICI, "..", "..", ".."))
def lire(n):
    with open(os.path.join(SRC, n), encoding="utf-8") as f:
        return f.read()
shell = lire("shell.html")
# Données : le tronc commun d'abord, puis toutes les entrées (data-e*.js, dans l'ordre des noms),
# puis l'atelier, les animations et les pages transversales. Un nouveau fichier data-e<N>.js est pris d'office.
ENTREES = sorted(n for n in os.listdir(SRC) if n.startswith("data-e") and n.endswith(".js"))
ANIMS = sorted(n for n in os.listdir(SRC) if n.startswith("data-anims-") and n.endswith(".js"))
ORDRE = ["data-commun.js"] + ENTREES + ["data-sujets.js", "data-atelier.js", "data-anims.js"] + ANIMS + ["data-pages.js", "videos.js"]
ORDRE = [n for n in ORDRE if os.path.exists(os.path.join(SRC, n))]


def id_entree(n):
    m = re.search(r'HLP\.ENTREES\.push\(\{\s*id: "(\w+)"', lire(n))
    assert m, "identifiant d'entrée introuvable dans " + n
    return m.group(1)


TRAVAUX = {}
for n in ENTREES:
    if id_entree(n) in EN_TRAVAUX:
        TRAVAUX[id_entree(n)] = n
assert sorted(TRAVAUX) == sorted(EN_TRAVAUX), ("entrée en travaux inconnue", EN_TRAVAUX)
# publier.js évalue les données sans les fichiers des entrées en travaux, retire ce qui ne relève que d'elles et
# rend le script de données de la page (JSON)
r = subprocess.run(["node", os.path.join(ICI, "publier.js"), json.dumps({
    "src": SRC, "fichiers": [n for n in ORDRE if n not in TRAVAUX.values()], "travaux": TRAVAUX,
    "app": os.path.join(SRC, "app.js")})], capture_output=True, text=True, encoding="utf-8")
if r.returncode:
    raise SystemExit(r.stderr)
PUB = json.loads(r.stdout)
donnees = PUB["js"]
if EN_TRAVAUX:
    x = PUB["retire"]
    print("en travaux :", ", ".join(x["entrees"]), "| animations retirées :", ", ".join(x["anims"]) or "aucune",
          "| frise :", len(x["frise"]), "| notions :", len(x["notions"]), "| objets marqués :", x["objets"],
          "| passages marqués :", x["passages"])
STYLE = lire("style.css") + ("\n" + lire("theme-ancien.css") if os.path.exists(os.path.join(SRC, "theme-ancien.css")) else "")
APP = (lire("animations.js") + "\n" if os.path.exists(os.path.join(SRC, "animations.js")) else "") + lire("app.js")
for ancre, contenu in [("/*STYLE*/", STYLE), ("/*DATA*/", donnees), ("/*APP*/", APP)]:
    assert shell.count(ancre) == 1, ancre
    shell = shell.replace(ancre, contenu)
logo = "<!--LOGO-->"
assert shell.count(logo) == 1
shell = shell.replace(logo, PUB["logo"])
sortie = os.path.join(RACINE, "hlp", "index.html")
with open(sortie, "w", encoding="utf-8") as f:
    f.write(shell)
print(sortie, len(shell.encode("utf-8")), "octets")

# « Par cœur » et le compte : blocs posés dans la page par leurs propres outils (voir ../reposer.py)
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import reposer  # noqa: E402
reposer.reposer("hlp")
