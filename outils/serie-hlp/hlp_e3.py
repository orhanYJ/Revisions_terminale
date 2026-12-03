"""HLP, entrée III (semestre 1) : « Les métamorphoses du moi » — le cours en vidéo (site « Ex libris »).

Même chaîne et même identité que la vidéo pilote hlp_e1.py : outils/serie-philo/generer.py, voix clonée, calage des visuels
sur les mots ; moteur hlp/serie/moteur.js (le livre ancien enluminé) ; illustrations propres à la vidéo dans
hlp/serie/illu-hlp-e3.js (le morceau de cire, les trois instances de Freud, le glissement des pronoms chez Hugo,
l'instrument de Rimbaud ; frise, épreuve et brouillon repris du pilote).
Contenu : l'entrée « e3 » du site (outils/specialites/hlp/src/data-e3.js), rien au-delà ; la méthode de l'épreuve vient de
la page « L'épreuve » (comme dans le pilote), le sujet type bac et son corrigé, de l'onglet « Sujet type bac » de l'entrée.
Citations : celles du site, mot pour mot (textes du domaine public d'après Wikisource ; Sartre, protégé : une réplique
courte et des thèses résumées). Ce qui dépasse le programme est dit « pour aller plus loin ».

Usage : PYTHONPATH=outils/serie-hlp python3 outils/serie-philo/verifier.py hlp_e3
        SERIE_MOTEUR=muet PYTHONPATH=outils/serie-hlp python3 outils/serie-philo/generer.py hlp_e3   (brouillon sans voix)
        python3 outils/serie-philo/chevauchements.py hlp-e3 ; python3 outils/serie-philo/fermer.py hlp_e3

POINTS À FAIRE VÉRIFIER PAR LE CONTRÔLEUR (repris du site) :
- Augustin, Confessions, IV, 4 : « Je suis devenu pour moi-même une énigme » (traduction libre de « factus eram ipse mihi
  magna quaestio » ; contrôle : présentée comme « formule souvent citée », le texte du programme n'ayant pas pu être relu).
- Pascal, Pensées (1670) : « Le moi est haïssable » ; « Qu'est-ce que le moi ? » (la fenêtre, la petite vérole).
- Montaigne : avis « Au lecteur » (1580) ; III, 2 « Du repentir » (livre III : 1588) ; « branloire pérenne » ;
  II, 18 « Du démentir » ; « chaque homme porte la forme entière de l'humaine condition » (III, 2).
- Descartes : Discours 1637 ; Méditation seconde 1641 (« Je suis, j'existe… », « une chose qui pense », la cire).
- Hume 1739 (le faisceau) ; Locke 1694 (identité personnelle, chapitre ajouté à la 2e édition de l'Essai).
- Rousseau, Confessions : livres I-VI 1782, VII-XII 1789 ; « brisé le moule » ; « J'ai dit le bien et le mal avec la même
  franchise » ; « quelque ornement indifférent » ; le ruban volé et Marion (livre II).
- Hugo, préface des Contemplations (Guernesey, mars 1856) ; Léopoldine (1843) ; exil depuis 1851.
- Musset, Lorenzaccio (1834), III, 3 ; Stendhal, Souvenirs d'égotisme (1832) ; Chateaubriand, Mémoires (1849-1850).
- Nerval, « El Desdichado » (1854), Aurélia (1855) ; Baudelaire, « L'Héautontimorouménos » ; Stevenson 1886 ;
  Maupassant, Le Horla 1887, 14 août ; cours de Charcot.
- Rimbaud : 13 mai 1871 à Izambard, 15 mai à Demeny ; « La première étude… » ; « long, immense et raisonné dérèglement
  de tous les sens » ; « du Moi que la signification fausse » ; lettre à Demeny publiée en 1912.
- Nietzsche, Par-delà bien et mal (1886) § 17 ; Gai Savoir § 270 (1882, trad. Albert) ; Pindare.
- Freud 1900 (paru fin 1899), 1901, 1917 (« pas maître dans sa propre maison »), 1923 ; Bergson 1889.
- Pirandello 1926 ; Kafka 1915 ; Sartre 1943, 1944 ; sujet zéro (Rivière à Artaud, 8 juin 1924).
- Amiel (Journal, 1882-1884) ; Leiris (L'Âge d'homme, 1939 ; préface de 1946) ; Lejeune 1975 ; Ricœur 1990.
- Images : Dürer, Melencolia I (1514) ; Caravage, Narcisse ; Rembrandt, autoportraits (vers 1628 et 1669) ; Botticelli,
  Saint Augustin (1480) ; Brouillet, Une leçon clinique à la Salpêtrière (1887) ; page de titre de la Traumdeutung.
"""

