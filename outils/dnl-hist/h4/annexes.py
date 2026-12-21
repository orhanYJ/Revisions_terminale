"""H4 : textes des encadrés (lectures, points de vigilance, les deux blocs, plan d'essay), injectés en JSON dans H4_TXT.
Chaque texte : [anglais, français] ; la typographie française est posée par integrer.py.
"""

READS = [
    (["Read", "Lire"], [
        "John Lewis Gaddis, The Cold War (2005)",
        "Joseph Nye, Bound to Lead: The Changing Nature of American Power (1990)",
        "Mary Kaldor, New and Old Wars: Organised Violence in a Global Era (2012 edition)",
        "George Orwell, Nineteen Eighty-Four (1949)",
    ]),
    (["Watch", "Voir"], [
        "Stanley Kubrick, Dr. Strangelove or: How I Learned to Stop Worrying and Love the Bomb (1964)",
    ]),
]
READS_NOTE = ["Gaddis gives the clearest overview of the whole Cold War; Orwell's novel shows how the West imagined a world divided into rival blocs.",
              "Gaddis donne la vue d'ensemble la plus claire de toute la guerre froide ; le roman d'Orwell montre comment l'Occident imaginait un monde divisé en blocs rivaux."]

CHECK = [
    ["Soviet troops fought their way into Berlin in the second half of April 1945, and the city surrendered on 2 May. 12 April 1945 is the date of Roosevelt's death.",
     "Les troupes soviétiques entrent dans Berlin en combattant dans la seconde moitié d'avril 1945, et la ville capitule le 2 mai. Le 12 avril 1945 est la date de la mort de Roosevelt."],
    ["The Berlin airlift carried about 2.3 million tons of supplies, about 1.5 million of them coal, in some 278,000 flights.",
     "Le pont aérien de Berlin transporte environ 2,3 millions de tonnes de ravitaillement, dont environ 1,5 million de charbon, en quelque 278 000 vols."],
    ["The North Atlantic Treaty was signed on 4 April 1949, while the Berlin blockade was still in force; it was lifted on 12 May 1949.",
     "Le traité de l'Atlantique Nord est signé le 4 avril 1949, alors que le blocus de Berlin dure encore ; il est levé le 12 mai 1949."],
    ["The $400 million of March 1947 was the aid of the Truman Doctrine to Greece and Turkey, not part of the Marshall Plan.",
     "Les 400 millions de dollars de mars 1947 sont l'aide de la doctrine Truman à la Grèce et à la Turquie, pas une part du plan Marshall."],
    ["Truman presented his doctrine to Congress on 12 March 1947; the Marshall Plan was announced on 5 June 1947.",
     "Truman présente sa doctrine au Congrès le 12 mars 1947 ; le plan Marshall est annoncé le 5 juin 1947."],
    ["For the share of the world's gold held by the United States, figures between 66% and 70% are quoted: write “about two-thirds”.",
     "Pour la part de l'or mondial détenue par les États-Unis, on trouve des chiffres de 66 % à 70 % : écrire « environ les deux tiers »."],
    ["Soviet losses: more than 20 million dead according to historians, but Stalin admitted to only about 7 million in 1946. Say which figure you use and where it comes from.",
     "Pertes soviétiques : plus de 20 millions de morts selon les historiens, mais Staline n'en reconnaît qu'environ 7 millions en 1946. Dire quel chiffre on utilise et d'où il vient."],
    ["Polish losses are estimated at between 5.5 and 6 million dead, about a fifth of the population.",
     "Les pertes polonaises sont estimées entre 5,5 et 6 millions de morts, environ un cinquième de la population."],
]

BLOCS = {
    "west": ["The United States and the Western democracies", "Les États-Unis et les démocraties occidentales"],
    "east": ["The USSR and the Eastern bloc", "L'URSS et le bloc de l'Est"],
    "wgoal": ["Goal: “containment”, the Truman Doctrine inspired by George Kennan", "But : l'« endiguement », la doctrine Truman inspirée par George Kennan"],
    "egoal": ["Goal: strengthen communism, the Zhdanov Doctrine", "But : renforcer le communisme, la doctrine Jdanov"],
    "methods_t": ["The methods of the Cold War", "Les méthodes de la guerre froide"],
    "methods": [
        ["Espionage: the CIA against the KGB", "L'espionnage : la CIA contre le KGB"],
        ["The arms race: nuclear escalation", "La course aux armements : l'escalade nucléaire"],
        ["Ideological competition for the minds and hearts of the Third World: a communist government and a command economy, or a democratic government and a capitalist economy; it led to proxy wars",
         "La compétition idéologique pour les esprits et les cœurs du tiers-monde : gouvernement communiste et économie dirigée, ou gouvernement démocratique et économie capitaliste ; elle mène aux guerres par procuration"],
        ["The bi-polarisation of Europe: NATO against the Warsaw Pact", "La bipolarisation de l'Europe : l'OTAN contre le pacte de Varsovie"],
    ],
}

