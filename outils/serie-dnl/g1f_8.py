"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 8 : « Récap ».

Traduction et adaptation de g1_8.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md :
mêmes scènes, mêmes visuels, mêmes repères ; cartes en français (dnl/serie/img/g1-carte-*-fr.jpg).
Contenu : tout le thème en une douzaine de minutes : les cinq parties et leurs chiffres clés, les six notions clés et leurs
définitions, les lieux à connaître, une frise de dix dates, une carte mentale et un quiz final.
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-8"
NOTION = "Les espaces maritimes"
NUM = 8
TITRE = "Récap"
SUIVANT = ""
RYTHME = "vivant"
PRONONCIATION = {"Yangshan": "Yang-chane", "Chancay": "Tchann-kaï", "Xi Jinping": "Si Djinn-ping",
                 "Bab el-Mandeb": "Bab èl-Mann-dèb", "Houthis": "Houtis", "Ormuz": "Or-mouze", "COSCO": "Cosco",
                 "Spratleys": "Spra-tlè", "Fiery Cross": "Faï-ri Croce", "Montego Bay": "Monn-té-go Bé",
                 "Ever Given": "Évère Guiv-n", "Maersk": "Mèrsk", "MSC": "èm-èss-cé", "BBNJ": "bé-bé-ène-ji",
                 "COP15": "cop quinze", "CO2": "cé-o-deux", "Karish": "Ka-riche", "Qana": "Ka-na", "Nasser": "Nassère",
                 "Ki-moon": "Ki-moune", "Deepwater Horizon": "Dip-ouâteur Horaïzonne", "Jersey": "Jèr-zè",
                 "Quad": "Kouad", "US Navy": "Iou-èss Né-vi", "Guam": "Gouame", "EVP": "é-vé-pé", "ZEE": "zé-eu-eu",
                 "PIB": "pé-i-bé", "SNLE": "èss-ène-èl-eu", "CMA CGM": "cé-èm-a cé-gé-èm",
                 "Northern Range": "Norzeurn Rèïndj", "Marseille-Fos": "Marseille-Fosse"}

