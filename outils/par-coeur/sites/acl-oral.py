"""Cartes « Par cœur » du hub ACL oral (corpus Dystopie), tirées de acl-oral/index.html.

- Le cadre de l'oral : les cinq œuvres étudiées (auteur, date ; exercice d'ordre), les huit key issues
  (définition en une phrase -> nom), le format et la méthode des cinq minutes (points clés) ;
- les trois poèmes analysés (Darkness, Eve to Her Daughters, Morning in the Burned House) : la structure
  (points clés) et les fiches-citations du site (citation à trous ; procédé, effet, « à l'oral ») ;
- « Quel poème ? » : une citation -> le poème et l'endroit ;
- les cinq thèses transversales et les trois ponts entre poèmes (formule et points clés).
Les trois poèmes « à venir » (Eliot, Yeats, Auden) ne donnent aucune carte.
Citations courtes seulement : Wright (1966) et Atwood (1995) sont protégées ; on reprend les extraits
que le site cite déjà.
"""
import re
from bs4 import BeautifulSoup
from commun import paquets
from _acloral import CONFIG as _CONFIG, CSS_DETAIL, txt, en, fr, e, phrases, qcard, detail_citation, fr_citation, cit_html, court, sans_variantes, reserve

NOM = "ACL oral · Dystopie"
SOURCE = "acl-oral/index.html"
CONFIG = dict(_CONFIG)

POEMES = {
    "darkness": ("Darkness", "Byron", "A fall in five stages: cosmos → society → psyche → animality → inert matter."),
    "eve": ("Eve to Her Daughters", "Wright", "A dramatic monologue in three stages: narrative → observation → injunction."),
    "morning": ("Morning in the Burned House", "Atwood", "The descent into the ash-house, in four stages."),
}
ETUDIES = ["1984", "Parable of the Sower", "Darkness", "Eve to Her Daughters", "Morning in the Burned House"]
# « Quel poème ? » : rangs des fiches retenues
QUEL = {"darkness": [0, 3, 6, 8], "eve": [0, 1, 5, 6], "morning": [0, 2, 3, 5]}

# thèses transversales : les points de l'argument et la nuance, tirés du texte du site
THESES = [
    ["<b>Byron:</b> regression, man loses language (“gnash'd their teeth and howl'd”), then love (“no love was left”)",
     "<b>Wright:</b> self-abolition through pride, Adam “turned himself into God, / who is faultless, and doesn't exist”",
     "<b>Atwood:</b> dissociation, the body fades (“I can't see my own arms and legs”)",
     "<b>The qualification:</b> the loss is suffered (Byron), provoked (Wright), lived from within (Atwood)"],
    ["<b>Byron:</b> the sunless world is the catastrophe; “She was the Universe”",
     "<b>Atwood:</b> the burned house is the psyche of the voice (“every detail clear”)",
     "<b>Wright</b> (support): the cave against the poisoned Eden; a verdict on Adam’s civilisation",
     "<b>The qualification:</b> Byron empties the setting (subtraction), Atwood saturates it (saturation)"],
    ["<b>Byron:</b> hope is dying; “a fearful hope”",
     "<b>Wright:</b> delegated and doubtful; “it's time you took over”",
     "<b>Atwood:</b> turned toward the past; “alone and happy”",
     "<b>Butler</b> (opening): reborn as a project, Earthseed",
     "<b>The qualification:</b> a trace of hope is kept, but degraded, more disturbing than pure absence"],
    ["<b>Byron:</b> a lived fact (Tambora, the “Year Without a Summer”, 1816) pushed to extinction; “I had a dream, which was not all a dream”",
     "<b>Wright:</b> the “fall-out” anchors the biblical myth in the Cold War",
     "<b>Atwood:</b> a very real disaster beneath the intimate grief, death, loss",
     "<b>The qualification:</b> a collective, avoidable danger (Byron, Wright) against an intimate, unavoidable truth (Atwood)"],
    ["<b>Byron:</b> the telescope, the whole species goes out",
     "<b>Atwood:</b> the microscope, one consciousness, one house, one grief",
     "<b>Wright:</b> the middle ground, a collective catastrophe told through an intimate scene",
     "<b>The qualification:</b> dystopia is defined by a structure, not a size; a world collapsing and a consciousness contemplating it"],
]
# ponts entre poèmes : ce qui rapproche, ce qui oppose (abrégés du site)
PONTS = [
    ["<b>Together:</b> a humanity rushing to its ruin, with a moral regression; the religious summoned to speak the end",
     "<b>Apart:</b> responsibility; no culprit in Byron, a named author in Wright (Adam’s pride, the “fall-out”)",
     "<b>Tone:</b> Byron elegiac and grand, Wright satirical and accusatory"],
    ["<b>Together:</b> the setting is the subject; the real reduced to ash; a lone consciousness, absolute isolation",
     "<b>Apart:</b> scale, Byron subtracts (“seasonless, herbless, treeless”), Atwood saturates (orphaned objects)",
     "<b>Ending:</b> pure extinction in Byron, an ambiguous gleam in Atwood (“radiant… Incandescent”)"],
    ["<b>Together:</b> two female voices speaking from the aftermath, through home and family; what to hand on",
     "<b>Apart:</b> Eve analyses and accuses (cold irony), Atwood’s voice feels and mourns (elegy)",
     "<b>Love:</b> a failed couple in Wright; in Atwood love survives intact, and causes the pain"],
]


