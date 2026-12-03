"""Cartes « Par cœur » de la NSI (site public « import bac »), tirées de nsi/index.html.

La page est générée par outils/specialites/nsi/build.py : ses données (CH, PROG, CODE) sont dans le premier
script de la page ; nsi-lire.js les évalue seul dans un bac à sable node et les rend en JSON. Tout vient donc
de la page publiée. Une unité = un chapitre, identifiée par l'id stable du site (ch3, dpr…), jamais par le
numéro affiché (attribué à l'affichage), dans l'ordre du site : ch1 à ch8, puis les autres dans l'ordre du
programme officiel.

Par chapitre :
- les cartes mémoire du site (onglet « cartes ») : recto -> verso. Un vrai terme de vocabulaire (court, absent
  de sa définition) est aussi posé à l'envers (définition -> terme, réponse tapée) ; une personne aussi
  (« Qui ? ») ; les listes du verso choisies dans PTS deviennent des réponses à points clés ;
- des tableaux de la fiche « À retenir » choisis dans TABLES : coûts (récursivité, piles et files,
  dictionnaires), diviser pour régner et programmation dynamique (points clés), exceptions Python (à l'envers),
  ordonnancement, naïf / Boyer-Moore-Horspool, matrice / listes de successeurs, personnes de l'histoire ;
- les dates : la « frise à connaître » du chapitre Histoire et les encadrés « git log --histoire » de chaque
  chapitre (événement -> date, réponse tapée, remettre dans l'ordre) ; libellé court de chaque événement dans EV
  (repris du texte du site, qui reste en entier dans le détail).
Paquets : cartes mémoire d'abord (dans l'ordre du site), puis tableaux, puis dates.
"""
import json
import os
import re
import subprocess
import unicodedata

from bs4 import BeautifulSoup
from commun import paquets

ICI = os.path.dirname(os.path.abspath(__file__))
NOM = "NSI"
SOURCE = "nsi/index.html"

CONFIG = {
    # variables du site : « listing papier » en clair (encre bleue), « terminal » ardoise et vert en sombre
    "couleurs": {
        "fond": "var(--bg2, #FFFEF8)", "fond2": "var(--bg, #F8F6EC)",
        # --encre, --encre2 et --rouge du site portent les mêmes noms que les couleurs internes de l'appli : on passe
        # par des alias posés sur :root (css_hote), sinon « --encre: var(--encre) » boucle et la couleur est perdue
        "encre": "var(--pqn-encre, #1D2346)", "encre2": "var(--pqn-encre2, #565B73)", "trait": "var(--ligne2, #C7C2AC)",
        "acc": "var(--accent, #1F3A9E)", "acc-fonce": "var(--k-kw, #9A2F12)", "sur-acc": "var(--sur-accent, #FFFFFF)",
        "vert": "var(--k-str, #17733F)", "rouge": "var(--pqn-rouge, #B3261E)",
    },
    "polices": {"texte": "var(--sans, system-ui, sans-serif)", "titre": "var(--mono, ui-monospace, Menlo, Consolas, monospace)"},
    # dans la barre du haut, avant la loupe ; flottant à droite (le bouton IA du site est à gauche)
    "bouton": {"avant": "header.barre .btn-cherche", "classe": "pq-nsi", "libelle": "Par cœur", "flottant": "right:16px;bottom:44px"},
    "css_hote": (
        ":root{--pqn-encre:var(--encre);--pqn-encre2:var(--encre2);--pqn-rouge:var(--rouge)}"
        # comme la loupe du site : bouton à filet fin, police à chasse fixe ; icône seule sur téléphone
        "header.barre .pq-ouvrir{flex:none;display:inline-flex;align-items:center;gap:7px;height:44px;padding:0 11px;border:1px solid var(--ligne);"
        "border-radius:9px;background:var(--bg);color:var(--encre2);font-family:var(--mono);font-size:.85rem;cursor:pointer;white-space:nowrap}"
        "header.barre .pq-ouvrir:hover{background:var(--bg3);color:var(--encre)}"
        "header.barre .pq-ouvrir svg{width:18px;height:18px}"
        "header.barre .pq-ouvrir>span::before{content:'$ ';color:var(--k-kw)}"
        "header.barre .pq-ouvrir .pq-pastille{top:-5px;right:-6px;border-radius:5px;background:var(--k-kw);color:var(--bg2);font-family:var(--mono);box-shadow:0 0 0 2px var(--bg2)}"
        "@media (max-width:640px){header.barre .pq-ouvrir{width:44px;padding:0;justify-content:center}"
        "header.barre .pq-ouvrir>span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}"
        "@media (max-width:359px){header.barre{gap:4px;padding:0 6px 0 4px}header.barre .pq-ouvrir{width:40px}}"
        # liens dans la page : une ligne de terminal (invite, commande), filet fin, pas d'ombre pleine
        ".pq-lien{margin:10px 0 18px;padding:10px 14px;border:1px solid var(--ligne);border-left:3px solid var(--vert);border-radius:var(--r,10px);"
        "background:var(--code-bg);color:var(--encre);box-shadow:var(--ombre);font-family:var(--mono);font-size:.92rem;font-weight:700}"
        ".pq-lien:hover{border-color:var(--ligne2);border-left-color:var(--vert)}"
        ".pq-lien:active{transform:translateY(1px);box-shadow:var(--ombre)}"
        ".pq-lien .pq-i{width:34px;height:34px;border-radius:7px;background:var(--bg3);color:var(--vert);border:1px solid var(--ligne)}"
        ".pq-lien>span:last-child::before{content:'$ python3 -m par_coeur';display:block;font-weight:400;font-size:.74rem;color:var(--encre3)}"
        ".pq-lien small{font-family:var(--sans);font-weight:400;color:var(--encre2);opacity:1}"
    ),
    "skin": "nsi",
}

