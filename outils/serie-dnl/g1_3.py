"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 3 : « EEZs, choke points and the high seas »
(parties II.1, II.2 et II.3 du thème).

Vidéo en anglais, même chaîne que les séries d'histoire : outils/serie-philo/generer.py g1_3 ; sortie dans dnl/serie/.
Pas de globe animé pour G1 : les cartes du chapitre sont des images (dnl/serie/img/g1-carte-*-en.jpg, type tableau,
travelling de `de` à `a` = [zoom, fx, fy]).
Contenu : CHAPTERS.G1 du site, idées II.1.1 à II.3.3 (14 idées : idée → exemple situé → une phrase de lien), fiche
d'essai « Why are maritime areas geostrategic? », schéma G1Law (zone contiguë : 24 milles ; 1 mille = 1 852 m).
Règles : aucune mention d'un cours, d'une classe, d'un professeur ou d'une étude de documents ; seuls les faits du
chapitre. Photos : Wikimedia Commons (licences dans les légendes et CREDITS).
Plan de la série G1 : 1 A maritime world · 2 Riches of the sea · 3 EEZs, choke points and the high seas · 4 The Arctic ·
5 Claims and sea power · 6 France, a great maritime power · 7 Geography at the exam · 8 Recap.
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-3"
NOTION = "Maritime Areas and Geopolitics"
NUM = 3
TITRE = "EEZs, choke points and the high seas"
SUIVANT = "Episode 4 · The Arctic: the route of the future?"
RYTHME = "vivant"
PRONONCIATION = {"Bab el-Mandeb": "Bab el-Man-deb", "Houthi": "Hoo-thee", "Houthis": "Hoo-theez", "Hormuz": "Hor-mooz",
                 "Malacca": "Ma-lacka", "Tanjung Pelepas": "Tan-joong Peh-leh-pass", "Port Klang": "Port Klahng",
                 "Kra": "Krah", "Wei-Yu": "Way-yoo", "Fadhil": "Fah-deel", "beriberi": "berry-berry",
                 "UNCLOS": "Un-kloss", "BBNJ": "B, B, N, J", "Djibouti": "Ji-boo-tee", "Nasser": "Nah-ser",
                 "Montego Bay": "Mon-tee-go Bay", "Alphaliner": "Alfa-liner",
                 "Fau": "Foe", "Colombo": "Co-lom-bo", "Polynesia": "Polly-nee-zha",
                 "Nice": "Neess", "CMA": "C M A", "CGM": "C G M", "EEZ": "E E Z", "EEZs": "E E Zs", "TEUs": "T E Us",
                 "MPAs": "M P As", "MPA": "M P A", "CO2": "C O two", "HMS": "H M S", "X-Press": "Express", "FAL": "F A L",
                 "COP15": "Cop fifteen", "Gibraltar": "Ji-brawl-ter"}

CARTE_LEG = "Map: {} · Natural Earth data"


def hbarres(cats, c, xmax, w_px, ep=26):
    """Barres horizontales (de haut en bas) : une droite épaisse par catégorie, l'étiquette « nom · valeur » juste
    après le bout de la barre (centre de l'étiquette calculé d'après sa longueur : 11,5 px par caractère à 21 px)."""
    n, pxu, el = len(cats), (w_px - 86 - 26) / xmax, []
    for i, (nom, v) in enumerate(cats):
        y = n - i
        lab = f"{nom} · {v}"
        demi = (len(lab) * 11.5 + 20) / 2 / pxu
        el.append(dict(type="droite", pts=[[0.55, y], [max(0.6, v), y]], c=c, ep=ep, dur=0.8, lbl=lab,
                       lp=[v + 0.5 + demi, y]))
    return el


def barres(cats, c1, c2, n1, n2, lp_leg):
    """Barres verticales par paires (deux séries), comme dans les épisodes d'histoire : hauteur rapportée au plus grand
    des deux (100) ; légende des deux séries en haut."""
    el = [dict(type="texte", x=1.0, y=lp_leg, t=n1, c=c1), dict(type="texte", x=2.0, y=lp_leg, t=n2, c=c2)]
    for i, (nom, a, b) in enumerate(cats, start=1):
        m = max(a, b)
        ha, hb = 100 * a / m, 100 * b / m
        el.append(dict(type="texte", x=i, y=-9, t=nom, c="iv"))
        for dx, v, h_, c in ((-0.17, a, ha, c1), (0.17, b, hb, c2)):
            el.append(dict(type="droite", pts=[[i + dx, 5.5], [i + dx, max(6, h_ - 5.5)]], c=c, ep=34, dur=1.0,
                           lbl=f"{v:,}", lp=[i + dx, h_ + 8]))
    return el


AX_PAIRES = dict(x=[0.35, 3.65], y=[0, 130], gx=[], gy=[], lx="", ly="")

# milles nautiques (route par le canal / route sans le canal)
DISTANCES = [("Rotterdam–Singapore", 8440, 11940), ("Rotterdam–Mumbai", 6374, 10667), ("New York–Los Angeles", 4970, 12350)]
# pétrole en transit, millions de barils par jour (EIA, 2023)
PETROLE_2023 = [("Malacca", 23.7), ("Hormuz", 20.9), ("Suez", 8.8), ("Bab el-Mandeb", 8.6), ("Cape of Good Hope", 6),
                ("Danish Straits", 4.9), ("Turkish Straits", 3.4), ("Panama", 2.1)]
