"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 7 : « Geography at the exam ».

Même chaîne que les séries d'histoire (voir h3_1.py) : outils/serie-philo/generer.py g1_7 ; sortie dans dnl/serie/.
Pas de globe animé en géographie : les cartes du thème sont des images (dnl/serie/img/g1-carte-*-en.jpg, type tableau).
Contenu : le format officiel de l'écrit et de l'oral tel que le présente h3_6.py ; l'essay de juin 2025 (section « Bac » du
chapitre : sujet, démarche « assess », introduction modèle de l'étude de documents 7, cartes d'essay) avec un plan, une
introduction et un paragraphe écrits pour la vidéo (les deux copies réelles ne sont ni lues ni citées) ; un DBQ sur la carte
« Oil and the choke points » ; les six key issues et six key terms du thème (outils/oral-dnl/syllabus.py, g-t1) et la façon
d'en traiter un (CAHIER_PUCES.md : jugement dans l'introduction, « Assessment » à la fin de chaque partie).
Tous les faits viennent du chapitre G1 tel qu'il est publié.
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-7"
NOTION = "Maritime Areas and Geopolitics"
NUM = 7
TITRE = "Geography at the exam"
SUIVANT = "Episode 8 · Recap"
RYTHME = "vivant"
PRONONCIATION = {"Yangshan": "Yahng-shahn", "Waigaoqiao": "Why-gow-chyow", "Donghai": "Dong-high", "Chancay": "Chan-kai",
                 "Ningbo-Zhoushan": "Ning-bo Joe-shahn", "Xi Jinping": "Shee Jin-ping", "Bab el-Mandeb": "Bab el-Man-deb",
                 "Houthi": "Hoo-thee", "Hormuz": "Hor-mooz", "Malacca": "Ma-lacka", "Ki-moon": "Kee-moon",
                 "Sujet": "Soo-zhay", "COSCO": "Cosco", "Spratly": "Sprat-lee", "Montego": "Mon-tee-go",
                 "thalassocracy": "tha-la-sock-ra-see", "UNCLOS": "Un-klos", "TEUs": "T E Us",
                 "Ningbo": "Ning-bo", "Shenzhen": "Shen-jen", "Busan": "Boo-san", "EEZ": "E E Z", "EEZs": "E E Zs",
                 "CMA": "C M A", "CGM": "C G M", "H&M": "H and M"}

