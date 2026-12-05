"""Schéma idée / exemple : H2, partie III.1 « Hegemonic ambitions of totalitarian regimes » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "War was not an accident of totalitarian policy but one of its core values",
        "text": "Recourse to war was fundamental to these regimes' beliefs and to their hegemonic ambitions, and the reason lies in the ideologies themselves: fascism glorified war as the supreme test of a people, Nazism made the conquest of living space a condition of the race's survival, and Japanese militarism presented expansion as a mission. Aggression abroad was the logical extension of the regimes built at home.",
        "example": "Vienna, 14 March 1938: Hitler entered the city after the Anschluss, carrying out abroad the programme announced in Mein Kampf. This shows aggression extending the regime built at home.",
        "fr_title": "La guerre n'est pas un accident de la politique totalitaire mais l'une de ses valeurs centrales",
        "fr_text": "Le recours à la guerre est fondamental pour les croyances de ces régimes et pour leurs ambitions hégémoniques, et la raison en est dans les idéologies elles-mêmes : le fascisme glorifie la guerre comme épreuve suprême d'un peuple, le nazisme fait de la conquête d'un espace vital une condition de survie de la race, et le militarisme japonais présente l'expansion comme une mission. L'agression à l'extérieur prolonge logiquement les régimes bâtis à l'intérieur.",
        "fr_ex": "Vienne, 14 mars 1938 : Hitler entre dans la ville après l'Anschluss, accomplissant à l'extérieur le programme annoncé dans Mein Kampf. Cela montre l'agression qui prolonge le régime bâti à l'intérieur.",
    },
    {
        "title": "Mussolini used Rome's past to justify a new empire: an ideological justification, then an invasion",
        "example": "Ethiopia, October 1935: Italy invaded one of the two independent states left in Africa, and its troops entered Addis Ababa in May 1936. This shows the Roman dream turned into conquest.\nAlso: Mussolini funded the film Scipione l'africano (1937).",
        "fr_title": "Mussolini se sert du passé de Rome pour justifier un nouvel empire : une justification idéologique, puis une invasion",
        "fr_ex": "Éthiopie, octobre 1935 : l'Italie envahit l'un des deux États indépendants restant en Afrique, et ses troupes entrent à Addis-Abeba en mai 1936. Cela montre le rêve romain transformé en conquête.\nAussi : Mussolini finance le film Scipione l'africano (1937).",
    },
    {
        "title": "Italy's conquest exposed both its real weakness as a power and the powerlessness of the League",
        "example": "The League debated an oil embargo against Italy from November 1935 to May 1936, exactly the time Italy needed to conquer Ethiopia, and never adopted it. This shows a League playing for time.",
        "fr_title": "La conquête italienne révèle à la fois la faiblesse réelle de l'Italie et l'impuissance de la SDN",
        "fr_ex": "La SDN débat d'un embargo pétrolier contre l'Italie de novembre 1935 à mai 1936, exactement le temps qu'il faut à l'Italie pour conquérir l'Éthiopie, sans jamais l'adopter. Cela montre une SDN qui gagne du temps.",
    },
    {
        "title": "Lebensraum (key term): the theory that a nation needs its own territory and resources to survive",
        "example": "Friedrich Ratzel, 1901: nations had to be self-sufficient in territory and resources. This shows a geographical theory that the Nazis turned into a programme of conquest.\nAlso: in 1919 Himmler dreamed of fighting his battles in the east.",
        "fr_title": "Lebensraum (key term) : la théorie selon laquelle une nation a besoin de son propre territoire et de ses propres ressources pour survivre",
        "fr_ex": "Friedrich Ratzel, 1901 : les nations doivent être autosuffisantes en territoire et en ressources. Cela montre une théorie géographique que les nazis transforment en programme de conquête.\nAussi : en 1919, Himmler rêve de livrer ses batailles à l'Est.",
        "text_sub": [("The Nazis turned a geographical theory into a programme of conquest.", "Ratzel formulated the idea in 1901. The Nazis turned a geographical theory into a programme of conquest: as early as 1919 Heinrich Himmler, the future head of the SS, wrote in his diary that he would some day “live my life in the east and fight my battles as a German far from beautiful Germany”.")],
        "fr_text_sub": [("Les nazis transforment une théorie géographique en programme de conquête.", "Ratzel formule l'idée en 1901. Les nazis transforment une théorie géographique en programme de conquête : dès 1919, Heinrich Himmler, futur chef de la SS, écrit dans son journal qu'il vivra un jour « ma vie à l'Est et livrerai mes batailles en Allemand loin de la belle Allemagne ».")],
    },
    {
        "title": "Hitler turned living space into a plan: conquer the East and enslave the Slavs",
        "example": "Mein Kampf, volume 2 (1926), chapter “Eastern Policy”: “acquiring the necessary soil for our German people”. This shows conquest announced as state policy years in advance.\nAlso: the old nationalist motto Drang nach Osten, “drive to the East”.",
        "fr_title": "Hitler fait de l'espace vital un plan : conquérir l'Est et asservir les Slaves",
        "fr_ex": "Mein Kampf, tome 2 (1926), chapitre « Politique à l'Est » : « l'acquisition du sol nécessaire à notre peuple allemand ». Cela montre une conquête annoncée comme politique d'État des années à l'avance.\nAussi : la vieille devise nationaliste Drang nach Osten, la « poussée vers l'Est ».",
    },
    {
        "title": "Japanese imperialism had an economic motive: autarky, in a world that was closing its markets",
        "example": "Manchuria, from 1931: Japan occupied it for its rich grain fields and its reserves of raw minerals. This shows conquest presented as the answer to the crisis.",
        "fr_title": "L'impérialisme japonais a un motif économique : l'autarcie, dans un monde qui ferme ses marchés",
        "fr_ex": "La Mandchourie, à partir de 1931 : le Japon l'occupe pour ses riches terres à grains et ses réserves de minerais. Cela montre la conquête présentée comme la réponse à la crise.",
    },
    {
        "title": "Japanese imperialism also had a racial motive: a “superior race” destined to lead Asia, and resentful of the West",
        "example": "Paris, April 1919: the Western powers rejected the racial equality clause proposed by Japan. This shows the resentment behind Japan's claim to lead Asia.",
        "fr_title": "L'impérialisme japonais a aussi un motif racial : une « race supérieure » destinée à guider l'Asie, et pleine de ressentiment envers l'Occident",
        "fr_ex": "Paris, avril 1919 : les puissances occidentales rejettent la clause d'égalité raciale proposée par le Japon. Cela montre le ressentiment derrière la prétention japonaise à guider l'Asie.",
        "text_sub": [("Japan felt despised by the Western powers.", "Japan felt despised by the Western powers: in 1919 they rejected the racial equality clause it proposed, although it received Germany's Pacific islands as League mandates in 1920.")],
        "fr_text_sub": [("le Japon se sent méprisé par les puissances occidentales.", "le Japon se sent méprisé par les puissances occidentales : en 1919, elles rejettent la clause d'égalité raciale qu'il propose, même s'il reçoit les îles allemandes du Pacifique en mandats de la SDN en 1920.")],
    },
    {
        "title": "Japanese aggression grew because nobody stopped it",
        "example": "Manchuria, 1931–33: after the staged Mukden incident, the League sent the Lytton Commission and Japan simply left the League; in 1937 it attacked the rest of China. This shows impunity encouraging escalation.",
        "fr_title": "L'agression japonaise s'amplifie parce que personne ne l'arrête",
        "fr_ex": "Mandchourie, 1931-1933 : après l'incident de Moukden mis en scène, la SDN envoie la commission Lytton et le Japon quitte simplement la SDN ; en 1937, il attaque le reste de la Chine. Cela montre l'impunité qui encourage l'escalade.",
    },
    {
        "title": "The war in China announced the features of the world war: a racist ideology, extreme violence, and civilians as targets",
        "text": "The Rape of Nanjing, in December 1937 and January 1938, concentrates what the world war would become: a violent and racist ideology, expansionism and militarism, a sharp increase in the level of violence, and the inclusion of civilians among the military objectives. It is one reason why historians date the beginning of the war to 1937 rather than 1939. In December 1937 a Japanese newspaper reported a “contest to kill 100 people using a sword” between two second lieutenants. Estimates of the number of Chinese civilians and prisoners killed range from about 200,000 (the Tokyo war crimes tribunal) to 300,000 (the figure retained by China), a debate still politically sensitive between the two countries.",
        "example": "Nanjing, December 1937 to January 1938: between about 200,000 and 300,000 Chinese civilians and prisoners were killed. This shows civilians made targets, as they would be in the world war.",
        "fr_title": "La guerre en Chine annonce les traits de la guerre mondiale : une idéologie raciste, une violence extrême, des civils pris pour cibles",
        "fr_text": "Le sac de Nankin, en décembre 1937 et janvier 1938, concentre ce que deviendra la guerre mondiale : une idéologie violente et raciste, l'expansionnisme et le militarisme, une forte hausse du niveau de violence, et l'inclusion des civils parmi les objectifs militaires. C'est l'une des raisons pour lesquelles des historiens font commencer la guerre en 1937 plutôt qu'en 1939. En décembre 1937, un journal japonais rapporte un « concours pour tuer 100 personnes au sabre » entre deux sous-lieutenants. Les estimations du nombre de civils et de prisonniers chinois tués vont d'environ 200 000 (le tribunal de Tokyo sur les crimes de guerre) à 300 000 (le chiffre retenu par la Chine), un débat toujours politiquement sensible entre les deux pays.",
        "fr_ex": "Nankin, décembre 1937 à janvier 1938 : entre 200 000 et 300 000 civils et prisonniers chinois environ sont tués. Cela montre des civils pris pour cibles, comme ils le seront dans la guerre mondiale.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "III.1", IDEES)