# titres courts des unités (sinon le titre du site)
COURTS = {
    "ch7": "Arbres binaires et ABR", "ch8": "Graphes", "calc": "Calculabilité", "crypto": "Sécurisation",
    "soc": "Systèmes sur puce", "proc": "Processus", "rout": "Routage", "para": "Paradigmes", "hist": "Histoire",
    "texte": "Recherche textuelle", "dyn": "Programmation dynamique", "ch4": "Modularité, mise au point",
}

# Cartes mémoire dont le verso est une liste : réponse à points clés. Chaque point doit se lire dans le verso.
PTS = {
    ("ch2", "Les 3 questions pour écrire une fonction récursive"): ("Trois questions :", ["Cas de base ?", "Comment réduire la donnée ?", "Comment combiner le résultat de l’appel ?"]),
    ("ch3", "Exemples de piles"): ("Quatre exemples :", ["Ctrl+Z", "bouton Retour", "pile d’appels", "vérification de parenthèses"]),
    ("ch3", "Exemples de files"): ("Quatre exemples :", ["File d’attente", "impressions", "ordonnancement des processus", "parcours en largeur"]),
    ("ch4", "Jeu de tests"): ("Trois sortes de cas :", ["Cas normaux", "cas limites (vide, un élément, bornes, doublons, négatifs)", "anciens bugs"]),
    ("ch6", "Les 3 contraintes d’intégrité"): ("Trois contraintes :", ["Domaine (bon type)", "relation (clé primaire unique)", "référence (clé étrangère existante)"]),
    ("ch6", "Anomalies de conception"): ("Les anomalies, et le remède :", ["Redondance", "anomalies d’insertion, de suppression, de mise à jour", "Remède : découper en tables reliées par des clés"]),
    ("ch6", "Fonctions d’agrégation"): ("Cinq fonctions (sans GROUP BY, hors programme) :", ["COUNT", "SUM", "AVG", "MIN", "MAX"]),
    ("ch6", "SGBD : 4 services"): ("Quatre services :", ["Persistance", "gestion des accès concurrents", "efficacité des requêtes", "sécurisation des accès"]),
    ("soc", "Inconvénients du SoC"): ("Trois inconvénients :", ["Pas d’évolution ni de réparation", "conception coûteuse", "chaleur concentrée"]),
    ("proc", "Les états"): ("Cinq états :", ["nouveau", "prêt", "élu", "bloqué", "terminé"]),
}

