"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 1 : « A maritime world ».

Vidéo en anglais, même chaîne que les séries d'histoire (outils/serie-philo/generer.py g1_1 ; sortie dans dnl/serie/).
Contenu : l'introduction du thème et la partie I.1 (maritimisation : transport et commerce), idée par idée
(idée en une phrase, explication et chiffres, un exemple situé, une phrase de lien), avec les données des études de
documents sur le CMA CGM Notre Dame et sur le port de Shanghai. Cartes : dnl/serie/img/g1-carte-*-en.jpg (type tableau).
Aucune mention d'un cours, d'une classe ni d'une personne de l'établissement (vidéos publiables telles quelles).
Plan de la série G1 : 1 A maritime world · 2 Riches of the sea, and its hidden network · 3 EEZs, choke points and the
high seas · 4 The Arctic · 5 Claims and sea power · 6 France, a great maritime power · 7 Geography at the exam · 8 Recap.
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-1"
NOTION = "Maritime Areas and Geopolitics"
NUM = 1
TITRE = "A maritime world"
SUIVANT = "Episode 2 · Riches of the sea, and its hidden network"
RYTHME = "vivant"
PRONONCIATION = {"TEUs": "tee-ee-yous", "TEU": "tee-ee-you", "CMA": "C M A", "CGM": "C G M", "Saadé": "Sah-day",
                 "Yangshan": "Yahng-shahn", "Waigaoqiao": "Why-gow-chyow", "Donghai": "Dong-high", "Chancay": "Chan-kye",
                 "Pasir": "Pah-seer", "Panjang": "Pahn-jahng", "Yangzijiang": "Yahng-dzuh-jyahng", "Ningbo": "Ning-bo",
                 "Zhoushan": "Joe-shahn", "Qingdao": "Ching-dow", "Guangzhou": "Gwahng-joe", "Shenzhen": "Shen-jen",
                 "Yantian": "Yahn-tyen", "Tianjin": "Tyen-jin", "Xi": "Shee", "Jinping": "Jin-ping", "Houthis": "Hoo-theez",
                 "Mandeb": "Man-deb", "Tanger": "Tahn-jay", "Gdansk": "Guh-dansk", "Dunkerque": "Dun-kerk",
                 "Havre": "Ahv-ruh", "Valemax": "Vah-lay-max", "Hedland": "Hed-land", "Maersk": "Mairsk",
                 "COSCO": "Cosco", "Klang": "Klahng", "Irina": "Ee-ree-na", "Barbie": "Bar-bee"}

