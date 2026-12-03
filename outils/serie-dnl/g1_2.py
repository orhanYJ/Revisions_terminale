"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 2 : « Riches of the sea, and its hidden network ».

Vidéo en anglais, même chaîne que les séries d'histoire (outils/serie-philo/generer.py g1_2 ; sortie dans dnl/serie/).
Contenu : les parties I.2 (ressources marines : pêche, hydrocarbures offshore, minerais et sable, énergies marines,
menaces) et I.3 (communication et échanges : câbles sous-marins, croisières, migrants), idée par idée
(idée en une phrase, explication et chiffres, un exemple situé, une phrase de lien), avec les données de l'étude de
documents sur les ressources des océans. Cartes : dnl/serie/img/g1-carte-*-en.jpg (type tableau).
Aucune mention d'un cours, d'une classe ni d'une personne de l'établissement (vidéos publiables telles quelles).
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-2"
NOTION = "Maritime Areas and Geopolitics"
NUM = 2
TITRE = "Riches of the sea, and its hidden network"
SUIVANT = "Episode 3 · EEZs, choke points and the high seas"
RYTHME = "vivant"
PRONONCIATION = {"Huizhou": "Hway-joe", "CNOOC": "C-nook", "Øresund": "Ur-uh-sund", "Houthi": "Hoo-thee",
                 "Clarion": "Clair-ee-un", "Clipperton": "Clip-per-tun", "Hein": "Hine", "Papua": "Pah-poo-ah",
                 "Waterworth": "Water-worth", "Nassau": "Nass-saw", "Bermuda": "Ber-mew-da", "CLIA": "C L I A",
                 "Gibraltar": "Ji-brawl-ter", "Tunisia": "Tew-nee-zee-ah", "Malta": "Mol-ta", "bycatch": "by-catch",
                 "Indonesia": "In-doe-nee-zha", "Mandeb": "Man-deb"}

MAP_SYNTH = "Map: the sea, a space of stakes · Natural Earth data"
MAP_CHOKE = "Map: oil and the choke points · Natural Earth data"
MAP_ROUTES = "Map: shipping routes · Natural Earth data"
MAP_SCS = "Map: South China Sea · Natural Earth data"


def barres(rangs, xmax, pxu):
    """Barres horizontales d'un graphe : (nom, valeur, couleur) de haut en bas ; étiquette à droite de la barre."""
    n = len(rangs)
    return [dict(type="droite", pts=[[0, n - i], [v, n - i]], c=c, ep=34, lbl=l,
                 lp=[v + (6.5 * len(l) + 16) / pxu, n - i]) for i, (l, v, c) in enumerate(rangs)]


# Pêche 2022 (millions de tonnes) : pêche de capture puis aquaculture, empilées (données du tableau des ressources des océans)
PECHE = [("China", 13.18, 75.39, "88.6"), ("Indonesia", 7.40, 14.63, "22.0"), ("India", 5.54, 10.24, "15.8"),
         ("Vietnam", 3.59, 5.17, "8.8"), ("Peru", 5.37, 0.14, "5.5"), ("Russia", 4.99, 0.35, "5.3")]
PXU_P = 914 / 110
EL_PECHE = [dict(type="texte", x=52, y=2.5, t="■ wild capture", c="el", cls="g"),
            dict(type="texte", x=52, y=1.8, t="■ aquaculture (fish farms)", c="vert", cls="g")]
