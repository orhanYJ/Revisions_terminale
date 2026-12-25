"""H4 : légendes des quatre cartes (dessinées par outils/fiches-dnl/h4.py), communes à la fiche PDF et au site.
integrer.py les écrit dans outils/fiches-dnl/h4-cartes.json (lu par fiches.js) et dans H4_TXT.cartes (site).
Clés : [couleur ou classe de trait, anglais, français] ; repères : [anglais, français], numérotés comme sur la carte.
"""

CARTES = {
    "europe49": {
        "titre": ["Europe divided: the two blocs in 1949", "L'Europe divisée : les deux blocs en 1949"],
        "cles": [
            ["#2F5E8E", "Founding members of NATO in Europe (April 1949)", "Membres fondateurs de l'OTAN en Europe (avril 1949)"],
            ["#BCD0E3", "Other countries receiving Marshall aid", "Autres pays bénéficiaires de l'aide Marshall"],
            ["#8E2F2A", "USSR", "URSS"],
            ["#E3B3AC", "People's democracies, satellites of the USSR", "Démocraties populaires, satellites de l'URSS"],
            ["#EBDDB5", "Yugoslavia: communist, outside the Soviet bloc from 1948", "Yougoslavie : communiste, hors du bloc soviétique à partir de 1948"],
            ["#E3DED2", "Other states", "Autres États"],
            ["line-rideau", "The iron curtain, “from Stettin to Trieste”", "Le rideau de fer, « de Stettin à Trieste »"],
        ],
        "reperes": [
            ["Yalta, Feb. 1945: the Big Three promise free elections, divide Germany into zones and agree to create the UN.", "Yalta, févr. 1945 : les Trois Grands promettent des élections libres, divisent l'Allemagne en zones et décident de créer l'ONU."],
            ["Potsdam, July 1945: the “4 Ds” for Germany, the quarrel over reparations, the bomb announced to Stalin.", "Potsdam, juill. 1945 : les « 4 D » pour l'Allemagne, la querelle des réparations, la bombe annoncée à Staline."],
            ["Berlin, June 1948–May 1949: the Soviet blockade, broken by the airlift.", "Berlin, juin 1948-mai 1949 : le blocus soviétique, brisé par le pont aérien."],
            ["Nuremberg, Nov. 1945–Oct. 1946: the trial of the main Nazi leaders.", "Nuremberg, nov. 1945-oct. 1946 : le procès des principaux dirigeants nazis."],
            ["Paris, 10 Dec. 1948: the UN adopts the Universal Declaration of Human Rights.", "Paris, 10 déc. 1948 : l'ONU adopte la Déclaration universelle des droits de l'homme."],
            ["Prague, Feb. 1948: the communist coup; a single list of candidates in May.", "Prague, févr. 1948 : le coup de force communiste ; une liste unique aux élections de mai."],
            ["Budapest: the salami tactics; Rákosi leader of Hungary in 1947.", "Budapest : la tactique du salami ; Rákosi à la tête de la Hongrie en 1947."],
            ["Belgrade: first seat of the Cominform (1947).", "Belgrade : premier siège du Kominform (1947)."],
            ["Bucharest: seat of the Cominform from 1948.", "Bucarest : siège du Kominform à partir de 1948."],
            ["Greece and Turkey: the Truman Doctrine, $400 million of aid (March 1947).", "Grèce et Turquie : la doctrine Truman, 400 millions de dollars d'aide (mars 1947)."],
        ],
        "note": ["Borders of December 1949: the FRG and the GDR were founded in 1949; Austria and Berlin remain occupied by the four powers.",
                 "Frontières de décembre 1949 : la RFA et la RDA sont fondées en 1949 ; l'Autriche et Berlin restent occupées par les quatre puissances."],
    },
    "allemagne": {
        "titre": ["Germany occupied, and the Berlin airlift (1945–1949)", "L'Allemagne occupée et le pont aérien de Berlin (1945-1949)"],
        "cles": [
            ["#7FA3C6", "American zone", "Zone américaine"],
            ["#A9C49A", "British zone", "Zone britannique"],
            ["#D9C27E", "French zone", "Zone française"],
            ["#D79A90", "Soviet zone", "Zone soviétique"],
            ["#2F5E8E", "West Berlin: American, British and French sectors", "Berlin-Ouest : secteurs américain, britannique et français"],
            ["line-zones", "Limit of the Soviet zone, the border between the FRG and the GDR in 1949", "Limite de la zone soviétique, frontière entre la RFA et la RDA en 1949"],
            ["line-or", "Air corridors of the airlift (1948–1949)", "Couloirs aériens du pont aérien (1948-1949)"],
        ],
        "reperes": [
            ["Berlin, divided between the four powers: blockaded from June 1948 to May 1949, supplied by about 2.3 million tons flown in some 278,000 flights.",
             "Berlin, divisée entre les quatre puissances : bloquée de juin 1948 à mai 1949, ravitaillée par environ 2,3 millions de tonnes en quelque 278 000 vols."],
            ["Potsdam, July 1945: the “4 Ds”: denazification, demilitarisation, democratisation, decentralisation.", "Potsdam, juill. 1945 : les « 4 D » : dénazification, démilitarisation, démocratisation, décentralisation."],
            ["Nuremberg, 1945–1946: the international military tribunal.", "Nuremberg, 1945-1946 : le tribunal militaire international."],
        ],
        "note": ["Zones drawn from today's Länder: the limit between the American and French zones and the Berlin sectors are approximate. Bremen belonged to the American zone.",
                 "Zones tracées d'après les Länder actuels : la limite entre zones américaine et française et les secteurs de Berlin sont approximatifs. Brême appartient à la zone américaine."],
    },
    "victoire": {
        "titre": ["The defeat of Germany (1944–1945)", "La défaite de l'Allemagne (1944-1945)"],
        "cles": [
            ["#5E1C19", "Germany in its 1937 borders", "L'Allemagne dans ses frontières de 1937"],
            ["line-bleu", "Advances of the Western Allies", "Avancées des Alliés occidentaux"],
            ["line-rouge", "Advance of the Red Army", "Avancée de l'Armée rouge"],
            ["line-ardoise", "Last German offensive in the west", "Dernière offensive allemande à l'ouest"],
        ],
        "reperes": [
            ["Normandy, 6 June 1944: D-Day, the second front.", "Normandie, 6 juin 1944 : le débarquement, le second front."],
            ["Provence, Aug. 1944: the second landing in France.", "Provence, août 1944 : le second débarquement en France."],
            ["The Ardennes, winter 1944–1945: Germany's last offensive in the west fails.", "Les Ardennes, hiver 1944-1945 : la dernière offensive allemande à l'ouest échoue."],
            ["The Rhine, crossed by the Allies in March 1945.", "Le Rhin, franchi par les Alliés en mars 1945."],
            ["Vistula-Oder offensive, Jan. 1945: the Red Army crosses Poland and stops on the Oder, less than 100 km from Berlin.", "Offensive Vistule-Oder, janv. 1945 : l'Armée rouge traverse la Pologne et s'arrête sur l'Oder, à moins de 100 km de Berlin."],
            ["Berlin: Hitler kills himself on 30 April 1945; Germany surrenders on 8 May.", "Berlin : Hitler se suicide le 30 avril 1945 ; l'Allemagne capitule le 8 mai."],
            ["Dresden, Feb. 1945: Allied bombing, about 25,000 dead.", "Dresde, févr. 1945 : bombardement allié, environ 25 000 morts."],
        ],
        "note": ["Arrows are schematic.", "Flèches schématiques."],
    },
    "pacifique": {
        "titre": ["The end of the war in the Pacific (1942–1945)", "La fin de la guerre dans le Pacifique (1942-1945)"],
        "cles": [
            ["#5E1C19", "The Japanese Empire, with Korea and Taiwan", "L'Empire japonais, avec la Corée et Taïwan"],
            ["#E8C9C4", "Manchuria, occupied by Japan", "La Mandchourie, occupée par le Japon"],
            ["line-bleu-t", "American advance by “leapfrogging” (schematic)", "Avancée américaine en « saute-mouton » (schématique)"],
            ["line-rouge", "Soviet invasion of Manchuria, Aug. 1945", "Invasion soviétique de la Mandchourie, août 1945"],
        ],
        "reperes": [
            ["Midway, June 1942: four Japanese aircraft carriers sunk; Japan loses the initiative.", "Midway, juin 1942 : quatre porte-avions japonais coulés ; le Japon perd l'initiative."],
            ["Guadalcanal, 1942–1943: the American counter-offensive begins.", "Guadalcanal, 1942-1943 : la contre-offensive américaine commence."],
            ["Tokyo, March 1945: incendiary bombing, about 100,000 dead in one night; Japan surrenders on 2 Sept. 1945.", "Tokyo, mars 1945 : bombardement incendiaire, environ 100 000 morts en une nuit ; le Japon capitule le 2 sept. 1945."],
            ["Hiroshima, 6 Aug. 1945: the first atomic bomb, about 140,000 dead by the end of the year.", "Hiroshima, 6 août 1945 : la première bombe atomique, environ 140 000 morts à la fin de l'année."],
            ["Nagasaki, 9 Aug. 1945: about 70,000 dead by the end of the year.", "Nagasaki, 9 août 1945 : environ 70 000 morts à la fin de l'année."],
            ["Manchuria: the USSR declares war on Japan on 8 Aug. 1945 and invades it.", "Mandchourie : l'URSS déclare la guerre au Japon le 8 août 1945 et l'envahit."],
        ],
        "note": ["Borders of 1930.", "Frontières de 1930."],
    },
}
