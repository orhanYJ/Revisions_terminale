"""SVT, thème 1, partie B, chapitre B2 : « Les traces du passé mouvementé de la Terre » : la vidéo du chapitre.

Même chaîne que les vidéos du thème 1.A (outils/serie-philo/generer.py svt_chB2, verifier.py, chevauchements.py
svt-chB2, fermer.py). Moteur svt/serie/moteur.js ; illustrations propres au chapitre dans svt/serie/illu-svt-chB2.js
(b2_ages, b2_ecors, b2_moines, b2_racine, b2_serie). Pas de carte mentale en géologie.
Animations du site rejouées (svt/anim/) : dorsale, ophiolite, rifting, wilson, alpes, pangee, ocean-alpin.
Figures de la page rendues en images (svt/serie/img/chB2-lieux, -alpes, -pt, -afar, -blocs).
Contenu : la page t6 de svt/index.html (texte, figures, QCM, VOCAB B2, REDAC t6), rien au-delà. Vidéo destinée à
YouTube : aucune mention scolaire ni personnelle. Les deux premiers exercices sont construits pour la vidéo ; le troisième reprend
la question de synthèse « L'océan disparu des Alpes ».
Usage : SERIE_MOTEUR=muet python3 outils/serie-philo/generer.py svt_chB2 ; verifier.py svt_chB2 ;
chevauchements.py svt-chB2 ; fermer.py svt_chB2.
"""

SITE = "svt"
CODE = "svt-chB2"
NOTION = "Les traces du passé mouvementé de la Terre"
NUM = "B2"
TITRE = "Les traces du passé mouvementé de la Terre"
RYTHME = "vivant"
SUIVANT = "Fin de la partie B · géologie"
PRONONCIATION = {"Chenaillet": "Chenaïé", "Queyras": "Kéra", "Viso": "Vizo", "Erta": "Erta", "Ale": "Alé",
                 "Assal": "Assale", "Oisans": "Oizan", "Tadjourah": "Tadjoura", "Ghoubbet": "Goubette",
                 "Replatte": "Replate", "Coroniceras": "Coronicérasse", "multicostatum": "multicostatomme",
                 "ECORS": "Écorse", "Tuzo": "Touzo", "Wilson": "Ouilsonne", "Téthys": "Tétisse",
                 "Panthalassa": "Pantalassa", "jadéite": "jadé-ite", "Taillefer": "Tailleferre", "Moho": "Moho",
                 "Galice": "Galisse", "Gondwana": "Gondouana", "Laurasie": "Loraзie".replace("з", "z"),
                 "Apulie": "Apulie", "apulienne": "apulienne", "Rousses": "Rousses", "Digne": "Digne",
                 "pillow-lavas": "pilo-lava", "HP-BT": "hache pé bé té", "dolérite": "dolérite", "Afar": "Afar"}

