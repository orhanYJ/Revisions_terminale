"""Cartes « Par cœur » de Dancing at Lughnasa (Friel), tirées de acl-lughnasa/index.html.

Trois unités : les moments clés (acte I puis acte II), puis les citations de l'acte I et celles de
l'acte II (acte I jusqu'à la p. 44, acte II à partir de la p. 45) :
- les moments clés : une carte par ligne du tableau « Le déroulé » (le moment -> ce qui s'y passe,
  en points clés, tel que la page le montre à tous), datée par sa première page pour l'exercice
  « remettre dans l'ordre » ; la version avec la lecture réservée passe dans le détail (« xrs ») ;
- les citations : une carte par fiche de la banque de citations (citation courte à compléter,
  localisation acte / page). Espace réservé (06/12/2026) : la carte d'origine, dont la question est le
  titre de la fiche (une lecture), est réservée (« rs ») ; une carte jumelle publique (« citp| ») a pour
  question le locuteur et le début de la citation ;
- « Who says it? » : la citation -> le personnage qui la prononce (fiches de personnages seulement).
Contenu en anglais (langue de l'épreuve), traduction du site dans le volet « En français ».

Droit d'auteur : seules des citations courtes (une ou deux phrases, parfois deux segments reliés par
« […] ») sont prises dans les fiches du site, mot pour mot (vérifié à la construction).
"""
import re
from commun import html_de, paquets
from _acl import txt, config, soupe, net, sans_guillemets, phrases, sans_prefixe, lang, court, verifier_cit, sans_reserve, a_reserve

NOM = "Dancing at Lughnasa"
SOURCE = "acl-lughnasa/index.html"
CONFIG = config()

ACTES = {"act1": ("Act One", "Acte I : Dancing at Lughnasa", "Act One"),
         "act2": ("Act Two", "Acte II : Dancing at Lughnasa", "Act Two")}
DEBUT_ACTE_2 = 45   # première page de l'acte II dans le PDF de travail (« Act Two: Jack revived », p. 45)

# La citation à apprendre : une ou deux phrases des fiches du site, celles qui portent « les mots »
# (les fiches donnent parfois un passage plus long ; « […] » relie deux segments du même passage).
CIT = {
    "01": "When I cast my mind back to that summer of 1936 different kinds of memories offer themselves to me.",
    "02": "I had a sense of unease, some awareness of a widening breach between what seemed to be and what was",
    "03": "I want to dance, Kate. It’s the Festival of Lughnasa. I’m only thirty-five. I want to dance.",
    "04": "Do you want the whole countryside to be laughing at us? -- women of our years? -- mature women, dancing?",
    "05": "Trouble is – just one quick glimpse – that’s all you ever get. And if you miss that …",
    "06": "I know those people from the back hills! I’ve taught them! Savages – that’s what they are!",
    "07": "For about ten seconds she dances alone – a white-faced, frantic dervish.",
    "08": "What you have here, Kate, are two unpaid servants.",
    "09": "That’s the only thing that Evans creature could ever do well – was dance. […] And look at her, the fool.",
    "10": "But you’d walk out on me again. You wouldn’t intend to but that’s what would happen because that’s your nature and you can’t help yourself.",
    "11": "suddenly you realize that hair cracks are appearing everywhere; that control is slipping away; […] It’s all about to collapse, Maggie.",
    "12": "You have a ritual killing. You offer up sacrifice. You have dancing and incantations.",
    "13": "In Ryanga women are eager to have love-children. The more love-children you have, the more fortunate your household is thought to be",
    "14": "No singing, no melody, no words. Only the swish and whisper of their feet across the grass.",
    "15": "Oh, yes, the Ryangans are a remarkable people: there is no distinction between the religious and the secular in their culture.",
    "16": "Completely changed. He’s not our Jack at all. And it’s what he’s changed into that frightens me.",
    "17": "Who wants salesmen that can’t sell? […] Maybe that’s the important thing for a man: a named destination – democracy, Ballybeg, heaven.",
    "18": "And that’s all I’m going to tell you.",
    "19": "We are gone for good. This is best for all. Do not try to find us.",
    "20": "when my time came to go away, in the selfish way of young men I was happy to escape.",
    "21": "Dancing as if language had surrendered to movement […] Dancing as if language no longer existed because words were no longer necessary …",
}
# coquilles de reconnaissance de caractères du PDF dans les fiches, corrigées avant la vérification
# (vide : « be- tween », « our s », « hen », « MAGIE », « al » ont été corrigés dans la page le 01/12/2026)
OCR = {}
# le double trait d'union du PDF (« us? -- women ») est un tiret : rendu « — » dans la citation à apprendre
TIRET = (" -- ", " — ")

# « Who says it? » : le personnage (les fiches dont le titre commence par lui).
# La note d'adieu (19) est écrite par Agnes et lue par Michael : pas de carte.
QUI = {"Michael": "Michael (the narrator)", "Agnes": "Agnes", "Kate": "Kate", "Maggie": "Maggie",
       "Chris": "Chris", "Jack": "Father Jack", "Gerry": "Gerry", "Rose": "Rose",
       "Stage direction": "A stage direction"}


