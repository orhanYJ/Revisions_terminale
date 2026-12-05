"""Schéma idée / exemple : H2, partie I.3 « Specific aspects of each regime » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Fascism presented itself as a new revolution, meant to transform civilisation and revive the greatness of Rome",
        "example": "The Fascist calendar: the year 1932 was dated “year XI”, counted from Mussolini's seizure of power in 1922. This shows a regime claiming that history started again with it.",
        "fr_title": "Le fascisme se présente comme une révolution nouvelle, destinée à transformer la civilisation et à faire revivre la grandeur de Rome",
        "fr_ex": "Le calendrier fasciste : l'année 1932 est datée « an XI », comptée depuis la prise du pouvoir de Mussolini en 1922. Cela montre un régime qui prétend que l'histoire recommence avec lui.",
        "text_sub": [("history itself was to start again with fascism.", "history itself was to start again with fascism, and the Fascist calendar counted the years from 1922.")],
        "fr_text_sub": [("l'histoire elle-même doit recommencer avec le fascisme.", "l'histoire elle-même doit recommencer avec le fascisme, et le calendrier fasciste compte les années à partir de 1922.")],
    },
    {
        "title": "Fascism destroyed the parliamentary opposition by violence, then made the dictatorship legal",
        "text": "Once in power, Mussolini still had to face the left. Giacomo Matteotti, a socialist deputy, criticised him openly in Parliament and denounced electoral fraud and violence. He was kidnapped on 10 June 1924; his body was later found. On 3 January 1925 Mussolini claimed responsibility before the Chamber, presenting Matteotti as an enemy of peace. He then introduced the “fascistissime” laws of 1925–26, which turned the country into a totalitarian State. This is the end of the parliamentary monarchy: the king remained, but Parliament no longer counted.",
        "example": "Giacomo Matteotti, a socialist deputy, was kidnapped and killed in June 1924 after denouncing electoral fraud; in January 1925 Mussolini claimed responsibility. This shows murder opening the way to the laws of dictatorship.",
        "fr_title": "Le fascisme détruit l'opposition parlementaire par la violence, puis rend la dictature légale",
        "fr_text": "Une fois au pouvoir, Mussolini doit encore affronter la gauche. Giacomo Matteotti, député socialiste, le critique ouvertement au Parlement et dénonce la fraude et la violence électorales. Il est enlevé le 10 juin 1924 ; son corps est retrouvé plus tard. Le 3 janvier 1925, Mussolini en assume la responsabilité devant la Chambre, en présentant Matteotti comme un ennemi de la paix. Il instaure ensuite les lois « fascistissimes » de 1925-1926, qui font du pays un État totalitaire. C'est la fin de la monarchie parlementaire : le roi demeure, mais le Parlement ne compte plus.",
        "fr_ex": "Giacomo Matteotti, député socialiste, est enlevé et tué en juin 1924 après avoir dénoncé la fraude électorale ; en janvier 1925, Mussolini en assume la responsabilité. Cela montre un meurtre qui ouvre la voie aux lois de la dictature.",
    },
    {
        "title": "The word “totalitarian” was first a fascist boast, before historians turned it into an accusation",
        "example": "The Doctrine of Fascism (1932), by Mussolini and Giovanni Gentile: “everything is in the State”, and “in this sense Fascism is totalitarian”. This shows the word claimed with pride.",
        "fr_title": "Le mot « totalitaire » est d'abord une fierté fasciste, avant que les historiens n'en fassent une accusation",
        "fr_ex": "La Doctrine du fascisme (1932), de Mussolini et Giovanni Gentile : « tout est dans l'État », et « en ce sens le fascisme est totalitaire ». Cela montre un mot revendiqué avec fierté.",
    },
    {
        "title": "Fascism divides humanity into nations, not classes: inside the nation, class struggle is banned",
        "example": "The Doctrine of Fascism (1932) rejects socialism, which “confines the movement of history within the class struggle”. This shows fascism as the mirror image of Marxism.",
        "fr_title": "Le fascisme divise l'humanité en nations, non en classes : à l'intérieur de la nation, la lutte des classes est interdite",
        "fr_ex": "La Doctrine du fascisme (1932) rejette le socialisme, qui « enferme le mouvement de l'histoire dans la lutte des classes ». Cela montre le fascisme comme l'image inversée du marxisme.",
    },
    {
        "title": "Fascism puts the State above the individual: it rejects parliamentarism, liberalism and human rights, and exalts the nation and war",
        "example": "The Doctrine of Fascism (1932): “Liberalism denied the State in the interests of the particular individual”, whereas Fascism makes the State the true reality of the individual. This shows the liberal order turned upside down.",
        "fr_title": "Le fascisme place l'État au-dessus de l'individu : il rejette le parlementarisme, le libéralisme et les droits de l'homme, et exalte la nation et la guerre",
        "fr_ex": "La Doctrine du fascisme (1932) : « le libéralisme niait l'État dans l'intérêt de l'individu particulier », alors que le fascisme fait de l'État la vraie réalité de l'individu. Cela montre l'ordre libéral renversé.",
    },
    {
        "title": "Fascist terror was less murderous than Nazi terror, and its power met limits: the Church and the king",
        "example": "The Lateran Accords, 1929: unable to take control of the Church, Mussolini signed a concordat with the Pope. This shows a totalitarian ambition without total control.\nAlso: opponents were exiled to islands such as Lipari.",
        "fr_title": "La terreur fasciste est moins meurtrière que la terreur nazie, et son pouvoir rencontre des limites : l'Église et le roi",
        "fr_ex": "Les accords du Latran, 1929 : incapable de prendre le contrôle de l'Église, Mussolini signe un concordat avec le pape. Cela montre une ambition totalitaire sans contrôle total.\nAussi : les opposants sont relégués sur des îles comme Lipari.",
        "text_sub": [("its aim was to silence opponents, not to kill them all.", "its aim was to silence opponents, not to kill them all: they were usually sent into internal exile on islands such as Lipari rather than executed.")],
        "fr_text_sub": [("son but est de faire taire les opposants, non de tous les tuer.", "son but est de faire taire les opposants, non de tous les tuer : ils sont le plus souvent relégués sur des îles comme Lipari plutôt qu'exécutés.")],
    },
    {
        "title": "Italian Fascism was not founded on racism: the racist turn came late, with the alliance with Hitler, and was no less real for its victims",
        "example": "Italy, 1938: anti-Semitic laws, and from August the magazine La Difesa della Razza; specialists of “race” came into schools. This shows a racism adopted late but applied to the whole nation.\nAlso: Benigni's Life is Beautiful (1997) mocks it.",
        "fr_title": "Le fascisme italien n'est pas fondé sur le racisme : le tournant raciste vient tard, avec l'alliance hitlérienne, et n'en est pas moins réel pour ses victimes",
        "fr_ex": "Italie, 1938 : lois antisémites, et à partir d'août la revue La Difesa della Razza ; des spécialistes de la « race » viennent dans les écoles. Cela montre un racisme adopté tard mais imposé à toute la nation.\nAussi : La vie est belle de Benigni (1997) le tourne en dérision.",
    },
    {
        "title": "Stalinism made class struggle the engine of history: the country had to industrialise and the last capitalist elements had to go",
        "example": "Stalin, January 1933: the Five-Year Plan had to turn a country of “backward, and in part medieval, technology” into one independent of world capitalism. This shows industrialisation conceived as a class war.",
        "fr_title": "Le stalinisme fait de la lutte des classes le moteur de l'histoire : le pays doit s'industrialiser et les derniers éléments capitalistes doivent disparaître",
        "fr_ex": "Staline, janvier 1933 : le plan quinquennal devait faire d'un pays à la technique « arriérée, en partie médiévale » un pays indépendant du capitalisme mondial. Cela montre une industrialisation conçue comme une guerre de classes.",
    },
    {
        "title": "Forced collectivisation merged small farms into large collective ones, to close any road back to capitalism in the countryside",
        "example": "The USSR: collectivised peasant households rose from 7% in 1928 to 57% in 1930 and 90% in 1936. This shows the countryside transformed from above in a few years.",
        "fr_title": "La collectivisation forcée fond les petites exploitations dans de grandes fermes collectives, pour fermer toute voie de retour au capitalisme dans les campagnes",
        "fr_ex": "L'URSS : les foyers paysans collectivisés passent de 7 % en 1928 à 57 % en 1930 et 90 % en 1936. Cela montre des campagnes transformées d'en haut en quelques années.",
    },
    {
        "title": "The kulak label turned any peasant who resisted collectivisation into a class enemy",
        "example": "Ukraine, 1932: peasants who hid grain were accused of “kulak sabotage”, whatever the size of their land. This shows a class label used against all resistance.\nAlso: banners of 1929 called for their “liquidation as a class”.",
        "fr_title": "L'étiquette de koulak fait de tout paysan qui résiste à la collectivisation un ennemi de classe",
        "fr_ex": "Ukraine, 1932 : les paysans qui cachent du grain sont accusés de « sabotage koulak », quelle que soit la taille de leur terre. Cela montre une étiquette de classe utilisée contre toute résistance.\nAussi : en 1929, des banderoles appellent à leur « liquidation en tant que classe ».",
    },
    {
        "title": "Requisitions imposed whatever the harvest turned collectivisation into a man-made famine",
        "example": "The Holodomor, Ukraine, 1932–33: “rebellious” villages were cut off from all supplies, including food, and about four million people died. This shows a famine produced by political choice.",
        "fr_title": "Des réquisitions imposées quelle que soit la récolte transforment la collectivisation en famine provoquée",
        "fr_ex": "L'Holodomor, Ukraine, 1932-1933 : les villages « rebelles » sont privés de tout approvisionnement, nourriture comprise, et environ quatre millions de personnes meurent. Cela montre une famine produite par un choix politique.",
        "text_sub": [("The result was a man-made famine, the Holodomor.", "In September 1932 only 32% of the monthly grain target was reached in Ukraine, and by 25 October only 22%; the “rebellious” villages were “placed on the blackboard”. The result was a man-made famine, the Holodomor, which killed about four million people in Ukraine.")],
        "fr_text_sub": [("Il en résulte une famine provoquée, l'Holodomor.", "En septembre 1932, seuls 32 % de l'objectif mensuel de collecte sont atteints en Ukraine, et 22 % au 25 octobre ; les villages « rebelles » sont « inscrits au tableau noir ». Il en résulte une famine provoquée, l'Holodomor, qui fait environ quatre millions de morts en Ukraine.")],
    },
    {
        "title": "Collectivisation also ruined Soviet agriculture: peasants deprived of their land had no reason to produce",
        "example": "Novosibirsk, April 1932: kolkhoz cows gave 1 to 3 litres of milk a day instead of the normal 5 to 7, and “people are starving”. This shows the economic failure of collectivisation.",
        "fr_title": "La collectivisation ruine aussi l'agriculture soviétique : privés de leur terre, les paysans n'ont plus de raison de produire",
        "fr_ex": "Novossibirsk, avril 1932 : les vaches des kolkhozes donnent 1 à 3 litres de lait par jour au lieu des 5 à 7 normaux, et « les gens meurent de faim ». Cela montre l'échec économique de la collectivisation.",
    },
    {
        "title": "Nazism saw history as a permanent war between ranked races, in which purity and conquest decided survival",
        "example": "Germany, 1935: a non-Jewish woman and a Jewish man, surrounded by SA men, were forced to wear placards denouncing their relationship. This shows the ban on relations between “races” enforced in public.",
        "fr_title": "Le nazisme voit l'histoire comme une guerre permanente entre races hiérarchisées, où la pureté et la conquête décident de la survie",
        "fr_ex": "Allemagne, 1935 : une femme non juive et un homme juif, entourés de SA, sont contraints de porter des pancartes dénonçant leur relation. Cela montre l'interdiction des relations entre « races » imposée en public.",
    },
    {
        "title": "Nazi propaganda described the Jews in biological terms, and a people called a disease can be eliminated as “hygiene”",
        "example": "Elvira Bauer's children's book of 1936 already announced in its title: “For all the Jews must leave”. This shows words preparing deeds.",
        "fr_title": "La propagande nazie décrit les Juifs en termes biologiques, et un peuple présenté comme une maladie peut être éliminé au nom de l'« hygiène »",
        "fr_ex": "Le livre pour enfants d'Elvira Bauer, en 1936, l'annonce déjà dans son titre : « Car tous les Juifs doivent partir ». Cela montre des mots qui préparent les actes.",
    },
    {
        "title": "Nazi racism also struck Germans judged “unfit”, the disabled and the sick",
        "example": "The T4 “euthanasia” programme, launched in 1939: about 70,000 disabled Germans murdered by 1941, mostly in gas chambers. This shows Nazi racism turning against Germans themselves.",
        "fr_title": "Le racisme nazi frappe aussi les Allemands jugés « inaptes », les handicapés et les malades",
        "fr_ex": "Le programme d'« euthanasie » T4, lancé en 1939 : environ 70 000 Allemands handicapés assassinés jusqu'en 1941, surtout dans des chambres à gaz. Cela montre le racisme nazi qui se retourne contre des Allemands.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "I.3", IDEES)
