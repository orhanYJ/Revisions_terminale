"""H4 : construit le chapitre et l'injecte dans dnl/index.html, derrière l'espace réservé (rejouable).

Sources : idees.py (parties et idées), meta.py (en-tête, frise, acteurs, chiffres, vocabulaire, cartes d'essai),
ws.py (études de documents), annexes.py (encadrés), qcm.py (QCM), composants.js (composants React).
- `const H4 = {...,"reserve":true}` (chapitre complet) et `const H4_ATTENTE` (l'ancienne fiche « pending ») ;
  CHAPTERS prend H4 seulement avec window.RESERVE ; l'Entraînement aussi.
- bloc /*h4:debut*/ … /*h4:fin*/ après H3_ESSAY_CARDS : H4_WS, H4_TXT, H4_QCM, H4_ESSAY_CARDS, composants ;
- SchemaFor : les schémas h4… ; QCM_REFS : renvois des questions vers les idées.
Contrôles : règles idée / exemple de l'histoire, mentions interdites, tirets cadratins, forme des QCM.
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.dirname(ICI))
import idees, meta, ws, annexes, qcm, cartes   # noqa: E402
from commun import typo_fr, verifier_texte, PAGE   # noqa: E402

# False : chapitre publié pour tous (21/12/2026, Cengiz : « Publier H4 pour tous ») ; True : seulement dans l'espace réservé
RESERVE = False

INTERDITS_TOUT = ("Mme ", "M. Ros", "Orhan", r"\bin class\b", r"\ben classe\b", "the course", r"\ble cours\b(?! normal| de )",
                  "orksheet", r"\bslides?\b", "diapositive")


def propre(t):
    assert "\u2014" not in t, "tiret cadratin : " + t[:80]
    for i in INTERDITS_TOUT:
        assert not re.search(i, t), "mention interdite « " + i + " » : " + t[:80]
    return t


def fr(t):
    return typo_fr(propre(t))


def en(t):
    return propre(t)


# ---------------------------------------------------------------- chapitre

def forme(d, i):
    """Contrôle une idée (règles idée / exemple de l'histoire) et la met au format du site."""
    for champ in (d["title"], d["example"], d["fr"]["title"], d["fr"]["ex"]):
        verifier_texte(champ)
    verifier_texte(d["text"]); verifier_texte(d["fr"]["text"])
    ex, exf = d["example"], d["fr"]["ex"]
    assert ex.count("This shows") == 1 and exf.count("Cela montre") == 1, d["title"][:60]
    assert ex.count("\n") == exf.count("\n") <= 1, "ligne Also / Aussi : " + d["title"][:60]
    l = ex.split("\n")
    assert len(l[0].split()) <= 48, "exemple trop long (%d mots) : %s" % (len(l[0].split()), d["title"][:60])
    assert len(l) == 1 or (l[1].startswith("Also: ") and exf.split("\n")[1].startswith("Aussi : ") and len(l[1].split()) <= 16), "Also : " + d["title"][:60]
    assert len(d["title"].split()) <= 32, "idée trop longue : " + d["title"][:60]
    assert not re.search(r"\b1[89]\d\d\b", d["title"] + d["fr"]["title"]), "date dans l'idée : " + d["title"][:60]
    return {"marker": str(i + 1), "title": en(d["title"]), "text": en(d["text"]), "example": en(ex),
            "fr": {"title": fr(d["fr"]["title"]), "text": fr(d["fr"]["text"]), "ex": fr(exf)}}


def chapitre(attente):
    secs = []
    for s in idees.SECTIONS:
        ideas = [forme(d, i) for i, d in enumerate(s["ideas"])]
        secs.append({"num": s["num"], "title": en(s["title"]), "frTitle": fr(s["frTitle"]), "schemas": s["schemas"], "ideas": ideas})
    C = {
        "code": "H4", "subject": "hist", "theme": attente["theme"], "title": attente["title"],
        "objective": en(meta.OBJECTIVE), "bigPicture": en(meta.BIG),
        "link": {"introEn": en(meta.LINK["introEn"]), "introFr": fr(meta.LINK["introFr"]),
                 "outroEn": en(meta.LINK["outroEn"]), "outroFr": fr(meta.LINK["outroFr"])},
        "timeline": [[en(d), en(e)] for d, _, e, _ in meta.TIMELINE],
        "keyFigures": {"people": [[n, en(r)] for n, r, _ in meta.PEOPLE], "numbers": [[en(n), en(m)] for n, _, m, _ in meta.NUMBERS]},
        "sections": secs,
        "vocab": [{"group": en(g[0]), "frGroup": fr(g[1]), "items": [[en(a), fr(b), en(c), fr(d)] for a, b, c, d in items]} for g, items in meta.VOCAB],
        "exam": [], "examIdeas": [forme(d, i) for i, d in enumerate(idees.EXAMEN["ideas"])], "examSchemas": idees.EXAMEN["schemas"], "keyIssues": attente["keyIssues"], "keyTerms": attente["keyTerms"],
        **({"reserve": True} if RESERVE else {}),
        "fr": {"theme": attente["fr"]["theme"], "title": attente["fr"]["title"],
               "objective": fr(meta.OBJECTIVE_FR), "bigPicture": fr(meta.BIG_FR),
               "timeline": [[fr(d), fr(e)] for _, d, _, e in meta.TIMELINE],
               "keyFigures": {"people": [[n, fr(r)] for n, _, r in meta.PEOPLE], "numbers": [[fr(n), fr(m)] for _, n, _, m in meta.NUMBERS]},
               "exam": []},
    }
    return C


# ---------------------------------------------------------------- QCM

def qcm_hash(s):
    x = 5381
    for ch in s.encode("utf-16-le").decode("utf-16-le"):
        for u in ([ord(ch)] if ord(ch) < 0x10000 else [0xD800 + ((ord(ch) - 0x10000) >> 10), 0xDC00 + ((ord(ch) - 0x10000) & 0x3FF)]):
            x = ((x * 33) ^ u) & 0xFFFFFFFF
    chiffres = "0123456789abcdefghijklmnopqrstuvwxyz"
    out = ""
    while True:
        x, r = divmod(x, 36)
        out = chiffres[r] + out
        if not x:
            return out


def questions():
    items, refs = [], {}
    for n, (si, ii, cat, qe, qf, opts, a, we, wf) in enumerate(qcm.Q):
        for L in (0, 1):
            o = [x[L] for x in opts]
            m = sum(len(x) for i, x in enumerate(o) if i != a) / 3
            assert len(o[a]) <= 1.2 * m, "bonne réponse trop longue : " + qe
            for pat in (r"\d", r"\("):
                h = [bool(re.search(pat, x)) for x in o]
                assert all(h) or not any(h), "forme des options (" + pat + ") : " + qe
        # place de la bonne réponse : tournée de façon déterministe, pour qu'elle ne tombe pas toujours au même endroit
        cible = (n * 7 + 3) % 4
        k = (a - cible) % 4
        opts = opts[k:] + opts[:k]
        a = cible
        items.append([cat, en(qe), fr(qf), [[en(x), fr(y)] for x, y in opts], a, en(we), fr(wf)])
        if si is not None:
            refs[qcm_hash(qe)] = "H4|%d|%d" % (si, ii)
    assert len(set(q[1] for q in items)) == len(items), "question en double"
    return items, refs


# ---------------------------------------------------------------- annexes

def donnees_ws():
    lab = {"Task": "Consigne", "Context": "Contexte", "Text": "Texte", "Charter": "Charte", "UDHR": "DUDH", "Question": "Sujet"}
    out = {}
    for k, w in ws.WS.items():
        out[k] = {"title": [en(w["title"][0]), fr(w["title"][1])],
                  "docs": [[l, en(e), fr(f), lab.get(l, l)] for l, e, f in w["docs"]],
                  "qs": [[en(a), en(b), fr(c), fr(d)] for a, b, c, d in w["qs"]],
                  "note": [en(w["note"][0]), fr(w["note"][1])]}
    return out


def donnees_txt():
    A = annexes
    paire = lambda p: [en(p[0]), fr(p[1])]
    return {"reads": [[paire(t), [en(x) for x in l]] for t, l in A.READS], "readsNote": paire(A.READS_NOTE),
            "check": [paire(p) for p in A.CHECK],
            "blocs": {k: (paire(v) if k != "methods" else [paire(m) for m in v]) for k, v in A.BLOCS.items()},
            "essay": {"q": paire(A.ESSAY["q"]), "parts": [[paire(t), paire(b)] for t, b in A.ESSAY["parts"]]},
            "morts": {"titre": paire(A.MORTS["titre"]), "unite": paire(A.MORTS["unite"]), "mil": paire(A.MORTS["mil"]), "civ": paire(A.MORTS["civ"]),
                      "pays": [[paire(n), m, c] for n, m, c in A.MORTS["pays"]], "note": paire(A.MORTS["note"])},
            "conf": {"titre": paire(A.CONF["titre"]), "lignes": [paire(l) for l in A.CONF["lignes"]], "conf": [[paire(x) for x in c] for c in A.CONF["conf"]]},
            "miroir": {"titre": paire(A.MIROIR["titre"]), "ouest": paire(A.MIROIR["ouest"]), "est": paire(A.MIROIR["est"]),
                       "lignes": [[d, paire(a), paire(b)] for d, a, b in A.MIROIR["lignes"]]},
            "cartes": legendes()}


def legendes():
    paire = lambda p: [en(p[0]), fr(p[1])]
    return {k: {"titre": paire(v["titre"]), "cles": [[c, en(a), fr(b)] for c, a, b in v["cles"]], "reperes": [paire(r) for r in v["reperes"]],
                "note": paire(v["note"])} for k, v in cartes.CARTES.items()}


def js(v):
    return json.dumps(v, ensure_ascii=False).replace("</", "<\\/")


# ---------------------------------------------------------------- injection

def main():
    html = open(PAGE, encoding="utf-8").read()
    # 1. la fiche « en attente » d'origine, gardée sous H4_ATTENTE
    m = re.search(r"(?m)^const H4_ATTENTE = (.*);$", html)
    if m:
        attente = json.loads(m.group(1))
    else:
        m = re.search(r"(?m)^const H4 = (.*);$", html)
        attente = json.loads(m.group(1))
        assert attente.get("pending"), "H4 n'est plus la fiche en attente"
    C = chapitre(attente)
    ligne = "const H4 = " + js(C) + ";\nconst H4_ATTENTE = " + js(attente) + ";"
    html, n = re.subn(r"(?m)^const H4 = .*;\n(?:const H4_ATTENTE = .*;\n)?", lambda _: ligne + "\n", html)
    assert n == 1
    # 2. CHAPTERS : H4 complet seulement dans l'espace réservé
    gate, plain = "\n  H4: window.RESERVE ? H4 : H4_ATTENTE,\n", "\n  H4,\n"
    html = html.replace(plain, gate) if RESERVE else html.replace(gate, plain)
    assert html.count(gate if RESERVE else plain) == 1
    # 3. données et composants
    items, refs = questions()
    essai = [[en(a), fr(b), en(c), fr(d)] for a, b, c, d in meta.ESSAY]
    geo = json.load(open(os.path.join(ICI, "cartes-site.json"), encoding="utf-8"))   # python3 outils/fiches-dnl/h4.py FONDS --site
    assert set(geo) == set(cartes.CARTES)
    # légendes pour la fiche PDF (fiches.js les lit)
    open(os.path.join(os.path.dirname(os.path.dirname(ICI)), "fiches-dnl", "h4-cartes.json"), "w", encoding="utf-8").write(json.dumps(legendes(), ensure_ascii=False, indent=1))
    bloc = ("/*h4:debut*/\nconst H4_CARTES = " + js(geo) + ";\nconst H4_WS = " + js(donnees_ws()) + ";\nconst H4_TXT = " + js(donnees_txt()) + ";\nconst H4_QCM = " + js(items)
            + ";\nconst H4_ESSAY_CARDS = " + js(essai) + ";\n" + open(os.path.join(ICI, "composants.js"), encoding="utf-8").read().rstrip() + "\n/*h4:fin*/")
    if "/*h4:debut*/" in html:
        html = re.sub(r"/\*h4:debut\*/.*?/\*h4:fin\*/", lambda _: bloc, html, flags=re.S)
    else:
        m = re.search(r"(?m)^const H3_ESSAY_CARDS = .*;$", html)
        html = html[:m.end()] + "\n" + bloc + html[m.end():]
    # 4. SchemaFor
    schemas = ('  /*h4-schemas*/if (id === "h4quiz") return React.createElement(H2Quiz, {lang: lang, code: "H4", items: H4_QCM, essay: H4_ESSAY_CARDS, scope: ["the whole chapter", "tout le chapitre"]});'
               ' if (typeof H4_WS !== "undefined" && H4_WS[id]) return React.createElement(H4WS, {lang: lang, id: id});'
               ' if (id === "h4reads") return React.createElement(H4Reads, {lang: lang}); if (id === "h4check") return React.createElement(H4Check, {lang: lang});'
               ' if (id === "h4blocs") return React.createElement(H4Blocs, {lang: lang}); if (id === "h4essay") return React.createElement(H4Essay, {lang: lang});'
               ' if (typeof H4_CARTES !== "undefined" && H4_CARTES[id.slice(2)]) return React.createElement(H4Carte, {lang: lang, id: id.slice(2)});'
               ' if (id === "h4morts") return React.createElement(H4Morts, {lang: lang}); if (id === "h4conf") return React.createElement(H4Conf, {lang: lang});'
               ' if (id === "h4miroir") return React.createElement(H4Miroir, {lang: lang});')
    if "/*h4-schemas*/" in html:
        html = re.sub(r"(?m)^  /\*h4-schemas\*/.*$", lambda _: schemas, html)
    else:
        a = '  if (id === "h3quiz") return'
        assert html.count(a) == 1
        html = html.replace(a, schemas + "\n" + a)
    assert "data.examSchemas" in html, "onglet Sujets corrigés sans examSchemas"
    for sid in [x for s in idees.SECTIONS for x in s["schemas"]] + C["examSchemas"]:
        assert sid in ws.WS or sid[2:] in cartes.CARTES or sid in ("h4reads", "h4check", "h4blocs", "h4essay", "h4quiz", "h4morts", "h4conf", "h4miroir"), "schéma sans composant : " + sid
    # 5. QCM_REFS
    m = re.search(r"(?m)^const QCM_REFS = (\{.*?\});", html)
    R = json.loads(m.group(1))
    R = {k: v for k, v in R.items() if not v.startswith("H4|")}
    for k in refs:
        assert k not in R, "empreinte déjà prise : " + k
    R.update(refs)
    html = html[:m.start(1)] + json.dumps(R, separators=(",", ":")) + html[m.end(1):]
    # 6. Entraînement : H4 seulement dans l'espace réservé
    sc0 = 'const TRAIN_SCOPES = [["all", "All", "Tout"], ["H1", "H1", "H1"], ["H2", "H2", "H2"], ["H3", "H3", "H3"], ["G1", "G1", "G1"], ["1re", "1re", "1re"], ["X", "Across chapters", "Entre chapitres"]];'
    sc1 = 'const TRAIN_SCOPES = [["all", "All", "Tout"], ["H1", "H1", "H1"], ["H2", "H2", "H2"], ["H3", "H3", "H3"]].concat(window.RESERVE ? [["H4", "H4", "H4"]] : [], [["G1", "G1", "G1"], ["1re", "1re", "1re"], ["X", "Across chapters", "Entre chapitres"]]);'
    rep = [('const TRAIN_CHAPS = ["H1", "H2", "H3", "G1"];', 'const TRAIN_CHAPS = ["H1", "H2", "H3"].concat(window.RESERVE ? ["H4"] : [], ["G1"]);'),
           (sc0, sc1),
           ('TRAIN_FROM("H3", H3_QCM), TRAIN_FROM("G1", G1_QCM)', 'TRAIN_FROM("H3", H3_QCM), window.RESERVE ? TRAIN_FROM("H4", H4_QCM) : [], TRAIN_FROM("G1", G1_QCM)')]
    pub = [('const TRAIN_CHAPS = ["H1", "H2", "H3", "H4", "G1"];'),
           ('const TRAIN_SCOPES = [["all", "All", "Tout"], ["H1", "H1", "H1"], ["H2", "H2", "H2"], ["H3", "H3", "H3"], ["H4", "H4", "H4"], ["G1", "G1", "G1"], ["1re", "1re", "1re"], ["X", "Across chapters", "Entre chapitres"]];'),
           ('TRAIN_FROM("H3", H3_QCM), TRAIN_FROM("H4", H4_QCM), TRAIN_FROM("G1", G1_QCM)')]
    for (a, b), c in zip(rep, pub):
        cible = b if RESERVE else c
        if cible not in html:
            src = [x for x in (a, b, c) if x != cible and x in html]
            assert len(src) == 1 and html.count(src[0]) == 1, cible
            html = html.replace(src[0], cible)
    open(PAGE, "w", encoding="utf-8").write(html)
    nb = sum(len(s["ideas"]) for s in C["sections"])
    print("H4 : %d parties, %d idées, %d questions (%d renvois), %d études de documents" % (len(C["sections"]), nb, len(items), len(refs), len(ws.WS)))


if __name__ == "__main__":
    main()
