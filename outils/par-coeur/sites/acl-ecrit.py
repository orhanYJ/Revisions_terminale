"""Cartes « Par cœur » du hub d'ACL écrit, tirées de acl-ecrit/index.html.

Deux unités :
- « Method » : l'épreuve (format, temps, ce qui est noté), le commentary (cinq étapes, PEA,
  trois pièges, Part A / Part B), l'essay (types de sujets et stratégie, cinq temps, PEEL, citer,
  pièges classiques), les amorces de phrases. Les listes deviennent des cartes « points clés ».
- « Critical toolkit » : les verbes d'analyse (nuance -> verbes) et le glossaire critique
  (terme -> définition, posée aussi à l'envers : définition -> terme).
L'Atelier (copies d'élève réécrites) n'est pas repris : ce n'est pas un savoir à apprendre par cœur.
Contenu en anglais (langue de l'épreuve), traduction du site dans le volet « En français ».
"""
import re
from commun import html_de, paquets
from _acl import txt, config, soupe, net, lang, court

NOM = "ACL écrit — méthode"
SOURCE = "acl-ecrit/index.html"
CONFIG = config()


def gras(li):
    """« <b>Situate the passage.</b> Where are we… » -> « Situate the passage »."""
    return net(li.find("b").get_text()).rstrip(".: ")


def segments(p):
    """« <b>1. Paraphrase</b>: … <b>2. …</b> » -> [(titre, suite), …]."""
    h = html_de(p)
    out = []
    for m in re.finditer(r"<b>(.*?)</b>(.*?)(?=<b>|$)", h, re.S):
        t = net(re.sub(r"<[^>]+>", "", m.group(1))).rstrip(".: ")
        t = re.sub(r"^\d+\.\s*", "", t)
        suite = net(re.sub(r"<[^>]+>", "", m.group(2))).lstrip(":— ").strip()
        out.append((t, suite))
    return out


def carte_pts(k, q, r, pts, x="", fr="", qq="What are the key points?"):
    t = {"epreuve": "The exam", "comm": "Commentary", "essay": "Essay"}[k.split("|")[0]]
    c = {"k": k, "t": t, "q": q, "qq": qq, "r": r, "pts": pts}
    if x:
        c["x"] = x
    if fr:
        c["fr"] = fr
    return c