A = dict(x=40, y=72, h=624)            # animation du site, à gauche
PT = dict(petit=True, x=680, y=110, w=560)   # colonne de résumé à droite d'une animation

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="roche", humeur="mystere", carton=False, beats=[
        "{q0}Une question pour commencer.",
        ("Comment des roches peuvent-elles garder la mémoire de montagnes rasées et d'océans disparus ?", {"rate": "-6%"}),
        ("P", 0.8),
        "Au sommet des Alpes, à plus de deux mille mètres, on marche sur un ancien fond de mer. "
        "Dans les Ardennes, sous des collines de quelques centaines de mètres, dort une chaîne de montagnes entière. "
        "Et en Afrique de l'Est, un continent est en train de se déchirer, sous nos yeux.",
        "{-q0}{plan}Voici le chemin. {plan.1}D'abord, le problème : pourquoi chercher cette histoire sur les continents ?",
        "{plan.2}Puis les traces d'anciennes chaînes de montagnes : failles, roches métamorphiques, granites, racine. "
        "{plan.3}Ensuite, les traces d'océans disparus : ophiolites, métamorphisme, trajet pression-température.",
        "{plan.4}Puis les traces de la naissance des océans : rifts, Afar, marges passives. "
        "{plan.5}Et pour finir, le cycle de Wilson, l'histoire des Alpes, deux exercices et l'essentiel pour le bac.",
        "{-plan}{titre}",
        ("P", 3.4),
    ], vis={
        "q0": dict(type="question", t="Comment des roches gardent-elles la mémoire de montagnes et d'océans disparus ?"),
        "plan": dict(type="liste", titre="Le chemin", items=[
            "Le problème : des océans jeunes, des continents très vieux",
            "Les traces d'anciennes chaînes de montagnes",
            "Les traces d'océans disparus : ophiolites et métamorphisme",
            "Les traces de la fragmentation des continents",
            "Le cycle de Wilson, les Alpes, deux exercices, le bilan"], x=170, y=130, w=940),
        "titre": dict(type="titre", sur="SVT · Thème 1.B · Chapitre B2", t="Les traces du passé mouvementé de la Terre",
                      sous="Tout le chapitre, de zéro au bac"),
    }),

    # ================================================================ A. le problème
    dict(id="probleme", chap="Le problème : des océans jeunes, des continents vieux", fond="roche", humeur="lumiere",
         retenir="La croûte océanique a moins de 200 Ma : elle est détruite par subduction. La croûte continentale garde des roches de plus de 4 milliards d'années : les continents gardent la mémoire de la Terre.",
         beats=[
        "{ages}La Terre a environ quatre milliards cinq cent cinquante millions d'années. "
        "Et sa surface porte deux types de croûte, très différents par leur âge.",
        "{ages.1}La croûte océanique, sauf exception, n'a pas plus de cent quatre-vingts à cent quatre-vingt-dix millions d'années. "
        "Une broutille, à l'échelle de la Terre ! Pourquoi si jeune ? Parce qu'elle est fabriquée aux dorsales, puis détruite par subduction. Elle se renouvelle sans cesse.",
        "{ages.2}La croûte continentale, elle, porte des roches de tous les âges. Des plus récentes, jusqu'à plus de quatre milliards d'années, dans les vieux cœurs des continents, les cratons. "
        "Elle n'est presque pas détruite : trop légère pour plonger.",
        "{ages.3}Pense à un tableau noir qu'on efface tous les jours, à côté d'un vieux carnet qu'on ne jette jamais. "
        "Le fond des océans, c'est le tableau : tout ce qui y est écrit finit par disparaître dans une fosse de subduction. "
        "Les continents, c'est le carnet : les pages s'accumulent, s'abîment, se froissent, mais restent. "
        "Conséquence : les continents gardent la mémoire de l'histoire de la Terre. Les océans, eux, la perdent.",
        ("P", 0.6),
        "{-ages}{trois}Alors on cherche sur les continents. Et on y trouve trois sortes de traces. "
        "{trois.1}Les traces d'anciennes chaînes de montagnes. {trois.2}Les traces d'océans disparus. "
        "{trois.3}Et les traces de l'ouverture d'océans, quand un continent se fragmente.",
        "Ce sont les trois grandes parties de cette vidéo.",
        "{-trois}{lieux}Et voici nos terrains d'enquête. Au nord, la carrière des Moines, dans le Pas-de-Calais, et les Ardennes. "
        "Les vieux massifs de la chaîne hercynienne : le Massif armoricain, le Massif central, les Vosges.",
        "Sur les côtes, deux marges passives : la Galice, au nord-ouest de l'Espagne, et le golfe du Lion. "
        "Et dans le cadre, à l'est, les Alpes. Elles vont nous occuper longtemps.",
        "{-lieux}",
    ], vis={
        "ages": dict(type="illu", nom="b2_ages", x=90, y=110, w=1100, h=480),
        "trois": dict(type="liste", titre="Trois sortes de traces sur les continents", items=[
            "D'anciennes chaînes de montagnes", "Des océans disparus", "L'ouverture d'océans : la fragmentation d'un continent"],
                      x=150, y=190, w=980),
        "lieux": dict(type="tableau", img="chB2-lieux", de=[1.0, .5, .5], a=[1.12, .5, .5],
                      legende="Les lieux du chapitre · carte faite pour la vidéo, fond Natural Earth"),
    }),

    # ================================================================ B1. les cycles orogéniques
    dict(id="cycles", chap="Les cycles orogéniques", fond="roche", humeur="calme",
         retenir="Cycle orogénique : de la formation d'une chaîne (orogenèse) à son aplanissement par l'érosion. Le cycle hercynien est achevé ; le cycle alpin ne l'est pas.",
         beats=[
        "{def_oro}Trois mots pour commencer. {def_oro.1}L'orogenèse : l'ensemble des processus, subduction puis collision, qui aboutissent à la formation d'une chaîne de montagnes.",
        "{-def_oro}{def_cyc}{def_cyc.1}Le cycle orogénique : la succession d'événements qui va de la formation d'une chaîne jusqu'à sa destruction par l'érosion. "
        "Sa pénéplanation, autrement dit, son aplanissement.",
        "{-def_cyc}{def_cein}{def_cein.1}Et la ceinture orogénique : une zone continentale où des chaînes, souvent alignées, se sont formées.",
        "{-def_cein}{an_w1}{pts_w1}Regarde un cycle se dérouler. {an_w1.1}{pts_w1.1}La plupart des chaînes naissent en contexte de convergence. "
        "D'abord une subduction : la lithosphère océanique plonge, l'océan se referme. Des volcans s'alignent sur la marge.",
        "{an_w1.2}{pts_w1.2}Puis une collision entre deux continents. La croûte se plisse, chevauche, s'épaissit. "
        "Un relief en haut, une racine en bas. Et des lambeaux d'océan restent coincés dans la suture.",
        "{an_w1.3}{pts_w1.3}Enfin, l'érosion attaque. Elle enlève plusieurs kilomètres de roches. "
        "Et des roches formées en profondeur pendant l'orogenèse arrivent à l'affleurement : "
        "des roches plutoniques, les granitoïdes, et des roches métamorphiques, gneiss et migmatites.",
        "Retiens bien cette idée. Dans une chaîne rasée, on voit en surface ce qui était caché sous la montagne.",
        "{-an_w1}{-pts_w1}{deux}Deux exemples, deux états. "
        "{deux.g}Le cycle hercynien, aussi appelé varisque, du Dévonien au Permien. Il a formé une chaîne qui traversait l'Europe. "
        "Il est terminé : la chaîne est aplanie. Il en reste des massifs anciens, le Massif central, le Massif armoricain, les Vosges, les Ardennes.",
        "{deux.d}Le cycle alpin, lui, n'est pas achevé. Les Alpes sont encore en relief. Pas de pénéplanation.",
        "{-deux}{monde}Et sur une carte géologique du monde ? Les roches magmatiques et métamorphiques qui affleurent dessinent ces anciennes ceintures, d'âges très variés. "
        "{monde.1}Les continents portent les traces d'une succession de cycles orogéniques, tout au long de l'histoire de la Terre.",
        "{-monde}",
    ], vis={
        "def_oro": dict(type="def", terme="Orogenèse", cles=["subduction", "collision", "chaîne"],
                        t="Ensemble des processus, subduction puis collision, qui aboutissent à la formation d'une chaîne de montagnes.", x=170, y=200, w=940),
        "def_cyc": dict(type="def", terme="Cycle orogénique", cles=["formation", "destruction", "érosion"],
                        t="Succession d'événements qui va de la formation d'une chaîne de montagnes jusqu'à sa destruction par l'érosion.",
                        etape="Sa pénéplanation : son aplanissement.", x=170, y=190, w=940),
        "def_cein": dict(type="def", terme="Ceinture orogénique", cles=["continentale", "alignées"],
                         t="Zone continentale où des chaînes de montagnes, souvent alignées, se sont formées.", x=170, y=210, w=940),
        "an_w1": dict(type="anim", nom="wilson", seg=[[56, 74], [74, 86], [86, 98]], vit=1.3, **A),
        "pts_w1": dict(type="liste", titre="Un cycle orogénique", items=[
            "Convergence : une subduction referme l'océan",
            "Collision : plis, chevauchements, relief et racine",
            "Érosion : granites et roches métamorphiques à l'affleurement"], **PT),
        "deux": dict(type="cols", g="Cycle hercynien (varisque)", gq="du Dévonien au Permien ; achevé : chaîne aplanie, massifs anciens",
                     d="Cycle alpin", dq="pas achevé : les Alpes sont encore en relief", vs="≠"),
        "monde": dict(type="note", titre="À l'échelle du monde", cles=["ceintures", "succession"],
                      t="Les roches magmatiques et métamorphiques qui affleurent dessinent d'anciennes ceintures orogéniques d'âges très variés.",
                      etape="Les continents gardent la trace d'une succession de cycles orogéniques.", x=170, y=190, w=940),
    }),

    # ================================================================ B2. indices tectoniques
    dict(id="tectonique", chap="Les indices tectoniques : Ardennes et carrière des Moines", fond="roche", humeur="tension",
         retenir="Indices tectoniques d'une chaîne : plis, failles inverses, chevauchements. Ardennes : des terrains du Dévonien chevauchent le Carbonifère (faille du Midi). Carrière des Moines : Jurassique horizontal sur Carbonifère incliné.",
         beats=[
        "{ind}Comment reconnaître une chaîne, même rasée ? Premier type d'indices : les indices tectoniques. "
        "{ind.1}Des plis. {ind.2}Des failles inverses. {ind.3}Et des chevauchements.",
        "Pourquoi ? Une chaîne de collision raccourcit et empile les terrains. "
        "Des failles inverses font chevaucher des terrains anciens sur des terrains plus récents. Les vieux passent au-dessus des jeunes.",
        "Une précaution, pour ne jamais te tromper de faille. {-ind}{fail}{fail.g}Une faille inverse raccourcit : le compartiment situé au-dessus du plan de faille monte. "
        "C'est la faille des chaînes de montagnes, en convergence.",
        "{fail.d}Une faille normale, au contraire, étire : le compartiment au-dessus du plan descend. C'est la faille des rifts, en divergence. "
        "On la retrouvera dans la troisième partie.",
        "{-fail}{ecors}Premier exemple : les Ardennes. Le massif n'a que quatre cent soixante mètres d'altitude moyenne. Rien de spectaculaire.",
        "Mais en profondeur, un profil sismique, le profil ECORS, révèle tout autre chose. "
        "{ecors.1}Un empilement de failles inverses. La plus connue, c'est la faille du Midi.",
        "{ecors.2}Le long de ces failles, des terrains du Dévonien chevauchent ceux du Carbonifère. Les plus anciens par-dessus les plus récents.",
        "{ecors.3}Ce sont les restes de la chaîne hercynienne. Une chaîne aujourd'hui aplanie : on n'en voit plus que la partie profonde.",
        ("P", 0.6),
        "{-ecors}{moines}Deuxième exemple : la carrière des Moines, dans le Pas-de-Calais. On y voit deux ensembles de couches qui ne se ressemblent pas du tout. "
        "Comment les expliquer ? Reconstituons l'histoire.",
        "{moines.1}D'abord, au Carbonifère inférieur, des couches se déposent à plat, comme tous les sédiments.",
        "{moines.2}Puis l'orogenèse hercynienne les déforme. Elles sont plissées, inclinées.",
        "{moines.3}Ensuite, l'érosion rabote le relief. Les couches inclinées sont tranchées net.",
        "{moines.4}Enfin, la mer jurassique revient et dépose ses sédiments par-dessus, à l'horizontale.",
        "Résultat : du Jurassique horizontal, posé sur du Carbonifère incliné. "
        "Entre les deux, une surface d'érosion. Elle prouve qu'une chaîne a existé, puis qu'elle a été rasée, avant le Jurassique.",
        "{-moines}",
    ], vis={
        "ind": dict(type="liste", titre="Les indices tectoniques", items=["Des plis", "Des failles inverses", "Des chevauchements"],
                    cles=["raccourcit", "empile"], x=150, y=190, w=980),
        "fail": dict(type="cols", g="Faille inverse", gq="raccourcissement : le compartiment au-dessus du plan monte ; chaînes, convergence",
                     d="Faille normale", dq="étirement : le compartiment au-dessus du plan descend ; rifts, divergence", vs="≠"),
        "ecors": dict(type="illu", nom="b2_ecors", x=90, y=110, w=1100, h=520),
        "moines": dict(type="illu", nom="b2_moines", x=90, y=110, w=1100, h=520),
    }),

    # ================================================================ B3. métamorphisme, racine, anatexie
    dict(id="racine", chap="Métamorphisme, racine crustale et granites", fond="roche", humeur="mystere",
         retenir="Sous une chaîne de collision, la croûte épaissie forme une racine (Moho vers 50 km sous les Alpes). Vers 650 à 700 °C avec de l'eau, elle fond en partie : c'est l'anatexie, qui donne migmatites et granites.",
         beats=[
        "{def_meta}Deuxième type d'indices : les indices pétrographiques. Le métamorphisme, et les granites.",
        "{def_meta.1}Une roche métamorphique se forme quand la pression et la température changent fortement, sans fusion. "
        "La roche reste solide, mais de nouveaux minéraux apparaissent.",
        "Dans une chaîne, deux choses provoquent ce métamorphisme. L'enfouissement des roches pendant la subduction. "
        "Puis l'épaississement de la croûte continentale pendant la collision. On y trouve alors des gneiss, et des migmatites.",
        "{-def_meta}{rac}Et justement, cet épaississement. {rac.1}La croûte continentale a une épaisseur moyenne d'environ trente kilomètres.",
        "{rac.2}Sous une chaîne de collision, elle est bien plus épaisse. Sous les Alpes, les profils sismiques placent le Moho, la limite entre la croûte et le manteau, vers cinquante kilomètres de profondeur.",
        "Le relief n'est que la partie haute de cette croûte épaissie. La partie qui s'enfonce dans le manteau, c'est la racine crustale. "
        "Un peu comme un iceberg : la plus grosse partie est cachée dessous.",
        "{rac.3}Et une chaîne ancienne, aplanie ? Elle a perdu son relief, et l'essentiel de sa racine. "
        "Sous le Massif central, la croûte n'a plus qu'une épaisseur proche de la normale.",
        ("P", 0.6),
        "{-rac}{tab_mig}Que se passe-t-il au fond de cette croûte épaissie ? Enfouies, les roches se réchauffent. "
        "Vers six cent cinquante à sept cents degrés, en présence d'eau, elles commencent à fondre en partie. C'est l'{!anatexie}anatexie.",
        "Elle donne des migmatites. Des roches qui mêlent des parties claires, issues du liquide, et des parties sombres, restées solides. "
        "Une roche à moitié fondue, en quelque sorte.",
        "{-tab_mig}{ana}Et ensuite ? {ana.1}Le liquide, moins dense, monte. {ana.2}Il cristallise plus haut, en granite.",
        "{ana.3}Une grande partie des granites hercyniens du Massif central est née ainsi, à la fin de l'orogenèse, vers trois cents millions d'années. "
        "C'est l'âge des granites du Limousin, datés par la méthode rubidium-strontium.",
        "{ana.4}Autre exemple : le massif du Mont-Blanc. Du granite, des roches métamorphiques, gneiss et migmatites, entourés de roches sédimentaires plissées.",
        "{-ana}{an_mol}{pts_mol}Troisième type d'indices, enfin : les indices sédimentaires. {an_mol.1}{pts_mol.1}Une chaîne en relief est érodée. "
        "Ses débris s'accumulent dans des bassins, à ses pieds.",
        "{pts_mol.2}Les Alpes sont bordées, au nord et au sud, de bassins péri-alpins. Ils sont remplis de roches détritiques, issues de leur propre érosion. La chaîne se démolit elle-même.",
        "{-an_mol}{-pts_mol}{bil_ch}Faisons le bilan. Une ancienne chaîne se reconnaît à ses déformations : {bil_ch.1}plis, failles inverses, chevauchements. "
        "{bil_ch.2}À ses roches métamorphiques et granitiques. {bil_ch.3}À sa racine, ou à ce qu'il en reste. "
        "{bil_ch.4}Et aux sédiments issus de son érosion.",
        "{-bil_ch}",
    ], vis={
        "def_meta": dict(type="def", terme="Métamorphisme", cles=["pression", "température", "solide"],
                         t="Transformation d'une roche à l'état solide, sous l'effet de changements de pression et de température, avec apparition de nouveaux minéraux.",
                         etape="Dans une chaîne : enfouissement (subduction), épaississement (collision) : gneiss, migmatites.", x=170, y=180, w=940),
        "rac": dict(type="illu", nom="b2_racine", x=90, y=100, w=1100, h=540),
        "tab_mig": dict(type="tableau", img="chB2-migmatite", de=[1.0, .5, .5], a=[1.2, .5, .45],
                        legende="Une migmatite · Siim Sepp, Wikimedia Commons, CC BY-SA 3.0"),
        "ana": dict(type="liste", titre="L'anatexie, et après", items=[
            "Le liquide, moins dense, monte",
            "Il cristallise plus haut en granite",
            "Granites hercyniens du Massif central (Limousin), vers 300 Ma",
            "Le Mont-Blanc : granite, gneiss, migmatites"], x=150, y=170, w=980),
        "an_mol": dict(type="anim", nom="alpes", seg=[[120, 134]], vit=1.1, **A),
        "pts_mol": dict(type="liste", titre="Les indices sédimentaires", items=[
            "Une chaîne en relief est érodée : ses débris s'accumulent à ses pieds",
            "Les bassins péri-alpins, remplis de roches détritiques"], **PT),
        "bil_ch": dict(type="liste", titre="Reconnaître une ancienne chaîne", items=[
            "Indices tectoniques : plis, failles inverses, chevauchements",
            "Indices pétrographiques : roches métamorphiques, granites",
            "Une racine crustale, ou ce qu'il en reste",
            "Indices sédimentaires : les débris de son érosion"], x=150, y=170, w=980),
    }),

    # ================================================================ C1. l'histoire des Alpes en quatre étapes
    dict(id="alpes4", chap="L'histoire des Alpes en quatre étapes", fond="roche", humeur="lumiere",
         retenir="Les Alpes : Pangée vers 245 Ma ; ouverture de l'océan alpin vers 180 Ma ; subduction vers 80 Ma ; collision vers 30 Ma.",
         beats=[
        "{an_oa}{pts_oa}Deuxième grande partie : les traces d'océans disparus. Et le meilleur terrain pour ça, ce sont les Alpes. "
        "Voici leur histoire, vue de haut, en quatre étapes.",
        "{an_oa.1}{pts_oa.1}Vers deux cent quarante-cinq millions d'années, tous les continents sont réunis dans la Pangée. "
        "L'Europe et la plaque apulienne, sous l'Italie et l'Adriatique d'aujourd'hui, sont collées. Pas d'océan.",
        "{an_oa.2}L'Afrique commence à s'écarter de l'Europe. La lithosphère s'étire, un rift amincit la croûte et la découpe en blocs basculés.",
        "{an_oa.3}{pts_oa.2}Vers cent quatre-vingts millions d'années, la croûte se rompt. Un océan s'ouvre entre la plaque européenne et la plaque apulienne : l'océan alpin. "
        "Des blocs basculés se forment sur ses bords, et sa dorsale produit de la croûte océanique.",
        "{an_oa.4}L'océan s'élargit, jusqu'à quelques centaines de kilomètres. Sa dorsale fabrique gabbros, basaltes et serpentinites : les roches des futures ophiolites.",
        "{an_oa.5}{pts_oa.3}Vers quatre-vingts millions d'années, les plaques convergent. La lithosphère océanique entre en subduction sous la plaque apulienne. "
        "L'océan alpin commence à se refermer.",
        "{an_oa.6}Il rétrécit, jusqu'à disparaître. Presque tout a plongé dans le manteau. Presque tout… mais pas tout.",
        "{an_oa.7}{pts_oa.4}Vers trente millions d'années, les deux continents entrent en collision. La chaîne des Alpes se forme, le long de la suture.",
        "{an_oa.8}Et cette chaîne garde des traces de l'océan disparu. Ce sont elles que nous allons chercher.",
        "{-an_oa}{-pts_oa}{carte_alpes}Voici le terrain, dans les Alpes occidentales. Les ophiolites du Chenaillet, près de Briançon, du Queyras, et du mont Viso, en Italie. "
        "Les blocs basculés de l'Oisans : La Mure, le Taillefer, les Grandes Rousses. Le massif du Mont-Blanc. Et plus au sud, Digne-les-Bains.",
        "Garde cette carte en tête : on va visiter chacun de ces lieux.",
        "{-carte_alpes}",
    ], vis={
        "an_oa": dict(type="anim", nom="ocean-alpin", seg=[[0, 12], [12, 26], [26, 42], [42, 56], [56, 72], [72, 88], [88, 104], [104, 118]], vit=1.5, **A),
        "pts_oa": dict(type="liste", titre="Les Alpes en quatre étapes", items=[
            "Vers 245 Ma : la Pangée, un seul continent",
            "Vers 180 Ma : l'océan alpin s'ouvre",
            "Vers 80 Ma : subduction sous la plaque apulienne",
            "Vers 30 Ma : collision, la chaîne se forme"], **PT),
        "carte_alpes": dict(type="tableau", img="chB2-alpes", de=[1.0, .5, .5], a=[1.15, .55, .5],
                            legende="Les Alpes occidentales · carte faite pour la vidéo, fond Natural Earth"),
    }),

    # ================================================================ C2. la lithosphère océanique naît à la dorsale
    dict(id="dorsale", chap="Rappel : la lithosphère océanique naît à la dorsale", fond="cellule", humeur="calme",
         retenir="À la dorsale, la péridotite fond en partie (10 à 15 %) par décompression. Même magma, deux roches : gabbro (refroidi lentement, grenu) et basalte (refroidi brutalement, en coussins).",
         beats=[
        "{an_d1}{pts_d1}Pour reconnaître un morceau d'océan dans une montagne, il faut d'abord savoir de quoi est fait un océan. Petit rappel.",
        "{an_d1.1}{pts_d1.1}Sous la dorsale, le manteau asthénosphérique, chaud, remonte. Une péridotite qui monte garde presque toute sa chaleur. "
        "Mais la pression baisse. Sa température finit par dépasser celle de son solidus : elle commence à fondre. C'est la fusion par décompression.",
        "{an_d1.2}{pts_d1.2}Une fusion partielle : environ dix à quinze pour cent de la péridotite, seulement. "
        "Des gouttes de liquide se rejoignent, montent, et s'accumulent dans une chambre magmatique. Un magma de composition basaltique.",
        "{an_d1.3}{pts_d1.3}Dans la chambre, en profondeur, le magma refroidit lentement. Les cristaux ont le temps de grandir : "
        "c'est le gabbro, à texture grenue, fait de plagioclase et de pyroxène.",
        "{an_d1.4}Le magma qui sort sur le fond de la mer, lui, refroidit brutalement au contact de l'eau. Il forme des boules : les coussins, ou pillow-lavas. "
        "C'est le basalte : de petits cristaux, les microlites, dans du verre.",
        "{pts_d1.4}Même magma, deux roches. Seule la vitesse de refroidissement change.",
        "{an_d1.5}{pts_d1.5}Voici la lithosphère océanique. De haut en bas : des sédiments, puis les basaltes en coussins et les gabbros, qui forment la croûte océanique. "
        "Dessous, le manteau lithosphérique, fait de péridotite : olivine et pyroxènes.",
        "{an_d1.6}En s'éloignant de la dorsale, elle refroidit. Sa base descend : elle s'épaissit, et devient plus dense. "
        "Et en refroidissant, elle se fracture. Retiens ce détail : il ouvre la porte à l'eau de mer.",
        "{-an_d1}{-pts_d1}",
    ], vis={
        "an_d1": dict(type="anim", nom="dorsale", seg=[[0, 12], [12, 24], [24, 32], [32, 41.5], [41.5, 50], [50, 61]], vit=1.3, **A),
        "pts_d1": dict(type="liste", titre="La lithosphère océanique", items=[
            "Fusion par décompression de la péridotite",
            "Fusion partielle, 10 à 15 % : magma basaltique",
            "Refroidi lentement en profondeur : gabbro grenu",
            "Refroidi brutalement dans l'eau : basalte en coussins",
            "Sédiments, basalte, gabbro, puis péridotite"], **PT),
    }),

    # ================================================================ C3. le métamorphisme hydrothermal
    dict(id="hydro", chap="Le métamorphisme hydrothermal", fond="cellule", humeur="mystere",
         retenir="Près de la dorsale, l'eau de mer hydrate la croûte : hornblende (amphibolite), puis chlorite et actinote (schistes verts). Sous 400 °C environ, la péridotite devient serpentinite.",
         beats=[
        "{an_d2}{pts_d2}{an_d2.1}{pts_d2.1}L'eau de mer s'infiltre par les failles. Elle descend, se réchauffe en profondeur, puis remonte et ressort, parfois par des cheminées noires, les fumeurs. "
        "En chemin, elle réagit avec les roches restées solides. C'est le métamorphisme hydrothermal.",
        "{an_d2.2}{pts_d2.2}Près de la dorsale, la croûte est encore chaude, et la pression faible. Dans le gabbro, les pyroxènes se transforment en amphibole : la hornblende. "
        "C'est le faciès amphibolite.",
        "{an_d2.3}{pts_d2.3}La croûte s'éloigne, et refroidit encore. De nouveaux minéraux apparaissent : la chlorite et l'actinote. "
        "C'est le faciès des schistes verts. Ces minéraux contiennent de l'eau : la croûte s'hydrate.",
        "{an_d2.4}{pts_d2.4}Et quand l'eau atteint le manteau, là où la température est inférieure à quatre cents degrés environ ? "
        "Elle transforme l'olivine et les pyroxènes de la péridotite en serpentine, un minéral hydraté. La roche devient une péridotite serpentinisée, ou serpentinite.",
        "{an_d2.5}{pts_d2.5}Bilan : en vieillissant, la lithosphère océanique est devenue plus froide, plus épaisse, plus dense. Et hydratée. "
        "Ce sont ces roches qu'on retrouvera dans les montagnes.",
        "{-an_d2}{-pts_d2}{reac1}Deux réactions à savoir écrire. {reac1.1}Première : plagioclase plus pyroxène plus eau donne hornblende.",
        "{reac1.2}Deuxième : plagioclase plus hornblende plus eau donne chlorite plus actinote.",
        "{reac1.3}Regarde où est l'eau : à gauche de la flèche, dans les deux cas. Les réactions consomment de l'eau. C'est une hydratation.",
        "{-reac1}{def_hyd}{def_hyd.1}D'où la définition. Le métamorphisme hydrothermal, c'est la transformation des roches de la lithosphère océanique par l'eau de mer réchauffée, près de la dorsale. "
        "Il hydrate la croûte, et le manteau.",
        "{-def_hyd}",
    ], vis={
        "an_d2": dict(type="anim", nom="dorsale", seg=[[61, 71], [71, 83], [83, 95.5], [95.5, 106.5], [106.5, 124]], vit=1.3, **A),
        "pts_d2": dict(type="liste", titre="L'eau de mer transforme la lithosphère", items=[
            "L'eau circule par les failles : métamorphisme hydrothermal",
            "Chaud, basse pression : hornblende (amphibolite)",
            "Plus froid : chlorite et actinote (schistes verts)",
            "Sous 400 °C environ : serpentine dans le manteau",
            "Plus froide, plus épaisse, plus dense, hydratée"], **PT),
        "reac1": dict(type="formule", titre="Les réactions de l'hydratation", lignes=[
            dict(f="plagioclase + pyroxène + eau → hornblende", taille=36),
            dict(f="plagioclase + hornblende + eau → chlorite + actinote", taille=34),
            dict(f="l'eau est consommée : la croûte s'hydrate", cadre=True, taille=34)]),
        "def_hyd": dict(type="def", terme="Métamorphisme hydrothermal", cles=["eau", "dorsale", "hydrate"],
                        t="Transformation des roches de la lithosphère océanique par l'eau de mer réchauffée, près de la dorsale.",
                        etape="Il hydrate la croûte (hornblende, chlorite, actinote) et le manteau (serpentine).", x=170, y=190, w=940),
    }),

    # ================================================================ C4. les ophiolites : le Chenaillet
    dict(id="chenaillet", chap="Les ophiolites : le Chenaillet", fond="roche", humeur="lumiere",
         retenir="Ophiolite : portion de lithosphère océanique retrouvée sur un continent. Au Chenaillet : péridotites serpentinisées, gabbros, basaltes en coussins, et des radiolarites à côté.",
         beats=[
        "{def_oph}Maintenant, la question clé : peut-on trouver un morceau de ce fond océanique sur un continent ? Oui. Ça s'appelle une ophiolite.",
        "{def_oph.1}Une ophiolite, c'est une portion de lithosphère océanique retrouvée sur un continent.",
        "{-def_oph}{serie}Une série ophiolitique complète superpose, de bas en haut : {serie.1}des péridotites, souvent serpentinisées, {serie.2}des gabbros, "
        "{serie.3}des basaltes en coussins, {serie.4}puis des sédiments océaniques.",
        "Exactement la lithosphère que l'on vient de construire à la dorsale. Avec ses transformations par l'eau de mer.",
        "{-serie}{tab_chen}L'exemple roi : le massif du Chenaillet, dans les Hautes-Alpes, près de Briançon. Il culmine à plus de deux mille six cents mètres.",
        "Sur quelques dizaines de kilomètres carrés, on y trouve, superposées, des péridotites serpentinisées, des gabbros traversés de filons de dolérite, et des basaltes en coussins.",
        "{-tab_chen}{tab_cous}Regarde ces boules. Ce sont des basaltes en coussins. Ils sont comparables aux basaltes des dorsales actuelles. "
        "Une lave refroidie brutalement sous l'eau, aujourd'hui à plus de deux mille mètres d'altitude !",
        "{-tab_cous}{tab_rad}À côté, au col de la Replatte, d'autres roches : des radiolarites. "
        "Des roches sédimentaires faites de squelettes de radiolaires, des protozoaires planctoniques marins.",
        "Le Chenaillet, c'est donc un morceau de plancher océanique, avec ses sédiments. Aujourd'hui en altitude.",
        "{-tab_rad}{digne}Autre indice d'un ancien domaine marin : des fossiles. {digne.1}Les roches sédimentaires des Alpes contiennent des fossiles d'organismes marins, comme les ammonites. "
        "Elles sont apparues vers trois cent quatre-vingt-dix millions d'années, et ont disparu à la fin du Crétacé.",
        "{digne.2}À Digne-les-Bains, dans les Alpes-de-Haute-Provence, une dalle porte plus de mille cinq cents coquilles fossiles, d'environ deux cents millions d'années. "
        "La plupart sont de l'espèce Coroniceras multicostatum.",
        "{-digne}",
    ], vis={
        "def_oph": dict(type="def", terme="Ophiolite", cles=["lithosphère", "océanique", "continent"],
                        t="Portion de lithosphère océanique retrouvée sur un continent.", x=170, y=220, w=940),
        "serie": dict(type="illu", nom="b2_serie", x=240, y=90, w=800, h=580),
        "tab_chen": dict(type="tableau", img="chB2-chenaillet", de=[1.0, .5, .5], a=[1.2, .45, .45],
                         legende="Le Chenaillet, face ouest · Pampuco, Wikimedia Commons, CC BY-SA 4.0"),
        "tab_cous": dict(type="tableau", img="chB2-coussins", de=[1.0, .5, .5], a=[1.25, .5, .45],
                         legende="Basaltes en coussins de l'ophiolite du Chenaillet · Lionel Duchoiselle, Wikimedia Commons, CC BY-SA 3.0"),
        "tab_rad": dict(type="tableau", img="chB2-radiolarite", de=[1.0, .5, .5], a=[1.2, .5, .5],
                        legende="Radiolarites · Pelex, Wikimedia Commons, CC BY 3.0"),
        "digne": dict(type="liste", titre="Des fossiles marins dans les Alpes", items=[
            "Les ammonites : apparues vers 390 Ma, disparues à la fin du Crétacé",
            "Digne-les-Bains : plus de 1 500 coquilles d'environ 200 Ma (Coroniceras multicostatum)"],
                      x=150, y=200, w=980),
    }),

    # ================================================================ C5. obduction, exhumation, suture
    dict(id="suture", chap="Obduction, exhumation et suture", fond="roche", humeur="tension",
         retenir="Les ophiolites arrivent sur le continent par obduction (charriées sans plonger) ou par exhumation (remontées après la subduction). Alignées, elles marquent la suture d'un océan refermé.",
         beats=[
        "{q_conv}Mais attends. Lors de la convergence, la plus grande partie de la lithosphère océanique disparaît en subduction. "
        "Alors comment des lambeaux peuvent-ils se retrouver sur le continent ? Deux chemins.",
        "{-q_conv}{conv}{conv.g}Par obduction : une portion de lithosphère océanique est charriée sur la croûte continentale, au lieu de plonger dessous.",
        "{conv.d}Par exhumation : des roches d'abord entraînées en profondeur dans la subduction remontent ensuite à la surface. "
        "Par le jeu des chevauchements de la collision, et de l'érosion.",
        "{-conv}{an_o3}{pts_o3}{an_o3.1}{pts_o3.1}Regarde les deux à l'œuvre. L'océan se referme, deux continents se rencontrent. "
        "Ici, un morceau de lithosphère océanique est charrié sur le continent, sans plonger. Ses roches restent peu transformées.",
        "{pts_o3.2}Là, une éclogite, descendue très profond, remonte. Elle est exhumée.",
        "{an_o3.2}{pts_o3.3}Là où l'océan a disparu, une ligne d'ophiolites marque la jonction entre les deux continents. "
        "C'est la suture. Et la croûte raccourcie s'épaissit : une chaîne en haut, une racine en bas, avec le Moho vers cinquante kilomètres.",
        "{an_o3.3}{pts_o3.4}Ophiolites, sédiments marins, roches de haute pression : trois indices réunis. Un océan disparu.",
        "{-an_o3}{-pts_o3}{def_sut}{def_sut.1}Retiens la définition. La suture, c'est la zone de jonction entre deux plaques continentales entrées en collision. "
        "Elle est marquée par des ophiolites. C'est la trace d'un océan refermé.",
        "{-def_sut}{carte_sut}Et dans les Alpes ? Sur la carte des Alpes occidentales, les ophiolites du Chenaillet, du Queyras et du mont Viso dessinent une bande.",
        "Cette bande marque la suture entre la plaque européenne et la plaque africaine, ici la plaque apulienne. "
        "Conclusion : la formation de la chaîne alpine est associée à la fermeture d'un domaine océanique.",
        "{-carte_sut}",
    ], vis={
        "q_conv": dict(type="question", t="Comment des lambeaux d'océan se retrouvent-ils sur un continent ?"),
        "conv": dict(type="cols", g="Obduction", gq="lithosphère océanique charriée sur le continent, sans plonger",
                     d="Exhumation", dq="roches enfouies en subduction, remontées par chevauchements et érosion", vs="ou"),
        "an_o3": dict(type="anim", nom="ophiolite", seg=[[62, 78], [78, 90], [90, 100]], vit=1.3, **A),
        "pts_o3": dict(type="liste", titre="De l'océan à la chaîne", items=[
            "Obduction : l'ophiolite est charriée, peu transformée",
            "Exhumation : l'éclogite remonte",
            "La suture, jalonnée d'ophiolites ; la racine",
            "Ophiolites + sédiments marins + roches HP-BT"], **PT),
        "def_sut": dict(type="def", terme="Suture", cles=["jonction", "ophiolites", "océan"],
                        t="Zone de jonction entre deux plaques continentales entrées en collision, marquée par des ophiolites.",
                        etape="La trace d'un océan refermé.", x=170, y=200, w=940),
        "carte_sut": dict(type="tableau", img="chB2-alpes", de=[1.15, .62, .55], a=[1.35, .66, .58],
                          legende="Les ophiolites des Alpes occidentales · carte faite pour la vidéo, fond Natural Earth"),
    }),

    # ================================================================ C6. le métamorphisme de subduction
    dict(id="subduction", chap="Le métamorphisme de subduction", fond="cellule", humeur="tension",
         retenir="En subduction, la pression monte vite et la température lentement : métamorphisme HP-BT. Schistes bleus (glaucophane) puis éclogites (grenat et jadéite) : la roche se déshydrate et se densifie.",
         beats=[
        "{an_o1}{pts_o1}Suivons maintenant un morceau de croûte océanique, un métagabbro, de sa naissance à sa plongée. "
        "Les minéraux d'une roche métamorphique dépendent de la pression et de la température qu'elle a subies. Ils permettent donc de reconstituer ses conditions de formation.",
        "{an_o1.1}{pts_o1.1}Au départ, à la dorsale : un gabbro, plagioclase et pyroxène.",
        "{an_o1.2}{pts_o1.2}L'eau de mer l'hydrate : la hornblende apparaît. Faciès amphibolite. Et plus bas, la péridotite se serpentinise.",
        "{an_o1.3}{pts_o1.3}La plaque s'éloigne et refroidit : chlorite et actinote. Faciès des schistes verts, à basse pression et basse température.",
        "{an_o1.4}{pts_o1.4}Puis, vieillie et dense, la lithosphère plonge sous le continent. Et là, tout change. "
        "La plaque reste froide : la pression augmente vite, la température lentement. "
        "Une amphibole bleue apparaît, le glaucophane. C'est le faciès des schistes bleus. Et de l'eau est libérée.",
        "{an_o1.5}{pts_o1.5}Plus bas encore, la roche devient une éclogite, à grenat et jadéite. Elle a perdu son eau, et elle est plus dense. "
        "Elle entraîne la plaque vers le fond.",
        "{an_o1.6}{pts_o1.6}Lis les minéraux dans l'ordre, et tu traces le chemin de la roche dans le diagramme pression-température. "
        "Forte hausse de pression, faible hausse de température.",
        "{-an_o1}{-pts_o1}{hpbt}C'est un métamorphisme de haute pression et basse température. On l'écrit HP-BT. "
        "Il est propre aux zones de subduction.",
        "{-hpbt}{fac}Résumons les quatre faciès. {fac.1}Amphibolite, à hornblende : haute température, basse pression. Près de la dorsale, l'hydratation.",
        "{fac.2}Schistes verts, à chlorite et actinote : basse température, basse pression. La croûte qui vieillit et s'éloigne de la dorsale.",
        "{fac.3}Schistes bleus, à glaucophane : basse température, haute pression. Le début de la subduction.",
        "{fac.4}Éclogites, à grenat et jadéite : très haute pression, température moyenne. La subduction profonde.",
        "{-fac}{tab_gla}Le voilà, ce glaucophane : une amphibole d'un bleu sombre, signature des schistes bleus.",
        "{-tab_gla}{tab_ecl}Et voici une éclogite : des grenats rouges, dans une pâte verte de pyroxène. Une roche spectaculaire, et très dense.",
        "{-tab_ecl}{reac2}Deux réactions encore. {reac2.1}Plagioclase plus chlorite plus actinote donne glaucophane plus eau.",
        "{reac2.2}Plagioclase plus glaucophane donne grenat plus jadéite plus eau.",
        "{reac2.3}Cette fois, l'eau est à droite. Elle est libérée : c'est une déshydratation.",
        "{reac2.4}Retiens le contraste. Pendant le vieillissement de la croûte, les réactions consomment de l'eau. "
        "Pendant la subduction, elles en libèrent, et la roche devient de plus en plus dense.",
        "{-reac2}",
    ], vis={
        "an_o1": dict(type="anim", nom="ophiolite", seg=[[0, 11], [11, 22], [22, 32], [32, 43], [43, 54], [54, 62]], vit=1.3, **A),
        "pts_o1": dict(type="liste", titre="La vie d'un métagabbro", items=[
            "Gabbro de la dorsale : plagioclase + pyroxène",
            "Hydratation : hornblende (amphibolite)",
            "Refroidissement : chlorite + actinote (schistes verts)",
            "Subduction : glaucophane (schistes bleus), eau libérée",
            "Plus profond : grenat + jadéite (éclogite), plus dense",
            "Le trajet pression-température, à l'aller"], **PT),
        "hpbt": dict(type="mot", t="HP-BT", g="haute pression, basse température : la signature d'une subduction"),
        "fac": dict(type="liste", titre="Les faciès métamorphiques du métagabbro", items=[
            "Amphibolite · hornblende · HT, BP · près de la dorsale",
            "Schistes verts · chlorite, actinote · BT, BP · la croûte vieillit",
            "Schistes bleus · glaucophane · BT, HP · début de la subduction",
            "Éclogites · grenat, jadéite · très HP, T moyenne · subduction profonde"], x=110, y=170, w=1060),
        "tab_gla": dict(type="tableau", img="chB2-glaucophane", de=[1.0, .5, .5], a=[1.25, .5, .5],
                        legende="Glaucophane, île de Groix · Didier Descouens, Wikimedia Commons, CC BY-SA 4.0"),
        "tab_ecl": dict(type="tableau", img="chB2-eclogite", de=[1.0, .5, .5], a=[1.25, .5, .5],
                        legende="Une éclogite (Norvège) · James St. John, Wikimedia Commons, CC BY 2.0"),
        "reac2": dict(type="formule", titre="Les réactions de la subduction", lignes=[
            dict(f="plagioclase + chlorite + actinote → glaucophane + eau", taille=33),
            dict(f="plagioclase + glaucophane → grenat + jadéite + eau", taille=33),
            dict(f="l'eau est libérée : déshydratation", cadre=True, taille=34),
            dict(f="vieillissement : hydratation · subduction : déshydratation, densification", txt=True, taille=26)]),
    }),

    # ================================================================ C7. Queyras, Viso, Chenaillet ; la remontée
    dict(id="viso", chap="Queyras, mont Viso et la remontée des roches", fond="roche", humeur="mystere",
         retenir="Queyras et mont Viso : métagabbros des schistes bleus et éclogites, descendus en subduction puis remontés. Chenaillet : ophiolite peu transformée, obduite. Couronne autour des grenats : rétromorphose.",
         beats=[
        "{tab_viso}Retour sur le terrain. À l'est de Briançon, dans le Queyras, et au mont Viso, trois mille huit cent quarante et un mètres, en Italie.",
        "Là, les ophiolites sont faites de métagabbros et de métabasaltes des faciès schistes bleus et éclogites. "
        "Ces roches océaniques sont donc descendues dans une zone de subduction. Avant d'être remontées en altitude, lors de la collision.",
        "{-tab_viso}{cmp}Compare avec le Chenaillet. {cmp.g}Queyras et mont Viso : des schistes bleus, des éclogites. Ils ont plongé, puis ils ont été exhumés.",
        "{cmp.d}Le Chenaillet : des roches peu transformées. Elles n'ont pas subi de subduction : elles ont été obduites.",
        "Deux ophiolites voisines, deux histoires différentes. Et ce sont les minéraux qui le disent.",
        "{-cmp}{cour}Dernier indice, et pas des moindres. Les traces de la remontée. "
        "{cour.1}Dans une éclogite auréolée, chaque grenat est entouré d'une couronne, faite d'amphibole et de plagioclase.",
        "{cour.2}Cette couronne s'est formée pendant la remontée de la roche, quand la pression a diminué. Le grenat n'était plus stable.",
        "{cour.3}Cette transformation au retour s'appelle une rétromorphose.",
        "{-cour}",
    ], vis={
        "tab_viso": dict(type="tableau", img="chB2-viso", de=[1.0, .5, .4], a=[1.2, .5, .35],
                         legende="Le mont Viso (3 841 m) · Heinrich Stürzl, Wikimedia Commons, CC BY-SA 4.0"),
        "cmp": dict(type="cols", g="Queyras, mont Viso", gq="schistes bleus et éclogites : subduction puis exhumation",
                    d="Chenaillet", dq="roches peu transformées : pas de subduction, obduction", vs="≠",
                    repere="les minéraux racontent l'histoire"),
        "cour": dict(type="liste", titre="L'éclogite auréolée", items=[
            "Chaque grenat est entouré d'une couronne d'amphibole et de plagioclase",
            "Elle se forme à la remontée, quand la pression baisse",
            "Une rétromorphose : la trace de l'exhumation"], x=150, y=190, w=980),
    }),

    # ================================================================ C8. le trajet P-T-t
    dict(id="trajet", chap="Le trajet pression-température-temps", fond="cellule", humeur="calme",
         retenir="Trajet P-T : aller (la pression monte bien plus vite que la température), pic (profondeur maximale), retour (la pression baisse, rétromorphose). Daté par les minéraux, il devient un trajet P-T-t.",
         beats=[
        "{diag}Rassemblons tout dans un seul diagramme. En haut, la température. Vers le bas, la pression, donc la profondeur.",
        "Chaque association de minéraux correspond à un domaine de pression et de température. "
        "Lis les minéraux d'une roche dans l'ordre où ils se sont formés : tu reconstitues son chemin. Son trajet pression-température.",
        "Le métagabbro part du gabbro de la dorsale. Il se refroidit et s'hydrate en s'éloignant : amphibolite, puis schistes verts. "
        "Puis il s'enfonce dans la subduction : schistes bleus, puis éclogites. En pointillé, la remontée.",
        "{-diag}{etp}Trois étapes à nommer. {etp.1}L'aller, c'est l'enfouissement. Dans la subduction, la pression augmente bien plus vite que la température.",
        "{etp.2}Le pic : la pression maximale. Elle donne la profondeur maximale atteinte.",
        "{etp.3}Le retour, c'est l'exhumation. La pression baisse, et des minéraux de plus basse pression remplacent en partie ceux du pic. Les couronnes autour des grenats.",
        "{etp.4}Et le retour se fait souvent à une température un peu plus élevée que l'aller. Le trajet dessine une boucle.",
        "{-etp}{viso_pt}Un ordre de grandeur, avec les éclogites du mont Viso. {viso_pt.1}Elles ont atteint environ deux à deux virgule six gigapascals. "
        "Soit soixante-dix à quatre-vingts kilomètres de profondeur, vers cinq cents à cinq cent cinquante degrés. Puis elles sont remontées.",
        "{-viso_pt}{an_al}{pts_al}{an_al.1}{pts_al.1}Revoyons-le dans l'histoire des Alpes. Un morceau de croûte océanique, d'abord hydraté en schistes verts, plonge sous la plaque apulienne. "
        "Dans l'encart, le point descend : la pression monte vite, la température lentement.",
        "{pts_al.2}Schistes bleus, comme les roches du Queyras. Puis éclogites, comme celles du mont Viso.",
        "{an_al.2}{pts_al.3}Puis la collision : une lame d'ophiolite est charriée sur la marge, c'est le Chenaillet. "
        "Et des éclogites remontent, c'est le mont Viso. Dans l'encart, le chemin du retour.",
        "{-an_al}{-pts_al}{dat}Il manque une dimension : le temps. {dat.1}Le trajet devient un trajet pression-température-temps quand on date les minéraux formés à chaque étape.",
        "{dat.2}Un minéral formé au pic, un grenat ou un zircon recristallisé, date l'enfouissement maximal. "
        "{dat.3}Un minéral formé pendant la remontée date l'exhumation.",
        "{dat.4}Attention, comme toujours en radiochronologie : l'âge obtenu est celui de la fermeture du système du minéral. "
        "{dat.5}Et l'océan lui-même ? Ce sont les sédiments posés sur les ophiolites, radiolarites et fossiles, qui le datent.",
        "{-dat}{viso_t}{viso_t.1}Exemple : les éclogites du mont Viso donnent des âges d'environ quarante-cinq à cinquante millions d'années. "
        "La subduction de l'océan alpin était alors en cours. Avant la collision.",
        "{-viso_t}",
    ], vis={
        "diag": dict(type="tableau", img="chB2-pt", de=[1.0, .5, .5], a=[1.08, .5, .5],
                     legende="Trajet P-T d'un métagabbro · schéma fait pour la vidéo"),
        "etp": dict(type="liste", titre="Les trois temps du trajet", items=[
            "L'aller, l'enfouissement : la pression monte bien plus vite que la température",
            "Le pic : la pression maximale, donc la profondeur maximale",
            "Le retour, l'exhumation : la pression baisse, rétromorphose",
            "Retour souvent un peu plus chaud que l'aller : une boucle"], x=150, y=160, w=980),
        "viso_pt": dict(type="note", titre="Le mont Viso, au pic", cles=["gigapascals", "profondeur"],
                        t="Environ 2 à 2,6 GPa, soit 70 à 80 km de profondeur, vers 500 à 550 °C, avant de remonter.", x=170, y=220, w=940),
        "an_al": dict(type="anim", nom="alpes", seg=[[70, 86], [96, 108]], vit=1.2, **A),
        "pts_al": dict(type="liste", titre="Dans les Alpes", items=[
            "Plongée sous la plaque apulienne", "Schistes bleus (Queyras), éclogites (mont Viso)",
            "Collision : obduction (Chenaillet), exhumation (Viso)"], **PT),
        "dat": dict(type="liste", titre="Dater le métamorphisme", items=[
            "Un trajet P-T daté : un trajet pression-température-temps",
            "Un minéral du pic (grenat, zircon) date l'enfouissement maximal",
            "Un minéral de la remontée date l'exhumation",
            "L'âge est celui de la fermeture du système du minéral",
            "Les sédiments posés sur les ophiolites datent l'océan"], x=150, y=140, w=980),
        "viso_t": dict(type="note", titre="Le mont Viso, daté", cles=["quarante-cinq", "subduction"],
                       t="Les éclogites du mont Viso donnent environ 45 à 50 Ma : la subduction de l'océan alpin était en cours, avant la collision.",
                       x=170, y=220, w=940),
    }),

    # ================================================================ C9. ce qui prouve un océan disparu
    dict(id="preuves", chap="Ce qui prouve un océan disparu", fond="roche", humeur="lumiere",
         retenir="Un océan disparu : des ophiolites alignées le long d'une suture, des sédiments et fossiles marins, des roches de métamorphisme HP-BT.",
         beats=[
        "{pr}Alors, au bac, comment prouver qu'un océan a existé entre deux continents ? Trois indices.",
        "{pr.1}Des ophiolites : péridotites serpentinisées, gabbros, basaltes en coussins. Alignées le long d'une suture. Le Chenaillet.",
        "{pr.2}Des sédiments océaniques, comme les radiolarites, et des fossiles marins, comme les ammonites. Le col de la Replatte, Digne.",
        "{pr.3}Des roches du métamorphisme de haute pression et basse température, schistes bleus et éclogites. Les témoins d'une ancienne subduction. Le Queyras, le mont Viso.",
        "Un seul indice peut tromper. Les trois ensemble, c'est une preuve.",
        "{-pr}",
    ], vis={
        "pr": dict(type="liste", titre="Ce qui prouve un océan disparu", items=[
            "Des ophiolites alignées le long d'une suture (Chenaillet)",
            "Des sédiments océaniques et des fossiles marins (radiolarites, ammonites)",
            "Des roches HP-BT : schistes bleus et éclogites (Queyras, mont Viso)"], x=150, y=180, w=980),
    }),

    # ================================================================ D1. les étapes de la formation d'un océan
    dict(id="etapes", chap="Comment naît un océan", fond="foret", humeur="lumiere",
         retenir="Un océan naît en quatre étapes : bombement (rift est-africain), rift continental (Assal, Afar), mer étroite (mer Rouge), océan (Atlantique) bordé de marges passives.",
         beats=[
        "{ou}Troisième grande partie : les traces de la fragmentation continentale. Un océan naît de la fragmentation d'un continent.",
        "{ou.1}Et la croûte océanique est d'autant plus vieille qu'on est loin de la dorsale. "
        "Donc, pour trouver les traces des tout premiers stades de l'ouverture, il faut chercher sur les bords des océans. "
        "À la transition entre croûte continentale et croûte océanique.",
        "{-ou}{an_r1}{pts_r1}Voyons les étapes. {an_r1.1}{pts_r1.1}Un, le bombement. De la chaleur s'accumule sous un continent : la lithosphère se dilate et se bombe. "
        "Puis des forces de tension la fracturent. La divergence commence. Exemple : la région des grands rifts d'Afrique de l'Est.",
        "{an_r1.2}{pts_r1.2}Deux, le rift continental. L'étirement amincit la lithosphère. Des failles normales découpent la croûte. "
        "Chaque mouvement sur une faille provoque un séisme.",
        "{an_r1.3}Les compartiments s'effondrent en escalier, en basculant : ce sont des blocs basculés. Une vallée se forme, le rift. "
        "Volcans et coulées de lave se mettent en place le long des failles. Exemple : le rift d'Assal, dans l'Afar.",
        "{an_r1.4}{pts_r1.3}Trois, la mer étroite. La croûte continentale, trop amincie, se rompt. Le fond du rift passe sous le niveau de la mer. "
        "Les deux continents s'éloignent, et une dorsale commence à produire de la croûte océanique. Exemple : la mer Rouge.",
        "{an_r1.5}{pts_r1.4}Quatre, l'océan. Il s'élargit. Ses bords, où la croûte continentale amincie passe à la croûte océanique, deviennent des marges passives, recouvertes de sédiments. "
        "Exemple : l'océan Atlantique.",
        "{-an_r1}{-pts_r1}",
    ], vis={
        "ou": dict(type="note", titre="Où chercher ?", cles=["fragmentation", "bords"],
                   t="Un océan naît de la fragmentation d'un continent ; sa croûte est d'autant plus vieille qu'on s'éloigne de la dorsale.",
                   etape="Les premiers stades de l'ouverture se lisent sur les bords des océans.", x=170, y=190, w=940),
        "an_r1": dict(type="anim", nom="rifting", seg=[[0, 11], [11, 22], [22, 33], [48, 60], [60, 72]], vit=1.3, **A),
        "pts_r1": dict(type="liste", titre="Les étapes de la formation d'un océan", items=[
            "1 · Bombement : rifts d'Afrique de l'Est",
            "2 · Rift continental : rift d'Assal (Afar)",
            "3 · Mer étroite : la mer Rouge",
            "4 · Océan et marges passives : l'Atlantique"], **PT),
    }),

    # ================================================================ D2. la fragmentation de la Pangée
    dict(id="pangee", chap="La fragmentation de la Pangée", fond="foret", humeur="mystere",
         retenir="La Pangée, réunie à la fin du cycle hercynien vers 300 Ma, se fragmente à partir du Trias : Atlantique central vers 200 Ma, océan alpin vers 180 Ma, Atlantique sud au Crétacé.",
         beats=[
        "{an_pa}{pts_pa}Un exemple géant de fragmentation : la Pangée. {an_pa.1}{pts_pa.1}À la fin du cycle hercynien, vers trois cents millions d'années, "
        "les collisions successives ont réuni presque tous les continents en un seul : la Pangée. Autour, un océan unique, la Panthalassa.",
        "Au nord, la Laurasie. Au sud, le Gondwana. Et à l'est, un grand golfe : la Téthys.",
        "{an_pa.2}{pts_pa.2}À partir du Trias, des rifts fracturent le supercontinent. "
        "Vers deux cents millions d'années, l'Amérique du Nord se sépare de l'Afrique : l'Atlantique central s'ouvre. Ses deux bords deviennent des marges passives.",
        "{an_pa.3}{pts_pa.3}Vers cent quatre-vingts millions d'années, l'ouverture se prolonge vers l'est, entre l'Europe et l'Afrique. C'est l'océan alpin. "
        "Trop étroit pour se voir à cette échelle, mais tu le connais maintenant.",
        "{an_pa.4}{pts_pa.4}Au Crétacé, le Gondwana se disloque à son tour. L'Amérique du Sud et l'Afrique s'écartent : l'Atlantique sud s'ouvre.",
        "Regarde les côtes de l'Amérique du Sud et de l'Afrique. Elles s'emboîtent. Ce sont des marges passives, nées de cette fragmentation.",
        "{an_pa.5}{pts_pa.5}Puis l'Afrique se rapproche de l'Europe. Dès quatre-vingts millions d'années environ, l'océan alpin plonge en subduction. "
        "La fin du Crétacé, à soixante-six millions d'années, sert de date repère.",
        "{an_pa.6}Vers trente millions d'années, la collision alpine. La chaîne se forme.",
        "{an_pa.7}{pts_pa.6}Au même moment, un autre continent commence à se déchirer : l'Arabie s'écarte de l'Afrique. "
        "La mer Rouge et le golfe d'Aden s'ouvrent. Leurs branches se rejoignent dans l'Afar.",
        "{an_pa.8}Et aujourd'hui ? L'Atlantique continue de s'élargir, de quelques centimètres par an. "
        "Les Alpes sont encore en relief. Et l'Afar montre peut-être le début d'un nouvel océan. La fragmentation continue.",
        "{-an_pa}{-pts_pa}",
    ], vis={
        "an_pa": dict(type="anim", nom="pangee", seg=[[0, 16.5], [16.5, 35.6], [35.6, 55.9], [55.9, 75], [75, 92.8], [92.8, 111.9], [111.9, 130.9], [130.9, 150]],
                      vit=1.6, **A),
        "pts_pa": dict(type="liste", titre="La Pangée se fragmente", items=[
            "Vers 300 Ma : la Pangée, à la fin du cycle hercynien",
            "Trias, vers 200 Ma : l'Atlantique central",
            "Vers 180 Ma : l'océan alpin",
            "Crétacé : l'Atlantique sud",
            "Dès 80 Ma : subduction de l'océan alpin ; 66 Ma, date repère",
            "Vers 30 Ma : collision alpine ; l'Afar s'ouvre"], **PT),
    }),

    # ================================================================ D3. le rift de l'Afar
    dict(id="afar", chap="Un rift actif : l'Afar", fond="foret", humeur="tension",
         retenir="Le rift d'Assal (Afar) : failles normales et blocs basculés, fond à −157 m, écartement mesuré par GPS, séismes, basaltes, évaporites. Plus au nord dans l'Afar, l'Erta Ale.",
         beats=[
        "{carte_afar}Allons voir un rift actif, aujourd'hui : l'Afar, entre l'Éthiopie et Djibouti. "
        "Ici se rejoignent trois limites de plaques qui s'écartent : la mer Rouge, le golfe d'Aden, et le rift éthiopien.",
        "Le rift d'Assal relie le lac Assal, un lac salé, à la mer : par le Ghoubbet et le golfe de Tadjourah, jusqu'au golfe d'Aden.",
        "{-carte_afar}{obs}Qu'est-ce qu'on y observe ? {obs.1}Des failles normales parallèles, qui découpent des blocs basculés. "
        "Le fond du rift s'enfonce jusqu'à cent cinquante-sept mètres sous le niveau de la mer, au lac Assal.",
        "{obs.2}Des mesures GPS : les deux bords s'écartent, jusqu'à environ seize millimètres par an selon les points.",
        "{obs.3}De nombreux petits séismes, provoqués par le jeu des failles et par la zone magmatique du centre du rift.",
        "{obs.4}Des coulées basaltiques récentes. Et dans l'Afar, des volcans actifs.",
        "{obs.5}Et des évaporites. On va y revenir.",
        "{-obs}{tab_erta}Plus au nord, dans la partie éthiopienne de l'Afar, voici l'Erta Ale, et son lac de lave. Pourquoi ce volcanisme ? "
        "L'amincissement de la lithosphère fait remonter l'asthénosphère chaude. Elle fond partiellement, vers cinquante à soixante-dix kilomètres de profondeur.",
        "Le magma remonte le long des failles. Et si l'étirement continue, ce magmatisme peut donner naissance à une dorsale.",
        "{-tab_erta}{tab_assal}Et le lac Assal, un lac très salé, au fond du rift. "
        "L'eau de mer envahit les zones basses, par les failles. Puis elle s'évapore, sous un soleil écrasant.",
        "Elle dépose, dans l'ordre, des calcaires, des dolomies, du gypse, et du sel, la halite. Ce sont les évaporites.",
        "{-tab_assal}{an_r2}{pts_r2}{an_r2.1}{pts_r2.1}Revoyons-le sur la coupe. Pendant que les blocs basculent, des sédiments remplissent les creux. "
        "{pts_r2.2}Le rift a son volcanisme. Et dans le fossé, l'eau qui s'évapore laisse des évaporites, comme dans l'Afar.",
        "{pts_r2.3}Failles normales, blocs basculés, volcanisme, évaporites : tous les indices d'un rift continental.",
        "{-an_r2}{-pts_r2}",
    ], vis={
        "carte_afar": dict(type="tableau", img="chB2-afar", de=[1.0, .5, .5], a=[1.08, .5, .42],
                           legende="L'Afar · fond Natural Earth, limites de plaques d'après Bird (2003)"),
        "obs": dict(type="liste", titre="Le rift d'Assal", items=[
            "Failles normales, blocs basculés ; le fond à −157 m au lac Assal",
            "GPS : les bords s'écartent, jusqu'à environ 16 mm par an",
            "De nombreux petits séismes",
            "Des coulées basaltiques récentes ; dans l'Afar, des volcans actifs (Erta Ale)",
            "Des évaporites : calcaires, dolomies, gypse, sel"], x=150, y=150, w=980),
        "tab_erta": dict(type="tableau", img="chB2-ertaale", de=[1.0, .5, .5], a=[1.25, .5, .55],
                         legende="Le lac de lave de l'Erta Ale · Hervé Sthioul, Wikimedia Commons, CC BY 2.5"),
        "tab_assal": dict(type="tableau", img="chB2-assal", de=[1.0, .5, .5], a=[1.2, .55, .45],
                          legende="Le lac Assal, Djibouti · Fishercd, Wikimedia Commons, domaine public"),
        "an_r2": dict(type="anim", nom="rifting", seg=[[33, 48]], vit=1.15, **A),
        "pts_r2": dict(type="liste", titre="La coupe d'un rift", items=[
            "Des sédiments remplissent les creux pendant le basculement",
            "Volcanisme du rift ; évaporites dans le fossé",
            "Les indices d'un rift continental"], **PT),
    }),

    # ================================================================ D4. les marges passives
    dict(id="marges", chap="Les marges passives", fond="foret", humeur="calme",
         retenir="Marge passive : transition entre croûte continentale amincie et croûte océanique, sans séismes ni volcans. Blocs basculés ; sédiments anté-rift (basculés), syn-rift (en éventail), post-rift (horizontaux).",
         beats=[
        "{def_mp}Et quand l'océan est ouvert, que reste-t-il du rift ? Une marge passive.",
        "{def_mp.1}C'est la zone de transition entre la croûte continentale amincie et la croûte océanique. "
        "Sans activité sismique ni volcanique, contrairement aux marges actives, les zones de subduction.",
        "{-def_mp}{an_r3}{pts_r3}{an_r3.1}{pts_r3.1}L'étirement a cessé. Les failles ne jouent plus, les blocs ne basculent plus. "
        "La marge s'enfonce lentement, et se couvre de sédiments, en couches horizontales qui scellent les blocs.",
        "{an_r3.2}Grâce à la sismique réflexion, on y reconnaît des blocs basculés, séparés par des failles normales. Et trois ensembles de sédiments.",
        "{pts_r3.2}Les sédiments anté-rift : déposés avant l'étirement. Ils ont une épaisseur régulière, et ils ont basculé avec les blocs.",
        "{pts_r3.3}Les sédiments syn-rift : déposés pendant le basculement. Ils sont en éventail, plus épais contre la faille, là où le bloc s'enfonce le plus.",
        "{pts_r3.4}Les sédiments post-rift : déposés après. Horizontaux, ils recouvrent l'ensemble sans être déformés.",
        "{-an_r3}{-pts_r3}{blocs}Regarde ce schéma. Les sédiments syn-rift s'épaississent contre chaque faille normale. "
        "Pourquoi ? Parce que le bloc continuait de tourner pendant qu'ils se déposaient. Chaque couche est un peu plus inclinée que la suivante.",
        "Retiens l'astuce : dater les sédiments syn-rift, c'est dater le rifting.",
        "{-blocs}{ex_mp}Deux exemples. {ex_mp.1}La marge de Galice, au nord-ouest de l'Espagne, borde l'océan Atlantique. "
        "La sismique y montre des blocs basculés de socle granitique, couverts de sédiments obliques du Crétacé inférieur, puis de sédiments presque horizontaux, plus récents.",
        "{ex_mp.2}Le golfe du Lion, en Méditerranée, est aussi une marge passive. La croûte continentale s'y amincit vers le large, jusqu'au bassin algéro-provençal.",
        "{-ex_mp}",
    ], vis={
        "def_mp": dict(type="def", terme="Marge passive", cles=["transition", "amincie", "sismique"],
                       t="Zone de transition entre la croûte continentale amincie et la croûte océanique, sans activité sismique ni volcanique.",
                       etape="Contrairement aux marges actives : les zones de subduction.", x=170, y=190, w=940),
        "an_r3": dict(type="anim", nom="rifting", seg=[[72, 84], [84, 92]], vit=1.1, **A),
        "pts_r3": dict(type="liste", titre="Une marge passive", items=[
            "Des blocs basculés, séparés par des failles normales",
            "Anté-rift : épaisseur régulière, basculés avec les blocs",
            "Syn-rift : en éventail, plus épais contre la faille",
            "Post-rift : horizontaux, non déformés"], **PT),
        "blocs": dict(type="tableau", img="chB2-blocs", de=[1.0, .5, .5], a=[1.1, .5, .5],
                      legende="Blocs basculés d'une marge passive · schéma fait pour la vidéo"),
        "ex_mp": dict(type="liste", titre="Deux marges passives", items=[
            "Galice : blocs de socle granitique, Crétacé inférieur oblique, puis sédiments subhorizontaux",
            "Golfe du Lion : croûte amincie vers le large, jusqu'au bassin algéro-provençal"], x=150, y=200, w=980),
    }),

    # ================================================================ D5. l'Oisans
    dict(id="oisans", chap="Une marge passive au sommet des Alpes : l'Oisans", fond="roche", humeur="lumiere",
         retenir="Oisans : blocs basculés (La Mure, Taillefer, Grandes Rousses). Trias anté-rift, Jurassique inférieur et moyen syn-rift (il date l'étirement), Jurassique supérieur et Crétacé post-rift.",
         beats=[
        "{an_ois}{pts_ois}Et maintenant, le plus beau. Cette structure de marge passive, on la retrouve dans les Alpes, en altitude. En Oisans.",
        "{an_ois.1}{pts_ois.1}Au départ, le socle : des roches magmatiques et métamorphiques de l'ère primaire, couvertes de dépôts du Carbonifère. "
        "Un ancien morceau de la chaîne hercynienne. Puis les dépôts du Trias se posent à plat.",
        "{an_ois.2}{pts_ois.2}Le continent s'étire. Des failles normales découpent les blocs. Et les dolomies du Trias, déjà déposées, basculent avec eux : elles sont anté-rift.",
        "{an_ois.3}{pts_ois.3}Pendant le basculement, les calcaires et schistes du Jurassique inférieur et moyen remplissent les creux. "
        "En éventail, contre les failles. Ils sont syn-rift : ils datent l'étirement.",
        "{an_ois.4}{pts_ois.4}Après, les calcaires et marnes du Jurassique supérieur et du Crétacé se déposent par-dessus. Ils sont post-rift.",
        "{-an_ois}{-pts_ois}{ois}Les noms à connaître : {ois.1}les blocs basculés de La Mure, du Taillefer et des Grandes Rousses, séparés par des failles normales.",
        "{ois.2}C'est la marge passive européenne de l'océan alpin. Formée lors de son ouverture, au Jurassique. "
        "{ois.3}Puis soulevée lors de la collision. Un ancien bord d'océan, aujourd'hui en montagne.",
        "{-ois}",
    ], vis={
        "an_ois": dict(type="anim", nom="alpes", seg=[[0, 12], [12, 22], [22, 32], [44.4, 58]], vit=1.1, **A),
        "pts_ois": dict(type="liste", titre="L'Oisans, de bas en haut", items=[
            "Socle de l'ère primaire, couvert de Carbonifère",
            "Trias (dolomies) : anté-rift, basculé",
            "Jurassique inférieur et moyen : syn-rift, en éventail",
            "Jurassique supérieur et Crétacé : post-rift"], **PT),
        "ois": dict(type="liste", titre="L'Oisans", items=[
            "Blocs basculés de La Mure, du Taillefer, des Grandes Rousses",
            "La marge passive européenne de l'océan alpin, formée au Jurassique",
            "Soulevée lors de la collision"], x=150, y=200, w=980),
    }),

    # ================================================================ E. le cycle de Wilson
    dict(id="wilson", chap="Le cycle de Wilson", fond="aube", humeur="lumiere",
         retenir="Cycle de Wilson : rifting, océan jeune, expansion, subduction, collision, aplanissement. Les Alpes en sont un cycle presque complet ; le cycle hercynien est allé jusqu'au bout.",
         beats=[
        "{an_wi}{pts_wi}Ces trois sortes de traces s'enchaînent dans un même cycle. Il a été décrit par le géologue canadien John Tuzo Wilson, en mille neuf cent soixante-six. "
        "Un océan s'ouvre, s'élargit, puis se referme. Et le continent reformé finit par se fragmenter de nouveau.",
        "{an_wi.1}Au départ, un continent stable. Sa croûte, épaisse d'environ trente kilomètres, repose sur le manteau lithosphérique.",
        "{an_wi.2}{pts_wi.1}Un, le rifting. Le continent s'étire et se fracture. Exemples actuels : l'Afar, le rift est-africain. "
        "Traces laissées : failles normales, blocs basculés, sédiments syn-rift, évaporites.",
        "{an_wi.3}{pts_wi.2}Deux, l'océan jeune. Une dorsale produit la première croûte océanique. Exemple : la mer Rouge. Traces : des marges passives naissantes.",
        "{an_wi.4}{pts_wi.3}Trois, l'expansion. L'océan s'élargit de part et d'autre de la dorsale. Exemple : l'Atlantique. "
        "Traces : des marges passives, et une croûte océanique de plus en plus vieille en s'éloignant de la dorsale.",
        "{an_wi.5}{pts_wi.4}Quatre, la subduction. La lithosphère océanique plonge, l'océan se referme. Exemple : les bordures du Pacifique. "
        "Traces : schistes bleus et éclogites.",
        "{an_wi.6}{pts_wi.5}Cinq, la collision. Deux continents se rencontrent, une chaîne se forme. Exemple : les Alpes. "
        "Traces : ophiolites et suture, plis, chevauchements, racine, granites.",
        "{an_wi.7}{pts_wi.6}Six, l'aplanissement. L'érosion rase la chaîne. Exemples : le Massif central, les Ardennes. "
        "Traces : des roches profondes à l'affleurement, une pénéplaine.",
        "{an_wi.8}Et le continent reformé peut se déchirer de nouveau. Un autre cycle commence.",
        "{-an_wi}{-pts_wi}{alp}Les Alpes dans tout ça ? Un cycle de Wilson presque complet. {alp.1}La Pangée, vers deux cent quarante-cinq millions d'années. "
        "{alp.2}Le rifting et la marge passive de l'Oisans, au Jurassique. {alp.3}L'océan alpin, vers cent quatre-vingts millions d'années.",
        "{alp.4}La subduction, à partir de quatre-vingts millions d'années environ. {alp.5}Et la collision, vers trente millions d'années.",
        "{alp.6}Il ne leur manque que l'aplanissement. Patience : l'érosion y travaille déjà.",
        "{-alp}{herc}{herc.1}Le cycle hercynien, lui, est allé jusqu'au bout. "
        "Et c'est son aplanissement qui a laissé la Pangée prête à se fragmenter. La fin d'un cycle, c'est le début du suivant.",
        "{-herc}",
    ], vis={
        "an_wi": dict(type="anim", nom="wilson", seg=[[0, 12], [12, 26], [26, 38], [38, 56], [56, 74], [74, 86], [86, 98], [98, 110]], vit=1.45, **A),
        "pts_wi": dict(type="liste", titre="Le cycle de Wilson et ses traces", items=[
            "Rifting · Afar · failles normales, blocs basculés, évaporites",
            "Océan jeune · mer Rouge · marges passives naissantes",
            "Expansion · Atlantique · marges passives",
            "Subduction · Pacifique · schistes bleus, éclogites",
            "Collision · Alpes · ophiolites, suture, racine, granites",
            "Aplanissement · Massif central · roches profondes à l'affleurement"], **PT),
        "alp": dict(type="liste", titre="Les Alpes, un cycle presque complet", items=[
            "Vers 245 Ma : la Pangée", "Jurassique : rifting, marge passive de l'Oisans", "Vers 180 Ma : l'océan alpin",
            "Dès 80 Ma environ : la subduction", "Vers 30 Ma : la collision", "Il manque l'aplanissement"],
                    marques=["1", "2", "3", "4", "5", "…"], x=150, y=120, w=980),
        "herc": dict(type="note", titre="Le cycle hercynien", cles=["bout", "Pangée"],
                     t="Allé jusqu'au bout : son aplanissement a laissé la Pangée prête à se fragmenter.", x=170, y=220, w=940),
    }),

    # ================================================================ exercice 0 : lire une marge
    dict(id="exo0", chap="Exercice · lire une coupe de marge", fond="nuit", humeur="calme", beats=[
        "{ex0}Avant les exercices de fond, un échauffement. Sur un profil de sismique réflexion d'une marge, on reconnaît trois ensembles de couches.",
        "{ex0.p1}Ensemble A : des couches d'épaisseur régulière, inclinées avec les blocs, et coupées par les failles. "
        "Ensemble B : des couches en éventail, plus épaisses contre chaque faille. "
        "Ensemble C : des couches horizontales, qui recouvrent tout, failles comprises.",
        "{ex0.p2}Deux questions. Un : classe ces trois ensembles par rapport au rifting. Deux : quel ensemble permet de dater l'étirement, et pourquoi ?",
        "{-ex0}{pa0}À toi. Mets sur pause et réponds.",
        "{pa0.stop}{-pa0}{ex0c}{ex0c.q1}{r0a}Correction. {r0a.1}A, ce sont les sédiments anté-rift. Déposés avant l'étirement, à plat, puis basculés avec leur bloc. D'où l'épaisseur régulière.",
        "{r0a.2}B, ce sont les sédiments syn-rift. Ils se sont déposés pendant que le bloc tournait. Le creux contre la faille s'approfondissait : ils s'y sont accumulés davantage. D'où l'éventail.",
        "{r0a.3}C, ce sont les sédiments post-rift. Les failles ne jouaient plus : rien ne les a déformés.",
        "{-r0a}{ex0c.q2}{r0b}{r0b.1}C'est l'ensemble B, le syn-rift, qui date l'étirement. "
        "{r0b.2}Son âge est celui du basculement des blocs. En Oisans, c'est le Jurassique inférieur et moyen : l'océan alpin s'ouvrait.",
        "{r0b.3}Et la règle qui permet ce raisonnement ? C'est le principe de recoupement, celui de la datation relative. Une déformation est plus récente que les couches qu'elle affecte, et plus ancienne que celles qui la recouvrent sans être déformées.",
        "{-r0b}{-ex0c}",
    ], vis={
        "ex0": dict(type="exo", niveau="simple", titre="Trois ensembles de sédiments", src="Exercice construit pour la vidéo",
                    enonce=["Sur un profil sismique de marge : A, couches d'épaisseur régulière, basculées et coupées par les failles ; B, couches en éventail, plus épaisses contre chaque faille ; C, couches horizontales qui recouvrent tout.",
                            "1. Classe A, B et C par rapport au rifting. 2. Quel ensemble date l'étirement, et pourquoi ?"]),
        "pa0": dict(type="pause", t="Classe A, B et C : avant, pendant ou après le rifting ?"),
        "ex0c": dict(type="exo", mode="coin", niveau="simple", titre="Trois ensembles de sédiments",
                     questions=["Classer A, B, C", "Dater l'étirement"]),
        "r0a": dict(type="liste", titre="1 · Classer", items=[
            "A : anté-rift, basculé avec les blocs",
            "B : syn-rift, en éventail contre la faille",
            "C : post-rift, horizontal, non déformé"], **dict(PT, w=600, x=640)),
        "r0b": dict(type="liste", titre="2 · Dater l'étirement", items=[
            "L'ensemble B, le syn-rift",
            "Son âge : celui du basculement (Oisans : Jurassique inférieur et moyen)",
            "Une déformation est plus récente que les couches qu'elle affecte"], **dict(PT, w=600, x=640)),
    }),

    # ================================================================ exercice 1 : lire une roche
    dict(id="exo1", chap="Exercice · lire l'histoire d'une roche", fond="nuit", humeur="tension", beats=[
        "{ex1}Deuxième exercice. Un métagabbro est prélevé dans une ophiolite des Alpes. Au microscope, on y voit quatre choses.",
        "{ex1.p1}Des restes de hornblende. Des cristaux de glaucophane. Des grenats et de la jadéite. "
        "Et autour de chaque grenat, une couronne d'amphibole et de plagioclase.",
        "{ex1.p2}Trois questions. Un : retrace l'histoire de cette roche, minéral par minéral. "
        "Deux : dis si elle a été obduite ou exhumée. Trois : comment dater l'enfouissement maximal ?",
        "{-ex1}{pa1}À toi. Mets sur pause, et place les minéraux dans l'ordre sur un diagramme pression-température.",
        "{pa1.stop}{-pa1}{ex1c}{ex1c.q1}{rep1}Correction. {rep1.1}La hornblende : le gabbro a été hydraté près de la dorsale. "
        "C'est le métamorphisme hydrothermal, faciès amphibolite.",
        "{rep1.2}Le glaucophane : la roche a plongé, la pression a monté vite, la température lentement. Faciès des schistes bleus : une subduction. "
        "{rep1.3}Grenat et jadéite : elle est descendue encore plus profond. Faciès éclogite, au pic de pression.",
        "{rep1.4}La couronne autour des grenats : la pression a baissé, le grenat n'était plus stable. C'est une rétromorphose, la trace de la remontée.",
        "{-rep1}{ex1c.q2}{rep2}{rep2.1}Deuxième question. Cette roche porte des minéraux de haute pression. Elle a donc subi la subduction. "
        "{rep2.2}Elle n'a pas été obduite, comme au Chenaillet. Elle a été exhumée, comme au mont Viso.",
        "{-rep2}{ex1c.q3}{rep3}{rep3.1}Troisième question. On date un minéral formé au pic : le grenat, ou un zircon recristallisé. "
        "{rep3.2}Et on se souvient que l'âge obtenu est celui de la fermeture du système du minéral.",
        "{-rep3}{-ex1c}",
    ], vis={
        "ex1": dict(type="exo", niveau="difficile", titre="Un métagabbro des Alpes", src="Exercice construit pour la vidéo",
                    enonce=["Un métagabbro d'une ophiolite des Alpes contient : de la hornblende, du glaucophane, des grenats et de la jadéite ; chaque grenat est entouré d'une couronne d'amphibole et de plagioclase.",
                            "1. Retrace l'histoire de cette roche. 2. A-t-elle été obduite ou exhumée ? 3. Comment dater son enfouissement maximal ?"]),
        "pa1": dict(type="pause", t="Place les minéraux dans l'ordre sur un diagramme pression-température."),
        "ex1c": dict(type="exo", mode="coin", niveau="difficile", titre="Un métagabbro des Alpes",
                     questions=["L'histoire de la roche", "Obduite ou exhumée ?", "Dater le pic"]),
        "rep1": dict(type="liste", titre="1 · L'histoire de la roche", items=[
            "Hornblende : hydratation près de la dorsale (amphibolite)",
            "Glaucophane : subduction, schistes bleus",
            "Grenat + jadéite : éclogite, au pic de pression",
            "Couronne autour du grenat : rétromorphose, la remontée"], **dict(PT, w=600, x=640)),
        "rep2": dict(type="liste", titre="2 · Obduite ou exhumée ?", items=[
            "Des minéraux de haute pression : elle a subi la subduction",
            "Exhumée (comme au mont Viso), pas obduite (Chenaillet)"], **dict(PT, w=600, x=640)),
        "rep3": dict(type="liste", titre="3 · Dater le pic", items=[
            "Un minéral formé au pic : grenat, zircon recristallisé",
            "L'âge : celui de la fermeture du système du minéral"], **dict(PT, w=600, x=640)),
    }),

    # ================================================================ exercice 2 : la synthèse type bac
    dict(id="exo2", chap="Exercice · une synthèse type bac", fond="nuit", humeur="tension", beats=[
        "{ex2}Dernier exercice, au format du bac : une question de synthèse, en quarante minutes. "
        "Montrer que la chaîne des Alpes garde la trace de l'ouverture, puis de la fermeture, d'un océan.",
        "Une introduction, un développement structuré appuyé sur des exemples précis, une conclusion.",
        "{-ex2}{pa2}C'est le moment de vérité. Mets sur pause. Un plan au brouillon d'abord, puis la rédaction.",
        "{pa2.stop}{-pa2}{ex2c}{ex2c.q1}{intro}Voici une proposition de réponse. "
        "{intro.1}L'introduction part d'un paradoxe. La croûte océanique a moins de deux cents millions d'années, car elle disparaît par subduction.",
        "{intro.2}Pourtant, des chaînes comme les Alpes contiennent des roches qui viennent d'un océan. "
        "{intro.3}Problématique : quelles traces les Alpes gardent-elles de l'histoire de l'océan alpin, de son ouverture à sa fermeture ?",
        "{-intro}{ex2c.q2}{dev}{dev.1}Première partie : l'ouverture, une ancienne marge passive. "
        "En Oisans, les blocs basculés de La Mure, du Taillefer et des Grandes Rousses, limités par des failles normales. "
        "Dolomies du Trias anté-rift, Jurassique inférieur et moyen syn-rift, Jurassique supérieur et Crétacé post-rift. Comme en Galice aujourd'hui.",
        "{dev.2}Une transition : cet océan a disparu, mais pas sans laisser de traces.",
        "{dev.3}Deuxième partie : des morceaux de l'océan dans la chaîne. L'ophiolite du Chenaillet : péridotites serpentinisées, gabbros, basaltes en coussins. "
        "Des radiolarites, les ammonites de Digne. Des roches peu transformées, obduites. Et une bande d'ophiolites qui marque la suture.",
        "{dev.4}Troisième partie : la fermeture, une ancienne subduction. Au Queyras et au mont Viso, glaucophane, puis grenat et jadéite. "
        "Un métamorphisme haute pression, basse température, qui déshydrate et densifie. Et les couronnes des éclogites auréolées, qui prouvent l'exhumation.",
        "{-dev}{ex2c.q3}{concl}{concl.1}La conclusion répond : les Alpes enregistrent toute l'histoire d'un océan. "
        "L'étirement d'un continent, la formation d'une lithosphère océanique, sa subduction, puis la collision, dont la suture garde la trace.",
        "{concl.2}Puis elle ouvre : d'autres chaînes, plus anciennes et aplanies comme la chaîne hercynienne, racontent des histoires semblables.",
        ("P", 0.6),
        "{-concl}{grille}Vérifie ta copie avec cette grille.",
        ("{grille.1}Une problématique. {grille.2}Les blocs basculés de l'Oisans et les trois sortes de sédiments, avec la comparaison avec la Galice. "
         "{grille.3}Une phrase de transition. {grille.4}Le Chenaillet, les sédiments et fossiles marins, l'obduction et la suture.", {"rate": "+4%"}),
        "{grille.5}Schistes bleus et éclogites du Queyras et du mont Viso, avec la déshydratation et la densification. "
        "{grille.6}L'éclogite auréolée. {grille.7}Et une conclusion : ouverture, subduction, collision.",
        "Chaque idée avec son lieu, et son minéral ou sa roche. C'est ça qui fait la note.",
        "{-grille}{-ex2c}",
    ], vis={
        "ex2": dict(type="exo", niveau="bac", titre="L'océan disparu des Alpes", src="Question de synthèse (40 min)",
                    enonce=["Montrer que la chaîne des Alpes garde la trace de l'ouverture puis de la fermeture d'un océan.",
                            "Réponds par une introduction, un développement structuré appuyé sur des exemples précis et une conclusion."]),
        "pa2": dict(type="pause", t="Un plan au brouillon (ouverture, morceaux d'océan, fermeture), des lieux et des minéraux précis, puis la rédaction."),
        "ex2c": dict(type="exo", mode="coin", niveau="bac", titre="L'océan disparu des Alpes",
                     questions=["Introduction", "Développement", "Conclusion"]),
        "intro": dict(type="liste", titre="Introduction", items=[
            "La croûte océanique a moins de 200 Ma : elle disparaît en subduction",
            "Pourtant, les Alpes contiennent des roches océaniques",
            "Problématique : quelles traces de l'ouverture à la fermeture ?"], marques=["1", "2", "?"], **dict(PT, w=600, x=640, y=150)),
        "dev": dict(type="liste", titre="Développement", items=[
            "I · Ouverture : Oisans, blocs basculés, anté-, syn-, post-rift (Galice)",
            "Transition : un océan disparu, mais des traces",
            "II · Chenaillet, radiolarites, ammonites ; obduction, suture",
            "III · Queyras, Viso : schistes bleus, éclogites ; HP-BT ; exhumation"],
                    marques=["I", "→", "II", "III"], **dict(PT, w=600, x=640)),
        "concl": dict(type="liste", titre="Conclusion", items=[
            "Étirement, lithosphère océanique, subduction, collision, suture",
            "Ouverture : la chaîne hercynienne, une histoire semblable"], **dict(PT, w=600, x=640, y=180)),
        "grille": dict(type="liste", titre="La grille · à cocher", items=[
            "Une problématique",
            "Oisans : blocs basculés, trois sortes de sédiments, Galice",
            "Une phrase de transition",
            "Chenaillet, sédiments et fossiles, obduction, suture",
            "Queyras, Viso : HP-BT, déshydratation, densification",
            "L'éclogite auréolée : l'exhumation",
            "Conclusion : ouverture, subduction, collision"], marques=["✓"] * 7, **dict(PT, w=600, x=640, y=90)),
    }),

    # ================================================================ pour le bac
    dict(id="recap", chap="Ce qu'il faut savoir pour le bac", fond="aube", humeur="lumiere", beats=[
        "{carte}Récapitulons. Au centre, une idée : les continents gardent la mémoire de la Terre. "
        "{carte.1}Une ancienne chaîne : plis, failles inverses, chevauchements, métamorphisme, granites, racine, débris d'érosion. Les Ardennes, le Massif central.",
        "{carte.2}Un océan disparu : ophiolites le long d'une suture, sédiments marins, roches HP-BT. Le Chenaillet, le Queyras, le mont Viso.",
        "{carte.3}La fragmentation : rift, blocs basculés, volcanisme, évaporites, puis marges passives. L'Afar, la Galice, l'Oisans. "
        "{carte.4}Et le cycle de Wilson, qui relie tout. Les Alpes en sont l'exemple presque complet.",
        "{-carte}{pieges}Quatre pièges à éviter. {pieges.1}Confondre faille normale et faille inverse. "
        "La normale étire, dans un rift. L'inverse raccourcit, dans une chaîne.",
        "{pieges.2}Confondre obduction et subduction. L'obduction charrie l'océan sur le continent, sans le faire plonger. "
        "{pieges.3}Dire que la subduction hydrate la roche. C'est l'inverse : elle la déshydrate. C'est près de la dorsale que la croûte s'hydrate.",
        "{pieges.4}Et mélanger les trois sortes de sédiments d'une marge. Anté-rift basculés, syn-rift en éventail, post-rift horizontaux.",
        "{-pieges}{bac}Voici ce que tu dois savoir faire. À cocher.",
        ("{bac.1}Reconnaître les indices d'une ancienne chaîne. {bac.2}Expliquer pourquoi ophiolites, sédiments marins et roches de haute pression prouvent un océan disparu. "
         "{bac.3}Relier les minéraux d'un métagabbro aux étapes de la vie de la lithosphère océanique.", {"rate": "+4%"}),
        ("{bac.4}Décrire l'ouverture d'un océan, et reconnaître une marge passive. {bac.5}Reconstituer un trajet pression-température-temps. "
         "{bac.6}Placer les traces dans un cycle de Wilson. {bac.7}Et raconter l'histoire des Alpes, de l'ouverture de l'océan alpin à la collision.", {"rate": "+4%"}),
        "Si tu sais faire ces sept choses, tu as tout le bagage du chapitre. "
        "Et maintenant ? Les questions du quiz, juste sous la vidéo.",
        "{-bac}",
        ("P", 2.5),
    ], vis={
        "carte": dict(type="carte", centre="LES CONTINENTS GARDENT LA MÉMOIRE", branches=[
            dict(t="Une ancienne chaîne", items=["plis, failles inverses", "métamorphisme, granites, racine", "Ardennes, Massif central"]),
            dict(t="Un océan disparu", items=["ophiolites et suture", "sédiments marins, roches HP-BT", "Chenaillet, Queyras, Viso"]),
            dict(t="La fragmentation", items=["rift, blocs basculés", "marges passives", "Afar, Galice, Oisans"]),
            dict(t="Le cycle de Wilson", items=["rifting → aplanissement", "les Alpes, presque complet", "hercynien : achevé"])]),
        "pieges": dict(type="liste", titre="Quatre pièges", items=[
            "Confondre faille normale (étirement) et faille inverse (raccourcissement)",
            "Confondre obduction et subduction",
            "Dire que la subduction hydrate la roche : elle la déshydrate",
            "Mélanger anté-, syn- et post-rift"], marques=["✗", "✗", "✗", "✗"], x=150, y=160, w=980),
        "bac": dict(type="liste", titre="Pour le bac · à cocher", petit=True, items=[
            "Les indices d'une ancienne chaîne", "Les preuves d'un océan disparu", "Les minéraux d'un métagabbro",
            "L'ouverture d'un océan, la marge passive", "Un trajet pression-température-temps",
            "Les étapes d'un cycle de Wilson", "L'histoire des Alpes"], marques=["✓"] * 7, x=170, y=120, w=940),
    }),
]