def acte(p):
    return "act1" if p < DEBUT_ACTE_2 else "act2"


def lieu(pages, a):
    """« Act One, pp. 22–24 » à partir de « 22–24 » ou « 14 »."""
    pages = pages.replace("-", "–")
    return "%s, %s %s" % (ACTES[a][0], "pp." if "–" in pages else "p.", pages)


def points(t):
    """Ce qui se joue dans un moment, découpé en points clés (2 à 7) aux points-virgules, tirets
    et fins de phrase ; une liste après deux-points devient une suite de points."""
    t = net(t).rstrip(".")
    pts = [p.strip().rstrip(".") for p in re.split(r";\s+| — |(?<=\.)\s+(?=[A-Z])", t) if p.strip()]
    i = 0
    while i < len(pts) - 1:   # « Three weeks on. » : trop court pour un point, rattaché au suivant
        if len(pts[i].split()) < 4:
            pts[i:i + 2] = [pts[i] + ". " + pts[i + 1]]
        else:
            i += 1
    if len(pts) < 3:
        # « Kate confesses everything: hairline cracks everywhere, control slipping away, … »
        out = []
        for p in pts:
            m = re.match(r"(.*?):\s+(.*)$", p)
            if m and len(re.findall(r",(?![^()]*\))", m.group(2))) >= 2:
                out.append(m.group(1))
                out += [x.strip() for x in re.split(r",\s+(?![^()]*\))", m.group(2))]
            else:
                out.append(p)
        pts = out
    if len(pts) < 2:
        # « Maggie's lost past (…): the life she never had… » ; « Michael discloses the future (…) while Jack… »
        pts = re.split(r":\s+", pts[0], maxsplit=1) if ": " in pts[0] else re.split(r"\s+(?=while )", pts[0], maxsplit=1)
    pts = [p[0].upper() + p[1:] for p in pts]
    assert 1 <= len(pts) <= 7, pts   # un seul point : la carte se passe de la liste (voir moments)
    return pts


def vue_reserve(el):
    """Copie d'un élément telle que la page l'affiche avec le mot de passe (sans les versions
    factuelles « sans-reserve », visibles seulement sans lui)."""
    import copy
    c = copy.copy(el)
    for r in c.select(".sans-reserve"):
        r.decompose()
    return c


def visible(els):
    """Le premier élément que la page montre à tous (ni « reserve-seul »)."""
    return next(e for e in els if "reserve-seul" not in (e.get("class") or []))


def moments(soup):
    cartes = {"act1": [], "act2": []}
    table = soup.select_one("#texte-deroule table")
    for tr in table.find_all("tr")[1:]:
        td = tr.find_all("td")
        pages = txt(td[0])
        p0 = int(re.match(r"\d+", pages).group())
        a = acte(p0)
        nom_en, nom_fr = txt(lang(td[1], "en")), txt(lang(td[1], "fr"))
        # espace réservé : les points et le français ne gardent que ce que la page montre à tous ;
        # la version complète (avec la lecture interprétative) passe dans le détail, retiré sans mot de passe
        enj_en, enj_fr = txt(sans_reserve(lang(td[2], "en"))), txt(sans_reserve(lang(td[2], "fr")))
        enj_tout = txt(vue_reserve(lang(td[2], "en"))) if a_reserve(td[2]) else ""
        nom_q = nom_en[0] + nom_en[1:].lower() if nom_en.split()[0].isupper() else nom_en   # « THE five sisters' dance »
        ou = lieu(pages, a)
        carte = {
            "k": "moment|" + nom_en,
            "t": ACTES[a][0],
            "q": nom_q,
            "qq": "What happens?",
            "r": ou,
            "pts": points(enj_en),
            "fr": "<p><b>" + nom_fr + "</b> (" + pages.replace("-", "–") + ")</p><p>" + enj_fr + "</p>",
            "date": float(p0),
            "dl": ou,
            "ev": court(nom_q, 70),
        }
        if len(carte["pts"]) < 2:
            # sans sa lecture réservée, le moment tient en un point : réponse simple
            del carte["pts"]
            carte["r"] = enj_en.rstrip(".") + ". " + ou + "."
        if enj_tout:
            carte.update({"x": "<p>" + enj_tout + "</p>", "xrs": 1})
        cartes[a].append(carte)
    return cartes


