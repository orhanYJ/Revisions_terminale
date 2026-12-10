"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 6 : « France, a great maritime power » (partie V).

Même chaîne que les séries d'histoire (voir h3_1.py) : outils/serie-philo/generer.py g1_6 ; sortie dans dnl/serie/.
Pas de globe animé en géographie : les cartes du thème sont des images (dnl/serie/img/g1-carte-monde-en.jpg,
g1-carte-metro-en.jpg, g1-carte-synth-en.jpg, type tableau, travelling d'un cadrage à l'autre).
Contenu : chapitre G1 tel qu'il est publié, parties V.1 (7 idées), V.2 (4 idées) et V.3 (4 idées), vocabulaire « French
maritime power », emplois maritimes (G3Eco) et aires marines protégées (G3Amp). Chaque idée : une phrase, l'explication,
un exemple situé, une phrase de lien. L'essay (key issue « assess the role of maritime powers ») est écrit pour la vidéo.
Photos : Wikimedia Commons (porte-avions Charles de Gaulle, Matgrt, CC BY 4.0 ; tour CMA CGM, Jeanne Menjoulet, CC BY 2.0 ;
Chantiers de l'Atlantique, Jibi44, CC BY-SA 4.0 ; port militaire de Toulon, Jesfr, CC BY-SA 3.0 ; Scandola, Jean-Pol
Grandmont, CC BY 3.0).
Plan de la série G1 : 1 A maritime world · 2 Riches of the sea · 3 EEZs, choke points and the high seas · 4 The Arctic ·
5 Claims and sea power · 6 France, a great maritime power · 7 Geography at the exam · 8 Recap.
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-6"
NOTION = "Maritime Areas and Geopolitics"
NUM = 6
TITRE = "France, a great maritime power"
SUIVANT = "Episode 7 · Geography at the exam"
RYTHME = "vivant"
PRONONCIATION = {"Réunion": "Ray-oo-nyon", "Guadeloupe": "Gwad-loop", "Mayotte": "My-ot", "Kerguelen": "Ker-geh-len", "Crozet": "Cro-zay",
                 "Saint-Pierre-and-Miquelon": "San Pyair and Meek-lon", "Wallis-and-Futuna": "Wallis and Foo-too-na",
                 "Clipperton": "Clipper-ton", "Martinique": "Mar-ti-neek", "Djibouti": "Ji-boo-tee", "Abu Dhabi": "Abu Dah-bee",
                 "Toulon": "Too-lon", "Cherbourg": "Sher-boorg", "Lorient": "Lor-yon", "Boulogne-sur-Mer": "Boo-lon-sur-Mair",
                 "Saint-Nazaire": "San Na-zair", "Chantiers de l'Atlantique": "Shon-tyay de lat-lon-teek",
                 "Le Havre": "Le Ahvr", "Marseille": "Mar-say", "Marseille-Fos": "Mar-say Foss", "Fos": "Foss",
                 "Scandola": "Scan-do-la", "Corse-du-Sud": "Corss du Sood", "Suffren": "Soo-fren", "Saadé": "Sa-day",
                 "CMA CGM": "C M A, C G M", "EXTRAPLAC": "Extra-plack", "Mozambique": "Mo-zam-beek", "Aden": "Ay-den",
                 "Atalanta": "Ata-lanta", "TotalEnergies": "Total Energies", "Busan": "Boo-san", "Ningbo": "Ning-bo", "Qingdao": "Ching-dow",
                 "EEZ": "E E Z", "EEZs": "E E Zs"}

CARTE_MONDE = "Map: France, a great maritime power · Natural Earth data"
CARTE_METRO = "Map: Ports, naval bases and shipyards of mainland France · Natural Earth data"
CARTE_SYNTH = "Map: Maritime areas in globalisation (summary of the theme) · Natural Earth data"

# emplois maritimes directs (composant G3Eco ; Mer et Marine, 2017, et gouvernement.fr, 2018), en milliers
EMPLOIS = [("Fishing", 64823), ("Shipbuilding", 42000), ("Boating", 40166), ("Ports", 39000), ("Defence", 30000),
           ("Oil", 29000), ("Transport", 22000), ("MRE", 800), ("Minerals", 700)]


def barres_emplois():
    """Barres verticales en milliers d'emplois ; noms sous l'axe d'abord (repères {ge.1}…{ge.9}), puis les barres ({ge.10}…{ge.18})."""
    noms = [dict(type="texte", x=i, y=(-4.0 if i % 2 else -9.4), t=nom, c="iv") for i, (nom, n) in enumerate(EMPLOIS, start=1)]
    barres = []
    for i, (nom, n) in enumerate(EMPLOIS, start=1):
        v = n / 1000
        barres.append(dict(type="droite", pts=[[i, 0.5], [i, max(0.9, v - 0.5)]], c=("sa" if i == 1 else "te" if i >= 8 else "iv2"),
                           ep=34, dur=0.7, lbl=f"{n:,}", lp=[i, v + 4.2]))
    return noms + barres


# part des eaux françaises protégées (composant G3Amp ; ministère de la Transition écologique, juillet 2019)
AMP = [(2006, 0.3), (2009, 0.8), (2013, 3.8), (2014, 16.3), (2019, 23.5)]


def courbe_amp():
    """Un point par année (repères impairs {ga.1}, {ga.3}…) et le segment qui le relie au suivant (repères pairs)."""
    el = []
    for k, (an, p) in enumerate(AMP):
        el.append(dict(type="point", x=an, y=p, c=("sa" if an == 2014 else "el"), lbl=f"{p}% ({an})",
                       lp=([an - 1.1, p] if an == 2014 else [an, p + 1.2])))
        if k + 1 < len(AMP):
            an2, p2 = AMP[k + 1]
            el.append(dict(type="droite", pts=[[an, p], [an2, p2]], c=("sa" if an == 2013 else "el"), ep=4, dur=0.8))
    return el