QUIZ = [
    dict(q="Pourquoi les continents gardent-ils des roches bien plus vieilles que les océans ?",
         r=["La croûte continentale se forme plus vite que l'océanique", "La croûte océanique disparaît en subduction, pas la continentale",
            "Les roches continentales sont protégées par les sédiments"], ok=1,
         ex="La croûte océanique a moins de 200 Ma ; la croûte continentale garde des roches de plus de 4 milliards d'années.", voir="ages"),
    dict(q="Dans les Ardennes, que révèle le profil sismique ECORS ?",
         r=["Des failles normales qui découpent des blocs basculés", "Une ancienne dorsale avec des basaltes en coussins enfouis",
            "Des failles inverses où le Dévonien chevauche le Carbonifère"], ok=2,
         ex="Malgré 460 m d'altitude moyenne, les Ardennes gardent l'empilement de failles inverses de la chaîne hercynienne (faille du Midi).", voir="ecors"),
    dict(q="Sous les Alpes, pourquoi le Moho est-il vers 50 km de profondeur ?",
         r=["La croûte épaissie par la collision forme une racine", "Le manteau s'est refroidi et contracté sous la chaîne",
            "La croûte océanique s'est empilée sous la chaîne"], ok=0,
         ex="Le relief n'est que la partie haute de la croûte épaissie ; la partie enfoncée dans le manteau est la racine crustale.", voir="rac"),
    dict(q="Qu'est-ce qu'une ophiolite ?",
         r=["Un granite formé par fusion d'une croûte épaissie", "De la lithosphère océanique retrouvée sur un continent",
            "Un sédiment déposé au pied d'une chaîne de montagnes"], ok=1,
         ex="De bas en haut : péridotites serpentinisées, gabbros, basaltes en coussins, sédiments océaniques, comme au Chenaillet.", voir="def_oph"),
    dict(q="Que devient la péridotite du manteau au contact de l'eau de mer, sous 400 °C environ ?",
         r=["Elle fond en partie et donne un magma basaltique", "Elle devient une éclogite à grenat et jadéite",
            "Elle s'hydrate et devient une serpentinite"], ok=2,
         ex="L'olivine et les pyroxènes se transforment en serpentine : c'est une forme de métamorphisme hydrothermal.", voir="pts_d2"),
    dict(q="Quel minéral signale le faciès des schistes bleus ?",
         r=["Le glaucophane, de la famille des amphiboles", "La chlorite, un minéral riche en eau", "La jadéite, de la famille des pyroxènes"], ok=0,
         ex="Glaucophane : schistes bleus (HP-BT). Chlorite et actinote : schistes verts. Grenat et jadéite : éclogites.", voir="fac"),
    dict(q="Pendant la subduction, la croûte océanique…",
         r=["s'hydrate et devient moins dense", "se déshydrate et devient plus dense", "garde son eau et sa densité de départ"], ok=1,
         ex="Les réactions de la subduction libèrent de l'eau : la roche se déshydrate et se densifie.", voir="reac2"),
    dict(q="Qu'est-ce qui montre que les ophiolites du Chenaillet ont été obduites ?",
         r=["Elles portent des éclogites à grenat et jadéite", "Elles sont peu transformées, sans trace de subduction",
            "Elles sont recouvertes de sédiments post-rift"], ok=1,
         ex="Celles du Queyras et du mont Viso portent des schistes bleus et des éclogites : elles ont plongé puis ont été exhumées.", voir="cmp"),
    dict(q="Comment reconnaît-on les sédiments syn-rift d'une marge passive ?",
         r=["Ils sont horizontaux et recouvrent tous les blocs", "Ils ont une épaisseur régulière et ont basculé",
            "Ils sont en éventail, plus épais contre la faille"], ok=2,
         ex="Déposés pendant le basculement, ils s'épaississent là où le bloc s'enfonce le plus ; les post-rift sont horizontaux.", voir="pts_r3"),
    dict(q="Dans un cycle de Wilson, quelle étape suit l'expansion d'un océan ?",
         r=["Le rifting du continent", "La subduction de l'océan", "La collision des continents"], ok=1,
         ex="Rifting, océan jeune, expansion, subduction, collision, aplanissement.", voir="pts_wi"),
]

CREDITS = [
    "Photos, Wikimedia Commons : Siim Sepp (migmatite, CC BY-SA 3.0), Pampuco (le Chenaillet, CC BY-SA 4.0), "
    "Lionel Duchoiselle (basaltes en coussins du Chenaillet, CC BY-SA 3.0), Pelex (radiolarites, CC BY 3.0), "
    "Didier Descouens (glaucophane, CC BY-SA 4.0), James St. John (éclogite, CC BY 2.0), Heinrich Stürzl (mont Viso, CC BY-SA 4.0), "
    "Hervé Sthioul (Erta Ale, CC BY 2.5), Fishercd (lac Assal, domaine public).",
    "Cartes faites pour la vidéo sur un fond Natural Earth ; limites de plaques de l'Afar d'après Bird (2003) ; reconstitution "
    "de la Pangée d'après le modèle de Müller et al. (2022). Animations, schémas et musique originaux. "
    "Les deux premiers exercices sont construits pour la vidéo.",
]
