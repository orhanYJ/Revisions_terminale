"""Schéma idée / exemple : H2, partie II.2 « Total control over society and the creation of a New Man » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Totalitarianism does not want obedient subjects: it wants to produce a new kind of human being",
        "example": "Germany, 1933: a sterilisation law served the Nazi model of the New Man, a “purified” race. This shows the state reshaping human beings to fit an ideology.",
        "fr_title": "Le totalitarisme ne veut pas des sujets obéissants : il veut produire un être humain d'un genre nouveau",
        "fr_ex": "Allemagne, 1933 : une loi de stérilisation sert le modèle nazi de l'homme nouveau, une race « purifiée ». Cela montre un État qui refaçonne les êtres humains selon une idéologie.",
        "text_sub": [("Private life has no protected space left.", "Private life has no protected space left. Each regime had its own model: a purified race, the Volk, for the Nazis, which led to the sterilisation law of 1933; a worker for the Soviets; a strong and cultured servant of the Party for the Fascists.")],
        "fr_text_sub": [("Il ne reste plus d'espace protégé pour la vie privée.", "Il ne reste plus d'espace protégé pour la vie privée. Chaque régime a son modèle : une race purifiée, le Volk, pour les nazis, ce qui mène à la loi de stérilisation de 1933 ; un travailleur pour les Soviétiques ; un serviteur du Parti, fort et cultivé, pour les fascistes.")],
    },
    {
        "title": "Youth came first, because children can be shaped before they can judge",
        "example": "The Hitler Youth, made compulsory by the law of 1936, counted about 8 million members by 1939. This shows a regime taking the next generation from family and church.\nAlso: the Italian Balilla (1926), the Soviet Komsomol (1918).",
        "fr_title": "La jeunesse passe en premier, parce que les enfants peuvent être façonnés avant de pouvoir juger",
        "fr_ex": "Les Jeunesses hitlériennes, rendues obligatoires par la loi de 1936, comptent environ 8 millions de membres en 1939. Cela montre un régime qui prend la génération suivante à la famille et à l'Église.\nAussi : les Balilla italiens (1926), le Komsomol soviétique (1918).",
        "text_sub": [("before any capacity to question it.", "before any capacity to question it. Mussolini boasted: “I take men in the cradle and I do not return them to the pope until after their death.” Hitler described the chain himself in 1938: children enter at ten, four years in the Young Folk, four in the Hitler Youth, then Labour Service, and “the Wehrmacht will take care of” whatever class consciousness is left.")],
        "fr_text_sub": [("avant toute capacité de la mettre en doute.", "avant toute capacité de la mettre en doute. Mussolini s'en vante : « Je prends les hommes au berceau et je ne les rends au pape qu'après leur mort. » Hitler décrit lui-même la chaîne en 1938 : les enfants entrent à dix ans, quatre ans dans le Jungvolk, quatre dans la Hitlerjugend, puis le Service du travail, et « la Wehrmacht s'occupera » de ce qui reste de conscience de classe.")],
    },
    {
        "title": "School taught the ideology as if it were science, so that children learned to see the enemy before meeting one",
        "example": "Germany: racial instruction became compulsory in schools in September 1933, and the children's book Der Giftpilz (1938) taught them to recognise a “Jewish nose”. This shows prejudice taught as knowledge.",
        "fr_title": "L'école enseigne l'idéologie comme une science, si bien que les enfants apprennent à voir l'ennemi avant d'en rencontrer un",
        "fr_ex": "Allemagne : l'instruction raciale devient obligatoire dans les écoles en septembre 1933, et le livre pour enfants Der Giftpilz (1938) leur apprend à reconnaître un « nez juif ». Cela montre le préjugé enseigné comme un savoir.",
    },
    {
        "title": "The law itself sorted human beings into categories, and made citizenship a matter of descent",
        "example": "The Nuremberg laws, 15 September 1935: marriage and sexual relations between Jews and “persons of German blood” were forbidden, and three or four Jewish grandparents meant no Reich citizenship. This shows ideology turned into law.",
        "fr_title": "La loi elle-même classe les êtres humains en catégories, et fait de la citoyenneté une affaire d'ascendance",
        "fr_ex": "Les lois de Nuremberg, 15 septembre 1935 : mariage et relations sexuelles entre Juifs et « personnes de sang allemand » sont interdits, et trois ou quatre grands-parents juifs privent de la citoyenneté du Reich. Cela montre l'idéologie devenue loi.",
        "text_sub": [("the administration produced the tables needed to apply it.", "the administration produced the tables needed to apply it, classifying people by the number of their Jewish grandparents: German-blooded, Mischling of the second degree (one Jewish grandparent, 1/4), Mischling of the first degree (two, 1/2), or Jew (three or four), the last category being refused Reich citizenship.")],
        "fr_text_sub": [("l'administration produit les tableaux nécessaires pour l'appliquer.", "l'administration produit les tableaux nécessaires pour l'appliquer, qui classent les personnes selon le nombre de leurs grands-parents juifs : « de sang allemand », Mischling du second degré (un grand-parent juif, 1/4), Mischling du premier degré (deux, 1/2), ou Juif (trois ou quatre), cette dernière catégorie se voyant refuser la citoyenneté du Reich.")],
    },
    {
        "title": "Work, leisure and the economy were absorbed too, so that no organisation stood between the individual and the party",
        "example": "Alexei Stakhanov, 1935: a miner presented as having cut fourteen times his quota in one shift, the model for competitions imposed in every factory. This shows work turned into a test of loyalty.",
        "fr_title": "Le travail, les loisirs et l'économie sont absorbés eux aussi, pour qu'aucune organisation ne s'interpose entre l'individu et le parti",
        "fr_ex": "Alexeï Stakhanov, 1935 : un mineur présenté comme ayant extrait quatorze fois son quota en une seule poste, modèle des compétitions imposées dans chaque usine. Cela montre le travail transformé en épreuve de loyauté.",
    },
    {
        "title": "The method was the same in the three regimes, but the New Man served three different supreme goals: race, class, nation",
        "text": "The three youth organisations can be compared. The method is the same (taking children early, uniforms, camps, ideology) but the ideal differs. The Nazis wanted strong, obedient, educated and “Aryan” children in the service of the Volk, on the basis of social Darwinism: the stronger races survive. The Soviet New Man was a well-educated worker who had studied Marx and Lenin. The Fascist New Man was ready to fight, calm and cold-blooded, nourished on Latin and Plutarch as the heir of Rome.",
        "example": "The Hitler Youth served the “Aryan” Volk, the Komsomol trained “fighters for the interest of the working classes”, and the Balilla put rifles on boys' shoulders. This shows one method serving three ideals.",
        "fr_title": "La méthode est la même dans les trois régimes, mais l'homme nouveau sert trois buts suprêmes différents : la race, la classe, la nation",
        "fr_text": "Les trois organisations de jeunesse peuvent être comparées. La méthode est la même (prendre les enfants tôt, l'uniforme, les camps, l'idéologie) mais l'idéal diffère. Les nazis veulent des enfants forts, obéissants, éduqués et « aryens » au service du Volk, au nom du darwinisme social : les races les plus fortes survivent. L'homme nouveau soviétique est un ouvrier instruit qui a étudié Marx et Lénine. L'homme nouveau fasciste est prêt à combattre, calme et de sang-froid, nourri de latin et de Plutarque comme héritier de Rome.",
        "fr_ex": "Les Jeunesses hitlériennes servent le Volk « aryen », le Komsomol forme « des combattants pour les intérêts des classes laborieuses », et les Balilla mettent le fusil à l'épaule des garçons. Cela montre une même méthode au service de trois idéaux.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "II.2", IDEES)
