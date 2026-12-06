"""Cartes « Par cœur » de Brick Lane (Monica Ali), tirées de acl-bricklane/index.html.

Une unité par chapitre rédigé sur le site (chapitres 1 à 10), chacune avec (dans cet ordre de paquets) :
- les moments clés (après les citations) : une carte par scène du chapitre (le titre de la scène -> ce qu'elle montre,
  c'est-à-dire la phrase en gras du site ; détail = la scène entière), numérotée pour l'exercice
  « remettre dans l'ordre » (chapitre + scène / 100) ;
- les citations : une carte par fiche de la banque (citation courte à compléter, localisation par
  la scène ; détail = les mots à retenir, la phrase modèle, le début de l'analyse) ;
- « Who says it? » : la citation -> le personnage, pour les répliques et lettres des personnages
  (pas pour les phrases du narrateur, ni pour celles qui contiennent « thought Nazneen »).
Contenu en anglais (langue de l'épreuve), traduction du site dans le volet « En français ».
Les citations sont celles du site, déjà courtes (choix expliqué dans la banque).

Espace réservé : sans le mot de passe, la page ne montre que des faits. Un titre de scène interprétatif est
masqué (strong.reserve-seul) et remplacé par un titre factuel (strong.sans-reserve) : la carte « scene » (clé
et question = titre d'origine) devient réservée (« rs ») et sa jumelle publique « fait » prend le titre factuel
pour question, sa clé restant faite du titre d'origine. Les titres des citations sont masqués : chaque carte
« Quotation » est réservée et a une jumelle publique (localisation courte -> citation à compléter).
"""
import re
from commun import html_de, paquets
from _acl import txt, config, soupe, net, sans_guillemets, phrases, sans_prefixe, lang, court, verifier_cit, sans_reserve

NOM = "Brick Lane"
SOURCE = "acl-bricklane/index.html"
CONFIG = config()

# qui parle (numéro de fiche -> personnage), d'après le localisateur et l'analyse de chaque fiche
QUI = {
    "01": "Banesa, the midwife", "02": "Amma (Rupban)", "05": "Nazneen", "07": "Chanu", "08": "Nazneen",
    "09": "Chanu", "13": "Mumtaz", "18": "Mrs Islam", "19": "Chanu", "20": "Hasina (letter)",
    "21": "Amma (Rupban)", "22": "Nazneen", "26": "Mrs Azad", "30": "Nazneen", "31": "Nazneen",
    "32": "Amma, as reported by Mumtaz", "34": "Hasina (letter)", "35": "Hasina (letter)", "36": "Hasina (letter)",
    "37": "Renu (in Hasina's letter)", "38": "Shahana", "40": "Mrs Islam", "41": "Chanu", "44": "Karim",
    "46": "Amma (Rupban), in a dream",
}
# fiche 14 : la « citation » est un tiret (la réponse de Nazneen est imprimée comme un tiret) :
# carte de tête, pas de citation à compléter
SANS_CIT = {"14": ("How is Nazneen's reply printed?", "As a dash: neither husband nor wife says “pregnant”.")}


def cle_scene(pe, fortes):
    """Ce que montre la scène : la phrase entière qui porte le plus long passage en gras après le
    titre (la dernière phrase s'il n'y en a pas) ; une phrase très courte est précédée de la phrase
    d'avant, qui dit ce qui se passe."""
    corps = net(pe.get_text())
    corps = corps[len(net(pe.select_one(".vref").get_text())):].strip()
    corps = corps[len(net(fortes[0].get_text())):].strip()
    ph = re.split(r"(?<=[.!?])\s+(?=[A-Z“\"])", corps)
    autres = sorted((net(f.get_text()).rstrip(".:;, ") for f in fortes[1:]), key=lambda t: -len(t.split()))
    i = len(ph) - 1
    if autres:
        i = next(j for j, x in enumerate(ph) if autres[0] in x)
    cle = ph[i]
    if len(cle.split()) < 9 and i > 0:
        cle = ph[i - 1] + " " + cle
    return cle.rstrip(" :;,") if cle.rstrip()[-1] in ".!?" else cle.rstrip(" :;,") + "."