def ref_en(sid, ref):
    """Repère en anglais : les fiches donnent leur intitulé dans les deux langues (« l. 1 », « the pivot ») ;
    un « v. » resté en français devient « l. »."""
    return ref.replace("v. ", "l. ").replace("v.", "l. ")


def extraire(html):
    soup = sans_variantes(BeautifulSoup(html, "html.parser"))
    unites = []
    # espace réservé (« rs » : carte réservée ; « xrs » : détail réservé) : la « nervure dystopique » des œuvres,
    # les œuvres pivots des key issues, la structure commentée des poèmes, l'analyse des citations, les thèses
    # et les ponts sont masqués sur le site sans le mot de passe

    # --- le cadre de l'oral
    oeuvres = []
    for tr in soup.select("#hub table tr")[1:]:
        tds = tr.find_all("td")
        titre = txt(tds[0])
        if titre not in ETUDIES:
            continue   # poèmes pas encore étudiés
        auteur = txt(tds[1])
        an = int(re.search(r"\d{4}", auteur).group())
        oeuvres.append({
            "k": "corpus|" + titre, "t": "Œuvre", "q": "<i>" + e(titre) + "</i>", "qq": "Author and date?",
            "r": e(auteur), "inv": True, "qqi": "Which work?", "x": "<p>Dystopian core: " + e(en(tds[2])) + ".</p>",
            "fr": e(fr(tds[2])), "g": "oeuvre", "date": an, "dl": str(an), "ev": titre, "qc": titre, "rc": auteur,
        })
        reserve(oeuvres[-1])
    issues = []
    for tr in soup.select("#issues table tr")[1:]:
        tds = tr.find_all("td")
        nom, ligne = txt(tds[1]), en(tds[2])
        issues.append({
            "k": "issue|" + nom, "t": "Key issue", "q": e(ligne), "qq": "Which key issue?",
            "r": "<b>" + e(nom) + "</b>", "inv": True, "qqi": "Define it in one line.",
            "x": "<p>Key issue n° " + txt(tds[0]) + " · pivot works: " + e(txt(tds[3])) + ".</p>", "fr": e(fr(tds[2])),
            "g": "issue", "qc": ligne, "rc": nom, "xrs": 1,
        })
    meth = [
        {"k": "methode|format", "t": "L’épreuve", "q": "The oral: the format?", "qq": "How long, and on what?",
         "r": "A 5-minute presentation on one key issue given on the day, then a 10-minute dialogue with the examiner.",
         "x": "<p>The presentation shows only part of what you know; the dialogue tests everything else, so master the whole corpus.</p>"},
        {"k": "methode|cinq-minutes", "t": "Méthode", "q": "Structuring the 5 minutes", "qq": "The skeleton, with the timings?",
         "r": "One thesis, two movements, a corpus that answers itself.",
         "pts": ["<b>Issue + thesis (~45 s):</b> recast the key issue as a sharp question, then announce your answer",
                 "<b>Movement 1 (~1 min 45):</b> make at least two works speak to each other: idea → quotation → device → what it proves",
                 "<b>Movement 2 (~1 min 45):</b> an angle that qualifies or complicates the first",
                 "<b>Conclusion + opening (~45 s):</b> a clear answer, then a bridge"]},
        {"k": "methode|habitudes", "t": "Méthode", "q": "The three habits that make the difference", "qq": "Which three?",
         "r": "Connect, quote short, anticipate.",
         "pts": ["<b>Connect, don’t juxtapose:</b> “where Orwell shows X, Byron pushes further into Y”",
                 "<b>Quote short and analyse the device:</b> 3–5 words, then the “how”",
                 "<b>Anticipate the dialogue:</b> prepare counter-arguments to your own thesis"]},
    ]
    unites.append({
        "id": "cadre", "titre": "The framework of the oral: the corpus, the key issues, the method", "court": "Le cadre de l’oral",
        "ancre": "#issues .hero + div > :first-child", "lien": "Apprendre les key issues par cœur",
        "paquets": paquets([("The corpus", oeuvres), ("The eight key issues", issues), ("The method", meth)]),
    })

    # --- les trois poèmes
    quel = []
    for sid, (titre, auteur, resume) in POEMES.items():
        sec = soup.find("section", id=sid)
        rangs = sec.select("table tr")
        pts = []
        for tr in rangs[1:]:
            tds = tr.find_all("td")
            if len(tds) == 3:
                ou = en(tds[1]) or txt(tds[1])
                ou = "l. " + ou if ou[:1].isdigit() else ou
                pts.append("<b>" + e(en(tds[0])) + "</b> (" + e(ou) + "): " + e(phrases(en(tds[2]), 1, 150)))
        cartes = [{
            "k": sid + "|structure", "t": "Structure", "q": "The structure of <i>" + e(titre) + "</i>", "qq": "Name the stages, in order.",
            "r": e(resume), "pts": pts, "rs": 1,
        }]
        for i, q in enumerate(sec.select(".qcard")):
            f = qcard(q)
            ref = ref_en(sid, f["ref"])
            # l'intitulé visible sans l'espace réservé (certains intitulés de fiche sont une analyse masquée)
            ref_v = ref_en(sid, f["ref_vis"]).rstrip(" ·")
            apres = " · " + e(ref_v) if ref_v else ""
            cartes.append(reserve({
                "k": sid + "|cit|" + f["cit"][:48], "t": "Citation",
                "q": e(auteur) + ", <i>" + e(titre) + "</i>" + apres, "qq": "Complete the quotation.", "cit": f["cit"],
                "r": "<i>" + e(titre) + "</i>" + apres,
                "x": ('<p class="pq-ctx">' + e(ref) + "</p>" if ref_v != ref else "") + detail_citation(f), "fr": fr_citation(f),
            }))
            if i in QUEL[sid]:
                quel.append({
                    "k": "quel|" + f["cit"][:48], "t": "Quel poème ?", "q": cit_html(f["cit"]), "qq": "Which poem, and where?" if ref_v else "Which poem?",
                    "r": "<i>" + e(titre) + "</i> (" + e(auteur) + ")" + apres,
                    "x": "<p>" + e(f["procede"]) + "</p>", "xrs": 1, "g": "poeme", "qc": court(f["cit"]),
                    "rc": titre + (" · " + ref_v if ref_v else ""),
                })
        unites.append({
            "id": sid, "titre": titre + ", " + auteur, "court": titre,
            "ancre": "#%s .hero + div > :first-child" % sid, "lien": "Apprendre ce poème par cœur",
            "paquets": paquets([("Structure and quotations", cartes)]),
        })
    unites.append({"id": "quel", "titre": "Which poem? A line, its poem, its place", "court": "Quel poème ?",
                   "paquets": paquets([("Which poem?", quel)])})

    # --- thèses transversales et ponts
    theses = []
    for t, pts in zip(soup.select("#thesis .thesis"), THESES):
        lbl, enonce = en(t.select_one(".lbl")), en(t.find("blockquote"))
        theses.append({
            "k": "these|" + lbl, "t": "Thèse", "q": e(lbl), "qq": "The thesis, and how the poems support it?",
            "r": e(enonce), "pts": pts, "fr": e(fr(t.select_one(".lbl"))) + " : " + e(fr(t.find("blockquote"))), "rs": 1,
        })
    ponts = []
    for b, pts in zip(soup.select("#bridges .bridge"), PONTS):
        to = b.select_one(".to")
        oeuvres_b = "".join(x for x in to.strings if x.parent is to).strip()
        sp = {x["data-lang"]: txt(x) for x in b.select_one(".qoral").find_all("span", recursive=False) if x.get("data-lang")}
        ponts.append({
            "k": "pont|" + oeuvres_b, "t": "Pont", "q": e(oeuvres_b) + " <small>" + e(en(to)) + "</small>",
            "qq": "The contrast formula, and the points to make?", "r": e(sp["en"]), "pts": pts,
            "fr": e(sp["fr"]), "rs": 1,
        })
    unites.append({
        "id": "theses", "titre": "Cross-cutting theses and bridges between the poems", "court": "Thèses et ponts",
        "ancre": "#thesis .hero + div > :first-child", "lien": "Apprendre ces thèses par cœur",
        "paquets": paquets([("Five theses", theses), ("Three bridges", ponts)]),
    })
    liens = [{"ancre": "#bridges .hero + div > :first-child", "unite": "theses", "texte": "Apprendre ces ponts par cœur"},
             {"ancre": "#method .hero + div > :first-child", "unite": "cadre", "texte": "Apprendre la méthode par cœur"}]
    return {"nom": NOM, "css": CSS_DETAIL, "liens": liens, "unites": unites}