def methode(soup):
    g_epreuve, g_comm, g_essay, g_amorces = [], [], [], []

    # --- l'épreuve
    fmt = soup.select_one("#epreuve-format p[data-lang=en]")
    f_txt = txt(fmt)
    for mot in ("coefficient of 20", "four hours", "in English"):
        assert mot in f_txt, mot
    g_epreuve.append({
        "k": "epreuve|format", "t": "The exam", "q": "The ACL written paper: weight, length, language?",
        "qq": "Three facts", "r": "Coefficient 20 · four hours · entirely in English.",
        "x": "<p>" + html_de(fmt) + "</p>",
        "fr": "<p>" + html_de(soup.select_one("#epreuve-format p[data-lang=fr]")) + "</p>",
    })
    note = soup.select_one("#epreuve-format .margin-note p[data-lang=en]")
    n_txt = txt(note)
    assert "Four pieces in four hours" in n_txt and "KP5" in n_txt
    g_epreuve.append(carte_pts(
        "epreuve|quatre", "Four pieces in four hours: which ones?",
        "One passage commentary and three essays.",
        ["Part A: a commentary on a passage printed on the paper (the Shakespeare play)",
         "Part B: an essay on the whole Shakespeare play, on a different question",
         "An essay on <i>Dancing at Lughnasa</i>", "An essay on <i>Brick Lane</i>"],
        x="<p>" + html_de(note) + "</p>",
        fr="<p>" + html_de(soup.select_one("#epreuve-format .margin-note p[data-lang=fr]")) + "</p>",
        qq="Name the four pieces."))
    g_epreuve.append({
        "k": "epreuve|kp5", "t": "The exam", "q": "A third essay rushed for lack of time (a few lines, notes, bullet points)…",
        "qq": "What happens to the mark?", "r": "It is capped at KP5.",
        "x": "<p>" + html_de(note) + "</p>",
        "fr": "<p>" + html_de(soup.select_one("#epreuve-format .margin-note p[data-lang=fr]")) + "</p>",
    })
    temps = soup.select("#epreuve-temps ul.dash li[data-lang=en]")
    temps_fr = soup.select("#epreuve-temps ul.dash li[data-lang=fr]")
    assert "55 min per essay" in txt(temps[0]) and "3 h 30" in txt(temps[0]) and "45 min" in txt(temps[1])
    g_epreuve.append({
        "k": "epreuve|temps", "t": "The exam", "q": "Timing: how long for each piece?",
        "qq": "Minutes per piece", "r": "Commentary 45 min, each essay 55 min (3 h 30 of writing); about 10 min to read and choose, about 20 min to proofread.",
        "x": "".join("<p>" + html_de(li) + "</p>" for li in temps[:3]),
        "fr": "".join("<p>" + html_de(li) + "</p>" for li in temps_fr[:3]),
    })
    rows = soup.select("#epreuve-notation table tr")[1:]
    g_epreuve.append(carte_pts(
        "epreuve|notation", "What is assessed: the four expectations",
        "Literary analysis first, not language alone.",
        ["<b>" + txt(lang(r.find_all("td")[0], "en")) + "</b> — " + txt(lang(r.find_all("td")[1], "en")) for r in rows],
        fr="<ul>" + "".join("<li><b>" + txt(lang(r.find_all("td")[0], "fr")) + "</b> — " + txt(lang(r.find_all("td")[1], "fr")) + "</li>" for r in rows) + "</ul>",
        qq="Name the four expectations."))

    # --- le commentary
    pc = soup.select_one("#methode-commentary")
    etapes = pc.select("ol.steps li")
    g_comm.append(carte_pts(
        "comm|etapes", "The commentary: the five steps", "Organised by ideas, not line by line.",
        [gras(lang(li, "en")) for li in etapes],
        x="<ol>" + "".join("<li>" + html_de(lang(li, "en")) + "</li>" for li in etapes) + "</ol>",
        fr="<ol>" + "".join("<li>" + html_de(lang(li, "fr")) + "</li>" for li in etapes) + "</ol>",
        qq="Name the five steps, in order."))
    pea = pc.select_one(".card.soft p[data-lang=en]")
    seg = segments(pea)
    assert [s[0] for s in seg] == ["Point", "Evidence", "Analysis"], seg
    g_comm.append(carte_pts(
        "comm|pea", "The model PEA paragraph", "Point, Evidence, Analysis.",
        ["<b>" + t + "</b> — " + s for t, s in seg],
        fr="<p>" + html_de(pc.select_one(".card.soft p[data-lang=fr]")) + "</p>",
        qq="What goes into each part?"))
    notes = pc.select(".margin-note, .method-note")
    pieges = [n for n in notes if "three traps" in txt(n)][0]
    seg = segments(pieges.select_one("p[data-lang=en]"))
    assert len(seg) == 3
    g_comm.append(carte_pts(
        "comm|pieges", "The commentary: the three traps", "Three ways to lose marks in Part A.",
        ["<b>" + t + "</b>: " + s for t, s in seg],
        fr="<p>" + html_de(pieges.select_one("p[data-lang=fr]")) + "</p>",
        qq="Name the three traps."))
    ab = [n for n in notes if "Part A and Part B" in txt(n)][0]
    ab_txt = txt(ab.select_one("p[data-lang=en]"))
    assert "stay inside the passage, word by word" in ab_txt
    g_comm.append({
        "k": "comm|partA", "t": "Commentary", "q": "Part A (the commentary) is judged on…",
        "qq": "What, exactly?", "r": "Your ability to stay inside the passage, word by word — keep broad readings for Part B.",
        "x": "<p>" + html_de(ab.select_one("p[data-lang=en]")) + "</p>",
        "fr": "<p>" + html_de(ab.select_one("p[data-lang=fr]")) + "</p>",
    })

    # --- l'essay
    pe = soup.select_one("#methode-essay")
    for tr in pe.select("table tr")[1:]:
        td = tr.find_all("td")
        typ = txt(lang(td[0], "en"))
        ex = net("".join(c if isinstance(c, str) else c.get_text() for c in td[1].contents
                         if isinstance(c, str) or c.get("data-lang") == "en"))
        strat = txt(lang(td[2], "en"))
        g_essay.append({
            "k": "essay|type|" + typ, "t": "Question type",
            "q": typ + ' <span class="pq-ex">(' + ex + ")</span>",
            "qq": "Strategy?", "r": strat, "g": "strategie",
            "fr": "<p><b>" + txt(lang(td[0], "fr")) + "</b> — " + txt(lang(td[2], "fr")) + "</p>",
            "qc": typ, "rc": court(strat, 110),
        })
    temps_e = pe.select("ol.steps li")
    g_essay.append(carte_pts(
        "essay|temps", "Building the essay in five moves", "A thesis-driven argument.",
        [gras(lang(li, "en")) for li in temps_e],
        x="<ol>" + "".join("<li>" + html_de(lang(li, "en")) + "</li>" for li in temps_e) + "</ol>",
        fr="<ol>" + "".join("<li>" + html_de(lang(li, "fr")) + "</li>" for li in temps_e) + "</ol>",
        qq="Name the five moves, in order."))
    assert "Point, Evidence, Explanation, Link" in txt(lang(temps_e[3], "en"))
    g_essay.append({
        "k": "essay|peel", "t": "Essay", "q": "PEEL (essay paragraph)", "qq": "What do the four letters stand for?",
        "r": "Point, Evidence, Explanation, Link.", "x": "<p>" + html_de(lang(temps_e[3], "en")) + "</p>",
        "fr": "<p>" + html_de(lang(temps_e[3], "fr")) + "</p>",
    })
    citer = [n for n in pe.select(".margin-note") if "quoting" in txt(n).lower()][0]
    c_en = citer.select_one("p[data-lang=en]")
    mots = [net(b.get_text()) for b in c_en.find_all("b")]
    assert mots == ["short", "exact", "grammatically embedded"], mots
    g_essay.append(carte_pts(
        "essay|citer", "Quoting like an A-Level: quotations must be…", "Three requirements.",
        ["<b>Short</b> — a few words are enough", "<b>Exact</b> — learnt by heart (no book for the essays)",
         "<b>Grammatically embedded</b> in your own sentence"],
        x="<p>" + html_de(c_en) + "</p>", fr="<p>" + html_de(citer.select_one("p[data-lang=fr]")) + "</p>",
        qq="Name the three requirements."))
    pieges = pe.select("ul.dash li[data-lang=en]")
    g_essay.append(carte_pts(
        "essay|pieges", "The essay: the classic pitfalls", "Four habits that sink an essay.",
        [gras(li) for li in pieges],
        x="<ul>" + "".join("<li>" + html_de(li) + "</li>" for li in pieges) + "</ul>",
        fr="<ul>" + "".join("<li>" + html_de(li) + "</li>" for li in pe.select("ul.dash li[data-lang=fr]")) + "</ul>",
        qq="Name the four pitfalls."))

    # --- amorces de phrases
    en = soup.select("#methode-amorces li[data-lang=en]")
    fr = soup.select("#methode-amorces li[data-lang=fr]")
    for le, lf in zip(en, fr):
        fonction = gras(le)
        amorces = net(html_de(le).split("</b>", 1)[1])
        g_amorces.append({
            "k": "amorce|" + fonction, "t": "Sentence stems", "q": fonction, "qq": "Give a sentence stem.",
            "r": amorces, "g": "amorce", "fr": "<p><b>" + gras(lf) + "</b></p>", "qc": fonction,
        })
    return [("The exam", g_epreuve), ("The commentary", g_comm), ("The essay", g_essay), ("Sentence stems", g_amorces)]