def scenes(pane, ch, visibles):
    """visibles : pour chaque scène (id du volet, rang), le texte anglais et le paragraphe français tels
    que la page les montre sans le mot de passe de l'espace réservé (lus avant le « unwrap » d'extraire)."""
    cartes = []
    en = pane.select("p.scene[data-lang=en]")
    fr = pane.select("p.scene[data-lang=fr]")
    assert len(en) == len(fr), pane["id"]
    for i, (pe, pf) in enumerate(zip(en, fr), 1):
        fortes = pe.find_all("strong")
        titre = net(fortes[0].get_text()).rstrip(".")
        cle = cle_scene(pe, fortes)
        # la scène sans son numéro ni son titre
        corps = str(pe)
        corps = re.sub(r'^<p[^>]*>\s*<span class="vref">.*?</span>\s*<strong[^>]*>.*?</strong>\s*', "", corps, flags=re.S)
        corps = re.sub(r"</p>\s*$", "", corps).strip()
        vref_fr = txt(pf.select_one(".vref"))
        corps_fr = re.sub(r'^<p[^>]*>\s*<span class="vref">.*?</span>\s*', "", str(pf), flags=re.S)
        corps_fr = re.sub(r"</p>\s*$", "", corps_fr).strip()
        ou = "Ch. %d, scene %d" % (ch, i)
        vis_en, vis_fr, reserve, titre_fait = visibles[(pane["id"], i)]
        titre_masque = "reserve-seul" in (fortes[0].get("class") or [])
        carte = {
            "k": "ch%d|scene|%s" % (ch, titre),
            "t": "Key moment · scene %d" % i,
            "q": titre,
            "qq": "What does this moment show?",
            "r": cle,
            "x": "<p>" + corps + "</p>",
            "g": "scene",
            "fr": "<p><b>" + vref_fr + "</b> " + corps_fr + "</p>",
            "date": ch + i / 100,
            "dl": ou,
            "ev": court(titre, 70),
        }
        if reserve:
            # espace réservé : ce que la scène « montre » (la réponse) est une phrase d'analyse masquée
            # sur la page -> carte réservée ; sinon, le détail complet est retiré sans mot de passe et le
            # français ne garde que ce que la page montre à tous
            if titre_masque or net(cle).rstrip(".") not in vis_en:
                carte["rs"] = 1
                # carte publique jumelle : ce qui se passe dans la scène, tel que la page le montre à tous
                fait = vis_en
                ph = re.split(r"(?<=[.!?])\s+(?=[A-Z“\"])", fait)
                r = ph[0]
                for x in ph[1:]:
                    if len(r) + len(x) > 230:
                        break
                    r += " " + x
                vf = re.sub(r'^<p[^>]*>\s*<span class="vref">.*?</span>\s*', "", str(vis_fr), flags=re.S)
                vf = re.sub(r"</p>\s*$", "", vf).strip()
                vf = re.sub(r'<(strong|span) class="[^"]*">', r"<\1>", vf)
                cartes.append({
                    "k": "ch%d|fait|%s" % (ch, titre),
                    "t": "Key moment · scene %d" % i,
                    "q": titre_fait or titre,
                    "qq": "What happens in this scene?",
                    "r": r.strip(),
                    "g": "fait",
                    "fr": "<p><b>" + vref_fr + "</b> " + vf + "</p>",
                    "date": ch + i / 100,
                    "dl": ou,
                    "ev": court(titre_fait or titre, 70),
                })
                if r != fait:
                    cartes[-1]["x"] = "<p>" + fait + "</p>"
            else:
                carte["xrs"] = 1
                vf = re.sub(r'^<p[^>]*>\s*<span class="vref">.*?</span>\s*', "", str(vis_fr), flags=re.S)
                vf = re.sub(r"</p>\s*$", "", vf).strip()
                vf = re.sub(r'<(strong|span) class="[^"]*">', r"<\1>", vf)
                carte["fr"] = "<p><b>" + vref_fr + "</b> " + vf + "</p>"
        carte["fr"] = re.sub(r'<strong class="reserve-seul">', "<strong>", carte["fr"])
        cartes.append(carte)
    return cartes


