"""Cartes « Par cœur » de 1984 (Orwell), tirées de acl-oral-1984/index.html.

Ce que l'élève veut retenir : « des citations ou des moments clés ».
- L'intrigue : les trois parties (réponse à points clés) et les huit passages-clés localisés
  (P1 ch.1 … P3 ch.6 -> ce qui s'y passe ; exercice d'ordre sur la place dans le roman) ;
- les citations : les six fiches-citations du site (citation à trous ; procédé, effet, « à l'oral »)
  et les phrases que le site cite et situe ailleurs (slogan de P1 ch.3, dernière phrase…) ;
- « Qui le dit ? » ;
- le monde du roman et les personnages (les mécanismes que le site demande de savoir nommer),
  et les ponts vers les poèmes (formule d'oral).
"""
import re
from bs4 import BeautifulSoup
from commun import paquets
from _acloral import CONFIG as _CONFIG, CSS_DETAIL, txt, en, fr, e, phrases, qcard, detail_citation, fr_citation, cit_html, court, sans_variantes, reserve, visible, langue

NOM = "1984"
SOURCE = "acl-oral-1984/index.html"
CONFIG = dict(_CONFIG)

# phrases que le site cite (en anglais) et situe hors des fiches-citations : (citation, locuteur, où, ce qu'elle montre, section du site)
AUTRES = [
    ("Who controls the past controls the future", "The Party’s slogan", "P1 ch.3",
     "By seizing memory, the Party removes every point of comparison, and so every possible critique.", "p3"),
    ("Syme will be vaporized", "Winston, about Syme", "P1 ch.5",
     "Syme is too intelligent: the Party dislikes those who see clearly.", "p4"),
    ("a boot stamping on a human face — for ever", "O’Brien, to Winston", "P3",
     "The symbol of power as an end in itself.", "p6"),
    ("You do not exist", "O’Brien, to Winston", "",
     "O’Brien makes the Party a deity: the will to control ends by trying to usurp God’s place.", "p7"),
    ("He loved Big Brother.", "The novel’s last sentence", "P3 ch.6",
     "Not an ironic twist but the logical outcome of the whole book: the defeat is total.", "p2"),
]
# qui parle, pour les six fiches-citations (dans l'ordre du site)
LOCUTEURS = ["O’Brien’s words, in Winston’s dream", "Syme", "Winston", "Winston", "O’Brien", "Winston (the diary)"]
# « Qui le dit ? » : sans le rêve (phrase attribuée à O'Brien, mais rêvée par Winston : réponse ambiguë)
QUI_P8 = {1: "Syme", 2: "Winston", 3: "Winston", 4: "O’Brien", 5: "Winston"}
QUI_AUTRES = {"Who controls the past controls the future": "The Party (a slogan)", "Syme will be vaporized": "Winston",
              "a boot stamping on a human face — for ever": "O’Brien", "You do not exist": "O’Brien",
              "He loved Big Brother.": "The narrator (last sentence)"}
# les mécanismes du monde du roman (section 3) : nom à retenir
CONCEPTS = ["The telescreen", "Newspeak", "Doublethink", "Rewriting the past", "The Two Minutes Hate & Goldstein"]


def place(v):
    """« P1 ch.5 » -> 1.05 ; « P3 ch.2–3 » -> 3.02 (place dans le roman, pour l'exercice d'ordre)."""
    m = re.match(r"P(\d) ch\.(\d+)", v)
    return int(m.group(1)) + int(m.group(2)) / 100


