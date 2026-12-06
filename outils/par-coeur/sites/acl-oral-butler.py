"""Cartes « Par cœur » de Parable of the Sower (Butler), tirées de acl-oral-butler/index.html.

Ce que l'élève veut retenir : « des citations ou des moments clés ».
- L'arc du roman : une carte par chapitre (dates du journal -> titre ; exercice d'ordre) et une par année ;
- par chapitre : quatre moments clés choisis parmi les scènes du site (titre de la scène -> ce qui
  se passe, en une phrase ; le détail est le paragraphe d'analyse) et les citations vérifiées du site
  (citation à trous ; procédé, effet, « à l'oral », key issues) ;
- « Qui le dit ? » : les répliques dont le site nomme clairement le locuteur.
Rien n'est inventé : toutes les phrases viennent du site (abrégées au plus).
"""
import re
from bs4 import BeautifulSoup
from commun import paquets
from _acloral import CONFIG as _CONFIG, CSS_DETAIL, txt, en, fr, e, phrases, qcard, detail_citation, fr_citation, cit_html, court, sans_variantes, reserve, visible, langue

NOM = "Parable of the Sower"
SOURCE = "acl-oral-butler/index.html"
CONFIG = dict(_CONFIG)

MOIS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                     "September", "October", "November", "December"], 1)}

# moments clés : numéros de scène retenus par chapitre (titres dans l'index des scènes du site)
MOMENTS = {
    1: [2, 4, 6, 7], 2: [2, 4, 13, 17], 3: [2, 7, 17, 20], 4: [2, 15, 19, 20], 5: [2, 5, 14, 17],
    6: [2, 14, 20, 26], 7: [3, 8, 13, 16], 8: [8, 14, 15, 18], 9: [3, 7, 10, 14], 10: [2, 10, 15, 16],
    11: [2, 7, 8, 18], 12: [2, 12, 16, 22], 13: [2, 8, 14, 23], 14: [3, 15, 24, 31], 15: [12, 15, 22, 32],
    16: [4, 32, 35, 38], 17: [10, 22, 25, 32], 18: [22, 29, 32, 35], 19: [2, 14, 33, 37], 20: [4, 8, 28, 34],
    21: [14, 19, 20, 25], 22: [10, 15, 22, 27], 23: [13, 23, 26, 34], 24: [3, 17, 37, 45], 25: [2, 18, 39, 49],
}

