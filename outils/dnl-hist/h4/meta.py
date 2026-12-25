"""H4 : en-tête du chapitre (objectif, vue d'ensemble, frise, acteurs, chiffres), vocabulaire, cartes d'essai (21/12/2026)."""

OBJECTIVE = ("Understand how the winners of the Second World War, allies against Nazi Germany, became rivals within four years, "
             "and assess the responsibility of the United States and of the USSR in the beginning of the Cold War.")
OBJECTIVE_FR = ("Comprendre comment les vainqueurs de la Seconde Guerre mondiale, alliés contre l'Allemagne nazie, deviennent rivaux "
                "en quatre ans, et évaluer la responsabilité des États-Unis et de l'URSS dans le début de la guerre froide.")

BIG = ("In 1945 the Allies won a total victory, but at a terrible cost: about 60 million dead, most of them civilians, a Europe in "
       "ruins, millions of displaced people and the moral shock of the camps. The victors built new institutions to keep the peace "
       "(the United Nations), to organise money and trade (Bretton Woods) and to judge crimes (Nuremberg). But the Grand Alliance "
       "had only been held together by the common enemy. From 1946 the United States, now a superpower with the bomb and the dollar, "
       "chose containment (Kennan's telegram, the Truman Doctrine, the Marshall Plan, NATO), while the USSR, determined to keep a "
       "security zone of loyal governments, turned eastern Europe into a bloc (Cominform, Comecon, the Prague coup) and tested the "
       "West in Berlin. By 1949 Germany and Europe were divided into two blocs: the Cold War had begun.")
BIG_FR = ("En 1945, les Alliés remportent une victoire totale, mais à un prix terrible : environ 60 millions de morts, surtout des civils, "
          "une Europe en ruines, des millions de personnes déplacées et le choc moral des camps. Les vainqueurs bâtissent de nouvelles "
          "institutions pour maintenir la paix (l'ONU), organiser la monnaie et le commerce (Bretton Woods) et juger les crimes "
          "(Nuremberg). Mais la Grande Alliance n'était tenue que par l'ennemi commun. Dès 1946, les États-Unis, superpuissance qui a "
          "la bombe et le dollar, choisissent l'endiguement (télégramme de Kennan, doctrine Truman, plan Marshall, OTAN), tandis que "
          "l'URSS, décidée à garder une zone de sécurité aux gouvernements loyaux, fait de l'Europe de l'Est un bloc (Kominform, "
          "Comecon, coup de Prague) et teste l'Occident à Berlin. En 1949, l'Allemagne et l'Europe sont divisées en deux blocs : "
          "la guerre froide a commencé.")

LINK = {
    "introEn": "Chapter 3 ended with a Europe ruled by the New European Order and a genocide; this chapter begins with the Allies' victory over it.",
    "introFr": "Le chapitre 3 s'est achevé sur une Europe soumise au Nouvel Ordre européen et sur un génocide ; ce chapitre commence avec la victoire des Alliés sur cet ordre.",
    "outroEn": "Chapter 5 follows the Cold War as it becomes global, with China's entry into the conflict from 1949.",
    "outroFr": "Le chapitre 5 suit la guerre froide qui devient mondiale, avec l'entrée de la Chine dans le conflit à partir de 1949.",
}