# le détour houthi en chiffres : 2023 / 2025
DETOUR = [("Suez", 8.8, 4.9), ("Bab el-Mandeb", 8.6, 4.2), ("Cape", 6, 9.1)]

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="guerre", humeur="mystere", carton=False, beats=[
        "{ph1}The twenty-third of March, 2021. In the Suez Canal, heavy winds wedge a giant container ship right across the canal. "
        "The Ever Given. A ship longer than the Eiffel Tower is tall.",
        "{q1}For six days, nothing gets through. Trade between Asia and Europe is paralysed.",
        "{-q1}{q2}So how can one narrow passage hold the world's trade hostage? And who, in fact, owns the sea?",
        "{-q2}{-ph1}{plan}This is episode three. {plan.1}First, exclusive economic zones: how the law of the sea shares out the ocean. "
        "{plan.2}Then the choke points, the narrow passages the whole world depends on. "
        "{plan.3}Then the high seas, and the challenge of sustainability. "
        "{plan.4}And at the end, your turn: an essay paragraph.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph1": dict(type="tableau", img="g1-e3-evergiven", de=[1.0, .5, .45], a=[1.25, .52, .42],
                    legende="The Ever Given across the Suez Canal, March 2021 · photo NASA (International Space Station), public domain"),
        "q1": dict(type="question", t="Six days. Nothing gets through.", bande=True),
        "q2": dict(type="question", t="Who owns the sea?", bande=True),
        "plan": dict(type="liste", titre="Episode 3 · the plan", items=[
            "II.1 · Exclusive economic zones: who owns the sea?", "II.2 · Choke points: the narrow passages of world trade",
            "II.3 · The high seas and the challenge of sustainability", "Your turn: an essay paragraph"], x=170, y=140, w=940),
        "titre": dict(type="titre", sur="DNL Geography · G1 · Episode 3", t="EEZs, choke points and the high seas",
                      sous="Part II · the geostrategic importance of maritime areas"),
    }),

    # ================================================================ vue d'ensemble
    dict(id="ensemble", chap="A stake of power", fond="nuit", humeur="lumiere",
         retenir="Three reasons: resources appropriated by states (EEZs) · choke points that concentrate flows and risks · the high seas, outside any jurisdiction, to govern.",
         beats=[
        "{syn}Part two of the theme asks one question. Why have maritime areas become a stake of power for states? "
        "Look at this map of the whole theme. The thick blue lines are the maritime highways between the three centres of the global economy. "
        "And on them, the red marks: the strategic passages, the choke points. The dotted circles: the piracy zones.",
        "{-syn}{trois}{trois.1}So, three reasons, and they make the plan of this episode. "
        "One: the sea holds resources, and states appropriate them, through their exclusive economic zones. "
        "{trois.2}Two: a few narrow choke points concentrate the world's flows… and its risks. "
        "{trois.3}Three: beyond the zones of the states lie the high seas, which belong to no one. And they still have to be governed.",
    ], vis={
        "syn": dict(type="tableau", img="g1-carte-synth-en", de=[1.0, .5, .5], a=[1.05, .5, .5],
                    legende=CARTE_LEG.format("synthesis of the theme")),
        "trois": dict(type="liste", titre="Why maritime areas are geostrategic", cles=["resources", "concentrate", "no one"], items=[
            "Resources appropriated by states: the EEZs (200 nautical miles)",
            "Choke points that concentrate the world's flows and risks",
            "The high seas, which belong to no one, and must be governed"], x=150, y=170, w=980),
    }),

    # ================================================================ II.1.1 : la ZEE
    dict(id="zee", chap="II.1 · Exclusive economic zones", fond="nuit", humeur="lumiere",
         retenir="EEZ (key term): 200 nautical miles from the shore, the coastal state controls the resources. Created by UNCLOS, signed at Montego Bay in 1982, in force since 1994. France: 10.7 million km², 62% in the Pacific, about 45% for French Polynesia.",
         beats=[
        "{def1}Idea one. An exclusive economic zone gives a coastal state sole rights over the resources of the sea, "
        "up to {!two hundred nautical miles}two hundred nautical miles from its shore. "
        "That is the key term: a band of sea where the coastal government has jurisdiction over the exploration and exploitation of marine resources.",
        "{def1.1}Where do EEZs come from? From the United Nations Convention on the Law of the Sea, UNCLOS, "
        "signed in 1982 at Montego Bay, in Jamaica. Since it came into force, in 1994, coastal countries have the sole rights "
        "to all the resources of the waters, and of the seabed, of their EEZ.",
        "{-def1}{fr1}Now the example. France. Look at all these orange circles: they are French EEZs, two hundred nautical miles "
        "around French territories, on every ocean.",
        "{-fr1}{fr2}And look where most of them are: in the Pacific. "
        "French Polynesia alone accounts for about forty-five per cent of the French EEZ.",
        "{-fr2}{fr3}In all, about ten point seven million square kilometres, the second largest EEZ in the world, "
        "sixty-two per cent of it in the Pacific. "
        "{fr3.1}This shows that a few overseas islands can give a state command over a huge sea.",
        ("P", 1.0),
    ], vis={
        "def1": dict(type="def", cles=["200", "resources", "jurisdiction"], terme="Key term · Exclusive Economic Zone (EEZ)",
                     t="A band of 200 nautical miles from the shore, in which the coastal government has jurisdiction over marine resources.",
                     etape="Created by UNCLOS, the UN Convention on the Law of the Sea, signed at Montego Bay (Jamaica) in 1982, in force since 1994", x=170, y=190, w=940),
        "fr1": dict(type="tableau", img="g1-carte-monde-en", de=[1.0, .5, .5], a=[1.06, .5, .42],
                    legende=CARTE_LEG.format("French maritime power")),
        "fr2": dict(type="tableau", img="g1-carte-monde-en", de=[1.3, .3, .45], a=[2.0, .2, .45],
                    legende=CARTE_LEG.format("French maritime power · French Polynesia")),
        "fr3": dict(type="mot", t="10.7 million km²", g="France's EEZ, the second in the world · 62% in the Pacific · about 45% French Polynesia", y=250, taille=96),
    }),

    # ================================================================ II.1.2 : les zones du droit de la mer
    dict(id="zones", chap="II.1 · The law of the sea", fond="nuit", humeur="calme",
         retenir="From the baseline: territorial waters (12 nm, full sovereignty) · contiguous zone (24 nm, customs) · EEZ (200 nm, resources, free passage) · continental shelf (possible extension) · high seas (no jurisdiction).",
         beats=[
        "{nm}Idea two. The law of the sea divides the ocean into zones: from full sovereignty near the coast, to the high seas, where no state rules. "
        "Everything is measured from the baseline, usually the low-water line, in nautical miles: one nautical mile is one thousand eight hundred and fifty-two metres.",
        "{-nm}{zl}{zl.1}First, the territorial waters: twelve nautical miles. Here, sovereignty is full: it covers the airspace above, and the seabed below. "
        "{zl.2}Then the contiguous zone, up to twenty-four nautical miles, where a state controls customs, immigration and other laws.",
        "{zl.3}Then the EEZ, up to two hundred nautical miles. The state controls the economic resources: fishing, mining, oil. "
        "But it {!cannot forbid legal passage}cannot forbid legal passage. "
        "{zl.4}Then, possibly, an extension over the continental shelf. {zl.5}And beyond: the high seas, international waters, beyond any national jurisdiction.",
        "{-zl}{ex1}Quick check, before the example. {!Your turn}Your turn. A foreign container ship and a foreign trawler both enter a state's EEZ. "
        "Which one needs the state's permission? And why?",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{cl1}The answer: only the trawler. {cl1.g}Take the CMA CGM Notre Dame, a giant container ship on its way from China to Europe: "
        "it sails freely through dozens of EEZs. {cl1.d}But a foreign trawler may not fish in them without permission. "
        "This shows that an EEZ gives a state control over resources… not over passage.",
    ], vis={
        "nm": dict(type="mot", t="1 nautical mile = 1,852 m", g="measured from the baseline, usually the low-water line", y=260, taille=80),
        "zl": dict(type="liste", titre="From the baseline to the open ocean", cles=["sovereignty", "customs", "resources", "shelf", "jurisdiction"], items=[
            "Territorial waters · 12 nm: full sovereignty, airspace and seabed included",
            "Contiguous zone · 24 nm: customs, immigration and other laws",
            "EEZ · 200 nm: fishing, mining, oil… but legal passage stays free",
            "Continental shelf: a possible extension beyond the EEZ",
            "High seas: international waters, beyond any national jurisdiction"], x=130, y=120, w=1020),
        "ex1": dict(type="exo", niveau="quiz", titre="A foreign container ship and a foreign trawler enter a state's EEZ. Which one needs the state's permission, and why?",
                    src="Question written for this video", enonce=["Think about what the EEZ controls: resources, or passage?"]),
        "pa1": dict(type="pause", t="Which one needs permission: the container ship or the trawler? Say why in one sentence.",
                    sous="Pause the video, answer, then play on.", y=380),
        "cl1": dict(type="cols", g="The container ship", gq="sails freely through dozens of EEZs (the CMA CGM Notre Dame, China → Europe)",
                    d="The foreign trawler", dq="may not fish in an EEZ without permission", vs="≠",
                    repere="An EEZ controls resources, not passage"),
    }),

    # ================================================================ II.1.3 : délimiter, Jersey
    dict(id="jersey", chap="II.1 · Where two EEZs meet", fond="guerre", humeur="tension",
         retenir="Overlapping EEZs: a boundary to negotiate, often near the halfway line (UNCLOS, article 74: an 'equitable solution'). Sharing the sea can divide even allies: Jersey, May 2021, a row over access to fishing waters (95% of its electricity through three cables from France; HMS Severn and HMS Tamar).",
         beats=[
        "{def2}Idea three. Where two EEZs overlap, the states must {!agree on a boundary}agree on a boundary that gives an equitable solution: that is article seventy-four of UNCLOS. "
        "In practice, they often start from a line halfway between the coasts, then adjust it. {def2.1}But EEZs are a stake of power for states. "
        "And sharing the sea, its limits and access to its resources, can cause disputes… even between allies.",
        "{-def2}{jer}The example: Jersey, a British Channel Island. Here, the row was not about a boundary line, but about access to fishing waters. "
        "{jer.1}After Brexit, under the EU–UK trade deal, French boats had to show a history of fishing in an area to get a licence for Jersey's waters. "
        "{jer.2}In May 2021, in this fishing-licence row, France threatened to cut off the island's electricity. "
        "And that is a real threat: ninety-five per cent of it comes through three undersea cables from France.",
        "{jer.3}At sea, two French vessels, and two Royal Navy patrol boats, HMS Severn and HMS Tamar, patrolled the island's waters. "
        "Between two allies.",
        "{-jer}{li2}This shows that sharing the sea can divide even allies.",
    ], vis={
        "def2": dict(type="def", cles=["agree", "halfway", "allies"], terme="When two EEZs overlap",
                     t="Overlapping EEZs: a boundary to negotiate, often near the halfway line (UNCLOS, article 74: an equitable solution).",
                     etape="EEZs are a stake of power: sharing the sea, its limits and access to its resources, can divide even allies", x=170, y=200, w=940),
        "jer": dict(type="liste", titre="Jersey, May 2021 · a row over fishing access", items=[
            "After Brexit: French boats need a history of fishing to get a licence",
            "France threatens to cut off the island's electricity: 95% via three undersea cables from France",
            "Two French vessels, two Royal Navy patrol boats (HMS Severn, HMS Tamar)"], x=150, y=150, w=980),
        "li2": dict(type="mot", t="Even allies", g="Sharing the sea can divide even allies", y=260, taille=110),
    }),

    # ================================================================ II.1.4 : la haute mer
    dict(id="hautemer", chap="II.1 · The high seas", fond="nuit", humeur="mystere",
         retenir="The high seas: beyond national jurisdiction, owned by no state. Freedom of navigation, but weak control: illegal fishing, abuses on board, pollution. Example: the Wei-Yu 18 (2018–2019).",
         beats=[
        "{def3}Idea four. Beyond the EEZs, the high seas belong to {!no state}no state. "
        "International waters, beyond national jurisdiction. {def3.1}Here, freedom of navigation reigns. "
        "But the other side of that freedom is weak control: illegal fishing, abuses on board, pollution. That is why protecting the high seas has become a diplomatic issue: we will come back to it at the end of this episode.",
        "The example is a ship, the Wei-Yu 18: a Chinese squid-fishing ship, working in the South Atlantic and off Peru. "
        "{-def3}{wei}{wei.1}On board, Fadhil, a young deckhand. He spent a year, from 2018 to 2019, far from any port. "
        "{wei.2}He died of beriberi, a disease of malnutrition, on the twenty-sixth of September 2019, and he was buried at sea.",
        "{-wei}{li3}This shows that abuses on board go unchecked on the high seas.",
    ], vis={
        "def3": dict(type="def", cles=["no", "freedom", "weak"], terme="The high seas (international waters)",
                     t="Beyond national jurisdiction: no state owns them. Freedom of navigation reigns…",
                     etape="… but control is weak: illegal fishing, abuses on board, pollution", x=170, y=200, w=940),
        "wei": dict(type="liste", titre="The Wei-Yu 18, a Chinese squid-fishing ship", items=[
            "Fadhil, a young deckhand: a year (2018–2019) far from any port",
            "Died of beriberi, a disease of malnutrition, on 26 September 2019; buried at sea"], x=150, y=170, w=980),
        "li3": dict(type="question", t="Who protects the high seas?"),
    }),

    # ================================================================ II.2.1 : les choke points
    dict(id="choke", chap="II.2 · Choke points", fond="nuit", humeur="tension",
         retenir="Choke points (key term): narrow waterways with high traffic on famous shipping routes. Natural (straits) or man-made (canals). Closing one disrupts trade between continents: the Ever Given, Suez, 23 March 2021, six days.",
         beats=[
        "{ck}Part two point two: the maritime choke points. Here is the map. The yellow circles are the choke points, "
        "and their size shows the oil that passes through them every day.",
        "{-ck}{def4}Idea one. The key term: maritime choke points are {!points of congestion}points of congestion on some of the world's famous shipping routes: "
        "narrow waterways, with high traffic, because of their strategic location. "
        "{def4.1}They can be natural, the straits… or man-made, the canals.",
        "{-def4}{ck2}Now imagine one of them closed. World trade would be harshly affected: ships would have to take much longer routes. "
        "And it has happened. Back to the Suez Canal, the twenty-third of March 2021: heavy winds wedge the Ever Given across the canal. "
        "It blocks it completely, for six days, and paralyses trade between Asia and Europe.",
        "{-ck2}{li4}This shows that closing a single choke point disrupts world trade.",
    ], vis={
        "ck": dict(type="tableau", img="g1-carte-choke-en", de=[1.0, .5, .5], a=[1.08, .55, .4],
                   legende=CARTE_LEG.format("oil and the choke points")),
        "def4": dict(type="def", cles=["congestion", "narrow", "straits", "canals"], terme="Key term · maritime choke points",
                     t="Points of congestion on famous shipping routes: narrow waterways with high traffic, because of their strategic location.",
                     etape="Natural (straits) or man-made (canals)", x=170, y=200, w=940),
        "ck2": dict(type="tableau", img="g1-carte-choke-en", de=[1.6, .55, .35], a=[2.6, .55, .3],
                    legende=CARTE_LEG.format("oil and the choke points · the Suez Canal")),
        "li4": dict(type="mot", t="One passage closed", g="… and world trade is disrupted", y=260, taille=96),
    }),

    # ================================================================ II.2.2 : les canaux
    dict(id="canaux", chap="II.2 · Canals, the short cuts", fond="nuit", humeur="lumiere",
         retenir="Suez: 193 km, opened 1869, no locks (13–15 hours), 12% of world trade, 1.03 billion tons (2019), about $10 billion for Egypt (2023), revenue about doubled since the 2015 expansion. Panama: 1914. Without Suez: 6,000 extra miles round the Cape.",
         beats=[
        "{def5}Idea two. Canals are {!man-made short cuts}man-made short cuts that save thousands of miles. "
        "And that makes their control a major stake of power.",
        "{-def5}{suz}{suz.1}The Suez Canal: a one-hundred-and-ninety-three-kilometre waterway through Egypt, opened in 1869. "
        "It links the Mediterranean to the Red Sea, and so the Atlantic to the Indian Ocean. "
        "{suz.2}It is the longest canal in the world without locks, thirteen to fifteen hours to cross, so it can even take aircraft carriers.",
        "{suz.3}About twelve per cent of world trade passes through it each year: one point zero three billion tons of cargo in 2019, "
        "four times more than the Panama Canal. {suz.4}It earned Egypt about ten billion dollars in 2023, "
        "and its revenue has about doubled since the expansion of 2015.",
        "{-suz}{rt}On the map, the other great canal: Panama, opened in 1914, forty-five years after Suez, and much shorter. "
        "It links the Pacific and the Atlantic.",
        "{-rt}{dist}{dist.1}{dist.2}How many miles do they save? In nautical miles. {dist.3}{dist.4}{dist.5}Rotterdam to Singapore: "
        "eight thousand four hundred and forty through Suez, against eleven thousand nine hundred and forty round the Cape. "
        "{dist.6}{dist.7}{dist.8}Rotterdam to Mumbai: six thousand three hundred and seventy-four, against ten thousand six hundred and sixty-seven. "
        "{dist.9}{dist.10}{dist.11}And New York to Los Angeles: four thousand nine hundred and seventy through Panama, "
        "against twelve thousand three hundred and fifty through the Strait of Magellan.",
        "{-dist}{six}Without Suez, a supertanker from the Gulf to Europe would sail six thousand extra miles around Africa's Cape of Good Hope.",
    ], vis={
        "def5": dict(type="def", cles=["man-made", "thousands", "power"], terme="Canals",
                     t="Man-made short cuts that save thousands of miles: their control is a major stake of power.",
                     etape="Suez (1869) and Panama (1914)", x=170, y=200, w=940),
        "suz": dict(type="liste", titre="The Suez Canal", cles=["193", "locks", "12%", "$10"], items=[
            "193 km through Egypt, opened in 1869: Mediterranean ↔ Red Sea",
            "The longest canal without locks: 13–15 hours to cross",
            "About 12% of world trade · 1.03 billion tons in 2019, four times Panama",
            "About $10 billion for Egypt in 2023 · revenue about doubled since the 2015 expansion"], x=150, y=140, w=980),
        "rt": dict(type="tableau", img="g1-carte-routes-en", de=[1.0, .45, .45], a=[1.5, .37, .38],
                   legende=CARTE_LEG.format("the maritimisation of the global economy")),
        "dist": dict(type="graphe", titre="Distances in nautical miles: through the canal / without it", x=180, y=110, w=920, h=520,
                     ax=AX_PAIRES, el=barres(DISTANCES, "el", "ca", "via the canal", "without it", 124)),
        "six": dict(type="mot", t="+ 6,000 miles", g="from the Gulf to Europe, round the Cape of Good Hope, without Suez", y=260, taille=100),
    }),

    # ================================================================ II.2.2 (suite) : Nasser
    dict(id="nasser", chap="II.2 · A canal fought over", fond="guerre", humeur="tension",
         retenir="1956: Nasser nationalises the Suez Canal → the Suez Crisis, closed from November 1956 to April 1957, about five months. 1967–1975: closed for eight years after the 1967 war.",
         beats=[
        "{fz}{fz.1}And because a canal is so vital, it is fought over. The example: the Suez Canal again. "
        "In 1869, it opens. {fz.2}In 1956, Nasser nationalises it. "
        "That sparks the Suez Crisis: ships are sunk in the canal, and it stays closed until April 1957, about five months. "
        "{fz.3}Then the 1967 war closes it for eight years, until 1975. {fz.4}And in 2021, the Ever Given, for six days.",
        "{-fz}{li5}This shows that a canal is so vital to world trade that its control is fought over.",
    ], vis={
        "fz": dict(type="frise", items=[
            dict(nom="Suez opens", d=1869, q="Mediterranean ↔ Red Sea"), dict(nom="Nasser", d=1956, q="Suez Crisis: closed 5 months"),
            dict(nom="1967 war", d=1967, q="closed for 8 years"), dict(nom="Ever Given", d=2021, q="blocked 6 days")]),
        "li5": dict(type="mot", t="Fought over", g="A canal is so vital that its control is fought over", y=260, taille=110),
    }),

    # ================================================================ II.2.3 : Malacca, trois échelles
    dict(id="malacca", chap="II.2 · Malacca at three scales", fond="nuit", humeur="lumiere",
         retenir="Malacca: 940 km long, about 3 km wide at its narrowest. World scale (a quarter to a third of world trade; 55,957 transits in 2000 → 84,456 in 2017) · regional (80% of China's and Japan's oil imports) · national (about 60% of China's oil).",
         beats=[
        "{mk}Idea three. A strait such as Malacca is a choke point at several scales at once. Look: between the Indian Ocean and the Pacific. "
        "About nine hundred and forty kilometres long, and only about three kilometres wide at its narrowest: a mile and a half. "
        "It is the shortest shipping channel between the two oceans, linking the Middle East to China, Japan and South Korea.",
        "{-mk}{ech}So, three scales. {ech.1}The world scale: between a quarter and a third of world trade, depending on the source. Vessel transits rose from fifty-five thousand nine hundred and fifty-seven in 2000, "
        "to eighty-four thousand four hundred and fifty-six in 2017. "
        "{ech.2}The regional scale, East Asia: China and Japan rely on it for eighty per cent of their oil imports. "
        "{ech.3}And the national scale: China's oil. China calls this dependence its main geopolitical choke-point challenge.",
        "{-ech}{sg}At its southern end, Singapore, the world's second container port: thirty-three point six seven million TEUs in 2017. "
        "{sg.1}And next to it, two more giants that same year: Port Klang, thirteenth in the world, and Tanjung Pelepas, nineteenth.",
        "{mk2}The example, in figures. {mk2.1}Every day, more than two hundred vessels pass through the strait. "
        "{mk2.2}They carry twenty-nine per cent of all the oil transported by sea, {mk2.3}twenty-five per cent of the world's traded goods, "
        "{mk2.4}and about sixty per cent of China's entire oil supply. "
        "{-mk2}{-sg}This shows that a single narrow strait can matter both for world trade and for one country's energy.",
    ], vis={
        "mk": dict(type="tableau", img="g1-carte-choke-en", de=[1.3, .7, .45], a=[2.4, .72, .45],
                   legende=CARTE_LEG.format("oil and the choke points · the Strait of Malacca")),
        "ech": dict(type="liste", titre="Malacca at three scales", cles=["World", "Regional", "National"], items=[
            "World: a quarter to a third of world trade · transits 55,957 (2000) → 84,456 (2017)",
            "Regional: China and Japan rely on it for 80% of their oil imports",
            "National: China's oil, its main geopolitical choke-point challenge"], x=150, y=160, w=980),
        "sg": dict(type="tableau", img="g1-e3-singapore", de=[1.0, .5, .5], a=[1.15, .55, .55],
                   legende="Ships in the Singapore Strait · photo Bjoertvedt, Wikimedia Commons, CC BY-SA 4.0"),
        "mk2": dict(type="liste", titre="The Strait of Malacca, every day", petit=True, bande=True, x=60, y=120, w=600, items=[
            "More than 200 vessels a day", "29% of all oil transported by sea", "25% of the world's traded goods",
            "About 60% of China's entire oil supply"]),
    }),

    # ================================================================ II.2.4 : le pétrole et Ormuz
    dict(id="petrole", chap="II.2 · The oil choke points", fond="nuit", humeur="tension",
         retenir="Oil in transit, 2023 (million barrels a day): Malacca 23.7 · Hormuz 20.9 · Suez 8.8 · Bab el-Mandeb 8.6 · Cape 6. Hormuz: about a fifth of the world's oil; watched by Iran's Revolutionary Guards and the US 5th Fleet (Bahrain).",
         beats=[
        "{oi}Idea four. World oil supply depends on a few choke points, above all Malacca and Hormuz. "
        "Oil is the first good traded by sea. "
        "{-oi}{ol}{ol.1}{ol.2}Here are the figures for 2023, in million barrels a day. Malacca: twenty-three point seven. Hormuz: twenty point nine. {ol.3}Suez: eight point eight. "
        "{ol.4}Bab el-Mandeb: eight point six. {ol.5}The Cape of Good Hope: six. "
        "{ol.6}{ol.7}{ol.8}And far behind, the Danish Straits, the Turkish Straits and Panama.",
        "{-ol}{hz}Hormuz is the most sensitive. {hz.1}About a fifth of the world's oil passes through it every day. "
        "And Iran threatens from time to time to close it: in 2023, if the United States directly aided Israel in its war with Hamas, "
        "or tightened sanctions on Iran.",
        "{-hz}{hzp}The example: the Strait of Hormuz, the exit of the Persian Gulf. "
        "It is watched on both sides: by the naval bases of Iran's Revolutionary Guards, and by the US fifth Fleet, based in Bahrain. "
        "This shows that world oil depends on a handful of narrow passages.",
    ], vis={
        "oi": dict(type="def", cles=["Malacca", "Hormuz"], terme="Oil and the choke points",
                   t="World oil supply depends on a few choke points, above all Malacca and Hormuz.",
                   etape="Oil is the first good traded by sea", x=170, y=200, w=940),
        "ol": dict(type="graphe", titre="Oil in transit, 2023 (million barrels a day)", x=140, y=110, w=1000, h=520,
                   ax=dict(x=[0, 36], y=[0.3, 8.7], gx=[], gy=[], lx="", ly=""), el=hbarres(PETROLE_2023, "or", 36, 1000, ep=34)),
        "hz": dict(type="tableau", img="g1-carte-choke-en", de=[1.6, .6, .36], a=[2.6, .61, .36],
                   legende=CARTE_LEG.format("oil and the choke points · the Strait of Hormuz")),
        "hzp": dict(type="tableau", img="g1-e3-hormuz", de=[1.0, .5, .45], a=[1.2, .55, .4],
                    legende="The Strait of Hormuz seen from space · NASA (MODIS), public domain"),
    }),

    # ================================================================ II.2.5 : la guerre au choke point
    dict(id="houthis", chap="II.2 · War at the choke points", fond="guerre", humeur="tension",
         retenir="Bab el-Mandeb, late 2023: Houthi attacks → ships turn to the Cape. 2023 → 2025: Suez 8.8 → 4.9, Bab el-Mandeb 8.6 → 4.2, Cape 6 → 9.1. January 2026: CMA CGM sends three services back round the Cape.",
         beats=[
        "{def6}Idea five. Because choke points are narrow, they are where conflicts hit trade. "
        "Strategic straits such as Gibraltar attract military bases, piracy and migration. "
        "{def6.1}And one crisis can divert the world's ships {!for years}for years.",
        "{-def6}{bm}The example: Bab el-Mandeb. In late 2023, Yemen's Houthi rebels begin attacking "
        "merchant ships near the strait. And the Suez route is largely abandoned… for the Cape of Good Hope.",
        "{-bm}{cap}Look at the detour: round the whole of Africa. And Djibouti, at the mouth of the Red Sea, "
        "which hosts foreign military bases.",
        "{-cap}{dt}{dt.1}{dt.2}{dt.3}{dt.4}{dt.5}The Houthi detour, in figures: oil in transit, 2023 against 2025. Suez: from eight point eight to four point nine. "
        "{dt.6}{dt.7}{dt.8}Bab el-Mandeb: from eight point six to four point two. They lost about half their oil. "
        "{dt.9}{dt.10}{dt.11}And the Cape: from six to nine point one, half as much again.",
        "{-dt}Shipping companies then choose between risk and cost. CMA CGM, which had led the return to Suez, turned back in January 2026,",
        ("C", "in light of the complex and uncertain international context", "c_cma"),
        "{-c_cma}{fal}It sent three services, FAL 1, FAL 3 and MEX, back round the Cape. "
        "{fal.1}This shows that one crisis can redraw world shipping routes.",
    ], vis={
        "def6": dict(type="def", cles=["narrow", "Gibraltar", "years"], terme="Where conflicts hit trade",
                     t="Choke points are narrow: wars and attacks there can divert the world's ships for years.",
                     etape="Strategic straits such as Gibraltar attract military bases, piracy and migration", x=170, y=200, w=940),
        "bm": dict(type="tableau", img="g1-carte-choke-en", de=[1.6, .57, .42], a=[2.6, .58, .42],
                   legende=CARTE_LEG.format("oil and the choke points · Bab el-Mandeb")),
        "cap": dict(type="tableau", img="g1-carte-routes-en", de=[1.3, .55, .5], a=[1.7, .55, .55],
                    legende=CARTE_LEG.format("the maritimisation of the global economy · the Cape detour")),
        "dt": dict(type="graphe", titre="The Houthi detour: oil in transit, million barrels a day", x=300, y=110, w=680, h=520,
                   ax=AX_PAIRES, el=barres(DETOUR, "el", "ca", "2023", "2025", 124)),
        "c_cma": dict(type="cit", a="CMA CGM", o="January 2026", x=200, y=210, w=880),
        "fal": dict(type="note", terme="January 2026 · back round the Cape", cles=["three", "Cape"],
                    t="CMA CGM sends three services (FAL 1, FAL 3, MEX) back round the Cape of Good Hope.",
                    etape="One crisis can redraw world shipping routes", x=170, y=200, w=940),
    }),

    # ================================================================ II.2.6 : usagers et riverains
    dict(id="riverains", chap="II.2 · One strait, two views", fond="nuit", humeur="calme",
         retenir="Users (China, Japan, the USA) see a strategic axis: free movement, safety. Neighbours see a fragile inland sea and fear outside navies. Malacca: Malaysia, Indonesia and Singapore cooperate (piracy, pollution, haze).",
         beats=[
        "{uvq}Idea six. User states and neighbouring states do not see a strait in the same way. Nathalie Fau showed it for Malacca, in 2016. "
        "{-uvq}{uv}The users, China, Japan, the USA, see a strategic axis of the world economy. They care about free movement, "
        "and the safety of their ships against piracy and terrorism. In a war between the USA and China, control of the Strait of Malacca would be vital.",
        "{uv.d}The neighbouring states see something else: an inland sea, fragile, where populations living off the sea are concentrated. "
        "And they fear that external military powers interfere on the pretext of security, as happened off Somalia.",
        "{-uv}{coop}So securing the strait requires {!cooperation}cooperation. The example: the Strait of Malacca. "
        "{coop.1}Malaysia, Indonesia and Singapore share it, {coop.2}and they share its problems: piracy, pollution, and the haze from forest fires.",
        "{coop.3}This shows that the states along a strait must cooperate to secure it.",
        "{-coop}{kra}Another example: the Isthmus of Kra, in Thailand, where China seeks an alternative. "
        "But a canal will likely not be dug, because of its disastrous ecological effects.",
    ], vis={
        "uvq": dict(type="question", t="Two ways of seeing a strait"),
        "uv": dict(type="cols", g="User states", gq="China, Japan, the USA: a strategic axis of the world economy; free movement, safety against piracy and terrorism",
                   d="Neighbouring states", dq="an inland sea, fragile, full of people living off the sea; fear of outside navies, as off Somalia",
                   vs="≠", repere="After Nathalie Fau (2016): two views of Malacca"),
        "coop": dict(type="liste", titre="The Strait of Malacca: three neighbours", items=[
            "Malaysia, Indonesia, Singapore share the strait", "… and its problems: piracy, pollution, the haze from forest fires",
            "→ the states along a strait must cooperate to secure it"], marques=["1", "2", "→"], x=150, y=170, w=980),
        "kra": dict(type="note", terme="Also · the Isthmus of Kra (Thailand)", cles=["alternative", "ecological"],
                    t="China seeks an alternative to Malacca there, but a canal will likely not be dug.",
                    etape="Because of its disastrous ecological effects", x=170, y=200, w=940),
    }),

    # ================================================================ II.2.7 : la piraterie
    dict(id="piraterie", chap="II.2 · Piracy", fond="nuit", humeur="tension",
         retenir="Piracy: Gulf of Guinea, South-East Asia, Gulf of Aden. 439 incidents (2008) → peak of 668 (2011) → 375 (2020), partly thanks to naval patrols. 2025: South-East Asia about 90, Gulf of Guinea 21.",
         beats=[
        "{def7}Idea seven. Piracy, and armed robbery at sea, threaten shipping near a few coasts and straits: "
        "{def7.1}the Gulf of Guinea, South-East Asia, around Indonesia, Singapore and the Philippines, and the Gulf of Aden.",
        "{-def7}{pi}How many incidents? The French Ministry of the Armed Forces counts them. {pi.1}{pi.2}Four hundred and thirty-nine in 2008. "
        "{pi.3}{pi.4}A peak of six hundred and sixty-eight in 2011. {pi.5}{pi.6}Then about three hundred and sixty to three hundred and eighty a year from 2016 to 2020: "
        "three hundred and seventy-five in 2020. Partly thanks to naval patrols. Fewer… but still numerous.",
        "{-pi}{pm}On the map, the purple diamonds: the countries with the most incidents. Nigeria, forty-two. Indonesia, thirty-seven. Singapore, twenty-eight. "
        "Yemen, eighteen. Ghana, sixteen. The Philippines, fourteen.",
        "{-pm}{se}{se.1}And in 2025, according to the International Maritime Bureau, South-East Asia, around Indonesia and Singapore, "
        "led the world by far: about ninety incidents, somewhere between eighty-five and ninety-five. "
        "{se.2}Against twenty-one in the Gulf of Guinea, eight for the Indian subcontinent, eight off Somalia, and five for the Americas. "
        "{se.3}This shows that piracy clusters near busy straits and coasts.",
    ], vis={
        "def7": dict(type="def", cles=["coasts", "straits"], terme="Piracy and armed robbery at sea",
                     t="Attacks and robbery against ships, near a few coasts and straits.",
                     etape="The Gulf of Guinea · South-East Asia (Indonesia, Singapore, the Philippines) · the Gulf of Aden", x=170, y=200, w=940),
        "pi": dict(type="graphe", titre="Piracy and armed robbery: incidents worldwide", x=330, y=110, w=620, h=520,
                   ax=dict(x=[0.35, 3.65], y=[0, 800], gx=[], gy=[200, 400, 600], lx="", ly="incidents"),
                   el=[dict(type="texte", x=1, y=-75, t="2008", c="iv"),
                       dict(type="droite", pts=[[1, 30], [1, 439 - 30]], c="el", ep=60, dur=1.0, lbl="439", lp=[1, 439 + 55]),
                       dict(type="texte", x=2, y=-75, t="2011", c="iv"),
                       dict(type="droite", pts=[[2, 30], [2, 668 - 30]], c="ca", ep=60, dur=1.0, lbl="668 · the peak", lp=[2, 668 + 55]),
                       dict(type="texte", x=3, y=-75, t="2020", c="iv"),
                       dict(type="droite", pts=[[3, 30], [3, 375 - 30]], c="el", ep=60, dur=1.0, lbl="375", lp=[3, 375 + 55])]),
        "pm": dict(type="tableau", img="g1-carte-choke-en", de=[1.0, .5, .5], a=[1.4, .58, .45],
                   legende=CARTE_LEG.format("oil and the choke points · piracy")),
        "se": dict(type="liste", titre="Piracy in 2025 (International Maritime Bureau)", items=[
            "South-East Asia: about 90 incidents (between 85 and 95), far ahead",
            "Gulf of Guinea 21 · Indian subcontinent 8 · off Somalia 8 · the Americas 5",
            "→ piracy clusters near busy straits and coasts"], marques=["1", "2", "→"], x=150, y=170, w=980),
    }),

    # ================================================================ II.3.1 : la pollution
    dict(id="pollution", chap="II.3 · Shipping and pollution", fond="nuit", humeur="calme",
         retenir="Shipping: 3% of greenhouse-gas emissions, but far less CO2 per tonne-kilometre than any other means of transport. Still a risk: the X-Press Pearl, off Colombo, May–June 2021. The CMA CGM Notre Dame runs on LNG.",
         beats=[
        "{pc}Part two point three: the challenge of sustainability. Idea one. The shipping industry accounts for {!three per cent}three per cent of greenhouse-gas emissions. "
        "{pc.1}And yet it emits far less CO2 per tonne-kilometre than any other means of transport.",
        "{-pc}{amel}{amel.1}Sea transport has become more fuel efficient, safer and cheaper. But it can still improve. "
        "Minimise pollution in ports, for workers and residents. {amel.2}Make oil tankers safer, to avoid oil spills. "
        "{amel.3}Develop new green fuels, green methanol, hydrogen. {amel.4}And recycle ships.",
        "{-amel}{xp}{xp.1}The example: Colombo, in Sri Lanka, May and June 2021. The container ship X-Press Pearl catches fire on the twentieth of May, and sinks offshore on the second of June, "
        "{xp.2}spilling chemicals and plastic pellets on the coast. {xp.3}This shows that a single ship can still cause serious pollution.",
        "{-xp}{lng}Also: the CMA CGM Notre Dame, built in 2026, runs on liquefied natural gas, less polluting than heavy fuel oil.",
    ], vis={
        "pc": dict(type="mot", t="3%", g="shipping's share of greenhouse-gas emissions · far less CO2 per tonne-km than any other transport", y=230, taille=170),
        "amel": dict(type="liste", titre="Four ways to make shipping cleaner", items=[
            "Minimise pollution in ports, for workers and residents", "Make oil tankers safer, to avoid oil spills",
            "New green fuels: green methanol, hydrogen", "Recycle ships"], x=170, y=150, w=940),
        "xp": dict(type="liste", titre="Colombo, Sri Lanka, May–June 2021", items=[
            "The container ship X-Press Pearl catches fire (20 May) and sinks offshore (2 June)",
            "Chemicals and plastic pellets spill on the coast",
            "→ a single ship can still cause serious pollution"], marques=["1", "2", "→"], x=150, y=170, w=980),
        "lng": dict(type="tag", t="Also: the CMA CGM Notre Dame (2026) runs on LNG", x=170, y=560, w=760, style="plus"),
    }),

    # ================================================================ II.3.2 : les aires marines protégées
    dict(id="amp", chap="II.3 · Marine protected areas", fond="nuit", humeur="calme",
         retenir="MPAs limit human activities to protect biodiversity. Target: 30% of the ocean by 2030 (COP15, Montreal, 2022). Nice, June 2025: from 8.4% to about 11% (French estimates), but bottom trawling still allowed in many MPAs.",
         beats=[
        "{def8}Idea two. Marine protected areas, MPAs, limit human activities to preserve biodiversity. "
        "{def8.1}In 2022, the COP15 biodiversity conference, in Montreal, set the target: protect {!thirty per cent}thirty per cent of the ocean by 2030.",
        "{-def8}Coverage is growing. But slowly, and protection is often weak: bottom trawling, dragging a net along the seabed, is still allowed in many MPAs.",
        "{mp}{mp.1}{mp.2}The example: Nice, June 2025, the UN Ocean Conference. According to French estimates, its announcements raised global MPA coverage "
        "from eight point four per cent… {mp.3}{mp.4}to about eleven per cent. {mp.5}{mp.6}Still far from the target of thirty. "
        "And environmental groups criticised France for offering little immediate restriction on bottom trawling.",
        "{-mp}{li8}This shows that MPAs are spreading… but protection often remains weak.",
    ], vis={
        "def8": dict(type="def", cles=["biodiversity", "30%"], terme="Marine protected areas (MPAs)",
                     t="Sea areas where human activities are limited, to preserve biodiversity.",
                     etape="COP15, Montreal, 2022: protect 30% of the ocean by 2030", x=170, y=200, w=940),
        "mp": dict(type="graphe", titre="Share of the ocean in marine protected areas (%)", x=330, y=110, w=620, h=520,
                   ax=dict(x=[0.35, 3.65], y=[0, 36], gx=[], gy=[10, 20, 30], lx="", ly="%"),
                   el=[dict(type="texte", x=1, y=-3.4, t="before Nice", c="iv"),
                       dict(type="droite", pts=[[1, 1.3], [1, 8.4 - 1.3]], c="te", ep=60, dur=1.0, lbl="8.4%", lp=[1, 8.4 + 2.6]),
                       dict(type="texte", x=2, y=-3.4, t="after Nice", c="iv"),
                       dict(type="droite", pts=[[2, 1.3], [2, 11 - 1.3]], c="te", ep=60, dur=1.0, lbl="≈ 11%", lp=[2, 11 + 2.6]),
                       dict(type="texte", x=3, y=-3.4, t="target, 2030", c="iv"),
                       dict(type="droite", pts=[[3, 1.3], [3, 30 - 1.3]], c="or", ep=60, dur=1.0, lbl="30%", lp=[3, 30 + 2.6])]),
        "li8": dict(type="question", t="Spreading… but weak protection."),
    }),

    # ================================================================ II.3.3 : le traité BBNJ
    dict(id="bbnj", chap="II.3 · A high seas treaty", fond="aube", humeur="lumiere",
         retenir="BBNJ, the high seas treaty: adopted 2023; 60 ratifications reached in September 2025; in force January 2026: MPAs outside the EEZs. Deep-sea mining: 37 countries for a moratorium (June 2025) against Trump's faster permits (April 2025).",
         beats=[
        "{def9}Idea three. Because the high seas belong to no one, states negotiate treaties to protect them. "
        "The main one: the {!BBNJ}BBNJ agreement, for Biodiversity Beyond National Jurisdiction, the high seas treaty. "
        "{def9.1}It allows marine protected areas outside the EEZs.",
        "{-def9}{tr}Its steps. {tr.1}2022: the target of thirty per cent. {tr.2}2023: the treaty is adopted. {tr.3}It needed sixty ratifications to come into force: "
        "it reached them in September 2025. {tr.4}And it came into force in January 2026.",
        "{-tr}{mine}The other battle is deep-sea mining. {mine.g}In June 2025, thirty-seven countries called for a moratorium, a pause: "
        "that has been France's position since 2022. {mine.d}While Donald Trump had ordered in April 2025 faster permits to mine in international waters.",
        "{-mine}{ni}The example: Nice, June 2025, the third UN Ocean Conference. {ni.1}Sixty heads of state and government met, without the United States. "
        "{ni.2}Fifty countries had ratified the high seas treaty, and about fifteen more pledged to. "
        "{ni.3}This shows that protecting the high seas depends on slow diplomatic agreement.",
    ], vis={
        "def9": dict(type="def", cles=["BBNJ", "outside"], terme="BBNJ · the high seas treaty (2023)",
                     t="Biodiversity Beyond National Jurisdiction: an agreement that allows marine protected areas outside the EEZs.",
                     etape="Because the high seas belong to no one, states negotiate treaties to protect them", x=170, y=200, w=940),
        "tr": dict(type="frise", items=[
            dict(nom="COP15", d=2022, q="30% by 2030"), dict(nom="BBNJ adopted", d=2023, q="the high seas treaty"),
            dict(nom="60 ratifications", d=2025, q="September"), dict(nom="In force", d=2026, q="January")]),
        "mine": dict(type="cols", g="For a pause", gq="June 2025: 37 countries call for a moratorium on deep-sea mining (France's position since 2022)",
                     d="For faster permits", dq="April 2025: Donald Trump orders faster permits to mine in international waters",
                     vs="≠", repere="Deep-sea mining: the other battle of the high seas"),
        "ni": dict(type="liste", titre="Nice, June 2025 · the third UN Ocean Conference", items=[
            "60 heads of state and government, without the United States",
            "50 countries had ratified the high seas treaty; about 15 more pledged to",
            "→ protecting the high seas depends on slow diplomatic agreement"], marques=["1", "2", "→"], x=150, y=170, w=980),
    }),

    # ================================================================ à toi : un paragraphe d'essay
    dict(id="essai", chap="Your turn · an essay paragraph", fond="aube", humeur="calme",
         retenir="A paragraph: a judgement (partly) · conflict (Houthi attacks → the Cape; Hormuz threatened) · cooperation (Malacca's three neighbours; naval patrols: 668 → 375) · a conclusion that answers the question.",
         beats=[
        "{ex2}Your turn. Here is an essay question, written for this video. {!To what extent}To what extent are choke points a source of conflict rather than cooperation?",
        "{-ex2}{pa2}",
        ("P", 2.0),
        "{-pa2}{mod}Here is a model paragraph. {mod.1}Choke points are only partly a source of conflict, because the risks they concentrate also force states to cooperate. "
        "{mod.2}On the one hand, their narrowness makes them targets: since late 2023, Houthi attacks near Bab el-Mandeb have pushed ships round the Cape of Good Hope, "
        "and Iran threatens from time to time to close the Strait of Hormuz, through which about a fifth of the world's oil passes.",
        "{mod.3}On the other hand, the same dangers bring neighbours together: Malaysia, Indonesia and Singapore must cooperate to secure the Strait of Malacca "
        "against piracy, pollution and haze; and naval patrols helped piracy fall from a peak of six hundred and sixty-eight incidents in 2011 to three hundred and seventy-five in 2020. "
        "{mod.4}So choke points concentrate conflict, and for that very reason they make cooperation necessary.",
    ], vis={
        "ex2": dict(type="exo", niveau="essay", titre="To what extent are choke points a source of conflict rather than cooperation?",
                    src="Question written for this video", enonce=["One paragraph: a judgement, evidence for conflict, evidence for cooperation, a conclusion"]),
        "pa2": dict(type="pause", t="Write the paragraph: a judgement, two examples of conflict, two examples of cooperation, a conclusion.",
                    sous="Pause the video, write it on a sheet, then play on for a model."),
        "mod": dict(type="liste", titre="A model paragraph", petit=True, items=[
            "Judgement: only partly a source of conflict; their risks also force cooperation",
            "Conflict: Houthi attacks near Bab el-Mandeb (late 2023) → the Cape; Iran threatens Hormuz",
            "Cooperation: Malaysia, Indonesia, Singapore secure Malacca; patrols: 668 (2011) → 375 (2020)",
            "Conclusion: they concentrate conflict, so they make cooperation necessary"], x=130, y=140, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Recap", fond="nuit", humeur="calme", beats=[
        "{carte}Let's sum up. {carte.1}The EEZs: two hundred nautical miles of resources for the coastal state, under UNCLOS, signed in 1982; "
        "France has the second largest, ten point seven million square kilometres. "
        "{carte.2}The choke points: Suez, about twelve per cent of world trade; Malacca, at three scales; Hormuz, a fifth of the world's oil; "
        "and Bab el-Mandeb, where the Houthi attacks sent ships round the Cape. "
        "{carte.3}The high seas: free, but badly controlled. {carte.4}And sustainability: MPAs at about eleven per cent, far from thirty, "
        "and the high seas treaty, in force since January 2026.",
        ("P", 4.0),
        "{-carte}{fin}Next episode: the Arctic. As the ice melts, new routes open at the top of the world. Are they the routes of the future?",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="EEZs · CHOKE POINTS · HIGH SEAS", branches=[
            dict(t="II.1 · EEZs", items=["200 nm · UNCLOS 1982", "France: 10.7 M km²", "Jersey, May 2021: fishing access"]),
            dict(t="II.2 · Choke points", items=["Suez 12% · Malacca", "Hormuz: 1/5 of oil", "Houthis → the Cape"]),
            dict(t="II.1 · High seas", items=["no state owns them", "weak control", "the Wei-Yu 18"]),
            dict(t="II.3 · Sustainability", items=["shipping: 3% of GHG", "MPAs 8.4% → 11%", "BBNJ: in force 2026"])]),
        "fin": dict(type="mot", t="Next: the Arctic", g="Episode 4 · the route of the future?", y=270, taille=88),
    }),
]

