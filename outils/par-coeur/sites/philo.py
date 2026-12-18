"""Cartes « Par cœur » de la philosophie, tirées de philo/index.html (« L'Index raisonné »).

Les données du site sont des constantes JavaScript (React précompilé) : elles sont lues par
philo-lire.js (littéraux délimités puis évalués seuls dans un bac à sable node, rien du site n'est exécuté).

Unités, dans l'ordre :
- « Le cours » : tiré du cours public (COURS_PUBLIC, voir cours_public()) : distinctions, définitions,
  exemples, citations, raisonnements, textes étudiés et leur vocabulaire ; les cartes de l'ancienne couche
  (CHAPITRES) gardent leur clé quand le cours public dit la même chose, les autres sont réservées ;
- une unité par notion (17) : les sens du mot, les auteurs clés, les distinctions de la notion
  (sauf celles qui sont déjà des repères du programme), puis les citations de la notion ;
- « Les repères du programme » (REPERES, complétés par DISTINCTIONS) ;
- les auteurs, en trois unités (Antiquité et Moyen Âge, période moderne, période contemporaine) :
  l'auteur -> sa thèse (points clés quand le site les donne), dates pour l'ordre chronologique ;
- « Le vocabulaire » : glossaire et faux-amis.

Citations : une carte par citation littérale (AUTEURS[].citations et CITATIONS, fusionnées par le texte).
q = l'idée de la citation (sans le nom de l'auteur), cit = le texte exact, r = l'auteur, x = la source et
l'explication du site. Ainsi le QCM et l'exercice « relier » demandent l'auteur (citation -> auteur,
jamais deux fois le même auteur parmi les réponses), et la citation à trous fait retrouver les mots.
Les formules non littérales (« ≈ paraphrase » du site, « esprit de… », « formule résumant… ») et les noms
de concepts (« le voile d'ignorance ») deviennent des cartes « idée -> auteur », sans citation à trous.
Les proverbes et formules sans auteur (« tradition ») ou d'attribution incertaine ne donnent pas de carte.

Sans l'espace réservé, le site ne montre que le cours public (PHILO_VITRINE) : seules les cartes de
cours_public() sont alors proposées, toutes les autres sont marquées « rs » (le moteur les retire).
"""
import json, os, re, subprocess, unicodedata
from commun import paquets, decouper

NOM = "Philosophie"
SOURCE = "philo/index.html"
ICI = os.path.dirname(os.path.abspath(__file__))

CONFIG = {
    "couleurs": {
        "fond": "var(--paper, #FAF7EE)", "fond2": "var(--ivory, #F3EFE4)",
        "encre": "var(--ink, #1C2438)", "encre2": "var(--ink-soft, #37405A)", "trait": "var(--rule, #C9C0AA)",
        "acc": "var(--saffron, #C8811F)", "acc-fonce": "var(--saffron-deep, #A8681A)", "sur-acc": "var(--ink, #1C2438)",
        "vert": "var(--teal, #2F6B63)", "rouge": "var(--crimson, #8F3A2F)",
    },
    "polices": {"texte": "'Archivo', system-ui, sans-serif", "titre": "'Spectral', Georgia, serif"},
    # l'en-tête du site change de place selon la largeur (barre du haut sur téléphone, colonne de gauche
    # sur ordinateur) : le bouton est posé une seule fois devant .wrap et placé par css_hote
    "bouton": {"avant": "#root > .wrap", "classe": "pq-philo", "libelle": "Par cœur"},
    "css_hote": (
        ".pq-ouvrir.pq-philo{position:fixed;z-index:45;top:17px;right:64px;display:inline-flex;align-items:center;gap:7px;"
        "height:36px;padding:0 13px 0 11px;border:1px solid rgba(var(--ivory-rgb),.32);border-radius:5px;background:transparent;"
        "color:var(--ivory);font:600 11px/1 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;cursor:pointer}"
        ".pq-ouvrir.pq-philo svg{color:var(--saffron)}"
        ".pq-ouvrir.pq-philo:hover{border-color:var(--saffron)}"
        ".pq-ouvrir.pq-philo .pq-pastille{background:var(--saffron);color:var(--ink);box-shadow:0 0 0 2px var(--ink);font-family:'JetBrains Mono',monospace}"
        "@media (min-width:821px){.pq-ouvrir.pq-philo{top:18px;right:22px;height:38px;background:var(--paper);color:var(--ink);"
        "border:1px solid var(--rule);box-shadow:0 1px 0 rgba(var(--ink-rgb),.05),0 8px 20px -12px rgba(var(--ink-rgb),.45)}"
        ".pq-ouvrir.pq-philo:hover{border-color:var(--saffron)}.pq-ouvrir.pq-philo svg{color:var(--saffron-deep)}"
        ".pq-ouvrir.pq-philo .pq-pastille{box-shadow:0 0 0 2px var(--paper)}}"
        "@media (max-width:370px){.pq-ouvrir.pq-philo{right:60px;padding:0 9px}}"
        # liens « Apprendre … par cœur » dans les pages : une fiche de bibliothèque, filet safran
        ".pq-lien{margin:16px 0 18px;padding:12px 16px;border:1px solid var(--rule);border-left:3px solid var(--saffron);"
        "border-radius:2px;background:var(--paper);color:var(--ink);box-shadow:none;font-family:'Spectral',Georgia,serif;"
        "font-size:17px;font-weight:600}"
        ".pq-lien:active{transform:none;box-shadow:none;background:rgba(var(--saffron-rgb),.08)}"
        ".pq-lien:hover{border-color:var(--saffron)}"
        ".pq-lien .pq-i{width:40px;height:40px;border-radius:50%;background:transparent;color:var(--saffron-deep);"
        "border:1px solid var(--saffron);box-shadow:inset 0 0 0 3px var(--paper),inset 0 0 0 4px rgba(var(--saffron-rgb),.45)}"
        ".pq-lien small{font-family:'Archivo',system-ui,sans-serif;font-size:13px;font-weight:400;color:var(--ink-soft);opacity:1;margin-top:2px}"
        ".defbox .pq-lien{margin:16px 0 4px}"
    ),
    "skin": "philo",
}


