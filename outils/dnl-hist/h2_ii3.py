"""Schéma idée / exemple : H2, partie II.3 « Mass terror » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Terror is not a failure of order but a method of government: fear makes each person censor himself",
        "example": "Hannah Arendt: these regimes had found “a means of dominating and terrorizing human beings from within”. This shows violence meant less to punish than to make obedience automatic.",
        "fr_title": "La terreur n'est pas un échec de l'ordre mais une méthode de gouvernement : la peur pousse chacun à se censurer lui-même",
        "fr_ex": "Hannah Arendt : ces régimes ont trouvé « un moyen de dominer et de terroriser les êtres humains de l'intérieur ». Cela montre une violence destinée moins à punir qu'à rendre l'obéissance automatique.",
    },
    {
        "title": "Each regime built a political police that answered to the party and the leader, not to the courts",
        "example": "Germany: from 1936 Himmler headed both the Gestapo, the state police, and the SS, the party police. This shows a police placed above the law.\nAlso: the Italian OVRA (1927), the Soviet NKVD (1934).",
        "fr_title": "Chaque régime se dote d'une police politique qui répond au parti et au chef, pas aux tribunaux",
        "fr_ex": "Allemagne : à partir de 1936, Himmler dirige à la fois la Gestapo, police d'État, et la SS, police du parti. Cela montre une police placée au-dessus des lois.\nAussi : l'OVRA italienne (1927), le NKVD soviétique (1934).",
    },
    {
        "title": "Justice was turned into theatre: staged trials destroyed everyone who could have replaced the leader",
        "example": "Moscow, 1936: Zinoviev declared himself “the principal organiser of Kirov's assassination”; he and Kamenev were shot. This shows confessions extracted for public display.\nAlso: the Great Purge of 1937–38, 680,000 executions.",
        "fr_title": "La justice devient un théâtre : des procès mis en scène détruisent tous ceux qui auraient pu remplacer le chef",
        "fr_ex": "Moscou, 1936 : Zinoviev se déclare « le principal organisateur de l'assassinat de Kirov » ; lui et Kamenev sont fusillés. Cela montre des aveux arrachés pour le spectacle.\nAussi : la Grande Purge de 1937-1938, 680 000 exécutions.",
    },
    {
        "title": "The camp became a permanent institution, and forced labour an economic resource",
        "example": "The White Sea–Baltic Canal: 227 km dug in 1931–33, largely with hand tools, by Gulag prisoners. This shows terror put to work.\nAlso: Germany opened Dachau in 1933.",
        "fr_title": "Le camp devient une institution permanente, et le travail forcé une ressource économique",
        "fr_ex": "Le canal de la mer Blanche à la Baltique : 227 km creusés en 1931-1933, pour l'essentiel à la main, par les détenus du Goulag. Cela montre la terreur mise au travail.\nAussi : l'Allemagne ouvre Dachau en 1933.",
        "text_sub": [("classified their prisoners by coloured triangles.", "classified their prisoners by coloured triangles: red for political prisoners, green for criminals, pink for homosexuals, black for “anti-socials”, purple for Jehovah's Witnesses, with a yellow triangle added for Jews."),
                     ("so that terror also produced.", "so that terror also produced; the camp population passed 1.5 million in the early 1950s.")],
        "fr_text_sub": [("classent leurs détenus par triangles de couleur.", "classent leurs détenus par triangles de couleur : rouge pour les prisonniers politiques, vert pour les criminels, rose pour les homosexuels, noir pour les « asociaux », violet pour les Témoins de Jéhovah, avec un triangle jaune ajouté pour les Juifs."),
                        ("si bien que la terreur produit aussi.", "si bien que la terreur produit aussi ; la population des camps dépasse 1,5 million au début des années 1950.")],
    },
    {
        "title": "Nazi violence also struck Germans themselves, in the name of biology and of cost",
        "example": "Germany, 1933–1945: about 400,000 people were forcibly sterilised for nine listed conditions, including blindness and deafness. This shows racial doctrine turned against Germans.\nAlso: the T4 programme then killed about 70,000 disabled Germans.",
        "fr_title": "La violence nazie frappe aussi les Allemands eux-mêmes, au nom de la biologie et du coût",
        "fr_ex": "Allemagne, 1933-1945 : environ 400 000 personnes sont stérilisées de force pour neuf affections listées, dont la cécité et la surdité. Cela montre la doctrine raciale retournée contre des Allemands.\nAussi : le programme T4 tue ensuite environ 70 000 handicapés allemands.",
        "text_sub": [("propaganda justified it by cost: a poster compared", "propaganda justified it by cost, comparing")],
        "fr_text_sub": [("la propagande la justifie par le coût : une affiche compare", "la propagande la justifie par le coût, en comparant")],
    },
    {
        "title": "Terror turned against the regime's own men, which is what made it total",
        "example": "Nikolai Yezhov, head of the NKVD during the Great Purge, was himself executed in 1940. This shows that loyalty no longer protected anyone.\nAlso: the Night of the Long Knives (1934) left 85 dead.",
        "fr_title": "La terreur se retourne contre les propres hommes du régime, et c'est ce qui la rend totale",
        "fr_ex": "Nikolaï Iejov, chef du NKVD pendant la Grande Purge, est lui-même exécuté en 1940. Cela montre que la fidélité ne protège plus personne.\nAussi : la Nuit des Longs Couteaux (1934) fait 85 morts.",
        "text_sub": [("and that is exactly the effect sought.", "and that is exactly the effect sought. Yezhov was replaced by Beria, who headed the NKVD until 1945. Terror even reached abroad: Leon Trotsky, Stalin's most influential rival, was assassinated in Mexico in 1940 by an agent of the Soviet police.")],
        "fr_text_sub": [("c'est exactement l'effet recherché.", "c'est exactement l'effet recherché. Iejov est remplacé par Beria, qui dirige le NKVD jusqu'en 1945. La terreur atteint même l'étranger : Léon Trotski, le rival le plus influent de Staline, est assassiné au Mexique en 1940 par un agent de la police soviétique.")],
    },
    {
        "title": "Italian terror was real but of a different scale: legalised rather than industrialised",
        "example": "The State Defence Law of 1926: death penalty restored and a Special Court for “enemies of the State”, which passed far fewer death sentences than the Soviet or German systems. This shows repression made legal, not mass.",
        "fr_title": "La terreur italienne est réelle mais d'une autre ampleur : légalisée plutôt qu'industrialisée",
        "fr_ex": "La loi de défense de l'État de 1926 : peine de mort rétablie et Tribunal spécial pour les « ennemis de l'État », qui prononce bien moins de condamnations à mort que les systèmes soviétique ou allemand. Cela montre une répression légale, non de masse.",
        "text_sub": [("The repression was then legalised rather than industrialised.", "The repression was then legalised rather than industrialised. In Italy itself opponents were sent to “confino”, internal exile on remote islands. The colonies were another matter: in Libya, Fascist Italy interned the population of Cyrenaica in camps (1930–1933), where tens of thousands died.")],
        "fr_text_sub": [("La répression est ensuite légalisée plutôt qu'industrialisée.", "La répression est ensuite légalisée plutôt qu'industrialisée. En Italie même, les opposants sont envoyés au « confino », l'exil intérieur sur des îles éloignées. Il en va autrement dans les colonies : en Libye, l'Italie fasciste interne la population de la Cyrénaïque dans des camps (1930-1933), où des dizaines de milliers de personnes meurent.")],
    },
    {
        "title": "The three terrors shared one logic: designate an enemy of the nation, and violence against part of the people seems justified to the rest",
        "example": "The kulaks in the USSR, the Jews in Germany, the “enemies of the State” in Italy. This shows each regime naming an internal enemy to justify its violence.",
        "fr_title": "Les trois terreurs partagent une même logique : désigner un ennemi de la nation, et la violence contre une partie du peuple paraît justifiée au reste",
        "fr_ex": "Les koulaks en URSS, les Juifs en Allemagne, les « ennemis de l'État » en Italie. Cela montre chaque régime qui désigne un ennemi intérieur pour justifier sa violence.",
        "text_sub": [("The task of the document study on terror is to find the similarities between the three regimes. All three", "The three regimes share several features. All three")],
        "fr_text_sub": [("La consigne de l'étude de documents sur la terreur est de trouver les points communs entre les trois régimes. Tous trois", "Les trois régimes ont des points communs. Tous trois")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "II.3", IDEES)
