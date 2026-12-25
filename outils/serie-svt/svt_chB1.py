"""SVT, thème 1.B, chapitre B1 : « Le temps et les roches », la vidéo du chapitre.

Même chaîne que les autres vidéos de SVT : outils/serie-philo/generer.py svt_chB1, verifier.py, chevauchements.py svt-chB1,
fermer.py. Moteur svt/serie/moteur.js ; illustrations propres au chapitre dans svt/serie/illu-svt-chB1.js (b1_*) ;
animations du site svt/anim/chronorel.html et radiochrono.html (type anim, pilotées par le temps de la vidéo).
Contenu : la page t5 de svt/index.html (texte, figures, QCM, VOCAB B1, REDAC t5), rien au-delà. Tous ses exemples y sont :
sable et grès, polarité, faille encadrée, basalte à olivine, carrière des Moines, Siccar Point, Lyme Regis et Robin Hood's
Bay, coupe de Provence, trilobites, ammonites, nummulites, Globotruncana, calcaire de Paris, fusulinidés, Bidart et le
Mexique, Valanginien, dates repères, granite de Carion, Lucy, Piégut-Pluviers et Saint-Mathieu.
Pas de carte mentale (type mental) pour la géologie. Vidéo destinée à YouTube : que du contenu, aucune mention personnelle
ni scolaire. Les durées du schéma du calcaire de Paris et la courbe de refroidissement de Carion sont schématiques.
Calculs refaits : ln(1,0044385) / 1,42e-11 = 3,119e8 ans (312 Ma) ; 0,0044385 / 1,42e-11 = 3,126e8 (313 Ma) ;
ln(1,0043013) / 1,42e-11 = 3,023e8 (302 Ma) ; 312 ± 14 → 298 à 326 ; 302 ± 17 → 285 à 319 ; 532,1 − 466,0 = 66 ≈ 65 Ma.
"""