CARTE_ROUTES = "Map: The maritimisation of the global economy · Natural Earth data"
CARTE_CHOKE = "Map: Oil and the choke points · Natural Earth data"

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="aube", humeur="lumiere", carton=False, beats=[
        "{q1}You know the theme now. The ships, the straits, the Arctic, the South China Sea, France. "
        "But on the day of the exam, can you use it?",
        "{-q1}{plan}A workshop, then. {plan.1}First, the format of the exam, and the golden rule of a geography answer. "
        "{plan.2}Then the essay: the real subject of June 2025, on maritimisation. A plan, an introduction and a paragraph, written for this video. "
        "{plan.3}Then a DBQ on a map: how useful is it, and how far can you go beyond it? "
        "{plan.4}Then the oral: the key issues and key terms of the theme. "
        "{plan.5}And finally, five traps that cost points.",
        "{-plan}{titre}",
        ("P", 3.0),
    ], vis={
        "q1": dict(type="question", t="You know the theme. Can you use it?"),
        "plan": dict(type="liste", titre="This episode, a workshop", items=[
            "The exam, and the golden rule of geography", "The essay: the June 2025 subject", "The DBQ: a map of the theme",
            "The oral: key issues and key terms", "Five traps"], x=170, y=130, w=940),
        "titre": dict(type="titre", sur="DNL Geography · G1 · Episode 7", t="Geography at the exam",
                      sous="essay · DBQ · oral · the traps"),
    }),

    # ================================================================ I. le format et la règle d'or
    dict(id="format", chap="The exam, and the golden rule", fond="nuit", humeur="calme",
         retenir="4 hours. Sujet A: history essay + geography DBQ. Sujet B: geography essay + history DBQ. In geography: one idea, one located example, one linking sentence.",
         beats=[
        "{fmt}The written exam lasts four hours. {fmt.1}You choose between two papers. Sujet A: a history essay, and a geography document-based question. "
        "{fmt.2}Sujet B: the reverse. A geography essay, and a history DBQ. You cannot mix them. "
        "{fmt.3}Give about two hours to each question.",
        "{-fmt}{qs}What will they ask you? {qs.1}An essay asks you to explain… or to assess. Explain means several reasons: you should find yourself writing because. {qs.2}Assess, how far, to what extent: that means weighing. "
        "For, against, a hierarchy of factors, and a clear judgement. "
        "{qs.3}The DBQ has two parts. Part a): how useful is the document? Part b): a short essay, with the document and your own knowledge.",
        ("P", 0.6),
        "{-qs}{regle}And in geography, one rule matters more than all the others. {regle.1}An idea, in one sentence. "
        "{regle.2}A located example: a named place, and one or two precise facts. {regle.3}And one sentence that links back: this shows that… "
        "One idea, one place, one link.",
        "{-regle}{ex0}Listen to it working. The idea: ports move offshore to receive the giant ships. "
        "The example: in Shanghai, the port moved from the city centre to the estuary, at Waigaoqiao, then offshore, to the reclaimed islands of Yangshan, "
        "linked to the mainland by the Donghai Bridge, for ships with a draft of up to about sixteen metres. "
        "The link: this shows that ports follow the giant ships out to sea.",
    ], vis={
        "fmt": dict(type="liste", titre="The written exam · 4 hours", items=[
            "Sujet A: history essay + geography DBQ", "Sujet B: geography essay + history DBQ", "≈ 2 hours per question"],
            x=170, y=140, w=940),
        "qs": dict(type="liste", titre="Two kinds of questions", cles=["because", "judgement"], items=[
            "Essay · Explain: several reasons… “because”", "Essay · Assess / How far: for, against, hierarchy, judgement",
            "DBQ: a) How useful · b) a short essay"], x=170, y=140, w=940),
        "regle": dict(type="liste", titre="The golden rule of geography", cles=["idea", "located", "links"], items=[
            "An idea, in one sentence", "A located example: a named place + one or two facts", "One sentence that links back: “This shows that…”"],
            x=150, y=150, w=980),
        "ex0": dict(type="note", terme="Idea · example · link", cles=["offshore", "Yangshan", "follow"],
                    t="Ports move offshore to receive the giant ships. Shanghai: city centre → Waigaoqiao → the islands of Yangshan, "
                      "Donghai Bridge, ships with a draft of up to ≈ 16 m. This shows that ports follow the giant ships out to sea.",
                    etape="One idea · one place · one link", x=150, y=170, w=980),
    }),

    # ================================================================ II. le sujet de 2025
    dict(id="sujet", chap="The essay · June 2025", fond="nuit", humeur="tension",
         retenir="June 2025, Sujet B: “Maritimisation is the most important factor in the organisation of the global economy.” A superlative: compare, rank, judge.",
         beats=[
        "{ex1}June 2025. The geography essay of Sujet B. Here is the subject. "
        "Maritimisation is the most important factor in the organisation of the global economy. {!Assess}Assess the validity of this statement.",
        "{-ex1}{mots}Before you write a line, take the subject apart. "
        "{mots.1}Maritimisation: the growing role of the sea in the economy, and the concentration of people and activities on the coasts. "
        "{mots.2}The most important factor: a superlative. So you must compare maritimisation with other factors… and rank them. "
        "{mots.3}The organisation of the global economy: the way production, trade and power are arranged in space. "
        "{mots.4}And assess the validity. You don't just agree. You weigh, and you judge.",
        "{-mots}{pa1}",
        ("P", 2.0),
        "{-pa1}{piege}The trap? Almost the whole theme fits into this subject. So the danger is to tell everything you know about the sea… "
        "instead of answering. Every paragraph must say how the sea organises the global economy, or why something else matters more.",
    ], vis={
        "ex1": dict(type="exo", niveau="essay", titre="“Maritimisation is the most important factor in the organisation of the global economy.” Assess the validity of this statement.",
                    src="Geography essay, Sujet B, June 2025", enonce=["About two hours · one clear judgement expected"]),
        "mots": dict(type="liste", titre="Take the subject apart", cles=["superlative", "space", "weigh"], items=[
            "Maritimisation: the growing role of the sea + activities on the coasts", "“The most important”: a superlative → compare and rank",
            "The organisation of the global economy: production, trade, power in space", "Assess the validity: weigh, then judge"],
            x=150, y=130, w=980),
        "pa1": dict(type="pause", t="Build your plan: two or three parts, and the judgement you will defend.",
                    sous="Pause the video, write your plan, then play on for a model."),
        "piege": dict(type="note", terme="The trap", cles=["answering", "organises"],
                      t="Telling everything you know about the sea, instead of answering. Each paragraph: how does the sea organise the economy, or what matters more?",
                      etape="A superlative calls for a hierarchy", x=170, y=200, w=940),
    }),

    # ================================================================ III. le plan
    dict(id="planess", chap="The essay · a plan", fond="nuit", humeur="lumiere",
         retenir="I. Maritimisation structures the global economy (80% by volume, ports, choke points, resources). II. But it serves other factors (TNCs, states, the law of the sea). Judgement: the most visible factor, not the most important.",
         beats=[
        "{pl}Here is one possible plan, in two parts. {pl.1}Part one: maritimisation structures the global economy. "
        "{pl.2}Part two: but it serves other factors, the strategies of transnational companies, and of states. "
        "{pl.3}And the judgement, announced from the introduction: maritimisation is the most visible factor… not the most important one. "
        "It is the instrument of other strategies.",
        "{-pl}{cr1}For part one, think with a map. Eighty per cent of world trade, by volume, travels by sea. "
        "Between the three centres of the global economy: North America, East Asia, Western Europe. And the busiest route of all runs from Asia to Europe.",
        "{-cr1}{cr2}Zoom in on East Asia. Shanghai: in 2024, the first port in the world to handle fifty million TEUs in a year. "
        "Ningbo, Busan, Shenzhen… The centre of world shipping has moved to China.",
        "{-cr2}{p1}So, part one. {p1.1}Trade between the three centres. "
        "{p1.2}Containerisation and gigantism: the CMA CGM Notre Dame carries twenty-four thousand TEUs. "
        "{p1.3}Hubs, like Shanghai. {p1.4}Choke points: about twelve per cent of world trade through the Suez Canal. "
        "{p1.5}And resources: about thirty per cent of the world's oil and gas comes from offshore fields.",
        "{-p1}{p2}Part two turns the question round. {p2.1}Transnational companies design the value chains: "
        "Apple, H&M and Unilever keep their headquarters in the developed world, while the factories of their suppliers often stand close to the ports of Asia. "
        "{p2.2}States draw the routes: China's Belt and Road, down to Peru. "
        "{p2.3}The law of the sea decides who owns the resources: two hundred nautical miles of EEZ. "
        "{p2.4}And other networks: finance, air and land transport, digital networks. Even the Internet travels through submarine cables. So the sea is everywhere… but who decides?",
    ], vis={
        "pl": dict(type="liste", titre="A possible plan", cles=["structures", "serves", "visible"], items=[
            "I. Maritimisation structures the global economy", "II. But it serves other factors: TNCs and states",
            "Judgement: the most visible factor, not the most important"], x=150, y=150, w=980),
        "cr1": dict(type="tableau", img="g1-carte-routes-en", de=[1.3, .5, .41], a=[1.38, .5, .41], legende=CARTE_ROUTES),
        "cr2": dict(type="tableau", img="g1-carte-routes-en", de=[1.7, .74, .36], a=[2.1, .76, .33], legende=CARTE_ROUTES),
        "p1": dict(type="liste", titre="I. Maritimisation structures the economy", items=[
            "Trade: 80% by volume, between three centres", "Gigantism: CMA CGM Notre Dame, 24,000 TEUs",
            "Hubs: Shanghai, 50 million TEUs (2024)", "Choke points: ≈ 12% of world trade through Suez",
            "Resources: ≈ 30% of oil and gas offshore"], x=150, y=110, w=980),
        "p2": dict(type="liste", titre="II. But it serves other factors", items=[
            "TNCs and value chains: Apple, H&M, Unilever", "States: China's Belt and Road, as far as Peru",
            "The law of the sea: 200 nautical miles of EEZ", "Other networks: finance, air and land transport, the Internet"],
            x=150, y=120, w=980),
    }),

    # ================================================================ IV. l'introduction
    dict(id="intro", chap="The essay · the introduction", fond="aube", humeur="calme",
         retenir="Introduction: hook · definitions · issue · plan · judgement announced. Hook: “maritime transport is the backbone of global trade and the global economy” (Ban Ki-moon, 2016).",
         beats=[
        "{five}Now the introduction. Five steps, always in this order. {five.1}A hook. {five.2}Definitions. {five.3}The issue, as a question. "
        "{five.4}The plan. {five.5}And the judgement, announced. Yes, already in the introduction.",
        "{-five}Here is a model, written for this video. The hook first: a sentence from the UN Secretary-General, Ban Ki-moon, "
        "on the twenty-ninth of September 2016.",
        ("C", "maritime transport is the backbone of global trade and the global economy", "c_ban"),
        "{-c_ban}{mi}Then, the definitions. {mi.1}Maritimisation is the growing role of the sea in the economy, eighty per cent of world trade by volume, "
        "and the concentration of activities on the coasts. The organisation of the global economy is the way production, trade and power are arranged in space. "
        "{mi.2}The issue: is the sea the great organiser of globalisation… or only the tool of other forces? "
        "{mi.3}The plan: we will first see how maritimisation structures the global economy, then how it depends on other factors, which it serves. "
        "{mi.4}And the judgement: maritimisation is the most visible factor in the organisation of the global economy, but not the most important one. "
        "It is the instrument of the strategies of transnational companies and of states.",
    ], vis={
        "five": dict(type="liste", titre="An introduction in five steps", items=[
            "A hook", "Definitions", "The issue, as a question", "The plan", "The judgement, announced"], x=170, y=120, w=940),
        "c_ban": dict(type="cit", a="Ban Ki-moon", o="UN Secretary-General, 29 September 2016", x=200, y=190, w=880),
        "mi": dict(type="liste", titre="Model introduction", cles=["organiser", "instrument"], items=[
            "Definitions: maritimisation · the organisation of the global economy", "Issue: the great organiser, or only a tool?",
            "Plan: I. it structures · II. it serves other factors", "Judgement: the most visible factor, not the most important · the instrument of TNCs and states"],
            x=150, y=130, w=980),
    }),

    # ================================================================ V. un paragraphe
    dict(id="para", chap="The essay · a model paragraph", fond="nuit", humeur="tension",
         retenir="Model paragraph: states shape maritime routes · Chancay, Peru: 60% COSCO, November 2024, sailing times and costs to Shanghai and Ningbo-Zhoushan cut by 20% · this shows that a state's strategy draws the route.",
         beats=[
        "{cz}Now one paragraph of part two, with the golden rule. Look at the west coast of South America. That dotted line, across the Pacific, is a new line of the Belt and Road. "
        "It ends at Chancay, in Peru.",
        "{-cz}{mp}Here is the paragraph, written for this video. "
        "{mp.1}States also shape maritime routes. China, which has been called a commercial thalassocracy because of the dominance of its port range, "
        "builds new routes through its Belt and Road Initiative, to secure its supplies of raw materials and food. "
        "{mp.2}The port of Chancay, in Peru, is the clearest example. Sixty per cent owned by the Chinese company COSCO, it was inaugurated in the presence of Xi Jinping "
        "in November 2024, and its direct lines to Shanghai and Ningbo-Zhoushan cut sailing times and costs by twenty per cent, compared with routes calling in Mexico. "
        "{mp.3}This shows that the sea does not organise trade on its own: the route is drawn by a state's strategy… and the ship only follows it.",
        ("P", 0.8),
        "{-mp}{bil}One more habit. End each part with a short judgement. {bil.1}At the end of part one: maritimisation is the framework of the global economy. "
        "{bil.2}At the end of part two: but this framework is designed by companies and states. "
        "{bil.3}And the conclusion gathers them: transnational companies and states decide where the ships go. Maritimisation is the most visible factor. It is not the most important.",
    ], vis={
        "cz": dict(type="tableau", img="g1-carte-routes-en", de=[1.5, .3, .42], a=[2.2, .27, .5], legende=CARTE_ROUTES),
        "mp": dict(type="liste", titre="Model paragraph · part II", cles=["idea", "located", "shows"], items=[
            "Idea: states shape maritime routes · China's Belt and Road, to secure raw materials and food",
            "Located example: Chancay, Peru · 60% COSCO · Nov. 2024 · −20% sailing time and cost to Shanghai and Ningbo-Zhoushan",
            "Link: this shows that a state's strategy draws the route; the ship follows"], x=150, y=140, w=980),
        "bil": dict(type="liste", titre="A short judgement at the end of each part", items=[
            "End of I: maritimisation is the framework of the global economy", "End of II: but companies and states design it",
            "Conclusion: the most visible factor, not the most important"], x=150, y=150, w=980),
    }),

    # ================================================================ VI. DBQ a)
    dict(id="dbq_a", chap="DBQ a) · How useful is a map?", fond="nuit", humeur="tension",
         retenir="DBQ a): judgement on the first line (largely / significantly / partly / slightly useful) · the document in one sentence · strengths, several arguments · limits, several arguments.",
         beats=[
        "{cm}Now a DBQ, on a map of the theme. The yellow circles: oil in transit in 2023, in million barrels a day, "
        "from the U.S. Energy Information Administration. The grey lines: oil flows, and the route round the Cape. In red, attacks on ships. In purple, the countries with the most piracy incidents, from the French Ministry of the Armed Forces.",
        "{-cm}{ex3}The question, written for this video: {!How useful}how useful is this map for understanding why maritime choke points are strategic?",
        "{-ex3}{st}The structure, every time. {st.1}First line: your judgement. Largely, significantly, partly or slightly useful. "
        "{st.2}Then the document, in one sentence: what it is, when, from which sources. "
        "{st.3}Then a paragraph of strengths, with several arguments. {st.4}Then a paragraph of limits: that is where your own knowledge does the work.",
        "{-st}{pa2}",
        ("P", 2.0),
        "{-pa2}{j1}A model. {j1.1}The map is largely useful for understanding why maritime choke points are strategic. "
        "It is a thematic world map of the oil in transit through the main straits and canals in 2023, based on the U.S. Energy Information Administration, "
        "with piracy data from the French Ministry of the Armed Forces.",
        "{-j1}{cz2}Its strengths. First, it shows concentration: twenty-three point seven million barrels a day through the Strait of Malacca, "
        "twenty point nine through Hormuz… against two point one for Panama. Second, the risks at these narrow points: the Houthi attacks "
        "near Bab el-Mandeb since late 2023, the Ever Given in the Suez Canal in March 2021, piracy around Indonesia and Singapore. "
        "Third, the alternative: the long route round the Cape. And its oil figures are dated and sourced.",
        "{-cz2}{lim}Its limits. {lim.1}It shows only oil: not the containers, although about twelve per cent of world trade passes through Suez. "
        "{lim.2}It is a snapshot of 2023. By 2025, Suez had fallen from eight point eight to four point nine million barrels a day, "
        "and the Cape had risen from six to nine point one: the Houthi detour, in figures. "
        "{lim.3}The piracy figures are not dated, and they hide the trend: from a peak of six hundred and sixty-eight incidents in 2011, to three hundred and seventy-five in 2020. "
        "{lim.4}And at world scale, it cannot show a strait itself: Malacca is only about three kilometres wide at its narrowest. "
        "Still, the map shows the essential: world oil depends on a handful of narrow passages.",
    ], vis={
        "cm": dict(type="tableau", img="g1-carte-choke-en", de=[1.3, .5, .43], a=[1.4, .52, .42], legende=CARTE_CHOKE),
        "ex3": dict(type="exo", niveau="dbq", titre="How useful is this map for understanding why maritime choke points are strategic?",
                    src="Question written for this video, on a map of the theme", enonce=["Part a) of a DBQ"],
                    donnees=["Oil and the choke points: oil in transit, 2023 (EIA)", "piracy (French Ministry of the Armed Forces)"]),
        "st": dict(type="liste", titre="DBQ a): the structure", cles=["judgement", "sentence", "strengths", "limits"], items=[
            "First line: the judgement (largely / significantly / partly / slightly useful)", "The document in one sentence",
            "A paragraph of strengths, several arguments", "A paragraph of limits, several arguments"], x=150, y=130, w=980),
        "pa2": dict(type="pause", t="Write your first two lines: the judgement, then the map in one sentence.",
                    sous="Pause the video, write them, then play on for a model."),
        "j1": dict(type="note", terme="Model · the first two lines", cles=["largely", "thematic"],
                   t="Largely useful. A thematic world map of oil in transit through straits and canals in 2023 (EIA), with piracy data (French Ministry of the Armed Forces).",
                   etape="Judgement first · then the document in one sentence", x=150, y=190, w=980),
        "cz2": dict(type="tableau", img="g1-carte-choke-en", de=[1.8, .63, .44], a=[2.2, .66, .47], legende=CARTE_CHOKE),
        "lim": dict(type="liste", titre="The limits · your own knowledge at work", items=[
            "Oil only: yet ≈ 12% of world trade passes through Suez", "A snapshot: by 2025, Suez 8.8 → 4.9 · the Cape 6 → 9.1",
            "Piracy not dated: 668 incidents in 2011 → 375 in 2020", "World scale: Malacca is ≈ 3 km wide at its narrowest"],
            x=150, y=130, w=980),
    }),

    # ================================================================ VII. DBQ b)
    dict(id="dbq_b", chap="DBQ b) · Beyond the map", fond="guerre", humeur="tension",
         retenir="Choke points make world trade vulnerable (Ever Given 2021, Houthis 2023, Malacca and China's oil) · but trade adapts (the Cape, naval patrols, cooperation). Slower and dearer, rarely stopped.",
         beats=[
        "{ex4}Part b) goes further. Using the map and your own knowledge: assess the extent to which maritime choke points make world trade vulnerable.",
        "{-ex4}{cz3}Start where the map is hottest: the Red Sea. Suez, the twenty-third of March 2021: the Ever Given, wedged across the canal by heavy winds, "
        "blocked it completely for six days, paralysing trade between Asia and Europe. Then Bab el-Mandeb, late 2023: after the Houthi attacks, "
        "the Suez route was largely abandoned for the Cape of Good Hope. And in January 2026, CMA CGM again sent three services round the Cape.",
        "{-cz3}{vb}{vb.g}For: a single ship, or a single crisis, can redraw the routes of the world. "
        "And for one country, the danger is national: about sixty per cent of China's entire oil supply passes through the Strait of Malacca, "
        "and China calls this dependence its main geopolitical choke-point challenge. "
        "{vb.d}Against: trade adapts. The way round is longer: Rotterdam to Singapore is eight thousand four hundred and forty nautical miles via Suez, "
        "against eleven thousand nine hundred and forty round the Cape… but it works. Piracy has fallen since its peak of 2011, thanks in part to naval patrols. "
        "And the neighbours cooperate: Malaysia, Indonesia and Singapore share the Strait of Malacca and its problems.",
        "{-vb}{jb}And the judgement. To a large extent, choke points make world trade vulnerable. But they make it slower and more expensive "
        "far more often than they stop it.",
    ], vis={
        "ex4": dict(type="exo", niveau="dbq", titre="Using the map and your own knowledge, assess the extent to which maritime choke points make world trade vulnerable.",
                    src="Question written for this video", enonce=["Part b) of a DBQ · the map + your own knowledge"]),
        "cz3": dict(type="tableau", img="g1-carte-choke-en", de=[2.2, .6, .45], a=[1.8, .58, .40], legende=CARTE_CHOKE),
        "vb": dict(type="cols", g="Vulnerable", gq="Ever Given: 6 days (2021) · Houthis → the Cape (late 2023) · ≈ 60% of China's oil through Malacca",
                   d="But trade adapts", dq="the Cape: 11,940 vs 8,440 nm (Rotterdam–Singapore) · piracy down since 2011 · Malacca's neighbours cooperate",
                   vs="vs"),
        "jb": dict(type="note", terme="The judgement", cles=["large", "slower", "expensive"],
                   t="To a large extent, choke points make world trade vulnerable. But they make it slower and more expensive far more often than they stop it.",
                   etape="Weigh · decide · justify", x=150, y=200, w=980),
    }),

    # ================================================================ VIII. l'oral
    dict(id="oral", chap="The oral · key issues and key terms", fond="aube", humeur="calme",
         retenir="Oral, coefficient 10: 20 min preparation · 5 min on a key issue · 5 min of questions · 5 min on a key term. Six key issues and six key terms for this theme.",
         beats=[
        "{or}Now the oral. It counts as much as the written exam: coefficient ten. {or.1}Twenty minutes of preparation. "
        "{or.2}Then five minutes of presentation on a key issue, {or.3}five minutes of questions, {or.4}and five minutes of discussion on a key term. "
        "The key issue and the key term are drawn by crossing history and geography.",
        "{-or}{ki}For this theme, six key issues. {ki.1}Assess the main factors affecting maritime trade patterns. "
        "{ki.2}How far do you agree that the geostrategic importance of maritime areas is a source of international conflict, rather than cooperation? "
        "{ki.3}How far do you agree that the benefits of the emergence of new maritime routes in the Arctic far outweigh the constraints? "
        "{ki.4}Examine the reasons for geopolitical tension over maritime areas you have studied. "
        "{ki.5}Evaluate the importance of maritimisation as a factor in the organisation of the global economy. "
        "{ki.6}And: with reference to Britain or France, and other examples you have studied, assess the role of maritime powers in international maritime space.",
        "{-ki}{kt}And six key terms. {kt.1}The Arctic. {kt.2}Containerisation. {kt.3}Exclusive Economic Zones. {kt.4}Globalisation. "
        "{kt.5}Maritime choke points. {kt.6}And maritime power.",
        "{-kt}{tip}Did you notice? Key issue number five is almost the essay of June 2025. Your essay plan is also an oral plan. "
        "Prepare once… use twice.",
    ], vis={
        "or": dict(type="liste", titre="The oral · coefficient 10", items=[
            "20 min of preparation", "5 min: presentation of a key issue", "5 min: questions", "5 min: discussion of a key term"],
            x=170, y=130, w=940),
        "ki": dict(type="liste", titre="Theme 1 · the six key issues", items=[
            "Main factors affecting maritime trade patterns",
            "Maritime areas: conflict rather than cooperation?",
            "Arctic routes: benefits against constraints",
            "Geopolitical tension over maritime areas: why?",
            "Maritimisation and the global economy",
            "Britain or France: the role of maritime powers"], x=90, y=80, w=1100),
        "kt": dict(type="liste", titre="Theme 1 · the six key terms", items=["The Arctic", "Containerisation", "Exclusive Economic Zones (EEZs)", "Globalisation", "Maritime choke points", "Maritime power"], x=250, y=110, w=780),
        "tip": dict(type="note", terme="Prepare once, use twice", cles=["five", "essay"],
                    t="Key issue 5 is almost the June 2025 essay: the same plan, the same judgement, the same examples.",
                    etape="Evaluate the importance of maritimisation…", x=170, y=200, w=940),
    }),

    # ================================================================ IX. une key issue
    dict(id="oralki", chap="The oral · a key issue in five minutes", fond="nuit", humeur="tension",
         retenir="Judgement in the introduction · an “Assessment” at the end of each part · a conclusion that confirms them. Conflict more often, but the law of the sea makes cooperation possible.",
         beats=[
        "{ki2}Let's prepare one. How far do you agree that the geostrategic importance of maritime areas "
        "is a source of international conflict, rather than cooperation?",
        "{-ki2}{pa3}",
        ("P", 2.0),
        "{-pa3}{oi}Here is a plan for five minutes. {oi.1}The introduction, forty seconds, with the judgement at once. Judgement: maritime areas are more often a source of conflict, "
        "but the law of the sea also makes cooperation possible. "
        "{oi.2}Part one: a source of conflict. China's nine-dash line, and its artificial island on Fiery Cross Reef, in the Spratly Islands. "
        "The ruling of the twelfth of July 2016, which rejected the line… ignored. About two hundred and twenty militia vessels in the Philippines' EEZ in March 2021. "
        "And the Arctic, where the USA, China and Russia now compete. "
        "{oi.3}Then, the last line of the part: Assessment. Where routes and resources are at stake, force often wins over law. "
        "{oi.4}Part two: but also a source of cooperation. The law of the sea itself, with EEZs and arbitration. The Israel–Lebanon agreement of 2022, "
        "between two countries technically at war. The neighbours of the Strait of Malacca. And the high seas treaty, adopted in 2023. "
        "{oi.5}Assessment: cooperation is real… but slower, and it depends on the goodwill of states. "
        "{oi.6}And the conclusion, thirty seconds: confirm the judgement, recall the two assessments, and open.",
        "{-oi}{why}Why an assessment at the end of each part? Because an assess question is not answered only in the conclusion. "
        "You weigh all the way through. The introduction announces your answer, each part ends with a small judgement, and the conclusion confirms them. "
        "And speak from short notes, not from a written text.",
    ], vis={
        "ki2": dict(type="question", t="Conflict rather than cooperation?"),
        "pa3": dict(type="pause", t="Your judgement in one sentence: conflict, cooperation… or both, and which weighs more?",
                    sous="Pause the video, write it, then play on for a model plan."),
        "oi": dict(type="liste", titre="Five minutes · a model plan", cles=["Judgement", "Assessment"], items=[
            "Intro (40 s) · Judgement: conflict more often",
            "I. Conflict: nine-dash line · 2016 ruling ignored",
            "Assessment: force often wins over law",
            "II. Cooperation: Israel–Lebanon 2022 · high seas",
            "Assessment: real cooperation, but slower",
            "Conclusion (30 s): confirm, recall, open"], x=90, y=70, w=1100),
        "why": dict(type="note", terme="Assess all the way through", cles=["announces", "small", "confirms"],
                    t="The introduction announces your answer, each part ends with a small judgement, the conclusion confirms them.",
                    etape="Speak from short notes, not from a written text", x=170, y=200, w=940),
    }),

    # ================================================================ X. un key term
    dict(id="oralkt", chap="The oral · a key term", fond="nuit", humeur="calme",
         retenir="Key term in five steps: definition (30 s) · origins (50 s) · key features (90 s) · debates and limits (60 s) · links (40 s). EEZ: 200 nautical miles, UNCLOS, Montego Bay, 1982.",
         beats=[
        "{kt2}And now a key term: Exclusive Economic Zones. Five minutes, in five steps. "
        "{kt2.1}Definition, to know by heart. Exclusive Economic Zones are bands extending two hundred nautical miles from the coast, "
        "in which the coastal government has jurisdiction over the exploration and exploitation of marine resources. "
        "{kt2.2}Origins: they were created by the United Nations Convention on the Law of the Sea, signed at Montego Bay, in Jamaica, in 1982, and in force since 1994.",
        "{kt2.3}Key features. The state controls fishing, mining and oil… but it cannot forbid legal passage. The CMA CGM Notre Dame sails freely through dozens of EEZs; a foreign trawler may not fish in them without permission. "
        "And where two EEZs overlap, the states must agree on a boundary that gives an equitable solution: that is article seventy-four of the convention. "
        "In practice, they often start from a line halfway between the coasts, then adjust it.",
        "{kt2.4}Debates and limits. Sharing the sea, its limits and the access to its resources, can divide even allies. Jersey, May 2021: in a post-Brexit row over fishing licences, "
        "France threatened to cut off the island's electricity, ninety-five per cent of which comes through three undersea cables from France. "
        "And beyond the EEZs lie the high seas, where no state rules… and control is weak.",
        "{kt2.5}Links. France: about ten point seven million square kilometres of EEZ, the second in the world, thanks to its overseas territories. "
        "And the South China Sea, where holding islands means claiming EEZs around them… and so their resources.",
    ], vis={
        "kt2": dict(type="liste", titre="Key term · Exclusive Economic Zones", items=[
            "Definition (30 s): 200 nautical miles where the coastal state controls the resources",
            "Origins (50 s): UNCLOS, signed at Montego Bay, 1982 · in force 1994",
            "Key features (90 s): resources, not passage · overlapping EEZs: a boundary to negotiate, often near the halfway line",
            "Debates and limits (60 s): sharing the sea divides even allies (Jersey fishing licences, 2021) · the high seas beyond",
            "Links (40 s): France, 10.7 million km² · the South China Sea"], x=110, y=110, w=1060),
    }),

    # ================================================================ XI. les pièges
    dict(id="pieges", chap="Five traps", fond="guerre", humeur="mystere",
         retenir="80% of world trade BY VOLUME · an EEZ: resources, not passage · strait = natural, canal = man-made · Northern Sea Route: Russia; Northwest Passage: Canada · France: 2nd EEZ, but Marseille 53rd port.",
         beats=[
        "{pi}Finally, five traps of this theme. "
        "{pi.1}One: eighty per cent of world trade… by volume. Always add by volume. "
        "{pi.2}Two: an EEZ gives control over resources, not over passage. "
        "{pi.3}Three: a strait is natural, a canal is man-made. Malacca, Hormuz, Bab el-Mandeb are straits. Suez and Panama are canals. "
        "{pi.4}Four: the Northern Sea Route runs along Russia. The Northwest Passage runs through the Canadian Arctic archipelago. Don't swap them. "
        "{pi.5}And five: France has the second EEZ in the world… but Marseille, its first port, is only fifty-third in the world by tonnage. "
        "A huge maritime domain is not the same thing as port power.",
        "{-pi}{fin}Next, the last episode: the whole theme, in one recap.",
        ("P", 2.0),
    ], vis={
        "pi": dict(type="liste", titre="Five traps", items=[
            "80% of world trade… by volume", "EEZ: resources, not passage", "Strait = natural · canal = man-made",
            "Northern Sea Route: Russia · Northwest Passage: Canada", "France: 2nd EEZ, but Marseille only 53rd port"],
            x=150, y=120, w=980),
        "fin": dict(type="mot", t="Next: the recap", g="Episode 8 · the whole theme", y=270, taille=78),
    }),
]

