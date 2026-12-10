"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 8 : « Recap ».

Même chaîne que les séries d'histoire (voir h3_7.py, le récap de H3) : outils/serie-philo/generer.py g1_8 ; sortie dans dnl/serie/.
Pas de globe animé en géographie : les cartes du thème sont des images (dnl/serie/img/g1-carte-*-en.jpg, type tableau).
Contenu : tout le thème en douze minutes environ — les cinq parties et leurs chiffres clés, les six key terms et leurs
définitions, les lieux à connaître sur les cartes, une frise de dix dates, une carte mentale et un quiz final.
Tous les faits viennent du chapitre G1 tel qu'il est publié (les idées sont citées en commentaire, ex. « II.2.4 »).
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-8"
NOTION = "Maritime Areas and Geopolitics"
NUM = 8
TITRE = "Recap"
SUIVANT = ""
RYTHME = "vivant"
PRONONCIATION = {"Yangshan": "Yahng-shahn", "Chancay": "Chan-kai", "Xi Jinping": "Shee Jin-ping",
                 "Bab el-Mandeb": "Bab el-Man-deb", "Houthi": "Hoo-thee", "Hormuz": "Hor-mooz", "Malacca": "Ma-lacka",
                 "COSCO": "Cosco", "Spratly": "Sprat-lee", "Spratlys": "Sprat-lees", "Montego": "Mon-tee-go",
                 "UNCLOS": "Un-klos", "TEUs": "T E Us", "Maersk": "Mersk", "MSC": "M S C", "BBNJ": "B B N J",
                 "COP15": "Cop fifteen", "Karish": "Ka-reesh", "Qana": "Ka-na", "Saint-Nazaire": "San Na-zair",
                 "Le Havre": "Luh Ahvr", "Toulon": "Too-lon", "Marseille": "Mar-say", "Fos": "Foss",
                 "Charles de Gaulle": "Sharl de Goal", "Murmansk": "Moor-mansk", "Bahrain": "Bah-rain",
                 "Ki-moon": "Kee-moon", "Nasser": "Nas-ser", "EEZ": "E E Z", "EEZs": "E E Zs", "CMA": "C M A",
                 "CGM": "C G M", "Polynesia": "Polly-nee-zha", "Marseille-Fos": "Mar-say Foss"}