TOUS_NOMS = "".join("{ge.%d}" % k for k in range(1, 10))

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="nuit", humeur="mystere", carton=False, beats=[
        "{ph0}Look at this ship. It is the Charles de Gaulle, France's aircraft carrier. "
        "Apart from the United States, no other power in the world has a nuclear-powered aircraft carrier.",
        "{-ph0}{m0}Now look at the map. Thanks to its overseas territories, France has an exclusive economic zone "
        "of about ten point seven million square kilometres: {!the second in the world}the second in the world.",
        "{-m0}{q1}And yet its first port, Marseille, is only fifty-third in the world. "
        "So is France really a great maritime power?",
        "{-q1}{plan}Today, part five of the theme: France at sea. {plan.1}First, the aspects of its maritime power: "
        "the overseas territories, the navy, the companies, the shipyards, the fish, the ports. "
        "{plan.2}Then the geostrategic stakes: the EEZ, the bases, energy, the modernised ports. "
        "{plan.3}Then how France protects its seas. "
        "{plan.4}Then the whole theme on one map, and the verdict. "
        "{plan.5}And at the end, your turn: an essay paragraph.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph0": dict(type="tableau", img="g1-e6-charles-de-gaulle", de=[1.0, .5, .5], a=[1.25, .5, .45],
                    legende="The nuclear-powered aircraft carrier Charles de Gaulle, 2024 · photo Matgrt, CC BY 4.0 (Wikimedia Commons)"),
        "m0": dict(type="tableau", img="g1-carte-monde-en", de=[1.25, .5, .36], a=[1.32, .5, .36], legende=CARTE_MONDE),
        "q1": dict(type="question", t="Is France really a great maritime power?"),
        "plan": dict(type="liste", titre="Episode 6 · the plan", items=[
            "V.1 · The aspects: overseas territories, navy, CMA CGM, shipyards, fish, ports",
            "V.2 · The stakes: the second EEZ, the bases, energy, the ports",
            "V.3 · Protecting the sea: marine protected areas",
            "V.3 · The whole theme on one map, and the verdict",
            "Your turn: an essay paragraph"], x=150, y=120, w=980),
        "titre": dict(type="titre", sur="DNL Geography · G1 · Episode 6", t="France, a great maritime power",
                      sous="Part V of the theme · aspects, stakes, management"),
    }),

    # ================================================================ V.1, idée 1 : sur tous les océans
    dict(id="outremer", chap="V.1 · On every ocean", fond="nuit", humeur="lumiere",
         retenir="France is present on every ocean, through its overseas territories and its power projection. Example: Réunion and Mayotte, in the Indian Ocean, thousands of kilometres from Paris. Also: bases abroad in Djibouti and Abu Dhabi.",
         beats=[
        "{def1}Idea one. What makes a maritime power? First, presence on every ocean. "
        "{def1.1}France has it in two ways: through its overseas territories, and through power projection: "
        "naval bases abroad, and an aircraft carrier able to sail anywhere.",
        "{-def1}{m1}Let's travel. In the Atlantic: Saint-Pierre-and-Miquelon. "
        "{m1.1}Further south, the Antilles: Guadeloupe and Martinique. And French Guiana.",
        "{-m1}{m2}In the Pacific: French Polynesia, in the South Pacific. And Clipperton.",
        "{-m2}{m3}Further west, still in the Pacific: New Caledonia, and Wallis-and-Futuna.",
        "{-m3}And then the example. {m4}The Indian Ocean. Here are Réunion and Mayotte. "
        "{m4.1}With them, the Scattered Islands, and further south, the French Southern Lands: Kerguelen, Crozet, Amsterdam and Saint-Paul. "
        "These French territories place France on an ocean thousands of kilometres from Paris.",
        "{-m4}{lien1}This shows that its overseas territories make France {!present on every ocean}present on every ocean.",
        ("P", 0.5),
        "{-lien1}{m5}Also: look at these two points, Djibouti and Abu Dhabi, where France has naval bases abroad.",
        "{-m5}",
    ], vis={
        "def1": dict(type="def", cles=["every ocean", "overseas", "projection"], terme="Idea 1 · presence on every ocean",
                     t="France is present on every ocean…",
                     etape="… through its overseas territories, and through its power projection", x=170, y=200, w=940),
        "m1": dict(type="tableau", img="g1-carte-monde-en", de=[1.8, .34, .2], a=[2.6, .34, .27], legende=CARTE_MONDE),
        "m2": dict(type="tableau", img="g1-carte-monde-en", de=[2.2, .14, .42], a=[2.6, .12, .5], legende=CARTE_MONDE),
        "m3": dict(type="tableau", img="g1-carte-monde-en", de=[2.2, .84, .5], a=[2.6, .88, .52], legende=CARTE_MONDE),
        "m4": dict(type="tableau", img="g1-carte-monde-en", de=[2.1, .6, .46], a=[2.4, .6, .47], legende=CARTE_MONDE),
        "lien1": dict(type="note", terme="This shows that…", cles=["overseas", "every ocean"],
                      t="Its overseas territories make France present on every ocean.",
                      etape="Réunion, Mayotte, the Scattered Islands, the French Southern Lands: the Indian Ocean", x=170, y=200, w=940),
        "m5": dict(type="tableau", img="g1-carte-monde-en", de=[2.2, .58, .3], a=[2.7, .59, .3], legende=CARTE_MONDE),
    }),

    # ================================================================ V.1, idée 2 : la marine
    dict(id="marine", chap="V.1 · A first-rank navy", fond="guerre", humeur="tension",
         retenir="A navy of the first rank: a nuclear-powered aircraft carrier (only the USA also has one), 4 SSBNs for nuclear deterrence, 5 attack submarines, the Suffren. 2nd navy in Europe, behind the Royal Navy (259,801 t of warships, 1 January 2026). Example: the Charles de Gaulle in Libya, 2011.",
         beats=[
        "{nav}Idea two. France has a navy of the first rank. {nav.1}It is the only power, with the United States, "
        "to have a nuclear-powered aircraft carrier. {nav.2}It has four ballistic missile submarines, which carry nuclear deterrence. "
        "Like the United States, Russia, the United Kingdom, China and India. "
        "{nav.3}And it has five attack submarines. The nuclear attack submarine Suffren is the first of a new generation.",
        "{-nav}{vocab}Two words for your essays. {vocab.1}An SSBN is a ballistic missile submarine: it carries nuclear deterrence. "
        "{vocab.2}And nuclear deterrence means preventing an attack by the threat of nuclear retaliation.",
        "{-vocab}{rang}By tonnage, the French navy is the second in Europe, behind the Royal Navy: two hundred and fifty-nine thousand, eight hundred and one tonnes "
        "of warships, on the first of January 2026. You saw it in the last episode.",
        "{-rang}{ph1}The example: the Charles de Gaulle, France's nuclear-powered aircraft carrier. "
        "{ph1.1}It was used in Libya in 2011: its aircraft struck land targets from the sea.",
        "{-ph1}{lien2}This shows that France belongs to {!the small club}the small club of navies able to project power far from home.",
        ("P", 0.5),
        "{-lien2}{suf}Also: Cherbourg, a shipyard specialised in military vessels. "
        "{suf.1}It built the Suffren, inaugurated in July 2019 and tested at sea from April 2020.",
        "{-suf}",
    ], vis={
        "nav": dict(type="liste", titre="Idea 2 · a navy of the first rank", cles=["only", "deterrence", "Suffren"], items=[
            "A nuclear-powered aircraft carrier: the only power with the USA",
            "4 ballistic missile submarines (SSBNs): nuclear deterrence, like the USA, Russia, the UK, China, India",
            "5 attack submarines: the Suffren, first of a new generation"], x=150, y=130, w=980),
        "vocab": dict(type="liste", titre="Key words", cles=["SSBN", "deterrence"], items=[
            "SSBN: a ballistic missile submarine, which carries nuclear deterrence",
            "Nuclear deterrence: preventing attack by the threat of nuclear retaliation"], x=170, y=180, w=940),
        "rang": dict(type="mot", t="2nd navy in Europe", g="behind the Royal Navy · 259,801 t of warships (1 January 2026)", y=250, taille=88),
        "ph1": dict(type="tableau", img="g1-e6-charles-de-gaulle", de=[1.05, .5, .5], a=[1.4, .55, .45],
                    legende="The aircraft carrier Charles de Gaulle, 2024 · photo Matgrt, CC BY 4.0 (Wikimedia Commons)"),
        "lien2": dict(type="note", terme="This shows that…", cles=["club", "far from home"],
                      t="France belongs to the small club of navies able to project power far from home.",
                      etape="Libya, 2011: the aircraft of the Charles de Gaulle strike land targets from the sea", x=170, y=200, w=940),
        "suf": dict(type="def", cles=["Cherbourg", "Suffren"], terme="Also · Cherbourg",
                    t="A shipyard specialised in military vessels: it built the Suffren.",
                    etape="Inaugurated in July 2019 · tested at sea from April 2020", x=170, y=200, w=940),
    }),

    # ================================================================ V.1, idée 3 : CMA CGM et le pavillon
    dict(id="cmacgm", chap="V.1 · CMA CGM and the flag", fond="aube", humeur="lumiere",
         retenir="CMA CGM, 3rd container shipping company in the world, headquarters in Marseille: French by its headquarters more than by its ships. Example: its ships are built in Asia and most sail under foreign flags; the CMA CGM Notre Dame and its nine sister ships, under the French flag, are the exception.",
         beats=[
        "{cma}Idea three. France has a shipping company of world rank: CMA CGM. {cma.1}Jacques Saadé founded the CMA in 1978; "
        "it became CMA CGM in 1996, by merging with the CGM, then grew by buying other companies. Today it is the third container shipping company in the world, and its headquarters is in Marseille.",
        "{-cma}{ph2}Here is the example. In Marseille, the CMA CGM tower dominates the port.",
        "{-ph2}{pav}But look at the ships. They are built in Asia. "
        "{pav.1}And most of them sail under foreign flags. A {!flag}flag is the nationality under which a ship is registered. "
        "The exception: the CMA CGM Notre Dame, built in China, and its nine sister ships sail under the French flag.",
        "{-pav}{fr}So what is French about CMA CGM? {fr.g}Its headquarters and its decision centres, much more than "
        "{fr.d}the flag of its ships, its crews or its capital. Globalisation blurs the nationality of shipping.",
        "{-fr}{lien3}This shows that a shipping company's nationality now lies in {!its headquarters}its headquarters, rather than in its ships.",
        ("P", 0.5),
        "{-lien3}",
    ], vis={
        "cma": dict(type="def", cles=["third", "Marseille"], terme="Idea 3 · the merchant navy",
                    t="CMA CGM: the third container shipping company in the world, with its headquarters in Marseille.",
                    etape="Jacques Saadé founds the CMA in 1978 · CMA CGM since 1996", x=170, y=200, w=940),
        "ph2": dict(type="tableau", img="g1-e6-cmacgm", de=[1.0, .5, .5], a=[1.3, .5, .4],
                    legende="Marseille: the CMA CGM tower above the port · photo Jeanne Menjoulet, CC BY 2.0 (Wikimedia Commons)"),
        "pav": dict(type="def", cles=["Asia", "flags"], terme="Example · the ships of CMA CGM",
                    t="Its ships are built in Asia; most sail under foreign flags.",
                    etape="Flag: the nationality under which a ship is registered · the exception: the CMA CGM Notre Dame, French flag", x=170, y=200, w=940),
        "fr": dict(type="cols", g="French by…", gq="its headquarters and decision centres, in Marseille",
                   d="Not so much by…", dq="the flag of its ships, its crews, its capital", vs="≠"),
        "lien3": dict(type="note", terme="This shows that…", cles=["headquarters"],
                      t="A shipping company's nationality now lies in its headquarters rather than in its ships.",
                      etape="Globalisation blurs the nationality of shipping", x=170, y=200, w=940),
    }),

    # ================================================================ V.1, idée 4 : les chantiers
    dict(id="chantiers", chap="V.1 · Shipyards", fond="aube", humeur="calme",
         retenir="French shipbuilding has declined to the benefit of Asian shipyards (Japan, then South Korea, then China), but survives in niches of excellence. Example: Saint-Nazaire, Chantiers de l'Atlantique, more than 3,000 employees, the biggest cruise ships in the world.",
         beats=[
        "Idea four. {chx}{chx.1}French shipbuilding has declined, to the benefit of Asian shipyards: first Japan, then South Korea, then China. "
        "{chx.2}But it survives in niches of excellence: very large cruise ships, and military vessels.",
        "{-chx}{ph3}The example: Saint-Nazaire. Here are the Chantiers de l'Atlantique, "
        "one of the world's largest shipyards. {ph3.1}More than three thousand employees build the biggest cruise ships in the world. "
        "Look at the size of the cruise ship being built.",
        "{-ph3}{lien4}This shows that French shipbuilding survives through {!niches of excellence}niches of excellence.",
        ("P", 0.4),
        "{-lien4}{also4}Also: Cherbourg, which builds submarines such as the Suffren.",
        "{-also4}",
    ], vis={
        "chx": dict(type="liste", titre="Idea 4 · French shipbuilding", cles=["declined", "niches"], items=[
            "Declined, to the benefit of Asian shipyards: Japan, then South Korea, then China",
            "Survives in niches of excellence: very large cruise ships, military vessels"], x=170, y=180, w=940),
        "ph3": dict(type="tableau", img="g1-e6-saint-nazaire", de=[1.0, .5, .5], a=[1.35, .58, .55],
                    legende="Saint-Nazaire: the Chantiers de l'Atlantique, aerial view · photo Jibi44, CC BY-SA 4.0 (Wikimedia Commons)"),
        "lien4": dict(type="note", terme="This shows that…", cles=["niches"],
                      t="French shipbuilding survives through niches of excellence.",
                      etape="Saint-Nazaire: more than 3,000 employees, the biggest cruise ships in the world", x=170, y=200, w=940),
        "also4": dict(type="mot", t="Also: Cherbourg", g="submarines such as the Suffren", y=260, taille=80),
    }),

    # ================================================================ V.1, idées 5 et 6 : la pêche et les ports
    dict(id="ports", chap="V.1 · Fish and ports", fond="aube", humeur="lumiere",
         retenir="Fishing more than offshore energy: Boulogne-sur-Mer (Channel) and Lorient (Atlantic). 66 ports, but Marseille and Le Havre are only 53rd and 68th in the world by tonnage, far from the Northern Range (Antwerp, Rotterdam).",
         beats=[
        "Idea five. {peche}{peche.1}French maritime power also rests on the resources of the sea: fishing, energy and minerals. "
        "{peche.2}France has major fishing ports on the Channel and the Atlantic, {peche.3}but few offshore fossil-fuel reserves.",
        "{-peche}{p1}Let's zoom in on mainland France. This map shows its ports, naval bases and shipyards.",
        "{-p1}{p2}The example: here, on the Channel, Boulogne-sur-Mer. {p2.1}And here, on the Atlantic coast of Brittany, Lorient. "
        "They are among the leading French fishing ports.",
        "{-p2}{lien5}This shows that fishing remains a real resource of French maritime power, {!unlike offshore oil and gas}unlike offshore oil and gas.",
        ("P", 0.5),
        "{-lien5}{nb}Idea six. France has sixty-six ports. {nb.1}Marseille and Le Havre are the two main ones.",
        "{-nb}{p3}But look at the north-east of the map. This dashed line points to the Northern Range, "
        "Europe's great maritime façade, with Antwerp and Rotterdam. Few French ports are connected to it.",
        "{-p3}{fac}A {!maritime façade}maritime façade is a coastline lined with major ports and their hinterland, open to world trade.",
        "{-fac}{rk}The example. {rk.1}Marseille, France's first port, is only the fifty-third in the world by tonnage. "
        "{rk.2}Le Havre is sixty-eighth. Far behind Rotterdam and Antwerp.",
        "{-rk}{lien6}This shows that French ports remain {!modest by world standards}modest by world standards.",
        ("P", 0.5),
        "{-lien6}",
    ], vis={
        "peche": dict(type="liste", titre="Idea 5 · the resources of the sea", cles=["fishing", "few"], items=[
            "The resources of the sea: fishing, energy, minerals", "Major fishing ports on the Channel and the Atlantic", "Few offshore fossil-fuel reserves"], x=170, y=180, w=940),
        "p1": dict(type="tableau", img="g1-carte-metro-en", de=[1.2, .5, .43], a=[1.25, .5, .43], legende=CARTE_METRO),
        "p2": dict(type="tableau", img="g1-carte-metro-en", de=[1.6, .45, .25], a=[2.3, .4, .22], legende=CARTE_METRO),
        "lien5": dict(type="note", terme="This shows that…", cles=["fishing", "unlike"],
                      t="Fishing remains a real resource of French maritime power, unlike offshore oil and gas.",
                      etape="Boulogne-sur-Mer (Channel) and Lorient (Atlantic)", x=170, y=200, w=940),
        "nb": dict(type="mot", t="66 ports", g="the two main ones: Marseille and Le Havre", y=250, taille=110),
        "p3": dict(type="tableau", img="g1-carte-metro-en", de=[1.6, .5, .2], a=[2.3, .53, .1], legende=CARTE_METRO),
        "fac": dict(type="def", cles=["façade"], terme="Key word · maritime façade",
                    t="A coastline lined with major ports and their hinterland, open to world trade.",
                    etape="The Northern Range: Antwerp, Rotterdam", x=170, y=200, w=940),
        "rk": dict(type="liste", titre="Example · France's two main ports, world rank by tonnage", cles=["53rd", "68th"], items=[
            "Marseille: 53rd", "Le Havre: 68th"], x=330, y=170, w=620),
        "lien6": dict(type="note", terme="This shows that…", cles=["modest"],
                      t="French ports remain modest by world standards.",
                      etape="Far behind Rotterdam and Antwerp, on the Northern Range", x=170, y=200, w=940),
    }),

    # ================================================================ V.1, idée 7 : l'économie maritime
    dict(id="economie", chap="V.1 · The maritime economy", fond="aube", humeur="calme",
         retenir="The maritime economy: 2.5% of GDP and about 300,000 direct jobs, led by fishing and sea products (64,823). France, 3rd European fishing country: 34 kg of seafood per person a year, imports €6 billion, exports €1.6 billion.",
         beats=[
        "{eco}Idea seven. Maritime power is also an economy. {eco.1}About three hundred thousand direct jobs, and two point five per cent of France's GDP.",
        "{-eco}{ge}Who works for the sea? " + TOUS_NOMS + "Here are the direct jobs, sector by sector. "
        "{ge.10}First, fishing, aquaculture, sea products and biotechnologies: sixty-four thousand, eight hundred and twenty-three jobs. "
        "{ge.11}Then shipbuilding and naval activities, forty-two thousand. {ge.12}Recreational boating, about forty thousand. "
        "{ge.13}Commercial ports, thirty-nine thousand. {ge.14}Defence and state action at sea, thirty thousand. "
        "{ge.15}Oil, twenty-nine thousand. {ge.16}Maritime transport, twenty-two thousand.",
        "And the activities of the future? {ge.17}Marine renewable energies: only eight hundred, in 2017. "
        "By 2024, there were about eight thousand two hundred and fifty full-time jobs, mostly in offshore wind. "
        "{ge.18}Marine minerals: seven hundred. Still small, next to three hundred thousand.",
        "{-ge}{imp}The example. France is the third European country for fishing. The French eat thirty-four kilos of seafood "
        "per person per year. But seafood imports reach six billion euros, {imp.d}against one point six billion of exports.",
        "{-imp}{lien7}This shows that the sea feeds the French economy, {!but France depends on others}but that France depends on other countries for its seafood.",
        ("P", 0.5),
        "{-lien7}",
    ], vis={
        "eco": dict(type="mot", t="2.5% of GDP", g="about 300,000 direct jobs", y=250, taille=110),
        "ge": dict(type="graphe", titre="Direct maritime jobs in France (Mer et Marine, 2017; gouvernement.fr, 2018)", x=140, y=120, w=1000, h=540,
                   marges=[96, 26, 40, 74],
                   ax=dict(x=[0.4, 9.6], y=[0, 72], gx=[], gy=[20, 40, 60], lx="", ly="thousand direct jobs"),
                   el=barres_emplois()),
        "imp": dict(type="cols", g="Imports", gq="€6 billion of seafood", d="Exports", dq="€1.6 billion of seafood", vs="vs",
                    repere="France, 3rd European fishing country · 34 kg of seafood per person per year"),
        "lien7": dict(type="note", terme="This shows that…", cles=["feeds", "depends"],
                      t="The sea feeds the French economy, but France depends on other countries for its seafood.",
                      etape="Fishing and sea products: the first maritime employer", x=170, y=200, w=940),
    }),

    # ================================================================ V.2, idée 1 : la deuxième ZEE
    dict(id="zee", chap="V.2 · The second EEZ", fond="nuit", humeur="lumiere",
         retenir="An EEZ of about 10.7 million km², the second in the world: 62% in the Pacific, about 45% for French Polynesia alone. EXTRAPLAC: extending the continental shelf beyond 200 nautical miles (rights over the seabed, not the fish). Also: the Channel and the Mediterranean, on the first shipping route in the world.",
         beats=[
        "Part two: the geostrategic stakes. {zz}Idea one. Thanks to its overseas territories, France has an EEZ of about ten point seven million "
        "square kilometres, {zz.1}the second in the world. That is how it can claim to be {!the second maritime power}\"the second maritime power in the world\".",
        "{-zz}{pac}Where is it? {pac.1}Sixty-two per cent of the French EEZ lies in the Pacific. "
        "{pac.2}And French Polynesia alone accounts for about forty-five per cent.",
        "{-pac}{m6}The example: French Polynesia, in the South Pacific. Look at all these circles: around each island, two hundred nautical miles of EEZ. "
        "{m6.1}And the red arrows? They are the extension claims of the {!EXTRAPLAC}EXTRAPLAC programme.",
        "{-m6}{xp}EXTRAPLAC asks for the extension of the continental shelf, beyond two hundred nautical miles. "
        "{xp.1}It is a territorial stake: rights over the seabed and its subsoil, their minerals and hydrocarbons. "
        "Not over the water, or the fish above: they remain the high seas. Fishing depends on the EEZ.",
        "{-xp}{lien8}This shows that the distant overseas territories make France {!the second EEZ in the world}the second EEZ in the world.",
        ("P", 0.5),
        "{-lien8}{m7}Also, closer to home: the Channel and the Mediterranean. Here, the French EEZ includes the first shipping route in the world, "
        "linking Northern Europe to Asia, through Gibraltar and Suez.",
        "{-m7}",
    ], vis={
        "zz": dict(type="def", cles=["10.7", "second"], terme="Idea 1 · appropriating the sea",
                   t="Thanks to its overseas territories, France has an EEZ of about 10.7 million km²…",
                   etape="… the second in the world: “the second maritime power in the world”", x=170, y=200, w=940),
        "pac": dict(type="liste", titre="Where is the French EEZ?", cles=["Pacific", "Polynesia"], items=[
            "62% of it lies in the Pacific", "French Polynesia alone: about 45%"], x=330, y=170, w=620),
        "m6": dict(type="tableau", img="g1-carte-monde-en", de=[2.2, .14, .45], a=[2.8, .12, .5], legende=CARTE_MONDE),
        "xp": dict(type="def", cles=["continental shelf", "seabed"], terme="Key word · EXTRAPLAC",
                   t="The French programme to extend the continental shelf beyond 200 nautical miles.",
                   etape="Rights over the seabed and subsoil (minerals, hydrocarbons), not over the water or its fish", x=170, y=200, w=940),
        "lien8": dict(type="note", terme="This shows that…", cles=["distant", "second"],
                      t="The distant overseas territories make France the second EEZ in the world.",
                      etape="French Polynesia: about 45% of the French EEZ", x=170, y=200, w=940),
        "m7": dict(type="tableau", img="g1-carte-monde-en", de=[2.0, .48, .2], a=[2.6, .48, .17], legende=CARTE_MONDE),
    }),

    # ================================================================ V.2, idée 2 : les bases
    dict(id="bases", chap="V.2 · Bases on every ocean", fond="guerre", humeur="tension",
         retenir="Naval bases overseas (Martinique, French Guiana, Réunion, New Caledonia, French Polynesia), in the mainland (Toulon, Brest, Cherbourg) and abroad (Djibouti, Abu Dhabi): control, secure, appropriate. Example: Toulon, home port of the Charles de Gaulle and the SSNs. Also: Operation Atalanta.",
         beats=[
        "{bsi}Idea two. France controls and secures its maritime space with naval bases on every ocean.",
        "{-bsi}{bs}{bs.1}Overseas: Martinique, French Guiana, Réunion, New Caledonia, French Polynesia. "
        "{bs.2}In the mainland: Toulon, Brest and Cherbourg. {bs.3}And abroad: Djibouti and Abu Dhabi.",
        "{-bs}{log}The logic is threefold. {log.1}Control the world's maritime space: the bases, and the submarines on patrol. "
        "{log.2}Secure it: the world shipping route, the routes between French territories, and the raw material supply areas "
        "of West Africa and the Arabian Peninsula. {log.3}And appropriate it: the EEZ, and its extension requests.",
        "{-log}{dur}It is not easy. {dur.1}Equipment must be renewed: a military stake, and a financial one. "
        "{dur.2}The navy must adapt to a new world geopolitics: the pivot towards Asia. "
        "{dur.3}It must fight piracy. {dur.4}And it must watch over a huge EEZ, as far as Wallis-and-Futuna.",
        "{-dur}{ph4}The example: Toulon, on the Mediterranean. {ph4.1}It is the home port of the aircraft carrier Charles de Gaulle "
        "and of the nuclear attack submarines. Today it is the most active French arsenal, because it is close to the theatres of operation, "
        "especially the Middle East.",
        "{-ph4}{ars}An {!arsenal}arsenal is a naval base and shipyard of the navy: Toulon, Brest, Cherbourg.",
        "{-ars}{lien9}This shows that France's bases let it {!control and secure}control and secure distant maritime spaces.",
        ("P", 0.5),
        "{-lien9}{m8}Also: the Gulf of Aden, off Somalia. Here, France takes part in Operation Atalanta, a European naval operation against piracy.",
        "{-m8}",
    ], vis={
        "bsi": dict(type="def", cles=["controls", "secures", "every ocean"], terme="Idea 2 · naval bases",
                    t="France controls and secures its maritime space with naval bases on every ocean.", x=170, y=200, w=940),
        "bs": dict(type="liste", titre="French naval bases", cles=["Overseas", "mainland", "abroad"], items=[
            "Overseas: Martinique, French Guiana, Réunion, New Caledonia, French Polynesia",
            "In the mainland: Toulon, Brest, Cherbourg", "Abroad: Djibouti, Abu Dhabi"], x=150, y=150, w=980),
        "log": dict(type="liste", titre="A threefold logic", cles=["Control", "Secure", "Appropriate"], items=[
            "Control the world's maritime space: bases, submarines on patrol",
            "Secure it: the world shipping route, routes between French territories, supply areas (West Africa, Arabian Peninsula)",
            "Appropriate it: the EEZ and its extension requests"], x=150, y=140, w=980),
        "dur": dict(type="liste", titre="Securing a maritime space means…", items=[
            "Renewing equipment: a military and a financial stake", "Adapting to the pivot towards Asia",
            "Fighting piracy", "Watching over a huge EEZ, as far as Wallis-and-Futuna"], x=150, y=130, w=980),
        "ph4": dict(type="tableau", img="g1-e6-toulon", de=[1.0, .5, .5], a=[1.35, .55, .4],
                    legende="The military port of Toulon · photo Jesfr, CC BY-SA 3.0 (Wikimedia Commons)"),
        "ars": dict(type="def", cles=["arsenal"], terme="Key word · arsenal",
                    t="A naval base and shipyard of the navy.",
                    etape="Toulon, Brest, Cherbourg", x=170, y=200, w=940),
        "lien9": dict(type="note", terme="This shows that…", cles=["control", "secure"],
                      t="France's bases let it control and secure distant maritime spaces.",
                      etape="Toulon: the most active French arsenal, close to the Middle East", x=170, y=200, w=940),
        "m8": dict(type="tableau", img="g1-carte-monde-en", de=[2.2, .58, .33], a=[2.8, .6, .35], legende=CARTE_MONDE),
    }),

    # ================================================================ V.2, idées 3 et 4 : l'énergie et les ports
    dict(id="energie", chap="V.2 · Energy and ports", fond="aube", humeur="mystere",
         retenir="No significant offshore fossil-fuel reserves: the stake is to secure supplies by sea (Mozambique Channel: TotalEnergies, first gas operator in Africa; the Scattered Islands' EEZ promising for gas) and to develop marine renewable energies (offshore wind already produces). Ports modernised by the State and local authorities: Fos 4XL.",
         beats=[
        "{en}Idea three: energy. {en.1}France has no significant offshore fossil-fuel reserves. "
        "{en.2}So the real stake is to secure its energy supplies by sea. {en.3}And marine renewable energies? Offshore wind already produces electricity; "
        "tides, waves and the heat of the sea are still a potential. Remember: about eight thousand jobs in 2024, still a small sector.",
        "{-en}{m9}The example: the Mozambique Channel. Off Mozambique, the French company TotalEnergies, "
        "the first gas operator in Africa, is developing huge gas reserves. {m9.1}And close by, the Scattered Islands: "
        "their French EEZ is promising for gas.",
        "{-m9}{lien10}This shows that France's energy stake at sea is {!to secure its supplies}to secure its supplies.",
        ("P", 0.5),
        "{-lien10}Idea four. {mod}{mod.1}Modernisation projects, financed by the State and local authorities, aim to keep French ports competitive "
        "in globalisation. {mod.2}They also diversify their activities: cruise tourism, for example. "
        "{mod.3}And the State maintains naval military-industrial complexes.",
        "{-mod}{p4}The example: Marseille-Fos. {p4.1}The Fos four XL project extends the container terminals of the port, to keep it competitive in globalisation.",
        "{-p4}{lien11}This shows that public investment tries to {!keep French ports in the competition}keep French ports in the competition.",
        ("P", 0.4),
        "{-lien11}{also11}Also: Brest, Cherbourg and Toulon, the naval military-industrial complexes maintained by the State.",
        "{-also11}",
    ], vis={
        "en": dict(type="liste", titre="Idea 3 · the energy stake", cles=["no", "secure", "renewable"], items=[
            "No significant offshore fossil-fuel reserves", "The real stake: securing energy supplies by sea",
            "Marine renewables: offshore wind already produces; tides, waves, ocean heat still a potential"], x=150, y=150, w=980),
        "m9": dict(type="tableau", img="g1-carte-monde-en", de=[2.3, .57, .45], a=[2.9, .57, .5], legende=CARTE_MONDE),
        "lien10": dict(type="note", terme="This shows that…", cles=["secure"],
                       t="France's energy stake at sea is to secure its supplies.",
                       etape="Mozambique Channel: TotalEnergies, first gas operator in Africa · the Scattered Islands' EEZ", x=170, y=200, w=940),
        "mod": dict(type="liste", titre="Idea 4 · modernising the ports", cles=["competitive", "cruise", "military"], items=[
            "Projects financed by the State and local authorities: stay competitive in globalisation",
            "Diversify activities: cruise tourism", "Maintain naval military-industrial complexes"], x=150, y=150, w=980),
        "p4": dict(type="tableau", img="g1-carte-metro-en", de=[2.2, .57, .6], a=[3.0, .56, .63], legende=CARTE_METRO),
        "lien11": dict(type="note", terme="This shows that…", cles=["public investment", "competition"],
                       t="Public investment tries to keep French ports in the competition.",
                       etape="Marseille-Fos: the Fos 4XL project extends the container terminals", x=170, y=200, w=940),
        "also11": dict(type="mot", t="Also: Brest, Cherbourg, Toulon", g="naval military-industrial complexes maintained by the State", y=260, taille=64),
    }),

    # ================================================================ V.3, idées 1 et 2 : protéger la mer
    dict(id="proteger", chap="V.3 · Protecting the sea", fond="aube", humeur="calme",
         retenir="More than 5,000 km of coastline in mainland France and an EEZ of nearly 11 million km²: a special responsibility (Scandola reserve, Corsica). Marine protected areas: 0.3% of French waters in 2006 → 23.5% in July 2019, 546 MPAs, 97% of the maritime space overseas (Natural Park of the Coral Sea, 2014).",
         beats=[
        "Part three: managing the sea. {resp}Idea one. With more than five thousand kilometres of coastline in mainland France, and an EEZ of nearly eleven million square kilometres, "
        "France has a special responsibility for protecting the sea. {resp.1}Protected areas preserve fragile coasts and seabeds.",
        "{-resp}{con}A sign of it: in July 2018, MPs voted to write the preservation of the seas and oceans into Article thirty-four of the Constitution. "
        "{con.1}But careful: the constitutional reform that carried this amendment was never completed.",
        "{-con}{ph5}The example: the Scandola nature reserve, on the west coast of Corsica, in Corse-du-Sud. "
        "Red cliffs, clear water. {ph5.1}This protected space preserves a fragile coast and its seabed from human pressure.",
        "{-ph5}{lien12}This shows that France protects {!its most fragile coasts}its most fragile coasts and seabeds.",
        ("P", 0.5),
        "{-lien12}{ga}Idea two. France has built a dense network of marine protected areas. And it grew very fast. "
        "{ga.1}In 2006, zero point three per cent of French waters were protected. {ga.2}{ga.3}In 2009, zero point eight. "
        "{ga.4}{ga.5}In 2013, three point eight. {ga.6}{ga.7}And then, a jump: sixteen point three per cent in 2014. "
        "{ga.8}{ga.9}In July 2019: twenty-three point five per cent, with five hundred and forty-six marine protected areas.",
        "{-ga}{om}Where are they? Mostly overseas. {om.1}Because France is the second maritime space in the world, over ten million square kilometres, "
        "{om.2}and ninety-seven per cent of it lies overseas.",
        "{-om}{cor}So what happened in 2014? The example: the Natural Park of the Coral Sea, around New Caledonia. "
        "{cor.1}Its creation in 2014 explains the jump from three point eight to sixteen point three per cent.",
        "{-cor}{lien13}This shows that the French network of marine protected areas grew fast, {!and lies mostly overseas}and lies mostly overseas.",
        ("P", 0.5),
        "{-lien13}",
    ], vis={
        "resp": dict(type="def", cles=["5,000", "11 million", "responsibility"], terme="Idea 1 · a special responsibility",
                     t="More than 5,000 km of coastline in mainland France, an EEZ of nearly 11 million km²: France must protect the sea.",
                     etape="Protected areas preserve fragile coasts and seabeds", x=170, y=200, w=940),
        "con": dict(type="note", terme="July 2018 · Article 34 of the Constitution", cles=["never completed"],
                    t="MPs voted to write the preservation of the seas and oceans into the Constitution…",
                    etape="… but the constitutional reform that carried this amendment was never completed", x=170, y=200, w=940),
        "ph5": dict(type="tableau", img="g1-e6-scandola", de=[1.0, .5, .5], a=[1.3, .4, .45],
                    legende="The Scandola nature reserve, west coast of Corsica · photo Jean-Pol Grandmont, CC BY 3.0 (Wikimedia Commons)"),
        "lien12": dict(type="note", terme="This shows that…", cles=["fragile"],
                       t="France protects its most fragile coasts and seabeds.",
                       etape="Scandola, Corse-du-Sud", x=170, y=200, w=940),
        "ga": dict(type="graphe", titre="Share of French waters in marine protected areas (Ministry for the Ecological Transition, July 2019)",
                   x=140, y=120, w=1000, h=540, marges=[96, 40, 40, 74],
                   ax=dict(x=[2005, 2020.5], y=[0, 28], gx=[2006, 2009, 2014, 2019], gy=[10, 20], lx="", ly="% of French waters"),
                   el=courbe_amp()),
        "om": dict(type="liste", titre="Why mostly overseas?", cles=["second", "97%"], items=[
            "France: the 2nd maritime space in the world, over 10 million km²", "97% of it lies overseas"], x=330, y=170, w=620),
        "cor": dict(type="def", cles=["2014", "jump"], terme="Example · the Natural Park of the Coral Sea",
                    t="Around New Caledonia, created in 2014.",
                    etape="Protected French waters: 3.8% in 2013 → 16.3% in 2014", x=170, y=200, w=940),
        "lien13": dict(type="note", terme="This shows that…", cles=["fast", "overseas"],
                       t="The French network of marine protected areas grew fast, and lies mostly overseas.",
                       etape="23.5% of French waters in July 2019 · 546 MPAs", x=170, y=200, w=940),
    }),

    # ================================================================ V.3, idée 3 : la synthèse
    dict(id="synthese", chap="V.3 · The theme in one map", fond="nuit", humeur="lumiere",
         retenir="Maritime areas in globalisation: 1) a space of circulation, 2) an economic stake, 3) a strategic stake. Top 3 maritime domains: the USA, the UK, France. Top 5 fishing states: China, Indonesia, Peru, Russia, the USA. Example: the South China Sea, where all three overlap.",
         beats=[
        "{s0}Idea three. Now step back. The whole theme fits on one map: maritime areas in globalisation. "
        "{s0.1}It has three parts, and they are also {!a ready-made plan}a ready-made plan.",
        "{-s0}{tri}{tri.1}One: a space of circulation. The maritime highways between the three centres of the world economy, the secondary routes, "
        "the alternative Arctic routes as the pack ice melts, and the maritime façades. "
        "{tri.2}Two: economic stakes. Fishing grounds, offshore oil and gas fields, major ports, and the states with the largest maritime domains. "
        "{tri.3}Three: strategic stakes. Strategic passages, piracy zones, and rivalries between coastal states over resources, in the Arctic and in the South China Sea.",
        "{-tri}{s1}Now read the map. {s1.1}In the boxes, the top three states by maritime domain: the United States, the United Kingdom and France. "
        "Careful: other rankings of EEZs put Australia and Russia ahead of the United Kingdom.",
        "{-s1}{s2}In orange, the five leading states by fishing volume: China, Indonesia, Peru, Russia and the United States.",
        "{-s2}{s3}And the triangles: the major ports. Rotterdam, Dubai, Singapore, Busan, and the Chinese ports, such as Shanghai, Ningbo, Qingdao, Shenzhen and Hong Kong.",
        "{-s3}{s4}The example: the South China Sea. It is at once a highway to the great Chinese ports, "
        "a fishing and oil-and-gas area, and a zone of rivalry between coastal states over islands and EEZs.",
        "{-s4}{lien14}This shows that circulation, economic stakes and strategic stakes {!overlap}overlap in the same maritime areas.",
        ("P", 0.5),
        "{-lien14}",
    ], vis={
        "s0": dict(type="tableau", img="g1-carte-synth-en", de=[1.22, .5, .37], a=[1.28, .5, .37], legende=CARTE_SYNTH),
        "tri": dict(type="liste", titre="Idea 3 · maritime areas in globalisation", cles=["circulation", "economic", "strategic"], items=[
            "A space of circulation: highways between the three centres, secondary routes, Arctic routes, façades",
            "Economic stakes: fishing grounds, offshore oil and gas, major ports, the largest maritime domains",
            "Strategic stakes: strategic passages, piracy zones, rivalries (the Arctic, the South China Sea)"], x=150, y=140, w=980),
        "s1": dict(type="tableau", img="g1-carte-synth-en", de=[1.6, .4, .2], a=[2.2, .4, .2], legende=CARTE_SYNTH),
        "s2": dict(type="tableau", img="g1-carte-synth-en", de=[1.3, .5, .38], a=[1.5, .52, .4], legende=CARTE_SYNTH),
        "s3": dict(type="tableau", img="g1-carte-synth-en", de=[2.0, .7, .3], a=[2.4, .74, .3], legende=CARTE_SYNTH),
        "s4": dict(type="tableau", img="g1-carte-synth-en", de=[2.4, .74, .32], a=[2.8, .76, .38], legende=CARTE_SYNTH),
        "lien14": dict(type="note", terme="This shows that…", cles=["overlap"],
                       t="Circulation, economic stakes and strategic stakes overlap in the same maritime areas.",
                       etape="The South China Sea: highway, fishing and oil-and-gas area, zone of rivalry", x=170, y=200, w=940),
    }),

    # ================================================================ V.3, idée 4 : le verdict
    dict(id="verdict", chap="V.3 · The verdict", fond="nuit", humeur="mystere",
         retenir="Is France a great maritime power? Yes: the 2nd EEZ, every ocean, a nuclear carrier and submarines, CMA CGM, Saint-Nazaire. But: middle-ranking ports, declining shipbuilding, costly equipment, distant territories. “Between power and fear of decline.”",
         beats=[
        "{vq}Idea four, the verdict. Is France a great maritime power?",
        "{-vq}{bal}{bal.g}Yes: through its EEZ, the second in the world, its presence on every ocean, its navy, "
        "with a nuclear carrier and submarines, and its companies and shipyards of world rank. "
        "{bal.d}But: its ports are middle-ranking, its shipbuilding has declined, its equipment is costly to renew, "
        "and its maritime space is mostly made of distant territories.",
        "{-bal}{dec}So France stands {!between power and fear of decline}\"between power and fear of decline\".",
        "{-dec}{ex14}The example, in two figures. {ex14.g}Marseille, France's first port, is only the fifty-third in the world. "
        "{ex14.d}While the French EEZ covers ten point seven million square kilometres: the second in the world.",
        "{-ex14}{lien15}This shows that France is a great maritime power at sea, {!but only a middle-ranking one in its ports}but only a middle-ranking one in its ports.",
        ("P", 0.6),
        "{-lien15}",
    ], vis={
        "vq": dict(type="question", t="Is France a great maritime power?"),
        "bal": dict(type="cols", g="Power", gq="2nd EEZ · every ocean · nuclear carrier and submarines · CMA CGM · Saint-Nazaire",
                    d="Limits", dq="middle-ranking ports · shipbuilding declined · costly equipment · distant territories", vs="+"),
        "dec": dict(type="mot", t="Between power and fear of decline", g="the verdict on French maritime power", y=250, taille=66),
        "ex14": dict(type="cols", g="Marseille", gq="France's first port: only 53rd in the world", d="The EEZ",
                     dq="10.7 million km²: 2nd in the world", vs="vs"),
        "lien15": dict(type="note", terme="This shows that…", cles=["at sea", "ports"],
                       t="France is a great maritime power at sea…",
                       etape="… but only a middle-ranking one in its ports", x=170, y=200, w=940),
    }),

    # ================================================================ à toi : un paragraphe d'essay
    dict(id="essai", chap="Your turn · an essay paragraph", fond="aube", humeur="calme",
         retenir="A paragraph on France: a judgement · secure the routes (bases, Toulon, Atalanta) · appropriate the resources (2nd EEZ, EXTRAPLAC) · shape trade (CMA CGM, 3rd) · limits (Marseille 53rd, shipbuilding declined, costly equipment) · an assessment.",
         beats=[
        "{ex1}Your turn. Here is a key issue of the theme. {!Assess}With reference to Britain or France, and other examples you have studied, "
        "assess the role of maritime powers in international maritime space.",
        "{-ex1}{pa1}Write one paragraph only, on France: a judgement, three roles with precise evidence, a limit, and a closing assessment.",
        "{-pa1}",
        ("P", 2.0),
        "Here is a model paragraph, written for this video. {mod1}{mod1.1}Maritime powers such as France play a major role in international maritime space, "
        "but a limited one. {mod1.2}First, they secure it: France has naval bases on every ocean, from Toulon to Djibouti and Abu Dhabi, "
        "and it takes part in Operation Atalanta against piracy. {mod1.3}Second, they appropriate its resources: with about ten point seven million "
        "square kilometres, France has the second EEZ in the world, and the EXTRAPLAC programme seeks to extend its continental shelf. "
        "{mod1.4}Third, they shape trade: CMA CGM, based in Marseille, is the third container shipping company in the world. "
        "{mod1.5}Yet this power has limits: Marseille is only the fifty-third port in the world, shipbuilding has declined, and equipment is costly to renew. "
        "{mod1.6}So maritime powers organise maritime space, but a great power like France depends on distant territories and costly equipment: "
        "it stands between power and fear of decline.",
    ], vis={
        "ex1": dict(type="exo", niveau="essay",
                    titre="With reference to Britain or France, and other examples you have studied, assess the role of maritime powers in international maritime space.",
                    src="Key issue of the theme", enonce=["One paragraph on France: judgement · three roles · a limit · assessment"]),
        "pa1": dict(type="pause", t="Write one paragraph on France: a judgement, three roles with evidence, a limit, an assessment.",
                    sous="Pause the video, write it on a sheet, then play on for a model."),
        "mod1": dict(type="liste", titre="A model paragraph, written for this video", petit=True, cles=["major", "limited", "decline"], items=[
            "Judgement: a major role, but a limited one",
            "Secure: bases on every ocean (Toulon, Djibouti, Abu Dhabi) · Operation Atalanta",
            "Appropriate: the 2nd EEZ in the world, 10.7 million km² · EXTRAPLAC",
            "Shape trade: CMA CGM, Marseille, 3rd container shipping company",
            "Limits: Marseille only 53rd · shipbuilding declined · costly equipment",
            "Assessment: they organise maritime space, but France depends on distant territories and costly equipment"],
            x=130, y=100, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Recap", fond="nuit", humeur="calme", beats=[
        "{carte}Let's sum up. {carte.1}The aspects of French maritime power: overseas territories on every ocean, a navy of the first rank "
        "with a nuclear carrier and four SSBNs, CMA CGM, third in the world, and the shipyards of Saint-Nazaire. "
        "{carte.2}But sixty-six modest ports, Marseille fifty-third, and a maritime economy of two point five per cent of GDP, led by fishing. "
        "{carte.3}The stakes: the second EEZ in the world, ten point seven million square kilometres, bases from Toulon to Djibouti, "
        "Atalanta, the gas of the Mozambique Channel, and Fos four XL. "
        "{carte.4}And the management: marine protected areas, twenty-three point five per cent of French waters in 2019. "
        "The verdict: between power and fear of decline.",
        ("P", 4.0),
        "{-carte}{fin}Next episode: geography at the exam. How to turn this whole theme into an essay, and a DBQ.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="FRANCE AT SEA", branches=[
            dict(t="V.1 · The aspects", items=["overseas: every ocean", "carrier · 4 SSBNs · Suffren", "CMA CGM 3rd · Saint-Nazaire"]),
            dict(t="Ports and economy", items=["66 ports · Marseille 53rd", "2.5% of GDP", "300,000 direct jobs"]),
            dict(t="V.2 · The stakes", items=["EEZ 10.7 M km², 2nd", "Toulon · Djibouti · Atalanta", "Mozambique gas · Fos 4XL"]),
            dict(t="V.3 · Protect and judge", items=["MPAs: 23.5% (2019)", "Scandola · Coral Sea park", "power and fear of decline"])]),
        "fin": dict(type="mot", t="Next: geography at the exam", g="Episode 7 · Geography at the exam", y=270, taille=66),
    }),
]

