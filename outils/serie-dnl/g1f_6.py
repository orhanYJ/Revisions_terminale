"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 6 : « La France, une grande puissance maritime ».

Traduction et adaptation de g1_6.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md :
mêmes scènes, mêmes visuels, mêmes repères ; cartes en français (dnl/serie/img/g1-carte-monde-fr.jpg, g1-carte-metro-fr.jpg,
g1-carte-synth-fr.jpg). Contenu : partie V du thème (aspects, enjeux géostratégiques, gestion), emplois maritimes (G3Eco),
aires marines protégées (G3Amp). L'exercice d'examen devient un paragraphe de réponse à une question problématisée.
Photos : Wikimedia Commons (porte-avions Charles de Gaulle, Matgrt, CC BY 4.0 ; tour CMA CGM, Jeanne Menjoulet, CC BY 2.0 ;
Chantiers de l'Atlantique, Jibi44, CC BY-SA 4.0 ; port militaire de Toulon, Jesfr, CC BY-SA 3.0 ; Scandola, Jean-Pol
Grandmont, CC BY 3.0).
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-6"
NOTION = "Les espaces maritimes"
NUM = 6
TITRE = "La France, une grande puissance maritime"
SUIVANT = "Épisode 7 · La géographie à l'épreuve"
RYTHME = "vivant"
PRONONCIATION = {"Saint-Pierre-et-Miquelon": "Saint-Pierre-et-Mi-que-lon", "Wallis-et-Futuna": "Oua-lisse et Fou-tou-na",
                 "Clipperton": "Cli-pèr-tonne", "Djibouti": "Dji-bou-ti", "Abou Dhabi": "A-bou Da-bi",
                 "Kerguelen": "Kèr-gué-lène", "Crozet": "Cro-zè", "Scandola": "Scann-do-la", "Suffren": "Su-frène",
                 "Saadé": "Sa-a-dé", "CMA CGM": "cé-èm-a cé-gé-èm", "CMA": "cé-èm-a", "CGM": "cé-gé-èm",
                 "EXTRAPLAC": "Ex-tra-plac", "SNLE": "èss-ène-èl-eu", "SNA": "èss-ène-a", "AMP": "a-èm-pé",
                 "ZEE": "zé-eu-eu", "PIB": "pé-i-bé", "XL": "ixe-èl", "Atalanta": "A-ta-lann-ta",
                 "TotalEnergies": "Total Énergie", "Royal Navy": "Roïal Né-vi", "Busan": "Bou-sann", "Ningbo": "Ning-bo",
                 "Qingdao": "Tching-dao", "Shenzhen": "Chenn-djenn", "Hong Kong": "Ongue Kongue"}

CARTE_MONDE = "Carte : la France, une grande puissance maritime · données Natural Earth"
CARTE_METRO = "Carte : ports, bases navales et chantiers de la France métropolitaine · données Natural Earth"
CARTE_SYNTH = "Carte : les espaces maritimes dans la mondialisation (synthèse du thème) · données Natural Earth"


def fr(v):
    """Nombre à la française pour l'écran : espace fine insécable des milliers, virgule décimale."""
    if isinstance(v, int):
        return f"{v:,}".replace(",", " ")
    return f"{v:g}".replace(".", ",")


# emplois maritimes directs (composant G3Eco ; Mer et Marine, 2017, et gouvernement.fr, 2018)
EMPLOIS = [("Pêche", 64823), ("Chantiers", 42000), ("Plaisance", 40166), ("Ports", 39000), ("Défense", 30000),
           ("Pétrole", 29000), ("Transport", 22000), ("EMR", 800), ("Minerais", 700)]


def barres_emplois():
    """Barres verticales en milliers d'emplois ; noms sous l'axe d'abord (repères {ge.1}…{ge.9}), puis les barres ({ge.10}…{ge.18})."""
    noms = [dict(type="texte", x=i, y=(-4.0 if i % 2 else -9.4), t=nom, c="iv") for i, (nom, n) in enumerate(EMPLOIS, start=1)]
    barres = []
    for i, (nom, n) in enumerate(EMPLOIS, start=1):
        v = n / 1000
        barres.append(dict(type="droite", pts=[[i, 0.5], [i, max(0.9, v - 0.5)]], c=("sa" if i == 1 else "te" if i >= 8 else "iv2"),
                           ep=34, dur=0.7, lbl=fr(n), lp=[i, v + 4.2]))
    return noms + barres


# part des eaux françaises protégées (composant G3Amp ; ministère de la Transition écologique, juillet 2019)
AMP = [(2006, 0.3), (2009, 0.8), (2013, 3.8), (2014, 16.3), (2019, 23.5)]


def courbe_amp():
    """Un point par année (repères impairs {ga.1}, {ga.3}…) et le segment qui le relie au suivant (repères pairs)."""
    el = []
    for k, (an, p) in enumerate(AMP):
        el.append(dict(type="point", x=an, y=p, c=("sa" if an == 2014 else "el"), lbl=f"{fr(p)} % ({an})",
                       lp=([an - 1.1, p] if an == 2014 else [an, p + 1.2])))
        if k + 1 < len(AMP):
            an2, p2 = AMP[k + 1]
            el.append(dict(type="droite", pts=[[an, p], [an2, p2]], c=("sa" if an == 2013 else "el"), ep=4, dur=0.8))
    return el


