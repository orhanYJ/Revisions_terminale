#!/usr/bin/env python3
"""Contrôle des sources de l'appli médecine (voir CAHIER.md)."""
import glob, json, os, re, sys
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
VIDES = {"br", "img", "hr", "input", "meta", "link", "wbr", "source", "path", "circle", "line", "rect",
         "ellipse", "polyline", "polygon", "use", "stop"}

class Equilibre(HTMLParser):
    def __init__(self):
        super().__init__(); self.pile = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in VIDES: self.pile.append(t)
    def handle_startendtag(self, t, a): pass
    def handle_endtag(self, t):
        if t in VIDES: return
        if not self.pile or self.pile[-1] != t:
            self.err.append("</%s> inattendu (pile : %s)" % (t, "/".join(self.pile[-3:]))); 
            if t in self.pile:
                while self.pile and self.pile.pop() != t: pass
        else: self.pile.pop()

def html_ok(h):
    e = Equilibre(); e.feed(h); e.close()
    return e.err + (["non fermé : " + "/".join(e.pile)] if e.pile else [])

def qcm_err(q, ou):
    err = []
    if not q.get("q"): err.append(ou + " : énoncé vide")
    p = q.get("p", [])
    if len(p) != 5: err.append(ou + " : %d propositions" % len(p))
    if not any(x[1] == 1 for x in p): err.append(ou + " : aucune proposition vraie")
    for x in p:
        if len(x) != 3 or x[1] not in (0, 1): err.append(ou + " : proposition mal formée " + str(x)[:60])
        elif x[1] == 0 and not x[2].strip(): err.append(ou + " : fausse sans explication : " + x[0][:50])
    return err

def verifier(f):
    d = json.load(open(f, encoding="utf-8"))
    err, av = [], []
    for k in ("id", "mat", "titre", "intro", "prerequis", "lecons", "examen"):
        if k not in d: err.append("champ manquant : " + k)
    for k in ("cartes_existantes", "entrain_existant"):
        if d.get(k): err.append("champ à vider : " + k)
    if not 3 <= len(d.get("prerequis", [])) <= 6: err.append("prerequis : %d" % len(d.get("prerequis", [])))
    for p in d.get("prerequis", []):
        if not p.get("t") or not p.get("x"): err.append("prérequis incomplet")
        if p.get("site") not in ("svt", "pc", None): err.append("prérequis : site " + str(p.get("site")))
    nc = 0
    for i, l in enumerate(d.get("lecons", []), 1):
        ou = "leçon %d (%s)" % (i, l.get("titre", "")[:30])
        n = len(l.get("html", ""))
        if n < 1200: av.append(ou + " : courte (%d car.)" % n)
        if n > 9000: av.append(ou + " : longue (%d car.)" % n)
        if "<h2" in l.get("html", ""): err.append(ou + " : <h2> restant")
        err += [ou + " : " + e for e in html_ok(l.get("html", ""))]
        if not 3 <= len(l.get("retenir", [])) <= 5: err.append(ou + " : retenir %d" % len(l.get("retenir", [])))
        c = l.get("cartes", [])
        nc += len(c)
        if len(c) < 6: err.append(ou + " : %d cartes" % len(c))
        for x in c:
            if not x.get("q") or not x.get("r"): err.append(ou + " : carte vide")
            elif len(x["r"].split()) > 40: av.append(ou + " : réponse longue : " + x["q"][:40])
        if not 2 <= len(l.get("qcm", [])) <= 4: err.append(ou + " : %d QCM" % len(l.get("qcm", [])))
        for j, q in enumerate(l.get("qcm", []), 1): err += qcm_err(q, ou + " QCM %d" % j)
    if not 9 <= len(d.get("examen", [])) <= 14: err.append("examen : %d QCM" % len(d.get("examen", [])))
    for j, q in enumerate(d.get("examen", []), 1): err += qcm_err(q, "examen %d" % j)
    txt = json.dumps(d, ensure_ascii=False)
    for m in ("professeur", "ancien site", "selon le texte", "dans cette leçon"):
        if m in txt.lower(): err.append("mention interdite : " + m)
    return d, err, av, nc

def verifier_lexique():
    """Lexique : id uniques, champs, renvois, leçons existantes, formes présentes dans le texte."""
    import re as _re
    err, av = [], []
    chaps = {}
    for f in glob.glob(os.path.join(ICI, "contenu", "*.json")):
        d = json.load(open(f, encoding="utf-8")); chaps[d["id"]] = d
    textes = {c: " ".join(_re.sub(r"<[^>]+>", " ", l["html"]) for l in d["lecons"]).lower() for c, d in chaps.items()}
    tout = " ".join(textes.values())
    ids, formes, entrees = {}, {}, []
    for f in sorted(glob.glob(os.path.join(ICI, "lexique", "*.json"))):
        for e in json.load(open(f, encoding="utf-8")):
            entrees.append(e)
            if e.get("id") in ids: err.append("lexique : id en double " + str(e.get("id")))
            ids[e.get("id")] = os.path.basename(f)
            for k in ("id", "mot", "mots", "def", "ch", "lecon"):
                if not e.get(k): err.append("lexique %s : champ %s manquant" % (e.get("id"), k))
            if e.get("ch") not in chaps: err.append("lexique %s : chapitre %s inconnu" % (e.get("id"), e.get("ch")))
            elif e.get("lecon") not in [l["titre"] for l in chaps[e["ch"]]["lecons"]]: err.append("lexique %s : leçon introuvable" % e.get("id"))
            for m in e.get("mots", []):
                if len(m) < 3: err.append("lexique %s : forme trop courte « %s »" % (e.get("id"), m))
                if m.lower() in formes and formes[m.lower()] != e.get("id"): err.append("lexique : forme « %s » dans %s et %s" % (m, formes[m.lower()], e.get("id")))
                formes[m.lower()] = e.get("id")
                if m.lower() not in tout: av.append("lexique %s : « %s » absent des leçons" % (e.get("id"), m))
    for e in entrees:
        for v in e.get("voir", []):
            if v not in ids: err.append("lexique %s : renvoi inconnu %s" % (e.get("id"), v))
    return len(entrees), err, av

def main():
    ids = sys.argv[1:]
    fs = sorted(glob.glob(os.path.join(ICI, "contenu", "*.json")))
    if ids: fs = [f for f in fs if os.path.basename(f)[:-5] in ids]
    total = 0
    for f in fs:
        d, err, av, nc = verifier(f)
        total += len(err)
        print("%-5s %2d leçons %3d cartes %2d QCM-examen  %s" % (d["id"], len(d["lecons"]), nc, len(d.get("examen", [])),
              "OK" if not err else "%d erreur(s)" % len(err)))
        for e in err[:40]: print("   ✗", e)
        for a in av[:20]: print("   ·", a)
    if not ids:
        n, err, av = verifier_lexique()
        print("lexique : %d entrées  %s" % (n, "OK" if not err else "%d erreur(s)" % len(err)))
        for e in err[:40]: print("   ✗", e)
        for a in av[:20]: print("   ·", a)
        total += len(err)
    sys.exit(1 if total else 0)

if __name__ == "__main__":
    main()
