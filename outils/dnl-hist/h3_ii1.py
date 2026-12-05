"""Schéma idée / exemple : H3, partie II.1 « German plans for Eastern Europe » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "An alliance of convenience with Stalin opened the road to the East",
        "example": "Poland, September 1939: invaded by Germany on the 1st, by the USSR on the 17th, and partitioned within a month under the secret terms of the Nazi–Soviet pact. This shows Germany securing its rear before conquering living space.",
        "fr_title": "Une alliance de circonstance avec Staline ouvre la route de l'Est",
        "fr_ex": "La Pologne, septembre 1939 : envahie par l'Allemagne le 1er, par l'URSS le 17, et partagée en un mois selon les clauses secrètes du pacte germano-soviétique. Cela montre l'Allemagne qui assure ses arrières avant de conquérir son espace vital.",
        "text_sub": [("which occupied eastern Poland on 17 September 1939.", "which occupied eastern Poland on 17 September 1939, with a demarcation line running between Warsaw and Białystok and between Lublin and Lvov. In 1940 the USSR also annexed Estonia, Latvia and Lithuania, and took Northern Bukovina and Bessarabia from Romania.")],
        "fr_text_sub": [("qui occupe l'est du pays le 17 septembre 1939.", "qui occupe l'est du pays le 17 septembre 1939, avec une ligne de démarcation qui passe entre Varsovie et Białystok et entre Lublin et Lvov. En 1940, l'URSS annexe aussi l'Estonie, la Lettonie et la Lituanie, et prend la Bucovine du Nord et la Bessarabie à la Roumanie.")],
    },
    {
        "title": "Germany invaded the USSR partly for economic reasons: a self-sufficient Greater Reich, fed by the resources of the East",
        "example": "The oil of the Caucasus: the German war economy needed it, and Stalingrad, a hub on the Volga, guarded Soviet access to it. This shows a conquest driven by the needs of a long war.",
        "fr_title": "L'Allemagne envahit l'URSS en partie pour des raisons économiques : un Grand Reich autosuffisant, nourri des ressources de l'Est",
        "fr_ex": "Le pétrole du Caucase : l'économie de guerre allemande en a besoin, et Stalingrad, nœud de la Volga, en garde l'accès pour l'URSS. Cela montre une conquête dictée par les besoins d'une guerre longue.",
    },
    {
        "title": "It was also an ideological crusade against “Jewish Bolshevism”, which merged the political enemy and the racial enemy into one",
        "example": "The Commissar Order, 6 June 1941: captured Soviet political commissars were to be shot as a matter of routine. This shows a war against a worldview, not only against an army.",
        "fr_title": "C'est aussi une croisade idéologique contre le « judéo-bolchevisme », qui fond l'ennemi politique et l'ennemi racial en un seul",
        "fr_ex": "L'ordre des commissaires, 6 juin 1941 : les commissaires politiques soviétiques capturés doivent être abattus de façon systématique. Cela montre une guerre contre une vision du monde, pas seulement contre une armée.",
        "text_sub": [("The war in the East was therefore not only a conquest but a war against a worldview.", "The war in the East was therefore not only a conquest but a war against a worldview: an order signed by Alfred Jodl in May 1941 called the commissars the “originators of barbaric, Asiatic methods of warfare”.")],
        "fr_text_sub": [("La guerre à l'Est n'est donc pas seulement une conquête, mais une guerre contre une vision du monde.", "La guerre à l'Est n'est donc pas seulement une conquête, mais une guerre contre une vision du monde : un ordre signé par Alfred Jodl en mai 1941 qualifie les commissaires d'« initiateurs de méthodes de guerre barbares et asiatiques ».")],
    },
    {
        "title": "A racial hierarchy of “superior” and “inferior” men turned the Eastern campaign into a war of destruction from the start",
        "example": "Field Marshal von Reichenau's Severity Order, 10 October 1941: “severe but just retribution” against “the subhuman species of Jewry”. This shows soldiers ordered to treat whole peoples as subhuman.",
        "fr_title": "Une hiérarchie raciale entre « surhommes » et « sous-hommes » fait d'emblée de la campagne de l'Est une guerre de destruction",
        "fr_ex": "L'ordre de sévérité du maréchal von Reichenau, 10 octobre 1941 : un « châtiment sévère mais juste » contre « l'espèce sous-humaine de la juiverie ». Cela montre des soldats à qui l'on ordonne de traiter des peuples entiers en sous-hommes.",
        "text_sub": [("This racial hierarchy, already studied in chapter 2, turned", "This racial hierarchy turned")],
        "fr_text_sub": [("Cette hiérarchie raciale, déjà étudiée au chapitre 2, fait", "Cette hiérarchie raciale fait")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H3", "II.1", IDEES)
