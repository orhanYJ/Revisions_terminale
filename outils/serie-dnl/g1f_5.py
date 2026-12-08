"""Géographie · « Les espaces maritimes » — édition française de la série vidéo G1, épisode 5 : « Revendications et puissance navale ».

Traduction et adaptation de g1_5.py (édition anglaise, gardée intacte) selon outils/serie-dnl/EDITION_FR.md :
mêmes scènes, mêmes visuels, mêmes repères ; cartes en français (dnl/serie/img/g1-carte-scs-fr.jpg, g1-carte-bases-fr.jpg).
Contenu : la mer de Chine méridionale (ligne en neuf traits, enjeux, la force contre le droit, un conflit mondialisé),
l'accord Israël-Liban de 2022, la puissance navale, les bases et la hiérarchie des marines. L'exercice d'examen devient un
paragraphe de réponse à une question problématisée, puis une analyse de la carte (méthode : jugement d'abord, document
présenté en une phrase, apports, limites).
"""

SITE = "dnl"
LANGUE = "fr"
CODE = "g1f-5"
NOTION = "Les espaces maritimes"
NUM = 5
TITRE = "Revendications et puissance navale"
SUIVANT = "Épisode 6 · La France, une grande puissance maritime"
RYTHME = "vivant"
PRONONCIATION = {"Spratleys": "Spra-tlè", "Hainan": "Haï-nann", "Paracels": "Para-cèl", "Senkaku": "Sènn-ka-kou", "Diaoyu": "Diao-you",
                 "Huizhou": "Houï-djo", "Palawan": "Pa-la-ouann", "Luçon": "Lu-sson", "Sonde": "Sonde",
                 "Brunei": "Brou-néï", "Karish": "Ka-riche", "Qana": "Ka-na",
                 "QatarEnergy": "Katar Énergie", "TotalEnergies": "Total Énergie", "Eni": "É-ni", "Sakamoto Shigeki": "Sa-ka-mo-to Chi-gé-ki",
                 "Sigonella": "Si-go-nèl-la", "Souda": "Sou-da", "Chinhae": "Tchinn-hè", "Sasebo": "Sa-sé-bo",
                 "Yokosuka": "Yo-ko-sou-ka", "Guantánamo": "Gouann-ta-na-mo", "Okinawa": "O-ki-na-oua",
                 "ZEE": "zé-eu-eu", "The Diplomat": "Ze Di-plo-matt", "Quad": "Kouad", "Whitsun": "Ouit-seun",
                 "Fiery Cross": "Faï-ri Croce", "Scarborough": "Scar-beu-reu", "US Navy": "Iou-èss Né-vi", "Rota": "Rota",
                 "Diego Garcia": "Diégo Garcia", "Council on Foreign Relations": "Caounseul onn Forine Riléchonnz"}

CARTE_SCS = "Carte : revendications territoriales en mer de Chine méridionale · données Natural Earth"
CARTE_BASES = "Carte : la puissance navale américaine, les bases avancées de l'US Navy · données Natural Earth"

# tonnage des bâtiments de combat au 1er janvier 2026 (revue Flottes de combat ; Euronaval, Defense Shipbuilding 2026)
MARINES = [("États-Unis", 3100000, "≈ 3,1 millions de t"), ("Chine", 1400000, "≈ 1,4 million de t"),
           ("Royaume-Uni", 324185, "324 185 t"), ("France", 259801, "259 801 t")]
COUL = {"États-Unis": "el", "Chine": "sa", "Royaume-Uni": "iv2", "France": "te"}


def barres_marines():
    """Barres verticales (droites épaisses) en millions de tonnes ; noms sous l'axe d'abord, puis les barres, chacune avec son tonnage."""
    noms = [dict(type="texte", x=i, y=-0.25, t=nom, c="iv") for i, (nom, t, e) in enumerate(MARINES, start=1)]
    barres = []
    for i, (nom, t, e) in enumerate(MARINES, start=1):
        barres.append(dict(type="droite", pts=[[i, 0.03], [i, max(0.04, t / 1e6 - 0.03)]], c=COUL.get(nom, "iv2"), ep=60, dur=0.8,
                           lbl=e, lp=[i, t / 1e6 + 0.32]))
    return noms + barres      # repères : noms {gn.1}…{gn.4}, barres {gn.5} (États-Unis) … {gn.8} (France)


SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", fond="nuit", humeur="mystere", carton=False, beats=[
        "{ph0}Mars 2021. Aux îles Spratleys, en mer de Chine méridionale, "
        "environ deux cent vingt bateaux de pêche chinois mouillent en formation militaire. "
        "Ils sont dans la zone économique exclusive des Philippines. Et ce ne sont pas des pêcheurs ordinaires : "
        "c'est la milice maritime chinoise.",
        "{-ph0}{q1}Alors, à qui appartient la mer ? Et que se passe-t-il quand le droit dit une chose… et la force une autre ?",
        "{-q1}{plan}Aujourd'hui, la quatrième partie du thème : les conflits en mer. {plan.1}D'abord, la mer de Chine méridionale sur la carte : qui revendique quoi. "
        "{plan.2}Puis pourquoi cette mer vaut qu'on se la dispute, et comment la force l'y emporte sur le droit. "
        "{plan.3}Ensuite, une frontière réglée par un accord, entre Israël et le Liban. "
        "{plan.4}Puis la puissance navale : ce qu'elle est, les bases, la hiérarchie des marines du monde. "
        "{plan.5}Et à la fin, à toi : un paragraphe argumenté et une analyse de document.",
        "{-plan}{titre}",
        ("P", 3.2),
    ], vis={
        "ph0": dict(type="tableau", img="g1-carte-scs-fr", de=[1.5, .5, .45], a=[2.4, .52, .55], legende=CARTE_SCS),
        "q1": dict(type="question", t="À qui appartient la mer : au droit, ou à la force ?"),
        "plan": dict(type="liste", titre="Épisode 5 · le plan", items=[
            "La mer de Chine méridionale sur la carte : qui revendique quoi ?", "IV.1 · Tous les enjeux dans une mer · la force contre le droit · un conflit mondialisé",
            "IV.1 · Une frontière réglée par un accord : Israël et le Liban", "IV.2 · La puissance navale : les bases, la hiérarchie des marines",
            "À toi : un paragraphe argumenté et une analyse de document"], x=150, y=120, w=980),
        "titre": dict(type="titre", sur="Géographie · Les espaces maritimes · Épisode 5", t="Revendications et puissance navale",
                      sous="Les conflits géopolitiques dans les espaces maritimes · partie IV du thème"),
    }),

    # ================================================================ la carte
    dict(id="carte", chap="La carte : la mer de Chine méridionale", fond="nuit", humeur="mystere",
         retenir="La ligne en neuf traits : la revendication de la Chine sur la plus grande partie de la mer de Chine méridionale. Disputés : les îles Paracels et Spratleys, le récif de Scarborough ; en mer de Chine orientale, les îles Diaoyu / Senkaku (Chine–Japon).",
         beats=[
        "{m1}Commençons par la carte. Voici la mer de Chine méridionale. La Chine au nord, avec l'île de Hainan. "
        "Le Viêt Nam à l'ouest. Les Philippines à l'est. La Malaisie, Brunei et l'Indonésie au sud. Et Taïwan, en haut, au nord-est.",
        "{-m1}{m2}Suis maintenant ce trait rouge en tirets. C'est la {!ligne en neuf traits}ligne en neuf traits de la Chine, tracée ici de façon approximative. "
        "Elle descend le long de la côte du Viêt Nam, fait le tour par le sud, puis remonte le long des Philippines. "
        "À l'intérieur, la Chine revendique des droits historiques sur presque toute la mer.",
        "{-m2}{m3}Et à l'intérieur de la ligne, des îles et des récifs sont disputés. {m3.1}Les îles Paracels, au nord-ouest. "
        "Les îles Spratleys, au sud. Et le récif de Scarborough, au large des Philippines.",
        "{-m3}{m4}Même histoire plus au nord, en mer de Chine orientale : la Chine et le Japon se disputent les îles Diaoyu, "
        "que le Japon appelle les îles Senkaku.",
        "{-m4}",
    ], vis={
        "m1": dict(type="tableau", img="g1-carte-scs-fr", de=[1.45, .5, .42], a=[1.55, .5, .45], legende=CARTE_SCS),
        "m2": dict(type="tableau", img="g1-carte-scs-fr", de=[1.55, .5, .45], a=[1.75, .48, .5], legende=CARTE_SCS),
        "m3": dict(type="tableau", img="g1-carte-scs-fr", de=[1.75, .48, .5], a=[2.0, .52, .46], legende=CARTE_SCS),
        "m4": dict(type="tableau", img="g1-carte-scs-fr", de=[2.0, .55, .35], a=[2.5, .63, .15], legende=CARTE_SCS),
    }),

    # ================================================================ IV.1, idée 1 : la ligne en neuf traits
    dict(id="ligne", chap="IV.1 · La ligne en neuf traits", fond="nuit", humeur="tension",
         retenir="La Chine revendique presque toute la mer de Chine méridionale à l'intérieur de sa ligne en neuf traits, contre le Viêt Nam, les Philippines, la Malaisie, Brunei et Taïwan. Exemple : le récif de Fiery Cross, une île artificielle construite et militarisée par la Chine.",
         beats=[
        "{def1}Première idée. En mer de Chine méridionale, la Chine revendique presque toute la mer à l'intérieur de sa ligne en neuf traits, "
        "{def1.1}contre les revendications de ses voisins.",
        "{-def1}{rivaux}Regarde qui d'autre est là. {rivaux.1}Le Viêt Nam. {rivaux.2}Les Philippines. {rivaux.3}La Malaisie. "
        "{rivaux.4}Brunei. {rivaux.5}Et Taïwan, qui revendique les mêmes îles que la Chine. Des revendications rivales sur les îles : les Paracels, les Spratleys et le récif de Scarborough.",
        ("P", 0.6),
        "{-rivaux}Pourquoi est-ce si important pour Pékin ? Parce que la mer est la porte d'entrée de la Chine. "
        "{portes}Cinq passages maritimes mènent à la mer de Chine méridionale et à l'Asie orientale. {portes.1}Le détroit de Taïwan. {portes.2}Le détroit de Luçon. "
        "{portes.3}Les passages à travers les Philippines. {portes.4}Le détroit de Malacca. {portes.5}Et le détroit de la Sonde. "
        "Qui contrôle cette mer contrôle les abords de la Chine.",
        "{-portes}{barbie}Et même les cartes sont contestées. En 2023, le Viêt Nam a interdit le film Barbie, "
        "parce qu'une de ses cartes semblait montrer la ligne en neuf traits. {barbie.1}Une carte dans un film… et elle devient un enjeu géopolitique.",
        "{-barbie}{ph1}Passons à l'exemple. Voici le récif de Fiery Cross, aux îles Spratleys, vu de l'espace. "
        "Sur ce récif, la Chine a construit une île artificielle, et elle l'a militarisée. Regarde la longue bande droite : une piste d'aviation, "
        "au milieu d'un archipel que ses voisins revendiquent aussi.",
        "{-ph1}{lien1}Cela montre que la Chine transforme la ligne en neuf traits en {!faits accomplis}faits accomplis sur le terrain.",
        ("P", 0.5),
        "{-lien1}",
    ], vis={
        "def1": dict(type="def", cles=["historiques", "neuf traits"], terme="Mot clé · la ligne en neuf traits",
                     t="La revendication de la Chine, au nom de droits historiques, sur la plus grande partie de la mer de Chine méridionale.",
                     etape="… contre les revendications de ses voisins", x=170, y=200, w=940),
        "rivaux": dict(type="liste", titre="Les autres pays qui revendiquent", items=[
            "Le Viêt Nam", "Les Philippines", "La Malaisie", "Brunei", "Taïwan (les mêmes revendications que la Chine)"], x=330, y=110, w=620),
        "portes": dict(type="liste", titre="Cinq passages vers la mer de Chine méridionale", cles=["abords"], items=[
            "Le détroit de Taïwan", "Le détroit de Luçon", "Les passages à travers les Philippines", "Le détroit de Malacca",
            "Le détroit de la Sonde"], x=200, y=110, w=880),
        "ph1": dict(type="tableau", img="g1-e5-fiery-cross", de=[1.0, .5, .5], a=[1.3, .45, .5],
                    legende="Récif de Fiery Cross, îles Spratleys, 2020 · image satellite SkySat, CC BY 2.0 (Wikimedia Commons)"),
        "lien1": dict(type="note", terme="Cela montre que…", cles=["faits", "terrain"],
                      t="La Chine transforme la ligne en neuf traits en faits accomplis sur le terrain : une île artificielle, militarisée.",
                      etape="Récif de Fiery Cross, îles Spratleys", x=170, y=200, w=940),
        "barbie": dict(type="mot", t="Le Viêt Nam interdit Barbie", g="2023 · une carte du film semblait montrer la ligne en neuf traits", y=250, taille=84),
    }),

    # ================================================================ IV.1, idée 2 : tous les enjeux
    dict(id="enjeux", chap="IV.1 · Tous les enjeux dans une mer", fond="aube", humeur="lumiere",
         retenir="La mer de Chine méridionale : environ 3,5 millions de km² · plus de 5 000 milliards de dollars d'échanges par an · poissons, récifs coralliens · pétrole et gaz · les abords de la Chine. Exemple : le gisement de pétrole Huizhou 19-6 (2025, plus de 100 millions de tonnes de pétrole en place).",
         beats=[
        "Deuxième idée. Pourquoi se battre pour cette mer ? {enj}Parce qu'elle concentre {!tous les enjeux maritimes}tous les enjeux maritimes à la fois. "
        "{enj.1}Une route commerciale : l'une des plus fréquentées du monde, entre le détroit de Malacca et les ports d'Asie orientale. "
        "{enj.2}Les poissons : c'est une source importante de poisson, et elle abrite certains des plus grands récifs coralliens du monde. "
        "{enj.3}Le pétrole et le gaz : elle repose sur de riches gisements d'hydrocarbures. "
        "{enj.4}Et le contrôle militaire des abords de la Chine.",
        "{-enj}{chiffre}Quelques chiffres. La mer couvre environ trois millions et demi de kilomètres carrés. "
        "{chiffre.1}Et plus de cinq mille milliards de dollars d'échanges traversent la région chaque année.",
        "{-chiffre}{prud}Attention à ce chiffre. Une autre estimation donne trois mille cinq cents milliards de dollars, "
        "par le détroit de Malacca et à travers la mer de Chine méridionale. {prud.1}Les estimations varient selon la source, "
        "et selon ce qu'elles comptent. Dans une copie, donne le chiffre avec sa source.",
        "{-prud}Et voici le mécanisme clé. {zee}{zee.1}Tenir une île, c'est revendiquer une ZEE autour d'elle, "
        "jusqu'à deux cents milles marins. {zee.2}Et une ZEE, ce sont les ressources de la mer : ses poissons, son pétrole, son gaz.",
        ("P", 0.5),
        "{-zee}{huiz}L'exemple : le gisement de pétrole Huizhou dix-neuf six, au large du sud de la Chine. "
        "{huiz.1}La Chine l'a découvert en 2025 : un gisement de plus de cent millions de tonnes de pétrole en place, dans la partie non disputée de sa ZEE.",
        "{-huiz}{lien2}Cela montre que les fonds marins de la région renferment de vraies richesses, "
        "{lien2.1}ce qui fait de chaque île disputée, et de chaque ZEE, un enjeu qui vaut d'être disputé.",
    ], vis={
        "enj": dict(type="liste", titre="Quatre enjeux dans une seule mer", cles=["commerciale", "poissons", "pétrole", "militaire"], items=[
            "Une route commerciale : l'une des plus fréquentées du monde, Malacca → les ports d'Asie orientale",
            "Les poissons, et certains des plus grands récifs coralliens du monde", "Le pétrole et le gaz : de riches gisements d'hydrocarbures",
            "Le contrôle militaire des abords de la Chine"], x=150, y=130, w=980),
        "chiffre": dict(type="mot", t="≈ 3,5 millions de km²", g="plus de 5 000 milliards de dollars d'échanges par an dans la région", y=250, taille=96),
        "prud": dict(type="note", terme="Attention", cles=["source"],
                     t="Une autre estimation : 3 500 milliards de dollars par le détroit de Malacca et à travers la mer de Chine méridionale.",
                     etape="Les estimations varient selon la source et ce qu'elles comptent : cite la source", x=170, y=200, w=940),
        "zee": dict(type="liste", titre="Pourquoi les îles comptent", cles=["île", "ressources"], items=[
            "Tenir une île → revendiquer une ZEE autour d'elle (200 milles marins)", "Une ZEE → les ressources de la mer : poissons, pétrole, gaz"],
            x=170, y=180, w=940),
        "huiz": dict(type="def", cles=["gisement", "non disputée"], terme="Exemple · le gisement de pétrole Huizhou 19-6",
                     t="Au large du sud de la Chine : un gisement de pétrole découvert en 2025.",
                     etape="Plus de 100 millions de tonnes de pétrole en place · dans la partie non disputée de la ZEE chinoise", x=170, y=200, w=940),
        "lien2": dict(type="note", terme="Cela montre que…", cles=["richesses", "disputé"],
                      t="Les fonds marins de la région renferment de vraies richesses…",
                      etape="… donc chaque île disputée et chaque ZEE vaut d'être disputée", x=170, y=200, w=940),
    }),

    # ================================================================ IV.1, idée 3 : la force contre le droit
    dict(id="force", chap="IV.1 · La force contre le droit", fond="guerre", humeur="tension",
         retenir="12 juillet 2016 : le tribunal arbitral, saisi par les Philippines, rejette la ligne en neuf traits ; la Chine l'ignore. Exemple : le récif de Whitsun, mars 2021, environ 220 navires de la milice dans la ZEE des Philippines.",
         beats=[
        "{arb}Troisième idée. En mer de Chine méridionale, la Chine impose la loi du plus fort là où le droit international lui a donné tort. "
        "D'abord, le droit. {arb.1}Le douze juillet 2016, un tribunal arbitral, saisi par les Philippines, "
        "a rejeté la ligne en neuf traits de la Chine. C'est un {!arbitrage}arbitrage : un différend réglé par un tribunal.",
        "{-arb}Pourquoi un tribunal ? Parce que la mer a un droit. {unclos}{unclos.1}La convention des Nations unies sur le droit de la mer, signée à Montego Bay en 1982, "
        "encadre la souveraineté sur les eaux depuis son entrée en vigueur en 1994 : elle a créé les ZEE, des bandes de deux cents milles marins depuis la côte. "
        "{unclos.2}Et dans sa ZEE, un État côtier a des droits exclusifs sur toutes les ressources des eaux et des fonds. "
        "Une ligne tracée sur la mer n'est donc jamais une simple ligne : elle décide à qui reviennent les poissons, le pétrole et le gaz.",
        "{-unclos}{loi}Mais la Chine ignore la décision. {loi.d}Elle maintient ses revendications, elle construit, elle envoie ses bateaux. "
        "D'où l'avertissement de la revue The Diplomat, en 2021 : {loi.1}si l'on laisse la Chine changer la situation par la force, "
        "la mer de Chine méridionale sera gouvernée par la loi du plus fort, et non par le droit.",
        "{-loi}{m5}Passons à l'exemple, retour sur la carte. Le récif de Whitsun, aux îles Spratleys. "
        "En mars 2021, environ deux cent vingt bateaux de pêche chinois mouillent en formation militaire "
        "dans la ZEE des Philippines, à environ cent soixante-quinze milles marins à l'ouest de Palawan.",
        "{-m5}{mil}Ces bateaux forment la {!milice maritime}milice maritime chinoise : des bateaux de pêche utilisés comme une force paramilitaire. "
        "{mil.1}Les Philippines ont protesté. Mais elles n'ont pas pu les faire partir.",
        "{-mil}{lien3}Cela montre qu'ici, {!la force décide}c'est la force, et non le droit, qui décide en mer.",
        ("P", 0.5),
        "{-lien3}",
    ], vis={
        "arb": dict(type="def", cles=["tribunal", "rejeté"], terme="12 juillet 2016 · la décision arbitrale",
                    t="Un tribunal arbitral, saisi par les Philippines, rejette la ligne en neuf traits de la Chine.",
                    etape="Arbitrage : le règlement d'un différend par un tribunal", x=170, y=200, w=940),
        "unclos": dict(type="liste", titre="Le droit de la mer · la convention de 1982", cles=["souveraineté", "exclusifs"], items=[
            "Signée à Montego Bay en 1982, en vigueur depuis 1994 : les ZEE, 200 milles marins depuis la côte",
            "Dans sa ZEE, l'État côtier a des droits exclusifs sur toutes les ressources des eaux et des fonds"],
            x=150, y=170, w=980),
        "loi": dict(type="cols", g="Le droit", gq="la décision de 2016 rejette la ligne en neuf traits", d="La force",
                    dq="la Chine ignore la décision : îles artificielles, milice maritime", vs="≠",
                    repere="The Diplomat, 2021 : la loi du plus fort plutôt que le droit"),
        "m5": dict(type="tableau", img="g1-carte-scs-fr", de=[1.3, .52, .5], a=[2.5, .55, .56], legende=CARTE_SCS),
        "mil": dict(type="def", cles=["paramilitaire"], terme="Mot clé · la milice maritime",
                    t="Des bateaux de pêche utilisés comme une force paramilitaire.",
                    etape="Récif de Whitsun, mars 2021 : ≈ 220 navires · les Philippines protestent, mais ne peuvent pas les faire partir", x=170, y=200, w=940),
        "lien3": dict(type="mot", t="La force, pas le droit", g="Cela montre que la force, et non le droit, décide en mer", y=260, taille=100),
    }),

    # ================================================================ IV.1, idée 4 : un conflit devenu mondial
    dict(id="global", chap="IV.1 · Un conflit mondialisé", fond="nuit", humeur="tension",
         retenir="La mer de Chine méridionale est un enjeu mondial (Sakamoto Shigeki, 2021) : les adversaires de la Chine défendent la liberté de navigation dans un « Indo-Pacifique libre et ouvert ». Exemple : le Quad (Japon, États-Unis, Australie, Inde) ; le Royaume-Uni, la France et l'Allemagne dans des exercices communs.",
         beats=[
        "{glo}Quatrième idée. Le conflit de la mer de Chine méridionale est devenu mondial, {glo.1}car des puissances lointaines y défendent la liberté de navigation.",
        "{-glo}{ldn}La liberté de navigation : {ldn.1}le droit de tous les navires à naviguer en haute mer et à travers les détroits. "
        "{ldn.2}Souviens-toi de l'épisode trois : au-delà des ZEE, la haute mer n'appartient à aucun État. Cette liberté s'y applique, et elle s'applique aussi à l'intérieur des ZEE.",
        "{-ldn}Un professeur japonais, Sakamoto Shigeki, l'a écrit dans The Diplomat en 2021 : la mer de Chine méridionale n'est plus seulement une affaire régionale. "
        "{sak}{sak.1}Les pays qui s'opposent aux actions de la Chine défendent la liberté de navigation, et le règlement pacifique des différends, "
        "dans ce qu'ils appellent un Indo-Pacifique libre et ouvert. {sak.2}Et des marines européennes les rejoignent.",
        "{-sak}{quad}L'exemple : le {!Quad}Quad. Quatre puissances. {quad.1}Le Japon. {quad.2}Les États-Unis. {quad.3}L'Australie. {quad.4}Et l'Inde. "
        "Ensemble, elles défendent la stratégie d'un Indo-Pacifique libre et ouvert. "
        "{quad.5}Et le Royaume-Uni, la France et l'Allemagne ont participé à des exercices militaires communs fondés sur elle.",
        "{-quad}{lien4}Cela montre que des puissances {!loin de la région}loin de la région prennent désormais part au conflit.",
        ("P", 0.5),
        "{-lien4}",
    ], vis={
        "glo": dict(type="def", cles=["mondial", "liberté"], terme="Idée 4",
                    t="Le conflit de la mer de Chine méridionale est devenu mondial…",
                    etape="… car des puissances lointaines y défendent la liberté de navigation", x=170, y=200, w=940),
        "ldn": dict(type="def", cles=["détroits"], terme="Mot clé · la liberté de navigation",
                    t="Le droit de tous les navires à naviguer en haute mer et à travers les détroits.",
                    etape="En haute mer, et aussi à l'intérieur des ZEE (convention de 1982, article 58)", x=170, y=200, w=940),
        "sak": dict(type="liste", titre="Sakamoto Shigeki, The Diplomat, 2021", cles=["régionale", "liberté", "européennes"], items=[
            "Les adversaires de la Chine défendent la liberté de navigation et le règlement pacifique des différends",
            "Un « Indo-Pacifique libre et ouvert » : des marines européennes les rejoignent"], x=170, y=170, w=940),
        "quad": dict(type="liste", titre="Exemple · le Quad", items=[
            "Le Japon", "Les États-Unis", "L'Australie", "L'Inde",
            "+ le Royaume-Uni, la France et l'Allemagne dans des exercices militaires communs"], x=230, y=110, w=820),
        "lien4": dict(type="note", terme="Cela montre que…", cles=["loin"],
                      t="Des puissances loin de la région prennent désormais part au conflit.",
                      etape="Une querelle régionale → un enjeu mondial", x=170, y=200, w=940),
    }),

    # ================================================================ IV.1, idée 5 : un accord Israël-Liban
    dict(id="accord", chap="IV.1 · Réglé par un accord", fond="aube", humeur="calme",
         retenir="Les frontières maritimes peuvent être réglées par un accord. Exemple : Israël et le Liban, toujours officiellement en guerre, s'accordent sur leur frontière maritime en 2022 (ligne 23) : Karish à Israël, Qana (bloc 9 : TotalEnergies, Eni, QatarEnergy) au Liban, Israël étant indemnisé pour sa part.",
         beats=[
        "{acc}Cinquième idée, et un changement de ton. Les frontières maritimes peuvent aussi être {!réglées par un accord}réglées par un accord, "
        "{acc.1}ce qui ouvre la voie à une exploitation partagée des ressources. Même entre ennemis.",
        "{-acc}{mil2}Comment partager une mer ? {mil2.1}Quand deux ZEE se chevauchent, les États doivent s'entendre sur une limite qui aboutisse à une solution équitable : "
        "c'est l'article soixante-quatorze de la convention. En pratique, ils partent souvent d'une ligne à mi-distance des côtes, puis l'ajustent. "
        "{mil2.2}Mais partager la mer, ses limites et l'accès à ses ressources, est un enjeu de puissance. Cela peut diviser même des alliés : "
        "pense à Jersey et à la querelle de la pêche de l'épisode trois. Alors, que se passe-t-il entre ennemis ?",
        "{-mil2}Le cas : Israël et le Liban, en Méditerranée. Deux pays toujours officiellement en guerre. "
        "Leurs revendications en mer se chevauchaient. {lignes}{lignes.1}Le Liban avait une revendication officielle, appelée la ligne vingt-trois. "
        "{lignes.2}Et une revendication maximale, la ligne vingt-neuf. {lignes.3}Les deux chevauchaient la ligne d'Israël. "
        "{lignes.4}En 2022, ils ont mis fin à leur long différend : l'accord suit la ligne vingt-trois.",
        "{-lignes}{gaz}Et le gaz est partagé. {gaz.g}Israël garde tous les droits sur le gisement de gaz de Karish. "
        "{gaz.d}Le Liban garde Qana, dans son bloc neuf, attribué à TotalEnergies, Eni et QatarEnergy ; "
        "Israël est indemnisé pour sa part du gisement. "
        "L'accord ouvre la porte à l'exploration énergétique en mer.",
        "{-gaz}{lien5}Cela montre que délimiter la mer peut permettre même à des ennemis d'en exploiter les ressources.",
        ("P", 0.6),
        "{-lien5}{bilan1}La partie quatre point un, donc, en une phrase : {bilan1.1}les mêmes enjeux, routes, poissons, pétrole et gaz, "
        "peuvent mener les États à la force, comme en mer de Chine méridionale… {bilan1.2}ou à l'accord, comme entre Israël et le Liban.",
    ], vis={
        "acc": dict(type="def", cles=["accord", "partagée"], terme="Idée 5",
                    t="Les frontières maritimes peuvent aussi être réglées par un accord…",
                    etape="… ce qui ouvre la voie à une exploitation partagée des ressources", x=170, y=200, w=940),
        "mil2": dict(type="liste", titre="Partager une mer", cles=["équitable", "alliés"], items=[
            "Des ZEE qui se chevauchent : une limite à négocier, souvent près de la ligne médiane (convention de 1982, article 74)",
            "Partager la mer, ses limites et l'accès à ses ressources : un enjeu de puissance, même entre alliés"], x=150, y=170, w=980),
        "lignes": dict(type="liste", titre="Israël et le Liban · la Méditerranée", items=[
            "Revendication officielle du Liban : la ligne 23", "Revendication maximale du Liban : la ligne 29", "Les deux chevauchent la ligne d'Israël",
            "2022 : l'accord suit la ligne 23"], x=170, y=150, w=940),
        "gaz": dict(type="cols", g="Israël", gq="tous les droits sur le gisement de gaz de Karish", d="Le Liban",
                    dq="Qana, dans son bloc 9 (TotalEnergies, Eni, QatarEnergy) ; Israël indemnisé pour sa part", vs="+"),
        "lien5": dict(type="note", terme="Cela montre que…", cles=["ennemis", "ressources"],
                      t="Délimiter la mer peut permettre même à des ennemis d'en exploiter les ressources.",
                      etape="Deux pays officiellement en guerre, une frontière maritime", x=170, y=200, w=940),
        "bilan1": dict(type="cols", g="La force", gq="la mer de Chine méridionale : îles, milice, une décision ignorée",
                       d="L'accord", dq="Israël et le Liban : une frontière, des gisements de gaz partagés", vs="ou"),
    }),

    # ================================================================ IV.2, idée 1 : la puissance navale
    dict(id="seapower", chap="IV.2 · Qu'est-ce que la puissance navale ?", fond="nuit", humeur="lumiere",
         retenir="Puissance navale : la capacité d'utiliser les mers, de se protéger et de détruire la flotte ennemie ; porte-avions et sous-marins en sont le cœur. US Navy : 340 000 militaires d'active, 244 milliards de dollars (2023), 11 porte-avions, 66 sous-marins, 73 destroyers.",
         beats=[
        "{sp}Partie quatre point deux : la puissance navale. Première idée, la définition. {!La puissance navale}La puissance navale, c'est la capacité d'utiliser les mers "
        "à diverses fins, notamment pour se protéger des attaques ennemies, {sp.1}et la capacité de détruire la flotte de l'ennemi, "
        "commerciale et militaire.",
        "{-sp}{plus}Deux choses encore. {plus.1}La puissance navale permet aussi à un État de bombarder des objectifs à terre depuis la mer. "
        "{plus.2}Et les porte-avions et les sous-marins ont accru son importance stratégique.",
        "{-plus}Prenons la marine la plus puissante du monde. {usn}{usn.1}L'US Navy compte à elle seule trois cent quarante mille militaires d'active. "
        "{usn.2}Et en 2023, le budget de base de la Navy et des Marines s'élevait à deux cent quarante-quatre milliards de dollars, "
        "selon le Council on Foreign Relations, un centre de recherche américain.",
        "{-usn}{ph2}L'exemple : la flotte de l'US Navy. Voici l'un de ses porte-avions, en mer. "
        "Un aérodrome flottant, capable de naviguer sur tous les océans, et de frapper des cibles à terre loin des côtes américaines.",
        "{-ph2}{flotte}Combien ? {flotte.1}Onze porte-avions. {flotte.2}Soixante-six sous-marins. {flotte.3}Soixante-treize destroyers. "
        "Onze, soixante-six, soixante-treize : retiens ces nombres.",
        "{-flotte}{lien6}Cela montre que les porte-avions et les sous-marins sont le cœur de la puissance navale.",
        ("P", 0.5),
        "{-lien6}",
    ], vis={
        "sp": dict(type="def", cles=["capacité", "protéger", "détruire"], terme="Notion clé · la puissance navale",
                   t="La capacité d'utiliser les mers à diverses fins, notamment pour se protéger des attaques ennemies…",
                   etape="… et la capacité de détruire la flotte de l'ennemi, commerciale et militaire", x=170, y=200, w=940),
        "plus": dict(type="liste", titre="La puissance navale, c'est aussi…", cles=["bombarder", "porte-avions"], items=[
            "Bombarder des objectifs à terre depuis la mer", "Porte-avions et sous-marins : une importance stratégique accrue"],
            x=170, y=180, w=940),
        "usn": dict(type="liste", titre="L'US Navy", items=[
            "340 000 militaires d'active", "244 milliards de dollars : budget de base de la Navy et des Marines, 2023 (Council on Foreign Relations)"],
            x=170, y=180, w=940),
        "ph2": dict(type="tableau", img="g1-e5-carrier", de=[1.0, .5, .5], a=[1.25, .4, .5],
                    legende="Un porte-avions de l'US Navy en mer, à côté d'un navire ravitailleur · U.S. Naval Forces Central Command/U.S. Fifth Fleet, CC BY 2.0 (Wikimedia Commons)"),
        "flotte": dict(type="liste", titre="Exemple · la flotte de l'US Navy", items=[
            "11 porte-avions", "66 sous-marins", "73 destroyers"], x=330, y=150, w=620),
        "lien6": dict(type="note", terme="Cela montre que…", cles=["porte-avions", "sous-marins", "cœur"],
                      t="Les porte-avions et les sous-marins sont le cœur de la puissance navale.",
                      etape="Ils naviguent sur tous les océans et frappent des cibles lointaines", x=170, y=200, w=940),
    }),

    # ================================================================ IV.2, idée 2 : la puissance maritime et ses bases
    dict(id="bases", chap="IV.2 · Bases et influence", fond="nuit", humeur="lumiere",
         retenir="Puissance maritime (notion clé) : un État capable de contrôler ses côtes et d'exercer une influence sur des pays proches et lointains. La maîtrise des mers. Exemple : la base américaine de Bahreïn, près du détroit d'Ormuz ; aussi Guam, face à la Chine.",
         beats=[
        "{mp}Deuxième idée. Une puissance maritime contrôle ses côtes et projette son influence au loin, grâce à des bases outre-mer. "
        "Voici la notion clé : {mp.1}une {!puissance maritime}puissance maritime est capable de contrôler ses côtes, "
        "et d'exercer une influence sur des pays à la fois proches et lointains.",
        "{-mp}{cos}Deux mots de plus à utiliser dans une copie. {cos.1}Quand une marine est si forte que ses rivaux ne peuvent pas l'attaquer directement, "
        "elle a la {!maîtrise des mers}maîtrise des mers. "
        "{cos.2}Et envoyer des forces au loin, avec des porte-avions et des bases outre-mer, s'appelle la projection de puissance.",
        "{-cos}{b1}Les bases outre-mer permettent à une marine d'être présente sur tous les océans. Regarde les bases avancées de l'US Navy : elles encerclent le monde. "
        "{-b1}{b2}Autour de la Méditerranée : Rota, en Espagne. Naples et Sigonella, en Italie. La baie de Souda, en Grèce.",
        "{-b2}{b3}Autour de l'océan Indien : Bahreïn. Djibouti. Diego Garcia. Et Singapour.",
        "{-b3}{b4}Dans le Pacifique : Guam. Okinawa, Sasebo et Yokosuka, au Japon. Chinhae, en Corée du Sud. "
        "{-b4}{b5}Et plus près de chez eux : Pearl Harbor, et la baie de Guantánamo.",
        "{-b5}{ph3}En voici une : Yokosuka, au Japon, avec un porte-avions américain au port.",
        "{-ph3}{bah}L'exemple : Bahreïn, dans le golfe Persique. {bah.1}L'US Navy y garde une base avancée, "
        "près du détroit d'Ormuz, {bah.2}et à des milliers de kilomètres des côtes américaines.",
        "{-bah}{lien7}Cela montre que les bases outre-mer permettent à une puissance maritime d'exercer une influence sur des pays lointains. "
        "{lien7.1}Aussi : Guam, une base de l'US Navy dans le Pacifique occidental, face à la Chine.",
        ("P", 0.5),
        "{-lien7}",
    ], vis={
        "mp": dict(type="def", cles=["côtes", "influence"], terme="Notion clé · la puissance maritime",
                   t="Une puissance maritime est capable de contrôler ses côtes…",
                   etape="… et d'exercer une influence sur des pays à la fois proches et lointains", x=170, y=200, w=940),
        "cos": dict(type="liste", titre="Deux mots à utiliser", cles=["maîtrise", "projection"], items=[
            "La maîtrise des mers : une marine si forte que ses rivaux ne peuvent pas l'attaquer directement",
            "La projection de puissance : envoyer des forces au loin (porte-avions, bases outre-mer)"], x=150, y=170, w=980),
        "b1": dict(type="tableau", img="g1-carte-bases-fr", de=[1.15, .5, .42], a=[1.25, .5, .42], legende=CARTE_BASES),
        "b2": dict(type="tableau", img="g1-carte-bases-fr", de=[1.6, .5, .32], a=[3.0, .49, .25], legende=CARTE_BASES),
        "b3": dict(type="tableau", img="g1-carte-bases-fr", de=[2.6, .58, .32], a=[2.0, .66, .42], legende=CARTE_BASES),
        "b4": dict(type="tableau", img="g1-carte-bases-fr", de=[2.0, .74, .38], a=[2.4, .81, .32], legende=CARTE_BASES),
        "b5": dict(type="tableau", img="g1-carte-bases-fr", de=[1.7, .3, .36], a=[2.2, .17, .34], legende=CARTE_BASES),
        "ph3": dict(type="tableau", img="g1-e5-yokosuka", de=[1.0, .5, .5], a=[1.2, .45, .55],
                    legende="L'USS Ronald Reagan au port de Yokosuka, Japon · Josephus37, CC BY-SA 4.0 (Wikimedia Commons)"),
        "bah": dict(type="def", cles=["Ormuz", "milliers"], terme="Exemple · Bahreïn, dans le golfe Persique",
                    t="Une base avancée de l'US Navy, près du détroit d'Ormuz…",
                    etape="… à des milliers de kilomètres des côtes américaines", x=170, y=200, w=940),
        "lien7": dict(type="note", terme="Cela montre que…", cles=["influence", "lointains"],
                      t="Les bases outre-mer permettent à une puissance maritime d'exercer une influence sur des pays lointains.",
                      etape="Aussi : Guam, une base de l'US Navy dans le Pacifique occidental, face à la Chine", x=170, y=200, w=940),
    }),

    # ================================================================ IV.2, idée 3 : la hiérarchie des marines
    dict(id="hierarchie", chap="IV.2 · La hiérarchie des marines", fond="aube", humeur="tension",
         retenir="Tonnage des navires de combat au 1er janvier 2026 : États-Unis ≈ 3,1 millions de t · Chine ≈ 1,4 million de t, désormais 2e, et 1re par le nombre de navires · Royaume-Uni 324 185 t · France 259 801 t, 2e en Europe. L'US Navy pèse encore plus de deux fois la marine chinoise.",
         beats=[
        "{gn}Troisième idée. La hiérarchie des marines est dominée par les États-Unis, mais la puissance navale de la Chine grandit vite. "
        "Voici quatre marines, d'après le tonnage de leurs navires de combat, au premier janvier 2026. {gn.1}{gn.2}{gn.3}{gn.4}{gn.5}Les États-Unis : environ trois virgule un millions de tonnes. "
        "Loin devant tout le monde.",
        "{gn.6}Puis la Chine : environ un virgule quatre million de tonnes. C'est désormais la deuxième marine du monde par le tonnage, "
        "et la première par le nombre de navires : plus de trois cent soixante-dix, contre environ deux cent quatre-vingt-dix pour les États-Unis. "
        "{gn.7}Plus bas, le Royaume-Uni : trois cent vingt-quatre mille cent quatre-vingt-cinq tonnes. "
        "{gn.8}Et la France : deux cent cinquante-neuf mille huit cent une tonnes, la deuxième marine d'Europe, derrière la Royal Navy. "
        "Garde celle-là pour le prochain épisode.",
        "Le classement est donc très inégal : les États-Unis loin devant, la Chine désormais deuxième et en forte croissance, puis la Russie, "
        "puis le Japon, le Royaume-Uni, la France et l'Inde.",
        "{-gn}{chine}Mais une ligne bouge vite. La puissance navale de la Chine grandit, {chine.1}avec sa marine et ses îles artificielles, "
        "et elle conteste la maîtrise américaine des mers d'Asie orientale.",
        "{-chine}L'exemple nous ramène en mer de Chine méridionale. {cmp}Là, la Chine, désormais deuxième marine du monde par le tonnage, "
        "appuie ses îles artificielles sur une flotte en forte croissance. "
        "{cmp.d}Mais l'US Navy pèse encore plus de deux fois plus.",
        "{-cmp}{lien8}Cela montre que la Chine conteste la maîtrise américaine des mers dans sa propre région, {!sans l'égaler}sans l'égaler.",
        ("P", 0.6),
        "{-lien8}",
    ], vis={
        "gn": dict(type="graphe", titre="Tonnage des navires de combat, 1er janvier 2026 (Flottes de combat ; Euronaval)", x=140, y=120, w=1000, h=540,
                   marges=[96, 26, 40, 74],
                   ax=dict(x=[0.4, 4.6], y=[0, 4.0], gx=[], gy=[1, 2, 3], lx="", ly="millions de tonnes"),
                   el=barres_marines()),
        "chine": dict(type="def", cles=["grandit", "artificielles", "maîtrise"], terme="Surveille cette ligne",
                      t="La puissance navale de la Chine grandit vite…",
                      etape="… avec sa marine et ses îles artificielles : elle conteste la maîtrise américaine des mers d'Asie orientale", x=170, y=200, w=940),
        "cmp": dict(type="cols", g="La Chine", gq="2e marine par le tonnage · ≈ 1,4 million de t · 1re par le nombre de navires (plus de 370) · une flotte en forte croissance",
                    d="Les États-Unis", dq="1re marine · ≈ 3,1 millions de t · plus de deux fois le tonnage chinois", vs="vs"),
        "lien8": dict(type="note", terme="Cela montre que…", cles=["conteste", "égaler"],
                      t="La Chine conteste la maîtrise américaine des mers dans sa propre région…",
                      etape="… sans l'égaler", x=170, y=200, w=940),
    }),

    # ================================================================ à toi : un paragraphe argumenté
    dict(id="essai", chap="À toi · un paragraphe argumenté", fond="aube", humeur="calme",
         retenir="Un paragraphe : un jugement (en grande partie) · la mer de Chine méridionale : enjeux, ligne en neuf traits, Fiery Cross, la décision de 2016 ignorée, 220 navires de la milice, le Quad · nuance : Israël–Liban, 2022 · un bilan.",
         beats=[
        "{ex1}À toi. Voici une question problématisée sur cette partie du thème. "
        "{!Dans quelle mesure}Dans quelle mesure l'importance géostratégique des espaces maritimes est-elle une source de conflits internationaux, "
        "plutôt que de coopération ?",
        "{-ex1}{pa1}Rédige un seul paragraphe : un jugement, trois arguments précis tirés de la mer de Chine méridionale, "
        "une nuance avec un contre-exemple, et un bilan pour finir.",
        "{-pa1}",
        ("P", 2.0),
        "Voici un paragraphe modèle, écrit pour cette vidéo. {mod1}{mod1.1}L'importance géostratégique des espaces maritimes est en grande partie une source de conflits "
        "là où leurs enjeux se superposent, comme en mer de Chine méridionale. {mod1.2}Cette mer concentre tous les enjeux : une route commerciale de plus de cinq mille milliards de dollars "
        "par an, des poissons, du pétrole et du gaz, et les abords de la Chine. La Chine en revendique donc presque toute la surface à l'intérieur de sa ligne en neuf traits, "
        "et elle a construit et militarisé une île artificielle sur le récif de Fiery Cross. {mod1.3}Elle a ignoré la décision arbitrale du douze juillet 2016, "
        "et en mars 2021, environ deux cent vingt navires de la milice ont mouillé dans la ZEE des Philippines. Le conflit est même devenu mondial, "
        "avec le Quad qui défend la liberté de navigation. {mod1.4}Pourtant, les mêmes enjeux peuvent mener à la coopération : en 2022, Israël et le Liban, "
        "toujours officiellement en guerre, se sont accordés sur leur frontière maritime et ont partagé les gisements de gaz de Karish et de Qana. "
        "{mod1.5}Les espaces maritimes nourrissent donc les conflits là où la force remplace le droit, mais le droit et les accords peuvent transformer les mêmes enjeux en coopération.",
    ], vis={
        "ex1": dict(type="exo", niveau="essay",
                    titre="Dans quelle mesure l'importance géostratégique des espaces maritimes est-elle une source de conflits internationaux, plutôt que de coopération ?",
                    src="Une problématique du thème", enonce=["Un paragraphe : jugement · arguments · nuance · bilan"]),
        "pa1": dict(type="pause", t="Rédige un paragraphe : un jugement, trois arguments tirés de la mer de Chine méridionale, un contre-exemple, un bilan.",
                    sous="Mets la vidéo en pause, écris-le sur une feuille, puis relance pour voir un modèle."),
        "mod1": dict(type="liste", titre="Un paragraphe modèle, écrit pour cette vidéo", petit=True, cles=["grande partie", "coopération"], items=[
            "Jugement : en grande partie une source de conflits là où les enjeux se superposent",
            "Enjeux : plus de 5 000 milliards de dollars d'échanges par an, poissons, pétrole et gaz → la ligne en neuf traits, Fiery Cross",
            "La force : la décision de 2016 ignorée · 220 navires de la milice (mars 2021) · le Quad : un conflit mondialisé",
            "Nuance : Israël–Liban, 2022 : une frontière négociée, Karish et Qana partagés",
            "Bilan : conflit là où la force remplace le droit ; coopération là où le droit et les accords l'emportent"],
            x=130, y=110, w=1020),
    }),

    # ================================================================ à toi : une analyse de la carte
    dict(id="dbq", chap="À toi · analyser la carte", fond="nuit", humeur="tension",
         retenir="Analyser un document : le jugement dès la première ligne · la carte présentée en une phrase · ses apports (l'étendue de la revendication, les îles disputées, les faits accomplis) · ses limites (une ligne approximative, aucun chiffre, pas le droit, pas les puissances lointaines).",
         beats=[
        "{doc}Passons à une analyse de document. Le document, c'est la carte du début : les revendications territoriales en mer de Chine méridionale. "
        "Regarde-la une dernière fois.",
        "{-doc}{ex2}La question : {!dans quelle mesure}dans quelle mesure cette carte permet-elle de comprendre les tensions en mer de Chine méridionale ?",
        "{-ex2}{str}Rappelle-toi la démarche. {str.1}Dès la première ligne, le jugement : très utile, assez utile, en partie utile ou peu utile. "
        "{str.2}Puis le document présenté en une phrase. {str.3}Un paragraphe sur ses apports, avec plusieurs arguments. {str.4}Un paragraphe sur ses limites, avec plusieurs arguments.",
        "{-str}{pa2}",
        ("P", 2.0),
        "{-pa2}{rep}Une réponse modèle. {rep.1}Cette carte est très utile pour comprendre les tensions en mer de Chine méridionale. "
        "{rep.2}Elle montre les revendications territoriales dans cette mer : la ligne en neuf traits de la Chine, les archipels et les récifs disputés, "
        "une île artificielle, et la milice chinoise de mars 2021.",
        "{rep.3}Ses apports. Elle montre l'étendue de la revendication chinoise, qui longe de près les côtes du Viêt Nam, de la Malaisie et des Philippines. "
        "Elle situe les îles disputées : les Paracels, les Spratleys, le récif de Scarborough, et les Senkaku en mer de Chine orientale. "
        "Et elle montre les faits accomplis sur le terrain : le récif de Fiery Cross, militarisé, et les deux cent vingt navires dans la ZEE des Philippines.",
        "{rep.4}Ses limites. La ligne n'est qu'approximative. Il n'y a aucun chiffre sur les enjeux : rien sur les cinq mille milliards de dollars d'échanges, "
        "les poissons, le pétrole et le gaz. Elle ne montre pas le droit, la décision de 2016. Et elle ne montre pas les puissances lointaines, "
        "comme le Quad. Utile pour situer le conflit, moins pour l'expliquer.",
    ], vis={
        "doc": dict(type="tableau", img="g1-carte-scs-fr", de=[1.45, .5, .42], a=[1.55, .5, .45], legende=CARTE_SCS),
        "ex2": dict(type="exo", niveau="dbq", titre="Dans quelle mesure cette carte permet-elle de comprendre les tensions en mer de Chine méridionale ?",
                    src="Question écrite pour cette vidéo", enonce=["Analyse d'un document"],
                    donnees=["Carte : les revendications territoriales en mer de Chine méridionale : la ligne en neuf traits (approximative), les archipels et récifs disputés, une île artificielle militarisée par la Chine, la milice chinoise dans la ZEE des Philippines (mars 2021)"]),
        "str": dict(type="liste", titre="Analyser un document : la démarche", cles=["jugement", "phrase", "apports", "limites"], items=[
            "Première ligne : le jugement (très / assez / en partie / peu utile)", "Le document présenté en une phrase",
            "Un paragraphe sur ses apports, avec plusieurs arguments", "Un paragraphe sur ses limites, avec plusieurs arguments"], x=150, y=130, w=980),
        "pa2": dict(type="pause", t="Écris la première ligne, la phrase qui présente la carte, puis ses apports et ses limites.",
                    sous="Mets la vidéo en pause, écris ta réponse, puis relance pour voir un modèle."),
        "rep": dict(type="liste", titre="Une réponse modèle", petit=True, items=[
            "Très utile pour comprendre les tensions en mer de Chine méridionale",
            "Une carte des revendications : ligne en neuf traits, îles disputées, une île artificielle, la milice (2021)",
            "Apports : l'étendue de la revendication · les îles disputées situées · les faits accomplis",
            "Limites : une ligne approximative · aucun chiffre sur les enjeux · pas la décision de 2016 · pas les puissances lointaines"], x=130, y=120, w=1020),
    }),

    # ================================================================ récap
    dict(id="recap", chap="Récapitulatif", fond="nuit", humeur="calme", beats=[
        "{carte}Faisons le point. {carte.1}Les revendications : la ligne en neuf traits de la Chine contre le Viêt Nam, les Philippines, la Malaisie, Brunei et Taïwan, "
        "et le récif de Fiery Cross transformé en île militaire. "
        "{carte.2}Les enjeux : une route de plus de cinq mille milliards de dollars par an, des poissons, du pétrole et du gaz, les abords de la Chine. "
        "{carte.3}La force contre le droit : la décision de 2016 ignorée, les deux cent vingt navires de la milice en 2021, un conflit devenu mondial avec le Quad… "
        "mais un accord entre Israël et le Liban en 2022. "
        "{carte.4}Et la puissance navale : l'US Navy et ses bases loin devant, environ trois virgule un millions de tonnes, et la Chine, désormais deuxième, qui monte derrière.",
        ("P", 4.0),
        "{-carte}{fin}Prochain épisode : la France, une grande puissance maritime. La deuxième ZEE du monde… et une peur du déclin.",
        ("P", 2.0),
    ], vis={
        "carte": dict(type="carte", centre="LES CONFLITS EN MER", branches=[
            dict(t="IV.1 · Les revendications", items=["la ligne en neuf traits", "Paracels · Spratleys · Scarborough", "récif de Fiery Cross"]),
            dict(t="Les enjeux", items=["plus de 5 000 milliards de dollars par an", "poissons · pétrole et gaz", "Huizhou 19-6 (2025)"]),
            dict(t="La force ou l'accord", items=["décision du 12 juillet 2016 ignorée", "220 navires de la milice (2021) · le Quad", "Israël–Liban, 2022"]),
            dict(t="IV.2 · Puissance navale", items=["11 porte-avions · bases : Bahreïn, Guam", "États-Unis ≈ 3,1 millions de t", "la Chine 2e, en hausse"])]),
        "fin": dict(type="mot", t="Prochain épisode : la France en mer", g="Épisode 6 · la France, une grande puissance maritime", y=270, taille=72),
    }),
]

