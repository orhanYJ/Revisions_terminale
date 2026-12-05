"""Schéma idée / exemple : H2, partie III.3 « The road to WWII » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The Axis was an alliance of interest between two dictators who distrusted each other",
        "example": "The Rome–Berlin Axis, 25 October 1936: yet in 1932 Mussolini had mocked Nazi racism as “blondes' stuff”. This shows an alliance of need rather than of trust.\nAlso: the Pact of Steel in 1939; Japan joined in 1940.",
        "fr_title": "L'Axe est une alliance d'intérêt entre deux dictateurs qui se méfient l'un de l'autre",
        "fr_ex": "L'Axe Rome-Berlin, 25 octobre 1936 : en 1932 pourtant, Mussolini se moquait du racisme nazi, « une affaire de blonds ». Cela montre une alliance de besoin plutôt que de confiance.\nAussi : le pacte d'Acier en 1939 ; le Japon les rejoint en 1940.",
    },
    {
        "title": "Where the dictators intervened, the democracies stayed out, and a civil war became a rehearsal of the coming conflict",
        "example": "Spain, 1936: Germany and Italy supported Franco's nationalists, while France and Britain refused to help the Republic. This shows the dictators acting together and the democracies standing aside.\nAlso (complementary example): Guernica, bombed by the German Condor Legion, 26 April 1937.",
        "fr_title": "Là où les dictateurs interviennent, les démocraties restent à l'écart, et une guerre civile devient la répétition du conflit à venir",
        "fr_ex": "Espagne, 1936 : l'Allemagne et l'Italie soutiennent les nationalistes de Franco, tandis que la France et le Royaume-Uni refusent d'aider la République. Cela montre des dictateurs qui agissent ensemble et des démocraties qui restent à l'écart.\nAussi (exemple complémentaire) : Guernica, bombardée par la légion Condor allemande, 26 avril 1937.",
    },
    {
        "title": "Hitler's gambles were calculated: he moved where he expected no resistance, and each success taught him that the democracies would yield",
        "example": "The Rhineland, 7 March 1936: German troops, too weak to resist the French army, had orders to retreat if France reacted; France did not. This shows a calculated risk that paid off.",
        "fr_title": "Les paris de Hitler sont calculés : il avance là où il n'attend pas de résistance, et chaque succès lui apprend que les démocraties céderont",
        "fr_ex": "La Rhénanie, 7 mars 1936 : les troupes allemandes, trop faibles pour résister à l'armée française, ont ordre de se retirer si la France réagit ; elle ne réagit pas. Cela montre un risque calculé qui réussit.",
    },
    {
        "title": "Austria was annexed by pressure from outside and subversion from inside, then the annexation was ratified by a controlled vote",
        "example": "The Anschluss, March 1938: German troops entered Austria on the 12th; in the plebiscite, from which opponents and Jews were excluded, 99% voted yes. This shows a conquest dressed up as consent.",
        "fr_title": "L'Autriche est annexée par la pression extérieure et la subversion intérieure, puis l'annexion est ratifiée par un vote contrôlé",
        "fr_ex": "L'Anschluss, mars 1938 : les troupes allemandes entrent en Autriche le 12 ; au plébiscite, dont les opposants et les Juifs sont exclus, 99 % votent oui. Cela montre une conquête déguisée en consentement.",
        "text_sub": [("from which opponents and Jews were excluded.", "from which opponents and Jews were excluded (together about 8% of the population, the Jews alone about 3%); the result was 99% yes.")],
        "fr_text_sub": [("dont les opposants et les Juifs sont exclus.", "dont les opposants et les Juifs sont exclus (ensemble environ 8 % de la population, les Juifs seuls environ 3 %) ; le résultat est de 99 % de oui.")],
    },
    {
        "title": "Appeasement ended when Hitler conquered a people that was not German, proving that his word meant nothing",
        "example": "Prague, 15 March 1939: Germany occupied the rest of Czechoslovakia; on 31 March Britain and France guaranteed Poland. This shows the turn from concession to commitment.",
        "fr_title": "L'appeasement prend fin quand Hitler conquiert un peuple qui n'est pas allemand, prouvant que sa parole ne vaut rien",
        "fr_ex": "Prague, 15 mars 1939 : l'Allemagne occupe le reste de la Tchécoslovaquie ; le 31 mars, le Royaume-Uni et la France garantissent la Pologne. Cela montre le passage de la concession à l'engagement.",
    },
    {
        "title": "Two ideological enemies made a deal of pure interest, which opened the way to war",
        "example": "The Nazi–Soviet pact, 23 August 1939: its secret terms divided Poland, and Germany attacked it on 1 September. This shows Hitler removing the threat of a war on two fronts.",
        "fr_title": "Deux ennemis idéologiques concluent un marché de pur intérêt, qui ouvre la voie à la guerre",
        "fr_ex": "Le pacte germano-soviétique, 23 août 1939 : ses clauses secrètes partagent la Pologne, que l'Allemagne attaque le 1er septembre. Cela montre Hitler qui écarte la menace d'une guerre sur deux fronts.",
        "text_sub": [("and the attack on Poland could begin.", "and the attack on Poland could begin. Germany attacked Poland, France's ally, on 1 September 1939; France and Britain declared war on 3 September.")],
        "fr_text_sub": [("et l'attaque de la Pologne peut commencer.", "et l'attaque de la Pologne peut commencer. L'Allemagne attaque la Pologne, alliée de la France, le 1er septembre 1939 ; la France et le Royaume-Uni déclarent la guerre le 3 septembre.")],
    },
    {
        "title": "Each unpunished aggression prepared the next: totalitarian ideology supplied the will to expand, the democracies' reluctance the opportunity",
        "text": "Taken together, the events of the 1930s form a chain: the Axis powers left the League, invaded, remilitarised and annexed, and each time the absence of reaction encouraged the next step. In 1933 Germany and Japan left the League; in 1935 Italy invaded Ethiopia; in 1936 came the Rhineland and Spain; in 1937 Japan invaded China and Italy left the League; in 1938 the Anschluss and Munich; in March 1939 Prague; on 1 September 1939 Poland. Totalitarian ideology supplied the will to expand; the democracies' reluctance supplied the opportunity. That pairing answers the key issue: the role of totalitarianism in the collapse of global peace in the late 1930s.",
        "example": "Germany, 1936–39: the Rhineland, Austria and the Sudetenland were taken without war; only Poland brought a declaration of war. This shows impunity driving escalation.",
        "fr_title": "Chaque agression impunie prépare la suivante : l'idéologie totalitaire fournit la volonté d'expansion, la réticence des démocraties l'occasion",
        "fr_text": "Pris ensemble, les événements des années 1930 forment une chaîne : les puissances de l'Axe quittent la SDN, envahissent, remilitarisent et annexent, et chaque fois l'absence de réaction encourage l'étape suivante. En 1933, l'Allemagne et le Japon quittent la SDN ; en 1935, l'Italie envahit l'Éthiopie ; en 1936 viennent la Rhénanie et l'Espagne ; en 1937, le Japon envahit la Chine et l'Italie quitte la SDN ; en 1938, l'Anschluss et Munich ; en mars 1939, Prague ; le 1er septembre 1939, la Pologne. L'idéologie totalitaire fournit la volonté d'expansion ; la réticence des démocraties fournit l'occasion. Ce couple répond au key issue : le rôle du totalitarisme dans l'effondrement de la paix mondiale à la fin des années 1930.",
        "fr_ex": "Allemagne, 1936-1939 : la Rhénanie, l'Autriche et les Sudètes sont prises sans guerre ; seule la Pologne provoque une déclaration de guerre. Cela montre l'impunité qui entraîne l'escalade.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "III.3", IDEES)
