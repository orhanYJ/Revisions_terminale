"""Cartes « Par cœur » des SES, tirées de ses/index.html (« Faits & Courbes »).

Le site couvre tout le programme de Terminale : une unité de l'appli = une question du programme
(É1-É5, S1-S5, R1-R2), plus une unité « Savoir-faire quantitatifs ». Les données sont lues dans les
constantes de la page (PROG, CH, CHAINES, AUTEURS, OUTILS), évaluées par Node à part du site :
- les cartes du site (CH[id].cartes) : notion -> définition, posée aussi à l'envers (définition -> notion) ;
- les mécanismes à savoir dérouler (CH[id].chainesFiche -> CHAINES) : carte à points clés, une étape par point ;
- les auteurs du chapitre (AUTEURS) : thèse -> auteur (réponse tapée), et l'envers ;
- les chiffres clés datés et sourcés (CH[id].chiffres) : le chiffre est retiré de la phrase ;
- la question du programme et ses objectifs (PROG, CH[id].objectifs, version « en clair » du site) ;
- l'unité « Savoir-faire » : formules et définitions de la page Savoir-faire (SAVOIR_FAIRE, plus bas),
  recopiées à la main mais contrôlées contre la page à chaque construction.
Les questions « hors écrit 2027 » (PROG : ecrit false) gardent leurs cartes ; leur titre le signale.
Rien n'est rédigé ici en dehors de SAVOIR_FAIRE : si le site change, relancer build.py ses suffit.
"""
import json, re, subprocess, unicodedata
from commun import paquets

NOM = "SES"
SOURCE = "ses/index.html"

CONFIG = {
    "couleurs": {
        "fond": "var(--carte, #FFFDF8)", "fond2": "var(--papier, #F6F3EC)",
        "encre": "var(--pq-encre, #14232B)", "encre2": "var(--pq-encre2, #56636B)", "trait": "var(--ligne, #DDD5C7)",
        "acc": "var(--canard, #0B5563)", "acc-fonce": "var(--canard-f, #073E49)", "sur-acc": "var(--carte, #FFFDF8)",
        "vert": "var(--pq-vert, #2E7D4F)", "rouge": "var(--corail-t, #B9381F)",
    },
    "polices": {"texte": "var(--texte, system-ui, sans-serif)", "titre": "var(--titre, 'Arial Narrow', sans-serif)"},
    # téléphone : un bouton-icône de la barre du haut, entre le logo et la loupe ;
    # ordinateur (la barre du haut est masquée) : lien dans la barre latérale (voir extraire)
    "bouton": {"avant": "header.haut #b-q", "classe": "ib pq-ses", "libelle": "Par cœur",
               "flottant": "right:16px;bottom:90px"},
    # le site nomme déjà --encre, --encre2 et --vert : on passe par des alias (sinon la variable se boucle)
    "css_hote": (
        ":root{--pq-vert:#2E7D4F;--pq-encre:var(--encre);--pq-encre2:var(--encre2)}"
        "@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){--pq-vert:#6CC18E}}"
        ":root[data-theme=\"dark\"]{--pq-vert:#6CC18E}"
        # le bouton : un « ib » du site, libellé lu par les lecteurs d'écran seulement
        "header.haut .pq-ouvrir{position:relative;color:var(--corail-t)}"
        "header.haut .pq-ouvrir svg{width:22px;height:22px}"
        "header.haut .pq-ouvrir>span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}"
        "header.haut .pq-ouvrir .pq-pastille{top:2px;right:0;background:var(--corail);color:var(--sur-corail);box-shadow:0 0 0 2px var(--papier)}"
        # un bouton de plus : le logo doit tenir à 320-400 px
        "@media (max-width:440px){.haut{gap:2px;padding:0 4px}.haut .ib{width:42px}.haut .logo{font-size:19px;overflow:hidden}}"
        "@media (max-width:340px){.haut .ib{width:38px}.haut .logo{font-size:16.5px}}"
        # liens « Apprendre ce chapitre par cœur » : un encart de magazine (filet corail, kicker en capitales)
        ".pq-lien.pq-lien{margin:22px 0 8px;padding:12px 16px 12px 12px;border:0;border-top:3px solid var(--encre);border-bottom:1px solid var(--ligne);"
        "border-radius:0;background:var(--carte);color:var(--encre);box-shadow:none;font-family:var(--texte);font-weight:700;transition:background .2s}"
        ".pq-lien.pq-lien:hover{background:var(--carte2)}.pq-lien.pq-lien:active{transform:none;box-shadow:none}"
        ".pq-lien.pq-lien .pq-i{border-radius:0;background:var(--corail);color:var(--sur-corail);box-shadow:3px 3px 0 var(--encre)}"
        ".pq-lien.pq-lien small{font-weight:400;color:var(--encre2);opacity:1}"
        # dans la barre latérale : une entrée du sommaire comme les autres
        ".lat .pq-lien.pq-lien{margin:2px 0;padding:6px 10px;min-height:44px;border:0;border-radius:10px;background:none;font-size:15px;font-weight:600;gap:10px}"
        ".lat .pq-lien.pq-lien:hover{background:var(--carte2)}"
        ".lat .pq-lien.pq-lien .pq-i{width:30px;height:30px;border-radius:8px;box-shadow:none}"
        ".lat .pq-lien.pq-lien .pq-i svg{width:18px;height:18px}"
        ".lat .pq-lien.pq-lien small{font-size:12px}"
    ),
    "skin": "ses",
}