QUIZ = [
    dict(q="How far from the shore does an exclusive economic zone extend?",
         r=["200 nautical miles", "12 nautical miles", "24 nautical miles", "350 nautical miles"], ok=0, voir="def1",
         ex="12 nm are the territorial waters; the EEZ, created by UNCLOS (1982), goes up to 200 nm."),
    dict(q="In its EEZ, what can a coastal state NOT do?",
         r=["Forbid the legal passage of a foreign ship", "Control fishing", "Control mining and oil", "Require a licence from foreign trawlers"], ok=0, voir="cl1",
         ex="An EEZ gives control over resources, not over passage."),
    dict(q="What did France threaten to do in the Jersey fishing row of May 2021?",
         r=["Cut off the island's electricity", "Close the Channel Tunnel", "Ban British ships from Calais", "Send its aircraft carrier"], ok=0, voir="jer",
         ex="95% of Jersey's electricity comes through three undersea cables from France."),
    dict(q="What share of world trade passes through the Suez Canal each year?",
         r=["About 12%", "About 50%", "About 80%", "About 3%"], ok=0, voir="suz",
         ex="1.03 billion tons of cargo in 2019, four times more than the Panama Canal."),
    dict(q="Which choke point carried the most oil in 2023?",
         r=["The Strait of Malacca", "The Strait of Hormuz", "The Suez Canal", "The Panama Canal"], ok=0, voir="ol",
         ex="Malacca 23.7 million barrels a day, Hormuz 20.9."),
    dict(q="Why did ships turn to the Cape of Good Hope from late 2023?",
         r=["Houthi attacks near Bab el-Mandeb", "The Ever Given blocked Suez", "Egypt closed the canal", "Piracy off Singapore"], ok=0, voir="bm",
         ex="Between 2023 and 2025, Suez and Bab el-Mandeb lost about half their oil, the Cape gained half as much again."),
    dict(q="Which states share the Strait of Malacca and must cooperate to secure it?",
         r=["Malaysia, Indonesia and Singapore", "China, Japan and the USA", "Thailand, Vietnam and the Philippines", "India, Sri Lanka and Yemen"], ok=0, voir="coop",
         ex="China, Japan and the USA are users of the strait, not neighbours."),
    dict(q="What does the BBNJ agreement, in force since January 2026, allow?",
         r=["Marine protected areas on the high seas, outside the EEZs", "Deep-sea mining permits", "Wider EEZs of 350 nm", "A ban on all fishing"], ok=0, voir="def9",
         ex="The high seas treaty, adopted in 2023, reached its 60 ratifications in September 2025."),
]

CREDITS = [
    "Maps: drawn for the chapter from Natural Earth data (synthesis of the theme; oil and the choke points; the maritimisation of the global economy; French maritime power).",
    "Photograph: the Ever Given in the Suez Canal, March 2021 (NASA, International Space Station; Wikimedia Commons, public domain).",
    "Photograph: ships in the Singapore Strait (Bjoertvedt, Wikimedia Commons, CC BY-SA 4.0).",
    "Photograph: the Strait of Hormuz seen from space (NASA, MODIS Land Rapid Response Team; Wikimedia Commons, public domain).",
    "Music: original. Voice: synthetic (generated locally with Qwen3-TTS).",
]