# (date anglaise, date française, événement anglais, événement français)
TIMELINE = [
    ("March 1941", "mars 1941", "Lend-Lease Act: American aid to the Allies", "Loi du prêt-bail : l'aide américaine aux Alliés"),
    ("Aug. 1941", "août 1941", "Atlantic Charter (Roosevelt and Churchill)", "Charte de l'Atlantique (Roosevelt et Churchill)"),
    ("Jan. 1942", "janv. 1942", "Declaration by United Nations: 26 Allies", "Déclaration des Nations unies : 26 Alliés"),
    ("June 1942", "juin 1942", "Battle of Midway: Japanese expansion stopped", "Bataille de Midway : l'expansion japonaise stoppée"),
    ("Nov.–Dec. 1943", "nov.-déc. 1943", "Tehran: first meeting of the Big Three", "Téhéran : première rencontre des Trois Grands"),
    ("6 June 1944", "6 juin 1944", "D-Day: Allied landing in Normandy", "Débarquement allié en Normandie"),
    ("July 1944", "juillet 1944", "Bretton Woods: IMF and World Bank", "Bretton Woods : FMI et Banque mondiale"),
    ("Winter 1944–45", "hiver 1944-1945", "Battle of the Ardennes: last German offensive in the west", "Bataille des Ardennes : dernière offensive allemande à l'ouest"),
    ("Jan. 1945", "janv. 1945", "Vistula-Oder offensive: the Red Army near Berlin", "Offensive Vistule-Oder : l'Armée rouge près de Berlin"),
    ("Feb. 1945", "févr. 1945", "Yalta conference; bombing of Dresden", "Conférence de Yalta ; bombardement de Dresde"),
    ("March 1945", "mars 1945", "Tokyo firebombed; the Allies cross the Rhine", "Tokyo incendiée ; les Alliés franchissent le Rhin"),
    ("30 April 1945", "30 avril 1945", "Hitler kills himself in his bunker", "Hitler se suicide dans son bunker"),
    ("8 May 1945", "8 mai 1945", "Germany surrenders", "Capitulation de l'Allemagne"),
    ("26 June 1945", "26 juin 1945", "UN Charter signed in San Francisco", "Charte des Nations unies signée à San Francisco"),
    ("July 1945", "juillet 1945", "Potsdam conference; Attlee replaces Churchill", "Conférence de Potsdam ; Attlee remplace Churchill"),
    ("6 and 9 Aug. 1945", "6 et 9 août 1945", "Atomic bombs on Hiroshima and Nagasaki", "Bombes atomiques sur Hiroshima et Nagasaki"),
    ("8 Aug. 1945", "8 août 1945", "The USSR declares war on Japan", "L'URSS déclare la guerre au Japon"),
    ("Aug. 1945", "août 1945", "Truman ends Lend-Lease", "Truman met fin au prêt-bail"),
    ("2 Sept. 1945", "2 sept. 1945", "Japan surrenders", "Capitulation du Japon"),
    ("Nov. 1945–Oct. 1946", "nov. 1945-oct. 1946", "Nuremberg trial", "Procès de Nuremberg"),
    ("Feb. 1946", "févr. 1946", "Kennan's Long Telegram", "Le long télégramme de Kennan"),
    ("5 March 1946", "5 mars 1946", "Churchill's Iron Curtain speech, Fulton", "Discours du rideau de fer de Churchill, Fulton"),
    ("1946", "1946", "American loan to Britain, negotiated by Keynes", "Prêt américain au Royaume-Uni, négocié par Keynes"),
    ("12 March 1947", "12 mars 1947", "Truman Doctrine", "Doctrine Truman"),
    ("5 June 1947", "5 juin 1947", "Marshall's speech at Harvard", "Discours de Marshall à Harvard"),
    ("Sept. 1947", "sept. 1947", "Cominform and Zhdanov Doctrine", "Kominform et doctrine Jdanov"),
    ("Feb. 1948", "févr. 1948", "Prague coup", "Coup de Prague"),
    ("June 1948–May 1949", "juin 1948-mai 1949", "Berlin blockade and airlift", "Blocus de Berlin et pont aérien"),
    ("10 Dec. 1948", "10 déc. 1948", "Universal Declaration of Human Rights", "Déclaration universelle des droits de l'homme"),
    ("1949", "1949", "Comecon created", "Création du Comecon"),
    ("April 1949", "avril 1949", "North Atlantic Treaty (NATO)", "Traité de l'Atlantique Nord (OTAN)"),
    ("1949", "1949", "Germany divided into the FRG and the GDR", "L'Allemagne divisée en RFA et RDA"),
    ("1955", "1955", "Warsaw Pact", "Pacte de Varsovie"),
]

