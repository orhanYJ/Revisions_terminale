"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 2 : « Les richesses de la mer et son réseau caché ».

Traduction et adaptation de g1_2.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md :
mêmes scènes, mêmes visuels, mêmes repères ; cartes en français (dnl/serie/img/g1-carte-*-fr.jpg).
Contenu : ressources marines (pêche, hydrocarbures en mer, minerais et sable, énergies marines, menaces) puis
communication et échanges (câbles sous-marins, croisières, migrants).
Citation de Hein et al. (Nature Reviews Earth & Environment, 2020) traduite de l'anglais, et présentée comme telle.
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-2"
NOTION = "Les espaces maritimes"
NUM = 2
TITRE = "Les richesses de la mer et son réseau caché"
SUIVANT = "Épisode 3 · ZEE, détroits et haute mer"
RYTHME = "vivant"
PRONONCIATION = {"Deepwater Horizon": "Dip-ouâteur Horaïzonne", "Covid-19": "Covid dix-neuf",
                 "Huizhou": "Houï-djo", "CNOOC": "Cé-nouk", "Øresund": "Eu-reu-sunde", "Houthis": "Houtis",
                 "Clarion-Clipperton": "Kla-rion Klip-pèr-tonne", "Hein": "Haïne", "Waterworth": "Wo-teur-weurss",
                 "Nassau": "Nas-sô", "CLIA": "Cé-èl-i-a", "Bab el-Mandeb": "Bab èl-Mann-dèb", "Meta": "Méta",
                 "Bermudes": "Bèr-mude"}

def nb(v):
    """Nombre à la française pour l'écran : virgule décimale."""
    return f"{v:g}".replace(".", ",")

MAP_SYNTH = "Carte : la mer, un espace d'enjeux · données Natural Earth"
MAP_CHOKE = "Carte : le pétrole et les détroits · données Natural Earth"
MAP_ROUTES = "Carte : routes maritimes · données Natural Earth"
MAP_SCS = "Carte : mer de Chine méridionale · données Natural Earth"


def barres(rangs, xmax, pxu):
    """Barres horizontales d'un graphe : (nom, valeur, couleur) de haut en bas ; étiquette à droite de la barre."""
    n = len(rangs)
    return [dict(type="droite", pts=[[0, n - i], [v, n - i]], c=c, ep=34, lbl=l,
                 lp=[v + (6.5 * len(l) + 16) / pxu, n - i]) for i, (l, v, c) in enumerate(rangs)]


# Pêche 2022 (millions de tonnes) : pêche de capture puis aquaculture, empilées (mêmes données que l'édition anglaise)
PECHE = [("Chine", 13.18, 75.39, "88,6"), ("Indonésie", 7.40, 14.63, "22,0"), ("Inde", 5.54, 10.24, "15,8"),
         ("Viêt Nam", 3.59, 5.17, "8,8"), ("Pérou", 5.37, 0.14, "5,5"), ("Russie", 4.99, 0.35, "5,3")]
PXU_P = 914 / 110
EL_PECHE = [dict(type="texte", x=52, y=2.5, t="■ pêche de capture", c="el", cls="g"),
            dict(type="texte", x=52, y=1.8, t="■ aquaculture (élevages de poissons et d'algues)", c="vert", cls="g")]
