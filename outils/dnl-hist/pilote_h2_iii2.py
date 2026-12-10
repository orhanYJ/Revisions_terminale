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
        "example": "Abyssinia, 1935–36: Italy, a member of the League, invaded Ethiopia, another member, and Britain and France would not risk war to stop it. This shows that the League could condemn an aggression but not stop it without the great powers.",
        "text_sub": [(", and the British cartoonist David Low made that failure his subject.", ": Italy, a member of the League, conquered Ethiopia, another member, while the League voted sanctions that left out oil.")],
        "fr_text_sub": [(", et le dessinateur britannique David Low fait de cet échec son sujet.", " : l'Italie, membre de la SDN, conquiert l'Éthiopie, autre membre, pendant que la SDN vote des sanctions qui excluent le pétrole.")],
        "fr_title": "La sécurité collective ne vaut que par la volonté des grandes puissances : quand le Royaume-Uni et la France refusent d'agir, la SDN ne peut que regarder",
        "fr_ex": "L'Abyssinie, 1935-1936 : l'Italie, membre de la SDN, envahit l'Éthiopie, autre membre, et le Royaume-Uni et la France ne veulent pas risquer la guerre pour l'arrêter. Cela montre que la SDN pouvait condamner une agression, pas l'arrêter sans les grandes puissances.",
    },
    {
        "title": "The strongest democracy stayed out: Roosevelt was more willing than Congress, but neutrality laws left Britain and France to face the dictators alone",
        "example": "The Neutrality Acts, 1935–37: Congress forbade arms sales and loans to every country at war, without distinguishing aggressor from victim. This shows American law giving the democracies no help against the dictators.\nAlso: in April 1939 Roosevelt could only send Hitler a telegram.",
        "fr_title": "La plus puissante des démocraties reste à l'écart : Roosevelt est plus disposé à agir que le Congrès, mais les lois de neutralité laissent le Royaume-Uni et la France seuls face aux dictateurs",
        "fr_ex": "Les lois de neutralité, 1935-1937 : le Congrès interdit de vendre des armes et de prêter à tous les pays en guerre, sans distinguer l'agresseur de la victime. Cela montre une loi américaine qui n'aide en rien les démocraties contre les dictateurs.\nAussi : en avril 1939, Roosevelt ne peut qu'envoyer un télégramme à Hitler.",
    },
    {
        "title": "To contain Germany, Britain and France courted Mussolini: the calculation made them soft on Italian aggression, and it failed anyway",
        "example": "The Stresa Front, April 1935: Britain, France and Italy united against German ambitions; in October 1936 Mussolini joined Hitler in the Axis. This shows a calculation that bought nothing.",
        "fr_title": "Pour contenir l'Allemagne, le Royaume-Uni et la France ménagent Mussolini : ce calcul les rend indulgents envers l'agression italienne, et il échoue malgré tout",
        "fr_ex": "Le front de Stresa, avril 1935 : le Royaume-Uni, la France et l'Italie s'unissent contre les ambitions allemandes ; en octobre 1936, Mussolini rejoint Hitler dans l'Axe. Cela montre un calcul qui n'a rien rapporté.",
    },
    {
        "title": "Germany rearmed in open breach of the peace treaty, and the democracies, instead of resisting, negotiated limits that legitimised the breach",
        "example": "The Anglo-German Naval Agreement, June 1935: the year the Wehrmacht was created, Britain allowed the Kriegsmarine to reach 35% of the Royal Navy's tonnage. This shows that Britain itself made legal a rearmament that the Treaty of Versailles forbade.",
        "fr_title": "L'Allemagne réarme en violation ouverte du traité de paix, et les démocraties, au lieu de résister, négocient des limites qui légitiment la violation",
        "fr_ex": "L'accord naval anglo-allemand, juin 1935 : l'année où la Wehrmacht est créée, le Royaume-Uni autorise la Kriegsmarine à atteindre 35 % du tonnage de la Royal Navy. Cela montre que le Royaume-Uni rend lui-même légal un réarmement que le traité de Versailles interdisait.",
    },
    {
        "title": "Appeasement (key term): rather than risk war, Britain and France accepted the aggressors' demands, and gave up the peace order they had built themselves",
        "example": "The Rhineland, March 1936: Hitler sent troops into the demilitarised zone, and France and Britain decided not to intervene. This shows that appeasement let Hitler tear up the peace settlement without a fight.\nAlso: in 1935 Britain refused the oil embargo that could have stopped Mussolini in Ethiopia.",
        "fr_title": "L'appeasement (key term) : plutôt que de risquer la guerre, le Royaume-Uni et la France acceptent les exigences des agresseurs, et renoncent à l'ordre de paix qu'ils avaient eux-mêmes bâti",
        "fr_ex": "La Rhénanie, mars 1936 : Hitler envoie des troupes dans la zone démilitarisée, et la France et le Royaume-Uni décident de ne pas intervenir. Cela montre que l'appeasement laisse Hitler déchirer le règlement de la paix sans combattre.\nAussi : en 1935, le Royaume-Uni refuse l'embargo pétrolier qui aurait pu arrêter Mussolini en Éthiopie.",
    },
    {
        "title": "Discredited today, appeasement was popular and seemed rational at the time: war-weary, overstretched and fearful of communism, the democracies had reasons to wait",
        "example": "The Oxford Union, February 1933: the students' debating society voted that it would “in no circumstances fight for its King and Country”. This shows how deep pacifism ran in British opinion.\nAlso: Britain could not count on its dominions.",
        "fr_title": "Discrédité aujourd'hui, l'appeasement était populaire et semblait raisonnable à l'époque : épuisées par la guerre, débordées par leurs empires et effrayées par le communisme, les démocraties avaient des raisons d'attendre",
        "fr_ex": "L'Oxford Union, février 1933 : la société de débats des étudiants vote qu'elle ne se battra « en aucune circonstance pour son roi et son pays ». Cela montre la profondeur du pacifisme dans l'opinion britannique.\nAussi : le Royaume-Uni ne peut pas compter sur ses dominions.",
    },
    {
        "title": "Appeasement reached its peak when the democracies sacrificed a small ally to save peace, and it failed as soon as Hitler broke his word",
        "example": "Munich, 29–30 September 1938: Hitler, Chamberlain, Daladier and Mussolini gave Germany the Sudetenland, without the Czechs at the table. This shows the democracies sacrificing an ally to save peace.\nAlso: on 15 March 1939 Germany occupied Prague.",
        "text_sub": [("the German-speaking region of Czechoslovakia", "the German-speaking region of Czechoslovakia, with about 3 million German speakers"), ("At the Munich conference,", "At the Munich conference, on 29–30 September 1938,")],
        "fr_text_sub": [("la région germanophone de la Tchécoslovaquie", "la région germanophone de la Tchécoslovaquie, avec environ 3 millions de germanophones"), ("À la conférence de Munich,", "À la conférence de Munich, les 29 et 30 septembre 1938,")],
        "fr_title": "L'appeasement atteint son sommet quand les démocraties sacrifient un petit allié pour sauver la paix, et il échoue dès que Hitler manque à sa parole",
        "fr_ex": "Munich, 29 et 30 septembre 1938 : Hitler, Chamberlain, Daladier et Mussolini donnent les Sudètes à l'Allemagne, sans les Tchèques à la table. Cela montre des démocraties qui sacrifient un allié pour sauver la paix.\nAussi : le 15 mars 1939, l'Allemagne occupe Prague.",
    },
]

if __name__ == "__main__":
    remplacer_idees(CODE, PARTIE, IDEES)