# (nom, rôle anglais, rôle français)
PEOPLE = [
    ("Franklin D. Roosevelt", "US president until his death in April 1945; Atlantic Charter, Tehran, Yalta", "Président des États-Unis jusqu'à sa mort en avril 1945 ; Charte de l'Atlantique, Téhéran, Yalta"),
    ("Winston Churchill", "British prime minister until July 1945; Iron Curtain speech at Fulton (1946)", "Premier ministre britannique jusqu'en juillet 1945 ; discours du rideau de fer à Fulton (1946)"),
    ("Joseph Stalin", "Soviet leader; wanted governments loyal to the USSR on its borders; Berlin blockade", "Dirigeant soviétique ; veut à ses frontières des gouvernements loyaux envers l'URSS ; blocus de Berlin"),
    ("Harry S. Truman", "US president from April 1945; the bomb, the end of Lend-Lease, the Truman Doctrine", "Président des États-Unis à partir d'avril 1945 ; la bombe, la fin du prêt-bail, la doctrine Truman"),
    ("Clement Attlee", "Labour prime minister who replaced Churchill during the Potsdam conference", "Premier ministre travailliste qui remplace Churchill pendant la conférence de Potsdam"),
    ("John Maynard Keynes", "British economist at Bretton Woods; negotiated the American loan of 1946", "Économiste britannique à Bretton Woods ; négocie le prêt américain de 1946"),
    ("Harry Dexter White", "American economist, Keynes's counterpart in designing the Bretton Woods system", "Économiste américain, homologue de Keynes dans la conception du système de Bretton Woods"),
    ("George F. Kennan", "American diplomat in Moscow, author of the Long Telegram (1946)", "Diplomate américain à Moscou, auteur du long télégramme (1946)"),
    ("George C. Marshall", "US Secretary of State; announced the Marshall Plan at Harvard (June 1947)", "Secrétaire d'État américain ; annonce le plan Marshall à Harvard (juin 1947)"),
    ("Andrei Zhdanov", "Soviet leader who set out the doctrine of the “two camps” (September 1947)", "Dirigeant soviétique qui énonce la doctrine des « deux camps » (septembre 1947)"),
    ("Klement Gottwald", "Czechoslovak communist leader; the Prague coup (1948), then president", "Dirigeant communiste tchécoslovaque ; le coup de Prague (1948), puis président"),
    ("Edvard Beneš", "President of Czechoslovakia, forced to appoint communist ministers, resigned in 1948", "Président de la Tchécoslovaquie, obligé de nommer des ministres communistes, démissionne en 1948"),
    ("Mátyás Rákosi", "Hungarian communist leader; “salami tactics”, leader of Hungary in 1947", "Dirigeant communiste hongrois ; « tactique du salami », dirigeant de la Hongrie en 1947"),
    ("Ferenc Nagy", "Hungarian prime minister forced into exile by the communists", "Premier ministre hongrois poussé à l'exil par les communistes"),
    ("Hermann Göring", "Leading Nazi tried at Nuremberg, sentenced to death; killed himself before his execution", "Dignitaire nazi jugé à Nuremberg, condamné à mort ; se suicide avant son exécution"),
    ("Earl G. Harrison", "Author of the report on Holocaust survivors in the DP camps (August 1945)", "Auteur du rapport sur les survivants de la Shoah dans les camps de personnes déplacées (août 1945)"),
    ("Hannah Arendt", "Philosopher; her report from Germany (1950) on the material and moral destruction", "Philosophe ; son reportage en Allemagne (1950) sur la destruction matérielle et morale"),
    ("Walter Lippmann", "American journalist whose book The Cold War (1947) named the conflict", "Journaliste américain dont le livre The Cold War (1947) donne son nom au conflit"),
    ("David Low", "British cartoonist; Truman and the UN running to war in Korea (1950)", "Dessinateur britannique ; Truman et l'ONU courent à la guerre en Corée (1950)"),
]