QUIZ = [
    dict(q="Which other power, apart from France, has a nuclear-powered aircraft carrier?",
         r=["The United States", "The United Kingdom", "China", "Russia"], ok=0, voir="nav",
         ex="France is the only power, with the United States, to have a nuclear-powered aircraft carrier: the Charles de Gaulle."),
    dict(q="How many ballistic missile submarines (SSBNs) does France have?",
         r=["Four", "Two", "Five", "Eleven"], ok=0, voir="nav",
         ex="Four SSBNs carry nuclear deterrence; France also has five attack submarines, such as the Suffren."),
    dict(q="Why is CMA CGM “French”?",
         r=["Because of its headquarters and decision centres, in Marseille", "Because all its ships sail under the French flag",
            "Because all its ships are built in Saint-Nazaire", "Because its capital is entirely French"], ok=0, voir="fr",
         ex="Its ships are built in Asia and most sail under foreign flags (the CMA CGM Notre Dame and its sister ships, French-flagged, are the exception): globalisation blurs the nationality of shipping."),
    dict(q="What is the size and world rank of the French EEZ?",
         r=["About 10.7 million km², the second in the world", "About 3 million km², the tenth in the world",
            "About 10.7 million km², the first in the world", "About 4,000 km², the second in the world"], ok=0, voir="zz",
         ex="Thanks to its overseas territories; 62% of it lies in the Pacific."),
    dict(q="Which territory alone gives France about 45% of its EEZ?",
         r=["French Polynesia", "New Caledonia", "Réunion", "French Guiana"], ok=0, voir="m6",
         ex="The distant overseas territories make France the second EEZ in the world."),
    dict(q="Which port is the home port of the Charles de Gaulle and the most active French arsenal?",
         r=["Toulon", "Brest", "Cherbourg", "Le Havre"], ok=0, voir="ph4",
         ex="Toulon is close to the theatres of operation, especially the Middle East."),
    dict(q="What share of French waters was in marine protected areas in July 2019?",
         r=["23.5%", "3.8%", "16.3%", "97%"], ok=0, voir="ga",
         ex="0.3% in 2006, 16.3% in 2014 after the Natural Park of the Coral Sea, 23.5% in July 2019, with 546 MPAs."),
    dict(q="What is Marseille's rank among the world's ports by tonnage?",
         r=["53rd", "3rd", "10th", "68th"], ok=0, voir="ex14",
         ex="A great maritime power at sea, France is only middle-ranking in its ports: “between power and fear of decline”."),
]

CREDITS = [
    "Maps: “France, a great maritime power”, “Ports, naval bases and shipyards of mainland France” and “Maritime areas in globalisation”, drawn from Natural Earth data (public domain); French EEZ shown as approximate 200-nautical-mile circles.",
    "Photos (Wikimedia Commons): the aircraft carrier Charles de Gaulle, Matgrt, CC BY 4.0 · the CMA CGM tower in Marseille, Jeanne Menjoulet, CC BY 2.0 · the Chantiers de l'Atlantique, Saint-Nazaire, Jibi44, CC BY-SA 4.0 · the military port of Toulon, Jesfr, CC BY-SA 3.0 · the Scandola nature reserve, Jean-Pol Grandmont, CC BY 3.0.",
    "Maritime jobs: Mer et Marine (2017) and gouvernement.fr (2018). Marine protected areas: French Ministry for the Ecological Transition (July 2019). Navy tonnage: Flottes de combat; Euronaval, Defense Shipbuilding 2026 (1 January 2026). Essay model paragraph written for this video.",
    "Music: original. Voice: synthetic.",
]