SITE = "hlp"
CODE = "hlp-e3"
NOTION = "Les métamorphoses du moi"
NUM = 3
TITRE = "Les métamorphoses du moi"
SUIVANT = "Entrée IV · La création, la continuité et les ruptures"
RYTHME = "vivant"
# noms propres et mots rares : graphie donnée à la voix seulement (texte affiché et sous-titres inchangés)
PRONONCIATION = {"Montaigne": "Montègne", "Descartes": "Dékarte", "Hume": "Hioum", "Locke": "Lok", "Pascal": "Pascal",
                 "Lorenzaccio": "Lorenzatchio", "Lorenzo": "Lorenzo", "Musset": "Mussé", "Médicis": "Médicisse",
                 "Stendhal": "Stindal", "Chateaubriand": "Chatobrian", "Nerval": "Nèrval", "Desdichado": "Dèsditchado",
                 "Phébus": "Fébusse", "Lusignan": "Luzignan", "Baudelaire": "Bodlèr",
                 "Héautontimorouménos": "Éautontimorouménosse", "Stevenson": "Stivennsonne", "Jekyll": "Djékil",
                 "Hyde": "Haïde", "Maupassant": "Mopassan", "Horla": "Orla", "Charcot": "Charco", "Rimbaud": "Rinbo",
                 "Izambard": "Izambar", "Demeny": "Deumeuni", "Nietzsche": "Nitche", "Freud": "Froïde",
                 "Bergson": "Bergsonne", "Pirandello": "Pirandèllo", "Kafka": "Kafka", "Leiris": "Lèriss",
                 "Ricœur": "Rikeur", "Amiel": "Amièl", "Guernesey": "Guèrnezè", "Léopoldine": "Léopoldine",
                 "Dürer": "Durère", "Melencolia": "Mélencolia", "Darwin": "Darouine", "Artaud": "Arto",
                 "Pindare": "Pindare", "Charleville": "Charlevil", "Aurélia": "Orélia", "persona": "pèrsona",
                 "Marion": "Marion", "Hugo": "Hugo", "Copernic": "Copernik", "égotisme": "égotisme",
                 "Térence": "Térance", "Caravage": "Caravage", "Rembrandt": "Rembrantt", "Doppelgänger": "Doppelguèngueur",
                 "Proust": "Proust", "Vallès": "Valèsse", "surmoi": "surmoi"}

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="livre", humeur="mystere", carton=False, beats=[
        "{tab_nar}{q1}Quand tu dis « moi », de quoi parles-tu, au juste ?",
        "De ton corps ? De tes souvenirs ? De ton caractère ? De l'image que les autres ont de toi ? "
        "Le mot paraît simple. On l'emploie cent fois par jour. Et pourtant, dès qu'on le regarde de près, il se dérobe.",
        ("P", 0.5),
        "{-q1}{-tab_nar}{par}Voilà le problème de cette entrée. {par.1}Le moi est-il une chose stable, qu'on pourrait connaître une fois pour toutes ? "
        "{par.2}Ou bien un flux qui change sans cesse, un masque social, un récit ? "
        "{par.3}Et surtout : à quelle connaissance de nous-mêmes sommes-nous capables d'accéder ? C'est la question même du programme.",
        "{-par}{plan}On va suivre un chemin. {plan.1}D'abord, les mots : moi, sujet, personne, individu. "
        "{plan.2}Puis l'héritage : Montaigne, qui peint le passage, et Descartes, qui trouve un point fixe. "
        "{plan.3}Rousseau, qui veut se montrer tout entier. "
        "{plan.4}Le moi romantique : exhibé, élargi, masqué. "
        "{plan.5}Le moi divisé : le double, la folie, et Rimbaud. "
        "{plan.6}Le soupçon : Nietzsche, Freud, Bergson, et le vingtième siècle. "
        "{plan.7}Et pour finir, le bac : écrire sur soi, un sujet corrigé, et les pièges.",
        "{-plan}{titre}",
        ("P", 3.4),
    ], vis={
        "tab_nar": dict(type="tableau", img="e3-narcisse", fond=True, sombre=True, de=[1.0, .5, .55], a=[1.3, .5, .7],
                        legende="Caravage, *Narcisse*, vers 1597-1599 (Galerie nationale d'art ancien, Rome)"),
        "q1": dict(type="question", t="Quand tu dis « moi », de quoi parles-tu ?"),
        "par": dict(type="liste", titre="Le problème", items=[
            "Une chose stable, connaissable une fois pour toutes ?", "Ou un flux, un masque, un récit ?",
            "Que pouvons-nous connaître de nous-mêmes ?"], marques=["I", "II", "☞"], x=170, y=170, w=940),
        "plan": dict(type="liste", titre="Le chemin", items=[
            "Les mots : moi, sujet, personne, individu", "Montaigne et Descartes : le passage, le point fixe",
            "Rousseau : se montrer tout entier", "Le moi romantique : exhibé, élargi, masqué",
            "Le moi divisé : le double, la folie, Rimbaud", "Le soupçon : Nietzsche, Freud, Bergson, le XX^{e} siècle",
            "Le bac : écrire sur soi, un sujet corrigé, les pièges"], x=190, y=96, w=900),
        "titre": dict(type="titre", sur="HLP · Semestre 1 · Entrée III", t="Les métamorphoses du moi",
                      sous="Le cours complet, de Montaigne à Freud"),
    }),

    # ================================================================ I. les mots
    dict(id="mots", chap="Qu'appelle-t-on le « moi » ?", fond="livre", humeur="calme",
         retenir="Moi (ce que je suis pour moi) ≠ sujet (qui pense, agit) ≠ personne (être moral, responsable ; *persona*, le masque) ≠ individu (être singulier). Pascal : « Le moi est haïssable » ; on n'aime jamais que des qualités.",
         beats=[
        "{nu}Commençons par mettre de l'ordre dans les mots. Car dans une copie, les confondre coûte des points.",
        "{-nu}{quat}{quat.1}Le moi, c'est l'ensemble de ce que je suis pour moi-même : mon caractère, mes souvenirs, mes désirs. "
        "{quat.2}Le sujet, c'est celui qui pense, qui perçoit, qui agit. Le « je » de la phrase. "
        "{quat.3}La personne, c'est le moi en tant qu'être moral et juridique : celui qui est responsable. "
        "{quat.4}Et l'individu, c'est l'être singulier, indivisible, distinct des autres.",
        "{-quat}{d_pers}Un détail étonnant. En latin, persona désignait le masque de l'acteur. "
        "La personne a donc d'abord été… un {!rôle}rôle. Garde ça en tête : le masque reviendra.",
        "{-d_pers}{tab_aug}La question n'est pas neuve. Vers l'an quatre cent, saint Augustin écrit ses Confessions. "
        "Une formule, souvent citée, résume son trouble.",
        ("C", "Je suis devenu pour moi-même une énigme", "c_aug"),
        "{-tab_aug}{-c_aug}{pas}Au dix-septième siècle, Pascal va plus loin. Dans les Pensées, publiées en mille six cent soixante-dix, il écrit :",
        ("C", "Le moi est haïssable", "c_has"),
        "Haïssable, parce que le moi se fait le centre de tout.",
        "{-c_has}{-pas}{fen}Et Pascal pose une autre question : qu'est-ce que le moi ? {fen.1}Un homme se met à la fenêtre pour voir les passants. "
        "Si je passe par là, il ne s'est pas mis là pour me voir. "
        "{fen.2}Et celui qui aime quelqu'un pour sa beauté ? La petite vérole peut défigurer cette personne sans la tuer. Alors il cessera de l'aimer. "
        "{fen.3}Même chose pour le jugement, ou la mémoire : on peut les perdre. "
        "{fen.4}Conclusion : on n'aime jamais que des qualités. Le moi lui-même échappe.",
        "{-fen}",
    ], vis={
        "nu": dict(type="nuage", items=["moi", "sujet", "personne", "individu", "conscience", "identité"]),
        "quat": dict(type="liste", titre="Quatre mots voisins", items=[
            "Le **moi** : ce que je suis pour moi-même", "Le **sujet** : celui qui pense, perçoit, agit",
            "La **personne** : l'être moral et juridique, responsable", "L'**individu** : l'être singulier, indivisible"],
            marques=["I", "II", "III", "IV"], x=170, y=150, w=960),
        "d_pers": dict(type="def", terme="Persona", cles=["masque"],
                       t="En latin, le masque de l'acteur : la personne a d'abord été un rôle.", x=190, y=230, w=900),
        "tab_aug": dict(type="tableau", img="e3-augustin", fond=True, sombre=True, de=[1.0, .5, .3], a=[1.25, .6, .3],
                        legende="Sandro Botticelli, *Saint Augustin dans son cabinet de travail*, 1480, détail (église d'Ognissanti, Florence)"),
        "c_aug": dict(type="cit", a="Saint Augustin", o="Confessions", ref="IV, 4 · traduction libre de « factus eram ipse mihi magna quaestio »", x=200, y=220, w=880),
        "pas": dict(type="portrait", annee=1623, img="pascal", nom="Blaise Pascal", dates="1623 – 1662",
                    legende="*Pensées* (publiées en 1670)"),
        "c_has": dict(type="cit", a="Pascal", o="Pensées", x=640, y=250, w=520),
        "fen": dict(type="liste", titre="Pascal : « Qu'est-ce que le moi ? »", items=[
            "L'homme à la fenêtre ne s'y est pas mis pour me voir", "Aimer pour la beauté : la petite vérole la tue, pas la personne",
            "Le jugement, la mémoire : on peut les perdre", "On n'aime que des qualités : le moi échappe"],
            marques=["I", "II", "III", "☞"], x=170, y=150, w=960),
    }),

    # ================================================================ II. Montaigne
    dict(id="montaigne", chap="Montaigne : je peins le passage", fond="livre", humeur="lumiere",
         retenir="Montaigne invente l'autoportrait : « je suis moi-même la matière de mon livre » (1580). Mais le moi change : « Je ne peins pas l'être. Je peins le passage » (*Essais*, III, 2).",
         beats=[
        "{mont}Seizième siècle. Michel de Montaigne s'est retiré dans sa tour, et il écrit les Essais. "
        "Dès l'avis au lecteur, en mille cinq cent quatre-vingts, il prévient :",
        ("C", "je suis moi-même la matière de mon livre", "c_mat"),
        "C'est l'invention de l'{!autoportrait}autoportrait littéraire.",
        "{-mont}{-c_mat}{tab_rj}Mais quel moi peindre ? Regarde ces deux visages. Rembrandt jeune… "
        "{-tab_rj}{tab_rv}… et Rembrandt vieux. Le même homme ? Oui. Et pourtant, tout a changé.",
        "{-tab_rv}{tab_rv2}Montaigne l'a compris. Le monde, dit-il, est une {!branloire pérenne}« branloire pérenne » : une balançoire perpétuelle. Et le moi aussi bouge. "
        "D'où cette phrase célèbre, au livre trois, dans le chapitre « Du repentir ».",
        ("C", "Je ne peins pas l'être. Je peins le passage : non un passage d'âge en autre, ou, comme dit le peuple, de sept en sept ans, mais de jour en jour, de minute en minute.", "c_pas"),
        "{-tab_rv2}{-c_pas}{ana_mo}Regarde comment c'est écrit. {ana_mo.1}Deux phrases brèves, en parallélisme : je ne peins pas… je peins. L'être, immobile, contre le passage, mouvant. "
        "{ana_mo.2}Puis une correction : non… mais. "
        "{ana_mo.3}Et une gradation vers le plus petit : de jour en jour, de minute en minute. On entend l'instabilité même.",
        "{-ana_mo}{enj}Et l'enjeu ? {enj.1}Si le moi change sans cesse, se connaître ne peut pas consister à saisir une essence. "
        "{enj.2}Il faut suivre ses variations. {enj.3}L'écriture de soi devient un essai, au sens propre : une tentative, toujours reprise.",
        "{-enj}",
    ], vis={
        "mont": dict(type="portrait", annee=1533, img="montaigne", nom="Michel de Montaigne", dates="1533 – 1592",
                     legende="*Essais* (1580, 1588, 1595)"),
        "c_mat": dict(type="cit", a="Montaigne", o="Essais", ref="« Au lecteur » (orthographe modernisée)", x=640, y=220, w=520),
        "tab_rj": dict(type="tableau", img="e3-rembrandt-jeune", de=[1.0, .5, .4], a=[1.15, .5, .38],
                       legende="Rembrandt, *Autoportrait*, vers 1628 (Rijksmuseum, Amsterdam)"),
        "tab_rv": dict(type="tableau", img="e3-rembrandt-vieux", de=[1.0, .5, .4], a=[1.15, .5, .38],
                       legende="Rembrandt, *Autoportrait à l'âge de 63 ans*, 1669 (National Gallery, Londres)"),
        "tab_rv2": dict(type="tableau", img="e3-rembrandt-vieux", fond=True, sombre=True, de=[1.15, .5, .38], a=[1.3, .5, .36],
                        legende="Rembrandt, *Autoportrait à l'âge de 63 ans*, 1669 (National Gallery, Londres)"),
        "c_pas": dict(type="cit", a="Montaigne", o="Essais", ref="III, 2, « Du repentir » (orthographe modernisée)", x=200, y=150, w=900,
                      hl="Je peins le passage"),
        "ana_mo": dict(type="liste", titre="Comment c'est écrit", items=[
            "Le parallélisme : « Je ne peins pas… Je peins… »", "La correction : « non… mais… »",
            "La gradation : « de jour en jour, de minute en minute »"], marques=["I", "II", "III"], x=170, y=170, w=960),
        "enj": dict(type="liste", titre="L'enjeu", items=[
            "Le moi change : pas d'essence à saisir", "Se connaître, c'est suivre ses variations",
            "Écrire, c'est « essayer » : une tentative toujours reprise"], marques=["I", "II", "☞"], x=170, y=170, w=960),
    }),

    # ================================================================ III. Descartes
    dict(id="descartes", chap="Descartes : le moi qui pense", fond="livre", humeur="tension",
         retenir="Descartes : « Je pense, donc je suis » (*Discours de la méthode*, 1637) ; le moi est « une chose qui pense » (*Méditations*, 1641), une substance connue par la conscience avant le corps (la cire).",
         beats=[
        "{desc}Au siècle suivant, René Descartes cherche exactement l'inverse : un point fixe.",
        "En mille six cent trente-sept, dans le Discours de la méthode, il décide de douter de tout. Des sens, qui nous trompent. Des rêves. Même des mathématiques. "
        "Mais au fond du doute, une chose résiste.",
        ("C", "Je pense, donc je suis", "c_cog"),
        "{-c_cog}Quatre ans plus tard, en mille six cent quarante et un, la deuxième des Méditations métaphysiques précise :",
        ("C", "Je suis, j'existe, cela est certain ; mais combien de temps ? autant de temps que je pense", "c_ex"),
        "{-desc}{-c_ex}{d_chose}Qu'est-ce que je suis, alors ? Descartes répond : {!une chose qui pense}une chose qui pense. "
        "Le moi est une {!substance}substance, connue par la conscience, avant même le corps.",
        "{-d_chose}{cire}Pour le montrer, il prend un exemple très concret. {cire.1}Un morceau de cire, tiré de la ruche. Il est froid, dur, il garde l'odeur des fleurs. "
        "{cire.2}Approche-le du feu. Il fond. Il change de forme, d'odeur, de couleur. "
        "{cire.3}Pour les sens, plus rien n'est pareil. "
        "{cire.4}Et pourtant, je dis que c'est la même cire. Ce n'est pas l'œil qui le sait : c'est l'esprit. "
        "Conclusion : l'esprit se connaît plus facilement que le corps.",
        "{-cire}{md}Tu vois le contraste ? {md.g}Montaigne : un moi qui change, qu'on suit au fil de l'écriture. "
        "{md.d}Descartes : un moi qui pense, certain de lui-même. "
        "{md.1}Mais attention au piège. N'en fais pas une opposition simple entre littérature et philosophie. Montaigne pense. Et Descartes écrit à la première personne.",
        "{-md}{hume}Pour aller plus loin. En mille sept cent trente-neuf, l'Écossais David Hume répond à Descartes. "
        "Quand je regarde en moi, dit-il, je ne trouve jamais un « moi ». Seulement des perceptions particulières : chaud, froid, plaisir… "
        "Le moi ne serait qu'un {!faisceau}faisceau de perceptions qui se succèdent.",
        "{hume.1}Et avant lui, en mille six cent quatre-vingt-quatorze, Locke avait fondé l'identité personnelle sur la conscience et la mémoire.",
        "{-hume}",
    ], vis={
        "desc": dict(type="portrait", annee=1596, img="descartes", nom="René Descartes", dates="1596 – 1650",
                     legende="*Discours de la méthode* (1637), *Méditations métaphysiques* (1641)"),
        "c_cog": dict(type="cit", a="Descartes", o="Discours de la méthode", ref="1637, IV^{e} partie", x=640, y=250, w=520),
        "c_ex": dict(type="cit", a="Descartes", o="Méditations métaphysiques", ref="Méditation seconde (1641)", x=640, y=170, w=520),
        "d_chose": dict(type="def", terme="Une chose qui pense", cles=["substance"],
                        t="Pour Descartes, le moi est une substance pensante, connue par la conscience avant le corps.",
                        x=190, y=220, w=900),
        "cire": dict(type="illu", nom="cire", x=150, y=90, w=980, h=560),
        "md": dict(type="cols", g="Montaigne", gq="un moi qui change : « le passage »", d="Descartes",
                   dq="un moi qui pense : un point fixe", vs="≠", repere="Piège : Montaigne pense, Descartes écrit « je »"),
        "hume": dict(type="def", terme="Un faisceau de perceptions", plus=True, cles=["faisceau"],
                     t="Hume (*Traité de la nature humaine*, 1739) : en moi, je ne trouve que des perceptions qui se succèdent.",
                     etape="Locke (1694) : l'identité personnelle tient à la conscience et à la mémoire.", x=190, y=200, w=900),
    }),

    # ================================================================ IV. Rousseau
    dict(id="rousseau", chap="Rousseau : se montrer tout entier", fond="livre", humeur="lumiere",
         retenir="Rousseau, *Confessions* (1782-1789) : l'autobiographie moderne, fondée sur la singularité et la sincérité. Mais la sincérité n'est pas la vérité : on peut être sincère et se tromper sur soi.",
         beats=[
        "{rou}Au dix-huitième siècle, Jean-Jacques Rousseau, attaqué de toutes parts, veut répondre à ses ennemis en se montrant tel qu'il est. "
        "Ce sont les Confessions. Elles paraissent après sa mort : les six premiers livres en mille sept cent quatre-vingt-deux, les six derniers en mille sept cent quatre-vingt-neuf. "
        "Écoute l'ouverture.",
        "{-rou}",
        ("C", "Je forme une entreprise qui n'eut jamais d'exemple, et dont l'exécution n'aura point d'imitateur. Je veux montrer à mes semblables un homme dans toute la vérité de la nature, et cet homme, ce sera moi.", "c_ent"),
        "{-c_ent}Et il enchaîne :",
        ("C", "Moi seul. Je sens mon cœur, et je connais les hommes. Je ne suis fait comme aucun de ceux que j'ai vus ; j'ose croire n'être fait comme aucun de ceux qui existent. Si je ne vaux pas mieux, au moins je suis autre.", "c_seul"),
        "{-c_seul}{ana_r}Regarde l'écriture. {ana_r.1}Des hyperboles : jamais d'exemple, point d'imitateur. "
        "{ana_r.2}Le mot décisif est retardé, « ce sera moi », puis relancé par une phrase nominale : « Moi seul ». "
        "{ana_r.3}L'anaphore du « je ». {ana_r.4}Et une chute paradoxale : au moins je suis autre. La singularité devient une valeur.",
        "{-ana_r}{deux}Rousseau fonde ainsi l'{!autobiographie}autobiographie moderne sur deux idées. "
        "{deux.g}La singularité : la nature, dit-il, a brisé le moule dans lequel elle l'a jeté. "
        "{deux.d}Et la sincérité : « J'ai dit le bien et le mal avec la même franchise ».",
        "{-deux}{rub}Un épisode le montre. {rub.1}Au livre deux, Rousseau, jeune laquais, vole un ruban. "
        "{rub.2}Il accuse une servante, Marion. {rub.3}Elle est renvoyée. {rub.4}Il dit n'avoir jamais pu se pardonner ce mensonge. "
        "L'autobiographie se fait aveu, et examen de conscience.",
        "{-rub}{n_sinc}Mais attention. Rousseau avoue aussi les trous de sa mémoire. Il a pu employer, dit-il, « quelque ornement indifférent » pour « remplir un vide ». "
        "Retiens bien la leçon : la {!sincérité}sincérité n'est pas la vérité. On peut être sincère, et se tromper sur soi.",
        "{-n_sinc}",
    ], vis={
        "rou": dict(type="portrait", annee=1712, img="rousseau", nom="Jean-Jacques Rousseau", dates="1712 – 1778",
                    legende="*Les Confessions* (1782, 1789)"),
        "c_ent": dict(type="cit", a="Rousseau", o="Les Confessions", ref="livre I", x=200, y=150, w=900, hl="ce sera moi"),
        "c_seul": dict(type="cit", a="Rousseau", o="Les Confessions", ref="livre I", x=200, y=130, w=900, hl="au moins je suis autre"),
        "ana_r": dict(type="liste", titre="Comment c'est écrit", items=[
            "Les hyperboles : « jamais d'exemple », « point d'imitateur »", "Le mot retardé, puis relancé : « Moi seul. »",
            "L'anaphore du « je »", "La chute : « au moins je suis autre »"], marques=["I", "II", "III", "☞"], x=170, y=150, w=960),
        "deux": dict(type="cols", g="Singularité", gq="la nature a brisé « le moule dans lequel elle m'a jeté »", d="Sincérité",
                     dq="« le bien et le mal avec la même franchise »", vs="et", repere="L'autobiographie moderne"),
        "rub": dict(type="liste", titre="Le ruban volé (livre II)", items=[
            "Jeune laquais, Rousseau vole un ruban", "Il accuse une servante, Marion", "Elle est renvoyée",
            "Il ne se l'est jamais pardonné : l'aveu"], marques=["I", "II", "III", "☞"], x=170, y=150, w=960),
        "n_sinc": dict(type="note", titre="Attention", t="Sincérité ≠ vérité : Rousseau a comblé des « vides » de sa mémoire par « quelque ornement indifférent ».",
                       x=230, y=220, w=860),
    }),

    # ================================================================ V. le moi romantique
    dict(id="romantique", chap="Le moi romantique : exhibé, élargi, masqué", fond="livre", humeur="mystere",
         retenir="Hugo (1856) : « quand je vous parle de moi, je vous parle de vous » : le moi lyrique se veut universel. Musset, *Lorenzaccio* (1834) : le masque « collé à ma peau ». Stendhal : l'égotisme.",
         beats=[
        "{hug}Avec le romantisme, le moi devient la matière même de l'œuvre. On reproche alors aux poètes leur égoïsme. "
        "Victor Hugo répond, dans la préface des Contemplations, en mille huit cent cinquante-six.",
        ("C", "On se plaint quelquefois des écrivains qui disent moi. Parlez-nous de nous, leur crie-t-on. Hélas ! quand je vous parle de moi, je vous parle de vous.", "c_hug"),
        "{-c_hug}Et il ajoute, en tutoyant son lecteur :",
        ("C", "Ah ! insensé, qui crois que je ne suis pas toi !", "c_ins"),
        "{-c_ins}{-hug}{uni}Le moi lyrique se veut donc {!universel}universel. {uni.1}Parler de soi, c'est parler de tous. "
        "{uni.2}Nous reviendrons sur ce texte : c'est notre sujet type bac.",
        "{-uni}{chat}Chateaubriand, lui, construit dans les Mémoires d'outre-tombe, publiés en mille huit cent quarante-neuf et cinquante, un moi monumental. "
        "Un moi qui se confond avec l'histoire de son siècle.",
        "{-chat}{mus}D'autres explorent le {!masque}masque. En mille huit cent trente-quatre, Musset écrit Lorenzaccio. "
        "{-mus}{lor}{lor.1}À Florence, Lorenzo de Médicis joue le débauché, pour approcher le tyran qu'il veut tuer. "
        "{lor.2}Mais à force de jouer, il ne peut plus quitter son rôle. {lor.3}À l'acte trois, il l'avoue.",
        "{-lor}",
        ("C", "Le vice a été pour moi un vêtement ; maintenant il est collé à ma peau", "c_lor"),
        "{-c_lor}{n_lor}Voilà un exemple précis pour un sujet sur l'identité et le regard des autres : "
        "on devient ce qu'on fait semblant d'être.",
        "{-n_lor}{d_ego}Et Stendhal ? Il parle d'{!égotisme}égotisme : l'analyse minutieuse et lucide de soi. C'est le titre de ses Souvenirs d'égotisme, écrits en mille huit cent trente-deux. "
        "{d_ego.1}À ne pas confondre avec l'égoïsme, qui est la préférence pour son propre intérêt.",
        "{-d_ego}",
    ], vis={
        "hug": dict(type="portrait", annee=1802, img="hugo", nom="Victor Hugo", dates="1802 – 1885",
                    legende="*Les Contemplations* (1856)"),
        "c_hug": dict(type="cit", a="Victor Hugo", o="Les Contemplations", ref="préface (1856)", x=640, y=120, w=540,
                      hl="je vous parle de vous"),
        "c_ins": dict(type="cit", a="Victor Hugo", o="Les Contemplations", ref="préface (1856)", x=640, y=230, w=540),
        "uni": dict(type="def", terme="Le moi lyrique", cles=["universel"],
                    t="Il se veut universel : parler de soi, c'est parler de tous.",
                    etape="Le texte de notre sujet type bac.", x=190, y=220, w=900),
        "chat": dict(type="mot", t="Un moi monumental", g="Chateaubriand, *Mémoires d'outre-tombe* (1849-1850)", taille=96, y=230),
        "mus": dict(type="portrait", annee=1810, img="musset", nom="Alfred de Musset", dates="1810 – 1857",
                    legende="*Lorenzaccio* (1834)"),
        "lor": dict(type="liste", titre="Musset, *Lorenzaccio* (1834)", items=[
            "Lorenzo joue le débauché pour approcher le tyran", "Il ne peut plus quitter son rôle",
            "Acte III, scène 3 : l'aveu"], marques=["I", "II", "III"], x=170, y=170, w=960),
        "c_lor": dict(type="cit", a="Musset", o="Lorenzaccio", ref="acte III, scène 3", x=210, y=220, w=860, hl="collé à ma peau"),
        "n_lor": dict(type="note", titre="Dans une copie", t="Lorenzo : on devient ce qu'on fait semblant d'être (identité, regard des autres).",
                      x=230, y=230, w=860),
        "d_ego": dict(type="def", terme="Égotisme", cles=["lucide"],
                      t="Chez Stendhal, l'analyse minutieuse et lucide de soi (*Souvenirs d'égotisme*, 1832).",
                      etape="≠ l'égoïsme : la préférence pour son propre intérêt.", x=190, y=210, w=900),
    }),

    # ================================================================ VI. le moi divisé
    dict(id="double", chap="Le moi divisé : le double et la folie", fond="livre", humeur="tension",
         retenir="Le XIX^{e} siècle multiplie les doubles : Nerval (« El Desdichado », 1854 ; *Aurélia*, 1855), Baudelaire (« Je suis la plaie et le couteau ! »), Stevenson (1886), Maupassant (*Le Horla*, 1887).",
         beats=[
        "{tab_dur}Au dix-neuvième siècle, la littérature multiplie les figures du {!double}double. "
        "Le moi ne se contente plus de se montrer. Il se divise.",
        "{-tab_dur}{ner}Gérard de Nerval a connu plusieurs crises de folie. En mille huit cent cinquante-quatre, dans Les Chimères, le sonnet « El Desdichado », le déshérité, s'ouvre ainsi :",
        "{-ner}",
        ("C", "Je suis le ténébreux, — le veuf, — l'inconsolé,\nLe prince d'Aquitaine à la tour abolie :\nMa seule étoile est morte, — et mon luth constellé\nPorte le Soleil noir de la Mélancolie.", "c_ner"),
        "{-c_ner}{tab_dur2}{ana_n}Écoute la construction. {ana_n.1}Une définition de soi par accumulation : le ténébreux, le veuf, l'inconsolé. Isolés par des tirets, comme autant de masques. "
        "{ana_n.2}L'oxymore « Soleil noir », souvent rapproché de cette gravure de Dürer, Melencolia : l'éclat et le deuil réunis. "
        "{ana_n.3}Puis le sonnet passe à la question : « Suis-je Amour ou Phébus ?… Lusignan ou Biron ? ». Se dire, c'est se multiplier.",
        "{ana_n.4}Un an plus tard, Aurélia s'ouvre sur cette phrase : « Le rêve est une seconde vie ». Et le récit raconte une expérience de la folie.",
        "{-ana_n}{-tab_dur2}{bau}Baudelaire, lui, se dit à la fois bourreau et victime. Le titre de son poème est grec : « L'Héautontimorouménos ». "
        "Le bourreau de soi-même.",
        ("C", "Je suis la plaie et le couteau !", "c_bau"),
        "{-c_bau}{-bau}{stev}Et en mille huit cent quatre-vingt-six, Stevenson publie L'Étrange Cas du docteur Jekyll et de monsieur Hyde. "
        "Une potion sépare chimiquement les deux faces d'un même homme.",
        "{-stev}{tab_cha}{mau}Un an plus tard, Maupassant publie la version définitive du Horla. Il a fréquenté les cours du neurologue Charcot sur l'hypnose et l'hystérie. "
        "Le narrateur tient son journal. Il se sent possédé par un être invisible. Le quatorze août, il écrit :",
        "{-mau}",
        ("C", "Je suis perdu ! Quelqu'un possède mon âme et la gouverne ! quelqu'un ordonne tous mes actes, tous mes mouvements, toutes mes pensées. Je ne suis plus rien en moi, rien qu'un spectateur esclave et terrifié de toutes les choses que j'accomplis.", "c_mau"),
        "{-c_mau}{-tab_cha}{ana_m}{ana_m.1}Des exclamations. {ana_m.2}Une gradation ternaire : tous mes actes, tous mes mouvements, toutes mes pensées. "
        "{ana_m.3}La répétition de « rien ». {ana_m.4}Et ce paradoxe : spectateur de ce que j'accomplis. L'agent et la conscience sont séparés.",
        "{ana_m.5}La forme du journal rend le lecteur témoin, date après date, de la perte de soi. Sans aucun recul. "
        "Est-il fou ? Un être invisible existe-t-il vraiment ? Le fantastique laisse la question ouverte.",
        "{-ana_m}",
    ], vis={
        "tab_dur": dict(type="tableau", img="e3-durer", fond=True, sombre=True, de=[1.0, .5, .5], a=[1.2, .5, .45],
                        legende="Albrecht Dürer, *Melencolia I*, gravure, 1514 (domaine public)"),
        "ner": dict(type="mot", t="« El Desdichado »", g="Nerval, *Les Chimères* (1854) : « le déshérité »", taille=100, y=230),
        "c_ner": dict(type="cit", a="Nerval", o="Les Chimères", ref="« El Desdichado », v. 1-4 (1854)", x=200, y=130, w=900, hl="Soleil noir"),
        "tab_dur2": dict(type="tableau", img="e3-durer", fond=True, de=[1.2, .5, .35], a=[1.5, .4, .3],
                         legende="Albrecht Dürer, *Melencolia I*, gravure, 1514 (domaine public)"),
        "ana_n": dict(type="liste", titre="Se dire, c'est se multiplier", items=[
            "L'accumulation : « le ténébreux, — le veuf, — l'inconsolé »", "L'oxymore : « Soleil noir »",
            "La question : « Suis-je Amour ou Phébus ?… »", "*Aurélia* (1855) : « Le rêve est une seconde vie »"],
            marques=["I", "II", "III", "☞"], x=170, y=150, w=960),
        "bau": dict(type="portrait", annee=1821, img="baudelaire", nom="Charles Baudelaire", dates="1821 – 1867",
                    legende="« L'Héautontimorouménos » : « le bourreau de soi-même »"),
        "c_bau": dict(type="cit", a="Baudelaire", o="Les Fleurs du mal", ref="« L'Héautontimorouménos »", x=640, y=250, w=520),
        "stev": dict(type="cols", g="Le docteur Jekyll", gq="le savant respecté", d="M. Hyde", dq="la face cachée, libérée par une potion",
                     vs="=", repere="Stevenson (1886) : un même homme"),
        "tab_cha": dict(type="tableau", img="e3-charcot", fond=True, sombre=True, de=[1.0, .5, .5], a=[1.3, .7, .45],
                        legende="André Brouillet, *Une leçon clinique à la Salpêtrière*, 1887 · Charcot présente une patiente"),
        "mau": dict(type="portrait", annee=1850, img="maupassant", nom="Guy de Maupassant", dates="1850 – 1893",
                    legende="*Le Horla* (1887)"),
        "c_mau": dict(type="cit", a="Maupassant", o="Le Horla", ref="version de 1887, journal du 14 août", x=200, y=120, w=900,
                      hl="spectateur esclave et terrifié"),
        "ana_m": dict(type="liste", titre="L'écriture de la dépossession", items=[
            "Les exclamations", "La gradation : « tous mes actes, tous mes mouvements, toutes mes pensées »",
            "La répétition : « rien en moi, rien qu'un spectateur »", "Le paradoxe : l'agent et la conscience séparés",
            "Le journal : aucun recul ; folie, ou être invisible ?"], marques=["I", "II", "III", "IV", "☞"], x=170, y=120, w=960),
    }),

    # ================================================================ VII. Rimbaud
    dict(id="rimbaud", chap="« Je est un autre » : Rimbaud", fond="livre", humeur="tension",
         retenir="Rimbaud, lettres du voyant (13 et 15 mai 1871) : « On me pense », « Je est un autre ». Le moi n'est pas l'auteur souverain de ses pensées : il est l'instrument où quelque chose se joue.",
         beats=[
        "{rim}Mai mille huit cent soixante et onze. Arthur Rimbaud a seize ans. Il vit à Charleville, pendant la Commune de Paris. "
        "Il écrit deux lettres, qu'on appelle les lettres du voyant.",
        "{-rim}{lettres}{lettres.1}Le treize mai, à son ancien professeur, Georges Izambard. {lettres.2}Le quinze mai, à Paul Demeny, un poète ami d'Izambard. "
        "{lettres.3}Ce sont des lettres. Pas des poèmes. La seconde ne sera publiée qu'en mille neuf cent douze.",
        "{-lettres}Dans la première, il écrit :",
        ("C", "C'est faux de dire : Je pense. On devrait dire : On me pense.", "c_on"),
        "{-c_on}Et dans la seconde :",
        ("C", "Car Je est un autre. Si le cuivre s'éveille clairon, il n'y a rien de sa faute.", "c_je"),
        "{-c_je}{ins}Qu'est-ce que ça veut dire ? {ins.1}« Je pense » : le moi serait l'auteur de ses pensées. "
        "{ins.2}« On me pense » : non, quelque chose pense en moi. "
        "{ins.3}Le cuivre s'éveille clairon. {ins.4}Le bois se trouve violon. "
        "{ins.5}Le moi n'est plus l'auteur souverain de ses pensées. Il est l'{!instrument}instrument où quelque chose se joue.",
        "{-ins}{n_gram}Et regarde la grammaire. « Je est », au lieu de « je suis ». C'est une faute volontaire. "
        "Le « je » devient un objet dont on parle à la troisième personne. La langue elle-même montre le dédoublement.",
        "{-n_gram}{voy}Alors, que doit faire le poète ? {voy.1}D'abord se connaître : « La première étude de l'homme qui veut être poète est sa propre connaissance, entière ». "
        "{voy.2}Puis se travailler. Il se fait voyant par un « long, immense et raisonné dérèglement de tous les sens ». "
        "{voy.3}Au passage, Rimbaud critique le lyrisme romantique, qui n'aurait trouvé « du Moi que la signification fausse ».",
        "{-voy}{n_rim}Piège classique. Ne cite pas « Je est un autre » sans contexte. C'est une lettre, en mai mille huit cent soixante et onze. "
        "Et la formule critique une conception du Moi comme propriétaire de ses pensées. Ce renversement annonce le soupçon de Nietzsche et de Freud.",
        "{-n_rim}",
    ], vis={
        "rim": dict(type="portrait", annee=1854, img="rimbaud", nom="Arthur Rimbaud", dates="1854 – 1891",
                    legende="Lettres « du voyant » (13 et 15 mai 1871)"),
        "lettres": dict(type="cartes", items=[
            dict(ic="plume", t="13 mai 1871", q="à Georges Izambard, son ancien professeur"),
            dict(ic="plume", t="15 mai 1871", q="à Paul Demeny, poète ami d'Izambard"),
            dict(ic="livre", t="Des lettres", q="pas des poèmes ; publiée en 1912")]),
        "c_on": dict(type="cit", a="Rimbaud", o="Lettre à Georges Izambard", ref="13 mai 1871", x=210, y=220, w=860, hl="On me pense"),
        "c_je": dict(type="cit", a="Rimbaud", o="Lettre à Paul Demeny", ref="15 mai 1871", x=210, y=220, w=860, hl="Je est un autre"),
        "ins": dict(type="illu", nom="instrument", x=190, y=100, w=900, h=560),
        "n_gram": dict(type="note", titre="La grammaire", t="« Je est » : une faute volontaire ; le « je » devient un objet, à la troisième personne.",
                       x=230, y=230, w=860),
        "voy": dict(type="liste", titre="Se faire voyant", items=[
            "« sa propre connaissance, entière »", "un « long, immense et raisonné dérèglement de tous les sens »",
            "contre les romantiques : « du Moi que la signification fausse »"], marques=["I", "II", "III"], x=170, y=170, w=960),
        "n_rim": dict(type="note", titre="Piège", t="« Je est un autre » : une lettre (mai 1871), pas un poème ; la formule critique le Moi propriétaire de ses pensées.",
                      x=230, y=220, w=860),
    }),

    # ================================================================ VIII. le soupçon
    dict(id="soupcon", chap="Le soupçon : Nietzsche, Freud, Bergson", fond="livre", humeur="mystere",
         retenir="Nietzsche : le « je » serait une habitude de la grammaire ; « Tu dois devenir celui que tu es ». Freud : l'inconscient, ça / moi / surmoi ; le moi « n'est pas maître dans sa propre maison ». Bergson : moi profond / moi superficiel.",
         beats=[
        "{nie}Fin du dix-neuvième siècle : l'évidence du « je pense » est attaquée. "
        "Nietzsche, en mille huit cent quatre-vingt-six, dans Par-delà bien et mal : une pensée vient quand elle veut, et non quand « je » veux. "
        "Le « je » serait une habitude de la grammaire.",
        "Et pourtant, Nietzsche fait du devenir soi une tâche. Dans Le Gai Savoir, en mille huit cent quatre-vingt-deux :",
        ("C", "Que dit ta conscience ? — « Tu dois devenir celui que tu es. »", "c_nie"),
        "{-c_nie}{-nie}{par_n}Le paradoxe est dans la formule : il faudrait devenir ce qu'on est déjà. "
        "Le moi n'est pas donné. Il est à conquérir. La formule reprend d'ailleurs un vers du poète grec Pindare.",
        "{-par_n}{tab_tra}{fre}Puis vient Freud. En mille neuf cent, L'Interprétation du rêve fait du rêve un accès privilégié à l'{!inconscient}inconscient. "
        "Le rêve réalise, de façon déguisée, un désir refoulé.",
        "{-tab_tra}{-fre}{top}Plus tard, en mille neuf cent vingt-trois, dans Le Moi et le Ça, il décrit trois instances. "
        "{top.1}Le ça : les pulsions. {top.2}Le surmoi : les interdits intériorisés. "
        "{top.3}Et le moi, entre les deux, qui tente de les concilier… {top.4}avec la réalité.",
        "{top.5}Freud parle même de trois blessures infligées au narcissisme humain. Copernic : la Terre n'est pas au centre. Darwin : l'homme descend de l'animal. "
        "Et la psychanalyse, qui montre, en mille neuf cent dix-sept, que le moi n'est pas maître dans sa propre maison.",
        "{-top}{lap}Un exemple très concret : le lapsus, et l'acte manqué. En mille neuf cent un, dans Psychopathologie de la vie quotidienne, Freud l'explique : "
        "oublier un nom, se tromper de mot, cela trahit un désir que la conscience refuse.",
        "{-lap}{n_fre}Attention, piège : ne fais pas de Freud un philosophe de la conscience. Son apport, c'est l'inconscient. Et le moi n'est qu'une instance parmi trois.",
        "{-n_fre}{ber}Enfin, Bergson, en mille huit cent quatre-vingt-neuf. {ber.g}Il distingue un moi superficiel, social, découpé par le langage, "
        "{ber.d}et un moi profond : une durée vivante. Et il en tire une définition de la liberté.",
        "{-ber}",
        ("C", "nous sommes libres quand nos actes émanent de notre personnalité entière, quand ils l'expriment", "c_ber"),
        "{-c_ber}",
    ], vis={
        "nie": dict(type="portrait", annee=1844, img="nietzsche", nom="Friedrich Nietzsche", dates="1844 – 1900",
                    legende="*Le Gai Savoir* (1882), *Par-delà bien et mal* (1886)"),
        "c_nie": dict(type="cit", a="Nietzsche", o="Le Gai Savoir", ref="§ 270, trad. H. Albert", x=640, y=220, w=520,
                      hl="devenir celui que tu es"),
        "par_n": dict(type="def", terme="Un paradoxe", cles=["conquérir"],
                      t="Devenir ce qu'on est déjà : le moi n'est pas donné, il est à conquérir.",
                      etape="La formule reprend un vers de Pindare (« Deviens ce que tu es »).", x=190, y=210, w=900),
        "tab_tra": dict(type="tableau", img="e3-traumdeutung", fond=True, sombre=True, de=[1.0, .5, .3], a=[1.3, .5, .3],
                        legende="Freud, *Die Traumdeutung* (*L'Interprétation du rêve*), Vienne, 1900 (paru fin 1899)"),
        "fre": dict(type="portrait", annee=1856, img="freud", nom="Sigmund Freud", dates="1856 – 1939",
                    legende="*L'Interprétation du rêve* (1900), *Le Moi et le Ça* (1923)"),
        "top": dict(type="illu", nom="topique", x=200, y=100, w=900, h=560),
        "lap": dict(type="def", terme="Le lapsus, l'acte manqué", cles=["désir"],
                    t="Oublier un nom, se tromper de mot : un désir que la conscience refuse se trahit.",
                    etape="Freud, *Psychopathologie de la vie quotidienne* (1901).", x=190, y=210, w=900),
        "n_fre": dict(type="note", titre="Piège", t="Freud n'est pas un philosophe de la conscience : son apport est l'inconscient ; le moi n'est qu'une instance parmi trois.",
                      x=230, y=220, w=860),
        "ber": dict(type="cols", g="Moi superficiel", gq="social, découpé par le langage", d="Moi profond",
                    dq="une durée vivante", vs="≠", repere="Bergson, *Essai sur les données immédiates de la conscience* (1889)"),
        "c_ber": dict(type="cit", a="Bergson", o="Essai sur les données immédiates de la conscience", ref="1889", x=210, y=220, w=860,
                      hl="personnalité entière"),
    }),

    # ================================================================ IX. le XXe siècle
    dict(id="vingtieme", chap="Le XX^{e} siècle : moi successifs, rôles, regard d'autrui", fond="livre", humeur="calme",
         retenir="Proust : nos moi successifs. Pirandello (1926) : un autre pour chacun. Kafka (1915). Sartre (thèses résumées) : la mauvaise foi, le garçon de café ; *Huis clos* (1944) : « l'enfer, c'est les autres ».",
         beats=[
        "{xx}Au vingtième siècle, le moi se fragmente encore. {xx.1}Proust montre que nous changeons au point de ne plus être la même personne. "
        "L'amour, le deuil, l'habitude remplacent nos « moi » successifs. "
        "{xx.2}Pirandello, dans Un, personne et cent mille, en mille neuf cent vingt-six : à partir d'une remarque de sa femme sur son nez, le héros découvre qu'il est un autre pour chacun de ceux qui le regardent. "
        "{xx.3}Et Kafka, dans La Métamorphose, en mille neuf cent quinze : un homme devenu insecte, dont la famille ne voit plus que la charge qu'il représente.",
        "{-xx}{sar}Puis Sartre. Son œuvre est protégée : on résume ses thèses. Il refuse l'idée d'une nature humaine fixée d'avance. Chacun se fait par ses actes.",
        "{-sar}{d_mf}Dans L'Être et le Néant, en mille neuf cent quarante-trois, il décrit la {!mauvaise foi}mauvaise foi : se mentir sur sa propre liberté. "
        "{d_mf.1}Son exemple : le garçon de café, qui « joue » à être garçon de café. Comme si son rôle était sa nature.",
        "{-d_mf}{hc}Et dans Huis clos, en mille neuf cent quarante-quatre, une réplique est devenue célèbre : {!l'enfer, c'est les autres}« l'enfer, c'est les autres ». "
        "Elle dit notre dépendance au regard d'autrui, pour savoir qui nous sommes.",
        "{-hc}{zero}Un dernier repère, très utile. Le sujet zéro de l'épreuve, publié en deux mille vingt, portait sur une lettre de Jacques Rivière à Antonin Artaud, du huit juin mille neuf cent vingt-quatre. "
        "Un poète qui souffre de ne pouvoir se saisir lui-même. La question : en quoi la réflexion de Jacques Rivière expose-t-elle les déchirements du Moi ?",
        "{-zero}",
    ], vis={
        "xx": dict(type="cartes", items=[
            dict(ic="sablier", t="Proust", q="nos « moi » successifs"),
            dict(ic="oeil", t="Pirandello (1926)", q="un autre pour chacun"),
            dict(ic="livre", t="Kafka (1915)", q="*La Métamorphose*")]),
        "sar": dict(type="mot", t="Se faire par ses actes", g="Sartre (œuvre protégée : thèses résumées)", taille=90, y=230),
        "d_mf": dict(type="def", terme="La mauvaise foi", cles=["liberté"],
                     t="Se mentir à soi-même pour fuir sa liberté (*L'Être et le Néant*, 1943).",
                     etape="Le garçon de café « joue » à être garçon de café.", x=190, y=210, w=900),
        "hc": dict(type="mot", t="« l'enfer, c'est les autres »", g="Sartre, *Huis clos* (1944) : le regard d'autrui", taille=78, y=230),
        "zero": dict(type="note", titre="Sujet zéro (2020)", t="Rivière à Artaud (8 juin 1924) : « En quoi la réflexion de Jacques Rivière expose-t-elle les déchirements du Moi ? »",
                     x=230, y=210, w=860),
    }),

    # ================================================================ X. écrire sur soi
    dict(id="ecrire", chap="Écrire sur soi : se connaître ou se construire ?", fond="livre", humeur="lumiere",
         retenir="Autobiographie, mémoires, journal, autoportrait, roman autobiographique. Montaigne : « Je n'ai pas plus fait mon livre que mon livre m'a fait » : l'écriture construit le moi autant qu'elle le décrit.",
         beats=[
        "{formes}Écrire sur soi peut prendre bien des formes. {formes.1}L'autobiographie : le récit rétrospectif de sa vie. "
        "{formes.2}Les mémoires : sa vie mêlée à l'histoire. {formes.3}Le journal intime, au jour le jour : celui d'Amiel, publié en partie en mille huit cent quatre-vingt-deux et quatre-vingt-quatre. "
        "{formes.4}L'autoportrait, sans ordre chronologique : Montaigne, Leiris. {formes.5}Et le roman autobiographique, comme chez Vallès. "
        "Chaque forme choisit un rapport au temps, et à la vérité.",
        "{-formes}{q_ec}Alors, la grande question : l'écriture révèle-t-elle un moi déjà là ? Ou bien le fabrique-t-elle ?",
        "{-q_ec}Montaigne a la réponse.",
        ("C", "Je n'ai pas plus fait mon livre que mon livre m'a fait", "c_fait"),
        "{-c_fait}{lei}Au vingtième siècle, Michel Leiris publie L'Âge d'homme, en mille neuf cent trente-neuf. "
        "En mille neuf cent quarante-six, il y ajoute une préface : « De la littérature considérée comme une tauromachie ». "
        "L'écriture de soi est une corrida : l'écrivain doit accepter un vrai risque, pour que son livre compte.",
        "{-lei}{plus}Pour aller plus loin. {plus.1}Philippe Lejeune, en mille neuf cent soixante-quinze, définit le pacte autobiographique : "
        "l'auteur, le narrateur et le personnage sont une même personne, garantie par le nom. "
        "{plus.2}Et Paul Ricœur, en mille neuf cent quatre-vingt-dix, parle d'{!identité narrative}identité narrative : nous sommes l'histoire que nous racontons de nous-mêmes.",
        "{-plus}{cle}Et voilà de quoi répondre à la question du programme. "
        "Nous n'accédons jamais à un moi « en soi ». Seulement à des moi racontés, joués, interprétés. "
        "La connaissance de soi est une tâche. Pas un constat.",
        "{-cle}",
    ], vis={
        "formes": dict(type="liste", titre="Les formes de l'écriture de soi", items=[
            "L'**autobiographie** : le récit rétrospectif d'une vie", "Les **mémoires** : sa vie mêlée à l'histoire",
            "Le **journal intime** : au jour le jour (Amiel)", "L'**autoportrait** : sans ordre chronologique (Montaigne, Leiris)",
            "Le **roman autobiographique** (Vallès)"], marques=["I", "II", "III", "IV", "V"], x=170, y=130, w=960),
        "q_ec": dict(type="question", t="Écrire sur soi : se découvrir, ou s'inventer ?"),
        "c_fait": dict(type="cit", a="Montaigne", o="Essais", ref="II, 18, « Du démentir » (orthographe modernisée)", x=210, y=220, w=860,
                       hl="mon livre m'a fait"),
        "lei": dict(type="mot", t="Une tauromachie", g="Leiris, *L'Âge d'homme* (1939), préface de 1946", taille=110, y=220),
        "plus": dict(type="liste", titre="Pour aller plus loin", items=[
            "Lejeune (1975) : le pacte autobiographique, garanti par le nom", "Ricœur (1990) : l'identité narrative"],
            marques=["+", "+"], x=170, y=200, w=960),
        "cle": dict(type="def", terme="Pour la copie", cles=["tâche"],
                    t="Nous n'accédons qu'à des moi racontés, joués, interprétés : la connaissance de soi est une tâche, pas un constat.",
                    x=190, y=220, w=900),
    }),

    # ================================================================ XI. les mots à manier
    dict(id="notions", chap="Les mots à manier", fond="livre", humeur="calme",
         retenir="Sincérité ≠ authenticité ; identité personnelle (Locke : conscience et mémoire) ; introspection ; aliénation (*alienus*) ; le double.",
         beats=[
        "{nu2}Avant le bac, quelques mots à manier avec précision.",
        "{-nu2}{d_sa}{d_sa.g}La sincérité, c'est l'accord entre ce qu'on dit et ce qu'on pense. "
        "{d_sa.d}L'authenticité, c'est l'accord entre ce qu'on est et ce qu'on vit.",
        "{-d_sa}{d_id}L'{!identité personnelle}identité personnelle : ce qui fait que je reste le même à travers le temps. Pour Locke, la conscience et la mémoire.",
        "{-d_id}{d_int}L'introspection : l'observation de soi par soi, le regard tourné vers l'intérieur. "
        "{d_int.1}Ses limites sont un thème majeur, de Hume à Freud.",
        "{-d_int}{d_al}L'{!aliénation}aliénation : devenir étranger à soi-même, ne plus s'appartenir. Du latin alienus, qui appartient à un autre.",
        "{-d_al}{d_dbl}Et le double : la figure littéraire d'un autre soi-même, image du moi divisé. Stevenson, Maupassant, Nerval.",
        "{-d_dbl}",
    ], vis={
        "nu2": dict(type="nuage", items=["sincérité", "authenticité", "identité", "introspection", "aliénation", "double"]),
        "d_sa": dict(type="cols", g="Sincérité", gq="dire ce qu'on pense", d="Authenticité", dq="être ce qu'on vit", vs="≠",
                     repere="On peut être sincère et se tromper sur soi"),
        "d_id": dict(type="def", terme="Identité personnelle", cles=["même"],
                     t="Ce qui fait que je reste le même à travers le temps : pour Locke, la conscience et la mémoire.", x=190, y=220, w=900),
        "d_int": dict(type="def", terme="Introspection", cles=["intérieur"],
                      t="L'observation de soi par soi, le regard tourné vers l'intérieur.",
                      etape="Ses limites : de Hume à Freud.", x=190, y=210, w=900),
        "d_al": dict(type="def", terme="Aliénation", cles=["étranger"],
                     t="Devenir étranger à soi-même, ne plus s'appartenir (du latin *alienus*, qui appartient à un autre).", x=190, y=220, w=900),
        "d_dbl": dict(type="def", terme="Le double", cles=["divisé"],
                      t="Figure littéraire d'un autre soi-même, image du moi divisé (Stevenson, Maupassant, Nerval).", x=190, y=220, w=900),
    }),

    # ================================================================ XII. l'épreuve
    dict(id="epreuve", chap="L'épreuve : un texte, deux questions", fond="livre", humeur="lumiere",
         retenir="Interprétation : répondre à une question précise en s'appuyant sur le texte (citer, analyser, interpréter). Essai : une réflexion argumentée qui part du texte et y revient.",
         beats=[
        "{epr}Passons à l'épreuve écrite. {epr.1}Quatre heures, un texte. {epr.2}Une première question, d'interprétation : littéraire, ou philosophique. Sur dix points. "
        "{epr.3}Une seconde question, l'essai : philosophique, ou littéraire. Sur dix points aussi. "
        "{epr.4}Si l'interprétation est littéraire, l'essai est philosophique, et inversement. "
        "{epr.5}Deux copies séparées, deux correcteurs.",
        "{-epr}{mint}L'interprétation, d'abord. Tu réponds à une question précise, avec les éléments du texte qui l'éclairent le mieux. "
        "{mint.1}Lis le texte trois fois, et repère les mouvements, avec les lignes. "
        "{mint.2}Décortique la question, et reformule-la en problème. "
        "{mint.3}Puis le brouillon, en tableau. {mint.4}Chaque paragraphe : une idée, une citation courte intégrée à ta phrase, l'analyse, et l'interprétation.",
        "{-mint}{mess}Et l'essai ? Une réflexion argumentée, qui part du texte et y revient. "
        "{mess.1}Analyse les termes. {mess.2}Trouve le problème : une tension entre deux réponses défendables. "
        "{mess.3}Un plan qui progresse. {mess.4}Et pour chaque argument, un exemple précis : une œuvre, un auteur, une scène, une date.",
        "{mess.5}Un dernier conseil, propre à cette entrée : dans l'essai, ne raconte pas ta vie. Le « je » de la copie est un « je » qui argumente. Pas un témoignage personnel.",
        "{-mess}",
    ], vis={
        "epr": dict(type="illu", nom="epreuve", x=180, y=110, w=940, h=500),
        "mint": dict(type="liste", titre="L'interprétation", items=[
            "Lire trois fois : les mouvements, les lignes", "Décortiquer la question, en faire un problème",
            "Un brouillon en tableau", "Un paragraphe : idée, citation, analyse, interprétation"],
            marques=["I", "II", "III", "IV"], x=170, y=160, w=960),
        "mess": dict(type="liste", titre="L'essai : une réflexion qui part du texte", items=[
            "Analyser les termes de la question", "Trouver le problème : deux réponses défendables",
            "Un plan qui progresse", "Chaque argument, son exemple précis", "Pas de récit de ta vie : un « je » qui argumente"],
            marques=["I", "II", "III", "IV", "☞"], x=170, y=130, w=960),
    }),

    # ================================================================ XIII. sujet type bac : l'interprétation
    dict(id="sujet", chap="Sujet type bac : l'interprétation", fond="livre", humeur="tension", beats=[
        "{doc}Place à l'entraînement. Voici un sujet type bac. Victor Hugo, exilé à Guernesey, présente son recueil, Les Contemplations. Dix-sept lignes. "
        "{doc.1}Il définit le livre, {doc.2}il généralise, {doc.3}puis il répond à ceux qui reprochent aux écrivains de dire moi.",
        "{-doc}{exo}Première question, d'interprétation littéraire : comment Hugo fait-il de l'histoire de son âme un « miroir » pour le lecteur ? "
        "Et la seconde, d'essai philosophique : parler de soi, est-ce toujours parler des autres ? "
        "Commençons par la première.",
        "{-exo}{doc2}{pa1}À toi. Mets la vidéo sur pause. Pars de la métaphore du miroir, à la ligne quatorze, repère les trois mouvements, et prépare ton introduction et ton plan.{pa1.stop}",
        "{-doc2}{-pa1}{exc}{exc.q1}Correction. {intro}D'abord l'introduction. {intro.1}Une amorce liée au texte : « On se plaint quelquefois des écrivains qui disent moi ». "
        "Hugo anticipe le reproche fait au lyrisme romantique : l'égoïsme. "
        "{intro.2}Pourtant, il présente son recueil comme les Mémoires d'une âme : l'histoire la plus intime qui soit. "
        "{intro.3}D'où le problème : comment le récit d'une vie singulière peut-il devenir un miroir où le lecteur se reconnaît ? "
        "{intro.4}Et le plan, en trois mouvements.",
        "{-intro}{p1}Première partie : les Mémoires d'une âme, lignes un à onze. {p1.1}Une définition par question et réponse, et une modalisation : « si le mot n'avait quelque prétention ». "
        "Le genre des mémoires, d'ordinaire réservé aux événements publics, est appliqué à l'âme. "
        "{p1.2}L'énumération, toutes les impressions, tous les souvenirs, et les rythmes doubles, rayon à rayon, soupir à soupir, disent une totalité intérieure. "
        "{p1.3}Et une vie entière en antithèses : l'énigme du berceau, l'énigme du cercueil ; un sourire, un sanglot, le clairon de l'abîme.",
        "{-p1}{p2}Deuxième partie : du je au nous, lignes douze à quatorze. {p2.1}La question rhétorique, « Est-ce donc la vie d'un homme ? », appelle une réponse qui élargit. "
        "{p2.2}Le chiasme, « Ma vie est la vôtre, votre vie est la mienne », échange les places. Et « la destinée est une » a la force d'une maxime. "
        "{p2.3}Enfin, la métaphore du miroir, et l'impératif : « Prenez donc », « regardez-vous-y ». Lire, c'est se reconnaître.",
        "{-p2}{p3}Troisième partie : retourner l'accusation, lignes quinze à dix-sept. {p3.1}Hugo met en scène ses critiques, au discours rapporté, pour mieux les réfuter. "
        "{p3.2}Le parallélisme répond terme à terme : je vous parle de moi, je vous parle de vous. "
        "{p3.3}Et la dernière phrase, au tutoiement, abolit la distance. Limite : cette fusion peut effacer la singularité du lecteur. Ce que Rimbaud reprochera aux romantiques.",
        "{-p3}{-exc}{pr}Tu as vu le fil rouge de toute l'analyse ? Le glissement des pronoms. {pr.1}Je, {pr.2}nous, {pr.3}vous, {pr.4}toi. "
        "{pr.5}Et au bout, le miroir.",
        ("P", 1.5),
        "{-pr}{concl}En conclusion : Hugo donne à sa vie intime l'ampleur d'une destinée, puis il fait glisser les pronoms jusqu'à affirmer l'identité du poète et du lecteur. "
        "Le lyrisme n'est plus égoïsme, mais partage. Et l'ouverture : quinze ans plus tard, Rimbaud écrira « Je est un autre ». Non pour dire que le poète est tout le monde, "
        "mais qu'il ne coïncide même pas avec lui-même.",
        "{-concl}",
    ], vis={
        "doc": dict(type="document", x=110, y=78, w=1080, taille=21, chapeau="Victor Hugo, exilé à Guernesey, présente son recueil de poèmes Les Contemplations.",
                    ref="Victor Hugo, Les Contemplations, préface (Guernesey, mars 1856).",
                    lignes=[
                        "Qu'est-ce que les Contemplations ? C'est ce qu'on pourrait appeler, si le mot",
                        "n'avait quelque prétention, les Mémoires d'une âme.",
                        "Ce sont, en effet, toutes les impressions, tous les souvenirs, toutes les réalités, tous",
                        "les fantômes vagues, riants ou funèbres, que peut contenir une conscience, revenus et",
                        "rappelés, rayon à rayon, soupir à soupir, et mêlés dans la même nuée sombre. C'est",
                        "l'existence humaine sortant de l'énigme du berceau et aboutissant à l'énigme du",
                        "cercueil ; c'est un esprit qui marche de lueur en lueur en laissant derrière lui la jeunesse,",
                        "l'amour, l'illusion, le combat, le désespoir, et qui s'arrête éperdu « au bord de l'infini ».",
                        "Cela commence par un sourire, continue par un sanglot, et finit par un bruit du clairon",
                        "de l'abîme.",
                        "Une destinée est écrite là jour à jour.",
                        "Est-ce donc la vie d'un homme ? Oui, et la vie des autres hommes aussi. Nul de nous",
                        "n'a l'honneur d'avoir une vie qui soit à lui. Ma vie est la vôtre, votre vie est la mienne,",
                        "vous vivez ce que je vis ; la destinée est une. Prenez donc ce miroir, et regardez-vous-y.",
                        "On se plaint quelquefois des écrivains qui disent moi. Parlez-nous de nous, leur crie-t-on.",
                        "Hélas ! quand je vous parle de moi, je vous parle de vous. Comment ne le sentez-vous",
                        "pas ? Ah ! insensé, qui crois que je ne suis pas toi !"],
                    hl=[[1, 11], [12, 14], [15, 17]]),
        "exo": dict(type="exo", niveau="bac", titre="Hugo, *Les Contemplations*, préface (1856)",
                    enonce=["Le texte : la préface des *Contemplations* (17 lignes)."],
                    questions=["Interprétation littéraire : comment Hugo fait-il de l'histoire de son âme un « miroir » pour le lecteur ?",
                               "Essai philosophique : parler de soi, est-ce toujours parler des autres ?"]),
        "doc2": dict(type="document", x=30, y=80, w=740, taille=15,
                     ref="Hugo, Les Contemplations, préface (1856).",
                     lignes=[
                        "Qu'est-ce que les Contemplations ? C'est ce qu'on pourrait appeler, si le mot",
                        "n'avait quelque prétention, les Mémoires d'une âme.",
                        "Ce sont, en effet, toutes les impressions, tous les souvenirs, toutes les réalités, tous",
                        "les fantômes vagues, riants ou funèbres, que peut contenir une conscience, revenus et",
                        "rappelés, rayon à rayon, soupir à soupir, et mêlés dans la même nuée sombre. C'est",
                        "l'existence humaine sortant de l'énigme du berceau et aboutissant à l'énigme du",
                        "cercueil ; c'est un esprit qui marche de lueur en lueur en laissant derrière lui la jeunesse,",
                        "l'amour, l'illusion, le combat, le désespoir, et qui s'arrête éperdu « au bord de l'infini ».",
                        "Cela commence par un sourire, continue par un sanglot, et finit par un bruit du clairon",
                        "de l'abîme.",
                        "Une destinée est écrite là jour à jour.",
                        "Est-ce donc la vie d'un homme ? Oui, et la vie des autres hommes aussi. Nul de nous",
                        "n'a l'honneur d'avoir une vie qui soit à lui. Ma vie est la vôtre, votre vie est la mienne,",
                        "vous vivez ce que je vis ; la destinée est une. Prenez donc ce miroir, et regardez-vous-y.",
                        "On se plaint quelquefois des écrivains qui disent moi. Parlez-nous de nous, leur crie-t-on.",
                        "Hélas ! quand je vous parle de moi, je vous parle de vous. Comment ne le sentez-vous",
                        "pas ? Ah ! insensé, qui crois que je ne suis pas toi !"]),
        "pa1": dict(type="pause", x=790, y=80, w=470, t="Le miroir (l. 14) : trois mouvements, une introduction, un plan."),
        "exc": dict(type="exo", mode="coin", niveau="bac", titre="L'interprétation",
                    donnees=["Hugo, préface (1856)"],
                    questions=["Comment Hugo fait-il de l'histoire de son âme un « miroir » pour le lecteur ?"]),
        "intro": dict(type="liste", titre="L'introduction", items=[
            "Amorce : « On se plaint quelquefois des écrivains qui disent moi »", "Pourtant : « les Mémoires d'une âme »",
            "Problème : une vie singulière, un miroir pour tous ?", "Le plan : trois mouvements"],
            x=560, y=120, w=620),
        "p1": dict(type="liste", titre="I. Les « Mémoires d'une âme » (l. 1-11)", items=[
            "Question-réponse, modalisation : les mémoires appliqués à l'âme", "Énumération, rythmes doubles : une totalité intérieure",
            "Antithèses : « l'énigme du berceau » / « du cercueil »"], x=560, y=140, w=620),
        "p2": dict(type="liste", titre="II. Du « je » au « nous » (l. 12-14)", items=[
            "La question rhétorique, une réponse qui élargit", "Le chiasme ; « la destinée est une »",
            "Le miroir, l'impératif : lire, c'est se reconnaître"], x=560, y=140, w=620),
        "p3": dict(type="liste", titre="III. Retourner l'accusation (l. 15-17)", items=[
            "Le discours rapporté des critiques", "Le parallélisme : « de moi » / « de vous »",
            "Le tutoiement ; limite : la singularité effacée"], x=560, y=140, w=620),
        "pr": dict(type="illu", nom="pronoms", x=190, y=96, w=900, h=600),
        "concl": dict(type="def", terme="Conclusion", cles=["partage"],
                      t="Hugo donne à sa vie l'ampleur d'une destinée, puis fait glisser les pronoms : le lyrisme n'est plus égoïsme, mais partage.",
                      etape="Ouverture : Rimbaud, « Je est un autre » (1871).", x=190, y=200, w=900),
    }),

    # ================================================================ XIV. sujet type bac : l'essai
    dict(id="essai", chap="Sujet type bac : l'essai", fond="livre", humeur="tension",
         retenir="Parler de soi n'est pas « toujours » parler des autres : on ne se dit qu'avec la langue et sous le regard des autres, mais il faut un travail de la forme (Montaigne, Hugo, Proust) pour qu'une vie devienne miroir.",
         beats=[
        "{q_es}Seconde question, l'essai philosophique. Parler de soi, est-ce toujours parler des autres ?",
        "{-q_es}{ana_e}D'abord, les termes. {ana_e.1}Parler de soi : se décrire, se raconter, s'exprimer. "
        "{ana_e.2}Parler des autres : dire leur expérience, ou parler d'eux comme d'objets. "
        "{ana_e.3}Et « toujours » : nécessairement ? en tout cas ? "
        "{ana_e.4}Le problème : le moi semble ce qu'il y a de plus singulier. Et pourtant, on ne se dit qu'avec un langage commun, dans un monde partagé, sous le regard d'autrui.",
        "{pa2}À toi. Mets sur pause, et cherche un plan en trois parties, avec un exemple précis par argument. "
        "Et n'oublie pas : la thèse de Hugo est un point de départ, pas la conclusion obligée.{pa2.stop}",
        "{-ana_e}{-pa2}{e1}Correction. Première partie : parler de soi, c'est d'abord dire ce qui n'appartient qu'à soi. "
        "{e1.1}Rousseau : « Je ne suis fait comme aucun de ceux que j'ai vus ». L'autobiographie fonde sa valeur sur la singularité. "
        "{e1.2}L'expérience vécue est en première personne : ma douleur, mon souvenir ne se transmettent pas tels quels. Bergson le dit : le mot brutal écrase les impressions individuelles. "
        "{e1.3}Et parler de soi peut même se faire contre les autres : se justifier, se distinguer. Rousseau répond à ses ennemis.",
        "{-e1}{e2}Deuxième partie : mais on ne se dit qu'avec les autres. {e2.1}Le langage est commun. Pour me dire, j'emploie des mots appris des autres. "
        "{e2.2}Le moi se forme dans le regard d'autrui : Sartre, Huis clos ; Pirandello, Un, personne et cent mille. "
        "{e2.3}Et Montaigne : chaque homme porte la forme entière de l'humaine condition. En se peignant, il peint l'homme.",
        "{-e2}{e3}Troisième partie : ce n'est pas automatique. Parler de soi devient parler de tous par un travail. "
        "{e3.1}Le bavardage sur soi n'intéresse personne : Pascal, le moi est haïssable, quand il se fait centre de tout. "
        "{e3.2}C'est la forme qui universalise : Hugo construit sa vie en destinée. Et Proust : par l'art seulement, nous pouvons sortir de nous. "
        "{e3.3}Enfin, cette universalité n'efface pas l'écart. Rimbaud, Je est un autre : parler de soi, c'est aussi découvrir un autre en soi.",
        "{-e3}{conc}Conclusion : parler de soi n'est pas nécessairement parler des autres. Mais c'est la seule manière de leur parler vraiment de ce qu'ils vivent.",
        "{-conc}",
    ], vis={
        "q_es": dict(type="question", t="Parler de soi, est-ce toujours parler des autres ?"),
        "ana_e": dict(type="liste", titre="Analyser les termes", petit=True, items=[
            "« parler de soi » : se décrire, se raconter, s'exprimer", "« parler des autres » : leur expérience, ou eux comme objets",
            "« toujours » : nécessairement ?", "Problème : le plus singulier se dit avec les mots de tous"],
            marques=["I", "II", "III", "☞"], x=40, y=110, w=720),
        "pa2": dict(type="pause", x=790, y=80, w=470, t="Trois parties, un exemple précis par argument."),
        "e1": dict(type="liste", titre="I. Dire ce qui n'appartient qu'à soi", items=[
            "Rousseau : « Je ne suis fait comme aucun de ceux que j'ai vus »", "Bergson : « le mot brutal » écrase l'impression individuelle",
            "Parler de soi contre les autres : se justifier"], x=170, y=150, w=980),
        "e2": dict(type="liste", titre="II. Mais on ne se dit qu'avec les autres", items=[
            "Le langage est commun", "Le regard d'autrui : *Huis clos*, Pirandello",
            "Montaigne : « la forme entière de l'humaine condition »"], x=170, y=150, w=980),
        "e3": dict(type="liste", titre="III. Parler de tous : un travail de la forme", items=[
            "Pascal : « Le moi est haïssable » s'il se fait centre", "Hugo : une vie construite en destinée ; Proust : l'art",
            "Rimbaud : un autre en soi"], x=170, y=150, w=980),
        "conc": dict(type="def", terme="Conclusion", cles=["vraiment"],
                     t="Parler de soi n'est pas toujours parler des autres, mais c'est la seule manière de leur parler vraiment de ce qu'ils vivent.",
                     x=190, y=220, w=900),
    }),

    # ================================================================ XV. les pièges
    dict(id="pieges", chap="Les pièges classiques", fond="livre", humeur="tension",
         retenir="Moi ≠ sujet ≠ personne ≠ conscience ; « Je est un autre » : une lettre de mai 1871 ; sincérité ≠ vérité ; Freud : l'inconscient ; Montaigne pense, Descartes écrit « je » ; l'essai n'est pas un témoignage.",
         beats=[
        "{pg}Faisons le tour des pièges. {pg.1}Un : employer moi, sujet, personne et conscience comme des synonymes. La distinction rapporte des points.",
        "{pg.2}Deux : citer « Je est un autre » sans contexte. C'est une lettre, en mai mille huit cent soixante et onze, pas un poème.",
        "{pg.3}Trois : confondre sincérité et vérité. Rousseau est sincère, mais il reconnaît lui-même les trous de sa mémoire.",
        "{pg.4}Quatre : faire de Freud un philosophe de la conscience. Son apport, c'est l'inconscient.",
        "{pg.5}Cinq : opposer simplement Montaigne et Descartes, la littérature contre la philosophie. Montaigne pense, et Descartes écrit à la première personne.",
        "{pg.6}Et six : raconter sa vie dans l'essai. Le « je » de la copie argumente. Il ne témoigne pas.",
        "{-pg}",
    ], vis={
        "pg": dict(type="liste", titre="Les pièges classiques", items=[
            "Moi, sujet, personne, conscience : pas des synonymes", "« Je est un autre » : une lettre (mai 1871), pas un poème",
            "La sincérité n'est pas la vérité", "Freud : l'inconscient ; le moi, une instance parmi trois",
            "Montaigne pense ; Descartes écrit « je »", "L'essai : un « je » qui argumente, pas un témoignage"],
            marques=["☞"] * 6, x=150, y=110, w=1000),
    }),

    # ================================================================ XVI. récapitulatif
    dict(id="recap", chap="Ce qu'il faut savoir pour le bac", fond="livre", humeur="lumiere", beats=[
        "{fr}Récapitulons, avec les auteurs de cette entrée. {fr.1}Montaigne, le passage. {fr.2}Descartes, la chose qui pense. "
        "{fr.3}Pascal, le moi haïssable. {fr.4}Rousseau, la sincérité. {fr.5}Hugo, le miroir. "
        "{fr.6}Rimbaud, Je est un autre. {fr.7}Maupassant, la dépossession. {fr.8}Bergson, le moi profond. {fr.9}Et Freud, l'inconscient.",
        ("P", 2.0),
        "{-fr}{cm}En une image. {cm.1}Le moi stable : Descartes, Locke, Rousseau. {cm.2}Le moi mouvant : Montaigne, Hume, Proust. "
        "{cm.3}Le moi divisé : Nerval, Maupassant, Rimbaud. {cm.4}Et le moi construit : par les autres, par le récit, par soi.",
        "{-cm}{pb_f}Et le problème en une phrase. Le moi se croit transparent et unifié. La littérature et la philosophie modernes montrent qu'il est mouvant, divisé, en partie inconnu de lui-même. "
        "Se connaître est une tâche. Souvent, une écriture.",
        "{-pb_f}{bac}Voici ce que le bac peut te demander, à cocher. {bac.1}Distinguer moi, sujet, personne et individu. "
        "{bac.2}Opposer le moi qui change de Montaigne et le moi qui pense de Descartes, sans les caricaturer. "
        "{bac.3}Expliquer le pari de Rousseau, et ses limites. {bac.4}Situer « Je est un autre ». "
        "{bac.5}Présenter le soupçon : Nietzsche, Freud, Bergson. {bac.6}Et rédiger une interprétation et un essai, textes à l'appui.",
        "Et trois citations à savoir par cœur : Je ne peins pas l'être, je peins le passage. Car Je est un autre. Et : quand je vous parle de moi, je vous parle de vous.",
        "Le cours, les textes clés, le QCM et la fiche à imprimer sont sur le site : le lien est dans la description. "
        "Et pour vérifier tout de suite, un quiz sur cette vidéo t'y attend aussi.",
        "{-bac}",
    ], vis={
        "fr": dict(type="frise", items=[
            dict(nom="Montaigne", d=1588, img="montaigne", q="le passage"),
            dict(nom="Descartes", d=1641, img="descartes", q="une chose qui pense"),
            dict(nom="Pascal", d=1670, img="pascal", q="le moi haïssable"),
            dict(nom="Rousseau", d=1782, img="rousseau", q="la sincérité"),
            dict(nom="Hugo", d=1856, img="hugo", q="le miroir"),
            dict(nom="Rimbaud", d=1871, img="rimbaud", q="Je est un autre"),
            dict(nom="Maupassant", d=1887, img="maupassant", q="la dépossession"),
            dict(nom="Bergson", d=1889, img="bergson", q="le moi profond"),
            dict(nom="Freud", d=1900, img="freud", q="l'inconscient")]),
        "cm": dict(type="carte", centre="LE MOI", branches=[
            dict(t="Stable", items=["Descartes : une chose qui pense", "Locke : conscience, mémoire", "Rousseau : « Moi seul »"]),
            dict(t="Mouvant", items=["Montaigne : le passage", "Hume : un faisceau", "Proust : des moi successifs"]),
            dict(t="Divisé", items=["Nerval, Baudelaire", "Maupassant, Stevenson", "Rimbaud : « Je est un autre »"]),
            dict(t="Construit", items=["Les autres : Musset, Sartre", "Le récit : Montaigne, Ricœur", "Soi : Nietzsche, « devenir celui que tu es »"])]),
        "pb_f": dict(type="def", terme="Le problème en une phrase", cles=["tâche"],
                     t="Le moi se croit transparent et unifié ; il est mouvant, divisé, en partie inconnu de lui-même : se connaître est une tâche, souvent une écriture.",
                     x=190, y=210, w=900),
        "bac": dict(type="liste", titre="Pour le bac · à cocher", items=[
            "Distinguer moi, sujet, personne, individu", "Montaigne et Descartes, sans caricature",
            "Le pari de Rousseau, et ses limites", "Situer « Je est un autre » (mai 1871)",
            "Le soupçon : Nietzsche, Freud, Bergson", "Rédiger une interprétation et un essai, textes à l'appui"],
            marques=["✓"] * 6, x=170, y=110, w=980),
    }),
]