CARTE_ROUTES = "Carte : la maritimisation de l'économie mondiale · données Natural Earth"
CARTE_CHOKE = "Carte : le pétrole et les points de passage stratégiques · données Natural Earth"
CARTE_ARCTIC = "Carte : les routes maritimes de l'Arctique · données Natural Earth"
CARTE_SCS = "Carte : revendications territoriales en mer de Chine méridionale · données Natural Earth"
CARTE_BASES = "Carte : la puissance navale américaine, les bases avancées de l'US Navy · données Natural Earth"
CARTE_MONDE = "Carte : la France, une grande puissance maritime · données Natural Earth"
CARTE_METRO = "Carte : ports, bases navales et chantiers de la France métropolitaine · données Natural Earth"
CARTE_SYNTH = "Carte : les espaces maritimes dans la mondialisation (synthèse du thème) · données Natural Earth"

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="aube", humeur="lumiere", carton=False, beats=[
        "{q1}Tout le thème, en une douzaine de minutes. Prêt ?",
        "{-q1}{plan}Voici le plan. {plan.1}Les cinq parties, une par une, avec leurs chiffres clés et leurs cartes. "
        "{plan.2}Puis dix dates. {plan.3}Les six notions clés, avec leurs définitions. {plan.4}Les lieux à connaître. "
        "{plan.5}Et un quiz final, pour vérifier que tout est bien en place.",
        "{-plan}{titre}",
        ("P", 1.5),
    ], vis={
        "q1": dict(type="question", t="Tout le thème, en douze minutes."),
        "plan": dict(type="liste", titre="Le récap", items=[
            "Les cinq parties · chiffres clés · cartes", "Dix dates", "Six notions clés", "Les lieux à connaître", "Un quiz final"],
            x=250, y=130, w=780),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 8", t="Récap",
                      sous="Les espaces maritimes · tout le thème"),
    }),

    # ================================================================ introduction
    dict(id="intro", chap="La grande idée", fond="aube", humeur="calme",
         retenir="La mondialisation : l'interconnexion croissante des personnes, des entreprises et des États à l'échelle du monde, qui les met aussi en concurrence. La mer en transporte l'essentiel… et les États rivalisent pour la contrôler.",
         beats=[
        "{gl}Une notion clé ouvre le thème. {!La mondialisation}La mondialisation. L'interconnexion croissante des personnes, des entreprises et des États à l'échelle du monde… "
        "un lien qui les met aussi en concurrence.",
        "{-gl}{c_ban}Et c'est la mer qui en transporte l'essentiel. En septembre 2016, le secrétaire général des Nations unies, Ban Ki-moon, l'a dit ainsi :",
        ("C", "Le transport maritime est l'épine dorsale du commerce mondial et de l'économie mondiale.", "c_ban"),
        ("P", 1.0),
        "{-c_ban}{deux}Les mers sont donc deux choses à la fois. {deux.g}Une autoroute, l'autoroute de la mondialisation. "
        "{deux.d}Et un enjeu géopolitique, que les États se disputent.",
    ], vis={
        "gl": dict(type="def", terme="La mondialisation", cles=["interconnexion", "concurrence"],
                   t="L'interconnexion croissante des personnes, des entreprises et des États à l'échelle du monde, qui les met aussi en concurrence.",
                   etape="Notion clé · l'introduction du thème", x=170, y=170, w=940),
        "c_ban": dict(type="cit", a="Ban Ki-moon", o="Secrétaire général de l'ONU, 29 septembre 2016 (traduction)", x=170, y=200, w=940),
        "deux": dict(type="cols", g="Une autoroute", gq="la mer transporte l'essentiel du commerce mondial", d="Un enjeu", dq="les États se disputent son contrôle",
                     vs="+"),
    }),

    # ================================================================ partie I
    dict(id="p1", chap="I. La maritimisation de l'économie mondiale", fond="nuit", humeur="lumiere",
         retenir="80 % du commerce mondial en volume passe par la mer · la conteneurisation · des navires de 24 000 EVP · quatre armateurs géants · Shanghai, 50 millions d'EVP en 2024 · Chancay, au Pérou · 30 % du pétrole et du gaz en mer · les câbles d'Internet.",
         beats=[
        "{cr}Première partie : la maritimisation de l'économie mondiale. Regarde la carte. Trois pôles, l'Amérique du Nord, l'Asie de l'Est, l'Europe de l'Ouest, "
        "et les grandes routes qui les relient, par Suez, Malacca et Panama.",
        "{-cr}{f1}Les chiffres clés. {f1.1}Quatre-vingts pour cent du commerce mondial, en volume, voyagent par la mer, parce que rien d'autre ne peut transporter de telles charges aussi loin. "
        "{f1.2}La conteneurisation : une même boîte standard, de vingt pieds de long, pour le navire, le camion et le train. "
        "{f1.3}Les navires ne cessent de grandir : le CMA CGM Notre Dame, en 2026, transporte vingt-quatre mille EVP, et il mesure trois cent quatre-vingt-dix-neuf mètres. "
        "{f1.4}Quatre armateurs dominent le transport par conteneurs : MSC, Maersk, CMA CGM et COSCO. "
        "{f1.5}Et les grands ports sont désormais chinois. En 2024, Shanghai est devenu le premier port du monde à traiter cinquante millions d'EVP en un an.",
        "{-f1}{cz}Deux idées encore. {cz.1}Les ports gagnent le large pour les navires géants : Shanghai est passé du centre-ville aux îles de Yangshan. "
        "{cz.2}Et les États tracent de nouvelles routes. Chancay, au Pérou : détenu à soixante pour cent par l'entreprise chinoise COSCO, "
        "inauguré en novembre 2024 en présence de Xi Jinping. Cela montre que la Chine dessine de nouvelles routes pour sécuriser ses approvisionnements.",
        "{-cz}{res}La mer est aussi un réservoir. {res.1}Environ trente pour cent du pétrole et du gaz du monde viennent de gisements en mer, "
        "dans des eaux toujours plus profondes et plus risquées, comme l'a montré Deepwater Horizon en 2010. "
        "{res.2}Le poisson : en 2022, la Chine a produit quatre-vingt-huit virgule six millions de tonnes de poissons, de fruits de mer et d'algues, dont soixante-quinze virgule quatre issues de l'aquaculture. "
        "{res.3}Et Internet lui-même repose sur le fond des mers, dans des câbles sous-marins.",
        ("P", 1.0),
    ], vis={
        "cr": dict(type="tableau", img="g1-carte-routes-fr", de=[1.3, .5, .41], a=[1.4, .52, .41], legende=CARTE_ROUTES),
        "f1": dict(type="liste", titre="Partie I · les chiffres clés", items=[
            "80 % du commerce mondial en volume passe par la mer", "La conteneurisation : une boîte de 20 pieds pour le navire, le camion et le train",
            "CMA CGM Notre Dame (2026) : 24 000 EVP, 399 m", "Quatre géants : MSC, Maersk, CMA CGM, COSCO",
            "Shanghai : 50 millions d'EVP en 2024, une première mondiale"], x=130, y=100, w=1020),
        "cz": dict(type="liste", titre="Les ports et les États", items=[
            "Les ports gagnent le large : Shanghai → les îles de Yangshan",
            "Chancay, Pérou : 60 % COSCO, novembre 2024 · la Chine dessine ses routes"], x=130, y=140, w=1020),
        "res": dict(type="liste", titre="Un réservoir et un réseau", items=[
            "≈ 30 % du pétrole et du gaz du monde en mer · Deepwater Horizon (2010)",
            "Poissons, fruits de mer et algues : la Chine, 88,6 Mt en 2022, dont 75,4 Mt d'aquaculture",
            "Les câbles sous-marins portent l'Internet mondial"], x=130, y=130, w=1020),
    }),

    # ================================================================ partie II
    dict(id="p2", chap="II. L'importance géostratégique des espaces maritimes", fond="nuit", humeur="tension",
         retenir="ZEE : 200 milles marins, convention des Nations unies sur le droit de la mer, Montego Bay, 1982 · Jersey, mai 2021 · Ever Given, 23 mars 2021, six jours · Suez ≈ 12 % du commerce mondial · Malacca 23,7, Ormuz 20,9 millions de barils par jour (2023) · Houthis, fin 2023 · pic de la piraterie, 668 actes en 2011 · 30 % de l'océan protégé d'ici 2030 · BBNJ, 2023.",
         beats=[
        "{eez}Deuxième partie : pourquoi les mers sont devenues stratégiques. D'abord, la {!ZEE}ZEE. Une bande de deux cents milles marins à partir des côtes, où l'État côtier contrôle les ressources. "
        "Elle vient de la convention des Nations unies sur le droit de la mer, signée à Montego Bay, en 1982.",
        "{-eez}{zz}Au-delà, la haute mer, qui n'appartient à aucun État. Là où deux ZEE se chevauchent, les États doivent s'entendre sur une limite, souvent à partir d'une ligne à mi-distance des côtes. "
        "Et le partage de la mer peut provoquer des querelles. Jersey, mai 2021 : dans la querelle des licences de pêche d'après le Brexit, la France a menacé de couper l'électricité de l'île. Cela montre que le partage de la mer peut diviser même des alliés.",
        "{-zz}{cm}Ensuite, les points de passage stratégiques. Des passages étroits et très fréquentés sur les grandes routes maritimes, détroits naturels ou canaux creusés par l'homme. Qu'on en ferme un, et le commerce mondial en souffre.",
        "{-cm}{f2}Les chiffres. {f2.1}Le canal de Suez voit passer environ douze pour cent du commerce mondial. "
        "{f2.2}Le vingt-trois mars 2021, l'Ever Given l'a bloqué pendant six jours. "
        "{f2.3}Malacca : environ trois kilomètres de large en son point le plus étroit, et environ soixante pour cent de tout le pétrole importé par la Chine. "
        "{f2.4}Le pétrole en 2023 : vingt-trois virgule sept millions de barils par jour par Malacca, vingt virgule neuf par Ormuz. "
        "{f2.5}À partir de la fin de 2023, les attaques des Houthis près de Bab el-Mandeb ont détourné les navires par le cap de Bonne-Espérance. "
        "{f2.6}Et la piraterie a atteint un sommet de six cent soixante-huit actes en 2011, puis a reculé, sans disparaître.",
        "{-f2}{dur}Enfin, la durabilité. {dur.1}Le transport maritime représente trois pour cent des émissions de gaz à effet de serre… mais il émet bien moins de CO2 par tonne-kilomètre que tout autre transport. "
        "{dur.2}L'objectif : protéger trente pour cent de l'océan d'ici 2030, fixé à la COP15, en 2022. "
        "{dur.3}Et le traité sur la haute mer, l'accord BBNJ, adopté en 2023, en vigueur depuis janvier 2026.",
        ("P", 1.0),
    ], vis={
        "eez": dict(type="def", terme="Zone économique exclusive (ZEE)", cles=["200", "ressources"],
                    t="Une bande de 200 milles marins à partir des côtes, où l'État côtier contrôle les ressources.",
                    etape="Convention des Nations unies sur le droit de la mer · Montego Bay · 1982", x=170, y=170, w=940),
        "zz": dict(type="note", terme="Une limite à négocier… et une querelle", cles=["mi-distance", "alliés"],
                   t="ZEE qui se chevauchent : une limite à négocier, souvent près de la ligne médiane. Jersey, mai 2021 : une querelle de licences de pêche ; la France menace de couper l'électricité de l'île.",
                   etape="Cela montre que le partage de la mer peut diviser même des alliés", x=170, y=170, w=940),
        "cm": dict(type="tableau", img="g1-carte-choke-fr", de=[1.3, .5, .43], a=[1.5, .6, .43], legende=CARTE_CHOKE),
        "f2": dict(type="liste", titre="Partie II · les points de passage", items=[
            "Suez : ≈ 12 % du commerce mondial", "Ever Given, 23 mars 2021 : six jours de blocage",
            "Malacca : ≈ 3 km de large · ≈ 60 % du pétrole importé par la Chine", "Pétrole, 2023 : Malacca 23,7 · Ormuz 20,9 millions de b/j",
            "Fin 2023 : attaques des Houthis → le cap de Bonne-Espérance", "Piraterie : sommet de 668 actes en 2011"],
            x=130, y=80, w=1020),
        "dur": dict(type="liste", titre="La durabilité", items=[
            "Transport maritime : 3 % des émissions, mais le moins de CO2 par tonne-kilomètre",
            "30 % de l'océan protégé d'ici 2030 (COP15, 2022)",
            "Traité sur la haute mer (BBNJ) : adopté en 2023, en vigueur en janvier 2026"], x=130, y=130, w=1020),
    }),

    # ================================================================ partie III
    dict(id="p3", chap="III. Les nouvelles routes : l'Arctique", fond="nuit", humeur="mystere",
         retenir="Trois routes arctiques : route maritime du Nord (Russie), passage du Nord-Ouest (Canada), route transpolaire (à venir) · jusqu'à deux semaines gagnées · ouvertes seulement à la fin de l'été · Russie : plus de 50 brise-glace, 8 nucléaires en 2026 · Danemark : aucun en janvier 2025 · l'affirmation n'est qu'en partie vraie aujourd'hui.",
         beats=[
        "{ar}Troisième partie : l'Arctique. {!L'Arctique}L'Arctique, c'est la région polaire autour du pôle Nord, dont la couverture de neige et de glace varie avec les saisons. "
        "Le réchauffement climatique fait fondre la glace et ouvre trois routes. Le long de la Russie, la route maritime du Nord. À travers les îles canadiennes, le passage du Nord-Ouest. "
        "Et par le pôle, un jour, la route transpolaire.",
        "{-ar}{ab}Maintenant, pèse le pour et le contre. {ab.g}Les avantages : un raccourci entre l'Europe, l'Asie et l'Amérique du Nord. Le passage du Nord-Ouest pourrait faire gagner jusqu'à deux semaines. "
        "Et des minerais, des hydrocarbures. {ab.d}Les contraintes : la glace, le froid, des coûts élevés. Les routes ne s'ouvrent qu'à la fin de l'été, derrière des brise-glace coûteux, "
        "sans grands marchés et sans ports d'escale.",
        "{-ab}{ri}Et une rivalité. Une région de coopération devient un espace de concurrence entre les États-Unis, la Chine et la Russie. "
        "{ri.1}La Russie a au moins cinquante brise-glace, dont huit nucléaires en 2026. {ri.2}Le Danemark, chargé de la défense du Groenland, n'en avait aucun en janvier 2025. "
        "{ri.3}En janvier 2025, Donald Trump n'a pas exclu la force pour obtenir le Groenland. "
        "{ri.4}Et le Canada dit que le passage du Nord-Ouest est fait d'eaux canadiennes, quand les États-Unis y voient un détroit international.",
        "{-ri}{ju}Le bilan : les avantages sont réels, mais surtout à venir. Les contraintes, elles, sont déjà là. L'affirmation selon laquelle les avantages l'emportent largement sur les contraintes n'est donc qu'en partie vraie aujourd'hui.",
    ], vis={
        "ar": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.5, .5, .42], a=[1.8, .5, .4], legende=CARTE_ARCTIC),
        "ab": dict(type="cols", g="Avantages", gq="un raccourci · jusqu'à deux semaines gagnées · minerais et hydrocarbures",
                   d="Contraintes", dq="glace et froid · fin de l'été seulement · brise-glace · pas de ports d'escale", vs="vs"),
        "ri": dict(type="liste", titre="De la coopération à la concurrence", items=[
            "La Russie : plus de 50 brise-glace, dont 8 nucléaires (2026)", "Le Danemark : aucun brise-glace (janvier 2025)",
            "Janvier 2025 : Trump n'exclut pas la force pour le Groenland",
            "Le passage du Nord-Ouest : eaux canadiennes, ou détroit international ?"], x=130, y=120, w=1020),
        "ju": dict(type="note", terme="Le bilan", cles=["à venir", "déjà", "en partie"],
                   t="Les avantages sont réels mais surtout à venir ; les contraintes sont déjà là. L'affirmation n'est qu'en partie vraie aujourd'hui.",
                   etape="Avantages ≠ aujourd'hui", x=170, y=200, w=940),
    }),

    # ================================================================ partie IV
    dict(id="p4", chap="IV. Conflits en mer et puissance navale", fond="guerre", humeur="tension",
         retenir="Ligne en neuf traits · récif de Fiery Cross · sentence du 12 juillet 2016 ignorée · 220 navires de la milice, mars 2021 · le Quad · Israël–Liban, 2022 · la puissance maritime · US Navy : 11 porte-avions, ≈ 3,1 Mt de bâtiments de combat, plus du double de la Chine · la Chine : 2e par le tonnage, 1re par le nombre de navires.",
         beats=[
        "{sc}Quatrième partie : les conflits en mer. La mer de Chine méridionale. La Chine en revendique presque tout, à l'intérieur de sa ligne en neuf traits, "
        "face au Viêt Nam, aux Philippines, à la Malaisie et à Brunei. Et Taïwan a ses propres revendications sur les îles.",
        "{-sc}{f4}Quatre faits. {f4.1}Sur le récif de Fiery Cross, aux îles Spratleys, la Chine a construit une île artificielle militarisée. "
        "{f4.2}Le douze juillet 2016, un tribunal arbitral a rejeté la ligne en neuf traits… et la Chine l'a ignoré. "
        "{f4.3}En mars 2021, environ deux cent vingt navires de la milice chinoise ont mouillé dans la ZEE des Philippines. "
        "{f4.4}Et le conflit s'est mondialisé : le Quad, le Japon, les États-Unis, l'Australie et l'Inde, défend un Indo-Pacifique libre et ouvert. "
        "Cela montre qu'en mer, c'est souvent la force, et non le droit, qui décide.",
        "{-f4}{lib}Mais pas toujours. En 2022, Israël et le Liban, deux pays techniquement en guerre, se sont mis d'accord sur leur frontière maritime : "
        "Karish pour Israël, Qana pour le Liban, Israël étant indemnisé pour sa part. Cela montre que délimiter la mer peut permettre même à des ennemis d'en exploiter les ressources.",
        "{-lib}{mp}Derrière tout cela, la puissance navale. {!La puissance maritime}La puissance maritime : un État capable de contrôler ses côtes et d'exercer une influence sur des pays proches et lointains.",
        "{-mp}{ba}Regarde la carte : les bases américaines encerclent le monde, de Bahreïn à Guam. {ba.1}L'US Navy compte onze porte-avions. "
        "{ba.2}Ses bâtiments de combat pèsent environ trois virgule un millions de tonnes, plus du double de la marine chinoise. "
        "{ba.3}Mais la puissance navale chinoise grandit vite : sa marine est désormais la deuxième du monde par le tonnage, et la première par le nombre de navires.",
        ("P", 1.0),
    ], vis={
        "sc": dict(type="tableau", img="g1-carte-scs-fr", de=[1.7, .5, .42], a=[2.2, .49, .45], legende=CARTE_SCS),
        "f4": dict(type="liste", titre="La mer de Chine méridionale", items=[
            "Récif de Fiery Cross (Spratleys) : une île artificielle militarisée",
            "12 juillet 2016 : la sentence rejette la ligne en neuf traits, la Chine l'ignore",
            "Mars 2021 : ≈ 220 navires de la milice dans la ZEE des Philippines",
            "Le Quad : Japon, États-Unis, Australie, Inde · un Indo-Pacifique libre et ouvert"], x=130, y=110, w=1020, bande=True),
        "lib": dict(type="note", terme="Mais la coopération est possible", cles=["2022", "ennemis"],
                    t="Israël–Liban, 2022 : deux pays techniquement en guerre s'accordent sur leur frontière maritime. Karish pour Israël ; le Liban garde Qana, Israël étant indemnisé pour sa part.",
                    etape="Cela montre que délimiter la mer peut permettre même à des ennemis d'en exploiter les ressources", x=170, y=170, w=940),
        "mp": dict(type="def", terme="La puissance maritime", cles=["contrôler", "influence"],
                   t="Un État capable de contrôler ses côtes et d'exercer une influence sur des pays proches comme lointains.",
                   etape="Notion clé · partie IV", x=170, y=190, w=940),
        "ba": dict(type="tableau", img="g1-carte-bases-fr", de=[1.3, .5, .42], a=[1.35, .53, .41], legende=CARTE_BASES),
    }),

    # ================================================================ partie V
    dict(id="p5", chap="V. La France, une grande puissance maritime", fond="aube", humeur="lumiere",
         retenir="Deuxième ZEE du monde : 10,7 millions de km², 62 % dans le Pacifique, 45 % pour la Polynésie française, 97 % outre-mer · porte-avions nucléaire, 4 + 5 sous-marins · CMA CGM, troisième du monde · Saint-Nazaire · 66 ports, Marseille 53e · 2,5 % du PIB · 23,5 % des eaux protégées (2019) · entre puissance et peur du déclin.",
         beats=[
        "{mo}Cinquième partie : la France. Voici la carte de sa puissance maritime, en trois verbes : contrôler, sécuriser, s'approprier.",
        "{-mo}{f5}Les atouts. {f5.1}La deuxième ZEE du monde : dix virgule sept millions de kilomètres carrés, dont soixante-deux pour cent dans le Pacifique, "
        "et quarante-cinq pour cent pour la seule Polynésie française. {f5.2}Et quatre-vingt-dix-sept pour cent de l'espace maritime français se trouvent outre-mer. "
        "{f5.3}Une marine de premier rang : un porte-avions à propulsion nucléaire, le Charles de Gaulle, que seuls la France et les États-Unis possèdent, "
        "quatre sous-marins nucléaires lanceurs d'engins et cinq sous-marins d'attaque. "
        "{f5.4}CMA CGM, à Marseille, troisième armateur de porte-conteneurs du monde. "
        "{f5.5}Et Saint-Nazaire, où plus de trois mille salariés construisent les plus grands paquebots de croisière du monde.",
        "{-f5}{me}Maintenant, la France métropolitaine. {me.1}Soixante-six ports… mais Marseille n'est que cinquante-troisième au monde, Le Havre soixante-huitième, loin de la Northern Range. "
        "{me.2}L'économie maritime : deux virgule cinq pour cent du PIB, et environ trois cent mille emplois directs. "
        "{me.3}Et la protection : vingt-trois virgule cinq pour cent des eaux françaises en aire marine protégée, en juillet 2019.",
        "{-me}{ve}Alors, le bilan. {!Entre puissance et peur du déclin}Entre puissance et peur du déclin. Marseille est cinquante-troisième au monde, pour la deuxième ZEE de la planète. "
        "Cela montre que la France est une grande puissance maritime en mer, mais seulement une puissance moyenne par ses ports.",
    ], vis={
        "mo": dict(type="tableau", img="g1-carte-monde-fr", de=[1.5, .45, .36], a=[1.6, .5, .36], legende=CARTE_MONDE),
        "f5": dict(type="liste", titre="La France · les atouts", items=[
            "2e ZEE : 10,7 millions de km² · 62 % dans le Pacifique · 45 % la Polynésie française", "97 % de l'espace maritime outre-mer",
            "Porte-avions nucléaire Charles de Gaulle · 4 SNLE + 5 sous-marins d'attaque",
            "CMA CGM, Marseille : 3e du monde", "Saint-Nazaire : les plus grands paquebots"], x=130, y=90, w=1020),
        "me": dict(type="tableau", img="g1-carte-metro-fr", de=[1.6, .48, .26], a=[1.6, .55, .52], legende=CARTE_METRO),
        "ve": dict(type="note", terme="Entre puissance et peur du déclin", cles=["en mer", "ports"],
                   t="66 ports, mais Marseille 53e et Le Havre 68e · 2,5 % du PIB, ≈ 300 000 emplois · 23,5 % des eaux protégées (2019).",
                   etape="Grande en mer, moyenne par ses ports", x=170, y=170, w=940),
    }),

    # ================================================================ synthèse
    dict(id="synth", chap="Le thème sur une carte", fond="nuit", humeur="calme",
         retenir="Les espaces maritimes sont à la fois un espace de circulation, un enjeu économique et un enjeu stratégique : un plan tout prêt.",
         beats=[
        "{sy}Tout le thème tient sur une seule carte, en trois couches. {sy.1}Un espace de circulation : les autoroutes maritimes entre les trois pôles, "
        "et les routes arctiques à mesure que la glace fond. {sy.2}Des enjeux économiques : les zones de pêche, le pétrole et le gaz en mer, et les grands ports, surtout chinois. "
        "{sy.3}Des enjeux stratégiques : les points de passage, les zones de piraterie, et les rivalités pour les ressources, dans l'Arctique et en mer de Chine méridionale.",
        "{-sy}{sy2}Un exemple réunit les trois : la mer de Chine méridionale. Une autoroute vers les ports chinois, une zone de pêche et d'hydrocarbures, "
        "et une zone de rivalité. Cela montre que les trois enjeux se superposent dans les mêmes mers. Et voilà un plan de question problématisée tout prêt.",
    ], vis={
        "sy": dict(type="liste", titre="Trois couches", items=[
            "Un espace de circulation : autoroutes, routes arctiques, façades",
            "Des enjeux économiques : pêche, pétrole et gaz en mer, grands ports",
            "Des enjeux stratégiques : points de passage, piraterie, rivalités"], x=130, y=130, w=1020),
        "sy2": dict(type="tableau", img="g1-carte-synth-fr", de=[1.45, .5, .36], a=[1.6, .55, .36], legende=CARTE_SYNTH),
    }),

    # ================================================================ dix dates
    dict(id="dates", chap="Dix dates", fond="nuit", humeur="calme",
         retenir="1869 Suez · 1956 Nasser · 1982 convention de Montego Bay · 2010 Shanghai premier · 2011 pic de la piraterie · 12 juillet 2016 sentence · 23 mars 2021 Ever Given · 2022 Israël–Liban · fin 2023 Houthis · 2024 Chancay.",
         beats=[
        "{fr}Dix dates. {fr.1}1869, le canal de Suez ouvre. {fr.2}1956, Nasser le nationalise : c'est la crise de Suez. "
        "{fr.3}1982, la convention sur le droit de la mer crée les ZEE. {fr.4}2010, Shanghai devient le premier port à conteneurs du monde. "
        "{fr.5}2011, la piraterie atteint son sommet, six cent soixante-huit actes. {fr.6}Le douze juillet 2016, la sentence contre la ligne en neuf traits. "
        "{fr.7}Le vingt-trois mars 2021, l'Ever Given bloque Suez. {fr.8}2022, l'accord sur la frontière maritime entre Israël et le Liban. "
        "{fr.9}Fin 2023, les attaques des Houthis, et le détour par le Cap. {fr.10}Et 2024 : Shanghai traite cinquante millions d'EVP, et Chancay ouvre au Pérou.",
        ("P", 3.0),
    ], vis={
        "fr": dict(type="frise", items=[
            dict(nom="Suez", d=1869, q="ouverture"), dict(nom="Nasser", d=1956, q="crise de Suez"),
            dict(nom="Montego Bay", d=1982, q="les ZEE"), dict(nom="Shanghai", d=2010, q="1er port"),
            dict(nom="Piraterie", d=2011, q="668 actes"), dict(nom="Sentence", d=2016, q="12 juillet"),
            dict(nom="Ever Given", d=2021, q="23 mars"), dict(nom="Israël–Liban", d=2022, q="frontière en mer"),
            dict(nom="Houthis", d=2023, q="fin 2023"), dict(nom="Chancay", d=2024, q="le port ouvre"),
        ]),
    }),

    # ================================================================ notions clés
    dict(id="termes", chap="Les six notions clés", fond="nuit", humeur="calme",
         retenir="La mondialisation · la conteneurisation · les ZEE · les points de passage stratégiques · l'Arctique · la puissance maritime : six définitions à savoir par cœur.",
         beats=[
        "{pa1}D'abord, à toi. Sais-tu définir les six notions clés du thème ?",
        ("P", 2.0),
        "{-pa1}{k1}Les voici. {k1.1}La mondialisation : l'interconnexion croissante des personnes, des entreprises et des États à l'échelle du monde, qui les met aussi en concurrence. "
        "{k1.2}La conteneurisation : un transport intermodal dans des boîtes métalliques standard de vingt pieds, qui passent du navire au camion et au train. "
        "{k1.3}Les zones économiques exclusives : des bandes de deux cents milles marins, où l'État côtier contrôle les ressources.",
        "{-k1}{k2}{k2.1}Les points de passage stratégiques : des voies d'eau étroites et très fréquentées sur de grandes routes maritimes, détroits naturels ou canaux creusés par l'homme. "
        "{k2.2}L'Arctique : la région polaire autour du pôle Nord, dont la couverture de neige et de glace varie avec les saisons. "
        "{k2.3}Et la puissance maritime : un État capable de contrôler ses côtes et d'exercer une influence sur des pays proches et lointains.",
    ], vis={
        "pa1": dict(type="pause", t="Définis les six notions clés : mondialisation, conteneurisation, ZEE, points de passage stratégiques, Arctique, puissance maritime.",
                    sous="Mets la vidéo en pause, dis-les à voix haute, puis relance."),
        "k1": dict(type="liste", titre="Notions clés · 1 à 3", items=[
            "La mondialisation : interconnexion croissante des personnes, des entreprises et des États, qui les met aussi en concurrence",
            "La conteneurisation : des boîtes métalliques standard de 20 pieds, du navire au camion et au train",
            "Les ZEE : 200 milles marins où l'État côtier contrôle les ressources"], x=110, y=120, w=1060),
        "k2": dict(type="liste", titre="Notions clés · 4 à 6", items=[
            "Les points de passage stratégiques : voies d'eau étroites et fréquentées sur de grandes routes : détroits ou canaux",
            "L'Arctique : la région polaire autour du pôle Nord, glace variant avec les saisons",
            "La puissance maritime : contrôle ses côtes et exerce une influence sur des pays proches et lointains"], x=110, y=120, w=1060),
    }),

    # ================================================================ lieux à connaître
    dict(id="lieux", chap="Les lieux à connaître", fond="aube", humeur="lumiere",
         retenir="Shanghai, Singapour, Chancay · Suez, Malacca, Ormuz, Bab el-Mandeb, le Cap, Jersey · route maritime du Nord, passage du Nord-Ouest, Groenland · Spratleys, Bahreïn, Guam · Polynésie française, Toulon, Marseille-Fos, Saint-Nazaire.",
         beats=[
        "{li}Les lieux à connaître, partie par partie. Chacun est un exemple prêt à servir dans une copie. "
        "{li.1}Première partie : Shanghai et Yangshan, Singapour, Chancay. "
        "{li.2}Deuxième partie : Suez, Malacca, Ormuz, Bab el-Mandeb, le cap de Bonne-Espérance… et Jersey. "
        "{li.3}Troisième partie : la route maritime du Nord, le passage du Nord-Ouest, le Groenland. "
        "{li.4}Quatrième partie : les îles Spratleys et le récif de Fiery Cross, et les bases américaines de Bahreïn et de Guam. "
        "{li.5}Cinquième partie : la Polynésie française, Toulon, Marseille-Fos et Saint-Nazaire.",
        ("P", 2.0),
    ], vis={
        "li": dict(type="liste", titre="Les lieux à connaître", items=[
            "I. Shanghai (Yangshan) · Singapour · Chancay",
            "II. Suez · Malacca · Ormuz · Bab el-Mandeb · le Cap · Jersey",
            "III. Route maritime du Nord · passage du Nord-Ouest · Groenland",
            "IV. Spratleys (récif de Fiery Cross) · Bahreïn · Guam",
            "V. Polynésie française · Toulon · Marseille-Fos · Saint-Nazaire"], x=110, y=110, w=1060),
    }),

    # ================================================================ quiz final
    dict(id="quizf", chap="Le quiz final", fond="nuit", humeur="mystere",
         retenir="80 % · 200 milles marins (convention de Montego Bay, 1982) · Malacca, 23,7 millions de b/j · la Russie, plus de 50 brise-glace · 12 juillet 2016 · 10,7 millions de km², 2e ZEE.",
         beats=[
        "{qz}Six questions. Réponds à voix haute… ou mets la vidéo en pause. "
        "{qz.1}Quelle part du commerce mondial, en volume, voyage par la mer ? "
        "{qz.2}Quelle est la largeur d'une ZEE, et quel traité l'a créée ? "
        "{qz.3}Par quel détroit est passé le plus de pétrole en 2023 ? "
        "{qz.4}Quel pays a le plus de brise-glace ? "
        "{qz.5}Qu'a décidé la sentence du douze juillet 2016 ? "
        "{qz.6}Et quelle est la superficie de la ZEE française ?",
        ("P", 4.0),
        "{-qz}{rp}C'est fini. Les réponses. {rp.1}Quatre-vingts pour cent. {rp.2}Deux cents milles marins, créés par la convention des Nations unies sur le droit de la mer, signée à Montego Bay en 1982. "
        "{rp.3}Malacca : vingt-trois virgule sept millions de barils par jour. {rp.4}La Russie : au moins cinquante brise-glace, dont huit nucléaires. "
        "{rp.5}Elle a rejeté la ligne en neuf traits de la Chine, et la Chine l'a ignorée. "
        "{rp.6}Dix virgule sept millions de kilomètres carrés : la deuxième du monde.",
    ], vis={
        "qz": dict(type="liste", titre="Quiz final", items=[
            "Le commerce mondial par la mer, en volume ?", "Une ZEE : quelle largeur, quel traité ?", "Le premier détroit du pétrole en 2023 ?",
            "Le plus de brise-glace ?", "La sentence du 12 juillet 2016 ?", "La ZEE française ?"], x=170, y=80, w=940),
        "rp": dict(type="liste", titre="Les réponses", items=[
            "80 %", "200 milles marins · convention de Montego Bay, 1982", "Malacca : 23,7 millions de barils par jour",
            "La Russie : plus de 50, dont huit nucléaires", "Elle rejette la ligne en neuf traits ; la Chine l'ignore",
            "10,7 millions de km², la 2e du monde"], x=170, y=80, w=940),
    }),

    # ================================================================ carte mentale et fin
    dict(id="fin", chap="Tout le thème", fond="nuit", humeur="calme", beats=[
        "{carte}Une dernière carte du thème. {carte.1}La mer porte la mondialisation : quatre-vingts pour cent des échanges, des navires géants, des ports chinois. "
        "{carte.2}Elle devient donc stratégique : les ZEE, les points de passage, la haute mer. {carte.3}De nouvelles routes s'ouvrent dans l'Arctique, mais lentement. "
        "{carte.4}Les conflits en mer de Chine méridionale, sous le regard des grandes puissances navales. "
        "{carte.5}Et la France, entre puissance et peur du déclin.",
        ("P", 5.0),
        "{-carte}{fin}C'est la fin de la série. Maintenant, à toi : le quiz ci-dessous… et une question problématisée sur ce thème avant l'épreuve.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="LES ESPACES MARITIMES", branches=[
            dict(t="I. Maritimisation", items=["80 % en volume", "Shanghai · Chancay"]),
            dict(t="II. Des mers stratégiques", items=["ZEE · points de passage", "haute mer · BBNJ"]),
            dict(t="III. L'Arctique", items=["trois routes", "en partie vrai aujourd'hui"]),
            dict(t="IV. Conflits", items=["ligne en neuf traits · 2016", "US Navy · la Chine monte"]),
            dict(t="V. La France", items=["2e ZEE · 10,7 M km²", "puissance et peur du déclin"])]),
        "fin": dict(type="mot", t="À toi, maintenant", g="le quiz, une question problématisée", y=270, taille=88),
    }),
]

