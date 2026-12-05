"""Schéma idée / exemple : H3, partie III.3 « Killing centres (case study #3: Treblinka) » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The killing centres were built in occupied Poland, near the ghettos and the railways, and existed only to kill",
        "text": "From December 1941, the Nazis operated six killing centres, “sophisticated centres of mass murder”, all in occupied Poland: Chelmno, in the part annexed to Greater Germany; Treblinka, Sobibor, Belzec and Majdanek in the General Government; Auschwitz, at the edge of Greater Germany. Unlike concentration camps, which imprisoned and exploited their inmates, they existed to kill. They lay in Poland, at the heart of the largest Jewish community in Europe, close to the ghettos and on the railway network. The first, Chelmno, began gassing on 8 December 1941 (US Holocaust Memorial Museum); Treblinka was built in July 1942.",
        "example": "Chelmno, the first killing centre: gassing began on 8 December 1941. This shows murder organised in fixed places, unlike the concentration camps.\nAlso: six centres in all, every one in occupied Poland.",
        "fr_title": "Les centres de mise à mort sont construits en Pologne occupée, près des ghettos et des voies ferrées, et n'existent que pour tuer",
        "fr_text": "À partir de décembre 1941, les nazis font fonctionner six centres de mise à mort, des « centres sophistiqués de meurtre de masse », tous en Pologne occupée : Chelmno, dans la partie annexée au Grand Reich ; Treblinka, Sobibor, Belzec et Majdanek dans le Gouvernement général ; Auschwitz, en bordure du Grand Reich. À la différence des camps de concentration, qui enferment et exploitent leurs détenus, ils existent pour tuer. Ils sont en Pologne, au cœur de la plus grande communauté juive d'Europe, près des ghettos et sur le réseau ferré. Le premier, Chelmno, commence à gazer le 8 décembre 1941 (Mémorial de l'Holocauste des États-Unis) ; Treblinka est construit en juillet 1942.",
        "fr_ex": "Chelmno, le premier centre de mise à mort : le gazage y commence le 8 décembre 1941. Cela montre un meurtre organisé en des lieux fixes, à la différence des camps de concentration.\nAussi : six centres en tout, tous en Pologne occupée.",
    },
    {
        "title": "In the killing centres, murder was organised like an industry",
        "text": "In the killing centres, the Jews were gassed upon arrival (first the men, then the women and children) except a small group of slaves kept alive to work in the camp and to dispose of the bodies (the Sonderkommando). The corpses were burned, in the open air or, at Auschwitz, in ovens. The killing was organised like an industry: at Treblinka, in October 1942, the capacity of the gas chambers was raised to 3,000 Jews per hour, and each train brought 6,000 to 7,000 people. A survivor, Avraham Bomba, described a concrete gas chamber of about 6 m × 6 m, with no windows and with pipes that made it look as if water would come out, filled as tightly as possible: “the whole thing took I would say between 5–7 minutes”.",
        "example": "Treblinka, October 1942: gas chambers able to kill 3,000 people an hour, and trains of 6,000 to 7,000 people. This shows murder on an industrial scale.",
        "fr_title": "Dans les centres de mise à mort, le meurtre est organisé comme une industrie",
        "fr_text": "Dans les centres de mise à mort, les Juifs sont gazés dès leur arrivée (d'abord les hommes, puis les femmes et les enfants), sauf un petit groupe d'esclaves maintenus en vie pour travailler dans le camp et faire disparaître les corps (le Sonderkommando). Les cadavres sont brûlés, en plein air ou, à Auschwitz, dans des fours. La mise à mort est organisée comme une industrie : à Treblinka, en octobre 1942, la capacité des chambres à gaz est portée à 3 000 Juifs par heure, et chaque train amène 6 000 à 7 000 personnes. Un survivant, Avraham Bomba, décrit une chambre à gaz en béton d'environ 6 m × 6 m, sans fenêtre, avec des tuyaux qui faisaient croire que l'eau allait couler, remplie autant que possible : « le tout prenait, je dirais, entre 5 et 7 minutes ».",
        "fr_ex": "Treblinka, octobre 1942 : des chambres à gaz capables de tuer 3 000 personnes par heure, et des trains de 6 000 à 7 000 personnes. Cela montre un meurtre à l'échelle industrielle.",
    },
    {
        "title": "Some camps combined killing with slave labour: selections on arrival decided who would work and who would die at once",
        "text": "Auschwitz and Majdanek were different: they combined a killing centre with a concentration and labour camp. A new gas was used there, Zyklon B, and the Nazis organised selections on arrival: the healthy became slaves for the German war effort, while the others, about 80%, were immediately driven to the gas chambers. The selections at Auschwitz began in 1942. Auschwitz-Birkenau had first been built for Soviet prisoners of war, who were the first to be gassed there.",
        "example": "Auschwitz, 1944: the selections reached their peak with the deportation of the Jews of Hungary, who lost 550,000 of 725,000. This shows murder and slave labour in the same place.",
        "fr_title": "Certains camps associent la mise à mort au travail forcé : la sélection à l'arrivée décide qui travaillera et qui mourra aussitôt",
        "fr_text": "Auschwitz et Majdanek sont différents : ils associent un centre de mise à mort à un camp de concentration et de travail. On y emploie un nouveau gaz, le Zyklon B, et les nazis organisent des sélections à l'arrivée : les personnes en bonne santé deviennent des esclaves au service de l'effort de guerre allemand, les autres, environ 80 %, sont aussitôt conduites aux chambres à gaz. À Auschwitz, les sélections commencent en 1942. Auschwitz-Birkenau a d'abord été construit pour les prisonniers de guerre soviétiques, les premiers à y être gazés.",
        "fr_ex": "Auschwitz, 1944 : les sélections atteignent leur sommet avec la déportation des Juifs de Hongrie, qui en perd 550 000 sur 725 000. Cela montre le meurtre et le travail forcé au même endroit.",
    },
    {
        "title": "A single killing centre shows the whole process: deportation by train, deception until the last moment, murder within hours",
        "example": "Treblinka, July 1942 to October 1943: 876,000 people killed, most of them from the Warsaw ghetto. This shows the scale of a single killing centre.\nAlso: on 2 August 1943, 700 slave Jews rose up.",
        "fr_title": "Un seul centre de mise à mort montre tout le processus : la déportation en train, la tromperie jusqu'au dernier moment, le meurtre en quelques heures",
        "fr_ex": "Treblinka, de juillet 1942 à octobre 1943 : 876 000 personnes tuées, pour la plupart venues du ghetto de Varsovie. Cela montre l'ampleur d'un seul centre de mise à mort.\nAussi : le 2 août 1943, 700 Juifs esclaves se soulèvent.",
        "text_sub": [("their journey to the east, to work.", "their journey to the east, to work. Avraham Lindwasser, who arrived from Warsaw on 28 August 1942, described it at the Eichmann trial in 1961: at the ramp, the order “Get out”, shouts and blows, money and jewellery handed over, shoes removed, rows of three. Kept alive as a slave for a year, he escaped during the revolt.")],
        "fr_text_sub": [("leur voyage vers l'est, pour travailler.", "leur voyage vers l'est, pour travailler. Avraham Lindwasser, arrivé de Varsovie le 28 août 1942, le raconte au procès Eichmann en 1961 : sur la rampe, l'ordre « Descendez », les cris et les coups, l'argent et les bijoux à remettre, les chaussures à enlever, les rangs par trois. Gardé en vie comme esclave pendant un an, il s'évade pendant la révolte.")],
    },
    {
        "title": "The genocide killed two thirds of Europe's Jews, and the toll was highest where German rule was most direct",
        "text": "The genocide of the Jews, the Shoah, killed 6 million people, two thirds of the Jews of Europe: gassed in the killing centres, shot dead by the Einsatzgruppen and their helpers, or killed by the work and living conditions of the ghettos and camps. The toll varied hugely between countries: the communities of Poland and the Baltic states, under direct German occupation, were almost wiped out, while a larger share survived in some other countries. Lithuania lost 97% of its Jews, the Netherlands 100,000 out of 140,000 (71%), Italy 8,000 out of 50,000 (16%). The genocide carried out the first driving force of the New European Order: Europe as a “racial entity”, purified by murder.",
        "example": "Poland: 3,000,000 of its 3,350,000 Jews killed (90%), against 75,000 of 270,000 in France (28%). This shows that direct occupation in the East meant near-total destruction.",
        "fr_title": "Le génocide tue les deux tiers des Juifs d'Europe, et le bilan est le plus lourd là où la domination allemande est la plus directe",
        "fr_text": "Le génocide des Juifs, la Shoah, tue 6 millions de personnes, les deux tiers des Juifs d'Europe : gazés dans les centres de mise à mort, fusillés par les Einsatzgruppen et leurs auxiliaires, ou tués par le travail et les conditions de vie des ghettos et des camps. Le bilan varie énormément selon les pays : les communautés de Pologne et des pays baltes, sous occupation allemande directe, sont presque anéanties, alors qu'une part plus grande survit dans d'autres pays. La Lituanie perd 97 % de ses Juifs, les Pays-Bas 100 000 sur 140 000 (71 %), l'Italie 8 000 sur 50 000 (16 %). Le génocide accomplit la première force motrice du Nouvel Ordre européen : l'Europe comme « entité raciale », purifiée par le meurtre.",
        "fr_ex": "La Pologne : 3 000 000 de ses 3 350 000 Juifs tués (90 %), contre 75 000 sur 270 000 en France (28 %). Cela montre que l'occupation directe à l'Est signifie une destruction presque totale.",
    },
    {
        "title": "Knowledge of the killing centres rests on survivors, perpetrators and plans, each with its value and its limits",
        "example": "Samuel Willenberg's plan of Treblinka: drawn to scale by an eyewitness and reliable, except for the extermination area, which he never saw. This shows why every source must be weighed.",
        "fr_title": "La connaissance des centres de mise à mort repose sur les survivants, les bourreaux et les plans, chacun avec son intérêt et ses limites",
        "fr_ex": "Le plan de Treblinka de Samuel Willenberg : dessiné à l'échelle par un témoin direct et fiable, sauf pour la zone d'extermination, qu'il n'a jamais vue. Cela montre pourquoi chaque source doit être pesée.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H3", "III.3", IDEES)
