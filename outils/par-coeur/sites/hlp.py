"""Cartes « Par cœur » de la HLP, tirées de hlp/index.html (« Ex libris »).

hlp/index.html est généré par outils/specialites/hlp/build.py ; ses données (entrées du programme, frise,
tableau des notions, citations de « Qui a écrit ? ») forment le premier script de la page. hlp-lire.js
l'évalue seul dans un bac à sable node et rend les constantes en JSON : rien n'est pris ailleurs que dans
la page publiée. On transforme, on n'invente rien.

Une unité par entrée du programme (six), dans l'ordre du site, en six familles de cartes :
- « L'essentiel » : les cinq lignes de l'essentiel (points clés), avec le problème en une phrase ;
- « Les notions » : le terme -> sa définition (posée à l'envers quand la définition ne contient pas le terme),
  avec la distinction et les auteurs du tableau des notions quand il en parle ; les notions du tableau des
  notions qui ne figurent pas dans l'entrée y sont ajoutées ;
- « Les auteurs » : l'auteur -> ce qu'il faut en retenir (fiche « À retenir », « Thèses et auteurs ») ;
  une thèse qui n'est qu'une citation déjà apprise en carte n'est pas répétée ;
- « Les citations » : cartes mémoire « Qui l'a écrit ? » de l'entrée, « Trois citations à savoir par cœur »
  et citations du jeu « Qui a écrit ? » qui s'y rattachent (fusionnées par le texte) : l'œuvre et l'idée ->
  l'auteur, et la citation à trous ; une citation trop courte pour des trous devient « citation -> auteur » ;
- « Les textes clés » : l'œuvre d'un texte étudié -> son auteur ;
- « Les repères » : l'œuvre ou l'événement -> sa date (exercice « remettre dans l'ordre »), complétés par
  les cartes « Date » et « Œuvre » du site qui ne doublent pas un repère.
Puis deux unités transversales : « La frise » (les cinq périodes et les repères d'histoire) et
« Qui a écrit ? » (les citations du jeu qui ne se rattachent à aucune entrée).

Contrôle : chaque citation retenue (morceaux séparés par […]) doit se lire mot pour mot dans la page.
"""
import json, os, re, subprocess, unicodedata
from commun import paquets, decouper

NOM = "HLP"
SOURCE = "hlp/index.html"
ICI = os.path.dirname(os.path.abspath(__file__))

