"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 7 : « La géographie à l'épreuve ».

Traduction et adaptation de g1_7.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md, section
« Épisode d'épreuve » : plus d'essay ni de DBQ de la DNL, mais les deux exercices de l'histoire-géographie de Terminale,
la réponse à une question problématisée (sujet du baccalauréat de juin 2025, traduit) et l'analyse de document (la carte
« Le pétrole et les points de passage stratégiques »). Les scènes de l'oral de la DNL deviennent une méthode de révision :
les six problématiques et les six notions clés du thème, une problématique en plan détaillé, une notion clé en cinq temps.
Mêmes scènes, mêmes visuels, mêmes repères ; cartes en français (g1-carte-routes-fr.jpg, g1-carte-choke-fr.jpg).
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-7"
NOTION = "Les espaces maritimes"
NUM = 7
TITRE = "La géographie à l'épreuve"
SUIVANT = "Épisode 8 · Récap"
RYTHME = "vivant"
PRONONCIATION = {"Yangshan": "Yang-chane", "Waigaoqiao": "Waï-gao-tchiao", "Donghai": "Dong-haï", "Chancay": "Tchann-kaï",
                 "Ningbo-Zhoushan": "Ning-bo Djo-chane", "Xi Jinping": "Si Djinn-ping", "Bab el-Mandeb": "Bab èl-Mann-dèb",
                 "Houthis": "Houtis", "Ormuz": "Or-mouze", "Ki-moon": "Ki-moune", "COSCO": "Cosco",
                 "Spratleys": "Spra-tlè", "Fiery Cross": "Faï-ri Croce", "Montego Bay": "Monn-té-go Bé",
                 "Ever Given": "Évère Guiv-n", "Unilever": "Unilévère", "H&M": "ache et ème", "Apple": "Apeul",
                 "Ningbo": "Ning-bo", "Shenzhen": "Chenn-djenn", "Busan": "Bou-sann", "EVP": "é-vé-pé", "ZEE": "zé-eu-eu",
                 "CMA CGM": "cé-èm-a cé-gé-èm", "Jersey": "Jèr-zè"}

CARTE_ROUTES = "Carte : la maritimisation de l'économie mondiale · données Natural Earth"
CARTE_CHOKE = "Carte : le pétrole et les points de passage stratégiques · données Natural Earth"

SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="aube", humeur="lumiere", carton=False, beats=[
        "{q1}Tu connais le thème, maintenant. Les navires, les détroits, l'Arctique, la mer de Chine méridionale, la France. "
        "Mais le jour de l'épreuve, sauras-tu t'en servir ?",
        "{-q1}{plan}Alors, place à l'atelier. {plan.1}D'abord, les exercices de l'épreuve, et la règle d'or d'une réponse de géographie. "
        "{plan.2}Puis la question problématisée : un vrai sujet du baccalauréat, de juin 2025, sur la maritimisation. Un plan, une introduction et un paragraphe, écrits pour cette vidéo. "
        "{plan.3}Ensuite, l'analyse d'une carte : quel est son intérêt, et jusqu'où peut-on aller au-delà ? "
        "{plan.4}Puis les grandes problématiques et les notions clés du thème. "
        "{plan.5}Et pour finir, cinq pièges qui coûtent des points.",
        "{-plan}{titre}",
        ("P", 3.0),
    ], vis={
        "q1": dict(type="question", t="Tu connais le thème. Sauras-tu t'en servir ?"),
        "plan": dict(type="liste", titre="Cet épisode, un atelier", items=[
            "Les exercices, et la règle d'or de la géographie", "La question problématisée : le sujet de juin 2025", "L'analyse de document : une carte du thème",
            "Les problématiques et les notions clés", "Cinq pièges"], x=170, y=130, w=940),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 7", t="La géographie à l'épreuve",
                      sous="question problématisée · analyse de document · notions · pièges"),
    }),

    # ================================================================ I. les exercices et la règle d'or
    dict(id="format", chap="Les exercices, et la règle d'or", fond="nuit", humeur="calme",
         retenir="Deux exercices : la réponse à une question problématisée et l'analyse de document(s), souvent l'un en histoire, l'autre en géographie. En géographie : une idée, un exemple situé, une phrase de lien.",
         beats=[
        "{fmt}En histoire-géographie, en Terminale, tu rencontres deux grands exercices. {fmt.1}La réponse à une question problématisée : "
        "un texte organisé, qui répond à une question précise. "
        "{fmt.2}Et l'analyse de document : présenter un document, l'expliquer, le critiquer. "
        "{fmt.3}Dans un même devoir, ils sont souvent associés : l'un porte sur l'histoire, l'autre sur la géographie.",
        "{-fmt}{qs}Que va-t-on te demander ? {qs.1}Certaines questions demandent d'expliquer : pourquoi, comment. Il faut alors plusieurs causes, et tu te surprends à écrire « parce que ». "
        "{qs.2}D'autres demandent de discuter : dans quelle mesure, est-ce vrai ? Il faut alors peser. "
        "Le pour, le contre, une hiérarchie des facteurs, et une réponse claire. "
        "{qs.3}Et l'analyse de document : tu présentes le document, tu l'expliques avec tes connaissances, et tu en montres l'intérêt et les limites.",
        ("P", 0.6),
        "{-qs}{regle}Et en géographie, une règle compte plus que toutes les autres. {regle.1}Une idée, en une phrase. "
        "{regle.2}Un exemple situé : un lieu nommé, et un ou deux faits précis. {regle.3}Et une phrase qui relie : cela montre que… "
        "Une idée, un lieu, un lien.",
        "{-regle}{ex0}Écoute-la fonctionner. L'idée : les ports gagnent le large pour accueillir les navires géants. "
        "L'exemple : à Shanghai, le port est passé du centre-ville à l'estuaire, à Waigaoqiao, puis au large, sur les îles remblayées de Yangshan, "
        "reliées au continent par le pont de Donghai, pour des navires d'un tirant d'eau allant jusqu'à environ seize mètres. "
        "Le lien : cela montre que les ports suivent les navires géants vers le large.",
    ], vis={
        "fmt": dict(type="liste", titre="Histoire-géographie · deux exercices", items=[
            "La réponse à une question problématisée", "L'analyse de document(s)", "Souvent dans un même devoir : l'un en histoire, l'autre en géographie"],
            x=170, y=140, w=940),
        "qs": dict(type="liste", titre="Deux sortes de questions", cles=["parce que", "réponse claire"], items=[
            "Expliquer · pourquoi, comment : plusieurs causes… « parce que »", "Discuter · dans quelle mesure : pour, contre, hiérarchie, réponse claire",
            "Analyse de document : présenter, expliquer, intérêt et limites"], x=170, y=140, w=940),
        "regle": dict(type="liste", titre="La règle d'or de la géographie", cles=["idée", "situé", "relie"], items=[
            "Une idée, en une phrase", "Un exemple situé : un lieu nommé + un ou deux faits", "Une phrase qui relie : « Cela montre que… »"],
            x=150, y=150, w=980),
        "ex0": dict(type="note", terme="Idée · exemple · lien", cles=["large", "Yangshan", "suivent"],
                    t="Les ports gagnent le large pour accueillir les navires géants. Shanghai : centre-ville → Waigaoqiao → les îles de Yangshan, "
                      "pont de Donghai, navires d'un tirant d'eau allant jusqu'à ≈ 16 m. Cela montre que les ports suivent les navires géants vers le large.",
                    etape="Une idée · un lieu · un lien", x=150, y=170, w=980),
    }),

    # ================================================================ II. le sujet de 2025
    dict(id="sujet", chap="Question problématisée · juin 2025", fond="nuit", humeur="tension",
         retenir="Juin 2025 : « La maritimisation est le facteur le plus important de l'organisation de l'économie mondiale. » Un superlatif : comparer, hiérarchiser, juger.",
         beats=[
        "{ex1}Juin 2025. Un sujet de géographie du baccalauréat. Le voici. "
        "La maritimisation est le facteur le plus important de l'organisation de l'économie mondiale. {!Discute}Discute cette affirmation.",
        "{-ex1}{mots}Avant d'écrire une ligne, décortique le sujet. "
        "{mots.1}La maritimisation : le rôle croissant de la mer dans l'économie, et la concentration des hommes et des activités sur les littoraux. "
        "{mots.2}Le facteur le plus important : un superlatif. Tu dois donc comparer la maritimisation à d'autres facteurs… et les hiérarchiser. "
        "{mots.3}L'organisation de l'économie mondiale : la façon dont la production, les échanges et le pouvoir s'organisent dans l'espace. "
        "{mots.4}Et discuter l'affirmation. Tu ne te contentes pas d'être d'accord. Tu pèses, et tu tranches.",
        "{-mots}{pa1}",
        ("P", 2.0),
        "{-pa1}{piege}Le piège ? Presque tout le thème entre dans ce sujet. Le danger, c'est donc de raconter tout ce que tu sais sur la mer… "
        "au lieu de répondre. Chaque paragraphe doit dire comment la mer organise l'économie mondiale, ou pourquoi autre chose compte davantage.",
    ], vis={
        "ex1": dict(type="exo", niveau="essay", titre="« La maritimisation est le facteur le plus important de l'organisation de l'économie mondiale. » Discute cette affirmation.",
                    src="Sujet du baccalauréat, juin 2025 (traduction)", enonce=["Une réponse claire est attendue"]),
        "mots": dict(type="liste", titre="Décortiquer le sujet", cles=["superlatif", "espace", "pèses"], items=[
            "La maritimisation : le rôle croissant de la mer + les activités sur les littoraux", "« Le plus important » : un superlatif → comparer et hiérarchiser",
            "L'organisation de l'économie mondiale : production, échanges, pouvoir dans l'espace", "Discuter : tu pèses, puis tu tranches"],
            x=150, y=130, w=980),
        "pa1": dict(type="pause", t="Construis ton plan : deux ou trois parties, et la réponse que tu vas défendre.",
                    sous="Mets la vidéo en pause, écris ton plan, puis relance pour voir un modèle."),
        "piege": dict(type="note", terme="Le piège", cles=["répondre", "organise"],
                      t="Raconter tout ce que tu sais sur la mer, au lieu de répondre. Chaque paragraphe : comment la mer organise-t-elle l'économie, ou qu'est-ce qui compte davantage ?",
                      etape="Un superlatif appelle une hiérarchie", x=170, y=200, w=940),
    }),

    # ================================================================ III. le plan
    dict(id="planess", chap="Question problématisée · un plan", fond="nuit", humeur="lumiere",
         retenir="I. La maritimisation structure l'économie mondiale (80 % en volume, ports, points de passage, ressources). II. Mais elle sert d'autres facteurs (FTN, États, droit de la mer). Réponse : le facteur le plus visible, pas le plus important.",
         beats=[
        "{pl}Voici un plan possible, en deux parties. {pl.1}Première partie : la maritimisation structure l'économie mondiale. "
        "{pl.2}Deuxième partie : mais elle sert d'autres facteurs, les stratégies des firmes transnationales, et celles des États. "
        "{pl.3}Et la réponse, annoncée dès l'introduction : la maritimisation est le facteur le plus visible… pas le plus important. "
        "Elle est l'instrument d'autres stratégies.",
        "{-pl}{cr1}Pour la première partie, pense avec une carte. Quatre-vingts pour cent du commerce mondial, en volume, voyagent par la mer. "
        "Entre les trois pôles de l'économie mondiale : l'Amérique du Nord, l'Asie de l'Est, l'Europe de l'Ouest. Et la route la plus chargée de toutes relie l'Asie à l'Europe.",
        "{-cr1}{cr2}Zoomons sur l'Asie de l'Est. Shanghai : en 2024, le premier port du monde à traiter cinquante millions d'EVP en un an. "
        "Ningbo, Busan, Shenzhen… Le centre du transport maritime mondial est passé en Chine.",
        "{-cr2}{p1}Alors, la première partie. {p1.1}Les échanges entre les trois pôles. "
        "{p1.2}La conteneurisation et le gigantisme : le CMA CGM Notre Dame transporte vingt-quatre mille EVP. "
        "{p1.3}Les hubs, comme Shanghai. {p1.4}Les points de passage stratégiques : environ douze pour cent du commerce mondial par le canal de Suez. "
        "{p1.5}Et les ressources : environ trente pour cent du pétrole et du gaz du monde viennent de gisements en mer.",
        "{-p1}{p2}La deuxième partie retourne la question. {p2.1}Les firmes transnationales dessinent les chaînes de valeur : "
        "Apple, H&M et Unilever gardent leur siège dans les pays développés, tandis que les usines de leurs fournisseurs se trouvent souvent près des ports d'Asie. "
        "{p2.2}Les États tracent les routes : les Nouvelles Routes de la soie de la Chine, jusqu'au Pérou. "
        "{p2.3}Le droit de la mer décide à qui appartiennent les ressources : deux cents milles marins de ZEE. "
        "{p2.4}Et d'autres réseaux : la finance, les transports aériens et terrestres, le numérique. Même Internet passe par des câbles sous-marins. La mer est donc partout… mais qui décide ?",
    ], vis={
        "pl": dict(type="liste", titre="Un plan possible", cles=["structure", "sert", "visible"], items=[
            "I. La maritimisation structure l'économie mondiale", "II. Mais elle sert d'autres facteurs : les FTN et les États",
            "Réponse : le facteur le plus visible, pas le plus important"], x=150, y=150, w=980),
        "cr1": dict(type="tableau", img="g1-carte-routes-fr", de=[1.3, .5, .41], a=[1.38, .5, .41], legende=CARTE_ROUTES),
        "cr2": dict(type="tableau", img="g1-carte-routes-fr", de=[1.7, .74, .36], a=[2.1, .76, .33], legende=CARTE_ROUTES),
        "p1": dict(type="liste", titre="I. La maritimisation structure l'économie", items=[
            "Les échanges : 80 % en volume, entre trois pôles", "Le gigantisme : CMA CGM Notre Dame, 24 000 EVP",
            "Les hubs : Shanghai, 50 millions d'EVP (2024)", "Les points de passage : ≈ 12 % du commerce mondial par Suez",
            "Les ressources : ≈ 30 % du pétrole et du gaz en mer"], x=150, y=110, w=980),
        "p2": dict(type="liste", titre="II. Mais elle sert d'autres facteurs", items=[
            "Les FTN et les chaînes de valeur : Apple, H&M, Unilever", "Les États : les Nouvelles Routes de la soie, jusqu'au Pérou",
            "Le droit de la mer : 200 milles marins de ZEE", "D'autres réseaux : finance, transports aériens et terrestres, Internet"],
            x=150, y=120, w=980),
    }),

    # ================================================================ IV. l'introduction
    dict(id="intro", chap="Question problématisée · l'introduction", fond="aube", humeur="calme",
         retenir="Introduction : accroche · définitions · problématique · plan · réponse annoncée. Accroche : « le transport maritime est l'épine dorsale du commerce mondial et de l'économie mondiale » (Ban Ki-moon, 2016).",
         beats=[
        "{five}Passons à l'introduction. Cinq étapes, toujours dans cet ordre. {five.1}Une accroche. {five.2}Les définitions. {five.3}La problématique, sous forme de question. "
        "{five.4}Le plan. {five.5}Et la réponse, annoncée. Oui, dès l'introduction.",
        "{-five}Voici un modèle, écrit pour cette vidéo. D'abord l'accroche : une phrase du secrétaire général des Nations unies, Ban Ki-moon, "
        "le vingt-neuf septembre 2016.",
        ("C", "le transport maritime est l'épine dorsale du commerce mondial et de l'économie mondiale", "c_ban"),
        "{-c_ban}{mi}Puis les définitions. {mi.1}La maritimisation, c'est le rôle croissant de la mer dans l'économie, quatre-vingts pour cent du commerce mondial en volume, "
        "et la concentration des activités sur les littoraux. L'organisation de l'économie mondiale, c'est la façon dont la production, les échanges et le pouvoir s'organisent dans l'espace. "
        "{mi.2}La problématique : la mer est-elle la grande organisatrice de la mondialisation… ou seulement l'outil d'autres forces ? "
        "{mi.3}Le plan : nous verrons d'abord comment la maritimisation structure l'économie mondiale, puis comment elle dépend d'autres facteurs, qu'elle sert. "
        "{mi.4}Et la réponse : la maritimisation est le facteur le plus visible de l'organisation de l'économie mondiale, mais pas le plus important. "
        "Elle est l'instrument des stratégies des firmes transnationales et des États.",
    ], vis={
        "five": dict(type="liste", titre="Une introduction en cinq étapes", items=[
            "Une accroche", "Les définitions", "La problématique, sous forme de question", "Le plan", "La réponse, annoncée"], x=170, y=120, w=940),
        "c_ban": dict(type="cit", a="Ban Ki-moon", o="Secrétaire général de l'ONU, 29 septembre 2016 (traduction)", x=200, y=190, w=880),
        "mi": dict(type="liste", titre="Une introduction modèle", cles=["organisatrice", "instrument"], items=[
            "Définitions : la maritimisation · l'organisation de l'économie mondiale", "Problématique : la grande organisatrice, ou seulement un outil ?",
            "Plan : I. elle structure · II. elle sert d'autres facteurs", "Réponse : le facteur le plus visible, pas le plus important · l'instrument des FTN et des États"],
            x=150, y=130, w=980),
    }),

    # ================================================================ V. un paragraphe
    dict(id="para", chap="Question problématisée · un paragraphe modèle", fond="nuit", humeur="tension",
         retenir="Paragraphe modèle : les États façonnent les routes maritimes · Chancay, Pérou : 60 % COSCO, novembre 2024, temps et coût de traversée vers Shanghai et Ningbo-Zhoushan réduits de 20 % · cela montre que la stratégie d'un État trace la route.",
         beats=[
        "{cz}Maintenant, un paragraphe de la deuxième partie, avec la règle d'or. Regarde la côte ouest de l'Amérique du Sud. Ce pointillé, à travers le Pacifique, est une nouvelle ligne des Nouvelles Routes de la soie. "
        "Il aboutit à Chancay, au Pérou.",
        "{-cz}{mp}Voici le paragraphe, écrit pour cette vidéo. "
        "{mp.1}Les États façonnent aussi les routes maritimes. La Chine, qu'on a qualifiée de thalassocratie commerciale à cause de la domination de sa façade portuaire, "
        "trace de nouvelles routes par ses Nouvelles Routes de la soie, pour sécuriser ses approvisionnements en matières premières et en produits alimentaires. "
        "{mp.2}Le port de Chancay, au Pérou, en est l'exemple le plus net. Détenu à soixante pour cent par l'entreprise chinoise COSCO, il a été inauguré en présence de Xi Jinping "
        "en novembre 2024, et ses lignes directes vers Shanghai et Ningbo-Zhoushan réduisent de vingt pour cent le temps et le coût de la traversée, par rapport aux routes qui font escale au Mexique. "
        "{mp.3}Cela montre que la mer n'organise pas les échanges à elle seule : la route est tracée par la stratégie d'un État… et le navire ne fait que la suivre.",
        ("P", 0.8),
        "{-mp}{bil}Encore une habitude. Termine chaque partie par un petit bilan. {bil.1}À la fin de la première partie : la maritimisation est le cadre de l'économie mondiale. "
        "{bil.2}À la fin de la deuxième : mais ce cadre est dessiné par les entreprises et les États. "
        "{bil.3}Et la conclusion les rassemble : les firmes transnationales et les États décident où vont les navires. La maritimisation est le facteur le plus visible. Ce n'est pas le plus important.",
    ], vis={
        "cz": dict(type="tableau", img="g1-carte-routes-fr", de=[1.5, .3, .42], a=[2.2, .27, .5], legende=CARTE_ROUTES),
        "mp": dict(type="liste", titre="Paragraphe modèle · partie II", cles=["idée", "situé", "montre"], items=[
            "Idée : les États façonnent les routes maritimes · les Nouvelles Routes de la soie, pour les matières premières et l'alimentation",
            "Exemple situé : Chancay, Pérou · 60 % COSCO · nov. 2024 · −20 % de temps et de coût vers Shanghai et Ningbo-Zhoushan",
            "Lien : cela montre que la stratégie d'un État trace la route ; le navire la suit"], x=150, y=140, w=980),
        "bil": dict(type="liste", titre="Un petit bilan à la fin de chaque partie", items=[
            "Fin du I : la maritimisation est le cadre de l'économie mondiale", "Fin du II : mais les entreprises et les États le dessinent",
            "Conclusion : le facteur le plus visible, pas le plus important"], x=150, y=150, w=980),
    }),

    # ================================================================ VI. analyse de document : la démarche
    dict(id="dbq_a", chap="Analyse de document · l'intérêt d'une carte", fond="nuit", humeur="tension",
         retenir="Analyse de document : le bilan critique dès la première ligne (très / assez / en partie / peu utile) · le document en une phrase · ses apports, plusieurs arguments · ses limites, plusieurs arguments.",
         beats=[
        "{cm}Passons à l'analyse de document, sur une carte du thème. Les cercles jaunes : le pétrole en transit en 2023, en millions de barils par jour, "
        "d'après l'Agence américaine d'information sur l'énergie. Les lignes grises : les flux de pétrole, et la route du Cap. En rouge, les attaques contre des navires. En violet, les pays qui comptent le plus d'actes de piraterie, d'après le ministère français des Armées.",
        "{-cm}{ex3}La consigne, écrite pour cette vidéo : {!Montre}montre l'intérêt et les limites de cette carte pour comprendre pourquoi les points de passage stratégiques sont stratégiques.",
        "{-ex3}{st}La démarche, à chaque fois. {st.1}Dès la première ligne, ton bilan critique : la carte est très, assez, en partie ou peu utile. "
        "{st.2}Puis le document, en une phrase : sa nature, sa date, ses sources. "
        "{st.3}Puis un paragraphe sur ses apports, avec plusieurs arguments. {st.4}Puis un paragraphe sur ses limites : c'est là que tes connaissances font le travail.",
        "{-st}{pa2}",
        ("P", 2.0),
        "{-pa2}{j1}Un modèle. {j1.1}La carte est très utile pour comprendre pourquoi les points de passage maritimes sont stratégiques. "
        "C'est une carte thématique mondiale du pétrole en transit par les principaux détroits et canaux en 2023, établie d'après l'Agence américaine d'information sur l'énergie, "
        "avec des données sur la piraterie du ministère français des Armées.",
        "{-j1}{cz2}Ses apports. D'abord, elle montre la concentration : vingt-trois virgule sept millions de barils par jour par le détroit de Malacca, "
        "vingt virgule neuf par Ormuz… contre deux virgule un pour Panama. Ensuite, les risques en ces points étroits : les attaques des Houthis "
        "près de Bab el-Mandeb depuis la fin de 2023, l'Ever Given dans le canal de Suez en mars 2021, la piraterie autour de l'Indonésie et de Singapour. "
        "Enfin, l'alternative : la longue route du Cap. Et ses chiffres du pétrole sont datés et sourcés.",
        "{-cz2}{lim}Ses limites. {lim.1}Elle ne montre que le pétrole : pas les conteneurs, alors qu'environ douze pour cent du commerce mondial passent par Suez. "
        "{lim.2}C'est un instantané de 2023. En 2025, Suez était tombé de huit virgule huit à quatre virgule neuf millions de barils par jour, "
        "et le Cap était monté de six à neuf virgule un : le détour imposé par les Houthis, en chiffres. "
        "{lim.3}Les chiffres de la piraterie ne sont pas datés, et ils cachent la tendance : d'un sommet de six cent soixante-huit actes en 2011, à trois cent soixante-quinze en 2020. "
        "{lim.4}Et à l'échelle mondiale, elle ne peut pas montrer un détroit lui-même : Malacca ne fait qu'environ trois kilomètres de large en son point le plus étroit. "
        "Malgré tout, la carte montre l'essentiel : le pétrole mondial dépend d'une poignée de passages étroits.",
    ], vis={
        "cm": dict(type="tableau", img="g1-carte-choke-fr", de=[1.3, .5, .43], a=[1.4, .52, .42], legende=CARTE_CHOKE),
        "ex3": dict(type="exo", niveau="dbq", titre="Montre l'intérêt et les limites de cette carte pour comprendre pourquoi les points de passage maritimes sont stratégiques.",
                    src="Consigne écrite pour cette vidéo, sur une carte du thème", enonce=["Analyse de document"],
                    donnees=["Le pétrole et les points de passage stratégiques : pétrole en transit, 2023 (EIA)", "piraterie (ministère français des Armées)"]),
        "st": dict(type="liste", titre="Analyser un document : la démarche", cles=["bilan", "phrase", "apports", "limites"], items=[
            "Première ligne : le bilan critique (très / assez / en partie / peu utile)", "Le document en une phrase",
            "Un paragraphe d'apports, plusieurs arguments", "Un paragraphe de limites, plusieurs arguments"], x=150, y=130, w=980),
        "pa2": dict(type="pause", t="Écris tes deux premières lignes : le bilan critique, puis la carte en une phrase.",
                    sous="Mets la vidéo en pause, écris-les, puis relance pour voir un modèle."),
        "j1": dict(type="note", terme="Modèle · les deux premières lignes", cles=["très utile", "thématique"],
                   t="Très utile. Une carte thématique mondiale du pétrole en transit par les détroits et canaux en 2023 (EIA), avec des données sur la piraterie (ministère français des Armées).",
                   etape="Le bilan d'abord · puis le document en une phrase", x=150, y=190, w=980),
        "cz2": dict(type="tableau", img="g1-carte-choke-fr", de=[1.8, .63, .44], a=[2.2, .66, .47], legende=CARTE_CHOKE),
        "lim": dict(type="liste", titre="Les limites · tes connaissances au travail", items=[
            "Le pétrole seulement : pourtant ≈ 12 % du commerce mondial passent par Suez", "Un instantané : en 2025, Suez 8,8 → 4,9 · le Cap 6 → 9,1",
            "Piraterie non datée : 668 actes en 2011 → 375 en 2020", "Échelle mondiale : Malacca fait ≈ 3 km de large au plus étroit"],
            x=150, y=130, w=980),
    }),

    # ================================================================ VII. au-delà du document
    dict(id="dbq_b", chap="Analyse de document · au-delà de la carte", fond="guerre", humeur="tension",
         retenir="Les points de passage rendent le commerce mondial vulnérable (Ever Given 2021, Houthis 2023, Malacca et le pétrole chinois) · mais le commerce s'adapte (le Cap, patrouilles navales, coopération). Plus lent et plus cher, rarement arrêté.",
         beats=[
        "{ex4}Une seconde question va plus loin. À l'aide de la carte et de tes connaissances : dans quelle mesure les points de passage stratégiques rendent-ils le commerce mondial vulnérable ?",
        "{-ex4}{cz3}Commence là où la carte est la plus brûlante : la mer Rouge. Suez, le vingt-trois mars 2021 : l'Ever Given, mis en travers du canal par des vents violents, "
        "l'a bloqué complètement pendant six jours, paralysant les échanges entre l'Asie et l'Europe. Puis Bab el-Mandeb, fin 2023 : après les attaques des Houthis, "
        "la route de Suez a été largement abandonnée pour celle du cap de Bonne-Espérance. Et en janvier 2026, CMA CGM a de nouveau envoyé trois services par le Cap.",
        "{-cz3}{vb}{vb.g}Pour : un seul navire, ou une seule crise, peut redessiner les routes du monde. "
        "Et pour un pays, le danger est national : environ soixante pour cent de tout le pétrole importé par la Chine passent par le détroit de Malacca, "
        "et la Chine voit dans cette dépendance son principal défi géopolitique en matière de points de passage. "
        "{vb.d}Contre : le commerce s'adapte. Le détour est plus long : de Rotterdam à Singapour, huit mille quatre cent quarante milles marins par Suez, "
        "contre onze mille neuf cent quarante par le Cap… mais il fonctionne. La piraterie a reculé depuis son sommet de 2011, en partie grâce aux patrouilles navales. "
        "Et les voisins coopèrent : la Malaisie, l'Indonésie et Singapour se partagent le détroit de Malacca et ses problèmes.",
        "{-vb}{jb}Et la réponse. Dans une large mesure, les points de passage rendent le commerce mondial vulnérable. Mais ils le rendent plus lent et plus cher "
        "bien plus souvent qu'ils ne l'arrêtent.",
    ], vis={
        "ex4": dict(type="exo", niveau="dbq", titre="À l'aide de la carte et de tes connaissances, dans quelle mesure les points de passage stratégiques rendent-ils le commerce mondial vulnérable ?",
                    src="Question écrite pour cette vidéo", enonce=["Un paragraphe argumenté · la carte + tes connaissances"]),
        "cz3": dict(type="tableau", img="g1-carte-choke-fr", de=[2.2, .6, .45], a=[1.8, .58, .40], legende=CARTE_CHOKE),
        "vb": dict(type="cols", g="Vulnérable", gq="Ever Given : 6 jours (2021) · Houthis → le Cap (fin 2023) · ≈ 60 % du pétrole importé par la Chine via Malacca",
                   d="Mais le commerce s'adapte", dq="le Cap : 11 940 contre 8 440 milles marins (Rotterdam–Singapour) · piraterie en recul depuis 2011 · les voisins de Malacca coopèrent",
                   vs="vs"),
        "jb": dict(type="note", terme="La réponse", cles=["large mesure", "plus lent", "plus cher"],
                   t="Dans une large mesure, les points de passage rendent le commerce mondial vulnérable. Mais ils le rendent plus lent et plus cher bien plus souvent qu'ils ne l'arrêtent.",
                   etape="Peser · trancher · justifier", x=150, y=200, w=980),
    }),

    # ================================================================ VIII. problématiques et notions clés
    dict(id="oral", chap="Les problématiques et les notions clés", fond="aube", humeur="calme",
         retenir="Réviser le thème par ses grandes questions : six problématiques (un plan pour chacune, un bilan à la fin de chaque partie) et six notions clés (une définition par cœur, des exemples situés).",
         beats=[
        "{or}Pour réviser, pars des grandes questions du thème. {or.1}Il y en a six : pour chacune, prépare un plan, au brouillon, en quelques minutes. "
        "{or.2}Et termine chaque partie par un petit bilan. {or.3}À côté, six notions clés : pour chacune, une définition à savoir par cœur. "
        "{or.4}Et des exemples précis, situés.",
        "{-or}{ki}Voici les six problématiques. {ki.1}Quels sont les principaux facteurs qui façonnent les flux du commerce maritime ? "
        "{ki.2}Dans quelle mesure l'importance géostratégique des espaces maritimes est-elle une source de conflits internationaux, plutôt que de coopération ? "
        "{ki.3}Les avantages des nouvelles routes maritimes de l'Arctique l'emportent-ils largement sur les contraintes ? "
        "{ki.4}Pourquoi les espaces maritimes étudiés sont-ils source de tensions géopolitiques ? "
        "{ki.5}Quelle est l'importance de la maritimisation dans l'organisation de l'économie mondiale ? "
        "{ki.6}Et : en t'appuyant sur l'exemple de la France, et sur d'autres exemples étudiés, quel rôle jouent les puissances maritimes dans l'espace maritime mondial ?",
        "{-ki}{kt}Et six notions clés. {kt.1}L'Arctique. {kt.2}La conteneurisation. {kt.3}Les zones économiques exclusives. {kt.4}La mondialisation. "
        "{kt.5}Les points de passage stratégiques. {kt.6}Et la puissance maritime.",
        "{-kt}{tip}Tu as remarqué ? La problématique numéro cinq, c'est presque le sujet de juin 2025. Ton plan de question problématisée sert donc deux fois. "
        "Prépare une fois… sers-t'en deux fois.",
    ], vis={
        "or": dict(type="liste", titre="Réviser le thème par ses grandes questions", items=[
            "Six problématiques : un plan pour chacune", "Un petit bilan à la fin de chaque partie",
            "Six notions clés : une définition par cœur", "Pour chaque notion : des exemples situés"],
            x=170, y=130, w=940),
        "ki": dict(type="liste", titre="Le thème · six problématiques", items=[
            "Les facteurs des flux du commerce maritime",
            "Espaces maritimes : conflit plutôt que coopération ?",
            "Routes arctiques : avantages contre contraintes",
            "Les tensions géopolitiques en mer : pourquoi ?",
            "La maritimisation et l'économie mondiale",
            "La France : le rôle des puissances maritimes"], x=90, y=80, w=1100),
        "kt": dict(type="liste", titre="Le thème · six notions clés", items=["L'Arctique", "La conteneurisation", "Les zones économiques exclusives (ZEE)", "La mondialisation", "Les points de passage stratégiques", "La puissance maritime"], x=250, y=110, w=780),
        "tip": dict(type="note", terme="Prépare une fois, sers-t'en deux fois", cles=["cinq", "juin 2025"],
                    t="La problématique 5, c'est presque le sujet de juin 2025 : le même plan, la même réponse, les mêmes exemples.",
                    etape="L'importance de la maritimisation…", x=170, y=200, w=940),
    }),

    # ================================================================ IX. une problématique en plan détaillé
    dict(id="oralki", chap="Une problématique en plan détaillé", fond="nuit", humeur="tension",
         retenir="La réponse dans l'introduction · un bilan à la fin de chaque partie · une conclusion qui les confirme. Plus souvent le conflit, mais le droit de la mer rend la coopération possible.",
         beats=[
        "{ki2}Préparons-en une. Dans quelle mesure l'importance géostratégique des espaces maritimes "
        "est-elle une source de conflits internationaux, plutôt que de coopération ?",
        "{-ki2}{pa3}",
        ("P", 2.0),
        "{-pa3}{oi}Voici un plan détaillé. {oi.1}L'introduction, avec la réponse tout de suite : les espaces maritimes sont plus souvent une source de conflits, "
        "mais le droit de la mer rend aussi la coopération possible. "
        "{oi.2}Première partie : une source de conflits. La ligne en neuf traits de la Chine, et son île artificielle sur le récif de Fiery Cross, aux îles Spratleys. "
        "La sentence du douze juillet 2016, qui a rejeté cette ligne… ignorée. Environ deux cent vingt navires de la milice dans la ZEE des Philippines, en mars 2021. "
        "Et l'Arctique, où les États-Unis, la Chine et la Russie sont désormais en concurrence. "
        "{oi.3}Puis la dernière ligne de la partie, le bilan : là où des routes et des ressources sont en jeu, la force l'emporte souvent sur le droit. "
        "{oi.4}Deuxième partie : mais aussi une source de coopération. Le droit de la mer lui-même, avec les ZEE et l'arbitrage. L'accord entre Israël et le Liban, en 2022, "
        "entre deux pays techniquement en guerre. Les voisins du détroit de Malacca. Et le traité sur la haute mer, adopté en 2023. "
        "{oi.5}Bilan : la coopération est réelle… mais plus lente, et elle dépend de la bonne volonté des États. "
        "{oi.6}Et la conclusion : confirmer la réponse, rappeler les deux bilans, et ouvrir.",
        "{-oi}{why}Pourquoi un bilan à la fin de chaque partie ? Parce qu'on ne répond pas à une question « dans quelle mesure » seulement dans la conclusion. "
        "Tu pèses tout au long. L'introduction annonce ta réponse, chaque partie se termine par un petit bilan, et la conclusion les confirme. "
        "Et au brouillon, des notes courtes, pas un texte rédigé : tu gagnes du temps.",
    ], vis={
        "ki2": dict(type="question", t="Conflit plutôt que coopération ?"),
        "pa3": dict(type="pause", t="Ta réponse en une phrase : conflit, coopération… ou les deux, et lequel pèse le plus ?",
                    sous="Mets la vidéo en pause, écris-la, puis relance pour voir un plan modèle."),
        "oi": dict(type="liste", titre="Un plan détaillé modèle", cles=["Réponse", "Bilan"], items=[
            "Introduction · Réponse : plus souvent le conflit",
            "I. Conflit : ligne en neuf traits · sentence de 2016 ignorée",
            "Bilan : la force l'emporte souvent sur le droit",
            "II. Coopération : Israël–Liban 2022 · haute mer",
            "Bilan : une coopération réelle, mais plus lente",
            "Conclusion : confirmer, rappeler, ouvrir"], x=90, y=70, w=1100),
        "why": dict(type="note", terme="Peser tout au long", cles=["annonce", "petit bilan", "confirme"],
                    t="L'introduction annonce ta réponse, chaque partie se termine par un petit bilan, la conclusion les confirme.",
                    etape="Au brouillon : des notes courtes, pas un texte rédigé", x=170, y=200, w=940),
    }),

    # ================================================================ X. une notion clé
    dict(id="oralkt", chap="Une notion clé en cinq temps", fond="nuit", humeur="calme",
         retenir="Une notion clé en cinq temps : définition · origines · caractéristiques · débats et limites · liens. ZEE : 200 milles marins, convention des Nations unies sur le droit de la mer, Montego Bay, 1982.",
         beats=[
        "{kt2}Et maintenant, une notion clé : les zones économiques exclusives. En cinq temps. "
        "{kt2.1}La définition, à savoir par cœur. Les zones économiques exclusives sont des bandes de deux cents milles marins à partir des côtes, "
        "dans lesquelles l'État côtier exerce sa juridiction sur l'exploration et l'exploitation des ressources marines. "
        "{kt2.2}Les origines : elles ont été créées par la convention des Nations unies sur le droit de la mer, signée à Montego Bay, en Jamaïque, en 1982, et en vigueur depuis 1994.",
        "{kt2.3}Les caractéristiques. L'État contrôle la pêche, les minerais et le pétrole… mais il ne peut pas interdire le passage légal. Le CMA CGM Notre Dame traverse librement des dizaines de ZEE ; un chalutier étranger ne peut pas y pêcher sans autorisation. "
        "Et là où deux ZEE se chevauchent, les États doivent s'entendre sur une limite qui aboutisse à une solution équitable : c'est l'article soixante-quatorze de la convention. "
        "En pratique, ils partent souvent d'une ligne à mi-distance des côtes, puis l'ajustent.",
        "{kt2.4}Débats et limites. Le partage de la mer, de ses limites et de l'accès à ses ressources, peut diviser même des alliés. Jersey, mai 2021 : dans une querelle de licences de pêche après le Brexit, "
        "la France a menacé de couper l'électricité de l'île, dont quatre-vingt-quinze pour cent arrivent par trois câbles sous-marins venus de France. "
        "Et au-delà des ZEE s'étend la haute mer, où aucun État ne commande… et où le contrôle est faible.",
        "{kt2.5}Les liens. La France : environ dix virgule sept millions de kilomètres carrés de ZEE, la deuxième du monde, grâce à ses territoires d'outre-mer. "
        "Et la mer de Chine méridionale, où tenir des îles, c'est revendiquer des ZEE autour d'elles… et donc leurs ressources.",
    ], vis={
        "kt2": dict(type="liste", titre="Notion clé · les zones économiques exclusives", items=[
            "Définition : 200 milles marins où l'État côtier contrôle les ressources",
            "Origines : la convention des Nations unies sur le droit de la mer, Montego Bay, 1982 · en vigueur en 1994",
            "Caractéristiques : les ressources, pas le passage · ZEE qui se chevauchent : une limite à négocier, souvent près de la ligne médiane",
            "Débats et limites : le partage de la mer divise même des alliés (licences de pêche de Jersey, 2021) · la haute mer au-delà",
            "Liens : la France, 10,7 millions de km² · la mer de Chine méridionale"], x=110, y=110, w=1060),
    }),

    # ================================================================ XI. les pièges
    dict(id="pieges", chap="Cinq pièges", fond="guerre", humeur="mystere",
         retenir="80 % du commerce mondial EN VOLUME · une ZEE : les ressources, pas le passage · détroit = naturel, canal = creusé par l'homme · route maritime du Nord : la Russie ; passage du Nord-Ouest : le Canada · la France : 2e ZEE, mais Marseille 53e port.",
         beats=[
        "{pi}Pour finir, cinq pièges de ce thème. "
        "{pi.1}Un : quatre-vingts pour cent du commerce mondial… en volume. Ajoute toujours « en volume ». "
        "{pi.2}Deux : une ZEE donne le contrôle des ressources, pas du passage. "
        "{pi.3}Trois : un détroit est naturel, un canal est creusé par l'homme. Malacca, Ormuz, Bab el-Mandeb sont des détroits. Suez et Panama sont des canaux. "
        "{pi.4}Quatre : la route maritime du Nord longe la Russie. Le passage du Nord-Ouest traverse l'archipel arctique canadien. Ne les inverse pas. "
        "{pi.5}Et cinq : la France a la deuxième ZEE du monde… mais Marseille, son premier port, n'est que cinquante-troisième au monde par le tonnage. "
        "Un immense domaine maritime, ce n'est pas la même chose qu'une puissance portuaire.",
        "{-pi}{fin}Prochain et dernier épisode : tout le thème, en un récap.",
        ("P", 2.0),
    ], vis={
        "pi": dict(type="liste", titre="Cinq pièges", items=[
            "80 % du commerce mondial… en volume", "ZEE : les ressources, pas le passage", "Détroit = naturel · canal = creusé par l'homme",
            "Route maritime du Nord : la Russie · passage du Nord-Ouest : le Canada", "La France : 2e ZEE, mais Marseille seulement 53e port"],
            x=150, y=120, w=980),
        "fin": dict(type="mot", t="Prochain épisode : le récap", g="Épisode 8 · tout le thème", y=270, taille=78),
    }),
]

