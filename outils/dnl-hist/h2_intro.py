"""Schéma idée / exemple : H2, introduction « Defining totalitarianism » (05/12/2026). Voir commun.py et CAHIER.md."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The crisis of capitalism and the rise of totalitarianism ran side by side: did one cause the war, or did they work together?",
        "text": "Two roads start at the same moment and both end in the Second World War: the crisis of capitalism, and the threat of totalitarianism. The question is “and/or?”: did one of them cause the war, or did they work together? The world crisis of the 1930s was at once a crisis of democracy in retreat and the steady advance of totalitarianism.",
        "example": "1929: a solemn crowd stands outside the New York Stock Exchange after the crash, while Hitler greets his supporters at the Nazi Party Congress in Nuremberg. This shows the two crises beginning in the same year.",
        "fr_title": "La crise du capitalisme et la montée du totalitarisme avancent côte à côte : l'une a-t-elle causé la guerre, ou ont-elles agi ensemble ?",
        "fr_text": "Deux routes partent au même moment et aboutissent toutes deux à la Seconde Guerre mondiale : la crise du capitalisme, et la menace totalitaire. La question est « et/ou ? » : l'une a-t-elle causé la guerre, ou ont-elles agi ensemble ? La crise mondiale des années 1930 est à la fois une crise de la démocratie en recul et l'avancée continue du totalitarisme.",
        "fr_ex": "1929 : une foule grave se tient devant la Bourse de New York après le krach, pendant que Hitler salue ses partisans au congrès du parti nazi à Nuremberg. Cela montre les deux crises qui commencent la même année.",
    },
    {
        "title": "Historians disagree about the deep causes of the war: the weakness of the democracies, the economy, or the long shadow of the First World War",
        "text": "Three historians give three answers about the underlying causes of the war. For A. J. P. Taylor, the war came from the failure of the democracies to stop Hitler: a thesis often called very controversial. For Paul N. Hehn, it was an economic conflict, born of the crash and its consequences. For Jay Winter, 1914–1945 was a single “Thirty Years War”, the second conflict being the direct continuation of the first. Totalitarian ideology is a further candidate.",
        "example": "A. J. P. Taylor, The Origins of the Second World War (1961): the war came from the democracies' failure to stop Hitler, a very controversial thesis. This shows that the causes of the war remain a debate.\nAlso: Jay Winter sees 1914–1945 as one “Thirty Years War”.",
        "fr_title": "Les historiens divergent sur les causes profondes de la guerre : la faiblesse des démocraties, l'économie, ou l'ombre portée de la Première Guerre mondiale",
        "fr_text": "Trois historiens donnent trois réponses sur les causes profondes de la guerre. Pour A. J. P. Taylor, la guerre vient de l'échec des démocraties à arrêter Hitler : une thèse souvent jugée très controversée. Pour Paul N. Hehn, c'est un conflit économique, né du krach et de ses conséquences. Pour Jay Winter, 1914-1945 forme une seule « guerre de Trente Ans », le second conflit prolongeant directement le premier. L'idéologie totalitaire est une piste de plus.",
        "fr_ex": "A. J. P. Taylor, The Origins of the Second World War (1961) : la guerre vient de l'échec des démocraties à arrêter Hitler, une thèse très controversée. Cela montre que les causes de la guerre restent un débat.\nAussi : Jay Winter voit dans 1914-1945 une seule « guerre de Trente Ans ».",
    },
    {
        "title": "A totalitarian regime seeks total control of society, through coercion, in order to transform man according to an ideology",
        "text": "The definition has three parts. Control is total: it reaches work, leisure, family, school, religion and thought, not only political life. It relies on coercion, terror and propaganda together. And its aim is not obedience but transformation: the regime wants to create a “New Man” shaped by its ideology. That last element separates a totalitarian regime from an ordinary dictatorship, which is content if people keep quiet. Seven key traits are usually listed: an ideology, a dynamic leader, dictatorship and one-party rule, state control of individuals, state control of society, methods of enforcement (police terror, indoctrination, censorship, persecution) and modern technology.",
        "example": "Nazi Germany: children entered the regime's youth organisations at ten, then passed to the Hitler Youth, the Labour Service and the army. This shows control meant to remake people, not just to keep them quiet.",
        "fr_title": "Un régime totalitaire cherche le contrôle total de la société, par la contrainte, pour transformer l'homme selon une idéologie",
        "fr_text": "La définition compte trois éléments. Le contrôle est total : il atteint le travail, les loisirs, la famille, l'école, la religion et la pensée, pas seulement la vie politique. Il repose sur la contrainte, terreur et propagande à la fois. Et son but n'est pas l'obéissance mais la transformation : le régime veut créer un « homme nouveau » façonné par son idéologie. C'est ce dernier point qui distingue un régime totalitaire d'une dictature ordinaire, qui se contente qu'on se taise. On en retient d'ordinaire sept traits : une idéologie, un chef charismatique, la dictature d'un parti unique, le contrôle de l'État sur les individus, le contrôle de l'État sur la société, des moyens de coercition (terreur policière, endoctrinement, censure, persécution) et la technique moderne.",
        "fr_ex": "L'Allemagne nazie : les enfants entrent à dix ans dans les organisations de jeunesse du régime, puis passent aux Jeunesses hitlériennes, au Service du travail et à l'armée. Cela montre un contrôle fait pour refaçonner les gens, pas seulement pour les faire taire.",
    },
    {
        "title": "Each ideology set a supreme goal, and because the goal was supreme it justified any means, including the suffering of millions",
        "text": "Each regime has its own supreme goal: a classless society for the USSR, the greatness of the nation and the State for Fascist Italy, the purity and domination of the race for Nazi Germany. Because the goal is presented as supreme, it justifies any means, including the suffering of millions. Ideology therefore explains both what these regimes did inside their borders and why they looked for war outside them.",
        "example": "Stalin, 7 January 1933: he presented the Five-Year Plan as the way to “the abolition of classes in the U.S.S.R.”, while famine was killing peasants in Ukraine. This shows a supreme goal excusing mass death.",
        "fr_title": "Chaque idéologie fixe un but suprême, et parce que ce but est suprême il justifie tous les moyens, y compris la souffrance de millions de personnes",
        "fr_text": "Chaque régime a son but suprême : une société sans classes pour l'URSS, la grandeur de la nation et de l'État pour l'Italie fasciste, la pureté et la domination de la race pour l'Allemagne nazie. Parce que ce but est présenté comme suprême, il justifie tous les moyens, y compris la souffrance de millions de personnes. L'idéologie explique donc à la fois ce que ces régimes ont fait à l'intérieur de leurs frontières et pourquoi ils ont cherché la guerre au-dehors.",
        "fr_ex": "Staline, 7 janvier 1933 : il présente le plan quinquennal comme la voie vers « l'abolition des classes en URSS », pendant que la famine tue les paysans d'Ukraine. Cela montre un but suprême qui excuse une mort de masse.",
    },
    {
        "title": "These regimes rested on the confidence of the masses as well as on terror, so their support must be explained as well as their violence",
        "text": "Hannah Arendt warns against a black-and-white picture: large masses trusted these regimes, and not everyone felt oppressed. For Arendt, neither Hitler nor Stalin could have kept power through so many crises without that popular confidence. Understanding totalitarianism therefore means explaining support as well as terror. She also shows the other side: their propaganda treats facts as something power can manufacture.",
        "example": "Hannah Arendt, The Origins of Totalitarianism (1951): Hitler's rise “was legal in terms of majority rule”, and both dictators needed “the confidence of the masses”. This shows that consent counted as much as fear.",
        "fr_title": "Ces régimes reposent sur la confiance des masses autant que sur la terreur : il faut expliquer leur soutien autant que leur violence",
        "fr_text": "Hannah Arendt met en garde contre une vision en noir et blanc : de larges masses faisaient confiance à ces régimes, et tout le monde ne se sentait pas opprimé. Pour Arendt, ni Hitler ni Staline n'auraient pu garder le pouvoir à travers tant de crises sans cette confiance populaire. Comprendre le totalitarisme, c'est donc expliquer le soutien autant que la terreur. Elle montre aussi l'autre face : leur propagande traite les faits comme une chose que le pouvoir peut fabriquer.",
        "fr_ex": "Hannah Arendt, Les Origines du totalitarisme (1951) : l'ascension de Hitler « était légale au regard de la règle majoritaire », et les deux dictateurs avaient besoin de « la confiance des masses ». Cela montre que le consentement compte autant que la peur.",
    },
    {
        "title": "Three regimes with opposite ideologies followed one path: born from the overthrow of a democratic framework, they led to war and ended in failure",
        "text": "Three regimes share the same totalitarian ambition but rest on opposite ideologies: the nation for Fascism, the race for Nazism, the class for Stalinism. Their common path can be summed up in three steps: each was born from the overthrow of a democratic framework, all paved the way to the Second World War, and all ended in failure.",
        "example": "Stalin's USSR (1924–1953), Mussolini's Italy (1922–1943), Nazi Germany (1933–1945): class, nation and race as supreme goals. This shows one totalitarian ambition serving opposite ideologies.",
        "fr_title": "Trois régimes aux idéologies opposées suivent un même chemin : nés du renversement d'un cadre démocratique, ils mènent à la guerre et finissent dans l'échec",
        "fr_text": "Trois régimes partagent la même ambition totalitaire mais reposent sur des idéologies opposées : la nation pour le fascisme, la race pour le nazisme, la classe pour le stalinisme. Leur chemin commun se résume en trois temps : chacun naît du renversement d'un cadre démocratique, tous ouvrent la voie à la Seconde Guerre mondiale, et tous finissent dans l'échec.",
        "fr_ex": "L'URSS de Staline (1924-1953), l'Italie de Mussolini (1922-1943), l'Allemagne nazie (1933-1945) : la classe, la nation et la race comme buts suprêmes. Cela montre une même ambition totalitaire au service d'idéologies opposées.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "Intro", IDEES)
