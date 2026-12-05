"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 4 : « The Arctic: the route of the future? »
(parties III.1 et III.2 du thème).

Vidéo en anglais, même chaîne que les séries d'histoire : outils/serie-philo/generer.py g1_4 ; sortie dans dnl/serie/.
Pas de globe animé pour G1 : les cartes du chapitre sont des images (dnl/serie/img/g1-carte-*-en.jpg, type tableau,
travelling de `de` à `a` = [zoom, fx, fy]).
Contenu : CHAPTERS.G1 du site, idées III.1.1 à III.2.2 (8 idées : idée → exemple situé → une phrase de lien), et les
données de G1_WS (g2ws9 : Gricius, 18 mars 2021 ; g2ws10 : The Guardian, Nuuk, 30 janvier 2025, et le plan du sujet
« The benefits of the emergence of new maritime routes in the Arctic far outweigh the constraints »).
Règles : aucune mention d'un cours, d'une classe, d'un professeur ou d'une étude de documents ; seuls les faits du
chapitre. Photos : Wikimedia Commons (licences dans les légendes et CREDITS).
Plan de la série G1 : 1 A maritime world · 2 Riches of the sea · 3 EEZs, choke points and the high seas · 4 The Arctic ·
5 Claims and sea power · 6 France, a great maritime power · 7 Geography at the exam · 8 Recap.
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-4"
NOTION = "Maritime Areas and Geopolitics"
NUM = 4
TITRE = "The Arctic: the route of the future?"
SUIVANT = "Episode 5 · Claims and sea power"
RYTHME = "vivant"
PRONONCIATION = {"Gricius": "Grit-see-us", "Ikävalko": "Ee-ka-val-ko", "Qujaukitsoq": "Koo-yow-kit-sok",
                 "Vittus": "Vit-tus", "Clemensen": "Kleh-men-sen", "Murmansk": "Moor-mansk",
                 "Christophe de Margerie": "Kris-tof de Mar-zhe-ree", "Nuuk": "Nook", "Bering": "Bair-ing",
                 "LNG": "L, N, G", "NWP": "N, W, P"}

CARTE_LEG = "Map: {} · Natural Earth data"
ARCTIQUE = "the Arctic shipping routes"


def hbarres(cats, c, xmax, w_px, ep=34):
    """Barres horizontales (de haut en bas) : une droite épaisse par catégorie, l'étiquette donnée juste après le bout
    de la barre (centre de l'étiquette calculé d'après sa longueur : 11,5 px par caractère à 21 px)."""
    n, pxu, el = len(cats), (w_px - 86 - 26) / xmax, []
    for i, (lab, v, coul) in enumerate(cats):
        y = n - i
        demi = (len(lab) * 11.5 + 20) / 2 / pxu
        el.append(dict(type="droite", pts=[[0.55, y], [max(0.9, v), y]], c=coul or c, ep=ep, dur=0.8, lbl=lab,
                       lp=[max(0.9, v) + 0.6 + demi, y]))
    return el


