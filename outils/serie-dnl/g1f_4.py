"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 4 : « L'Arctique : la route de l'avenir ? ».

Traduction et adaptation de g1_4.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md :
mêmes scènes, mêmes visuels, mêmes repères ; cartes en français (dnl/serie/img/g1-carte-*-fr.jpg).
Contenu : les trois routes de l'Arctique, leurs promesses et leurs contraintes, la rivalité des puissances, les brise-glace,
l'environnement et les peuples, le passage du Nord-Ouest, et un plan de réponse à la question de l'Arctique.
Citations de Gabriella Gricius (2021), Johanna Ikävalko, Niels Clemensen et de pêcheurs groenlandais (The Guardian,
30 janvier 2025) traduites de l'anglais, et présentées comme telles.
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-4"
NOTION = "Les espaces maritimes"
NUM = 4
TITRE = "L'Arctique : la route de l'avenir ?"
SUIVANT = "Épisode 5 · Revendications et puissance navale"
RYTHME = "vivant"
PRONONCIATION = {"Gricius": "Gri-ci-uss", "Ikävalko": "I-ka-val-ko", "Qujaukitsoq": "Kou-yaou-kit-sok",
                 "Vittus": "Vit-touss", "Clemensen": "Clé-mènn-senn", "Mourmansk": "Mour-mannsk",
                 "Christophe de Margerie": "Christophe de Marjeri", "Nuuk": "Nouk", "Béring": "Bé-ring",
                 "Royal Arctic Line": "Roï-al Ark-tik Laïne", "GNL": "gé-ène-èl", "The Guardian": "Ze Gar-dianne"}

CARTE_LEG = "Carte : {} · données Natural Earth"
ARCTIQUE = "les routes maritimes de l'Arctique"


def hbarres(cats, c, xmax, w_px, ep=34):
    """Barres horizontales (de haut en bas) : une droite épaisse par catégorie, l'étiquette donnée juste après le bout
    de la barre (centre de l'étiquette calculé d'après sa longueur : 11,5 px par caractère à 21 px)."""
    n, pxu, el = len(cats), (w_px - 86 - 26) / xmax, []
    for i, (lab, v, coul) in enumerate(cats):
        y = n - i
        demi = (len(lab) * 11.5 + 20) / 2 / pxu
        el.append(dict(type="droite", pts=[[0.55, y], [max(0.9, v), y]], c=coul or c, ep=ep, dur=0.8, lbl=lab,
                       lp=[max(0.9, v) + 0.6 + demi, y]))
    return el


