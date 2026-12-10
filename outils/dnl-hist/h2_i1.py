"""Schéma idée / exemple : H2, partie I.1 « The legacy of WW1 » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The First World War brutalised European societies: it made violence ordinary, and the totalitarian regimes took their style from the trenches",
        "example": "George Mosse, Fallen Soldiers: four years of mass killing accustomed soldiers to violence, which they carried into politics after 1918. This shows the war as the “matrix of totalitarianism”.\nAlso: Hitler himself was a front-line soldier.",
        "fr_title": "La Première Guerre mondiale brutalise les sociétés européennes : elle banalise la violence, et les régimes totalitaires prennent leur style dans les tranchées",
        "fr_ex": "George Mosse, Fallen Soldiers : quatre ans de tuerie de masse habituent les soldats à la violence, qu'ils rapportent dans la politique après 1918. Cela montre la guerre comme « matrice du totalitarisme ».\nAussi : Hitler lui-même a été soldat au front.",
    },
    {
        "title": "In Russia the war brought down the Tsar, and the Bolsheviks seized power by force and kept it by civil war",
        "text": "In February 1917 a revolution forced the Tsar to abdicate. In October the Bolsheviks led by Lenin and Trotsky carried out what is often called a communist coup, supported by the soviets, the workers' councils in factories and the countryside. They signed peace with Germany, then won a civil war against the Whites with the Red Army, until 1922, the year the USSR was created. Their Marxism meant the end of private property, and it frightened Europe: its impact was the Red Scare.",
        "example": "October 1917: the Bolsheviks of Lenin and Trotsky seized power; their Red Army then won the civil war against the Whites by 1922. This shows a regime born from force, whose Marxism frightened Europe.",
        "fr_title": "En Russie, la guerre fait tomber le tsar, et les bolcheviks prennent le pouvoir par la force et le gardent par la guerre civile",
        "fr_text": "En février 1917, une révolution contraint le tsar à abdiquer. En octobre, les bolcheviks menés par Lénine et Trotski réalisent ce qu'on appelle souvent un coup d'État communiste, appuyé par les soviets, les conseils d'ouvriers des usines et des campagnes. Ils signent la paix avec l'Allemagne, puis gagnent une guerre civile contre les Blancs avec l'Armée rouge, jusqu'en 1922, année de la création de l'URSS. Leur marxisme signifie la fin de la propriété privée, et il effraie l'Europe : c'est la peur rouge (Red Scare).",
        "fr_ex": "Octobre 1917 : les bolcheviks de Lénine et Trotski prennent le pouvoir ; leur Armée rouge gagne ensuite la guerre civile contre les Blancs en 1922. Cela montre un régime né de la force, dont le marxisme effraie l'Europe.",
    },
    {
        "title": "In Italy the feeling of a stolen victory fed an aggressive nationalism, in a country shaken by turmoil, inflation and mass unemployment",
        "example": "Fiume, September 1919: the poet Gabriele D'Annunzio seized the city with nationalist volunteers and held it until December 1920. This shows nationalist violence in action, with rituals that Mussolini would borrow.",
        "fr_title": "En Italie, le sentiment d'une victoire volée nourrit un nationalisme agressif, dans un pays secoué par les troubles, l'inflation et le chômage de masse",
        "fr_ex": "Fiume, septembre 1919 : le poète Gabriele D'Annunzio s'empare de la ville avec des volontaires nationalistes et la tient jusqu'en décembre 1920. Cela montre la violence nationaliste à l'œuvre, avec des rituels que Mussolini reprendra.",
    },
    {
        "title": "In Italy the fear of a communist revolution was real, and fascism grew as the armed wing of the frightened propertied classes",
        "example": "Turin, 1920: workers occupied the factories and ran them themselves, while landowners paid Mussolini's Blackshirts to take back the land seized by peasants. This shows fascism growing out of the property owners' fear.",
        "fr_title": "En Italie, la peur d'une révolution communiste est réelle, et le fascisme grandit comme le bras armé des possédants apeurés",
        "fr_ex": "Turin, 1920 : les ouvriers occupent les usines et les font tourner eux-mêmes, pendant que les propriétaires terriens paient les Chemises noires de Mussolini pour reprendre les terres saisies par les paysans. Cela montre un fascisme qui naît de la peur des possédants.",
        "text_sub": [("went on strike or took over the factories.", "went on strike or took over the factories; in Turin in 1920 workers occupied and ran the factories themselves, as an attempt to build a socialist society.")],
        "fr_text_sub": [("font grève ou prennent le contrôle des usines.", "font grève ou prennent le contrôle des usines ; à Turin en 1920, les ouvriers occupent et font tourner eux-mêmes les usines pour tenter de bâtir une société socialiste.")],
    },
    {
        "title": "In Germany defeat ended the Empire, and the Republic was born in civil violence, tied from its first weeks to defeat and bloodshed",
        "example": "The Spartacist uprising, January 1919: a communist revolt on the Russian model failed, and Luxemburg and Liebknecht were murdered by Freikorps soldiers on 15 January. This shows a republic born in bloodshed on both sides.",
        "fr_title": "En Allemagne, la défaite met fin à l'Empire, et la République naît dans la violence civile, liée dès ses premières semaines à la défaite et au sang versé",
        "fr_ex": "Le soulèvement spartakiste, janvier 1919 : une révolte communiste sur le modèle russe échoue, et Luxemburg et Liebknecht sont assassinés par des soldats des corps francs le 15 janvier. Cela montre une république née dans le sang versé des deux côtés.",
        "text_sub": [("attempted a revolution on the Russian model and failed.", "attempted a revolution on the Russian model and failed; Luxemburg and Liebknecht were murdered by Freikorps soldiers on 15 January 1919.")],
        "fr_text_sub": [("tente une révolution sur le modèle russe et échoue.", "tente une révolution sur le modèle russe et échoue ; Luxemburg et Liebknecht sont assassinés par des soldats des corps francs le 15 janvier 1919.")],
    },
    {
        "title": "In Germany a peace felt as a dictate humiliated the nation, and the myth of betrayal turned defeat into a grievance",
        "example": "The stab-in-the-back myth, from 1919: the army had not been beaten at the front but betrayed at home, by democrats, socialists, pacifists or Jews. This shows the far right receiving its enemies ready-made.",
        "fr_title": "En Allemagne, une paix vécue comme un diktat humilie la nation, et le mythe de la trahison transforme la défaite en grief",
        "fr_ex": "Le mythe du coup de poignard dans le dos, dès 1919 : l'armée n'aurait pas été battue au front mais trahie à l'arrière, par les démocrates, les socialistes, les pacifistes ou les Juifs. Cela montre l'extrême droite qui reçoit ses ennemis tout désignés.",
    },
    {
        "title": "Hitler failed to take power by force and turned to the institutions, and the economic crisis then gave his party the mass audience it lacked",
        "example": "Munich, November 1923: Hitler's coup failed; in prison he wrote Mein Kampf (1924), setting out his racist views. This shows a leader learning that power had to be won through the institutions.",
        "fr_title": "Hitler échoue à prendre le pouvoir par la force et se tourne vers les institutions, puis la crise économique donne à son parti l'audience de masse qui lui manquait",
        "fr_ex": "Munich, novembre 1923 : le putsch de Hitler échoue ; en prison, il rédige Mein Kampf (1924), où il expose ses idées racistes. Cela montre un chef qui apprend que le pouvoir se conquiert par les institutions.",
        "text_sub": [("the extreme economic crisis studied in chapter 1 gave", "the extreme economic crisis gave")],
        "fr_text_sub": [("la crise économique extrême étudiée au chapitre 1 donne", "la crise économique extrême donne")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "I.1", IDEES)