for _i, (_n, _cap, _aq, _tot) in enumerate(PECHE):
    _y = 6 - _i
    _l = f"{_n} {_tot}"
    EL_PECHE.append(dict(type="droite", pts=[[0, _y], [_cap, _y]], c="el", ep=34))
    EL_PECHE.append(dict(type="droite", pts=[[_cap, _y], [_cap + _aq, _y]], c="vert", ep=34, lbl=_l,
                         lp=[_cap + _aq + (6.5 * len(_l) + 16) / PXU_P, _y]))

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="aube", humeur="mystere", carton=False,
         retenir="The sea is not only a highway: it is a reservoir of resources, and the bed of a hidden network.",
         beats=[
        "{q1}In the last episode, the sea was a highway: ships, boxes and ports, eighty per cent of world trade by volume. "
        "But the sea is not only a road. It is also a place where we take things… and a place where other things travel, out of sight. "
        "So what does the sea really give us?",
        "{-q1}{plan}Today, two things. {plan.1}First, a reservoir of resources: {plan.2}fish, {plan.3}oil and gas, "
        "{plan.4}minerals and sand, {plan.5}and energy. {plan.6}Then a space of exchanges, often hidden: the cables of the Internet, "
        "the cruise ships… and the boats of migrants.",
        "{-plan}{q2}And every time, the same question: who benefits, and at what cost?",
        "{-q2}{titre}",
        ("P", 3.0),
    ], vis={
        "q1": dict(type="question", t="The sea is a highway. What else does it give us?"),
        "plan": dict(type="liste", titre="Episode 2 · riches of the sea, and its hidden network", items=[
            "A reservoir of resources", "Fish: capture and aquaculture", "Oil and gas offshore", "Minerals and sand of the seabed",
            "Marine renewable energy", "Exchanges: cables, cruises, migrants"], x=170, y=110, w=940),
        "q2": dict(type="question", t="Who benefits, and at what cost?"),
        "titre": dict(type="titre", sur="DNL Geography · Maritime Areas · Episode 2", t="Riches of the sea, and its hidden network",
                      sous="fish · oil and gas · minerals · energy · cables · cruises · migrants"),
    }),

    # ================================================================ I.2 vue d'ensemble
    dict(id="reservoir", chap="A reservoir of resources", fond="nuit", humeur="lumiere",
         retenir="The sea is a reservoir of resources: major fishing grounds, offshore oil and gas fields, minerals, energy.",
         beats=[
        "{syn1}Look at this map. It sums up the whole theme, and today we read its middle column: the economic stakes. "
        "{syn1.1}In green, the major fishing grounds: off Peru, off West Africa, in the North Atlantic, around Indonesia and in the seas of East Asia. "
        "{syn1.2}And the purple dots: offshore oil and gas fields. The Gulf of Mexico, the Gulf of Guinea, the North Sea, the Persian Gulf…",
        "{syn1.3}And in orange, the top five states by fishing volume on this map: China, Indonesia, Russia, Peru and the United States. "
        "Asia again, as with the ports… but not only Asia.",
        ("P", 0.8),
        "{-syn1}{mres}So the sea is a {!reservoir}reservoir. Fish, oil and gas, minerals, energy. Each one is a source of food, of power or of money "
        "for the states and the companies that exploit it… and each one has a cost. Let's take them one by one.",
    ], vis={
        "syn1": dict(type="tableau", img="g1-carte-synth-en", de=[1.0, .5, .45], a=[1.1, .5, .38], legende=MAP_SYNTH),
        "mres": dict(type="mot", t="A reservoir", g="fish · oil and gas · minerals · energy", y=250, taille=110),
    }),

    # ================================================================ I.2.1 la pêche (idée, explication)
    dict(id="peche", chap="Fish", fond="nuit", humeur="calme",
         retenir="Fisheries feed millions of people, but overfishing depletes stocks. Aquaculture is a solution, and Asia dominates both. Bottom trawling destroys the seabed; bycatch: 40 to 90%.",
         beats=[
        "{q3}First resource: fish. Here is the idea. {!Fisheries}Fisheries feed millions of people, but overfishing depletes the stocks… "
        "and aquaculture now outweighs wild capture.",
        "{-q3}{def1}Two words to know. {def1.1}Capture fisheries: wild fishing. Aquaculture: fish farms. "
        "And overfishing means fishing faster than the stocks can renew themselves. That is the concern today: fish stocks are being depleted. "
        "And if the stocks collapse, what happens to the millions of people who live on fish? That is why the fishing sector is a real stake.",
        "{-def1}{gf}So what can be done? Farm the fish instead of catching them. Aquaculture is a solution, to limit wild captures. And look who dominates both: Asia. "
        "Here are the biggest harvests of 2022, in million tonnes. In blue, wild capture. In green, aquaculture. "
        "{gf.1}{gf.2}{gf.3}{gf.4}China, far ahead. {gf.5}{gf.6}Then Indonesia, twenty-two million tonnes. {gf.7}{gf.8}India, fifteen point eight. "
        "{gf.9}{gf.10}Vietnam, eight point eight. {gf.11}{gf.12}Peru, five point five, {gf.13}{gf.14}and Russia, five point three.",
        ("P", 0.8),
        "{-gf}{def2}But some fishing methods do real damage. Take {!bottom trawling}bottom trawling: a net dragged along the seabed. "
        "{def2.1}It can destroy coral reefs and seabed life, and it raises plumes of sediment so big that they are visible from space.",
        "{-def2}{byc}And there is the bycatch: the unwanted fish and marine life caught in the net. It can make up forty to ninety per cent "
        "of the catch… and it is thrown back into the sea.",
    ], vis={
        "q3": dict(type="question", t="Can the sea feed us without running out of fish?"),
        "def1": dict(type="def", cles=["wild", "farms"], terme="Capture fisheries / aquaculture",
                     t="Capture fisheries: wild fishing. Aquaculture: fish farms.",
                     etape="Overfishing: fishing faster than stocks can renew themselves.", x=170, y=200, w=940),
        "gf": dict(type="graphe", titre="Fisheries in 2022: wild capture and aquaculture (million tonnes)", x=150, y=110, w=980, h=520,
                   marges=[40, 26, 30, 40],
                   ax=dict(x=[0, 110], y=[0, 7], gx=[], gy=[], lx="", ly=""),
                   el=EL_PECHE),
        "def2": dict(type="def", cles=["seabed", "space"], terme="Bottom trawling",
                     t="Dragging a net along the seabed, which destroys it.",
                     etape="Coral reefs and seabed life destroyed; sediment plumes visible from space.", x=170, y=200, w=940),
        "byc": dict(type="mot", t="40–90%", g="of the catch can be bycatch, thrown back into the sea", y=230, taille=140),
    }),

    # ================================================================ I.2.1 l'exemple : la Chine (et le Pérou)
    dict(id="chine", chap="China's fish farms", fond="nuit", humeur="calme",
         retenir="Example: China harvested 88.6 million tonnes in 2022, 75.4 million of them from aquaculture. Also: Peru, 5.5 million tonnes, almost all wild capture.",
         beats=[
        "{syn2}Now the example. China. {chn}In 2022, it harvested eighty-eight point six million tonnes of fish and seafood. "
        "{chn.1}And seventy-five point four million of them came from aquaculture: far more than from wild capture.",
        "{-chn}Think about it: in China, more than four fish out of five now come from a farm, not from the wild. "
        "This shows that aquaculture now outweighs wild capture, especially in Asia, where both dominate.",
        ("P", 0.8),
        "{-syn2}{syn3}Now cross the Pacific. Off Peru, one of the great fishing grounds of the world. {pe}Peru harvested five point five "
        "million tonnes in 2022… almost all of it from wild capture. The opposite model. "
        "So two ways of using the sea: farming it, as China does, or fishing its wild stocks, as Peru does. And wild stocks are exactly the ones threatened by overfishing.",
    ], vis={
        "syn2": dict(type="tableau", img="g1-carte-synth-en", de=[1.3, .7, .38], a=[2.2, .75, .36], legende=MAP_SYNTH),
        "chn": dict(type="note", terme="China · 2022", cles=["88.6", "75.4"],
                    t="88.6 million tonnes harvested, of which 75.4 million from aquaculture.",
                    etape="Far more from fish farms than from wild capture.", x=40, y=360, w=620, bande=True),
        "syn3": dict(type="tableau", img="g1-carte-synth-en", de=[1.4, .3, .5], a=[2.3, .27, .52], legende=MAP_SYNTH),
        "pe": dict(type="note", terme="Peru · 2022", cles=["5.5", "wild"],
                   t="5.5 million tonnes, almost all of it from wild capture.", x=640, y=420, w=600, bande=True),
    }),

    # ================================================================ I.2.2 pétrole et gaz offshore
    dict(id="offshore", chap="Oil and gas offshore", fond="nuit", humeur="tension",
         retenir="About 30% of world oil and gas is produced offshore, in ever deeper water (more than 100 m), which is difficult and risky. Example: Huizhou 19-6, a 100-million-ton oilfield found by CNOOC in March 2025.",
         beats=[
        "{m30}Second resource: oil and gas. The idea: about {!30%}thirty per cent of the world's oil and gas comes from offshore fields, "
        "in ever deeper and riskier waters.",
        "{-m30}{off}Where? {off.1}The Gulf of Mexico, California, Venezuela, south-east Brazil. {off.2}The Gulf of Guinea, the North Sea, "
        "the Caspian Sea and the Persian Gulf. {off.3}And the Arctic, a potential resource for tomorrow.",
        "So the oil and gas of the sea lie off the Americas, Africa, Europe and Asia. "
        "{-off}{syn5}Find them on the map: the purple dots, from the Gulf of Mexico to the Persian Gulf. Some lie in shallow seas, others far out in deep water. "
        "{-syn5}{dw}And exploration goes on, to find new deposits. But production moves into deep water: more than one hundred metres. That is technically difficult… and risky. "
        "{dw.1}Remember one name: Deepwater Horizon. We will come back to it.",
        "{-dw}{q4}So why take the risk? Why drill under hundreds of metres of water? Because offshore fields help states reduce their dependence on imports. "
        "A barrel produced in your own waters is a barrel you do not have to buy abroad.",
        "{-q4}{scs1}Here is the example, in the South China Sea. {hz}In March 2025, the China National Offshore Oil Corporation, CNOOC, "
        "discovered Huizhou nineteen-six: an oilfield of one hundred million tons, {hz.1}inside China's own exclusive economic zone.",
        "{-hz}This shows that offshore discoveries help a state reduce its dependence on oil imports.",
    ], vis={
        "m30": dict(type="mot", t="30%", g="of world oil and gas is produced offshore", y=230, taille=150),
        "off": dict(type="liste", titre="The main offshore zones", items=[
            "The Americas: Gulf of Mexico, California, Venezuela, south-east Brazil",
            "Africa, Europe, Asia: Gulf of Guinea, North Sea, Caspian Sea, Persian Gulf",
            "Tomorrow? The Arctic, a potential resource"], x=130, y=140, w=1020),
        "syn5": dict(type="tableau", img="g1-carte-synth-en", de=[1.0, .5, .45], a=[1.15, .45, .4], legende=MAP_SYNTH),
        "dw": dict(type="note", terme="Deep water", cles=["100 m", "risky"],
                   t="More than 100 m deep: technically difficult, and risky.",
                   etape="Deepwater Horizon, Gulf of Mexico, 2010.", x=170, y=200, w=940),
        "q4": dict(type="question", t="Why drill so deep?"),
        "scs1": dict(type="tableau", img="g1-carte-scs-en", de=[1.4, .48, .4], a=[1.7, .47, .32], legende=MAP_SCS),
        "hz": dict(type="note", terme="Huizhou 19-6 · South China Sea", cles=["100-million-ton", "2025"],
                   t="March 2025: CNOOC discovers a 100-million-ton oilfield.",
                   etape="In China's exclusive economic zone.", x=40, y=440, w=620, bande=True),
    }),

    # ================================================================ I.2.3 minerais et sable
    dict(id="fonds", chap="Minerals of the deep", fond="nuit", humeur="mystere",
         retenir="The seabed holds minerals (polymetallic nodules: nickel, copper, cobalt, titanium, rare earths) and sand, coveted for the green economy and for building. Example: the Clarion-Clipperton Zone, 4,000 to 6,000 m deep.",
         beats=[
        "{q5}Third resource: what lies on the ocean floor. The idea: the seabed holds minerals and sand, coveted for the green economy… and for building.",
        "{-q5}{hist}And it is not new. {hist.1}Humans have mined the ocean floor since the nineteen-fifties: diamonds, gold, gravel. "
        "{hist.2}Then, from the nineteen-sixties, manganese nodules, which contain nickel, copper and cobalt. "
        "{hist.3}Today, the target is the polymetallic nodules of the deep ocean, on the abyssal plains. They also hold titanium and rare earth elements.",
        "{-hist}{nod}Here they are: lumps of metal lying on the deep seabed. Why the rush? Because high technology and the green-energy "
        "economy need critical metals. High technology, green energy: both need these metals, and the deep sea has them. "
        "But scientists are cautious. In the journal Nature, in February 2020, they wrote this.",
        "{-nod}",
        ("C", "an improved understanding of the affected ecosystems … is required before operations begin", "c_hein"),
        "{-c_hein}{hein}In other words: we do not yet know what mining the deep sea would destroy. So study first, mine later.",
        "{-hein}{sab}And don't forget the most ordinary resource of all: {!sand}sand. It is strategic too, for building. "
        "{sab.1}But dredging destroys marine habitats, and sand extraction causes severe coastal erosion.",
        "{-sab}{ccz}Now the example: the Clarion-Clipperton Zone, in the Pacific, between Hawaii and Mexico. "
        "{ccz.1}The largest known field of polymetallic nodules lies there, {ccz.2}about four thousand to six thousand metres deep, "
        "{ccz.3}under exploration contracts held by several states. Not one state: several. "
        "This shows that critical metals make even the abyssal plains a target.",
        "{-ccz}{png}And one more place: Papua New Guinea, one of the few places where nodules lie in shallow waters.",
    ], vis={
        "q5": dict(type="question", t="What lies on the ocean floor?"),
        "hist": dict(type="liste", titre="Mining the ocean floor", items=[
            "Since the 1950s: diamonds, gold, gravel",
            "From the 1960s: manganese nodules (nickel, copper, cobalt)",
            "Today: polymetallic nodules of the abyssal plains, with titanium and rare earths too"], x=130, y=140, w=1020),
        "nod": dict(type="tableau", img="g1-e2-nodules", de=[1.0, .5, .5], a=[1.2, .5, .45],
                    legende="Manganese nodules (photo: Hannes Grobe, Wikimedia Commons, CC BY-SA 4.0)"),
        "hein": dict(type="note", terme="In other words", cles=["first"], t="We do not yet know what deep-sea mining would destroy: study first, mine later.", x=170, y=230, w=940),
        "c_hein": dict(type="cit", a="James R. Hein et al.", o="Nature, February 2020", x=200, y=200, w=880),
        "sab": dict(type="note", terme="Sand", cles=["strategic", "erosion"],
                    t="A strategic resource for building.",
                    etape="Dredging destroys habitats; sand extraction causes severe coastal erosion.", x=170, y=200, w=940),
        "ccz": dict(type="liste", titre="The Clarion-Clipperton Zone · Pacific, between Hawaii and Mexico", items=[
            "The largest known field of polymetallic nodules", "About 4,000 to 6,000 m deep",
            "Exploration contracts held by several states"], x=130, y=150, w=1020),
        "png": dict(type="note", terme="Also · Papua New Guinea", cles=["shallow"],
                    t="One of the few places where nodules lie in shallow waters.", x=170, y=250, w=940),
    }),

    # ================================================================ I.2.4 énergies marines
    dict(id="energie", chap="Energy from the sea", fond="aube", humeur="lumiere",
         retenir="The sea is a source of renewable energy (ocean thermal, offshore wind, tidal, wave), still a potential to develop. Example: wind turbines in the Øresund, between Denmark and Sweden.",
         beats=[
        "{q9}Fourth resource: energy. The idea: the sea is a source of renewable energy… that remains, for now, a potential to develop. "
        "{-q9}{emr}Four kinds. {emr.1}Ocean thermal energy, in thermal energy conversion plants. {emr.2}Offshore wind: turbines on fixed foundations, "
        "or floating. {emr.3}Tidal energy, with tidal turbines. {emr.4}And wave energy, with wave energy converters.",
        "{-emr}{pot}Why do we say a potential? Because these energies are still to be developed. The wind, the tides, the waves: "
        "the resource is there, all around the coasts, but most of it is still waiting to be used.",
        "{-pot}{ore}The example is the Øresund, the strait between Denmark and Sweden. Offshore wind turbines stand in its shallow waters… "
        "right next to the cruise ships sailing to and from the Baltic.",
        "{ore2}This shows that the sea already produces renewable energy, here in a shallow strait close to big cities.",
    ], vis={
        "q9": dict(type="question", t="Can the sea give us clean energy?"),
        "emr": dict(type="liste", titre="Marine renewable energies", items=[
            "Ocean thermal energy: thermal energy conversion plants", "Offshore wind: fixed-foundation and floating turbines",
            "Tidal energy: tidal turbines", "Wave energy: wave energy converters"], x=130, y=140, w=1020),
        "pot": dict(type="note", terme="A potential", cles=["developed"], t="Wind, tides, waves, the warmth of the ocean: renewable energies still to be developed.", x=170, y=220, w=940),
        "ore": dict(type="tableau", img="g1-e2-oresund", de=[1.0, .5, .5], a=[1.18, .4, .5],
                    legende="Offshore wind turbines in the Øresund (photo: Kim Hansen, Wikimedia Commons, CC BY-SA 3.0)"),
        "ore2": dict(type="note", terme="The Øresund · Denmark–Sweden", cles=["shallow", "Baltic"],
                     t="Wind turbines in shallow waters, next to the cruise ships of the Baltic.", x=40, y=440, w=620, bande=True),
    }),

    # ================================================================ I.2.5 les menaces
    dict(id="menaces", chap="Resources under threat", fond="nuit", humeur="tension",
         retenir="Human activities increasingly threaten marine resources: climate change, pollution, extraction, destruction of habitats. Example: Deepwater Horizon, Gulf of Mexico, 20 April 2010: 11 killed, the largest accidental marine oil spill.",
         beats=[
        "{men}Last idea of this part: human activities increasingly threaten marine resources, which raises the question of sustainability. "
        "{men.1}Climate change. {men.2}Marine pollution. {men.3}The extraction of the resources themselves: overfishing; dredging for nodules and diamonds, "
        "which wipes out fish and invertebrates; oil spills. {men.4}And the destruction of marine and coastal habitats and landscapes.",
        "{-men}{dwh}Now, the promised example. The Gulf of Mexico, the twentieth of April 2010. The Deepwater Horizon rig explodes. "
        "{dwh2}Eleven workers are killed. And it causes the largest accidental marine oil spill in the world.",
        "{-dwh2}{-dwh}{syn4}The oil fouled the coasts, and fishing grounds were closed for months. "
        "{gm}This shows that extracting one marine resource can destroy other resources and habitats.",
        "{-gm}{-syn4}{rec}And notice: every resource of this episode has its own threat. {rec.1}Fish: overfishing and trawling. "
        "{rec.2}The seabed: dredging and coastal erosion. {rec.3}Oil: the spill.",
        "{-rec}{sus}So exploiting the sea is also a question of {!sustainability}sustainability. That is for the next episode.",
    ], vis={
        "men": dict(type="liste", titre="What threatens marine resources", items=[
            "Climate change", "Marine pollution",
            "Extraction: overfishing; dredging for nodules and diamonds; oil spills",
            "Destruction of marine and coastal habitats and landscapes"], x=130, y=140, w=1020),
        "dwh": dict(type="tableau", img="g1-e2-deepwater", de=[1.0, .5, .5], a=[1.25, .5, .42],
                    legende="The Deepwater Horizon fire, 21 April 2010 (photo: US Coast Guard, Wikimedia Commons, public domain)"),
        "dwh2": dict(type="note", terme="Deepwater Horizon · 20 April 2010", cles=["11", "largest"],
                     t="The rig explodes: 11 workers killed, the largest accidental marine oil spill in the world.", x=40, y=440, w=620, bande=True),
        "syn4": dict(type="tableau", img="g1-carte-synth-en", de=[1.3, .3, .35], a=[2.4, .25, .28], legende=MAP_SYNTH),
        "gm": dict(type="note", terme="Gulf of Mexico · 2010", cles=["coasts", "months"],
                   t="Coasts fouled, fishing grounds closed for months.", x=640, y=440, w=600, bande=True),
        "rec": dict(type="liste", titre="Each resource, its threat", items=["Fish: overfishing, bottom trawling", "The seabed: dredging, coastal erosion", "Oil: the spill"], x=170, y=150, w=940),
        "sus": dict(type="mot", t="Sustainability", g="exploiting the sea · protecting it", y=250, taille=100),
    }),

    # ================================================================ à toi : une ressource
    dict(id="atoi1", chap="Your turn · study a resource", fond="aube", humeur="calme",
         retenir="To study a marine resource: location, trends, stakeholders with data, challenges with data. Fisheries: Asia and Peru; aquaculture booms; China 88.6 Mt; overfishing and trawling.",
         beats=[
        "{ex1}Your turn. Choose one resource, fish for example, and explain it in four points: {!where}where it is, "
        "the trends of recent years, the main stakeholders with figures, and the challenges for the future.",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{rep1}Here is a model answer for fisheries, written for this video. {rep1.1}Location: the seas and coasts of Asia, the Pacific off Peru, "
        "and the great fishing grounds of the high seas. {rep1.2}Trends: wild capture has stagnated, while aquaculture has boomed. "
        "{rep1.3}Stakeholders: China, eighty-eight point six million tonnes in 2022, seventy-five point four of them from aquaculture; then Indonesia, India and Vietnam; "
        "Peru and Russia depend on wild capture. {rep1.4}Challenges: overfishing and depleted stocks, bottom trawling… "
        "and an opportunity: aquaculture, if it is managed sustainably.",
    ], vis={
        "ex1": dict(type="exo", niveau="quiz", titre="Study one marine resource: fish, or energy, sand and ores.",
                    src="Question written for this video", enonce=["Location · trends · stakeholders (with data) · challenges (with data)."]),
        "pa1": dict(type="pause", t="Fisheries: give the location, the trends, the stakeholders and the challenges, with figures.",
                    sous="Pause the video, write your answer, then play on to compare."),
        "rep1": dict(type="liste", titre="A model answer · fisheries", items=[
            "Location: Asia's seas and coasts, the Pacific off Peru, the fishing grounds of the high seas",
            "Trends: wild capture stagnates, aquaculture booms",
            "Stakeholders: China 88.6 Mt (75.4 Mt aquaculture), Indonesia, India, Vietnam; Peru and Russia: wild capture",
            "Challenges: overfishing, bottom trawling; opportunity: sustainable aquaculture"], x=130, y=120, w=1020),
    }),

    # ================================================================ I.3.1 les câbles
    dict(id="cables", chap="The hidden network", fond="nuit", humeur="mystere",
         retenir="The global Internet travels through submarine cables: fast, cheap, but vulnerable, so they avoid dangerous seas. Example: Meta's Project Waterworth, 50,000 km, avoiding the Red Sea and the South China Sea.",
         beats=[
        "{q6}Now the second part: communication and exchanges. And a question. How does the Internet cross the ocean? Under the sea, through cables.",
        "{-q6}{cab}The idea: the global Internet travels through submarine cables, which are vulnerable, and avoid dangerous seas. "
        "{cab.1}They are the fastest and most cost-effective way to carry data across the ocean. "
        "{cab.2}They mostly lie on the ocean floor, and near the shore they are buried under the seabed, for protection. "
        "{cab.3}But they are vulnerable, so their routes avoid dangerous areas. "
        "{cab.4}And who pays for them now? Big tech companies are the largest investors in new cables. Meta and Google first.",
        ("P", 0.8),
        "{-cab}{ww}The example: Project Waterworth, the subsea cable planned by Meta. {ww.1}Fifty thousand kilometres long: more than the Earth's circumference. "
        "{ww.2}It will link the United States, India, Brazil, South Africa and other regions, {ww.3}up to seven thousand metres deep.",
        "{-ww}{rs}Why such a long way round? Look at what it avoids. First, the Red Sea, where Houthi rebels attack shipping. "
        "On this map, the red area: the attacks on ships, since late 2023, right at the strait of Bab el-Mandeb. "
        "Exactly the kind of dangerous sea a cable must avoid.",
        "{-rs}{scs2}…and the contested South China Sea.",
        "{-scs2}{wwl}So the cable goes round both. This shows that cable routes avoid dangerous seas. "
        "The Internet looks invisible… but it has a geography, and it follows the risks of the sea.",
    ], vis={
        "q6": dict(type="question", t="How does the Internet cross the ocean?"),
        "cab": dict(type="liste", titre="Submarine cables", cles=["fastest", "vulnerable"], items=[
            "The fastest and most cost-effective way to carry data across the ocean",
            "On the ocean floor; buried under the seabed near the shore",
            "Vulnerable: their routes avoid dangerous areas",
            "The largest investors: big tech, Meta and Google first (ABC News, 19 February 2025)"], x=130, y=130, w=1020),
        "ww": dict(type="liste", titre="Project Waterworth · Meta", items=[
            "50,000 km: more than the Earth's circumference",
            "United States, India, Brazil, South Africa and other regions", "Up to 7,000 m deep"], x=130, y=150, w=1020),
        "rs": dict(type="tableau", img="g1-carte-choke-en", de=[1.2, .55, .4], a=[2.2, .58, .38], legende=MAP_CHOKE),
        "scs2": dict(type="tableau", img="g1-carte-scs-en", de=[1.0, .5, .45], a=[1.25, .5, .5], legende=MAP_SCS),
        "wwl": dict(type="note", terme="Project Waterworth", cles=["Red Sea", "South China Sea"],
                    t="It avoids the Red Sea and the South China Sea.",
                    etape="Cable routes avoid dangerous seas.", x=170, y=230, w=940),
    }),

    # ================================================================ I.3.2 les croisières
    dict(id="croisieres", chap="The sea of leisure", fond="aube", humeur="lumiere",
         retenir="Cruise tourism, hit by Covid-19 in 2020, has rebounded: 2 million more passengers in 2023 than in 2019. Example: the Caribbean, Bahamas and Bermuda, 44.2% of cruise passengers (2023), ahead of the Mediterranean (18.5%).",
         beats=[
        "{q7}The sea is also a space of leisure. The idea: cruise tourism, hit by Covid-19 in 2020, has rebounded and keeps growing fast.",
        "{-q7}{cr}In 2020, the pandemic hit the cruise industry badly. But, fuelled by heavy consumer demand and industry innovation, "
        "cruising rebounded faster than international tourism. Faster than tourism as a whole: that is the surprise.  {cr.1}Two million more people went on cruises in 2023 than in 2019. "
        "{cr.2}Demand was predicted to top thirty-five million passengers in 2024. {cr.3}And world cruise capacity is forecast to grow "
        "by at least ten per cent from 2024 to 2028.",
        "{-cr}{gcr}So where do the passengers go? Here are the regions of 2023. {gcr.1}First, by far: the Caribbean, the Bahamas and Bermuda. "
        "{gcr.2}Then the Mediterranean. {gcr.3}The rest of Europe, {gcr.4}Alaska, {gcr.5}the west coast of North America, {gcr.6}Asia and China.",
        "{-gcr}{nas}The example: the Caribbean, the Bahamas and Bermuda, the first cruise region in the world: forty-four point two per cent "
        "of cruise passengers in 2023, far ahead of the Mediterranean, eighteen point five. More than twice its share. "
        "Here, in Nassau, in the Bahamas, several giant cruise ships can stand side by side in one harbour. "
        "{nas2}This shows that the sea has become a major space of leisure, concentrated in a few warm regions.",
    ], vis={
        "q7": dict(type="question", t="A space of leisure?"),
        "cr": dict(type="liste", titre="Cruising: from crisis to boom", items=[
            "2023: 2 million more passengers than in 2019", "2024: demand predicted above 35 million passengers",
            "2024–2028: world capacity +10% at least"], x=130, y=150, w=1020),
        "gcr": dict(type="graphe", titre="Cruise passengers by region, 2023 (% of the total, CLIA)", x=150, y=110, w=980, h=520,
                    marges=[40, 26, 30, 40],
                    ax=dict(x=[0, 65], y=[0, 7], gx=[], gy=[], lx="", ly=""),
                    el=barres([("Caribbean · 44.2%", 44.2, "sa"), ("Mediterranean · 18.5%", 18.5, "el"),
                               ("Rest of Europe · 10.4%", 10.4, "el"), ("Alaska · 5.7%", 5.7, "el"),
                               ("West coast of N. America · 5.6%", 5.6, "el"), ("Asia and China · 4.6%", 4.6, "el")], 65, 914 / 65)),
        "nas": dict(type="tableau", img="g1-e2-nassau", de=[1.0, .5, .5], a=[1.2, .45, .5],
                    legende="Cruise ships in Nassau harbour, the Bahamas (photo: Jcofilms, Wikimedia Commons, CC BY 4.0)"),
        "nas2": dict(type="note", terme="Caribbean, Bahamas, Bermuda · 2023", cles=["44.2%", "18.5%"],
                     t="44.2% of cruise passengers: the first cruise region, far ahead of the Mediterranean (18.5%).",
                     x=40, y=430, w=640, bande=True),
    }),

    # ================================================================ I.3.3 les migrants
    dict(id="migrants", chap="Routes of migrants", fond="guerre", humeur="tension",
         retenir="The seas are also routes for migrants and refugees, and dangerous ones. In the Mediterranean: western, central and eastern routes. Example: the central route, from Libya and Tunisia to Italy and Malta.",
         beats=[
        "{q8}Last idea. The sea carries people as well as goods. For refugees and migrants, it is a route… and a dangerous one.",
        "{-q8}{med}It is the same sea as the cruise ships and the container ships… but not the same journey. Why dangerous? Because the boats cross the open sea, between two coasts, far from any port. Look at the Mediterranean: between Africa, the Middle East and the European Union. Several migration routes cross it. "
        "{mr}{mr.1}The western route: from Morocco and Algeria to Spain, through the Strait of Gibraltar. "
        "{mr.2}The central route. {mr.3}The eastern route. {mr.4}And they are fed by an East African route.",
        "{-mr}{cmr}The example: the central Mediterranean route, from Libya and Tunisia to Italy and Malta. "
        "{cmr.1}Migrants, many of them coming by an East African route, {cmr.2}cross the open sea to reach the southern edge of the European Union. "
        "For them, the sea is not a highway. It is a danger.",
        "{-cmr}{-med}{mig}This shows that the sea is a route for people as well as goods. "
        "{mig.1}And the eastern route is another case: from Turkey to Greece and Cyprus.",
    ], vis={
        "q8": dict(type="question", t="Who else crosses the sea?"),
        "med": dict(type="tableau", img="g1-carte-routes-en", de=[1.3, .5, .3], a=[2.5, .5, .27], legende=MAP_ROUTES),
        "mr": dict(type="liste", titre="Migration routes across the Mediterranean", petit=True, bande=True, items=[
            "Western: Morocco and Algeria → Spain, via Gibraltar", "Central", "Eastern", "Fed by an East African route"],
            x=40, y=400, w=600),
        "cmr": dict(type="liste", titre="The central route", petit=True, bande=True, items=[
            "Libya and Tunisia → Italy and Malta", "Across the open sea, to the southern edge of the EU"],
            x=640, y=420, w=600),
        "mig": dict(type="note", terme="A route for people", cles=["people", "goods"],
                    t="The sea is a route for people as well as goods.",
                    etape="Also: the eastern route, Turkey → Greece and Cyprus.", x=170, y=220, w=940),
    }),

    # ================================================================ à toi : un paragraphe
    dict(id="essay", chap="Your turn · an essay paragraph", fond="aube", humeur="calme",
         retenir="Key issue: evaluate the importance of maritimisation in the organisation of the global economy. Resources (30% of oil and gas offshore, China 88.6 Mt of fish) and networks (cables): a major factor, limited by risks and geopolitics.",
         beats=[
        "{ex2}Now the exam. Here is a key issue of the theme: {!Evaluate}evaluate the importance of maritimisation as a factor "
        "in the organisation of the global economy. Today's episode gives you one whole paragraph: the sea as a reservoir, and as a network.",
        "{-ex2}{pa2}",
        ("P", 2.0),
        "{-pa2}{mod}Here is a model paragraph, written for this video. {mod.1}Maritimisation organises the global economy beyond shipping: "
        "the sea is also a reservoir of resources and the bed of its networks. "
        "{mod.2}About thirty per cent of world oil and gas is produced offshore, as at Huizhou nineteen-six, discovered in 2025; "
        "China harvested eighty-eight point six million tonnes of fish in 2022; and the Internet travels through submarine cables, "
        "like Meta's fifty-thousand-kilometre Waterworth project. "
        "{mod.3}So states and companies depend on the sea for energy, food and data. "
        "{mod.4}But this dependence has limits: deep water is risky, as Deepwater Horizon showed in 2010, and cables must avoid dangerous seas. "
        "So maritimisation is a major factor, but one limited by risks and by geopolitics.",
    ], vis={
        "ex2": dict(type="exo", niveau="essay",
                    titre="Evaluate the importance of maritimisation as a factor in the organisation of the global economy.",
                    src="A key issue of the theme", enonce=["Write one paragraph on resources and networks: point, evidence, explanation, assessment."]),
        "pa2": dict(type="pause", t="Write one paragraph: the sea as a reservoir of resources and a network. Point, evidence, explanation, assessment.",
                    sous="Pause the video, write it on a sheet, then play on for a model."),
        "mod": dict(type="liste", titre="A model paragraph", items=[
            "Point: the sea is a reservoir of resources and the bed of networks",
            "Evidence: 30% of oil and gas offshore (Huizhou 19-6, 2025); China 88.6 Mt of fish (2022); cables (Waterworth, 50,000 km)",
            "Explanation: states and companies depend on the sea for energy, food and data",
            "Assessment: risks (Deepwater Horizon, 2010) and dangerous seas limit it: a major factor, not the only one"],
            x=130, y=120, w=1020),
    }),

    # ================================================================ vérification rapide
    dict(id="verif", chap="Quick check", fond="aube", humeur="lumiere",
         retenir="Quick check: China farms most of its fish; 30% of oil and gas is offshore; cables avoid the Red Sea; the Caribbean is the first cruise region.",
         beats=[
        "{qc}Before the recap, four quick questions. Answer in your head. {qc.1}One: which country gets far more fish from farms than from the wild? "
        "China: seventy-five point four million tonnes from aquaculture, out of eighty-eight point six. "
        "{qc.2}Two: what share of the world's oil and gas comes from offshore fields? About thirty per cent. "
        "{qc.3}Three: which sea does the Waterworth cable avoid because of the Houthi attacks? The Red Sea. "
        "{qc.4}And four: which region welcomes the most cruise passengers? The Caribbean, the Bahamas and Bermuda: forty-four point two per cent. "
        "Four out of four? Then you are ready for the recap.",
    ], vis={
        "qc": dict(type="liste", titre="Quick check · four questions", items=[
            "Fish from farms, more than from the wild? China: 75.4 of 88.6 Mt (2022)",
            "Share of world oil and gas produced offshore? About 30%",
            "The sea the Waterworth cable avoids because of the Houthis? The Red Sea",
            "The first cruise region? Caribbean, Bahamas, Bermuda: 44.2% (2023)"], x=130, y=130, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Recap", fond="nuit", humeur="calme",
         retenir="Riches of the sea: fish (aquaculture, China 88.6 Mt), offshore oil and gas (30%), minerals and sand, renewable energy, under threat. A hidden network: cables, cruises, migrants.",
         beats=[
        "{carte}Let's sum up. {carte.1}Fish: overfishing, and aquaculture now ahead, with China at eighty-eight point six million tonnes. "
        "{carte.2}Energy: thirty per cent of oil and gas offshore, ever deeper and riskier; and renewable energy, like the turbines of the Øresund. "
        "{carte.3}The seabed: nodules and sand, from the Clarion-Clipperton Zone to the coasts; and every resource under threat. "
        "{carte.4}And the exchanges: the cables of the Internet, the cruise ships of the Caribbean, and the routes of migrants across the Mediterranean.",
        ("P", 4.0),
        "{-carte}{fin}Next episode: who owns the sea? Exclusive economic zones, choke points… and the high seas.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="RICHES OF THE SEA", branches=[
            dict(t="Fish", items=["overfishing · bycatch", "aquaculture > capture", "China 88.6 Mt (2022)"]),
            dict(t="Energy", items=["30% of oil and gas offshore", "Huizhou 19-6 · Deepwater Horizon", "wind: the Øresund"]),
            dict(t="Seabed", items=["nodules: Clarion-Clipperton", "sand · coastal erosion", "resources under threat"]),
            dict(t="Exchanges", items=["cables: Waterworth", "cruises: Caribbean 44.2%", "migrants: Mediterranean"])]),
        "fin": dict(type="mot", t="Next: EEZs and choke points", g="Episode 3 · who owns the sea?", y=270, taille=78),
    }),
]

