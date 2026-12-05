"""DNL Geography · G1 « Maritime Areas and Geopolitics » — série vidéo, épisode 5 : « Claims and sea power » (parties IV.1 et IV.2).

Même chaîne que les séries d'histoire (voir h3_1.py) : outils/serie-philo/generer.py g1_5 ; sortie dans dnl/serie/.
Pas de globe animé en géographie : les cartes du thème sont des images (dnl/serie/img/g1-carte-scs-en.jpg et
g1-carte-bases-en.jpg, type tableau, travelling d'un cadrage à l'autre).
Contenu : chapitre G1 tel qu'il est publié, parties IV.1 (5 idées) et IV.2 (3 idées), vocabulaire « Conflict and power at
sea », tableau des marines (composant G2Navy). Chaque idée : une phrase, l'explication, un exemple situé, une phrase de lien.
L'essay (key issue « conflict rather than cooperation ») et le DBQ sur la carte des revendications sont écrits pour la vidéo.
Photos : Wikimedia Commons (Fiery Cross Reef, SkySat, CC BY 2.0 ; porte-avions de l'US Navy, U.S. Naval Forces Central Command/U.S. Fifth
Fleet, CC BY 2.0 ; USS Ronald Reagan à Yokosuka, Josephus37, CC BY-SA 4.0).
Plan de la série G1 : 1 A maritime world · 2 Riches of the sea · 3 EEZs, choke points and the high seas · 4 The Arctic ·
5 Claims and sea power · 6 France, a great maritime power · 7 Geography at the exam · 8 Recap.
"""

SITE = "dnl"
LANGUE = "en"
CODE = "g1-5"
NOTION = "Maritime Areas and Geopolitics"
NUM = 5
TITRE = "Claims and sea power"
SUIVANT = "Episode 6 · France, a great maritime power"
RYTHME = "vivant"
PRONONCIATION = {"Spratly": "Sprat-lee", "Hainan": "Hi-nan", "Paracel": "Para-sell", "Senkaku": "Sen-kah-koo", "Diaoyu": "Dyow-yoo",
                 "Huizhou": "Hway-joe", "Palawan": "Pa-lah-wan", "Luzon": "Loo-zon", "Sunda": "Soon-da",
                 "Malacca": "Ma-lacka", "Hormuz": "Hor-mooz", "Brunei": "Broo-nye", "Karish": "Ka-reesh", "Qana": "Ka-nah",
                 "QatarEnergy": "Ka-tar Energy", "TotalEnergies": "Total Energies", "Eni": "Eh-nee", "Sakamoto Shigeki": "Sa-ka-mo-to Shi-geh-kee",
                 "Sigonella": "See-go-nella", "Souda": "Soo-da", "Chinhae": "Chin-hey", "Sasebo": "Sa-seh-bo",
                 "Yokosuka": "Yo-koss-ka", "Djibouti": "Ji-boo-tee", "Guantanamo": "Gwan-tah-na-mo", "Okinawa": "Oh-ki-nah-wa",
                 "EEZ": "E E Z", "EEZs": "E E Zs", "UNCLOS": "Un-klos"}

CARTE_SCS = "Map: Territorial claims in the South China Sea · Natural Earth data"
CARTE_BASES = "Map: American sea power: US Navy forward deployed bases · Natural Earth data"

# tonnage des bâtiments de combat au 1er janvier 2026 (revue Flottes de combat ; Euronaval, Defense Shipbuilding 2026)
MARINES = [("USA", 3100000, "≈ 3.1 million t"), ("China", 1400000, "≈ 1.4 million t"),
           ("UK", 324185, "324,185 t"), ("France", 259801, "259,801 t")]
COUL = {"USA": "el", "China": "sa", "UK": "iv2", "France": "te"}


def barres_marines():
    """Barres verticales (droites épaisses) en millions de tonnes ; noms sous l'axe d'abord, puis les barres, chacune avec son tonnage."""
    noms = [dict(type="texte", x=i, y=-0.25, t=nom, c="iv") for i, (nom, t, e) in enumerate(MARINES, start=1)]
    barres = []
    for i, (nom, t, e) in enumerate(MARINES, start=1):
        barres.append(dict(type="droite", pts=[[i, 0.03], [i, max(0.04, t / 1e6 - 0.03)]], c=COUL.get(nom, "iv2"), ep=60, dur=0.8,
                           lbl=e, lp=[i, t / 1e6 + 0.32]))
    return noms + barres      # repères : noms {gn.1}…{gn.4}, barres {gn.5} (USA) … {gn.8} (France)


SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Opening", fond="nuit", humeur="mystere", carton=False, beats=[
        "{ph0}March 2021. In the Spratly Islands, in the South China Sea, "
        "about two hundred and twenty Chinese fishing vessels moor in military formation. "
        "They are inside the exclusive economic zone of the Philippines. And they are not ordinary fishermen: "
        "they are China's maritime militia.",
        "{-ph0}{q1}So who owns the sea? And what happens when the law says one thing… and force says another?",
        "{-q1}{plan}Today, part four of the theme: conflict at sea. {plan.1}First, the South China Sea on the map: who claims what. "
        "{plan.2}Then why this sea is worth fighting for, and how force beats law there. "
        "{plan.3}Then a border settled by agreement, between Israel and Lebanon. "
        "{plan.4}Then sea power: what it is, the bases, the ranking of the world's navies. "
        "{plan.5}And at the end, your turn: an essay paragraph and a DBQ.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph0": dict(type="tableau", img="g1-carte-scs-en", de=[1.5, .5, .45], a=[2.4, .52, .55], legende=CARTE_SCS),
        "q1": dict(type="question", t="Who owns the sea: the law, or force?"),
        "plan": dict(type="liste", titre="Episode 5 · the plan", items=[
            "The South China Sea on the map: who claims what?", "IV.1 · Every stake in one sea · force against law · a global dispute",
            "IV.1 · A border settled by agreement: Israel and Lebanon", "IV.2 · Sea power: the bases, the ranking of navies",
            "Your turn: an essay paragraph and a DBQ"], x=150, y=120, w=980),
        "titre": dict(type="titre", sur="DNL Geography · G1 · Episode 5", t="Claims and sea power",
                      sous="Geopolitical conflict in maritime zones · Part IV of the theme"),
    }),

    # ================================================================ la carte
    dict(id="carte", chap="The map: the South China Sea", fond="nuit", humeur="mystere",
         retenir="The nine-dash line: China's claim over most of the South China Sea. Disputed: the Paracel and Spratly Islands, Scarborough Shoal; in the East China Sea, the Diaoyu / Senkaku Islands (China–Japan).",
         beats=[
        "{m1}Let's start with the map. Here is the South China Sea. China to the north, with the island of Hainan. "
        "Vietnam to the west. The Philippines to the east. Malaysia, Brunei and Indonesia to the south. And Taiwan, up in the north-east.",
        "{-m1}{m2}Now follow this dashed red line. It is China's {!nine-dash line}nine-dash line, drawn here approximately. "
        "It runs down the coast of Vietnam, round the south, and back up along the Philippines. "
        "Inside it, China claims historical rights over almost the whole sea.",
        "{-m2}{m3}And inside the line, islands and reefs are disputed. {m3.1}The Paracel Islands, in the north-west. "
        "The Spratly Islands, in the south. And Scarborough Shoal, off the Philippines.",
        "{-m3}{m4}The same story further north, in the East China Sea: China and Japan dispute the Diaoyu Islands, "
        "which Japan calls the Senkaku Islands.",
        "{-m4}",
    ], vis={
        "m1": dict(type="tableau", img="g1-carte-scs-en", de=[1.45, .5, .42], a=[1.55, .5, .45], legende=CARTE_SCS),
        "m2": dict(type="tableau", img="g1-carte-scs-en", de=[1.55, .5, .45], a=[1.75, .48, .5], legende=CARTE_SCS),
        "m3": dict(type="tableau", img="g1-carte-scs-en", de=[1.75, .48, .5], a=[2.0, .52, .46], legende=CARTE_SCS),
        "m4": dict(type="tableau", img="g1-carte-scs-en", de=[2.0, .55, .35], a=[2.5, .63, .15], legende=CARTE_SCS),
    }),

    # ================================================================ IV.1, idée 1 : la ligne en neuf traits
    dict(id="ligne", chap="IV.1 · The nine-dash line", fond="nuit", humeur="tension",
         retenir="China claims almost the whole South China Sea inside its nine-dash line, against Vietnam, the Philippines, Malaysia, Brunei and Taiwan. Example: Fiery Cross Reef, an artificial island built and militarised by China.",
         beats=[
        "{def1}Idea one. In the South China Sea, China claims almost all the sea inside its nine-dash line, "
        "{def1.1}against the claims of its neighbours.",
        "{-def1}{rivaux}Look who else is there. {rivaux.1}Vietnam. {rivaux.2}The Philippines. {rivaux.3}Malaysia. "
        "{rivaux.4}Brunei. {rivaux.5}And Taiwan, which claims the same islands as China. Rival claims to the islands, over the Paracels, the Spratlys and Scarborough Shoal.",
        ("P", 0.6),
        "{-rivaux}Why does it matter so much to Beijing? Because the sea is the gateway to China. "
        "{portes}Five maritime entries lead into the South China Sea and East Asia. {portes.1}The Taiwan Strait. {portes.2}The Luzon Strait. "
        "{portes.3}The passages through the Philippines. {portes.4}The Strait of Malacca. {portes.5}And the Sunda Strait. "
        "Whoever controls this sea controls the approaches to China.",
        "{-portes}{barbie}And even maps are contested. In 2023, Vietnam banned the film Barbie, "
        "because one of its maps seemed to show the nine-dash line. {barbie.1}A map in a film… and it becomes a geopolitical stake.",
        "{-barbie}{ph1}Now the example. This is Fiery Cross Reef, in the Spratly Islands, seen from space. "
        "On this reef, China has built an artificial island, and it has militarised it. Look at the long straight strip: an airstrip, "
        "in the middle of an archipelago that its neighbours also claim.",
        "{-ph1}{lien1}This shows that China turns the nine-dash line into {!facts on the ground}facts on the ground.",
        ("P", 0.5),
        "{-lien1}",
    ], vis={
        "def1": dict(type="def", cles=["historical", "nine-dash"], terme="Key word · the nine-dash line",
                     t="China's claim, in the name of historical rights, over most of the South China Sea.",
                     etape="… against the claims of its neighbours", x=170, y=200, w=940),
        "rivaux": dict(type="liste", titre="The other claimants", items=[
            "Vietnam", "The Philippines", "Malaysia", "Brunei", "Taiwan (the same claims as China)"], x=330, y=110, w=620),
        "portes": dict(type="liste", titre="Five maritime entries into the South China Sea", cles=["approaches"], items=[
            "The Taiwan Strait", "The Luzon Strait", "The passages through the Philippines", "The Strait of Malacca",
            "The Sunda Strait"], x=200, y=110, w=880),
        "ph1": dict(type="tableau", img="g1-e5-fiery-cross", de=[1.0, .5, .5], a=[1.3, .45, .5],
                    legende="Fiery Cross Reef, Spratly Islands, 2020 · satellite image SkySat, CC BY 2.0 (Wikimedia Commons)"),
        "lien1": dict(type="note", terme="This shows that…", cles=["facts", "ground"],
                      t="China turns the nine-dash line into facts on the ground: an artificial island, militarised.",
                      etape="Fiery Cross Reef, Spratly Islands", x=170, y=200, w=940),
        "barbie": dict(type="mot", t="Vietnam bans Barbie", g="2023 · a map in the film seemed to show the nine-dash line", y=250, taille=84),
    }),

    # ================================================================ IV.1, idée 2 : tous les enjeux
    dict(id="enjeux", chap="IV.1 · Every stake in one sea", fond="aube", humeur="lumiere",
         retenir="The South China Sea: about 3.5 million km² · more than US$5 trillion of trade a year · fish, coral reefs · oil and gas · the approaches to China. Example: the Huizhou 19-6 oilfield (2025, more than 100 million tonnes of oil in place).",
         beats=[
        "Idea two. Why fight over this sea? {enj}Because it concentrates {!every maritime stake}every maritime stake at once. "
        "{enj.1}A trade route: one of the busiest in the world, between the Strait of Malacca and the ports of East Asia. "
        "{enj.2}Fish: it is an important source of fish, and it shelters some of the world's biggest coral reefs. "
        "{enj.3}Oil and gas: it lies on lucrative hydrocarbon deposits. "
        "{enj.4}And military control of the approaches to China.",
        "{-enj}{chiffre}Some figures. The sea covers about three and a half million square kilometres. "
        "{chiffre.1}And more than five trillion dollars of trade pass through the region every year.",
        "{-chiffre}{prud}Careful with that figure. Another estimate gives three point five trillion dollars, "
        "through the Strait of Malacca and across the South China Sea. {prud.1}The estimates differ according to the source, "
        "and according to what they count. In an essay, give the figure with its source.",
        "{-prud}And here is the key mechanism. {zee}{zee.1}Holding an island means claiming an EEZ around it, "
        "up to two hundred nautical miles. {zee.2}And an EEZ means the resources of the sea: its fish, its oil, its gas.",
        ("P", 0.5),
        "{-zee}{huiz}The example: the Huizhou nineteen-six oilfield, off southern China. "
        "{huiz.1}China found it in 2025: a field of more than a hundred million tonnes of oil in place, in the undisputed part of its EEZ.",
        "{-huiz}{lien2}This shows that the seabed of the region holds real wealth, "
        "{lien2.1}which makes every disputed island, and every EEZ, worth fighting for.",
    ], vis={
        "enj": dict(type="liste", titre="Four stakes in one sea", cles=["trade", "Fish", "Oil", "military"], items=[
            "Trade: one of the world's busiest routes, Malacca → the ports of East Asia",
            "Fish, and some of the world's biggest coral reefs", "Oil and gas: lucrative hydrocarbon deposits",
            "Military control of the approaches to China"], x=150, y=130, w=980),
        "chiffre": dict(type="mot", t="≈ 3.5 million km²", g="more than US$5 trillion of trade through the region each year", y=250, taille=96),
        "prud": dict(type="note", terme="Watch out", cles=["source"],
                     t="Another estimate: $3.5 trillion through the Strait of Malacca and across the South China Sea.",
                     etape="The estimates differ by source and by what they count: quote the source", x=170, y=200, w=940),
        "zee": dict(type="liste", titre="Why islands matter", cles=["island", "resources"], items=[
            "Hold an island → claim an EEZ around it (200 nautical miles)", "An EEZ → the resources of the sea: fish, oil, gas"],
            x=170, y=180, w=940),
        "huiz": dict(type="def", cles=["oilfield", "undisputed"], terme="Example · the Huizhou 19-6 oilfield",
                     t="Off southern China: an oilfield found in 2025.",
                     etape="More than 100 million tonnes of oil in place · in the undisputed part of China's EEZ", x=170, y=200, w=940),
        "lien2": dict(type="note", terme="This shows that…", cles=["wealth", "worth"],
                      t="The seabed of the region holds real wealth…",
                      etape="… so every disputed island and EEZ is worth fighting for", x=170, y=200, w=940),
    }),

    # ================================================================ IV.1, idée 3 : la force contre le droit
    dict(id="force", chap="IV.1 · Force against law", fond="guerre", humeur="tension",
         retenir="12 July 2016: the arbitral tribunal, in the case brought by the Philippines, rejects the nine-dash line; China ignores it. Example: Whitsun Reef, March 2021, about 220 militia vessels in the Philippines' EEZ.",
         beats=[
        "{arb}Idea three. In the South China Sea, China imposes the rule of force where international law has ruled against it. "
        "First, the law. {arb.1}On the twelfth of July 2016, an arbitral tribunal, in a case brought by the Philippines, "
        "rejected China's nine-dash line. That is {!arbitration}arbitration: a dispute settled by a tribunal.",
        "{-arb}Why a tribunal? Because the sea has a law. {unclos}{unclos.1}The UN Convention on the Law of the Sea, signed at Montego Bay in 1982, "
        "has guided sovereignty over waters since it came into force in 1994: it created the EEZs, bands of two hundred nautical miles from the coast. "
        "{unclos.2}And in its EEZ, a coastal state has the sole rights to all the resources of the waters and the seabed. "
        "So a line drawn on the sea is never just a line: it decides who owns the fish, the oil and the gas.",
        "{-unclos}{loi}But China ignores the ruling. {loi.d}It keeps its claims, it builds, it sends its boats. "
        "Hence the warning of The Diplomat, in 2021: {loi.1}if China is allowed to change the situation by force, "
        "the South China Sea will be governed by the rule of force, rather than the rule of law.",
        "{-loi}{m5}Now the example, back on the map. Whitsun Reef, in the Spratly Islands. "
        "In March 2021, about two hundred and twenty Chinese fishing vessels moor in military formation "
        "in the Philippines' EEZ, about a hundred and seventy-five nautical miles west of Palawan.",
        "{-m5}{mil}These boats are China's {!maritime militia}maritime militia: fishing boats used as a paramilitary force. "
        "{mil.1}The Philippines protested. But they could not remove them.",
        "{-mil}{lien3}This shows that, here, {!force decides}force, not law, decides at sea.",
        ("P", 0.5),
        "{-lien3}",
    ], vis={
        "arb": dict(type="def", cles=["tribunal", "rejected"], terme="12 July 2016 · the arbitral ruling",
                    t="An arbitral tribunal, in a case brought by the Philippines, rejects China's nine-dash line.",
                    etape="Arbitration: the settlement of a dispute by a tribunal", x=170, y=200, w=940),
        "unclos": dict(type="liste", titre="The law of the sea · UNCLOS, 1982", cles=["sovereignty", "sole"], items=[
            "Signed at Montego Bay in 1982, in force since 1994: the EEZs, 200 nautical miles from the coast",
            "In its EEZ, the coastal state has the sole rights to all the resources of the waters and the seabed"],
            x=150, y=170, w=980),
        "loi": dict(type="cols", g="The law", gq="the 2016 ruling rejects the nine-dash line", d="Force",
                    dq="China ignores the ruling: artificial islands, maritime militia", vs="≠",
                    repere="The Diplomat, 2021: the rule of force rather than the rule of law"),
        "m5": dict(type="tableau", img="g1-carte-scs-en", de=[1.3, .52, .5], a=[2.5, .55, .56], legende=CARTE_SCS),
        "mil": dict(type="def", cles=["paramilitary"], terme="Key word · maritime militia",
                    t="Fishing boats used as a paramilitary force.",
                    etape="Whitsun Reef, March 2021: ≈ 220 vessels · the Philippines protest, but cannot remove them", x=170, y=200, w=940),
        "lien3": dict(type="mot", t="Force, not law", g="This shows that force, not law, decides at sea", y=260, taille=100),
    }),

    # ================================================================ IV.1, idée 4 : un conflit devenu mondial
    dict(id="global", chap="IV.1 · A global dispute", fond="nuit", humeur="tension",
         retenir="The South China Sea is a global issue (Sakamoto Shigeki, 2021): opponents of China defend the freedom of navigation in a “Free and Open Indo-Pacific”. Example: the Quad (Japan, USA, Australia, India); the UK, France and Germany in joint exercises.",
         beats=[
        "{glo}Idea four. The South China Sea dispute has become global, {glo.1}as distant powers defend the freedom of navigation there.",
        "{-glo}{ldn}Freedom of navigation: {ldn.1}the right of all ships to sail on the high seas and through straits. "
        "{ldn.2}Remember episode three: beyond the EEZs, the high seas belong to no state. This freedom applies there, and it also applies inside the EEZs.",
        "{-ldn}A Japanese professor, Sakamoto Shigeki, wrote it in The Diplomat in 2021: the South China Sea is no longer just a regional issue. "
        "{sak}{sak.1}The countries that oppose China's actions defend the freedom of navigation, and the peaceful resolution of disputes, "
        "in what they call a Free and Open Indo-Pacific. {sak.2}And European navies join them.",
        "{-sak}{quad}The example: the {!Quad}Quad. Four powers. {quad.1}Japan. {quad.2}The United States. {quad.3}Australia. {quad.4}And India. "
        "Together, they put forward the Free and Open Indo-Pacific Strategy. "
        "{quad.5}And the United Kingdom, France and Germany have taken part in joint military exercises based on it.",
        "{-quad}{lien4}This shows that powers {!far from the region}far from the region now take part in the dispute.",
        ("P", 0.5),
        "{-lien4}",
    ], vis={
        "glo": dict(type="def", cles=["global", "freedom"], terme="Idea 4",
                    t="The South China Sea dispute has become global…",
                    etape="… as distant powers defend the freedom of navigation there", x=170, y=200, w=940),
        "ldn": dict(type="def", cles=["straits"], terme="Key word · freedom of navigation",
                    t="The right of all ships to sail on the high seas and through straits.",
                    etape="On the high seas, and also inside the EEZs (UNCLOS, article 58)", x=170, y=200, w=940),
        "sak": dict(type="liste", titre="Sakamoto Shigeki, The Diplomat, 2021", cles=["regional", "freedom", "European"], items=[
            "Opponents of China defend the freedom of navigation and the peaceful resolution of disputes",
            "A “Free and Open Indo-Pacific”: European navies join them"], x=170, y=170, w=940),
        "quad": dict(type="liste", titre="Example · the Quad", items=[
            "Japan", "The United States", "Australia", "India",
            "+ the UK, France and Germany in joint military exercises"], x=230, y=110, w=820),
        "lien4": dict(type="note", terme="This shows that…", cles=["far"],
                      t="Powers far from the region now take part in the dispute.",
                      etape="A regional quarrel → a global issue", x=170, y=200, w=940),
    }),

    # ================================================================ IV.1, idée 5 : un accord Israël-Liban
    dict(id="accord", chap="IV.1 · Settled by agreement", fond="aube", humeur="calme",
         retenir="Maritime borders can be settled by agreement. Example: Israel and Lebanon, technically at war, agree on their maritime border in 2022 (Line 23): Karish to Israel, Qana (Block 9: TotalEnergies, Eni, QatarEnergy) to Lebanon, Israel being compensated for its share.",
         beats=[
        "{acc}Idea five, and a change of tone. Maritime borders can also be {!settled by agreement}settled by agreement, "
        "{acc.1}which opens the way to the shared exploitation of resources. Even between enemies.",
        "{-acc}{mil2}How do you share a sea? {mil2.1}When two EEZs overlap, the states must agree on a boundary that gives an equitable solution: "
        "that is article seventy-four of the convention. In practice, they often start from a line halfway between the coasts, then adjust it. "
        "{mil2.2}But sharing the sea, its limits and the access to its resources, is a stake of power. It can divide even allies: "
        "think of Jersey and the fishing row of episode three. So what happens between enemies?",
        "{-mil2}The case: Israel and Lebanon, in the Mediterranean. Two countries technically at war. "
        "Their claims at sea overlapped. {lignes}{lignes.1}Lebanon had a formal claim, called Line twenty-three. "
        "{lignes.2}And a maximalist claim, Line twenty-nine. {lignes.3}Both overlapped Israel's line. "
        "{lignes.4}In 2022, they ended their long dispute: the agreement follows Line twenty-three.",
        "{-lignes}{gaz}And the gas is shared out. {gaz.g}Israel keeps full rights over the Karish gas field. "
        "{gaz.d}Lebanon keeps Qana, in its Block nine, licensed to TotalEnergies, Eni and QatarEnergy; "
        "Israel is compensated for its share of the field. "
        "The agreement opens the door to offshore energy exploration.",
        "{-gaz}{lien5}This shows that delimiting the sea can let even enemies exploit its resources.",
        ("P", 0.6),
        "{-lien5}{bilan1}So, part four point one in one sentence: {bilan1.1}the same stakes, routes, fish, oil and gas, "
        "can bring states to force, as in the South China Sea… {bilan1.2}or to agreement, as between Israel and Lebanon.",
    ], vis={
        "acc": dict(type="def", cles=["agreement", "shared"], terme="Idea 5",
                    t="Maritime borders can also be settled by agreement…",
                    etape="… which opens the way to the shared exploitation of resources", x=170, y=200, w=940),
        "mil2": dict(type="liste", titre="Sharing a sea", cles=["equitable", "allies"], items=[
            "Overlapping EEZs: a boundary to negotiate, often near the halfway line (UNCLOS, article 74)",
            "Sharing the sea, its limits and access to its resources: a stake of power, even between allies"], x=150, y=170, w=980),
        "lignes": dict(type="liste", titre="Israel and Lebanon · the Mediterranean", items=[
            "Lebanon's formal claim: Line 23", "Lebanon's maximalist claim: Line 29", "Both overlap Israel's line",
            "2022: the agreement follows Line 23"], x=170, y=150, w=940),
        "gaz": dict(type="cols", g="Israel", gq="full rights over the Karish gas field", d="Lebanon",
                    dq="Qana, in its Block 9 (TotalEnergies, Eni, QatarEnergy); Israel compensated for its share", vs="+"),
        "lien5": dict(type="note", terme="This shows that…", cles=["enemies", "resources"],
                      t="Delimiting the sea can let even enemies exploit its resources.",
                      etape="Two countries technically at war, one maritime border", x=170, y=200, w=940),
        "bilan1": dict(type="cols", g="Force", gq="the South China Sea: islands, militia, a ruling ignored",
                       d="Agreement", dq="Israel and Lebanon: a border, shared gas fields", vs="or"),
    }),

    # ================================================================ IV.2, idée 1 : la puissance navale
    dict(id="seapower", chap="IV.2 · What is sea power?", fond="nuit", humeur="lumiere",
         retenir="Sea power: the capacity to use the seas, to protect oneself and to destroy the enemy's fleet; carriers and submarines are its core. US Navy: 340,000 active personnel, $244 billion (2023), 11 carriers, 66 submarines, 73 destroyers.",
         beats=[
        "{sp}Part four point two: sea power. Idea one, the definition. {!Sea power}Sea power is the capacity to use the seas "
        "for various purposes, including protection from enemy attack, {sp.1}and the capacity to destroy the enemy's fleet, "
        "commercial and military.",
        "{-sp}{plus}Two more things. {plus.1}Sea power also allows a state to bombard land objectives from the sea. "
        "{plus.2}And aircraft carriers and submarines have increased its strategic importance.",
        "{-plus}Take the strongest navy in the world. {usn}{usn.1}The US Navy alone has three hundred and forty thousand active personnel. "
        "{usn.2}And in 2023, the base budget of the Navy and the Marines was two hundred and forty-four billion dollars, "
        "according to the Council on Foreign Relations.",
        "{-usn}{ph2}The example: the fleet of the US Navy. Here is one of its aircraft carriers, at sea. "
        "A floating airfield, able to sail on every ocean, and to strike land targets far from American coasts.",
        "{-ph2}{flotte}How many? {flotte.1}Eleven aircraft carriers. {flotte.2}Sixty-six submarines. {flotte.3}Seventy-three destroyers. "
        "Eleven, sixty-six, seventy-three: remember these numbers.",
        "{-flotte}{lien6}This shows that carriers and submarines are the core of sea power.",
        ("P", 0.5),
        "{-lien6}",
    ], vis={
        "sp": dict(type="def", cles=["capacity", "protection", "destroy"], terme="Key term · sea power",
                   t="The capacity to use the seas for various purposes, including protection from enemy attack…",
                   etape="… and the capacity to destroy the enemy's fleet, commercial and military", x=170, y=200, w=940),
        "plus": dict(type="liste", titre="Sea power also means…", cles=["bombard", "carriers"], items=[
            "Bombarding land objectives from the sea", "Aircraft carriers and submarines: a greater strategic importance"],
            x=170, y=180, w=940),
        "usn": dict(type="liste", titre="The US Navy", items=[
            "340,000 active personnel", "$244 billion: base budget of the Navy and Marines, 2023 (Council on Foreign Relations)"],
            x=170, y=180, w=940),
        "ph2": dict(type="tableau", img="g1-e5-carrier", de=[1.0, .5, .5], a=[1.25, .4, .5],
                    legende="An aircraft carrier of the US Navy at sea, beside a supply ship · U.S. Naval Forces Central Command/U.S. Fifth Fleet, CC BY 2.0 (Wikimedia Commons)"),
        "flotte": dict(type="liste", titre="Example · the fleet of the US Navy", items=[
            "11 aircraft carriers", "66 submarines", "73 destroyers"], x=330, y=150, w=620),
        "lien6": dict(type="note", terme="This shows that…", cles=["carriers", "submarines", "core"],
                      t="Carriers and submarines are the core of sea power.",
                      etape="They sail on every ocean and strike land targets far away", x=170, y=200, w=940),
    }),

    # ================================================================ IV.2, idée 2 : la puissance maritime et ses bases
    dict(id="bases", chap="IV.2 · Bases and influence", fond="nuit", humeur="lumiere",
         retenir="Maritime power (key term): a state able to control its coast and to exert influence on near and far countries. Command of the sea. Example: the US base in Bahrain, near the Strait of Hormuz; also Guam, facing China.",
         beats=[
        "{mp}Idea two. A maritime power controls its coasts and projects its influence far away, thanks to overseas bases. "
        "Here is the key term, word for word: {mp.1}a {!maritime power}maritime power is able to control its coast, "
        "and to exert influence upon both nearby and far countries.",
        "{-mp}{cos}Two more words to use in an essay. {cos.1}When a navy is so strong that its rivals cannot attack it directly, "
        "it has {!command of the sea}command of the sea. "
        "{cos.2}And sending forces far away, with carriers and overseas bases, is called power projection.",
        "{-cos}{b1}Overseas bases let a navy be present on every ocean. Look at the US Navy's forward deployed bases: they ring the world. "
        "{-b1}{b2}Around the Mediterranean: Rota, in Spain. Naples and Sigonella, in Italy. Souda Bay, in Greece.",
        "{-b2}{b3}Around the Indian Ocean: Bahrain. Djibouti. Diego Garcia. And Singapore.",
        "{-b3}{b4}In the Pacific: Guam. Okinawa, Sasebo and Yokosuka, in Japan. Chinhae, in South Korea. "
        "{-b4}{b5}And closer to home: Pearl Harbor, and Guantanamo Bay.",
        "{-b5}{ph3}Here is one of them: Yokosuka, in Japan, with an American aircraft carrier in port.",
        "{-ph3}{bah}The example: Bahrain, in the Persian Gulf. {bah.1}The US Navy keeps a forward deployed base there, "
        "close to the Strait of Hormuz, {bah.2}and thousands of kilometres from American coasts.",
        "{-bah}{lien7}This shows that overseas bases let a maritime power exert influence on far countries. "
        "{lien7.1}Also: Guam, a US Navy base in the western Pacific, facing China.",
        ("P", 0.5),
        "{-lien7}",
    ], vis={
        "mp": dict(type="def", cles=["coast", "influence"], terme="Key term · maritime power",
                   t="A maritime power is able to control its coast…",
                   etape="… and to exert influence upon both nearby and far countries", x=170, y=200, w=940),
        "cos": dict(type="liste", titre="Two words to use", cles=["command", "projection"], items=[
            "Command of the sea: a navy so strong that its rivals cannot attack it directly",
            "Power projection: sending forces far away (carriers, overseas bases)"], x=150, y=170, w=980),
        "b1": dict(type="tableau", img="g1-carte-bases-en", de=[1.15, .5, .42], a=[1.25, .5, .42], legende=CARTE_BASES),
        "b2": dict(type="tableau", img="g1-carte-bases-en", de=[1.6, .5, .32], a=[3.0, .49, .25], legende=CARTE_BASES),
        "b3": dict(type="tableau", img="g1-carte-bases-en", de=[2.6, .58, .32], a=[2.0, .66, .42], legende=CARTE_BASES),
        "b4": dict(type="tableau", img="g1-carte-bases-en", de=[2.0, .74, .38], a=[2.4, .81, .32], legende=CARTE_BASES),
        "b5": dict(type="tableau", img="g1-carte-bases-en", de=[1.7, .3, .36], a=[2.2, .17, .34], legende=CARTE_BASES),
        "ph3": dict(type="tableau", img="g1-e5-yokosuka", de=[1.0, .5, .5], a=[1.2, .45, .55],
                    legende="USS Ronald Reagan in port at Yokosuka, Japan · Josephus37, CC BY-SA 4.0 (Wikimedia Commons)"),
        "bah": dict(type="def", cles=["Hormuz", "thousands"], terme="Example · Bahrain, in the Persian Gulf",
                    t="A forward deployed base of the US Navy, close to the Strait of Hormuz…",
                    etape="… thousands of kilometres from American coasts", x=170, y=200, w=940),
        "lien7": dict(type="note", terme="This shows that…", cles=["influence", "far"],
                      t="Overseas bases let a maritime power exert influence on far countries.",
                      etape="Also: Guam, a US Navy base in the western Pacific, facing China", x=170, y=200, w=940),
    }),

    # ================================================================ IV.2, idée 3 : la hiérarchie des marines
    dict(id="hierarchie", chap="IV.2 · The ranking of navies", fond="aube", humeur="tension",
         retenir="Warships by tonnage, 1 January 2026: USA ≈ 3.1 million t · China ≈ 1.4 million t, now 2nd, and 1st by number of ships · UK 324,185 t · France 259,801 t, 2nd in Europe. The US Navy still weighs more than twice China's navy.",
         beats=[
        "{gn}Idea three. The hierarchy of navies is dominated by the United States, but China's sea power is rising fast. "
        "Here are four navies, by the tonnage of their warships, on the first of January 2026. {gn.1}{gn.2}{gn.3}{gn.4}{gn.5}The United States: about three point one million tonnes. "
        "Far ahead of everyone.",
        "{gn.6}Then China: about one point four million tonnes. It is now the second navy in the world by tonnage, "
        "and the first by number of ships: more than three hundred and seventy, against about two hundred and ninety for the United States. "
        "{gn.7}Further down, the United Kingdom: three hundred and twenty-four thousand, one hundred and eighty-five tonnes. "
        "{gn.8}And France: two hundred and fifty-nine thousand, eight hundred and one tonnes, the second navy in Europe, behind the Royal Navy. "
        "Keep that one for the next episode.",
        "So the ranking is very unequal: the United States far ahead, China now second and growing fast, then Russia, "
        "then Japan, the United Kingdom, France and India.",
        "{-gn}{chine}But one line is moving fast. China's sea power is growing, {chine.1}with its navy and its artificial islands, "
        "and it challenges American command of the seas of East Asia.",
        "{-chine}The example brings us back to the South China Sea. {cmp}There, China, now the second navy in the world by tonnage, "
        "backs its artificial islands with a fast-growing fleet. "
        "{cmp.d}But the US Navy still weighs more than twice as much.",
        "{-cmp}{lien8}This shows that China challenges American command of the sea in its own region, {!without matching it}without matching it.",
        ("P", 0.6),
        "{-lien8}",
    ], vis={
        "gn": dict(type="graphe", titre="Warship tonnage, 1 January 2026 (Flottes de combat; Euronaval)", x=140, y=120, w=1000, h=540,
                   marges=[96, 26, 40, 74],
                   ax=dict(x=[0.4, 4.6], y=[0, 4.0], gx=[], gy=[1, 2, 3], lx="", ly="million tonnes"),
                   el=barres_marines()),
        "chine": dict(type="def", cles=["growing", "artificial", "command"], terme="Watch this line",
                      t="China's sea power is growing fast…",
                      etape="… with its navy and its artificial islands: it challenges American command of the seas of East Asia", x=170, y=200, w=940),
        "cmp": dict(type="cols", g="China", gq="2nd navy by tonnage · ≈ 1.4 million t · 1st by number of ships (370+) · a fast-growing fleet",
                    d="USA", dq="1st navy · ≈ 3.1 million t · more than twice China's tonnage", vs="vs"),
        "lien8": dict(type="note", terme="This shows that…", cles=["challenges", "matching"],
                      t="China challenges American command of the sea in its own region…",
                      etape="… without matching it", x=170, y=200, w=940),
    }),

    # ================================================================ à toi : un paragraphe d'essay
    dict(id="essai", chap="Your turn · an essay paragraph", fond="aube", humeur="calme",
         retenir="A paragraph: a judgement (largely) · the South China Sea: stakes, nine-dash line, Fiery Cross Reef, the 2016 ruling ignored, 220 militia vessels, the Quad · nuance: Israel–Lebanon, 2022 · an assessment.",
         beats=[
        "{ex1}Your turn. Here is an essay question on this part of the theme. "
        "{!How far do you agree}How far do you agree that the geostrategic importance of maritime areas is a source of international conflict, "
        "rather than cooperation?",
        "{-ex1}{pa1}Write one paragraph only: a judgement, three precise pieces of evidence from the South China Sea, "
        "a nuance with a counter-example, and a closing assessment.",
        "{-pa1}",
        ("P", 2.0),
        "Here is a model paragraph, written for this video. {mod1}{mod1.1}The geostrategic importance of maritime areas is largely a source of conflict "
        "where their stakes overlap, as in the South China Sea. {mod1.2}This sea concentrates every stake: a trade route of more than five trillion dollars "
        "a year, fish, oil and gas, and the approaches to China. So China claims almost all of it inside its nine-dash line, "
        "and it has built and militarised an artificial island on Fiery Cross Reef. {mod1.3}It ignored the arbitral ruling of the twelfth of July 2016, "
        "and in March 2021, about two hundred and twenty militia vessels moored in the Philippines' EEZ. The dispute has even become global, "
        "with the Quad defending the freedom of navigation. {mod1.4}Yet the same stakes can lead to cooperation: in 2022, Israel and Lebanon, "
        "technically at war, agreed on their maritime border and shared out the Karish and Qana gas fields. "
        "{mod1.5}So maritime areas breed conflict where force replaces law, but law and agreements can turn the same stakes into cooperation.",
    ], vis={
        "ex1": dict(type="exo", niveau="essay",
                    titre="How far do you agree that the geostrategic importance of maritime areas is a source of international conflict, rather than cooperation?",
                    src="Key issue of the theme", enonce=["One paragraph: judgement · evidence · nuance · assessment"]),
        "pa1": dict(type="pause", t="Write one paragraph: a judgement, three pieces of evidence from the South China Sea, a counter-example, an assessment.",
                    sous="Pause the video, write it on a sheet, then play on for a model."),
        "mod1": dict(type="liste", titre="A model paragraph, written for this video", petit=True, cles=["largely", "cooperation"], items=[
            "Judgement: largely a source of conflict where the stakes overlap",
            "Stakes: >US$5 trillion of trade a year, fish, oil and gas → the nine-dash line, Fiery Cross Reef",
            "Force: the 2016 ruling ignored · 220 militia vessels (March 2021) · the Quad: a global dispute",
            "Nuance: Israel–Lebanon, 2022: a border agreed, Karish and Qana shared",
            "Assessment: conflict where force replaces law; cooperation where law and agreements prevail"],
            x=130, y=110, w=1020),
    }),

    # ================================================================ à toi : un DBQ a) sur la carte
    dict(id="dbq", chap="Your turn · a DBQ on the map", fond="nuit", humeur="tension",
         retenir="DBQ a): judgement in the first line · the map in one sentence · strengths (the extent of the claim, the disputed islands, facts on the ground) · limits (approximate line, no figures, no law, no distant powers).",
         beats=[
        "{doc}Now a DBQ, part a). The document is the map you saw at the start: territorial claims in the South China Sea. "
        "Look at it one more time.",
        "{-doc}{ex2}The question: {!How useful}how useful is this map for understanding the tensions in the South China Sea?",
        "{-ex2}{str}Remember the structure. {str.1}First line: the judgement, largely, significantly, partly or slightly useful. "
        "{str.2}Then the document in one sentence. {str.3}A paragraph of strengths, several arguments. {str.4}A paragraph of limits, several arguments.",
        "{-str}{pa2}",
        ("P", 2.0),
        "{-pa2}{rep}A model answer. {rep.1}This map is significantly useful for understanding the tensions in the South China Sea. "
        "{rep.2}It shows the territorial claims in this sea: China's nine-dash line, the disputed archipelagos and reefs, "
        "an artificial island, and the Chinese militia of March 2021.",
        "{rep.3}Its strengths. It shows the extent of China's claim, which runs close to the coasts of Vietnam, Malaysia and the Philippines. "
        "It locates the disputed islands: the Paracels, the Spratlys, Scarborough Shoal, and the Senkaku in the East China Sea. "
        "And it shows facts on the ground: Fiery Cross Reef, militarised, and the two hundred and twenty vessels in the Philippines' EEZ.",
        "{rep.4}Its limits. The line is only approximate. There are no figures on the stakes: nothing on the five trillion dollars of trade, "
        "the fish, the oil and gas. It does not show the law, the ruling of 2016. And it does not show the distant powers, "
        "such as the Quad. Useful to locate the conflict, less useful to explain it.",
    ], vis={
        "doc": dict(type="tableau", img="g1-carte-scs-en", de=[1.45, .5, .42], a=[1.55, .5, .45], legende=CARTE_SCS),
        "ex2": dict(type="exo", niveau="dbq", titre="How useful is this map for understanding the tensions in the South China Sea?",
                    src="Question written for this video", enonce=["Part a) of a DBQ"],
                    donnees=["Map: territorial claims in the South China Sea: the nine-dash line (approx.), disputed archipelagos and reefs, an artificial island militarised by China, Chinese militia in the Philippines' EEZ (March 2021)"]),
        "str": dict(type="liste", titre="DBQ a): the structure", cles=["judgement", "sentence", "strengths", "limits"], items=[
            "First line: the judgement (largely / significantly / partly / slightly useful)", "The document in one sentence",
            "A paragraph of strengths, several arguments", "A paragraph of limits, several arguments"], x=150, y=130, w=980),
        "pa2": dict(type="pause", t="Write the first line, the sentence that presents the map, then the strengths and the limits.",
                    sous="Pause the video, write your answer, then play on for a model."),
        "rep": dict(type="liste", titre="A model answer", petit=True, items=[
            "Significantly useful for understanding the tensions in the South China Sea",
            "A map of the claims: nine-dash line, disputed islands, an artificial island, the militia (2021)",
            "Strengths: the extent of the claim · the disputed islands located · facts on the ground",
            "Limits: an approximate line · no figures on the stakes · no 2016 ruling · no distant powers"], x=130, y=120, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Recap", fond="nuit", humeur="calme", beats=[
        "{carte}Let's sum up. {carte.1}The claims: China's nine-dash line against Vietnam, the Philippines, Malaysia, Brunei and Taiwan, "
        "and Fiery Cross Reef turned into a military island. "
        "{carte.2}The stakes: a route of more than five trillion dollars a year, fish, oil and gas, the approaches to China. "
        "{carte.3}Force against law: the 2016 ruling ignored, the two hundred and twenty militia vessels of 2021, a dispute gone global with the Quad… "
        "but an agreement between Israel and Lebanon in 2022. "
        "{carte.4}And sea power: the US Navy and its bases far ahead, about three point one million tonnes, and China, now second, rising behind.",
        ("P", 4.0),
        "{-carte}{fin}Next episode: France, a great maritime power. The second largest EEZ in the world… and a fear of decline.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="CONFLICT AT SEA", branches=[
            dict(t="IV.1 · The claims", items=["the nine-dash line", "Paracels · Spratlys · Scarborough", "Fiery Cross Reef"]),
            dict(t="The stakes", items=["> US$5 trillion of trade a year", "fish · oil and gas", "Huizhou 19-6 (2025)"]),
            dict(t="Force or agreement", items=["12 July 2016 ruling ignored", "220 militia vessels (2021) · the Quad", "Israel–Lebanon, 2022"]),
            dict(t="IV.2 · Sea power", items=["11 carriers · bases: Bahrain, Guam", "USA ≈ 3.1 million t", "China 2nd, rising"])]),
        "fin": dict(type="mot", t="Next: France at sea", g="Episode 6 · France, a great maritime power", y=270, taille=72),
    }),
]

