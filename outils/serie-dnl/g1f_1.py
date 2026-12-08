"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 1 : « Un monde maritime ».

Traduction et adaptation de g1_1.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md :
histoire-géographie classique de Terminale, sans mention de la DNL ni de l'épreuve en anglais ; mêmes scènes, mêmes
visuels, mêmes repères ; cartes en français (dnl/serie/img/g1-carte-*-fr.jpg).
Chaîne : outils/serie-philo/generer.py g1f_1 ; sortie dans dnl/serie/ (g1f-1.*).
Plan de la série : 1 Un monde maritime · 2 Les richesses de la mer et son réseau caché · 3 ZEE, détroits et haute mer ·
4 L'Arctique · 5 Revendications et puissance navale · 6 La France, une grande puissance maritime · 7 La géographie à
l'épreuve · 8 Récapitulatif.
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-1"
NOTION = "Les espaces maritimes"
NUM = 1
TITRE = "Un monde maritime"
SUIVANT = "Épisode 2 · Les richesses de la mer et son réseau caché"
RYTHME = "vivant"
PRONONCIATION = {"A380": "A trois cent quatre-vingts", "Covid-19": "Covid dix-neuf", "FAL 1": "FAL un", "FAL 3": "FAL trois", "CMA CGM": "cé-èm-a cé-gé-èm",
                 "CMA": "cé-èm-a", "CGM": "cé-gé-èm", "GNL": "gé-ène-èl", "FTN": "èf-té-ène", "MSC": "èm-èss-cé", "ANL": "a-ène-èl", "APL": "a-pé-èl",
                 "HMM": "ache-èm-èm", "ONE": "Ouane", "H&M": "ache et ème", "MEX": "mèx",
                 "EVP": "é-vé-pé", "CNUCED": "Cnucède", "Yangshan": "Yang-chane", "Waigaoqiao": "Waï-gao-tchiao",
                 "Donghai": "Dong-haï", "Chancay": "Tchann-kaï", "Pasir Panjang": "Pa-sir Pann-djang",
                 "Yangzijiang": "Yang-dzeu-tsiang", "Ningbo-Zhoushan": "Ning-bo Djo-chane", "Zhoushan": "Djo-chane",
                 "Qingdao": "Tching-dao", "Guangzhou": "Gouang-djo", "Shenzhen": "Chenn-djenn", "Yantian": "Yann-tiènn",
                 "Tianjin": "Tiann-djinn", "Xi Jinping": "Si Djinn-ping", "Houthis": "Houtis", "Valemax": "Valé-max",
                 "Hedland": "Hèd-lannde", "Maersk": "Mèrsk", "Hapag-Lloyd": "Hapag-Lloïd", "Ki-moon": "Ki-moune",
                 "Newark": "Niou-arc", "McLean": "Mac-Lîne", "Evergreen": "Évergrine", "Unilever": "Unilévère",
                 "Busan": "Bou-sann"}

def nb(v):
    """Nombre à la française pour l'écran : virgule décimale."""
    return f"{v:g}".replace(".", ",")

