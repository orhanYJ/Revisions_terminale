"""Schéma idée / exemple : H3, introduction (05/12/2026). Voir commun.py et CAHIER.md."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The world war began in Asia, before the war in Europe, and spread because the League could not contain it",
        "example": "Japan's invasion of China, 1937: China appealed to the League, which could do nothing. This shows a world war starting in Asia before Europe.\nAlso: Frank and Aglan date it 1937–1947 (La Guerre-monde, 2015).",
        "fr_title": "La guerre mondiale commence en Asie, avant la guerre en Europe, et s'étend parce que la SDN ne peut pas la contenir",
        "fr_ex": "L'invasion de la Chine par le Japon, 1937 : la Chine fait appel à la SDN, qui ne peut rien. Cela montre une guerre mondiale qui commence en Asie avant l'Europe.\nAussi : Frank et Aglan la datent de 1937-1947 (La Guerre-monde, 2015).",
    },
    {
        "title": "It was an ideological war, waged to destroy the enemy's civilisation and not only to defeat its armies",
        "example": "The Einsatzgruppen in the East, 1941–42: men shot standing in pits, far from any battle. This shows killing as a war aim, not a by-product of combat.\nAlso: about 60 million dead in all.",
        "fr_title": "C'est une guerre idéologique, menée pour détruire la civilisation de l'ennemi et pas seulement pour vaincre ses armées",
        "fr_ex": "Les Einsatzgruppen à l'Est, 1941-1942 : des hommes fusillés debout dans des fosses, loin de tout combat. Cela montre le meurtre comme but de guerre, non comme conséquence des combats.\nAussi : environ 60 millions de morts au total.",
    },
    {
        "title": "The New European Order (key term): Nazi domination of Europe, presented by its supporters as Europe's salvation",
        "example": "Hitler, 11 December 1941, declaring war on the United States before the Reichstag: he blamed the war on Roosevelt and the Jews. This shows the New Order as a racial project as much as a conquest.",
        "fr_title": "Le Nouvel Ordre européen (key term) : la domination nazie sur l'Europe, présentée par ses partisans comme son salut",
        "fr_ex": "Hitler, 11 décembre 1941, déclarant la guerre aux États-Unis devant le Reichstag : il en rejette la faute sur Roosevelt et les Juifs. Cela montre l'ordre nouveau comme un projet racial autant qu'une conquête.",
        "text_sub": [("The chapter assesses its nature and purposes through five driving forces:", "Five driving forces explain its nature and purposes:")],
        "fr_text_sub": [("Le chapitre en évalue la nature et les buts à travers cinq forces motrices :", "Cinq forces motrices en expliquent la nature et les buts :")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H3", "Intro", IDEES)