CARTE_ROUTES = "Map: The maritimisation of the global economy · Natural Earth data"
CARTE_CHOKE = "Map: Oil and the choke points · Natural Earth data"
CARTE_ARCTIC = "Map: The Arctic shipping routes · Natural Earth data"
CARTE_SCS = "Map: Territorial claims in the South China Sea · Natural Earth data"
CARTE_BASES = "Map: US Navy forward deployed bases · Natural Earth data"
CARTE_MONDE = "Map: French maritime power in the world · Natural Earth data"
CARTE_METRO = "Map: Ports, naval bases and shipyards of mainland France · Natural Earth data"
CARTE_SYNTH = "Map: Maritime areas in globalisation, a synthesis · Natural Earth data"

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="aube", humeur="lumiere", carton=False, beats=[
        "{q1}The whole theme, in about twelve minutes. Ready?",
        "{-q1}{plan}Here is the plan. {plan.1}The five parts, one by one, with their key figures and their maps. "
        "{plan.2}Then ten dates. {plan.3}The six key terms, with their definitions. {plan.4}The places to know. "
        "{plan.5}And a final quiz, to check that it has all stuck.",
        "{-plan}{titre}",
        ("P", 1.5),
    ], vis={
        "q1": dict(type="question", t="The whole theme, in twelve minutes."),
        "plan": dict(type="liste", titre="The recap", items=[
            "The five parts · key figures · maps", "Ten dates", "Six key terms", "The places to know", "A final quiz"],
            x=250, y=130, w=780),
        "titre": dict(type="titre", sur="DNL Geography · G1 · Episode 8", t="Recap",
                      sous="Maritime Areas and Geopolitics · the whole theme"),
    }),

    # ================================================================ introduction  (Intro.1, Intro.2)
    dict(id="intro", chap="The big idea", fond="aube", humeur="calme",
         retenir="Globalisation: the growing interconnection of people, companies and governments worldwide, which also puts them in competition. The sea carries most of it… and states compete to control it.",
         beats=[
        "{gl}One key term opens the theme: {!Globalisation}globalisation. The growing interconnection of people, companies and governments worldwide… "
        "a linkage that also puts them in competition.",
        "{-gl}{c_ban}And the sea carries most of it. In September 2016, the UN Secretary-General, Ban Ki-moon, put it like this:",
        ("C", "Maritime transport is the backbone of global trade and the global economy.", "c_ban"),
        ("P", 1.0),
        "{-c_ban}{deux}So the seas are two things at once. {deux.g}A highway, the highway of globalisation. "
        "{deux.d}And a geopolitical stake, which states compete to control.",
    ], vis={
        "gl": dict(type="def", terme="Globalisation", cles=["interconnection", "competition"],
                   t="The growing interconnection of people, companies and governments worldwide, which also puts them in competition.",
                   etape="Key term · the introduction", x=170, y=170, w=940),
        "c_ban": dict(type="cit", a="Ban Ki-moon", o="UN Secretary-General, 29 September 2016", x=170, y=200, w=940),
        "deux": dict(type="cols", g="A highway", gq="the sea carries most of world trade", d="A stake", dq="states compete to control it",
                     vs="+"),
    }),

    # ================================================================ partie I  (I.1.1 – I.3.1)
    dict(id="p1", chap="I. Maritimisation of the global economy", fond="nuit", humeur="lumiere",
         retenir="80% of world trade by volume goes by sea · containerisation · ships of 24,000 TEUs · four giant shipping companies · Shanghai, 50 million TEUs in 2024 · Chancay, Peru · 30% of oil and gas offshore · the Internet's cables.",
         beats=[
        "{cr}Part one: the maritimisation of the global economy. Look at the map. Three centres, North America, East Asia, Western Europe, "
        "and the great routes that link them, through Suez, Malacca and Panama.",
        "{-cr}{f1}The key figures. {f1.1}Eighty per cent of world trade, by volume, travels by sea, because nothing else can move such loads so far. "
        "{f1.2}Containerisation: one standard box, twenty feet long, for the ship, the truck and the train. "
        "{f1.3}Ships keep growing: the CMA CGM Notre Dame, in 2026, carries twenty-four thousand TEUs, and it is three hundred and ninety-nine metres long. "
        "{f1.4}Four companies lead container shipping: MSC, Maersk, CMA CGM and COSCO. "
        "{f1.5}And the great ports are now Chinese. In 2024, Shanghai became the first port in the world to handle fifty million TEUs in a year.",
        "{-f1}{cz}Two more ideas. {cz.1}Ports move offshore for the giant ships: Shanghai went from the city centre to the islands of Yangshan. "
        "{cz.2}And states draw new routes. Chancay, in Peru: sixty per cent owned by the Chinese company COSCO, "
        "inaugurated in November 2024 in the presence of Xi Jinping. This shows that China designs new routes to secure its supplies.",
        "{-cz}{res}The sea is also a reservoir. {res.1}About thirty per cent of the world's oil and gas comes from offshore fields, "
        "in ever deeper and riskier waters, as Deepwater Horizon showed in 2010. "
        "{res.2}Fish: in 2022, China harvested eighty-eight point six million tonnes of fish, seafood and seaweed, seventy-five point four of them from aquaculture. "
        "{res.3}And the Internet itself lies on the seabed, in submarine cables.",
        ("P", 1.0),
    ], vis={
        "cr": dict(type="tableau", img="g1-carte-routes-en", de=[1.3, .5, .41], a=[1.4, .52, .41], legende=CARTE_ROUTES),
        "f1": dict(type="liste", titre="Part I · the key figures", items=[
            "80% of world trade by volume goes by sea", "Containerisation: one 20-ft box for ship, truck and train",
            "CMA CGM Notre Dame (2026): 24,000 TEUs, 399 m", "Four leaders: MSC, Maersk, CMA CGM, COSCO",
            "Shanghai: 50 million TEUs in 2024, a world first"], x=130, y=100, w=1020),
        "cz": dict(type="liste", titre="Ports and states", items=[
            "Ports move offshore: Shanghai → the islands of Yangshan",
            "Chancay, Peru: 60% COSCO, November 2024 · China designs its routes"], x=130, y=140, w=1020),
        "res": dict(type="liste", titre="A reservoir and a network", items=[
            "≈ 30% of world oil and gas offshore · Deepwater Horizon (2010)",
            "Fish, seafood and seaweed: China, 88.6 Mt in 2022, 75.4 Mt from aquaculture",
            "Submarine cables carry the global Internet"], x=130, y=130, w=1020),
    }),

    # ================================================================ partie II  (II.1.1 – II.3.3)
    dict(id="p2", chap="II. Geostrategic importance of maritime areas", fond="nuit", humeur="tension",
         retenir="EEZ: 200 nautical miles, UNCLOS, Montego Bay, 1982 · Jersey, May 2021 · Ever Given, 23 March 2021, six days · Suez ≈ 12% of world trade · Malacca 23.7, Hormuz 20.9 million barrels a day (2023) · Houthis, late 2023 · piracy peak, 668 in 2011 · 30% of the ocean protected by 2030 · BBNJ, 2023.",
         beats=[
        "{eez}Part two: why the seas have become strategic. First, the {!EEZ}EEZ, the exclusive economic zone. A band of two hundred nautical miles from the coast, where the coastal state controls the resources. "
        "It comes from the UN Convention on the Law of the Sea, signed at Montego Bay, in 1982.",
        "{-eez}{zz}Beyond it, the high seas, which belong to no state. Where two EEZs overlap, the states must agree on a boundary, often starting from a line halfway between the coasts. "
        "And sharing the sea can cause rows. Jersey, May 2021: in the post-Brexit row over fishing licences, France threatened to cut off the island's electricity. This shows that sharing the sea can divide even allies.",
        "{-zz}{cm}Second, the choke points. Narrow, crowded passages on the great shipping routes, natural straits or man-made canals. Close one, and world trade suffers.",
        "{-cm}{f2}The figures. {f2.1}The Suez Canal carries about twelve per cent of world trade. "
        "{f2.2}On the twenty-third of March 2021, the Ever Given blocked it for six days. "
        "{f2.3}Malacca: about three kilometres wide at its narrowest, and about sixty per cent of China's entire oil supply. "
        "{f2.4}Oil in 2023: twenty-three point seven million barrels a day through Malacca, twenty point nine through Hormuz. "
        "{f2.5}From late 2023, the Houthi attacks near Bab el-Mandeb sent ships round the Cape of Good Hope. "
        "{f2.6}And piracy peaked at six hundred and sixty-eight incidents in 2011, then fell, without disappearing.",
        "{-f2}{dur}Third, sustainability. {dur.1}Shipping makes up three per cent of greenhouse-gas emissions… but it emits far less CO2 per tonne-kilometre than any other transport. "
        "{dur.2}The target: protect thirty per cent of the ocean by 2030, set at COP15, in 2022. "
        "{dur.3}And the high seas treaty, the BBNJ agreement, adopted in 2023, in force since January 2026.",
        ("P", 1.0),
    ], vis={
        "eez": dict(type="def", terme="Exclusive Economic Zone (EEZ)", cles=["200", "resources"],
                    t="A band of 200 nautical miles from the coast, in which the coastal state controls the resources.",
                    etape="UNCLOS · Montego Bay · 1982", x=170, y=170, w=940),
        "zz": dict(type="note", terme="A boundary to negotiate… and a row", cles=["halfway", "allies"],
                   t="Overlapping EEZs: a boundary to negotiate, often near the halfway line. Jersey, May 2021: a row over fishing licences; France threatened to cut off the island's electricity.",
                   etape="This shows that sharing the sea can divide even allies", x=170, y=170, w=940),
        "cm": dict(type="tableau", img="g1-carte-choke-en", de=[1.3, .5, .43], a=[1.5, .6, .43], legende=CARTE_CHOKE),
        "f2": dict(type="liste", titre="Part II · the choke points", items=[
            "Suez: ≈ 12% of world trade", "Ever Given, 23 March 2021: six days blocked",
            "Malacca: ≈ 3 km wide · ≈ 60% of China's oil", "Oil, 2023: Malacca 23.7 · Hormuz 20.9 million b/d",
            "Late 2023: Houthi attacks → the Cape of Good Hope", "Piracy: peak of 668 incidents in 2011"],
            x=130, y=80, w=1020),
        "dur": dict(type="liste", titre="Sustainability", items=[
            "Shipping: 3% of emissions, but the least CO2 per tonne-kilometre",
            "30% of the ocean protected by 2030 (COP15, 2022)",
            "High seas treaty (BBNJ): adopted 2023, in force January 2026"], x=130, y=130, w=1020),
    }),

    # ================================================================ partie III  (III.1.1 – III.2.2)
    dict(id="p3", chap="III. New shipping routes: the Arctic", fond="nuit", humeur="mystere",
         retenir="Three Arctic routes: Northern Sea Route (Russia), Northwest Passage (Canada), Transpolar (future) · up to two weeks saved · open only in late summer · Russia: 50+ icebreakers, 8 nuclear in 2026 · Denmark: none in January 2025 · the claim is only partly valid today.",
         beats=[
        "{ar}Part three: the Arctic. {!The Arctic}The Arctic is the polar region around the North Pole, whose snow and ice cover varies with the seasons. "
        "Global warming melts the ice and opens three routes. Along Russia, the Northern Sea Route. Through the Canadian islands, the Northwest Passage. "
        "And across the pole, one day, the Transpolar Sea Route.",
        "{-ar}{ab}Now weigh it. {ab.g}The benefits: a short cut between Europe, Asia and North America. The Northwest Passage could save up to two weeks. "
        "Plus ores and fuels. {ab.d}The constraints: ice, cold, high costs. The routes open only in late summer, behind expensive icebreakers, "
        "with no big markets and no ports of call.",
        "{-ab}{ri}And a rivalry. A region of cooperation becomes an area of competition between the USA, China and Russia. "
        "{ri.1}Russia has at least fifty icebreakers, eight of them nuclear in 2026. {ri.2}Denmark, in charge of Greenland's defence, had none at all in January 2025. "
        "{ri.3}In January 2025, Donald Trump did not rule out force to get Greenland. "
        "{ri.4}And Canada says the Northwest Passage is Canadian water, while the United States sees an international strait.",
        "{-ri}{ju}The verdict: the benefits are real, but mostly future. The constraints are already here. So the claim that the benefits far outweigh the constraints is only partly valid today.",
    ], vis={
        "ar": dict(type="tableau", img="g1-carte-arctic-en", de=[1.5, .5, .42], a=[1.8, .5, .4], legende=CARTE_ARCTIC),
        "ab": dict(type="cols", g="Benefits", gq="a short cut · up to two weeks saved · ores and fuels",
                   d="Constraints", dq="ice and cold · late summer only · icebreakers · no ports of call", vs="vs"),
        "ri": dict(type="liste", titre="From cooperation to competition", items=[
            "Russia: 50+ icebreakers, 8 nuclear (2026)", "Denmark: no icebreaker (January 2025)",
            "January 2025: Trump does not rule out force for Greenland",
            "Northwest Passage: Canadian waters, or an international strait?"], x=130, y=120, w=1020),
        "ju": dict(type="note", terme="The verdict", cles=["future", "already", "partly"],
                   t="The benefits are real but mostly future; the constraints are already here. The claim is only partly valid today.",
                   etape="Benefits ≠ today", x=170, y=200, w=940),
    }),

    # ================================================================ partie IV  (IV.1.1 – IV.2.3)
    dict(id="p4", chap="IV. Conflict at sea and sea power", fond="guerre", humeur="tension",
         retenir="Nine-dash line · Fiery Cross Reef · ruling of 12 July 2016 ignored · 220 militia vessels, March 2021 · the Quad · Israel–Lebanon, 2022 · maritime power · US Navy: 11 carriers, ≈ 3.1 Mt of warships, more than twice China · China: 2nd by tonnage, 1st by number of ships.",
         beats=[
        "{sc}Part four: conflict at sea. The South China Sea. China claims almost all of it, inside its nine-dash line, "
        "against Vietnam, the Philippines, Malaysia and Brunei. And Taiwan has rival claims to the islands.",
        "{-sc}{f4}Four facts. {f4.1}On Fiery Cross Reef, in the Spratly Islands, China has built a militarised artificial island. "
        "{f4.2}On the twelfth of July 2016, an arbitral tribunal rejected the nine-dash line… and China ignored it. "
        "{f4.3}In March 2021, about two hundred and twenty Chinese militia vessels moored in the Philippines' EEZ. "
        "{f4.4}And the dispute has gone global: the Quad, Japan, the USA, Australia and India, puts forward a Free and Open Indo-Pacific. "
        "This shows that force, not law, often decides at sea.",
        "{-f4}{lib}But not always. In 2022, Israel and Lebanon, two countries technically at war, agreed on their maritime border: "
        "Karish for Israel, Qana for Lebanon, Israel being compensated for its share. This shows that delimiting the sea can let even enemies exploit its resources.",
        "{-lib}{mp}Behind it all, sea power. {!Maritime power}Maritime power means a state able to control its coast and to exert influence on near and far countries.",
        "{-mp}{ba}Look at the map: American bases ring the world, from Bahrain to Guam. {ba.1}The US Navy has eleven aircraft carriers. "
        "{ba.2}Its warships weigh about three point one million tonnes, more than twice China's navy. "
        "{ba.3}But China's sea power is rising fast: its navy is now the second in the world by tonnage, and the first by number of ships.",
        ("P", 1.0),
    ], vis={
        "sc": dict(type="tableau", img="g1-carte-scs-en", de=[1.7, .5, .42], a=[2.2, .49, .45], legende=CARTE_SCS),
        "f4": dict(type="liste", titre="The South China Sea", items=[
            "Fiery Cross Reef (Spratlys): a militarised artificial island",
            "12 July 2016: the ruling rejects the nine-dash line, China ignores it",
            "March 2021: ≈ 220 militia vessels in the Philippines' EEZ",
            "The Quad: Japan, USA, Australia, India · a Free and Open Indo-Pacific"], x=130, y=110, w=1020, bande=True),
        "lib": dict(type="note", terme="But cooperation is possible", cles=["2022", "enemies"],
                    t="Israel–Lebanon, 2022: two countries technically at war agree on their sea border. Karish for Israel; Lebanon keeps Qana, Israel being compensated for its share.",
                    etape="This shows that delimiting the sea can let even enemies exploit its resources", x=170, y=170, w=940),
        "mp": dict(type="def", terme="Maritime power", cles=["control", "influence"],
                   t="A state able to control its coast and to exert influence on both nearby and far countries.",
                   etape="Key term · part IV", x=170, y=190, w=940),
        "ba": dict(type="tableau", img="g1-carte-bases-en", de=[1.3, .5, .42], a=[1.35, .53, .41], legende=CARTE_BASES),
    }),

    # ================================================================ partie V  (V.1.1 – V.3.4)
    dict(id="p5", chap="V. France: a great maritime power", fond="aube", humeur="lumiere",
         retenir="Second EEZ in the world: 10.7 million km², 62% in the Pacific, 45% French Polynesia, 97% overseas · nuclear carrier, 4 + 5 submarines · CMA CGM, third in the world · Saint-Nazaire · 66 ports, Marseille 53rd · 2.5% of GDP · 23.5% of waters protected (2019) · between power and fear of decline.",
         beats=[
        "{mo}Part five: France. Here is the map of its maritime power, in three verbs: control, secure, appropriate.",
        "{-mo}{f5}The strengths. {f5.1}The second EEZ in the world: ten point seven million square kilometres, sixty-two per cent of it in the Pacific, "
        "forty-five per cent for French Polynesia alone. {f5.2}And ninety-seven per cent of the French maritime space lies overseas. "
        "{f5.3}A navy of the first rank: a nuclear-powered aircraft carrier, the Charles de Gaulle, which only France and the United States have, "
        "four ballistic missile submarines and five attack submarines. "
        "{f5.4}CMA CGM, in Marseille, the third container shipping company in the world. "
        "{f5.5}And Saint-Nazaire, where more than three thousand employees build the biggest cruise ships in the world.",
        "{-f5}{me}Now mainland France. {me.1}Sixty-six ports… but Marseille is only the fifty-third in the world, Le Havre the sixty-eighth, far from the Northern Range. "
        "{me.2}The maritime economy: two point five per cent of GDP, and about three hundred thousand direct jobs. "
        "{me.3}And protection: twenty-three point five per cent of French waters in a marine protected area, in July 2019.",
        "{-me}{ve}So, the verdict: {!Between power and fear of decline}between power and fear of decline. Marseille is fifty-third in the world, for the second EEZ on Earth. "
        "This shows that France is a great maritime power at sea, but only a middle-ranking one in its ports.",
    ], vis={
        "mo": dict(type="tableau", img="g1-carte-monde-en", de=[1.5, .45, .36], a=[1.6, .5, .36], legende=CARTE_MONDE),
        "f5": dict(type="liste", titre="France · the strengths", items=[
            "2nd EEZ: 10.7 million km² · 62% Pacific · 45% French Polynesia", "97% of the maritime space overseas",
            "Nuclear carrier Charles de Gaulle · 4 SSBNs + 5 attack submarines",
            "CMA CGM, Marseille: 3rd in the world", "Saint-Nazaire: the biggest cruise ships"], x=130, y=90, w=1020),
        "me": dict(type="tableau", img="g1-carte-metro-en", de=[1.6, .48, .26], a=[1.6, .55, .52], legende=CARTE_METRO),
        "ve": dict(type="note", terme="Between power and fear of decline", cles=["sea", "ports"],
                   t="66 ports, but Marseille 53rd and Le Havre 68th · 2.5% of GDP, ≈ 300,000 jobs · 23.5% of waters protected (2019).",
                   etape="Great at sea, middle-ranking in its ports", x=170, y=170, w=940),
    }),

    # ================================================================ synthèse  (V.3.3)
    dict(id="synth", chap="The theme on one map", fond="nuit", humeur="calme",
         retenir="Maritime areas are at once a space of circulation, an economic stake and a strategic stake: a ready-made plan.",
         beats=[
        "{sy}The whole theme fits on one map, in three layers. {sy.1}A space of circulation: maritime highways between the three centres, "
        "and the Arctic routes as the ice melts. {sy.2}Economic stakes: fishing grounds, offshore oil and gas, and the great ports, mostly Chinese. "
        "{sy.3}Strategic stakes: the choke points, piracy zones, and rivalries over resources, in the Arctic and the South China Sea.",
        "{-sy}{sy2}One example holds all three: the South China Sea. A highway to the Chinese ports, a fishing and oil-and-gas area, "
        "and a zone of rivalry. This shows that the three stakes overlap in the same seas. And there you have a ready-made essay plan.",
    ], vis={
        "sy": dict(type="liste", titre="Three layers", items=[
            "A space of circulation: highways, Arctic routes, façades",
            "Economic stakes: fishing, offshore oil and gas, great ports",
            "Strategic stakes: choke points, piracy, rivalries"], x=130, y=130, w=1020),
        "sy2": dict(type="tableau", img="g1-carte-synth-en", de=[1.45, .5, .36], a=[1.6, .55, .36], legende=CARTE_SYNTH),
    }),

    # ================================================================ dix dates  (frise du chapitre)
    dict(id="dates", chap="Ten dates", fond="nuit", humeur="calme",
         retenir="1869 Suez · 1956 Nasser · 1982 UNCLOS · 2010 Shanghai first · 2011 piracy peak · 12 July 2016 ruling · 23 March 2021 Ever Given · 2022 Israel–Lebanon · late 2023 Houthis · 2024 Chancay.",
         beats=[
        "{fr}Ten dates. {fr.1}1869, the Suez Canal opens. {fr.2}1956, Nasser nationalises it: the Suez Crisis. "
        "{fr.3}1982, the Convention on the Law of the Sea creates the EEZs. {fr.4}2010, Shanghai becomes the world's busiest container port. "
        "{fr.5}2011, piracy peaks, six hundred and sixty-eight incidents. {fr.6}The twelfth of July 2016, the ruling against the nine-dash line. "
        "{fr.7}The twenty-third of March 2021, the Ever Given blocks Suez. {fr.8}2022, the Israel–Lebanon maritime border agreement. "
        "{fr.9}Late 2023, the Houthi attacks, and the detour round the Cape. {fr.10}And 2024: Shanghai handles fifty million TEUs, and Chancay opens in Peru.",
        ("P", 3.0),
    ], vis={
        "fr": dict(type="frise", items=[
            dict(nom="Suez", d=1869, q="opens"), dict(nom="Nasser", d=1956, q="Suez Crisis"),
            dict(nom="UNCLOS", d=1982, q="EEZs created"), dict(nom="Shanghai", d=2010, q="first port"),
            dict(nom="Piracy", d=2011, q="668 incidents"), dict(nom="Ruling", d=2016, q="12 July"),
            dict(nom="Ever Given", d=2021, q="23 March"), dict(nom="Israel–Lebanon", d=2022, q="sea border"),
            dict(nom="Houthis", d=2023, q="late 2023"), dict(nom="Chancay", d=2024, q="port opens"),
        ]),
    }),

    # ================================================================ key terms  (Intro.1, I.1.3, II.1.1, II.2.1, III.1.1, IV.2.2)
    dict(id="termes", chap="The six key terms", fond="nuit", humeur="calme",
         retenir="Globalisation · Containerisation · EEZs · Maritime choke points · The Arctic · Maritime power: six definitions to know by heart.",
         beats=[
        "{pa1}Your turn first. Can you define the six key terms of the theme?",
        ("P", 2.0),
        "{-pa1}{k1}Here they are. {k1.1}Globalisation: the growing interconnection of people, companies and governments worldwide, which also puts them in competition. "
        "{k1.2}Containerisation: intermodal transport in standard metal boxes of twenty feet, moved from ship to truck to train. "
        "{k1.3}Exclusive Economic Zones: bands of two hundred nautical miles, in which the coastal state controls the resources.",
        "{-k1}{k2}{k2.1}Maritime choke points: narrow waterways with high traffic on famous shipping routes, natural straits or man-made canals. "
        "{k2.2}The Arctic: the polar region around the North Pole, whose snow and ice cover varies with the seasons. "
        "{k2.3}And maritime power: a state able to control its coast and to exert influence on near and far countries.",
    ], vis={
        "pa1": dict(type="pause", t="Define the six key terms: Globalisation, Containerisation, EEZs, Choke points, the Arctic, Maritime power.",
                    sous="Pause the video, say them aloud, then play on."),
        "k1": dict(type="liste", titre="Key terms · 1 to 3", items=[
            "Globalisation: growing interconnection of people, companies and governments, which also puts them in competition",
            "Containerisation: standard 20-ft metal boxes, moved from ship to truck to train",
            "EEZs: 200 nautical miles where the coastal state controls the resources"], x=110, y=120, w=1060),
        "k2": dict(type="liste", titre="Key terms · 4 to 6", items=[
            "Maritime choke points: narrow, busy waterways on famous routes: straits or canals",
            "The Arctic: the polar region around the North Pole, ice cover varying with the seasons",
            "Maritime power: controls its coast and exerts influence on near and far countries"], x=110, y=120, w=1060),
    }),

    # ================================================================ lieux à connaître
    dict(id="lieux", chap="The places to know", fond="aube", humeur="lumiere",
         retenir="Shanghai, Singapore, Chancay · Suez, Malacca, Hormuz, Bab el-Mandeb, the Cape, Jersey · Northern Sea Route, Northwest Passage, Greenland · Spratlys, Bahrain, Guam · French Polynesia, Toulon, Marseille-Fos, Saint-Nazaire.",
         beats=[
        "{li}The places to know, part by part. Each one is an example ready for an essay. "
        "{li.1}Part one: Shanghai and Yangshan, Singapore, Chancay. "
        "{li.2}Part two: Suez, Malacca, Hormuz, Bab el-Mandeb, the Cape of Good Hope… and Jersey. "
        "{li.3}Part three: the Northern Sea Route, the Northwest Passage, Greenland. "
        "{li.4}Part four: the Spratly Islands and Fiery Cross Reef, and the American bases of Bahrain and Guam. "
        "{li.5}Part five: French Polynesia, Toulon, Marseille-Fos and Saint-Nazaire.",
        ("P", 2.0),
    ], vis={
        "li": dict(type="liste", titre="The places to know", items=[
            "I. Shanghai (Yangshan) · Singapore · Chancay",
            "II. Suez · Malacca · Hormuz · Bab el-Mandeb · the Cape · Jersey",
            "III. Northern Sea Route · Northwest Passage · Greenland",
            "IV. Spratlys (Fiery Cross Reef) · Bahrain · Guam",
            "V. French Polynesia · Toulon · Marseille-Fos · Saint-Nazaire"], x=110, y=110, w=1060),
    }),

    # ================================================================ quiz final
    dict(id="quizf", chap="The final quiz", fond="nuit", humeur="mystere",
         retenir="80% · 200 nautical miles (UNCLOS, 1982) · Malacca, 23.7 million b/d · Russia, 50+ icebreakers · 12 July 2016 · 10.7 million km², 2nd EEZ.",
         beats=[
        "{qz}Six questions. Answer each one aloud… or pause the video. "
        "{qz.1}What share of world trade, by volume, travels by sea? "
        "{qz.2}How wide is an EEZ, and which treaty created it? "
        "{qz.3}Which strait carried the most oil in 2023? "
        "{qz.4}Which country has the most icebreakers? "
        "{qz.5}What did the ruling of the twelfth of July 2016 decide? "
        "{qz.6}And how big is the French EEZ?",
        ("P", 4.0),
        "{-qz}{rp}Time's up. The answers. {rp.1}Eighty per cent. {rp.2}Two hundred nautical miles, created by UNCLOS, signed at Montego Bay in 1982. "
        "{rp.3}Malacca: twenty-three point seven million barrels a day. {rp.4}Russia: at least fifty icebreakers, eight of them nuclear. "
        "{rp.5}It rejected China's nine-dash line, and China ignored it. "
        "{rp.6}Ten point seven million square kilometres: the second in the world.",
    ], vis={
        "qz": dict(type="liste", titre="Final quiz", items=[
            "World trade by sea, by volume?", "An EEZ: how wide, and which treaty?", "The first oil strait in 2023?",
            "The most icebreakers?", "The ruling of 12 July 2016?", "The French EEZ?"], x=170, y=80, w=940),
        "rp": dict(type="liste", titre="The answers", items=[
            "80%", "200 nautical miles · UNCLOS, Montego Bay, 1982", "Malacca: 23.7 million barrels a day",
            "Russia: 50+, eight of them nuclear", "It rejected the nine-dash line; China ignored it",
            "10.7 million km², the 2nd in the world"], x=170, y=80, w=940),
    }),

    # ================================================================ carte mentale et fin
    dict(id="fin", chap="The whole theme", fond="nuit", humeur="calme", beats=[
        "{carte}One last map of the theme. {carte.1}The sea carries globalisation: eighty per cent of trade, giant ships, Chinese ports. "
        "{carte.2}So it becomes strategic: EEZs, choke points, the high seas. {carte.3}New routes open in the Arctic, but slowly. "
        "{carte.4}Conflict in the South China Sea, under the eye of the great sea powers. "
        "{carte.5}And France, between power and fear of decline.",
        ("P", 5.0),
        "{-carte}{fin}That is the end of the series. Now it is your turn: the quiz below… and one essay on this theme before the exam.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="MARITIME AREAS", branches=[
            dict(t="I. Maritimisation", items=["80% by volume", "Shanghai · Chancay"]),
            dict(t="II. Strategic seas", items=["EEZs · choke points", "high seas · BBNJ"]),
            dict(t="III. The Arctic", items=["three routes", "partly valid today"]),
            dict(t="IV. Conflict", items=["nine-dash line · 2016", "US Navy · China rising"]),
            dict(t="V. France", items=["2nd EEZ · 10.7 M km²", "power and fear of decline"])]),
        "fin": dict(type="mot", t="Your turn now", g="the quiz, one essay", y=270, taille=88),
    }),
]

