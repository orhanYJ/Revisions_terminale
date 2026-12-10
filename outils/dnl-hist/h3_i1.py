"""Schéma idée / exemple : H3, partie I.1 « Nazi invasion of Western Europe: the French case » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The Axis overran continental Europe in less than two years, and only Britain still resisted",
        "example": "Britain, summer 1940: after France's armistice, it was the only country still fighting Nazi Germany. This shows how complete the Axis victory on the continent was.",
        "fr_title": "L'Axe submerge l'Europe continentale en moins de deux ans, et seul le Royaume-Uni résiste encore",
        "fr_ex": "Le Royaume-Uni, été 1940 : après l'armistice français, c'est le seul pays qui combat encore l'Allemagne nazie. Cela montre l'ampleur de la victoire de l'Axe sur le continent.",
        "text_sub": [(" This is the situation the map of Europe 1939–1941 asks you to describe.", "")],
        "fr_text_sub": [(" C'est la situation que la carte de l'Europe 1939-1941 demande de décrire.", "")],
    },
    {
        "title": "France had a huge army but an outdated, defensive strategy, built to refight the last war",
        "example": "The Maginot Line: a sophisticated chain of fortifications along the German border, which did not cover the Franco-Belgian border. This shows a defence that the enemy could go around.\nAlso: 105 French divisions in 1940, against 34 British.",
        "fr_title": "La France a une armée immense mais une stratégie défensive dépassée, conçue pour refaire la guerre précédente",
        "fr_ex": "La ligne Maginot : une chaîne sophistiquée de fortifications le long de la frontière allemande, qui ne couvre pas la frontière franco-belge. Cela montre une défense que l'ennemi peut contourner.\nAussi : 105 divisions françaises en 1940, contre 34 britanniques.",
    },
    {
        "title": "Germany won by speed and surprise: tanks and aircraft struck where the Allies did not expect them",
        "example": "The Ardennes, 13–20 May 1940: German armour broke through the hilly forest where no attack was expected, then drove to the Channel. This shows the “lightning war” defeating a static defence.",
        "fr_title": "L'Allemagne l'emporte par la vitesse et la surprise : chars et avions frappent là où les Alliés ne les attendent pas",
        "fr_ex": "Les Ardennes, 13-20 mai 1940 : les blindés allemands percent à travers la forêt vallonnée où personne n'attendait d'attaque, puis foncent vers la Manche. Cela montre la « guerre éclair » qui défait une défense statique.",
    },
    {
        "title": "Britain saved its army at the cost of French bitterness, and kept the means to fight on",
        "example": "Operation Dynamo, 26 May to 4 June 1940: 338,000 Allied soldiers were lifted from the beaches of Dunkirk. This shows Britain saving the core of its forces while France felt abandoned.",
        "fr_title": "Le Royaume-Uni sauve son armée au prix de l'amertume française, et garde les moyens de poursuivre la lutte",
        "fr_ex": "L'opération Dynamo, du 26 mai au 4 juin 1940 : 338 000 soldats alliés sont évacués des plages de Dunkerque. Cela montre le Royaume-Uni qui sauve l'essentiel de ses forces pendant que la France se sent abandonnée.",
        "text_sub": [("and Churchill, newly appointed prime minister,", "and Churchill, prime minister since 10 May, the very day of the German attack,")],
        "fr_text_sub": [("et Churchill, tout juste nommé Premier ministre,", "et Churchill, Premier ministre depuis le 10 mai, le jour même de l'attaque allemande,")],
    },
    {
        "title": "France collapsed in six weeks: its capital fell, millions fled, and its government signed an armistice",
        "example": "June 1940: Paris fell on the 14th and the armistice was signed at Rethondes on the 22nd, while some 8 million people were on the roads. This shows a military defeat turned into national collapse.",
        "fr_title": "La France s'effondre en six semaines : sa capitale tombe, des millions de gens fuient, et son gouvernement signe un armistice",
        "fr_ex": "Juin 1940 : Paris tombe le 14 et l'armistice est signé à Rethondes le 22, tandis que quelque 8 millions de personnes sont sur les routes. Cela montre une défaite militaire devenue effondrement national.",
        "text_sub": [("took to the roads towards the south.", "took to the roads towards the south. About 100,000 French soldiers died in combat (recent research gives about 60,000), 200,000 were wounded and 1,850,000 were taken prisoner.")],
        "fr_text_sub": [("prennent la route du sud.", "prennent la route du sud. Environ 100 000 soldats français meurent au combat (les recherches récentes donnent environ 60 000), 200 000 sont blessés et 1 850 000 faits prisonniers.")],
    },
    {
        "title": "The occupier cut France into zones, each with a different master, to exploit it and to watch its coasts",
        "example": "Alsace and Moselle, 1940: annexed outright by Germany, restoring the border of 1871, while three-fifths of the country was occupied. This shows a France dismembered, not just defeated.",
        "fr_title": "L'occupant découpe la France en zones, chacune avec un maître différent, pour l'exploiter et surveiller ses côtes",
        "fr_ex": "L'Alsace et la Moselle, 1940 : purement annexées par l'Allemagne, qui rétablit la frontière de 1871, pendant que les trois cinquièmes du pays sont occupés. Cela montre une France démembrée, pas seulement vaincue.",
        "text_sub": [("restoring the borders of 1871.", "restoring the borders of 1871. The Italian zone covered about 15 communes, mainly in the Alpes-Maritimes. On 11 November 1942 German forces invaded the “free zone” in response to the Allied landing in French North Africa (Operation Torch).")],
        "fr_text_sub": [("rétablissant les frontières de 1871.", "rétablissant les frontières de 1871. La zone italienne compte une quinzaine de communes, surtout dans les Alpes-Maritimes. Le 11 novembre 1942, les forces allemandes envahissent la « zone libre » en réponse au débarquement allié en Afrique du Nord française (opération Torch).")],
    },
    {
        "title": "Vichy was an authoritarian French state that chose collaboration, often going beyond what Germany demanded",
        "example": "October 1940: a Vichy decree defined who was a Jew and limited Jews' place in French society, without any German order. This shows collaboration by conviction, not only under pressure.\nAlso: de Gaulle launched Free France from London.",
        "fr_title": "Vichy est un État français autoritaire qui choisit la collaboration, allant souvent au-delà des exigences allemandes",
        "fr_ex": "Octobre 1940 : un décret de Vichy définit qui est juif et limite la place des Juifs dans la société française, sans aucun ordre allemand. Cela montre une collaboration par conviction, pas seulement sous la contrainte.\nAussi : de Gaulle lance la France libre depuis Londres.",
        "text_sub": [("it began persecuting Jews even before the Germans demanded it.", "it began persecuting Jews even before the Germans demanded it: in March 1941 it created an Office for Jewish Affairs.")],
        "fr_text_sub": [("il persécute les Juifs avant même que les Allemands l'exigent.", "il persécute les Juifs avant même que les Allemands l'exigent : en mars 1941, il crée un Commissariat aux questions juives.")],
    },
    {
        "title": "France was exploited to feed the German war machine, in money, goods and workers",
        "text": "The occupation was above all an economic exploitation. France had to pay heavy occupation fees, which financed German requisitions and the plundering of French resources (coal, food, fuel), leading to rationing and a black market. Workers were taken too. The Relève of June 1942 promised to free one French prisoner of war for every three volunteer workers; then Vichy's labour law of September 1942 and the law of February 1943 creating the Service du travail obligatoire (STO) allowed all able-bodied men aged 18 to 50 and single women aged 21 to 35 to be sent to Germany as forced labour.",
        "example": "The occupation fees: France paid 20 million Reichsmarks a day. This shows a defeated country financing its own occupation.\nAlso: the STO (1943) sent French workers to Germany.",
        "fr_title": "La France est exploitée pour nourrir la machine de guerre allemande, en argent, en biens et en travailleurs",
        "fr_text": "L'occupation est avant tout une exploitation économique. La France doit payer de lourds frais d'occupation, qui financent les réquisitions allemandes et le pillage des ressources françaises (charbon, nourriture, carburant), d'où le rationnement et le marché noir. Les travailleurs sont pris aussi. La Relève de juin 1942 promet de libérer un prisonnier de guerre français pour trois travailleurs volontaires ; puis la loi de Vichy de septembre 1942 et la loi de février 1943 qui crée le Service du travail obligatoire (STO) permettent d'envoyer en Allemagne, comme main-d'œuvre forcée, tous les hommes valides de 18 à 50 ans et les femmes célibataires de 21 à 35 ans.",
        "fr_ex": "Les frais d'occupation : la France paie 20 millions de Reichsmarks par jour. Cela montre un pays vaincu qui finance sa propre occupation.\nAussi : le STO (1943) envoie des travailleurs français en Allemagne.",
    },
    {
        "title": "Jews were persecuted, dispossessed, then deported, by the occupier and by Vichy's police",
        "example": "Paris, July 1942: the great round-up of Jews was carried out by the French police. This shows French authorities taking part in deportation.\nAlso: some 80,000 Jews deported from France; about 3% survived.",
        "fr_title": "Les Juifs sont persécutés, dépouillés, puis déportés, par l'occupant et par la police de Vichy",
        "fr_ex": "Paris, juillet 1942 : la grande rafle des Juifs est menée par la police française. Cela montre des autorités françaises qui participent à la déportation.\nAussi : quelque 80 000 Juifs déportés de France ; environ 3 % survivent.",
        "text_sub": [("Jews were deported from the Vichy zone too.", "Jews were deported from the Vichy zone too. About 350,000 Jews lived in France in 1940, more than half of them foreign refugees; some 80,000 were deported, and only about 3% of them survived. The 1942 arrests are sometimes attributed to the Milice, but the Milice was only created in January 1943.")],
        "fr_text_sub": [("des Juifs sont aussi déportés depuis la zone de Vichy.", "des Juifs sont aussi déportés depuis la zone de Vichy. Environ 350 000 Juifs vivent en France en 1940, dont plus de la moitié sont des réfugiés étrangers ; quelque 80 000 sont déportés, et seuls 3 % environ survivent. On attribue parfois les arrestations de 1942 à la Milice, mais la Milice n'est créée qu'en janvier 1943.")],
    },
    {
        "title": "Repression and seduction worked together: terror for opponents, flattery for the rest",
        "example": "The German-run Pariser Zeitung, 1941: it presented Paris as the future holiday resort of the Nazi “Herrenvolk” and made “collaboration” its daily theme. This shows an attempt to win Paris by flattery.",
        "fr_title": "Répression et séduction vont ensemble : la terreur pour les opposants, la flatterie pour les autres",
        "fr_ex": "Le Pariser Zeitung, aux mains des Allemands, 1941 : il présente Paris comme le futur lieu de villégiature du « Herrenvolk » nazi et fait de la « collaboration » son thème quotidien. Cela montre une tentative de gagner Paris par la flatterie.",
    },
    {
        "title": "In France, where the occupier and a collaborating state coexisted, the purposes of the New European Order show clearly: plunder, repression and racial policy",
        "example": "Occupied France: 20 million Reichsmarks a day, workers sent to Germany, some 80,000 Jews deported. This shows the three purposes of the New Order in one country.",
        "fr_title": "En France, où coexistent l'occupant et un État qui collabore, les buts du Nouvel Ordre européen apparaissent nettement : pillage, répression et politique raciale",
        "fr_ex": "La France occupée : 20 millions de Reichsmarks par jour, des travailleurs envoyés en Allemagne, quelque 80 000 Juifs déportés. Cela montre les trois buts de l'ordre nouveau dans un seul pays.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H3", "I.1", IDEES)