QUIZ = [
    dict(q="Quelle est la différence entre « sujet » et « personne » ?", r=["Ce sont des synonymes", "Le sujet pense et agit ; la personne est l'être moral et juridique, responsable", "Le sujet est collectif, la personne individuelle"],
         ok=1, ex="La personne (du latin persona, le masque) désigne le moi en tant qu'il a des droits et des devoirs.", voir="quat"),
    dict(q="« Je ne peins pas l'être. Je peins le passage » : dans quel chapitre des Essais ?", r=["« Du repentir » (III, 2)", "« Au lecteur »", "« De l'institution des enfants » (I, 26)"],
         ok=0, ex="Le chapitre III, 2 s'ouvre sur l'idée d'un moi en perpétuel mouvement.", voir="c_pas"),
    dict(q="Dans la deuxième Méditation, Descartes définit le moi comme…", r=["un faisceau de perceptions", "une chose qui pense", "un corps qui sent"],
         ok=1, ex="« une chose qui pense ». Le « faisceau de perceptions » est la thèse de Hume.", voir="d_chose"),
    dict(q="Que montre l'exemple du morceau de cire ?", r=["Que les sens sont infaillibles", "Que l'esprit se connaît plus facilement que le corps", "Que le moi change sans cesse"],
         ok=1, ex="Tout change pour les sens, mais c'est l'esprit seul qui reconnaît la même cire.", voir="cire"),
    dict(q="Quel épisode des Confessions raconte un mensonge qui fait renvoyer une servante ?", r=["Le peigne cassé", "Le ruban volé (Marion)", "Le noyer de la terrasse"],
         ok=1, ex="Au livre II, Rousseau accuse Marion d'avoir volé le ruban qu'il a pris.", voir="rub"),
    dict(q="« Le vice a été pour moi un vêtement ; maintenant il est collé à ma peau » : qui parle ?", r=["Jekyll, chez Stevenson", "Lorenzo, dans Lorenzaccio de Musset", "Le narrateur du Horla"],
         ok=1, ex="Acte III, scène 3 : le masque du débauché est devenu son visage.", voir="c_lor"),
    dict(q="Sous quelle forme est écrit Le Horla de 1887 ?", r=["Un journal intime daté", "Une lettre à un médecin", "Une pièce de théâtre"],
         ok=0, ex="La forme du journal rend le lecteur témoin, date après date, de la dépossession du narrateur.", voir="ana_m"),
    dict(q="« Car Je est un autre » : où Rimbaud l'écrit-il ?", r=["Dans un poème des Illuminations", "Dans une lettre à Paul Demeny, le 15 mai 1871", "Dans Une saison en enfer"],
         ok=1, ex="Une lettre, dite « du voyant » ; deux jours plus tôt, à Izambard : « On me pense ».", voir="c_je"),
    dict(q="Dans la seconde topique de Freud (1923), le surmoi désigne…", r=["les pulsions", "les interdits intériorisés", "le moi profond"],
         ok=1, ex="Le ça porte les pulsions, le surmoi les interdits ; le moi tente de concilier les deux avec la réalité.", voir="top"),
    dict(q="« Je n'ai pas plus fait mon livre que mon livre m'a fait » : qui l'écrit ?", r=["Rousseau", "Montaigne", "Proust"],
         ok=1, ex="Essais, II, 18 : l'écriture de soi construit le moi autant qu'elle le décrit.", voir="c_fait"),
]