# (chiffre anglais, chiffre français, sens anglais, sens français)
NUMBERS = [
    ("~60 million", "~60 millions", "Dead of the Second World War, around 60% of them civilians", "Morts de la Seconde Guerre mondiale, dont environ 60 % de civils"),
    ("20+ million", "+ de 20 millions", "Soviet dead: about 15% of the population", "Morts soviétiques : environ 15 % de la population"),
    ("1 in 5", "1 sur 5", "Share of Poland's population killed in the war", "Part de la population polonaise tuée pendant la guerre"),
    ("~30 million", "~30 millions", "Displaced people in Europe in 1945", "Personnes déplacées en Europe en 1945"),
    ("~$50 billion", "~50 milliards $", "Total of American Lend-Lease aid, voted in March 1941", "Total de l'aide américaine du prêt-bail, voté en mars 1941"),
    ("$3.75 billion", "3,75 milliards $", "American loan to Britain, 1946", "Prêt américain au Royaume-Uni, 1946"),
    ("~140,000 / ~70,000", "~140 000 / ~70 000", "Dead at Hiroshima and Nagasaki by the end of 1945", "Morts à Hiroshima et Nagasaki à la fin de 1945"),
    ("22 / 12", "22 / 12", "Nazi leaders tried at Nuremberg / sentenced to death", "Dirigeants nazis jugés à Nuremberg / condamnés à mort"),
    ("44", "44", "Allied nations at Bretton Woods, July 1944", "Nations alliées à Bretton Woods, juillet 1944"),
    ("$35", "35 $", "Price of an ounce of gold in dollars under Bretton Woods", "Prix d'une once d'or en dollars dans le système de Bretton Woods"),
    ("~2/3", "~2/3", "Share of the world's gold stocks held by the United States", "Part des stocks d'or mondiaux détenue par les États-Unis"),
    ("51", "51", "Founding members of the United Nations, 1945", "Membres fondateurs de l'ONU, 1945"),
    ("5", "5", "Permanent members of the Security Council, each with a veto", "Membres permanents du Conseil de sécurité, chacun avec un droit de veto"),
    ("$400 million", "400 millions $", "Aid to Greece and Turkey under the Truman Doctrine, 1947", "Aide à la Grèce et à la Turquie au titre de la doctrine Truman, 1947"),
    ("$13 billion", "13 milliards $", "Marshall Plan aid (about $135 billion today), for 16 countries", "Aide du plan Marshall (environ 135 milliards d'aujourd'hui), pour 16 pays"),
    ("12", "12", "Founding members of NATO, April 1949", "Membres fondateurs de l'OTAN, avril 1949"),
    ("~2.3 million t", "~2,3 millions t", "Supplies airlifted to West Berlin, 1948-1949, in some 278,000 flights", "Ravitaillement apporté par air à Berlin-Ouest, 1948-1949, en quelque 278 000 vols"),
]

