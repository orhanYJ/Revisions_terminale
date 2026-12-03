"""HLP, entrée II (semestre 1) : « Les expressions de la sensibilité » — le cours en vidéo (site « Ex libris »).

Deuxième vidéo de HLP, sur le modèle du pilote hlp_e1 (même moteur hlp/serie/moteur.js, identité « le livre ancien
enluminé », même chaîne outils/serie-philo/generer.py, voix clonée). Illustrations propres à la vidéo dans
hlp/serie/illu-hlp-e2.js (bercement de la phrase de Rousseau, correspondances de Baudelaire, madeleine, durée de Bergson,
« mot brutal », plus la frise, l'épreuve et le tableau du brouillon repris du pilote).
Contenu : l'entrée « e2 » du site (outils/specialites/hlp/src/data-e2.js), rien au-delà ; la méthode de l'épreuve vient
de la page « L'épreuve » (data-pages.js) ; le sujet type bac et son corrigé, de l'onglet « Sujet type bac » de l'entrée.
Citations : celles du site, mot pour mot (textes du domaine public d'après Wikisource, orthographe modernisée pour
Rousseau et Lamartine). Les vers sont cités un par un (le moteur n'a pas de retour à la ligne dans une citation).
Ce qui dépasse le programme est dit « pour aller plus loin ».

Usage : PYTHONPATH=outils/serie-hlp python3 outils/serie-philo/verifier.py hlp_e2
        SERIE_MOTEUR=muet PYTHONPATH=outils/serie-hlp python3 outils/serie-philo/generer.py hlp_e2   (brouillon sans voix)
        python3 outils/serie-philo/chevauchements.py hlp-e2 ; python3 outils/serie-philo/fermer.py hlp_e2
"""

SITE = "hlp"
CODE = "hlp-e2"
NOTION = "Les expressions de la sensibilité"
NUM = 2
TITRE = "Les expressions de la sensibilité"
SUIVANT = "Entrée III · Les métamorphoses du moi"
RYTHME = "vivant"
# noms propres et mots rares : graphie donnée à la voix seulement (texte affiché et sous-titres inchangés)
PRONONCIATION = {"Goethe": "Gueute", "Werther": "Vèrtèr", "Diderot": "Didro", "Condorcet": "Condorssè", "Bienne": "Biène",
                 "Lamartine": "Lamartine", "Bourget": "Bourjé", "Musset": "Mussé", "Chateaubriand": "Chatobrian",
                 "Baudelaire": "Bodlère", "Rimbaud": "Rinbo", "Demeny": "Deumeuni", "Swedenborg": "Svédènborg",
                 "Flaubert": "Flobère", "Bovary": "Bovari", "bovarysme": "bovarisme", "Gaultier": "Gotié", "Arnoux": "Arnou",
                 "Dujardin": "Dujardin", "Virginia Woolf": "Virdjinia Woulf", "Combray": "Combré", "Swann": "Svane",
                 "Léonie": "Léoni", "Kant": "Kante", "Burke": "Beurk", "Bergson": "Bergsonne",
                 "Wittgenstein": "Vitguènchtaïne", "Caspar David Friedrich": "Caspar David Fridrik", "Hugo": "Hugo",
                 "Héloïse": "Éloïze", "hexasyllabes": "ègzassilabe", "synesthésie": "synesthézie", "synesthésies": "synesthézies",
                 "épanorthose": "épanortose", "Ménécée": "Ménécé", "Épicure": "Épicure", "ataraxie": "ataraxie",
                 "Montboissier": "Monboissié", "Saint-Pierre": "Saint-Pierre", "pati": "pati", "Orphée": "Orfé",
                 "Staël": "Stal", "93": "quatre-vingt-treize", "1814": "mille huit cent quatorze",   # nombres de la citation de Musset
                 "§r": "erre", "§f": "èffe"}   # « allitérations en r et en f »

