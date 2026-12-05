"""Pilote du schéma idée / exemple en histoire : H2, partie III.2 (05/12/2026).

Remplace le titre (idée) et l'exemple de chaque idée, en anglais et en français ; le texte d'explication ne change pas.
Même nombre d'idées, même ordre : les renvois du quiz (QCM_REFS) ne bougent pas. Les clés « Par cœur » changées
sont ajoutées à outils/par-coeur/cles-anciennes.json (nouvelle clé -> ancienne). Rejouable.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

CODE, PARTIE = "H2", "III.2"

IDEES = [
    {
        "title": "Collective security was only as strong as the great powers' will: when Britain and France would not act, the League could only watch",
        "example": "Abyssinia, 1935-1936: Italy, a member of the League, invaded Ethiopia, another member; the League voted sanctions but left out oil, debated an oil embargo until May 1936 and never adopted it, while Italy conquered the country. This shows that the League could condemn an aggression but not stop it without the great powers.\nAlso: David Low's cartoon “On the Throne of Justice” (24 July 1935) draws the League as three monkeys who see, hear and say nothing about Abyssinia.",
        "fr_title": "La sécurité collective ne vaut que par la volonté des grandes puissances : quand le Royaume-Uni et la France refusent d'agir, la SDN ne peut que regarder",
        "fr_ex": "L'Abyssinie, 1935-1936 : l'Italie, membre de la SDN, envahit l'Éthiopie, autre membre ; la SDN vote des sanctions mais en exclut le pétrole, discute d'un embargo pétrolier jusqu'en mai 1936 sans jamais l'adopter, pendant que l'Italie conquiert le pays. Cela montre que la SDN pouvait condamner une agression, pas l'arrêter sans les grandes puissances.\nAussi : le dessin de David Low « Sur le trône de la justice » (24 juillet 1935) représente la SDN en trois singes qui ne voient, n'entendent et ne disent rien de l'Abyssinie.",
    },
    {
        "title": "The strongest democracy stayed out: Roosevelt was more willing than Congress, but neutrality laws left Britain and France to face the dictators alone",
        "example": "The Neutrality Acts of 1935, 1936 and 1937: Congress forbade arms sales and loans to all countries at war, without distinguishing aggressor from victim. This shows that American law gave the democracies no help against the dictators.\nAlso: on 14 April 1939 Roosevelt could only ask Hitler and Mussolini, by telegram, for assurances that they would not attack, with no means of constraint.",
        "fr_title": "La plus puissante des démocraties reste à l'écart : Roosevelt est plus disposé à agir que le Congrès, mais les lois de neutralité laissent le Royaume-Uni et la France seuls face aux dictateurs",
        "fr_ex": "Les lois de neutralité de 1935, 1936 et 1937 : le Congrès interdit de vendre des armes et de prêter à tous les pays en guerre, sans distinguer l'agresseur de la victime. Cela montre que la loi américaine n'apportait aucune aide aux démocraties contre les dictateurs.\nAussi : le 14 avril 1939, Roosevelt ne peut que demander à Hitler et Mussolini, par télégramme, l'assurance qu'ils n'attaqueront pas, sans aucun moyen de contrainte.",
    },
    {
        "title": "To contain Germany, Britain and France courted Mussolini: the calculation made them soft on Italian aggression, and it failed anyway",
        "example": "The Stresa Front, April 1935: Britain, France and Italy united against German ambitions; two months later Britain signed its own naval agreement with Germany without consulting its partners, and in October 1936 Mussolini joined Hitler in the Axis. This shows that the front was fragile on both sides and bought nothing.",
        "fr_title": "Pour contenir l'Allemagne, le Royaume-Uni et la France ménagent Mussolini : ce calcul les rend indulgents envers l'agression italienne, et il échoue malgré tout",
        "fr_ex": "Le front de Stresa, avril 1935 : le Royaume-Uni, la France et l'Italie s'unissent contre les ambitions allemandes ; deux mois plus tard, le Royaume-Uni signe seul un accord naval avec l'Allemagne sans consulter ses partenaires, et en octobre 1936 Mussolini rejoint Hitler dans l'Axe. Cela montre que le front était fragile des deux côtés et n'a rien rapporté.",
    },
    {
        "title": "Germany rearmed in open breach of Versailles, and the democracies, instead of resisting, negotiated limits that legitimised the breach",
        "example": "The Anglo-German Naval Agreement, June 1935: the year the Wehrmacht was created, Britain allowed the Kriegsmarine to reach 35% of the Royal Navy's tonnage. This shows that Britain itself made legal a rearmament that the Treaty of Versailles forbade.",
        "fr_title": "L'Allemagne réarme en violation ouverte de Versailles, et les démocraties, au lieu de résister, négocient des limites qui légitiment la violation",
        "fr_ex": "L'accord naval anglo-allemand, juin 1935 : l'année où la Wehrmacht est créée, le Royaume-Uni autorise la Kriegsmarine à atteindre 35 % du tonnage de la Royal Navy. Cela montre que le Royaume-Uni rend lui-même légal un réarmement que le traité de Versailles interdisait.",
    },
    {
        "title": "Appeasement (key term): rather than risk war, Britain and France accepted the aggressors' demands, and gave up the order they had built in 1919",
        "example": "The Rhineland, March 1936: Hitler sent troops into the demilitarised zone, and France and Britain decided not to intervene. This shows that appeasement let Hitler tear up the peace settlement without a fight.\nAlso: in 1935 Britain refused the oil embargo that could have stopped Mussolini in Ethiopia.",
        "fr_title": "L'appeasement (key term) : plutôt que de risquer la guerre, le Royaume-Uni et la France acceptent les exigences des agresseurs, et renoncent à l'ordre qu'ils avaient bâti en 1919",
        "fr_ex": "La Rhénanie, mars 1936 : Hitler envoie des troupes dans la zone démilitarisée, et la France et le Royaume-Uni décident de ne pas intervenir. Cela montre que l'appeasement laisse Hitler déchirer le règlement de la paix sans combattre.\nAussi : en 1935, le Royaume-Uni refuse l'embargo pétrolier qui aurait pu arrêter Mussolini en Éthiopie.",
    },
    {
        "title": "Discredited today, appeasement was popular and seemed rational at the time: war-weary, overstretched and fearful of communism, the democracies had reasons to wait",
        "example": "The Oxford Union, February 1933: the students' debating society voted that it would “in no circumstances fight for its King and Country”. This shows how deep the pacifism on which appeasement rested ran in British opinion.\nAlso: Britain could not count on its dominions, Canada above all, and still had to police India, the largest part of its empire.",
        "fr_title": "Discrédité aujourd'hui, l'appeasement était populaire et semblait raisonnable à l'époque : épuisées par la guerre, débordées par leurs empires et effrayées par le communisme, les démocraties avaient des raisons d'attendre",
        "fr_ex": "L'Oxford Union, février 1933 : la société de débats des étudiants vote qu'elle ne se battra « en aucune circonstance pour son roi et son pays ». Cela montre combien le pacifisme sur lequel repose l'appeasement est profond dans l'opinion britannique.\nAussi : le Royaume-Uni ne peut pas compter sur ses dominions, le Canada d'abord, et doit encore contrôler l'Inde, la plus grande partie de son empire.",
    },
    {
        "title": "Munich was both the peak and the failure of appeasement: peace was bought by sacrificing a small democracy, and Hitler's promise did not last six months",
        "example": "Munich, 29-30 September 1938: Hitler, Chamberlain, Daladier and Mussolini gave Germany the Sudetenland, with about 3 million German speakers, without the Czechs at the table, and Hitler promised never to threaten the rest of Czechoslovakia. This shows that the democracies were ready to sacrifice an ally to save peace.\nAlso: on 15 March 1939 Germany occupied Prague.",
        "fr_title": "Munich est à la fois le sommet et l'échec de l'appeasement : la paix est achetée en sacrifiant une petite démocratie, et la promesse de Hitler ne tient pas six mois",
        "fr_ex": "Munich, 29 et 30 septembre 1938 : Hitler, Chamberlain, Daladier et Mussolini donnent les Sudètes à l'Allemagne, avec environ 3 millions de germanophones, sans les Tchèques à la table, et Hitler promet de ne jamais menacer le reste de la Tchécoslovaquie. Cela montre que les démocraties étaient prêtes à sacrifier un allié pour sauver la paix.\nAussi : le 15 mars 1939, l'Allemagne occupe Prague.",
    },
]

if __name__ == "__main__":
    remplacer_idees(CODE, PARTIE, IDEES)