SITE = "svt"
CODE = "svt-chB1"
NOTION = "Le temps et les roches"
NUM = "B1"
TITRE = "Le temps et les roches"
RYTHME = "vivant"
SUIVANT = "Chapitre B2 · Les traces du passé mouvementé de la Terre"
PRONONCIATION = {"Piégut-Pluviers": "Piégu-Pluvié", "Bidart": "Bidarte", "Carion": "Karion", "Robin Hood's Bay": "Robine Houdz Bèï",
                 "Lyme Regis": "Laïme Ridjisse", "Siccar Point": "Sikar Poïnte", "Hutton": "Heutone", "Dorset": "Dorsète",
                 "Yorkshire": "Yorkcheure", "Hadar": "Hadar", "Afar": "Afar", "Maastrichtien": "Mastrichtien",
                 "Globotruncana": "Globotronkana", "Elrathia": "Élrathia", "kingi": "kinngui", "Dactylioceras commune": "Daktyliocérasse commouné",
                 "Toarcien": "Toarsien", "Valanginien": "Valanjinien", "fusulinidés": "fuzulinidés", "plésiosaures": "pléziozores",
                 "rudistes": "rudistes", "microlithes": "microlithes", "Saint-Mathieu": "Saint-Mathieu", "isochrone": "isocrone",
                 "hornblende": "hornblende", "feldspath": "feldspatte"}

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="roche", humeur="mystere", carton=False, beats=[
        "{tab_amm}Regarde cette ammonite. Elle a nagé dans une mer qui n'existe plus. "
        "Puis elle est morte, et la vase l'a recouverte. La vase est devenue de la roche.",
        "Mais quand ? Il y a mille ans ? Un million ? Cent millions ?",
        "{-tab_amm}{q0}Toute la question du chapitre tient en une ligne.",
        ("Comment donner un âge à une roche ?", {"rate": "-6%"}),
        ("P", 0.8),
        "{-q0}{plan}Voici le chemin. {plan.1}D'abord, ranger les événements dans l'ordre, sans aucun chiffre : la chronologie relative et ses cinq principes.",
        ("{plan.2}Puis les fossiles, qui relient des régions lointaines et découpent les temps géologiques. "
         "{plan.3}Ensuite, le chronomètre caché dans les roches : la radioactivité.", {"rate": "+4%"}),
        "{plan.4}Puis dater un granite avec une droite, l'isochrone. "
        "{plan.5}Et en chemin, trois exercices, dont une synthèse type bac. Pour finir, l'essentiel pour l'examen.",
        "{-plan}{titre}",
        ("P", 3.4),
    ], vis={
        "tab_amm": dict(type="tableau", img="chB1-ammonite", de=[1.0, .5, .5], a=[1.25, .5, .48],
                        legende="Une ammonite fossile · Luke Padon, iNaturalist, CC BY"),
        "q0": dict(type="question", t="Comment donner un âge à une roche ?"),
        "plan": dict(type="liste", titre="Le chemin", items=[
            "Ordonner les événements : la chronologie relative",
            "Les fossiles stratigraphiques et le découpage des temps",
            "La radiochronologie : un chronomètre naturel",
            "Dater un granite : la méthode rubidium–strontium",
            "Trois exercices, dont une synthèse type bac, et le bilan"], x=170, y=130, w=940),
        "titre": dict(type="titre", sur="SVT · Thème 1.B · Chapitre B1", t="Le temps et les roches",
                      sous="Tout le chapitre, de zéro au bac"),
    }),

    # ================================================================ deux approches
    dict(id="approches", chap="Deux façons de dater", fond="roche", humeur="lumiere",
         retenir="Chronologie relative : placer les événements les uns par rapport aux autres. Datation absolue : donner un âge chiffré à une roche ou à un minéral.",
         beats=[
        "{deux}Pour reconstituer l'histoire d'une région, le géologue a deux outils. Et ils se complètent.",
        "{deux.g}Le premier range les événements les uns par rapport aux autres : un dépôt, un pli, une faille, une montée de magma. "
        "Qui est arrivé avant qui ? C'est la chronologie relative. Elle repose sur l'observation, sur la géométrie des roches.",
        "{deux.d}Le second donne un âge chiffré, en années : c'est la datation absolue. Mais seulement à certaines roches.",
        "{-deux}{defs}Deux définitions à savoir mot pour mot. "
        "{defs.1}La chronologie relative : l'ensemble des méthodes et des principes qui permettent de placer chronologiquement des structures et des événements géologiques les uns par rapport aux autres.",
        ("{defs.2}La datation absolue : l'ensemble des méthodes qui permettent de donner un âge chiffré à une roche, ou à un minéral.", {"rate": "-4%"}),
        ("P", 0.6),
        "{-defs}{act}Et derrière tout ça, une idée de départ : le principe d'actualisme. "
        "{act.1}Les processus qui agissaient dans le passé agissent toujours. Les lois de la physique et de la chimie n'ont pas changé. Les mêmes causes provoquent les mêmes effets.",
        "{act.2}Alors on se sert du présent pour lire le passé. Un sable déposé aujourd'hui par une rivière aide à comprendre un grès formé il y a des millions d'années.",
        "{-act}{strate}Les premiers principes s'appliquent aux strates : les couches qui forment un terrain sédimentaire. Étudier leur succession, c'est la stratigraphie.",
        "{strate.1}Comment naît une strate ? Les sédiments se déposent au fond de l'eau, en mer, dans un océan ou un lac. Et ils se déposent en couches horizontales. "
        "C'est le principe d'horizontalité primaire.",
        "{strate.2}Ensuite, ces dépôts sont compressés, ils perdent leur eau, ils se transforment. Le sédiment devient une roche sédimentaire : c'est la diagenèse.",
        "{strate.3}Conséquence immédiate. Si tu vois des strates inclinées, ou plissées, c'est qu'elles ont été déformées après leur dépôt.",
        "{-strate}",
    ], vis={
        "deux": dict(type="cols", g="La chronologie relative", gq="ordonner les événements, sans chiffre",
                     d="La datation absolue", dq="un âge chiffré, en années", vs="+", repere="deux approches complémentaires"),
        "defs": dict(type="liste", titre="Deux définitions", items=[
            "Chronologie relative : méthodes et principes qui placent les structures et événements géologiques les uns par rapport aux autres",
            "Datation absolue : méthodes qui donnent un âge chiffré à une roche ou à un minéral"], x=150, y=180, w=980),
        "act": dict(type="liste", titre="Le principe d'actualisme", items=[
            "Les processus du passé s'exercent toujours : mêmes causes, mêmes effets",
            "Le présent sert à lire le passé : le sable d'une rivière aide à comprendre un grès ancien"], x=150, y=200, w=980),
        "strate": dict(type="liste", titre="Les strates", items=[
            "Les sédiments se déposent au fond de l'eau en couches horizontales : horizontalité primaire",
            "Compressés, déshydratés, transformés : ils deviennent une roche sédimentaire (diagenèse)",
            "Des strates inclinées ou plissées ont été déformées après leur dépôt"], x=150, y=170, w=980),
    }),

    # ================================================================ superposition et continuité
    dict(id="superposition", chap="Superposition et continuité", fond="roche", humeur="calme",
         retenir="Continuité : une même strate a le même âge en tout point. Superposition : dans une série non retournée, une couche est plus récente que celle qu'elle recouvre.",
         beats=[
        "{an_sup}{an_sup.1}{ps}Regarde la mer, en coupe. Les sédiments tombent au fond, et forment une première couche, A. Puis B par-dessus. Puis C.",
        "{ps.1}C'est le principe de superposition. Dans une série de strates, la plus profonde est la plus ancienne. La plus haute, la plus récente. "
        "Une couche est plus récente que celle qu'elle recouvre.",
        "{an_sup.2}{ps.2}Maintenant, suis la couche B, de gauche à droite. Tous ses sédiments se sont déposés à la même époque. "
        "C'est le principe de continuité : une même strate a le même âge en tout point.",
        "Et c'est d'autant plus vrai que la couche est fine. Une strate que tu suis d'un bout à l'autre d'une falaise, ou d'une rive à l'autre d'une vallée, date partout du même moment.",
        "{-ps}{-an_sup}{pol}Une précaution, pour la superposition. Elle reste valable sur des strates déformées. "
        "{pol.1}À une condition : que la série n'ait pas été retournée par les mouvements de la Terre.",
        "{pol.2}En cas de doute, on cherche des critères de polarité. Ils disent où étaient le haut et le bas d'une couche à l'origine. "
        "Par exemple, des traces de racines, ou des terriers d'animaux : ils partent de l'ancienne surface, et s'enfoncent vers le bas.",
        "{-pol}",
    ], vis={
        "an_sup": dict(type="anim", nom="chronorel", x=40, y=72, h=624, seg=[[0, 10.5], [11.4, 19.5]]),
        "ps": dict(type="liste", petit=True, titre="Deux principes", x=680, y=170, w=560, items=[
            "Superposition : une couche est plus récente que celle qu'elle recouvre",
            "Continuité : une même strate a le même âge en tout point"]),
        "pol": dict(type="note", titre="Attention", cles=["retournée", "polarité"],
                    t="La superposition vaut si la série n'a pas été retournée. Les critères de polarité (racines, terriers, qui partent de l'ancienne surface vers le bas) donnent le haut et le bas d'origine.",
                    x=170, y=200, w=940),
    }),

    # ================================================================ recoupement
    dict(id="recoupement", chap="Le principe de recoupement", fond="roche", humeur="tension",
         retenir="Recoupement : une structure (faille, filon, surface d'érosion, pli) est plus récente que les terrains qu'elle recoupe ou déforme.",
         beats=[
        "{an_rec}{an_rec.1}{pr}Les couches sont posées. Mais la Terre bouge. Des forces de compression poussent sur les côtés, et les strates se plissent. La région sort de l'eau.",
        "{pr.1}Le pli déforme A, B et C. Il est donc forcément plus récent qu'elles.",
        "{an_rec.2}{pr.2}Hors de l'eau, l'érosion attaque. Elle rabote le sommet du pli. Et elle laisse une surface d'érosion, qui tranche les couches plissées. "
        "Cette surface les recoupe : elle leur est donc postérieure.",
        "{an_rec.3}{pr.3}Plus tard, une faille casse et décale les couches. Une faille qui traverse des strates s'est formée après leur dépôt.",
        "Voilà le principe de recoupement : une structure qui en recoupe une autre est plus récente que la structure recoupée. Une faille, un filon de magma, une surface d'érosion. Et un pli, plus récent que les couches qu'il déforme.",
        ("P", 0.6),
        "{-pr}{-an_rec}{enc}Et voici une astuce très utile. On peut encadrer l'âge d'une faille. "
        "{enc.1}Elle est plus récente que le terrain le plus récent qu'elle coupe et décale.",
        "{enc.2}Et si un terrain la recouvre sans être décalé ? Alors la faille a joué avant le dépôt de ce terrain.",
        "{enc.3}Son âge est coincé entre les deux. Après la dernière couche cassée. Avant la première couche intacte.",
        "{-enc}",
    ], vis={
        "an_rec": dict(type="anim", nom="chronorel", x=40, y=72, h=624, seg=[[20.4, 30.5], [31.4, 40.5], [53.4, 63.5]]),
        "pr": dict(type="liste", petit=True, titre="Ce qui recoupe est plus récent", x=680, y=140, w=560, items=[
            "Le pli est plus récent que les couches qu'il déforme",
            "La surface d'érosion est plus récente que les couches qu'elle tronque",
            "La faille est plus récente que les couches qu'elle décale"]),
        "enc": dict(type="liste", titre="Encadrer l'âge d'une faille", items=[
            "Plus récente que le terrain le plus récent qu'elle décale",
            "Plus ancienne qu'un terrain qui la recouvre sans être décalé",
            "Son âge est encadré entre les deux"], marques=["›", "‹", "="], x=150, y=190, w=980),
    }),

    # ================================================================ inclusion
    dict(id="inclusion", chap="Le principe d'inclusion", fond="roche", humeur="calme",
         retenir="Inclusion : tout élément inclus dans une roche (fragment, galet, cristal) est plus ancien que la roche qui le contient.",
         beats=[
        "{an_inc}{an_inc.1}{pi}Un magma monte à travers toute la série. Il refroidit, et forme un filon. Le filon recoupe tout : il est le plus récent.",
        "{pi.1}Mais en traversant la couche B, le magma a arraché des morceaux de roche. On les appelle des enclaves.",
        "{pi.2}Ces morceaux de B existaient avant le magma qui les emporte. Donc ils sont plus anciens que le filon.",
        "{pi.3}C'est le principe d'inclusion. Tout élément inclus dans une roche, un fragment, un galet, un cristal, est plus ancien que la roche qui le contient. "
        "Le contenant est plus jeune que son contenu.",
        "{-pi}{-an_inc}{oli}Le principe marche aussi à l'échelle des cristaux. Exemple : un basalte à olivine, vu au microscope. "
        "Une roche magmatique se forme par refroidissement progressif d'un magma. Et en laboratoire, on sait à quelle température chaque minéral cristallise.",
        "{oli.1}L'olivine cristallise vers mille deux cents degrés : de gros cristaux verts. "
        "{oli.2}Les microlithes, vers huit cents degrés seulement : une pâte de tout petits cristaux, la matrice microlithique.",
        "{oli.3}Donc pendant le refroidissement, l'olivine s'est formée d'abord. Les cristaux d'olivine sont plus anciens que la matrice qui les renferme.",
        "{-oli}",
    ], vis={
        "an_inc": dict(type="anim", nom="chronorel", x=40, y=72, h=624, seg=[[64.4, 74.5]]),
        "pi": dict(type="liste", petit=True, titre="Le filon et ses enclaves", x=680, y=150, w=560, items=[
            "En traversant B, le magma en arrache des fragments : les enclaves",
            "Les enclaves sont plus anciennes que le filon qui les contient",
            "Le contenant est plus jeune que son contenu"]),
        "oli": dict(type="illu", nom="b1_olivine", x=90, y=110, w=1100, h=500),
    }),

    # ================================================================ discordance et lacune
    dict(id="discordance", chap="Discordance et lacune", fond="roche", humeur="mystere",
         retenir="Discordance : deux séries non parallèles, la supérieure posée sur une surface d'érosion. Elle correspond à une lacune : du temps dont aucune roche ne garde la trace.",
         beats=[
        "{an_dis}{an_dis.1}{pd}Revenons à notre pli raboté. La mer revient, et dépose une nouvelle couche, D, bien à plat, sur la surface d'érosion.",
        "{pd.1}Le contact entre D et les couches plissées, c'est une discordance. Deux séries de couches qui ne sont pas parallèles.",
        "{pd.2}Et entre C et D ? Le plissement, puis l'érosion, ont pris du temps. Beaucoup de temps. Mais aucune roche n'en garde la trace. Il manque du temps : c'est une lacune.",
        "{-pd}{-an_dis}{defd}Deux définitions. {defd.1}La discordance : un contact entre deux séries de couches qui ne sont pas parallèles. "
        "La série du dessus repose sur une surface d'érosion, qui tranche les couches du dessous, déformées avant son dépôt.",
        "{defd.2}La lacune : un intervalle de temps dont aucune roche ne garde la trace. Soit parce que rien ne s'est déposé. Soit parce que l'érosion a enlevé ce qui s'était déposé.",
        "Un exemple réel : la carrière des Moines, dans le Pas-de-Calais. Une discordance se lit comme quatre événements successifs. "
        "{-defd}{moi}{moi.1}D'abord, le dépôt de la série inférieure. Ici, des couches du Carbonifère inférieur.",
        "{moi.2}Ensuite, la déformation : les couches sont basculées, elles sont inclinées. "
        "{moi.3}Puis l'érosion, qui les tranche.",
        "{moi.4}Enfin, le dépôt de la série supérieure : des couches du Jurassique, horizontales. Souvent, c'est la mer qui revient recouvrir la région. On parle de transgression.",
        "{moi.5}Entre les deux séries, il manque plus de cent millions d'années. Le temps du plissement hercynien, puis de l'érosion de la chaîne.",
        "{-moi}{inv}Attention : une lacune ne se voit pas toujours. Quand les couches restent parallèles, rien dans la géométrie ne la trahit. "
        "Seuls les fossiles la révèlent : des zones de fossiles attendues manquent entre deux couches.",
        "{-inv}{sic}Un autre exemple célèbre, en Écosse : Siccar Point. Des grès du Dévonien, presque horizontaux, reposent sur des couches du Silurien redressées à la verticale. "
        "En mille sept cent quatre-vingt-huit, le géologue James Hutton y voit la preuve que les temps géologiques sont immenses.",
        "{-sic}",
    ], vis={
        "an_dis": dict(type="anim", nom="chronorel", x=40, y=72, h=624, seg=[[41.4, 52.5]]),
        "pd": dict(type="liste", petit=True, titre="La mer revient", x=680, y=170, w=560, items=[
            "D se dépose à plat : contact non parallèle, une discordance",
            "Entre C et D, le temps du plissement et de l'érosion manque : une lacune"]),
        "defd": dict(type="liste", titre="Deux définitions", items=[
            "Discordance : contact entre deux séries non parallèles ; la série du dessus repose sur une surface d'érosion",
            "Lacune : intervalle de temps dont aucune roche ne garde la trace (pas de dépôt, ou érosion)"], x=150, y=190, w=980),
        "moi": dict(type="illu", nom="b1_moines", x=90, y=110, w=1100, h=500),
        "inv": dict(type="note", titre="Une lacune invisible", cles=["parallèles", "fossiles"],
                    t="Quand les couches restent parallèles, seuls les fossiles stratigraphiques révèlent la lacune : des zones de fossiles attendues manquent.",
                    x=170, y=220, w=940),
        "sic": dict(type="note", titre="Siccar Point, Écosse", cles=["Dévonien", "Silurien", "immenses"],
                    t="Grès du Dévonien presque horizontaux sur des couches du Silurien redressées à la verticale. James Hutton y voit en 1788 la preuve que les temps géologiques sont immenses.",
                    x=170, y=210, w=940),
    }),

    # ================================================================ identité paléontologique
    dict(id="identite", chap="Le principe d'identité paléontologique", fond="roche", humeur="lumiere",
         retenir="Identité paléontologique : deux terrains qui contiennent les mêmes fossiles stratigraphiques ont le même âge. Un bon fossile stratigraphique : courte durée d'existence, grande extension géographique, grande abondance.",
         beats=[
        "{an_id}{an_id.1}{pid}Dernier principe, et il change d'échelle. Deux régions séparées par des centaines de kilomètres. Leurs roches ne se ressemblent pas.",
        "{pid.1}Mais certaines couches contiennent les mêmes fossiles. Alors elles ont le même âge. "
        "C'est le principe d'identité paléontologique : deux terrains qui contiennent les mêmes fossiles stratigraphiques ont le même âge. Même très loin l'un de l'autre.",
        "{pid.2}Il permet de corréler, c'est-à-dire de relier par l'âge, des terrains sédimentaires de régions différentes.",
        "{-pid}{-an_id}{crit}Mais attention : pas n'importe quel fossile. Pour servir à dater, une espèce doit cocher trois cases.",
        "{crit.1}Une courte durée d'existence, à l'échelle des temps géologiques. Pour dater une période aussi précise que possible.",
        "{crit.2}Une grande extension géographique. Pour relier des régions éloignées. "
        "{crit.3}Et une grande abondance dans les sédiments. Pour être facile à trouver.",
        "{-crit}{tab_gb}Allons voir sur le terrain. Deux falaises anglaises. Lyme Regis, sur la côte du Dorset, au sud. Et Robin Hood's Bay, dans le Yorkshire, au nord-est. "
        "Plus de quatre cents kilomètres les séparent.",
        "{-tab_gb}{cor}{cor.1}Les deux exposent des roches du Jurassique inférieur. Mais pas les mêmes roches. Des marnes et des calcaires d'un côté. Des schistes et des grès de l'autre.",
        "{cor.2}Pourtant, les mêmes espèces d'ammonites s'y succèdent, dans le même ordre. "
        "{cor.3}Les niveaux qui contiennent la même espèce ont donc le même âge. Même si la roche change.",
        "Pourquoi les ammonites marchent si bien ? Elles étaient abondantes, largement réparties, et leurs espèces se succédaient vite.",
        "{cor.4}Et les grands reptiles marins trouvés dans ces falaises, comme les plésiosaures ? Spectaculaires, mais trop rares et trop localisés. Ils ne servent pas à dater.",
        "{-cor}",
    ], vis={
        "an_id": dict(type="anim", nom="chronorel", x=40, y=72, h=624, seg=[[75.4, 84.5]]),
        "pid": dict(type="liste", petit=True, titre="L'identité paléontologique", x=680, y=160, w=560, items=[
            "Mêmes fossiles stratigraphiques, même âge, même très loin",
            "On corrèle des terrains de régions différentes"]),
        "crit": dict(type="liste", titre="Un bon fossile stratigraphique", items=[
            "Une courte durée d'existence : une période précise",
            "Une grande extension géographique : des régions éloignées",
            "Une grande abondance : facile à trouver"], marques=["✓", "✓", "✓"], x=150, y=190, w=980),
        "tab_gb": dict(type="tableau", img="chB1-carte", de=[1.0, .5, .5], a=[1.9, .28, .33],
                       legende="Carte de situation · fond Natural Earth (domaine public)"),
        "cor": dict(type="illu", nom="b1_correl", x=90, y=100, w=1100, h=540),
    }),

    # ================================================================ reconstituer une histoire : exercice 1
    dict(id="exo1", chap="Exercice · une coupe de Provence", fond="nuit", humeur="tension", beats=[
        "{an_his}{an_his.1}{ph}Mettons tout ensemble. Sur notre coupe, en combinant les principes, on peut ordonner tous les événements.",
        ("{ph.1}Dépôt de A. {ph.2}Dépôt de B. {ph.3}Dépôt de C. {ph.4}Plissement. {ph.5}Érosion. {ph.6}Dépôt de D. {ph.7}La faille. {ph.8}Dépôt de E. {ph.9}Et la mise en place du filon.", {"rate": "-4%"}),
        "Ces principes donnent un ordre. Mais pas un âge en années. Gardons ça en tête.",
        "{-ph}{-an_his}{ex1}À toi, maintenant, sur une vraie coupe : une coupe de Provence. "
        "Ta mission : ordonner tous les événements, du plus ancien au plus récent, et nommer le principe utilisé à chaque étape.",
        "{-ex1}{pv0}Voici la coupe. Tu vois, de bas en haut : des calcaires à rudistes, plissés. Une surface d'érosion. Des dépôts fluvio-lacustres. Des calcaires et grès. Des calcaires et une molasse. Et une faille inverse qui recoupe le tout.",
        "{-pv0}{pa1}Mets sur pause, et lance-toi.",
        "{pa1.stop}{-pa1}{pv}Voyons la correction. "
        "{pv.1}D'abord, les calcaires à rudistes se déposent. Puis ils sont plissés.",
        "{pv.2}Ensuite, une surface d'érosion tronque ces couches déjà plissées. C'est une discordance. Elle recoupe le pli : elle lui est postérieure. Principe de recoupement.",
        ("{pv.3}Puis, sur cette surface, se déposent les dépôts fluvio-lacustres. {pv.4}Puis les calcaires et grès. "
         "{pv.5}Puis les calcaires et la molasse. Dans cet ordre : principe de superposition.", {"rate": "+4%"}),
        "{pv.6}Enfin, la faille inverse recoupe toute la série, jusqu'aux calcaires et à la molasse. Elle a donc joué après leur dépôt. Recoupement, encore.",
        ("P", 0.6),
        "{-pv}{lec2}Mais attention, une seconde lecture est possible. "
        "Si le pli affecte aussi les dépôts fluvio-lacustres et les calcaires et grès, mais pas la molasse, alors le plissement se place plus tard : entre les calcaires et grès, et la molasse.",
        "C'est la géométrie exacte des couches qui tranche. Regarde toujours quelles couches sont plissées, et lesquelles ne le sont pas.",
        "{-lec2}",
    ], vis={
        "an_his": dict(type="anim", nom="chronorel", x=40, y=72, h=624, seg=[[85.4, 95]]),
        "ph": dict(type="liste", petit=True, titre="L'histoire de la coupe", x=680, y=110, w=560, items=[
            "Dépôt de A", "Dépôt de B", "Dépôt de C", "Plissement", "Érosion", "Dépôt de D", "La faille", "Dépôt de E", "Mise en place du filon"]),
        "ex1": dict(type="exo", niveau="simple", titre="Reconstituer une histoire géologique", src="Coupe géologique",
                    x=110, y=96, w=1060,
                    enonce=["Une coupe de Provence montre, de bas en haut : des calcaires à rudistes plissés, une surface d'érosion, des dépôts fluvio-lacustres, des calcaires et grès, des calcaires et une molasse. Une faille inverse recoupe toute la série.",
                            "Ordonne les événements du plus ancien au plus récent et nomme le principe utilisé à chaque étape."]),
        "pv0": dict(type="illu", nom="b1_provence", tout=True, x=90, y=110, w=1100, h=500),
        "pa1": dict(type="pause", x=200, y=150, w=880, t="Ordonne les événements de la coupe de Provence et nomme chaque principe.",
                    sous="Superposition, recoupement, discordance. Puis reprends pour la correction."),
        "pv": dict(type="illu", nom="b1_provence", x=90, y=110, w=1100, h=500),
        "lec2": dict(type="note", titre="Une seconde lecture", cles=["molasse", "géométrie"],
                     t="Si le pli affecte aussi les dépôts fluvio-lacustres et les calcaires et grès, mais pas la molasse, le plissement se place entre les calcaires et grès et la molasse. C'est la géométrie exacte des couches qui tranche.",
                     x=170, y=200, w=940),
    }),

    # ================================================================ les fossiles stratigraphiques
    dict(id="fossiles", chap="Les fossiles stratigraphiques", fond="roche", humeur="lumiere",
         retenir="Foraminifères : très abondants, présents dans tous les océans, évolution rapide. Un assemblage de foraminifères situe une roche dans une période précise.",
         beats=[
        "{chg}Deuxième grande partie : les fossiles. Dès le dix-neuvième siècle, les naturalistes remarquent une chose. "
        "Les fossiles changent d'une couche à l'autre. Et d'autant plus que les couches sont éloignées dans l'empilement.",
        "Des terrains de même âge contiennent des fossiles semblables, voire identiques. Les fossiles deviennent un outil de chronologie relative.",
        "{-chg}{tab_tri}Quelques champions. Les trilobites, pour l'ère primaire, le Paléozoïque. Par exemple Elrathia kingi, du Cambrien.",
        "{-tab_tri}{tab_am2}Les ammonites, pour l'ère secondaire, le Mésozoïque. Par exemple Dactylioceras commune, du Toarcien, au Jurassique inférieur.",
        "{-tab_am2}{tab_nu}Et des foraminifères. Les nummulites, pour le Tertiaire : les calcaires à nummulites de l'Éocène. "
        "Et les Globotruncana, de la fin du Crétacé, au Secondaire.",
        "Arrêtons-nous sur les foraminifères. Ce sont des êtres unicellulaires, surtout marins, protégés par une coquille minérale : le test. On l'observe à la loupe.",
        "{-tab_nu}{fora}Et ils cochent toutes les cases d'un bon fossile stratigraphique. "
        "{fora.1}Ils sont très abondants. Quelques grammes de roche en contiennent des centaines. Un petit échantillon suffit, même prélevé par forage.",
        "{fora.2}Ils vivent dans tous les océans : une grande extension géographique. "
        "{fora.3}Et ils ont évolué vite, avec des explosions de biodiversité et des extinctions massives. Beaucoup d'espèces n'ont existé que peu de temps.",
        "{fora.4}D'où une méthode. L'assemblage de foraminifères, c'est-à-dire l'ensemble des espèces présentes dans une roche, la situe dans une période géologique précise.",
        "{-fora}",
    ], vis={
        "chg": dict(type="note", titre="Une observation du XIXᵉ siècle", cles=["changent", "même âge"],
                    t="Les fossiles changent d'une couche à l'autre, d'autant plus que les couches sont éloignées dans l'empilement. Des terrains de même âge contiennent des fossiles semblables, voire identiques.",
                    x=170, y=200, w=940),
        "tab_tri": dict(type="tableau", img="chB1-trilobite", de=[1.0, .5, .5], a=[1.25, .55, .55],
                        legende="Un trilobite fossile, Maroc · zebedeugalinha, iNaturalist, CC BY"),
        "tab_am2": dict(type="tableau", img="chB1-ammonite", de=[1.25, .5, .5], a=[1.0, .5, .5],
                        legende="Une ammonite fossile · Luke Padon, iNaturalist, CC BY"),
        "tab_nu": dict(type="tableau", img="chB1-nummulites", de=[1.0, .5, .5], a=[1.3, .55, .45],
                       legende="Des nummulites dans un calcaire · Alex Sosnovshchenko, iNaturalist, CC BY"),
        "fora": dict(type="liste", titre="Les foraminifères, des fossiles idéaux", items=[
            "Très abondants : des centaines dans quelques grammes de roche",
            "Présents dans tous les océans : grande extension géographique",
            "Évolution rapide : des espèces de courte durée",
            "Un assemblage d'espèces situe la roche dans une période précise"], x=150, y=150, w=980),
    }),

    # ================================================================ calcaire de Paris
    dict(id="paris", chap="Dater avec un assemblage : le calcaire de Paris", fond="roche", humeur="calme",
         retenir="Un assemblage date la roche par l'intervalle commun aux durées d'existence de ses fossiles. Plus un fossile a existé peu de temps, meilleur il est. Un bon marqueur de limite est présent d'un côté et absent de l'autre.",
         beats=[
        "{par}Exemple : le calcaire de Paris. Il contient trois groupes de foraminifères à la fois. {par.1}Des milioles. {par.2}Des nummulites. {par.3}Et des alvéolines.",
        "{par.4}Or ces trois groupes n'ont coexisté qu'au Paléogène. C'est l'intervalle commun à leurs durées d'existence qui date la roche.",
        "Et regarde les barres. Les alvéolines ont existé moins longtemps que les milioles. Elles situent le dépôt dans un intervalle plus étroit : ce sont de meilleurs fossiles stratigraphiques.",
        "Les milioles, elles, traversent une longue partie des temps géologiques. Elles datent mal. Donc attention : tous les foraminifères ne sont pas de bons fossiles stratigraphiques.",
        "{-par}{lim}Dernière idée. {lim.1}Un bon marqueur d'une limite, c'est un fossile présent d'un côté de la limite, et absent de l'autre.",
        "{lim.2}Les fusulinidés, par exemple. Présents au Permien, ils disparaissent à la limite entre le Permien et le Trias. Ils marquent cette limite.",
        "{-lim}",
    ], vis={
        "par": dict(type="illu", nom="b1_paris", x=90, y=110, w=1100, h=480),
        "lim": dict(type="liste", titre="Un marqueur de limite", items=[
            "Présent d'un côté de la limite, absent de l'autre",
            "Les fusulinidés : présents au Permien, disparus à la limite Permien–Trias"], x=150, y=200, w=980),
    }),

    # ================================================================ Bidart
    dict(id="bidart", chap="Une limite dans la falaise : Bidart", fond="roche", humeur="tension",
         retenir="À Bidart, les foraminifères du Crétacé disparaissent tous à la limite et sont remplacés par d'autres au Paléocène ; même changement au Mexique : de bons marqueurs de la limite.",
         beats=[
        "{tab_bid}Direction la côte basque : Bidart, dans les Pyrénées-Atlantiques. Sa falaise montre une limite célèbre, entre le Crétacé et le Paléocène.",
        "{-tab_bid}{bid}{bid.1}En bas, des marnes du Maastrichtien, le dernier étage du Crétacé. Au-dessus, des calcaires du Danien, le premier étage du Paléocène.",
        "{bid.2}Dans les marnes, des foraminifères du Crétacé : Globotruncana, et d'autres encore.",
        "{bid.3}Et à la limite, ils disparaissent. Tous.",
        "{bid.4}Au-dessus, au Paléocène, d'autres espèces les remplacent.",
        "{bid.5}Et ce n'est pas un hasard local. Au Mexique, on retrouve le même changement, de part et d'autre d'une couche d'argile d'environ cinquante centimètres, sans aucun foraminifère.",
        ("P", 0.6),
        "Abondants, présents sur plusieurs continents, cantonnés d'un seul côté de la limite : ces foraminifères sont de bons marqueurs de la limite Crétacé–Paléocène.",
        "{-bid}",
    ], vis={
        "tab_bid": dict(type="tableau", img="chB1-carte", de=[1.4, .28, .6], a=[2.1, .27, .8],
                        legende="Carte de situation · fond Natural Earth (domaine public)"),
        "bid": dict(type="illu", nom="b1_bidart", x=90, y=100, w=1100, h=500),
    }),

    # ================================================================ le découpage des temps
    dict(id="decoupage", chap="Le découpage des temps géologiques", fond="roche", humeur="lumiere",
         retenir="Dates repères : Terre 4,55 Ga ; début du Primaire 539 Ma ; crise et début du Secondaire 252 Ma ; crise et début du Tertiaire 66 Ma ; début du Quaternaire 2,6 Ma.",
         beats=[
        "{nv}Apparitions, disparitions de groupes ou d'espèces fossiles : elles servent à découper les temps géologiques en intervalles emboîtés. Trois niveaux.",
        "{nv.1}Les ères. Leurs limites correspondent à l'extinction de la plus grande partie des espèces. Chaque ère a donc ses espèces caractéristiques.",
        "{nv.2}Les périodes. Le Secondaire, par exemple, se divise en Trias, Jurassique et Crétacé. Leurs limites reposent sur la disparition massive, mais pas totale, de certaines familles.",
        "{nv.3}Et les étages, dans les époques de chaque période. Leurs limites reposent sur un simple changement de l'assemblage des espèces fossiles.",
        "Exemple : la base du Valanginien, au Crétacé inférieur. Elle est marquée par la disparition de deux espèces d'ammonites, et par l'apparition de deux autres.",
        "{-nv}{ech}Voici l'échelle, de la plus ancienne ère à la plus récente. "
        "{ech.1}Le Précambrien, avant le Primaire, divisé en éons. Il commence avec la formation de la Terre, il y a quatre virgule cinquante-cinq milliards d'années.",
        "{ech.2}Le Primaire, ou Paléozoïque, commence il y a cinq cent trente-neuf millions d'années, avec la diversification des animaux à squelette ou à coquille.",
        "{ech.3}Le Secondaire, ou Mésozoïque, commence il y a deux cent cinquante-deux millions d'années. "
        "{ech.4}Le Tertiaire, il y a soixante-six millions d'années. {ech.5}Et le Quaternaire, il y a deux virgule six millions d'années.",
        "{ech.6}Et regarde les deux grandes coupures. À deux cent cinquante-deux millions d'années, la crise de la fin du Permien : la plus grande extinction connue. Elle fait disparaître la grande majorité des espèces marines.",
        "À soixante-six millions d'années, la crise de la limite Crétacé–Paléogène. Disparaissent les ammonites, et les dinosaures non aviens.",
        "{-ech}{rep}Les dates repères, à connaître. {rep.1}Quatre virgule cinquante-cinq milliards d'années : la formation de la Terre, un âge donné par la datation des météorites. "
        "{rep.2}Plus de quatre milliards d'années : les plus vieilles roches et les plus vieux minéraux de la croûte continentale.",
        ("{rep.3}Cinq cent trente-neuf, deux cent cinquante-deux, soixante-six millions d'années : les débuts du Primaire, du Secondaire et du Tertiaire. "
         "{rep.4}Deux virgule six millions : le début du Quaternaire.", {"rate": "+4%"}),
        "{-rep}{al}Alors, les fossiles, c'est parfait ? Pas tout à fait. Leurs atouts, d'abord. {al.1}Ils relient des régions très éloignées. "
        "{al.2}Les microfossiles s'observent simplement, à la loupe, sur un petit échantillon. {al.3}Et leur évolution rapide découpe finement le temps.",
        "Leurs limites, maintenant. {al.4}Ils ne concernent que les roches sédimentaires à fossiles. {al.5}Ils donnent un ordre, pas un âge chiffré. "
        "{al.6}Un fossile peut être arraché à une roche ancienne, et redéposé dans une plus récente. {al.7}Et l'absence d'une espèce ne prouve pas qu'elle n'existait pas encore.",
        "{-al}",
    ], vis={
        "nv": dict(type="liste", titre="Trois niveaux emboîtés", items=[
            "Les ères : extinction de la plus grande partie des espèces",
            "Les périodes : disparition massive, mais pas totale, de certaines familles",
            "Les étages : changement de l'assemblage des espèces fossiles"], x=150, y=180, w=980),
        "ech": dict(type="illu", nom="b1_echelle", x=60, y=110, w=1160, h=500),
        "rep": dict(type="liste", titre="Les dates repères", items=[
            "4,55 Ga : formation de la Terre (datation des météorites)",
            "Plus de 4 Ga : les plus vieilles roches et minéraux de la croûte continentale",
            "539 Ma, 252 Ma, 66 Ma : débuts du Primaire, du Secondaire, du Tertiaire",
            "2,6 Ma : début du Quaternaire"], x=150, y=160, w=980),
        "al": dict(type="liste", titre="Les fossiles : atouts et limites", petit=True, items=[
            "Ils relient des régions très éloignées", "Les microfossiles s'observent à la loupe, sur un petit échantillon",
            "Leur évolution rapide découpe finement le temps", "Seulement les roches sédimentaires à fossiles",
            "Un ordre, pas un âge chiffré", "Un fossile peut être remanié dans une roche plus récente",
            "L'absence d'une espèce ne prouve pas qu'elle n'existait pas"], marques=["+", "+", "+", "−", "−", "−", "−"], x=170, y=110, w=940),
    }),

    # ================================================================ la désintégration radioactive
    dict(id="radio", chap="La radioactivité, un chronomètre naturel", fond="nuit", humeur="mystere",
         retenir="La désintégration est continue et irréversible, indépendante de la température et de la pression. Demi-vie : durée au bout de laquelle la moitié des éléments pères s'est désintégrée.",
         beats=[
        "{an_rad}Troisième partie : dater en années. Et pour ça, la nature a placé un chronomètre dans les roches.",
        "{an_rad.1}{pra}La plupart des roches contiennent, à l'état de traces, des atomes radioactifs. Des atomes instables : les éléments pères. "
        "{pra.1}Chacun se désintègre spontanément en un autre atome, l'élément fils. On dit aussi radiogénique.",
        "Pour un atome, le moment est imprévisible. Mais pour un grand nombre, c'est réglé comme une horloge.",
        "{an_rad.2}{pra.2}Au bout d'une durée fixe, la demi-vie, la moitié des pères a disparu. Puis la moitié du reste. Soixante-quatre, trente-deux, seize, huit. Et les fils s'accumulent d'autant.",
        "{pra.3}Ce phénomène est continu, et irréversible. Et il ne dépend ni de la température, ni de la pression. Une qualité essentielle pour un chronomètre.",
        "{an_rad.3}{pra.4}Du coup, le rapport entre fils et pères ne dépend que du temps écoulé. Un après une demi-vie. Trois après deux. Sept après trois. "
        "Mesure ce rapport, et tu connais l'âge.",
        "{-pra}{-an_rad}{loi}Mathématiquement, ça s'écrit ainsi. {loi.1}La quantité d'éléments pères suit la loi de désintégration : P égale P zéro fois exponentielle de moins lambda t.",
        "{loi.2}P zéro, c'est la quantité de départ. Lambda, la constante de désintégration, propre à chaque élément. "
        "{loi.3}Et lambda est reliée à la demi-vie : lambda égale logarithme népérien de deux, divisé par la demi-vie.",
        "{-loi}",
    ], vis={
        "an_rad": dict(type="anim", nom="radiochrono", x=40, y=72, h=624, seg=[[0, 10.5], [11.4, 22.5], [23.4, 32.5]]),
        "pra": dict(type="liste", petit=True, titre="Le chronomètre", x=680, y=110, w=560, items=[
            "Un élément père radioactif se désintègre en élément fils",
            "Demi-vie : la moitié des pères a disparu",
            "Continu, irréversible, indépendant de la température et de la pression",
            "Le rapport fils / père ne dépend que du temps écoulé"]),
        "loi": dict(type="formule", titre="La loi de désintégration radioactive", x=150, y=150, w=980, lignes=[
            dict(f="P = P_0 × e^{−λt}", cadre=True, taille=54, n="P : éléments pères restants · t : temps écoulé"),
            dict(f="P_0 : quantité initiale · λ : constante de désintégration", txt=True),
            dict(f="λ = [[ln 2|t_{1/2}]]", n="t_{1/2} : la demi-vie, propre à chaque élément")]),
    }),

    # ================================================================ choisir le chronomètre
    dict(id="choix", chap="Choisir le bon chronomètre", fond="nuit", humeur="calme",
         retenir="Le chronomètre se choisit selon l'âge supposé de l'objet (sa demi-vie fixe son domaine) et selon sa composition (il doit contenir l'élément père).",
         beats=[
        "{an_ch}{an_ch.1}{pch}Il existe plusieurs couples père et fils. Chacun a sa demi-vie. Donc son domaine d'âges. {pch.1}Le carbone quatorze, pour des objets de moins de quarante mille ans.",
        "{pch.2}Le potassium argon, et le rubidium strontium, pour des roches de plusieurs millions à plusieurs milliards d'années.",
        "{-pch}{-an_ch}{tab}Voici le tableau à connaître. {tab.1}Uranium deux cent trente-huit en plomb deux cent six : demi-vie de quatre virgule quarante-sept milliards d'années. De dix à quatre mille cinq cents millions d'années. Dans les minéraux riches en uranium, comme le zircon.",
        "{tab.2}Potassium quarante en argon quarante : un virgule vingt-cinq milliard d'années de demi-vie. D'un à quatre mille cinq cents millions d'années. Feldspaths potassiques, amphiboles, pyroxènes, micas.",
        "{tab.3}Rubidium quatre-vingt-sept en strontium quatre-vingt-sept : quarante-huit virgule huit milliards d'années de demi-vie. Lui aussi, de dix à quatre mille cinq cents millions d'années.",
        "{tab.4}Et le carbone quatorze, qui donne de l'azote quatorze : cinq mille sept cent trente ans. Moins de quarante mille ans. Pour les os, le bois, la matière organique.",
        "{-tab}{deuxc}Le choix dépend donc de deux choses. "
        "{deuxc.1}L'âge supposé de l'objet, qu'on estime d'abord par la chronologie relative. Avec une demi-vie de cinq mille sept cent trente ans, le carbone quatorze ne date que du récent. "
        "Pour une roche de plusieurs centaines de millions d'années, il faut un élément à très longue demi-vie.",
        "{deuxc.2}Et la composition de l'objet. Il doit contenir l'élément père au départ. Un os contient du carbone : carbone quatorze. "
        "Un feldspath n'en contient pas. Mais il contient du potassium et du rubidium.",
        "{-deuxc}",
    ], vis={
        "an_ch": dict(type="anim", nom="radiochrono", x=40, y=72, h=624, seg=[[46.4, 56.5]]),
        "pch": dict(type="liste", petit=True, titre="Chaque couple a son domaine", x=680, y=170, w=560, items=[
            "Carbone 14 : moins de 40 000 ans",
            "Potassium–argon, rubidium–strontium : des millions à des milliards d'années"]),
        "tab": dict(type="formule", titre="Couple · demi-vie · domaine d'âges · objets datés", x=110, y=90, w=1060, lignes=[
            dict(f="²³⁸U → ²⁰⁶Pb · 4,47 × 10^9 ans · 10 Ma à 4 500 Ma", taille=36, n="minéraux riches en uranium, comme le zircon"),
            dict(f="⁴⁰K → ⁴⁰Ar · 1,25 × 10^9 ans · 1 Ma à 4 500 Ma", taille=36, n="feldspaths potassiques, amphiboles, pyroxènes, micas"),
            dict(f="⁸⁷Rb → ⁸⁷Sr · 48,8 × 10^9 ans · 10 Ma à 4 500 Ma", taille=36, n="les granites, roche entière ou minéraux"),
            dict(f="¹⁴C → ¹⁴N · 5 730 ans · moins de 40 000 ans", taille=36, n="os, bois, matière organique")]),
        "deuxc": dict(type="liste", titre="Deux critères de choix", items=[
            "L'âge supposé de l'objet, estimé par la chronologie relative : la demi-vie doit convenir",
            "Sa composition : il doit contenir l'élément père (os : carbone ; feldspath : potassium, rubidium)"], x=150, y=190, w=980),
    }),

    # ================================================================ la fermeture du système
    dict(id="fermeture", chap="La fermeture du système", fond="nuit", humeur="tension",
         retenir="L'âge mesuré est celui de la fermeture du système : la mort pour un être vivant, le passage sous la température de fermeture pour un minéral. Des minéraux qui se ferment à des températures différentes donnent des âges différents.",
         beats=[
        "{an_fe}Un chronomètre ne marche qu'à une condition. Les éléments pères et fils doivent rester piégés dans l'échantillon. Plus aucun échange avec l'extérieur.",
        "{an_fe.1}{pf}Regarde ce magma. Les éléments y circulent librement. L'argon, un gaz, s'échappe. L'horloge ne tourne pas encore.",
        "{pf.1}Puis un cristal refroidit, et passe sous sa température de fermeture, qu'on appelle aussi température de blocage. Plus rien n'entre, plus rien ne sort.",
        "{pf.2}C'est seulement à partir de ce moment que l'élément fils s'accumule dans le cristal. Le système est fermé. Et l'âge mesuré, c'est celui de cette fermeture.",
        "{pf.3}Pour un être vivant, c'est plus simple : le système se ferme à la mort, quand les échanges avec le milieu s'arrêtent.",
        "{-pf}{-an_fe}{car}Conséquence étonnante. Les minéraux d'une même roche ne cristallisent pas tous à la même température. Donc ils ne se ferment pas au même moment. Et ils donnent des âges différents.",
        "Exemple : le granite de Carion, à Madagascar. Il vient du refroidissement lent d'un magma, en profondeur. "
        "{car.1}Le zircon donne cinq cent trente-deux millions d'années. {car.2}La hornblende, cinq cent treize. "
        "{car.3}La biotite, quatre cent quatre-vingt-deux. {car.4}Et le feldspath potassique, quatre cent soixante-six.",
        "{car.5}Le zircon se ferme à la plus haute température : il a enregistré le début du refroidissement. Le feldspath, le plus tardif, sa fin. Environ soixante-cinq millions d'années plus tard.",
        "Alors, quel est l'âge du granite ? La datation donne un ordre de grandeur. Mais pour un âge précis, il faut dire quel événement on date. La cristallisation du magma ? Ou la fin de son refroidissement ?",
        "{-car}{quoi}Dernière question : quelles roches peut-on dater ? {quoi.1}Les roches magmatiques et métamorphiques, entières, ou par leurs minéraux isolés. C'est leur cristallisation qui ferme le système.",
        "{quoi.2}Une roche sédimentaire, elle, est faite de débris de roches plus anciennes, qui ont chacun leur âge. "
        "{quoi.3}On la date donc indirectement, par les roches volcaniques qui l'encadrent ou la recoupent.",
        "{-quoi}",
    ], vis={
        "an_fe": dict(type="anim", nom="radiochrono", x=40, y=72, h=624, seg=[[33.4, 45.5]]),
        "pf": dict(type="liste", petit=True, titre="La fermeture du système", x=680, y=130, w=560, items=[
            "Sous sa température de fermeture, le cristal ne fait plus d'échange",
            "L'élément fils s'accumule : l'âge mesuré est celui de la fermeture",
            "Pour un être vivant : la mort"]),
        "car": dict(type="illu", nom="b1_carion", x=90, y=100, w=1100, h=520),
        "quoi": dict(type="liste", titre="Quelles roches date-t-on ?", items=[
            "Les roches magmatiques et métamorphiques : leur cristallisation ferme le système",
            "Pas directement une roche sédimentaire : ses débris ont chacun leur âge",
            "On l'encadre par les roches volcaniques au-dessus, au-dessous, ou qui la recoupent"], x=150, y=180, w=980),
    }),

    # ================================================================ Lucy
    dict(id="lucy", chap="Deux méthodes complémentaires : l'âge de Lucy", fond="aube", humeur="lumiere",
         retenir="Lucy : couche sédimentaire encadrée par un basalte (≈ 3,6 Ma) et des cendres (≈ 2,9 Ma), datés par K/Ar ; par superposition, entre 2,9 et 3,6 Ma.",
         beats=[
        "{tab_luc}Voici la plus belle démonstration de la complémentarité des deux méthodes. Lucy. "
        "Le squelette d'une australopithèque, découvert à Hadar, dans l'Afar, en Éthiopie.",
        "{-tab_luc}{luc}{luc.1}Lucy reposait dans des roches sédimentaires. Leurs fossiles les placent entre trois et quatre millions d'années. "
        "Mais ces sédiments, on ne peut pas les dater directement.",
        "Heureusement, la couche est prise en sandwich entre deux roches volcaniques. Une coulée de basalte en dessous. Une couche de cendres au-dessus.",
        "Elles contiennent du potassium. On les date donc par le couple potassium quarante, argon quarante, dont le domaine, d'un à quatre mille cinq cents millions d'années, convient. "
        "Le carbone quatorze, limité à quarante mille ans, ne conviendrait pas.",
        "{luc.2}Le basalte : un rapport argon sur potassium de deux virgule un fois dix puissance moins quatre. Soit environ trois virgule six millions d'années.",
        "{luc.3}Les cendres : un rapport de un virgule sept fois dix puissance moins quatre. Environ deux virgule neuf millions d'années.",
        "{luc.4}Et maintenant, la superposition. La couche de Lucy s'est déposée après le basalte, et avant les cendres. Lucy a donc entre deux virgule neuf et trois virgule six millions d'années.",
        "Des datations plus fines la placent d'ailleurs vers trois virgule deux millions d'années.",
        ("P", 0.6),
        "{-luc}{comp}Retiens la logique. {comp.1}La chronologie relative ordonne les événements. "
        "{comp.2}La datation absolue de couches volcaniques encadre ensuite l'âge de couches sédimentaires qu'on ne peut pas dater directement.",
        "{-comp}",
    ], vis={
        "tab_luc": dict(type="tableau", img="chB1-carte", de=[1.6, .8, .45], a=[1.9, .82, .45],
                        legende="Carte de situation · fond Natural Earth (domaine public)"),
        "luc": dict(type="illu", nom="b1_lucy", x=140, y=110, w=1000, h=480),
        "comp": dict(type="liste", titre="Deux méthodes complémentaires", items=[
            "La chronologie relative ordonne les événements",
            "La datation absolue des couches volcaniques encadre l'âge des couches sédimentaires"], marques=["1", "2"], x=150, y=210, w=980),
    }),

    # ================================================================ Rb/Sr et l'isochrone
    dict(id="rbsr", chap="Dater un granite : la méthode rubidium–strontium", fond="nuit", humeur="mystere",
         retenir="Méthode Rb/Sr : les échantillons d'une même roche s'alignent sur une isochrone ⁸⁷Sr/⁸⁶Sr = a × ⁸⁷Rb/⁸⁶Sr + (⁸⁷Sr/⁸⁶Sr)₀ ; t = ln(a + 1) / λ, λ = 1,42 × 10⁻¹¹ an⁻¹.",
         beats=[
        "{an_rb}Dernière méthode, faite pour dater les roches magmatiques anciennes, comme les granites de la croûte continentale : la méthode rubidium strontium. "
        "Elle repose sur la désintégration du rubidium quatre-vingt-sept, en strontium quatre-vingt-sept.",
        "{an_rb.1}{prb}Quand un magma refroidit, ses minéraux reçoivent des quantités de rubidium différentes. "
        "{prb.1}Mais ils ont tous le même rapport strontium quatre-vingt-sept sur strontium quatre-vingt-six au départ. Car les isotopes d'un même élément ne se séparent pas en cristallisant.",
        "Le strontium quatre-vingt-six est stable, et pas radiogénique. Il sert de référence. "
        "Au moment de la fermeture, tous les points sont donc sur une droite horizontale.",
        "{an_rb.2}{prb.2}Puis le temps passe. Chaque minéral perd du rubidium quatre-vingt-sept, et gagne autant de strontium quatre-vingt-sept. D'autant plus qu'il contenait de rubidium.",
        "Les points restent alignés. Mais la droite pivote autour de son ordonnée à l'origine. Sa pente augmente avec le temps. Cette droite, c'est l'isochrone.",
        "{an_rb.3}{prb.3}Et la pente donne l'âge. Pour le granite de Piégut-Pluviers, dans le Limousin, la pente vaut zéro virgule zéro zéro quatre quatre trois huit cinq. "
        "L'âge : environ trois cent douze millions d'années.",
        "{-prb}{-an_rb}{iso}Voici les équations à savoir. {iso.1}L'isochrone : le rapport strontium quatre-vingt-sept sur quatre-vingt-six égale a, fois le rapport rubidium quatre-vingt-sept sur strontium quatre-vingt-six, plus le rapport initial.",
        "{iso.2}La pente a vaut exponentielle de lambda t, moins un. {iso.3}Donc t égale le logarithme népérien de la somme a plus un, divisé par lambda. "
        "{iso.4}Avec lambda égale un virgule quarante-deux fois dix puissance moins onze, par an.",
        "La pente étant très petite, on peut aussi utiliser t environ égal à a sur lambda. Et l'ordonnée à l'origine donne le rapport initial.",
        "{-iso}{meth}Et pour tracer et exploiter une isochrone, une méthode en cinq gestes. "
        "{meth.1}Les axes : rubidium quatre-vingt-sept sur strontium quatre-vingt-six en abscisse, strontium quatre-vingt-sept sur quatre-vingt-six en ordonnée, chacun nommé.",
        "{meth.2}Un titre qui nomme la roche, et une échelle qui fait tenir tous les points. {meth.3}La droite de régression, et son équation.",
        "{meth.4}On lit la pente a, on calcule t. {meth.5}Et on donne l'âge avec son incertitude, avant de répondre à la question posée.",
        "{-meth}",
    ], vis={
        "an_rb": dict(type="anim", nom="radiochrono", x=40, y=72, h=624, seg=[[57.4, 67.5], [68.4, 79.5], [80.4, 89.5]]),
        "prb": dict(type="liste", petit=True, titre="L'isochrone", x=680, y=110, w=560, items=[
            "Au départ, même ⁸⁷Sr/⁸⁶Sr pour tous les minéraux : une droite horizontale",
            "Chaque minéral gagne du ⁸⁷Sr selon son rubidium : la droite pivote",
            "La pente a donne l'âge : 312 Ma pour Piégut-Pluviers"]),
        "iso": dict(type="formule", titre="La méthode rubidium–strontium", x=130, y=120, w=1020, lignes=[
            dict(f="[[⁸⁷Sr|⁸⁶Sr]] = a × [[⁸⁷Rb|⁸⁶Sr]] + (⁸⁷Sr/⁸⁶Sr)_0", taille=40),
            dict(f="a = e^{λt} − 1"),
            dict(f="t = [[ln(a + 1)|λ]]  ≈ [[a|λ]]", cadre=True, taille=50),
            dict(f="λ = 1,42 × 10^{−11} an^{−1}  (⁸⁷Rb)", n="ordonnée à l'origine : le rapport initial (⁸⁷Sr/⁸⁶Sr)₀")]),
        "meth": dict(type="liste", titre="Tracer et exploiter une isochrone", items=[
            "Axes : ⁸⁷Rb/⁸⁶Sr en abscisse, ⁸⁷Sr/⁸⁶Sr en ordonnée, chacun nommé",
            "Un titre qui nomme la roche, une échelle qui fait tenir tous les points",
            "La droite de régression et son équation affichées",
            "Lire la pente a, calculer t = ln(a + 1) / λ",
            "Donner l'âge avec son incertitude, puis répondre à la question"], x=150, y=140, w=980),
    }),

    # ================================================================ exercice 2 : deux granites du Limousin
    dict(id="exo2", chap="Exercice · deux granites du Limousin", fond="nuit", humeur="tension", beats=[
        "{tab_lim}Exercice deux. Direction le Limousin, à la limite avec la Dordogne. Deux massifs de granite : Piégut-Pluviers et Saint-Mathieu. "
        "Se sont-ils mis en place en même temps ?",
        "{-tab_lim}{ex2}Les données. Pour Piégut-Pluviers, l'isochrone a pour équation : y égale quatre virgule quarante-quatre fois dix puissance moins trois, fois x, plus zéro virgule sept zéro sept. Pente exacte : zéro virgule zéro zéro quatre quatre trois huit cinq.",
        "Pour Saint-Mathieu : y égale quatre virgule trente fois dix puissance moins trois, fois x, plus zéro virgule sept un huit. Pente exacte : zéro virgule zéro zéro quatre trois zéro un trois. "
        "Les incertitudes : plus ou moins quatorze millions d'années pour le premier, plus ou moins dix-sept pour le second.",
        "{-ex2}{pa2}Mets sur pause. Calcule les deux âges, puis réponds à la question.",
        "{pa2.stop}{-pa2}{ex2c}{ex2c.q1}{sol}La correction. {sol.1}Pour Piégut-Pluviers, t égale logarithme népérien de un virgule zéro zéro quatre quatre trois huit cinq, divisé par lambda.",
        "{sol.2}Le logarithme vaut quatre virgule quarante-trois fois dix puissance moins trois. Divisé par un virgule quarante-deux fois dix puissance moins onze : trois virgule douze fois dix puissance huit ans. Trois cent douze millions d'années.",
        "Avec l'approximation, a sur lambda, on trouverait trois cent treize. Très proche.",
        "{sol.3}Pour Saint-Mathieu, le même calcul donne trois cent deux millions d'années.",
        "{-sol}{ex2c.q2}{concl}{concl.1}Maintenant, les marges d'erreur. Piégut-Pluviers a entre deux cent quatre-vingt-dix-huit et trois cent vingt-six millions d'années. "
        "{concl.2}Saint-Mathieu, entre deux cent quatre-vingt-cinq et trois cent dix-neuf.",
        "{concl.3}Les deux intervalles se recouvrent. Donc les deux granites peuvent être contemporains.",
        "{concl.4}Ils datent de la même formation de montagnes : l'orogenèse hercynienne, dont le Massif central est un reste.",
        "{-concl}{-ex2c}",
    ], vis={
        "tab_lim": dict(type="tableau", img="chB1-carte", de=[1.5, .28, .65], a=[2.1, .27, .74],
                        legende="Carte de situation · fond Natural Earth (domaine public)"),
        "ex2": dict(type="exo", niveau="difficile", titre="Deux granites du Limousin", src="Méthode rubidium–strontium",
                    enonce=["Piégut-Pluviers : isochrone y = 4,44 × 10⁻³ x + 0,707 ; pente a = 0,0044385 ; incertitude ± 14 Ma.",
                            "Saint-Mathieu : isochrone y = 4,30 × 10⁻³ x + 0,718 ; pente a = 0,0043013 ; incertitude ± 17 Ma. λ = 1,42 × 10⁻¹¹ an⁻¹."],
                    questions=["Calcule l'âge de chaque granite avec t = ln(a + 1) / λ.",
                               "Les deux massifs ont-ils pu se mettre en place en même temps ?"]),
        "pa2": dict(type="pause", t="Calcule t = ln(a + 1) / λ pour chaque granite, puis compare les intervalles d'âge."),
        "ex2c": dict(type="exo", mode="coin", niveau="difficile", titre="Deux granites du Limousin",
                     donnees=["a₁ = 0,0044385 (± 14 Ma)", "a₂ = 0,0043013 (± 17 Ma)", "λ = 1,42 × 10⁻¹¹ an⁻¹"],
                     questions=["Les deux âges", "Contemporains ?"]),
        "sol": dict(type="formule", titre="Les âges", x=540, y=120, w=700, lignes=[
            dict(f="t₁ = [[ln(1,0044385)|1,42 × 10^{−11}]]", taille=34),
            dict(f="t₁ = [[4,43 × 10^{−3}|1,42 × 10^{−11}]] ≈ 3,12 × 10^8 ans = 312 Ma", taille=30, cadre=True),
            dict(f="t₂ = [[ln(1,0043013)|1,42 × 10^{−11}]] ≈ 302 Ma", taille=30, cadre=True)]),
        "concl": dict(type="liste", titre="Comparer, puis conclure", petit=True, items=[
            "Piégut-Pluviers : 312 ± 14 Ma, soit de 298 à 326 Ma",
            "Saint-Mathieu : 302 ± 17 Ma, soit de 285 à 319 Ma",
            "Les intervalles se recouvrent : les granites peuvent être contemporains",
            "La même orogenèse : la chaîne hercynienne, dont le Massif central est un reste"], x=540, y=150, w=700),
    }),

    # ================================================================ l'échelle des temps
    dict(id="echelle", chap="Construire l'échelle des temps géologiques", fond="aube", humeur="lumiere",
         retenir="Les fossiles placent les coupures (ères, périodes, étages) ; la datation absolue leur donne un âge chiffré. Ensemble, elles reconstituent l'histoire d'une région.",
         beats=[
        "On peut maintenant tout assembler. {syn}{syn.1}Les critères paléontologiques, apparition et disparition de groupes et d'espèces fossiles, placent des coupures dans les temps géologiques. Des ères, des périodes, des étages.",
        "{syn.2}La superposition de tous ces intervalles donne l'échelle stratigraphique.",
        "{syn.3}Et la datation absolue donne un âge chiffré à ces coupures. Par exemple, une coulée de lave qui recoupe des strates à fossiles stratigraphiques est plus récente qu'elles. "
        "Son âge radiométrique donne donc un âge minimal à ces couches : elles sont forcément plus vieilles que la lave.",
        "{syn.4}Au bout du compte, la synthèse de la chronologie relative et de la datation absolue reconstitue l'histoire géologique d'une région.",
        "{-syn}",
    ], vis={
        "syn": dict(type="liste", titre="Construire l'échelle des temps", items=[
            "Les fossiles placent les coupures : ères, périodes, étages",
            "Superposés, ces intervalles donnent l'échelle stratigraphique",
            "La datation absolue chiffre les coupures (une lave qui recoupe des strates est plus récente qu'elles)",
            "Relative + absolue : l'histoire géologique d'une région"], x=150, y=160, w=980),
    }),

    # ================================================================ exercice 3 : synthèse type bac
    dict(id="exo3", chap="Exercice · une synthèse type bac", fond="nuit", humeur="tension", beats=[
        "{ex3}Dernier exercice, au format du bac : une question de synthèse. "
        "Présenter les méthodes de datation utilisées par le géologue, sur le terrain et en laboratoire.",
        "Un texte argumenté, appuyé sur des observations et des exemples précis. Quarante minutes.",
        "{-ex3}{pa3}Mets sur pause. Fais ton plan au brouillon, choisis tes exemples, puis rédige.",
        "{pa3.stop}{-pa3}{ex3c}{ex3c.q1}{intro}Voici une proposition. {intro.1}L'introduction. Les objets géologiques, de la lame mince à la chaîne de montagnes, gardent la trace d'événements passés.",
        "{intro.2}Pour reconstituer leur histoire, il faut les dater. {intro.3}Deux approches : ordonner les événements sur le terrain, puis leur donner un âge chiffré au laboratoire.",
        "{-intro}{ex3c.q2}{dev}{dev.1}Première partie, le terrain : la chronologie relative, appuyée sur l'actualisme. "
        "Superposition et continuité. Le recoupement, avec la coupe de Provence. L'inclusion, avec l'olivine du basalte.",
        "{dev.2}Puis l'identité paléontologique, et les critères d'un bon fossile stratigraphique. Avec un exemple de corrélation : les ammonites de Lyme Regis et de Robin Hood's Bay, ou les foraminifères de Bidart et du Mexique.",
        "{dev.3}Une transition : ces méthodes donnent un ordre, mais pas d'âge en années.",
        ("{dev.4}Deuxième partie, le laboratoire. La désintégration radioactive, la demi-vie, la loi exponentielle. La fermeture du système. "
         "Le choix du chronomètre. Et la méthode rubidium strontium, avec Piégut-Pluviers : trois cent douze millions d'années, plus ou moins quatorze.", {"rate": "+4%"}),
        "{dev.5}Troisième partie, la complémentarité : la couche de Lucy, encadrée entre deux virgule neuf et trois virgule six millions d'années.",
        "{-dev}{ex3c.q3}{con}{con.1}La conclusion. Sur le terrain, la chronologie relative ordonne. Au laboratoire, la radiochronologie chiffre. "
        "{con.2}Combinées, elles reconstituent l'histoire d'une région, et ont permis de construire l'échelle des temps géologiques.",
        ("P", 0.6),
        "{-con}{grille}Vérifie ta copie avec cette grille.",
        ("{grille.1}Deux approches annoncées. {grille.2}Les principes, chacun avec un exemple. {grille.3}Les critères du fossile stratigraphique et une corrélation. "
         "{grille.4}Une transition. {grille.5}Demi-vie, fermeture, choix du chronomètre. {grille.6}Une isochrone chiffrée. {grille.7}Et l'exemple de Lucy.", {"rate": "+4%"}),
        "Chaque idée avec un exemple précis : un lieu, un chiffre, un mécanisme. C'est ce qui fait la note.",
        "{-grille}{-ex3c}",
    ], vis={
        "ex3": dict(type="exo", niveau="bac", titre="Les méthodes de datation du géologue", src="Question de synthèse (40 min)",
                    enonce=["Présenter les méthodes de datation utilisées par le géologue sur le terrain et en laboratoire.",
                            "Rédige un texte argumenté, appuyé sur des observations et des exemples précis."]),
        "pa3": dict(type="pause", t="Un plan au brouillon : le terrain, le laboratoire, la complémentarité. Des exemples précis, puis la rédaction."),
        "ex3c": dict(type="exo", mode="coin", niveau="bac", titre="Les méthodes de datation", questions=["Introduction", "Développement", "Conclusion"]),
        "intro": dict(type="liste", titre="Introduction", petit=True, items=[
            "Les objets géologiques gardent la trace d'événements passés",
            "Pour reconstituer leur histoire, il faut les dater",
            "Deux approches : ordonner sur le terrain, chiffrer au laboratoire"], x=540, y=150, w=700),
        "dev": dict(type="liste", titre="Développement", petit=True, items=[
            "I · Terrain : actualisme, superposition, continuité, recoupement (Provence), inclusion (olivine)",
            "Identité paléontologique : ammonites ou foraminifères (Bidart, Mexique)",
            "Transition : un ordre, pas un âge en années",
            "II · Laboratoire : demi-vie, fermeture, choix du chronomètre, isochrone (312 ± 14 Ma)",
            "III · Complémentarité : Lucy, entre 2,9 et 3,6 Ma"], marques=["I", "I", "→", "II", "III"], x=540, y=100, w=700),
        "con": dict(type="liste", titre="Conclusion", petit=True, items=[
            "Le terrain ordonne, le laboratoire chiffre",
            "Ensemble : l'histoire d'une région et l'échelle des temps"], x=540, y=180, w=700),
        "grille": dict(type="liste", titre="La grille · à cocher", petit=True, items=[
            "Deux approches annoncées", "Les principes, chacun avec un exemple", "Fossile stratigraphique et corrélation",
            "Une transition", "Demi-vie, fermeture, choix du chronomètre", "Une isochrone chiffrée", "Lucy : la complémentarité"],
                       marques=["✓"] * 7, x=540, y=80, w=700),
    }),

    # ================================================================ pour le bac
    dict(id="recap", chap="Ce qu'il faut savoir pour le bac", fond="aube", humeur="lumiere", beats=[
        "{carte}Récapitulons. Au centre, une question : quel âge a cette roche ? "
        "{carte.1}La chronologie relative et ses cinq principes : continuité, superposition, recoupement, inclusion, identité paléontologique. "
        "{carte.2}Avec la discordance et la lacune.",
        "{carte.3}Les fossiles stratigraphiques : trois critères, les foraminifères, et l'échelle des temps avec ses dates repères. "
        "{carte.4}Et la radiochronologie : demi-vie, fermeture du système, choix du chronomètre, isochrone.",
        "{-carte}{pieges}Quatre pièges à éviter. {pieges.1}Appliquer la superposition à une série retournée. Cherche les critères de polarité.",
        "{pieges.2}Croire que n'importe quel fossile date bien. Les milioles datent mal. "
        "{pieges.3}Dater une roche sédimentaire directement par la radiochronologie. On l'encadre.",
        "{pieges.4}Et choisir le carbone quatorze pour une roche de plusieurs millions d'années. Sa demi-vie est bien trop courte.",
        "{-pieges}{bac}Voici ce que tu dois savoir faire. À cocher.",
        ("{bac.1}Ordonner les événements d'une coupe avec les principes. {bac.2}Lire une discordance et la lacune qui va avec. "
         "{bac.3}Dire ce qui fait un bon fossile stratigraphique, et dater par un assemblage. {bac.4}Citer les dates repères.", {"rate": "+4%"}),
        "{bac.5}Choisir un chronomètre selon l'âge et la composition. {bac.6}Expliquer la fermeture du système. "
        "{bac.7}Calculer un âge avec une isochrone. {bac.8}Et montrer que les deux méthodes se complètent.",
        "Si tu sais faire ces huit choses, tu as tout le bagage du chapitre. "
        "Et maintenant ? Les questions du quiz, juste sous la vidéo.",
        "{-bac}",
        ("P", 2.5),
    ], vis={
        "carte": dict(type="carte", centre="QUEL ÂGE A CETTE ROCHE ?", branches=[
            dict(t="Chronologie relative", items=["superposition, continuité", "recoupement, inclusion", "identité paléontologique"]),
            dict(t="Discordance et lacune", items=["dépôt, déformation", "érosion, nouveau dépôt", "du temps sans roche"]),
            dict(t="Fossiles et échelle", items=["courte durée, extension, abondance", "foraminifères, ammonites", "4,55 Ga · 539 · 252 · 66 Ma"]),
            dict(t="Radiochronologie", items=["demi-vie, fils / père", "fermeture du système", "isochrone : t = ln(a + 1) / λ"])]),
        "pieges": dict(type="liste", titre="Quatre pièges", items=[
            "La superposition sur une série retournée", "Croire que tout fossile date bien (milioles)",
            "Dater directement une roche sédimentaire", "Le carbone 14 pour une roche de millions d'années"],
                       marques=["✗", "✗", "✗", "✗"], x=150, y=160, w=980),
        "bac": dict(type="liste", titre="Pour le bac · à cocher", petit=True, items=[
            "Ordonner les événements d'une coupe", "Lire une discordance et sa lacune", "Fossile stratigraphique, assemblage",
            "Les dates repères", "Choisir un chronomètre", "La fermeture du système", "Calculer un âge par une isochrone",
            "La complémentarité des deux méthodes"], marques=["✓"] * 8, x=170, y=100, w=940),
    }),
]