QUIZ = [
    dict(q="Quels sont les deux grands exercices de l'histoire-géographie en Terminale ?", r=["La dissertation et le commentaire de texte",
         "La réponse à une question problématisée et l'analyse de document(s)", "Le croquis et la dissertation", "Le QCM et l'exposé oral"], ok=1, voir="fmt",
         ex="Dans un même devoir, ils sont souvent associés : l'un en histoire, l'autre en géographie."),
    dict(q="Quelle est la règle d'or d'une réponse de géographie ?", r=["Un tableau de chiffres mondiaux", "Trois exemples pour chaque idée",
         "Une idée, un exemple situé, une phrase de lien", "Une longue citation"], ok=2, voir="regle",
         ex="Une idée, un lieu nommé avec un ou deux faits précis, et « Cela montre que… »."),
    dict(q="Pourquoi « le facteur le plus important » compte-t-il dans le sujet de juin 2025 ?", r=["C'est un superlatif : il faut comparer et hiérarchiser les facteurs",
         "Il demande seulement une définition", "Il oblige à être d'accord", "Il limite le sujet à la France"], ok=0, voir="mots",
         ex="Discuter l'affirmation : peser la maritimisation face à d'autres facteurs, puis trancher."),
    dict(q="Quel exemple illustre « les États façonnent les routes maritimes » ?", r=["L'Ever Given dans le canal de Suez", "Chancay, au Pérou, et les Nouvelles Routes de la soie",
         "La réserve naturelle de Scandola", "Le minerai de fer de Port Hedland"], ok=1, voir="mp",
         ex="Détenu à 60 % par COSCO, inauguré en novembre 2024 : ses lignes directes vers Shanghai et Ningbo-Zhoushan réduisent de 20 % le temps et le coût de la traversée."),
    dict(q="Que doit contenir la première ligne d'une analyse de document, selon la démarche de cet épisode ?", r=["Une citation", "La date de la carte", "Un bilan critique : très / en partie utile…",
         "Une définition"], ok=2, voir="st",
         ex="Puis le document en une phrase, un paragraphe d'apports et un paragraphe de limites."),
    dict(q="Laquelle est une vraie LIMITE de la carte « Le pétrole et les points de passage stratégiques » ?", r=["Elle ne montre que le pétrole, en 2023", "Elle est sourcée",
         "Elle montre Malacca et Ormuz", "Elle montre la route du Cap"], ok=0, voir="lim",
         ex="En 2025, Suez était tombé à 4,9 millions de barils par jour et le Cap était monté à 9,1."),
    dict(q="Dans un plan détaillé de question « dans quelle mesure », où place-t-on un bilan ?", r=["Seulement dans la conclusion", "À la fin de chaque partie",
         "Avant l'introduction", "Nulle part : c'est une règle des notions clés"], ok=1, voir="oi",
         ex="L'introduction annonce la réponse, chaque partie se termine par un bilan, la conclusion les confirme."),
    dict(q="Quelle affirmation sur une ZEE est exacte ?", r=["Elle s'étend sur 12 milles marins", "L'État peut interdire tous les navires étrangers",
         "Elle donne à l'État côtier le contrôle des ressources jusqu'à 200 milles marins", "Elle a été créée en 2023"], ok=2, voir="kt2",
         ex="Convention des Nations unies sur le droit de la mer, Montego Bay, 1982 : les ressources, pas le passage."),
]

CREDITS = [
    "Contenu : géographie de Terminale, thème « Les espaces maritimes, enjeux géopolitiques au cœur de la mondialisation ».",
    "Sujet du baccalauréat de juin 2025 (traduction) ; autres questions, plans et modèles écrits pour cette vidéo.",
    "Cartes : dessinées pour cette série à partir des données Natural Earth (domaine public) ; pétrole : Agence américaine d'information sur l'énergie (EIA, 2023) ; piraterie : ministère français des Armées.",
    "Citation de Ban Ki-moon (29 septembre 2016) en traduction française.",
    "Musique : originale. Voix : synthétique.",
]
