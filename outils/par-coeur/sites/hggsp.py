"""Cartes « Par cœur » de la spécialité HGGSP (« Ligne rouge »), tirées de hggsp/index.html.

La page est générée (outils/specialites/hggsp/build.py) : ses données sont les fichiers src/data-*.js recopiés tels
quels dans un bloc de script. hggsp-lire.js évalue ce bloc seul dans un bac à sable node (rien du moteur du site n'est
exécuté) et rend THEMES, CHAPS et DOSSIERS. On transforme, on n'invente rien : tout vient de ces données.

Une unité par chapitre (24) et une par dossier de thème (6), dans l'ordre du programme.

Par chapitre :
- les cartes mémoire du site (fc : recto -> verso), classées selon le recto : notion (définition, posée aussi à
  l'envers), repère daté (traité, organisation, événement : « de quoi s'agit-il ? », et à l'envers), personnage
  (« qui est-ce ? »), date (l'événement -> la date) ou chiffre ;
- les auteurs et les formules attribuées (AUTEURS : choisis à la main, contrôlés contre la page) ;
- un exemple précis par partie du chapitre (idée -> exemple, et à l'envers) ;
- « l'essentiel en 5 lignes » et le sujet type bac (problématique et plan) en points clés.
Par dossier de thème :
- la problématique et les quatre chapitres du programme, le sujet de dissertation corrigé (problématique, plan),
  en points clés ;
- les dates de la frise (événement -> date, et à l'envers ; date triable pour « remettre dans l'ordre » quand elle
  ne chevauche aucune autre) ;
- les notions du thème qui ne sont pas déjà des cartes mémoire d'un de ses chapitres.
"""
import html as H
import json
import os
import re
import subprocess
from commun import paquets, decouper

NOM = "HGGSP"
SOURCE = "hggsp/index.html"
ICI = os.path.dirname(os.path.abspath(__file__))

CONFIG = {
    # palette « salle de crise » du site : papier, encre, ligne, rouge, vert. Le site nomme --fond, --encre, --encre2,
    # --rouge comme les variables internes du calque : les reprendre par var() ferait une boucle ; on écrit donc leurs
    # valeurs claire et sombre avec light-dark() (le calque suit le color-scheme que le site pose sur la page)
    "couleurs": {
        "fond": "var(--papier, #F8F3E6)", "fond2": "var(--papier2, #F1E8D4)",
        "encre": "light-dark(#1C1C1E, #DCE3E8)", "encre2": "light-dark(#5B5446, #93A3AF)", "trait": "var(--ligne, #CDBB95)",
        "acc": "light-dark(#1C1C1E, #DCE3E8)", "acc-fonce": "light-dark(#B3241B, #FF5B49)", "sur-acc": "var(--papier, #F8F3E6)",
        "vert": "var(--ok, #2F6B3B)", "rouge": "light-dark(#B3241B, #FF5B49)",
    },
    "polices": {"texte": "var(--sans, 'Helvetica Neue', Arial, system-ui, sans-serif)",
                "titre": "var(--titre, 'Arial Narrow', 'Roboto Condensed', 'Helvetica Neue', Arial, sans-serif)"},
    "bouton": {"avant": "header.top #theme-btn", "classe": "pq-crise", "libelle": "Par cœur"},
    "css_hote": (
        # bouton de l'en-tête : même famille que « Rechercher » (filet clair sur la barre noire, télétype)
        "header.top .pq-ouvrir{flex:none;display:inline-flex;align-items:center;justify-content:center;gap:7px;height:40px;padding:0 11px;"
        "border-radius:8px;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.06);color:inherit;cursor:pointer;"
        "font:600 12.5px/1 var(--mono,monospace);letter-spacing:.08em;text-transform:uppercase;white-space:nowrap}"
        "header.top .pq-ouvrir:hover{background:rgba(255,255,255,.12)}"
        "header.top .pq-ouvrir svg{width:18px;height:18px;color:#FF6A57}"
        "header.top .pq-ouvrir .pq-pastille{background:#E0352A;color:#fff;box-shadow:0 0 0 2px #1C1C1E;font-family:var(--mono,monospace);letter-spacing:0}"
        # téléphone : l'icône seule, comme la loupe ; la marque se resserre pour que tout tienne de 320 à 420 px
        "@media (max-width:699px){header.top .pq-ouvrir{width:42px;padding:0}"
        "header.top .pq-ouvrir span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}"
        "@media (max-width:430px){header.top{gap:3px;padding-right:6px}header.top .btn-ic{width:40px}header.top .q-btn{padding:0 9px}"
        "header.top .pq-ouvrir{width:40px}.logo{gap:7px}.logo svg{width:26px;height:26px}"
        ".logo b{font-size:18px;letter-spacing:.1em}.logo small{letter-spacing:.07em}}"
        "@media (max-width:359px){.logo b{font-size:16px;letter-spacing:.06em}.logo small{font-size:9.5px;letter-spacing:.03em}"
        "header.top .btn-ic,header.top .pq-ouvrir{width:36px}header.top .q-btn{padding:0 7px}}"
        # liens des chapitres et des dossiers : une fiche du dossier, onglet kraft, tampon rouge
        ".pq-lien{position:relative;border:1px solid var(--ligne);border-left:4px solid var(--rouge);border-radius:4px 10px 10px 4px;"
        "background:var(--papier);color:var(--encre);box-shadow:var(--ombre);font-family:var(--sans);font-weight:700;margin:14px 0 18px}"
        ".pq-lien:hover{border-color:var(--rouge)}.pq-lien:active{transform:translateY(1px);box-shadow:none}"
        ".pq-lien .pq-i{border-radius:3px;background:none;color:var(--rouge);border:2px solid currentColor;outline:1px solid currentColor;outline-offset:2px;"
        "transform:rotate(-5deg);width:34px;height:34px;margin:0 4px 0 2px}"
        ".pq-lien small{font:500 11.5px/1.4 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--encre2);opacity:1;margin-top:3px}"
    ),
    "skin": "hggsp",
}