# brise-glace (The Guardian, 30 janvier 2025 ; nucléaires : huit en 2026)
BRISE_GLACE = [("Russia: at least 50", 50, "ca"), ("Russia, able to work in the Arctic: at least 13", 13, "ca"),
               ("Russia, nuclear: 8 (2026)", 8, "ca"), ("China, suited to the Arctic: 4", 4, "or"),
               ("Denmark: none (January 2025)", 0, "el")]

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="aube", humeur="mystere", carton=False, beats=[
        "{ph1}August 2017. A Russian tanker built for liquefied natural gas sails from Norway for South Korea. "
        "Its name: the Christophe de Margerie. And it goes north. Over the top of Russia.",
        "{q1}No icebreaker in front of it. Six and a half days to cross the Arctic route: a record.",
        "{-q1}{q2}So, is the ice opening the route of the future? And who will control it?",
        "{-q2}{-ph1}{plan}This is episode four. {plan.1}First, how melting ice opens three new routes. "
        "{plan.2}Then what these routes promise… {plan.3}and what still holds them back. "
        "{plan.4}Then the race for the Arctic: icebreakers, Greenland, and the people who live there. "
        "{plan.5}And the example of the Northwest Passage, with an exam question for you at the end.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph1": dict(type="tableau", img="g1-e4-margerie", de=[1.0, .4, .55], a=[1.25, .3, .62],
                    legende="The LNG tanker Christophe de Margerie · photo kremlin.ru, Wikimedia Commons, CC BY-SA 4.0"),
        "q1": dict(type="question", t="Six and a half days. No icebreaker.", bande=True),
        "q2": dict(type="question", t="The route of the future?", bande=True),
        "plan": dict(type="liste", titre="Episode 4 · the plan", items=[
            "III.1 · Melting ice opens three new routes", "III.1 · What the routes promise",
            "III.1 · What still holds them back", "III.1 · Icebreakers, Greenland and the people of the Arctic",
            "III.2 · The Northwest Passage, and your turn"], x=170, y=130, w=940),
        "titre": dict(type="titre", sur="DNL Geography · G1 · Episode 4", t="The Arctic: the route of the future?",
                      sous="Part III · the emergence of new shipping routes"),
    }),

    # ================================================================ vue d'ensemble : la carte
    dict(id="carte", chap="A new ocean", fond="nuit", humeur="lumiere",
         retenir="Key term · the Arctic: the polar region around the North Pole; its snow and ice cover varies with the seasons. Seen from the pole, it is the short cut between Europe, Asia and North America.",
         beats=[
        "{syn}Look first at the map of the whole theme. The great highways of the sea, in thick blue, go south: through Suez, through Panama. "
        "And right at the top, a thin dotted line: the Arctic routes. Still a thin line. But it is the one everyone watches.",
        "Remember the last episode: these southern routes depend on a few choke points, Suez, Bab el-Mandeb, Malacca. "
        "Close Suez or Bab el-Mandeb, and ships sail thousands of extra miles round the Cape of Good Hope. So a route over the top of the world is tempting.",
        "{-syn}{arc}Now turn the globe and look from above, from the North Pole. "
        "In the middle, the Arctic Ocean. All around it: Russia, Norway, Iceland, Greenland, which belongs to Denmark, Canada and Alaska, in the USA.",
        "Seen from here, you understand the stake at once: Europe, Asia and North America are all gathered around the same ocean. "
        "The shortest way between them is not round the south. It is across the top.",
        "{-arc}{def1}So, the key term. The Arctic is {!the polar region}the polar region of the Earth that surrounds the North Pole. "
        "{def1.1}And its snow and ice cover varies with the seasons. That is the whole story of this episode: the ice is changing. "
        "Learn this definition by heart: it is a key term, and a one-sentence definition is the best way to open an answer about the Arctic.",
    ], vis={
        "syn": dict(type="tableau", img="g1-carte-synth-en", de=[1.05, .5, .45], a=[1.7, .42, .12],
                    legende=CARTE_LEG.format("synthesis of the theme · the Arctic routes")),
        "arc": dict(type="tableau", img="g1-carte-arctic-en", de=[1.25, .5, .47], a=[1.45, .5, .45],
                    legende=CARTE_LEG.format(ARCTIQUE)),
        "def1": dict(type="def", cles=["polar", "Pole", "seasons"], terme="Key term · the Arctic",
                     t="The polar region of the Earth that surrounds the North Pole.",
                     etape="Its snow and ice cover varies with the seasons", x=170, y=200, w=940),
    }),

    # ================================================================ III.1.1 : trois routes
    dict(id="routes", chap="III.1 · Three new routes", fond="nuit", humeur="lumiere",
         retenir="Global warming melts the sea ice and opens three routes: the Northern Sea Route (Northeast Passage, along Russia) · the Northwest Passage (Canadian Arctic archipelago) · the Transpolar Sea Route (across the pole, still in the future). August 2017: the Christophe de Margerie, Norway → South Korea, 6.5 days, no icebreaker.",
         beats=[
        "{def2}Idea one. Global warming is {!melting the sea ice}melting the Arctic sea ice. "
        "{def2.1}And as it melts, it opens three new shipping routes. Let's follow them on the map.",
        "{-def2}{nsr}The first one, in red: the Northeast Passage, also called the Northern Sea Route. It runs along the coast of Russia, "
        "from the Bering Strait, between Russia and Alaska, all the way to the Russian bases of Murmansk.",
        "{-nsr}{nwp}The second one, in blue: the Northwest Passage. It goes through the Canadian Arctic archipelago, "
        "a maze of islands north of Canada, towards Greenland.",
        "{-nwp}{tps}And the third one, in green dashes: the Transpolar Sea Route, straight across the North Pole. "
        "That one is still in the future.",
        "{-tps}{rai}{rai.1}A region once considered impassable now attracts renewed interest. Why? Gabriella Gricius, writing in 2021, gives the list. "
        "Shorter transit times. {rai.2}Resource extraction. {rai.3}Military activity. "
        "{rai.4}And regional shipping, fishing and tourism. {rai.5}Russia, for its part, builds and refurbishes ports along its coast. "
        "So these routes are not just lines on a map. They are significant challenges, and opportunities, for the whole international community.",
        "{-rai}{ph2}Now the example, the tanker we started with: the Northern Sea Route, August 2017. "
        "{m17}{m17.1}The Russian LNG tanker Christophe de Margerie crosses it {m17.2}without an icebreaker escort, {m17.3}in a record six and a half days, from Norway to South Korea. "
        "{-m17}This shows that melting ice is turning the Arctic into a real shipping route.",
    ], vis={
        "m17": dict(type="liste", titre="The Northern Sea Route, August 2017", petit=True, bande=True, x=60, y=120, w=600, items=[
            "The Russian LNG tanker Christophe de Margerie", "No icebreaker escort", "A record 6.5 days, Norway → South Korea"]),
        "def2": dict(type="def", cles=["melting", "three"], terme="Global warming and the Arctic",
                     t="Global warming is melting the Arctic sea ice…", etape="… and opening three new shipping routes", x=170, y=200, w=940),
        "nsr": dict(type="tableau", img="g1-carte-arctic-en", de=[1.15, .5, .5], a=[1.9, .5, .56],
                    legende=CARTE_LEG.format(ARCTIQUE + " · the Northern Sea Route")),
        "nwp": dict(type="tableau", img="g1-carte-arctic-en", de=[1.15, .5, .45], a=[1.9, .52, .3],
                    legende=CARTE_LEG.format(ARCTIQUE + " · the Northwest Passage")),
        "tps": dict(type="tableau", img="g1-carte-arctic-en", de=[1.3, .5, .4], a=[1.9, .5, .45],
                    legende=CARTE_LEG.format(ARCTIQUE + " · the Transpolar Sea Route")),
        "rai": dict(type="liste", titre="Why states want the new Arctic lanes (Gricius, 2021)",
                    cles=["Shorter", "Resource", "Military", "fishing", "ports"], items=[
            "Shorter transit times between Europe, Asia and North America", "Resource extraction: ores and fuels",
            "Military activity", "Regional shipping, fishing and tourism", "Russia builds and refurbishes ports along its coast"],
                    x=150, y=130, w=980),
        "ph2": dict(type="tableau", img="g1-e4-margerie", de=[1.1, .45, .55], a=[1.3, .3, .62],
                    legende="The LNG tanker Christophe de Margerie · photo kremlin.ru, Wikimedia Commons, CC BY-SA 4.0"),
    }),

    # ================================================================ III.1.2 : les promesses
    dict(id="promesses", chap="III.1 · What the routes promise", fond="nuit", humeur="lumiere",
         retenir="Benefits: a major short cut between Europe, Asia and North America (great interest for China) · massive ores and fuels for Canada, Russia, Norway, the USA · ports, jobs and cities for poor, remote regions. The NWP could save up to two weeks between Europe and Asia: one reason for Trump's interest in Greenland, January 2025.",
         beats=[
        "{pro}Idea two. Arctic routes promise three things. "
        "{pro.1}Shorter voyages: they are a major short cut between Europe, Asia and North America, of great commercial interest, especially for China. "
        "{pro.2}Resources: the region holds massive reserves of ores and fuels, which would boost the growth of the neighbouring countries: Canada, Russia, Norway and the USA. "
        "{pro.3}And development: new ports, jobs and cities could develop poor and remote regions, and put them at the centre of attention.",
        "Notice the three scales here. The world scale: a new link between the great centres of the global economy. "
        "The national scale: the growth of the Arctic states. And the local scale: remote regions that could finally develop.",
        "{-pro}{gr}The example: the Northwest Passage. Look where it runs: right past Greenland. "
        "It could slash shipping times between Europe and Asia by thousands of miles…",
        "{-gr}{deux}… or by as much as {!two weeks}two weeks. "
        "{deux.1}And that is one of the main reasons why Donald Trump took such an interest in Greenland, on its route, in January 2025. "
        "This shows that shorter routes give the Arctic a new strategic value.",
    ], vis={
        "pro": dict(type="liste", titre="What Arctic routes promise", cles=["short cut", "ores", "jobs"], items=[
            "A major short cut between Europe, Asia and North America, of great interest for China",
            "Massive reserves of ores and fuels: growth for Canada, Russia, Norway and the USA",
            "New ports, jobs and cities for poor, remote regions"], x=150, y=150, w=980),
        "gr": dict(type="tableau", img="g1-carte-arctic-en", de=[1.3, .48, .35], a=[2.2, .45, .28],
                   legende=CARTE_LEG.format(ARCTIQUE + " · Greenland and the Northwest Passage")),
        "deux": dict(type="mot", t="Up to two weeks", g="saved between Europe and Asia by the Northwest Passage", y=250, taille=100),
    }),

    # ================================================================ III.1.3 : les contraintes
    dict(id="contraintes", chap="III.1 · What holds them back", fond="guerre", humeur="tension",
         retenir="Constraints: unpredictable seas, a severe climate, high costs, no infrastructure. Open only in late summer; expensive icebreakers. NWP: no big markets, no ports of call (“a very risky area for navigating”, Ikävalko). Greenland: no big roads, no trains (“it's going to cost a lot of money”, Clemensen, Royal Arctic Line, Greenland's national shipping company).",
         beats=[
        "{obs}Idea three. And yet, the Arctic still has many obstacles. Four of them. "
        "{obs.1}Unpredictable seas. {obs.2}A severe climate. {obs.3}High costs. {obs.4}And a lack of infrastructure.",
        "{-obs}{ete}The routes are only open for a short period, {!in late summer}in late summer. "
        "{ete.1}And expensive icebreakers must clear the way for the other ships.",
        "{-ete}{vide}Along the Northwest Passage, there are no big markets, and no ports of call, to refuel or to repair. "
        "Think about what that means for a ship: if something breaks, there is nowhere to stop. And no big market means no cargo to load or unload on the way. "
        "{vide.1}For Johanna Ikävalko, director of the Arctic Centre, it remains…",
        "{-vide}",
        ("C", "a very risky area for navigating", "c_ika"),
        "{-c_ika}{grl}The example: Greenland. {grl.1}The island has no big road network, and no trains. "
        "{grl.2}So everything travels by sea or by air. And the man who runs Royal Arctic Line, Greenland's national shipping company, Niels Clemensen, warns:",
        "{-grl}",
        ("C", "it's going to cost a lot of money", "c_cle"),
        "{-c_cle}{li3}This shows that the lack of infrastructure makes Arctic development expensive.",
    ], vis={
        "obs": dict(type="liste", titre="The obstacles of the Arctic", cles=["Unpredictable", "severe", "costs", "infrastructure"], items=[
            "Unpredictable seas", "A severe climate", "High costs", "A lack of infrastructure"], x=150, y=150, w=980),
        "ete": dict(type="note", terme="A short season", cles=["late summer", "icebreakers"],
                    t="The routes are open only for a short period, in late summer.",
                    etape="Expensive icebreakers must clear the way for the other ships", x=170, y=200, w=940),
        "vide": dict(type="note", terme="Along the Northwest Passage", cles=["markets", "ports of call"],
                     t="No big markets, and no ports of call to refuel or repair.",
                     etape="Johanna Ikävalko, director of the Arctic Centre", x=170, y=200, w=940),
        "c_ika": dict(type="cit", a="Johanna Ikävalko", o="director of the Arctic Centre", x=200, y=210, w=880),
        "grl": dict(type="liste", titre="Greenland", items=[
            "No big road network, and no trains", "Everything travels by sea or by air"], x=150, y=150, w=980),
        "li3": dict(type="mot", t="Expensive to develop", g="the lack of infrastructure makes the Arctic costly", y=250, taille=96),
        "c_cle": dict(type="cit", a="Niels Clemensen", o="head of Royal Arctic Line, Greenland's national shipping company", x=200, y=210, w=880),
    }),

    # ================================================================ à toi (rapide)
    dict(id="check", chap="Quick check", fond="aube", humeur="calme",
         retenir="The Northwest Passage: a benefit (up to two weeks saved between Europe and Asia) ≠ a constraint (no ports of call, open only in late summer).",
         beats=[
        "{ex1}Quick check, before we go on. {!Your turn}Your turn. Give one benefit and one constraint of the Northwest Passage, "
        "each with a precise fact.",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{cl1}Here is one possible answer. {cl1.g}A benefit: it could save up to two weeks between Europe and Asia. "
        "{cl1.d}A constraint: there are no ports of call to refuel or repair, and it is open only in late summer. "
        "Keep these two lists in mind: you will need them at the end of the episode.",
    ], vis={
        "ex1": dict(type="exo", niveau="quiz", titre="Give one benefit and one constraint of the Northwest Passage, each with a precise fact.",
                    src="Question written for this video", enonce=["Think: time saved? ports? the season?"]),
        "pa1": dict(type="pause", t="One benefit, one constraint, each with a precise fact.",
                    sous="Pause the video, answer, then play on.", y=380),
        "cl1": dict(type="cols", g="A benefit", gq="up to two weeks saved between Europe and Asia",
                    d="A constraint", dq="no ports of call to refuel or repair; open only in late summer", vs="≠",
                    repere="The Northwest Passage"),
    }),

    # ================================================================ III.1.4 : de la coopération à la compétition
    dict(id="rivalite", chap="III.1 · From cooperation to rivalry", fond="guerre", humeur="tension",
         retenir="The Arctic: once a region of cooperation and low tensions, now an area of competition between the USA, China and Russia. Three concerns: sovereignty · transnational crime (→ border control, military presence) · the Russia–China relationship (China funds, Russia gives access; the USA builds up “just in case”).",
         beats=[
        "{def3}Idea four. The Arctic was traditionally a region of {!cooperation}cooperation and low tensions. "
        "{def3.1}It is increasingly seen as an area of geopolitical competition, between the United States, China and Russia.",
        "{-def3}{inq}{inq.1}Gabriella Gricius sees three concerns. "
        "Sovereignty: it is unclear who decides who may pass through the new routes, and under what standards. And unclear rules lead to misunderstandings. "
        "{inq.2}Transnational crime: unknown ships may bring illegal fishing, or trafficking. So the Arctic states, especially Canada and Russia, "
        "must control their northern borders… and that means more military presence. "
        "{inq.3}And the third concern: the relationship between Russia and China.",
        "{-inq}Is conflict inevitable, then? Not necessarily: new lanes and ports do not mean more tension in themselves; their consequences may. "
        "And as Gricius puts it:",
        ("C", "There is still time to prepare.", "c_tim"),
        "{-c_tim}{nsr2}The example: the Northern Sea Route, along Russia. Here, China provides funding and technology, and Russia provides access. "
        "A potential alliance… that worries the United States.",
        "{-nsr2}And the USA may build up its military strength in the Arctic,",
        ("C", "just in case", "c_jic"),
        "{-c_jic}{li4}This shows that Arctic routes are becoming a field of great-power rivalry.",
    ], vis={
        "def3": dict(type="def", cles=["cooperation", "competition"], terme="The Arctic, a changing region",
                     t="Traditionally a region of cooperation and low tensions…",
                     etape="… increasingly an area of competition between the USA, China and Russia", x=170, y=200, w=940),
        "inq": dict(type="liste", titre="Three concerns (Gricius, 2021)", cles=["Sovereignty", "crime", "Russia"], items=[
            "Sovereignty: who decides who may pass, and under what standards?",
            "Transnational crime: illegal fishing, trafficking → border control, more military presence",
            "The Russia–China relationship"], x=150, y=150, w=980),
        "nsr2": dict(type="tableau", img="g1-carte-arctic-en", de=[1.3, .5, .55], a=[2.0, .52, .58],
                     legende=CARTE_LEG.format(ARCTIQUE + " · the Northern Sea Route")),
        "c_jic": dict(type="cit", a="Gabriella Gricius", o="2021 · on the USA in the Arctic", x=200, y=210, w=880),
        "li4": dict(type="mot", t="A field of rivalry", g="the USA · China · Russia", y=220, taille=96),
        "c_tim": dict(type="cit", a="Gabriella Gricius", o="18 March 2021", x=200, y=210, w=880),
    }),

    # ================================================================ III.1.5 : les brise-glace
    dict(id="briseglace", chap="III.1 · The icebreaker race", fond="nuit", humeur="tension",
         retenir="Icebreakers command access to the Arctic (routes, search and rescue, minerals). Russia: at least 50, at least 13 for the Arctic, 8 nuclear in 2026, bases near Murmansk. China: 4 suited to the Arctic. Denmark: none in January 2025, yet responsible for Greenland's defence; Trump does not rule out force (The Guardian, 30 January 2025).",
         beats=[
        "{def4}Idea five. In the Arctic, owning icebreakers {!commands access}commands access to everything: "
        "{def4.1}from shipping routes, to search and rescue, to minerals. So icebreakers have become a new front in the competition between the great powers. "
        "Why? Remember the constraint: the routes are open only in late summer, and icebreakers must clear the way. "
        "So whoever has the icebreakers decides who gets through, and when. In the Arctic, the icebreaker is the key to the door.",
        "{-def4}{grc}So the race is on, and it has a target: Greenland. {grc.1}It lies on the route of the Northwest Passage. "
        "{grc.2}Denmark is responsible for its defence… but in January 2025, it had no icebreaker at all. "
        "{grc.3}And Donald Trump has not ruled out using military force to get it.",
        "{-grc}And Johanna Ikävalko, director of the Arctic Centre, gives this warning:",
        ("C", "the world order will actually start to evolve from the Arctic", "c_ord"),
        "{-c_ord}{bg}Now the example: Russia. The figures, reported by The Guardian, on the thirtieth of January 2025. "
        "{bg.1}Russia has at least fifty icebreakers. {bg.2}At least thirteen of them can operate in the Arctic, "
        "{bg.3}and seven of them were nuclear: there are eight in 2026. {bg.4}China has four icebreakers suited to the Arctic. "
        "{bg.5}And Denmark, in January 2025: none.",
        "{-bg}{ark}So Russia dominates. Here is one of its nuclear icebreakers, in the ice. "
        "{ark.1}And Russia has more: a network of ports and military bases.",
        "{-ark}{mu}Look at the map: the military bases near Murmansk, at the western end of the Northern Sea Route. "
        "This shows that icebreakers give Russia a lead in controlling access to the Arctic.",
    ], vis={
        "def4": dict(type="def", cles=["access", "front"], terme="Icebreakers, a new front of power",
                     t="Owning icebreakers commands access to everything in the Arctic.",
                     etape="Shipping routes · search and rescue · minerals", x=170, y=200, w=940),
        "bg": dict(type="graphe", titre="Icebreakers (The Guardian, 30 January 2025; nuclear: 2026)", x=120, y=110, w=1040, h=520,
                   ax=dict(x=[0, 100], y=[0.3, 5.7], gx=[], gy=[], lx="", ly=""), el=hbarres(BRISE_GLACE, "ca", 100, 1040)),
        "ark": dict(type="tableau", img="g1-e4-arktika", de=[1.0, .5, .55], a=[1.25, .55, .55],
                    legende="A Russian nuclear icebreaker · photo Abarinov, Wikimedia Commons, public domain"),
        "mu": dict(type="tableau", img="g1-carte-arctic-en", de=[1.3, .45, .55], a=[2.6, .39, .54],
                   legende=CARTE_LEG.format(ARCTIQUE + " · Murmansk")),
        "grc": dict(type="liste", titre="Greenland, a target", items=[
            "On the route of the Northwest Passage", "Denmark, responsible for its defence: no icebreaker in January 2025",
            "Trump has not ruled out using military force to get it (The Guardian, 30 January 2025)"], x=150, y=150, w=980),
        "c_ord": dict(type="cit", a="Johanna Ikävalko", o="director of the Arctic Centre · The Guardian, 30 January 2025", x=200, y=210, w=880),
    }),

    # ================================================================ III.1.6 : l'environnement et les peuples
    dict(id="environnement", chap="III.1 · A fragile world", fond="aube", humeur="calme",
         retenir="Potentially irreversible impacts: more carbon emissions could speed up the melting, or stop it (unpredictable) · fragile ecosystem · indigenous communities · an oil spill in the ice. Greenland's rural communities: hunting and fishing already affected; icebreakers “would ruin their way of living” for some (Vittus Qujaukitsoq).",
         beats=[
        "{def5}Idea six. The opening of the Arctic has {!potentially irreversible}potentially irreversible environmental impacts. "
        "{def5.1}More carbon emissions in the polar region could accelerate the melting of the sea ice… or stop it. The effects of climate change are unpredictable.",
        "{-def5}{ris}What is at risk? {ris.1}A fragile polar ecosystem. {ris.2}Indigenous communities, which could suffer serious disruption. "
        "{ris.3}And an oil spill in the ice would be a huge risk. "
        "Now remember the promise of the Arctic: ores and fuels. That is the paradox. The more the ice melts, the more resources can be reached… "
        "and the greater the risk of an oil spill in the ice.",
        "{-ris}{vil}The example: the rural communities of Greenland. {vil.1}Melting ice and unpredictable weather already affect hunting and fishing. "
        "{vil.2}Vittus Qujaukitsoq heads Greenland's association of professional fishers and hunters. "
        "For him, icebreakers would help some small fishing boats out to sea. {vil.3}But others think they…",
        "{-vil}",
        ("C", "would ruin their way of living", "c_qu"),
        "{-c_qu}{li6}This shows that local ways of life are at risk.",
    ], vis={
        "def5": dict(type="def", cles=["irreversible", "unpredictable"], terme="The environment at risk",
                     t="The opening of the Arctic has potentially irreversible environmental impacts.",
                     etape="More emissions could speed up the melting of the ice, or stop it: the effects are unpredictable", x=170, y=200, w=940),
        "ris": dict(type="liste", titre="What could suffer", cles=["ecosystem", "Indigenous", "oil spill"], items=[
            "The fragile polar ecosystem", "Indigenous communities: serious disruption",
            "An oil spill in the ice: a huge risk"], x=150, y=150, w=980),
        "vil": dict(type="liste", titre="Greenland's rural communities", items=[
            "Melting ice and unpredictable weather already affect hunting and fishing",
            "Vittus Qujaukitsoq (fishers and hunters): icebreakers would help some small boats out to sea",
            "… but others fear the opposite"], marques=["1", "2", "3"], x=150, y=150, w=980),
        "c_qu": dict(type="cit", a="Some of Greenland's fishers and hunters", o="on icebreakers", x=200, y=210, w=880),
        "li6": dict(type="mot", t="Ways of life at risk", g="the price of the opening of the Arctic", y=250, taille=96),
    }),

    # ================================================================ III.2.1 : le passage du Nord-Ouest
    dict(id="passage", chap="III.2 · The Northwest Passage", fond="nuit", humeur="mystere",
         retenir="The NWP: Atlantic ↔ Pacific along the northern coast of North America, through the Canadian Arctic archipelago, instead of the Panama Canal. Traffic already grows as the sea ice shrinks; Greenland will matter. Status disputed: Canada says Canadian waters ≠ the USA says an international strait.",
         beats=[
        "{ph3}Part three point two: the example of the Northwest Passage. Here it is, seen from space, in the summer of 2016: "
        "the islands of the Canadian Arctic, with almost no ice between them.",
        "{-ph3}{def6}Idea seven. The Northwest Passage is a {!short cut}short cut between the Atlantic and the Pacific. "
        "{def6.1}It runs along the northern coast of North America, through the Canadian Arctic archipelago: instead of the traditional passage, the Panama Canal.",
        "Remember Panama, opened in 1914: for more than a century, it has been the way from the Atlantic to the Pacific. Now the ice offers a second way, much further north. "
        "{-def6}{nwp2}Its traffic is already growing, because the extent of sea ice is diminishing. "
        "And look at its eastern end: Greenland, on the route of the passage, is likely to play an important role in its future.",
        "{-nwp2}{st}{st.g}But whose passage is it? The example: the Canadian Arctic archipelago. "
        "Canada maintains that the Northwest Passage, through its islands, is part of Canadian waters. "
        "{st.d}The United States contests this, and sees it as an international strait, where ships pass freely.",
        "{-st}{li7}This shows that new Arctic routes raise disputes over who controls passage.",
    ], vis={
        "ph3": dict(type="tableau", img="g1-e4-nwp", de=[1.0, .5, .5], a=[1.3, .55, .45],
                    legende="The Canadian Arctic archipelago, August 2016 · NASA (Jeff Schmaltz, LANCE/EOSDIS), public domain"),
        "def6": dict(type="def", cles=["short cut", "archipelago", "Panama"], terme="The Northwest Passage (NWP)",
                     t="A short cut between the Atlantic and the Pacific, through the Arctic Ocean.",
                     etape="Along the northern coast of North America, through the Canadian Arctic archipelago, instead of the Panama Canal", x=170, y=200, w=940),
        "nwp2": dict(type="tableau", img="g1-carte-arctic-en", de=[1.2, .52, .4], a=[2.0, .5, .27],
                     legende=CARTE_LEG.format(ARCTIQUE + " · the Northwest Passage")),
        "st": dict(type="cols", g="Canada", gq="the passage through its islands is part of Canadian waters",
                   d="The United States", dq="an international strait, open to all ships", vs="≠",
                   repere="The status of the Northwest Passage is disputed"),
        "li7": dict(type="question", t="Who controls the passage?"),
    }),

    # ================================================================ III.2.2 : le bilan
    dict(id="bilan", chap="III.2 · Benefits or constraints?", fond="aube", humeur="calme",
         retenir="Do the benefits “far outweigh the constraints”? Benefits: a short cut for seaborne trade (80% by volume to 90% of world trade), China's interest, remote regions, ores and fuels. Constraints: no markets or ports of call, contested sovereignty, late summer only, icebreakers, a gold rush, the ice, ecosystems and peoples. Judgement: only partly valid today.",
         beats=[
        "{q3}Idea eight, and the big question. Do the benefits of the new Arctic routes {!far outweigh}far outweigh the constraints?",
        "{-q3}{pc}Let's weigh them. {pc.g}For: a major short cut for seaborne trade, which carries eighty per cent of world trade by volume, "
        "up to ninety per cent depending on the source and the measure. Of commercial interest especially for China. "
        "The development of poor, remote regions. And massive reserves of ores and fuels.",
        "{pc.d}Against: no big markets and no ports of call on the Northwest Passage. Contested sovereignty. "
        "Open only in late summer, with expensive icebreakers. A new gold rush for hydrocarbons and minerals, which could raise international tensions. "
        "Unpredictable effects on the ice. And fragile ecosystems and indigenous communities.",
        "{-pc}{ver}So, a balanced judgement. {ver.1}The benefits are real… but mostly future. {ver.2}The constraints are already present. "
        "{ver.3}So the claim is only partly valid today. "
        "Look at the word today. Your judgement can change with time: if the ice keeps melting, if ports and roads are built, the balance could shift. "
        "A good answer says it: partly valid now, perhaps more valid tomorrow. But no one knows, because the effects of climate change are unpredictable.",
        "{-ver}{nwp3}The example, once more: the Northwest Passage. It offers a short cut between Europe and Asia. "
        "But it has no big markets or ports of call, it is open only in late summer, and its sovereignty is contested. "
        "This shows that the constraints of Arctic routes are present, while their benefits remain mostly future.",
    ], vis={
        "q3": dict(type="question", t="Do the benefits far outweigh the constraints?"),
        "pc": dict(type="cols", g="For", gq="a short cut for seaborne trade (80–90% of world trade) · China's interest · remote regions · ores and fuels",
                   d="Against", dq="no markets, no ports of call · contested sovereignty · late summer only · icebreakers · a gold rush · ice, ecosystems, peoples",
                   vs="⚖", repere="The new Arctic routes"),
        "ver": dict(type="liste", titre="A balanced judgement", items=[
            "The benefits are real, but mostly future", "The constraints are already present",
            "→ the claim is only partly valid today"], marques=["1", "2", "→"], x=150, y=170, w=980),
        "nwp3": dict(type="tableau", img="g1-carte-arctic-en", de=[1.4, .5, .4], a=[2.1, .53, .3],
                     legende=CARTE_LEG.format(ARCTIQUE + " · the Northwest Passage")),
    }),

    # ================================================================ à toi : un plan d'essay
    dict(id="essai", chap="Your turn · an essay plan", fond="aube", humeur="calme",
         retenir="A plan: introduction (the NWP, Atlantic ↔ Pacific; traffic grows as the ice shrinks; are the gains worth the risks?) · I. Reasons to agree (short cut, remote regions, ores and fuels) · II. Reasons to disagree (no ports, late summer, icebreakers, sovereignty, Murmansk, peoples) · conclusion: only partly valid.",
         beats=[
        "{ex2}Your turn. Here is an exam question. {!Discuss the validity}Discuss the validity of this view: "
        "“The benefits of the emergence of new maritime routes in the Arctic far outweigh the constraints.”",
        "{-ex2}{pa2}",
        ("P", 2.0),
        "{-pa2}Before the model, three tips. First, define the key term in your introduction: the Arctic, the polar region around the North Pole. "
        "Second, use precise, located examples: a place, a date, a figure. And third, the question says far outweigh: so your judgement must weigh, not just list.",
        "{mod}Here is a model plan. {mod.1}Introduction: the Northwest Passage links the Atlantic and the Pacific along the northern coast of North America, "
        "and its traffic is already growing as the sea ice shrinks. The issue: are the gains worth the risks?",
        "{mod.2}Part one, reasons to agree: a major short cut, up to two weeks between Europe and Asia, of interest especially for China; "
        "the development of remote regions, with ports and jobs; and massive reserves of ores and fuels for Canada, Russia, Norway and the USA.",
        "{mod.3}Part two, reasons to disagree: no markets and no ports of call, as Greenland, without roads or trains, shows; "
        "open only in late summer, with icebreakers that Denmark did not even have in January 2025; contested sovereignty, with Canada's claim, and Trump and Greenland; "
        "a gold rush that could raise tensions, with Russia's icebreakers, at least fifty, and its bases near Murmansk; "
        "and fragile ecosystems and indigenous communities.",
        "{mod.4}Conclusion: the view is only partly valid. The benefits are mostly future and uncertain, while the constraints are present. "
        "And notice the order: the constraints come second, because they carry the judgement. You end on the side you think is stronger.",
    ], vis={
        "ex2": dict(type="exo", niveau="essay", titre="“The benefits of the emergence of new maritime routes in the Arctic far outweigh the constraints.” Discuss the validity of this view.",
                    src="Exam-style question", enonce=["A plan: an introduction with the issue, reasons to agree, reasons to disagree, a conclusion with a judgement"]),
        "pa2": dict(type="pause", t="Build your plan: two parts, three precise examples in each, and a judgement.",
                    sous="Pause the video, write it on a sheet, then play on for a model."),
        "mod": dict(type="liste", titre="A model plan", petit=True, items=[
            "Introduction: the NWP, Atlantic ↔ Pacific; traffic grows as the ice shrinks · are the gains worth the risks?",
            "I. Agree: up to two weeks saved (China) · remote regions, ports, jobs · ores and fuels",
            "II. Disagree: no ports (Greenland) · late summer, icebreakers · sovereignty · Murmansk · peoples",
            "Conclusion: only partly valid; benefits mostly future, constraints present"], x=130, y=140, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Recap", fond="nuit", humeur="calme", beats=[
        "{carte}Let's sum up. {carte.1}Global warming melts the sea ice and opens three routes: the Northern Sea Route along Russia, "
        "the Northwest Passage through the Canadian archipelago, and the Transpolar Sea Route, still in the future. "
        "{carte.2}They promise shorter voyages, ores and fuels, and the development of remote regions. "
        "{carte.3}But ice, cold, high costs and the lack of infrastructure still hold them back. "
        "{carte.4}And the Arctic is turning into a field of rivalry between the USA, China and Russia, where icebreakers command access, "
        "and where fragile ecosystems and indigenous peoples are at risk. "
        "{carte.5}So: the route of the future? Partly. The benefits are mostly future; the constraints are here now.",
        ("P", 4.0),
        "{-carte}{fin}Next episode: the South China Sea, territorial claims, and the great navies of the world. Claims, and sea power.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="THE ARCTIC · ROUTE OF THE FUTURE?", branches=[
            dict(t="Three routes", items=["Northern Sea Route", "Northwest Passage", "Transpolar (future)"]),
            dict(t="Benefits", items=["up to two weeks saved", "ores and fuels", "remote regions"]),
            dict(t="Constraints", items=["late summer only", "no ports, no roads", "high costs"]),
            dict(t="Rivalry", items=["USA · China · Russia", "Russia: 50+ icebreakers", "Greenland, a target"]),
            dict(t="Verdict", items=["only partly valid", "constraints present now"])]),
        "fin": dict(type="mot", t="Next: claims and sea power", g="Episode 5 · the South China Sea and the great navies", y=270, taille=80),
    }),
]