def outils(soup):
    groupes = []
    verbes = []
    for tr in soup.select("#outils-verbes table tr")[1:]:
        td = tr.find_all("td")
        nuance = txt(lang(td[0], "en"))
        v = txt(td[1])
        verbes.append({
            "k": "verbes|" + nuance, "t": "Analytical verbs", "q": nuance,
            "qq": "Which verbs, instead of “shows”?", "r": v, "g": "verbes",
            "fr": "<p>" + txt(lang(td[0], "fr")) + "</p>", "qc": nuance, "rc": court(v, 110),
            "inv": True, "qqi": "Which nuance do these verbs express?",
        })
    groupes.append(("Analytical verbs", verbes))
    pane = soup.select_one("#outils-glossaire")
    for h3 in pane.select("h3[data-lang=en]"):
        gloss = h3.find_next_sibling("div", class_="gloss")
        cartes = []
        for t in gloss.select(".term"):
            terme = txt(t.find("b"))
            d_en = txt(lang(t, "en"))
            cartes.append({
                "k": "gloss|" + terme, "t": "Critical term · " + txt(h3), "q": terme,
                "qq": "Definition?", "r": d_en, "g": "terme", "fr": "<p>" + txt(lang(t, "fr")) + "</p>",
                "inv": True, "qqi": "Which critical term?", "qc": terme, "rc": court(d_en, 110),
            })
        groupes.append(("Critical terms — " + txt(h3), cartes))
    return groupes


def extraire(html):
    soup = soupe(html)
    unites = [
        {"id": "methode", "titre": "Method — the exam, the commentary, the essay", "court": "Method",
         "paquets": paquets(methode(soup))},
        {"id": "outils", "titre": "Critical toolkit — analytical verbs and critical terms", "court": "Critical toolkit",
         "paquets": paquets(outils(soup))},
    ]
    liens = [
        {"ancre": "#outils-glossaire > h2[data-lang=en]", "unite": "outils", "texte": "Learn these terms by heart",
         "sous": "Apprendre par cœur : terme → définition, et à l'envers"},
        {"ancre": "#outils-verbes > h2[data-lang=en]", "unite": "outils", "texte": "Learn these verbs by heart",
         "sous": "Apprendre par cœur : des cartes qui reviennent jusqu'à ce que tu les saches"},
        {"ancre": "#methode-commentary > h2[data-lang=en]", "unite": "methode", "texte": "Learn the method by heart",
         "sous": "Apprendre par cœur : étapes, PEA, PEEL, pièges, amorces"},
        {"ancre": "#methode-essay > h2[data-lang=en]", "unite": "methode", "texte": "Learn the method by heart",
         "sous": "Apprendre par cœur : étapes, PEA, PEEL, pièges, amorces"},
    ]
    return {"nom": NOM, "liens": liens, "unites": unites}