# brise-glace (The Guardian, 30 janvier 2025 ; nucléaires : huit en 2026)
BRISE_GLACE = [("Russie : au moins 50", 50, "ca"), ("Russie, aptes à l'Arctique : au moins 13", 13, "ca"),
               ("Russie, nucléaires : 8 (2026)", 8, "ca"), ("Chine, adaptés à l'Arctique : 4", 4, "or"),
               ("Danemark : aucun (janvier 2025)", 0, "el")]

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="aube", humeur="mystere", carton=False, beats=[
        "{ph1}Août 2017. Un méthanier russe, construit pour le gaz naturel liquéfié, quitte la Norvège pour la Corée du Sud. "
        "Son nom : le Christophe de Margerie. Et il part vers le nord. Par le haut de la Russie.",
        "{q1}Aucun brise-glace devant lui. Six jours et demi pour traverser la route arctique : un record.",
        "{-q1}{q2}Alors, la glace ouvre-t-elle la route de l'avenir ? Et qui la contrôlera ?",
        "{-q2}{-ph1}{plan}Voici l'épisode quatre. {plan.1}D'abord, comment la fonte des glaces ouvre trois nouvelles routes. "
        "{plan.2}Puis ce que ces routes promettent… {plan.3}et ce qui les freine encore. "
        "{plan.4}Ensuite, la course à l'Arctique : les brise-glace, le Groenland, et les peuples qui y vivent. "
        "{plan.5}Et l'exemple du passage du Nord-Ouest, avec une question d'examen pour toi à la fin.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph1": dict(type="tableau", img="g1-e4-margerie", de=[1.0, .4, .55], a=[1.25, .3, .62],
                    legende="Le méthanier Christophe de Margerie · photo kremlin.ru, Wikimedia Commons, CC BY-SA 4.0"),
        "q1": dict(type="question", t="Six jours et demi. Aucun brise-glace.", bande=True),
        "q2": dict(type="question", t="La route de l'avenir ?", bande=True),
        "plan": dict(type="liste", titre="Épisode 4 · le plan", items=[
            "III.1 · La fonte des glaces ouvre trois nouvelles routes", "III.1 · Ce que promettent ces routes",
            "III.1 · Ce qui les freine encore", "III.1 · Brise-glace, Groenland et peuples de l'Arctique",
            "III.2 · Le passage du Nord-Ouest, et à toi"], x=170, y=130, w=940),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 4", t="L'Arctique : la route de l'avenir ?",
                      sous="Partie III · l'émergence de nouvelles routes maritimes"),
    }),

    # ================================================================ vue d'ensemble : la carte
    dict(id="carte", chap="Un nouvel océan", fond="nuit", humeur="lumiere",
         retenir="Notion clé · l'Arctique : la région polaire qui entoure le pôle Nord ; sa couverture de neige et de glace varie selon les saisons. Vu du pôle, c'est le raccourci entre l'Europe, l'Asie et l'Amérique du Nord.",
         beats=[
        "{syn}Regarde d'abord la carte de tout le thème. Les grandes autoroutes de la mer, en bleu épais, passent par le sud : par Suez, par Panama. "
        "Et tout en haut, un mince trait en pointillé : les routes de l'Arctique. Un trait encore mince. Mais c'est celui que tout le monde surveille.",
        "Souviens-toi de l'épisode précédent : ces routes du sud dépendent de quelques points de passage, Suez, Bab el-Mandeb, Malacca. "
        "Ferme Suez ou Bab el-Mandeb, et les navires font des milliers de milles de plus, par le cap de Bonne-Espérance. Une route par le haut du monde a donc de quoi tenter.",
        "{-syn}{arc}Tournons maintenant le globe, et regardons d'en haut, depuis le pôle Nord. "
        "Au centre, l'océan Arctique. Tout autour : la Russie, la Norvège, l'Islande, le Groenland, qui appartient au Danemark, le Canada et l'Alaska, aux États-Unis.",
        "Vu d'ici, on comprend tout de suite l'enjeu : l'Europe, l'Asie et l'Amérique du Nord sont toutes réunies autour du même océan. "
        "Le chemin le plus court entre elles ne passe pas par le sud. Il passe par le haut.",
        "{-arc}{def1}Voici donc la notion clé. L'Arctique, c'est {!la région polaire}la région polaire de la Terre qui entoure le pôle Nord. "
        "{def1.1}Et sa couverture de neige et de glace varie selon les saisons. C'est toute l'histoire de cet épisode : la glace change. "
        "Apprends cette définition par cœur : c'est une notion clé, et une définition en une phrase est la meilleure façon d'ouvrir une réponse sur l'Arctique.",
    ], vis={
        "syn": dict(type="tableau", img="g1-carte-synth-fr", de=[1.05, .5, .45], a=[1.7, .42, .12],
                    legende=CARTE_LEG.format("synthèse du thème · les routes de l'Arctique")),
        "arc": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.25, .5, .47], a=[1.45, .5, .45],
                    legende=CARTE_LEG.format(ARCTIQUE)),
        "def1": dict(type="def", cles=["polaire", "pôle", "saisons"], terme="Notion clé · l'Arctique",
                     t="La région polaire de la Terre qui entoure le pôle Nord.",
                     etape="Sa couverture de neige et de glace varie selon les saisons", x=170, y=200, w=940),
    }),

    # ================================================================ III.1.1 : trois routes
    dict(id="routes", chap="III.1 · Trois nouvelles routes", fond="nuit", humeur="lumiere",
         retenir="Le réchauffement climatique fait fondre la banquise et ouvre trois routes : la route maritime du Nord (passage du Nord-Est, le long de la Russie) · le passage du Nord-Ouest (archipel arctique canadien) · la route transpolaire (par le pôle, encore à venir). Août 2017 : le Christophe de Margerie, Norvège → Corée du Sud, 6,5 jours, sans brise-glace.",
         beats=[
        "{def2}Première idée. Le réchauffement climatique {!fait fondre la banquise}fait fondre la banquise de l'Arctique. "
        "{def2.1}Et en fondant, elle ouvre trois nouvelles routes maritimes. Suivons-les sur la carte.",
        "{-def2}{nsr}La première, en rouge : le passage du Nord-Est, qu'on appelle aussi la route maritime du Nord. Elle longe la côte de la Russie, "
        "du détroit de Béring, entre la Russie et l'Alaska, jusqu'aux bases russes de Mourmansk.",
        "{-nsr}{nwp}La deuxième, en bleu : le passage du Nord-Ouest. Il traverse l'archipel arctique canadien, "
        "un labyrinthe d'îles au nord du Canada, en direction du Groenland.",
        "{-nwp}{tps}Et la troisième, en tirets verts : la route transpolaire, tout droit par le pôle Nord. "
        "Celle-là appartient encore à l'avenir.",
        "{-tps}{rai}{rai.1}Une région longtemps jugée infranchissable suscite donc un intérêt nouveau. Pourquoi ? La chercheuse Gabriella Gricius, en 2021, en donne la liste. "
        "Des trajets plus courts. {rai.2}L'extraction des ressources. {rai.3}Les activités militaires. "
        "{rai.4}Et la navigation régionale, la pêche et le tourisme. {rai.5}La Russie, de son côté, construit et rénove des ports le long de sa côte. "
        "Ces routes ne sont donc pas de simples lignes sur une carte. Ce sont de vrais défis, et de vraies chances, pour toute la communauté internationale.",
        "{-rai}{ph2}Passons à l'exemple, le méthanier du début : la route maritime du Nord, en août 2017. "
        "{m17}{m17.1}Le méthanier russe Christophe de Margerie la traverse {m17.2}sans escorte de brise-glace, {m17.3}en six jours et demi, un record, de la Norvège à la Corée du Sud. "
        "{-m17}Cela montre que la fonte des glaces fait de l'Arctique une vraie route maritime.",
    ], vis={
        "m17": dict(type="liste", titre="La route maritime du Nord, août 2017", petit=True, bande=True, x=60, y=120, w=600, items=[
            "Le méthanier russe Christophe de Margerie", "Sans escorte de brise-glace", "Un record de 6,5 jours, Norvège → Corée du Sud"]),
        "def2": dict(type="def", cles=["fondre", "trois"], terme="Le réchauffement climatique et l'Arctique",
                     t="Le réchauffement climatique fait fondre la banquise de l'Arctique…", etape="… et ouvre trois nouvelles routes maritimes", x=170, y=200, w=940),
        "nsr": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.15, .5, .5], a=[1.9, .5, .56],
                    legende=CARTE_LEG.format(ARCTIQUE + " · la route maritime du Nord")),
        "nwp": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.15, .5, .45], a=[1.9, .52, .3],
                    legende=CARTE_LEG.format(ARCTIQUE + " · le passage du Nord-Ouest")),
        "tps": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.3, .5, .4], a=[1.9, .5, .45],
                    legende=CARTE_LEG.format(ARCTIQUE + " · la route transpolaire")),
        "rai": dict(type="liste", titre="Pourquoi les États veulent les nouvelles routes de l'Arctique (Gricius, 2021)",
                    cles=["courts", "ressources", "militaires", "pêche", "ports"], items=[
            "Des trajets plus courts entre l'Europe, l'Asie et l'Amérique du Nord", "L'extraction des ressources : minerais et combustibles",
            "Les activités militaires", "La navigation régionale, la pêche et le tourisme", "La Russie construit et rénove des ports le long de sa côte"],
                    x=150, y=130, w=980),
        "ph2": dict(type="tableau", img="g1-e4-margerie", de=[1.1, .45, .55], a=[1.3, .3, .62],
                    legende="Le méthanier Christophe de Margerie · photo kremlin.ru, Wikimedia Commons, CC BY-SA 4.0"),
    }),

    # ================================================================ III.1.2 : les promesses
    dict(id="promesses", chap="III.1 · Ce que promettent les routes", fond="nuit", humeur="lumiere",
         retenir="Avantages : un grand raccourci entre l'Europe, l'Asie et l'Amérique du Nord (grand intérêt pour la Chine) · d'immenses réserves de minerais et de combustibles pour le Canada, la Russie, la Norvège, les États-Unis · des ports, des emplois et des villes pour des régions pauvres et isolées. Le passage du Nord-Ouest pourrait faire gagner jusqu'à deux semaines entre l'Europe et l'Asie : une des raisons de l'intérêt de Trump pour le Groenland, janvier 2025.",
         beats=[
        "{pro}Deuxième idée. Les routes de l'Arctique promettent trois choses. "
        "{pro.1}Des trajets plus courts : c'est un grand raccourci entre l'Europe, l'Asie et l'Amérique du Nord, d'un grand intérêt commercial, surtout pour la Chine. "
        "{pro.2}Des ressources : la région renferme d'immenses réserves de minerais et de combustibles, qui stimuleraient la croissance des pays voisins : le Canada, la Russie, la Norvège et les États-Unis. "
        "{pro.3}Et le développement : de nouveaux ports, des emplois et des villes pourraient développer des régions pauvres et isolées, et les placer au centre de l'attention.",
        "Remarque les trois échelles. L'échelle mondiale : un nouveau lien entre les grands centres de l'économie mondiale. "
        "L'échelle nationale : la croissance des États arctiques. Et l'échelle locale : des régions isolées qui pourraient enfin se développer.",
        "{-pro}{gr}L'exemple : le passage du Nord-Ouest. Regarde où il passe : juste à côté du Groenland. "
        "Il pourrait raccourcir de milliers de milles les trajets entre l'Europe et l'Asie…",
        "{-gr}{deux}… soit jusqu'à {!deux semaines}deux semaines de gagnées. "
        "{deux.1}Et c'est l'une des principales raisons de l'intérêt de Donald Trump pour le Groenland, sur sa route, en janvier 2025. "
        "Cela montre que des routes plus courtes donnent à l'Arctique une nouvelle valeur stratégique.",
    ], vis={
        "pro": dict(type="liste", titre="Ce que promettent les routes de l'Arctique", cles=["raccourci", "minerais", "emplois"], items=[
            "Un grand raccourci entre l'Europe, l'Asie et l'Amérique du Nord, d'un grand intérêt pour la Chine",
            "D'immenses réserves de minerais et de combustibles : la croissance du Canada, de la Russie, de la Norvège et des États-Unis",
            "De nouveaux ports, des emplois et des villes pour des régions pauvres et isolées"], x=150, y=150, w=980),
        "gr": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.3, .48, .35], a=[2.2, .45, .28],
                   legende=CARTE_LEG.format(ARCTIQUE + " · le Groenland et le passage du Nord-Ouest")),
        "deux": dict(type="mot", t="Jusqu'à deux semaines", g="gagnées entre l'Europe et l'Asie par le passage du Nord-Ouest", y=250, taille=100),
    }),

    # ================================================================ III.1.3 : les contraintes
    dict(id="contraintes", chap="III.1 · Ce qui les freine", fond="guerre", humeur="tension",
         retenir="Contraintes : mers imprévisibles, climat rude, coûts élevés, pas d'infrastructures. Ouvertes seulement à la fin de l'été ; des brise-glace coûteux. Passage du Nord-Ouest : pas de grands marchés, pas d'escales (« une zone de navigation très risquée », Ikävalko). Groenland : pas de grandes routes, pas de trains (« ça va coûter beaucoup d'argent », Clemensen, Royal Arctic Line, la compagnie maritime nationale du Groenland).",
         beats=[
        "{obs}Troisième idée. Et pourtant, l'Arctique reste plein d'obstacles. Quatre. "
        "{obs.1}Des mers imprévisibles. {obs.2}Un climat rude. {obs.3}Des coûts élevés. {obs.4}Et le manque d'infrastructures.",
        "{-obs}{ete}Les routes ne sont ouvertes que peu de temps, {!à la fin de l'été}à la fin de l'été. "
        "{ete.1}Et des brise-glace coûteux doivent ouvrir la voie aux autres navires.",
        "{-ete}{vide}Le long du passage du Nord-Ouest, il n'y a ni grands marchés, ni escales, pour se ravitailler ou réparer. "
        "Pense à ce que cela veut dire pour un navire : si quelque chose casse, il n'y a nulle part où s'arrêter. Et sans grand marché, rien à charger ni à décharger en chemin. "
        "{vide.1}Pour Johanna Ikävalko, directrice du Centre arctique, cela reste…",
        "{-vide}",
        ("C", "une zone de navigation très risquée", "c_ika"),
        "{-c_ika}{grl}L'exemple : le Groenland. {grl.1}L'île n'a pas de grand réseau routier, et pas de trains. "
        "{grl.2}Tout circule donc par la mer ou par les airs. Et l'homme qui dirige Royal Arctic Line, la compagnie maritime nationale du Groenland, Niels Clemensen, prévient :",
        "{-grl}",
        ("C", "ça va coûter beaucoup d'argent", "c_cle"),
        "{-c_cle}{li3}Cela montre que le manque d'infrastructures rend le développement de l'Arctique coûteux.",
    ], vis={
        "obs": dict(type="liste", titre="Les obstacles de l'Arctique", cles=["imprévisibles", "rude", "coûts", "infrastructures"], items=[
            "Des mers imprévisibles", "Un climat rude", "Des coûts élevés", "Le manque d'infrastructures"], x=150, y=150, w=980),
        "ete": dict(type="note", terme="Une saison courte", cles=["fin de l'été", "brise-glace"],
                    t="Les routes ne sont ouvertes que peu de temps, à la fin de l'été.",
                    etape="Des brise-glace coûteux doivent ouvrir la voie aux autres navires", x=170, y=200, w=940),
        "vide": dict(type="note", terme="Le long du passage du Nord-Ouest", cles=["marchés", "escales"],
                     t="Ni grands marchés, ni escales pour se ravitailler ou réparer.",
                     etape="Johanna Ikävalko, directrice du Centre arctique", x=170, y=200, w=940),
        "c_ika": dict(type="cit", a="Johanna Ikävalko", o="directrice du Centre arctique (traduction)", x=200, y=210, w=880),
        "grl": dict(type="liste", titre="Le Groenland", items=[
            "Pas de grand réseau routier, pas de trains", "Tout circule par la mer ou par les airs"], x=150, y=150, w=980),
        "li3": dict(type="mot", t="Coûteux à développer", g="le manque d'infrastructures rend l'Arctique coûteux", y=250, taille=96),
        "c_cle": dict(type="cit", a="Niels Clemensen", o="directeur de Royal Arctic Line, la compagnie maritime nationale du Groenland (traduction)", x=200, y=210, w=880),
    }),

    # ================================================================ à toi (rapide)
    dict(id="check", chap="Vérifie tes acquis", fond="aube", humeur="calme",
         retenir="Le passage du Nord-Ouest : un avantage (jusqu'à deux semaines gagnées entre l'Europe et l'Asie) ≠ une contrainte (pas d'escales, ouvert seulement à la fin de l'été).",
         beats=[
        "{ex1}Petite vérification, avant de continuer. {!À toi}À toi. Donne un avantage et une contrainte du passage du Nord-Ouest, "
        "chacun avec un fait précis.",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{cl1}Voici une réponse possible. {cl1.g}Un avantage : il pourrait faire gagner jusqu'à deux semaines entre l'Europe et l'Asie. "
        "{cl1.d}Une contrainte : il n'y a pas d'escales pour se ravitailler ou réparer, et il n'est ouvert qu'à la fin de l'été. "
        "Garde ces deux listes en tête : tu en auras besoin à la fin de l'épisode.",
    ], vis={
        "ex1": dict(type="exo", niveau="quiz", titre="Donne un avantage et une contrainte du passage du Nord-Ouest, chacun avec un fait précis.",
                    src="Question écrite pour cette vidéo", enonce=["Pense : le temps gagné ? les ports ? la saison ?"]),
        "pa1": dict(type="pause", t="Un avantage, une contrainte, chacun avec un fait précis.",
                    sous="Mets la vidéo en pause, réponds, puis relance.", y=380),
        "cl1": dict(type="cols", g="Un avantage", gq="jusqu'à deux semaines gagnées entre l'Europe et l'Asie",
                    d="Une contrainte", dq="pas d'escales pour se ravitailler ou réparer ; ouvert seulement à la fin de l'été", vs="≠",
                    repere="Le passage du Nord-Ouest"),
    }),

    # ================================================================ III.1.4 : de la coopération à la compétition
    dict(id="rivalite", chap="III.1 · De la coopération à la rivalité", fond="guerre", humeur="tension",
         retenir="L'Arctique : autrefois une région de coopération et de faibles tensions, désormais un espace de compétition entre les États-Unis, la Chine et la Russie. Trois inquiétudes : la souveraineté · la criminalité transnationale (→ contrôle des frontières, présence militaire) · la relation Russie–Chine (la Chine finance, la Russie donne l'accès ; les États-Unis se renforcent « au cas où »).",
         beats=[
        "{def3}Quatrième idée. L'Arctique était traditionnellement une région de {!coopération}coopération et de faibles tensions. "
        "{def3.1}On le voit de plus en plus comme un espace de compétition géopolitique, entre les États-Unis, la Chine et la Russie.",
        "{-def3}{inq}{inq.1}Gabriella Gricius voit trois inquiétudes. "
        "La souveraineté : on ne sait pas bien qui décide qui peut emprunter les nouvelles routes, ni selon quelles normes. Et des règles floues mènent à des malentendus. "
        "{inq.2}La criminalité transnationale : des navires inconnus peuvent apporter la pêche illégale, ou des trafics. Les États arctiques, surtout le Canada et la Russie, "
        "doivent donc contrôler leurs frontières du nord… et cela veut dire plus de présence militaire. "
        "{inq.3}Et la troisième inquiétude : la relation entre la Russie et la Chine.",
        "{-inq}Le conflit est-il donc inévitable ? Pas forcément : de nouvelles routes et de nouveaux ports ne créent pas en eux-mêmes plus de tensions ; leurs conséquences, peut-être. "
        "Et comme l'écrit Gricius :",
        ("C", "Il est encore temps de se préparer.", "c_tim"),
        "{-c_tim}{nsr2}L'exemple : la route maritime du Nord, le long de la Russie. Ici, la Chine apporte l'argent et la technologie, et la Russie apporte l'accès. "
        "Une alliance possible… qui inquiète les États-Unis.",
        "{-nsr2}Et les États-Unis pourraient renforcer leurs forces militaires dans l'Arctique,",
        ("C", "au cas où", "c_jic"),
        "{-c_jic}{li4}Cela montre que les routes de l'Arctique deviennent un terrain de rivalité entre grandes puissances.",
    ], vis={
        "def3": dict(type="def", cles=["coopération", "compétition"], terme="L'Arctique, une région qui change",
                     t="Traditionnellement une région de coopération et de faibles tensions…",
                     etape="… de plus en plus un espace de compétition entre les États-Unis, la Chine et la Russie", x=170, y=200, w=940),
        "inq": dict(type="liste", titre="Trois inquiétudes (Gricius, 2021)", cles=["souveraineté", "criminalité", "Russie"], items=[
            "La souveraineté : qui décide qui peut passer, et selon quelles normes ?",
            "La criminalité transnationale : pêche illégale, trafics → contrôle des frontières, plus de présence militaire",
            "La relation entre la Russie et la Chine"], x=150, y=150, w=980),
        "nsr2": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.3, .5, .55], a=[2.0, .52, .58],
                     legende=CARTE_LEG.format(ARCTIQUE + " · la route maritime du Nord")),
        "c_jic": dict(type="cit", a="Gabriella Gricius", o="2021 · sur les États-Unis dans l'Arctique (traduction)", x=200, y=210, w=880),
        "li4": dict(type="mot", t="Un terrain de rivalité", g="les États-Unis · la Chine · la Russie", y=220, taille=96),
        "c_tim": dict(type="cit", a="Gabriella Gricius", o="18 mars 2021 (traduction)", x=200, y=210, w=880),
    }),

    # ================================================================ III.1.5 : les brise-glace
    dict(id="briseglace", chap="III.1 · La course aux brise-glace", fond="nuit", humeur="tension",
         retenir="Les brise-glace commandent l'accès à l'Arctique (routes, recherche et sauvetage, minerais). Russie : au moins 50, au moins 13 pour l'Arctique, 8 nucléaires en 2026, des bases près de Mourmansk. Chine : 4 adaptés à l'Arctique. Danemark : aucun en janvier 2025, alors qu'il est chargé de la défense du Groenland ; Trump n'exclut pas la force (The Guardian, 30 janvier 2025).",
         beats=[
        "{def4}Cinquième idée. Dans l'Arctique, posséder des brise-glace {!commande l'accès}commande l'accès à tout : "
        "{def4.1}des routes maritimes, à la recherche et au sauvetage, jusqu'aux minerais. Les brise-glace sont donc devenus un nouveau front dans la compétition entre grandes puissances. "
        "Pourquoi ? Souviens-toi de la contrainte : les routes ne sont ouvertes qu'à la fin de l'été, et les brise-glace doivent ouvrir la voie. "
        "Celui qui a les brise-glace décide donc qui passe, et quand. Dans l'Arctique, le brise-glace, c'est la clé de la porte.",
        "{-def4}{grc}La course est donc lancée, et elle a une cible : le Groenland. {grc.1}Il se trouve sur la route du passage du Nord-Ouest. "
        "{grc.2}Le Danemark est chargé de sa défense… mais en janvier 2025, il n'avait pas un seul brise-glace. "
        "{grc.3}Et Donald Trump n'a pas exclu d'employer la force militaire pour s'en emparer.",
        "{-grc}Et Johanna Ikävalko, directrice du Centre arctique, lance cet avertissement :",
        ("C", "l'ordre mondial va en fait commencer à évoluer à partir de l'Arctique", "c_ord"),
        "{-c_ord}{bg}Passons à l'exemple : la Russie. Les chiffres, rapportés par le journal britannique The Guardian, le trente janvier 2025. "
        "{bg.1}La Russie possède au moins cinquante brise-glace. {bg.2}Au moins treize d'entre eux peuvent opérer dans l'Arctique, "
        "{bg.3}et sept étaient nucléaires : il y en a huit en 2026. {bg.4}La Chine a quatre brise-glace adaptés à l'Arctique. "
        "{bg.5}Et le Danemark, en janvier 2025 : aucun.",
        "{-bg}{ark}La Russie domine donc. Voici l'un de ses brise-glace nucléaires, dans la glace. "
        "{ark.1}Et la Russie a plus encore : un réseau de ports et de bases militaires.",
        "{-ark}{mu}Regarde la carte : les bases militaires près de Mourmansk, à l'extrémité ouest de la route maritime du Nord. "
        "Cela montre que les brise-glace donnent à la Russie une avance dans le contrôle de l'accès à l'Arctique.",
    ], vis={
        "def4": dict(type="def", cles=["accès", "front"], terme="Les brise-glace, un nouveau front de la puissance",
                     t="Posséder des brise-glace commande l'accès à tout, dans l'Arctique.",
                     etape="Routes maritimes · recherche et sauvetage · minerais", x=170, y=200, w=940),
        "bg": dict(type="graphe", titre="Brise-glace (The Guardian, 30 janvier 2025 ; nucléaires : 2026)", x=120, y=110, w=1040, h=520,
                   ax=dict(x=[0, 100], y=[0.3, 5.7], gx=[], gy=[], lx="", ly=""), el=hbarres(BRISE_GLACE, "ca", 100, 1040)),
        "ark": dict(type="tableau", img="g1-e4-arktika", de=[1.0, .5, .55], a=[1.25, .55, .55],
                    legende="Un brise-glace nucléaire russe · photo Abarinov, Wikimedia Commons, domaine public"),
        "mu": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.3, .45, .55], a=[2.6, .39, .54],
                   legende=CARTE_LEG.format(ARCTIQUE + " · Mourmansk")),
        "grc": dict(type="liste", titre="Le Groenland, une cible", items=[
            "Sur la route du passage du Nord-Ouest", "Le Danemark, chargé de sa défense : aucun brise-glace en janvier 2025",
            "Trump n'a pas exclu d'employer la force militaire pour s'en emparer (The Guardian, 30 janvier 2025)"], x=150, y=150, w=980),
        "c_ord": dict(type="cit", a="Johanna Ikävalko", o="directrice du Centre arctique · The Guardian, 30 janvier 2025 (traduction)", x=200, y=210, w=880),
    }),

    # ================================================================ III.1.6 : l'environnement et les peuples
    dict(id="environnement", chap="III.1 · Un monde fragile", fond="aube", humeur="calme",
         retenir="Des impacts peut-être irréversibles : plus d'émissions de carbone pourraient accélérer la fonte, ou l'arrêter (imprévisible) · un écosystème fragile · les peuples autochtones · une marée noire dans la glace. Les communautés rurales du Groenland : chasse et pêche déjà touchées ; pour certains, les brise-glace « ruineraient leur mode de vie » (Vittus Qujaukitsoq).",
         beats=[
        "{def5}Sixième idée. L'ouverture de l'Arctique a des impacts sur l'environnement {!peut-être irréversibles}peut-être irréversibles. "
        "{def5.1}Davantage d'émissions de carbone dans la région polaire pourraient accélérer la fonte de la banquise… ou l'arrêter. Les effets du changement climatique sont imprévisibles.",
        "{-def5}{ris}Qu'est-ce qui est menacé ? {ris.1}Un écosystème polaire fragile. {ris.2}Les peuples autochtones, qui pourraient être gravement bouleversés. "
        "{ris.3}Et une marée noire dans la glace serait un risque énorme. "
        "Souviens-toi maintenant de la promesse de l'Arctique : les minerais et les combustibles. Voilà le paradoxe. Plus la glace fond, plus on peut atteindre de ressources… "
        "et plus le risque de marée noire dans la glace grandit.",
        "{-ris}{vil}L'exemple : les communautés rurales du Groenland. {vil.1}La fonte des glaces et une météo imprévisible touchent déjà la chasse et la pêche. "
        "{vil.2}Vittus Qujaukitsoq dirige l'association des pêcheurs et chasseurs professionnels du Groenland. "
        "Pour lui, les brise-glace aideraient certains petits bateaux de pêche à gagner le large. {vil.3}Mais d'autres pensent qu'ils…",
        "{-vil}",
        ("C", "ruineraient leur mode de vie", "c_qu"),
        "{-c_qu}{li6}Cela montre que les modes de vie locaux sont menacés.",
    ], vis={
        "def5": dict(type="def", cles=["irréversibles", "imprévisibles"], terme="L'environnement menacé",
                     t="L'ouverture de l'Arctique a des impacts sur l'environnement peut-être irréversibles.",
                     etape="Plus d'émissions pourraient accélérer la fonte de la glace, ou l'arrêter : les effets sont imprévisibles", x=170, y=200, w=940),
        "ris": dict(type="liste", titre="Ce qui pourrait en souffrir", cles=["écosystème", "autochtones", "marée noire"], items=[
            "L'écosystème polaire fragile", "Les peuples autochtones : de graves bouleversements",
            "Une marée noire dans la glace : un risque énorme"], x=150, y=150, w=980),
        "vil": dict(type="liste", titre="Les communautés rurales du Groenland", items=[
            "La fonte des glaces et une météo imprévisible touchent déjà la chasse et la pêche",
            "Vittus Qujaukitsoq (pêcheurs et chasseurs) : les brise-glace aideraient certains petits bateaux à gagner le large",
            "… mais d'autres craignent l'inverse"], marques=["1", "2", "3"], x=150, y=150, w=980),
        "c_qu": dict(type="cit", a="Des pêcheurs et chasseurs du Groenland", o="à propos des brise-glace (traduction)", x=200, y=210, w=880),
        "li6": dict(type="mot", t="Des modes de vie menacés", g="le prix de l'ouverture de l'Arctique", y=250, taille=96),
    }),

    # ================================================================ III.2.1 : le passage du Nord-Ouest
    dict(id="passage", chap="III.2 · Le passage du Nord-Ouest", fond="nuit", humeur="mystere",
         retenir="Le passage du Nord-Ouest : Atlantique ↔ Pacifique le long de la côte nord de l'Amérique du Nord, à travers l'archipel arctique canadien, au lieu du canal de Panama. Le trafic augmente déjà à mesure que la banquise recule ; le Groenland comptera. Statut disputé : le Canada parle d'eaux canadiennes ≠ les États-Unis d'un détroit international.",
         beats=[
        "{ph3}Partie trois point deux : l'exemple du passage du Nord-Ouest. Le voici, vu de l'espace, à l'été 2016 : "
        "les îles de l'Arctique canadien, presque sans glace entre elles.",
        "{-ph3}{def6}Septième idée. Le passage du Nord-Ouest est un {!raccourci}raccourci entre l'Atlantique et le Pacifique. "
        "{def6.1}Il longe la côte nord de l'Amérique du Nord, à travers l'archipel arctique canadien : au lieu du passage traditionnel, le canal de Panama.",
        "Souviens-toi de Panama, ouvert en 1914 : depuis plus d'un siècle, c'est le chemin de l'Atlantique au Pacifique. Désormais, la glace offre un second chemin, bien plus au nord. "
        "{-def6}{nwp2}Son trafic augmente déjà, parce que la banquise recule. "
        "Et regarde son extrémité est : le Groenland, sur la route du passage, devrait jouer un rôle important dans son avenir.",
        "{-nwp2}{st}{st.g}Mais à qui appartient ce passage ? L'exemple : l'archipel arctique canadien. "
        "Le Canada affirme que le passage du Nord-Ouest, à travers ses îles, fait partie des eaux canadiennes. "
        "{st.d}Les États-Unis le contestent, et y voient un détroit international, où les navires passent librement.",
        "{-st}{li7}Cela montre que les nouvelles routes de l'Arctique font naître des différends sur le contrôle du passage.",
    ], vis={
        "ph3": dict(type="tableau", img="g1-e4-nwp", de=[1.0, .5, .5], a=[1.3, .55, .45],
                    legende="L'archipel arctique canadien, août 2016 · NASA (Jeff Schmaltz, LANCE/EOSDIS), domaine public"),
        "def6": dict(type="def", cles=["raccourci", "archipel", "Panama"], terme="Le passage du Nord-Ouest",
                     t="Un raccourci entre l'Atlantique et le Pacifique, par l'océan Arctique.",
                     etape="Le long de la côte nord de l'Amérique du Nord, à travers l'archipel arctique canadien, au lieu du canal de Panama", x=170, y=200, w=940),
        "nwp2": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.2, .52, .4], a=[2.0, .5, .27],
                     legende=CARTE_LEG.format(ARCTIQUE + " · le passage du Nord-Ouest")),
        "st": dict(type="cols", g="Le Canada", gq="le passage à travers ses îles fait partie des eaux canadiennes",
                   d="Les États-Unis", dq="un détroit international, ouvert à tous les navires", vs="≠",
                   repere="Le statut du passage du Nord-Ouest est disputé"),
        "li7": dict(type="question", t="Qui contrôle le passage ?"),
    }),

    # ================================================================ III.2.2 : le bilan
    dict(id="bilan", chap="III.2 · Avantages ou contraintes ?", fond="aube", humeur="calme",
         retenir="Les avantages « l'emportent-ils largement sur les contraintes » ? Avantages : un raccourci pour le commerce maritime (80 % en volume à 90 % du commerce mondial), l'intérêt de la Chine, les régions isolées, minerais et combustibles. Contraintes : pas de marchés ni d'escales, une souveraineté contestée, la fin de l'été seulement, les brise-glace, une ruée vers les ressources, la glace, les écosystèmes et les peuples. Jugement : en partie seulement valable aujourd'hui.",
         beats=[
        "{q3}Huitième idée, et la grande question. Les avantages des nouvelles routes de l'Arctique {!l'emportent-ils largement}l'emportent-ils largement sur les contraintes ?",
        "{-q3}{pc}Pesons-les. {pc.g}Pour : un grand raccourci pour le commerce maritime, qui assure quatre-vingts pour cent du commerce mondial en volume, "
        "jusqu'à quatre-vingt-dix pour cent selon les sources et la mesure. Un intérêt commercial surtout pour la Chine. "
        "Le développement de régions pauvres et isolées. Et d'immenses réserves de minerais et de combustibles.",
        "{pc.d}Contre : ni grands marchés ni escales sur le passage du Nord-Ouest. Une souveraineté contestée. "
        "Une ouverture seulement à la fin de l'été, avec des brise-glace coûteux. Une nouvelle ruée vers les hydrocarbures et les minerais, qui pourrait aviver les tensions internationales. "
        "Des effets imprévisibles sur la glace. Et des écosystèmes et des peuples autochtones fragiles.",
        "{-pc}{ver}Voici donc un jugement nuancé. {ver.1}Les avantages sont réels… mais surtout à venir. {ver.2}Les contraintes, elles, sont déjà là. "
        "{ver.3}L'affirmation n'est donc qu'en partie valable aujourd'hui. "
        "Regarde le mot aujourd'hui. Ton jugement peut changer avec le temps : si la glace continue de fondre, si l'on construit des ports et des routes, la balance pourrait pencher autrement. "
        "Une bonne réponse le dit : en partie valable maintenant, peut-être davantage demain. Mais personne ne le sait, car les effets du changement climatique sont imprévisibles.",
        "{-ver}{nwp3}L'exemple, encore une fois : le passage du Nord-Ouest. Il offre un raccourci entre l'Europe et l'Asie. "
        "Mais il n'a ni grands marchés ni escales, il n'est ouvert qu'à la fin de l'été, et sa souveraineté est contestée. "
        "Cela montre que les contraintes des routes de l'Arctique sont présentes, alors que leurs avantages restent surtout à venir.",
    ], vis={
        "q3": dict(type="question", t="Les avantages l'emportent-ils largement sur les contraintes ?"),
        "pc": dict(type="cols", g="Pour", gq="un raccourci pour le commerce maritime (80 à 90 % du commerce mondial) · l'intérêt de la Chine · les régions isolées · minerais et combustibles",
                   d="Contre", dq="ni marchés ni escales · souveraineté contestée · fin de l'été seulement · brise-glace · ruée vers les ressources · glace, écosystèmes, peuples",
                   vs="⚖", repere="Les nouvelles routes de l'Arctique"),
        "ver": dict(type="liste", titre="Un jugement nuancé", items=[
            "Les avantages sont réels, mais surtout à venir", "Les contraintes sont déjà là",
            "→ l'affirmation n'est qu'en partie valable aujourd'hui"], marques=["1", "2", "→"], x=150, y=170, w=980),
        "nwp3": dict(type="tableau", img="g1-carte-arctic-fr", de=[1.4, .5, .4], a=[2.1, .53, .3],
                     legende=CARTE_LEG.format(ARCTIQUE + " · le passage du Nord-Ouest")),
    }),

    # ================================================================ à toi : un plan
    dict(id="essai", chap="À toi · un plan de réponse", fond="aube", humeur="calme",
         retenir="Un plan : introduction (le passage du Nord-Ouest, Atlantique ↔ Pacifique ; le trafic augmente avec le recul de la banquise ; les gains valent-ils les risques ?) · I. Raisons d'être d'accord (raccourci, régions isolées, minerais et combustibles) · II. Raisons de ne pas l'être (pas de ports, fin de l'été, brise-glace, souveraineté, Mourmansk, peuples) · conclusion : en partie seulement valable.",
         beats=[
        "{ex2}À toi. Voici un sujet d'examen. {!Discute}Discute cette affirmation : "
        "« Les avantages de l'ouverture de nouvelles routes maritimes dans l'Arctique l'emportent largement sur les contraintes. »",
        "{-ex2}{pa2}",
        ("P", 2.0),
        "{-pa2}Avant le modèle, trois conseils. D'abord, définis la notion clé dans ton introduction : l'Arctique, la région polaire qui entoure le pôle Nord. "
        "Ensuite, utilise des exemples précis et situés : un lieu, une date, un chiffre. Et enfin, le sujet dit l'emportent largement : ton jugement doit donc peser, pas seulement énumérer.",
        "{mod}Voici un plan modèle. {mod.1}Introduction : le passage du Nord-Ouest relie l'Atlantique et le Pacifique le long de la côte nord de l'Amérique du Nord, "
        "et son trafic augmente déjà à mesure que la banquise recule. La question : les gains valent-ils les risques ?",
        "{mod.2}Première partie, les raisons d'être d'accord : un grand raccourci, jusqu'à deux semaines entre l'Europe et l'Asie, qui intéresse surtout la Chine ; "
        "le développement de régions isolées, avec des ports et des emplois ; et d'immenses réserves de minerais et de combustibles pour le Canada, la Russie, la Norvège et les États-Unis.",
        "{mod.3}Deuxième partie, les raisons de ne pas l'être : ni marchés ni escales, comme le montre le Groenland, sans routes ni trains ; "
        "une ouverture seulement à la fin de l'été, avec des brise-glace que le Danemark n'avait même pas en janvier 2025 ; une souveraineté contestée, avec la revendication du Canada, et Trump face au Groenland ; "
        "une ruée vers les ressources qui pourrait aviver les tensions, avec les brise-glace russes, au moins cinquante, et ses bases près de Mourmansk ; "
        "et des écosystèmes et des peuples autochtones fragiles.",
        "{mod.4}Conclusion : l'affirmation n'est qu'en partie valable. Les avantages sont surtout à venir et incertains, alors que les contraintes sont présentes. "
        "Et remarque l'ordre : les contraintes viennent en second, parce qu'elles portent le jugement. On termine par le côté qu'on juge le plus fort.",
    ], vis={
        "ex2": dict(type="exo", niveau="essay", titre="« Les avantages de l'ouverture de nouvelles routes maritimes dans l'Arctique l'emportent largement sur les contraintes. » Discute cette affirmation.",
                    src="Sujet de type examen", enonce=["Un plan : une introduction avec la problématique, des raisons d'être d'accord, des raisons de ne pas l'être, une conclusion avec un jugement"]),
        "pa2": dict(type="pause", t="Construis ton plan : deux parties, trois exemples précis dans chacune, et un jugement.",
                    sous="Mets la vidéo en pause, écris-le sur une feuille, puis relance pour voir un modèle."),
        "mod": dict(type="liste", titre="Un plan modèle", petit=True, items=[
            "Introduction : le passage du Nord-Ouest, Atlantique ↔ Pacifique ; le trafic augmente avec le recul de la glace · les gains valent-ils les risques ?",
            "I. D'accord : jusqu'à deux semaines gagnées (Chine) · régions isolées, ports, emplois · minerais et combustibles",
            "II. Pas d'accord : pas de ports (Groenland) · fin de l'été, brise-glace · souveraineté · Mourmansk · peuples",
            "Conclusion : en partie seulement valable ; avantages surtout à venir, contraintes présentes"], x=130, y=140, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Récapitulatif", fond="nuit", humeur="calme", beats=[
        "{carte}Faisons le point. {carte.1}Le réchauffement climatique fait fondre la banquise et ouvre trois routes : la route maritime du Nord le long de la Russie, "
        "le passage du Nord-Ouest à travers l'archipel canadien, et la route transpolaire, encore à venir. "
        "{carte.2}Elles promettent des trajets plus courts, des minerais et des combustibles, et le développement de régions isolées. "
        "{carte.3}Mais la glace, le froid, les coûts élevés et le manque d'infrastructures les freinent encore. "
        "{carte.4}Et l'Arctique devient un terrain de rivalité entre les États-Unis, la Chine et la Russie, où les brise-glace commandent l'accès, "
        "et où des écosystèmes fragiles et des peuples autochtones sont menacés. "
        "{carte.5}Alors : la route de l'avenir ? En partie. Les avantages sont surtout à venir ; les contraintes, elles, sont là maintenant.",
        ("P", 4.0),
        "{-carte}{fin}Prochain épisode : la mer de Chine méridionale, les revendications territoriales, et les grandes marines du monde. Revendications et puissance navale.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="L'ARCTIQUE · ROUTE DE L'AVENIR ?", branches=[
            dict(t="Trois routes", items=["route maritime du Nord", "passage du Nord-Ouest", "transpolaire (à venir)"]),
            dict(t="Avantages", items=["jusqu'à deux semaines gagnées", "minerais et combustibles", "régions isolées"]),
            dict(t="Contraintes", items=["fin de l'été seulement", "ni ports, ni routes", "coûts élevés"]),
            dict(t="Rivalité", items=["États-Unis · Chine · Russie", "Russie : 50 brise-glace et plus", "le Groenland, une cible"]),
            dict(t="Jugement", items=["en partie seulement valable", "des contraintes déjà là"])]),
        "fin": dict(type="mot", t="Prochain épisode : revendications et puissance navale", g="Épisode 5 · la mer de Chine méridionale et les grandes marines", y=270, taille=70),
    }),
]

