"""Outils communs à la réécriture idée / exemple des chapitres d'histoire de la DNL (dnl/index.html).

remplacer_idees(code, partie, idees) remplace, dans la constante `const <code> = {...}` de dnl/index.html, le titre (idée)
et l'exemple de chaque idée de la partie `partie` (anglais et français) ; les autres champs (texte, schémas, marqueurs)
restent. Le nombre d'idées doit être le même (les renvois du quiz, QCM_REFS, suivent les indices).
Les clés « Par cœur » des idées changées sont reportées dans outils/par-coeur/cles-anciennes.json (nouvelle -> ancienne).
"""
import json, os, re

RACINE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PAGE = os.path.join(RACINE, "dnl", "index.html")
CLES = os.path.join(RACINE, "outils", "par-coeur", "cles-anciennes.json")

NBSP, NNBSP = " ", " "


def typo_fr(t):
    """Typographie française : espace insécable après « et avant » et « : », espace fine avant ; ? !"""
    t = re.sub(r"«\s*", "«" + NBSP, t)
    t = re.sub(r"\s*»", NBSP + "»", t)
    t = re.sub(r"(?<=\S) :(?=\s|$)", NBSP + ":", t)
    t = re.sub(r"(?<=\S) ([;?!])", NNBSP + r"\1", t)
    return t


INTERDITS = ("Mme ",) + tuple(__import__("base64").b64decode("TS4gUm9zfE9yaGFu").decode().split("|")) + (r"\bin class\b(?!es)", r"\ben classe\b(?!s)", "the course", r"\ble cours\b(?! normal| de )", "orksheet", "DBQ",
             "below", "ci-dessous", "diapositive", "slide")


def verifier_texte(t):
    assert "\u2014" not in t, "tiret cadratin : " + t[:80]
    for interdit in INTERDITS:
        assert not re.search(interdit, t), "mention interdite « " + interdit + " » : " + t[:80]


def _bornes_const(html, code):
    m = re.search(r"(?m)^\s*const " + code + r"\s*=\s*", html)
    assert m, "constante absente : " + code
    obj, fin = json.JSONDecoder().raw_decode(html, m.end())
    return m.end(), fin, obj


def remplacer_idees(code, partie, idees):
    html = open(PAGE, encoding="utf-8").read()
    deb, fin, C = _bornes_const(html, code)
    sec = [s for s in C["sections"] if s.get("num") == partie]
    assert len(sec) == 1, "partie introuvable : " + partie
    sec = sec[0]
    assert len(sec["ideas"]) == len(idees), "nombre d'idées différent : %d sur le site, %d ici" % (len(sec["ideas"]), len(idees))
    cles = json.load(open(CLES, encoding="utf-8"))
    table = cles.setdefault("dnl", {})
    for ancienne, nv in zip(sec["ideas"], idees):
        for champ in ("title", "example"):
            verifier_texte(nv[champ])
        for champ in ("fr_title", "fr_ex"):
            verifier_texte(nv[champ])
        assert nv["example"].count("This shows") == 1 and nv["fr_ex"].count("Cela montre") == 1, nv["title"][:60]
        assert nv["example"].count("\n") == nv["fr_ex"].count("\n") <= 1, "ligne Also / Aussi : " + nv["title"][:60]
        # exemple court, facile à retenir : le précis va dans l'explication (le père, 05/12/2026)
        lignes = nv["example"].split("\n")
        assert len(lignes[0].split()) <= 48, "exemple trop long (%d mots) : %s" % (len(lignes[0].split()), nv["title"][:60])
        assert len(lignes) == 1 or len(lignes[1].split()) <= 16, "ligne Also trop longue : " + nv["title"][:60]
        assert len(nv["title"].split()) <= 32, "idée trop longue : " + nv["title"][:60]
        assert not re.search(r"\b1[89]\d\d\b", nv["title"] + nv["fr_title"]), "date dans l'idée : " + nv["title"][:60]
        cle_ancienne = code + "|ex|" + partie + "|" + ancienne["title"]
        cle_nouvelle = code + "|ex|" + partie + "|" + nv["title"]
        if cle_nouvelle != cle_ancienne:
            # garde la plus ancienne clé connue (chaîne de renommages)
            table[cle_nouvelle] = table.pop(cle_ancienne, cle_ancienne)
        # retouches facultatives du texte d'explication : [(ancien, nouveau)], ancien présent une seule fois
        for champ, cible in (("text_sub", ancienne), ("fr_text_sub", ancienne.setdefault("fr", {}))):
            for a, b in nv.get(champ, []):
                n = cible["text"].count(a)
                assert n == 1 or (n == 0 and (not b or b in cible["text"])), "texte introuvable : " + a[:60]
                cible["text"] = cible["text"].replace(a, b)   # rejouable : déjà fait si absent
        # explication réécrite en entier (facultatif) : mêmes faits, sans renvoi à un document ni à la page
        if "text" in nv:
            verifier_texte(nv["text"]); verifier_texte(nv["fr_text"])
            ancienne["text"] = nv["text"]
            ancienne["fr"]["text"] = typo_fr(nv["fr_text"])
        ancienne["title"] = nv["title"]
        ancienne["example"] = nv["example"]
        ancienne.setdefault("fr", {})
        ancienne["fr"]["title"] = typo_fr(nv["fr_title"])
        ancienne["fr"]["ex"] = typo_fr(nv["fr_ex"])
    if os.environ.get("DNL_ESSAI"):
        print(code, partie, ": essai réussi,", len(idees), "idées (rien n'est écrit)")
        return
    neuf = json.dumps(C, ensure_ascii=False)
    html = html[:deb] + neuf + html[fin:]
    open(PAGE, "w", encoding="utf-8").write(html)
    with open(CLES, "w", encoding="utf-8") as f:
        json.dump(cles, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(code, partie, ":", len(idees), "idées réécrites")