CONFIG = {
    "couleurs": {
        # le site appelle ses couleurs --fond, --encre, --encre2, comme le moteur : elles passent par des alias
        # posés sur :root (css_hote), sinon var(--encre) se citerait lui-même dans le calque
        "fond": "var(--surface, #f7efdd)", "fond2": "var(--pq-hlp-fond, #f1e7d0)",
        "encre": "var(--pq-hlp-encre, #2b1c11)", "encre2": "var(--pq-hlp-encre2, #6a5440)", "trait": "var(--filet2, #b99e6c)",
        "acc": "var(--cuivre, #9c2a1b)", "acc-fonce": "var(--cuivre, #9c2a1b)", "sur-acc": "var(--surface, #f7efdd)",
        "vert": "var(--pq-vert, #4a6a25)", "rouge": "var(--cuivre2, #b8432e)",
    },
    "polices": {"texte": "var(--serif, 'Exlibris Texte', Georgia, serif)", "titre": "var(--titre, 'Exlibris Titrage', Georgia, serif)"},
    "bouton": {"avant": "#btn-cherche", "classe": "pq-hlp", "libelle": "Par cœur"},
    "css_hote": (
        # vert des bonnes réponses (le site n'en a pas) : lisible en clair comme « à la chandelle »
        ":root{--pq-hlp-fond:var(--fond);--pq-hlp-encre:var(--encre);--pq-hlp-encre2:var(--encre2);--pq-vert:#4a6a25}@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){--pq-vert:#a9c47f}}:root[data-theme=\"dark\"]{--pq-vert:#a9c47f}"
        # le bouton : une étiquette de reliure, petites capitales, filet double ; tient à 320 px
        ".pq-ouvrir.pq-hlp{display:inline-flex;align-items:center;gap:6px;flex:none;height:38px;padding:0 11px 0 9px;margin:0 2px;"
        "border:1px solid var(--filet2);border-radius:2px;background:var(--surface);color:var(--encre);cursor:pointer;"
        "box-shadow:inset 0 0 0 2px var(--surface),inset 0 0 0 3px color-mix(in srgb,var(--cuivre) 35%,transparent);"
        "font-family:var(--serif);font-variant:small-caps;text-transform:lowercase;letter-spacing:.08em;font-size:1rem;font-weight:500;line-height:1}"
        ".pq-ouvrir.pq-hlp svg{color:var(--cuivre)}"
        ".pq-ouvrir.pq-hlp:hover{border-color:var(--cuivre)}"
        ".pq-ouvrir.pq-hlp .pq-pastille{background:var(--cuivre);color:var(--surface);box-shadow:0 0 0 2px var(--fond);font-family:var(--serif);font-variant:normal;letter-spacing:0}"
        # téléphone : icônes de 40 puis 36 px, sous-titre de la marque masqué, libellé sans espacement ; sous 340 px, icône seule
        "@media (max-width:430px){.tete{gap:3px}.tete .ico{width:40px}.tete .marque small{display:none}"
        ".pq-ouvrir.pq-hlp{padding:0 8px;gap:5px;letter-spacing:.02em;font-size:.98rem}}"
        "@media (max-width:380px){.tete{padding-left:4px;padding-right:4px}.tete .ico{width:36px}.tete .marque{gap:6px}.tete .marque b{font-size:1.25rem}}"
        "@media (max-width:355px){.pq-ouvrir.pq-hlp{font-variant:normal;text-transform:none;letter-spacing:0;font-size:1.02rem;padding:0 7px}}"
        "@media (max-width:339px){.pq-ouvrir.pq-hlp span{display:none}.pq-ouvrir.pq-hlp{width:38px;padding:0;justify-content:center}}"
        # liens « Apprendre … par cœur » : un ex-libris (filet double, manicule rubriquée)
        ".pq-lien{margin:18px 0 20px;padding:12px 16px;border:1px solid var(--filet2);border-radius:2px;background:var(--surface);color:var(--encre);"
        "box-shadow:inset 0 0 0 3px var(--surface),inset 0 0 0 4px var(--filet);font-family:var(--titre);font-size:1.18rem;font-weight:400}"
        ".pq-lien:active{transform:none;box-shadow:inset 0 0 0 3px var(--surface),inset 0 0 0 4px var(--cuivre)}"
        ".pq-lien:hover{border-color:var(--cuivre)}"
        ".pq-lien .pq-i{width:40px;height:40px;border-radius:50%;background:transparent;color:var(--cuivre);border:1px solid var(--cuivre);"
        "box-shadow:inset 0 0 0 3px var(--surface),inset 0 0 0 4px color-mix(in srgb,var(--cuivre) 40%,transparent)}"
        ".pq-lien small{font-family:var(--serif);font-style:italic;font-size:.82em;color:var(--encre2);opacity:1;margin-top:2px}"
    ),
    "skin": "hlp",
}

COURT = {"e1": "Éducation", "e2": "Sensibilité", "e3": "Métamorphoses du moi", "e4": "Création",
         "e5": "Histoire et violence", "e6": "L'humain et ses limites"}


# ----------------------------------------------------------------------------------------------
# lecture

