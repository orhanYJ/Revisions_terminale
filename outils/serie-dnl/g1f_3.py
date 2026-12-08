"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 3 : « ZEE, détroits et haute mer ».

Traduction et adaptation de g1_3.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md :
mêmes scènes, mêmes visuels, mêmes repères ; cartes en français (dnl/serie/img/g1-carte-*-fr.jpg).
Contenu : ZEE et droit de la mer, points de passage stratégiques (« choke points »), haute mer et durabilité.
Citation de CMA CGM (janvier 2026) traduite de son communiqué en anglais, et présentée comme telle.
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-3"
NOTION = "Les espaces maritimes"
NUM = 3
TITRE = "ZEE, détroits et haute mer"
SUIVANT = "Épisode 4 · L'Arctique : la route de l'avenir ?"
RYTHME = "vivant"
PRONONCIATION = {"FAL 1": "FAL un", "FAL 3": "FAL trois", "CO2": "cé-o-deux",
                 "Bab el-Mandeb": "Bab èl-Mann-dèb", "Houthis": "Houtis", "Ormuz": "Or-mouze",
                 "Tanjung Pelepas": "Tann-djoung Pé-lé-pass", "Port Klang": "Port Klang", "Kra": "Kra",
                 "Wei-Yu 18": "Wé-you dix-huit", "Fadhil": "Fa-dil", "béribéri": "béri-béri", "BBNJ": "bé-bé-ène-ji",
                 "Montego Bay": "Monn-té-go Bé", "Fau": "Fô", "Colombo": "Co-lom-bo", "AMP": "a-èm-pé",
                 "ZEE": "zé-eu-eu", "EVP": "é-vé-pé", "CMA CGM": "cé-èm-a cé-gé-èm", "FAL": "fal", "MEX": "mèx",
                 "COP15": "cop quinze", "X-Press Pearl": "Èxprèss Peurl", "HMS": "ache-èm-èss", "Severn": "Sé-veurne",
                 "Tamar": "Té-mar", "Nasser": "Nassère", "Ever Given": "Évère Guiv-n"}

CARTE_LEG = "Carte : {} · données Natural Earth"


def fr(v):
    """Nombre à la française pour l'écran : espace fine pour les milliers, virgule décimale."""
    if isinstance(v, int):
        return f"{v:,}".replace(",", " ")
    return f"{v:g}".replace(".", ",")


def hbarres(cats, c, xmax, w_px, ep=26):
    """Barres horizontales (de haut en bas) : une droite épaisse par catégorie, l'étiquette « nom · valeur » juste
    après le bout de la barre (centre de l'étiquette calculé d'après sa longueur : 11,5 px par caractère à 21 px)."""
    n, pxu, el = len(cats), (w_px - 86 - 26) / xmax, []
    for i, (nom, v) in enumerate(cats):
        y = n - i
        lab = f"{nom} · {fr(v)}"
        demi = (len(lab) * 11.5 + 20) / 2 / pxu
        el.append(dict(type="droite", pts=[[0.55, y], [max(0.6, v), y]], c=c, ep=ep, dur=0.8, lbl=lab,
                       lp=[v + 0.5 + demi, y]))
    return el


def barres(cats, c1, c2, n1, n2, lp_leg):
    """Barres verticales par paires (deux séries) : hauteur rapportée au plus grand des deux (100) ; légende en haut."""
    el = [dict(type="texte", x=1.0, y=lp_leg, t=n1, c=c1), dict(type="texte", x=2.0, y=lp_leg, t=n2, c=c2)]
    for i, (nom, a, b) in enumerate(cats, start=1):
        m = max(a, b)
        ha, hb = 100 * a / m, 100 * b / m
        el.append(dict(type="texte", x=i, y=-9, t=nom, c="iv"))
        for dx, v, h_, c in ((-0.17, a, ha, c1), (0.17, b, hb, c2)):
            el.append(dict(type="droite", pts=[[i + dx, 5.5], [i + dx, max(6, h_ - 5.5)]], c=c, ep=34, dur=1.0,
                           lbl=fr(v), lp=[i + dx, h_ + 8]))
    return el


AX_PAIRES = dict(x=[0.35, 3.65], y=[0, 130], gx=[], gy=[], lx="", ly="")

# milles marins (route par le canal / route sans le canal)
DISTANCES = [("Rotterdam–Singapour", 8440, 11940), ("Rotterdam–Bombay", 6374, 10667), ("New York–Los Angeles", 4970, 12350)]
# pétrole en transit, millions de barils par jour (EIA, 2023)
PETROLE_2023 = [("Malacca", 23.7), ("Ormuz", 20.9), ("Suez", 8.8), ("Bab el-Mandeb", 8.6), ("Cap de Bonne-Espérance", 6),
                ("Détroits danois", 4.9), ("Détroits turcs", 3.4), ("Panama", 2.1)]