QUIZ = [
    dict(q="In Sujet B of the written exam, what do you write?", r=["Two geography essays", "A geography essay and a history DBQ",
         "A history essay and a geography DBQ", "A geography DBQ only"], ok=1, voir="fmt",
         ex="Sujet A is the reverse: a history essay and a geography DBQ. About two hours per question."),
    dict(q="What is the golden rule of a geography answer?", r=["A table of world figures", "Three examples for each idea",
         "An idea, a located example, one linking sentence", "A long quotation"], ok=2, voir="regle",
         ex="One idea, one named place with one or two precise facts, and “This shows that…”."),
    dict(q="Why does “the most important factor” matter in the June 2025 subject?", r=["It is a superlative: you must compare and rank factors",
         "It asks for a definition only", "It means you must agree", "It limits the subject to France"], ok=0, voir="mots",
         ex="Assess the validity: weigh maritimisation against other factors, then judge."),
    dict(q="Which example illustrates “states shape maritime routes”?", r=["The Ever Given in the Suez Canal", "Chancay, Peru, and China's Belt and Road",
         "The Scandola nature reserve", "Port Hedland's iron ore"], ok=1, voir="mp",
         ex="60% owned by COSCO, inaugurated in November 2024: direct lines to Shanghai and Ningbo-Zhoushan cut sailing times and costs by 20%."),
    dict(q="What must the first line of a DBQ part a) contain?", r=["A quotation", "The date of the map", "A judgement: largely / partly useful…",
         "A definition"], ok=2, voir="st",
         ex="Then the document in one sentence, a paragraph of strengths and a paragraph of limits."),
    dict(q="Which is a valid LIMIT of the map “Oil and the choke points”?", r=["It shows only oil, a snapshot of 2023", "It is sourced",
         "It shows Malacca and Hormuz", "It shows the Cape route"], ok=0, voir="lim",
         ex="By 2025, Suez had fallen to 4.9 million barrels a day and the Cape had risen to 9.1."),
    dict(q="In an oral key issue, where does an “Assessment” go?", r=["Only in the conclusion", "At the end of each part",
         "Before the introduction", "Nowhere: it is a key term rule"], ok=1, voir="oi",
         ex="The introduction announces the judgement, each part ends with an assessment, the conclusion confirms them."),
    dict(q="Which statement about an EEZ is correct?", r=["It extends 12 nautical miles", "The state can forbid all foreign ships",
         "It gives the coastal state control over resources up to 200 nautical miles", "It was created in 2023"], ok=2, voir="kt2",
         ex="UNCLOS, Montego Bay, 1982: resources, not passage."),
]

CREDITS = [
    "Content: DNL Geography, Theme 1 · Maritime Areas and Geopolitics at the Heart of a Globalised World.",
    "Exam questions of June 2025 (Sujet B); other questions, plans and model answers written for this video.",
    "Maps: drawn for this series from Natural Earth data (public domain); oil data: U.S. Energy Information Administration (2023); piracy: French Ministry of the Armed Forces.",
    "Music: original. Voice: synthetic (generated locally with Qwen3-TTS).",
]