QUIZ = [
    dict(q="What is China's “nine-dash line”?",
         r=["China's claim over most of the South China Sea", "The limit of China's territorial waters set by the law of the sea",
            "A shipping route between Malacca and Shanghai", "The maritime border agreed between China and Vietnam"], ok=0, voir="def1",
         ex="China claims historical rights over most of the South China Sea inside this line, against the claims of its neighbours."),
    dict(q="What has China built on Fiery Cross Reef, in the Spratly Islands?",
         r=["An artificial island, militarised", "A container port", "An oil platform", "A marine protected area"], ok=0, voir="ph1",
         ex="China turns the nine-dash line into facts on the ground."),
    dict(q="What happened on 12 July 2016?",
         r=["An arbitral tribunal, in a case brought by the Philippines, rejected the nine-dash line",
            "China and the Philippines signed a maritime border agreement",
            "Vietnam banned the film Barbie", "The Quad was founded"], ok=0, voir="arb",
         ex="International law ruled against China, but China ignores the ruling."),
    dict(q="In March 2021, about how many Chinese militia vessels moored in the Philippines' EEZ, at Whitsun Reef?",
         r=["About 220", "About 22", "About 2,200", "About 75"], ok=0, voir="m5",
         ex="About 220 vessels, in military formation, about 175 nautical miles west of Palawan: the Philippines could not remove them."),
    dict(q="Which four powers make up the Quad?",
         r=["Japan, the United States, Australia and India", "The UK, France, Germany and the United States",
            "China, Russia, India and Brazil", "Japan, South Korea, Taiwan and the Philippines"], ok=0, voir="quad",
         ex="They put forward the Free and Open Indo-Pacific Strategy; the UK, France and Germany have joined exercises based on it."),
    dict(q="What did the 2022 Israel–Lebanon agreement show?",
         r=["Delimiting the sea can let even enemies exploit its resources", "Arbitration always fails at sea",
            "Israel gave up the Karish gas field", "Lebanon's maximalist Line 29 was accepted"], ok=0, voir="lien5",
         ex="The agreement follows Line 23: Karish to Israel, Qana (Block 9) to Lebanon."),
    dict(q="According to the key term, a maritime power is…",
         r=["a state able to control its coast and to exert influence on nearby and far countries",
            "a state with the largest merchant fleet", "a state with no land border", "a state that owns a choke point"], ok=0, voir="mp",
         ex="Overseas bases, such as Bahrain near Hormuz, let it exert influence far away."),
    dict(q="Roughly how many times heavier is the US Navy than China's navy, by tonnage?",
         r=["More than twice", "Almost five times", "Ten times", "They are about equal"], ok=0, voir="cmp",
         ex="About 3.1 million tonnes against 1.4 million (1 January 2026): China is now second, and first by number of ships, but it does not match the US Navy."),
]

CREDITS = [
    "Maps: “Territorial claims in the South China Sea” and “American sea power: US Navy forward deployed bases”, drawn from Natural Earth data (public domain); nine-dash line approximate.",
    "Photos (Wikimedia Commons): Fiery Cross Reef, 2020, SkySat, CC BY 2.0 · a US Navy aircraft carrier at sea, U.S. Naval Forces Central Command/U.S. Fifth Fleet, CC BY 2.0 · USS Ronald Reagan at Yokosuka, Josephus37, CC BY-SA 4.0.",
    "Warship tonnages on 1 January 2026: Flottes de combat; Euronaval, Defense Shipbuilding 2026. US Navy personnel and budget: Council on Foreign Relations. Essay and DBQ model answers written for this video.",
    "Music: original. Voice: synthetic.",
]
