"""Schéma idée / exemple : H2, partie II.1 « Cult of personality and cult of the party » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The leader is built as an ideal man, the Guide, in whom the nation is supposed to recognise itself",
        "example": "The titles: Mussolini “il Duce”, Hitler “der Führer”, Stalin “the little father of the peoples”, and a city renamed Stalingrad in 1925. This shows a leader identified with the country itself.",
        "fr_title": "Le chef est construit comme un homme idéal, le Guide, dans lequel la nation est censée se reconnaître",
        "fr_ex": "Les titres : Mussolini « il Duce », Hitler « der Führer », Staline « le petit père des peuples », et une ville rebaptisée Stalingrad en 1925. Cela montre un chef identifié au pays lui-même.",
    },
    {
        "title": "Mass rallies and rituals create an emotional bond between the people and the leader",
        "example": "The Nuremberg rally of 1934, filmed by Leni Riefenstahl in Triumph of the Will: a disciplined crowd, held for three to four hours by Hitler's speeches. This shows obedience produced by emotion.",
        "fr_title": "Rassemblements de masse et rituels créent un lien émotionnel entre le peuple et le chef",
        "fr_ex": "Le congrès de Nuremberg de 1934, filmé par Leni Riefenstahl dans Le Triomphe de la volonté : une foule disciplinée, tenue trois à quatre heures par les discours de Hitler. Cela montre une obéissance produite par l'émotion.",
        "text_sub": [("a greeting, a gesture, a sentence learned by heart.", "a greeting, a gesture, a sentence learned by heart. In Germany the official greeting became “Heil Hitler” with the Nazi salute; in Italy the mottos held that “il Duce ha sempre ragione” (Mussolini is always right) and “Credere, obbedire, combattere” (believe, obey, fight).")],
        "fr_text_sub": [("un salut, un geste, une phrase apprise par cœur.", "un salut, un geste, une phrase apprise par cœur. En Allemagne, le salut officiel devient « Heil Hitler » avec le salut nazi ; en Italie, les devises proclament « il Duce ha sempre ragione » (Mussolini a toujours raison) et « Credere, obbedire, combattere » (croire, obéir, combattre).")],
    },
    {
        "title": "The media and the arts are harnessed, so that propaganda reaches people even at home",
        "example": "The Volksempfänger, a cheap “people's radio”: “Germany listens to the Führer thanks to the people's radio”. This shows a technology made affordable to carry the leader's voice into every home.",
        "fr_title": "Les médias et les arts sont mobilisés, pour que la propagande atteigne chacun jusque chez lui",
        "fr_ex": "Le Volksempfänger, une « radio du peuple » bon marché : « l'Allemagne écoute le Führer grâce à la radio du peuple ». Cela montre une technique rendue abordable pour porter la voix du chef dans chaque foyer.",
        "text_sub": [("as if it already existed.", "as if it already existed. In Germany the whole machine was run by Joseph Goebbels, with the photographs of Heinrich Hoffmann, Hitler's personal photographer, and the films of Leni Riefenstahl; at the 1937 Paris World Fair the Soviet pavilion, crowned by Mukhina's Worker and Kolkhoz Woman, faced the German pavilion directly.")],
        "fr_text_sub": [("comme si elle existait déjà.", "comme si elle existait déjà. En Allemagne, toute la machine est dirigée par Joseph Goebbels, avec les photographies de Heinrich Hoffmann, photographe personnel de Hitler, et les films de Leni Riefenstahl ; à l'Exposition de Paris de 1937, le pavillon soviétique, couronné par L'Ouvrier et la Kolkhozienne de Moukhina, fait face directement au pavillon allemand.")],
    },
    {
        "title": "Censorship removes every criticism, and even rewrites the past",
        "example": "Nikolai Yezhov, head of the NKVD: after his execution in 1940 he was erased from a photograph in which he stood beside Stalin. This shows a regime deleting the evidence of the past.",
        "fr_title": "La censure supprime toute critique, et réécrit même le passé",
        "fr_ex": "Nikolaï Iejov, chef du NKVD : après son exécution en 1940, il est effacé d'une photographie où il se tenait aux côtés de Staline. Cela montre un régime qui supprime les preuves du passé.",
    },
    {
        "title": "The cult of the leader is a technique of government: it makes nation, party and leader one, so that opposition looks like treason",
        "example": "The symbols: the swastika for the NSDAP (1920), the Roman fasces for the Fascist Party (1921), the hammer and sickle on the Soviet state emblem (1923). This shows party and nation fused in one sign.",
        "fr_title": "Le culte du chef est une technique de gouvernement : il fait de la nation, du parti et du chef une seule chose, si bien que s'opposer devient trahir",
        "fr_ex": "Les symboles : la croix gammée pour le NSDAP (1920), les faisceaux romains pour le Parti fasciste (1921), la faucille et le marteau sur l'emblème de l'État soviétique (1923). Cela montre le parti et la nation fondus dans un seul signe.",
    },
    {
        "title": "Stalin's cult of the protective father went together with the forced russification of a multinational Union",
        "example": "The USSR, March 1938: learning Russian became compulsory in every school, including in Georgia, Stalin's own homeland. This shows one culture imposed on many nations.",
        "fr_title": "Le culte de Staline en père protecteur va de pair avec la russification forcée d'une Union multinationale",
        "fr_ex": "L'URSS, mars 1938 : l'apprentissage du russe devient obligatoire dans toutes les écoles, y compris en Géorgie, le pays natal de Staline. Cela montre une seule culture imposée à de nombreuses nations.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "II.1", IDEES)
