"""Affiche une partie d'un chapitre d'histoire de la DNL (idée, texte, exemple, en anglais puis en français).
Usage : python3 outils/dnl-hist/voir.py H2 I.1 [I.2 …]"""
import json, os, re, sys
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "dnl", "index.html")
h = open(PAGE, encoding="utf-8").read()
m = re.search(r"(?m)^\s*const " + sys.argv[1] + r"\s*=\s*", h)
C = json.JSONDecoder().raw_decode(h, m.end())[0]
for s in C["sections"]:
    if s.get("num") not in sys.argv[2:]:
        continue
    print("=====", s["num"], s["title"], "/", s.get("fr", {}).get("title", ""))
    for i, d in enumerate(s["ideas"], 1):
        fr = d.get("fr", {})
        print("--", i)
        print("T :", d["title"]); print("X :", d["text"]); print("E :", d.get("example", ""))
        print("fT:", fr.get("title", "")); print("fX:", fr.get("text", "")); print("fE:", fr.get("ex", ""))