for _i, (_n, _cap, _aq, _tot) in enumerate(PECHE):
    _y = 6 - _i
    _l = f"{_n} {_tot}"
    EL_PECHE.append(dict(type="droite", pts=[[0, _y], [_cap, _y]], c="el", ep=34))
    EL_PECHE.append(dict(type="droite", pts=[[_cap, _y], [_cap + _aq, _y]], c="vert", ep=34, lbl=_l,
                         lp=[_cap + _aq + (6.5 * len(_l) + 16) / PXU_P, _y]))

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="aube", humeur="mystere", carton=False,
         retenir="La mer n'est pas seulement une autoroute : c'est un réservoir de ressources, et le lit d'un réseau caché.",
         beats=[
        "{q1}Dans l'épisode précédent, la mer était une autoroute : des navires, des boîtes et des ports, quatre-vingts pour cent du commerce mondial en volume. "
        "Mais la mer n'est pas seulement une route. C'est aussi un endroit où l'on prélève… et un endroit où d'autres choses circulent, loin des regards. "
        "Alors, que nous donne vraiment la mer ?",
        "{-q1}{plan}Aujourd'hui, deux choses. {plan.1}D'abord, un réservoir de ressources : {plan.2}les poissons, {plan.3}le pétrole et le gaz, "
        "{plan.4}les minerais et le sable, {plan.5}et l'énergie. {plan.6}Ensuite, un espace d'échanges, souvent caché : les câbles d'Internet, "
        "les paquebots de croisière… et les bateaux des migrants.",
        "{-plan}{q2}Et chaque fois, la même question : à qui cela profite-t-il, et à quel prix ?",
        "{-q2}{titre}",
        ("P", 3.0),
    ], vis={
        "q1": dict(type="question", t="La mer est une autoroute. Que nous donne-t-elle d'autre ?"),
        "plan": dict(type="liste", titre="Épisode 2 · les richesses de la mer et son réseau caché", items=[
            "Un réservoir de ressources", "Les poissons : pêche de capture et aquaculture", "Le pétrole et le gaz en mer",
            "Les minerais et le sable des fonds marins", "Les énergies marines renouvelables", "Les échanges : câbles, croisières, migrants"],
            x=170, y=110, w=940),
        "q2": dict(type="question", t="À qui cela profite-t-il, et à quel prix ?"),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 2", t="Les richesses de la mer et son réseau caché",
                      sous="poissons · pétrole et gaz · minerais · énergie · câbles · croisières · migrants"),
    }),

    # ================================================================ I.2 vue d'ensemble
    dict(id="reservoir", chap="Un réservoir de ressources", fond="nuit", humeur="lumiere",
         retenir="La mer est un réservoir de ressources : grandes zones de pêche, gisements de pétrole et de gaz en mer, minerais, énergie.",
         beats=[
        "{syn1}Regarde cette carte. Elle résume tout le thème, et aujourd'hui nous lisons sa colonne du milieu : les enjeux économiques. "
        "{syn1.1}En vert, les grandes zones de pêche : au large du Pérou, au large de l'Afrique de l'Ouest, dans l'Atlantique Nord, autour de l'Indonésie et dans les mers d'Asie orientale. "
        "{syn1.2}Et les points violets : les gisements de pétrole et de gaz en mer. Le golfe du Mexique, le golfe de Guinée, le golfe Persique…",
        ("P", 0.8),
        "{-syn1}{mres}La mer est donc un {!réservoir}réservoir. Des poissons, du pétrole et du gaz, des minerais, de l'énergie. Chacun est une source de nourriture, de puissance ou d'argent "
        "pour les États et les entreprises qui l'exploitent… et chacun a un coût. Prenons-les un par un.",
    ], vis={
        "syn1": dict(type="tableau", img="g1-carte-synth-fr", de=[1.0, .5, .45], a=[1.1, .5, .38], legende=MAP_SYNTH),
        "mres": dict(type="mot", t="Un réservoir", g="poissons · pétrole et gaz · minerais · énergie", y=250, taille=110),
    }),

    # ================================================================ I.2.1 la pêche (idée, explication)
    dict(id="peche", chap="Les poissons", fond="nuit", humeur="calme",
         retenir="La pêche nourrit des millions de personnes, mais la surpêche épuise les stocks. L'aquaculture est une solution, et l'Asie domine les deux. Le chalutage de fond détruit les fonds ; prises accessoires : 40 à 90 % des captures de certains chaluts de fond.",
         beats=[
        "{q3}Première ressource : les poissons. Voici l'idée. {!La pêche}La pêche nourrit des millions de personnes, mais la surpêche épuise les stocks… "
        "et l'aquaculture dépasse désormais la pêche de capture.",
        "{-q3}{def1}Deux mots à connaître. {def1.1}La pêche de capture : la pêche des poissons sauvages. L'aquaculture : les élevages de poissons. "
        "Et la surpêche, c'est pêcher plus vite que les stocks ne se renouvellent. C'est l'inquiétude d'aujourd'hui : les stocks de poissons s'épuisent. "
        "Et si les stocks s'effondrent, que deviennent les millions de personnes qui vivent du poisson ? Voilà pourquoi la pêche est un véritable enjeu.",
        "{-def1}{gf}Alors, que faire ? Élever les poissons au lieu de les pêcher. L'aquaculture est une solution, pour limiter les captures sauvages. Et regarde qui domine les deux : l'Asie. "
        "Voici les plus grosses productions de 2022, en millions de tonnes, algues comprises. {gf.1}En bleu, la pêche de capture. {gf.2}En vert, l'aquaculture. "
        "{gf.3}{gf.4}La Chine, loin devant. {gf.5}{gf.6}Puis l'Indonésie, vingt-deux millions de tonnes. {gf.7}{gf.8}L'Inde, quinze virgule huit. "
        "{gf.9}{gf.10}Le Viêt Nam, huit virgule huit. {gf.11}{gf.12}Le Pérou, cinq virgule cinq, {gf.13}{gf.14}et la Russie, cinq virgule trois.",
        ("P", 0.8),
        "{-gf}{def2}Mais certaines méthodes de pêche font de vrais dégâts. Prends le {!chalutage de fond}chalutage de fond : un filet traîné sur le fond de la mer. "
        "{def2.1}Il peut détruire les récifs coralliens et la vie des fonds, et il soulève des nuages de sédiments si grands qu'on les voit depuis l'espace.",
        "{-def2}{byc}Et il y a les prises accessoires : des poissons et des animaux marins pris par accident, puis rejetés à la mer. "
        "Elles peuvent représenter quarante à quatre-vingt-dix pour cent des captures de certains chaluts de fond.",
    ], vis={
        "q3": dict(type="question", t="La mer peut-elle nous nourrir sans manquer de poissons ?"),
        "def1": dict(type="def", cles=["sauvages", "élevages"], terme="Pêche de capture / aquaculture",
                     t="Pêche de capture : la pêche des poissons sauvages. Aquaculture : les élevages de poissons.",
                     etape="Surpêche : pêcher plus vite que les stocks ne se renouvellent.", x=170, y=200, w=940),
        "gf": dict(type="graphe", titre="Pêche et aquaculture en 2022, algues comprises (millions de tonnes)", x=150, y=110, w=980, h=520,
                   marges=[40, 26, 30, 40],
                   ax=dict(x=[0, 110], y=[0, 7], gx=[], gy=[], lx="", ly=""),
                   el=EL_PECHE),
        "def2": dict(type="def", cles=["fond", "espace"], terme="Le chalutage de fond",
                     t="Traîner un filet sur le fond de la mer, ce qui le détruit.",
                     etape="Récifs coralliens et vie des fonds détruits ; nuages de sédiments visibles depuis l'espace.", x=170, y=200, w=940),
        "byc": dict(type="mot", t="40 à 90 %", g="des captures de certains chaluts de fond peuvent être des prises accessoires : poissons et animaux marins pris par accident, puis rejetés", y=230, taille=140),
    }),

    # ================================================================ I.2.1 l'exemple : la Chine (et le Pérou)
    dict(id="chine", chap="Les élevages de la Chine", fond="nuit", humeur="calme",
         retenir="Exemple : en 2022, la Chine a produit 88,6 millions de tonnes de poissons, fruits de mer et algues, dont 75,4 millions issues de l'aquaculture. Aussi : le Pérou, 5,5 millions de tonnes, presque tout en pêche de capture.",
         beats=[
        "{syn2}Passons à l'exemple. La Chine. {chn}En 2022, elle a produit quatre-vingt-huit virgule six millions de tonnes de poissons, de fruits de mer et d'algues. "
        "{chn.1}Et soixante-quinze virgule quatre millions venaient de l'aquaculture, algues comprises : bien plus que de la pêche de capture.",
        "{-chn}Rends-toi compte : en Chine, plus de quatre tonnes sur cinq sortent désormais d'un élevage, pas de la mer sauvage. "
        "Cela montre que l'aquaculture dépasse désormais la pêche de capture, surtout en Asie, qui domine les deux.",
        ("P", 0.8),
        "{-syn2}{syn3}Traversons maintenant le Pacifique. Au large du Pérou, l'une des grandes zones de pêche du monde. {pe}Le Pérou a produit cinq virgule cinq "
        "millions de tonnes en 2022… presque tout en pêche de capture. Le modèle inverse.",
    ], vis={
        "syn2": dict(type="tableau", img="g1-carte-synth-fr", de=[1.3, .7, .38], a=[2.2, .75, .36], legende=MAP_SYNTH),
        "chn": dict(type="note", terme="Chine · 2022", cles=["88,6", "75,4"],
                    t="88,6 millions de tonnes de poissons, fruits de mer et algues, dont 75,4 millions issues de l'aquaculture.",
                    etape="Bien plus d'élevage que de pêche de capture.", x=40, y=360, w=620, bande=True),
        "syn3": dict(type="tableau", img="g1-carte-synth-fr", de=[1.4, .3, .5], a=[2.3, .27, .52], legende=MAP_SYNTH),
        "pe": dict(type="note", terme="Pérou · 2022", cles=["5,5", "capture"],
                   t="5,5 millions de tonnes, presque tout en pêche de capture.", x=640, y=420, w=600, bande=True),
    }),

    # ================================================================ I.2.2 pétrole et gaz en mer
    dict(id="offshore", chap="Le pétrole et le gaz en mer", fond="nuit", humeur="tension",
         retenir="Environ 30 % du pétrole et du gaz mondiaux sont produits en mer, dans des eaux toujours plus profondes (plus de 100 m), ce qui est difficile et risqué. Exemple : Huizhou 19-6, un gisement de plus de 100 millions de tonnes de pétrole en place, découvert par la CNOOC en mars 2025.",
         beats=[
        "{m30}Deuxième ressource : le pétrole et le gaz. L'idée : environ {!30 %}trente pour cent du pétrole et du gaz du monde viennent de gisements en mer, "
        "dans des eaux toujours plus profondes et plus risquées.",
        "{-m30}{off}Où ? {off.1}Le golfe du Mexique, la Californie, le Venezuela, le sud-est du Brésil. {off.2}Le golfe de Guinée, la mer du Nord, "
        "la mer Caspienne et le golfe Persique. {off.3}Et l'Arctique, une ressource potentielle pour demain.",
        "Le pétrole et le gaz de la mer se trouvent donc au large des Amériques, de l'Afrique, de l'Europe et de l'Asie. "
        "{-off}{syn5}Repère-les sur la carte : les points violets, du golfe du Mexique au golfe Persique. "
        "{-syn5}{dw}Et l'exploration continue, pour trouver de nouveaux gisements. Mais la production gagne les eaux profondes : plus de cent mètres. C'est techniquement difficile… et risqué. "
        "{dw.1}Retiens un nom : Deepwater Horizon. Nous y reviendrons.",
        "{-dw}{q4}Alors pourquoi prendre ce risque ? Pourquoi forer en eau profonde ? Parce que les gisements en mer aident les États à réduire leur dépendance aux importations. "
        "Un baril produit dans tes propres eaux, c'est un baril que tu n'as pas à acheter à l'étranger.",
        "{-q4}{scs1}Voici l'exemple, en mer de Chine méridionale. {hz}En mars 2025, l'entreprise publique chinoise CNOOC "
        "a découvert Huizhou dix-neuf six : un gisement de plus de cent millions de tonnes de pétrole en place, {hz.1}dans la propre zone économique exclusive de la Chine.",
        "{-hz}Cela montre que les découvertes en mer aident un État à réduire sa dépendance aux importations de pétrole.",
    ], vis={
        "m30": dict(type="mot", t="30 %", g="du pétrole et du gaz mondiaux sont produits en mer", y=230, taille=150),
        "off": dict(type="liste", titre="Les grandes zones de production en mer", items=[
            "Amériques : golfe du Mexique, Californie, Venezuela, sud-est du Brésil",
            "Afrique, Europe, Asie : golfe de Guinée, mer du Nord, mer Caspienne, golfe Persique",
            "Demain ? L'Arctique, une ressource potentielle"], x=130, y=140, w=1020),
        "syn5": dict(type="tableau", img="g1-carte-synth-fr", de=[1.0, .5, .45], a=[1.15, .45, .4], legende=MAP_SYNTH),
        "dw": dict(type="note", terme="Les eaux profondes", cles=["100 m", "risqué"],
                   t="Plus de 100 m de fond : techniquement difficile, et risqué.",
                   etape="Deepwater Horizon, golfe du Mexique, 2010.", x=170, y=200, w=940),
        "q4": dict(type="question", t="Pourquoi forer si profond ?"),
        "scs1": dict(type="tableau", img="g1-carte-scs-fr", de=[1.4, .48, .4], a=[1.7, .47, .32], legende=MAP_SCS),
        "hz": dict(type="note", terme="Huizhou 19-6 · mer de Chine méridionale", cles=["100 millions", "2025"],
                   t="Mars 2025 : la CNOOC découvre un gisement de plus de 100 millions de tonnes de pétrole en place.",
                   etape="Dans la zone économique exclusive de la Chine.", x=40, y=440, w=620, bande=True),
    }),

    # ================================================================ I.2.3 minerais et sable
    dict(id="fonds", chap="Les minerais des abysses", fond="nuit", humeur="mystere",
         retenir="Les fonds marins renferment des minerais (nodules polymétalliques : nickel, cuivre, cobalt, titane, terres rares) et du sable, convoités pour l'économie verte et la construction. Exemple : la zone de Clarion-Clipperton, entre 4 000 et 6 000 m de fond.",
         beats=[
        "{q5}Troisième ressource : ce qui repose au fond de l'océan. L'idée : les fonds marins renferment des minerais et du sable, convoités pour l'économie verte… et pour la construction.",
        "{-q5}{hist}Et ce n'est pas nouveau. {hist.1}On exploite le fond des mers depuis les années 1950 : diamants, or, graviers. "
        "{hist.2}Puis, à partir des années 1960, les nodules de manganèse, qui contiennent du nickel, du cuivre et du cobalt, ont été prospectés et testés… mais jamais exploités à l'échelle commerciale. "
        "{hist.3}Aujourd'hui, la cible, ce sont les nodules polymétalliques des grands fonds, sur les plaines abyssales. Ils contiennent aussi du titane et des terres rares.",
        "{-hist}{nod}Les voici : des boules comme celles-ci reposent sur les grands fonds. Pourquoi cette ruée ? Parce que la haute technologie et l'économie de l'énergie verte "
        "ont besoin de métaux critiques. Haute technologie, énergie verte : les deux ont besoin de ces métaux, et les grands fonds en ont. "
        "Mais les scientifiques restent prudents. Dans la revue Nature Reviews Earth and Environment, en février 2020, ils ont écrit ceci.",
        "{-nod}",
        ("C", "une meilleure connaissance des écosystèmes touchés … est nécessaire avant le début de l'exploitation", "c_hein"),
        "{-c_hein}{hein}Autrement dit : nous ne savons pas encore ce que l'exploitation des grands fonds détruirait. Donc d'abord étudier, ensuite exploiter.",
        "{-hein}{sab}Et n'oublie pas la plus banale de toutes les ressources : le {!sable}sable. Lui aussi est stratégique, pour construire. "
        "{sab.1}Mais le dragage détruit les habitats marins, et l'extraction du sable provoque une forte érosion des côtes.",
        "{-sab}{ccz}Passons à l'exemple : la zone de Clarion-Clipperton, dans le Pacifique, entre Hawaï et le Mexique. "
        "{ccz.1}Le plus grand gisement connu de nodules polymétalliques s'y trouve, {ccz.2}entre quatre mille et six mille mètres de fond environ, "
        "{ccz.3}sous des contrats d'exploration détenus par plusieurs États. Pas un seul État : plusieurs. "
        "Cela montre que les métaux critiques font même des plaines abyssales une cible.",
    ], vis={
        "q5": dict(type="question", t="Que trouve-t-on au fond de l'océan ?"),
        "hist": dict(type="liste", titre="Exploiter le fond des mers", items=[
            "Depuis les années 1950 : diamants, or, graviers",
            "À partir des années 1960 : nodules de manganèse (nickel, cuivre, cobalt) prospectés et testés, jamais exploités commercialement",
            "Aujourd'hui : les nodules polymétalliques des plaines abyssales, avec aussi du titane et des terres rares"], x=130, y=140, w=1020),
        "nod": dict(type="tableau", img="g1-e2-nodules", de=[1.0, .5, .5], a=[1.2, .5, .45],
                    legende="Nodules de manganèse (photo : Hannes Grobe, Wikimedia Commons, CC BY-SA 4.0)"),
        "hein": dict(type="note", terme="Autrement dit", cles=["étudier"], t="Nous ne savons pas encore ce que l'exploitation des grands fonds détruirait : d'abord étudier, ensuite exploiter.", x=170, y=230, w=940),
        "c_hein": dict(type="cit", a="James R. Hein et al.", o="Nature Reviews Earth & Environment, février 2020 (traduction)", x=200, y=200, w=880),
        "sab": dict(type="note", terme="Le sable", cles=["stratégique", "érosion"],
                    t="Une ressource stratégique pour construire.",
                    etape="Le dragage détruit les habitats ; l'extraction provoque une forte érosion des côtes.", x=170, y=200, w=940),
        "ccz": dict(type="liste", titre="La zone de Clarion-Clipperton · Pacifique, entre Hawaï et le Mexique", items=[
            "Le plus grand gisement connu de nodules polymétalliques", "Entre 4 000 et 6 000 m de fond environ",
            "Des contrats d'exploration détenus par plusieurs États"], x=130, y=150, w=1020),
    }),

    # ================================================================ I.2.4 énergies marines
    dict(id="energie", chap="L'énergie de la mer", fond="aube", humeur="lumiere",
         retenir="La mer est une source d'énergie renouvelable : l'éolien en mer produit déjà ; l'énergie thermique des mers, l'énergie des marées et celle des vagues restent un potentiel à développer. Exemple : les éoliennes de l'Øresund, entre le Danemark et la Suède.",
         beats=[
        "{q9}Quatrième ressource : l'énergie. L'idée : la mer est une source d'énergie renouvelable. L'éolien en mer en produit déjà ; le reste demeure, pour l'instant, un potentiel à développer. "
        "{-q9}{emr}Quatre formes. {emr.1}L'énergie thermique des mers, dans des centrales qui exploitent l'écart de température. {emr.2}L'éolien en mer : des éoliennes posées sur le fond, "
        "ou flottantes. {emr.3}L'énergie des marées, avec des hydroliennes. {emr.4}Et l'énergie des vagues, avec des houlomoteurs.",
        "{-emr}{pot}Pourquoi parler de potentiel ? Parce que la plupart de ces énergies restent à développer. Les marées, les vagues, la chaleur de l'océan : "
        "la ressource est là, mais elle attend encore d'être exploitée. {pot.1}L'éolien en mer fait exception : il produit déjà de l'électricité.",
        "{-pot}{ore}L'exemple, c'est l'Øresund, le détroit entre le Danemark et la Suède. Des éoliennes se dressent dans ses eaux peu profondes… "
        "juste à côté des paquebots qui vont et viennent vers la Baltique.",
        "{ore2}Cela montre que la mer produit déjà de l'énergie renouvelable, ici dans un détroit peu profond, près de grandes villes.",
    ], vis={
        "q9": dict(type="question", t="La mer peut-elle nous donner une énergie propre ?"),
        "emr": dict(type="liste", titre="Les énergies marines renouvelables", items=[
            "Énergie thermique des mers : centrales qui exploitent l'écart de température", "Éolien en mer : éoliennes posées ou flottantes",
            "Énergie des marées : hydroliennes", "Énergie des vagues : houlomoteurs"], x=130, y=140, w=1020),
        "pot": dict(type="note", terme="Un potentiel", cles=["développer"], t="Marées, vagues, chaleur de l'océan : des énergies renouvelables encore à développer.", etape="L'éolien en mer produit déjà.", x=170, y=220, w=940),
        "ore": dict(type="tableau", img="g1-e2-oresund", de=[1.0, .5, .5], a=[1.18, .4, .5],
                    legende="Éoliennes en mer dans l'Øresund (photo : Kim Hansen, Wikimedia Commons, CC BY-SA 3.0)"),
        "ore2": dict(type="note", terme="L'Øresund · Danemark–Suède", cles=["peu profondes", "Baltique"],
                     t="Des éoliennes dans des eaux peu profondes, à côté des paquebots de la Baltique.", x=40, y=440, w=620, bande=True),
    }),

    # ================================================================ I.2.5 les menaces
    dict(id="menaces", chap="Des ressources menacées", fond="nuit", humeur="tension",
         retenir="Les activités humaines menacent de plus en plus les ressources marines : changement climatique, pollution, extraction, destruction des habitats. Exemple : Deepwater Horizon, golfe du Mexique, 20 avril 2010 : 11 morts, la plus grande marée noire accidentelle en mer.",
         beats=[
        "{men}Dernière idée de cette partie : les activités humaines menacent de plus en plus les ressources marines, ce qui pose la question de la durabilité. "
        "{men.1}Le changement climatique. {men.2}La pollution marine. {men.3}L'extraction des ressources elles-mêmes : la surpêche ; le dragage pour les nodules et les diamants, "
        "qui anéantit poissons et invertébrés ; les marées noires. {men.4}Et la destruction des habitats et des paysages marins et côtiers.",
        "{-men}{dwh}Voici maintenant l'exemple promis. Le golfe du Mexique, le vingt avril 2010. La plateforme Deepwater Horizon explose. "
        "{dwh2}Onze ouvriers sont tués. Et c'est la plus grande marée noire accidentelle en mer de l'histoire.",
        "{-dwh2}{-dwh}{syn4}Le pétrole a souillé les côtes, et des zones de pêche ont été fermées pendant des mois. "
        "{gm}Cela montre qu'extraire une ressource marine peut en détruire d'autres, et des habitats avec.",
        "{-gm}{-syn4}{rec}Et remarque : chaque ressource de cet épisode a sa propre menace. {rec.1}Les poissons : la surpêche et le chalutage. "
        "{rec.2}Les fonds marins : le dragage et l'érosion des côtes. {rec.3}Le pétrole : la marée noire.",
        "{-rec}{sus}Exploiter la mer, c'est donc aussi une question de {!durabilité}durabilité. Ce sera pour le prochain épisode.",
    ], vis={
        "men": dict(type="liste", titre="Ce qui menace les ressources marines", items=[
            "Le changement climatique", "La pollution marine",
            "L'extraction : surpêche ; dragage pour les nodules et les diamants ; marées noires",
            "La destruction des habitats et des paysages marins et côtiers"], x=130, y=140, w=1020),
        "dwh": dict(type="tableau", img="g1-e2-deepwater", de=[1.0, .5, .5], a=[1.25, .5, .42],
                    legende="La plateforme Deepwater Horizon en feu, golfe du Mexique, 2010 (photo : US Coast Guard, Wikimedia Commons, domaine public)"),
        "dwh2": dict(type="note", terme="Deepwater Horizon · 20 avril 2010", cles=["11", "plus grande"],
                     t="La plateforme explose : 11 ouvriers tués, la plus grande marée noire accidentelle en mer.", x=40, y=440, w=620, bande=True),
        "syn4": dict(type="tableau", img="g1-carte-synth-fr", de=[1.3, .3, .35], a=[2.4, .25, .28], legende=MAP_SYNTH),
        "gm": dict(type="note", terme="Golfe du Mexique · 2010", cles=["côtes", "mois"],
                   t="Côtes souillées, zones de pêche fermées pendant des mois.", x=640, y=440, w=600, bande=True),
        "rec": dict(type="liste", titre="À chaque ressource, sa menace", items=["Les poissons : surpêche, chalutage de fond", "Les fonds marins : dragage, érosion des côtes", "Le pétrole : la marée noire"], x=170, y=150, w=940),
        "sus": dict(type="mot", t="La durabilité", g="exploiter la mer · la protéger", y=250, taille=100),
    }),

    # ================================================================ à toi : une ressource
    dict(id="atoi1", chap="À toi · étudier une ressource", fond="aube", humeur="calme",
         retenir="Étudier une ressource marine : localisation, évolutions, acteurs chiffrés, défis chiffrés. Pêche : Asie et Pérou ; essor de l'aquaculture ; Chine 88,6 Mt, algues comprises ; surpêche et chalutage.",
         beats=[
        "{ex1}À toi. Choisis une ressource, les poissons par exemple, et présente-la en quatre points : {!où}où elle se trouve, "
        "ses évolutions de ces dernières années, les principaux acteurs avec des chiffres, et les défis pour l'avenir.",
        "{-ex1}{pa1}",
        ("P", 2.0),
        "{-pa1}{rep1}Voici une réponse modèle pour la pêche, écrite pour cette vidéo. {rep1.1}Localisation : les mers et les côtes d'Asie, le Pacifique au large du Pérou, "
        "et les grandes zones de pêche de la haute mer. {rep1.2}Évolutions : la pêche de capture stagne, tandis que l'aquaculture a explosé. "
        "{rep1.3}Acteurs : la Chine, quatre-vingt-huit virgule six millions de tonnes en 2022, algues comprises, dont soixante-quinze virgule quatre issues de l'aquaculture ; puis l'Indonésie, l'Inde et le Viêt Nam ; "
        "le Pérou et la Russie dépendent de la pêche de capture. {rep1.4}Défis : la surpêche et l'épuisement des stocks, le chalutage de fond… "
        "et une chance : l'aquaculture, si elle est gérée durablement.",
    ], vis={
        "ex1": dict(type="exo", niveau="quiz", titre="Étudie une ressource marine : les poissons, ou l'énergie, le sable et les minerais.",
                    src="Question écrite pour cette vidéo", enonce=["Localisation · évolutions · acteurs (chiffrés) · défis (chiffrés)."]),
        "pa1": dict(type="pause", t="La pêche : donne la localisation, les évolutions, les acteurs et les défis, avec des chiffres.",
                    sous="Mets la vidéo en pause, écris ta réponse, puis relance pour comparer."),
        "rep1": dict(type="liste", titre="Une réponse modèle · la pêche", items=[
            "Localisation : mers et côtes d'Asie, Pacifique au large du Pérou, zones de pêche de la haute mer",
            "Évolutions : la pêche de capture stagne, l'aquaculture explose",
            "Acteurs : Chine 88,6 Mt avec les algues (75,4 Mt d'aquaculture), Indonésie, Inde, Viêt Nam ; Pérou et Russie : pêche de capture",
            "Défis : surpêche, chalutage de fond ; une chance : une aquaculture durable"], x=130, y=120, w=1020),
    }),

    # ================================================================ I.3.1 les câbles
    dict(id="cables", chap="Le réseau caché", fond="nuit", humeur="mystere",
         retenir="L'Internet mondial passe par des câbles sous-marins : rapides, peu coûteux, mais vulnérables, donc ils évitent les mers dangereuses. Exemple : le projet Waterworth de Meta, 50 000 km, qui contourne la mer Rouge et la mer de Chine méridionale.",
         beats=[
        "{q6}Passons à la seconde partie : la communication et les échanges. Et une question. Comment Internet traverse-t-il l'océan ? Sous la mer, par des câbles.",
        "{-q6}{cab}L'idée : l'Internet mondial passe par des câbles sous-marins, qui sont vulnérables, et qui évitent les mers dangereuses. "
        "{cab.1}C'est le moyen le plus rapide et le moins coûteux de faire traverser l'océan aux données. "
        "{cab.2}Ils reposent surtout sur le fond de l'océan, et près des côtes on les enfouit sous le fond, pour les protéger. "
        "{cab.3}Mais ils sont vulnérables, alors leurs tracés évitent les zones dangereuses. "
        "{cab.4}Et qui les finance aujourd'hui ? Les géants du numérique sont les premiers investisseurs dans les nouveaux câbles. Meta et Google en tête.",
        ("P", 0.8),
        "{-cab}{ww}L'exemple : le projet Waterworth, le câble sous-marin prévu par Meta. {ww.1}Cinquante mille kilomètres de long : plus que le tour de la Terre. "
        "{ww.2}Il reliera les États-Unis, l'Inde, le Brésil, l'Afrique du Sud et d'autres régions, {ww.3}jusqu'à sept mille mètres de fond.",
        "{-ww}{rs}Pourquoi un si long détour ? Regarde ce qu'il évite. D'abord la mer Rouge, où les rebelles houthis attaquent les navires. "
        "Sur cette carte, la zone rouge : les attaques contre les navires, depuis la fin de 2023, juste au détroit de Bab el-Mandeb. "
        "Exactement le genre de mer dangereuse qu'un câble doit éviter.",
        "{-rs}{scs2}…et la mer de Chine méridionale, disputée.",
        "{-scs2}{wwl}Le câble contourne donc les deux. Cela montre que les tracés des câbles évitent les mers dangereuses.",
    ], vis={
        "q6": dict(type="question", t="Comment Internet traverse-t-il l'océan ?"),
        "cab": dict(type="liste", titre="Les câbles sous-marins", cles=["rapide", "vulnérables"], items=[
            "Le moyen le plus rapide et le moins coûteux de faire traverser l'océan aux données",
            "Sur le fond de l'océan ; enfouis sous le fond près des côtes",
            "Vulnérables : leurs tracés évitent les zones dangereuses",
            "Premiers investisseurs : les géants du numérique, Meta et Google en tête (ABC News, 19 février 2025)"], x=130, y=130, w=1020),
        "ww": dict(type="liste", titre="Le projet Waterworth · Meta", items=[
            "50 000 km : plus que le tour de la Terre",
            "États-Unis, Inde, Brésil, Afrique du Sud et d'autres régions", "Jusqu'à 7 000 m de fond"], x=130, y=150, w=1020),
        "rs": dict(type="tableau", img="g1-carte-choke-fr", de=[1.2, .55, .4], a=[2.2, .58, .38], legende=MAP_CHOKE),
        "scs2": dict(type="tableau", img="g1-carte-scs-fr", de=[1.0, .5, .45], a=[1.25, .5, .5], legende=MAP_SCS),
        "wwl": dict(type="note", terme="Le projet Waterworth", cles=["mer Rouge", "mer de Chine"],
                    t="Il contourne la mer Rouge et la mer de Chine méridionale.",
                    etape="Les tracés des câbles évitent les mers dangereuses.", x=170, y=230, w=940),
    }),

    # ================================================================ I.3.2 les croisières
    dict(id="croisieres", chap="La mer des loisirs", fond="aube", humeur="lumiere",
         retenir="Les croisières, frappées par le Covid-19 en 2020, sont reparties : 2 millions de passagers de plus en 2023 qu'en 2019. Exemple : Caraïbes, Bahamas et Bermudes, 44,2 % des croisiéristes (2023), devant la Méditerranée (18,5 %).",
         beats=[
        "{q7}La mer est aussi un espace de loisirs. L'idée : les croisières, frappées par le Covid-19 en 2020, sont reparties, et elles progressent toujours vite.",
        "{-q7}{cr}En 2020, la pandémie a durement frappé les croisières. Mais, portées par une forte demande et par les innovations du secteur, "
        "elles sont reparties plus vite que le tourisme international. Plus vite que le tourisme dans son ensemble : voilà la surprise. {cr.1}Deux millions de personnes de plus ont fait une croisière en 2023 qu'en 2019. "
        "{cr.2}On prévoyait plus de trente-cinq millions de passagers en 2024. {cr.3}Et la capacité mondiale des croisières devrait augmenter "
        "d'au moins dix pour cent entre 2024 et 2028.",
        "{-cr}{gcr}Alors, où vont les passagers ? Voici les régions de 2023. {gcr.1}D'abord, de loin : les Caraïbes, les Bahamas et les Bermudes. "
        "{gcr.2}Puis la Méditerranée. {gcr.3}Le reste de l'Europe, {gcr.4}l'Alaska, {gcr.5}la côte ouest de l'Amérique du Nord, {gcr.6}l'Asie et la Chine.",
        "{-gcr}{nas}L'exemple : les Caraïbes, les Bahamas et les Bermudes, première région de croisière du monde : quarante-quatre virgule deux pour cent "
        "des croisiéristes en 2023, loin devant la Méditerranée, dix-huit virgule cinq. Plus du double. "
        "Ici, aux Bahamas : des paquebots géants côte à côte, dans un même port. "
        "{nas2}Cela montre que la mer est devenue un grand espace de loisirs, concentré dans quelques régions chaudes.",
    ], vis={
        "q7": dict(type="question", t="Un espace de loisirs ?"),
        "cr": dict(type="liste", titre="Les croisières : de la crise à l'essor", items=[
            "2023 : 2 millions de passagers de plus qu'en 2019", "2024 : une demande prévue au-dessus de 35 millions de passagers",
            "2024–2028 : capacité mondiale +10 % au moins"], x=130, y=150, w=1020),
        "gcr": dict(type="graphe", titre="Croisiéristes par région, 2023 (% du total, CLIA)", x=150, y=110, w=980, h=520,
                    marges=[40, 26, 30, 40],
                    ax=dict(x=[0, 65], y=[0, 7], gx=[], gy=[], lx="", ly=""),
                    el=barres([("Caraïbes · 44,2 %", 44.2, "sa"), ("Méditerranée · 18,5 %", 18.5, "el"),
                               ("Reste de l'Europe · 10,4 %", 10.4, "el"), ("Alaska · 5,7 %", 5.7, "el"),
                               ("Côte ouest de l'Amérique du Nord · 5,6 %", 5.6, "el"), ("Asie et Chine · 4,6 %", 4.6, "el")], 65, 914 / 65)),
        "nas": dict(type="tableau", img="g1-e2-nassau", de=[1.0, .5, .5], a=[1.2, .45, .5],
                    legende="Paquebots dans le port de Nassau, Bahamas (photo : Jcofilms, Wikimedia Commons, CC BY 4.0)"),
        "nas2": dict(type="note", terme="Caraïbes, Bahamas, Bermudes · 2023", cles=["44,2 %", "18,5 %"],
                     t="44,2 % des croisiéristes : la première région de croisière, loin devant la Méditerranée (18,5 %).",
                     x=40, y=430, w=640, bande=True),
    }),

    # ================================================================ I.3.3 les migrants
    dict(id="migrants", chap="Les routes des migrants", fond="guerre", humeur="tension",
         retenir="Les mers sont aussi des routes pour les migrants et les réfugiés, et des routes dangereuses. En Méditerranée : routes occidentale, centrale et orientale. Exemple : la route centrale, de la Libye et de la Tunisie vers l'Italie et Malte.",
         beats=[
        "{q8}Dernière idée. La mer transporte des personnes autant que des marchandises. Pour les réfugiés et les migrants, c'est une route… et une route dangereuse.",
        "{-q8}{med}C'est la même mer que celle des paquebots et des porte-conteneurs… mais pas le même voyage. Pourquoi dangereuse ? Parce que les bateaux traversent la haute mer. Regarde la Méditerranée : entre l'Afrique, le Moyen-Orient et l'Union européenne. Plusieurs routes migratoires la traversent. "
        "{mr}{mr.1}La route occidentale : du Maroc et de l'Algérie vers l'Espagne, par le détroit de Gibraltar. "
        "{mr.2}La route centrale. {mr.3}La route orientale. {mr.4}Et elles sont alimentées par une route venue d'Afrique de l'Est.",
        "{-mr}{cmr}L'exemple : la route de la Méditerranée centrale, de la Libye et de la Tunisie vers l'Italie et Malte. "
        "{cmr.1}Des migrants, dont beaucoup arrivent par une route d'Afrique de l'Est, {cmr.2}traversent la haute mer pour atteindre la frontière sud de l'Union européenne.",
        "{-cmr}{-med}{mig}Cela montre que la mer est une route pour les personnes autant que pour les marchandises. "
        "{mig.1}Et la route orientale est un autre cas : de la Turquie vers la Grèce et Chypre.",
    ], vis={
        "q8": dict(type="question", t="Qui d'autre traverse la mer ?"),
        "med": dict(type="tableau", img="g1-carte-routes-fr", de=[1.3, .5, .3], a=[2.5, .5, .27], legende=MAP_ROUTES),
        "mr": dict(type="liste", titre="Les routes migratoires en Méditerranée", petit=True, bande=True, items=[
            "Occidentale : Maroc et Algérie → Espagne, par Gibraltar", "Centrale", "Orientale", "Alimentées par une route d'Afrique de l'Est"],
            x=40, y=400, w=600),
        "cmr": dict(type="liste", titre="La route centrale", petit=True, bande=True, items=[
            "Libye et Tunisie → Italie et Malte", "À travers la haute mer, jusqu'à la frontière sud de l'UE"],
            x=640, y=420, w=600),
        "mig": dict(type="note", terme="Une route pour les personnes", cles=["personnes", "marchandises"],
                    t="La mer est une route pour les personnes autant que pour les marchandises.",
                    etape="Aussi : la route orientale, Turquie → Grèce et Chypre.", x=170, y=220, w=940),
    }),

    # ================================================================ à toi : un paragraphe
    dict(id="essay", chap="À toi · un paragraphe argumenté", fond="aube", humeur="calme",
         retenir="Problématique : évaluer l'importance de la maritimisation dans l'organisation de l'économie mondiale. Ressources (30 % du pétrole et du gaz en mer, Chine 88,6 Mt de poissons, fruits de mer et algues) et réseaux (câbles) : un facteur majeur, limité par les risques et la géopolitique.",
         beats=[
        "{ex2}Passons à l'épreuve. Voici une problématique du thème : {!évalue}évalue l'importance de la maritimisation comme facteur "
        "d'organisation de l'économie mondiale. L'épisode d'aujourd'hui te donne tout un paragraphe : la mer comme réservoir, et comme réseau.",
        "{-ex2}{pa2}",
        ("P", 2.0),
        "{-pa2}{mod}Voici un paragraphe modèle, écrit pour cette vidéo. {mod.1}La maritimisation organise l'économie mondiale bien au-delà du transport : "
        "la mer est aussi un réservoir de ressources et le lit de ses réseaux. "
        "{mod.2}Environ trente pour cent du pétrole et du gaz mondiaux sont produits en mer, comme à Huizhou dix-neuf six, découvert en 2025 ; "
        "la Chine a produit quatre-vingt-huit virgule six millions de tonnes de poissons, de fruits de mer et d'algues en 2022 ; et Internet passe par des câbles sous-marins, "
        "comme le projet Waterworth de Meta, long de cinquante mille kilomètres. "
        "{mod.3}Les États et les entreprises dépendent donc de la mer pour l'énergie, la nourriture et les données. "
        "{mod.4}Mais cette dépendance a ses limites : les eaux profondes sont risquées, comme l'a montré Deepwater Horizon en 2010, et les câbles doivent éviter les mers dangereuses. "
        "La maritimisation est donc un facteur majeur, mais limité par les risques et par la géopolitique.",
    ], vis={
        "ex2": dict(type="exo", niveau="essay",
                    titre="Évalue l'importance de la maritimisation comme facteur d'organisation de l'économie mondiale.",
                    src="Une problématique du thème", enonce=["Rédige un paragraphe sur les ressources et les réseaux : idée, exemples, explication, bilan."]),
        "pa2": dict(type="pause", t="Rédige un paragraphe : la mer, réservoir de ressources et réseau. Idée, exemples, explication, bilan.",
                    sous="Mets la vidéo en pause, écris-le sur une feuille, puis relance pour voir un modèle."),
        "mod": dict(type="liste", titre="Un paragraphe modèle", items=[
            "Idée : la mer est un réservoir de ressources et le lit de réseaux",
            "Exemples : 30 % du pétrole et du gaz en mer (Huizhou 19-6, 2025) ; Chine 88,6 Mt de poissons, fruits de mer et algues (2022) ; câbles (Waterworth, 50 000 km)",
            "Explication : États et entreprises dépendent de la mer pour l'énergie, la nourriture et les données",
            "Bilan : les risques (Deepwater Horizon, 2010) et les mers dangereuses la limitent : un facteur majeur, pas le seul"],
            x=130, y=120, w=1020),
    }),

    # ================================================================ vérification rapide
    dict(id="verif", chap="Vérifie tes acquis", fond="aube", humeur="lumiere",
         retenir="Vérification : la Chine élève l'essentiel de sa production ; 30 % du pétrole et du gaz viennent de la mer ; les câbles évitent la mer Rouge ; les Caraïbes sont la première région de croisière.",
         beats=[
        "{qc}Avant le récapitulatif, quatre questions rapides. Réponds dans ta tête. {qc.1}Un : quel pays tire bien plus des élevages que de la pêche sauvage ? "
        "La Chine : soixante-quinze virgule quatre millions de tonnes d'aquaculture, algues comprises, sur quatre-vingt-huit virgule six. "
        "{qc.2}Deux : quelle part du pétrole et du gaz du monde vient de gisements en mer ? Environ trente pour cent. "
        "{qc.3}Trois : quelle mer le câble Waterworth évite-t-il à cause des attaques des Houthis ? La mer Rouge. "
        "{qc.4}Et quatre : quelle région accueille le plus de croisiéristes ? Les Caraïbes, les Bahamas et les Bermudes : quarante-quatre virgule deux pour cent. "
        "Quatre sur quatre ? Alors tu es prêt pour le récapitulatif.",
    ], vis={
        "qc": dict(type="liste", titre="Vérifie tes acquis · quatre questions", items=[
            "Plus d'élevage que de pêche sauvage ? La Chine : 75,4 sur 88,6 Mt, algues comprises (2022)",
            "Part du pétrole et du gaz mondiaux produite en mer ? Environ 30 %",
            "La mer que le câble Waterworth évite à cause des Houthis ? La mer Rouge",
            "La première région de croisière ? Caraïbes, Bahamas, Bermudes : 44,2 % (2023)"], x=130, y=130, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Récapitulatif", fond="nuit", humeur="calme",
         retenir="Les richesses de la mer : poissons (aquaculture, Chine 88,6 Mt avec les algues), pétrole et gaz en mer (30 %), minerais et sable, énergies renouvelables, toutes menacées. Un réseau caché : câbles, croisières, migrants.",
         beats=[
        "{carte}Faisons le point. {carte.1}Les poissons : la surpêche, et l'aquaculture désormais en tête, avec la Chine à quatre-vingt-huit virgule six millions de tonnes, algues comprises. "
        "{carte.2}L'énergie : trente pour cent du pétrole et du gaz produits en mer, toujours plus profond et plus risqué ; et les énergies renouvelables, comme les éoliennes de l'Øresund. "
        "{carte.3}Les fonds marins : les nodules et le sable, de la zone de Clarion-Clipperton jusqu'aux côtes ; et chaque ressource menacée. "
        "{carte.4}Et les échanges : les câbles d'Internet, les paquebots des Caraïbes, et les routes des migrants à travers la Méditerranée.",
        ("P", 4.0),
        "{-carte}{fin}Prochain épisode : à qui appartient la mer ? Les zones économiques exclusives, les détroits… et la haute mer.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="LES RICHESSES DE LA MER", branches=[
            dict(t="Poissons", items=["surpêche · prises accessoires", "aquaculture > capture", "Chine 88,6 Mt avec les algues (2022)"]),
            dict(t="Énergie", items=["30 % du pétrole et du gaz en mer", "Huizhou 19-6 · Deepwater Horizon", "éolien : l'Øresund"]),
            dict(t="Fonds marins", items=["nodules : Clarion-Clipperton", "sable · érosion des côtes", "des ressources menacées"]),
            dict(t="Échanges", items=["câbles : Waterworth", "croisières : Caraïbes 44,2 %", "migrants : Méditerranée"])]),
        "fin": dict(type="mot", t="Prochain épisode : ZEE et détroits", g="Épisode 3 · à qui appartient la mer ?", y=270, taille=78),
    }),
]