PORTRAITS = "Portraits : "

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="livre", humeur="mystere", carton=False, beats=[
        "{q1}Comment dire ce que tu ressens… avec les mots de tout le monde ?",
        "Pense à une odeur qui te ramène d'un coup dans ton enfance. Ou à un coucher de soleil que tu voudrais raconter. "
        "Tu cherches les mots, et ils sont trop gros, trop usés. « C'était beau. » Oui… mais encore ?",
        ("P", 0.5),
        "{-q1}{par}Voilà tout le problème de cette entrée. {par.1}Ce que je sens n'appartient qu'à moi : c'est singulier. "
        "{par.2}Mais les mots, eux, appartiennent à tout le monde : ils sont communs. "
        "{par.3}Alors, la sensibilité peut-elle se dire, et se partager ?",
        "{-par}{plan}Pour y répondre, on va suivre un chemin. {plan.1}D'abord le dix-huitième siècle, qui réclame les droits de la sensibilité. "
        "{plan.2}Puis Rousseau, et le simple sentiment d'exister. "
        "{plan.3}Ensuite le romantisme : le lyrisme, et le mal du siècle. "
        "{plan.4}Baudelaire et Rimbaud, qui rendent la sensibilité plus savante. "
        "{plan.5}Le roman, de Flaubert à Proust, qui explore la vie intérieure. "
        "{plan.6}Les philosophes : le beau, le sublime, la durée, et le langage. "
        "{plan.7}Et pour finir, le bac : un sujet corrigé, et les pièges.",
        "{-plan}{titre}",
        ("P", 3.4),
    ], vis={
        "q1": dict(type="question", t="Comment dire ce que l'on ressent avec les mots de tout le monde ?"),
        "par": dict(type="liste", titre="Le problème", items=[
            "Ce que je sens est singulier", "Les mots sont communs",
            "La sensibilité peut-elle se dire, et se partager ?"], marques=["I", "II", "☞"], x=170, y=170, w=940),
        "plan": dict(type="liste", titre="Le chemin", items=[
            "Le XVIII^{e} siècle : les droits de la sensibilité", "Rousseau : le sentiment de l'existence",
            "Le romantisme : le lyrisme, le mal du siècle", "Baudelaire et Rimbaud : une sensibilité savante",
            "Le roman et la vie intérieure : de Flaubert à Proust", "Penser la sensibilité : goût, sublime, durée, langage",
            "Le bac : sujet corrigé, pièges"], x=190, y=96, w=900),
        "titre": dict(type="titre", sur="HLP · Semestre 1 · Entrée II", t="Les expressions de la sensibilité",
                      sous="Le cours complet, de Rousseau à Proust, et le bac"),
    }),

    # ================================================================ I. les droits de la sensibilité
    dict(id="droits", chap="Les « droits de la sensibilité » au XVIIIe siècle", fond="livre", humeur="lumiere",
         retenir="Sensibilité : quatre sens (physique, affectif, esthétique, moral). Au XVIIIe siècle, le cœur devient source de vérité et de valeur : Rousseau (la pitié, 1755 ; *Julie*, 1761), Goethe (*Werther*, 1774). Contrepoint : Diderot, *Paradoxe sur le comédien*.",
         beats=[
        "{m_sens}Commençons par le mot lui-même. Sensibilité. Il a au moins quatre sens, et il faut savoir les distinguer.",
        "{-m_sens}{sens}{sens.1}Le sens physique : la capacité de recevoir des sensations. La chaleur, le froid, une couleur. "
        "{sens.2}Le sens affectif : la capacité de s'émouvoir. "
        "{sens.3}Le sens esthétique : la capacité de juger du beau. "
        "{sens.4}Et le sens moral : la capacité de compatir à la souffrance d'autrui.",
        "{sens.hl}Au dix-huitième siècle, ces quatre sens se rejoignent. Le cœur devient un organe de connaissance, et de moralité. "
        "La sensibilité n'est plus seulement un trouble qu'il faudrait maîtriser : elle devient une {!source de vérité}source de vérité.",
        "{-sens}{rou}Le grand nom, ici, c'est Rousseau. En mille sept cent cinquante-cinq, dans son Discours sur l'origine de l'inégalité, "
        "il fait de la {!pitié}pitié un sentiment naturel, antérieur à la raison. Avant de raisonner, on souffre de voir souffrir.",
        "{-rou}{tab_hel}Six ans plus tard, en mille sept cent soixante et un, il publie un roman par lettres : Julie, ou la Nouvelle Héloïse. "
        "C'est un immense succès de librairie. Les lecteurs pleurent. Et ils écrivent à l'auteur !",
        "{-tab_hel}{goe}Et en Allemagne, en mille sept cent soixante-quatorze, Goethe publie Les Souffrances du jeune Werther. "
        "Un héros que la passion conduit au suicide. Toute l'Europe le lit.",
        "{-goe}{con}Un exemple à connaître, parce qu'un texte en est tombé au bac en deux mille vingt-cinq. "
        "Condorcet, dans ses Cinq mémoires sur l'instruction publique, en mille sept cent quatre-vingt-onze, veut qu'on exerce l'âme des enfants "
        "à la pitié pour l'homme et pour les animaux.",
        "{con.1}Pourquoi ? Parce qu'habituer un enfant à voir souffrir les animaux avec indifférence détruirait, dit-il, "
        "« le germe de la sensibilité naturelle, premier principe actif de toute moralité ».",
        "{con.2}Tu vois : la sensibilité devient le fondement même de la morale.",
        "{-con}{dide}Mais attention, il y a un contrepoint. Diderot, dans le Paradoxe sur le comédien, écrit dans les années mille sept cent soixante-dix "
        "et publié seulement en mille huit cent trente. {dide.g}On croirait que le grand acteur éprouve ce qu'il joue. "
        "{dide.d}Diderot soutient l'inverse : c'est la maîtrise, et non la sensibilité, qui émeut le public.",
        "{dide.1}Garde-le en réserve : c'est l'argument parfait pour nuancer une copie trop enthousiaste.",
        "{-dide}",
    ], vis={
        "m_sens": dict(type="mot", t="Sensibilité", g="un mot, quatre sens", taille=110, y=230),
        "sens": dict(type="liste", titre="Les quatre sens du mot « sensibilité »", items=[
            "Physique : recevoir des sensations", "Affectif : s'émouvoir", "Esthétique : juger du beau",
            "Moral : compatir à la souffrance d'autrui"], marques=["I", "II", "III", "IV"], x=170, y=150, w=960),
        "rou": dict(type="portrait", annee=1712, img="rousseau", nom="Jean-Jacques Rousseau", dates="1712 – 1778",
                    legende="*Discours sur l'origine de l'inégalité* (1755)"),
        "tab_hel": dict(type="tableau", img="e2-heloise", de=[1.0, .5, .35], a=[1.15, .5, .5],
                        legende="Jean-Michel Moreau le Jeune, illustration pour *Julie ou la Nouvelle Héloïse*, gravure, XVIIIᵉ s. (BnF, domaine public)"),
        "goe": dict(type="portrait", annee=1749, img="goethe", nom="Johann Wolfgang von Goethe", dates="1749 – 1832",
                    legende="*Les Souffrances du jeune Werther* (1774)"),
        "con": dict(type="liste", titre="Condorcet, *Cinq mémoires sur l'instruction publique* (1791)", items=[
            "Exercer l'âme des enfants à « la pitié pour l'homme et pour les animaux »",
            "Sinon, on détruit « le germe de la sensibilité naturelle, premier principe actif de toute moralité »"],
            marques=["I", "☞"], x=170, y=170, w=960),
        "dide": dict(type="cols", g="Ce qu'on croit", gq="le grand acteur éprouve ce qu'il joue", d="Diderot",
                     dq="c'est la maîtrise, non la sensibilité, qui émeut", vs="≠",
                     repere="*Paradoxe sur le comédien* (années 1770, publié en 1830) : un contrepoint"),
    }),

    # ================================================================ II. Rousseau, le sentiment de l'existence
    dict(id="existence", chap="Rousseau : le sentiment de l'existence", fond="livre", humeur="calme",
         retenir="*Rêveries du promeneur solitaire*, cinquième promenade (publiées en 1782) : au bord du lac de Bienne, « sentir avec plaisir mon existence sans prendre la peine de penser ». Avant toute pensée, un sentir de soi, qui peut suffire au bonheur.",
         beats=[
        "{tab_vag}Revenons à Rousseau, mais à la fin de sa vie. Entre mille sept cent soixante-seize et mille sept cent soixante-dix-huit, "
        "il écrit Les Rêveries du promeneur solitaire. Elles seront publiées après sa mort, en mille sept cent quatre-vingt-deux.",
        "Dans la cinquième promenade, il se souvient d'un séjour heureux, en mille sept cent soixante-cinq, sur l'île de Saint-Pierre, au milieu du lac de Bienne, en Suisse.",
        "Le soir, il descend s'asseoir au bord de l'eau. Et il se passe quelque chose de très simple. Écoute.{-tab_vag}",
        ("C", "Le flux et reflux de cette eau, son bruit continu mais renflé par intervalles frappant sans relâche mon oreille et mes yeux, suppléaient aux mouvements internes que la rêverie éteignait en moi et suffisaient pour me faire sentir avec plaisir mon existence sans prendre la peine de penser.", "c_flux"),
        "{-c_flux}{vag}Regarde comment cette phrase est fabriquée. {vag.1}Elle est longue, presque sans virgules. "
        "{vag.2}Elle avance par rythmes binaires : le flux et reflux, continu mais renflé. "
        "{vag.3}Le verbe principal arrive tard, comme une vague qui monte : suppléaient, suffisaient. "
        "{vag.4}Et à la fin, elle se pose : sentir avec plaisir mon existence. Le style fait éprouver ce qu'il décrit.",
        "{-vag}{d_ex}C'est une vraie découverte philosophique. Avant toute pensée, il y a un {!sentir}sentir de soi. "
        "{d_ex.1}Et ce sentir peut suffire au bonheur. Rousseau décrit un présent qui dure toujours, sans néanmoins marquer sa durée. Sans désir, sans crainte.",
        "{-d_ex}",
        ("C", "De quoi jouit-on dans une pareille situation ? De rien d'extérieur à soi, de rien sinon de soi-même et de sa propre existence, tant que cet état dure on se suffit à soi-même, comme Dieu.", "c_dieu"),
        "{-c_dieu}{an_dieu}Trois choses à repérer. {an_dieu.1}Une question rhétorique, suivie d'une réponse par la négative : « De rien… de rien sinon ». "
        "La jouissance se définit par soustraction. "
        "{an_dieu.2}La comparaison finale, comme Dieu, est audacieuse : la créature se suffit, comme le créateur. "
        "{an_dieu.3}Et une restriction discrète : tant que cet état dure. Ce bonheur est fragile. "
        "Rousseau ajoute d'ailleurs qu'un tel état ne conviendrait pas à tout le monde : il pourrait détourner de la vie active.",
        "{-an_dieu}",
    ], vis={
        "tab_vag": dict(type="tableau", img="e2-vague", de=[1.0, .5, .5], a=[1.25, .45, .55],
                        legende="Gustave Courbet, *La Vague*, vers 1869 (domaine public)"),
        "c_flux": dict(type="cit", a="Rousseau", o="Rêveries du promeneur solitaire", ref="cinquième promenade", x=170, y=110, w=940,
                       hl="sentir avec plaisir mon existence"),
        "vag": dict(type="illu", nom="vague", x=130, y=110, w=1020, h=500),
        "d_ex": dict(type="def", terme="Le sentiment de l'existence", cles=["sentir"],
                     t="Avant toute pensée, un sentir de soi : un présent qui « dure toujours sans néanmoins marquer sa durée ».",
                     etape="Il peut suffire au bonheur : sans désir ni crainte.", x=190, y=200, w=900),
        "c_dieu": dict(type="cit", a="Rousseau", o="Rêveries du promeneur solitaire", ref="cinquième promenade", x=200, y=140, w=900,
                       hl="comme Dieu."),
        "an_dieu": dict(type="liste", titre="Lire de près", items=[
            "Question rhétorique, réponse par soustraction : « De rien… de rien sinon »",
            "« comme Dieu » : la créature se suffit, comme le créateur",
            "« tant que cet état dure » : un bonheur fragile, loin de « la vie active »"], marques=["I", "II", "III"], x=170, y=170, w=960),
    }),

    # ================================================================ III. le lyrisme romantique
    dict(id="lyrisme", chap="Le lyrisme romantique : l'âme et la nature", fond="livre", humeur="mystere",
         retenir="Lyrisme : l'expression des sentiments d'un « je », avec une musicalité marquée. Lamartine, « Le Lac » (1820) : la nature, témoin et mémoire ; « Ô temps ! suspends ton vol » est dit par la femme aimée. Hugo : « quand je vous parle de moi, je vous parle de vous ».",
         beats=[
        "{d_lyr}Le romantisme invente une langue de l'intime. Son mot clé, c'est le {!lyrisme}lyrisme : l'expression des sentiments personnels d'un « je ». "
        "{d_lyr.1}Le mot vient de la lyre d'Orphée : une poésie qui chante, avec des apostrophes, des exclamations, des rythmes.",
        "{-d_lyr}{lam}En poésie, le romantisme français s'ouvre en mille huit cent vingt, avec les Méditations poétiques d'Alphonse de Lamartine. "
        "Et le poème le plus célèbre du recueil s'appelle « Le Lac ».",
        "{-lam}{tab_lac}La situation est simple. Le poète revient seul au bord d'un lac où il a aimé une femme. "
        "Le poème est lié au souvenir de Julie Charles, rencontrée en mille huit cent seize au lac du Bourget, et morte en décembre mille huit cent dix-sept.",
        "Alors la nature devient {!témoin}témoin, et {!mémoire}mémoire, du bonheur perdu. Puis vient la strophe que tout le monde connaît.{-tab_lac}",
        ("C", "Ô temps ! suspends ton vol ; et vous, heures propices", "c_lac"),
        "Mais attention, c'est un piège classique. Ces mots, ce n'est pas le poète qui les dit. {-c_lac}{lac}{lac.1}Les strophes sont entre guillemets : "
        "elles sont placées dans la bouche de la femme aimée. {lac.2}Le poème cite une voix absente. C'est une {!polyphonie}polyphonie.",
        "{lac.3}Regarde aussi la forme. L'alternance d'alexandrins et d'hexasyllabes donne un rythme de vague : ample, puis bref. "
        "{lac.4}Et l'oxymore discret, rapides délices, dit tout le drame : le bonheur est menacé par sa vitesse même. "
        "La conscience du temps qui fuit est au cœur de cette sensibilité. "
        "Et c'est encore cette voix qui dit, un peu plus loin :{-lac}",
        ("C", "L'homme n'a point de port, le temps n'a point de rive", "c_rive"),
        "{-c_rive}{fin_lac}Alors, à la fin, le poète demande à la nature de garder le souvenir : {fin_lac.1}« que tout ce qu'on entend, l'on voit ou l'on respire, "
        "{fin_lac.2}Tout dise : Ils ont aimé ! »",
        "{-fin_lac}{att_lac}Un détail de précision, pour tes copies. Dans l'édition originale de mille huit cent vingt, la strophe commence exactement par : "
        "Ô temps ! suspends ton vol ; et vous, heures propices. Beaucoup d'éditions modernes ponctuent autrement. Cite sans inventer de ponctuation.",
        "{-att_lac}{hug}Hugo va théoriser ce lyrisme. Dans la préface des Contemplations, en mille huit cent cinquante-six, il présente le recueil comme les Mémoires d'une âme.",
        "Et il prévient le lecteur :{-hug}",
        ("C", "Hélas ! quand je vous parle de moi, je vous parle de vous.", "c_hug"),
        "Le je lyrique n'est pas un égoïsme. C'est un miroir tendu au lecteur.{-c_hug}",
        "{mus}Et Musset, dans « La Nuit de mai », en mille huit cent trente-cinq, fait dire à la Muse :{-mus}",
        ("C", "Les plus désespérés sont les chants les plus beaux,", "c_mus"),
        "La douleur devient la source de la beauté.{-c_mus}",
    ], vis={
        "d_lyr": dict(type="def", terme="Lyrisme", cles=["je"],
                      t="L'expression des sentiments personnels d'un « je », avec une musicalité marquée.",
                      etape="De la lyre d'Orphée : apostrophes, exclamations, rythmes.", x=190, y=210, w=900),
        "lam": dict(type="portrait", annee=1790, img="lamartine", nom="Alphonse de Lamartine", dates="1790 – 1869",
                    legende="*Méditations poétiques* (1820)"),
        "tab_lac": dict(type="tableau", img="e2-corot", de=[1.0, .5, .5], a=[1.25, .4, .45],
                        legende="Camille Corot, *Souvenir de Mortefontaine*, 1864 (musée du Louvre, domaine public)"),
        "c_lac": dict(type="cit", a="Lamartine", o="Méditations poétiques", ref="« Le Lac » (édition de 1820)", x=200, y=210, w=880,
                      hl="suspends ton vol"),
        "lac": dict(type="liste", titre="« Le Lac » : lire de près", items=[
            "Les strophes sont entre guillemets : la femme aimée parle", "Le poème cite une voix absente : une polyphonie",
            "Alexandrins et hexasyllabes : un rythme de vague", "« rapides délices » : le bonheur menacé par sa vitesse"],
            marques=["I", "II", "III", "IV"], x=170, y=150, w=960),
        "c_rive": dict(type="cit", a="Lamartine", o="Méditations poétiques", ref="« Le Lac »", x=200, y=220, w=880),
        "fin_lac": dict(type="liste", titre="La fin du « Lac » : la nature, mémoire", items=[
            "« Que tout ce qu'on entend, l'on voit ou l'on respire, »", "« Tout dise : Ils ont aimé ! »"],
            marques=["I", "☞"], x=170, y=210, w=960),
        "att_lac": dict(type="note", titre="Attention",
                        t="Édition originale (1820) : « Ô temps ! suspends ton vol ; et vous, heures propices ». Cite sans inventer de ponctuation.",
                        x=230, y=220, w=860),
        "hug": dict(type="mot", t="Les Mémoires d'une âme", g="Hugo, préface des *Contemplations* (1856)", taille=80, y=150),
        "c_hug": dict(type="cit", a="Victor Hugo", o="Les Contemplations", ref="préface", x=200, y=220, w=880),
        "mus": dict(type="mot", t="« La Nuit de mai »", g="Musset (1835) : la Muse parle au poète", taille=84, y=180),
        "c_mus": dict(type="cit", a="Musset", o="La Nuit de mai", ref="la Muse", x=200, y=230, w=880),
    }),

    # ================================================================ IV. le mal du siècle
    dict(id="mal", chap="Le « mal du siècle »", fond="livre", humeur="tension",
         retenir="Mal du siècle : la mélancolie d'une génération née avec la Révolution et l'Empire (ennui, inutilité, désirs sans objet). Chateaubriand, *René* (1802) ; Musset, *La Confession d'un enfant du siècle* (1836) : la sensibilité est aussi un symptôme historique.",
         beats=[
        "{d_mal}Les romantiques ont aussi une maladie. On l'appelle le {!mal du siècle}mal du siècle. "
        "{d_mal.1}C'est la mélancolie d'une génération née avec la Révolution et l'Empire : l'ennui, le sentiment d'être inutile, des désirs sans objet.",
        "{-d_mal}{cha}Celui qui en fixe la figure, c'est Chateaubriand, avec René, en mille huit cent deux. Un jeune homme qui erre, qui s'ennuie, "
        "et qui appelle la tempête pour être emporté.",
        "{-cha}",
        ("C", "Levez-vous vite, orages désirés qui devez emporter René dans les espaces d'une autre vie !", "c_ren"),
        "{-c_ren}{pea}Dans René, la nature d'automne n'est pas décrite pour elle-même. {pea.1}Les oiseaux de passage, le vent, les landes : "
        "{pea.2}tout cela est l'image de l'âme inquiète. {pea.3}C'est le procédé du {!paysage état d'âme}paysage état d'âme.",
        "{-pea}{mus2}Plus de trente ans plus tard, Musset en donne l'analyse historique, dans La Confession d'un enfant du siècle, en mille huit cent trente-six. Écoute ce diagnostic.",
        ("C", "Toute la maladie du siècle présent vient de deux causes ; le peuple qui a passé par 93 et par 1814 porte au cœur deux blessures.", "c_conf"),
        "{-c_conf}{-mus2}{bles}Quatre-vingt-treize, c'est la Terreur. Mille huit cent quatorze, c'est la chute de Napoléon. "
        "{bles.g}Tout ce qui était n'est plus : le monde d'avant s'est effondré. {bles.d}Tout ce qui sera n'est pas encore.",
        "{bles.1}Le vocabulaire est médical, maladie, blessures, pour une réalité historique. Et le chiasme temporel enferme toute une génération entre deux vides.",
        "{-bles}{n_mal}Retiens bien la leçon : la sensibilité n'est pas seulement individuelle. Elle porte la marque d'une époque. "
        "Une souffrance intime peut avoir des causes collectives : c'est un {!symptôme historique}symptôme historique.",
        "{-n_mal}",
    ], vis={
        "d_mal": dict(type="def", terme="Mal du siècle", cles=["mélancolie"],
                      t="La mélancolie d'une génération née avec la Révolution et l'Empire : ennui, inutilité, désirs sans objet.",
                      x=190, y=220, w=900),
        "cha": dict(type="portrait", annee=1768, img="chateaubriand", nom="François-René de Chateaubriand", dates="1768 – 1848",
                    legende="*René* (1802)"),
        "c_ren": dict(type="cit", a="Chateaubriand", o="René", x=200, y=190, w=880, hl="orages désirés"),
        "pea": dict(type="liste", titre="Le paysage état d'âme", items=[
            "Oiseaux de passage, vent, landes d'automne…", "… l'image de l'âme inquiète",
            "La nature n'est pas décrite pour elle-même"], marques=["I", "II", "☞"], x=170, y=180, w=960),
        "mus2": dict(type="portrait", annee=1810, img="musset", nom="Alfred de Musset", dates="1810 – 1857",
                     legende="*La Confession d'un enfant du siècle* (1836)"),
        "c_conf": dict(type="cit", a="Musset", o="La Confession d'un enfant du siècle", ref="I, 2", x=620, y=150, w=540,
                       hl="deux blessures."),
        "bles": dict(type="cols", g="« Tout ce qui était n'est plus »", gq="1793, la Terreur ; 1814, la chute de Napoléon",
                     d="« tout ce qui sera n'est pas encore »", dq="un avenir qui n'est pas né", vs=";",
                     repere="Vocabulaire médical, chiasme temporel : une génération entre deux vides"),
        "n_mal": dict(type="note", titre="À retenir", t="La sensibilité porte la marque d'une époque : une souffrance intime peut avoir des causes collectives.",
                      x=230, y=230, w=860),
    }),

    # ================================================================ V. Baudelaire, Rimbaud
    dict(id="baudelaire", chap="Baudelaire : correspondances, spleen et modernité", fond="livre", humeur="mystere",
         retenir="Baudelaire, *Les Fleurs du mal* (1857) : « Correspondances », les synesthésies relient les sens entre eux et le visible à l'invisible ; le spleen ; la modernité (1863) : « le transitoire, le fugitif, le contingent ». Rimbaud (1871) : un « raisonné dérèglement de tous les sens ».",
         beats=[
        "{bau}Après mille huit cent cinquante, la sensibilité se fait plus savante. Et le premier nom, c'est Baudelaire. "
        "En mille huit cent cinquante-sept, il publie Les Fleurs du mal. Le recueil est condamné la même année, pour six poèmes.",
        "Le quatrième poème de la section « Spleen et Idéal » s'appelle « Correspondances ». Et il commence ainsi.",
        ("C", "La Nature est un temple où de vivants piliers", "c_tem"),
        "{-c_tem}{-bau}{tem}Une {!métaphore filée}métaphore filée : {tem.1}le temple, les piliers, qui laissent sortir de confuses paroles. La nature devient un lieu sacré, qui parle. "
        "{tem.2}L'homme y passe à travers des forêts de symboles… {tem.3}qui l'observent avec des regards familiers. Tu as vu le renversement ? Ce sont les symboles qui regardent l'homme.",
        "{tem.4}Baudelaire s'inspire ici de la pensée de Swedenborg, sur les correspondances entre le monde visible et le monde spirituel.",
        "{-tem}",
        ("C", "Les parfums, les couleurs et les sons se répondent.", "c_par"),
        "{-c_par}{cor}Voilà l'autre sens des correspondances. {cor.1}Les couleurs, {cor.2}les sons, {cor.3}les parfums, {cor.4}le toucher : les sens se répondent entre eux. "
        "{cor.5}Des parfums frais comme des chairs d'enfants : l'odorat est décrit par le toucher. "
        "{cor.6}Doux comme les hautbois : l'odorat, par l'ouïe. Verts comme les prairies : par la vue.",
        "{cor.7}Et tout cela se confond, comme de longs échos, dans une ténébreuse et profonde unité. Ça s'appelle une {!synesthésie}synesthésie.",
        "{-cor}{d_syn}Le sonnet passe donc des correspondances verticales, entre la nature et l'esprit, {d_syn.1}aux synesthésies horizontales, entre les sens. "
        "Sentir, c'est déchiffrer. La sensibilité poétique devient une forme de connaissance, et le poète, l'interprète d'un sens caché.",
        "{-d_syn}{tab_tur}Mais Baudelaire invente aussi une sensibilité de la ville, et du présent. ", "Dans un essai de mille huit cent soixante-trois, Le Peintre de la vie moderne, il définit ce qu'il appelle la modernité.{-tab_tur}",
        ("C", "La modernité, c'est le transitoire, le fugitif, le contingent, la moitié de l'art, dont l'autre moitié est l'éternel et l'immuable.", "c_mod"),
        "{-c_mod}{spl}Retiens bien : la modernité n'est que la moitié de l'art. L'autre moitié, c'est l'éternel.",
        "{spl.1}Et le {!spleen}spleen ? C'est un ennui profond, oppressant, une angoisse du temps. Il succède au mal du siècle, et il s'oppose à l'Idéal.",
        "{-spl}{rim}Rimbaud va pousser plus loin. Le quinze mai mille huit cent soixante et onze, il écrit à son ami Paul Demeny ce qu'on appelle la lettre du voyant.",
        ("C", "Le Poète se fait voyant par un long, immense et raisonné dérèglement de tous les sens.", "c_voy"),
        "{-c_voy}{-rim}{n_rim}Un mot change tout : raisonné. Le dérèglement est une méthode, pas un abandon. Le poète travaille sa sensibilité, comme un instrument.",
        "{-n_rim}",
    ], vis={
        "bau": dict(type="portrait", annee=1821, img="baudelaire", nom="Charles Baudelaire", dates="1821 – 1867",
                    legende="*Les Fleurs du mal* (1857)"),
        "c_tem": dict(type="cit", a="Baudelaire", o="Les Fleurs du mal", ref="« Correspondances »", x=620, y=220, w=540, hl="un temple"),
        "tem": dict(type="liste", titre="« Correspondances » : la nature, un temple", items=[
            "« vivants piliers », « confuses paroles » : une nature sacrée, qui parle",
            "« L'homme y passe à travers des forêts de symboles »", "« Qui l'observent » : les symboles regardent l'homme",
            "Swedenborg : le visible répond au spirituel"], marques=["I", "II", "III", "☞"], x=170, y=150, w=960),
        "c_par": dict(type="cit", a="Baudelaire", o="Les Fleurs du mal", ref="« Correspondances »", x=200, y=220, w=880, hl="se répondent."),
        "cor": dict(type="illu", nom="correspondances", x=150, y=100, w=980, h=540),
        "d_syn": dict(type="cols", g="Verticales", gq="la nature et l'esprit : un sens caché", d="Horizontales",
                      dq="les sens entre eux : les synesthésies", vs="et", repere="Sentir, c'est déchiffrer"),
        "tab_tur": dict(type="tableau", img="e2-turner", de=[1.0, .5, .5], a=[1.25, .6, .5],
                        legende="William Turner, *Pluie, vapeur et vitesse*, 1844, détail (National Gallery, Londres ; domaine public)"),
        "c_mod": dict(type="cit", a="Baudelaire", o="Le Peintre de la vie moderne", ref="1863", x=200, y=170, w=880,
                      hl="le transitoire, le fugitif, le contingent,"),
        "spl": dict(type="cols", g="La modernité", gq="le transitoire, la moitié de l'art", d="Le spleen",
                    dq="un ennui oppressant, l'angoisse du temps ; contre l'Idéal", vs="·", repere="La sensibilité de la ville et du présent"),
        "rim": dict(type="portrait", annee=1854, img="rimbaud", nom="Arthur Rimbaud", dates="1854 – 1891",
                    legende="Lettre à Paul Demeny (15 mai 1871)"),
        "c_voy": dict(type="cit", a="Rimbaud", o="Lettre à Paul Demeny", ref="15 mai 1871", x=620, y=170, w=540, hl="raisonné dérèglement"),
        "n_rim": dict(type="note", titre="Le mot qui compte", t="« raisonné » : le dérèglement est une méthode, pas un abandon.",
                      x=230, y=240, w=860),
    }),

    # ================================================================ VI. le roman et la vie intérieure
    dict(id="roman", chap="Le roman et la vie intérieure : de Flaubert au flux de conscience", fond="livre", humeur="calme",
         retenir="Flaubert : le discours indirect libre fait entendre la conscience d'un personnage dans la voix du narrateur ; Emma Bovary a une sensibilité façonnée par ses lectures. Puis le monologue intérieur (Dujardin, 1887) et le flux de conscience (Woolf, 1931).",
         beats=[
        "{fla}Le roman du dix-neuvième siècle, lui, cherche à rendre la vie intérieure des personnages. Et l'outil décisif, c'est Flaubert qui le perfectionne : "
        "le {!discours indirect libre}discours indirect libre.",
        "{-fla}{dil}De quoi s'agit-il ? {dil.1}Les pensées d'un personnage passent directement dans la voix du narrateur. {dil.2}Sans « il pensait que ». Sans guillemets. "
        "{dil.3}On entend le personnage… sans qu'il parle.",
        "{-dil}{emm}Dans Madame Bovary, en mille huit cent cinquante-sept, on suit Emma de l'intérieur. {emm.1}Et l'on découvre une chose étonnante : "
        "sa sensibilité a été façonnée par ses lectures romanesques, au couvent. "
        "{emm.2}Elle cherche dans la vie les émotions des livres. Et la vie ne les lui donne pas.",
        "{emm.3}La sensibilité n'est donc pas pure nature : elle s'apprend, elle s'imite. Et Flaubert la rend de l'intérieur, avec ironie.",
        "{-emm}{app}Autre exemple, dans L'Éducation sentimentale, en mille huit cent soixante-neuf. Frédéric Moreau aperçoit pour la première fois Madame Arnoux. "
        "Flaubert isole une phrase.",
        "{-app}",
        ("C", "Ce fut comme une apparition :", "c_app"),
        "{-c_app}{an_app}Une phrase seule. {an_app.1}La comparaison : comme une apparition. {an_app.2}Et les deux-points, qui ouvrent sur ce que Frédéric voit. "
        "{an_app.3}Le lecteur est placé dans l'éblouissement même du personnage.",
        "{-an_app}{flux}Plus tard, les romanciers vont encore plus loin. Ils veulent saisir les pensées telles qu'elles surviennent. "
        "{flux.1}C'est le monologue intérieur : Édouard Dujardin, Les Lauriers sont coupés, en mille huit cent quatre-vingt-sept. "
        "{flux.2}Puis le flux de conscience : Virginia Woolf, Les Vagues, en mille neuf cent trente et un.",
        "{-flux}{bov}Pour aller plus loin : le mot {!bovarysme}bovarysme, forgé par Jules de Gaultier en mille huit cent quatre-vingt-douze. "
        "C'est la tendance à se concevoir autre qu'on n'est, sous l'influence des modèles. Très utile pour un sujet sur l'éducation de la sensibilité par la littérature.",
        "{-bov}",
    ], vis={
        "fla": dict(type="portrait", annee=1821, img="flaubert", nom="Gustave Flaubert", dates="1821 – 1880",
                    legende="*Madame Bovary* (1857)"),
        "dil": dict(type="liste", titre="Le discours indirect libre", items=[
            "Les pensées du personnage passent dans la voix du narrateur", "Sans verbe introducteur (« il pensait que »), sans guillemets",
            "On entend le personnage sans qu'il parle"], marques=["I", "II", "☞"], x=170, y=170, w=960),
        "emm": dict(type="liste", titre="Emma Bovary : une sensibilité apprise", items=[
            "Façonnée par ses lectures romanesques, au couvent", "Elle cherche dans la vie les émotions des livres",
            "Flaubert la rend de l'intérieur, avec ironie"], marques=["I", "II", "☞"], x=170, y=170, w=960),
        "app": dict(type="mot", t="1869", g="Flaubert, *L'Éducation sentimentale* : la première vision de Mme Arnoux", taille=130, y=220),
        "c_app": dict(type="cit", a="Flaubert", o="L'Éducation sentimentale", ref="I, 1", x=230, y=230, w=860),
        "an_app": dict(type="liste", titre="Une phrase isolée", items=[
            "La comparaison : « comme une apparition »", "Les deux-points : la vision s'ouvre",
            "Le lecteur dans l'éblouissement de Frédéric"], marques=["I", "II", "☞"], x=170, y=180, w=960),
        "flux": dict(type="liste", titre="Saisir les pensées « telles qu'elles surviennent »", items=[
            "Le monologue intérieur : Dujardin, *Les Lauriers sont coupés* (1887)",
            "Le flux de conscience : Virginia Woolf, *Les Vagues* (1931)"], marques=["I", "II"], x=170, y=200, w=960),
        "bov": dict(type="def", terme="Bovarysme", plus=True, cles=["modèles"],
                    t="Jules de Gaultier (1892) : la tendance à se concevoir autre qu'on n'est, sous l'influence des modèles.",
                    x=190, y=220, w=900),
    }),

    # ================================================================ VII. Proust
    dict(id="proust", chap="Proust : la mémoire involontaire et la vérité du style", fond="livre", humeur="lumiere",
         retenir="Proust, *Du côté de chez Swann* (1913) : la madeleine, la mémoire involontaire, « cette essence n'était pas en moi, elle était moi ». *Le Temps retrouvé* (1927) : le style « est une question non de technique, mais de vision » ; « Par l'art seulement, nous pouvons sortir de nous ».",
         beats=[
        "{pro}Et nous voici à Proust. Du côté de chez Swann, en mille neuf cent treize. Un jour d'hiver, le narrateur adulte accepte un peu de thé, et une madeleine.",
        "Il a laissé s'amollir un morceau de madeleine dans le thé. Il en porte une cuillerée à ses lèvres. Et là…",
        ("C", "Un plaisir délicieux m'avait envahi, isolé, sans la notion de sa cause.", "c_pla"),
        "{-c_pla}{-pro}{mad}Suis bien l'enchaînement. {mad.1}Une sensation, toute simple : le goût du thé et de la madeleine. "
        "{mad.2}Une joie inexplicable, d'où vient-elle ? Le narrateur mène l'enquête. Il boit une deuxième gorgée, une troisième, qui lui apportent de moins en moins. "
        "{mad.3}Et puis, tout d'un coup, le souvenir lui est apparu : c'était le goût du petit morceau de madeleine que lui offrait sa tante Léonie, à Combray. "
        "{mad.4}Et tout Combray sort de sa tasse de thé.",
        "{-mad}{d_mem}C'est la {!mémoire involontaire}mémoire involontaire : une sensation présente fait revivre un passé que la mémoire volontaire ne retrouvait pas.",
        "Écoute comment Proust décrit cette joie.{-d_mem}",
        ("C", "cette essence n'était pas en moi, elle était moi. J'avais cessé de me sentir médiocre, contingent, mortel.", "c_ess"),
        "{-c_ess}{an_ess}Deux procédés. {an_ess.1}Une épanorthose : « ou plutôt », dit le texte, juste avant. La phrase se corrige, la pensée se fait sous nos yeux. "
        "{an_ess.2}Et un rythme ternaire : médiocre, contingent, mortel. L'arrachement à la condition ordinaire. "
        "{an_ess.3}La sensation la plus banale peut révéler une vérité sur le temps, et sur le moi.",
        "{-an_ess}{tr}Dans Le Temps retrouvé, publié en mille neuf cent vingt-sept, après sa mort, Proust en tire une théorie de l'art.",
        "{-tr}Pour lui, le style… ",
        ("C", "est une question non de technique, mais de vision.", "c_sty"),
        "{-c_sty}{sty}{sty.g}Le style n'est pas un ornement, un savoir-faire. {sty.d}C'est la manière unique dont un artiste voit le monde.",
        "Et c'est pour cela que l'art seul peut nous faire partager une sensibilité singulière.{-sty}",
        ("C", "Par l'art seulement, nous pouvons sortir de nous, savoir ce que voit un autre de cet univers qui n'est pas le même que le nôtre", "c_art"),
        "{-c_art}{n_pro}Proust répond ainsi à la grande question de l'entrée. Les mots de tout le monde, travaillés par un style, peuvent transmettre ce qui resterait sinon, dit-il, "
        "« le secret éternel de chacun ».",
        "{-n_pro}{att_pro}Une précaution. La phrase qu'on cite souvent, « La vraie vie, c'est la littérature », n'a pas la même forme selon les éditions du Temps retrouvé. "
        "Préfère les passages que tu viens d'entendre.",
        "{-att_pro}",
    ], vis={
        "pro": dict(type="portrait", annee=1871, img="proust", nom="Marcel Proust", dates="1871 – 1922",
                    legende="*Du côté de chez Swann* (1913)"),
        "c_pla": dict(type="cit", a="Proust", o="Du côté de chez Swann", ref="« Combray »", x=620, y=200, w=540, hl="sans la notion de sa cause."),
        "mad": dict(type="illu", nom="madeleine", x=150, y=100, w=980, h=540),
        "d_mem": dict(type="def", terme="Mémoire involontaire", cles=["sensation"],
                      t="Une sensation présente fait revivre un passé que la mémoire volontaire ne retrouvait pas.", x=190, y=220, w=900),
        "c_ess": dict(type="cit", a="Proust", o="Du côté de chez Swann", ref="« Combray »", x=200, y=170, w=900, hl="elle était moi."),
        "an_ess": dict(type="liste", titre="Lire de près", items=[
            "L'épanorthose : « ou plutôt… » ; la pensée se corrige", "Le rythme ternaire : « médiocre, contingent, mortel »",
            "Une sensation banale révèle une vérité sur le temps et le moi"], marques=["I", "II", "☞"], x=170, y=170, w=960),
        "tr": dict(type="mot", t="1927", g="Proust, *Le Temps retrouvé* (posthume)", taille=130, y=150),
        "c_sty": dict(type="cit", a="Proust", o="Le Temps retrouvé", ref="à propos du style", x=200, y=220, w=880, sansLettrine=True,
                      hl="non de technique, mais de vision."),
        "sty": dict(type="cols", g="Pas une technique", gq="un ornement, un savoir-faire", d="Une vision", dq="la manière unique de voir le monde",
                    vs="≠"),
        "c_art": dict(type="cit", a="Proust", o="Le Temps retrouvé", x=200, y=170, w=900, hl="sortir de nous,"),
        "n_pro": dict(type="note", titre="La réponse de Proust", t="Les mots de tous, travaillés par un style, transmettent ce qui resterait sinon « le secret éternel de chacun ».",
                      x=230, y=220, w=860),
        "att_pro": dict(type="note", titre="Attention", t="« La vraie vie […] c'est la littérature » : la forme varie selon les éditions. Préfère les passages vérifiés.",
                        x=230, y=230, w=860),
    }),

    # ================================================================ VIII. penser la sensibilité
    dict(id="penser", chap="Penser la sensibilité : goût, sublime, durée", fond="livre", humeur="mystere",
         retenir="Kant (1790) : l'agréable (chacun son goût) ≠ le beau (plaît « sans concept », avec une prétention à l'accord de tous) ≠ le sublime (devant ce qui nous dépasse). Bergson (1889) : la durée, temps vécu où les états de conscience se fondent comme les notes d'une mélodie.",
         beats=[
        "{kan}Les philosophes, eux aussi, s'emparent de l'expérience sensible. En mille sept cent quatre-vingt-dix, Kant publie la Critique de la faculté de juger.",
        "{-kan}{gou}Il y fait deux distinctions. {gou.g}D'abord, l'{!agréable}agréable : ce qui plaît aux sens. Là, chacun son goût. "
        "{gou.d}Et le {!beau}beau, qui plaît sans concept, mais avec une prétention à l'accord de tous.",
        "{gou.1}Quand je dis « ce vin est agréable », je parle de moi. Quand je dis « ce tableau est beau », je parle comme si tout le monde devait être d'accord.",
        "{-gou}{tab_voy}Deuxième distinction : le beau, harmonieux… et le {!sublime}sublime. Le sublime naît devant ce qui nous dépasse : l'océan déchaîné, les montagnes. "
        "Il mêle le plaisir et l'effroi.",
        "Le tableau de Caspar David Friedrich, Le Voyageur contemplant une mer de nuages, vers mille huit cent dix-huit, en est souvent cité comme l'image : "
        "un homme de dos, face à l'immensité.",
        "{-tab_voy}{bur}Petite précision de dates : Kant n'est pas le premier. L'Irlandais Burke avait déjà opposé le beau et le sublime, en mille sept cent cinquante-sept.",
        "{-bur}{ber}Un siècle plus tard, Henri Bergson. Dans l'Essai sur les données immédiates de la conscience, en mille huit cent quatre-vingt-neuf, sa thèse de doctorat, "
        "il décrit le temps tel qu'on le vit.",
        ("C", "La durée toute pure est la forme que prend la succession de nos états de conscience quand notre moi se laisse vivre", "c_dur"),
        "{-c_dur}{-ber}{dur}Pour comprendre, une image. {dur.1}Le temps des horloges est découpé, comme de l'espace : des instants posés les uns à côté des autres. "
        "{dur.2}Mais nos états intérieurs, eux, se fondent les uns dans les autres, {dur.3}comme les notes d'une mélodie. "
        "{dur.4}Ça, c'est la {!durée}durée : un temps vécu, continu, qualitatif.",
        "{-dur}",
    ], vis={
        "kan": dict(type="portrait", annee=1724, img="kant", nom="Emmanuel Kant", dates="1724 – 1804",
                    legende="*Critique de la faculté de juger* (1790)"),
        "gou": dict(type="cols", g="L'agréable", gq="ce qui plaît aux sens : chacun son goût", d="Le beau",
                    dq="plaît « sans concept », mais prétend à l'accord de tous", vs="≠",
                    repere="« Ce vin est agréable » / « Ce tableau est beau »"),
        "tab_voy": dict(type="tableau", img="e2-voyageur", de=[1.0, .5, .5], a=[1.2, .5, .4],
                        legende="Caspar David Friedrich, *Le Voyageur contemplant une mer de nuages*, vers 1818 (Kunsthalle de Hambourg, domaine public)"),
        "bur": dict(type="def", terme="Beau / sublime", cles=["sublime"],
                    t="Le beau plaît par l'harmonie de la forme ; le sublime naît de ce qui nous dépasse, et mêle plaisir et effroi.",
                    etape="Burke (1757), puis Kant (1790).", x=190, y=200, w=900),
        "ber": dict(type="portrait", annee=1859, img="bergson", nom="Henri Bergson", dates="1859 – 1941",
                    legende="*Essai sur les données immédiates de la conscience* (1889)"),
        "c_dur": dict(type="cit", a="Bergson", o="Essai sur les données immédiates de la conscience", ref="chapitre II", x=620, y=150, w=540,
                      hl="se laisse vivre"),
        "dur": dict(type="illu", nom="duree", x=150, y=90, w=980, h=590),
    }),

    # ================================================================ IX. dire l'intime avec les mots de tous
    dict(id="dire", chap="Dire l'intime avec les mots de tous", fond="livre", humeur="tension",
         retenir="Bergson : « le mot brutal » retient le stable, le commun, l'impersonnel, et recouvre les impressions délicates de la conscience. Trois réponses : l'ineffable ; le travail du style (Baudelaire, Proust) ; Wittgenstein (1953) : un langage privé est impossible, on apprend à nommer ses sentiments avec les autres.",
         beats=[
        "{q_mots}Le programme pose une question décisive. Quand nous communiquons, comment faisons-nous pour donner le même sens aux mots que nous employons ?",
        "Bergson, toujours dans l'Essai, montre le danger. Écoute cette longue phrase.{-q_mots}",
        ("C", "le mot aux contours bien arrêtés, le mot brutal, qui emmagasine ce qu'il y a de stable, de commun et par conséquent d'impersonnel dans les impressions de l'humanité, écrase ou tout au moins recouvre les impressions délicates et fugitives de notre conscience individuelle.", "c_bru"),
        "{-c_bru}{bru}Regarde ce qui se passe. {bru.1}D'un côté, le mot : bien arrêté, brutal, stable, commun, impersonnel. Les qualificatifs s'accumulent. "
        "{bru.2}De l'autre, les impressions : délicates, fugitives, individuelles. "
        "{bru.3}Et le mot écrase… ou tout au moins recouvre. Ce correctif montre la précision du philosophe. "
        "{bru.4}L'antithèse oppose deux régimes : le solide, et le fluide.",
        "{-bru}{mets}Bergson donne un exemple très concret. {mets.1}Un mets réputé exquis. {mets.2}Son nom, gros de l'approbation qu'on lui donne, "
        "s'interpose entre la sensation et la conscience. {mets.3}Au point qu'on croit aimer une saveur… qu'on n'aime pas. Le mot a parlé à la place de la sensation.",
        "{-mets}{rep}Alors, que faire ? Trois réponses sont possibles. "
        "{rep.1}Un : le silence, l'{!ineffable}ineffable. Certaines expériences ne se disent pas. "
        "{rep.2}Deux : le travail du style. L'écrivain invente des images et des rythmes pour suggérer ce que le mot ordinaire écrase. C'est Baudelaire, c'est Proust. "
        "{rep.3}Trois : la réponse de Wittgenstein, dans les Recherches philosophiques, en mille neuf cent cinquante-trois.",
        "{-rep}{wit}Pour lui, la signification d'un mot dépend de son {!usage public}usage public. {wit.1}Un langage strictement privé, que personne d'autre ne pourrait comprendre, est impossible. "
        "{wit.2}Nos sentiments ne sont donc pas enfermés en nous : nous apprenons à les nommer avec les autres.",
        "{-wit}{pb}Voilà le problème de l'entrée en une phrase : la sensibilité est singulière, le langage est commun. "
        "Et l'art invente des formes, pour faire partager ce que les mots ordinaires écrasent.",
        "{-pb}",
    ], vis={
        "q_mots": dict(type="question", t="Comment donner le même sens aux mots quand nous communiquons ?"),
        "c_bru": dict(type="cit", a="Bergson", o="Essai sur les données immédiates de la conscience", ref="chapitre II", x=170, y=110, w=940,
                      hl="le mot brutal,"),
        "bru": dict(type="illu", nom="motbrutal", x=150, y=100, w=980, h=540),
        "mets": dict(type="liste", titre="L'exemple du mets « réputé exquis »", items=[
            "Un plat que tout le monde trouve délicieux", "Son nom, « gros de l'approbation qu'on lui donne », s'interpose",
            "On croit aimer une saveur qu'on n'aime pas"], marques=["I", "II", "☞"], x=170, y=170, w=960),
        "rep": dict(type="liste", titre="Dire l'intime : trois réponses", items=[
            "Le silence : l'ineffable", "Le travail du style : images et rythmes (Baudelaire, Proust)",
            "Wittgenstein, *Recherches philosophiques* (1953)"], marques=["I", "II", "III"], x=170, y=170, w=960),
        "wit": dict(type="def", terme="Wittgenstein : l'usage public", cles=["usage"],
                    t="Le sens d'un mot dépend de son usage public : un langage strictement privé est impossible.",
                    etape="Nous apprenons à nommer nos sentiments avec les autres.", x=190, y=200, w=900),
        "pb": dict(type="def", terme="Le problème en une phrase", cles=["singulière", "commun"],
                   t="La sensibilité est singulière, le langage est commun : l'art invente des formes pour faire partager ce que les mots ordinaires écrasent.",
                   x=190, y=210, w=900),
    }),

    # ================================================================ X. les mots à manier
    dict(id="notions", chap="Les mots à manier", fond="livre", humeur="calme",
         retenir="Sensation (impression reçue) ≠ perception (l'esprit organise en objet). Émotion (vive, brève) ≠ sentiment (durable, réfléchi) ≠ passion (exclusive, subie : *pati*). Spleen, synesthésie, durée, discours indirect libre.",
         beats=[
        "{nu}Avant le bac, quelques mots à manier avec précision. Ce sont eux qui font la différence dans une copie.",
        "{-nu}{d_sp}Sensation et perception. {d_sp.g}La sensation, c'est l'impression reçue par un sens. "
        "{d_sp.d}La perception, c'est l'acte par lequel l'esprit organise des sensations en un objet. Je reçois du vert, du brun… et je perçois un arbre.",
        "{-d_sp}{esp}Émotion, sentiment, passion. {esp.1}L'émotion est un trouble vif et bref. {esp.2}Le sentiment, un état affectif plus durable, et plus réfléchi. "
        "{esp.3}La passion, une inclination exclusive, qui domine toute la vie. Et qu'on subit : le mot vient du latin pati, souffrir.",
        "{-esp}",
    ], vis={
        "nu": dict(type="nuage", items=["sensation", "perception", "émotion", "sentiment", "passion", "lyrisme", "spleen", "synesthésie", "sublime", "durée"]),
        "d_sp": dict(type="cols", g="Sensation", gq="l'impression reçue par un sens", d="Perception",
                     dq="l'esprit organise des sensations en objet", vs="≠", repere="Je reçois du vert, du brun… je perçois un arbre"),
        "esp": dict(type="cartes", items=[
            dict(ic="voix", t="L'émotion", q="un trouble vif et bref"),
            dict(ic="plume", t="Le sentiment", q="durable, réfléchi"),
            dict(ic="livre", t="La passion", q="exclusive, subie (*pati*, souffrir)")]),
    }),

    # ================================================================ XI. sujet type bac : l'interprétation
    dict(id="sujet", chap="Sujet type bac : l'interprétation", fond="livre", humeur="tension", beats=[
        "{epr}Passons à l'épreuve. {epr.1}Quatre heures, un texte. {epr.2}Une question d'interprétation, sur dix points, "
        "{epr.3}et un essai, sur dix points aussi. {epr.4}Si l'une est littéraire, l'autre est philosophique. Deux copies séparées.",
        "{-epr}{doc}Voici un sujet type bac. Le texte, tu en connais déjà le cœur : la cinquième promenade de Rousseau. Seize lignes. "
        "{doc.1}Le décor du soir, {doc.2}le bercement de l'eau, {doc.3}et la réflexion finale.",
        "{-doc}{exo}Première question, d'interprétation littéraire : comment Rousseau fait-il éprouver au lecteur le plaisir de sentir son existence ? "
        "Et la seconde, d'essai philosophique : peut-on être heureux sans penser ? Commençons par la première.",
        "{-exo}{doc2}{pa1}À toi. Le mot clé, c'est éprouver : on attend les moyens d'écriture, pas un résumé. Repère les mouvements avec les lignes, et prépare ton brouillon et ton plan.{pa1.stop}",
        "{-doc2}{-pa1}{brou}Correction. D'abord le brouillon, en tableau. {brou.1}Le bruit des vagues et l'agitation de l'eau, lignes deux et trois : une répétition du mot agitation. "
        "{brou.2}Le flux et reflux, ligne cinq : un rythme binaire, qui imite la vague. "
        "{brou.3}Qui me berçait, ligne onze : le promeneur redevient un enfant. {brou.g}Ensuite, on regroupe : trois idées, trois parties.",
        "{-brou}{exc}{intro}L'introduction. {intro.1}Le texte : une expérience singulière, au bord du lac de Bienne. "
        "{intro.2}Le paradoxe : un état fait d'absence de pensée… qu'il faut pourtant des mots, des phrases, une construction pour transmettre. "
        "{intro.3}D'où le problème : comment l'écriture fait-elle éprouver ce qui se passe en deçà de la pensée ? "
        "{intro.4}Et le plan, en trois temps.",
        "{-intro}{p1}Première partie : un décor qui capte les sens, lignes un à cinq. {p1.1}L'heure du soir, la descente, l'asile caché : une retraite hors du monde. "
        "L'imparfait d'habitude fait de la scène un rituel. "
        "{p1.2}Le paradoxe : l'agitation de l'eau chasse toute autre agitation. Une agitation régulière remplace l'agitation intérieure : c'est une substitution. "
        "{p1.3}Et la nuit le surprend sans qu'il s'en aperçoive : le lecteur entre dans un temps sans repères.",
        "{-p1}{p2}Deuxième partie : une phrase qui berce, lignes cinq à treize. {p2.1}Les rythmes binaires, les allitérations en r et en f, qui imitent le ressac ; "
        "la syntaxe ample retarde le verbe principal, comme une vague qui monte. "
        "{p2.2}Le sujet grammatical n'est plus je, mais l'eau : le moi devient passif, il se laisse faire. "
        "{p2.3}Une faible et courte réflexion affleure… puis s'efface dans l'uniformité du mouvement. Le lecteur suit la même pente.",
        "{-p2}{p3}Troisième partie : de la sensation à la vérité, lignes quatorze à seize. {p3.1}Le récit au passé devient une réflexion au présent de vérité générale, avec on. "
        "L'expérience devient universelle. "
        "{p3.2}La question rhétorique, la réponse par soustraction, et la comparaison audacieuse : comme Dieu. "
        "{p3.3}Mais la restriction, tant que cet état dure, rappelle sa fragilité : l'écriture fixe ce bonheur, parce qu'il ne dure pas.",
        "{-p3}{-exc}{conc1}En conclusion : il faut beaucoup d'art pour écrire ce qui se passe sans prendre la peine de penser. "
        "Et cette page annonce le lyrisme romantique, de Lamartine à Proust.",
        "{-conc1}",
    ], vis={
        "epr": dict(type="illu", nom="epreuve", x=180, y=110, w=940, h=500),
        "doc": dict(type="document", x=110, y=70, w=1080, taille=24,
                    chapeau="Rousseau se souvient de son séjour à l'île de Saint-Pierre, sur le lac de Bienne, en 1765.",
                    ref="Jean-Jacques Rousseau, Les Rêveries du promeneur solitaire, « Cinquième promenade » (rédigée vers 1777, publiée en 1782).",
                    lignes=[
                        "Quand le soir approchait je descendais des cimes de l'île et j'allais volontiers",
                        "m'asseoir au bord du lac sur la grève dans quelque asile caché ; là le bruit des vagues et",
                        "l'agitation de l'eau fixant mes sens et chassant de mon âme toute autre agitation la",
                        "plongeaient dans une rêverie délicieuse où la nuit me surprenait souvent sans que je",
                        "m'en fusse aperçu. Le flux et reflux de cette eau, son bruit continu mais renflé par",
                        "intervalles frappant sans relâche mon oreille et mes yeux, suppléaient aux mouvements",
                        "internes que la rêverie éteignait en moi et suffisaient pour me faire sentir avec plaisir",
                        "mon existence sans prendre la peine de penser. De temps à autre naissait quelque faible",
                        "et courte réflexion sur l'instabilité des choses de ce monde dont la surface des eaux",
                        "m'offrait l'image : mais bientôt ces impressions légères s'effaçaient dans l'uniformité",
                        "du mouvement continu qui me berçait, et qui sans aucun concours actif de mon âme ne",
                        "laissait pas de m'attacher au point qu'appelé par l'heure et par le signal convenu je ne",
                        "pouvais m'arracher de là sans effort.",
                        "[…] De quoi jouit-on dans une pareille situation ? De rien d'extérieur à soi, de rien",
                        "sinon de soi-même et de sa propre existence, tant que cet état dure on se suffit à",
                        "soi-même, comme Dieu."],
                    hl=[[1, 5], [5, 13], [14, 16]]),
        "exo": dict(type="exo", niveau="bac", titre="Rousseau, *Rêveries*, cinquième promenade",
                    enonce=["Le texte : le bord du lac de Bienne (16 lignes)."],
                    questions=["Interprétation littéraire : comment Rousseau fait-il éprouver au lecteur le plaisir de « sentir […] son existence » ?",
                               "Essai philosophique : peut-on être heureux sans penser ?"]),
        "doc2": dict(type="document", x=40, y=70, w=740, taille=16,
                     lignes=[
                        "Quand le soir approchait je descendais des cimes de l'île et j'allais volontiers",
                        "m'asseoir au bord du lac sur la grève dans quelque asile caché ; là le bruit des vagues et",
                        "l'agitation de l'eau fixant mes sens et chassant de mon âme toute autre agitation la",
                        "plongeaient dans une rêverie délicieuse où la nuit me surprenait souvent sans que je",
                        "m'en fusse aperçu. Le flux et reflux de cette eau, son bruit continu mais renflé par",
                        "intervalles frappant sans relâche mon oreille et mes yeux, suppléaient aux mouvements",
                        "internes que la rêverie éteignait en moi et suffisaient pour me faire sentir avec plaisir",
                        "mon existence sans prendre la peine de penser. De temps à autre naissait quelque faible",
                        "et courte réflexion sur l'instabilité des choses de ce monde dont la surface des eaux",
                        "m'offrait l'image : mais bientôt ces impressions légères s'effaçaient dans l'uniformité",
                        "du mouvement continu qui me berçait, et qui sans aucun concours actif de mon âme ne",
                        "laissait pas de m'attacher au point qu'appelé par l'heure et par le signal convenu je ne",
                        "pouvais m'arracher de là sans effort.",
                        "[…] De quoi jouit-on dans une pareille situation ? De rien d'extérieur à soi, de rien",
                        "sinon de soi-même et de sa propre existence, tant que cet état dure on se suffit à",
                        "soi-même, comme Dieu."]),
        "pa1": dict(type="pause", x=810, y=110, w=410, t="Les mouvements (avec les lignes), le brouillon, le plan.", sous="Mets sur pause, puis reprends."),
        "brou": dict(type="illu", nom="brouillon", x=110, y=130, w=860, h=470, rh=118, lignes=[
            ["« le bruit des vagues et l'agitation de l'eau » (l. 2-3)", "répétition : « agitation »", "une agitation régulière remplace l'agitation intérieure"],
            ["« Le flux et reflux » (l. 5)", "rythme binaire, allitérations", "la phrase imite la vague"],
            ["« qui me berçait » (l. 11)", "verbe du bercement", "le promeneur redevient un enfant"]]),
        "exc": dict(type="exo", mode="coin", niveau="bac", titre="L'interprétation",
                    donnees=["*Rêveries*, cinquième promenade"],
                    questions=["Comment Rousseau fait-il éprouver le plaisir de « sentir […] son existence » ?"]),
        "intro": dict(type="liste", titre="L'introduction", items=[
            "Le texte : une rêverie au bord du lac de Bienne", "Le paradoxe : écrire un état sans pensée",
            "Problème : comment faire éprouver ce qui est en deçà de la pensée ?", "Plan : le décor, le rythme, la vérité"],
            x=560, y=120, w=620),
        "p1": dict(type="liste", titre="I. Un décor qui capte les sens (l. 1-5)", items=[
            "Le soir, la descente, « quelque asile caché » : un rituel (imparfait)", "« l'agitation de l'eau » chasse « toute autre agitation »",
            "« la nuit me surprenait » : un temps sans repères"], x=560, y=140, w=620),
        "p2": dict(type="liste", titre="II. Une phrase qui berce (l. 5-13)", items=[
            "Rythmes binaires, allitérations en [r] et [f], verbe retardé", "Le sujet n'est plus « je » mais l'eau : le moi passif",
            "La réflexion affleure puis s'efface : « qui me berçait »"], x=560, y=140, w=620),
        "p3": dict(type="liste", titre="III. De la sensation à la vérité (l. 14-16)", items=[
            "Présent de vérité générale, pronom « on »", "Question rhétorique, soustraction, « comme Dieu »",
            "« tant que cet état dure » : l'écriture fixe un bonheur fragile"], x=560, y=140, w=620),
        "conc1": dict(type="def", terme="Conclusion", cles=["art"],
                      t="Il faut beaucoup d'art pour écrire ce qui se passe « sans prendre la peine de penser ».",
                      etape="Ouverture : le lyrisme romantique, de Lamartine à Proust.", x=190, y=210, w=900),
    }),

    # ================================================================ XII. sujet type bac : l'essai
    dict(id="essai", chap="Sujet type bac : l'essai", fond="livre", humeur="tension",
         retenir="On ne peut pas être heureux sans penser, mais on peut l'être en pensant autrement : non en se projetant hors du présent, mais en le reconnaissant. La pensée inquiète, mais c'est elle qui délivre des désirs et des peurs inutiles.",
         beats=[
        "{q_es}Seconde question, l'essai philosophique. Peut-on être heureux sans penser ?",
        "{-q_es}{ana}D'abord, définis les termes. {ana.1}Le bonheur : une satisfaction durable et complète. Pas un plaisir passager. "
        "{ana.2}Penser : réfléchir, juger… mais aussi se représenter le passé et l'avenir. "
        "{ana.3}D'où le problème. La pensée semble troubler le bonheur : elle inquiète, elle compare, elle prévoit. "
        "Mais un bonheur sans pensée serait-il encore le bonheur d'un homme, conscient de lui-même ?",
        "{-ana}{exe}{pa2}À toi. Mets sur pause, et cherche un plan en trois parties, avec une référence précise par argument. Appuie-toi sur le texte, sans réciter.{pa2.stop}",
        "{-exe}{-pa2}{e1}Correction. Première partie : la pensée, obstacle au bonheur. {e1.1}Pascal montre que nous ne nous tenons jamais au temps présent : "
        "nous pensons au passé et à l'avenir, si bien que nous ne vivons jamais. Rousseau, au contraire, décrit un présent qui dure. "
        "{e1.2}La conscience fait souffrir : savoir qu'on va mourir, se comparer. Le mal du siècle, chez Musset, est une maladie de la réflexion. "
        "{e1.3}D'où l'idéal du sentiment de l'existence : un bonheur sans désir ni crainte.",
        "{-e1}{e2}Deuxième partie : mais un bonheur sans pensée serait-il un bonheur humain ? {e2.1}L'état est fragile, tant que cet état dure, et Rousseau reconnaît qu'il pourrait détourner de la vie active. "
        "{e2.2}Sans conscience, pas de différence entre le bonheur et le simple bien-être : un animal repu est content, pas heureux. Le bonheur suppose de se savoir heureux. "
        "{e2.3}Et Kant, dans les Fondements de la métaphysique des mœurs, en mille sept cent quatre-vingt-cinq, montre que le bonheur est un idéal de l'imagination, non de la raison. "
        "La morale ne nous rend pas heureux : elle nous rend dignes de l'être.",
        "{-e2}{e3}Troisième partie : penser autrement pour être heureux. {e3.1}Épicure, dans la Lettre à Ménécée, distingue les désirs naturels et nécessaires des désirs vains. "
        "C'est par la réflexion qu'on atteint l'{!ataraxie}ataraxie : l'absence de trouble. "
        "{e3.2}Le texte lui-même le montre : l'instant vécu sans penser n'existe pour nous que parce que Rousseau le pense, et l'écrit. "
        "{e3.3}Et Bergson : la durée n'est pas l'absence de pensée, mais une pensée qui se laisse vivre, au lieu de tout découper.",
        "{-e3}{conc}Conclusion : on ne peut pas être heureux sans penser. Mais on peut l'être en pensant autrement : non plus en se projetant hors du présent, mais en le reconnaissant.",
        "{-conc}",
    ], vis={
        "q_es": dict(type="question", t="Peut-on être heureux sans penser ?"),
        "ana": dict(type="liste", titre="Définir, puis problématiser", items=[
            "Le bonheur : une satisfaction durable et complète", "Penser : réfléchir, juger, se représenter passé et avenir",
            "Problème : la pensée trouble le bonheur… mais sans elle, est-ce un bonheur humain ?"], x=170, y=170, w=960),
        "exe": dict(type="exo", niveau="bac", titre="L'essai philosophique", x=60, y=130, w=660,
                    enonce=["Appuie-toi sur le texte de Rousseau, puis sur des références précises, sans réciter."],
                    questions=["Peut-on être heureux sans penser ?"]),
        "pa2": dict(type="pause", x=790, y=110, w=410, t="Un plan en trois parties, une référence par argument.", sous="Mets sur pause, puis reprends."),
        "e1": dict(type="liste", titre="I. La pensée, obstacle au bonheur", items=[
            "Pascal : nous ne nous tenons jamais au temps présent", "La conscience fait souffrir : le mal du siècle (Musset, 1836)",
            "L'idéal : le sentiment de l'existence, sans désir ni crainte"], x=170, y=150, w=980),
        "e2": dict(type="liste", titre="II. Mais un bonheur sans pensée est-il humain ?", items=[
            "« tant que cet état dure » : un état fragile, loin de « la vie active »", "Un animal repu est content, pas heureux : se savoir heureux",
            "Kant (1785) : un idéal de l'imagination ; être digne d'être heureux"], x=170, y=150, w=980),
        "e3": dict(type="liste", titre="III. Penser autrement pour être heureux", items=[
            "Épicure, *Lettre à Ménécée* : trier les désirs, l'ataraxie", "Rousseau pense et écrit l'instant vécu : une sagesse",
            "Bergson : une pensée qui « se laisse vivre »"], x=170, y=150, w=980),
        "conc": dict(type="def", terme="Conclusion", cles=["autrement"],
                     t="On ne peut pas être heureux sans penser, mais on peut l'être en pensant autrement : en reconnaissant le présent.",
                     x=190, y=220, w=900),
    }),

    # ================================================================ XIII. les pièges
    dict(id="pieges", chap="Les pièges classiques", fond="livre", humeur="tension",
         retenir="Sensibilité ≠ émotion seule ; romantisme ≠ sentimentalité ; il a des précurseurs ; « Ô temps ! suspends ton vol » : la femme aimée ; le réalisme rend aussi la sensibilité ; sentir et penser ne s'opposent pas simplement.",
         beats=[
        "{pg}Faisons le tour des pièges. {pg.1}Un : réduire la sensibilité à l'émotion. Pense aussi à la sensation, au goût, et à la pitié.",
        "{pg.2}Deux : confondre romantisme et sentimentalité. Le romantisme est aussi une révolution des formes, et une pensée de l'histoire : Musset, Hugo.",
        "{pg.3}Trois : dire que le romantisme commence avec Lamartine. Il a des précurseurs : Rousseau, Goethe, Chateaubriand, Madame de Staël.",
        "{pg.4}Quatre : attribuer à Lamartine un vers qu'il ne met pas dans sa propre bouche. Ô temps, suspends ton vol, c'est la femme aimée qui le dit.",
        "{pg.5}Cinq : croire que le réalisme ignore la sensibilité. Flaubert la rend de l'intérieur, avec ironie.",
        "{pg.6}Et six : opposer simplement sentir et penser. Rousseau sent sans prendre la peine de penser… mais il écrit ensuite, avec une extrême précision, ce qu'il a senti.",
        "{-pg}",
    ], vis={
        "pg": dict(type="liste", titre="Les pièges classiques", items=[
            "Réduire la sensibilité à l'émotion", "Confondre romantisme et « sentimentalité »",
            "Le romantisme a des précurseurs (Rousseau, Goethe, Chateaubriand, Mme de Staël)",
            "« Ô temps ! suspends ton vol » : c'est la femme aimée qui parle", "Le réalisme rend aussi la sensibilité (Flaubert)",
            "Sentir et penser ne s'opposent pas simplement"],
            marques=["☞"] * 6, x=150, y=110, w=1000),
    }),

    # ================================================================ XIV. récapitulatif
    dict(id="recap", chap="Ce qu'il faut savoir pour le bac", fond="livre", humeur="lumiere", beats=[
        "{fr}Récapitulons, avec les auteurs de cette entrée. {fr.1}Rousseau, la pitié et le sentiment de l'existence. {fr.2}Goethe, Werther. "
        "{fr.3}Kant, le beau et le sublime. {fr.4}Lamartine, Le Lac. {fr.5}Musset, le mal du siècle. "
        "{fr.6}Baudelaire, les correspondances. {fr.7}Rimbaud, le voyant. {fr.8}Bergson, la durée et le mot brutal. "
        "{fr.9}Et Proust, la madeleine et le style.",
        "{-fr}{cm}En une image. {cm.1}Sentir : la pitié, le sentiment de l'existence, les correspondances. {cm.2}Chanter : le lyrisme, le mal du siècle, le spleen. "
        "{cm.3}Raconter : le discours indirect libre, la mémoire involontaire. {cm.4}Et penser : le goût, le sublime, la durée, le langage.",
        "{-cm}{bac}Voici ce que le bac peut te demander, à cocher. {bac.1}Distinguer les quatre sens du mot sensibilité. "
        "{bac.2}Expliquer le sentiment de l'existence chez Rousseau. {bac.3}Analyser un texte lyrique, ou un paysage état d'âme. "
        "{bac.4}Définir les correspondances, et la synesthésie. {bac.5}Reconnaître le discours indirect libre. "
        "{bac.6}Et discuter : le langage commun peut-il dire l'expérience singulière ? Avec Bergson, Proust et Wittgenstein.",
        "Si tu sais faire ces six choses, cette entrée est à toi. Le cours, les textes clés, le QCM et la fiche à imprimer sont sur le site : "
        "le lien est dans la description. Et pour vérifier tout de suite, un quiz sur cette vidéo t'y attend aussi.",
        "{-bac}",
    ], vis={
        "fr": dict(type="frise", items=[
            dict(nom="Rousseau", d=1755, img="rousseau", q="la pitié, l'existence"),
            dict(nom="Goethe", d=1774, img="goethe", q="*Werther*"),
            dict(nom="Kant", d=1790, img="kant", q="le sublime"),
            dict(nom="Lamartine", d=1820, img="lamartine", q="« Le Lac »"),
            dict(nom="Musset", d=1836, img="musset", q="le mal du siècle"),
            dict(nom="Baudelaire", d=1857, img="baudelaire", q="les correspondances"),
            dict(nom="Rimbaud", d=1871, img="rimbaud", q="le voyant"),
            dict(nom="Bergson", d=1889, img="bergson", q="la durée"),
            dict(nom="Proust", d=1913, img="proust", q="la madeleine")]),
        "cm": dict(type="carte", centre="SENTIR · DIRE", branches=[
            dict(t="Sentir", items=["Rousseau : la pitié (1755)", "le sentiment de l'existence", "Baudelaire : les correspondances"]),
            dict(t="Chanter", items=["le lyrisme : « Le Lac » (1820)", "le mal du siècle (1802, 1836)", "le spleen"]),
            dict(t="Raconter", items=["Flaubert : le discours indirect libre", "Proust : la mémoire involontaire", "le flux de conscience"]),
            dict(t="Penser", items=["Kant : beau, sublime (1790)", "Bergson : la durée (1889)", "Wittgenstein : l'usage public"])]),
        "bac": dict(type="liste", titre="Pour le bac · à cocher", items=[
            "Les quatre sens du mot « sensibilité »", "Le sentiment de l'existence (Rousseau)", "Un texte lyrique, un paysage état d'âme",
            "Correspondances et synesthésie", "Reconnaître le discours indirect libre",
            "Le langage commun peut-il dire le singulier ? (Bergson, Proust, Wittgenstein)"], marques=["✓"] * 6, x=170, y=110, w=980),
    }),
]