# Cartes mémoire qui ne se posent pas à l'envers (pas un terme à retrouver), en plus de la règle générale.
PAS_INV = {
    "Hors programme en POO", "Factorielle récursive", "Puissance rapide", "Tours de Hanoï", "Parcours",
    "Compter des occurrences", "Ordre des clés", "Regrouper par catégorie", "Tri fusion", "Fusion de deux listes triées",
    "Reconstruction", "Algorithme naïf", "Idée de Boyer-Moore", "Prétraitement", "Saut de Horspool",
    "Règle du mauvais caractère", "Machine universelle", "Flottants", "Lire une trace", "Ordre d’une requête",
    "Jointure", "Avantage vitesse", "Avantage consommation", "Gestion d’énergie", "Prévenir l’interblocage",
    "Règle de mise à jour RIP", "Chercher un chemin", "Recherche dans un ABR", "Insertion dans un ABR",
    "Infixe d’un ABR", "Le Web", "Rôles du logiciel et du matériel", "Choisir un paradigme", "Euclide, vers −300",
    "Coût OSPF", "Rotation d’un quart de tour (horaire)", "Rotation d’image sur place", "Tri stable",
    "Préfixe", "Infixe", "Suffixe", "Taille", "Racine / feuille", "Table de « ANANAS »", "Un programme est une donnée",
    "Encadrement de la taille", "exec en Python", "in sur un dictionnaire", "Coût de Boyer-Moore au bac",
}
# personnes (recto = la personne, éventuellement suivie de l'année après une virgule)
PERSONNES = {"al-Khwarizmi", "Leibniz", "Babbage et Ada Lovelace", "George Boole, 1854", "Grace Hopper",
             "Richard Bellman", "Edgar F. Codd, 1970", "Von Neumann, 1945", "Euclide, vers −300", "Euler, 1736"}

# Tableaux de la fiche « À retenir » : (chapitre, en-tête exact) -> sorte de cartes
TABLES = {
    ("ch2", ("fonction", "nombre d’appels", "coût")): "cout-appels",
    ("ch3", ("implémentation", "ajouter", "retirer")): "cout-2",
    ("ch5", ("opération", "liste", "dictionnaire")): "cout-2",
    ("dpr", ("algorithme", "diviser", "régner", "combiner", "coût")): "pts",
    ("dyn", ("problème", "sous-problème", "récurrence", "coût")): "pts",
    ("ch4", ("exception", "cause")): "exception",
    ("proc", ("algorithme", "principe", "défaut")): "ordo",
    ("texte", ("", "naïf", "Boyer-Moore-Horspool")): "compare",
    ("ch8", ("", "matrice d’adjacence", "listes de successeurs")): "compare",
    ("hist", ("qui", "quand", "quoi")): "personnes",
}