ESSAY = {
    "q": ["Assess the underlying causes of the Cold War", "Évaluer les causes profondes de la guerre froide"],
    "parts": [
        [["Introduction", "Introduction"],
         ["Define the Cold War (1947-1991) and the two camps; ask who was to blame; announce the judgement: the deep causes made a rivalry likely, the policies of 1945-1949 turned it into a Cold War.",
          "Définir la guerre froide (1947-1991) et les deux camps ; demander qui est responsable ; annoncer le jugement : les causes profondes rendaient une rivalité probable, les politiques de 1945-1949 en font une guerre froide."]],
        [["I. The background: deep causes", "I. Le contexte : les causes profondes"],
         ["Communism against capitalism · the damage caused by the war · the rise of two superpowers · the political changes in Europe: occupation, resistance and liberation (the Red Army in the east). Assessment: the necessary conditions of the conflict.",
          "Communisme contre capitalisme · les dégâts de la guerre · l'essor de deux superpuissances · les changements politiques en Europe : occupation, résistance et libération (l'Armée rouge à l'Est). Bilan : les conditions nécessaires du conflit."]],
        [["II. Superpower differences, from Yalta to Potsdam", "II. Les divergences des superpuissances, de Yalta à Potsdam"],
         ["Yalta: free elections read two ways · tensions at Potsdam: reparations, the bomb · USSR's policy in eastern Europe: satellite states, the iron curtain, the communist takeover of Czechoslovakia (1948) · the USA's policy: Greece, the Truman Doctrine, Marshall aid. Assessment: each side read the other's security as a threat.",
          "Yalta : des élections libres lues de deux façons · tensions à Potsdam : réparations, la bombe · la politique de l'URSS en Europe de l'Est : États satellites, rideau de fer, prise du pouvoir communiste en Tchécoslovaquie (1948) · la politique des États-Unis : Grèce, doctrine Truman, aide Marshall. Bilan : chaque camp voit dans la sécurité de l'autre une menace."]],
        [["III. The Berlin blockade and the alliances, 1945-1955", "III. Le blocus de Berlin et les alliances, 1945-1955"],
         ["Berlin blockade (1948-1949) · Cominform (1947) and Comecon (1949) · NATO (1949) and the Warsaw Pact (1955). Assessment: these crises fixed the division, they did not create it.",
          "Blocus de Berlin (1948-1949) · Kominform (1947) et Comecon (1949) · OTAN (1949) et pacte de Varsovie (1955). Bilan : ces crises figent la division, elles ne la créent pas."]],
        [["Conclusion", "Conclusion"],
         ["Answer the question: the ideological opposition and the power vacuum left by the war were the underlying causes; but the choices of both superpowers made the Cold War, and the debate on who was mainly to blame remains open.",
          "Répondre à la question : l'opposition idéologique et le vide de puissance laissé par la guerre sont les causes profondes ; mais les choix des deux superpuissances font la guerre froide, et le débat sur le principal responsable reste ouvert."]],
    ],
}

# Morts de la guerre par pays, en millions (militaires, civils) : tableau de l'étude de documents sur le lendemain de la guerre
MORTS = {
    "titre": ["The dead of the Second World War, by country", "Les morts de la Seconde Guerre mondiale, par pays"],
    "unite": ["million dead", "millions de morts"],
    "mil": ["Soldiers", "Militaires"], "civ": ["Civilians", "Civils"],
    "pays": [
        [["USSR", "URSS"], 8.8, 16.0], [["China", "Chine"], 3.0, 17.0], [["Germany", "Allemagne"], 5.0, 2.0], [["Poland", "Pologne"], 0.3, 5.7],
        [["Japan", "Japon"], 2.0, 0.68], [["United States", "États-Unis"], 0.4, 0.0], [["France", "France"], 0.217, 0.35], [["United Kingdom", "Royaume-Uni"], 0.27, 0.115],
    ],
    "note": ["Estimates, which vary between sources: in all, between 50 and 70 million dead. In Poland and China, civilians were the great majority of the victims.",
             "Estimations, qui varient selon les sources : en tout, entre 50 et 70 millions de morts. En Pologne et en Chine, les civils sont la grande majorité des victimes."],
}