TOUS_NOMS = "".join("{ge.%d}" % k for k in range(1, 10))

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="nuit", humeur="mystere", carton=False, beats=[
        "{ph0}Regarde ce navire. C'est le Charles de Gaulle, le porte-avions français. "
        "En dehors des États-Unis, aucune autre puissance au monde n'a de porte-avions à propulsion nucléaire.",
        "{-ph0}{m0}Maintenant, regarde la carte. Grâce à ses territoires d'outre-mer, la France a une zone économique exclusive "
        "d'environ dix virgule sept millions de kilomètres carrés : {!la deuxième du monde}la deuxième du monde.",
        "{-m0}{q1}Et pourtant, son premier port, Marseille, n'est que cinquante-troisième au monde. "
        "Alors, la France est-elle vraiment une grande puissance maritime ?",
        "{-q1}{plan}Aujourd'hui, la cinquième partie du thème : la France en mer. {plan.1}D'abord, les aspects de sa puissance maritime : "
        "l'outre-mer, la marine, les entreprises, les chantiers, la pêche, les ports. "
        "{plan.2}Puis les enjeux géostratégiques : la ZEE, les bases, l'énergie, la modernisation des ports. "
        "{plan.3}Ensuite, comment la France protège ses mers. "
        "{plan.4}Puis tout le thème sur une seule carte, et le bilan. "
        "{plan.5}Et à la fin, à toi : un paragraphe argumenté.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph0": dict(type="tableau", img="g1-e6-charles-de-gaulle", de=[1.0, .5, .5], a=[1.25, .5, .45],
                    legende="Le porte-avions à propulsion nucléaire Charles de Gaulle, 2024 · photo Matgrt, CC BY 4.0 (Wikimedia Commons)"),
        "m0": dict(type="tableau", img="g1-carte-monde-fr", de=[1.25, .5, .36], a=[1.32, .5, .36], legende=CARTE_MONDE),
        "q1": dict(type="question", t="La France est-elle vraiment une grande puissance maritime ?"),
        "plan": dict(type="liste", titre="Épisode 6 · le plan", items=[
            "V.1 · Les aspects : outre-mer, marine, CMA CGM, chantiers, pêche, ports",
            "V.2 · Les enjeux : la deuxième ZEE, les bases, l'énergie, les ports",
            "V.3 · Protéger la mer : les aires marines protégées",
            "V.3 · Tout le thème sur une carte, et le bilan",
            "À toi : un paragraphe argumenté"], x=150, y=120, w=980),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 6", t="La France, une grande puissance maritime",
                      sous="Partie V du thème · aspects, enjeux, gestion"),
    }),

    # ================================================================ V.1, idée 1 : sur tous les océans
    dict(id="outremer", chap="V.1 · Sur tous les océans", fond="nuit", humeur="lumiere",
         retenir="La France est présente sur tous les océans, par ses territoires d'outre-mer et par sa capacité de projection. Exemple : La Réunion et Mayotte, dans l'océan Indien, à des milliers de kilomètres de Paris. Aussi : des bases à l'étranger, à Djibouti et à Abou Dhabi.",
         beats=[
        "{def1}Idée un. Qu'est-ce qui fait une puissance maritime ? D'abord, une présence sur tous les océans. "
        "{def1.1}La France l'a de deux façons : par ses territoires d'outre-mer, et par sa capacité de projection : "
        "des bases navales à l'étranger, et un porte-avions capable d'aller n'importe où.",
        "{-def1}{m1}Faisons le voyage. Dans l'Atlantique : Saint-Pierre-et-Miquelon. "
        "{m1.1}Plus au sud, les Antilles : la Guadeloupe et la Martinique. Et la Guyane.",
        "{-m1}{m2}Dans le Pacifique : la Polynésie française, dans le Pacifique Sud. Et Clipperton.",
        "{-m2}{m3}Plus à l'ouest, toujours dans le Pacifique : la Nouvelle-Calédonie, et Wallis-et-Futuna.",
        "{-m3}Et maintenant, l'exemple. {m4}L'océan Indien. Voici La Réunion et Mayotte. "
        "{m4.1}Avec elles, les îles Éparses, et plus au sud, les Terres australes : Kerguelen, Crozet, Amsterdam et Saint-Paul. "
        "Ces territoires français placent la France sur un océan à des milliers de kilomètres de Paris.",
        "{-m4}{lien1}Cela montre que l'outre-mer rend la France {!présente sur tous les océans}présente sur tous les océans.",
        ("P", 0.5),
        "{-lien1}{m5}Aussi : regarde ces deux points, Djibouti et Abou Dhabi, où la France a des bases navales à l'étranger.",
        "{-m5}",
    ], vis={
        "def1": dict(type="def", cles=["tous les océans", "outre-mer", "projection"], terme="Idée 1 · une présence sur tous les océans",
                     t="La France est présente sur tous les océans…",
                     etape="… par ses territoires d'outre-mer, et par sa capacité de projection", x=170, y=200, w=940),
        "m1": dict(type="tableau", img="g1-carte-monde-fr", de=[1.8, .34, .2], a=[2.6, .34, .27], legende=CARTE_MONDE),
        "m2": dict(type="tableau", img="g1-carte-monde-fr", de=[2.2, .14, .42], a=[2.6, .12, .5], legende=CARTE_MONDE),
        "m3": dict(type="tableau", img="g1-carte-monde-fr", de=[2.2, .84, .5], a=[2.6, .88, .52], legende=CARTE_MONDE),
        "m4": dict(type="tableau", img="g1-carte-monde-fr", de=[2.1, .6, .46], a=[2.4, .6, .47], legende=CARTE_MONDE),
        "lien1": dict(type="note", terme="Cela montre que…", cles=["outre-mer", "tous les océans"],
                      t="L'outre-mer rend la France présente sur tous les océans.",
                      etape="La Réunion, Mayotte, les îles Éparses, les Terres australes : l'océan Indien", x=170, y=200, w=940),
        "m5": dict(type="tableau", img="g1-carte-monde-fr", de=[2.2, .58, .3], a=[2.7, .59, .3], legende=CARTE_MONDE),
    }),

    # ================================================================ V.1, idée 2 : la marine
    dict(id="marine", chap="V.1 · Une marine de premier rang", fond="guerre", humeur="tension",
         retenir="Une marine de premier rang : un porte-avions à propulsion nucléaire (seuls les États-Unis en ont aussi), 4 SNLE pour la dissuasion nucléaire, 5 sous-marins d'attaque, le Suffren. 2e marine d'Europe, derrière la Royal Navy (259 801 t de bâtiments de combat, 1er janvier 2026). Exemple : le Charles de Gaulle en Libye, 2011.",
         beats=[
        "{nav}Idée deux. La France a une marine de premier rang. {nav.1}C'est la seule puissance, avec les États-Unis, "
        "à posséder un porte-avions à propulsion nucléaire. {nav.2}Elle a quatre sous-marins nucléaires lanceurs d'engins, qui portent la dissuasion nucléaire. "
        "Comme les États-Unis, la Russie, le Royaume-Uni, la Chine et l'Inde. "
        "{nav.3}Et elle a cinq sous-marins d'attaque. Le sous-marin nucléaire d'attaque Suffren est le premier d'une nouvelle génération.",
        "{-nav}{vocab}Deux mots pour tes copies. {vocab.1}Un SNLE, c'est un sous-marin nucléaire lanceur d'engins : il porte la dissuasion nucléaire. "
        "{vocab.2}Et la dissuasion nucléaire, c'est empêcher une attaque par la menace d'une riposte nucléaire.",
        "{-vocab}{rang}Par le tonnage, la marine française est la deuxième d'Europe, derrière la Royal Navy : deux cent cinquante-neuf mille huit cent une tonnes "
        "de bâtiments de combat, au premier janvier 2026. Tu l'as vu dans l'épisode précédent.",
        "{-rang}{ph1}L'exemple : le Charles de Gaulle, le porte-avions nucléaire français. "
        "{ph1.1}Il a été engagé en Libye en 2011 : ses avions ont frappé des cibles à terre depuis la mer.",
        "{-ph1}{lien2}Cela montre que la France appartient {!au petit club}au petit club des marines capables de projeter leur puissance loin de leurs côtes.",
        ("P", 0.5),
        "{-lien2}{suf}Aussi : Cherbourg, un chantier spécialisé dans les navires militaires. "
        "{suf.1}C'est là qu'a été construit le Suffren, inauguré en juillet 2019 et essayé en mer à partir d'avril 2020.",
        "{-suf}",
    ], vis={
        "nav": dict(type="liste", titre="Idée 2 · une marine de premier rang", cles=["seule", "dissuasion", "Suffren"], items=[
            "Un porte-avions à propulsion nucléaire : la seule puissance avec les États-Unis",
            "4 sous-marins nucléaires lanceurs d'engins (SNLE) : la dissuasion nucléaire, comme les États-Unis, la Russie, le Royaume-Uni, la Chine, l'Inde",
            "5 sous-marins d'attaque : le Suffren, premier d'une nouvelle génération"], x=150, y=130, w=980),
        "vocab": dict(type="liste", titre="Mots clés", cles=["SNLE", "dissuasion"], items=[
            "SNLE : sous-marin nucléaire lanceur d'engins, qui porte la dissuasion nucléaire",
            "Dissuasion nucléaire : empêcher une attaque par la menace d'une riposte nucléaire"], x=170, y=180, w=940),
        "rang": dict(type="mot", t="2e marine d'Europe", g="derrière la Royal Navy · 259 801 t de bâtiments de combat (1er janvier 2026)", y=250, taille=88),
        "ph1": dict(type="tableau", img="g1-e6-charles-de-gaulle", de=[1.05, .5, .5], a=[1.4, .55, .45],
                    legende="Le porte-avions Charles de Gaulle, 2024 · photo Matgrt, CC BY 4.0 (Wikimedia Commons)"),
        "lien2": dict(type="note", terme="Cela montre que…", cles=["club", "loin de leurs côtes"],
                      t="La France appartient au petit club des marines capables de projeter leur puissance loin de leurs côtes.",
                      etape="Libye, 2011 : les avions du Charles de Gaulle frappent des cibles à terre depuis la mer", x=170, y=200, w=940),
        "suf": dict(type="def", cles=["Cherbourg", "Suffren"], terme="Aussi · Cherbourg",
                    t="Un chantier spécialisé dans les navires militaires : il a construit le Suffren.",
                    etape="Inauguré en juillet 2019 · essayé en mer à partir d'avril 2020", x=170, y=200, w=940),
    }),

    # ================================================================ V.1, idée 3 : CMA CGM et le pavillon
    dict(id="cmacgm", chap="V.1 · CMA CGM et le pavillon", fond="aube", humeur="lumiere",
         retenir="CMA CGM, 3e armateur de porte-conteneurs du monde, siège à Marseille : française par son siège plus que par ses navires. Exemple : ses navires sont construits en Asie et la plupart naviguent sous pavillon étranger ; le CMA CGM Notre Dame et ses neuf navires jumeaux, sous pavillon français, sont l'exception.",
         beats=[
        "{cma}Idée trois. La France a un armateur de rang mondial : CMA CGM. {cma.1}Jacques Saadé fonde la CMA en 1978 ; "
        "elle devient CMA CGM en 1996, en fusionnant avec la CGM, puis grandit en rachetant d'autres compagnies. Aujourd'hui, c'est le troisième armateur de porte-conteneurs du monde, et son siège est à Marseille.",
        "{-cma}{ph2}Voici l'exemple. À Marseille, la tour CMA CGM domine le port.",
        "{-ph2}{pav}Mais regarde les navires. Ils sont construits en Asie. "
        "{pav.1}Et la plupart naviguent sous pavillon étranger. Le {!pavillon}pavillon, c'est la nationalité sous laquelle un navire est immatriculé. "
        "L'exception : le CMA CGM Notre Dame, construit en Chine, et ses neuf navires jumeaux naviguent sous pavillon français.",
        "{-pav}{fr}Alors, qu'est-ce qui est français chez CMA CGM ? {fr.g}Son siège et ses centres de décision, bien plus que "
        "{fr.d}le pavillon de ses navires, ses équipages ou son capital. La mondialisation brouille la nationalité du transport maritime.",
        "{-fr}{lien3}Cela montre que la nationalité d'un armateur tient désormais à {!son siège}son siège, plutôt qu'à ses navires.",
        ("P", 0.5),
        "{-lien3}",
    ], vis={
        "cma": dict(type="def", cles=["troisième", "Marseille"], terme="Idée 3 · la marine marchande",
                    t="CMA CGM : le troisième armateur de porte-conteneurs du monde, dont le siège est à Marseille.",
                    etape="Jacques Saadé fonde la CMA en 1978 · CMA CGM depuis 1996", x=170, y=200, w=940),
        "ph2": dict(type="tableau", img="g1-e6-cmacgm", de=[1.0, .5, .5], a=[1.3, .5, .4],
                    legende="Marseille : la tour CMA CGM au-dessus du port · photo Jeanne Menjoulet, CC BY 2.0 (Wikimedia Commons)"),
        "pav": dict(type="def", cles=["Asie", "pavillon étranger"], terme="Exemple · les navires de CMA CGM",
                    t="Ses navires sont construits en Asie ; la plupart naviguent sous pavillon étranger.",
                    etape="Pavillon : la nationalité sous laquelle un navire est immatriculé · l'exception : le CMA CGM Notre Dame, pavillon français", x=170, y=200, w=940),
        "fr": dict(type="cols", g="Français par…", gq="son siège et ses centres de décision, à Marseille",
                   d="Bien moins par…", dq="le pavillon de ses navires, ses équipages, son capital", vs="≠"),
        "lien3": dict(type="note", terme="Cela montre que…", cles=["siège"],
                      t="La nationalité d'un armateur tient désormais à son siège plutôt qu'à ses navires.",
                      etape="La mondialisation brouille la nationalité du transport maritime", x=170, y=200, w=940),
    }),

    # ================================================================ V.1, idée 4 : les chantiers
    dict(id="chantiers", chap="V.1 · Les chantiers navals", fond="aube", humeur="calme",
         retenir="La construction navale française a reculé au profit des chantiers d'Asie (Japon, puis Corée du Sud, puis Chine), mais elle survit dans des niches d'excellence. Exemple : Saint-Nazaire, les Chantiers de l'Atlantique, plus de 3 000 salariés, les plus grands paquebots de croisière du monde.",
         beats=[
        "Idée quatre. {chx}{chx.1}La construction navale française a reculé, au profit des chantiers d'Asie : d'abord le Japon, puis la Corée du Sud, puis la Chine. "
        "{chx.2}Mais elle survit dans des niches d'excellence : les très grands paquebots de croisière, et les navires militaires.",
        "{-chx}{ph3}L'exemple : Saint-Nazaire. Voici les Chantiers de l'Atlantique, "
        "l'un des plus grands chantiers navals du monde. {ph3.1}Plus de trois mille salariés y construisent les plus grands paquebots de croisière du monde. "
        "Regarde la taille du paquebot en construction.",
        "{-ph3}{lien4}Cela montre que la construction navale française survit grâce à {!des niches d'excellence}des niches d'excellence.",
        ("P", 0.4),
        "{-lien4}{also4}Aussi : Cherbourg, qui construit des sous-marins comme le Suffren.",
        "{-also4}",
    ], vis={
        "chx": dict(type="liste", titre="Idée 4 · la construction navale française", cles=["reculé", "niches"], items=[
            "Elle a reculé, au profit des chantiers d'Asie : le Japon, puis la Corée du Sud, puis la Chine",
            "Elle survit dans des niches d'excellence : très grands paquebots de croisière, navires militaires"], x=170, y=180, w=940),
        "ph3": dict(type="tableau", img="g1-e6-saint-nazaire", de=[1.0, .5, .5], a=[1.35, .58, .55],
                    legende="Saint-Nazaire : les Chantiers de l'Atlantique, vue aérienne · photo Jibi44, CC BY-SA 4.0 (Wikimedia Commons)"),
        "lien4": dict(type="note", terme="Cela montre que…", cles=["niches"],
                      t="La construction navale française survit grâce à des niches d'excellence.",
                      etape="Saint-Nazaire : plus de 3 000 salariés, les plus grands paquebots de croisière du monde", x=170, y=200, w=940),
        "also4": dict(type="mot", t="Aussi : Cherbourg", g="des sous-marins comme le Suffren", y=260, taille=80),
    }),

    # ================================================================ V.1, idées 5 et 6 : la pêche et les ports
    dict(id="ports", chap="V.1 · La pêche et les ports", fond="aube", humeur="lumiere",
         retenir="La pêche plus que l'énergie en mer : Boulogne-sur-Mer (Manche) et Lorient (Atlantique). 66 ports, mais Marseille et Le Havre ne sont que 53e et 68e du monde par le tonnage, loin de la Northern Range (Anvers, Rotterdam).",
         beats=[
        "Idée cinq. {peche}{peche.1}La puissance maritime française repose aussi sur les ressources de la mer : la pêche, l'énergie et les minerais. "
        "{peche.2}La France a de grands ports de pêche sur la Manche et l'Atlantique, {peche.3}mais peu de gisements d'hydrocarbures en mer.",
        "{-peche}{p1}Zoomons sur la France métropolitaine. Cette carte montre ses ports, ses bases navales et ses chantiers.",
        "{-p1}{p2}L'exemple : ici, sur la Manche, Boulogne-sur-Mer. {p2.1}Et ici, sur la côte atlantique de la Bretagne, Lorient. "
        "Ils comptent parmi les premiers ports de pêche français.",
        "{-p2}{lien5}Cela montre que la pêche reste une vraie ressource de la puissance maritime française, {!contrairement au pétrole et au gaz en mer}contrairement au pétrole et au gaz en mer.",
        ("P", 0.5),
        "{-lien5}{nb}Idée six. La France compte soixante-six ports. {nb.1}Marseille et Le Havre sont les deux principaux.",
        "{-nb}{p3}Mais regarde le nord-est de la carte. Ce trait en pointillés montre la Northern Range, "
        "la grande façade maritime de l'Europe, avec Anvers et Rotterdam. Peu de ports français y sont reliés.",
        "{-p3}{fac}Une {!façade maritime}façade maritime, c'est un littoral bordé de grands ports et de leur arrière-pays, ouvert sur le commerce mondial.",
        "{-fac}{rk}L'exemple. {rk.1}Marseille, premier port français, n'est que cinquante-troisième au monde par le tonnage. "
        "{rk.2}Le Havre est soixante-huitième. Loin derrière Rotterdam et Anvers.",
        "{-rk}{lien6}Cela montre que les ports français restent {!modestes à l'échelle mondiale}modestes à l'échelle mondiale.",
        ("P", 0.5),
        "{-lien6}",
    ], vis={
        "peche": dict(type="liste", titre="Idée 5 · les ressources de la mer", cles=["pêche", "peu"], items=[
            "Les ressources de la mer : la pêche, l'énergie, les minerais", "De grands ports de pêche sur la Manche et l'Atlantique", "Peu de gisements d'hydrocarbures en mer"], x=170, y=180, w=940),
        "p1": dict(type="tableau", img="g1-carte-metro-fr", de=[1.2, .5, .43], a=[1.25, .5, .43], legende=CARTE_METRO),
        "p2": dict(type="tableau", img="g1-carte-metro-fr", de=[1.6, .45, .25], a=[2.3, .4, .22], legende=CARTE_METRO),
        "lien5": dict(type="note", terme="Cela montre que…", cles=["pêche", "contrairement"],
                      t="La pêche reste une vraie ressource de la puissance maritime française, contrairement au pétrole et au gaz en mer.",
                      etape="Boulogne-sur-Mer (Manche) et Lorient (Atlantique)", x=170, y=200, w=940),
        "nb": dict(type="mot", t="66 ports", g="les deux principaux : Marseille et Le Havre", y=250, taille=110),
        "p3": dict(type="tableau", img="g1-carte-metro-fr", de=[1.6, .5, .2], a=[2.3, .53, .1], legende=CARTE_METRO),
        "fac": dict(type="def", cles=["façade"], terme="Mot clé · façade maritime",
                    t="Un littoral bordé de grands ports et de leur arrière-pays, ouvert sur le commerce mondial.",
                    etape="La Northern Range : Anvers, Rotterdam", x=170, y=200, w=940),
        "rk": dict(type="liste", titre="Exemple · les deux premiers ports français, rang mondial par le tonnage", cles=["53e", "68e"], items=[
            "Marseille : 53e", "Le Havre : 68e"], x=330, y=170, w=620),
        "lien6": dict(type="note", terme="Cela montre que…", cles=["modestes"],
                      t="Les ports français restent modestes à l'échelle mondiale.",
                      etape="Loin derrière Rotterdam et Anvers, sur la Northern Range", x=170, y=200, w=940),
    }),

    # ================================================================ V.1, idée 7 : l'économie maritime
    dict(id="economie", chap="V.1 · L'économie maritime", fond="aube", humeur="calme",
         retenir="L'économie maritime : 2,5 % du PIB et environ 300 000 emplois directs, la pêche et les produits de la mer en tête (64 823). La France, 3e pays européen pour la pêche : 34 kg de produits de la mer par habitant et par an, 6 milliards d'euros d'importations, 1,6 milliard d'exportations.",
         beats=[
        "{eco}Idée sept. La puissance maritime, c'est aussi une économie. {eco.1}Environ trois cent mille emplois directs, et deux virgule cinq pour cent du PIB de la France.",
        "{-eco}{ge}Qui travaille pour la mer ? " + TOUS_NOMS + "Voici les emplois directs, secteur par secteur. "
        "{ge.10}D'abord la pêche, l'aquaculture, les produits de la mer et les biotechnologies : soixante-quatre mille huit cent vingt-trois emplois. "
        "{ge.11}Puis la construction et les activités navales, quarante-deux mille. {ge.12}Le nautisme et la plaisance, environ quarante mille. "
        "{ge.13}Les ports de commerce, trente-neuf mille. {ge.14}La défense et l'action de l'État en mer, trente mille. "
        "{ge.15}Le pétrole, vingt-neuf mille. {ge.16}Le transport maritime, vingt-deux mille.",
        "Et les activités d'avenir ? {ge.17}Les énergies marines renouvelables : huit cents emplois seulement, en 2017. "
        "En 2024, on en comptait environ huit mille deux cent cinquante en équivalent temps plein, surtout dans l'éolien en mer. "
        "{ge.18}Les minerais marins : sept cents. C'est encore peu, à côté de trois cent mille.",
        "{-ge}{imp}L'exemple. La France est le troisième pays européen pour la pêche. Les Français mangent trente-quatre kilos de produits de la mer "
        "par habitant et par an. Mais les importations de produits de la mer atteignent six milliards d'euros, {imp.d}contre un virgule six milliard d'exportations.",
        "{-imp}{lien7}Cela montre que la mer fait vivre l'économie française, {!mais que la France dépend des autres}mais que la France dépend des autres pays pour ses produits de la mer.",
        ("P", 0.5),
        "{-lien7}",
    ], vis={
        "eco": dict(type="mot", t="2,5 % du PIB", g="environ 300 000 emplois directs", y=250, taille=110),
        "ge": dict(type="graphe", titre="Emplois maritimes directs en France (Mer et Marine, 2017 ; gouvernement.fr, 2018)", x=140, y=120, w=1000, h=540,
                   marges=[96, 26, 40, 74],
                   ax=dict(x=[0.4, 9.6], y=[0, 72], gx=[], gy=[20, 40, 60], lx="", ly="milliers d'emplois directs"),
                   el=barres_emplois()),
        "imp": dict(type="cols", g="Importations", gq="6 milliards d'euros de produits de la mer", d="Exportations", dq="1,6 milliard d'euros de produits de la mer", vs="vs",
                    repere="La France, 3e pays européen pour la pêche · 34 kg de produits de la mer par habitant et par an"),
        "lien7": dict(type="note", terme="Cela montre que…", cles=["fait vivre", "dépend"],
                      t="La mer fait vivre l'économie française, mais la France dépend des autres pays pour ses produits de la mer.",
                      etape="La pêche et les produits de la mer : le premier employeur maritime", x=170, y=200, w=940),
    }),

    # ================================================================ V.2, idée 1 : la deuxième ZEE
    dict(id="zee", chap="V.2 · La deuxième ZEE", fond="nuit", humeur="lumiere",
         retenir="Une ZEE d'environ 10,7 millions de km², la deuxième du monde : 62 % dans le Pacifique, environ 45 % pour la seule Polynésie française. EXTRAPLAC : étendre le plateau continental au-delà de 200 milles marins (droits sur le sol et le sous-sol, pas sur les poissons). Aussi : la Manche et la Méditerranée, sur la première route maritime du monde.",
         beats=[
        "Deuxième partie : les enjeux géostratégiques. {zz}Idée un. Grâce à ses territoires d'outre-mer, la France a une ZEE d'environ dix virgule sept millions "
        "de kilomètres carrés, {zz.1}la deuxième du monde. C'est ce qui lui permet de se dire {!la deuxième puissance maritime}« la deuxième puissance maritime du monde ».",
        "{-zz}{pac}Où est-elle ? {pac.1}Soixante-deux pour cent de la ZEE française se trouvent dans le Pacifique. "
        "{pac.2}Et la Polynésie française, à elle seule, en représente environ quarante-cinq pour cent.",
        "{-pac}{m6}L'exemple : la Polynésie française, dans le Pacifique Sud. Regarde tous ces cercles : autour de chaque île, deux cents milles marins de ZEE. "
        "{m6.1}Et les flèches rouges ? Ce sont les demandes d'extension du programme {!EXTRAPLAC}EXTRAPLAC.",
        "{-m6}{xp}EXTRAPLAC demande l'extension du plateau continental, au-delà de deux cents milles marins. "
        "{xp.1}C'est un enjeu territorial : des droits sur le sol et le sous-sol marins, sur leurs minerais et leurs hydrocarbures. "
        "Pas sur l'eau, ni sur les poissons au-dessus : ils restent en haute mer. La pêche, elle, dépend de la ZEE.",
        "{-xp}{lien8}Cela montre que l'outre-mer lointain fait de la France {!la deuxième ZEE du monde}la deuxième ZEE du monde.",
        ("P", 0.5),
        "{-lien8}{m7}Aussi, plus près de nous : la Manche et la Méditerranée. Ici, la ZEE française comprend la première route maritime du monde, "
        "qui relie l'Europe du Nord à l'Asie, par Gibraltar et Suez.",
        "{-m7}",
    ], vis={
        "zz": dict(type="def", cles=["10,7", "deuxième"], terme="Idée 1 · s'approprier la mer",
                   t="Grâce à son outre-mer, la France a une ZEE d'environ 10,7 millions de km²…",
                   etape="… la deuxième du monde : « la deuxième puissance maritime du monde »", x=170, y=200, w=940),
        "pac": dict(type="liste", titre="Où est la ZEE française ?", cles=["Pacifique", "Polynésie"], items=[
            "62 % dans le Pacifique", "La seule Polynésie française : environ 45 %"], x=330, y=170, w=620),
        "m6": dict(type="tableau", img="g1-carte-monde-fr", de=[2.2, .14, .45], a=[2.8, .12, .5], legende=CARTE_MONDE),
        "xp": dict(type="def", cles=["plateau continental", "sous-sol"], terme="Mot clé · EXTRAPLAC",
                   t="Le programme français d'extension du plateau continental au-delà de 200 milles marins.",
                   etape="Des droits sur le sol et le sous-sol (minerais, hydrocarbures), pas sur l'eau ni sur ses poissons", x=170, y=200, w=940),
        "lien8": dict(type="note", terme="Cela montre que…", cles=["lointain", "deuxième"],
                      t="L'outre-mer lointain fait de la France la deuxième ZEE du monde.",
                      etape="La Polynésie française : environ 45 % de la ZEE française", x=170, y=200, w=940),
        "m7": dict(type="tableau", img="g1-carte-monde-fr", de=[2.0, .48, .2], a=[2.6, .48, .17], legende=CARTE_MONDE),
    }),

    # ================================================================ V.2, idée 2 : les bases
    dict(id="bases", chap="V.2 · Des bases sur tous les océans", fond="guerre", humeur="tension",
         retenir="Des bases navales outre-mer (Martinique, Guyane, La Réunion, Nouvelle-Calédonie, Polynésie française), en métropole (Toulon, Brest, Cherbourg) et à l'étranger (Djibouti, Abou Dhabi) : contrôler, sécuriser, s'approprier. Exemple : Toulon, port d'attache du Charles de Gaulle et des SNA. Aussi : l'opération Atalanta.",
         beats=[
        "{bsi}Idée deux. La France contrôle et sécurise son espace maritime grâce à des bases navales sur tous les océans.",
        "{-bsi}{bs}{bs.1}Outre-mer : la Martinique, la Guyane, La Réunion, la Nouvelle-Calédonie, la Polynésie française. "
        "{bs.2}En métropole : Toulon, Brest et Cherbourg. {bs.3}Et à l'étranger : Djibouti et Abou Dhabi.",
        "{-bs}{log}La logique est triple. {log.1}Contrôler l'espace maritime mondial : les bases, et les sous-marins en patrouille. "
        "{log.2}Le sécuriser : la route maritime mondiale, les routes entre les territoires français, et les zones d'approvisionnement en matières premières "
        "de l'Afrique de l'Ouest et de la péninsule Arabique. {log.3}Et se l'approprier : la ZEE, et ses demandes d'extension.",
        "{-log}{dur}Ce n'est pas simple. {dur.1}Il faut renouveler le matériel : un enjeu militaire, et financier. "
        "{dur.2}La marine doit s'adapter à une nouvelle géopolitique mondiale : le basculement vers l'Asie. "
        "{dur.3}Elle doit lutter contre la piraterie. {dur.4}Et elle doit surveiller une immense ZEE, jusqu'à Wallis-et-Futuna.",
        "{-dur}{ph4}L'exemple : Toulon, sur la Méditerranée. {ph4.1}C'est le port d'attache du porte-avions Charles de Gaulle "
        "et des sous-marins nucléaires d'attaque. C'est aujourd'hui l'arsenal français le plus actif, parce qu'il est proche des théâtres d'opérations, "
        "en particulier le Moyen-Orient.",
        "{-ph4}{ars}Un {!arsenal}arsenal, c'est une base navale et un chantier de la marine nationale : Toulon, Brest, Cherbourg.",
        "{-ars}{lien9}Cela montre que ses bases permettent à la France de {!contrôler et sécuriser}contrôler et sécuriser des espaces maritimes lointains.",
        ("P", 0.5),
        "{-lien9}{m8}Aussi : le golfe d'Aden, au large de la Somalie. Ici, la France participe à l'opération Atalanta, une opération navale européenne contre la piraterie.",
        "{-m8}",
    ], vis={
        "bsi": dict(type="def", cles=["contrôle", "sécurise", "tous les océans"], terme="Idée 2 · les bases navales",
                    t="La France contrôle et sécurise son espace maritime grâce à des bases navales sur tous les océans.", x=170, y=200, w=940),
        "bs": dict(type="liste", titre="Les bases navales françaises", cles=["Outre-mer", "métropole", "étranger"], items=[
            "Outre-mer : Martinique, Guyane, La Réunion, Nouvelle-Calédonie, Polynésie française",
            "En métropole : Toulon, Brest, Cherbourg", "À l'étranger : Djibouti, Abou Dhabi"], x=150, y=150, w=980),
        "log": dict(type="liste", titre="Une triple logique", cles=["Contrôler", "Sécuriser", "S'approprier"], items=[
            "Contrôler l'espace maritime mondial : les bases, les sous-marins en patrouille",
            "Le sécuriser : la route maritime mondiale, les routes entre territoires français, les zones d'approvisionnement (Afrique de l'Ouest, péninsule Arabique)",
            "S'approprier : la ZEE et ses demandes d'extension"], x=150, y=140, w=980),
        "dur": dict(type="liste", titre="Sécuriser un espace maritime, c'est…", items=[
            "Renouveler le matériel : un enjeu militaire et financier", "S'adapter au basculement vers l'Asie",
            "Lutter contre la piraterie", "Surveiller une immense ZEE, jusqu'à Wallis-et-Futuna"], x=150, y=130, w=980),
        "ph4": dict(type="tableau", img="g1-e6-toulon", de=[1.0, .5, .5], a=[1.35, .55, .4],
                    legende="Le port militaire de Toulon · photo Jesfr, CC BY-SA 3.0 (Wikimedia Commons)"),
        "ars": dict(type="def", cles=["arsenal"], terme="Mot clé · arsenal",
                    t="Une base navale et un chantier de la marine nationale.",
                    etape="Toulon, Brest, Cherbourg", x=170, y=200, w=940),
        "lien9": dict(type="note", terme="Cela montre que…", cles=["contrôler", "sécuriser"],
                      t="Ses bases permettent à la France de contrôler et sécuriser des espaces maritimes lointains.",
                      etape="Toulon : l'arsenal français le plus actif, proche du Moyen-Orient", x=170, y=200, w=940),
        "m8": dict(type="tableau", img="g1-carte-monde-fr", de=[2.2, .58, .33], a=[2.8, .6, .35], legende=CARTE_MONDE),
    }),

    # ================================================================ V.2, idées 3 et 4 : l'énergie et les ports
    dict(id="energie", chap="V.2 · L'énergie et les ports", fond="aube", humeur="mystere",
         retenir="Pas de grands gisements d'hydrocarbures en mer : l'enjeu est de sécuriser les approvisionnements par la mer (canal du Mozambique : TotalEnergies, premier opérateur gazier d'Afrique ; la ZEE des îles Éparses, prometteuse pour le gaz) et de développer les énergies marines renouvelables (l'éolien en mer produit déjà). Des ports modernisés par l'État et les collectivités : Fos 4XL.",
         beats=[
        "{en}Idée trois : l'énergie. {en.1}La France n'a pas de grands gisements d'hydrocarbures en mer. "
        "{en.2}Le véritable enjeu, c'est donc de sécuriser ses approvisionnements en énergie par la mer. {en.3}Et les énergies marines renouvelables ? L'éolien en mer produit déjà de l'électricité ; "
        "les marées, les vagues et la chaleur de la mer restent un potentiel. Souviens-toi : environ huit mille emplois en 2024, un secteur encore petit.",
        "{-en}{m9}L'exemple : le canal du Mozambique. Au large du Mozambique, l'entreprise française TotalEnergies, "
        "premier opérateur gazier d'Afrique, met en valeur d'immenses réserves de gaz. {m9.1}Et tout près, les îles Éparses : "
        "leur ZEE française est prometteuse pour le gaz.",
        "{-m9}{lien10}Cela montre que l'enjeu énergétique de la France en mer est {!de sécuriser ses approvisionnements}de sécuriser ses approvisionnements.",
        ("P", 0.5),
        "{-lien10}Idée quatre. {mod}{mod.1}Des projets de modernisation, financés par l'État et les collectivités territoriales, cherchent à garder les ports français compétitifs "
        "dans la mondialisation. {mod.2}Ils diversifient aussi leurs activités : la croisière, par exemple. "
        "{mod.3}Et l'État entretient des complexes militaro-industriels navals.",
        "{-mod}{p4}L'exemple : Marseille-Fos. {p4.1}Le projet Fos quatre XL agrandit les terminaux à conteneurs du port, pour le garder compétitif dans la mondialisation.",
        "{-p4}{lien11}Cela montre que l'investissement public cherche à {!garder les ports français dans la course}garder les ports français dans la course.",
        ("P", 0.4),
        "{-lien11}{also11}Aussi : Brest, Cherbourg et Toulon, les complexes militaro-industriels navals entretenus par l'État.",
        "{-also11}",
    ], vis={
        "en": dict(type="liste", titre="Idée 3 · l'enjeu énergétique", cles=["pas", "sécuriser", "renouvelables"], items=[
            "Pas de grands gisements d'hydrocarbures en mer", "Le véritable enjeu : sécuriser les approvisionnements en énergie par la mer",
            "Énergies marines renouvelables : l'éolien en mer produit déjà ; marées, vagues, chaleur de la mer restent un potentiel"], x=150, y=150, w=980),
        "m9": dict(type="tableau", img="g1-carte-monde-fr", de=[2.3, .57, .45], a=[2.9, .57, .5], legende=CARTE_MONDE),
        "lien10": dict(type="note", terme="Cela montre que…", cles=["sécuriser"],
                       t="L'enjeu énergétique de la France en mer est de sécuriser ses approvisionnements.",
                       etape="Canal du Mozambique : TotalEnergies, premier opérateur gazier d'Afrique · la ZEE des îles Éparses", x=170, y=200, w=940),
        "mod": dict(type="liste", titre="Idée 4 · moderniser les ports", cles=["compétitifs", "croisière", "militaro-industriels"], items=[
            "Des projets financés par l'État et les collectivités : rester compétitifs dans la mondialisation",
            "Diversifier les activités : la croisière", "Entretenir des complexes militaro-industriels navals"], x=150, y=150, w=980),
        "p4": dict(type="tableau", img="g1-carte-metro-fr", de=[2.2, .57, .6], a=[3.0, .56, .63], legende=CARTE_METRO),
        "lien11": dict(type="note", terme="Cela montre que…", cles=["investissement public", "course"],
                       t="L'investissement public cherche à garder les ports français dans la course.",
                       etape="Marseille-Fos : le projet Fos 4XL agrandit les terminaux à conteneurs", x=170, y=200, w=940),
        "also11": dict(type="mot", t="Aussi : Brest, Cherbourg, Toulon", g="des complexes militaro-industriels navals entretenus par l'État", y=260, taille=64),
    }),

    # ================================================================ V.3, idées 1 et 2 : protéger la mer
    dict(id="proteger", chap="V.3 · Protéger la mer", fond="aube", humeur="calme",
         retenir="Plus de 5 000 km de côtes en métropole et une ZEE de près de 11 millions de km² : une responsabilité particulière (réserve de Scandola, Corse). Aires marines protégées : 0,3 % des eaux françaises en 2006 → 23,5 % en juillet 2019, 546 AMP, 97 % de l'espace maritime outre-mer (parc naturel de la mer de Corail, 2014).",
         beats=[
        "Troisième partie : gérer la mer. {resp}Idée un. Avec plus de cinq mille kilomètres de côtes en métropole, et une ZEE de près de onze millions de kilomètres carrés, "
        "la France a une responsabilité particulière dans la protection de la mer. {resp.1}Les espaces protégés préservent des côtes et des fonds fragiles.",
        "{-resp}{con}Un signe : en juillet 2018, les députés ont voté l'inscription de la préservation des mers et des océans dans l'article trente-quatre de la Constitution. "
        "{con.1}Mais attention : la révision constitutionnelle qui portait cet amendement n'a jamais abouti.",
        "{-con}{ph5}L'exemple : la réserve naturelle de Scandola, sur la côte ouest de la Corse, en Corse-du-Sud. "
        "Des falaises rouges, une eau limpide. {ph5.1}Cet espace protégé préserve une côte et des fonds fragiles de la pression humaine.",
        "{-ph5}{lien12}Cela montre que la France protège {!ses côtes les plus fragiles}ses côtes et ses fonds les plus fragiles.",
        ("P", 0.5),
        "{-lien12}{ga}Idée deux. La France a construit un réseau dense d'aires marines protégées. Et il a grandi très vite. "
        "{ga.1}En 2006, zéro virgule trois pour cent des eaux françaises étaient protégées. {ga.2}{ga.3}En 2009, zéro virgule huit. "
        "{ga.4}{ga.5}En 2013, trois virgule huit. {ga.6}{ga.7}Et puis, un bond : seize virgule trois pour cent en 2014. "
        "{ga.8}{ga.9}En juillet 2019 : vingt-trois virgule cinq pour cent, avec cinq cent quarante-six aires marines protégées.",
        "{-ga}{om}Où sont-elles ? Surtout outre-mer. {om.1}Parce que la France est le deuxième espace maritime du monde, plus de dix millions de kilomètres carrés, "
        "{om.2}et que quatre-vingt-dix-sept pour cent de cet espace se trouvent outre-mer.",
        "{-om}{cor}Alors, que s'est-il passé en 2014 ? L'exemple : le parc naturel de la mer de Corail, autour de la Nouvelle-Calédonie. "
        "{cor.1}Sa création, en 2014, explique le bond de trois virgule huit à seize virgule trois pour cent.",
        "{-cor}{lien13}Cela montre que le réseau français d'aires marines protégées a grandi vite, {!et qu'il se trouve surtout outre-mer}et qu'il se trouve surtout outre-mer.",
        ("P", 0.5),
        "{-lien13}",
    ], vis={
        "resp": dict(type="def", cles=["5 000", "11 millions", "responsabilité"], terme="Idée 1 · une responsabilité particulière",
                     t="Plus de 5 000 km de côtes en métropole, une ZEE de près de 11 millions de km² : la France doit protéger la mer.",
                     etape="Les espaces protégés préservent des côtes et des fonds fragiles", x=170, y=200, w=940),
        "con": dict(type="note", terme="Juillet 2018 · article 34 de la Constitution", cles=["jamais abouti"],
                    t="Les députés votent l'inscription de la préservation des mers et des océans dans la Constitution…",
                    etape="… mais la révision constitutionnelle qui portait cet amendement n'a jamais abouti", x=170, y=200, w=940),
        "ph5": dict(type="tableau", img="g1-e6-scandola", de=[1.0, .5, .5], a=[1.3, .4, .45],
                    legende="La réserve naturelle de Scandola, côte ouest de la Corse · photo Jean-Pol Grandmont, CC BY 3.0 (Wikimedia Commons)"),
        "lien12": dict(type="note", terme="Cela montre que…", cles=["fragiles"],
                       t="La France protège ses côtes et ses fonds les plus fragiles.",
                       etape="Scandola, Corse-du-Sud", x=170, y=200, w=940),
        "ga": dict(type="graphe", titre="Part des eaux françaises en aires marines protégées (ministère de la Transition écologique, juillet 2019)",
                   x=140, y=120, w=1000, h=540, marges=[96, 40, 40, 74],
                   ax=dict(x=[2005, 2020.5], y=[0, 28], gx=[2006, 2009, 2014, 2019], gy=[10, 20], lx="", ly="% des eaux françaises"),
                   el=courbe_amp()),
        "om": dict(type="liste", titre="Pourquoi surtout outre-mer ?", cles=["deuxième", "97 %"], items=[
            "La France : 2e espace maritime du monde, plus de 10 millions de km²", "97 % de cet espace se trouvent outre-mer"], x=330, y=170, w=620),
        "cor": dict(type="def", cles=["2014", "bond"], terme="Exemple · le parc naturel de la mer de Corail",
                    t="Autour de la Nouvelle-Calédonie, créé en 2014.",
                    etape="Eaux françaises protégées : 3,8 % en 2013 → 16,3 % en 2014", x=170, y=200, w=940),
        "lien13": dict(type="note", terme="Cela montre que…", cles=["vite", "outre-mer"],
                       t="Le réseau français d'aires marines protégées a grandi vite, et il se trouve surtout outre-mer.",
                       etape="23,5 % des eaux françaises en juillet 2019 · 546 AMP", x=170, y=200, w=940),
    }),

    # ================================================================ V.3, idée 3 : la synthèse
    dict(id="synthese", chap="V.3 · Le thème sur une carte", fond="nuit", humeur="lumiere",
         retenir="Les espaces maritimes dans la mondialisation : 1) un espace de circulation, 2) un enjeu économique, 3) un enjeu stratégique. Les 3 premiers domaines maritimes : les États-Unis, le Royaume-Uni, la France. Les 5 premiers pays pêcheurs : Chine, Indonésie, Pérou, Russie, États-Unis. Exemple : la mer de Chine méridionale, où les trois se superposent.",
         beats=[
        "{s0}Idée trois. Maintenant, prenons du recul. Tout le thème tient sur une seule carte : les espaces maritimes dans la mondialisation. "
        "{s0.1}Elle a trois parties, et elles forment aussi {!un plan tout prêt}un plan tout prêt.",
        "{-s0}{tri}{tri.1}Un : un espace de circulation. Les grandes autoroutes maritimes entre les trois pôles de l'économie mondiale, les routes secondaires, "
        "les routes arctiques de substitution à mesure que la banquise fond, et les façades maritimes. "
        "{tri.2}Deux : des enjeux économiques. Les zones de pêche, les gisements d'hydrocarbures en mer, les grands ports, et les États aux plus vastes domaines maritimes. "
        "{tri.3}Trois : des enjeux stratégiques. Les passages stratégiques, les zones de piraterie, et les rivalités entre États riverains pour les ressources, dans l'Arctique et en mer de Chine méridionale.",
        "{-tri}{s1}Maintenant, lis la carte. {s1.1}Dans les encadrés, les trois premiers États par le domaine maritime : les États-Unis, le Royaume-Uni et la France. "
        "Attention : d'autres classements des ZEE placent l'Australie et la Russie devant le Royaume-Uni.",
        "{-s1}{s2}En orange, les cinq premiers États par le volume de pêche : la Chine, l'Indonésie, le Pérou, la Russie et les États-Unis.",
        "{-s2}{s3}Et les triangles : les grands ports. Rotterdam, Dubaï, Singapour, Busan, et les ports chinois, comme Shanghai, Ningbo, Qingdao, Shenzhen et Hong Kong.",
        "{-s3}{s4}L'exemple : la mer de Chine méridionale. C'est à la fois une autoroute vers les grands ports chinois, "
        "une zone de pêche et d'hydrocarbures, et une zone de rivalité entre États riverains pour des îles et des ZEE.",
        "{-s4}{lien14}Cela montre que la circulation, les enjeux économiques et les enjeux stratégiques {!se superposent}se superposent dans les mêmes espaces maritimes.",
        ("P", 0.5),
        "{-lien14}",
    ], vis={
        "s0": dict(type="tableau", img="g1-carte-synth-fr", de=[1.22, .5, .37], a=[1.28, .5, .37], legende=CARTE_SYNTH),
        "tri": dict(type="liste", titre="Idée 3 · les espaces maritimes dans la mondialisation", cles=["circulation", "économiques", "stratégiques"], items=[
            "Un espace de circulation : autoroutes entre les trois pôles, routes secondaires, routes arctiques, façades",
            "Des enjeux économiques : zones de pêche, hydrocarbures en mer, grands ports, les plus vastes domaines maritimes",
            "Des enjeux stratégiques : passages stratégiques, zones de piraterie, rivalités (Arctique, mer de Chine méridionale)"], x=150, y=140, w=980),
        "s1": dict(type="tableau", img="g1-carte-synth-fr", de=[1.6, .4, .2], a=[2.2, .4, .2], legende=CARTE_SYNTH),
        "s2": dict(type="tableau", img="g1-carte-synth-fr", de=[1.3, .5, .38], a=[1.5, .52, .4], legende=CARTE_SYNTH),
        "s3": dict(type="tableau", img="g1-carte-synth-fr", de=[2.0, .7, .3], a=[2.4, .74, .3], legende=CARTE_SYNTH),
        "s4": dict(type="tableau", img="g1-carte-synth-fr", de=[2.4, .74, .32], a=[2.8, .76, .38], legende=CARTE_SYNTH),
        "lien14": dict(type="note", terme="Cela montre que…", cles=["se superposent"],
                       t="La circulation, les enjeux économiques et les enjeux stratégiques se superposent dans les mêmes espaces maritimes.",
                       etape="La mer de Chine méridionale : autoroute, zone de pêche et d'hydrocarbures, zone de rivalité", x=170, y=200, w=940),
    }),

    # ================================================================ V.3, idée 4 : le bilan
    dict(id="verdict", chap="V.3 · Le bilan", fond="nuit", humeur="mystere",
         retenir="La France est-elle une grande puissance maritime ? Oui : la 2e ZEE, tous les océans, un porte-avions nucléaire et des sous-marins, CMA CGM, Saint-Nazaire. Mais : des ports de second rang, une construction navale en recul, un matériel coûteux, des territoires lointains. « Entre puissance et peur du déclin. »",
         beats=[
        "{vq}Idée quatre, le bilan. La France est-elle une grande puissance maritime ?",
        "{-vq}{bal}{bal.g}Oui : par sa ZEE, la deuxième du monde, sa présence sur tous les océans, sa marine, "
        "avec un porte-avions nucléaire et des sous-marins, et ses entreprises et ses chantiers de rang mondial. "
        "{bal.d}Mais : ses ports sont de second rang, sa construction navale a reculé, son matériel coûte cher à renouveler, "
        "et son espace maritime est surtout fait de territoires lointains.",
        "{-bal}{dec}La France se trouve donc {!entre puissance et peur du déclin}« entre puissance et peur du déclin ».",
        "{-dec}{ex14}L'exemple, en deux chiffres. {ex14.g}Marseille, premier port français, n'est que cinquante-troisième au monde. "
        "{ex14.d}Alors que la ZEE française couvre dix virgule sept millions de kilomètres carrés : la deuxième du monde.",
        "{-ex14}{lien15}Cela montre que la France est une grande puissance maritime en mer, {!mais seulement moyenne par ses ports}mais seulement une puissance moyenne par ses ports.",
        ("P", 0.6),
        "{-lien15}",
    ], vis={
        "vq": dict(type="question", t="La France est-elle une grande puissance maritime ?"),
        "bal": dict(type="cols", g="Puissance", gq="2e ZEE · tous les océans · porte-avions nucléaire et sous-marins · CMA CGM · Saint-Nazaire",
                    d="Limites", dq="ports de second rang · construction navale en recul · matériel coûteux · territoires lointains", vs="+"),
        "dec": dict(type="mot", t="Entre puissance et peur du déclin", g="le bilan de la puissance maritime française", y=250, taille=66),
        "ex14": dict(type="cols", g="Marseille", gq="premier port français : seulement 53e au monde", d="La ZEE",
                     dq="10,7 millions de km² : 2e au monde", vs="vs"),
        "lien15": dict(type="note", terme="Cela montre que…", cles=["en mer", "ports"],
                       t="La France est une grande puissance maritime en mer…",
                       etape="… mais seulement une puissance moyenne par ses ports", x=170, y=200, w=940),
    }),

    # ================================================================ à toi : un paragraphe argumenté
    dict(id="essai", chap="À toi · un paragraphe argumenté", fond="aube", humeur="calme",
         retenir="Un paragraphe sur la France : un jugement · sécuriser les routes (bases, Toulon, Atalanta) · s'approprier les ressources (2e ZEE, EXTRAPLAC) · peser sur les échanges (CMA CGM, 3e) · des limites (Marseille 53e, construction navale en recul, matériel coûteux) · un bilan.",
         beats=[
        "{ex1}À toi. Voici une problématique du thème. {!Quel rôle}En t'appuyant sur l'exemple de la France, et sur d'autres exemples étudiés, "
        "quel rôle jouent les puissances maritimes dans l'espace maritime mondial ?",
        "{-ex1}{pa1}Rédige un seul paragraphe, sur la France : un jugement, trois rôles avec des exemples précis, une limite, et un bilan.",
        "{-pa1}",
        ("P", 2.0),
        "Voici un paragraphe modèle, écrit pour cette vidéo. {mod1}{mod1.1}Les puissances maritimes comme la France jouent un rôle majeur dans l'espace maritime mondial, "
        "mais un rôle limité. {mod1.2}D'abord, elles le sécurisent : la France a des bases navales sur tous les océans, de Toulon à Djibouti et Abou Dhabi, "
        "et elle participe à l'opération Atalanta contre la piraterie. {mod1.3}Ensuite, elles s'approprient ses ressources : avec environ dix virgule sept millions "
        "de kilomètres carrés, la France a la deuxième ZEE du monde, et le programme EXTRAPLAC cherche à étendre son plateau continental. "
        "{mod1.4}Enfin, elles pèsent sur les échanges : CMA CGM, dont le siège est à Marseille, est le troisième armateur de porte-conteneurs du monde. "
        "{mod1.5}Pourtant, cette puissance a des limites : Marseille n'est que le cinquante-troisième port du monde, la construction navale a reculé, et le matériel coûte cher à renouveler. "
        "{mod1.6}Les puissances maritimes organisent donc l'espace maritime, mais une grande puissance comme la France dépend de territoires lointains et d'un matériel coûteux : "
        "elle se trouve entre puissance et peur du déclin.",
    ], vis={
        "ex1": dict(type="exo", niveau="essay",
                    titre="En t'appuyant sur l'exemple de la France et sur d'autres exemples étudiés, quel rôle jouent les puissances maritimes dans l'espace maritime mondial ?",
                    src="Une problématique du thème", enonce=["Un paragraphe sur la France : jugement · trois rôles · une limite · bilan"]),
        "pa1": dict(type="pause", t="Rédige un paragraphe sur la France : un jugement, trois rôles avec des exemples, une limite, un bilan.",
                    sous="Mets la vidéo en pause, écris-le sur une feuille, puis relance pour voir un modèle."),
        "mod1": dict(type="liste", titre="Un paragraphe modèle, écrit pour cette vidéo", petit=True, cles=["majeur", "limité", "déclin"], items=[
            "Jugement : un rôle majeur, mais limité",
            "Sécuriser : des bases sur tous les océans (Toulon, Djibouti, Abou Dhabi) · l'opération Atalanta",
            "S'approprier : la 2e ZEE du monde, 10,7 millions de km² · EXTRAPLAC",
            "Peser sur les échanges : CMA CGM, Marseille, 3e armateur de porte-conteneurs",
            "Limites : Marseille seulement 53e · construction navale en recul · matériel coûteux",
            "Bilan : elles organisent l'espace maritime, mais la France dépend de territoires lointains et d'un matériel coûteux"],
            x=130, y=100, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Récap", fond="nuit", humeur="calme", beats=[
        "{carte}Résumons. {carte.1}Les aspects de la puissance maritime française : un outre-mer sur tous les océans, une marine de premier rang, "
        "avec un porte-avions nucléaire et quatre SNLE, CMA CGM, troisième armateur du monde, et les chantiers de Saint-Nazaire. "
        "{carte.2}Mais soixante-six ports modestes, Marseille cinquante-troisième, et une économie maritime de deux virgule cinq pour cent du PIB, la pêche en tête. "
        "{carte.3}Les enjeux : la deuxième ZEE du monde, dix virgule sept millions de kilomètres carrés, des bases de Toulon à Djibouti, "
        "Atalanta, le gaz du canal du Mozambique, et Fos quatre XL. "
        "{carte.4}Et la gestion : les aires marines protégées, vingt-trois virgule cinq pour cent des eaux françaises en 2019. "
        "Le bilan : entre puissance et peur du déclin.",
        ("P", 4.0),
        "{-carte}{fin}Prochain épisode : la géographie à l'épreuve. Comment transformer tout ce thème en réponse à une question problématisée, et en analyse de document.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="LA FRANCE EN MER", branches=[
            dict(t="V.1 · Les aspects", items=["outre-mer : tous les océans", "porte-avions · 4 SNLE · Suffren", "CMA CGM 3e · Saint-Nazaire"]),
            dict(t="Ports et économie", items=["66 ports · Marseille 53e", "2,5 % du PIB", "300 000 emplois directs"]),
            dict(t="V.2 · Les enjeux", items=["ZEE 10,7 M km², 2e", "Toulon · Djibouti · Atalanta", "gaz du Mozambique · Fos 4XL"]),
            dict(t="V.3 · Protéger et juger", items=["AMP : 23,5 % (2019)", "Scandola · parc de la mer de Corail", "puissance et peur du déclin"])]),
        "fin": dict(type="mot", t="Prochain épisode : la géographie à l'épreuve", g="Épisode 7 · La géographie à l'épreuve", y=270, taille=60),
    }),
]