def extraire(html):
    soup = sans_variantes(BeautifulSoup(html, "html.parser"))
    # espace réservé (« rs » : carte réservée ; « xrs » : détail réservé) : la structure commentée, l'analyse
    # des citations, le rôle des personnages, les intitulés analytiques et les ponts sont masqués sur le site
    sec = {s["id"]: s for s in soup.select("main section")}

    # --- l'intrigue : trois parties, huit passages localisés
    rangs = soup.select("#p2 table.tbl tr")[1:]
    pts = ["<b>" + en(r.find_all("td")[0]) + ": " + e(en(r.find_all("td")[1])) + ".</b> " + e(phrases(en(r.find_all("td")[2]), 1, 160))
           for r in rangs]
    intrigue = [{
        "k": "p2|structure", "t": "Structure",
        "q": "The three parts of the novel", "qq": "Name each part and what is at stake in it.",
        "r": "A relentless curve, from the awakening of revolt to its total crushing.", "pts": pts,
        "x": "<p>The novel refuses the heroic pattern: Winston’s revolt leads only to his surrender.</p>", "rs": 1,
    }]
    for d in soup.select("#p2 .memq .q"):
        v = txt(d.select_one(".v"))
        quoi = visible(langue(d, "en"))   # sans les intitulés d'analyse masqués (« the illusion of refuge »…)
        complet = en(d)
        intrigue.append({
            "k": "p2|repere|" + v, "t": "Passage clé",
            "q": e(v), "qq": "What happens there?", "r": e(quoi), "fr": e(visible(langue(d, "fr"))),
            "inv": True, "qqi": "Where in the novel?",
            "g": "repere", "date": place(v), "dl": v, "ev": quoi if len(quoi) <= 80 else quoi[:78] + "…",
            "qc": v, "rc": court(quoi),
        })
        if complet != quoi:
            intrigue[-1].update({"x": "<p>" + e(complet) + "</p>", "xrs": 1})

    # --- les citations
    cits, qui = [], []
    for i, q in enumerate(sec["p8"].select(".qcard")):
        f = qcard(q)
        cits.append(reserve({
            "k": "p8|cit|" + f["cit"][:48], "t": "Citation",
            "q": e(LOCUTEURS[i]), "qq": "Complete the quotation.", "cit": f["cit"],
            "r": e(f["ref_vis"] if f["ref_vis"].startswith("P") else re.sub(r"^[^·]*·\s*", "", f["ref_vis"])),
            "x": detail_citation(f), "fr": fr_citation(f),
        }))
        if i in QUI_P8:
            qui.append({
                "k": "qui|" + f["cit"][:48], "t": "Qui le dit ?",
                "q": cit_html(f["cit"]), "qq": "Who says it?", "r": e(QUI_P8[i]),
                "x": "<p>" + e(f["ref_vis"]) + ".</p>", "g": "qui", "qc": court(f["cit"]), "rc": QUI_P8[i],
            })
    for c, qui_l, ou, montre, s in AUTRES:
        assert c.rstrip(".") in txt(sec[s]), "citation absente du site : " + c
        cits.append({
            "k": "autre|cit|" + c, "t": "Citation",
            "q": e(qui_l), "qq": "Complete the quotation.", "cit": c,
            "r": e(ou or qui_l), "x": "<p>" + e(montre) + "</p>", "xrs": 1,
        })
        qui.append({
            "k": "qui|" + c, "t": "Qui le dit ?",
            "q": cit_html(c), "qq": "Who says it?", "r": e(QUI_AUTRES[c]),
            "x": "<p>" + e(qui_l) + (" · " + e(ou) if ou else "") + ".</p>", "g": "qui", "qc": court(c), "rc": QUI_AUTRES[c],
        })

    # --- le monde du roman, les personnages, les ponts
    concepts = []
    for nom, p in zip(CONCEPTS, sec["p3"].select(".panel")):
        h = en(p.find("h5"))
        role = re.split(r" — |\u00a0?: ", h)[0]
        concepts.append({
            "k": "p3|" + nom, "t": "Mécanisme",
            "q": e(nom), "qq": "What does it do?", "r": e(role), "inv": True, "qqi": "Which mechanism of the novel?",
            "x": "<p>" + e(phrases(en(p.find("p", attrs={"data-lang": "en"})), 2, 380)) + "</p>",
            "fr": e(fr(p.find("h5"))), "g": "concept", "qc": nom, "rc": role, "xrs": 1,
        })
        if p.find("h5").select_one(".reserve-seul"):
            concepts[-1]["rs"] = 1   # l'intitulé (« Language as prison »…) est une analyse masquée
            # sa jumelle visible sans l'espace réservé : ce qu'est le mécanisme dans le roman, sans analyse
            concepts.append({
                "k": "p3|fait|" + nom, "t": "Mécanisme",
                "q": e(nom), "qq": "What is it in the novel?",
                "r": e(phrases(visible(p.find("p", attrs={"data-lang": "en"})), 2, 320)),
                "fr": e(phrases(visible(p.find("p", attrs={"data-lang": "fr"})), 2, 320)), "g": "concept-fait",
            })
    persos = []
    for p in sec["p4"].select(".panel"):
        h = p.find("h5")
        role = en(h).lstrip("— ").strip()
        nom = txt(h).split("—")[0].strip()
        persos.append({
            "k": "p4|" + nom, "t": "Personnage",
            "q": e(nom), "qq": "What does this character embody?", "r": e(role[:1].upper() + role[1:]),
            "inv": True, "qqi": "Which character?",
            "x": "<p>" + e(phrases(en(p.find("p", attrs={"data-lang": "en"})), 2, 380)) + "</p>",
            "fr": e(fr(h).lstrip("— ")), "g": "perso", "qc": nom, "rc": role[:1].upper() + role[1:], "rs": 1,
        })
        # jumelle visible sans l'espace réservé : qui est le personnage, sans le rôle qu'on lui prête
        persos.append({
            "k": "p4|fait|" + nom, "t": "Personnage",
            "q": e(nom), "qq": "Who is this character?",
            "r": e(phrases(visible(p.find("p", attrs={"data-lang": "en"})), 3, 420)),
            "fr": e(phrases(visible(p.find("p", attrs={"data-lang": "fr"})), 3, 420)), "g": "perso-fait",
        })
    ponts = []
    for b in sec["p7"].select(".bridge"):
        vers = txt(b.select_one(".to"))
        t = en(b)
        m = re.search(r"Formula:\s*(.+)$", t)
        formule = m.group(1) if m else re.split(r"(?<=[.!?])\s+", t)[-1]
        avant = t[:m.start()] if m else t[: len(t) - len(formule)]
        ponts.append({
            "k": "p7|" + vers, "t": "Pont",
            "q": e(vers), "qq": "The contrast, in one formula?", "r": e(formule),
            "x": "<p>" + e(phrases(avant, 2, 380)) + "</p>", "rs": 1,
        })

    unites = [
        {"id": "intrigue", "titre": "The plot and the key passages", "court": "L’intrigue",
         "ancre": "#p2 .body > :first-child", "lien": "Apprendre les passages clés par cœur",
         "paquets": paquets([("Key passages", intrigue)])},
        {"id": "citations", "titre": "Quotations to memorise", "court": "Citations",
         "ancre": "#p8 .body > :first-child", "lien": "Apprendre ces citations par cœur",
         "paquets": paquets([("Quotation cards", cits[:6]), ("Other lines to know", cits[6:])])},
        {"id": "qui", "titre": "Who says it?", "court": "Qui le dit ?",
         "paquets": paquets([("Who says it?", qui)])},
        {"id": "monde", "titre": "The world of the novel, the characters, the bridges", "court": "Le monde et les personnages",
         "ancre": "#p3 .body > :first-child", "lien": "Apprendre les mécanismes et les personnages par cœur",
         "paquets": paquets([("The arsenal of control", concepts), ("The characters", persos), ("Bridges to the poems", ponts)])},
    ]
    liens = [{"ancre": "#p4 .body > :first-child", "unite": "monde", "texte": "Apprendre les personnages par cœur"},
             {"ancre": "#p7 .body > :first-child", "unite": "monde", "texte": "Apprendre les ponts par cœur"}]
    return {"nom": NOM, "css": CSS_DETAIL, "liens": liens, "unites": unites}