CREDITS = [
    "Textes cités d'après les éditions du domaine public (Wikisource), orthographe modernisée quand elle est ancienne ; "
    "Nietzsche dans la traduction d'Henri Albert. Sartre (œuvre protégée) : thèses résumées et une réplique courte.",
    "Portraits : Montaigne (portrait anonyme, musée Condé) ; Descartes (d'après Frans Hals) ; Pascal (copie d'après François II Quesnel) ; "
    "Rousseau (Maurice Quentin de La Tour, 1753) ; Alfred de Musset (Charles Landelle, musée d'Orsay) ; Charles Baudelaire (photographie d'Étienne Carjat, vers 1862) ; Victor Hugo (photographie d'Étienne Carjat, 1876) ; Arthur Rimbaud (photographie d'Étienne Carjat, 1872) ; "
    "Guy de Maupassant (photographie de Nadar, vers 1888) ; Nietzsche (Gustav Schultze, 1882) ; Freud (Max Halberstadt, vers 1921) ; "
    "Bergson (photographie Henri Manuel) : domaine public, Wikimedia Commons.",
    "Planches : Botticelli, Saint Augustin dans son cabinet de travail (1480, Florence) ; Rembrandt, Autoportrait (vers 1628, Rijksmuseum) et "
    "Autoportrait à l'âge de 63 ans (1669, National Gallery) ; Caravage, Narcisse (vers 1597-1599, Rome) ; Albrecht Dürer, Melencolia I (1514) ; "
    "André Brouillet, Une leçon clinique à la Salpêtrière (1887) ; Freud, Die Traumdeutung, page de titre (1900) : domaine public.",
    "Illustrations, schémas et sujet corrigé : faits pour le site. Polices : EB Garamond et Exlibris Titrage (d'après IM FELL), sous licence SIL OFL.",
]