QUIZ = [
    dict(q="What share of world trade, by volume, is carried by sea?", r=["About 30%", "About 50%", "80%", "Almost 100%"],
         ok=2, voir="f1", ex="80% by volume: there is no alternative for moving large amounts of freight over long distances."),
    dict(q="What does an EEZ give a coastal state?", r=["Sovereignty over passing ships", "Control of the resources up to 200 nautical miles",
         "Ownership of the high seas", "The right to close a strait"], ok=1, voir="eez",
         ex="UNCLOS (Montego Bay, 1982): control of the resources, not of passage."),
    dict(q="Which choke point carried the most oil in 2023?", r=["The Suez Canal", "The Strait of Hormuz", "The Panama Canal",
         "The Strait of Malacca"], ok=3, voir="f2", ex="Malacca 23.7 million barrels a day, ahead of Hormuz, 20.9."),
    dict(q="Which country dominates the Arctic with its icebreakers?", r=["Russia", "Denmark", "China", "Canada"], ok=0, voir="ri",
         ex="Russia has at least 50 icebreakers, eight of them nuclear in 2026; Denmark had none in January 2025."),
    dict(q="What happened on 12 July 2016?", r=["China built Fiery Cross Reef", "An arbitral ruling rejected the nine-dash line",
         "Israel and Lebanon signed a border agreement", "The Ever Given blocked Suez"], ok=1, voir="f4",
         ex="The tribunal, in the case brought by the Philippines, rejected the line; China ignored the ruling."),
    dict(q="Which key term is defined as “a state able to control its coast and to exert influence on near and far countries”?",
         r=["Globalisation", "Maritime power", "Containerisation", "Choke point"], ok=1, voir="mp",
         ex="Maritime power: the US Navy's overseas bases, from Bahrain to Guam, let it exert influence on far countries."),
    dict(q="Why does France stand “between power and fear of decline”?", r=["It has no overseas territories",
         "It has the 2nd EEZ and a first-rank navy, but its ports are middle-ranking", "It has no navy",
         "Its ports are the biggest in Europe"], ok=1, voir="ve",
         ex="10.7 million km² of EEZ, a nuclear carrier… but Marseille is only the 53rd port in the world."),
    dict(q="What are the three layers of the synthesis map?", r=["Ports, ships, cables", "Circulation, economic stakes, strategic stakes",
         "Europe, Asia, America", "Fish, oil, sand"], ok=1, voir="sy",
         ex="A space of circulation, economic stakes and strategic stakes: a ready-made essay plan."),
]

CREDITS = [
    "Content: DNL Geography, Theme 1 · Maritime Areas and Geopolitics at the Heart of a Globalised World.",
    "Quiz questions written for this video.",
    "Maps: drawn for this series from Natural Earth data (public domain); oil data: U.S. Energy Information Administration (2023); piracy: French Ministry of the Armed Forces.",
    "Music: original. Voice: synthetic (generated locally with Qwen3-TTS).",
]
