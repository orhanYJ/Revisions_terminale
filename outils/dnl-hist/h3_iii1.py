"""Schéma idée / exemple : H3, partie III.1 « The Jews stranded and persecuted » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Most of Europe's Jews lived in the East, so Germany's conquests trapped the heart of European Jewry",
        "text": "Around 1933 there were about 9.5 million Jews in Europe. Most of them lived in the East: 6,760,000 in Eastern Europe, 1,644,200 in Central Europe, 766,600 in Northern and Western Europe and 329,200 in Southern Europe. The largest communities were in Poland (3 million) and the Soviet Union (2,525,000); Germany, where Nazi persecution began in 1933, had only 565,000. The conquest of Poland in 1939 and the invasion of the USSR in 1941 therefore brought the heart of European Jewry under Nazi rule. The Jews were stranded: by 1942 Greater Germany and the occupied territories stretched from France to Ukraine (General Government, Reichskommissariat Ostland and Ukraine), surrounded by allied or dependent states (Hungary, Romania, Slovakia, Croatia, Vichy France); only Britain and a few neutral states (Spain, Switzerland, Sweden) remained outside.",
        "example": "Around 1933: about 3 million Jews in Poland and 2,525,000 in the USSR, against 565,000 in Germany. This shows that the conquest of the East put most of Europe's Jews under Nazi rule.",
        "fr_title": "La plupart des Juifs d'Europe vivent à l'Est, si bien que les conquêtes allemandes prennent au piège le cœur du judaïsme européen",
        "fr_text": "Vers 1933, l'Europe compte environ 9,5 millions de Juifs. La plupart vivent à l'Est : 6 760 000 en Europe de l'Est, 1 644 200 en Europe centrale, 766 600 en Europe du Nord et de l'Ouest et 329 200 en Europe du Sud. Les plus grandes communautés sont en Pologne (3 millions) et en Union soviétique (2 525 000) ; l'Allemagne, où la persécution nazie commence en 1933, n'en compte que 565 000. La conquête de la Pologne en 1939 et l'invasion de l'URSS en 1941 font donc passer le cœur du judaïsme européen sous la domination nazie. Les Juifs sont pris au piège : en 1942, le Grand Reich et les territoires occupés s'étendent de la France à l'Ukraine (Gouvernement général, Reichskommissariat Ostland et Ukraine), entourés d'États alliés ou dépendants (Hongrie, Roumanie, Slovaquie, Croatie, France de Vichy) ; seuls le Royaume-Uni et quelques États neutres (Espagne, Suisse, Suède) restent en dehors.",
        "fr_ex": "Vers 1933 : environ 3 millions de Juifs en Pologne et 2 525 000 en URSS, contre 565 000 en Allemagne. Cela montre que la conquête de l'Est met la plupart des Juifs d'Europe sous la domination nazie.",
    },
    {
        "title": "The ghettos isolated, impoverished and weakened the Jews, and gathered them where they could later be deported",
        "text": "In occupied Poland, the Germans concentrated the Jews in ghettos: closed districts of the cities, cut off from the rest of the population, into which they were forced to move with almost nothing. The ghettos of 1939–1941 lay mainly in the General Government, the part of Poland run by a German civil administration, and along its western edge: Warsaw, Lodz, Krakow, Lublin, Radom, Kielce, Czestochowa. After the invasion of the USSR the system spread east, from Riga, Kovno and Vilna to Minsk, Lvov, Kishinev and Odessa. The ghetto was not yet extermination, but it isolated, impoverished and weakened the Jews, and gathered them in places from which they could later be deported: from the Czestochowa ghetto, Avraham Bomba was deported to Treblinka on 25 September 1942.",
        "example": "Occupied Poland, from 1939: ghettos in Warsaw, Lodz and Krakow, then, after the invasion of the USSR, from Vilna to Minsk and Odessa. This shows a system spreading with the conquest.",
        "fr_title": "Les ghettos isolent, appauvrissent et affaiblissent les Juifs, et les rassemblent là d'où ils pourront être déportés",
        "fr_text": "En Pologne occupée, les Allemands concentrent les Juifs dans des ghettos : des quartiers fermés des villes, coupés du reste de la population, où ils sont contraints de s'installer presque sans rien. Les ghettos de 1939-1941 sont surtout dans le Gouvernement général, la partie de la Pologne dirigée par une administration civile allemande, et sur sa bordure ouest : Varsovie, Lodz, Cracovie, Lublin, Radom, Kielce, Czestochowa. Après l'invasion de l'URSS, le système s'étend vers l'est, de Riga, Kovno et Vilna à Minsk, Lvov, Kichinev et Odessa. Le ghetto n'est pas encore l'extermination, mais il isole, appauvrit et affaiblit les Juifs, et les rassemble en des lieux d'où ils pourront ensuite être déportés : du ghetto de Czestochowa, Avraham Bomba est déporté à Treblinka le 25 septembre 1942.",
        "fr_ex": "La Pologne occupée, dès 1939 : des ghettos à Varsovie, Lodz et Cracovie, puis, après l'invasion de l'URSS, de Vilna à Minsk et Odessa. Cela montre un système qui s'étend avec la conquête.",
    },
    {
        "title": "The largest ghetto crowded hundreds of thousands of people into a few square kilometres behind a wall",
        "example": "Warsaw: 440,000 Jews in about 4 km², behind a wall 3 metres high and 18 km long. This shows a city district turned into a prison.\nAlso: 146,000 inhabitants per km² in 1941.",
        "fr_title": "Le plus grand ghetto entasse des centaines de milliers de personnes sur quelques kilomètres carrés, derrière un mur",
        "fr_ex": "Varsovie : 440 000 Juifs sur environ 4 km², derrière un mur de 3 mètres de haut et de 18 km de long. Cela montre un quartier de ville transformé en prison.\nAussi : 146 000 habitants au km² en 1941.",
        "text_sub": [("reached a density of 146,000 inhabitants per km².", "reached a density of 146,000 inhabitants per km², about seven times the density of Paris today.")],
        "fr_text_sub": [("atteint une densité de 146 000 habitants au km².", "atteint une densité de 146 000 habitants au km², environ sept fois la densité de Paris aujourd'hui.")],
    },
    {
        "title": "In the ghetto, hunger, cold and disease made death part of daily life",
        "example": "The Warsaw ghetto, 1942: on average 1 birth for every 45 deaths. This shows a population being destroyed even before deportation.\nAlso: children smuggled food in, at the risk of arrest.",
        "fr_title": "Dans le ghetto, la faim, le froid et la maladie font de la mort une part du quotidien",
        "fr_ex": "Le ghetto de Varsovie, 1942 : en moyenne 1 naissance pour 45 décès. Cela montre une population détruite avant même la déportation.\nAussi : des enfants font entrer la nourriture en contrebande, au risque d'être arrêtés.",
    },
    {
        "title": "When deportation became certain, the Jews rose up, and the revolt was crushed house by house",
        "example": "The Warsaw ghetto uprising, 19 April to 16 May 1943: the SS commander Stroop reported “The Jewish Quarter of Warsaw is No More!”. This shows armed resistance answered by total destruction.",
        "fr_title": "Quand la déportation devient certaine, les Juifs se soulèvent, et la révolte est écrasée maison par maison",
        "fr_ex": "Le soulèvement du ghetto de Varsovie, du 19 avril au 16 mai 1943 : le commandant SS Stroop annonce « Il n'y a plus de quartier juif à Varsovie ! ». Cela montre une résistance armée à laquelle répond une destruction totale.",
        "text_sub": [(" in 1942, see III.3)", " in 1942)"), ("“The Jewish Quarter of Warsaw is No More!”", "“The Jewish Quarter of Warsaw is No More!” His report was later used as evidence against the Nazi leaders at Nuremberg.")],
        "fr_text_sub": [(" en 1942, voir III.3)", " en 1942)"), ("« Il n'y a plus de quartier juif à Varsovie ! »", "« Il n'y a plus de quartier juif à Varsovie ! » Son rapport servira de preuve contre les dirigeants nazis à Nuremberg.")],
    },
    {
        "title": "The Nazis reused older anti-Jewish measures, but added the last stage: destruction",
        "example": "Raul Hilberg, The Destruction of the European Jews (1961): conversion, then expulsion, then destruction. This shows that the Nazis' only “invention” was systematic murder.\nAlso: a distinctive badge for Jews was imposed as early as 1215.",
        "fr_title": "Les nazis reprennent des mesures antijuives plus anciennes, mais ajoutent la dernière étape : la destruction",
        "fr_ex": "Raul Hilberg, La Destruction des Juifs d'Europe (1961) : la conversion, puis l'expulsion, puis la destruction. Cela montre que la seule « invention » des nazis est le meurtre systématique.\nAussi : un signe distinctif est imposé aux Juifs dès 1215.",
        "text_sub": [("the ban on mixed marriages.", "the ban on mixed marriages. The badge was imposed by the Fourth Lateran Council in 1215, the Jewish star decreed on 1 September 1941; compulsory ghettos were ordered by the Synod of Breslau in 1267, and by Heydrich on 21 September 1939.")],
        "fr_text_sub": [("l'interdiction des mariages mixtes.", "l'interdiction des mariages mixtes. Le signe distinctif est imposé par le IVe concile du Latran en 1215, l'étoile juive décrétée le 1er septembre 1941 ; les ghettos obligatoires sont ordonnés par le synode de Breslau en 1267, et par Heydrich le 21 septembre 1939.")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H3", "III.1", IDEES)