# le détour houthi en chiffres : 2023 / 2025
DETOUR = [("Suez", 8.8, 4.9), ("Bab el-Mandeb", 8.6, 4.2), ("Le Cap", 6, 9.1)]

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="guerre", humeur="mystere", carton=False, beats=[
        "{ph1}Le vingt-trois mars 2021. Dans le canal de Suez, des vents violents mettent en travers un porte-conteneurs géant. "
        "L'Ever Given. Un navire plus long que la tour Eiffel n'est haute.",
        "{q1}Pendant six jours, plus rien ne passe. Le commerce entre l'Asie et l'Europe est paralysé.",
        "{-q1}{q2}Alors comment un seul passage étroit peut-il prendre en otage le commerce mondial ? Et à qui, au fond, appartient la mer ?",
        "{-q2}{-ph1}{plan}Voici l'épisode trois. {plan.1}D'abord, les zones économiques exclusives : comment le droit de la mer partage l'océan. "
        "{plan.2}Ensuite, les points de passage stratégiques, ces passages étroits dont le monde entier dépend. "
        "{plan.3}Puis la haute mer, et le défi de la durabilité. "
        "{plan.4}Et à la fin, à toi : un paragraphe argumenté.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph1": dict(type="tableau", img="g1-e3-evergiven", de=[1.0, .5, .45], a=[1.25, .52, .42],
                    legende="L'Ever Given en travers du canal de Suez, mars 2021 · photo NASA (Station spatiale internationale), domaine public"),
        "q1": dict(type="question", t="Six jours. Plus rien ne passe.", bande=True),
        "q2": dict(type="question", t="À qui appartient la mer ?", bande=True),
        "plan": dict(type="liste", titre="Épisode 3 · le plan", items=[
            "II.1 · Les zones économiques exclusives : à qui appartient la mer ?", "II.2 · Les points de passage stratégiques du commerce mondial",
            "II.3 · La haute mer et le défi de la durabilité", "À toi : un paragraphe argumenté"], x=170, y=140, w=940),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 3", t="ZEE, détroits et haute mer",
                      sous="Partie II · l'importance géostratégique des espaces maritimes"),
    }),

    # ================================================================ vue d'ensemble
    dict(id="ensemble", chap="Un enjeu de puissance", fond="nuit", humeur="lumiere",
         retenir="Trois raisons : des ressources que les États s'approprient (les ZEE) · des points de passage qui concentrent les flux et les risques · la haute mer, hors de toute juridiction, à gouverner.",
         beats=[
        "{syn}La deuxième partie du thème pose une question. Pourquoi les espaces maritimes sont-ils devenus un enjeu de puissance pour les États ? "
        "Regarde cette carte de tout le thème. Les épais traits bleus sont les autoroutes maritimes entre les trois centres de l'économie mondiale. "
        "Et dessus, les marques rouges : les passages stratégiques. Les cercles en pointillé : les zones de piraterie.",
        "{-syn}{trois}{trois.1}Il y a donc trois raisons, et elles font le plan de cet épisode. "
        "Un : la mer renferme des ressources, et les États se les approprient, grâce à leurs zones économiques exclusives. "
        "{trois.2}Deux : quelques passages étroits concentrent les flux du monde… et ses risques. "
        "{trois.3}Trois : au-delà des zones des États s'étend la haute mer, qui n'appartient à personne. Et il faut pourtant la gouverner.",
    ], vis={
        "syn": dict(type="tableau", img="g1-carte-synth-fr", de=[1.0, .5, .5], a=[1.05, .5, .5],
                    legende=CARTE_LEG.format("synthèse du thème")),
        "trois": dict(type="liste", titre="Pourquoi les espaces maritimes sont géostratégiques", cles=["ressources", "concentrent", "personne"], items=[
            "Des ressources que les États s'approprient : les ZEE (200 milles marins)",
            "Des points de passage qui concentrent les flux et les risques du monde",
            "La haute mer, qui n'appartient à personne, et qu'il faut gouverner"], x=150, y=170, w=980),
    }),

    # ================================================================ II.1.1 : la ZEE
    dict(id="zee", chap="II.1 · Les zones économiques exclusives", fond="nuit", humeur="lumiere",
         retenir="ZEE (notion clé) : jusqu'à 200 milles marins des côtes, l'État côtier contrôle les ressources. Créées par la convention des Nations unies sur le droit de la mer, signée à Montego Bay en 1982, en vigueur depuis 1994. France : 10,7 millions de km², 62 % dans le Pacifique, environ 45 % pour la Polynésie française.",
         beats=[
        "{def1}Première idée. Une zone économique exclusive donne à un État côtier des droits exclusifs sur les ressources de la mer, "
        "jusqu'à {!deux cents milles marins}deux cents milles marins de ses côtes. "
        "C'est la notion clé : une bande de mer où l'État côtier exerce sa juridiction sur l'exploration et l'exploitation des ressources marines.",
        "{def1.1}D'où viennent les ZEE ? De la convention des Nations unies sur le droit de la mer, "
        "signée en 1982 à Montego Bay, en Jamaïque. Depuis son entrée en vigueur, en 1994, les États côtiers ont des droits exclusifs "
        "sur toutes les ressources des eaux, et des fonds, de leur ZEE.",
        "{-def1}{fr1}Passons à l'exemple. La France. Regarde tous ces cercles orange : ce sont des ZEE françaises, deux cents milles marins "
        "autour de territoires français, sur tous les océans.",
        "{-fr1}{fr2}Et regarde où se trouvent la plupart d'entre elles : dans le Pacifique. "
        "La Polynésie française représente à elle seule environ quarante-cinq pour cent de la ZEE française.",
        "{-fr2}{fr3}Au total, environ dix virgule sept millions de kilomètres carrés, la deuxième ZEE du monde, "
        "dont soixante-deux pour cent dans le Pacifique. "
        "{fr3.1}Cela montre que quelques îles d'outre-mer peuvent donner à un État la maîtrise d'une mer immense.",
        ("P", 1.0),
    ], vis={
        "def1": dict(type="def", cles=["200", "ressources", "juridiction"], terme="Notion clé · La zone économique exclusive (ZEE)",
                     t="Une bande de 200 milles marins depuis la côte, où l'État côtier exerce sa juridiction sur les ressources marines.",
                     etape="Créée par la convention des Nations unies sur le droit de la mer, signée à Montego Bay (Jamaïque) en 1982, en vigueur depuis 1994", x=170, y=190, w=940),
        "fr1": dict(type="tableau", img="g1-carte-monde-fr", de=[1.0, .5, .5], a=[1.06, .5, .42],
                    legende=CARTE_LEG.format("la puissance maritime française")),
        "fr2": dict(type="tableau", img="g1-carte-monde-fr", de=[1.3, .3, .45], a=[2.0, .2, .45],
                    legende=CARTE_LEG.format("la puissance maritime française · la Polynésie française")),
        "fr3": dict(type="mot", t="10,7 millions de km²", g="la ZEE de la France, deuxième du monde · 62 % dans le Pacifique · environ 45 % pour la Polynésie française", y=250, taille=96),
    }),

    # ================================================================ II.1.2 : les zones du droit de la mer
    dict(id="zones", chap="II.1 · Le droit de la mer", fond="nuit", humeur="calme",
         retenir="Depuis la ligne de base : eaux territoriales (12 milles, souveraineté complète) · zone contiguë (24 milles, douanes) · ZEE (200 milles, ressources, libre passage) · plateau continental (extension possible) · haute mer (aucune juridiction).",
         beats=[
        "{nm}Deuxième idée. Le droit de la mer découpe l'océan en zones : de la souveraineté complète près des côtes, jusqu'à la haute mer, où aucun État ne commande. "
        "Tout se mesure depuis la ligne de base, en général la ligne de basse mer, en milles marins : un mille marin, c'est mille huit cent cinquante-deux mètres.",
        "{-nm}{zl}{zl.1}D'abord, les eaux territoriales : douze milles marins. Ici, la souveraineté est complète : elle couvre l'espace aérien au-dessus, et les fonds marins en dessous. "
        "{zl.2}Ensuite la zone contiguë, jusqu'à vingt-quatre milles marins, où l'État contrôle les douanes, l'immigration et d'autres lois.",
        "{zl.3}Puis la ZEE, jusqu'à deux cents milles marins. L'État contrôle les ressources économiques : la pêche, les mines, le pétrole. "
        "Mais il {!ne peut pas interdire le passage}ne peut pas interdire le passage d'un navire en règle. "
        "{zl.4}Ensuite, éventuellement, une extension sur le plateau continental. {zl.5}Et au-delà : la haute mer, les eaux internationales, hors de toute juridiction nationale.",
        "{-zl}{ex1}Petite vérification, avant l'exemple. {!À toi}À toi. Un porte-conteneurs étranger et un chalutier étranger entrent tous deux dans la ZEE d'un État. "
        "Lequel a besoin de l'autorisation de cet État ? Et pourquoi ?",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{cl1}La réponse : seulement le chalutier. {cl1.g}Prends le CMA CGM Notre Dame, un porte-conteneurs géant en route de la Chine vers l'Europe : "
        "il traverse librement des dizaines de ZEE. {cl1.d}Mais un chalutier étranger ne peut pas y pêcher sans autorisation. "
        "Cela montre qu'une ZEE donne à un État le contrôle des ressources… pas du passage.",
    ], vis={
        "nm": dict(type="mot", t="1 mille marin = 1 852 m", g="mesuré depuis la ligne de base, en général la ligne de basse mer", y=260, taille=80),
        "zl": dict(type="liste", titre="De la ligne de base à la haute mer", cles=["souveraineté", "douanes", "ressources", "plateau", "juridiction"], items=[
            "Eaux territoriales · 12 milles : souveraineté complète, espace aérien et fonds compris",
            "Zone contiguë · 24 milles : douanes, immigration et autres lois",
            "ZEE · 200 milles : pêche, mines, pétrole… mais le passage reste libre",
            "Plateau continental : une extension possible au-delà de la ZEE",
            "Haute mer : les eaux internationales, hors de toute juridiction nationale"], x=130, y=120, w=1020),
        "ex1": dict(type="exo", niveau="quiz", titre="Un porte-conteneurs étranger et un chalutier étranger entrent dans la ZEE d'un État. Lequel a besoin de son autorisation, et pourquoi ?",
                    src="Question écrite pour cette vidéo", enonce=["Demande-toi ce que contrôle la ZEE : les ressources, ou le passage ?"]),
        "pa1": dict(type="pause", t="Lequel a besoin d'une autorisation : le porte-conteneurs ou le chalutier ? Dis pourquoi en une phrase.",
                    sous="Mets la vidéo en pause, réponds, puis relance.", y=380),
        "cl1": dict(type="cols", g="Le porte-conteneurs", gq="traverse librement des dizaines de ZEE (le CMA CGM Notre Dame, Chine → Europe)",
                    d="Le chalutier étranger", dq="ne peut pas pêcher dans une ZEE sans autorisation", vs="≠",
                    repere="Une ZEE contrôle les ressources, pas le passage"),
    }),

    # ================================================================ II.1.3 : délimiter, Jersey
    dict(id="jersey", chap="II.1 · Quand deux ZEE se touchent", fond="guerre", humeur="tension",
         retenir="ZEE qui se chevauchent : une limite à négocier, souvent près de la ligne médiane (convention de 1982, article 74 : une « solution équitable »). Partager la mer peut diviser même des alliés : Jersey, mai 2021, une querelle sur l'accès aux zones de pêche (95 % de son électricité par trois câbles venus de France ; HMS Severn et HMS Tamar).",
         beats=[
        "{def2}Troisième idée. Là où deux ZEE se chevauchent, les États doivent {!s'entendre sur une limite}s'entendre sur une limite qui aboutisse à une solution équitable : c'est l'article soixante-quatorze de la convention. "
        "En pratique, ils partent souvent d'une ligne à mi-distance des côtes, puis l'ajustent. {def2.1}Mais les ZEE sont un enjeu de puissance pour les États. "
        "Et partager la mer, ses limites et l'accès à ses ressources, peut provoquer des différends… même entre alliés.",
        "{-def2}{jer}L'exemple : Jersey, une île anglo-normande, britannique. Ici, la querelle ne portait pas sur une ligne de partage, mais sur l'accès aux zones de pêche. "
        "{jer.1}Après le Brexit, selon l'accord commercial entre l'Union européenne et le Royaume-Uni, les bateaux français devaient prouver qu'ils pêchaient déjà dans une zone pour obtenir une licence dans les eaux de Jersey. "
        "{jer.2}En mai 2021, dans cette querelle des licences de pêche, la France a menacé de couper l'électricité de l'île. "
        "Et la menace est sérieuse : quatre-vingt-quinze pour cent de cette électricité arrive par trois câbles sous-marins venus de France.",
        "{jer.3}En mer, deux navires français, et deux patrouilleurs de la Royal Navy, le HMS Severn et le HMS Tamar, ont patrouillé dans les eaux de l'île. "
        "Entre deux alliés.",
        "{-jer}{li2}Cela montre que partager la mer peut diviser même des alliés.",
    ], vis={
        "def2": dict(type="def", cles=["entendre", "mi-distance", "alliés"], terme="Quand deux ZEE se chevauchent",
                     t="Des ZEE qui se chevauchent : une limite à négocier, souvent près de la ligne médiane (convention de 1982, article 74 : une solution équitable).",
                     etape="Les ZEE sont un enjeu de puissance : partager la mer, ses limites et l'accès à ses ressources peut diviser même des alliés", x=170, y=200, w=940),
        "jer": dict(type="liste", titre="Jersey, mai 2021 · une querelle sur l'accès à la pêche", items=[
            "Après le Brexit : les bateaux français doivent prouver leurs habitudes de pêche pour obtenir une licence",
            "La France menace de couper l'électricité de l'île : 95 % par trois câbles sous-marins venus de France",
            "Deux navires français, deux patrouilleurs de la Royal Navy (HMS Severn, HMS Tamar)"], x=150, y=150, w=980),
        "li2": dict(type="mot", t="Même des alliés", g="Partager la mer peut diviser même des alliés", y=260, taille=110),
    }),

    # ================================================================ II.1.4 : la haute mer
    dict(id="hautemer", chap="II.1 · La haute mer", fond="nuit", humeur="mystere",
         retenir="La haute mer : hors de toute juridiction nationale, elle n'appartient à aucun État. Liberté de navigation, mais faible contrôle : pêche illégale, abus à bord, pollution. Exemple : le Wei-Yu 18 (2018–2019).",
         beats=[
        "{def3}Quatrième idée. Au-delà des ZEE, la haute mer n'appartient à {!aucun État}aucun État. "
        "Ce sont les eaux internationales, hors de toute juridiction nationale. {def3.1}Ici règne la liberté de navigation. "
        "Mais le revers de cette liberté, c'est un contrôle faible : pêche illégale, abus à bord, pollution. Voilà pourquoi protéger la haute mer est devenu un enjeu diplomatique : nous y reviendrons à la fin de cet épisode.",
        "L'exemple est un navire, le Wei-Yu 18 : un calamarier chinois, qui pêchait dans l'Atlantique Sud et au large du Pérou. "
        "{-def3}{wei}{wei.1}À bord, Fadhil, un jeune matelot. Il a passé un an, de 2018 à 2019, loin de tout port. "
        "{wei.2}Il est mort du béribéri, une maladie due à la malnutrition, le vingt-six septembre 2019, et il a été immergé en mer.",
        "{-wei}{li3}Cela montre qu'en haute mer, les abus à bord échappent à tout contrôle.",
    ], vis={
        "def3": dict(type="def", cles=["aucun", "liberté", "faible"], terme="La haute mer (les eaux internationales)",
                     t="Hors de toute juridiction nationale : aucun État ne la possède. La liberté de navigation y règne…",
                     etape="… mais le contrôle est faible : pêche illégale, abus à bord, pollution", x=170, y=200, w=940),
        "wei": dict(type="liste", titre="Le Wei-Yu 18, un calamarier chinois", items=[
            "Fadhil, un jeune matelot : un an (2018–2019) loin de tout port",
            "Mort du béribéri, une maladie due à la malnutrition, le 26 septembre 2019 ; immergé en mer"], x=150, y=170, w=980),
        "li3": dict(type="question", t="Qui protège la haute mer ?"),
    }),

    # ================================================================ II.2.1 : les points de passage stratégiques
    dict(id="choke", chap="II.2 · Les points de passage stratégiques", fond="nuit", humeur="tension",
         retenir="Points de passage stratégiques (notion clé, « choke points ») : des passages étroits, très fréquentés, sur de grandes routes maritimes. Naturels (détroits) ou artificiels (canaux). En fermer un perturbe le commerce entre continents : l'Ever Given, Suez, 23 mars 2021, six jours.",
         beats=[
        "{ck}Partie deux point deux : les points de passage stratégiques. Voici la carte. Les cercles jaunes sont ces points de passage, "
        "et leur taille montre le pétrole qui y transite chaque jour.",
        "{-ck}{def4}Première idée. La notion clé : les points de passage stratégiques, qu'on appelle en anglais les choke points, sont des {!points d'engorgement}points d'engorgement sur quelques-unes des grandes routes maritimes du monde : "
        "des passages étroits, très fréquentés, à cause de leur situation stratégique. "
        "{def4.1}Ils peuvent être naturels, ce sont les détroits… ou artificiels, ce sont les canaux.",
        "{-def4}{ck2}Imagine maintenant que l'un d'eux soit fermé. Le commerce mondial serait durement touché : les navires devraient faire des détours bien plus longs. "
        "Et c'est arrivé. Retour au canal de Suez, le vingt-trois mars 2021 : des vents violents mettent l'Ever Given en travers du canal. "
        "Il le bloque complètement, pendant six jours, et paralyse le commerce entre l'Asie et l'Europe.",
        "{-ck2}{li4}Cela montre que la fermeture d'un seul point de passage perturbe le commerce mondial.",
    ], vis={
        "ck": dict(type="tableau", img="g1-carte-choke-fr", de=[1.0, .5, .5], a=[1.08, .55, .4],
                   legende=CARTE_LEG.format("le pétrole et les détroits")),
        "def4": dict(type="def", cles=["engorgement", "étroits", "détroits", "canaux"], terme="Notion clé · Les points de passage stratégiques (choke points)",
                     t="Des points d'engorgement sur de grandes routes maritimes : des passages étroits, très fréquentés, à cause de leur situation stratégique.",
                     etape="Naturels (détroits) ou artificiels (canaux)", x=170, y=200, w=940),
        "ck2": dict(type="tableau", img="g1-carte-choke-fr", de=[1.6, .55, .35], a=[2.6, .55, .3],
                    legende=CARTE_LEG.format("le pétrole et les détroits · le canal de Suez")),
        "li4": dict(type="mot", t="Un passage fermé", g="… et le commerce mondial est perturbé", y=260, taille=96),
    }),

    # ================================================================ II.2.2 : les canaux
    dict(id="canaux", chap="II.2 · Les canaux, des raccourcis", fond="nuit", humeur="lumiere",
         retenir="Suez : 193 km, ouvert en 1869, sans écluses (13 à 15 heures), 12 % du commerce mondial, 1,03 milliard de tonnes (2019), environ 10 milliards de dollars pour l'Égypte (2023), recettes à peu près doublées depuis l'élargissement de 2015. Panama : 1914. Sans Suez : 6 000 milles de plus par le Cap.",
         beats=[
        "{def5}Deuxième idée. Les canaux sont des {!raccourcis artificiels}raccourcis artificiels qui font gagner des milliers de milles. "
        "Et cela fait de leur contrôle un enjeu de puissance majeur.",
        "{-def5}{suz}{suz.1}Le canal de Suez : une voie d'eau de cent quatre-vingt-treize kilomètres à travers l'Égypte, ouverte en 1869. "
        "Il relie la Méditerranée à la mer Rouge, et donc l'Atlantique à l'océan Indien. "
        "{suz.2}C'est le plus long canal du monde sans écluses, treize à quinze heures de traversée, si bien qu'il peut même accueillir des porte-avions.",
        "{suz.3}Environ douze pour cent du commerce mondial y passe chaque année : un virgule zéro trois milliard de tonnes de marchandises en 2019, "
        "quatre fois plus que le canal de Panama. {suz.4}Il a rapporté à l'Égypte environ dix milliards de dollars en 2023, "
        "et ses recettes ont à peu près doublé depuis l'élargissement de 2015.",
        "{-suz}{rt}Sur la carte, l'autre grand canal : Panama, ouvert en 1914, quarante-cinq ans après Suez, et bien plus court. "
        "Il relie le Pacifique et l'Atlantique.",
        "{-rt}{dist}{dist.1}{dist.2}Combien de milles font-ils gagner ? En milles marins. {dist.3}{dist.4}{dist.5}De Rotterdam à Singapour : "
        "huit mille quatre cent quarante par Suez, contre onze mille neuf cent quarante par le Cap. "
        "{dist.6}{dist.7}{dist.8}De Rotterdam à Bombay : six mille trois cent soixante-quatorze, contre dix mille six cent soixante-sept. "
        "{dist.9}{dist.10}{dist.11}Et de New York à Los Angeles : quatre mille neuf cent soixante-dix par Panama, "
        "contre douze mille trois cent cinquante par le détroit de Magellan.",
        "{-dist}{six}Sans Suez, un supertanker du Golfe vers l'Europe ferait six mille milles de plus, en contournant l'Afrique par le cap de Bonne-Espérance.",
    ], vis={
        "def5": dict(type="def", cles=["artificiels", "milliers", "puissance"], terme="Les canaux",
                     t="Des raccourcis artificiels qui font gagner des milliers de milles : leur contrôle est un enjeu de puissance majeur.",
                     etape="Suez (1869) et Panama (1914)", x=170, y=200, w=940),
        "suz": dict(type="liste", titre="Le canal de Suez", cles=["193", "écluses", "12 %", "10 milliards"], items=[
            "193 km à travers l'Égypte, ouvert en 1869 : Méditerranée ↔ mer Rouge",
            "Le plus long canal sans écluses : 13 à 15 heures de traversée",
            "Environ 12 % du commerce mondial · 1,03 milliard de tonnes en 2019, quatre fois Panama",
            "Environ 10 milliards de dollars pour l'Égypte en 2023 · recettes à peu près doublées depuis l'élargissement de 2015"], x=150, y=140, w=980),
        "rt": dict(type="tableau", img="g1-carte-routes-fr", de=[1.0, .45, .45], a=[1.5, .37, .38],
                   legende=CARTE_LEG.format("la maritimisation de l'économie mondiale")),
        "dist": dict(type="graphe", titre="Distances en milles marins : par le canal / sans le canal", x=180, y=110, w=920, h=520,
                     ax=AX_PAIRES, el=barres(DISTANCES, "el", "ca", "par le canal", "sans le canal", 124)),
        "six": dict(type="mot", t="+ 6 000 milles", g="du Golfe vers l'Europe, par le cap de Bonne-Espérance, sans Suez", y=260, taille=100),
    }),

    # ================================================================ II.2.2 (suite) : Nasser
    dict(id="nasser", chap="II.2 · Un canal disputé", fond="guerre", humeur="tension",
         retenir="1956 : Nasser nationalise le canal de Suez → crise de Suez, canal fermé de novembre 1956 à avril 1957, environ cinq mois. 1967–1975 : fermé huit ans après la guerre de 1967.",
         beats=[
        "{fz}{fz.1}Et parce qu'un canal est vital, on se le dispute. L'exemple : encore le canal de Suez. "
        "En 1869, il ouvre. {fz.2}En 1956, Nasser le nationalise. "
        "C'est le début de la crise de Suez : des navires sont coulés dans le canal, et il reste fermé jusqu'en avril 1957, environ cinq mois. "
        "{fz.3}Puis la guerre de 1967 le ferme pendant huit ans, jusqu'en 1975. {fz.4}Et en 2021, l'Ever Given, pendant six jours.",
        "{-fz}{li5}Cela montre qu'un canal est si vital pour le commerce mondial que son contrôle est disputé.",
    ], vis={
        "fz": dict(type="frise", items=[
            dict(nom="Ouverture de Suez", d=1869, q="Méditerranée ↔ mer Rouge"), dict(nom="Nasser", d=1956, q="crise de Suez : fermé 5 mois"),
            dict(nom="Guerre de 1967", d=1967, q="fermé 8 ans"), dict(nom="Ever Given", d=2021, q="bloqué 6 jours")]),
        "li5": dict(type="mot", t="Disputé", g="Un canal est si vital que son contrôle est disputé", y=260, taille=110),
    }),

    # ================================================================ II.2.3 : Malacca, trois échelles
    dict(id="malacca", chap="II.2 · Malacca à trois échelles", fond="nuit", humeur="lumiere",
         retenir="Malacca : 940 km de long, environ 3 km de large au plus étroit. Échelle mondiale (un quart à un tiers du commerce mondial ; 55 957 passages en 2000 → 84 456 en 2017) · régionale (80 % des importations de pétrole de la Chine et du Japon) · nationale (environ 60 % du pétrole chinois).",
         beats=[
        "{mk}Troisième idée. Un détroit comme Malacca est un point de passage stratégique à plusieurs échelles à la fois. Regarde : entre l'océan Indien et le Pacifique. "
        "Environ neuf cent quarante kilomètres de long, et seulement trois kilomètres de large environ au plus étroit. "
        "C'est la voie maritime la plus courte entre les deux océans, qui relie le Moyen-Orient à la Chine, au Japon et à la Corée du Sud.",
        "{-mk}{ech}Trois échelles, donc. {ech.1}L'échelle mondiale : entre un quart et un tiers du commerce mondial, selon les sources. Les passages de navires sont passés de cinquante-cinq mille neuf cent cinquante-sept en 2000, "
        "à quatre-vingt-quatre mille quatre cent cinquante-six en 2017. "
        "{ech.2}L'échelle régionale, l'Asie orientale : la Chine et le Japon en dépendent pour quatre-vingts pour cent de leurs importations de pétrole. "
        "{ech.3}Et l'échelle nationale : le pétrole de la Chine. La Chine voit dans cette dépendance son principal défi géopolitique en matière de détroits.",
        "{-ech}{sg}À son extrémité sud, Singapour, deuxième port à conteneurs du monde : trente-trois virgule soixante-sept millions d'EVP en 2017. "
        "{sg.1}Et juste à côté, deux autres géants, la même année : Port Klang, treizième mondial, et Tanjung Pelepas, dix-neuvième.",
        "{mk2}L'exemple, en chiffres. {mk2.1}Chaque jour, plus de deux cents navires traversent le détroit. "
        "{mk2.2}Ils transportent vingt-neuf pour cent de tout le pétrole acheminé par mer, {mk2.3}vingt-cinq pour cent des marchandises échangées dans le monde, "
        "{mk2.4}et environ soixante pour cent de tout l'approvisionnement de la Chine en pétrole. "
        "{-mk2}{-sg}Cela montre qu'un seul détroit étroit peut compter à la fois pour le commerce mondial et pour l'énergie d'un pays.",
    ], vis={
        "mk": dict(type="tableau", img="g1-carte-choke-fr", de=[1.3, .7, .45], a=[2.4, .72, .45],
                   legende=CARTE_LEG.format("le pétrole et les détroits · le détroit de Malacca")),
        "ech": dict(type="liste", titre="Malacca à trois échelles", cles=["Mondiale", "Régionale", "Nationale"], items=[
            "Mondiale : un quart à un tiers du commerce mondial · passages 55 957 (2000) → 84 456 (2017)",
            "Régionale : la Chine et le Japon en dépendent pour 80 % de leurs importations de pétrole",
            "Nationale : le pétrole chinois, principal défi géopolitique de la Chine en matière de détroits"], x=150, y=160, w=980),
        "sg": dict(type="tableau", img="g1-e3-singapore", de=[1.0, .5, .5], a=[1.15, .55, .55],
                   legende="Navires dans le détroit de Singapour · photo Bjoertvedt, Wikimedia Commons, CC BY-SA 4.0"),
        "mk2": dict(type="liste", titre="Le détroit de Malacca, chaque jour", petit=True, bande=True, x=60, y=120, w=600, items=[
            "Plus de 200 navires par jour", "29 % de tout le pétrole acheminé par mer", "25 % des marchandises échangées dans le monde",
            "Environ 60 % de l'approvisionnement de la Chine en pétrole"]),
    }),

    # ================================================================ II.2.4 : le pétrole et Ormuz
    dict(id="petrole", chap="II.2 · Les détroits du pétrole", fond="nuit", humeur="tension",
         retenir="Pétrole en transit, 2023 (millions de barils par jour) : Malacca 23,7 · Ormuz 20,9 · Suez 8,8 · Bab el-Mandeb 8,6 · Le Cap 6. Ormuz : environ un cinquième du pétrole mondial ; surveillé par les Gardiens de la révolution iraniens et la 5e flotte américaine (Bahreïn).",
         beats=[
        "{oi}Quatrième idée. L'approvisionnement mondial en pétrole dépend de quelques points de passage, avant tout Malacca et Ormuz. "
        "Le pétrole est la première marchandise échangée par mer. "
        "{-oi}{ol}{ol.1}{ol.2}Voici les chiffres de 2023, en millions de barils par jour. Malacca : vingt-trois virgule sept. Ormuz : vingt virgule neuf. {ol.3}Suez : huit virgule huit. "
        "{ol.4}Bab el-Mandeb : huit virgule six. {ol.5}Le cap de Bonne-Espérance : six. "
        "{ol.6}{ol.7}{ol.8}Et loin derrière, les détroits danois, les détroits turcs et Panama.",
        "{-ol}{hz}Ormuz est le plus sensible. {hz.1}Environ un cinquième du pétrole mondial y passe chaque jour. "
        "Et l'Iran menace de temps en temps de le fermer : en 2023, si les États-Unis aidaient directement Israël dans sa guerre contre le Hamas, "
        "ou s'ils durcissaient les sanctions contre l'Iran.",
        "{-hz}{hzp}L'exemple : le détroit d'Ormuz, la sortie du golfe Persique. "
        "Il est surveillé des deux côtés : par les bases navales des Gardiens de la révolution iraniens, et par la cinquième flotte américaine, basée à Bahreïn. "
        "Cela montre que le pétrole mondial dépend d'une poignée de passages étroits.",
    ], vis={
        "oi": dict(type="def", cles=["Malacca", "Ormuz"], terme="Le pétrole et les points de passage",
                   t="L'approvisionnement mondial en pétrole dépend de quelques points de passage, avant tout Malacca et Ormuz.",
                   etape="Le pétrole est la première marchandise échangée par mer", x=170, y=200, w=940),
        "ol": dict(type="graphe", titre="Pétrole en transit, 2023 (millions de barils par jour)", x=140, y=110, w=1000, h=520,
                   ax=dict(x=[0, 36], y=[0.3, 8.7], gx=[], gy=[], lx="", ly=""), el=hbarres(PETROLE_2023, "or", 36, 1000, ep=34)),
        "hz": dict(type="tableau", img="g1-carte-choke-fr", de=[1.6, .6, .36], a=[2.6, .61, .36],
                   legende=CARTE_LEG.format("le pétrole et les détroits · le détroit d'Ormuz")),
        "hzp": dict(type="tableau", img="g1-e3-hormuz", de=[1.0, .5, .45], a=[1.2, .55, .4],
                    legende="Le détroit d'Ormuz vu de l'espace · NASA (MODIS), domaine public"),
    }),

    # ================================================================ II.2.5 : la guerre aux points de passage
    dict(id="houthis", chap="II.2 · La guerre aux points de passage", fond="guerre", humeur="tension",
         retenir="Bab el-Mandeb, fin 2023 : attaques des Houthis → les navires passent par le Cap. 2023 → 2025 : Suez 8,8 → 4,9, Bab el-Mandeb 8,6 → 4,2, Le Cap 6 → 9,1. Janvier 2026 : CMA CGM renvoie trois services par le Cap.",
         beats=[
        "{def6}Cinquième idée. Parce que les points de passage sont étroits, c'est là que les conflits frappent le commerce. "
        "Des détroits stratégiques comme Gibraltar attirent bases militaires, piraterie et migrations. "
        "{def6.1}Et une seule crise peut détourner les navires du monde {!pendant des années}pendant des années.",
        "{-def6}{bm}L'exemple : Bab el-Mandeb. Fin 2023, les rebelles houthis du Yémen commencent à attaquer "
        "des navires marchands près du détroit. Et la route de Suez est en grande partie abandonnée… pour le cap de Bonne-Espérance.",
        "{-bm}{cap}Regarde le détour : tout le tour de l'Afrique. Et Djibouti, à l'entrée de la mer Rouge, "
        "qui accueille des bases militaires étrangères.",
        "{-cap}{dt}{dt.1}{dt.2}{dt.3}{dt.4}{dt.5}Le détour houthi, en chiffres : le pétrole en transit, en 2023 et en 2025. Suez : de huit virgule huit à quatre virgule neuf. "
        "{dt.6}{dt.7}{dt.8}Bab el-Mandeb : de huit virgule six à quatre virgule deux. Ils ont perdu environ la moitié de leur pétrole. "
        "{dt.9}{dt.10}{dt.11}Et le Cap : de six à neuf virgule un, une fois et demie plus.",
        "{-dt}Les armateurs choisissent alors entre le risque et le coût. CMA CGM, qui avait mené le retour vers Suez, a fait demi-tour en janvier 2026,",
        ("C", "compte tenu du contexte international complexe et incertain", "c_cma"),
        "{-c_cma}{fal}Elle a renvoyé trois services, la FAL 1, la FAL 3 et la MEX, par le Cap. "
        "{fal.1}Cela montre qu'une seule crise peut redessiner les routes maritimes du monde.",
    ], vis={
        "def6": dict(type="def", cles=["étroits", "Gibraltar", "années"], terme="Là où les conflits frappent le commerce",
                     t="Les points de passage sont étroits : guerres et attaques peuvent y détourner les navires du monde pendant des années.",
                     etape="Des détroits stratégiques comme Gibraltar attirent bases militaires, piraterie et migrations", x=170, y=200, w=940),
        "bm": dict(type="tableau", img="g1-carte-choke-fr", de=[1.6, .57, .42], a=[2.6, .58, .42],
                   legende=CARTE_LEG.format("le pétrole et les détroits · Bab el-Mandeb")),
        "cap": dict(type="tableau", img="g1-carte-routes-fr", de=[1.3, .55, .5], a=[1.7, .55, .55],
                    legende=CARTE_LEG.format("la maritimisation de l'économie mondiale · le détour par le Cap")),
        "dt": dict(type="graphe", titre="Le détour houthi : pétrole en transit, millions de barils par jour", x=300, y=110, w=680, h=520,
                   ax=AX_PAIRES, el=barres(DETOUR, "el", "ca", "2023", "2025", 124)),
        "c_cma": dict(type="cit", a="CMA CGM", o="janvier 2026 (traduction)", x=200, y=210, w=880),
        "fal": dict(type="note", terme="Janvier 2026 · de nouveau par le Cap", cles=["trois", "Cap"],
                    t="CMA CGM renvoie trois services (FAL 1, FAL 3, MEX) par le cap de Bonne-Espérance.",
                    etape="Une seule crise peut redessiner les routes maritimes du monde", x=170, y=200, w=940),
    }),

    # ================================================================ II.2.6 : usagers et riverains
    dict(id="riverains", chap="II.2 · Un détroit, deux regards", fond="nuit", humeur="calme",
         retenir="Les États usagers (Chine, Japon, États-Unis) voient un axe stratégique : libre circulation, sécurité. Les riverains voient une mer intérieure fragile et craignent les marines étrangères. Malacca : Malaisie, Indonésie et Singapour coopèrent (piraterie, pollution, brumes de fumée).",
         beats=[
        "{uvq}Sixième idée. Les États usagers et les États riverains ne voient pas un détroit de la même façon. La géographe Nathalie Fau l'a montré pour Malacca, en 2016. "
        "{-uvq}{uv}Les usagers, la Chine, le Japon, les États-Unis, y voient un axe stratégique de l'économie mondiale. Ils tiennent à la libre circulation, "
        "et à la sécurité de leurs navires face à la piraterie et au terrorisme. Dans une guerre entre les États-Unis et la Chine, le contrôle du détroit de Malacca serait vital.",
        "{uv.d}Les États riverains y voient autre chose : une mer intérieure, fragile, où se concentrent des populations qui vivent de la mer. "
        "Et ils craignent que des puissances militaires extérieures n'interviennent sous prétexte de sécurité, comme au large de la Somalie.",
        "{-uv}{coop}Sécuriser le détroit exige donc de la {!coopération}coopération. L'exemple : le détroit de Malacca. "
        "{coop.1}La Malaisie, l'Indonésie et Singapour le partagent, {coop.2}et ils en partagent les problèmes : la piraterie, la pollution, et les brumes de fumée des incendies de forêt.",
        "{coop.3}Cela montre que les États riverains d'un détroit doivent coopérer pour le sécuriser.",
        "{-coop}{kra}Autre exemple : l'isthme de Kra, en Thaïlande, où la Chine cherche une alternative. "
        "Mais un canal ne sera sans doute pas creusé, à cause de ses effets écologiques désastreux.",
    ], vis={
        "uvq": dict(type="question", t="Deux façons de voir un détroit"),
        "uv": dict(type="cols", g="Les États usagers", gq="Chine, Japon, États-Unis : un axe stratégique de l'économie mondiale ; libre circulation, sécurité face à la piraterie et au terrorisme",
                   d="Les États riverains", dq="une mer intérieure, fragile, peuplée de gens qui vivent de la mer ; crainte des marines étrangères, comme au large de la Somalie",
                   vs="≠", repere="D'après Nathalie Fau (2016) : deux regards sur Malacca"),
        "coop": dict(type="liste", titre="Le détroit de Malacca : trois riverains", items=[
            "La Malaisie, l'Indonésie et Singapour partagent le détroit", "… et ses problèmes : piraterie, pollution, brumes de fumée des incendies de forêt",
            "→ les riverains d'un détroit doivent coopérer pour le sécuriser"], marques=["1", "2", "→"], x=150, y=170, w=980),
        "kra": dict(type="note", terme="Aussi · l'isthme de Kra (Thaïlande)", cles=["alternative", "écologiques"],
                    t="La Chine y cherche une alternative à Malacca, mais un canal ne sera sans doute pas creusé.",
                    etape="À cause de ses effets écologiques désastreux", x=170, y=200, w=940),
    }),

    # ================================================================ II.2.7 : la piraterie
    dict(id="piraterie", chap="II.2 · La piraterie", fond="nuit", humeur="tension",
         retenir="Piraterie : golfe de Guinée, Asie du Sud-Est, golfe d'Aden. 439 incidents (2008) → pic de 668 (2011) → 375 (2020), en partie grâce aux patrouilles navales. 2025 : Asie du Sud-Est environ 90, golfe de Guinée 21.",
         beats=[
        "{def7}Septième idée. La piraterie, et le brigandage en mer, menacent la navigation près de quelques côtes et détroits : "
        "{def7.1}le golfe de Guinée, l'Asie du Sud-Est, autour de l'Indonésie, de Singapour et des Philippines, et le golfe d'Aden.",
        "{-def7}{pi}Combien d'incidents ? Le ministère français des Armées les recense. {pi.1}{pi.2}Quatre cent trente-neuf en 2008. "
        "{pi.3}{pi.4}Un pic de six cent soixante-huit en 2011. {pi.5}{pi.6}Puis environ trois cent soixante à trois cent quatre-vingts par an de 2016 à 2020 : "
        "trois cent soixante-quinze en 2020. En partie grâce aux patrouilles navales. Moins nombreux… mais encore nombreux.",
        "{-pi}{pm}Sur la carte, les losanges violets : les pays qui comptent le plus d'incidents. Le Nigeria, quarante-deux. L'Indonésie, trente-sept. Singapour, vingt-huit. "
        "Le Yémen, dix-huit. Le Ghana, seize. Les Philippines, quatorze.",
        "{-pm}{se}{se.1}Et en 2025, selon le Bureau maritime international, l'Asie du Sud-Est, autour de l'Indonésie et de Singapour, "
        "venait de loin en tête : environ quatre-vingt-dix incidents, quelque part entre quatre-vingt-cinq et quatre-vingt-quinze. "
        "{se.2}Contre vingt et un dans le golfe de Guinée, huit pour le sous-continent indien, huit au large de la Somalie, et cinq pour les Amériques. "
        "{se.3}Cela montre que la piraterie se concentre près des détroits et des côtes très fréquentés.",
    ], vis={
        "def7": dict(type="def", cles=["côtes", "détroits"], terme="La piraterie et le brigandage en mer",
                     t="Des attaques et des vols contre des navires, près de quelques côtes et détroits.",
                     etape="Le golfe de Guinée · l'Asie du Sud-Est (Indonésie, Singapour, Philippines) · le golfe d'Aden", x=170, y=200, w=940),
        "pi": dict(type="graphe", titre="Piraterie et brigandage : incidents dans le monde", x=330, y=110, w=620, h=520,
                   ax=dict(x=[0.35, 3.65], y=[0, 800], gx=[], gy=[200, 400, 600], lx="", ly="incidents"),
                   el=[dict(type="texte", x=1, y=-75, t="2008", c="iv"),
                       dict(type="droite", pts=[[1, 30], [1, 439 - 30]], c="el", ep=60, dur=1.0, lbl="439", lp=[1, 439 + 55]),
                       dict(type="texte", x=2, y=-75, t="2011", c="iv"),
                       dict(type="droite", pts=[[2, 30], [2, 668 - 30]], c="ca", ep=60, dur=1.0, lbl="668 · le pic", lp=[2, 668 + 55]),
                       dict(type="texte", x=3, y=-75, t="2020", c="iv"),
                       dict(type="droite", pts=[[3, 30], [3, 375 - 30]], c="el", ep=60, dur=1.0, lbl="375", lp=[3, 375 + 55])]),
        "pm": dict(type="tableau", img="g1-carte-choke-fr", de=[1.0, .5, .5], a=[1.4, .58, .45],
                   legende=CARTE_LEG.format("le pétrole et les détroits · la piraterie")),
        "se": dict(type="liste", titre="La piraterie en 2025 (Bureau maritime international)", items=[
            "Asie du Sud-Est : environ 90 incidents (entre 85 et 95), loin devant",
            "Golfe de Guinée 21 · sous-continent indien 8 · au large de la Somalie 8 · Amériques 5",
            "→ la piraterie se concentre près des détroits et des côtes très fréquentés"], marques=["1", "2", "→"], x=150, y=170, w=980),
    }),

    # ================================================================ II.3.1 : la pollution
    dict(id="pollution", chap="II.3 · Le transport maritime et la pollution", fond="nuit", humeur="calme",
         retenir="Transport maritime : 3 % des émissions de gaz à effet de serre, mais bien moins de CO2 par tonne-kilomètre que tout autre mode de transport. Un risque demeure : le X-Press Pearl, au large de Colombo, mai–juin 2021. Le CMA CGM Notre Dame fonctionne au GNL.",
         beats=[
        "{pc}Partie deux point trois : le défi de la durabilité. Première idée. Le transport maritime représente {!trois pour cent}trois pour cent des émissions de gaz à effet de serre. "
        "{pc.1}Et pourtant, il émet bien moins de CO2 par tonne-kilomètre que tout autre mode de transport.",
        "{-pc}{amel}{amel.1}Le transport maritime est devenu plus sobre en carburant, plus sûr et moins cher. Mais il peut encore progresser. "
        "Réduire la pollution dans les ports, pour les travailleurs et les habitants. {amel.2}Rendre les pétroliers plus sûrs, pour éviter les marées noires. "
        "{amel.3}Développer de nouveaux carburants verts, le méthanol vert, l'hydrogène. {amel.4}Et recycler les navires.",
        "{-amel}{xp}{xp.1}L'exemple : Colombo, au Sri Lanka, en mai et juin 2021. Le porte-conteneurs X-Press Pearl prend feu le vingt mai, et coule au large le deux juin, "
        "{xp.2}répandant des produits chimiques et des granulés de plastique sur la côte. {xp.3}Cela montre qu'un seul navire peut encore causer une grave pollution.",
        "{-xp}{lng}Aussi : le CMA CGM Notre Dame, construit en 2026, fonctionne au gaz naturel liquéfié, moins polluant que le fioul lourd.",
    ], vis={
        "pc": dict(type="mot", t="3 %", g="la part du transport maritime dans les émissions de gaz à effet de serre · bien moins de CO2 par tonne-km que tout autre transport", y=230, taille=170),
        "amel": dict(type="liste", titre="Quatre pistes pour un transport maritime plus propre", items=[
            "Réduire la pollution dans les ports, pour les travailleurs et les habitants", "Rendre les pétroliers plus sûrs, pour éviter les marées noires",
            "De nouveaux carburants verts : méthanol vert, hydrogène", "Recycler les navires"], x=170, y=150, w=940),
        "xp": dict(type="liste", titre="Colombo, Sri Lanka, mai–juin 2021", items=[
            "Le porte-conteneurs X-Press Pearl prend feu (20 mai) et coule au large (2 juin)",
            "Produits chimiques et granulés de plastique répandus sur la côte",
            "→ un seul navire peut encore causer une grave pollution"], marques=["1", "2", "→"], x=150, y=170, w=980),
        "lng": dict(type="tag", t="Aussi : le CMA CGM Notre Dame (2026) fonctionne au GNL", x=170, y=560, w=760, style="plus"),
    }),

    # ================================================================ II.3.2 : les aires marines protégées
    dict(id="amp", chap="II.3 · Les aires marines protégées", fond="nuit", humeur="calme",
         retenir="Les AMP limitent les activités humaines pour protéger la biodiversité. Objectif : 30 % de l'océan d'ici 2030 (COP15, Montréal, 2022). Nice, juin 2025 : de 8,4 % à environ 11 % (estimations françaises), mais le chalutage de fond reste autorisé dans beaucoup d'AMP.",
         beats=[
        "{def8}Deuxième idée. Les aires marines protégées, les AMP, limitent les activités humaines pour préserver la biodiversité. "
        "{def8.1}En 2022, la COP15 sur la biodiversité, à Montréal, a fixé l'objectif : protéger {!trente pour cent}trente pour cent de l'océan d'ici 2030.",
        "{-def8}Leur surface progresse. Mais lentement, et la protection est souvent faible : le chalutage de fond, qui traîne un filet sur le fond, reste autorisé dans beaucoup d'AMP.",
        "{mp}{mp.1}{mp.2}L'exemple : Nice, juin 2025, la Conférence des Nations unies sur l'océan. Selon des estimations françaises, ses annonces ont fait passer la part de l'océan couverte par des AMP "
        "de huit virgule quatre pour cent… {mp.3}{mp.4}à environ onze pour cent. {mp.5}{mp.6}Encore loin de l'objectif de trente. "
        "Et des associations de défense de l'environnement ont reproché à la France de prévoir peu de restrictions immédiates du chalutage de fond.",
        "{-mp}{li8}Cela montre que les AMP se multiplient… mais que la protection reste souvent faible.",
    ], vis={
        "def8": dict(type="def", cles=["biodiversité", "30 %"], terme="Les aires marines protégées (AMP)",
                     t="Des espaces marins où les activités humaines sont limitées, pour préserver la biodiversité.",
                     etape="COP15, Montréal, 2022 : protéger 30 % de l'océan d'ici 2030", x=170, y=200, w=940),
        "mp": dict(type="graphe", titre="Part de l'océan en aires marines protégées (%)", x=330, y=110, w=620, h=520,
                   ax=dict(x=[0.35, 3.65], y=[0, 36], gx=[], gy=[10, 20, 30], lx="", ly="%"),
                   el=[dict(type="texte", x=1, y=-3.4, t="avant Nice", c="iv"),
                       dict(type="droite", pts=[[1, 1.3], [1, 8.4 - 1.3]], c="te", ep=60, dur=1.0, lbl="8,4 %", lp=[1, 8.4 + 2.6]),
                       dict(type="texte", x=2, y=-3.4, t="après Nice", c="iv"),
                       dict(type="droite", pts=[[2, 1.3], [2, 11 - 1.3]], c="te", ep=60, dur=1.0, lbl="≈ 11 %", lp=[2, 11 + 2.6]),
                       dict(type="texte", x=3, y=-3.4, t="objectif 2030", c="iv"),
                       dict(type="droite", pts=[[3, 1.3], [3, 30 - 1.3]], c="or", ep=60, dur=1.0, lbl="30 %", lp=[3, 30 + 2.6])]),
        "li8": dict(type="question", t="Elles se multiplient… mais la protection reste faible."),
    }),

    # ================================================================ II.3.3 : le traité BBNJ
    dict(id="bbnj", chap="II.3 · Un traité pour la haute mer", fond="aube", humeur="lumiere",
         retenir="BBNJ, le traité sur la haute mer : adopté en 2023 ; 60 ratifications atteintes en septembre 2025 ; en vigueur en janvier 2026 : des AMP hors des ZEE. Exploitation des grands fonds : 37 pays pour un moratoire (juin 2025) contre les permis accélérés de Trump (avril 2025).",
         beats=[
        "{def9}Troisième idée. Parce que la haute mer n'appartient à personne, les États négocient des traités pour la protéger. "
        "Le principal : l'accord {!BBNJ}BBNJ, sur la biodiversité au-delà des juridictions nationales, qu'on appelle le traité sur la haute mer. "
        "{def9.1}Il permet de créer des aires marines protégées hors des ZEE.",
        "{-def9}{tr}Ses étapes. {tr.1}2022 : l'objectif de trente pour cent. {tr.2}2023 : le traité est adopté. {tr.3}Il lui fallait soixante ratifications pour entrer en vigueur : "
        "il les a atteintes en septembre 2025. {tr.4}Et il est entré en vigueur en janvier 2026.",
        "{-tr}{mine}L'autre bataille, c'est l'exploitation minière des grands fonds. {mine.g}En juin 2025, trente-sept pays ont demandé un moratoire, une pause : "
        "c'est la position de la France depuis 2022. {mine.d}Alors que Donald Trump avait ordonné, en avril 2025, d'accélérer les permis d'exploitation dans les eaux internationales.",
        "{-mine}{ni}L'exemple : Nice, juin 2025, la troisième Conférence des Nations unies sur l'océan. {ni.1}Soixante chefs d'État et de gouvernement s'y sont réunis, sans les États-Unis. "
        "{ni.2}Cinquante pays avaient ratifié le traité sur la haute mer, et une quinzaine d'autres se sont engagés à le faire. "
        "{ni.3}Cela montre que la protection de la haute mer dépend d'accords diplomatiques lents.",
    ], vis={
        "def9": dict(type="def", cles=["BBNJ", "hors"], terme="BBNJ · le traité sur la haute mer (2023)",
                     t="La biodiversité au-delà des juridictions nationales : un accord qui permet de créer des aires marines protégées hors des ZEE.",
                     etape="Parce que la haute mer n'appartient à personne, les États négocient des traités pour la protéger", x=170, y=200, w=940),
        "tr": dict(type="frise", items=[
            dict(nom="COP15", d=2022, q="30 % d'ici 2030"), dict(nom="BBNJ adopté", d=2023, q="le traité sur la haute mer"),
            dict(nom="60 ratifications", d=2025, q="septembre"), dict(nom="En vigueur", d=2026, q="janvier")]),
        "mine": dict(type="cols", g="Pour une pause", gq="Juin 2025 : 37 pays demandent un moratoire sur l'exploitation des grands fonds (position de la France depuis 2022)",
                     d="Pour des permis accélérés", dq="Avril 2025 : Donald Trump ordonne d'accélérer les permis d'exploitation dans les eaux internationales",
                     vs="≠", repere="L'exploitation des grands fonds : l'autre bataille de la haute mer"),
        "ni": dict(type="liste", titre="Nice, juin 2025 · la troisième Conférence des Nations unies sur l'océan", items=[
            "60 chefs d'État et de gouvernement, sans les États-Unis",
            "50 pays avaient ratifié le traité sur la haute mer ; une quinzaine d'autres s'y sont engagés",
            "→ la protection de la haute mer dépend d'accords diplomatiques lents"], marques=["1", "2", "→"], x=150, y=170, w=980),
    }),

    # ================================================================ à toi : un paragraphe argumenté
    dict(id="essai", chap="À toi · un paragraphe argumenté", fond="aube", humeur="calme",
         retenir="Un paragraphe : un jugement (en partie) · le conflit (attaques des Houthis → le Cap ; Ormuz menacé) · la coopération (les trois riverains de Malacca ; patrouilles navales : 668 → 375) · une conclusion qui répond à la question.",
         beats=[
        "{ex2}À toi. Voici une question problématisée, écrite pour cette vidéo. {!Dans quelle mesure}Dans quelle mesure les points de passage stratégiques sont-ils une source de conflits plutôt que de coopération ?",
        "{-ex2}{pa2}",
        ("P", 2.0),
        "{-pa2}{mod}Voici un paragraphe modèle. {mod.1}Les points de passage stratégiques ne sont qu'en partie une source de conflits, car les risques qu'ils concentrent obligent aussi les États à coopérer. "
        "{mod.2}D'un côté, leur étroitesse en fait des cibles : depuis la fin de 2023, les attaques des Houthis près de Bab el-Mandeb ont repoussé les navires vers le cap de Bonne-Espérance, "
        "et l'Iran menace de temps en temps de fermer le détroit d'Ormuz, par où passe environ un cinquième du pétrole mondial.",
        "{mod.3}De l'autre, ces mêmes dangers rapprochent les riverains : la Malaisie, l'Indonésie et Singapour doivent coopérer pour sécuriser le détroit de Malacca "
        "contre la piraterie, la pollution et les brumes de fumée ; et les patrouilles navales ont aidé la piraterie à reculer, d'un pic de six cent soixante-huit incidents en 2011 à trois cent soixante-quinze en 2020. "
        "{mod.4}Les points de passage concentrent donc les conflits, et c'est précisément pour cela qu'ils rendent la coopération nécessaire.",
    ], vis={
        "ex2": dict(type="exo", niveau="essay", titre="Dans quelle mesure les points de passage stratégiques sont-ils une source de conflits plutôt que de coopération ?",
                    src="Question écrite pour cette vidéo", enonce=["Un paragraphe : un jugement, des preuves de conflit, des preuves de coopération, une conclusion"]),
        "pa2": dict(type="pause", t="Rédige le paragraphe : un jugement, deux exemples de conflit, deux exemples de coopération, une conclusion.",
                    sous="Mets la vidéo en pause, écris-le sur une feuille, puis relance pour voir un modèle."),
        "mod": dict(type="liste", titre="Un paragraphe modèle", petit=True, items=[
            "Jugement : en partie seulement une source de conflits ; leurs risques obligent aussi à coopérer",
            "Conflit : attaques des Houthis près de Bab el-Mandeb (fin 2023) → le Cap ; l'Iran menace Ormuz",
            "Coopération : Malaisie, Indonésie, Singapour sécurisent Malacca ; patrouilles : 668 (2011) → 375 (2020)",
            "Conclusion : ils concentrent les conflits, donc ils rendent la coopération nécessaire"], x=130, y=140, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Récapitulatif", fond="nuit", humeur="calme", beats=[
        "{carte}Faisons le point. {carte.1}Les ZEE : deux cents milles marins de ressources pour l'État côtier, selon la convention signée en 1982 ; "
        "la France a la deuxième du monde, dix virgule sept millions de kilomètres carrés. "
        "{carte.2}Les points de passage : Suez, environ douze pour cent du commerce mondial ; Malacca, à trois échelles ; Ormuz, un cinquième du pétrole mondial ; "
        "et Bab el-Mandeb, où les attaques des Houthis ont envoyé les navires par le Cap. "
        "{carte.3}La haute mer : libre, mais mal contrôlée. {carte.4}Et la durabilité : des AMP à environ onze pour cent, loin des trente, "
        "et le traité sur la haute mer, en vigueur depuis janvier 2026.",
        ("P", 4.0),
        "{-carte}{fin}Prochain épisode : l'Arctique. Avec la fonte des glaces, de nouvelles routes s'ouvrent en haut du monde. Sont-elles les routes de l'avenir ?",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="ZEE · DÉTROITS · HAUTE MER", branches=[
            dict(t="II.1 · ZEE", items=["200 milles · convention de 1982", "France : 10,7 M de km²", "Jersey, mai 2021 : accès à la pêche"]),
            dict(t="II.2 · Points de passage", items=["Suez 12 % · Malacca", "Ormuz : 1/5 du pétrole", "Houthis → le Cap"]),
            dict(t="II.1 · Haute mer", items=["à aucun État", "un contrôle faible", "le Wei-Yu 18"]),
            dict(t="II.3 · Durabilité", items=["transport maritime : 3 % des GES", "AMP 8,4 % → 11 %", "BBNJ : en vigueur en 2026"])]),
        "fin": dict(type="mot", t="Prochain épisode : l'Arctique", g="Épisode 4 · la route de l'avenir ?", y=270, taille=88),
    }),
]