def lire(html):
    r = subprocess.run(["node", os.path.join(ICI, "hlp-lire.js")], input=html, capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, "hlp-lire.js : " + r.stderr[-800:]
    return json.loads(r.stdout)


# ----------------------------------------------------------------------------------------------
# outils de texte

def sans_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def nu(s):
    """Texte sans balises, espaces réduits."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def cle(s):
    """Empreinte d'un texte (casse, accents, ponctuation, balises ignorés)."""
    return re.sub(r"[^a-z0-9]+", "", sans_acc(nu(s)).replace("œ", "oe"))


def court(s, n=110):
    return s if len(nu(s)) <= n else None


def norm_page(s):
    """Texte comparable pour le contrôle des citations : apostrophes et espaces unifiées."""
    s = s.replace("\\'", "'").replace('\\"', '"').replace("&nbsp;", " ")
    s = s.replace("'", "’").replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", s)


def annee(d):
    """Année de tri d'une date du site : « 1791-1792 » -> 1791, « vers 390 av. J.-C. » -> -390."""
    m = re.search(r"(\d{3,4})", d)
    if not m:
        return None
    n = int(m.group(1))
    return -n if "av." in d else n


def date_tri(d):
    """Nombre AAAA.MMJJ (jour et mois quand le texte les donne) pour l'exercice « remettre dans l'ordre »."""
    y = annee(d)
    if y is None:
        return None
    mois = {"janvier": 1, "février": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "août": 8,
            "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12}
    m = re.search(r"(\d{1,2})(?:er)? (" + "|".join(mois) + r") " + str(abs(y)), d)
    if m:
        return round(y + mois[m.group(2)] / 100 + int(m.group(1)) / 10000, 4)
    return y


# ----------------------------------------------------------------------------------------------
# citations

def interieur(t):
    """Une citation du site, écrite « … » ou avec une amorce : (amorce, texte entre guillemets).
    Sans guillemets autour du tout, l'amorce est ce qui précède le premier « (ex. « L'état de paix « a donc… » »)."""
    t = nu(t).strip()
    if t.startswith("«") and t.endswith("»") and t.count("«") == 1:
        return "", t[1:-1].strip()
    m = re.match(r"^(.*?)«\s*(.+?)\s*»\s*\.?$", t)
    if m and m.group(1).strip():
        return m.group(1).strip().rstrip(",").strip(), m.group(2).strip()
    if t.startswith("«"):
        return "", re.sub(r"^«\s*|\s*»$", "", t)
    return "", t


def segments(cit):
    return [s.strip(" ,;") for s in re.split(r"\[…\]|\[\.\.\.\]", cit) if s.strip(" ,;")]


def auteur_oeuvre(v):
    """« Rousseau, <i>Émile</i>, livre I (1762). » -> ("Rousseau", "<i>Émile</i>, livre I (1762)", reste)."""
    v = v.strip()
    tete, reste = (v.split(" ; ", 1) + [""])[:2]
    m = re.match(r"^([^,<(]+?)\s*,\s*(.+)$", tete)
    if not m:
        return tete.rstrip("."), "", reste
    return m.group(1).strip(), m.group(2).strip().rstrip("."), reste.strip().rstrip(".")


# noms des auteurs ramenés à une forme unique (le jeu « Qui a écrit ? » donne le nom court)
NOMS = {"Simone de Beauvoir": "Beauvoir", "Émile Durkheim": "Durkheim", "Hans Jonas": "Jonas",
        "Jules Ferry": "Ferry", "Jules Vallès": "Vallès", "Saint Augustin": "Augustin",
        "Simone Weil": "Simone Weil"}


def nom(a):
    a = re.sub(r"\s+", " ", nu(a)).strip()
    return NOMS.get(a, a)


# ----------------------------------------------------------------------------------------------
# « À retenir » de l'entrée

def sections_retenir(html):
    out = {}
    for s in re.findall(r"<section>(.*?)</section>", html, re.S):
        h = nu(re.search(r"<h3>(.*?)</h3>", s, re.S).group(1))
        out[h] = s
    return out


def lis(s):
    return [l.strip() for l in re.findall(r"<li>(.*?)</li>", s, re.S)]


DATE_SEULE = re.compile(r"^[\s,;.]*(\((?:[^()]*\d{4}[^()]*)\))?[\s,;.]*$")


def theses(li):
    """Une ligne « Thèses et auteurs » -> [(noms, date, ce qu'il faut retenir)].
    Coupée aux phrases qui commencent par un nom en gras ; dans une phrase, les noms qui se suivent
    (« <b>Levi</b>, <b>Antelme</b>… : ») partagent ce qui suit ; un nom suivi seulement d'une date et d'un
    point-virgule (« <b>Dada</b> (1916) ; ») n'a rien à retenir de plus que son repère : il est laissé."""
    out = []
    for phrase in re.split(r"(?<=\.)\s+(?=<b>)", li):
        if "<b>" not in phrase:
            m = re.match(r"^(.{3,40}?) : (.+)$", phrase)
            if m:
                out.append(([nu(m.group(1))], "", m.group(2).strip()))
            continue
        morceaux = re.split(r"<b>(.*?)</b>", phrase)   # [avant, nom1, après1, nom2, après2, …]
        noms, dates = [], []
        for i in range(1, len(morceaux), 2):
            n, apres = nu(morceaux[i]), morceaux[i + 1]
            m = DATE_SEULE.match(apres)
            if m and apres.strip().startswith((",", "(")) and not apres.strip().endswith((";", ".")) and i + 2 < len(morceaux):
                noms.append(n + (" " + m.group(1) if m.group(1) else ""))
                continue
            if m and i + 2 < len(morceaux):   # « <b>Dada</b> (1916) ; » : rien d'autre que le repère
                noms, dates = [], []
                continue
            texte = apres.strip()
            d = ""
            md = re.match(r"^\(([^()]*\d{3,4}[^()]*)\)\s*", texte)
            if md and not noms:
                d, texte = md.group(1), texte[md.end():]
            elif md:
                n, texte = n + " (" + md.group(1) + ")", texte[md.end():]
            texte = re.sub(r"^[,:;]\s*", "", texte).strip()
            texte = re.sub(r"\s*[;.]\s*$", "", texte).strip()
            if nu(texte):
                out.append((noms + [n], d, texte))
            noms = []
    return out


# ----------------------------------------------------------------------------------------------

def extraire(html):
    D = lire(html)
    page = norm_page(html)

    def controle(cit):
        for s in segments(cit):
            assert norm_page(s) in page, "citation introuvable mot pour mot dans la page : %r" % s

    def termes(t):
        return frozenset(cle(x) for x in re.split(r"\s*[/:,]\s*", re.sub(r"\(.*?\)", "", nu(t))) if cle(x))

    def mots_t(t):
        return frozenset(m for m in re.findall(r"[a-z]{3,}", sans_acc(re.sub(r"\(.*?\)", "", nu(t)))) if m not in ("des", "les", "une"))

    notions_tab = {}
    for n in D["NOTIONS"]:
        notions_tab.setdefault(termes(n["n"]), n)

    # citations du jeu « Qui a écrit ? », par empreinte du texte
    qui = [{"c": q["c"], "a": nom(q["a"]), "o": q["o"], "d": q["d"], "e": q["e"], "h": cle(q["c"]), "pris": False} for q in D["QUI"]]

    def qui_de(h):
        for q in qui:
            if q["h"] and (q["h"] in h or h in q["h"]):
                return q
        return None

    # chaque citation du jeu est rangée dans l'entrée qui la donne déjà (cartes, « À retenir »), sinon dans
    # la première entrée dont le cours, les textes ou la fiche la contiennent
    def textes_entree(e):
        parts = [e["retenir"]] + [c["html"] for c in e["cours"]] + [t["extrait"] for t in e["textes"]] + \
                [x for sc in e["cartes"] for x in (sc["r"], sc["v"])]
        return cle(" ".join(parts))
    tout = {e["id"]: textes_entree(e) for e in D["ENTREES"]}
    def cits_entree(e):
        out = [cle(interieur(sc["r"])[1]) for sc in e["cartes"] if sc["t"] == "citation"]
        out += [cle(interieur(re.sub(r"\s*\([^()]*\)\s*$", "", l))[1]) for l in lis(sections_retenir(e["retenir"]).get("Trois citations à savoir par cœur", ""))]
        return [h for h in out if h]
    propres = {e["id"]: cits_entree(e) for e in D["ENTREES"]}
    for q in qui:
        q["entree"] = next((eid for eid, hs in propres.items() if q["h"] and any(h in q["h"] or q["h"] in h for h in hs)), None) or \
            next((eid for eid, t in tout.items() if q["h"] and q["h"] in t), None)

    deja_cit = {}      # empreinte -> carte, pour les citations rangées dans une entrée précédente
    unites, cartes_cit_glob = [], []
    stats = {}

    for e in D["ENTREES"]:
        eid = e["id"]
        R = sections_retenir(e["retenir"])
        groupes = []

        # ------------------------------------------------ l'essentiel
        pb = R.get("Le problème en une phrase", "")
        pb = re.sub(r"</?(?:section|p|h3)>|Le problème en une phrase", "", pb).strip()
        c = {"k": eid + "|essentiel", "t": "L'essentiel", "q": "L'essentiel : " + e["titre"][:1].lower() + e["titre"][1:],
             "qq": "Quelles sont les cinq idées à savoir redire ?", "r": "Le problème en une phrase : " + pb if pb else "Cinq idées :",
             "pts": e["essentiel"]}
        essentiel = c

        # ------------------------------------------------ notions
        courtes = {}
        for sc in e["cartes"]:
            if sc["t"] == "notion":
                courtes[termes(sc["r"])] = sc
        cartes_n, vus_t = [], set()
        for terme, defi in e["notions"]:
            tt = termes(terme)
            vus_t |= tt
            c = {"k": eid + "|notion|" + nu(terme), "t": "Notion", "q": terme,
                 "qq": "Quelle différence ?" if "/" in terme else "Que signifie ce mot ?", "r": defi, "g": "def"}
            # le terme ne doit pas se lire dans la définition pour poser la carte à l'envers
            mots = [m for m in re.findall(r"\w{4,}", sans_acc(re.sub(r"\(.*?\)", "", nu(terme))))]
            if mots and not any(m[:5] in sans_acc(nu(defi)) for m in mots):
                c["inv"] = True
                c["qqi"] = "Quelle notion ?"
            x = []
            tab = next((v for k_, v in notions_tab.items() if eid in v.get("e", []) and k_ and (k_ <= tt or tt <= k_)), None)
            if tab and nu(tab["dist"]):
                x.append("<p><b>Distinction.</b> " + tab["dist"] + "</p>")
            if tab and tab.get("a"):
                x.append("<p><b>Auteurs.</b> " + tab["a"] + "</p>")
            if tab:
                tab["_pris"] = True
            if x:
                c["x"] = "".join(x)
            if court(terme):
                c["qc"] = nu(terme)
            sc = next((v for k, v in courtes.items() if k and k <= tt), None)
            if sc and court(sc["v"]):
                c["rc"] = nu(sc["v"])
            elif court(defi):
                c["rc"] = nu(defi)
            cartes_n.append(c)
        # cartes mémoire du site sur une notion que la liste de l'entrée ne définit pas
        for k_, sc in courtes.items():
            if k_ <= vus_t or any(k_ <= termes(t) for t, _ in e["notions"]):
                continue
            if any(mots_t(t) <= mots_t(sc["r"]) or mots_t(sc["r"]) <= mots_t(t) for t, _ in e["notions"]):
                continue
            if any(len(k_ & termes(t)) and len(k_) == 1 for t, _ in e["notions"]):
                continue
            c = {"k": eid + "|notion|" + nu(sc["r"]), "t": "Notion", "q": sc["r"],
                 "qq": "Quelle différence ?" if "/" in sc["r"] else "Que signifie ce mot ?", "r": sc["v"], "g": "def"}
            if court(sc["r"]):
                c["qc"] = nu(sc["r"])
            if court(sc["v"]):
                c["rc"] = nu(sc["v"])
            cartes_n.append(c)
        groupes.append(("L'essentiel et les notions", [essentiel] + cartes_n))
        stats.setdefault(eid, {})["notions"] = len(cartes_n)

        # ------------------------------------------------ citations
        brutes = []   # (texte du site, auteur, œuvre, reste, idée)
        for sc in e["cartes"]:
            if sc["t"] == "citation":
                a, o, reste = auteur_oeuvre(sc["v"])
                brutes.append((sc["r"], nom(a), o, reste, "", True))
        for l in lis(R.get("Trois citations à savoir par cœur", "")):
            m = re.match(r"^(«.*»|.*»)\s*\(([^)]*)\)\s*$", l)
            assert m, "citation à savoir par cœur illisible : " + l
            a = nom(m.group(2).split(",")[0])
            brutes.append((m.group(1), a, "", "", "", False))
        for q in qui:
            if q["entree"] == eid and not q["pris"]:
                brutes.append(("« " + q["c"] + " »", q["a"], q["o"] + (", " + q["d"] if q["d"] else ""), "", q["e"], True))
        cartes_c = []
        for texte, a, o, reste, _, du_site in brutes:
            amorce, cit = interieur(texte)
            cit = re.sub(r"\s*:$", "", re.sub(r"^\[…\]\s*", "", cit).strip())
            h = cle(cit)
            q = qui_de(h)
            if q:
                q["pris"] = True
            # même citation déjà retenue (dans cette entrée ou une précédente) : on garde la plus longue
            meme = next((cc for hh, cc in deja_cit.items() if hh in h or h in hh), None)
            if meme:
                if len(h) > len(meme["_h"]) and meme["_e"] == eid:
                    meme["_long"] = (cit, amorce)
                if not meme.get("_o") and o:
                    meme["_o"], meme["_reste"] = o, reste
                continue
            if not o and q:
                o = q["o"] + (", " + q["d"] if q["d"] else "")
            if not o:   # l'œuvre d'un texte clé de l'entrée qui contient la citation
                t = next((t for t in e["textes"] if h and h in cle(t["extrait"])), None)
                if t:
                    an = re.search(r"\d{4}", t["ref"])
                    o = t["oeuvre"] + (" (" + an.group() + ")" if an else "")
            idee = q["e"] if q else ""
            if re.match(r"orthographe modernisée", idee, re.I):
                idee = ""
            carte = {"_h": h, "_e": eid, "_cit": cit, "_amorce": amorce, "_a": a, "_o": o,
                     "_reste": reste, "_idee": idee, "_coeur": not du_site}
            deja_cit[h] = carte
            cartes_c.append(carte)
        for l in lis(R.get("Trois citations à savoir par cœur", "")):
            h = cle(interieur(re.match(r"^(«.*»|.*»)", l).group(1))[1])
            for cc in cartes_c:
                if cc["_h"] in h or h in cc["_h"]:
                    cc["_coeur"] = True

        # ------------------------------------------------ auteurs et thèses
        cartes_t = []
        lignes = lis(R.get("Thèses et auteurs", "") or R.get("Repères et auteurs", ""))
        cits_h = [cc["_h"] for cc in deja_cit.values()]
        for li in lignes:
            for noms_, d, texte in theses(li):
                n = " · ".join(noms_)
                # une thèse qui n'est qu'une citation déjà en carte
                seul = nu(re.sub(r"\([^()]*\)", "", texte))
                cites = re.findall(r"«([^«»]+)»", seul)
                if cites and all(any(cle(c_) and cle(c_) in h for h in cits_h) for c_ in cites):
                    reste_t = re.sub(r"«[^«»]+»", "", seul)
                    if not re.search(r"[A-Za-zÀ-ÿ]{3,}", reste_t):
                        continue
                c = {"k": eid + "|auteur|" + n, "t": "Auteur", "q": '<span class="pq-nom">' + n + "</span>" + ('<span class="pq-date">' + d + "</span>" if d else ""),
                     "qq": "Que faut-il en retenir ?", "r": texte[:1].upper() + texte[1:], "g": "these" if len(noms_) == 1 else "theses"}
                if court(texte):
                    c["rc"] = nu(c["r"])
                c["qc"] = n
                cartes_t.append(c)
        groupes.append(("Les auteurs", cartes_t))

        # cartes de citation (après les thèses, qui consultent la liste)
        cartes_c2 = []
        for cc in cartes_c:
            cit, amorce = cc.get("_long") or (cc["_cit"], cc["_amorce"])
            controle(cit)
            a, o = cc["_a"], cc["_o"]
            x = ""
            if o:
                x += '<p class="pq-src">' + a + ", " + o + "</p>"
            if cc["_reste"]:
                x += "<p>" + cc["_reste"][:1].upper() + cc["_reste"][1:] + ".</p>"
            if cc["_idee"]:
                x += "<p>" + cc["_idee"] + "</p>"
            k = "cit|" + cc["_h"][:80]
            mots = len(re.findall(r"\w+", cit))
            t = "Citation à savoir par cœur" if cc["_coeur"] else "Citation"
            if mots >= 6:
                q = ""
                if amorce:
                    q += '<span class="pq-idee">' + amorce + " « … »</span>"
                elif cc["_idee"]:
                    q += '<span class="pq-idee">' + cc["_idee"] + "</span>"
                o_q = re.sub(r"\s*\((?![^()]*\d)[^()]*\)", "", o).strip()   # « (orthographe modernisée) » : dans le détail seulement
                q += '<span class="pq-oeuvre">' + (o_q or "Citation") + "</span>"
                carte = {"k": k, "t": t, "q": q, "qq": "Qui l'a écrit — et avec quels mots ?", "cit": cit, "r": a, "rc": a, "g": "auteur"}
                if x:
                    carte["x"] = x
                cq = ("« " + cit + " »") if not amorce else amorce + " « " + cit + " »"
                if len(cq) <= 110:
                    carte["qc"] = cq
            else:
                cq = ("« " + cit + " »") if not amorce else amorce + " « " + cit + " »"
                carte = {"k": k, "t": t, "q": '<span class="pq-citq">' + cq + "</span>", "qq": "Qui l'a écrit ?", "r": a, "rc": a, "g": "auteur"}
                if x:
                    carte["x"] = x
                if len(cq) <= 110:
                    carte["qc"] = cq
            cartes_c2.append(carte)
        groupes.append(("Les citations", cartes_c2))

        # ------------------------------------------------ textes clés
        cartes_x = []
        for t in e["textes"]:
            c = {"k": eid + "|texte|" + t["id"], "t": "Texte clé",
                 "q": '<span class="pq-oeuvre">' + t["oeuvre"] + '</span><span class="pq-ref">' + t["ref"] + "</span>",
                 "qq": "Qui l'a écrit ?", "r": nom(t["auteur"]), "rc": nom(t["auteur"]), "g": "auteur",
                 "x": "<p>" + t["contexte"] + "</p>"}
            if court(t["oeuvre"]):
                c["qc"] = nu(t["oeuvre"])
            cartes_x.append(c)
        groupes.append(("Les textes clés", cartes_x))

        # ------------------------------------------------ repères
        cartes_r = []
        rep_txt = []
        for d, texte in e["reperes"]:
            y = date_tri(d)
            ev = re.sub(r"\s*\(.*?\)|\s*:.*$", "", nu(texte)).rstrip(". ")
            c = {"k": eid + "|rep|" + d + "|" + nu(texte)[:50], "t": "Repère", "q": texte.rstrip("."), "qq": "Quand ?", "r": d, "g": "date"}
            if y is not None:
                c["date"], c["dl"], c["ev"] = y, d, (ev if len(ev) <= 70 else ev[:67].rsplit(" ", 1)[0] + "…")
            cartes_r.append(c)
            rep_txt.append((d, sans_acc(nu(texte))))
        for sc in e["cartes"]:
            if sc["t"] != "date":
                continue
            ys = re.findall(r"\d{4}", nu(sc["v"]))
            titre = sans_acc(nu(sc["r"]))
            mots = [m for m in re.findall(r"\w{5,}", titre)]
            dup = any(any(y in d or y in tx for y in ys) and sum(m in tx for m in mots) >= max(1, len(mots) // 2) for d, tx in rep_txt)
            if dup:
                continue
            c = {"k": eid + "|date|" + nu(sc["r"]), "t": sc["cat"], "q": sc["r"],
                 "qq": "Quand ?" if sc["cat"] == "Date" else "Qui, et quand ?", "r": sc["v"], "g": "date-oeuvre"}
            y = date_tri(nu(sc["v"]))
            if y is not None:
                c["date"], c["dl"], c["ev"] = y, re.search(r"\d{4}", sc["v"]).group(), nu(sc["r"])[:70]
            cartes_r.append(c)
        cartes_r.sort(key=lambda c: c.get("date", 9999))
        groupes.append(("Les repères", cartes_r))

        pq = paquets(groupes)
        unites.append({"id": eid, "titre": "Semestre %d · entrée %s · %s" % (e.get("sem") or 1, e["num"], e["titre"]), "court": COURT.get(eid, e["titre"]),
                       "paquets": pq, "ancre": '.entre:has(#' + eid + '-1) section.essentiel', "lien": "Apprendre cette entrée par cœur"})
        stats[eid].update({"essentiel": 1, "auteurs": len(cartes_t), "citations": len(cartes_c2), "textes": len(cartes_x), "reperes": len(cartes_r)})

    # notions du tableau qui ne sont dans aucune entrée : rangées dans la première entrée qu'elles citent
    for n in D["NOTIONS"]:
        if n.get("_pris"):
            continue
        u = next((u for u in unites if u["id"] == (n.get("e") or ["e1"])[0]), None)
        if not u:
            continue
        # déjà dit par les notions de l'entrée (tous ses termes y sont définis)
        deja_t = set()
        for p_ in u["paquets"]:
            for k_ in p_["cartes"]:
                if k_.get("t") == "Notion":
                    deja_t |= termes(k_["q"])
        if termes(n["n"]) <= deja_t or any(mots_t(n["n"]) <= mots_t(k_["q"]) or len(termes(n["n"]) & termes(k_["q"])) >= 2 for p_ in u["paquets"] for k_ in p_["cartes"] if k_.get("t") == "Notion"):
            continue
        x = ("<p><b>Distinction.</b> " + n["dist"] + "</p>" if nu(n.get("dist")) else "") + ("<p><b>Auteurs.</b> " + n["a"] + "</p>" if n.get("a") else "")
        c = {"k": u["id"] + "|notion|" + nu(n["n"]), "t": "Notion", "q": n["n"], "qq": "Quelle différence ?" if "/" in n["n"] else "Que signifie ce mot ?",
             "r": n["d"], "g": "def"}
        if x:
            c["x"] = x
        if court(n["n"]):
            c["qc"] = nu(n["n"])
        if court(n["d"]):
            c["rc"] = nu(n["d"])
        p = next(p for p in u["paquets"] if any(k.get("t") == "Notion" for k in p["cartes"]))
        idx = [i for i, p2 in enumerate(u["paquets"]) if any(k.get("t") == "Notion" for k in p2["cartes"])][-1]
        u["paquets"][idx]["cartes"].append(c)
        stats[u["id"]]["notions"] += 1

    # ------------------------------------------------ la frise
    cartes_p, cartes_h = [], []
    for p in D["FRISE"]:
        y = annee(p["dates"])
        cartes_p.append({"k": "frise|periode|" + nu(p["nom"]), "t": "Période", "q": p["nom"], "qq": "Quelles dates, et quelle idée ?",
                         "r": p["dates"] + " — " + p["def"], "g": "periode", "date": y, "dl": p["dates"], "ev": nu(p["nom"]),
                         "qc": nu(p["nom"]), "rc": nu(p["dates"] + " — " + p["def"])})
        for d, texte, tag in p["evts"]:
            if tag != "hist":
                continue
            yy = date_tri(d)
            c = {"k": "frise|hist|" + d, "t": "Repère d'histoire", "q": texte.rstrip("."), "qq": "Quand ?", "r": d, "g": "date"}
            if yy is not None:
                ev = nu(texte).split(" ; ")[0].split(" (")[0].rstrip(".")
                c["date"], c["dl"], c["ev"] = yy, d, ev[:70]
            cartes_h.append(c)
    cartes_h.sort(key=lambda c: c.get("date", 9999))
    unites.append({"id": "frise", "titre": "La frise, des Lumières à nos jours", "court": "La frise",
                   "paquets": paquets([("Les périodes", cartes_p), ("Les repères d'histoire", cartes_h)]),
                   "ancre": "#frise", "lien": "Apprendre la frise par cœur"})

    # ------------------------------------------------ « Qui a écrit ? » : citations hors des entrées
    cartes_q = []
    for q in qui:
        if q["pris"] or q["entree"] or any(q["h"] in hh or hh in q["h"] for hh in deja_cit):
            continue
        cit = q["c"]
        controle(cit)
        mots = len(re.findall(r"\w+", cit))
        o = q["o"] + (", " + q["d"] if q["d"] else "")
        carte = {"k": "cit|" + q["h"][:80], "t": "Qui a écrit ?", "r": q["a"], "rc": q["a"], "g": "auteur",
                 "x": '<p class="pq-src">' + q["a"] + ", " + o + "</p>"}
        if mots >= 6:
            carte.update({"q": '<span class="pq-idee">' + q["e"] + '</span><span class="pq-oeuvre">' + o + "</span>",
                          "qq": "Qui l'a écrit — et avec quels mots ?", "cit": cit})
        else:
            carte.update({"q": '<span class="pq-citq">« ' + cit + " »</span>", "qq": "Qui l'a écrit ?"})
            carte["x"] += "<p>" + q["e"] + "</p>"
        cq = "« " + cit + " »"
        if len(cq) <= 110:
            carte["qc"] = cq
        cartes_q.append(carte)
    if cartes_q:
        unites.append({"id": "qui", "titre": "Qui a écrit ? Les citations du jeu", "court": "Qui a écrit ?",
                       "paquets": decouper(cartes_q, "Qui a écrit ?"), "ancre": "#qui-zone", "lien": "Apprendre ces citations par cœur"})

    if os.environ.get("HLP_DEBUG"):
        print(json.dumps(stats, ensure_ascii=False), "frise", len(cartes_p) + len(cartes_h), "qui", len(cartes_q))

    liens = []
    for u in unites[:6]:
        liens.append({"ancre": '.onglets:has(> a.actif[href="#' + u["id"] + '/cartes"]) + .entre > #fc-zone', "unite": u["id"], "place": "avant",
                      "texte": "Apprendre cette entrée par cœur", "sous": "Notions, auteurs, citations, repères : des cartes qui reviennent jusqu'à ce que tu les saches"})
    return {"nom": NOM, "liens": liens, "unites": unites}