MAP_ROUTES = "Carte : routes maritimes · données Natural Earth"

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="aube", humeur="mystere", carton=False,
         retenir="80 % du commerce mondial, en volume, passe par la mer. La mer est l'autoroute de la mondialisation, et un enjeu de puissance.",
         beats=[
        "{q1}Quatre-vingts pour cent. C'est la part du commerce mondial, en volume, qui passe par la mer. Pas par avion. Pas par le train. Par bateau.",
        "{-q1}{q2}Voici donc les deux questions de cette série. La mer est-elle le vrai moteur de la mondialisation ? "
        "Et pourquoi les océans sont-ils devenus un enjeu de puissance entre les États ?",
        "{-q2}{plan}La série couvre tout le thème, en huit épisodes. {plan.1}Aujourd'hui : un monde maritime. Des navires, des boîtes et des ports. "
        "{plan.2}Ensuite, les richesses de la mer, et son réseau caché de câbles. {plan.3}Les zones économiques exclusives, les détroits et la haute mer. "
        "{plan.4}L'Arctique : la route de l'avenir ? {plan.5}Les revendications et la puissance navale. {plan.6}La France, une grande puissance maritime. "
        "{plan.7}Puis un épisode réservé à l'épreuve, {plan.8}et un récapitulatif final.",
        "{-plan}{titre}",
        ("P", 3.0),
    ], vis={
        "q1": dict(type="question", t="80 % du commerce mondial passe par la mer."),
        "q2": dict(type="question", t="Pourquoi les océans sont-ils devenus un enjeu de puissance ?"),
        "plan": dict(type="liste", titre="Les espaces maritimes · huit épisodes", items=[
            "Un monde maritime : navires, boîtes, ports", "Les richesses de la mer et son réseau caché",
            "ZEE, détroits et haute mer", "L'Arctique : la route de l'avenir ?", "Revendications et puissance navale",
            "La France, une grande puissance maritime", "La géographie à l'épreuve", "Récapitulatif"], x=170, y=70, w=940, petit=True),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 1", t="Un monde maritime",
                      sous="mondialisation · conteneurs · navires géants · ports"),
    }),

    # ================================================================ Intro.1 la mondialisation
    dict(id="mondialisation", chap="La mondialisation", fond="nuit", humeur="lumiere",
         retenir="Notion clé. Mondialisation : l'interconnexion croissante des personnes, des entreprises et des États à l'échelle du monde, qui les met aussi en concurrence.",
         beats=[
        "{def1}Commençons par une notion clé : la {!mondialisation}mondialisation. C'est le processus d'interconnexion croissante des personnes, "
        "des entreprises et des États à l'échelle du monde. Et n'oublie pas la seconde moitié de la définition : ces liens nouveaux les mettent aussi en concurrence.",
        "{def1.1}Pourquoi ce processus ? Surtout grâce aux progrès des transports et des communications, et au libre-échange. "
        "Et la mondialisation a accéléré la croissance du commerce international, et des échanges culturels.",
        "{-def1}{ban}Alors, qu'est-ce qui en transporte l'essentiel ? La mer. Le vingt-neuf septembre 2016, "
        "le secrétaire général des Nations unies, Ban Ki-moon, l'a dit en une phrase.",
        "{-ban}",
        ("C", "le transport maritime est l'épine dorsale du commerce mondial et de l'économie mondiale", "c_ban"),
        "{-c_ban}{-ban}{ph1}Voici à quoi ressemble cette épine dorsale. Pasir Panjang, à Singapour : un terminal du deuxième "
        "port à conteneurs du monde. Regarde où il se trouve : à la pointe sud de la péninsule malaise, entre l'océan Indien et le Pacifique.",
        "Cela montre que la mondialisation relie le monde par quelques grands hubs portuaires.",
    ], vis={
        "def1": dict(type="def", cles=["interconnexion", "concurrence"], terme="Notion clé · La mondialisation",
                     t="Le processus d'interconnexion croissante des personnes, des entreprises et des États à l'échelle du monde, qui les met aussi en concurrence.",
                     etape="Pourquoi : de meilleurs transports et communications, le libre-échange · Résultat : plus de commerce, plus d'échanges culturels", x=170, y=190, w=940),
        "ban": dict(type="mot", t="29 septembre 2016", g="Ban Ki-moon, secrétaire général des Nations unies", y=240, taille=84),
        "c_ban": dict(type="cit", a="Ban Ki-moon", o="Secrétaire général de l'ONU, 29 septembre 2016 (traduction)", x=200, y=200, w=880),
        "ph1": dict(type="tableau", img="g1-e1-pasirpanjang", de=[1.0, .5, .5], a=[1.18, .45, .45],
                    legende="Un porte-conteneurs au terminal de Pasir Panjang, Singapour (photo : Wzhkevin, Wikimedia Commons, CC BY-SA 4.0)"),
    }),

    # ================================================================ Intro.2 autoroute et enjeu
    dict(id="enjeu", chap="Une autoroute, et un enjeu", fond="nuit", humeur="mystere",
         retenir="Les mers sont à la fois l'autoroute de la mondialisation et un enjeu géopolitique. Cinq parties : maritimisation, enjeux géostratégiques, nouvelles routes, conflits, la France.",
         beats=[
        "{cols1}La mer joue donc deux rôles à la fois. {cols1.g}C'est l'autoroute de la mondialisation : elle porte l'essentiel du commerce mondial. "
        "{cols1.d}Et c'est un enjeu géopolitique : les États se disputent son contrôle.",
        "{-cols1}{five}C'est pourquoi le thème a cinq parties. {five.1}Un : la maritimisation de l'économie mondiale. "
        "{five.2}Deux : l'importance géostratégique des espaces maritimes. {five.3}Trois : l'émergence de nouvelles routes maritimes. "
        "{five.4}Quatre : les conflits géopolitiques dans les espaces maritimes. {five.5}Et cinq : la France, une grande puissance maritime.",
        ("P", 0.8),
        "{-five}{q3}Mais la mer peut-elle vraiment être aussi politique ? Voici un cas étrange.",
        "{-q3}{scs}Viêt Nam, 2023. Le film Barbie est interdit. Pourquoi ? Parce qu'une de ses cartes semblait montrer la ligne en neuf traits de la Chine : "
        "la revendication de Pékin sur la plus grande partie de la mer de Chine méridionale.",
        "{bar}Cela montre que la mer est si politique qu'une simple carte de dessin animé devient un enjeu géopolitique.",
    ], vis={
        "cols1": dict(type="cols", g="Une autoroute", gq="la mer porte l'essentiel du commerce mondial", d="Un enjeu",
                      dq="les États se disputent son contrôle", vs="+"),
        "five": dict(type="liste", titre="Le thème en cinq parties", items=[
            "La maritimisation de l'économie mondiale", "L'importance géostratégique des espaces maritimes",
            "L'émergence de nouvelles routes maritimes", "Les conflits géopolitiques dans les espaces maritimes", "La France, une grande puissance maritime"],
            x=170, y=130, w=940),
        "q3": dict(type="question", t="La mer peut-elle vraiment être aussi politique ?"),
        "scs": dict(type="tableau", img="g1-carte-scs-fr", de=[1.0, .5, .45], a=[1.45, .5, .45],
                    legende="Carte : mer de Chine méridionale · données Natural Earth"),
        "bar": dict(type="note", terme="Viêt Nam, 2023", cles=["Barbie", "neuf traits"],
                    t="Le film Barbie est interdit : une de ses cartes semblait montrer la « ligne en neuf traits » de la Chine.",
                    etape="Même une carte de dessin animé devient un enjeu géopolitique.", x=170, y=430, w=940),
    }),

    # ================================================================ I.1.1 80 %
    dict(id="quatrevingts", chap="Pourquoi la mer ?", fond="nuit", humeur="lumiere",
         retenir="Commerce maritime : 80 % du commerce mondial en volume ; environ 6 milliards de tonnes chargées en 2000, près de 12 milliards au début des années 2020. Trois centres : Amérique du Nord, Asie orientale, Europe occidentale.",
         beats=[
        "{m80}Première partie : la maritimisation de l'économie mondiale. Elle commence par le chiffre à connaître par cœur. "
        "{!80 %}Quatre-vingts pour cent du commerce mondial, en volume, passe par la mer.",
        "{-m80}{q4}Pourquoi autant ? Parce qu'il n'y a tout simplement pas d'autre solution. Pour transporter de grandes quantités de marchandises sur de longues distances, "
        "rien ne remplace le navire. Le transport maritime, c'est le sang de l'économie mondiale.",
        "{-q4}{gr1}Et il ne cesse de grandir. Depuis les années 1960, le commerce maritime a énormément augmenté. "
        "{gr1.1}Les marchandises chargées sur les navires du monde entier : environ six milliards de tonnes en 2000. {gr1.2}Près de douze milliards au début des années 2020, "
        "selon la CNUCED. Presque le double. {gr1.3}Avec seulement deux creux : la crise de 2009, et la pandémie de Covid-19, en 2020.",
        "{-gr1}{map1}Et où naviguent ces navires ? Surtout entre les trois centres de l'économie mondiale. "
        "Sur cette carte, en beige : l'Amérique du Nord, l'Europe occidentale… et l'Asie orientale. Les navires géants les relient, "
        "et la route principale de toutes est celle qui va d'Asie en Europe.",
        "{-map1}{vm}Un navire montre pourquoi la mer n'a pas de rivale. Les minéraliers Valemax. Chacun transporte environ quatre cent mille tonnes "
        "de minerai de fer, des ports brésiliens aux aciéries chinoises, à travers l'Atlantique et l'océan Indien. "
        "{vm.1}Cela montre que seuls les navires peuvent déplacer de telles charges sur de telles distances.",
    ], vis={
        "m80": dict(type="mot", t="80 %", g="du commerce mondial, en volume, passe par la mer", y=230, taille=150),
        "q4": dict(type="question", t="Pourquoi par la mer ?"),
        "gr1": dict(type="liste", titre="Marchandises chargées sur les navires du monde (CNUCED)", items=[
            "2000 : environ 6 milliards de tonnes", "Début des années 2020 : près de 12 milliards de tonnes", "Deux creux : la crise de 2009, le Covid-19 (2020)"],
            x=170, y=150, w=940),
        "map1": dict(type="tableau", img="g1-carte-routes-fr", de=[1.0, .5, .45], a=[1.12, .52, .38], legende=MAP_ROUTES),
        "vm": dict(type="note", terme="Minéraliers Valemax · Brésil → Chine", cles=["400 000", "fer"],
                   t="Environ 400 000 tonnes de minerai de fer par navire, des ports brésiliens aux aciéries chinoises.",
                   etape="Seuls les navires déplacent de telles charges sur de telles distances.", x=170, y=200, w=940),
    }),

    # ================================================================ I.1.2 la flotte
    dict(id="flotte", chap="Une flotte spécialisée", fond="nuit", humeur="calme",
         retenir="La flotte est spécialisée. En tonnage, les matières premières dominent : vrac sec 43 % et pétroliers 28 % en 2024. Le grand changement depuis 1980 : les porte-conteneurs, d'une part infime à 14 %.",
         beats=[
        "{fl}La flotte mondiale n'est pas faite d'un seul type de navire. Elle est spécialisée. {fl.1}Les porte-conteneurs. {fl.2}Les pétroliers, et les chimiquiers. "
        "{fl.3}Les vraquiers. {fl.4}Les méthaniers, qui transportent le gaz naturel liquéfié. {fl.5}Les rouliers, pour les véhicules. {fl.6}Et les cargos classiques.",
        "{-fl}{gf}Lesquels pèsent le plus ? Voici la part de chaque type dans la capacité de la flotte mondiale, en tonnes de port en lourd, en 1980 et en 2024. "
        "{gf.1}Les pétroliers : la moitié de la flotte en 1980… seulement vingt-huit pour cent en 2024. "
        "{gf.2}Le vrac sec, minerai de fer, céréales, charbon : de vingt-sept à quarante-trois pour cent. "
        "{gf.3}Les cargos classiques s'effondrent, de dix-sept à quatre. {gf.4}Et les porte-conteneurs : d'une part infime… à quatorze pour cent.",
        "L'essor du porte-conteneurs est le grand changement depuis 1980. Mais en tonnage, ce sont toujours les matières premières qui dominent.",
        "{-gf}{ph2}Voici d'où vient le vrac : un train de minerai de fer à Port Hedland, en Australie-Occidentale, le premier port d'exportation de vrac du monde. "
        "Il expédie plus de cinq cents millions de tonnes par an, presque uniquement du minerai de fer, chargé sur des vraquiers en route vers l'Asie.",
        "Cela montre que les matières premières transportées en vrac pèsent le plus dans le commerce maritime.",
    ], vis={
        "fl": dict(type="liste", titre="Une flotte spécialisée", items=[
            "Porte-conteneurs", "Pétroliers et chimiquiers", "Vraquiers : minerai de fer, céréales, charbon", "Méthaniers (GNL)",
            "Rouliers : véhicules", "Cargos classiques"], x=170, y=110, w=940),
        "gf": dict(type="graphe", titre="Part de la capacité de la flotte mondiale (tpl), 1980 → 2024 · CNUCED", x=170, y=110, w=940, h=540,
                   ax=dict(x=[1972, 2052], y=[0, 55], gx=[1980, 2024], gy=[10, 20, 30, 40, 50], lx="", ly="% de la capacité"),
                   el=[dict(type="droite", pts=[[1980, 50], [2024, 28]], c="el", ep=5, lbl="Pétroliers 50 → 28 %", lp=[2038, 28]),
                       dict(type="droite", pts=[[1980, 27], [2024, 43]], c="vert", ep=5, lbl="Vrac sec 27 → 43 %", lp=[2037, 43]),
                       dict(type="droite", pts=[[1980, 17], [2024, 4]], c="or", ep=5, lbl="Cargos classiques 17 → 4 %", lp=[2039, 4]),
                       dict(type="droite", pts=[[1980, 2], [2024, 14]], c="sa", ep=5, lbl="Porte-conteneurs : infime → 14 %", lp=[2040, 15])]),
        "ph2": dict(type="tableau", img="g1-e1-porthedland", de=[1.0, .5, .5], a=[1.15, .55, .45],
                    legende="Un train de minerai de fer à Port Hedland, Australie-Occidentale (photo : Nachoman-au, Wikimedia Commons, CC BY-SA 3.0)"),
    }),

    # ================================================================ I.1.3 la conteneurisation
    dict(id="conteneur", chap="La boîte qui a changé le transport", fond="aube", humeur="lumiere",
         retenir="Notion clé. Conteneurisation : des boîtes métalliques standard qui passent du navire au camion et au train. Capacité en EVP (une boîte de 20 pieds, 6,1 m). Premier porte-conteneurs : l'Ideal X, 1956.",
         beats=[
        "{q5}Comment charger un navire vite… et pour pas cher ? Avec une boîte.",
        "{-q5}{def2}C'est la deuxième notion clé : la {!conteneurisation}conteneurisation. L'usage croissant d'un transport intermodal de marchandises "
        "dans des boîtes métalliques de taille standard, longues de vingt pieds, qui passent d'un mode de transport à l'autre : navire, camion, train. "
        "{def2.1}Intermodal, c'est le mot clé : la même boîte continue en train ou en camion, sans être ouverte.",
        "{-def2}{teu}Et une unité que tu verras partout : l'EVP, l'équivalent vingt pieds. "
        "Un EVP, c'est le volume d'une boîte de vingt pieds, longue de six mètres dix. ",
        "{-teu}{ix}Où tout a-t-il commencé ? En 1956, l'Ideal X navigue de Newark à Houston : c'est le premier porte-conteneurs. "
        "Il est exploité par un transporteur routier américain, Malcolm McLean. L'idée : des boîtes qui passent directement des camions au navire… puis de nouveau sur des camions à l'arrivée. "
        "{ix.1}Cela montre qu'une boîte standard a supprimé la lente manutention des marchandises entre les modes de transport.",
        "{-ix}{cr}Et la suite a suivi. {cr.1}La boîte standard a rendu le chargement rapide et bon marché. "
        "{cr.2}Les conteneurs se sont généralisés dans les années 1980. {cr.3}Et aujourd'hui, ils sont la base des chaînes d'approvisionnement mondiales.",
    ], vis={
        "q5": dict(type="question", t="Comment charger un navire vite et pour pas cher ?"),
        "def2": dict(type="def", cles=["intermodal", "standard", "passent"], terme="Notion clé · La conteneurisation",
                     t="L'usage croissant d'un transport intermodal de marchandises dans des boîtes métalliques standard (20 pieds), qui passent du navire au camion et au train.",
                     etape="La même boîte continue en train ou en camion sans être ouverte.", x=170, y=190, w=940),
        "teu": dict(type="mot", t="1 EVP", g="équivalent vingt pieds · une boîte de 20 pieds, longue de 6,1 m", y=240, taille=120),
        "ix": dict(type="note", terme="L'Ideal X · Newark → Houston, 1956", cles=["premier", "camions"],
                   t="Le premier porte-conteneurs, exploité par le transporteur routier américain Malcolm McLean : des boîtes qui passent directement des camions au navire, puis de nouveau sur des camions.",
                   etape="Une boîte standard supprime la lente manutention entre les modes de transport.", x=170, y=190, w=940),
        "cr": dict(type="liste", titre="D'un navire à un système", items=[
            "Un chargement rapide et bon marché", "Années 1980 : les conteneurs se généralisent", "Aujourd'hui : la base des chaînes d'approvisionnement mondiales"],
            x=170, y=170, w=940),
    }),

    # ================================================================ I.1.4 le gigantisme
    dict(id="gigantisme", chap="Le gigantisme", fond="nuit", humeur="tension",
         retenir="Gigantisme : les navires grandissent pour réduire le coût de chaque conteneur (environ 24 000 EVP). Les géants ne peuvent naviguer qu'entre la Chine et l'Europe, la seule route qui compte assez de ports capables de les accueillir.",
         beats=[
        "{m24}La logique est simple : plus le navire est grand, plus le coût de chaque conteneur baisse. Alors les navires ne cessent de grandir. "
        "Aujourd'hui, les plus grands porte-conteneurs transportent environ {!24 000 EVP}vingt-quatre mille EVP.",
        "{-m24}{top}Dans le classement de 2025, les dix plus grandes classes de navires transportent toutes entre vingt-trois mille "
        "et vingt-quatre mille trois cent quarante-six EVP, le record du MSC Irina.",
        "{-top}{gig}Qu'est-ce que ça représente, vraiment ? {gig.1}Plus long que quatre terrains de football, ou cinq Airbus A380. "
        "{gig.2}Plus grand que l'Empire State Building, ou la tour Eiffel. {gig.3}Une hélice de plus de dix mètres de diamètre. "
        "{gig.4}Un réservoir de gaz liquéfié qui pourrait contenir la statue de la Liberté. {gig.5}Un moteur aussi puissant que dix réacteurs d'A380. "
        "{gig.6}Et ses conteneurs, mis bout à bout, s'étendraient sur cent quarante et un kilomètres.",
        "{-gig}{nd}L'exemple : le CMA CGM Notre Dame, en service en 2026, sur la ligne Chine–Europe. {nd.1}Vingt-quatre mille EVP. "
        "{nd.2}Trois cent quatre-vingt-dix-neuf mètres de long, soixante et un mètres trente de large. {nd.3}Propulsé au GNL, le gaz naturel liquéfié. "
        "{nd.4}Construit en Chine, par Yangzijiang Shipbuilding. {nd.5}Et ce n'est que le premier de dix navires jumeaux. "
        "Cela montre que les navires grandissent, pour réduire le coût de chaque conteneur.",
        "{-nd}{map2}Mais il y a un hic. Ces géants ne peuvent naviguer qu'entre la Chine et l'Europe. Pourquoi ? "
        "Parce que c'est la seule route qui compte assez de ports capables de les accueillir.",
        "{-map2}{tr}Et les échanges vont dans les deux sens. {tr.g}L'Asie, première région manufacturière, envoie vers l'Europe des produits manufacturés, de l'électronique et de l'acier. "
        "{tr.d}L'Europe exporte vers l'Asie des machines, des produits chimiques, des médicaments, des produits alimentaires et du luxe… car l'Asie est aussi un grand marché.",
    ], vis={
        "m24": dict(type="mot", t="24 000 EVP", g="la capacité des plus grands porte-conteneurs", y=240, taille=120),
        "top": dict(type="note", terme="Les dix plus grandes classes de navires · classement 2025", cles=["23 000", "Irina"],
                    t="Toutes entre 23 000 et 24 346 EVP. Le record : le MSC Irina.",
                    etape="Les navires grandissent pour réduire le coût de chaque conteneur.", x=170, y=200, w=940),
        "gig": dict(type="liste", titre="Un porte-conteneurs géant", items=[
            "Plus long que 4 terrains de football, ou 5 Airbus A380", "Plus grand que l'Empire State Building ou la tour Eiffel",
            "Une hélice de plus de 10 m de diamètre", "Un réservoir de GNL qui pourrait contenir la statue de la Liberté",
            "Un moteur aussi puissant que 10 réacteurs d'A380", "Ses conteneurs, bout à bout : 141 km"], x=150, y=100, w=980),
        "nd": dict(type="liste", titre="Le CMA CGM Notre Dame (2026)", items=[
            "24 000 EVP", "399 m de long, 61,3 m de large", "Propulsé au GNL", "Construit en Chine par Yangzijiang Shipbuilding",
            "Le premier de dix navires jumeaux"], x=170, y=120, w=940),
        "map2": dict(type="tableau", img="g1-carte-routes-fr", de=[1.05, .5, .42], a=[1.75, .66, .36], legende=MAP_ROUTES),
        "tr": dict(type="cols", g="Asie → Europe", gq="produits manufacturés, électronique, acier", d="Europe → Asie",
                   dq="machines, produits chimiques, médicaments, alimentation, luxe", vs="⇄"),
    }),

    # ================================================================ I.1.5 les armateurs
    dict(id="armateurs", chap="Une poignée de géants", fond="nuit", humeur="tension",
         retenir="Un oligopole. Novembre 2026 (Alphaliner) : MSC 21,5 % de la capacité, Maersk 13,5 %, CMA CGM 12,9 %, COSCO 10,7 % ; ensemble, environ 59 %. CMA CGM (Marseille, fondée sous le nom de CMA en 1978 par Jacques Saadé) est troisième mondial.",
         beats=[
        "{q6}Et qui fait naviguer ces navires ? Une poignée d'entreprises.",
        "{-q6}{def3}Le transport par conteneurs est un {!oligopole}oligopole : il est concentré entre quelques entreprises géantes, européennes et asiatiques. "
        "{def3.1}Ce sont elles qui commandent les navires géants, et qui dessinent les routes.",
        "{-def3}{gc}Voici les quatre plus grandes, en novembre 2026. {gc.1}MSC, une entreprise suisse : sept millions quatre cent quatre-vingt mille EVP, vingt et un virgule cinq pour cent de la capacité mondiale. "
        "{gc.2}Maersk, au Danemark : quatre millions sept cent dix mille, treize virgule cinq pour cent. "
        "{gc.3}CMA CGM, en France : quatre millions quatre cent quatre-vingt mille, douze virgule neuf pour cent. "
        "{gc.4}Et COSCO Shipping, en Chine : trois millions sept cent mille, dix virgule sept pour cent. "
        "Fais l'addition : quatre entreprises, environ cinquante-neuf pour cent de la capacité mondiale. Plus de la moitié. "
        "Viennent ensuite Hapag-Lloyd, ONE, Evergreen, HMM, Yang Ming et ZIM.",
        "{-gc}{cma}Arrêtons-nous sur le numéro trois. CMA CGM, basée à Marseille : le premier armateur français de porte-conteneurs. "
        "Jacques Saadé fonde la CMA en 1978. Elle devient CMA CGM en 1996, en fusionnant avec la CGM, puis grandit en rachetant d'autres compagnies : Delmas, ANL, APL. Elle est aujourd'hui troisième mondiale. "
        "{cma.1}Le fils du fondateur, Rodolphe Saadé, président-directeur général, veut plus : en faire le deuxième armateur mondial d'ici 2027. "
        "Cela montre que quelques entreprises géantes dominent… et se disputent la première place.",
    ], vis={
        "q6": dict(type="question", t="Qui fait naviguer les navires ?"),
        "def3": dict(type="def", cles=["oligopole", "quelques"], terme="Un oligopole",
                     t="Le transport par conteneurs est concentré entre quelques entreprises géantes, européennes et asiatiques.",
                     etape="Elles commandent les navires géants et dessinent les routes.", x=170, y=200, w=940),
        "gc": dict(type="graphe", titre="Les quatre premiers armateurs de porte-conteneurs, novembre 2026 (millions d'EVP, Alphaliner)", x=150, y=120, w=980, h=500,
                   ax=dict(x=[0, 12], y=[0, 5], gx=[0, 2, 4, 6, 8, 10, 12], gy=[], lx="millions d'EVP", ly=""),
                   el=[dict(type="droite", pts=[[0, 4], [7.48, 4]], c="el", ep=40, lbl="MSC (Suisse) · 21,5 %", lp=[9.41, 4]),
                       dict(type="droite", pts=[[0, 3], [4.71, 3]], c="vert", ep=40, lbl="Maersk (Danemark) · 13,5 %", lp=[6.67, 3]),
                       dict(type="droite", pts=[[0, 2], [4.48, 2]], c="sa", ep=40, lbl="CMA CGM (France) · 12,9 %", lp=[6.52, 2]),
                       dict(type="droite", pts=[[0, 1], [3.70, 1]], c="or", ep=40, lbl="COSCO (Chine) · 10,7 %", lp=[5.55, 1])]),
        "cma": dict(type="note", terme="CMA CGM · Marseille", cles=["1978", "troisième"],
                    t="Fondée sous le nom de CMA par Jacques Saadé en 1978 ; CMA CGM depuis sa fusion avec la CGM en 1996, puis agrandie par des rachats (Delmas, ANL, APL). Premier armateur français de porte-conteneurs, troisième mondial.",
                    etape="Rodolphe Saadé, PDG : deuxième armateur mondial d'ici 2027 ?", x=170, y=190, w=940),
    }),

    # ================================================================ I.1.6 les ports
    dict(id="ports", chap="Les ports passent en Asie", fond="nuit", humeur="lumiere",
         retenir="Les ports à conteneurs se sont déplacés vers l'Asie orientale : en 2018, Shanghai 42 millions d'EVP, Singapour 36,6 ; Rotterdam, premier port européen, seulement 11e. Shanghai : 50 millions d'EVP en 2024, une première mondiale.",
         beats=[
        "{map3}Passons aux ports. Où sont les grands ports à conteneurs du monde ? Regarde cette carte : les plus grands sont en Asie orientale.",
        "{-map3}{hist}Ce n'est pas un hasard. {hist.1}Dès les années 1980, les politiques d'industrialisation tournées vers l'exportation à Hong Kong, "
        "à Taïwan et en Corée du Sud ont nourri la croissance du trafic de conteneurs. "
        "{hist.2}La Chine a suivi à la fin des années 1980 : d'abord dans le delta de la rivière des Perles, puis dans le delta du Yangzi, autour de Shanghai. "
        "Aujourd'hui, les ports du delta du Yangzi traitent environ un conteneur sur dix dans le monde. "
        "{hist.3}Pendant ce temps, la Northern Range européenne, la façade de la mer du Nord, était la première région à conteneurs du monde… jusqu'au milieu des années 1990, quand la Chine du Sud a pris la tête. "
        "{hist.4}Et en dix ans, Shanghai, Canton, Shenzhen, Qingdao et Ningbo ont rejoint Hong Kong, Busan et Singapour "
        "parmi les grands hubs maritimes du monde.",
        "{-hist}{gp}Regarde le classement de 2018, en millions d'EVP. {gp.1}Shanghai : quarante-deux. {gp.2}Singapour : trente-six virgule six. "
        "{gp.3}Puis Ningbo, {gp.4}Shenzhen, {gp.5}Canton, {gp.6}Busan, {gp.7}Hong Kong, {gp.8}Qingdao, {gp.9}Tianjin {gp.10}et Dubaï. "
        "{gp.11}Et le premier port européen ? Rotterdam… seulement onzième, avec quatorze virgule cinq.",
        "{-gp}{map4}L'exemple, c'est Shanghai. Le port a dépassé Singapour en 2010. Et en 2024, il est devenu le premier port du monde "
        "à traiter cinquante millions d'EVP en un an. Le premier port à conteneurs du monde, quinze années de suite. "
        "Cela montre que le centre du transport maritime mondial s'est déplacé vers la Chine.",
        "{-map4}{sg}Et Singapour reste un géant : relié à plus de six cents ports, il a traité trente-neuf millions d'EVP en 2023.",
    ], vis={
        "map3": dict(type="tableau", img="g1-carte-routes-fr", de=[1.0, .5, .45], a=[2.1, .76, .36], legende=MAP_ROUTES),
        "hist": dict(type="liste", titre="Comment les ports sont passés en Asie orientale", items=[
            "Années 1980 : industrialisation tournée vers l'exportation à Hong Kong, Taïwan, en Corée du Sud",
            "Fin des années 1980 : la Chine, delta des Perles puis delta du Yangzi (1 conteneur sur 10)",
            "Milieu des années 1990 : la Chine du Sud dépasse la Northern Range européenne",
            "En dix ans : Shanghai, Canton, Shenzhen, Qingdao, Ningbo rejoignent les grands hubs"], x=130, y=110, w=1020),
        "gp": dict(type="graphe", titre="Les premiers ports à conteneurs, 2018 (millions d'EVP)", x=150, y=100, w=980, h=560,
                   marges=[40, 26, 30, 40],
                   ax=dict(x=[0, 60], y=[0, 12], gx=[], gy=[], lx="", ly=""),
                   el=[dict(type="droite", pts=[[0, 11.5 - i], [v, 11.5 - i]], c=("ca" if n == "Rotterdam" else "el"), ep=24,
                            lbl=f"{n} {nb(v)}", lp=[v + (6.2 if len(n) > 8 else 4.9), 11.5 - i])
                       for i, (n, v) in enumerate([("Shanghai", 42), ("Singapour", 36.6), ("Ningbo", 26.4), ("Shenzhen", 25.7),
                                                   ("Canton", 21.9), ("Busan", 21.7), ("Hong Kong", 19.6), ("Qingdao", 19.3),
                                                   ("Tianjin", 16), ("Dubaï", 15), ("Rotterdam", 14.5)])]),
        "map4": dict(type="tableau", img="g1-carte-routes-fr", de=[1.9, .78, .34], a=[2.4, .78, .36], legende=MAP_ROUTES),
        "sg": dict(type="note", terme="Aussi · Singapour", cles=["600", "39"],
                   t="Relié à plus de 600 ports, il a traité 39 millions d'EVP en 2023.", x=170, y=220, w=940),
    }),

    # ================================================================ I.1.7 l'interface portuaire
    dict(id="interface", chap="Arrière-pays et avant-pays", fond="aube", humeur="calme",
         retenir="Un port est une interface entre un arrière-pays (la production) et un avant-pays (les marchés d'outre-mer). Les ports gagnent le large : Shanghai, du centre-ville à Waigaoqiao, puis à Yangshan.",
         beats=[
        "{cols2}Alors, qu'est-ce qu'un port, exactement ? Une interface. {cols2.g}D'un côté, l'arrière-pays : l'espace terrestre qu'il dessert, avec la production de ses usines. "
        "{cols2.d}De l'autre, l'avant-pays : les marchés d'outre-mer auxquels il est relié.",
        "{-cols2}{lit}Et les ports transforment les littoraux. {lit.1}Pour suivre le commerce des conteneurs, on construit au large de nouveaux ports en eau profonde. "
        "{lit.2}Ils sont de plus en plus automatisés : ce sont des ports intelligents. {lit.3}Et ils sont reliés à des ports fluviaux, à l'intérieur des terres. "
        "{lit.4}Cette concentration croissante des hommes et des activités sur les littoraux porte un nom : la {!maritimisation}maritimisation du monde. "
        "Et cette occupation du sol contribue aussi à la dégradation de l'environnement.",
        "{-lit}{st}L'exemple, c'est Shanghai, en trois étapes. {st.1}Au départ, le port est au centre-ville. "
        "{st.2}Puis il se déplace vers l'estuaire du Yangzi, à Waigaoqiao. "
        "{st.3}Et enfin il gagne le large, sur les îles artificielles de Yangshan, pour recevoir des navires dont le tirant d'eau atteint environ seize mètres.",
        "{-st}{ph3}Voici Yangshan : un port en eau profonde, construit sur des îles gagnées sur la mer.",
        "{-ph3}{ph4}Et voici son lien avec le continent : le pont de Donghai, un pont maritime de trente-deux kilomètres. "
        "Yangshan est associé à vingt-deux ports le long du Yangzi, dont seize dans le delta. "
        "Cela montre que les ports gagnent le large pour recevoir les navires géants.",
    ], vis={
        "cols2": dict(type="cols", g="Arrière-pays", gq="l'espace terrestre que dessert un port : production, usines", d="Avant-pays",
                      dq="les marchés d'outre-mer auxquels il est relié", vs="⇄"),
        "lit": dict(type="liste", titre="Comment les ports transforment les littoraux", cles=["maritimisation"], items=[
            "De nouveaux ports en eau profonde construits au large", "Des « ports intelligents » automatisés", "Reliés à des ports fluviaux à l'intérieur des terres",
            "Maritimisation : hommes et activités se concentrent sur les littoraux (dégradation de l'environnement)"], x=170, y=140, w=940),
        "st": dict(type="liste", titre="Shanghai : un port qui gagne le large", items=[
            "Le centre-ville", "L'estuaire : Waigaoqiao", "Au large : les îles artificielles de Yangshan (tirant d'eau jusqu'à ≈ 16 m)"],
            x=170, y=170, w=940),
        "ph3": dict(type="tableau", img="g1-e1-yangshan", de=[1.0, .5, .5], a=[1.2, .45, .55],
                    legende="Port de Shanghai, zone portuaire en eau profonde de Yangshan (photo : Alex Needham, Wikimedia Commons, domaine public)"),
        "ph4": dict(type="tableau", img="g1-e1-donghai", de=[1.0, .5, .5], a=[1.2, .6, .45],
                    legende="Le pont de Donghai, Shanghai (photo : Zhang 2008, Wikimedia Commons, domaine public)"),
    }),

    # ================================================================ à toi : Yangshan
    dict(id="yangshan", chap="À toi · pourquoi Yangshan ?", fond="aube", humeur="calme",
         retenir="Pourquoi Yangshan ? La croissance du trafic de conteneurs depuis 1991 · le gigantisme (16 m de tirant d'eau) · le manque de place en ville et dans l'estuaire · rester premier, concurrencer Singapour, desservir le Yangzi.",
         beats=[
        "{ex1}À toi. Une question sur l'exemple que nous venons de voir : {!pourquoi}pourquoi a-t-il fallu construire le port de Yangshan ? "
        "Et attention : on attend plusieurs réponses.",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{rep1}Voici une réponse possible, avec quatre raisons. {rep1.1}Un : la croissance du trafic de conteneurs depuis les réformes de 1991. "
        "L'ancien port ne pouvait pas suivre. {rep1.2}Deux : le gigantisme. Les très grands porte-conteneurs ont besoin d'eau profonde, seize mètres de tirant d'eau, "
        "que l'estuaire, peu profond et envasé, n'offrait pas. {rep1.3}Trois : le manque de place, en ville et dans l'estuaire : le port est donc parti au large. "
        "{rep1.4}Et quatre : rester le premier port du monde, concurrencer Singapour, et desservir l'arrière-pays du Yangzi.",
    ], vis={
        "ex1": dict(type="exo", niveau="quiz", titre="Pourquoi a-t-il fallu construire le port de Yangshan ?",
                    src="Question écrite pour cette vidéo", enonce=["Plusieurs réponses attendues : donne au moins trois raisons."]),
        "pa1": dict(type="pause", t="Pourquoi a-t-il fallu construire le port de Yangshan ? Trouve au moins trois raisons.",
                    sous="Mets la vidéo en pause, écris ta réponse, puis relance pour comparer."),
        "rep1": dict(type="liste", titre="Une réponse possible", items=[
            "Le trafic de conteneurs a grandi après les réformes de 1991 : l'ancien port ne suivait plus",
            "Le gigantisme : les navires géants ont besoin d'eau profonde (16 m de tirant d'eau), l'estuaire envasé ne l'offrait pas",
            "Plus de place en ville ni dans l'estuaire : le port est parti au large",
            "Rester le premier port du monde, concurrencer Singapour, desservir l'arrière-pays du Yangzi"], x=130, y=120, w=1020),
    }),

    # ================================================================ I.1.8 chaînes de valeur et NDIT
    dict(id="chaines", chap="Les chaînes de valeur", fond="nuit", humeur="lumiere",
         retenir="Le transport par conteneurs relie les chaînes de valeur mondiales et a façonné la NDIT : sièges sociaux dans les pays développés, usines près des ports des pays moins développés. La Chine décharge ≈ 2,6 milliards de tonnes, l'Australie en charge ≈ 1,5 milliard (2023).",
         beats=[
        "{def4}Pourquoi tant de marchandises traversent-elles les océans ? Parce que la production elle-même est éclatée à travers le monde. "
        "C'est une {!chaîne de valeur mondiale}chaîne de valeur mondiale : une production découpée en étapes, situées dans des pays différents. "
        "{def4.1}Et le commerce maritime relie ces étapes : il transporte matières premières et produits semi-finis vers les centres de production, "
        "puis livre les produits finis aux consommateurs.",
        "C'est le transport par conteneurs qui l'a rendu possible. Il a permis aux firmes transnationales, les FTN, de s'approvisionner et de produire partout dans le monde. "
        "Et il a façonné la nouvelle division internationale du travail. "
        "{-def4}{nidl}{nidl.g}Dans les pays développés : les bureaux et les sièges sociaux. "
        "{nidl.d}Près des ports des pays moins développés : les usines, pour profiter d'une main-d'œuvre moins chère. "
        "Pense à Unilever, H&M ou Apple : leurs sièges sont dans les pays développés, et Apple et H&M font fabriquer leurs produits dans les usines de leurs fournisseurs, près des ports d'Asie. Résultat : la maritimisation d'économies entières.",
        "{-nidl}{gca}Voici l'exemple. {gca.g}L'Australie est le pays qui charge le plus de marchandises sur les navires : environ un milliard et demi de tonnes en 2023, "
        "surtout du minerai de fer et du charbon… et une grande partie part vers la Chine. "
        "{gca.d}Et la Chine est celui qui en décharge le plus : environ deux milliards six cents millions de tonnes. Ce sont des chiffres de la CNUCED, publiés en 2025. "
        "Cela montre que les navires alimentent en matières premières le grand atelier du monde.",
    ], vis={
        "def4": dict(type="def", cles=["étapes", "pays"], terme="Chaîne de valeur mondiale",
                     t="Une production découpée en étapes, situées dans des pays différents.",
                     etape="Les navires portent matières premières et produits semi-finis vers les centres de production, puis les produits finis vers les consommateurs.",
                     x=170, y=200, w=940),
        "nidl": dict(type="cols", g="Pays développés", gq="bureaux et sièges sociaux", d="Pays moins développés",
                     dq="usines près des ports : main-d'œuvre moins chère (fournisseurs d'Apple et de H&M en Asie)", vs="↔",
                     repere="la nouvelle division internationale du travail (NDIT)"),
        "gca": dict(type="cols", g="Australie · charge le plus", gq="≈ 1,5 milliard de tonnes (2023) : minerai de fer et charbon, en grande partie pour la Chine",
                    d="Chine · décharge le plus", dq="≈ 2,6 milliards de tonnes (2023)", vs="→", repere="CNUCED, 2025"),
    }),

    # ================================================================ I.1.9 les États
    dict(id="etats", chap="Les États dessinent les routes", fond="nuit", humeur="tension",
         retenir="Les États façonnent les routes maritimes : la Chine, « thalassocratie commerciale », construit les Nouvelles Routes de la soie. Chancay (Pérou) : détenu à 60 % par COSCO, inauguré en novembre 2024, −20 % de temps et de coût vers Shanghai.",
         beats=[
        "{q7}Les routes commerciales sont-elles dessinées seulement par les entreprises ? Non. Les États les façonnent aussi.",
        "{-q7}{bri}Regarde la Chine. À cause de la domination de sa façade portuaire, on l'a qualifiée de {!thalassocratie commerciale}thalassocratie commerciale : "
        "une puissance dont la force repose sur la mer. {bri.1}La Chine intègre ses ports aux Nouvelles Routes de la soie, avec de nouvelles lignes vers des ports étrangers. "
        "{bri.2}Le but : sécuriser ses approvisionnements en matières premières et en produits alimentaires. "
        "{bri.3}En Amérique du Sud, par exemple, les nouvelles lignes rapportent du minerai de fer du Pérou, du lithium de Bolivie, du Chili et d'Argentine… et des fruits péruviens.",
        "{-bri}{map5}Et le symbole de cette stratégie se trouve ici, au Pérou : le port de Chancay. "
        "{chy}{chy.1}Il est détenu à soixante pour cent par l'entreprise chinoise COSCO. {chy.2}Il a été inauguré en novembre 2024, en présence de Xi Jinping. "
        "{chy.3}Et ses lignes directes vers Shanghai et Ningbo-Zhoushan réduisent de vingt pour cent la durée et le coût du trajet, par rapport aux routes qui font escale au Mexique.",
        "Cela montre que la Chine dessine de nouvelles routes pour sécuriser ses approvisionnements.",
    ], vis={
        "q7": dict(type="question", t="Qui dessine les routes commerciales ?"),
        "bri": dict(type="liste", titre="La Chine, une « thalassocratie commerciale »", cles=["Routes", "sécuriser"], items=[
            "Ses ports intégrés aux Nouvelles Routes de la soie", "Le but : sécuriser matières premières et produits alimentaires",
            "Amérique du Sud : minerai de fer (Pérou), lithium (Bolivie, Chili, Argentine), fruits péruviens"], x=170, y=150, w=940),
        "map5": dict(type="tableau", img="g1-carte-routes-fr", de=[1.0, .5, .45], a=[1.9, .25, .5], legende=MAP_ROUTES),
        "chy": dict(type="liste", titre="Chancay, Pérou", petit=True, bande=True, items=[
            "Détenu à 60 % par COSCO (Chine)", "Inauguré en novembre 2024, avec Xi Jinping",
            "Lignes directes vers Shanghai, Ningbo-Zhoushan : −20 % de temps et de coût"], x=700, y=150, w=540),
    }),

    # ================================================================ suivre un navire
    dict(id="navire", chap="Suivre un navire", fond="nuit", humeur="lumiere",
         retenir="FAL 1 : service hebdomadaire, 15 navires, 11 escales, un aller-retour de 105 jours ; vers l'Europe par Malacca, Bab el-Mandeb, Suez et Gibraltar ; retour par le cap de Bonne-Espérance, loin des attaques des Houthis.",
         beats=[
        "{ex2}Rassemblons maintenant tout cela, avec un seul navire : le CMA CGM Notre Dame. Quatre questions. "
        "{ex2.q1}Quel type de navire est-ce ? {ex2.q2}À qui appartient-il ? {ex2.q3}Quelle est sa route, combien de temps dure-t-elle, et quels détroits traverse-t-il ? "
        "{ex2.q4}Et que transporte-t-il, et pourquoi par la mer ?",
        "{-ex2}{a12}{a12.1}Un : un porte-conteneurs géant, l'un des plus grands du monde. "
        "{a12.2}Deux : il appartient à l'entreprise française CMA CGM, qui l'exploite, et il bat pavillon français… "
        "{a12.3}mais il a été construit en Chine.",
        "{-a12}{map6}Trois : la route. Il navigue sur la ligne French Asia Line 1, la FAL 1. {fal}{fal.1}Une boucle hebdomadaire, avec quinze navires "
        "{fal.2}et onze escales, parmi lesquelles Ningbo, Shanghai et Yantian en Chine, Singapour, Port Klang, Tanger Med… "
        "et en Europe du Nord, Southampton, Le Havre, Dunkerque et Gdansk. {fal.3}Un aller-retour dure cent cinq jours.",
        "{-fal}{-map6}{map7}Vers l'Europe, il traverse le détroit de Malacca, Bab el-Mandeb, le canal de Suez et le détroit de Gibraltar. "
        "Et le retour vers l'Asie ? Il contourne le cap de Bonne-Espérance, pour éviter la mer Rouge, où les Houthis attaquent les navires depuis la fin de 2023. "
        "En janvier 2026, CMA CGM a de nouveau fait passer trois de ses services par le Cap : la FAL 1, la FAL 3 et la MEX.",
        "{-map7}{a4}Quatre : que transporte-t-il ? {a4.g}Depuis la Chine : électronique, vêtements, meubles, jouets, machines, pièces automobiles, électroménager. "
        "{a4.d}Depuis l'Europe : machines, produits chimiques, médicaments, produits alimentaires et luxe. "
        "Et pourquoi par la mer ? Parce que la mer est le seul moyen de transporter de tels volumes sur de telles distances. Le gigantisme rend le coût par conteneur très bas. "
        "Et les conteneurs continuent ensuite en train ou en camion, sans être ouverts.",
    ], vis={
        "ex2": dict(type="exo", niveau="quiz", titre="Suivre le CMA CGM Notre Dame",
                    questions=["Quel type de navire est-ce ?", "À qui appartient-il ?",
                               "Quelle est sa route ? Combien de temps dure-t-elle ? Quels détroits traverse-t-il ?",
                               "Que transporte-t-il ? Pourquoi par la mer ?"]),
        "a12": dict(type="liste", titre="1 · Type   2 · Propriétaire", items=[
            "Un porte-conteneurs géant : 24 000 EVP, 399 m", "Propriété de CMA CGM, qui l'exploite ; pavillon français", "… construit en Chine"],
            x=170, y=170, w=940),
        "map6": dict(type="tableau", img="g1-carte-routes-fr", de=[1.0, .5, .45], a=[1.3, .62, .38], legende=MAP_ROUTES),
        "fal": dict(type="liste", titre="French Asia Line 1 (FAL 1)", petit=True, bande=True, items=[
            "Boucle hebdomadaire · 15 navires", "11 escales : Ningbo, Shanghai, Yantian, Singapour, Port Klang, Tanger Med, Southampton, Le Havre, Dunkerque, Gdansk…",
            "Aller-retour : 105 jours"], x=40, y=400, w=560),
        "map7": dict(type="tableau", img="g1-carte-routes-fr", de=[1.3, .6, .42], a=[1.8, .56, .52], legende=MAP_ROUTES),
        "a4": dict(type="cols", g="Depuis la Chine", gq="électronique, vêtements, meubles, jouets, machines, pièces automobiles, électroménager",
                   d="Depuis l'Europe", dq="machines, produits chimiques, médicaments, alimentation, luxe", vs="⇄",
                   repere="par la mer : d'énormes volumes, un faible coût par conteneur, des boîtes jamais ouvertes"),
    }),

    # ================================================================ à toi : un paragraphe argumenté
    dict(id="essay", chap="À toi · un paragraphe argumenté", fond="aube", humeur="calme",
         retenir="Question : quels sont les principaux facteurs qui organisent les flux du commerce maritime ? Quatre facteurs : la demande et la production · la technique · les ports et les détroits · la géopolitique et les États.",
         beats=[
        "{ex3}Passons à l'épreuve. Voici une question problématisée sur le thème : {!facteurs}quels sont les principaux facteurs qui organisent les flux du commerce maritime ?",
        "{-ex3}{fac}On peut trouver quatre facteurs, chacun avec un exemple. {fac.1}La demande et la production : l'Asie, atelier du monde ; la nouvelle division internationale du travail, "
        "avec Apple ou H&M. {fac.2}La technique : la conteneurisation et le gigantisme, avec le CMA CGM Notre Dame et ses vingt-quatre mille EVP. "
        "{fac.3}Les ports et les détroits : Shanghai et ses cinquante millions d'EVP ; Malacca, Suez. "
        "{fac.4}Et la géopolitique et les États : les attaques des Houthis, qui renvoient les navires par le Cap ; Chancay, et les Nouvelles Routes de la soie.",
        "{-fac}{pa2}",
        ("P", 2.0),
        "{-pa2}{mod}Voici un paragraphe modèle, écrit pour cette vidéo. {mod.1}La technique est un facteur majeur des flux du commerce maritime. "
        "{mod.2}D'abord, la conteneurisation : depuis l'Ideal X en 1956, la même boîte standard passe du navire au camion et au train, et les conteneurs se sont généralisés "
        "dans les années 1980. Ensuite, le gigantisme : les plus grands navires, comme le CMA CGM Notre Dame, transportent vingt-quatre mille EVP. "
        "{mod.3}Résultat : le coût de chaque conteneur baisse, et le commerce devient massif et bon marché. "
        "{mod.4}Mais la technique n'agit pas seule : les géants ne peuvent naviguer qu'entre la Chine et l'Europe, la seule route qui compte assez de ports capables de les accueillir. "
        "La technique explique donc l'ampleur du commerce maritime, mais ce sont les ports et la production asiatique qui décident où il va.",
    ], vis={
        "ex3": dict(type="exo", niveau="essay", titre="Quels sont les principaux facteurs qui organisent les flux du commerce maritime ?",
                    src="Une question problématisée sur le thème", enonce=["Quatre facteurs, un exemple chacun ; puis rédige un paragraphe."]),
        "fac": dict(type="liste", titre="Quatre facteurs · un exemple chacun", items=[
            "Demande et production : l'Asie, atelier du monde ; NDIT (Apple, H&M)",
            "La technique : conteneurisation, gigantisme (Notre Dame, 24 000 EVP)",
            "Ports et détroits : Shanghai 50 M d'EVP ; Malacca, Suez",
            "Géopolitique et États : attaques des Houthis → le Cap ; Chancay et les Routes de la soie"], x=130, y=120, w=1020),
        "pa2": dict(type="pause", t="Rédige un paragraphe sur le facteur technique : idée, exemple, explication, bilan.",
                    sous="Mets la vidéo en pause, écris-le sur une feuille, puis relance pour voir un modèle."),
        "mod": dict(type="liste", titre="Un paragraphe modèle", items=[
            "Idée : la technique est un facteur majeur", "Exemples : conteneurisation (Ideal X 1956 → années 1980) ; gigantisme (Notre Dame, 24 000 EVP)",
            "Explication : un coût par conteneur plus faible → un commerce massif et bon marché",
            "Bilan : les géants ont besoin de ports (Asie–Europe seulement) : ports et production asiatique décident où va le commerce"],
            x=130, y=120, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Récapitulatif", fond="nuit", humeur="calme",
         retenir="Un monde maritime : 80 % du commerce par la mer, des porte-conteneurs de 24 000 EVP, quelques entreprises, des ports en Asie orientale, des chaînes de valeur et des routes dessinées par les États.",
         beats=[
        "{carte}Faisons le point. {carte.1}La mondialisation est maritime : quatre-vingts pour cent du commerce mondial en volume, entre les trois centres de l'économie mondiale. "
        "{carte.2}Les navires : la conteneurisation, le gigantisme jusqu'à vingt-quatre mille EVP, et une poignée d'entreprises, MSC, Maersk, CMA CGM et COSCO. "
        "{carte.3}Les ports : ils se sont déplacés vers l'Asie orientale, Shanghai en tête, et ils gagnent le large, comme Yangshan. "
        "{carte.4}Et derrière les flux : les chaînes de valeur mondiales, la nouvelle division internationale du travail… et les États, comme la Chine à Chancay.",
        ("P", 4.0),
        "{-carte}{fin}Prochain épisode : les richesses de la mer. Les poissons, le pétrole et le gaz, les minerais… et un réseau caché sous les vagues.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="UN MONDE MARITIME", branches=[
            dict(t="Mondialisation", items=["interconnexion + concurrence", "80 % du commerce en volume", "trois centres"]),
            dict(t="Navires", items=["conteneurisation · EVP", "gigantisme : 24 000 EVP", "MSC · Maersk · CMA CGM · COSCO"]),
            dict(t="Ports", items=["Asie orientale : Shanghai 50 M d'EVP", "arrière-pays · avant-pays", "au large : Yangshan"]),
            dict(t="Chaînes et États", items=["chaînes de valeur · NDIT", "Australie → Chine", "Routes de la soie · Chancay"])]),
        "fin": dict(type="mot", t="Prochain épisode : les richesses de la mer", g="Épisode 2 · poissons, pétrole, minerais, câbles", y=270, taille=70),
    }),
]