MAP_ROUTES = "Map: the maritimisation of the global economy · Natural Earth data"

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="aube", humeur="mystere", carton=False,
         retenir="80% of world trade, by volume, travels by sea. The sea is the highway of globalisation, and a stake of power.",
         beats=[
        "{q1}Eighty per cent. That is the share of world trade, by volume, that travels by sea. Not by plane. Not by train. By ship.",
        "{-q1}{q2}So here are the two questions of this series. Is the sea the real engine of globalisation? "
        "And why have the oceans become a stake of power between states?",
        "{-q2}{plan}The series covers the whole theme, in eight episodes. {plan.1}Today: a maritime world. Ships, boxes and ports. "
        "{plan.2}Then the riches of the sea, and its hidden network of cables. {plan.3}Exclusive economic zones, choke points and the high seas. "
        "{plan.4}The Arctic: the route of the future? {plan.5}Claims and sea power. {plan.6}France, a great maritime power. "
        "{plan.7}Then an episode only for the exam, {plan.8}and a final recap.",
        "{-plan}{titre}",
        ("P", 3.0),
    ], vis={
        "q1": dict(type="question", t="80% of world trade travels by sea."),
        "q2": dict(type="question", t="Why have the oceans become a stake of power?"),
        "plan": dict(type="liste", titre="Maritime Areas and Geopolitics · eight episodes", items=[
            "A maritime world: ships, boxes, ports", "Riches of the sea, and its hidden network",
            "EEZs, choke points and the high seas", "The Arctic: the route of the future?", "Claims and sea power",
            "France, a great maritime power", "Geography at the exam", "Recap"], x=170, y=96, w=940),
        "titre": dict(type="titre", sur="DNL Geography · Maritime Areas · Episode 1", t="A maritime world",
                      sous="globalisation · containers · giant ships · ports"),
    }),

    # ================================================================ Intro.1 la mondialisation
    dict(id="mondialisation", chap="Globalisation", fond="nuit", humeur="lumiere",
         retenir="Key term. Globalisation: the growing interconnection of people, companies and governments worldwide, which also puts them in competition.",
         beats=[
        "{def1}Let's start with a key term: {!globalisation}globalisation. It is the process of increased interconnection among people, "
        "companies and governments worldwide. And don't forget the second half of the definition: this new linkage also puts them in competition.",
        "{def1.1}Why did it happen? Mainly thanks to improvements in transportation and communication, and to free trade. "
        "And globalisation has sped up the growth of international trade, and of cultural exchange.",
        "{-def1}{ban}So what carries most of it? The sea. On the twenty-ninth of September 2016, "
        "the Secretary-General of the United Nations, Ban Ki-moon, said it in one sentence.",
        ("C", "maritime transport is the backbone of global trade and the global economy", "c_ban"),
        "{-c_ban}{-ban}{ph1}Here is what this backbone looks like. Pasir Panjang, in Singapore: a terminal of the second biggest "
        "container port in the world. Look at where it stands: at the southern tip of the Malay Peninsula, between the Indian Ocean and the Pacific.",
        "This shows that globalisation connects the world through a few great port hubs.",
    ], vis={
        "def1": dict(type="def", cles=["interconnection", "competition"], terme="Key term · Globalisation",
                     t="The process of increased interconnection among people, companies and governments worldwide, which also puts them in competition.",
                     etape="Why: better transport and communication, free trade · Result: more trade, more cultural exchange", x=170, y=190, w=940),
        "ban": dict(type="mot", t="29 September 2016", g="Ban Ki-moon, Secretary-General of the United Nations", y=240, taille=84),
        "c_ban": dict(type="cit", a="Ban Ki-moon", o="UN Secretary-General, 29 September 2016", x=200, y=200, w=880),
        "ph1": dict(type="tableau", img="g1-e1-pasirpanjang", de=[1.0, .5, .5], a=[1.18, .45, .45],
                    legende="A container ship at the Pasir Panjang terminal, Singapore (photo: Wzhkevin, Wikimedia Commons, CC BY-SA 4.0)"),
    }),

    # ================================================================ Intro.2 autoroute et enjeu
    dict(id="enjeu", chap="A highway, and a stake", fond="nuit", humeur="mystere",
         retenir="The seas are both the highway of globalisation and a geopolitical stake. Five parts: maritimisation, geostrategy, new routes, conflicts, France.",
         beats=[
        "{cols1}So the sea plays two roles at once. {cols1.g}It is the highway of globalisation: it carries most of world trade. "
        "{cols1.d}And it is a geopolitical stake: states compete to control it.",
        "{-cols1}{five}That is why the theme has five parts. {five.1}One: the maritimisation of the global economy. "
        "{five.2}Two: the geostrategic importance of maritime areas. {five.3}Three: the emergence of new shipping routes. "
        "{five.4}Four: geopolitical conflict in maritime zones. {five.5}And five: France, a great maritime power.",
        ("P", 0.8),
        "{-five}{q3}But can the sea really be that political? Here is a strange case.",
        "{-q3}{scs}Vietnam, 2023. The film Barbie is banned. Why? Because one of its maps seemed to show China's nine-dash line: "
        "Beijing's claim over most of the South China Sea. A map drawn for a film… and a whole country bans it.",
        "{bar}This shows that the sea is so political that even a cartoon map becomes a geopolitical stake. "
        "The nine-dash line will come back in episode five.",
    ], vis={
        "cols1": dict(type="cols", g="A highway", gq="the sea carries most of world trade", d="A stake",
                      dq="states compete to control it", vs="+"),
        "five": dict(type="liste", titre="The theme in five parts", items=[
            "The maritimisation of the global economy", "The geostrategic importance of maritime areas",
            "The emergence of new shipping routes", "Geopolitical conflict in maritime zones", "France, a great maritime power"],
            x=170, y=130, w=940),
        "q3": dict(type="question", t="Can the sea really be that political?"),
        "scs": dict(type="tableau", img="g1-carte-scs-en", de=[1.0, .5, .45], a=[1.45, .5, .45],
                    legende="Map: territorial claims in the South China Sea · Natural Earth data"),
        "bar": dict(type="note", terme="Vietnam, 2023", cles=["Barbie", "nine-dash"],
                    t="The film Barbie is banned: one of its maps seemed to show China's “nine-dash line”.",
                    etape="Even a cartoon map becomes a geopolitical stake.", x=170, y=430, w=940),
    }),

    # ================================================================ I.1.1 80 %
    dict(id="quatrevingts", chap="Why the sea?", fond="nuit", humeur="lumiere",
         retenir="Seaborne trade: 80% of world trade by volume; about 6 billion tons loaded in 2000, almost 12 billion in the early 2020s. Three centres: North America, East Asia, Western Europe.",
         beats=[
        "{m80}Part one: the maritimisation of the global economy. And it starts with the figure you must know by heart. "
        "{!80%}Eighty per cent of world trade, by volume, travels by sea.",
        "{-m80}{q4}Why so much? Because there is simply no alternative. To move large amounts of freight over long distances, "
        "nothing can replace the ship. Shipping is the life blood of the global economy.",
        "{-q4}{gr1}And it keeps growing. Since the 1960s, seaborne trade has increased enormously. "
        "{gr1.1}Goods loaded on ships worldwide: about six billion tons in 2000. {gr1.2}Almost twelve billion in the early 2020s, "
        "according to UNCTAD. Nearly twice as much. {gr1.3}With only two dips: the crisis of 2009, and the Covid-19 pandemic, in 2020.",
        "{-gr1}{map1}And where do these ships sail? Mostly between the three centres of the global economy. "
        "On this map, in beige: North America, Western Europe… and Eastern Asia. The giant ships connect them, "
        "and the thickest line of all is the route between Asia and Europe.",
        "{-map1}{vm}Now, one ship shows why the sea has no rival. The Valemax ore carriers. Each of them carries about four hundred thousand tonnes "
        "of iron ore, from Brazilian ports to Chinese steel mills, across the Atlantic and the Indian Oceans. "
        "{vm.1}This shows that only ships can move such huge loads over such long distances.",
    ], vis={
        "m80": dict(type="mot", t="80%", g="of world trade, by volume, travels by sea", y=230, taille=150),
        "q4": dict(type="question", t="Why by sea?"),
        "gr1": dict(type="liste", titre="Goods loaded on ships worldwide (UNCTAD)", items=[
            "2000: about 6 billion tons", "Early 2020s: almost 12 billion tons", "Two dips: the 2009 crisis, Covid-19 (2020)"],
            x=170, y=150, w=940),
        "map1": dict(type="tableau", img="g1-carte-routes-en", de=[1.0, .5, .45], a=[1.12, .52, .38], legende=MAP_ROUTES),
        "vm": dict(type="note", terme="Valemax ore carriers · Brazil → China", cles=["400,000", "iron"],
                   t="About 400,000 tonnes of iron ore per ship, from Brazilian ports to Chinese steel mills.",
                   etape="Only ships can move such loads over such distances.", x=170, y=200, w=940),
    }),

    # ================================================================ I.1.2 la flotte
    dict(id="flotte", chap="A specialised fleet", fond="nuit", humeur="calme",
         retenir="The fleet is specialised. In tonnage, raw materials dominate: dry bulk 43% and oil tankers 28% in 2024. The great change since 1980: container ships, from a tiny share to 14%.",
         beats=[
        "{fl}The world fleet is not one kind of ship. It is specialised. {fl.1}Container ships. {fl.2}Oil tankers, and chemical tankers. "
        "{fl.3}Bulk carriers. {fl.4}Liquefied natural gas tankers, LNG tankers. {fl.5}Ro-ro ships, for vehicles. {fl.6}And general cargo ships.",
        "{-fl}{gf}Now, which ones weigh the most? Here are the shares of world fleet capacity, in dead-weight tons, in 1980 and in 2024. "
        "{gf.1}Oil tankers: half of the fleet in 1980… only twenty-eight per cent in 2024. "
        "{gf.2}Dry bulk, iron ore, grain, coal: up from twenty-seven to forty-three per cent. "
        "{gf.3}General cargo collapses, from seventeen to four. {gf.4}And container ships: from a tiny share… to fourteen per cent.",
        "So two lessons. The rise of the container ship is the great change since 1980. "
        "But in tonnage, raw materials still dominate: dry bulk and oil.",
        "{-gf}{ph2}Here is where the bulk comes from. Port Hedland, in Western Australia: the largest bulk export port in the world. "
        "It ships more than five hundred million tonnes a year, almost all of it iron ore, loaded onto bulk carriers bound for Asia.",
        "This shows that raw materials carried in bulk weigh most in sea trade.",
    ], vis={
        "fl": dict(type="liste", titre="A specialised fleet", items=[
            "Container ships", "Oil tankers and chemical tankers", "Bulk carriers: iron ore, grain, coal", "LNG tankers",
            "Ro-ro ships: vehicles", "General cargo ships"], x=170, y=110, w=940),
        "gf": dict(type="graphe", titre="Shares of world fleet capacity (dwt), 1980 → 2024 · UNCTAD", x=170, y=110, w=940, h=540,
                   ax=dict(x=[1972, 2052], y=[0, 55], gx=[1980, 2024], gy=[10, 20, 30, 40, 50], lx="", ly="% of capacity"),
                   el=[dict(type="droite", pts=[[1980, 50], [2024, 28]], c="el", ep=5, lbl="Oil tankers 50 → 28%", lp=[2038, 28]),
                       dict(type="droite", pts=[[1980, 27], [2024, 43]], c="vert", ep=5, lbl="Dry bulk 27 → 43%", lp=[2037, 43]),
                       dict(type="droite", pts=[[1980, 17], [2024, 4]], c="or", ep=5, lbl="General cargo 17 → 4%", lp=[2039, 4]),
                       dict(type="droite", pts=[[1980, 2], [2024, 14]], c="sa", ep=5, lbl="Container ships: tiny → 14%", lp=[2040, 15])]),
        "ph2": dict(type="tableau", img="g1-e1-porthedland", de=[1.0, .5, .5], a=[1.15, .55, .45],
                    legende="An iron-ore train at Port Hedland, Western Australia (photo: Nachoman-au, Wikimedia Commons, CC BY-SA 3.0)"),
    }),

    # ================================================================ I.1.3 la conteneurisation
    dict(id="conteneur", chap="The box that changed shipping", fond="aube", humeur="lumiere",
         retenir="Key term. Containerisation: standard metal boxes moved from ship to truck to train. Capacity in TEUs (one 20-ft box, 6.1 m). First container ship: the Ideal X, 1956.",
         beats=[
        "{q5}How do you load a ship fast… and cheap? With a box.",
        "{-q5}{def2}This is the second key term: {!containerisation}containerisation. The increasing use of intermodal freight transport "
        "in standard-sized metal boxes, twenty feet long, which can be transferred from one mode of transport to another: ship, truck, train. "
        "{def2.1}Intermodal is the key word: the same box goes on by train or by truck, without being opened.",
        "{-def2}{teu}And a unit you will see everywhere: the TEU, the twenty-foot equivalent unit. "
        "One TEU is the volume of one twenty-foot box, six point one metres long. Every figure about container ships is counted in TEUs.",
        "{-teu}{ix}Where did it begin? In 1956, the Ideal X sails from Newark to Houston: the first container ship. "
        "It is run by an American trucker, Malcolm McLean. The idea: boxes that go straight from trucks to the ship… and back onto trucks at the other end. "
        "{ix.1}This shows that a standard box cut out the slow handling of goods between transport modes.",
        "{-ix}{cr}And the rest followed. {cr.1}The standard box made loading fast and cheap. "
        "{cr.2}Containers became widespread in the 1980s. {cr.3}And today, they are the base of global supply chains.",
    ], vis={
        "q5": dict(type="question", t="How do you load a ship fast and cheap?"),
        "def2": dict(type="def", cles=["intermodal", "standard", "transferred"], terme="Key term · Containerisation",
                     t="The increasing use of intermodal freight transport in standard-sized metal boxes (20 ft), transferred from ship to truck to train.",
                     etape="The same box goes on by train or truck without being opened.", x=170, y=190, w=940),
        "teu": dict(type="mot", t="1 TEU", g="twenty-foot equivalent unit · one 20-ft box, 6.1 m long", y=240, taille=120),
        "ix": dict(type="note", terme="The Ideal X · Newark → Houston, 1956", cles=["first", "trucks"],
                   t="The first container ship, run by the American trucker Malcolm McLean: boxes straight from trucks to the ship, and back onto trucks.",
                   etape="A standard box cuts out the slow handling between transport modes.", x=170, y=190, w=940),
        "cr": dict(type="liste", titre="From one ship to a system", items=[
            "Fast and cheap loading", "1980s: containers become widespread", "Today: the base of global supply chains"],
            x=170, y=170, w=940),
    }),

    # ================================================================ I.1.4 le gigantisme
    dict(id="gigantisme", chap="Gigantism", fond="nuit", humeur="tension",
         retenir="Gigantism: ships keep growing to cut the cost of each container (about 24,000 TEUs). The giants can only sail between China and Europe, the only route with enough ports able to handle them.",
         beats=[
        "{m24}The logic is simple: the bigger the ship, the lower the cost of each container. So ships keep growing. "
        "Today the biggest container carriers carry about {!24,000 TEUs}twenty-four thousand TEUs.",
        "{-m24}{top}And the biggest all look alike. In the 2025 ranking, the ten biggest ship classes all carry between twenty-three thousand "
        "and twenty-four thousand three hundred and forty-six TEUs. The record: the MSC Irina.",
        "{-top}{gig}How big is that, really? {gig.1}Longer than four football fields, or five Airbus A380s. "
        "{gig.2}Bigger than the Empire State Building, or the Eiffel Tower. {gig.3}A propeller more than ten metres across. "
        "{gig.4}A tank of liquefied gas that could hold the Statue of Liberty. {gig.5}An engine as powerful as ten A380 jet engines. "
        "{gig.6}And its containers, end to end, would stretch for one hundred and forty-one kilometres.",
        "{-gig}{nd}The example: the CMA CGM Notre Dame, in service in 2026, on the China–Europe route. {nd.1}Twenty-four thousand TEUs. "
        "{nd.2}Three hundred and ninety-nine metres long, sixty-one point three metres wide. {nd.3}Powered by LNG, liquefied natural gas. "
        "{nd.4}Built in China, by Yangzijiang Shipbuilding. {nd.5}And it is only the first of ten sister ships. "
        "This shows that ships keep growing, to lower the cost of each container.",
        "{-nd}{map2}But there is a catch. These giants can only sail between China and Europe. Why? "
        "Because it is the only route with enough ports able to handle them.",
        "{-map2}{tr}And the trade goes both ways. {tr.g}Asia, the main manufacturing region, ships manufactured goods, electronics and steel to Europe. "
        "{tr.d}Europe exports machinery, chemicals, pharmaceuticals, food and luxury goods to Asia… which is also a major market.",
    ], vis={
        "m24": dict(type="mot", t="24,000 TEUs", g="the capacity of the biggest container ships", y=240, taille=120),
        "top": dict(type="note", terme="The ten biggest ship classes · 2025 ranking", cles=["23,000", "Irina"],
                    t="All between 23,000 and 24,346 TEUs. The record: the MSC Irina.",
                    etape="A ceiling: the giants need ports able to handle them.", x=170, y=200, w=940),
        "gig": dict(type="liste", titre="One giant container ship", items=[
            "Longer than 4 football fields, or 5 Airbus A380s", "Bigger than the Empire State Building or the Eiffel Tower",
            "A propeller more than 10 m across", "An LNG tank that could hold the Statue of Liberty",
            "An engine as powerful as 10 A380 jet engines", "Its containers, end to end: 141 km"], x=150, y=100, w=980),
        "nd": dict(type="liste", titre="The CMA CGM Notre Dame (2026)", items=[
            "24,000 TEUs", "399 m long, 61.3 m wide", "Powered by LNG", "Built in China by Yangzijiang Shipbuilding",
            "The first of ten sister ships"], x=170, y=120, w=940),
        "map2": dict(type="tableau", img="g1-carte-routes-en", de=[1.05, .5, .42], a=[1.75, .66, .36], legende=MAP_ROUTES),
        "tr": dict(type="cols", g="Asia → Europe", gq="manufactured goods, electronics, steel", d="Europe → Asia",
                   dq="machinery, chemicals, pharmaceuticals, food, luxury goods", vs="⇄"),
    }),

    # ================================================================ I.1.5 les armateurs
    dict(id="armateurs", chap="A handful of giants", fond="nuit", humeur="tension",
         retenir="An oligopoly. 2026: MSC 20.1% of capacity, Maersk 14.1%, CMA CGM 12.7%, COSCO 11.1%. CMA CGM (Marseille, 1978, Jacques Saadé) is third in the world.",
         beats=[
        "{q6}And who runs these ships? A handful of companies.",
        "{-q6}{def3}Container shipping is an {!oligopoly}oligopoly: it is concentrated in a few giant companies, European and Asian. "
        "{def3.1}They order the giant ships, and they design the routes.",
        "{-def3}{gc}Here are the four largest, in 2026. {gc.1}MSC, from Switzerland: six point one million TEUs, twenty point one per cent of the world's capacity. "
        "{gc.2}Maersk, from Denmark: four point two eight million, fourteen point one per cent. "
        "{gc.3}CMA CGM, from France: three point eight seven million, twelve point seven per cent. "
        "{gc.4}And COSCO Shipping, from China: three point three six million, eleven point one per cent. "
        "Add them up: four companies, more than half of the world's capacity. "
        "Then come Hapag-Lloyd, ONE, Evergreen, HMM, Yang Ming and ZIM.",
        "{-gc}{cma}Let's zoom in on number three. CMA CGM, based in Marseille: France's leading container shipping company. "
        "It was created in 1978 by Jacques Saadé, through a series of mergers, and it is now third in the world. "
        "{cma.1}His son, Rodolphe Saadé, chairman and CEO, wants more: to make it the second-largest shipping line by 2027. "
        "This shows that a few giant firms dominate… and compete for the top.",
    ], vis={
        "q6": dict(type="question", t="Who runs the ships?"),
        "def3": dict(type="def", cles=["oligopoly", "few"], terme="An oligopoly",
                     t="Container shipping is concentrated in a few giant companies, European and Asian.",
                     etape="They order the giant ships and design the routes.", x=170, y=200, w=940),
        "gc": dict(type="graphe", titre="The four largest container shipping companies, 2026 (million TEUs)", x=150, y=120, w=980, h=500,
                   ax=dict(x=[0, 9], y=[0, 5], gx=[0, 2, 4, 6, 8], gy=[], lx="million TEUs", ly=""),
                   el=[dict(type="droite", pts=[[0, 4], [6.10, 4]], c="el", ep=40, lbl="MSC (Switzerland) · 20.1%", lp=[7.55, 4.62]),
                       dict(type="droite", pts=[[0, 3], [4.28, 3]], c="vert", ep=40, lbl="Maersk (Denmark) · 14.1%", lp=[5.75, 3.62]),
                       dict(type="droite", pts=[[0, 2], [3.87, 2]], c="sa", ep=40, lbl="CMA CGM (France) · 12.7%", lp=[5.4, 2.62]),
                       dict(type="droite", pts=[[0, 1], [3.36, 1]], c="or", ep=40, lbl="COSCO (China) · 11.1%", lp=[4.75, 1.62])]),
        "cma": dict(type="note", terme="CMA CGM · Marseille", cles=["1978", "third"],
                    t="Created in 1978 by Jacques Saadé through a series of mergers: France's leading container shipping company, third in the world.",
                    etape="Rodolphe Saadé, chairman and CEO: the world's second shipping line by 2027?", x=170, y=190, w=940),
    }),

    # ================================================================ I.1.6 les ports
    dict(id="ports", chap="The ports move to Asia", fond="nuit", humeur="lumiere",
         retenir="Container ports have moved to East Asia: in 2018, Shanghai 42 million TEUs, Singapore 36.6; Rotterdam, the first European port, only 11th. Shanghai: 50 million TEUs in 2024, a world first.",
         beats=[
        "{map3}Now the ports. Where are the great container ports of the world? Look at this map: most of them are in East Asia.",
        "{-map3}{hist}It did not happen by chance. {hist.1}From the 1980s, export-oriented industrialisation policies in Hong Kong, "
        "Taiwan and South Korea sustained the growth of container traffic. "
        "{hist.2}China followed in the late 1980s: first in the Pearl River Delta, then in the Yangtze Delta, around Shanghai. "
        "Today the ports of the Yangtze River Delta handle about one container in ten in the world. "
        "{hist.3}Meanwhile, Europe's Northern Range was the world's first container region… until the mid-1990s, when south China took the lead. "
        "{hist.4}And in the past ten years, Shanghai, Guangzhou, Shenzhen, Qingdao and Ningbo have joined Hong Kong, Busan and Singapore "
        "as the world's major maritime hubs.",
        "{-hist}{gp}Look at the ranking of 2018, in million TEUs. {gp.1}Shanghai: forty-two. {gp.2}Singapore: thirty-six point six. "
        "{gp.3}Then Ningbo, {gp.4}Shenzhen, {gp.5}Guangzhou, {gp.6}Busan, {gp.7}Hong Kong, {gp.8}Qingdao, {gp.9}Tianjin {gp.10}and Dubai. "
        "{gp.11}And the first European port? Rotterdam… only eleventh, with fourteen point five.",
        "{-gp}{map4}The example is Shanghai. It overtook Singapore in 2010. And in 2024, it became the first port in the world "
        "to handle fifty million TEUs in a year. The busiest container port on the planet, for fifteen years in a row. "
        "This shows that the centre of world shipping has moved to China.",
        "{-map4}{sg}And Singapore is still a giant: connected to more than six hundred ports, it handled thirty-nine million TEUs in 2023.",
    ], vis={
        "map3": dict(type="tableau", img="g1-carte-routes-en", de=[1.0, .5, .45], a=[2.1, .76, .36], legende=MAP_ROUTES),
        "hist": dict(type="liste", titre="How the ports moved to East Asia", items=[
            "1980s: export-oriented industrialisation in Hong Kong, Taiwan, South Korea",
            "Late 1980s: China, Pearl River Delta then Yangtze Delta (1 container in 10)",
            "Mid-1990s: south China overtakes Europe's Northern Range",
            "Past ten years: Shanghai, Guangzhou, Shenzhen, Qingdao, Ningbo join the major hubs"], x=130, y=110, w=1020),
        "gp": dict(type="graphe", titre="The leading container ports, 2018 (million TEUs)", x=150, y=100, w=980, h=560,
                   marges=[40, 26, 30, 40],
                   ax=dict(x=[0, 60], y=[0, 12], gx=[], gy=[], lx="", ly=""),
                   el=[dict(type="droite", pts=[[0, 11.5 - i], [v, 11.5 - i]], c=("ca" if n == "Rotterdam" else "el"), ep=24,
                            lbl=f"{n} {v:g}", lp=[v + (6.2 if len(n) > 8 else 4.9), 11.5 - i])
                       for i, (n, v) in enumerate([("Shanghai", 42), ("Singapore", 36.6), ("Ningbo", 26.4), ("Shenzhen", 25.7),
                                                   ("Guangzhou", 21.9), ("Busan", 21.7), ("Hong Kong", 19.6), ("Qingdao", 19.3),
                                                   ("Tianjin", 16), ("Dubai", 15), ("Rotterdam", 14.5)])]),
        "map4": dict(type="tableau", img="g1-carte-routes-en", de=[1.9, .78, .34], a=[2.6, .8, .3], legende=MAP_ROUTES),
        "sg": dict(type="note", terme="Also · Singapore", cles=["600", "39"],
                   t="Connected to more than 600 ports, it handled 39 million TEUs in 2023.", x=170, y=220, w=940),
    }),

    # ================================================================ I.1.7 l'interface portuaire
    dict(id="interface", chap="Hinterland and foreland", fond="aube", humeur="calme",
         retenir="A port is an interface between a hinterland (production) and a foreland (overseas markets). Ports move offshore: Shanghai, from the city centre to Waigaoqiao, then to Yangshan.",
         beats=[
        "{cols2}So what is a port, exactly? An interface. {cols2.g}On one side, the hinterland: the land it serves, with the production of its factories. "
        "{cols2.d}On the other side, the foreland: the overseas markets it connects to.",
        "{-cols2}{lit}And ports transform the coasts. {lit.1}To keep up with container trade, new deep-water ports are built offshore. "
        "{lit.2}They are more and more automated: smart ports. {lit.3}And they are linked to river ports inland. "
        "{lit.4}This rising concentration of people and activities on the coasts has a name: the {!maritimisation}maritimisation of the world. "
        "And this land use also contributes to environmental degradation.",
        "{-lit}{st}The example is Shanghai, in three moves. {st.1}At first, the port is in the city centre. "
        "{st.2}Then it moves to the estuary of the Yangtze, at Waigaoqiao. "
        "{st.3}And then it goes offshore, to the reclaimed islands of Yangshan, to receive ships with a draft of up to about sixteen metres.",
        "{-st}{ph3}Here is Yangshan: a deep-water harbour, built on islands reclaimed from the sea.",
        "{-ph3}{ph4}And here is its link to the mainland: the Donghai Bridge, the world's longest sea bridge. "
        "Yangshan is partnered with twenty-two ports along the Yangtze, sixteen of them in the Yangtze River Delta. "
        "This shows that ports move offshore to receive the giant ships.",
    ], vis={
        "cols2": dict(type="cols", g="Hinterland", gq="the land a port serves: production, factories", d="Foreland",
                      dq="the overseas markets it connects to", vs="⇄"),
        "lit": dict(type="liste", titre="How ports reshape the coasts", cles=["maritimisation"], items=[
            "New deep-water ports built offshore", "Automated “smart ports”", "Linked to river ports inland",
            "Maritimisation: people and activities move to the coasts (and degrade them)"], x=170, y=140, w=940),
        "st": dict(type="liste", titre="Shanghai: a port that moves out to sea", items=[
            "The city centre", "The estuary: Waigaoqiao", "Offshore: the reclaimed islands of Yangshan (draft up to ≈ 16 m)"],
            x=170, y=170, w=940),
        "ph3": dict(type="tableau", img="g1-e1-yangshan", de=[1.0, .5, .5], a=[1.2, .45, .55],
                    legende="Port of Shanghai, Yangshan Deep-water Harbour Zone (photo: Alex Needham, Wikimedia Commons, public domain)"),
        "ph4": dict(type="tableau", img="g1-e1-donghai", de=[1.0, .5, .5], a=[1.2, .6, .45],
                    legende="The Donghai Bridge, Shanghai (photo: Zhang 2008, Wikimedia Commons, public domain)"),
    }),

    # ================================================================ à toi : Yangshan
    dict(id="yangshan", chap="Your turn · why Yangshan?", fond="aube", humeur="calme",
         retenir="Why Yangshan? The growth of container trade since 1991 · gigantism (16-m draft) · no space in the city and the estuary · stay first, compete with Singapore, serve the Yangtze.",
         beats=[
        "{ex1}Your turn. A question on the example we just saw: {!why}why was it necessary to build the port of Yangshan? "
        "And careful: more than one answer is expected.",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{rep1}Here is a model answer, with four reasons. {rep1.1}One: the growth of containerised trade since the reforms of 1991. "
        "The old port could not keep up. {rep1.2}Two: gigantism. Ultra-large container ships need deep water, a draft of sixteen metres, "
        "which the shallow, silted estuary did not offer. {rep1.3}Three: the lack of space, in the city and in the estuary: so the port moved offshore. "
        "{rep1.4}And four: to stay the world's first port, to compete with Singapore, and to serve the Yangtze hinterland.",
        "{-rep1}{dif}And why was it complicated? Because islands had to be reclaimed from the sea, far from the coast, "
        "and a sea bridge, the longest in the world, had to be built. Work at sea, in an area of currents and typhoons: "
        "costly, and technically difficult.",
    ], vis={
        "ex1": dict(type="exo", niveau="quiz", titre="Why was it necessary to build the port of Yangshan?",
                    src="Question written for this video", enonce=["More than one answer expected: give at least three reasons."]),
        "pa1": dict(type="pause", t="Why was it necessary to build the port of Yangshan? Find at least three reasons.",
                    sous="Pause the video, write your answer, then play on to compare."),
        "rep1": dict(type="liste", titre="A model answer", items=[
            "Container trade grew after the 1991 reforms: the old port could not keep up",
            "Gigantism: giant ships need deep water (16-m draft), the silted estuary did not offer it",
            "No space left in the city and the estuary: the port moved offshore",
            "Stay the world's first port, compete with Singapore, serve the Yangtze hinterland"], x=130, y=120, w=1020),
        "dif": dict(type="note", terme="Why was it complicated?", cles=["reclaimed", "bridge"],
                    t="Islands reclaimed from the sea, far from the coast, and the world's longest sea bridge to build.",
                    etape="Work at sea, among currents and typhoons: costly and technically difficult.", x=170, y=200, w=940),
    }),

    # ================================================================ I.1.8 chaînes de valeur et NDIT
    dict(id="chaines", chap="Value chains", fond="nuit", humeur="lumiere",
         retenir="Container shipping connects global value chains and shaped the NIDL: headquarters in the developed world, factories near the ports of less developed countries. China discharges ≈ 2.6 billion tons, Australia loads ≈ 1.5 billion (2023).",
         beats=[
        "{def4}Why do so many goods cross the oceans? Because production itself is split across the world. "
        "This is a {!global value chain}global value chain: production split into stages, located in different countries. "
        "{def4.1}And seaborne trade connects the stages: it carries raw materials and semi-processed goods to production hubs, "
        "and it delivers finished products to consumers.",
        "{-def4}{nidl}Container shipping made this possible. It allowed transnational corporations, TNCs, to source goods all over the world, "
        "and to build global production networks. And it shaped the New International Division of Labour. "
        "{nidl.g}In the developed world: the offices and the headquarters. "
        "{nidl.d}Close to the ports of less developed countries: the factories, to take advantage of cheaper labour. "
        "Think of Unilever, H&M or Apple: for these three, the factories are in Asia. The result is the maritimisation of whole economies.",
        "{-nidl}{gca}Here is the example. {gca.g}Australia loads the most seaborne cargo in the world: about one point five billion tons in 2023, "
        "mainly iron ore and coal… and much of it is bound for China. "
        "{gca.d}And China discharges the most: about two point six billion tons. Those are UNCTAD figures, published in 2025. "
        "This shows that ships feed raw materials to the world's great production hub.",
    ], vis={
        "def4": dict(type="def", cles=["stages", "countries"], terme="Global value chain",
                     t="Production split into stages located in different countries.",
                     etape="Ships carry raw materials and semi-processed goods to production hubs, then finished products to consumers.",
                     x=170, y=200, w=940),
        "nidl": dict(type="cols", g="Developed world", gq="offices and headquarters", d="Less developed countries",
                     dq="factories close to the ports: cheaper labour (Unilever, H&M, Apple in Asia)", vs="↔",
                     repere="the New International Division of Labour (NIDL)"),
        "gca": dict(type="cols", g="Australia · loads the most", gq="≈ 1.5 billion tons (2023): iron ore and coal, much of it for China",
                    d="China · discharges the most", dq="≈ 2.6 billion tons (2023)", vs="→", repere="UNCTAD, 2025"),
    }),

    # ================================================================ I.1.9 les États
    dict(id="etats", chap="States draw the routes", fond="nuit", humeur="tension",
         retenir="States shape maritime routes: China, a “commercial thalassocracy”, builds the Belt and Road. Chancay (Peru): 60% owned by COSCO, opened in November 2024, −20% time and cost to Shanghai.",
         beats=[
        "{q7}Are trade routes drawn only by companies? No. States shape them too.",
        "{-q7}{bri}Look at China. Because of the dominance of its port range, it has been called a {!commercial thalassocracy}commercial thalassocracy: "
        "a power whose strength rests on the sea. {bri.1}China integrates its ports into the Belt and Road Initiative, with new routes to foreign ports. "
        "{bri.2}The goal: to secure its supplies of raw materials and food. "
        "{bri.3}In South America, for instance, the new lines bring iron ore from Peru, lithium from Bolivia, Chile and Argentina… and Peruvian fruit.",
        "{-bri}{map5}And the symbol of this strategy is here, on the Pacific coast of Peru: the port of Chancay. "
        "{chy}{chy.1}It is sixty per cent owned by the Chinese company COSCO. {chy.2}It was inaugurated in November 2024, in the presence of Xi Jinping. "
        "{chy.3}And its direct lines to Shanghai and Ningbo-Zhoushan cut sailing times and costs by twenty per cent, compared with routes calling in Mexico.",
        "This shows that China designs new routes to secure its supplies.",
    ], vis={
        "q7": dict(type="question", t="Who draws the trade routes?"),
        "bri": dict(type="liste", titre="China, a “commercial thalassocracy”", cles=["Belt", "secure"], items=[
            "Its ports integrated into the Belt and Road Initiative (BRI)", "Goal: secure raw materials and food",
            "South America: iron ore (Peru), lithium (Bolivia, Chile, Argentina), Peruvian fruit"], x=170, y=150, w=940),
        "map5": dict(type="tableau", img="g1-carte-routes-en", de=[1.0, .5, .45], a=[1.9, .25, .5], legende=MAP_ROUTES),
        "chy": dict(type="liste", titre="Chancay, Peru", petit=True, bande=True, items=[
            "60% owned by COSCO (China)", "Inaugurated in November 2024, with Xi Jinping",
            "Direct lines to Shanghai, Ningbo-Zhoushan: −20% time and cost"], x=700, y=150, w=540),
    }),

    # ================================================================ suivre un navire
    dict(id="navire", chap="Follow one ship", fond="nuit", humeur="lumiere",
         retenir="FAL 1: weekly, 15 ships, 11 ports of call, a 105-day round trip; to Europe through Malacca, Bab el-Mandeb, Suez and Gibraltar; back round the Cape of Good Hope, away from the Houthi attacks.",
         beats=[
        "{ex2}Now let's put everything together, with one ship: the CMA CGM Notre Dame. Four questions. "
        "{ex2.q1}What type of vessel is it? {ex2.q2}Who owns it? {ex2.q3}What is its route, how long does it take, and which straits does it cross? "
        "{ex2.q4}And what does it carry, and why by sea?",
        "{-ex2}{a12}{a12.1}One: an ultra-large container ship, one of the biggest in the world. "
        "{a12.2}Two: it is owned and operated by the French company CMA CGM, and it flies the French flag… "
        "{a12.3}but it was built in China.",
        "{-a12}{map6}Three: the route. It sails on the French Asia Line 1, FAL 1. {fal}{fal.1}A weekly loop, with fifteen ships "
        "{fal.2}and eleven ports of call, among them Ningbo, Shanghai and Yantian in China, Singapore, Port Klang, Tanger Med… "
        "and in Northern Europe, Southampton, Le Havre, Dunkerque and Gdansk. {fal.3}One round trip takes one hundred and five days.",
        "{-fal}{-map6}{map7}Towards Europe, it crosses the Strait of Malacca, Bab el-Mandeb, the Suez Canal and the Strait of Gibraltar. "
        "And back to Asia? It sails round the Cape of Good Hope, to avoid the Red Sea, where the Houthis have attacked ships since late 2023. "
        "In January 2026, CMA CGM sent three of its services back round the Cape: FAL 1, FAL 3 and MEX.",
        "{-map7}{a4}Four: what does it carry? {a4.g}From China: electronics, clothing, furniture, toys, machinery, car parts, household appliances. "
        "{a4.d}From Europe: machinery, chemicals, pharmaceuticals, food and luxury goods. "
        "And why by sea? Because the sea is the only way to move such volumes over such distances. Gigantism makes the cost per container very low. "
        "And the containers then go on by train or by truck, without being opened.",
    ], vis={
        "ex2": dict(type="exo", niveau="quiz", titre="Follow the CMA CGM Notre Dame",
                    questions=["What type of vessel is it?", "Who owns it?",
                               "What is its route? How long does it take? Which straits does it cross?",
                               "What does it carry? Why by sea?"]),
        "a12": dict(type="liste", titre="1 · Type   2 · Owner", items=[
            "An ultra-large container ship: 24,000 TEUs, 399 m", "Owned and operated by CMA CGM, French flag", "… built in China"],
            x=170, y=170, w=940),
        "map6": dict(type="tableau", img="g1-carte-routes-en", de=[1.0, .5, .45], a=[1.3, .62, .38], legende=MAP_ROUTES),
        "fal": dict(type="liste", titre="French Asia Line 1 (FAL 1)", petit=True, bande=True, items=[
            "Weekly loop · 15 ships", "11 ports of call: Ningbo, Shanghai, Yantian, Singapore, Port Klang, Tanger Med, Southampton, Le Havre, Dunkerque, Gdansk…",
            "Round trip: 105 days"], x=40, y=400, w=560),
        "map7": dict(type="tableau", img="g1-carte-routes-en", de=[1.3, .6, .42], a=[1.8, .56, .52], legende=MAP_ROUTES),
        "a4": dict(type="cols", g="From China", gq="electronics, clothing, furniture, toys, machinery, car parts, household appliances",
                   d="From Europe", dq="machinery, chemicals, pharmaceuticals, food, luxury goods", vs="⇄",
                   repere="by sea: huge volumes, low cost per container, boxes never opened"),
    }),

    # ================================================================ à toi : un paragraphe d'essay
    dict(id="essay", chap="Your turn · an essay paragraph", fond="aube", humeur="calme",
         retenir="Key issue: assess the main factors affecting maritime trade patterns. Four factors: demand and production · technology · ports and choke points · geopolitics and states.",
         beats=[
        "{ex3}Now, the exam. Here is a key issue of the theme: {!Assess}assess the main factors affecting maritime trade patterns.",
        "{-ex3}{fac}You can find four factors, each with an example. {fac.1}Demand and production: Asia, the workshop; the New International Division of Labour, "
        "with Apple or H&M. {fac.2}Technology: containerisation and gigantism, with the CMA CGM Notre Dame and its twenty-four thousand TEUs. "
        "{fac.3}Ports and choke points: Shanghai and its fifty million TEUs; Malacca, Suez. "
        "{fac.4}And geopolitics and states: the Houthi attacks, which send ships round the Cape; Chancay, and the Belt and Road.",
        "{-fac}{pa2}",
        ("P", 2.0),
        "{-pa2}{mod}Here is a model paragraph, written for this video. {mod.1}Technology is a major factor in maritime trade patterns. "
        "{mod.2}First, containerisation: since the Ideal X of 1956, the same standard box has gone from ship to truck to train, and containers became widespread "
        "in the 1980s. Second, gigantism: the biggest ships, like the CMA CGM Notre Dame, carry twenty-four thousand TEUs. "
        "{mod.3}As a result, the cost of each container falls, and trade becomes massive and cheap. "
        "{mod.4}But technology does not act alone: the giants can only sail between China and Europe, the only route with enough ports able to handle them. "
        "So technology explains the scale of maritime trade, but ports and Asian production decide where it goes.",
    ], vis={
        "ex3": dict(type="exo", niveau="essay", titre="Assess the main factors affecting maritime trade patterns.",
                    src="A key issue of the theme", enonce=["Four factors, one example each; then write one paragraph."]),
        "fac": dict(type="liste", titre="Four factors · one example each", items=[
            "Demand and production: Asia, the workshop; NIDL (Apple, H&M)",
            "Technology: containerisation, gigantism (Notre Dame, 24,000 TEUs)",
            "Ports and choke points: Shanghai 50 M TEUs; Malacca, Suez",
            "Geopolitics and states: Houthi attacks → the Cape; Chancay and the BRI"], x=130, y=120, w=1020),
        "pa2": dict(type="pause", t="Write one paragraph on the technology factor: point, evidence, explanation, assessment.",
                    sous="Pause the video, write it on a sheet, then play on for a model."),
        "mod": dict(type="liste", titre="A model paragraph", items=[
            "Point: technology is a major factor", "Evidence: containerisation (Ideal X 1956 → 1980s); gigantism (Notre Dame, 24,000 TEUs)",
            "Explanation: a lower cost per container → massive, cheap trade",
            "Assessment: the giants need ports (Asia–Europe only): ports and Asian production decide where trade goes"],
            x=130, y=120, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Recap", fond="nuit", humeur="calme",
         retenir="A maritime world: 80% of trade by sea, container ships of 24,000 TEUs, a few companies, ports in East Asia, value chains and the routes drawn by states.",
         beats=[
        "{carte}Let's sum up. {carte.1}Globalisation is maritime: eighty per cent of world trade by volume, between the three centres of the global economy. "
        "{carte.2}The ships: containerisation, gigantism up to twenty-four thousand TEUs, and a handful of companies, MSC, Maersk, CMA CGM and COSCO. "
        "{carte.3}The ports: they have moved to East Asia, Shanghai first, and they move offshore, like Yangshan. "
        "{carte.4}And behind the flows: global value chains, the New International Division of Labour… and states, like China at Chancay.",
        ("P", 4.0),
        "{-carte}{fin}Next episode: the riches of the sea. Fish, oil and gas, minerals… and a hidden network under the waves.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="A MARITIME WORLD", branches=[
            dict(t="Globalisation", items=["interconnection + competition", "80% of trade by volume", "three centres"]),
            dict(t="Ships", items=["containerisation · TEU", "gigantism: 24,000 TEUs", "MSC · Maersk · CMA CGM · COSCO"]),
            dict(t="Ports", items=["East Asia: Shanghai 50 M TEUs", "hinterland · foreland", "offshore: Yangshan"]),
            dict(t="Chains and states", items=["value chains · NIDL", "Australia → China", "BRI · Chancay"])]),
        "fin": dict(type="mot", t="Next: riches of the sea", g="Episode 2 · fish, oil, minerals, cables", y=270, taille=78),
    }),
]