# qui parle, pour chaque fiche-citation (chapitre, rang) : seulement quand le site le dit clairement ;
# les épigraphes sont des versets d'Earthseed (reconnues par leur intitulé)
LAUREN = "Lauren"
PERE = "Lauren’s father"
LOCUTEURS = {
    (1, 0): LAUREN, (1, 1): LAUREN, (1, 2): "Cory", (2, 2): LAUREN, (2, 3): LAUREN,
    (3, 0): LAUREN, (3, 1): PERE, (3, 2): LAUREN, (3, 3): "an Earthseed verse", (3, 4): LAUREN,
    (4, 1): PERE, (4, 2): PERE, (4, 3): LAUREN, (5, 1): LAUREN, (5, 2): LAUREN, (5, 3): LAUREN,
    (6, 1): PERE, (6, 2): PERE, (6, 3): PERE, (6, 4): LAUREN, (7, 1): "an Earthseed verse", (7, 2): "an Earthseed verse",
    (7, 3): PERE, (8, 1): LAUREN, (8, 2): LAUREN, (8, 3): "Keith", (9, 1): "Cory", (9, 2): LAUREN, (9, 3): "Keith",
    (10, 1): "Keith", (10, 2): "Keith", (10, 3): LAUREN, (11, 0): LAUREN, (11, 1): PERE, (11, 2): PERE, (11, 3): LAUREN,
    (12, 1): "Joanne", (12, 2): LAUREN, (12, 3): LAUREN, (13, 1): LAUREN, (13, 2): LAUREN, (13, 3): LAUREN,
    (14, 1): LAUREN, (14, 2): LAUREN, (14, 3): "a very poor woman, on the porch", (14, 4): LAUREN,
    (15, 1): LAUREN, (15, 2): LAUREN, (15, 3): LAUREN, (15, 4): LAUREN, (16, 1): LAUREN, (16, 3): LAUREN, (16, 4): "Zahra",
    (17, 1): LAUREN, (17, 2): LAUREN, (17, 3): LAUREN, (17, 4): LAUREN, (18, 3): LAUREN, (18, 4): LAUREN,
    (19, 1): LAUREN, (19, 2): LAUREN, (19, 3): LAUREN, (19, 4): LAUREN, (20, 1): "a radio bulletin", (20, 2): "Jill",
    (20, 3): LAUREN, (20, 4): LAUREN, (21, 1): LAUREN, (21, 2): "Bankole", (21, 3): LAUREN, (21, 4): LAUREN,
    (22, 1): LAUREN, (22, 2): "Bankole", (22, 3): LAUREN, (22, 4): "Bankole", (23, 2): LAUREN, (23, 3): LAUREN,
    (24, 2): LAUREN, (24, 3): "Mora", (24, 4): LAUREN, (25, 4): LAUREN,
}
# « Qui le dit ? » : les répliques des autres personnages, et quelques phrases de Lauren et d'Earthseed
QUI = [(1, 2), (3, 1), (4, 1), (4, 2), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3), (9, 1), (9, 3), (10, 1), (10, 2),
       (11, 1), (11, 2), (12, 1), (14, 3), (16, 4), (20, 1), (20, 2), (21, 2), (22, 2), (22, 4), (24, 3),
       (5, 3), (10, 3), (14, 1), (19, 2), (20, 3), (3, 3), (7, 1)]


def date_chapitre(ey):
    """« Chapter 3, 30 July – 6 November 2024 » -> (2024.073, « 30 July – 6 November 2024 »)."""
    t = re.sub(r"^Chapter \d+,\s*", "", ey)
    t = re.sub(r"^(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),\s*", "", t)
    t = re.split(r",\s*(?:a single|two|three|four|five|six|seven) entr|,\s*a single entry|\s*—", t)[0].strip()
    jour = int(re.match(r"\d+", t).group())
    mois = MOIS[re.search(r"[A-Z][a-z]+", t).group()]
    an = int(re.search(r"20\d\d", t).group())
    return round(an + mois / 100 + jour / 10000, 4), t


def scene(c, cid, n):
    """Titre, phrase brève (EN, FR) et paragraphe complet (EN) de la scène n."""
    a = c.find(id="%s-s%d" % (cid, n))
    ps = {}
    for p in a.find_next_siblings("p", limit=4):
        ps[(p["class"][0], p["data-lang"])] = p
    def decoupe(p, vu=False):
        titre = txt(p.find("strong")).rstrip(".")
        p = BeautifulSoup(str(p), "html.parser").p
        p.find(class_="vref").decompose(); p.find("strong").decompose()
        return titre, (visible(p) if vu else txt(p))
    titre, bref = decoupe(ps[("brief", "en")])
    titre_fr, bref_fr = decoupe(ps[("brief", "fr")])
    # sans l'espace réservé, la page ne montre que la phrase brève, sans sa fin analytique (« .reserve-seul »)
    bref_vu = decoupe(ps[("brief", "en")], True)[1]
    bref_fr_vu = decoupe(ps[("brief", "fr")], True)[1]
    idx = c.select_one('.sceneidx a[href="#%s-s%d"]' % (cid, n))   # le titre de l'index des scènes, plus parlant
    if idx:
        titre, titre_fr = en(idx), fr(idx)
        # le titre tel que la page le montre sans l'espace réservé (certains titres d'analyse sont remplacés)
        titre_vu, titre_fr_vu = visible(langue(idx, "en")), visible(langue(idx, "fr"))
    else:
        titre_vu, titre_fr_vu = decoupe(ps[("brief", "en")], True)[0], titre_fr
    _, plein = decoupe(ps[("full", "en")])
    return titre, bref, titre_fr, bref_fr, plein, bref_vu, bref_fr_vu, titre_vu, titre_fr_vu