# vocabulaire : groupe (anglais, français) -> [(terme, terme fr, définition anglaise, définition française)]
VOCAB = [
    (("The end of the war", "La fin de la guerre"), [
        ("Lend-Lease", "Prêt-bail", "American law of March 1941 that let the United States supply its allies with war material without immediate payment; ended in August 1945.",
         "Loi américaine de mars 1941 qui permet aux États-Unis de fournir du matériel de guerre à leurs alliés sans paiement immédiat ; arrêtée en août 1945."),
        ("Leapfrogging", "Saut d'île en île", "American strategy in the Pacific: take the islands that give airfields and bases, and bypass the others.",
         "Stratégie américaine dans le Pacifique : prendre les îles qui donnent des aérodromes et des bases, et contourner les autres."),
        ("Kamikaze", "Kamikaze", "Japanese pilot who crashed his plane on an enemy ship in a suicide attack.",
         "Pilote japonais qui écrase son avion sur un navire ennemi dans une attaque suicide."),
        ("Total war", "Guerre totale", "A war that mobilises all the resources of a nation and makes the enemy's whole population a target.",
         "Guerre qui mobilise toutes les ressources d'une nation et fait de toute la population ennemie une cible."),
        ("Displaced person (DP)", "Personne déplacée", "Someone forced out of their home or country by the war: prisoners, forced labourers, camp survivors, refugees.",
         "Personne chassée de son foyer ou de son pays par la guerre : prisonniers, travailleurs forcés, survivants des camps, réfugiés."),
        ("Crime against humanity", "Crime contre l'humanité", "Murder, extermination, enslavement, deportation or persecution of civilians; a charge created for the Nuremberg trial.",
         "Assassinat, extermination, réduction en esclavage, déportation ou persécution de civils ; chef d'accusation créé pour le procès de Nuremberg."),
    ]),
    (("Building the peace", "Bâtir la paix"), [
        ("Big Three", "Trois Grands", "The leaders of the United States, Britain and the USSR, who met at Tehran, Yalta and Potsdam.",
         "Les dirigeants des États-Unis, du Royaume-Uni et de l'URSS, réunis à Téhéran, Yalta et Potsdam."),
        ("Yalta & Potsdam", "Yalta et Potsdam", "The two conferences of 1945 where the Allies planned the post-war order and began to disagree (key term).",
         "Les deux conférences de 1945 où les Alliés préparent l'ordre d'après-guerre et commencent à se diviser (key term)."),
        ("Declaration on Liberated Europe", "Déclaration sur l'Europe libérée", "Yalta text promising democracy and free elections in the liberated countries.",
         "Texte de Yalta qui promet la démocratie et des élections libres dans les pays libérés."),
        ("Curzon line", "Ligne Curzon", "Line chosen at Yalta as Poland's eastern border, which left to the USSR the lands it had taken in 1939.",
         "Ligne retenue à Yalta comme frontière orientale de la Pologne, qui laisse à l'URSS les terres prises en 1939."),
        ("The four Ds", "Les quatre D", "Potsdam's programme for occupied Germany: denazification, demilitarisation, democratisation, decentralisation.",
         "Programme de Potsdam pour l'Allemagne occupée : dénazification, démilitarisation, démocratisation, décentralisation."),
        ("Reparations", "Réparations", "Payments or goods taken from a defeated country to make up for the damage it caused.",
         "Paiements ou biens pris à un pays vaincu pour compenser les dégâts qu'il a causés."),
        ("Security Council", "Conseil de sécurité", "UN body that can decide sanctions and the use of force; its five permanent members each have a veto.",
         "Organe de l'ONU qui peut décider de sanctions et de l'usage de la force ; ses cinq membres permanents ont chacun un droit de veto."),
        ("Universal Declaration of Human Rights", "Déclaration universelle des droits de l'homme", "Text adopted by the UN in 1948 that lists the rights to which every human being is entitled.",
         "Texte adopté par l'ONU en 1948 qui énonce les droits auxquels tout être humain peut prétendre."),
        ("Bretton Woods system", "Système de Bretton Woods", "Post-war monetary order of fixed exchange rates, with every currency tied to the dollar and the dollar convertible into gold (1944-1971).",
         "Ordre monétaire d'après-guerre fondé sur des taux de change fixes, chaque monnaie étant liée au dollar et le dollar convertible en or (1944-1971)."),
        ("IMF", "FMI", "International Monetary Fund: keeps payments between nations orderly and exchange rates stable.",
         "Fonds monétaire international : garde en ordre les paiements entre nations et stables les taux de change."),
        ("World Bank (IBRD)", "Banque mondiale (BIRD)", "International Bank for Reconstruction and Development: lends money for reconstruction and development.",
         "Banque internationale pour la reconstruction et le développement : prête de l'argent pour la reconstruction et le développement."),
        ("GATT", "GATT", "General Agreement on Tariffs and Trade (1947): multilateral agreements to cut tariffs and quotas; replaced by the WTO in 1995.",
         "Accord général sur les tarifs douaniers et le commerce (1947) : accords multilatéraux pour réduire droits de douane et quotas ; remplacé par l'OMC en 1995."),
    ]),
    (("The Cold War", "La guerre froide"), [
        ("Cold War", "Guerre froide", "The ideological struggle for hegemony between the United States and the USSR (1947-1991), without direct war between them.",
         "La lutte idéologique pour l'hégémonie entre les États-Unis et l'URSS (1947-1991), sans guerre directe entre eux."),
        ("Superpower", "Superpuissance", "A state whose power, military, economic and ideological, reaches the whole world: the United States and the USSR after 1945.",
         "État dont la puissance, militaire, économique et idéologique, s'étend au monde entier : les États-Unis et l'URSS après 1945."),
        ("Isolationism", "Isolationnisme", "American policy of staying out of world affairs, abandoned after 1945.",
         "Politique américaine de retrait des affaires du monde, abandonnée après 1945."),
        ("Iron Curtain", "Rideau de fer", "Churchill's image (1946) for the line dividing Europe between the Soviet sphere and the West.",
         "Image de Churchill (1946) pour la ligne qui divise l'Europe entre la sphère soviétique et l'Occident."),
        ("Containment", "Endiguement", "Set of policies implemented by Truman to stop the expansion of communism (key term).",
         "Ensemble de politiques mises en œuvre par Truman pour arrêter l'expansion du communisme (key term)."),
        ("Truman Doctrine", "Doctrine Truman", "American foreign policy announced in March 1947: the United States would defend “free peoples” against communist pressure (key term).",
         "Politique étrangère américaine annoncée en mars 1947 : les États-Unis défendront les « peuples libres » contre la pression communiste (key term)."),
        ("Marshall Plan", "Plan Marshall", "American aid to rebuild Europe, launched in 1948: $13 billion for 16 countries; it also contained communism (key term).",
         "Aide américaine pour reconstruire l'Europe, lancée en 1948 : 13 milliards de dollars pour 16 pays ; elle endigue aussi le communisme (key term)."),
        ("Satellite state", "État satellite", "A country formally independent but controlled by the USSR.",
         "Pays officiellement indépendant mais contrôlé par l'URSS."),
        ("Salami tactics", "Tactique du salami", "A series of small actions that together produce a much larger result: how the communists took power in eastern Europe.",
         "Série de petites actions qui produisent ensemble un résultat bien plus grand : la façon dont les communistes prennent le pouvoir en Europe de l'Est."),
        ("Cominform", "Kominform", "Organisation of communist parties created in 1947 to coordinate them and keep them in line with Soviet policy.",
         "Organisation des partis communistes créée en 1947 pour les coordonner et les aligner sur la politique soviétique."),
        ("Zhdanov Doctrine", "Doctrine Jdanov", "Soviet answer to the Truman Doctrine (1947): the world divided into an imperialist camp and an anti-imperialist camp.",
         "Réponse soviétique à la doctrine Truman (1947) : le monde divisé en un camp impérialiste et un camp anti-impérialiste."),
        ("Comecon", "Comecon (CAEM)", "Council for Mutual Economic Assistance (1949), the Soviet response to the Marshall Plan.",
         "Conseil d'assistance économique mutuelle (1949), la réponse soviétique au plan Marshall."),
        ("Airlift", "Pont aérien", "Supplying a place by air when land routes are cut: West Berlin in 1948-1949.",
         "Ravitaillement d'un lieu par les airs quand les routes terrestres sont coupées : Berlin-Ouest en 1948-1949."),
        ("NATO", "OTAN", "North Atlantic Treaty Organisation, the Western military alliance created in 1949.",
         "Organisation du traité de l'Atlantique Nord, l'alliance militaire occidentale créée en 1949."),
        ("Warsaw Pact", "Pacte de Varsovie", "The Soviet bloc's military alliance, created in 1955 in response to NATO.",
         "Alliance militaire du bloc soviétique, créée en 1955 en réponse à l'OTAN."),
        ("Proxy war", "Guerre par procuration", "A war in which the superpowers support opposing sides without fighting each other directly.",
         "Guerre où les superpuissances soutiennent des camps opposés sans s'affronter directement."),
        ("Arms race", "Course aux armements", "The competition between the superpowers to build more and more powerful weapons, above all nuclear ones.",
         "La compétition entre les superpuissances pour construire des armes toujours plus puissantes, surtout nucléaires."),
    ]),
]