def citations(soup):
    cit_c = {"act1": [], "act2": []}
    qui_c = {"act1": [], "act2": []}
    for e in soup.select("#citations-citations .cit-entry"):
        tete = e.select_one(".cit-head")
        num = txt(tete.select_one(".cit-num"))
        t_en = txt(lang(tete, "en"))
        t_fr = txt(lang(tete, "fr"))
        pages = next(txt(s) for s in tete.find_all("span", recursive=False) if "p." in s.get_text())
        pages = pages.strip("· ").replace("p.", "").strip()
        p0 = int(re.match(r"\d+", pages).group())
        a = acte(p0)
        bq = net(e.select_one(".bq").get_text(" "))
        for x, y in OCR.items():
            bq = bq.replace(x, y)
        cit = CIT[num]
        verifier_cit(cit, sans_guillemets(bq))
        cit = cit.replace(*TIRET)
        micros = e.select("p.micro")
        mots = net(micros[0].select_one(".w").get_text(" ")) if micros and micros[0].select_one(".w") else ""
        copie = html_de(micros[1].select_one("em")) if len(micros) > 1 and micros[1].select_one("em") else ""
        an_en = sans_prefixe(txt(e.select_one("p.analyse[data-lang=en]")), "Analysis.")
        an_fr = sans_prefixe(txt(e.select_one("p.analyse[data-lang=fr]")), "Analyse.")
        loc_fr = txt(visible(e.select("p.locator[data-lang=fr]")))
        loc_en = txt(visible(e.select("p.locator[data-lang=en]")))
        ou = lieu(pages, a)
        # espace réservé : le titre de la fiche, les mots, la phrase modèle et l'analyse sont des lectures :
        # la carte d'origine est réservée (« rs ») et garde tout son détail
        x = ("<p><b>The words.</b> " + mots + "</p>" if mots else "") + \
            ("<p><b>In an essay.</b> <em>" + copie + "</em></p>" if copie else "") + \
            "<p>" + phrases(an_en, 2) + "</p>" + \
            ("<p><i>En français :</i> " + phrases(an_fr, 1) + "</p>" if an_fr else "")
        cit_c[a].append({
            "k": "cit|" + num + "|" + t_en,
            "t": "Quotation",
            "q": t_en,
            "r": ou,
            "x": x,
            "rs": 1,
            "g": "cit-lieu",
            "cit": cit,
            "fr": "<p><b>" + t_fr + "</b> : " + loc_fr + "</p>",
            "date": float(p0),
            "dl": ou,
            "ev": t_en,
            "qc": t_en,
            "rc": ou,
        })
        parleur = re.split(r"\s*(?: —|:)\s", t_en)[0].strip()
        # carte publique jumelle : le locuteur (la partie du titre que la page montre à tous) et le
        # début de la localisation factuelle (« Her plea for the harvest dance ») -> acte et page
        qui_fr = re.split(r"\s*:\s", t_fr)[0].strip()
        quoi = re.split(r":\s| \(", loc_en)[0].strip()
        if parleur in ("Stage direction", "The farewell note") or quoi.startswith(parleur):
            q_pub = quoi
        else:
            q_pub = parleur + ": " + (quoi[0].lower() + quoi[1:] if quoi.split()[0] in ("The", "His", "Her", "What") else quoi)
        cit_c[a].append({
            "k": "citp|" + num,
            "t": "Quotation",
            "q": q_pub,
            "r": ou,
            "x": '<p class="pq-ctx">' + loc_en + "</p>",
            "g": "cit-lieu",
            "cit": cit,
            "fr": "<p><b>" + qui_fr + "</b> : " + loc_fr + "</p>",
            "date": float(p0),
            "dl": ou,
            "ev": court(q_pub, 70),
            "qc": court(q_pub, 70),
            "rc": ou,
        })
        if parleur in QUI:
            cit_html = "“" + cit + "”"
            qui_c[a].append({
                "k": "qui|" + num + "|" + t_en,
                "t": "Who says it?",
                "q": '<span class="pq-citq">' + cit_html + "</span>",
                "qq": "Who says it?",
                "r": QUI[parleur],
                "x": '<p class="pq-ctx">' + ou + "</p>",
                "g": "qui",
                "qc": court(cit_html),
                "rc": QUI[parleur],
            })
    return cit_c, qui_c


def extraire(html):
    soup = soupe(html)
    mom = moments(soup)
    cit, qui = citations(soup)
    unites = [{
        "id": "moments", "titre": "Dancing at Lughnasa: the key moments, in order", "court": "Key moments",
        "paquets": paquets([("Act One", mom["act1"]), ("Act Two", mom["act2"])]),
    }]
    for a in ("act1", "act2"):
        unites.append({
            "id": "cit-" + a,
            "titre": "Dancing at Lughnasa: quotations, " + ACTES[a][0],
            "court": "Quotations · " + ACTES[a][0],
            "paquets": paquets([("Quotations", cit[a]), ("Who says it?", qui[a])]),
        })
    liens = [
        {"ancre": "#citations-citations > h2[data-lang=en]", "unite": "cit-act1", "texte": "Learn these quotations by heart"},
        {"ancre": "#texte-deroule > h2[data-lang=en]", "unite": "moments", "texte": "Learn the key moments by heart"},
    ]
    return {"nom": NOM, "liens": liens, "unites": unites}