QUIZ = [
    dict(q="In 2022, where did most of China's 88.6 million tonnes of fish and seafood come from?",
         r=["Aquaculture (75.4 million tonnes)", "Wild capture in the Pacific", "Imports from Peru", "Bottom trawling in the high seas"],
         ok=0, voir="chn", ex="Aquaculture now outweighs wild capture, especially in Asia."),
    dict(q="What share of world oil and gas is produced offshore?",
         r=["About 30%", "About 80%", "About 10%", "About 50%"], ok=0, voir="m30",
         ex="Production moves into deep water, more than 100 m: difficult and risky."),
    dict(q="What did CNOOC discover in March 2025 in China's exclusive economic zone?",
         r=["Huizhou 19-6, a 100-million-ton oilfield", "A field of polymetallic nodules", "A new submarine cable route",
            "A wind farm"], ok=0, voir="hz", ex="Offshore discoveries help a state reduce its dependence on oil imports."),
    dict(q="Why are polymetallic nodules a target?",
         r=["They hold critical metals for high technology and the green economy", "They are easy to reach in shallow water everywhere",
            "They are used to build ports", "They protect coral reefs"], ok=0, voir="hist",
         ex="Nickel, copper, cobalt, titanium, rare earths; the Clarion-Clipperton Zone lies 4,000 to 6,000 m deep."),
    dict(q="What happened on 20 April 2010 in the Gulf of Mexico?",
         r=["The Deepwater Horizon rig exploded: 11 killed, the largest accidental marine oil spill",
            "The first offshore wind farm opened", "A cable was cut by a ship", "A new port opened"], ok=0, voir="dwh2",
         ex="Coasts were fouled and fishing grounds closed for months."),
    dict(q="Which seas does Meta's Project Waterworth avoid?",
         r=["The Red Sea and the South China Sea", "The North Sea and the Baltic", "The Mediterranean and the Caribbean",
            "The Arctic and the Pacific"], ok=0, voir="wwl", ex="Cables are vulnerable, so their routes avoid dangerous seas."),
    dict(q="Which is the first cruise region in the world (2023)?",
         r=["The Caribbean, Bahamas and Bermuda (44.2%)", "The Mediterranean (18.5%)", "Alaska (5.7%)", "Asia and China (4.6%)"],
         ok=0, voir="gcr", ex="The sea is a major space of leisure, concentrated in a few warm regions."),
    dict(q="Where does the central Mediterranean migration route go?",
         r=["From Libya and Tunisia to Italy and Malta", "From Morocco to Spain", "From Turkey to Greece and Cyprus",
            "From Egypt to France"], ok=0, voir="cmr",
         ex="The western route goes from Morocco and Algeria to Spain; the eastern one from Turkey to Greece and Cyprus."),
]

CREDITS = [
    "Maps: drawn for this series from Natural Earth data (public domain).",
    "Photographs: manganese nodules (Hannes Grobe, Wikimedia Commons, CC BY-SA 4.0); offshore wind turbines in the Øresund "
    "(Kim Hansen, Wikimedia Commons, CC BY-SA 3.0); the Deepwater Horizon fire (US Coast Guard, Wikimedia Commons, public domain); "
    "cruise ships in Nassau harbour (Jcofilms, Wikimedia Commons, CC BY 4.0).",
    "Figures: the published sources named on screen (fisheries 2022, CLIA, Nature 2020, ABC News 2025).",
    "Music: original. Voice: synthetic.",
]