# ---------------------------------------------------------------- lecture des données du site

def lire(html):
    r = subprocess.run(["node", os.path.join(ICI, "hggsp-lire.js")], input=html, capture_output=True, text=True)
    assert r.returncode == 0, "hggsp-lire.js : " + r.stderr[-800:]
    return json.loads(r.stdout)


def e(s):
    return H.escape(str(s), quote=False)


def brut(h):
    t = re.sub(r"<[^>]+>", "", str(h))
    return re.sub(r"\s+", " ", H.unescape(t)).strip()


def cle(t):
    """Forme comparable d'un terme (casse, accents, ponctuation ignorés)."""
    import unicodedata
    t = unicodedata.normalize("NFD", brut(t).lower())
    return re.sub(r"[^a-z0-9]+", "", "".join(c for c in t if not unicodedata.combining(c)))


def typo(t):
    t = re.sub(r" ([?!:;»])", "\u00a0\\1", t)
    return re.sub(r"« ", "«\u00a0", t)


# ---------------------------------------------------------------- dates françaises

MOIS = {"janv": 1, "janvier": 1, "fev": 2, "fevr": 2, "fevrier": 2, "mars": 3, "avr": 4, "avril": 4, "mai": 5, "juin": 6,
        "juil": 7, "juill": 7, "juillet": 7, "aout": 8, "sept": 9, "septembre": 9, "oct": 10, "octobre": 10,
        "nov": 11, "novembre": 11, "dec": 12, "decembre": 12}


def _sans_accents(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c))


def _point(p, an=None, mo=None):
    """« 20 juin 1944 », « Janv. 1972 », « 1er », « juill. » … -> (début, fin) en AAAAMMJJ, année ou mois hérités."""
    t = _sans_accents(p.lower()).replace(".", " ")
    y = re.search(r"\b(\d{3,4})\b", t)
    y = int(y.group(1)) if y else an
    m = next((v for k, v in MOIS.items() if re.search(r"\b" + k + r"\b", t)), None) or (mo if not re.search(r"\b\d{3,4}\b", t) else None)
    d = re.search(r"(?<!\d)(\d{1,2})(?:er)?(?!\d)", t)
    if y is None:
        return None
    if d and m:
        v = y * 10000 + m * 100 + int(d.group(1))
        return (v, v)
    if m:
        return (y * 10000 + m * 100 + 1, y * 10000 + m * 100 + 31)
    return (y * 10000 + 101, y * 10000 + 1231)