QUIZ = [
    dict(q="Quelle autre puissance que la France possède un porte-avions à propulsion nucléaire ?",
         r=["Les États-Unis", "Le Royaume-Uni", "La Chine", "La Russie"], ok=0, voir="nav",
         ex="La France est la seule puissance, avec les États-Unis, à posséder un porte-avions à propulsion nucléaire : le Charles de Gaulle."),
    dict(q="Combien de sous-marins nucléaires lanceurs d'engins (SNLE) la France possède-t-elle ?",
         r=["Quatre", "Deux", "Cinq", "Onze"], ok=0, voir="nav",
         ex="Quatre SNLE portent la dissuasion nucléaire ; la France a aussi cinq sous-marins d'attaque, comme le Suffren."),
    dict(q="Pourquoi CMA CGM est-elle « française » ?",
         r=["Par son siège et ses centres de décision, à Marseille", "Parce que tous ses navires naviguent sous pavillon français",
            "Parce que tous ses navires sont construits à Saint-Nazaire", "Parce que son capital est entièrement français"], ok=0, voir="fr",
         ex="Ses navires sont construits en Asie et la plupart naviguent sous pavillon étranger (le CMA CGM Notre Dame et ses navires jumeaux, sous pavillon français, sont l'exception) : la mondialisation brouille la nationalité du transport maritime."),
    dict(q="Quelle est la superficie et le rang mondial de la ZEE française ?",
         r=["Environ 10,7 millions de km², la deuxième du monde", "Environ 3 millions de km², la dixième du monde",
            "Environ 10,7 millions de km², la première du monde", "Environ 4 000 km², la deuxième du monde"], ok=0, voir="zz",
         ex="Grâce aux territoires d'outre-mer ; 62 % de cette ZEE se trouvent dans le Pacifique."),
    dict(q="Quel territoire, à lui seul, donne à la France environ 45 % de sa ZEE ?",
         r=["La Polynésie française", "La Nouvelle-Calédonie", "La Réunion", "La Guyane"], ok=0, voir="m6",
         ex="L'outre-mer lointain fait de la France la deuxième ZEE du monde."),
    dict(q="Quel port est le port d'attache du Charles de Gaulle et l'arsenal français le plus actif ?",
         r=["Toulon", "Brest", "Cherbourg", "Le Havre"], ok=0, voir="ph4",
         ex="Toulon est proche des théâtres d'opérations, en particulier le Moyen-Orient."),
    dict(q="Quelle part des eaux françaises était en aires marines protégées en juillet 2019 ?",
         r=["23,5 %", "3,8 %", "16,3 %", "97 %"], ok=0, voir="ga",
         ex="0,3 % en 2006, 16,3 % en 2014 après le parc naturel de la mer de Corail, 23,5 % en juillet 2019, avec 546 AMP."),
    dict(q="Quel est le rang de Marseille parmi les ports du monde, par le tonnage ?",
         r=["53e", "3e", "10e", "68e"], ok=0, voir="ex14",
         ex="Grande puissance maritime en mer, la France n'est qu'une puissance moyenne par ses ports : « entre puissance et peur du déclin »."),
]

CREDITS = [
    "Cartes : « La France, une grande puissance maritime », « Ports, bases navales et chantiers de la France métropolitaine » et « Les espaces maritimes dans la mondialisation », dessinées à partir des données Natural Earth (domaine public) ; ZEE française figurée par des cercles approximatifs de 200 milles marins.",
    "Photos (Wikimedia Commons) : le porte-avions Charles de Gaulle, Matgrt, CC BY 4.0 · la tour CMA CGM à Marseille, Jeanne Menjoulet, CC BY 2.0 · les Chantiers de l'Atlantique, Saint-Nazaire, Jibi44, CC BY-SA 4.0 · le port militaire de Toulon, Jesfr, CC BY-SA 3.0 · la réserve naturelle de Scandola, Jean-Pol Grandmont, CC BY 3.0.",
    "Emplois maritimes : Mer et Marine (2017) et gouvernement.fr (2018). Aires marines protégées : ministère de la Transition écologique (juillet 2019). Tonnage des marines : Flottes de combat ; Euronaval, Defense Shipbuilding 2026 (1er janvier 2026). Paragraphe modèle écrit pour cette vidéo.",
    "Musique : originale. Voix : synthétique.",
]