QUIZ = [
    dict(q="Quelle part du commerce mondial, en volume, passe par la mer ?",
         r=["80 %", "50 %", "30 %", "95 %"], ok=0, voir="m80",
         ex="Rien ne remplace le navire pour transporter de grandes quantités de marchandises sur de longues distances."),
    dict(q="Qu'est-ce que la conteneurisation ?",
         r=["Transporter des marchandises dans des boîtes métalliques standard qui passent du navire au camion et au train", "Construire au large des ports toujours plus grands",
            "Transporter des matières premières en vrac", "Concentrer le transport maritime entre quelques entreprises"], ok=0, voir="def2",
         ex="Une notion clé : un transport intermodal dans des boîtes de 20 pieds ; la capacité se compte en EVP."),
    dict(q="Quel type de navire a la plus grande part de la capacité de la flotte mondiale en 2024 ?",
         r=["Les vraquiers de vrac sec (43 %)", "Les pétroliers (28 %)", "Les porte-conteneurs (14 %)", "Les cargos classiques (4 %)"], ok=0, voir="gf",
         ex="En tonnage, les matières premières dominent ; le grand changement depuis 1980 est l'essor du porte-conteneurs."),
    dict(q="Pourquoi les plus grands porte-conteneurs ne peuvent-ils naviguer qu'entre la Chine et l'Europe ?",
         r=["C'est la seule route qui compte assez de ports capables de les accueillir", "Ils sont trop lents pour le Pacifique",
            "Les autres routes sont fermées par des traités", "Ils ne transportent que du pétrole"], ok=0, voir="map2",
         ex="Le gigantisme fait baisser le coût par conteneur, mais les géants ont besoin de ports profonds."),
    dict(q="Quelle entreprise est troisième mondiale du transport par conteneurs ?",
         r=["CMA CGM (France)", "MSC (Suisse)", "Maersk (Danemark)", "COSCO (Chine)"], ok=0, voir="gc",
         ex="Fondée sous le nom de CMA par Jacques Saadé à Marseille en 1978, CMA CGM depuis 1996 ; MSC est premier, Maersk deuxième."),
    dict(q="En 2024, quel port est devenu le premier à traiter 50 millions d'EVP en un an ?",
         r=["Shanghai", "Singapour", "Rotterdam", "Ningbo"], ok=0, voir="map4",
         ex="Shanghai a dépassé Singapour en 2010 ; Rotterdam, premier port européen, n'était que 11e en 2018."),
    dict(q="Qu'est-ce que l'arrière-pays d'un port ?",
         r=["L'espace terrestre qu'il dessert, avec sa production", "Les marchés d'outre-mer auxquels il est relié",
            "L'eau profonde où mouillent les navires géants", "Le pont qui le relie au continent"], ok=0, voir="cols2",
         ex="L'avant-pays, ce sont les marchés d'outre-mer ; le port est l'interface entre les deux."),
    dict(q="Pourquoi le port de Chancay, au Pérou, compte-t-il pour la Chine ?",
         r=["Ses lignes directes vers Shanghai sécurisent les approvisionnements chinois, 20 % plus vite et moins cher", "C'est la principale base navale chinoise",
            "C'est le premier port à conteneurs du monde", "Il exporte des produits chinois vers le Mexique"], ok=0, voir="map5",
         ex="Détenu à 60 % par COSCO, inauguré en novembre 2024 : un exemple des Nouvelles Routes de la soie."),
]

CREDITS = [
    "Cartes : dessinées pour cette série à partir des données Natural Earth (domaine public).",
    "Photographies : terminal de Pasir Panjang, Singapour (Wzhkevin, Wikimedia Commons, CC BY-SA 4.0) ; train de minerai de fer à Port Hedland "
    "(Nachoman-au, Wikimedia Commons, CC BY-SA 3.0) ; port en eau profonde de Yangshan (Alex Needham, Wikimedia Commons, domaine public) ; "
    "le pont de Donghai (Zhang 2008, Wikimedia Commons, domaine public).",
    "Chiffres : CNUCED et les sources publiées citées à l'écran.",
    "Citation de Ban Ki-moon (29 septembre 2016) en traduction française.",
    "Musique : originale. Voix : synthétique.",
]