QUIZ = [
    dict(q="Quelle route de l'Arctique longe la côte de la Russie ?",
         r=["La route maritime du Nord (passage du Nord-Est)", "Le passage du Nord-Ouest", "La route transpolaire", "La route de Béring"], ok=0, voir="nsr",
         ex="Le passage du Nord-Ouest traverse l'archipel arctique canadien ; la route transpolaire, par le pôle, est encore à venir."),
    dict(q="Qu'a fait le méthanier Christophe de Margerie en août 2017 ?",
         r=["Il a traversé la route maritime du Nord sans escorte de brise-glace, en 6,5 jours", "Il a ouvert le passage du Nord-Ouest aux porte-conteneurs",
            "Il a traversé le pôle Nord", "Il est resté bloqué six jours dans la glace"], ok=0, voir="ph2",
         ex="De la Norvège à la Corée du Sud, un record : la fonte des glaces fait de l'Arctique une vraie route maritime."),
    dict(q="Combien de temps le passage du Nord-Ouest pourrait-il faire gagner entre l'Europe et l'Asie ?",
         r=["Jusqu'à deux semaines", "Environ deux jours", "Environ deux mois", "Rien du tout"], ok=0, voir="deux",
         ex="L'une des principales raisons de l'intérêt de Donald Trump pour le Groenland, en janvier 2025."),
    dict(q="Quand les routes de l'Arctique sont-elles ouvertes ?",
         r=["Seulement peu de temps, à la fin de l'été", "Toute l'année", "Seulement en hiver", "Seulement au printemps"], ok=0, voir="ete",
         ex="Et des brise-glace coûteux doivent ouvrir la voie aux autres navires."),
    dict(q="Sur la route maritime du Nord, qu'apportent la Russie et la Chine ?",
         r=["La Chine apporte l'argent et la technologie, la Russie l'accès", "La Russie apporte l'argent, la Chine l'accès",
            "La Chine apporte les brise-glace, la Russie les ports", "Les deux apportent des navires de guerre"], ok=0, voir="nsr2",
         ex="Une alliance possible qui inquiète les États-Unis, qui pourraient renforcer leurs forces « au cas où »."),
    dict(q="Combien de brise-glace avait le Danemark, chargé de la défense du Groenland, en janvier 2025 ?",
         r=["Aucun", "Quatre", "Treize", "Au moins cinquante"], ok=0, voir="bg",
         ex="La Russie en a au moins 50 (au moins 13 pour l'Arctique, 8 nucléaires en 2026) ; la Chine en a 4 adaptés à l'Arctique."),
    dict(q="Sur quoi le Canada et les États-Unis sont-ils en désaccord à propos du passage du Nord-Ouest ?",
         r=["Le Canada parle d'eaux canadiennes ; les États-Unis y voient un détroit international", "Les États-Unis le revendiquent ; le Canada y voit un détroit international",
            "Tous deux disent qu'il est russe", "Ils s'accordent à dire qu'il fait partie de la haute mer"], ok=0, voir="st",
         ex="Les nouvelles routes de l'Arctique font naître des différends sur le contrôle du passage."),
    dict(q="Quel jugement nuancé porter sur l'idée que les avantages des routes de l'Arctique « l'emportent largement sur les contraintes » ?",
         r=["En partie seulement valable : les avantages sont surtout à venir, les contraintes sont présentes", "Tout à fait valable : les routes sont déjà très fréquentées",
            "Complètement faux : les routes ne s'ouvriront jamais", "Valable pour la Russie seulement"], ok=0, voir="ver",
         ex="Un raccourci, des ressources et le développement d'un côté ; pas de ports, une saison courte, une souveraineté contestée et des peuples fragiles de l'autre."),
]

CREDITS = [
    "Cartes : dessinées pour le chapitre à partir des données Natural Earth (synthèse du thème ; les routes maritimes de l'Arctique).",
    "Photographie : le méthanier Christophe de Margerie (kremlin.ru ; Wikimedia Commons, CC BY-SA 4.0).",
    "Photographie : un brise-glace nucléaire russe (Abarinov ; Wikimedia Commons, domaine public).",
    "Photographie : l'archipel arctique canadien, août 2016 (NASA, Jeff Schmaltz, LANCE/EOSDIS ; Wikimedia Commons, domaine public).",
    "Citations de Gabriella Gricius (2021), de Johanna Ikävalko, de Niels Clemensen et de pêcheurs groenlandais (The Guardian, 30 janvier 2025) en traduction française.",
    "Musique : originale. Voix : synthétique (produite localement avec Qwen3-TTS).",
]