QUIZ = [
    dict(q="What share of world trade, by volume, travels by sea?",
         r=["80%", "50%", "30%", "95%"], ok=0, voir="m80",
         ex="There is no alternative to the ship for moving large amounts of freight over long distances."),
    dict(q="What is containerisation?",
         r=["Moving goods in standard metal boxes from ship to truck to train", "Building ever bigger ports offshore",
            "Shipping raw materials in bulk", "Concentrating shipping in a few companies"], ok=0, voir="def2",
         ex="A key term: intermodal transport in 20-ft boxes; capacity is counted in TEUs."),
    dict(q="Which type of ship has the largest share of world fleet capacity in 2024?",
         r=["Dry bulk carriers (43%)", "Oil tankers (28%)", "Container ships (14%)", "General cargo ships (4%)"], ok=0, voir="gf",
         ex="In tonnage, raw materials dominate; the great change since 1980 is the rise of the container ship."),
    dict(q="Why can the biggest container ships only sail between China and Europe?",
         r=["It is the only route with enough ports able to handle them", "They are too slow for the Pacific",
            "Other routes are closed by treaties", "They only carry oil"], ok=0, voir="map2",
         ex="Gigantism lowers the cost per container, but the giants need deep ports."),
    dict(q="Which company is third in the world for container shipping?",
         r=["CMA CGM (France)", "MSC (Switzerland)", "Maersk (Denmark)", "COSCO (China)"], ok=0, voir="gc",
         ex="Created in 1978 by Jacques Saadé in Marseille; MSC is first, Maersk second."),
    dict(q="In 2024, which port became the first to handle 50 million TEUs in a year?",
         r=["Shanghai", "Singapore", "Rotterdam", "Ningbo"], ok=0, voir="map4",
         ex="Shanghai overtook Singapore in 2010; Rotterdam, the first European port, was only 11th in 2018."),
    dict(q="What is the hinterland of a port?",
         r=["The land it serves, with its production", "The overseas markets it connects to",
            "The deep water where giant ships anchor", "The bridge linking it to the mainland"], ok=0, voir="cols2",
         ex="The foreland is the overseas markets; the port is the interface between the two."),
    dict(q="Why does the port of Chancay, in Peru, matter to China?",
         r=["Its direct lines to Shanghai secure China's supplies, 20% faster and cheaper", "It is China's main naval base",
            "It is the world's busiest container port", "It exports Chinese goods to Mexico"], ok=0, voir="map5",
         ex="60% owned by COSCO, opened in November 2024: an example of the Belt and Road Initiative."),
]

CREDITS = [
    "Maps: drawn for this series from Natural Earth data (public domain).",
    "Photographs: Pasir Panjang terminal, Singapore (Wzhkevin, Wikimedia Commons, CC BY-SA 4.0); iron-ore train at Port Hedland "
    "(Nachoman-au, Wikimedia Commons, CC BY-SA 3.0); Yangshan Deep-water Harbour (Alex Needham, Wikimedia Commons, public domain); "
    "the Donghai Bridge (Zhang 2008, Wikimedia Commons, public domain).",
    "Figures: UNCTAD and the published sources named on screen.",
    "Music: original. Voice: synthetic.",
]