# ----------------------------------------------------------------------------------------------
# lecture des données

NOMS = ["NOTIONS", "AUTEURS", "CITATIONS", "REPERES", "DISTINCTIONS", "GLOSSAIRE", "VOCABULAIRE",
        "CHAPITRES", "PERIODE", "ICONES", "COURS_PUBLIC"]


def lire(html):
    r = subprocess.run(["node", os.path.join(ICI, "philo-lire.js"), ",".join(NOMS)],
                       input=html, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, "philo-lire.js : " + r.stderr[-800:]
    return json.loads(r.stdout)


# ----------------------------------------------------------------------------------------------
# outils de texte

def sans_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def cle_texte(s):
    """Empreinte d'une citation pour fusionner les doublons (casse, accents, ponctuation ignorés)."""
    return re.sub(r"[^a-z0-9]+", "", sans_acc(re.sub(r"<[^>]+>", "", s)))


def nu(s):
    """Texte sans balises, espaces réduits."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def phrases(s):
    """Découpe en phrases (après . ! ? ou », devant une majuscule ou un guillemet)."""
    return [p for p in re.split(r"(?<=[.!?…])\s+(?=[A-ZÀ-ÝÉÈ«(])", s.strip()) if p]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def court(s, n=110):
    return s if len(s) <= n else None


def annee(dates):
    """Année de naissance tirée de « 1632–1677 », « 470–399 av. J.-C. », « IVᵉ s. av. J.-C. », « IIᵉ siècle »."""
    m = re.match(r"\s*(\d+)\s*(av\.)?", dates)
    if m:
        n = int(m.group(1))
        av = bool(m.group(2)) or (re.search(r"av\. J\.-C\.\s*$", dates) and not re.search(r"ap\. J\.-C\.", dates))
        return -n if av else n
    m = re.match(r"\s*([IVXL]+)", dates)
    rom = {"I": 1, "V": 5, "X": 10, "L": 50}
    v = 0
    for i, c in enumerate(m.group(1)):
        x = rom[c]
        v += -x if i + 1 < len(m.group(1)) and rom[m.group(1)[i + 1]] > x else x
    milieu = (v - 1) * 100 + 50
    return -milieu if "av." in dates else milieu


# ----------------------------------------------------------------------------------------------
# rangement des citations par notion

MOTS = {
    "art": r"\bart\b|\barts\b|\bbeau|beaute|artiste|\bgout|genie|esthet|sublime|imit|poete|poesie|peint|musique",
    "conscience": r"conscien|\bmoi\b|\bsujet|cogito|je pense|soi-meme|connais-toi|identite",
    "justice": r"\bjust|injust|equit|\bdroit|\bloi\b|\blois\b",
    "liberte": r"\blibre|libert|determin|arbitre|servitude",
    "bonheur": r"bonheur|heureu|plaisir|desir|ataraxie|souverain bien|joie",
    "devoir": r"devoir|moral|vertu|imperatif|obligation|\bmal\b|autrui|visage",
    "etat": r"\betat|pouvoir|politique|gouvern|souverain|peuple|democrat|\bcite\b|contrat|violence|totalit",
    "inconscient": r"inconscient|\breve|refoul|\bca\b|pulsion|surmoi",
    "langage": r"langage|\bmots?\b|parole|langue|\bsigne|nommer|\bdire\b|silence|\btaire",
    "nature": r"nature|naturel|vivant|instinct|animal",
    "raison": r"raison|rationnel|passion|reel est rationnel",
    "religion": r"\bdieu|religion|\bfoi\b|\bcroire|sacre|divin|\bame\b|opium",
    "science": r"science|scientif|experience|verifi|hypothes|savant|refut|falsifi",
    "technique": r"techni|outil|machine|possesseur|progres",
    "temps": r"\btemps|duree|\bpasse\b|avenir|present|\bmort\b|mourir|eternit|instant|memoire|souvenir",
    "travail": r"travail|travaill|labeur|oisivet|ouvrier|producti",
    "verite": r"verite|\bvrai|\bfaux|doute|certitude|opinion|savoir|connaissance|ignor|caverne|percu",
}


def notion_de(texte, expl, notions_auteur, ordre):
    """La notion d'une citation qui n'en a pas : mots du texte (poids 3) et de l'explication (poids 1),
    notions de l'auteur favorisées ; à égalité, l'ordre des notions de l'auteur, puis celui du site."""
    t, e = sans_acc(texte), sans_acc(expl)
    meilleur, score_m = None, -1
    for n in ordre:
        s = 3 * len(re.findall(MOTS[n], t)) + len(re.findall(MOTS[n], e))
        if n in notions_auteur:
            s += 1.5 - notions_auteur.index(n) * 0.1
        if s > score_m:
            meilleur, score_m = n, s
    return meilleur


# ----------------------------------------------------------------------------------------------

# formules qui ne sont pas des citations (concepts, résumés) : idée -> auteur, sans trous
CONCEPTS = {"lallegoriedelacaverne", "lecalemoietlesurmoi", "ladialectiquedumaitreetdelesclave",
            "levoiledignorance", "labanalitedumal", "viserlataraxie",
            "ilfautclassersesdesirsgarderlesnaturelsetnecessairesecarterlesvains",
            "leconatusleffortpourperseverer dansson etre".replace(" ", "")}
# notion choisie à la main quand les mots de la citation trompent le rangement automatique
NOTION_FORCEE = {
    "Sur le plus beau trône": "conscience", "La chouette de Minerve": "temps", "Ce qui ne me tue pas": "bonheur",
    "Le voile d'ignorance": "justice", "L'âme, prison du corps": "etat", "Invisible : le détenu": "etat",
    "Le plus court chemin de soi": "conscience", "La seule raison légitime d'user": "liberte",
    "Un prince doit savoir": "etat", "Suis-je un homme qui a rêvé": "verite", "Retire-toi en toi-même": "conscience",
    "Aime, et fais ce que tu veux": "devoir", "La connaissance de l'homme ne peut aller": "verite",
    "Savoir pour prévoir": "science", "L'homme volant": "conscience",
}
# doublons de sens (« Je ne sais qu'une chose… », attribuée à Socrate chez Platon, double « Je sais que je ne sais rien »)
ECARTEES = {"jenesaisquunechosecestquejenesaisrien"}
NON_LITT = re.compile(r"^(esprit|formule|attribu|d'après|reformulation)|esprit d[e'u]|formule (inspirée|résumant|proche|d'origine)|composite", re.I)
TITRES_ESPRIT = re.compile(r"de l'esprit des lois|phénoménologie de l'esprit|l'Œil et l'Esprit", re.I)


def non_litt(src):
    """La source dit-elle que la formule n'est pas une citation littérale (« esprit de… », « attribué… ») ?"""
    return bool(NON_LITT.search(TITRES_ESPRIT.sub("", src)))


# ----------------------------------------------------------------------------------------------
# le cours public (COURS_PUBLIC de philo/index.html, posé par outils/philo-cours/installer.py) :
# seules ces cartes s'affichent sans l'espace réservé (marque _public, les autres reçoivent rs)

# même distinction que l'ancienne couche « Le cours » : on garde sa clé (donc la progression)
CLE_COURS = {
    "Liberté en droit / Liberté de fait": "cours|En droit / En fait",
    "Liberté relative / Liberté absolue": "cours|Liberté absolue / Liberté relative",
    "Méthode d'analyse / Méthode de synthèse": "cours|Analyse / Synthèse",
    "Trois sortes de déterminismes": "cours|liste|Les trois déterminismes",
}
# cartes de l'ancienne couche sans équivalent public : réservées, rangées dans la section voisine
PLACE_ANCIENNE = {"cours|Liberté / Contrainte": "determinismes", "cours|Cause / Effet": "auteur",
                  "cours|Choix spontané / Choix délibéré": "faire"}
# phrases recopiées du cours public (contrôlées contre la page) : raisonnements à restituer
RAISONNEMENTS = [
    ("descartes", "cours|prose|La liberté absolue\u00a0: Descartes",   # clé d'origine (espace insécable)
     "La liberté absolue selon Descartes",
     "Explique le raisonnement, étape par étape.", "Cinq étapes :", [
        "Pour Descartes, notre puissance de choisir (d'« élire ») est la preuve de la liberté absolue.",
        "Le sujet a l'intuition de sa liberté ; il ne la déduit pas.",
        "La liberté absolue est une <strong>évidence</strong> : elle s'impose, au rang d'un axiome, d'un principe.",
        "Le cogito est le résultat d'une méthode d'analyse : la méthode du doute.",
        "Le cogito prouve la liberté absolue de la volonté : je suis capable de me libérer de toutes mes opinions, de douter de toutes les vérités, de me rendre indépendant de tout, même des motifs."]),
    ("explication", "cours|prose|Liberté et responsabilité", "Liberté et responsabilité",
     "Explique le lien, étape par étape.", "Trois étapes :", [
        "Si la liberté existe, on peut attribuer des actions à des individus.",
        "Si elle n'existe pas, je ne peux rien attribuer à personne.",
        "La justice repose ainsi sur un principe de <strong>responsabilité</strong>."]),
]
# extraits des textes étudiés appris comme citations (recopiés mot pour mot, contrôlés contre la page)
EXTRAITS = {
    "thomas": "L'homme est libre : sans quoi conseils, exhortations, préceptes, interdictions, récompenses et châtiments seraient vains.",
    "spinoza": "être captif de son plaisir et incapable de rien voir ni faire qui nous soit vraiment utile, c'est le pire esclavage, et la liberté n'est qu'à celui qui de son entier consentement vit sous la seule conduite de la Raison.",
    "kant-gibet": "Il juge donc qu'il peut faire quelque chose, parce qu'il a la conscience de le devoir, et il reconnaît ainsi en lui-même la liberté qui, sans la loi morale, lui serait toujours demeurée inconnue.",
}
LEIBNIZ = "cit|quandonraisonnesurlalibertedelavolonteonnedemandepassilhommepeutfairecequilveutm"


def minus(s):
    """Première lettre en minuscule, après « terme : » (pas devant un guillemet ni une balise)."""
    return s[:1].lower() + s[1:] if s[:1].isalpha() else s


def point(s):
    s = s.strip()
    return s if re.search(r"[.!?…»]$", nu(s)) else s + "."


def cours_public(CP, anciennes):
    ch = CP["chapitres"][0]
    anc = {c["k"]: c for c in anciennes}
    textes = {t["id"]: t for t in CP["textes"]}
    groupes, prises, defs = [], set(), {}
    noms_sec = {}

    def cle(k):
        prises.add(k)
        return k

    def citation(texte, ref, auteur, idee, k=None):
        return {"k": cle(k or "cit|" + cle_texte(texte)[:80]), "t": "Citation", "q": '<span class="pq-idee">' + esc(idee) + "</span>",
                "qq": "Qui l'a dit, et avec quels mots ?", "cit": texte, "r": esc(auteur), "rc": auteur,
                "x": '<p class="pq-src">' + esc(ref) + "</p>", "g": "auteur"}

    for s in ch["sections"]:
        noms_sec[s["id"]] = s["titre"]
        cartes, derniere_dist = [], None
        tout = " ".join(b.get("h", "") for b in s["blocs"])
        for b in s["blocs"]:
            t = b["t"]
            if t == "dist":
                paire = b["g"] + " / " + b["d"]
                rc = nu(b["gd"]) + " / " + nu(b["dd"])
                c = {"k": cle(CLE_COURS.get(paire, "cours|" + paire)), "t": "Distinction", "q": paire,
                     "qq": "Quelle différence entre les deux termes ?",
                     "r": "<b>" + b["g"] + "</b> : " + minus(point(b["gd"])) + "<br><b>" + b["d"] + "</b> : " + minus(point(b["dd"])),
                     "g": "distinction", "inv": True, "qqi": "Quelle distinction ?", "qc": paire}
                if len(rc) <= 110:
                    c["rc"] = rc
                cartes.append(c)
                derniere_dist = c
            elif t == "def":
                if b["mot"] in defs:   # même mot défini deux fois (libre arbitre) : une seule carte, la seconde en détail
                    d = defs[b["mot"]]
                    d["x"] = d.get("x", "") + "<p>" + point(b["h"]) + "</p>"
                    derniere_dist = derniere_dist or d
                    continue
                c = {"k": cle("cours|def|" + b["mot"]), "t": "Définition", "q": b["mot"], "qq": "Que veut dire ce mot ?",
                     "r": point(b["h"]), "g": "definition", "inv": True, "qqi": "Quel mot ?", "qc": b["mot"]}
                if len(nu(b["h"])) <= 110:
                    c["rc"] = nu(b["h"])
                defs[b["mot"]] = c
                cartes.append(c)
            elif t == "liste" and b.get("titre"):
                cartes.append({"k": cle(CLE_COURS.get(b["titre"], "cours|liste|" + b["titre"])), "t": "À savoir énumérer",
                               "q": b["titre"], "qq": "Lesquels ? Donne un exemple de chacun." if "détermin" in b["titre"] else "Lesquels ?",
                               "r": "%d éléments :" % len(b["items"]), "pts": b["items"]})
            elif t == "ex":
                if b.get("titre"):
                    cartes.append({"k": cle("cours|ex|" + b["titre"]), "t": "Exemple", "q": b["titre"],
                                   "qq": "Que raconte-t-elle ?", "r": b["h"]})
                    continue
                cible = derniere_dist or (cartes[-1] if cartes else None)
                assert cible, "exemple sans carte avant lui dans " + s["id"]
                cible["x"] = cible.get("x", "") + "<p><b>Exemple.</b> " + b["h"] + "</p>"
            elif t == "cit":
                auteur = b["ref"].split(",")[0]
                idee = re.sub(r"\s*:\s*" + re.escape(auteur) + "$", "", s["titre"])
                k = LEIBNIZ if auteur == "Leibniz" else None
                cartes.append(citation(b["h"], b["ref"], auteur, idee, k))
            elif t == "textes":
                for tid in b["ids"]:
                    tx = textes[tid]
                    if tid in EXTRAITS:
                        e = EXTRAITS[tid]
                        assert any(e in nu(p) for p in tx["texte"]), "extrait absent du texte " + tid
                        cartes.append(citation(e, tx["auteur"] + ", " + tx["oeuvre"] + ", " + tx["ref"], tx["auteur"], s["titre"]))
        for sid, k, q, qq, r, pts in RAISONNEMENTS:
            if sid == s["id"]:
                for x in pts:
                    assert x in tout, "phrase absente du cours public : " + x[:60]
                cartes.append({"k": cle(k), "t": "Raisonnement", "q": q, "qq": qq, "r": r, "pts": pts})
        groupes.append([s["id"], cartes])

    # les textes étudiés : l'œuvre et son auteur, le vocabulaire, les mouvements du texte
    cartes = []
    for tx in CP["textes"]:
        cartes.append({"k": cle("cours|texte|" + tx["id"]), "t": "Texte étudié",
                       "q": "<i>" + esc(tx["oeuvre"]) + "</i>, " + esc(tx["ref"]), "qq": "De quel auteur ?",
                       "r": esc(tx["auteur"]), "rc": tx["auteur"], "qc": tx["oeuvre"], "g": "auteur"})
    for tx in CP["textes"]:
        for mot, sens in tx.get("vocab", []):
            cartes.append({"k": cle("cours|voc|" + mot), "t": "Vocabulaire", "q": mot, "qq": "Que veut dire ce mot ?",
                           "r": sens[:1].upper() + sens[1:], "rc": sens, "g": "definition", "inv": True,
                           "qqi": "Quel mot ?", "qc": mot,
                           "x": '<p class="pq-src">' + esc(tx["auteur"]) + ", " + esc(tx["oeuvre"]) + "</p>"})
        if tx.get("decoupage"):
            cartes.append({"k": cle("cours|mouv|" + tx["id"]), "t": "Les mouvements du texte",
                           "q": esc(tx["auteur"]) + ", <i>" + esc(tx["oeuvre"]) + "</i>", "qq": "Quels sont les mouvements du texte ?",
                           "r": "%d mouvements :" % len(tx["decoupage"]),
                           "pts": ["<b>" + esc(a) + "</b> " + esc(b) for a, b in tx["decoupage"]]})
    groupes.append(["textes", cartes])

    for g in groupes:
        for c in g[1]:
            c["_public"] = True
    # anciennes cartes du cours sans équivalent : réservées, dans la section voisine
    place = {g[0]: g[1] for g in groupes}
    for c in anciennes:
        if c["k"] in prises:
            continue
        place[PLACE_ANCIENNE.get(c["k"], ch["sections"][-1]["id"])].append(c)
    titres = dict(noms_sec, textes="Les textes étudiés")
    return {"id": "cours", "titre": "Le cours · " + ch["n"] + ". " + ch["titre"], "court": "Le cours : " + ch["titre"].lower(),
            "paquets": paquets([(titres[sid], cartes) for sid, cartes in groupes])}


def extraire(html):
    D = lire(html)
    NOT = {n["id"]: n for n in D["NOTIONS"]}
    ORDRE = [n["id"] for n in D["NOTIONS"]]
    AUT = {a["id"]: a for a in D["AUTEURS"]}
    # nom (complet ou dernier mot) -> auteur
    par_nom = {}
    for a in D["AUTEURS"]:
        par_nom[sans_acc(a["nom"])] = a
        par_nom.setdefault(sans_acc(a["nom"].split()[-1]), a)
    par_nom["mill"] = AUT["mill"]

    def auteur_de(nom):
        return par_nom.get(sans_acc(nom)) or par_nom.get(sans_acc(nom.split()[-1]))

    unites = []
    anciennes_cours = []   # cartes de l'ancienne couche « Le cours » (CHAPITRES), reprises par cours_public()

    # ------------------------------------------------------------ le cours
    for ch in D["CHAPITRES"]:
        groupes = []
        for p in ch["parties"]:
            if not p.get("ouverte"):
                continue   # partie « à venir » : aucune carte
            for s in p.get("sections", []):
                cartes = []
                for m in s.get("maillons", []):
                    paire = m["g"] + " / " + m["d"]
                    x = []
                    if m.get("ex"):
                        x.append("<p><b>Exemple.</b> " + m["ex"] + (" " + m["exSuite"] if m.get("exSuite") else "") + "</p>")
                    if m.get("ex2"):
                        x.append("<p><b>Exemple.</b> " + m["ex2"] + (" " + m["ex2Suite"] if m.get("ex2Suite") else "") + "</p>")
                    if m.get("liste") and m.get("listeT") and len(m["liste"]) < 3:
                        x.append("<p><b>" + m["listeT"] + ".</b></p><ul>" + "".join("<li>" + i + "</li>" for i in m["liste"]) + "</ul>")
                    if m.get("verif"):
                        x.append('<p class="pq-discute"><b>Point discuté.</b> ' + m["verif"] + "</p>")
                    if m.get("trans"):
                        x.append('<p class="pq-trans"><b>Transition.</b> <i>' + m["trans"] + "</i></p>")
                    r = "<b>" + m["g"] + "</b> : " + m["gd"] + ".<br><b>" + m["d"] + "</b> : " + m["dd"] + "."
                    rc = m["gd"] + " / " + m["dd"]
                    c = {"k": "cours|" + paire, "t": "Distinction du cours", "q": paire,
                         "qq": "Quelle différence entre les deux termes ?", "r": r, "x": "".join(x),
                         "g": "distinction", "inv": True, "qqi": "Quelle distinction ?", "qc": paire}
                    if len(rc) <= 110:
                        c["rc"] = rc
                    cartes.append(c)
                    if m.get("liste") and len(m["liste"]) >= 3:
                        pts = m["liste"]
                        cartes.append({"k": "cours|liste|" + m["listeT"], "t": "À savoir énumérer", "q": m["listeT"],
                                       "qq": "Lesquels ? Donne un exemple de chacun.",
                                       "r": "%d familles d'obstacles à la liberté :" % len(pts) if "détermin" in m["listeT"] else m["listeT"] + " :",
                                       "pts": pts})
                    if m.get("cit") and m.get("citRef"):
                        a = AUT.get(m.get("aut")) or auteur_de(m["citRef"].split(",")[0])
                        cartes.append({"k": "cit|" + cle_texte(m["cit"])[:80], "t": "Citation",
                                       "q": '<span class="pq-idee">La question de la liberté de la volonté</span>',
                                       "qq": "Qui l'a dit, et avec quels mots ?", "cit": m["cit"],
                                       "r": a["nom"], "rc": a["nom"],
                                       "x": '<p class="pq-src">' + esc(m["citRef"]) + "</p>", "g": "auteur"})
                if s.get("prose"):
                    pts = []
                    for b in s["prose"]:
                        ph = phrases(nu(b["p"]))
                        pts.append("<b>" + b["t"] + ".</b> " + esc(ph[0]))
                    cartes.append({"k": "cours|prose|" + s["nom"], "t": "Explication du cours",
                                   "q": s["nom"], "qq": "Explique le raisonnement, étape par étape.",
                                   "r": esc(nu(s.get("chapo", ""))), "pts": pts})
                groupes.append((s["n"] + " " + s["nom"], cartes))
        for _, cartes in groupes:
            anciennes_cours.extend(cartes)
    unites.append(cours_public(D["COURS_PUBLIC"], anciennes_cours))

    # ------------------------------------------------------------ repères
    reperes_cles = set()

    def termes(p):
        return frozenset(sans_acc(t).strip() for t in re.split(r"\s*/\s*", re.sub(r"\(.*?\)", "", p)))

    dist_par = {termes(x["p"]): x for x in D["DISTINCTIONS"]}
    cartes_rep = []
    for r in D["REPERES"]:
        reperes_cles.add(termes(r["p"]))
        dx = dist_par.get(termes(r["p"]))
        x = ""
        if dx:
            x = "<p>" + dx["usage"] + "</p><p><b>Exemple.</b> " + dx["ex"] + "</p>"
        c = {"k": "rep|" + r["p"], "t": "Repère", "q": r["p"], "qq": "Quelle différence ?", "r": r["d"],
             "g": "repere", "inv": True, "qqi": "Quel repère ?", "qc": r["p"]}
        if x:
            c["x"] = x
        if len(r["d"]) <= 110:
            c["rc"] = r["d"]
        cartes_rep.append(c)
    cartes_rep.sort(key=lambda c: sans_acc(c["q"]))
    rep_unite = {"id": "reperes", "titre": "Les repères du programme", "court": "Les repères",
                 "paquets": decouper(cartes_rep, "Repères"),
                 "ancre": '.inner > input.srch[placeholder^="Filtrer les rep"]', "lien": "Apprendre les repères par cœur"}
    for p in rep_unite["paquets"]:   # titres : « De Absolu à Concret »
        p["titre"] = "De « " + p["cartes"][0]["q"].split(" / ")[0] + " » à « " + p["cartes"][-1]["q"].split(" / ")[0] + " »"

    # ------------------------------------------------------------ citations
    cits = {}   # empreinte -> carte en construction
    ordre_cle = []

    def ajouter(texte, src, auteur, expl, gloss, notion, litteral, vient):
        h = cle_texte(texte)
        if h in ECARTEES or not h:
            return
        if h in cits:
            c = cits[h]
            c["litteral"] = c["litteral"] and litteral
            if gloss and not c["gloss_cit"]:
                c["gloss"], c["gloss_cit"] = gloss, True
            if notion and not c["notion_cit"]:
                c["notion"], c["notion_cit"] = notion, True
            if len(src) > len(c["src"]):
                c["src"] = src
            return
        cits[h] = {"texte": texte, "src": src, "auteur": auteur, "expl": expl, "gloss": gloss, "gloss_cit": vient == "cit",
                   "notion": notion, "notion_cit": vient == "cit", "litteral": litteral, "h": h}
        ordre_cle.append(h)

    for c in D["CITATIONS"]:
        if sans_acc(c["auteur"]).startswith(("tradition", "attribution incertaine")):
            continue   # proverbes, formules sans auteur ou d'attribution incertaine
        a = auteur_de(c["auteur"])
        nom = a["nom"] if a else c["auteur"]
        litt = c.get("litt", True) is not False and not non_litt(c["src"])
        sens = re.search(r"<b>Le sens précis\.</b>\s*(.*?)(?:<br><br>|$)", c["approf"], re.S)
        ajouter(c["t"], c["src"], nom, sens.group(1).strip() if sens else "", c["breve"], next((x for x in c["notions"] if x in NOT), None),
                litt, "cit")
    for a in D["AUTEURS"]:
        for c in a["citations"]:
            litt = c.get("litt", True) is not False and not non_litt(c["src"])
            src = c["src"] if sans_acc(a["nom"].split()[-1]) in sans_acc(c["src"]) else a["nom"] + ", " + c["src"]
            ajouter(c["t"], src, a["nom"], c["expl"], None, None, litt, "aut")
            cc = cits.get(cle_texte(c["t"]))
            if cc and cc["auteur"] == a["nom"]:
                cc["expl"] = c["expl"]   # l'explication de la page de l'auteur, plus complète

    # carte de chaque citation
    cartes_cit = {n: [] for n in ORDRE}
    deja_cours = {k["k"] for u in unites for p in u["paquets"] for k in p["cartes"]}
    for h in ordre_cle:
        c = cits[h]
        k = "cit|" + h[:80]
        if k in deja_cours:
            continue
        a = auteur_de(c["auteur"])
        nom = c["auteur"]
        nom_bas = sans_acc(nom.split()[-1])
        # idée de la citation, sans le nom de l'auteur (sinon le QCM donne la réponse)
        gloss = c["gloss"] or (phrases(nu(c["expl"]))[0] if c["expl"] else "")
        gloss = re.sub(r"^(Pour|Selon|Chez|D'après)\s+[^,]{2,40},\s*", "", gloss)
        gloss = gloss[:1].upper() + gloss[1:]
        if nom_bas in sans_acc(gloss):
            gloss = re.sub(re.escape(nom.split()[-1]), "l'auteur", gloss)
            gloss = gloss[:1].upper() + gloss[1:]
        forcee = next((v for t, v in NOTION_FORCEE.items() if c["texte"].startswith(t)), None)
        if forcee:
            c["notion"] = forcee
        if not c["notion"]:
            c["notion"] = notion_de(c["texte"], c["expl"], a["notions"] if a else [], ORDRE)
            if os.environ.get("PHILO_DEBUG"):
                print("NOTION", c["notion"], "|", nom, "|", c["texte"][:70], "|", a["notions"] if a else "")
        concept = h in CONCEPTS
        litteral = c["litteral"] and not concept
        x = '<p class="pq-src">' + esc(c["src"]) + "</p>"
        if not litteral and not concept:
            x += '<p class="pq-para">≈ Reformulation, pas une citation littérale : à introduire par « selon l\'idée de ' + esc(nom) + " »."
            x += "</p>"
        expl = c["expl"] if c["gloss_cit"] or not c["expl"] else " ".join(phrases(nu(c["expl"]))[1:])
        if c["gloss_cit"] and c["expl"] and c["expl"] != c["gloss"]:
            expl = c["expl"]
        if expl:
            x += "<p>" + expl + "</p>"
        if litteral:
            carte = {"k": k, "t": "Citation", "q": '<span class="pq-idee">' + esc(gloss) + "</span>",
                     "qq": "Qui l'a dit, et avec quels mots ?", "cit": c["texte"], "r": esc(nom), "x": x,
                     "g": "auteur", "rc": nom}
            if len(c["texte"]) <= 110:
                carte["qc"] = "« " + c["texte"] + " »"
        else:
            carte = {"k": "idee|" + h[:80], "t": "Concept" if concept else "Idée d'auteur",
                     "q": ('<span class="pq-concept">' if concept else '<span class="pq-formule">') + esc(c["texte"].rstrip(".")) + "</span>",
                     "qq": "De quel auteur ?", "r": esc(nom), "x": x + ("<p>" + esc(gloss) + "</p>" if c["gloss_cit"] and gloss else ""),
                     "g": "auteur", "rc": nom}
            if len(c["texte"]) <= 110:
                carte["qc"] = c["texte"].rstrip(".")
        carte["_date"] = annee(a["dates"]) if a else 9999
        carte["_nom"] = nom
        cartes_cit[c["notion"]].append(carte)

    # ------------------------------------------------------------ notions
    # icône propre à chaque notion : sert à reconnaître sa page (le lien se pose dans la dernière définition,
    # que React réécrit quand on change de notion : le lien d'une autre notion ne reste jamais affiché)
    icones = D["ICONES"]
    unites_notions = []
    for n in D["NOTIONS"]:
        if not n.get("done"):
            continue
        groupe = []
        groupe.append({"k": "def|" + n["id"], "t": "Définition", "q": n["nom"], "qq": "Quels sont les sens du mot ?",
                       "r": "%d sens à distinguer :" % len(n["def"]) if len(n["def"]) > 1 else "Définition :",
                       "pts": n["def"], "x": "<p>" + n["lead"] + "</p>"})
        fiche = {f["k"]: f["v"] for f in n.get("fiche", [])}
        if fiche.get("Auteurs clés"):
            items, prof, cur = [], 0, ""
            for ch_ in fiche["Auteurs clés"].rstrip(". "):
                prof += ch_ == "("
                prof -= ch_ == ")"
                if ch_ == "," and prof == 0:
                    items.append(cur.strip()); cur = ""
                else:
                    cur += ch_
            items.append(cur.strip())
            items = [i[:1].upper() + i[1:] for i in items if i]
            if len(items) >= 2:
                groupe.append({"k": "cles|" + n["id"], "t": "Auteurs clés", "q": n["nom"] + " : les auteurs clés",
                               "qq": "Qui citer, et pour quelle idée ?", "r": "%d auteurs et leur idée :" % len(items),
                               "pts": [esc(i) for i in items]})
        for dd in n.get("dists", []):
            if termes(dd["k"]) in reperes_cles:
                continue   # déjà dans « Les repères du programme »
            c = {"k": "dist|" + n["id"] + "|" + dd["k"], "t": "Distinction", "q": dd["k"], "qq": "Quelle différence ?",
                 "r": dd["v"], "g": "distinction", "inv": True, "qqi": "Quelle distinction ?", "qc": dd["k"]}
            if dd.get("approf"):
                c["x"] = "<p>" + dd["approf"] + "</p>"
            if len(dd["v"]) <= 110:
                c["rc"] = dd["v"]
            groupe.append(c)
        cits_n = sorted(cartes_cit[n["id"]], key=lambda c: (c["_date"], sans_acc(c["_nom"])))
        for c in cits_n:
            c.pop("_date"); c.pop("_nom")
        pq = decouper(groupe, "Définir " + n["nom"].lower())
        if len(pq) == 1:
            pq[0]["titre"] = "Définir et distinguer"
        for p in decouper(cits_n, "Citations"):
            noms = []
            for c in p["cartes"]:
                if nu(c["r"]) not in noms:
                    noms.append(nu(c["r"]))
            p["titre"] = "Citations : " + (", ".join(noms) if len(noms) <= 3 else noms[0] + " … " + noms[-1])
            pq.append(p)
        ic = icones.get(n["id"], "")
        frag = None
        for i in range(120, len(ic) - 24, 37):
            f = ic[i:i + 24]
            if re.fullmatch(r"[A-Za-z0-9]+", f) and all(f not in v for kk, v in icones.items() if kk != n["id"]):
                frag = f
                break
        u = {"id": n["id"], "titre": n["n"] + " · " + n["nom"], "court": n["nom"], "paquets": pq}
        if frag:
            u["ancre"] = '.inner:has(> .notion-bgicon img[src*="' + frag + '"]) > .defbox > p:last-of-type'
            u["lien"] = "Apprendre cette notion par cœur"
        unites_notions.append(u)
    unites += unites_notions
    unites.append(rep_unite)

    # ------------------------------------------------------------ auteurs
    noms_per = {"ANT": "Antiquité et Moyen Âge", "MOD": "Période moderne", "CON": "Période contemporaine"}
    for per in ("ANT", "MOD", "CON"):
        cartes = []
        for a in sorted((a for a in D["AUTEURS"] if a["periode"] == per), key=lambda a: annee(a["dates"])):
            oeuv = [o["titre"] for o in a.get("oeuvres", []) if not o["titre"].startswith("(")]
            x = ("<p><b>Œuvres.</b> " + esc(", ".join(oeuv)) + "</p>") if oeuv else ""
            c = {"k": "aut|" + a["id"], "t": "Auteur",
                 "q": '<span class="pq-nom">' + esc(a["nom"]) + '</span><span class="pq-dates">' + esc(a["dates"]) + " · " + esc(a["courant"]) + "</span>",
                 "qq": "Quelle est sa thèse ?", "date": annee(a["dates"]), "dl": a["dates"], "ev": a["nom"]}
            th = a.get("theses") or []
            if len(th) >= 2:
                c["r"] = esc(a["courant"]) + " : " + esc(a["predilection"])
                c["pts"] = ["<b>" + esc(t["sujet"]) + ".</b> " + esc(phrases(t["texte"])[0]) for t in th]
                c["x"] = "<p>" + a["these"] + "</p>" + x
            else:
                c["r"] = a["these"]
                if x:
                    c["x"] = x
            cartes.append(c)
        pq = decouper(cartes, "Auteurs")
        for p in pq:
            p["titre"] = "De " + p["cartes"][0]["ev"] + " à " + p["cartes"][-1]["ev"]
        u = {"id": "auteurs-" + per.lower(), "titre": "Les auteurs · " + noms_per[per], "court": "Auteurs · " + noms_per[per], "paquets": pq}
        if per == "ANT":
            u["ancre"] = '.inner > input.srch[placeholder^="Chercher un auteur"]'
            u["lien"] = "Apprendre les auteurs par cœur"
        unites.append(u)

    # ------------------------------------------------------------ vocabulaire
    cartes = []
    vus = {}
    for g in D["GLOSSAIRE"]:
        c = {"k": "glo|" + g["t"], "t": "Vocabulaire", "q": g["t"], "qq": "Que veut dire ce mot ?", "r": g["d"], "g": "vocabulaire"}
        vus[sans_acc(g["t"])] = c
        cartes.append(c)
    faux = []
    for v in D["VOCABULAIRE"]:
        sens = v["vrai"][:1].upper() + v["vrai"][1:]
        piege = '<p class="pq-faux"><b>Contresens.</b> ' + v["faux"][:1].upper() + v["faux"][1:] + "</p>"
        if sans_acc(v["m"]) in vus:
            vus[sans_acc(v["m"])]["x"] = piege
            continue
        faux.append({"k": "voc|" + v["m"], "t": "Faux-ami", "q": v["m"], "qq": "Quel est son sens en philosophie ?",
                     "r": sens, "x": piege, "g": "vocabulaire"})
    unites.append({"id": "vocabulaire", "titre": "Le vocabulaire philosophique", "court": "Le vocabulaire",
                   "paquets": paquets([("Le glossaire", cartes), ("Les faux-amis", faux)]),
                   "ancre": '.inner > input.srch[placeholder^="Chercher un terme"]', "lien": "Apprendre le vocabulaire par cœur"})

    # sans l'espace réservé, seul le cours public est montré (philo/index.html, PHILO_VITRINE) : toute carte
    # qui n'en vient pas est réservée (rs), retirée par le moteur sans hub-reserve ; clés inchangées
    for u in unites:
        for p in u["paquets"]:
            for c in p["cartes"]:
                if not c.pop("_public", False):
                    c["rs"] = 1
    css = ""
    liens = [{"ancre": ".inner > .vc-plan", "unite": "cours", "texte": "Apprendre ce chapitre par cœur"},
             {"ancre": ".inner > .chap-cross", "unite": "cours", "texte": "Apprendre ce chapitre par cœur"}]
    return {"nom": NOM, "css": css, "unites": unites, "liens": liens}