QUIZ = [
    dict(q="Lequel des sens du mot « sensibilité » correspond à la pitié ?", r=["le sens physique", "le sens esthétique", "le sens moral"],
         ok=2, ex="La pitié est une sensibilité à la souffrance d'autrui : c'est la sensibilité morale (Rousseau, Condorcet).", voir="sens"),
    dict(q="Que soutient Diderot dans le Paradoxe sur le comédien ?", r=["le grand acteur n'éprouve pas ce qu'il joue", "seul l'acteur sensible émeut le public", "le comédien doit improviser"],
         ok=0, ex="C'est la maîtrise, et non la sensibilité, qui émeut : un contrepoint aux « droits de la sensibilité ».", voir="dide"),
    dict(q="Où se déroule l'expérience de la cinquième promenade des Rêveries ?", r=["au lac du Bourget", "sur l'île de Saint-Pierre, au lac de Bienne", "à Ermenonville"],
         ok=1, ex="Rousseau y séjourne en 1765 ; le lac du Bourget est celui de Lamartine.", voir="c_flux"),
    dict(q="Dans « Le Lac » (1820), qui prononce « Ô temps ! suspends ton vol » ?", r=["le poète lui-même", "la femme aimée, dont le poète rapporte les paroles", "le lac personnifié"],
         ok=1, ex="Les strophes sont entre guillemets : le poème cite une voix absente.", voir="lac"),
    dict(q="Selon Musset, la « maladie du siècle » vient…", r=["des blessures historiques de 93 et de 1814", "de l'industrialisation", "de la lecture des romans"],
         ok=0, ex="« Le peuple qui a passé par 93 et par 1814 porte au cœur deux blessures. »", voir="c_conf"),
    dict(q="« Des parfums… doux comme les hautbois » : c'est…", r=["une synesthésie", "un chiasme", "une épanorthose"],
         ok=0, ex="L'odorat est décrit par l'ouïe : une association de sensations de sens différents.", voir="cor"),
    dict(q="Pour Baudelaire, la modernité est…", r=["l'éternel et l'immuable", "le transitoire, le fugitif, le contingent, la moitié de l'art", "le progrès technique"],
         ok=1, ex="Le Peintre de la vie moderne (1863) : l'autre moitié de l'art est l'éternel et l'immuable.", voir="c_mod"),
    dict(q="Le discours indirect libre consiste à…", r=["citer entre guillemets les paroles d'un personnage", "rapporter ses pensées sans verbe introducteur ni guillemets", "faire parler le narrateur à la première personne"],
         ok=1, ex="Flaubert fait entendre la conscience d'Emma ou de Frédéric dans la voix du narrateur.", voir="dil"),
    dict(q="Dans l'épisode de la madeleine, le souvenir revient…", r=["après une longue enquête logique", "par une sensation, sans effort de la mémoire volontaire", "grâce à un récit de sa mère"],
         ok=1, ex="C'est la mémoire involontaire : le goût fait renaître Combray.", voir="mad"),
    dict(q="Pour Bergson, que fait « le mot brutal » ?", r=["il exprime parfaitement nos sentiments", "il traduit la durée", "il recouvre les impressions délicates de la conscience individuelle"],
         ok=2, ex="Il retient « ce qu'il y a de stable, de commun et […] d'impersonnel » et écrase la nuance singulière.", voir="bru"),
]