# Libellés courts des événements datés (encadrés « git log --histoire ») : (chapitre, date affichée) -> libellé.
# Repris du texte du site, montré en entier dans le détail de la carte.
EV = {
    ("ch1", "1967"): "Simula 67, premier langage à classes et objets (Dahl et Nygaard)",
    ("ch1", "années 1970"): "Smalltalk (Xerox PARC) popularise « programmation orientée objet »",
    ("ch1", "1991"): "Guido van Rossum publie Python",
    ("ch2", "1958"): "LISP de John McCarthy, fondé sur la récursivité",
    ("ch2", "1960"): "ALGOL 60 autorise les procédures récursives",
    ("ch3", "1955-1956"): "Newell, Shaw et Simon inventent les listes chaînées (langage IPL)",
    ("ch3", "1955"): "Bauer et Samelson : évaluer les expressions avec une pile",
    ("ch3", "1972"): "La calculatrice HP-35 fonctionne en NPI",
    ("ch4", "23/09/1999"): "Perte de la sonde Mars Climate Orbiter (erreur d’unités)",
    ("ch4", "04/06/1996"): "Vol 501 d’Ariane 5 (débordement d’un entier 16 bits)",
    ("ch4", "09/09/1947"): "Le papillon de nuit du Harvard Mark II, « first actual case of bug »",
    ("dpr", "1945"): "Von Neumann écrit un tri par fusion pour l’EDVAC",
    ("dyn", "années 1950"): "Richard Bellman invente la programmation dynamique",
    ("dyn", "1970"): "Alignement de séquences de Needleman et Wunsch",
    ("texte", "1977"): "Boyer et Moore publient leur algorithme ; Knuth-Morris-Pratt la même année",
    ("texte", "1980"): "Horspool publie la version simplifiée",
    ("calc", "1945"): "Rapport sur l’EDVAC : le programme dans la même mémoire que les données",
    ("calc", "1952"): "Grace Hopper écrit le compilateur A-0",
    ("calc", "1928"): "Hilbert et Ackermann posent l’Entscheidungsproblem",
    ("calc", "1931"): "Gödel publie ses théorèmes d’incomplétude",
    ("calc", "1936"): "Church, puis Turing, répondent non à l’Entscheidungsproblem",
    ("para", "1936"): "Lambda-calcul d’Alonzo Church",
    ("para", "1958"): "LISP (John McCarthy)",
    ("para", "1990"): "Haskell, langage fonctionnel pur",
    ("para", "1996"): "OCaml (Inria)",
    ("para", "1967"): "Simula 67 introduit classes et objets",
    ("para", "1972"): "Smalltalk popularise « programmation orientée objet »",
    ("para", "1995"): "Java",
    ("ch6", "1970"): "Codd publie le modèle relationnel",
    ("ch6", "années 1970"): "IBM développe SEQUEL, futur SQL",
    ("soc", "1971"): "Intel 4004, premier microprocesseur sur une puce",
    ("soc", "1965"): "Gordon Moore : la « loi de Moore »",
    ("proc", "1965"): "Dijkstra et le futur « dîner des philosophes » (interblocage)",
    ("rout", "1956-1959"): "Bellman-Ford, puis Dijkstra (plus courts chemins)",
    ("rout", "1969"): "ARPANET relie ses premiers nœuds",
    ("rout", "1988"): "RIP décrit dans la RFC 1058",
    ("rout", "1989"): "Première spécification d’OSPF (RFC 1131)",
    ("crypto", "1883"): "Principe de Kerckhoffs : le secret de la clé, pas de la méthode",
    ("crypto", "1976"): "Diffie et Hellman : la cryptographie à clé publique",
    ("crypto", "1977"): "Rivest, Shamir et Adleman proposent RSA",
    ("crypto", "1995"): "Netscape diffuse SSL 2.0",
    ("crypto", "1999"): "TLS 1.0 succède à SSL",
    ("crypto", "2018"): "TLS 1.3",
    ("ch8", "1736"): "Euler et les sept ponts de Königsberg",
}


# ---------------------------------------------------------------- lecture et petits outils