QUIZ = [
    dict(q="Qu'est-ce que la « ligne en neuf traits » de la Chine ?",
         r=["La revendication de la Chine sur la plus grande partie de la mer de Chine méridionale", "La limite des eaux territoriales chinoises fixée par le droit de la mer",
            "Une route maritime entre Malacca et Shanghai", "La frontière maritime négociée entre la Chine et le Viêt Nam"], ok=0, voir="def1",
         ex="La Chine revendique des droits historiques sur la plus grande partie de la mer de Chine méridionale à l'intérieur de cette ligne, contre les revendications de ses voisins."),
    dict(q="Qu'a construit la Chine sur le récif de Fiery Cross, aux îles Spratleys ?",
         r=["Une île artificielle, militarisée", "Un port à conteneurs", "Une plateforme pétrolière", "Une aire marine protégée"], ok=0, voir="ph1",
         ex="La Chine transforme la ligne en neuf traits en faits accomplis sur le terrain."),
    dict(q="Que s'est-il passé le 12 juillet 2016 ?",
         r=["Un tribunal arbitral, saisi par les Philippines, a rejeté la ligne en neuf traits",
            "La Chine et les Philippines ont signé un accord de frontière maritime",
            "Le Viêt Nam a interdit le film Barbie", "Le Quad a été fondé"], ok=0, voir="arb",
         ex="Le droit international a donné tort à la Chine, mais la Chine ignore la décision."),
    dict(q="En mars 2021, combien de navires de la milice chinoise ont mouillé dans la ZEE des Philippines, au récif de Whitsun ?",
         r=["Environ 220", "Environ 22", "Environ 2 200", "Environ 75"], ok=0, voir="m5",
         ex="Environ 220 navires, en formation militaire, à environ 175 milles marins à l'ouest de Palawan : les Philippines n'ont pas pu les faire partir."),
    dict(q="Quelles quatre puissances forment le Quad ?",
         r=["Le Japon, les États-Unis, l'Australie et l'Inde", "Le Royaume-Uni, la France, l'Allemagne et les États-Unis",
            "La Chine, la Russie, l'Inde et le Brésil", "Le Japon, la Corée du Sud, Taïwan et les Philippines"], ok=0, voir="quad",
         ex="Elles défendent la stratégie d'un Indo-Pacifique libre et ouvert ; le Royaume-Uni, la France et l'Allemagne ont rejoint des exercices fondés sur elle."),
    dict(q="Qu'a montré l'accord entre Israël et le Liban en 2022 ?",
         r=["Délimiter la mer peut permettre même à des ennemis d'en exploiter les ressources", "L'arbitrage échoue toujours en mer",
            "Israël a renoncé au gisement de gaz de Karish", "La ligne maximale 29 du Liban a été acceptée"], ok=0, voir="lien5",
         ex="L'accord suit la ligne 23 : Karish à Israël, Qana (bloc 9) au Liban."),
    dict(q="Selon la notion clé, une puissance maritime est…",
         r=["un État capable de contrôler ses côtes et d'exercer une influence sur des pays proches et lointains",
            "un État qui a la plus grande flotte de commerce", "un État sans frontière terrestre", "un État qui possède un détroit stratégique"], ok=0, voir="mp",
         ex="Des bases outre-mer, comme Bahreïn près d'Ormuz, lui permettent d'exercer une influence au loin."),
    dict(q="Combien de fois, environ, l'US Navy est-elle plus lourde que la marine chinoise, par le tonnage ?",
         r=["Plus de deux fois", "Presque cinq fois", "Dix fois", "Elles sont à peu près égales"], ok=0, voir="cmp",
         ex="Environ 3,1 millions de tonnes contre 1,4 million (1er janvier 2026) : la Chine est désormais deuxième, et première par le nombre de navires, mais elle n'égale pas l'US Navy."),
]

CREDITS = [
    "Cartes : « Revendications territoriales en mer de Chine méridionale » et « La puissance navale américaine : les bases avancées de l'US Navy », dessinées à partir des données Natural Earth (domaine public) ; ligne en neuf traits approximative.",
    "Photos (Wikimedia Commons) : récif de Fiery Cross, 2020, SkySat, CC BY 2.0 · un porte-avions de l'US Navy en mer, U.S. Naval Forces Central Command/U.S. Fifth Fleet, CC BY 2.0 · l'USS Ronald Reagan à Yokosuka, Josephus37, CC BY-SA 4.0.",
    "Tonnages des navires de combat au 1er janvier 2026 : Flottes de combat ; Euronaval, Defense Shipbuilding 2026. Effectifs et budget de l'US Navy : Council on Foreign Relations. Paragraphe et analyse de document modèles écrits pour cette vidéo.",
    "Musique : originale. Voix : synthétique.",
]