# cartes d'essai : (question anglaise, question française, réponse anglaise, réponse française)
ESSAY = [
    ("Three underlying causes of the Cold War", "Trois causes profondes de la guerre froide",
     "Ideology: communism v capitalism · the war's damage and the rise of two superpowers in a ruined Europe · the political changes of occupation and liberation (the Red Army in the east)",
     "L'idéologie : communisme contre capitalisme · les dégâts de la guerre et l'essor de deux superpuissances dans une Europe en ruines · les changements politiques de l'occupation et de la libération (l'Armée rouge à l'Est)"),
    ("Assess the role of the USSR: three arguments against it", "Évaluer le rôle de l'URSS : trois arguments à charge",
     "Salami tactics and the Prague coup (1948) · Cominform and Zhdanov Doctrine (1947) · the Berlin blockade (1948-49)",
     "Tactique du salami et coup de Prague (1948) · Kominform et doctrine Jdanov (1947) · le blocus de Berlin (1948-1949)"),
    ("Blame the USA? Three arguments for", "Accuser les États-Unis ? Trois arguments pour",
     "The bomb as a message to Stalin (1945) and the abrupt end of Lend-Lease · Bretton Woods, “branches of Wall Street” · the Truman Doctrine and the Marshall Plan dividing Europe (1947)",
     "La bombe comme message à Staline (1945) et la fin brutale du prêt-bail · Bretton Woods, « succursales de Wall Street » · la doctrine Truman et le plan Marshall qui divisent l'Europe (1947)"),
    ("National self-interest on both sides", "L'intérêt national des deux côtés",
     "USA: markets, the dollar and the security of the “free world” (Marshall Plan) · USSR: a buffer of loyal governments after its losses (Stalin in Pravda, 1946)",
     "États-Unis : marchés, dollar et sécurité du « monde libre » (plan Marshall) · URSS : un glacis de gouvernements loyaux après ses pertes (Staline dans la Pravda, 1946)"),
    ("Was the Cold War inevitable? For and against", "La guerre froide était-elle inévitable ? Pour et contre",
     "For: two opposed ideologies, an alliance held only by the common enemy · Against: real cooperation in 1945 (Yalta, the UN), and choices made later (the Truman Doctrine, the blockade)",
     "Pour : deux idéologies opposées, une alliance tenue seulement par l'ennemi commun · Contre : une vraie coopération en 1945 (Yalta, l'ONU), et des choix faits plus tard (doctrine Truman, blocus)"),
    ("Yalta & Potsdam in one sentence each", "Yalta et Potsdam en une phrase chacune",
     "Yalta (Feb. 1945): agreement on principles (free elections, zones, UN) that each side read its own way · Potsdam (July 1945): the four Ds, a quarrel over reparations, Truman announces the bomb",
     "Yalta (févr. 1945) : accord sur des principes (élections libres, zones, ONU) que chaque camp lit à sa façon · Potsdam (juillet 1945) : les quatre D, une querelle sur les réparations, Truman annonce la bombe"),
    ("DBQ “How useful”: the structure", "DBQ « How useful » : la structure",
     "Judgement in the first line (largely / partly useful) · present the document in one sentence · paragraph of strengths (provenance, content) · paragraph of limits · conclusion that answers the question",
     "Jugement dès la première ligne (largely / partly useful) · présenter le document en une phrase · paragraphe des atouts (provenance, contenu) · paragraphe des limites · conclusion qui répond à la question"),
]