QUIZ = [
    dict(q="En 2022, d'où venait l'essentiel des 88,6 millions de tonnes produites par la Chine (poissons, fruits de mer et algues) ?",
         r=["De l'aquaculture (75,4 millions de tonnes)", "De la pêche de capture dans le Pacifique", "D'importations venues du Pérou", "Du chalutage de fond en haute mer"],
         ok=0, voir="chn", ex="L'aquaculture dépasse désormais la pêche de capture, surtout en Asie."),
    dict(q="Quelle part du pétrole et du gaz mondiaux est produite en mer ?",
         r=["Environ 30 %", "Environ 80 %", "Environ 10 %", "Environ 50 %"], ok=0, voir="m30",
         ex="La production gagne les eaux profondes, à plus de 100 m : c'est difficile et risqué."),
    dict(q="Qu'a découvert la CNOOC en mars 2025 dans la zone économique exclusive de la Chine ?",
         r=["Huizhou 19-6, plus de 100 millions de tonnes de pétrole en place", "Un gisement de nodules polymétalliques", "Un nouveau tracé de câble sous-marin",
            "Un parc éolien"], ok=0, voir="hz", ex="Les découvertes en mer aident un État à réduire sa dépendance aux importations de pétrole."),
    dict(q="Pourquoi les nodules polymétalliques sont-ils une cible ?",
         r=["Ils contiennent des métaux critiques pour la haute technologie et l'économie verte", "Ils sont faciles à atteindre partout en eau peu profonde",
            "On s'en sert pour construire des ports", "Ils protègent les récifs coralliens"], ok=0, voir="hist",
         ex="Nickel, cuivre, cobalt, titane, terres rares ; la zone de Clarion-Clipperton se trouve entre 4 000 et 6 000 m de fond."),
    dict(q="Que s'est-il passé le 20 avril 2010 dans le golfe du Mexique ?",
         r=["La plateforme Deepwater Horizon a explosé : 11 morts, la plus grande marée noire accidentelle en mer",
            "Le premier parc éolien en mer a été inauguré", "Un câble a été coupé par un navire", "Un nouveau port a ouvert"], ok=0, voir="dwh2",
         ex="Les côtes ont été souillées et des zones de pêche fermées pendant des mois."),
    dict(q="Quelles mers le projet Waterworth de Meta évite-t-il ?",
         r=["La mer Rouge et la mer de Chine méridionale", "La mer du Nord et la Baltique", "La Méditerranée et les Caraïbes",
            "L'Arctique et le Pacifique"], ok=0, voir="wwl", ex="Les câbles sont vulnérables, donc leurs tracés évitent les mers dangereuses."),
    dict(q="Quelle est la première région de croisière du monde (2023) ?",
         r=["Les Caraïbes, les Bahamas et les Bermudes (44,2 %)", "La Méditerranée (18,5 %)", "L'Alaska (5,7 %)", "L'Asie et la Chine (4,6 %)"],
         ok=0, voir="gcr", ex="La mer est un grand espace de loisirs, concentré dans quelques régions chaudes."),
    dict(q="Où mène la route migratoire de la Méditerranée centrale ?",
         r=["De la Libye et de la Tunisie vers l'Italie et Malte", "Du Maroc vers l'Espagne", "De la Turquie vers la Grèce et Chypre",
            "De l'Égypte vers la France"], ok=0, voir="cmr",
         ex="La route occidentale va du Maroc et de l'Algérie vers l'Espagne ; l'orientale, de la Turquie vers la Grèce et Chypre."),
]

CREDITS = [
    "Cartes : dessinées pour cette série à partir des données Natural Earth (domaine public).",
    "Photographies : nodules de manganèse (Hannes Grobe, Wikimedia Commons, CC BY-SA 4.0) ; éoliennes en mer dans l'Øresund "
    "(Kim Hansen, Wikimedia Commons, CC BY-SA 3.0) ; l'incendie de Deepwater Horizon (US Coast Guard, Wikimedia Commons, domaine public) ; "
    "paquebots dans le port de Nassau (Jcofilms, Wikimedia Commons, CC BY 4.0).",
    "Chiffres : les sources publiées citées à l'écran (pêche 2022, CLIA, Nature Reviews Earth & Environment 2020, ABC News 2025).",
    "Citation de Hein et al. (février 2020) en traduction française.",
    "Musique : originale. Voix : synthétique.",
]