# Les trois conférences des Trois Grands
CONF = {
    "titre": ["The three conferences of the Big Three", "Les trois conférences des Trois Grands"],
    "lignes": [["Who", "Qui"], ["Agreed", "Accords"], ["Strain", "Tensions"]],
    "conf": [
        [["Tehran", "Téhéran"], ["Nov.–Dec. 1943", "nov.-déc. 1943"],
         ["Roosevelt, Churchill, Stalin", "Roosevelt, Churchill, Staline"],
         ["The landing in France set for 1944; first talks on Poland, Germany and the war against Japan", "Le débarquement en France fixé à 1944 ; premières discussions sur la Pologne, l'Allemagne et la guerre contre le Japon"],
         ["Few: an alliance still held together by the war", "Peu : une alliance encore tenue par la guerre"]],
        [["Yalta", "Yalta"], ["Feb. 1945", "févr. 1945"],
         ["Roosevelt, Churchill, Stalin", "Roosevelt, Churchill, Staline"],
         ["Free elections in liberated Europe; Germany divided into zones; the UN with a veto; the Curzon line; the USSR to attack Japan within three months",
          "Élections libres dans l'Europe libérée ; Allemagne divisée en zones ; l'ONU avec un veto ; la ligne Curzon ; l'URSS attaquera le Japon dans les trois mois"],
         ["“Free elections” read one way in the West, another in Moscow", "Des « élections libres » lues d'une façon à l'Ouest, d'une autre à Moscou"]],
        [["Potsdam", "Potsdam"], ["July–Aug. 1945", "juill.-août 1945"],
         ["Truman, Churchill then Attlee, Stalin", "Truman, Churchill puis Attlee, Staline"],
         ["The “4 Ds” for Germany; reparations taken from each zone", "Les « 4 D » pour l'Allemagne ; les réparations prises dans chaque zone"],
         ["The quarrel over reparations; Truman announces the bomb: suspicion replaces cooperation", "La querelle des réparations ; Truman annonce la bombe : la méfiance remplace la coopération"]],
    ],
}

# Action et réponse : la spirale de la méfiance ; sens 1 = de l'Ouest vers l'Est, -1 = de l'Est vers l'Ouest
MIROIR = {
    "titre": ["Action and response: the spiral of mistrust (1946–1955)", "Action et réponse : la spirale de la méfiance (1946-1955)"],
    "ouest": ["United States and the West", "États-Unis et Occident"], "est": ["USSR", "URSS"],
    "lignes": [
        [1, ["Fulton, March 1946: Churchill's “iron curtain”", "Fulton, mars 1946 : le « rideau de fer » de Churchill"], ["Pravda, March 1946: Stalin calls Churchill “a firebrand of war”", "Pravda, mars 1946 : Staline traite Churchill de « fauteur de guerre »"]],
        [1, ["Truman Doctrine, March 1947: containment", "Doctrine Truman, mars 1947 : l'endiguement"], ["Zhdanov Doctrine and the Cominform, Sept. 1947: the two camps", "Doctrine Jdanov et Kominform, sept. 1947 : les deux camps"]],
        [1, ["Marshall Plan, June 1947: $13 billion for western Europe", "Plan Marshall, juin 1947 : 13 milliards de dollars pour l'Europe de l'Ouest"], ["Refusal of “dollar enslavement”, then the Comecon, 1949", "Refus de l'« asservissement au dollar », puis le Comecon, 1949"]],
        [-1, ["The airlift: West Berlin supplied by air until May 1949", "Le pont aérien : Berlin-Ouest ravitaillée par les airs jusqu'en mai 1949"], ["Blockade of the western sectors of Berlin, June 1948", "Blocus des secteurs occidentaux de Berlin, juin 1948"]],
        [1, ["NATO, April 1949", "OTAN, avril 1949"], ["Warsaw Pact, 1955", "Pacte de Varsovie, 1955"]],
    ],
}
