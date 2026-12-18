"""Contrôle du lexique (src/lexique.js) : chaque définition est recopiée mot pour mot du cours de son chapitre
(espaces mis à part), le chapitre est rédigé, la partie citée existe et contient bien la définition, pas de doublon.

Usage : python3 outils/specialites/maths/verif/lexique.py
"""
import json, os, re, subprocess, sys
ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "..", "src")
NUMS = sorted(int(f[2:-3]) for f in os.listdir(SRC) if f.startswith("ch") and f[2:-3].isdigit())
js = "var R=String.raw;var TeX={fmt:x=>x,math:x=>x};var document={documentElement:{classList:{contains:()=>false}}};var ICONES={};var WIDGETS={};var ANIMS={};"
js += "\n".join(open(os.path.join(SRC, "ch%d.js" % i), encoding="utf-8").read() for i in NUMS)
js += "\n" + open(os.path.join(SRC, "lexique.js"), encoding="utf-8").read()
js += "\nconsole.log(JSON.stringify({lex:LEXIQUE,ch:[" + ",".join("CH%d" % i for i in NUMS) + "]}));"
r = subprocess.run(["node", "-"], input=js, capture_output=True, text=True)
if r.returncode:
    print(r.stderr[:800]); sys.exit(1)
d = json.loads(r.stdout)
CH = {c["id"]: c for c in d["ch"]}
esp = lambda s: re.sub(r"\s+", " ", s).strip()
pb, vus = [], set()
for e in d["lex"]:
    c = CH.get(e["ch"])
    nom = e["t"][:40]
    if not c or c.get("statut") != "ok":
        pb.append(nom + " : chapitre absent ou non rédigé"); continue
    if e["t"] in vus:
        pb.append(nom + " : doublon")
    vus.add(e["t"])
    if "—" in e["t"] + e["d"]:
        pb.append(nom + " : tiret cadratin")
    if e.get("s"):
        sec = [s for s in c["cours"] if s["id"] == e["s"]]
        if not sec:
            pb.append(nom + " : partie inconnue " + e["s"])
        elif esp(e["d"]) not in esp(sec[0]["html"]):
            pb.append(nom + " : définition absente de la partie " + e["s"])
    elif esp(e["d"]) not in esp(c.get("premiere", "")):
        pb.append(nom + " : définition absente des rappels de Première")
print("lexique : %d termes" % len(d["lex"]))
for p in pb:
    print("  ✗", p)
sys.exit(1 if pb else 0)