def etiquette(ref, n):
    """« Ch. 2 · the rule for going out » / « Ch. 23 · Quotation 1 — the epigraph » -> « The rule for going out »."""
    t = re.sub(r"^Ch\. ?\d+\s*[·,]\s*", "", ref)
    t = re.sub(r"^Quotation \d+\s*[—:]\s*", "", t)
    return t[:1].upper() + t[1:]


def extraire(html):
    soup = sans_variantes(BeautifulSoup(html, "html.parser"))
    # espace réservé : les résumés détaillés et la fin analytique des résumés express sont masqués sur le site ;
    # la carte d'un moment garde la phrase visible, le reste passe dans le détail (« xrs ») ; l'analyse des
    # citations aussi
    arc, chapitres, qui_cartes = [], [], {}
    annees = []
    for tr in soup.select("#hub table.tbl tr")[1:]:
        tds = tr.find_all("td")
        annees.append((txt(tds[0]), txt(tds[1]), visible(langue(tds[2], "en")), visible(langue(tds[2], "fr")), en(tds[2])))
    for c in soup.select("main section[id^=ch]"):
        cid = c["id"]
        n = int(cid[2:])
        titre_plein = en(c.select_one("h2"))
        titre = visible(langue(c.select_one("h2"), "en"))   # sans l'espace réservé, certains titres de chapitre sont remplacés
        titre_fr = visible(langue(c.select_one("h2"), "fr"))
        date, dates = date_chapitre(en(c.select_one(".eyebrow")))
        court_t = "Ch. %d · %s" % (n, titre)
        # moments clés
        moments, noms = [], []
        for sn in MOMENTS[n]:
            t_plein, bref, t_fr_plein, bref_fr, plein, bref_vu, bref_fr_vu, t, t_fr = scene(c, cid, sn)
            noms.append(t)
            assert bref_vu and bref_fr_vu and t and t_fr, (cid, sn)
            moments.append({
                "k": cid + "|m|s%d" % sn, "t": "Moment clé",
                "q": e(t), "qq": "What happens?",
                "r": e(bref_vu), "xrs": 1,
                "x": ("<p><b>" + e(t_plein) + ".</b></p>" if t_plein != t else "") +
                     ("<p>" + e(bref) + "</p>" if bref != bref_vu else "") + "<p>" + e(phrases(plein, 2, 400)) + "</p>" +
                     ("<p><i>En français :</i> " + e(bref_fr) + "</p>" if bref_fr != bref_fr_vu else ""),
                "fr": "<p><b>" + e(t_fr) + ".</b> " + e(bref_fr_vu) + "</p>",
                "g": "moment", "date": round(date + sn / 1e6, 6), "dl": "Ch. %d" % n, "ev": t if len(t) <= 70 else t[:68] + "…",
                "qc": court(t),
            })
        # citations vérifiées du site
        cits = []
        for i, q in enumerate(c.select(".qcard")):
            f = qcard(q)
            lab = etiquette(f["ref"], n)
            lab_v = etiquette(f["ref_vis"], n)   # intitulé tel que la page le montre sans l'espace réservé
            epi = "epigraph" in f["ref"].lower()
            qui = "an Earthseed verse (epigraph)" if epi else LOCUTEURS.get((n, i))
            carte = reserve({
                "k": cid + "|cit|" + f["cit"][:48], "t": "Épigraphe" if epi else "Citation",
                "q": e(lab_v), "qq": "Complete the quotation.", "cit": f["cit"],
                "r": "Chapter %d" % n + (" · " + e(qui) if qui else ""),
                "x": ('<p class="pq-ctx">' + e(lab) + "</p>" if lab != lab_v else "") + detail_citation(f), "fr": fr_citation(f),
            })
            cits.append(carte)
            if (n, i) in QUI:
                qui_cartes[(n, i)] = {
                    "k": "qui|" + f["cit"][:48], "t": "Qui le dit ?",
                    "q": cit_html(f["cit"]), "qq": "Who says it?", "r": e(qui[:1].upper() + qui[1:]),
                    "x": "<p>Chapter %d · %s.</p>" % (n, e(lab_v)) + ('<p class="pq-l pq-oral"><b>In the oral.</b> ' + e(phrases(f["oral"], 1, 260)) + "</p>" if f["oral"] else ""),
                    "g": "qui", "qc": court(f["cit"]), "rc": qui[:1].upper() + qui[1:],
                }
                if f["oral"]:
                    qui_cartes[(n, i)]["xrs"] = 1   # le conseil « à l'oral » est une analyse réservée
        # la carte du chapitre (l'arc du roman)
        arc.append((n, {
            "k": "arc|" + cid, "t": "Chapitre",
            "q": "Chapter %d · %s" % (n, e(dates)), "qq": "What is this chapter called?",
            "r": "<b>" + e(titre) + "</b>", "inv": True, "qqi": "Which chapter, and when?",
            "x": "<p>Key moments: " + " · ".join(e(x) for x in noms) + ".</p>",
            "fr": "<p>" + e(titre_fr) + "</p>",
            **({"x": "<p>Key moments: " + " · ".join(e(x) for x in noms) + ".</p><p><b>" + e(titre_plein) + "</b></p>", "xrs": 1}
               if titre_plein != titre else {}),
            "g": "chapitre", "date": date, "dl": "Ch. %d" % n, "ev": titre, "qc": "Chapter %d" % n, "rc": titre,
        }))
        chapitres.append({
            "id": cid, "titre": "Chapter %d: %s" % (n, titre), "court": court_t,
            "ancre": "#%s .body > :first-child" % cid, "lien": "Apprendre ce chapitre par cœur",
            "paquets": paquets([("Key moments", moments), ("Quotations", cits)]),
        })
    # l'arc : une carte par année (mouvement) puis ses chapitres
    groupes = []
    for an, chs, mvt, mvt_fr, mvt_plein in annees:
        a, b = [int(x) for x in re.findall(r"\d+", chs)]
        cartes = [{
            "k": "arc|an|" + an, "t": "Année",
            "q": "%s · chapters %d–%d" % (an, a, b), "qq": "What happens that year?",
            "r": e(mvt), "fr": e(mvt_fr), "g": "annee", "qc": "%s (ch. %d–%d)" % (an, a, b), "rc": court(mvt),
            **({"x": "<p>" + e(mvt_plein) + "</p>", "xrs": 1} if mvt_plein != mvt else {}),
        }] + [k for (n, k) in arc if a <= n <= b]
        groupes.append(("%s · chapters %d–%d" % (an, a, b), cartes))
    unites = [{
        "id": "arc", "titre": "The arc of the novel: 25 chapters, 2024–2027", "court": "L’arc du roman",
        "ancre": "#hub .body > :first-child", "lien": "Apprendre l’arc du roman par cœur",
        "paquets": paquets(groupes),
    }] + chapitres
    qui_l = [qui_cartes[k] for k in QUI if k in qui_cartes]
    assert len(qui_l) == len(QUI), "Qui le dit ? : fiche introuvable"
    unites.append({
        "id": "qui", "titre": "Who says it? The other voices of the novel", "court": "Qui le dit ?",
        "paquets": paquets([("Lauren’s father", [q for q in qui_l if q["rc"] == "Lauren’s father"]),
                            ("Cory, Keith, Joanne", [q for q in qui_l if q["rc"] in ("Cory", "Keith", "Joanne")]),
                            ("Other voices", [q for q in qui_l if q["rc"] not in ("Lauren’s father", "Cory", "Keith", "Joanne", "Lauren") and not q["rc"].startswith("An Earthseed")]),
                            ("Lauren and Earthseed", [q for q in qui_l if q["rc"] == "Lauren" or q["rc"].startswith("An Earthseed")])]),
    })
    return {"nom": NOM, "css": CSS_DETAIL, "unites": unites}
