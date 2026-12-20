#!/usr/bin/env python3
"""Grammaire de Wordsmith.

  python3 outils/vocab/grammaire/integrer.py --verifier lot-A.json [lot-B.json …]
      contrôle le format d'un ou plusieurs lots (voir CAHIER.md) ;
  python3 outils/vocab/grammaire/integrer.py
      contrôle tous les lots puis écrit vocab/grammaire.js dans l'ordre de programme.py.
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from programme import P, THEMES  # noqa: E402

SORTIE = os.path.join(ICI, "..", "..", "..", "vocab", "grammaire.js")
ORDRE = ["choix", "choix", "choix", "faute", "faute", "forme", "forme", "reecrire"]
INTERDITS = re.compile(r"\b(orhan|cengiz|ton cours|ta prof|ton prof|en classe|le manuel|wordsmith)\b", re.I)
PROG = {x[0]: x for x in P}


def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'")
    s = re.sub(r"[.,;:!?\"()—–-]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def verifier_point(p, err):
    pid = p.get("id", "?")
    def e(msg): err.append(f"{pid} : {msg}")
    if pid not in PROG: e("id absent de programme.py")
    elif p.get("titre") != PROG[pid][4]: e("titre différent de programme.py")
    for k in ("accroche", "regle", "exemples", "piege", "exos"):
        if k not in p: e(f"champ {k} manquant")
    if len(p.get("accroche", "")) > 170: e("accroche trop longue")
    r = p.get("regle", [])
    if not (2 <= len(r) <= 5): e("regle : 2 à 5 puces")
    for x in r:
        if re.sub(r"</?(b|i)>", "", x).count("<"): e("regle : balise non permise")
        if x.count("<b>") != x.count("</b>") or x.count("<i>") != x.count("</i>"): e("regle : balise mal fermée")
    ex = p.get("exemples", [])
    if len(ex) != 3: e("exemples : il en faut 3")
    for x in ex:
        if "[[" not in x.get("en", "") or x["en"].count("[[") != x["en"].count("]]"): e("exemple sans [[ ]] : " + x.get("en", ""))
        if not x.get("fr"): e("exemple sans traduction")
    pg = p.get("piege", {})
    if not all(pg.get(k) for k in ("faux", "vrai", "pourquoi")): e("piege incomplet")
    exos = p.get("exos", [])
    if [x.get("t") for x in exos] != ORDRE: e("exos : il faut choix ×3, faute ×2, forme ×2, reecrire ×1, dans cet ordre")
    vus = set()
    for i, x in enumerate(exos):
        t = x.get("t"); q = x.get("q", "")
        def f(msg): e(f"exo {i + 1} ({t}) : {msg}")
        if not x.get("ex"): f("explication manquante")
        elif len(x["ex"].split()) > 40: f("explication trop longue")
        if norm(q) in vus: f("phrase déjà utilisée")
        vus.add(norm(q))
        if "[[" in q: f("[[ ]] interdit dans un exercice")
        if t == "choix":
            if q.count("___") != 1: f("il faut ___ une fois")
            o = x.get("o", [])
            if not (3 <= len(o) <= 4) or len(set(map(norm, o))) != len(o): f("3 ou 4 options distinctes")
            if not isinstance(x.get("r"), int) or not (0 <= x["r"] < len(o)): f("indice r invalide")
            if "{" in q: f("accolades interdites")
        elif t == "faute":
            if len(re.findall(r"\{[^{}]+\}", q)) != 1 or q.count("{") != 1: f("il faut une seule faute entre { }")
            c = x.get("c", "")
            if not c or norm(c) == norm(q.replace("{", "").replace("}", "")): f("correction c manquante ou identique")
            if "{" in c: f("accolades dans la correction")
        elif t == "forme":
            if q.count("___") != 1: f("il faut ___ une fois")
            if not re.search(r"___[^()]*\([^)]+\)", q): f("base entre parenthèses manquante après ___")
            rr = x.get("r", [])
            if not rr or not all(isinstance(a, str) and a.strip() for a in rr): f("réponses r manquantes")
            base = norm(re.sub(r"\(([^)]*)\)", " ", q))
            for a in rr:
                if len(a.split()) > 6: f("réponse trop longue : " + a)
                if len(norm(a)) > 3 and (" " + norm(a) + " ") in (" " + base + " "): f("réponse visible dans l'énoncé : " + a)
        elif t == "reecrire":
            rr = x.get("r", [])
            if not x.get("consigne"): f("consigne manquante")
            if not (1 <= len(rr) <= 6): f("1 à 6 réponses")
            d = x.get("debut")
            if d and not all(norm(a).startswith(norm(d)) for a in rr): f("une réponse ne commence pas par debut")
            if any(norm(a) == norm(q) for a in rr): f("réponse identique à la phrase de départ")
        for champ in ("q", "c", "ex", "consigne"):
            if INTERDITS.search(x.get(champ, "") or ""): f("mention interdite")
    blob = json.dumps(p, ensure_ascii=False)
    if INTERDITS.search(blob): e("mention interdite quelque part")


BLOCS = {"texte", "puces", "tableau", "exemples", "frise", "compare", "astuce", "attention", "verifie"}
BALISES = re.compile(r"</?(b|i|sup)>")


def html_ok(h):
    return not BALISES.sub("", h).count("<") and h.count("[[") == h.count("]]")


def verifier_lecon(lec, err):
    pid = lec.get("id", "?")
    def e(msg): err.append(f"leçon {pid} : {msg}")
    if pid not in PROG: e("id absent de programme.py")
    pages = lec.get("pages", [])
    if not (3 <= len(pages) <= 8): e("3 à 8 pages")
    nverif = 0
    for k, pg in enumerate(pages, 1):
        def f(msg): e(f"page {k} : {msg}")
        if not pg.get("titre"): f("titre manquant")
        blocs = pg.get("blocs", [])
        if not (1 <= len(blocs) <= 6): f("1 à 6 blocs")
        for b in blocs:
            t = b.get("t")
            if t not in BLOCS: f(f"bloc inconnu {t}"); continue
            textes = []
            if t in ("texte", "astuce", "attention"): textes = [b.get("h", "")]
            elif t == "puces":
                textes = b.get("l", [])
                if not (1 <= len(textes) <= 6): f("puces : 1 à 6")
            elif t == "tableau":
                tt, ll = b.get("tetes", []), b.get("lignes", [])
                if len(tt) < 2 or not ll or any(len(r) != len(tt) for r in ll): f("tableau : lignes de la largeur des en-têtes")
                textes = tt + [c for r in ll for c in r]
            elif t == "exemples":
                if not (1 <= len(b.get("l", [])) <= 4) or not all(x.get("en") and x.get("fr") for x in b.get("l", [])): f("exemples : 1 à 4, en et fr")
            elif t == "frise":
                for x in b.get("l", []):
                    if x.get("sorte") not in ("point", "periode", "lien") or not (-4 <= x.get("de", 9) <= 1) or not (-4 <= x.get("a", 0) <= 1): f("frise : sorte ou bornes invalides")
                    textes.append(x.get("txt", ""))
            elif t == "compare":
                if not all(b.get(c) for c in ("fr", "faux", "vrai", "pourquoi")): f("compare incomplet")
                textes = [b.get("pourquoi", "")]
            elif t == "verifie":
                nverif += 1
                o = b.get("o", [])
                if b.get("q", "").count("___") not in (1, 2): f("verifie : il faut ___ une ou deux fois")
                if not (2 <= len(o) <= 4) or len(set(map(norm, o))) != len(o): f("verifie : 2 à 4 options distinctes")
                if not isinstance(b.get("r"), int) or not (0 <= b["r"] < len(o)): f("verifie : indice r invalide")
                textes = [b.get("ex", "")]
            for h in textes:
                if not html_ok(h): f("balise non permise ou [[ ]] mal fermé : " + h[:60])
    if nverif < 2: e("au moins deux questions « verifie »")
    if INTERDITS.search(json.dumps(lec, ensure_ascii=False)): e("mention interdite")


def lire(fichier):
    with open(fichier, encoding="utf-8") as fh:
        return json.load(fh)


def main():
    args = sys.argv[1:]
    if args and args[0] == "--verifier":
        fichiers = args[1:]
    else:
        fichiers = sorted(os.path.join(ICI, f) for f in os.listdir(ICI) if re.match(r"lot-.*\.json$", f))
    points, err = {}, []
    for fi in fichiers:
        try:
            data = lire(fi)
        except Exception as ex:  # noqa: BLE001
            err.append(f"{fi} : JSON invalide ({ex})"); continue
        for p in data:
            verifier_point(p, err)
            if p.get("id") in points: err.append(f"{p.get('id')} : en double")
            points[p.get("id")] = p
    for x in err: print("✗", x)
    print(f"{len(points)} points, {len(err)} erreur(s)")
    if err: sys.exit(1)
    if args and args[0] == "--verifier":
        return
    lecons = {}
    dl = os.path.join(ICI, "lecons")
    for f in sorted(os.listdir(dl)) if os.path.isdir(dl) else []:
        if f.endswith(".json"):
            lec = lire(os.path.join(dl, f))
            verifier_lecon(lec, err)
            if lec.get("id") + ".json" != f: err.append(f"leçon {f} : nom de fichier différent de l'id")
            for pg in lec["pages"]:
                if isinstance(pg, dict) and isinstance(pg.get("titre"), str):
                    pg["titre"] = re.sub(r" ([?!:;])", "\u00a0\\1", pg["titre"])
            lecons[lec.get("id")] = lec["pages"]
    for x in err: print("✗", x)
    if err: sys.exit(1)
    manque = [x[0] for x in P if x[0] not in points]
    if manque:
        print("Points manquants :", ", ".join(manque)); sys.exit(1)
    sortie = []
    for (pid, _lot, niv, theme, titre, _contenu, redpen) in P:
        p = dict(points[pid]); p.update({"id": pid, "niv": niv, "theme": theme, "redpen": redpen,
                  "titre": re.sub(r" ([?!:;])", "\u00a0\\1", titre)})   # ponctuation haute jamais seule en début de ligne
        cles = ["id", "theme", "niv", "titre", "redpen", "accroche", "regle", "exemples", "piege", "exos"]
        if pid in lecons:
            p["lecon"] = lecons[pid]; cles.append("lecon")
        sortie.append({k: p[k] for k in cles})
    js = ("/* Wordsmith — grammaire : généré par outils/vocab/grammaire/integrer.py, ne pas modifier à la main. */\n"
          "var GRAMMAIRE_THEMES = " + json.dumps(THEMES, ensure_ascii=False) + ";\n"
          "var GRAMMAIRE = " + json.dumps(sortie, ensure_ascii=False, separators=(",", ":")) + ";\n")
    with open(SORTIE, "w", encoding="utf-8") as fh:
        fh.write(js)
    print(f"Écrit {os.path.relpath(SORTIE)} ({len(js) // 1024} Ko, {sum(len(p['exos']) for p in sortie)} exercices, {len(lecons)} leçons)")


if __name__ == "__main__":
    main()