QUIZ = [
    dict(q="Jusqu'à quelle distance des côtes s'étend une zone économique exclusive ?",
         r=["200 milles marins", "12 milles marins", "24 milles marins", "350 milles marins"], ok=0, voir="def1",
         ex="12 milles, ce sont les eaux territoriales ; la ZEE, créée par la convention de 1982, va jusqu'à 200 milles."),
    dict(q="Dans sa ZEE, que ne peut PAS faire un État côtier ?",
         r=["Interdire le passage d'un navire étranger en règle", "Contrôler la pêche", "Contrôler les mines et le pétrole", "Exiger une licence des chalutiers étrangers"], ok=0, voir="cl1",
         ex="Une ZEE donne le contrôle des ressources, pas du passage."),
    dict(q="Qu'a menacé de faire la France lors de la querelle de pêche avec Jersey, en mai 2021 ?",
         r=["Couper l'électricité de l'île", "Fermer le tunnel sous la Manche", "Interdire Calais aux navires britanniques", "Envoyer son porte-avions"], ok=0, voir="jer",
         ex="95 % de l'électricité de Jersey arrive par trois câbles sous-marins venus de France."),
    dict(q="Quelle part du commerce mondial passe chaque année par le canal de Suez ?",
         r=["Environ 12 %", "Environ 50 %", "Environ 80 %", "Environ 3 %"], ok=0, voir="suz",
         ex="1,03 milliard de tonnes de marchandises en 2019, quatre fois plus que le canal de Panama."),
    dict(q="Quel point de passage a vu transiter le plus de pétrole en 2023 ?",
         r=["Le détroit de Malacca", "Le détroit d'Ormuz", "Le canal de Suez", "Le canal de Panama"], ok=0, voir="ol",
         ex="Malacca 23,7 millions de barils par jour, Ormuz 20,9."),
    dict(q="Pourquoi les navires sont-ils passés par le cap de Bonne-Espérance à partir de la fin de 2023 ?",
         r=["Les attaques des Houthis près de Bab el-Mandeb", "L'Ever Given bloquait Suez", "L'Égypte avait fermé le canal", "La piraterie au large de Singapour"], ok=0, voir="bm",
         ex="Entre 2023 et 2025, Suez et Bab el-Mandeb ont perdu environ la moitié de leur pétrole, le Cap en a gagné une fois et demie plus."),
    dict(q="Quels États partagent le détroit de Malacca et doivent coopérer pour le sécuriser ?",
         r=["La Malaisie, l'Indonésie et Singapour", "La Chine, le Japon et les États-Unis", "La Thaïlande, le Viêt Nam et les Philippines", "L'Inde, le Sri Lanka et le Yémen"], ok=0, voir="coop",
         ex="La Chine, le Japon et les États-Unis sont des usagers du détroit, pas des riverains."),
    dict(q="Que permet l'accord BBNJ, en vigueur depuis janvier 2026 ?",
         r=["Des aires marines protégées en haute mer, hors des ZEE", "Des permis d'exploitation des grands fonds", "Des ZEE élargies à 350 milles", "L'interdiction de toute pêche"], ok=0, voir="def9",
         ex="Le traité sur la haute mer, adopté en 2023, a atteint ses 60 ratifications en septembre 2025."),
]

CREDITS = [
    "Cartes : dessinées pour le chapitre à partir des données Natural Earth (synthèse du thème ; le pétrole et les détroits ; la maritimisation de l'économie mondiale ; la puissance maritime française).",
    "Photographie : l'Ever Given dans le canal de Suez, mars 2021 (NASA, Station spatiale internationale ; Wikimedia Commons, domaine public).",
    "Photographie : navires dans le détroit de Singapour (Bjoertvedt, Wikimedia Commons, CC BY-SA 4.0).",
    "Photographie : le détroit d'Ormuz vu de l'espace (NASA, MODIS Land Rapid Response Team ; Wikimedia Commons, domaine public).",
    "Citation de CMA CGM (janvier 2026) en traduction française.",
    "Musique : originale. Voix : synthétique (produite localement avec Qwen3-TTS).",
]