def _lire(html):
    r = subprocess.run(["node", os.path.join(ICI, "nsi-lire.js")], input=html, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, "nsi-lire.js : " + r.stderr[-800:]
    return json.loads(r.stdout)


def _ordre(d):
    """Ordre d'affichage du site (app.js) : ch1, ch2… puis les autres chapitres dans l'ordre du programme."""
    ch = {c["id"]: c for c in d["CH"]}
    fixes = sorted((i for i in ch if re.fullmatch(r"ch\d+", i)), key=lambda i: int(i[2:]))
    autres = []
    for rb in d["PROG"]:
        for it in rb["items"]:
            if it["ch"] in ch and it["ch"] not in fixes and it["ch"] not in autres:
                autres.append(it["ch"])
    autres += [i for i in ch if i not in fixes and i not in autres]
    return [ch[i] for i in fixes + autres]


def _txt(h):
    return re.sub(r"\s+", " ", BeautifulSoup(h, "html.parser").get_text("")).strip()


def _norm(t):
    t = unicodedata.normalize("NFD", _txt(t).lower().replace("’", "'"))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def _sans_liens(h):
    """Retire les appels [[id]] (extraits de code, schémas) du HTML d'une idée."""
    return re.sub(r"\[\[[^\]]*\]\]", "", h)


def _annee(d):
    """Date affichée -> nombre triable AAAA.MMJJ (première année d'une période ; None si pas d'année)."""
    d = d.replace("−", "-")
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", d)
    if m:
        return round(int(m.group(3)) + int(m.group(2)) / 100 + int(m.group(1)) / 10000, 4)
    m = re.search(r"(?<![\d])(-?\d{3,4})(?![\d])", d)
    return int(m.group(1)) if m else None


def _ctx(t):
    return '<p class="pq-ctx">' + t + "</p>"


# ---------------------------------------------------------------- les cartes

def _memoire(c):
    """Cartes mémoire du site."""
    out = []
    for f in c["cartes"]:
        recto, verso = f["r"], f["v"]
        k = {"k": c["id"] + "|carte|" + _txt(recto), "t": "Carte mémoire", "q": recto, "qq": "Que faut-il savoir ?", "r": verso}
        cle = (c["id"], _txt(recto))
        if cle in PTS:
            amorce, pts = PTS[cle]
            for p in pts:
                assert _norm(p) in _norm(verso), "nsi, %s, « %s » : le verso ne dit pas « %s »" % (c["id"], recto, p)
            k.update({"t": "Points clés", "qq": "Cite-les tous.", "r": amorce, "pts": pts})
            out.append(k)
            continue
        if _txt(recto) in PERSONNES:
            nom, _, quand = _txt(recto).partition(", ")
            k.update({"t": "Personne", "q": nom, "qq": "Qu’a-t-il ou qu’a-t-elle apporté ?", "g": "personne", "inv": True, "qqi": "Qui est-ce ?"})
            if quand:
                k["r"] = verso + ' <span class="pq-date">(' + quand + ")</span>"
            out.append(k)
            continue
        t, n = _txt(recto), _norm(recto)
        notion = (len(t) > 30 or re.search(r"[/?→:≠·,]|\bou\b", t) or re.match(r"(\d|Les |Coût|Nombre|Exemples|Piège|Pourquoi|Choisir|Repères|Dates|Ordre|Efficacité|Contre)", t)
                  or t in PAS_INV or not n or re.search(r"\b" + re.escape(n) + r"\b", _norm(verso)) or verso.lstrip().startswith("<code>"))
        if notion:
            g = ("cout" if (re.match(r"(Coût|Nombre d’appels|Efficacité|Ordres de grandeur)", t) or "naïf / mémoïsé" in t) and "au bac" not in t
                 else "repere" if re.match(r"(\d|Repères|Dates)", t)
                 else "syntaxe" if "<code>" in verso else "notion")
            k["g"] = g
            if g == "cout":
                k.update({"t": "Coût", "qq": "Quel coût ?"})
            elif g == "repere":
                k.update({"t": "Repères", "qq": "Que s’est-il passé ?"})
            elif g == "syntaxe":
                k.update({"t": "Syntaxe", "qq": "Comment l’écrire ?"})
        else:
            k.update({"t": "Définition", "qq": "Quelle est la définition ?", "g": "def", "inv": True, "qqi": "Quel est le terme ?"})
        out.append(k)
    return out


def _lignes(table):
    return [[td.decode_contents().strip() for td in tr.find_all(["th", "td"])] for tr in table.find_all("tr")]


def _tables(c, deja=()):
    """deja : noms (normalisés) des personnes déjà en cartes mémoire du chapitre, pas reprises du tableau."""
    out = []
    s = BeautifulSoup(c["retenir"], "html.parser")
    for table in s.find_all("table"):
        L = _lignes(table)
        tete = tuple(_txt(x) for x in L[0])
        sorte = TABLES.get((c["id"], tete))
        if not sorte:
            continue
        for row in L[1:]:
            a, b = row[0], row[1:]
            base = {"k": c["id"] + "|tab|" + _txt(a) + "|" + _txt(" ".join(tete))}
            if sorte == "cout-appels":
                out.append({**base, "t": "Coût", "q": "Coût de <b>" + a + "</b>", "qq": "Quel coût ?", "r": b[1],
                            "x": _ctx("Nombre d’appels : " + b[0]), "g": "cout-mot"})
            elif sorte == "cout-2":
                out.append({**base, "t": "Coût", "q": a, "qq": "Quel coût, " + tete[1] + " et " + tete[2] + " ?",
                            "r": "<b>" + tete[1] + "</b> : " + b[0] + "<br><b>" + tete[2] + "</b> : " + b[1], "g": "cout-2-" + c["id"]})
            elif sorte == "pts":
                pts = [tete[i].capitalize() + " : " + b[i - 1] for i in range(1, len(tete))]
                q = a[0].upper() + a[1:]
                out.append({**base, "t": "Points clés", "q": q,
                            "qq": ("Diviser, régner, combiner, coût ?" if c["id"] == "dpr" else "Sous-problème, récurrence, coût ?"),
                            "r": "En " + str(len(pts)) + " points :", "pts": pts})
            elif sorte == "exception":
                out.append({**base, "t": "Exception", "q": a, "qq": "Quelle cause ?", "r": b[0][0].upper() + b[0][1:],
                            "g": "terme", "inv": True, "qqi": "Quelle exception Python ?"})
            elif sorte == "ordo":
                out.append({**base, "t": "Ordonnancement", "q": "Ordonnancement <b>" + a + "</b>", "qq": "Principe et défaut ?",
                            "r": b[0][0].upper() + b[0][1:] + "<br><b>Défaut</b> : " + b[1], "rc": b[0], "g": "ordo"})
            elif sorte == "compare":
                out.append({**base, "t": "Comparer", "q": tete[1].capitalize() + " ou " + tete[2] + " : <b>" + a + "</b>", "qq": "Pour chacun ?",
                            "r": "<b>" + tete[1] + "</b> : " + b[0] + "<br><b>" + tete[2] + "</b> : " + b[1], "g": "compare-" + c["id"]})
            elif sorte == "personnes":
                if set(_norm(a).split()) & set(deja):
                    continue
                out.append({**base, "t": "Personne", "q": a, "qq": "Quoi, et quand ?", "r": b[1] + ' <span class="pq-date">(' + b[0] + ")</span>",
                            "g": "personne", "inv": True, "qqi": "Qui ?"})
    return out


def _date(c, d, texte, ev, origine):
    n = _annee(d)
    k = {"k": c["id"] + "|date|" + d + "|" + _norm(texte)[:40], "t": "Date", "q": ev, "qq": "En quelle année ?", "r": d,
         "x": _ctx(origine) + "<p>" + texte + "</p>", "g": "date", "dl": d, "ev": ev}
    if n is not None:
        k["date"] = n
    return k


def _dates(c, code):
    out = []
    # la frise à connaître du chapitre Histoire (extrait « hist-retenir » : colonnes de « date libellé »)
    if c["id"] == "hist":
        frise = code.get("hist-retenir")
        assert frise, "nsi : frise « hist-retenir » introuvable"
        items = []
        for ligne in frise.splitlines():
            items += [(m.group(1), m.group(2).strip()) for m in re.finditer(r"(-?\d{3,4})\s+(.+?)(?=\s{2,}-?\d{3,4}\s|$)", ligne.strip())]
        assert len(items) >= 12, "nsi : frise trop courte"
        blocs = [el for i in c["idees"] for el in BeautifulSoup(_sans_liens(i["h"]), "html.parser").find_all(["li", "p"])]
        for d, lib in items:
            dd = d.replace("-", "−")
            mots = _norm(lib).split()

            def score(el):   # le passage qui cite la date ; d'abord celui qui commence par elle, puis le plus proche du libellé
                t = _txt(str(el))
                if not re.search(r"(?<![\d−])" + re.escape(dd) + r"(?!\d)", t):
                    return None
                debut = el.b is not None and _txt(str(el.b)) == dd and t.find(dd) < 8
                dans = set(_norm(t).split())   # mots du libellé présents (le premier compte double)
                return (sum((2 if j == 0 else 1) for j, w in enumerate(mots) if w in dans), debut)
            cand = [(score(el), n, el) for n, el in enumerate(blocs) if score(el)]
            el = max(cand, key=lambda x: (x[0], -x[1]))[2] if cand else None
            k = _date(c, dd, lib, lib, "La frise à connaître")
            k["x"] = _ctx("La frise à connaître") + ("<p>" + el.decode_contents().strip() + "</p>" if el else "")
            out.append(k)
        return out
    # encadrés « git log --histoire »
    vus = set()
    for i in c["idees"]:
        s = BeautifulSoup(_sans_liens(i["h"]), "html.parser")
        for boite in s.select(".boite.histoire"):
            for p in boite.find_all("p"):
                morceaux = re.split(r'<span class="commit">(.*?)<b>·</b></span>', p.decode_contents())
                for j in range(1, len(morceaux), 2):
                    d = _txt(morceaux[j])
                    texte = re.sub(r"(<br/?>|\s)+$", "", morceaux[j + 1].strip())
                    ev = EV.get((c["id"], d))
                    if not ev:
                        ev = _txt(texte)[:70].rsplit(" ", 1)[0] + "…"
                        print("  nsi : pas de libellé court pour %s « %s » (libellé tiré du texte)" % (c["id"], d))
                    if (d, ev) in vus:
                        continue
                    vus.add((d, ev))
                    out.append(_date(c, d, texte, ev, i["t"]))
    return out


def extraire(html):
    d = _lire(html)
    unites, liens = [], []
    for c in _ordre(d):
        groupes = []
        mem = _memoire(c)
        groupes.append(("Cartes mémoire", mem))
        noms = [w for k in mem if k.get("g") == "personne" for w in _norm(k["q"]).split() if len(w) > 3]
        groupes.append(("À retenir", _tables(c, noms)))
        groupes.append(("Dates" if c["id"] != "hist" else "La frise à connaître", _dates(c, d["CODE"])))
        assert mem, "nsi : chapitre sans cartes mémoire : " + c["id"]
        unites.append({"id": c["id"], "titre": c["titre"], "court": COURTS.get(c["id"], c["titre"]), "paquets": paquets(groupes)})
        premiere = c["idees"][0]["id"]
        liens.append({"ancre": "#%s-%s" % (c["id"], premiere), "unite": c["id"], "place": "avant",
                      "texte": "Apprendre ce chapitre par cœur", "sous": "Vocabulaire, coûts, syntaxe et dates, en cartes qui reviennent"})
        liens.append({"ancre": '[data-fc="%s"]' % c["id"], "unite": c["id"], "place": "avant",
                      "texte": "Apprendre ces cartes par cœur", "sous": "Les mêmes cartes, en séances espacées jusqu’à ce que tu les saches"})
    # nom de fichier du chapitre (comme dans l'explorateur du site) au-dessus de son titre dans le parcours
    fichiers = {c["id"]: c.get("fichier") for c in d["CH"]}
    css = "\n".join('#u-%s .u-t b::before{content:"%s"}' % (i, f) for i, f in fichiers.items() if f)
    return {"nom": NOM, "css": css, "liens": liens, "unites": unites}