QUIZ = [
    dict(q="Quelle part du commerce mondial, en volume, passe par la mer ?", r=["Environ 30 %", "Environ 50 %", "80 %", "Presque 100 %"],
         ok=2, voir="f1", ex="80 % en volume : aucun autre moyen ne permet de transporter de grandes quantités de marchandises sur de longues distances."),
    dict(q="Que donne une ZEE à un État côtier ?", r=["La souveraineté sur les navires de passage", "Le contrôle des ressources jusqu'à 200 milles marins",
         "La propriété de la haute mer", "Le droit de fermer un détroit"], ok=1, voir="eez",
         ex="Convention des Nations unies sur le droit de la mer (Montego Bay, 1982) : le contrôle des ressources, pas du passage."),
    dict(q="Par quel point de passage est passé le plus de pétrole en 2023 ?", r=["Le canal de Suez", "Le détroit d'Ormuz", "Le canal de Panama",
         "Le détroit de Malacca"], ok=3, voir="f2", ex="Malacca, 23,7 millions de barils par jour, devant Ormuz, 20,9."),
    dict(q="Quel pays domine l'Arctique par ses brise-glace ?", r=["La Russie", "Le Danemark", "La Chine", "Le Canada"], ok=0, voir="ri",
         ex="La Russie a au moins 50 brise-glace, dont huit nucléaires en 2026 ; le Danemark n'en avait aucun en janvier 2025."),
    dict(q="Que s'est-il passé le 12 juillet 2016 ?", r=["La Chine a construit Fiery Cross", "Une sentence arbitrale a rejeté la ligne en neuf traits",
         "Israël et le Liban ont signé un accord frontalier", "L'Ever Given a bloqué Suez"], ok=1, voir="f4",
         ex="Le tribunal, saisi par les Philippines, a rejeté la ligne ; la Chine a ignoré la sentence."),
    dict(q="Quelle notion clé se définit comme « un État capable de contrôler ses côtes et d'exercer une influence sur des pays proches et lointains » ?",
         r=["La mondialisation", "La puissance maritime", "La conteneurisation", "Un point de passage stratégique"], ok=1, voir="mp",
         ex="La puissance maritime : les bases de l'US Navy à l'étranger, de Bahreïn à Guam, lui permettent d'exercer une influence sur des pays lointains."),
    dict(q="Pourquoi la France se trouve-t-elle « entre puissance et peur du déclin » ?", r=["Elle n'a pas de territoires d'outre-mer",
         "Elle a la 2e ZEE et une marine de premier rang, mais ses ports sont de second rang", "Elle n'a pas de marine",
         "Ses ports sont les plus grands d'Europe"], ok=1, voir="ve",
         ex="10,7 millions de km² de ZEE, un porte-avions nucléaire… mais Marseille n'est que le 53e port du monde."),
    dict(q="Quelles sont les trois couches de la carte de synthèse ?", r=["Ports, navires, câbles", "Circulation, enjeux économiques, enjeux stratégiques",
         "Europe, Asie, Amérique", "Poisson, pétrole, sable"], ok=1, voir="sy",
         ex="Un espace de circulation, des enjeux économiques et des enjeux stratégiques : un plan tout prêt."),
]

CREDITS = [
    "Contenu : géographie de Terminale, thème « Les espaces maritimes, enjeux géopolitiques au cœur de la mondialisation ».",
    "Questions du quiz écrites pour cette vidéo. Citation de Ban Ki-moon (29 septembre 2016) en traduction française.",
    "Cartes : dessinées pour cette série à partir des données Natural Earth (domaine public) ; pétrole : Agence américaine d'information sur l'énergie (EIA, 2023) ; piraterie : ministère français des Armées.",
    "Musique : originale. Voix : synthétique.",
]
