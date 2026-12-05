"""Schéma idée / exemple : H3, partie II.2 « Operation Barbarossa: a war of annihilation » (05/12/2026). Voir commun.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [{'title': 'In the East, Hitler waged an ideological crusade as much as a war of conquest, and the lightning war that had won in the West failed in the immensity of Russia',
  'example': 'Barbarossa, 22 June 1941: by December the Wehrmacht had advanced deep into the USSR but had taken neither Leningrad nor Moscow. This shows that the lightning war could not conquer '
             'Russia in one season.\n'
             'Also: about 5 million dead in 200 days, a thousand every hour.',
  'fr_title': "À l'Est, Hitler mène une croisade idéologique autant qu'une guerre de conquête, et la guerre éclair qui a gagné à l'Ouest échoue dans l'immensité de la Russie",
  'fr_ex': "Barbarossa, 22 juin 1941 : en décembre, la Wehrmacht s'est enfoncée loin en URSS mais n'a pris ni Leningrad ni Moscou. Cela montre que la guerre éclair ne peut conquérir la Russie en une "
           'saison.\n'
           'Aussi : environ 5 millions de morts en 200 jours, mille par heure.',
  'text_sub': [('The Blitzkrieg that had won in six weeks in France failed in the immensity of Russia.',
                'The Blitzkrieg that had won in six weeks in France failed in the immensity of Russia. In 200 days of warfare, about 5 million people died, on average a thousand every hour, mostly '
                'civilians.')],
  'fr_text_sub': [("La Blitzkrieg qui avait gagné en six semaines en France échoue dans l'immensité russe.",
                   "La Blitzkrieg qui avait gagné en six semaines en France échoue dans l'immensité russe. En 200 jours de guerre, environ 5 millions de personnes meurent, en moyenne mille par "
                   'heure, surtout des civils.')]},
 {'title': 'Germany attacked on an immense front, with its allies, aiming at several objectives at once, and the great cities held',
  'example': 'The three thrusts of 1941, towards Leningrad, Moscow and Rostov: the advance stopped before Leningrad and Moscow. This shows that even an offensive on this scale could not reach its '
             'objectives before winter.\n'
             'Also: Germany attacked with six allies, from Finland to Croatia.',
  'fr_title': "L'Allemagne attaque sur un front immense, avec ses alliés, en visant plusieurs objectifs à la fois, et les grandes villes tiennent",
  'fr_ex': "Les trois poussées de 1941, vers Leningrad, Moscou et Rostov : l'avance s'arrête devant Leningrad et Moscou. Cela montre que même une offensive de cette ampleur ne peut atteindre ses "
           "objectifs avant l'hiver.\n"
           "Aussi : l'Allemagne attaque avec six alliés, de la Finlande à la Croatie.",
  'text_sub': [('The map shows three German thrusts:', 'There were three German thrusts:'),
               ('the map labels Finland, Romania, Hungary, Slovakia, Italy and Croatia as German allies', 'Finland, Romania, Hungary, Slovakia, Italy and Croatia were its allies')],
  'fr_text_sub': [('La carte montre trois poussées allemandes :', 'Il y a trois poussées allemandes :'),
                  ("la carte désigne la Finlande, la Roumanie, la Hongrie, la Slovaquie, l'Italie et la Croatie comme alliées de l'Allemagne",
                   "la Finlande, la Roumanie, la Hongrie, la Slovaquie, l'Italie et la Croatie sont ses alliées")]},
 {'title': "Weakened by Stalin's own purges, the Red Army retreated but did not collapse: the population left the invader nothing, and resistance stiffened as the Germans advanced",
  'example': "June 1937: Marshal Tukhachevsky, the army's leading strategist, was shot with other senior commanders. This shows that Stalin had himself weakened the army that would face Hitler.\n"
             'Also: the scorched earth, crops burned and cattle driven away.',
  'fr_title': "Affaiblie par les purges de Staline lui-même, l'Armée rouge recule mais ne s'effondre pas : la population ne laisse rien à l'envahisseur, et la résistance se durcit à mesure que les "
              'Allemands avancent',
  'fr_ex': "Juin 1937 : le maréchal Toukhatchevski, premier stratège de l'armée, est fusillé avec d'autres hauts commandants. Cela montre que Staline a lui-même affaibli l'armée qui allait affronter "
           'Hitler.\n'
           'Aussi : la terre brûlée, récoltes incendiées et bétail emmené.',
  'text_sub': [('which had destroyed much of its officer corps.',
                'which had destroyed much of its officer corps: in June 1937 Marshal Mikhail Tukhachevsky, its leading strategist, was shot with other senior commanders, and thousands of officers '
                'were dismissed or arrested.')],
  'fr_text_sub': [('qui ont détruit une grande partie de ses officiers.',
                   "qui ont détruit une grande partie de ses officiers : en juin 1937, le maréchal Mikhaïl Toukhatchevski, son premier stratège, est fusillé avec d'autres hauts commandants, et des "
                   "milliers d'officiers sont renvoyés ou arrêtés.")]},
 {'title': 'Stalin answered annihilation with annihilation: on both sides the war in the East was declared a war without mercy',
  'example': 'Moscow, 6 November 1941, with the Germans still advancing on the capital: “Well, if the Germans want a war of annihilation, they will get it. […] No mercy to the German occupiers!” '
             "This shows that the USSR turned the Nazis' own word against them.",
  'fr_title': "Staline répond à l'anéantissement par l'anéantissement : des deux côtés, la guerre à l'Est est déclarée guerre sans pitié",
  'fr_ex': "Moscou, 6 novembre 1941, alors que les Allemands avancent encore sur la capitale : « Eh bien, si les Allemands veulent une guerre d'anéantissement, ils l'auront. […] Pas de pitié pour "
           "les occupants allemands ! » Cela montre que l'URSS retourne contre les nazis leur propre mot.",
  'text_sub': [('Speaking in Moscow on 6 November 1941,', 'Speaking in Moscow, in the Mayakovskaya metro station, on 6 November 1941,')],
  'fr_text_sub': [('Dans un discours à Moscou le 6 novembre 1941,', 'Dans un discours à Moscou, dans la station de métro Maïakovskaïa, le 6 novembre 1941,')]},
 {'title': 'On the Eastern Front the rules of war disappeared: crimes against civilians and prisoners were not excesses but the normal course of the war',
  'example': 'Soviet prisoners of war: about 3.3 million of the 5.7 million captured died in German captivity, mostly of starvation. This shows that the destruction of the enemy did not stop at '
             'those who had laid down their arms.\n'
             'Also: Auschwitz-Birkenau was first built for Soviet prisoners.',
  'fr_title': "Sur le front de l'Est, les règles de la guerre disparaissent : les crimes contre les civils et les prisonniers ne sont pas des excès mais le cours normal de la guerre",
  'fr_ex': "Les prisonniers de guerre soviétiques : environ 3,3 millions des 5,7 millions de captifs meurent aux mains des Allemands, surtout de faim. Cela montre que la destruction de l'ennemi ne "
           "s'arrête pas à ceux qui ont déposé les armes.\n"
           "Aussi : Auschwitz-Birkenau est d'abord construit pour les prisonniers soviétiques.",
  'text_sub': [('Three fifths of all the dead',
                'About 3.3 million of the 5.7 million Soviet prisoners of war died in German captivity, mostly of starvation, about 2.8 million of them between June 1941 and February 1942; the '
                'Auschwitz-Birkenau camp was first built for them, and gassing was applied first to them, then to the Jews. Three fifths of all the dead')],
  'fr_text_sub': [('Les trois cinquièmes des morts',
                   'Environ 3,3 millions des 5,7 millions de prisonniers de guerre soviétiques meurent aux mains des Allemands, surtout de faim, dont environ 2,8 millions entre juin 1941 et février '
                   "1942 ; le camp d'Auschwitz-Birkenau est d'abord construit pour eux, et le gazage leur est appliqué en premier, puis aux Juifs. Les trois cinquièmes des morts")]},
 {'title': 'The war in the East turned on a battle that both sides made decisive, for strategic resources and for prestige, and that ended in a resounding German defeat',
  'example': 'Stalingrad: the German army, encircled in November 1942, surrendered in early February 1943, and about 91,000 soldiers were taken prisoner. This shows that the battle Hitler sought for '
             'oil and prestige ended in a resounding defeat.\n'
             'Also: Order No. 227, July 1942: “Not one step back!”',
  'fr_title': "La guerre à l'Est bascule sur une bataille que les deux camps rendent décisive, pour des ressources stratégiques et pour le prestige, et qui s'achève en défaite allemande "
              'retentissante',
  'fr_ex': "Stalingrad : l'armée allemande, encerclée en novembre 1942, capitule début février 1943, et environ 91 000 soldats sont faits prisonniers. Cela montre que la bataille cherchée par Hitler "
           "pour le pétrole et le prestige s'achève en défaite retentissante.\n"
           "Aussi : l'ordre n° 227, juillet 1942 : « Pas un pas en arrière ! »",
  'text_sub': [('The Russians defended Stalingrad at all costs:', 'The Russians defended Stalingrad at all costs (Order No. 227 of 28 July 1942: “Not one step back!”):'),
               ('surrendered between 31 January and 2 February 1943:', 'surrendered between 31 January and 2 February 1943, and about 91,000 soldiers were taken prisoner:')],
  'fr_text_sub': [('Les Russes défendent Stalingrad à tout prix', 'Les Russes défendent Stalingrad à tout prix (ordre n° 227 du 28 juillet 1942 : « Pas un pas en arrière ! »)'),
                  ('capitule entre le 31 janvier et le 2 février 1943', 'capitule entre le 31 janvier et le 2 février 1943, et environ 91 000 soldats sont faits prisonniers')]},
 {'title': 'The USSR won the war of numbers: despite its enormous early losses, it mobilised faster than Germany and soon outnumbered the Wehrmacht',
  'example': 'Stalingrad, November 1942: the Red Army lined up more men, guns and tanks than the Germans, who kept a slight lead only in aircraft. This shows that the balance had turned in the very '
             'month the German army was encircled.\n'
             'Also: Soviet divisions rose from 200 in 1940 to 488 in 1945.',
  'fr_title': "L'URSS gagne la guerre du nombre : malgré ses pertes énormes du début, elle mobilise plus vite que l'Allemagne et dépasse bientôt la Wehrmacht en effectifs",
  'fr_ex': "Stalingrad, novembre 1942 : l'Armée rouge aligne plus d'hommes, de canons et de chars que les Allemands, qui ne gardent qu'une légère avance en avions. Cela montre que le rapport de "
           "forces a basculé le mois même où l'armée allemande est encerclée.\n"
           'Aussi : les divisions soviétiques passent de 200 en 1940 à 488 en 1945.',
  'text_sub': [('The table of the forces facing each other at Stalingrad in November 1942 shows that the Germans', 'At Stalingrad in November 1942 the Germans'),
               ('The divisions table of the introduction shows the same trend for the whole war:', 'The same trend held for the whole war:')],
  'fr_text_sub': [('Le tableau des forces en présence à Stalingrad en novembre 1942 montre que les Allemands', 'À Stalingrad, en novembre 1942, les Allemands'),
                  ("Le tableau des divisions de l'introduction montre la même tendance pour toute la guerre :", 'La même tendance vaut pour toute la guerre :')]},
 {'title': 'The great battles of the East were total war: the whole economy behind the front, civilians inside the battlefield, and no surrender until death or capture',
  'example': 'Stalingrad, the “Barricade factory”: German soldiers fought for it for weeks, and by 26 December 1942 “the horses have already been eaten”. This shows a battle fought factory by '
             'factory, to the point of starving the besiegers.\n'
             'Also: 1.13 million Soviet losses, killed, wounded or captured.',
  'fr_title': "Les grandes batailles de l'Est sont une guerre totale : toute l'économie derrière le front, des civils au cœur du champ de bataille, et aucune reddition avant la mort ou la capture",
  'fr_ex': "Stalingrad, l'« usine Barricade » : les soldats allemands se battent pour elle pendant des semaines, et le 26 décembre 1942 « les chevaux ont déjà été mangés ». Cela montre une bataille "
           "livrée usine par usine, jusqu'à affamer les assiégeants.\n"
           'Aussi : 1,13 million de pertes soviétiques, tués, blessés ou capturés.',
  'text_sub': [('The Soviet Union paid the highest price of the whole war:',
                'At Stalingrad alone the USSR lost 1.13 million soldiers and civilians killed, wounded or captured (500,000 killed), Germany and its allies 760,000. The Soviet Union paid the highest '
                'price of the whole war:')],
  'fr_text_sub': [("L'Union soviétique paie le prix le plus lourd de toute la guerre",
                   "À Stalingrad seulement, l'URSS perd 1,13 million de soldats et de civils tués, blessés ou capturés (dont 500 000 tués), l'Allemagne et ses alliés 760 000. L'Union soviétique paie "
                   'le prix le plus lourd de toute la guerre')]}]

if __name__ == "__main__":
    remplacer_idees("H3", "II.2", IDEES)