# --------------------------------------------------------------------------------------------
# Lecture des constantes JS de la page par Node (le script de données, isolé dans un contexte vm)
# --------------------------------------------------------------------------------------------
_NODE = r"""
const vm = require('vm');
let html = ''; process.stdin.on('data', d => html += d); process.stdin.on('end', () => {
  const blocs = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(s => s.includes('var CH = {}'));
  if (blocs.length !== 1) throw new Error('script de données introuvable');
  const ctx = {}; vm.createContext(ctx);
  vm.runInContext(blocs[0] + '\n;this.__R = {PROG, CH, CHAINES, AUTEURS, OUTILS};', ctx);
  process.stdout.write(JSON.stringify(ctx.__R));
});
"""


def _constantes(html):
    r = subprocess.run(["node", "-e", _NODE], input=html, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError("lecture des constantes de ses/index.html : " + r.stderr[-600:])
    return json.loads(r.stdout)


def _sans(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s or "")).strip()


def _norm(s):
    s = unicodedata.normalize("NFD", _sans(s).lower().replace("’", "'"))
    return re.sub(r"\s+", " ", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip()


def _court(h, n=110):
    t = _sans(h)
    return t if len(t) <= n else None


def _phrase1(h):
    """Première phrase (ou premier membre avant « ; ») d'une définition, si elle tient dans « relier »."""
    t = _sans(h)
    m = re.match(r"(.+?)(?:\.\s|\s;\s|$)", t)
    p = m.group(1).rstrip(".") if m else t
    if p.count("(") != p.count(")"):  # coupé dans une parenthèse (« ex. »)
        p = re.sub(r"\s*\([^)]*$", "", p)
    return p if len(p) <= 110 else None


# --------------------------------------------------------------------------------------------
# Savoir-faire quantitatifs (page « Savoir-faire et calculatrice », constante OUTILS)
# (titre du groupe, terme, réponse, détail, g)
# Chaque morceau de texte entre « » doit se lire dans la page (balises et espaces ignorés) :
# la réponse est découpée sur « ‖ » en morceaux contrôlés un à un, le détail aussi.
# --------------------------------------------------------------------------------------------
SAVOIR_FAIRE = [
    ("Proportions et taux", "Proportion (part)", "effectif d’une partie ÷ effectif total × 100",
     "Les parts d’un pourcentage de répartition totalisent 100 %.", "formule"),
    ("Proportions et taux", "Taux de variation", "(valeur d’arrivée − valeur de départ) ÷ valeur de départ × 100",
     "PIB en volume : 2 625,6 milliards d’euros 2020 en 2024, 2 646,7 en 2025. ‖ Taux de variation : (2 646,7 − 2 625,6) ÷ 2 625,6 × 100 ≈ +0,8 %.", "formule"),
    ("Proportions et taux", "Écart entre deux pourcentages", "points de pourcentage",
     "Les cadres passent de 8,0 % de l’emploi en 1982 à 23,0 % en 2024 : ‖ +15 points ‖ Écrire « +15 % » est faux.", None),
    ("Coefficient et indice", "Coefficient multiplicateur", "valeur d’arrivée ÷ valeur de départ = 1 + taux ÷ 100",
     "Le PIB en volume passe de 309,1 milliards d’euros 2020 en 1950 à 2 646,7 en 2025 : il est multiplié par 8,56 (hausse de 756 %).", "formule"),
    ("Coefficient et indice", "Indice simple", "valeur d’une date ÷ valeur de la date de base × 100",
     "Un indice se lit toujours par rapport à la base : un indice de 125 signifie +25 % depuis la base, pas depuis l’année précédente.", "formule"),
    ("Coefficient et indice", "Taux de variation cumulé", "on multiplie les coefficients multiplicateurs successifs, puis on retire 1",
     "CM global = 1,027 × 1,016 × 1,015 × 1,008 ≈ 1,0676, soit +6,8 % en quatre ans ‖ La somme des taux (6,6 %) est fausse.", "formule"),
    ("Coefficient et indice", "Taux de variation annuel moyen", "(CM global)<sup>1/n</sup> − 1, où n est le nombre de périodes",
     "Entre 1950 et 1973, le PIB en volume passe de 309,1 à 999,1 milliards d’euros 2020 : croissance annuelle moyenne d’environ 5,2 %.", "formule"),
    ("Moyenne et dispersion", "Moyenne pondérée", "somme des (valeur × poids) ÷ somme des poids", None, "formule"),
    ("Moyenne et dispersion", "Médiane", "valeur qui partage une population en deux moitiés égales",
     "La médiane résiste aux valeurs extrêmes, la moyenne non ‖ En 2024, en France métropolitaine, la moitié des personnes a un niveau de vie inférieur à 26 740 euros par an", "def"),
    ("Moyenne et dispersion", "Déciles", "les neuf valeurs qui la partagent en dix groupes égaux", None, "def"),
    ("Moyenne et dispersion", "Rapport interdécile D9/D1",
     "combien de fois le seuil des 10 % les plus aisés dépasse le plafond des 10 % les plus modestes",
     "D9/D1 ≈ 3,48 (Insee Première n° 2117) ‖ L’<b>écart</b> inter-quantile est une différence (D9 − D1, en euros), le <b>rapport</b> est un quotient (sans unité).", "def"),
    ("Moyenne et dispersion", "Coefficient de Gini", "0 = égalité parfaite, 1 = une seule personne reçoit tout",
     "Indice de Gini des niveaux de vie en France : 0,302 en 2024, son plus haut niveau depuis le début de la série en 1996 (Insee).", "def"),
    ("Moyenne et dispersion", "Courbe de Lorenz",
     "place en abscisse la part cumulée de la population (des plus modestes aux plus aisés) et en ordonnée la part cumulée des revenus qu’elle reçoit",
     "Plus la courbe s’éloigne de la diagonale (égalité parfaite), plus la répartition est inégale.", "def"),
    ("Valeurs réelles et corrélation", "Valeur réelle", "corrigée de la hausse des prix (euros constants)",
     "<b>Valeur nominale</b> : en euros courants.", "def"),
    ("Valeurs réelles et corrélation", "Taux réel (approximation)", "taux réel ≈ taux nominal − taux d’inflation",
     "Calcul exact : CM réel = CM nominal ÷ CM des prix. ‖ un taux nominal de 3 % avec 2 % d’inflation donne un taux réel d’environ 1 %.", "formule"),
    ("Valeurs réelles et corrélation", "Corrélation et causalité",
     "Deux variables sont <b>corrélées</b> quand elles varient ensemble. ‖ Cela ne prouve pas que l’une cause l’autre",
     "une troisième variable peut agir sur les deux, ou la causalité peut aller dans l’autre sens.", None),
]


def _verifie_sf(page_txt):
    manque = []
    for _, terme, r, x, _ in SAVOIR_FAIRE:
        for morceau in (r.split("‖") + (x.split("‖") if x else [])):
            m = _norm(morceau)
            if m and m not in page_txt:
                manque.append("%s : « %s »" % (terme, _sans(morceau)))
    if manque:
        raise AssertionError("ses : la page Savoir-faire ne dit plus :\n  " + "\n  ".join(manque))


def _sf_cartes(outils):
    page = _norm(outils)
    _verifie_sf(page)
    groupes = {}
    for titre, terme, r, x, g in SAVOIR_FAIRE:
        r = r.replace(" ‖ ", " ").replace("‖", "")
        c = {"k": "sf|" + terme, "t": "Formule" if g == "formule" else "Savoir-faire", "q": terme,
             "qq": "Comment la calcule-t-on ?" if g == "formule" else "Qu'est-ce que c'est ?", "r": r[:1].upper() + r[1:]}
        if x:
            c["x"] = x.replace(" ‖ ", " … ").replace("‖", "")
        if g:
            c["g"] = g
        if g == "def":
            c["inv"] = True
            c["qqi"] = "De quel outil s'agit-il ?"
        groupes.setdefault(titre, []).append(c)
    return paquets(list(groupes.items()))


# --------------------------------------------------------------------------------------------
# Les cartes d'une question du programme
# --------------------------------------------------------------------------------------------
def _def(q, c):
    terme, v = c["r"], c["v"]
    k = {"k": q["id"] + "|def|" + _sans(terme), "t": "Notion", "q": terme, "qq": "Quelle est la définition ?", "r": v, "g": "def"}
    # posée à l'envers (définition -> notion, réponse tapée) sauf pour les couples « A / B » : on ne saurait quoi taper
    if "/" not in _sans(terme):
        k["inv"] = True
        k["qqi"] = "Quelle est cette notion ?"
    rc = _phrase1(v)
    if rc and not _court(v):
        k["rc"] = rc
    return k


def _etape(e):
    if e.get("f"):
        t = " <i>et</i> ".join(x["t"] for x in e["f"])
    else:
        t = e["t"]
    return ("<i>" + e["a"] + "</i> · " if e.get("a") else "") + t


def _chaine(q, cid, ch):
    pts = [_etape(e) for e in ch["e"]]
    assert 2 <= len(pts) <= 6, "ses : chaîne %s de %d étapes" % (cid, len(pts))
    k = {"k": q["id"] + "|chaine|" + cid, "t": "Mécanisme", "q": ch["t"], "qq": "Déroule le mécanisme, étape par étape.",
         "r": "Les %d étapes, de la cause à l'effet :" % len(pts), "pts": pts}
    if ch.get("n"):
        k["x"] = ch["n"]
    return k


def _nom_dans(nom, texte):
    """Le nom (ou un des noms de famille) d'un auteur se lit-il dans le texte ?"""
    t = _norm(texte)
    for w in re.split(r"[\s,()]+", _norm(re.sub(r"\(.*?\)", "", nom))):
        if len(w) >= 4 and w not in ("james", "robert", "paul", "pierre", "marie", "michel") and re.search(r"\b" + re.escape(w) + r"\b", t):
            return True
    return False


def _auteur(q, a):
    k = {"k": q["id"] + "|auteur|" + _sans(a["n"]), "t": "Auteur", "q": a["th"], "qq": "Quel auteur ?", "r": a["n"],
         "x": "<small>" + a["d"] + "</small><br>" + a["l"], "g": "auteur", "inv": True, "qqi": "Quelle est sa thèse ?"}
    rc, qc = _court(a["n"], 60), _court(a["th"])
    if qc and rc:
        k["qc"], k["rc"] = qc, rc
    return k


def _chiffre(q, c):
    n, l = c["n"], c["l"]
    # le chiffre lui-même ne doit pas se lire dans la phrase (« × 3,2 … 3,2 fois plus fréquente »)
    coeur = re.sub(r"^[×≈−\-+\s]+|[\s%]+$", "", _sans(n)).split(" ")[0]
    if re.search(r"\d", coeur):
        l = re.sub(r"(?<![\d,])" + re.escape(coeur) + r"(?![\d,])", "…", l)
    return {"k": q["id"] + "|chiffre|" + _sans(n) + "|" + _sans(c["l"])[:40], "t": "Chiffre clé",
            "q": "<b>… </b>" + l, "qq": "Quel chiffre ? (il est daté et sourcé : cite-le ainsi)", "r": n,
            "x": "Source : " + c["s"], "g": "chiffre"}


def _programme(q, ch):
    code, court = q["code"], q["court"]
    out = [{"k": q["id"] + "|question", "t": "Programme", "q": "<b>" + code + "</b> · " + court,
            "qq": "Quelle est la question du programme ?", "r": q["titre"], "g": "question",
            "inv": True, "qqi": "Quel chapitre du programme ?"}]
    obj = [o["clair"] for o in ch["objectifs"]]
    k = {"k": q["id"] + "|objectifs", "t": "Programme", "q": "<b>" + code + "</b> · " + court + " : que demande le programme ?",
         "qq": "Cite les objectifs d'apprentissage."}
    if len(obj) >= 3:
        k["r"] = "%d objectifs d'apprentissage :" % len(obj)
        k["pts"] = obj[:6]
    else:
        k["r"] = "<ol>" + "".join("<li>" + o + "</li>" for o in obj) + "</ol>"
    k["x"] = "Texte officiel : " + " · ".join("« " + o["bo"] + " »" for o in ch["objectifs"])
    out.append(k)
    return out


def extraire(html):
    D = _constantes(html)
    PROG, CH, CHAINES, AUTEURS = D["PROG"], D["CH"], D["CHAINES"], D["AUTEURS"]
    unites, liens = [], []
    for champ in PROG:
        for q in champ["qs"]:
            ch = CH.get(q["id"])
            if q.get("statut") != "red" or not ch:   # question non rédigée : aucune carte
                continue
            hors = not q.get("ecrit", True)
            groupes = [("Notions", [_def(q, c) for c in ch["cartes"]])]
            groupes.append(("Mécanismes", [_chaine(q, cid, CHAINES[cid]) for cid in ch.get("chainesFiche", []) if cid in CHAINES]))
            auts = []
            for a in AUTEURS:
                if a["ch"] != q["id"]:
                    continue
                if _nom_dans(a["n"], a["th"]):
                    raise AssertionError("ses : la thèse de %s contient son nom" % a["n"])
                auts.append(_auteur(q, a))
            groupes.append(("Auteurs", auts))
            groupes.append(("Programme et chiffres clés", _programme(q, ch) + [_chiffre(q, c) for c in ch.get("chiffres", [])]))
            u = {"id": q["id"],
                 "titre": q["code"] + " · " + q["titre"] + (" (hors écrit 2027)" if hors else ""),
                 "court": q["code"] + " · " + q["court"] + (" · hors écrit" if hors else ""),
                 "paquets": paquets(groupes)}
            # lien dans le cours, juste avant la première partie (identifiant stable « <id>-1 »)
            if ch.get("sections"):
                u["ancre"] = "#" + ch["sections"][0]["id"]
                u["lien"] = "Apprendre ce chapitre par cœur"
            unites.append(u)
    unites.append({"id": "sf", "titre": "Savoir-faire quantitatifs", "court": "Savoir-faire quantitatifs",
                   "paquets": _sf_cartes(D["OUTILS"])})
    for u in unites:
        if u.get("ancre"):
            liens.append({"ancre": u.pop("ancre"), "unite": u["id"], "texte": u.pop("lien"), "place": "avant"})
    # accès général (barre latérale : ordinateur, tiroir du téléphone), sous « Savoir-faire et calculatrice »
    liens.append({"ancre": ".lat .nav a[data-r=\"outils\"]", "place": "apres", "texte": "Par cœur"})
    liens.append({"ancre": "main div.calc", "unite": "sf", "place": "avant", "texte": "Apprendre les formules par cœur"})
    return {"nom": NOM, "liens": liens, "unites": unites}