def intervalle(txt):
    """Intervalle couvert par une date du site, en AAAAMMJJ (début, fin), ou None (pas d'année)."""
    t = brut(txt).replace("–", "-").replace("—", "-")
    parts = [x for x in re.split(r"\s*-\s*|\s+et\s+", t) if x.strip()]
    if not parts:
        return None
    fin = _point(parts[-1])
    if not fin:
        return None
    an = fin[0] // 10000
    mo_fin = (fin[0] // 100) % 100 if fin[0] % 100 == fin[1] % 100 or (fin[1] // 100) % 100 == (fin[0] // 100) % 100 else None
    pts = [fin]
    for x in parts[:-1]:
        pt = _point(x, an, mo_fin)
        if pt:
            pts.append(pt)
    return (min(a for a, _ in pts), max(b for _, b in pts))


def num(v):
    return round(v // 10000 + (v % 10000) / 10000, 4)


def dates_triables(cartes):
    """Comme pour la DNL : « remettre dans l'ordre » ne doit jamais être ambigu, même entre unités. Les dates les plus
    précises d'abord ; une date n'est retenue que si elle ne chevauche aucune date déjà retenue (deux dates identiques
    restent permises : le moteur n'en prend qu'une par exercice) ; les périodes de plus d'un an sont écartées."""
    pris = []
    for c in sorted(cartes, key=lambda c: (c["_iv"][1] - c["_iv"][0], c["_iv"][0])):
        a = c.pop("_iv")
        if a[1] - a[0] > 1231:
            continue
        if any(b != a and not (b[1] < a[0] or b[0] > a[1]) for b in pris):
            continue
        pris.append(a)
        c["date"] = num(a[0])


# ---------------------------------------------------------------- classement des cartes mémoire

# recto = un personnage : « qui est-ce ? » (et à l'envers : le portrait -> le nom)
PERSONNES = {"Clausewitz", "Youri Gagarine", "Alfred Mahan", "Kofi Annan", "Raphael Lemkin", "Akayesu", "Fritz Fischer",
             "Christopher Clark", "Mladić", "Lord Elgin", "Melina Mercouri", "Al Mahdi", "Klaus Fuchs"}

# auteurs et formules attribuées : (chapitre, recto de la carte mémoire, ce qu'on demande, auteur, complément)
# l'auteur et le complément doivent se lire dans la carte mémoire du site (contrôlé à la construction)
AUTEURS = [
    ("t1-otc", "Rêve chinois", "« Rêve chinois » : de qui est l'expression ?", "Xi Jinping", "29 novembre 2012"),
    ("t1-otc", "Routes de la soie maritimes", "Routes de la soie maritimes : qui annonce le projet ?", "Xi Jinping", "octobre 2013"),
    ("t1-otc", "Dilemme de Malacca", "« Dilemme de Malacca » : de qui est la formule ?", "Hu Jintao", "2003"),
    ("t1-a1", "Alfred Mahan", "<em>The Influence of Sea Power upon History</em> : qui l'a écrit ?", "Alfred Mahan", "1890"),
    ("t2-a1", "« Continuation de la politique par d'autres moyens »", "La guerre, « continuation de la politique par d'autres moyens » : de qui est la formule ?", "Clausewitz", ""),
    ("t2-a1", "Guerre non trinitaire", "« Guerre non trinitaire » : de qui est la notion ?", "Martin van Creveld", "1991"),
    ("t3-intro", "Mémoire collective", "Mémoire collective : quel auteur ?", "Halbwachs", "1925"),
    ("t3-intro", "Lieu de mémoire", "« Lieu de mémoire » : quel auteur ?", "Nora", "1984-1992"),
    ("t3-intro", "Raphael Lemkin", "Le mot « génocide » : qui le forge ?", "Raphael Lemkin", "1944"),
    ("t3-a1", "Fritz Fischer", "Les buts de guerre expansionnistes du Reich en 1914 : quel historien ?", "Fritz Fischer", "1961"),
    ("t3-a1", "Christopher Clark", "<em>Les Somnambules</em>, une responsabilité partagée en 1914 : quel historien ?", "Christopher Clark", "2012"),
    ("t3-otc", "Stolpersteine", "Les <em>Stolpersteine</em> (« pierres d'achoppement ») : de qui ?", "Gunter Demnig", ""),
    ("t3-otc", "<em>Shoah</em>", "Le film <em>Shoah</em> : qui le réalise ?", "Claude Lanzmann", "1985"),
    ("t3-otc", "<em>Si c'est un homme</em>", "<em>Si c'est un homme</em>, témoignage sur Auschwitz : qui l'écrit ?", "Primo Levi", "1947"),
    ("t4-intro", "Vandalisme", "Le mot « vandalisme » : qui le crée ?", "abbé Grégoire", "1794"),
    ("t4-otc", "Ministère des Affaires culturelles", "Le ministère des Affaires culturelles (1959) : à qui est-il confié ?", "André Malraux", "1959"),
    ("t4-otc", "Journées du patrimoine", "Les Journées du patrimoine (1984) : qui les crée ?", "Jack Lang", "1984"),
    ("t5-intro", "Écologie", "Le mot « écologie » : qui le crée ?", "Haeckel", "1866"),
    ("t5-intro", "Printemps silencieux", "<em>Printemps silencieux</em>, sur les pesticides : qui l'écrit ?", "Rachel Carson", "1962"),
    ("t5-intro", "Anthropocène", "« Anthropocène » : de qui est la notion ?", "Crutzen", "2000"),
    ("t5-intro", "Développement durable", "Le développement durable : quel rapport le définit ?", "Brundtland", "1987"),
    ("t5-a1", "Ordonnance de 1669", "L'ordonnance de 1669 sur les eaux et forêts : de qui ?", "Colbert", "1669"),
    ("t5-a1", "Révolution néolithique", "« Révolution néolithique » : de qui est l'expression ?", "Childe", "1936"),
    ("t5-otc", "Préservation", "La « préservation » de la nature pour elle-même : quel penseur ?", "John Muir", "Sierra Club, 1892"),
    ("t5-otc", "Conservation", "La « conservation », gérer les ressources pour un usage durable : quel acteur ?", "Gifford Pinchot", "Service des forêts, 1905"),
    ("t6-intro", "Société de la connaissance", "« Société de la connaissance » : de qui est l'expression ?", "Drucker", "1969"),
    ("t6-intro", "Travailleur du savoir", "« Travailleur du savoir » : de qui est l'expression ?", "Drucker", "1959"),
    ("t6-intro", "Normes de Merton (1942)", "Communalisme, universalisme, désintéressement, scepticisme organisé : les normes de quel sociologue ?", "Merton", "1942"),
    ("t6-intro", "Paradigme (Kuhn, 1962)", "« Paradigme » : de qui est la notion ?", "Kuhn", "1962"),
    ("t6-a1", "Atoms for Peace", "« Atoms for Peace » : quel discours ?", "Eisenhower", "8 décembre 1953"),
]
# les cartes « qui ? » des personnages déjà posées par le recto : on ne garde que ce que AUTEURS ajoute de nouveau
# (l'œuvre ou la formule), la carte du personnage reste aussi

QQ = {"def": "Quelle est la définition ?", "notion": "Quelle est la définition ?", "terme": "De quoi s'agit-il ?",
      "personne": "Qui est-ce ?", "date": "Quelle date ?", "chiffre": "Quel chiffre ?"}
QQI = {"def": "Quel est ce terme ?", "notion": "Quel est ce terme ?", "terme": "De quoi s'agit-il ?",
       "personne": "Qui est-ce ?", "date": "Que s'est-il passé ?", "chiffre": "Que désigne ce chiffre ?"}
T = {"def": "Notion", "notion": "Notion", "terme": "Repère", "personne": "Acteur", "date": "Date", "chiffre": "Chiffre clé"}

AN = re.compile(r"\b1\d{3}\b|\b20\d{2}\b")


def genre(recto, verso):
    r = brut(recto)
    if r in PERSONNES:
        return "personne"
    if re.fullmatch(r"\d{4}", r) or re.match(r"^(?:Loi du )?\d{1,2}(?:er)?(?:-\d{1,2})? [a-zéû]+\.?(?: \d{4})?$", r):
        return "date"
    if re.fullmatch(r"\d[\d  ]*(?: millions?)?", r):
        return "chiffre"
    if " / " in r:
        return "notion"
    return "terme" if AN.search(brut(verso)) else "def"


def evenement(verso):
    """Libellé court d'un événement pour « remettre dans l'ordre »."""
    t = brut(verso)
    t = re.split(r" : | ; ", t)[0].rstrip(".")
    return t if len(t) <= 90 else t[:88].rsplit(" ", 1)[0] + "…"


# ---------------------------------------------------------------- cartes d'un chapitre

def cartes_fc(cid, C, deja, frise):
    """deja : clés de terme déjà posées (un même terme dans deux chapitres : la première carte seulement) ;
    frise : intervalles des dates de la frise du thème -> verso des cartes-dates qui la doublent (versé au détail)."""
    out = []
    for recto, verso in C["fc"]:
        g = genre(recto, verso)
        k = cid + "|fc|" + brut(recto)
        if g in ("def", "terme", "notion", "personne"):
            ck = cle(recto)
            if ck in deja:
                continue
            deja.add(ck)
            c = {"k": k, "t": T[g], "q": recto, "qq": QQ[g], "r": verso, "g": g, "inv": True,
                 "qqi": "Quelle est cette formule ?" if brut(recto).startswith("«") else QQI[g]}
        elif g == "date":
            c = {"k": k, "t": "Date", "q": verso, "qq": "Quelle date ?", "r": '<span class="pq-date">' + recto + "</span>", "g": "date",
                 "dl": brut(recto), "ev": evenement(verso), "qc": evenement(verso)}
            iv = intervalle(recto)
            if iv in frise:   # la frise du dossier a déjà cette date : la carte de la frise reçoit ce verso en détail
                frise[iv].append(verso)
                continue
            if iv:
                c["_iv"] = iv
        else:   # chiffre
            c = {"k": k, "t": "Chiffre clé", "q": verso, "qq": "Quel chiffre ?", "r": '<span class="pq-chiffre">' + recto + "</span>",
                 "g": "chiffre", "inv": True, "qqi": "Que désigne ce chiffre ?"}
        out.append(c)
    return out


def cartes_auteurs(cid, C):
    out = []
    fc = {brut(a): (a, b) for a, b in C["fc"]}
    for ch, recto, q, auteur, compl in AUTEURS:
        if ch != cid:
            continue
        assert brut(recto) in fc, "hggsp : carte mémoire absente du site (%s) : %s" % (cid, recto)
        a, b = fc[brut(recto)]
        texte = brut(a) + " " + brut(b)
        for mot in [auteur] + ([compl] if compl else []):
            for x in re.split(r", ", mot):
                assert brut(x) in texte or brut(x).replace("abbé ", "l'abbé ") in texte, "hggsp : « %s » ne se lit plus dans la carte %s" % (x, recto)
        r = '<span class="pq-nom">' + e(auteur) + "</span>" + (" (" + e(compl) + ")" if compl else "")
        out.append({"k": cid + "|auteur|" + brut(recto), "t": "Qui ?", "q": q, "qq": "Qui ?", "r": r, "x": "<p>" + b + "</p>", "g": "auteur"})
    return out


def cartes_exemples(cid, C):
    """Un exemple précis par partie : l'idée -> son exemple (et à l'envers). On prend la première idée dont l'exemple
    est daté et d'une longueur raisonnable (80 à 280 caractères), pour une réponse nette."""
    out = []
    for s in C["secs"]:
        for idee in s["idees"]:
            ex = idee.get("ex") or ""
            n = len(brut(ex))
            if 80 <= n <= 280 and AN.search(brut(ex)) and len(brut(idee["t"])) <= 110:
                out.append({"k": cid + "|ex|" + brut(idee["t"]), "t": "Exemple", "q": idee["t"],
                            "qq": "Un exemple précis (lieu, date, chiffre) ?", "r": ex, "x": "<p>" + idee["h"] + "</p>",
                            "g": "exemple", "inv": True, "qqi": "Quelle idée cet exemple illustre-t-il ?",
                            "qc": brut(idee["t"])})
                break
    return out


def cartes_points(cid, C):
    out = [{"k": cid + "|essentiel", "t": "L'essentiel", "q": C["t"], "qq": "Les cinq idées essentielles du chapitre ?",
            "r": "L'essentiel en cinq lignes :", "pts": list(C["ess"])}]
    bac = C.get("bac") or {}
    plan = re.findall(r"<b>((?:I|II|III|IV)\.[^<]+)</b>", bac.get("h", ""))
    pb = re.search(r"<b>Problématique possible :</b>\s*(.*?)</p>", bac.get("h", ""), re.S)
    if len(plan) >= 2 and pb:
        out.append({"k": cid + "|sujet", "t": "Sujet type bac", "q": bac["s"], "qq": "Ta problématique et ton plan ?",
                    "r": "<b>Problématique :</b> " + pb.group(1)[:1].upper() + pb.group(1)[1:], "pts": plan})
    return out


CODES = {"INTRODUCTION": "Introduction", "AXE 1": "Axe 1", "AXE 2": "Axe 2", "OBJET CONCLUSIF": "Objet conclusif"}
COURTS = {"Introduction": "Intro", "Axe 1": "Axe 1", "Axe 2": "Axe 2", "Objet conclusif": "OC"}


def raccourci(t, n=28):
    t = brut(t).rstrip(".")
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def chapitre(cid, C, th, deja, frise):
    partie = CODES[C["code"].split("· ")[1]]
    fc = cartes_fc(cid, C, deja, frise)
    notions = [c for c in fc if c["g"] in ("def", "notion", "terme")]
    gens = [c for c in fc if c["g"] == "personne"] + cartes_auteurs(cid, C)
    dates = [c for c in fc if c["g"] in ("date", "chiffre")]
    groupes = [("Notions et repères", notions), ("Acteurs et auteurs", gens), ("Dates et chiffres", dates),
               ("Exemples précis", cartes_exemples(cid, C)), ("L'essentiel et le sujet", cartes_points(cid, C))]
    return {"id": cid, "titre": "T%d · %s — %s" % (th["n"], partie, brut(C["t"]).rstrip(".")),
            "court": "T%d %s · %s" % (th["n"], COURTS[partie], raccourci(C["t"])), "paquets": paquets(groupes)}


# ---------------------------------------------------------------- dossier d'un thème

def dossier(th, D, fc_theme, frise):
    tid = th["id"]
    base = tid + "|dossier|"
    pts = [{"k": base + "programme", "t": "Le programme", "q": "Thème %d — %s" % (th["n"], th["titre"]),
            "qq": "La problématique et les quatre chapitres du thème ?", "r": "<b>Problématique :</b> " + th["pb"],
            "pts": ["Introduction : " + th["intro"]["t"], "Axe 1 : " + th["axes"][0]["t"], "Axe 2 : " + th["axes"][1]["t"],
                    "Objet conclusif : " + th["otc"]["t"]]}]
    ds = D.get("dissert") or {}
    if ds.get("plan") and len(ds["plan"]) >= 2:
        pts.append({"k": base + "dissertation", "t": "Dissertation", "q": ds["s"], "qq": "Ta problématique et ton plan ?",
                    "r": "<b>Problématique :</b> " + ds["pb"], "pts": [p["t"] for p in ds["plan"]]})
    dates = []
    for an, d, cat, titre, phrase in D["frise"]:
        iv = intervalle(d)
        c = {"k": base + "date|" + brut(titre), "t": "Date", "q": titre, "qq": "Quelle date ?",
             "r": '<span class="pq-date">' + d + "</span>", "g": "date", "dl": brut(d), "ev": brut(titre), "qc": brut(titre)}
        # la phrase de la frise précise l'événement ; si elle donne l'année, elle passe dans le détail
        plus = "".join("<p>" + v + "</p>" for v in frise.get(iv, []) if cle(v) != cle(phrase))
        if iv and str(iv[0] // 10000) in brut(phrase):
            c["x"] = "<p>" + phrase + "</p>" + plus
        else:
            c["q"] = titre + '<small class="pq-ev">' + phrase + "</small>"
            if plus:
                c["x"] = plus
        if iv:
            c["_iv"] = iv
        dates.append((iv[0] if iv else 0, len(dates), c))
    dates = [c for _, _, c in sorted(dates, key=lambda x: (x[0], x[1]))]
    notions = []
    for terme, df in D["notions"]:
        if cle(terme) in fc_theme:
            continue
        g = "notion" if " / " in terme else "def"
        notions.append({"k": base + "notion|" + brut(terme), "t": "Notion", "q": terme, "qq": "Quelle est la définition ?",
                        "r": df, "g": g, "inv": True, "qqi": "Quel est ce terme ?"})
    p_dates = decouper(dates, "Frise")
    for p in p_dates:
        p["titre"] = "Frise · " + p["cartes"][0]["dl"] + " → " + p["cartes"][-1]["dl"]
    p_autres = paquets([("Le thème et son sujet", pts), ("Notions du thème", notions)])
    # les paquets de la frise alternent avec ceux des notions et du sujet
    out, i = [], 0
    for p in p_dates:
        out.append(p)
        if i < len(p_autres) and len(out) % 3 == 2:
            out.append(p_autres[i]); i += 1
    out += p_autres[i:]
    return {"id": tid + "-dossier", "titre": "T%d · Dossier du thème — frise, notions, sujet" % th["n"],
            "court": "T%d · Frise et notions" % th["n"], "paquets": out}


# ---------------------------------------------------------------- extraction

def extraire(html):
    d = lire(html)
    THEMES, CHAPS, DOSSIERS = d["THEMES"], d["CHAPS"], d["DOSSIERS"]
    unites, liens, deja = [], [], set()
    for th in THEMES:
        if th.get("statut") != "redige":
            continue   # thème en attente : aucune carte
        ids = [th["intro"].get("ch")] + [a.get("ch") for a in th["axes"]] + [th["otc"].get("ch")]
        fc_theme = set()
        frise = {}
        for f in (DOSSIERS.get(th["id"]) or {}).get("frise", []):
            iv = intervalle(f[1])
            if iv:
                frise.setdefault(iv, [])
        for cid in ids:
            if not cid or cid not in CHAPS:
                continue
            C = CHAPS[cid]
            fc_theme |= {cle(a) for a, _ in C["fc"]}
            u = chapitre(cid, C, th, deja, frise)
            unites.append(u)
            liens.append({"ancre": ".page:has(#" + cid + "-s1) > .note-s", "unite": cid, "place": "apres",
                          "texte": "Apprendre ce chapitre par cœur", "sous": "Notions, dates, acteurs, exemples : des cartes qui reviennent"})
        if th["id"] in DOSSIERS:
            u = dossier(th, DOSSIERS[th["id"]], fc_theme, frise)
            unites.append(u)
            liens.append({"ancre": 'body:has(#nav a.actif[data-r="' + th["id"] + '"]) #zone-t', "unite": u["id"], "place": "avant",
                          "texte": "Apprendre le dossier par cœur", "sous": "Frise, notions, problématique et plan du thème"})
    toutes = [k for u in unites for p in u["paquets"] for k in p["cartes"]]
    # « que s'est-il passé ? » seulement quand la date ne désigne qu'un événement sur tout le site
    evs = {}
    for k in toutes:
        if k.get("g") == "date":
            evs.setdefault(k["dl"], set()).add(cle(k["ev"]))
    for k in toutes:
        if k.get("g") == "date" and len(evs[k["dl"]]) == 1:
            k["inv"] = True
            k["qqi"] = "Que s'est-il passé ?"
    # pas de carte à l'envers quand la réponse se lit dans la question (« Paix » -> « Absence de guerre (paix négative)… »)
    for k in toutes:
        if k.get("inv") and k.get("g") != "date":
            terme = cle(re.sub(r"\([^)]*\)", "", brut(k["q"])))
            if len(terme) > 2 and terme in cle(k["r"]):
                k.pop("inv"); k.pop("qqi", None)
    dates_triables([k for k in toutes if "_iv" in k])
    for k in toutes:   # espaces insécables de la typographie française (le site les pose lui-même au rendu)
        for ch in ("q", "qq", "qqi", "r", "x", "qc", "rc"):
            if ch in k:
                k[ch] = typo(k[ch])
        if "pts" in k:
            k["pts"] = [typo(x) for x in k["pts"]]
    return {"nom": NOM, "liens": liens, "unites": unites}