CREDITS = [
    "Textes cités d'après les éditions du domaine public (Wikisource), orthographe modernisée pour Rousseau et Lamartine ; "
    "vers cités un par un.",
    "Portraits : Rousseau (Maurice Quentin de La Tour, 1753) ; Goethe (Joseph Karl Stieler, 1828) ; Lamartine (François Gérard) ; Chateaubriand (Anne-Louis Girodet) ; Musset (Charles Landelle, musée d'Orsay) ; "
    "Baudelaire (photographie d'Étienne Carjat, vers 1862) ; Rimbaud (photographie d'Étienne Carjat, vers 1871) ; Flaubert (photographie de Nadar) ; Proust (photographie d'Otto Wegener, 1895) ; "
    "Kant (portrait anonyme, XVIIIᵉ s.) ; Bergson : domaine public, Wikimedia Commons.",
    "Planches : Moreau le Jeune, illustration pour *Julie ou la Nouvelle Héloïse* (BnF) ; Gustave Courbet, *La Vague* (vers 1869) ; "
    "Camille Corot, *Souvenir de Mortefontaine* (1864, Louvre) ; William Turner, *Pluie, vapeur et vitesse* (1844, National Gallery) ; "
    "Caspar David Friedrich, *Le Voyageur contemplant une mer de nuages* (vers 1818, Kunsthalle de Hambourg) : domaine public.",
    "Illustrations, schémas et sujet corrigé : faits pour le site. Polices : EB Garamond et Exlibris Titrage (d'après IM FELL), sous licence SIL OFL.",
]