QUIZ = [
    dict(q="Que permet la chronologie relative ?",
         r=["Donner un âge chiffré à une roche grâce à ses isotopes radioactifs", "Mesurer la vitesse à laquelle une couche sédimentaire s'est déposée",
            "Ranger les événements géologiques les uns par rapport aux autres"], ok=2,
         ex="Elle ordonne dépôts, plis, failles et intrusions par l'observation des roches ; l'âge chiffré relève de la datation absolue.", voir="defs"),
    dict(q="Une couche recouvre une faille sans être décalée. Que peut-on en déduire ?",
         r=["La faille a joué après le dépôt de cette couche", "La faille a joué avant le dépôt de cette couche",
            "La faille et cette couche ont exactement le même âge"], ok=1,
         ex="La faille est plus récente que le dernier terrain qu'elle décale et plus ancienne que le premier qui la recouvre intact.", voir="enc"),
    dict(q="Dans un basalte, de gros cristaux d'olivine sont pris dans une matrice de microlithes. Lequel est le plus ancien ?",
         r=["Les microlithes de la matrice, qui entourent les cristaux", "Les cristaux d'olivine, inclus dans la matrice",
            "Les deux, car ils viennent du même magma refroidi"], ok=1,
         ex="Principe d'inclusion : l'olivine cristallise vers 1 200 °C, les microlithes vers 800 °C, donc plus tard.", voir="oli"),
    dict(q="À la carrière des Moines, des couches horizontales du Jurassique reposent sur des couches inclinées du Carbonifère. C'est…",
         r=["une discordance, qui correspond à une lacune", "une faille inverse, qui a retourné la série", "une inclusion, qui date la couche du dessus"], ok=0,
         ex="Deux séries non parallèles séparées par une surface d'érosion : plus de 100 Ma manquent entre elles.", voir="moi"),
    dict(q="Quels critères font un bon fossile stratigraphique ?",
         r=["Longue durée d'existence, petite aire de répartition, grande abondance", "Courte durée d'existence, petite aire de répartition, grande rareté",
            "Courte durée d'existence, grande extension géographique, grande abondance"], ok=2,
         ex="Courte durée : une période précise ; grande extension : des régions éloignées ; abondance : facile à trouver.", voir="crit"),
    dict(q="Le calcaire de Paris contient des milioles, des alvéolines et des nummulites. Comment le date-t-on ?",
         r=["Par l'espèce qui a vécu le plus longtemps des trois", "Par la radiochronologie de leurs coquilles minérales",
            "Par l'intervalle commun à leurs durées d'existence"], ok=2,
         ex="Les trois groupes n'ont coexisté qu'au Paléogène ; les alvéolines, de plus courte durée, datent mieux que les milioles.", voir="par"),
    dict(q="Pourquoi date-t-on un os récent par le carbone 14, et pas un granite ancien ?",
         r=["Sa demi-vie de 5 730 ans ne date que des objets de moins de 40 000 ans", "Sa demi-vie de 5 730 ans ne date que des roches magmatiques anciennes",
            "Sa demi-vie de 5 730 ans dépend de la température de la roche"], ok=0,
         ex="Le chronomètre se choisit selon l'âge supposé et la composition : un granite se date par K/Ar, Rb/Sr ou U/Pb.", voir="deuxc"),
    dict(q="Dans le granite de Carion, le zircon donne 532 Ma et le feldspath potassique 466 Ma. Pourquoi ?",
         r=["Chaque minéral se ferme à sa propre température", "Le feldspath a perdu son potassium à l'érosion",
            "Le zircon a été arraché à une roche plus ancienne"], ok=0,
         ex="L'âge mesuré est celui de la fermeture : le zircon enregistre le début du refroidissement, le feldspath sa fin.", voir="car"),
    dict(q="La couche de Lucy est entre un basalte de 3,6 Ma et des cendres de 2,9 Ma. Quel est son âge ?",
         r=["Plus de 3,6 millions d'années", "Entre 2,9 et 3,6 millions d'années", "Moins de 2,9 millions d'années"], ok=1,
         ex="Par superposition, elle s'est déposée après le basalte et avant les cendres, datés par K/Ar.", voir="luc"),
    dict(q="Pour une isochrone Rb/Sr de pente a = 0,0044385 (λ = 1,42 × 10⁻¹¹ an⁻¹), l'âge vaut environ…",
         r=["31 Ma", "312 Ma", "3 120 Ma"], ok=1,
         ex="t = ln(1,0044385) / 1,42 × 10⁻¹¹ ≈ 3,12 × 10⁸ ans : c'est le granite de Piégut-Pluviers.", voir="sol"),
]

CREDITS = [
    "Photos : iNaturalist, licence CC BY : Luke Padon (ammonite), zebedeugalinha (trilobite), Alex Sosnovshchenko (nummulites).",
    "Carte de situation : fond Natural Earth (domaine public). Animations, schémas et coupes : faits pour la vidéo ; "
    "les durées du schéma du calcaire de Paris et la courbe de refroidissement du granite de Carion sont schématiques.",
]