def citations(soup):
    par_ch = {}
    banque = soup.select_one("#citations-banque")
    ch = 0
    for el in banque.find_all(["h3", "div"], recursive=False):
        if el.name == "h3" and el.get("data-lang") == "en":
            ch = int(re.search(r"\d+", el.get_text()).group())
            continue
        if el.name != "div" or "cit-entry" not in el.get("class", []):
            continue
        num = txt(el.select_one(".cit-num"))
        t_en = txt(el.select_one(".cit-head b[data-lang=en]"))
        t_fr = txt(el.select_one(".cit-head b[data-lang=fr]"))
        bq = sans_guillemets(el.select_one(".bq").get_text(" "))
        loc_en = txt(el.select_one(".locator[data-lang=en]"))
        loc_fr = txt(el.select_one(".locator[data-lang=fr]"))
        assert loc_en.startswith("Ch. %d" % ch), (num, loc_en)
        micros = el.select("p.micro")
        mots = net(micros[0].select_one(".w").get_text(" ")) if micros and micros[0].select_one(".w") else ""
        copie = html_de(micros[1].select_one("em")) if len(micros) > 1 and micros[1].select_one("em") else ""
        an_en = sans_prefixe(txt(el.select_one(".analyse p[data-lang=en]")), "Analysis.")
        an_fr = sans_prefixe(txt(el.select_one(".analyse p[data-lang=fr]")), "Analyse.")
        # espace réservé : la phrase modèle et l'analyse (masquées sur la page sans mot de passe) ne vont
        # que dans le détail, retiré sans mot de passe (« xrs ») ; le français garde la localisation
        x = ("<p><b>The words.</b> " + mots + "</p>" if mots else "") + \
            ("<p><b>In an essay.</b> <em>" + copie + "</em></p>" if copie else "") + \
            "<p>" + phrases(an_en, 2) + "</p>" + \
            ("<p><i>En français :</i> " + phrases(an_fr, 1) + "</p>" if an_fr else "")
        fr = "<p><b>" + t_fr + "</b> : " + loc_fr + "</p>"
        lieu_court = loc_en.split(";")[0].rstrip(".")
        # le titre de la fiche est une analyse, masquée sur la page sans mot de passe : carte réservée
        carte = {"k": "cit|" + num + "|" + t_en, "t": "Quotation", "q": t_en, "x": x, "xrs": 1, "rs": 1, "fr": fr}
        # jumelle publique : la localisation (un fait) pour question, la citation à compléter
        fait = {"k": "cit|" + num + "|" + t_en + "|fait", "t": "Quotation", "q": loc_en, "r": "“" + bq + "”",
                "fr": "<p>" + loc_fr + "</p>"}
        if num in SANS_CIT:
            carte.update({"qq": SANS_CIT[num][0], "r": SANS_CIT[num][1],
                          "x": '<p class="pq-ctx">' + loc_en + "</p>" + x})
            fait.update({"q": lieu_court, "qq": SANS_CIT[num][0], "r": SANS_CIT[num][1],
                         "x": '<p class="pq-ctx">' + loc_en + "</p>"})
        else:
            verifier_cit(bq, bq)
            carte.update({"cit": bq, "r": loc_en, "g": "cit-lieu", "qc": t_en, "rc": court(lieu_court)})
            fait.update({"cit": bq, "qq": "Complete the quotation"})
        d = par_ch.setdefault(ch, {"cit": [], "qui": []})
        d["cit"].append(fait)
        d["cit"].append(carte)
        if num in QUI:
            cq = "“" + bq + "”"
            d["qui"].append({
                "k": "qui|" + num + "|" + t_en,
                "t": "Who says it?",
                "q": '<span class="pq-citq">' + cq + "</span>",
                "qq": "Who says it?",
                "r": QUI[num],
                "x": '<p class="pq-ctx">' + loc_en + "</p>",
                "g": "qui",
                "qc": court(cq),
                "rc": QUI[num],
            })
    return par_ch


def extraire(html):
    soup = soupe(html)
    # ce que la page montre à tous, scène par scène (avant de remettre les passages réservés dans le texte)
    visibles = {}
    for pane in soup.select("div.pane[id^=chapitres-ch]"):
        en = pane.select("p.scene[data-lang=en]")
        fr = pane.select("p.scene[data-lang=fr]")
        for i, (pe, pf) in enumerate(zip(en, fr), 1):
            tf = pe.select_one("strong.sans-reserve")
            # le texte de la scène que tous voient, sans son numéro ni son titre
            corps = sans_reserve(pe)
            corps.select_one(".vref").decompose()
            corps.find("strong").decompose()
            visibles[(pane["id"], i)] = (net(corps.get_text()), sans_reserve(pf),
                                         bool(pe.select(".reserve-seul") or pf.select(".reserve-seul")),
                                         net(tf.get_text()).rstrip(".") if tf else None)
    # les remplacements factuels (sans-reserve) n'existent pas avec le mot de passe
    for s in soup.select(".sans-reserve"):
        s.decompose()
    # espace réservé : les passages masqués sans mot de passe restent dans les cartes, à l'identique
    for s in soup.select("span.reserve-seul"):
        if s.get("class") == ["reserve-seul"]:
            s.unwrap()
    cit = citations(soup)
    unites, liens = [], []
    for pane in soup.select("div.pane[id^=chapitres-ch]"):
        ch = int(pane["id"].rsplit("ch", 1)[1])
        if not pane.select("p.scene[data-lang=en]"):
            continue   # chapitre pas encore rédigé
        c = cit.get(ch, {"cit": [], "qui": []})
        unites.append({
            "id": "ch%d" % ch,
            "titre": "Brick Lane: Chapter %d" % ch,
            "court": "Chapter %d" % ch,
            "paquets": paquets([
                ("Quotations", c["cit"]),
                ("Who says it?", c["qui"]),
                ("Key moments", scenes(pane, ch, visibles)),
            ]),
        })
        liens.append({"ancre": "#%s > h2[data-lang=en]" % pane["id"], "unite": "ch%d" % ch,
                      "texte": "Learn this chapter by heart"})
    vus = {u["id"] for u in unites}
    assert set("ch%d" % c for c in cit) <= vus, "citations d'un chapitre sans scènes"
    liens.append({"ancre": "#citations-banque > h2[data-lang=en]", "unite": "ch1", "texte": "Learn these quotations by heart"})
    return {"nom": NOM, "liens": liens, "unites": unites}