QUIZ = [
    dict(q="Which Arctic route runs along the coast of Russia?",
         r=["The Northern Sea Route (Northeast Passage)", "The Northwest Passage", "The Transpolar Sea Route", "The Bering Route"], ok=0, voir="nsr",
         ex="The Northwest Passage goes through the Canadian Arctic archipelago; the Transpolar Sea Route, across the pole, is still in the future."),
    dict(q="What did the LNG tanker Christophe de Margerie do in August 2017?",
         r=["Crossed the Northern Sea Route without an icebreaker escort in 6.5 days", "Opened the Northwest Passage to container ships",
            "Crossed the North Pole", "Was blocked in the ice for six days"], ok=0, voir="ph2",
         ex="From Norway to South Korea, a record: melting ice is turning the Arctic into a real shipping route."),
    dict(q="How much time could the Northwest Passage save between Europe and Asia?",
         r=["Up to two weeks", "About two days", "About two months", "Nothing at all"], ok=0, voir="deux",
         ex="One of the main reasons for Donald Trump's interest in Greenland in January 2025."),
    dict(q="When are the Arctic routes open?",
         r=["Only for a short period in late summer", "All year round", "Only in winter", "Only in spring"], ok=0, voir="ete",
         ex="And expensive icebreakers must clear the way for the other ships."),
    dict(q="In the Russia–China relationship on the Northern Sea Route, what does each side provide?",
         r=["China provides funding and technology, Russia provides access", "Russia provides funding, China provides access",
            "China provides icebreakers, Russia provides ports", "Both provide warships"], ok=0, voir="nsr2",
         ex="A potential alliance that worries the USA, which may build up its forces “just in case”."),
    dict(q="How many icebreakers did Denmark, responsible for Greenland's defence, have in January 2025?",
         r=["None", "Four", "Thirteen", "At least fifty"], ok=0, voir="bg",
         ex="Russia has at least 50 (at least 13 for the Arctic, 8 nuclear in 2026); China has 4 suited to the Arctic."),
    dict(q="How do Canada and the USA disagree about the Northwest Passage?",
         r=["Canada says it is Canadian waters; the USA sees an international strait", "The USA claims it; Canada sees an international strait",
            "Both claim it is Russian", "They agree it is part of the high seas"], ok=0, voir="st",
         ex="New Arctic routes raise disputes over who controls passage."),
    dict(q="What is a balanced judgement on the claim that the benefits of Arctic routes “far outweigh the constraints”?",
         r=["Only partly valid: the benefits are mostly future, the constraints are present", "Fully valid: the routes are already busy",
            "Completely false: the routes will never open", "Valid for Russia only"], ok=0, voir="ver",
         ex="A short cut, resources and development on one side; no ports, a short season, contested sovereignty and fragile peoples on the other."),
]

CREDITS = [
    "Maps: drawn for the chapter from Natural Earth data (synthesis of the theme; the Arctic shipping routes).",
    "Photograph: the LNG tanker Christophe de Margerie (kremlin.ru; Wikimedia Commons, CC BY-SA 4.0).",
    "Photograph: a Russian nuclear icebreaker (Abarinov; Wikimedia Commons, public domain).",
    "Photograph: the Canadian Arctic archipelago, August 2016 (NASA, Jeff Schmaltz, LANCE/EOSDIS; Wikimedia Commons, public domain).",
    "Music: original. Voice: synthetic (generated locally with Qwen3-TTS).",
]
