"""Schéma idée / exemple : H1, partie II.1 « Economic nationalism » (05/12/2026). Voir commun.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Before the Crash, the United States was fully engaged in the world economy but absent from its politics: “independent internationalism”, not isolationism",
        "example": "The Dawes Plan, 1924: American money was put at the start of the reparations chain, with an international loan of 800 million marks to Germany, while Washington stayed out of the League and signed no alliance. This shows that America's ties to Europe were financial, not political, so they could be cut overnight.\nAlso: when the money went home in 1930, nothing political was left behind.",
        "fr_title": "Avant le krach, les États-Unis sont pleinement engagés dans l'économie mondiale mais absents de sa politique : de l'« internationalisme indépendant », pas de l'isolationnisme",
        "fr_ex": "Le plan Dawes, 1924 : l'argent américain est injecté en amont de la chaîne des réparations, avec un emprunt international de 800 millions de marks à l'Allemagne, alors que Washington reste hors de la SDN et ne signe aucune alliance. Cela montre que les liens de l'Amérique avec l'Europe sont financiers, pas politiques, et peuvent donc être coupés du jour au lendemain.\nAussi : quand l'argent rentre au pays en 1930, rien de politique ne reste derrière.",
    },
    {
        "title": "The United States answered the crisis by shutting out foreign goods: a promise to farmers grew, through vote-trading in Congress, into protection for every industry, against the advice of economists",
        "example": "The Smoot-Hawley Act, 17 June 1930: duties raised on more than 20,000 imported goods to the second-highest level in American history, although 1,028 economists had begged Hoover to veto it. This shows that economic nationalism won over expert advice once the crisis struck.\nAlso: in the 1932 election both Smoot and Hawley lost their seats.",
        "fr_title": "Les États-Unis répondent à la crise en fermant leur marché : une promesse faite aux agriculteurs devient, par échange de votes au Congrès, une protection de toutes les industries, contre l'avis des économistes",
        "fr_ex": "La loi Smoot-Hawley, 17 juin 1930 : les droits sur plus de 20 000 produits importés sont portés au deuxième niveau le plus élevé de l'histoire américaine, alors que 1 028 économistes avaient supplié Hoover d'y mettre son veto. Cela montre que le nationalisme économique l'emporte sur l'avis des experts dès que la crise frappe.\nAussi : aux élections de 1932, Smoot et Hawley perdent tous deux leur siège.",
    },
    {
        "title": "Protectionism spread by retaliation, and the great powers turned their empires into closed trading blocs: the world market broke up into rival zones",
        "example": "The Ottawa Conference, 1932: Britain and its dominions cut tariffs for each other and kept them high for everyone else, the system of “imperial preference”. This shows that free trade, the pillar of the 1919 liberal order, gave way to rival imperial blocs.\nAlso: Canada, America's closest trading partner, retaliated in May 1930, before the American tariff was even signed.",
        "fr_title": "Le protectionnisme se propage par représailles, et les grandes puissances font de leurs empires des blocs commerciaux fermés : le marché mondial éclate en zones rivales",
        "fr_ex": "La conférence d'Ottawa, 1932 : le Royaume-Uni et ses dominions baissent leurs tarifs entre eux et les maintiennent élevés pour tous les autres, c'est la « préférence impériale ». Cela montre que le libre-échange, pilier de l'ordre libéral de 1919, cède la place à des blocs impériaux rivaux.\nAussi : le Canada, premier partenaire commercial des États-Unis, riposte dès mai 1930, avant même la signature du tarif américain.",
        "text_sub": [("A cartoon answers the question: \"I'm not sure we nailed it, pal.\" ", "")],
        "fr_text_sub": [("Un dessin répond à la question : « Je ne suis pas sûr qu'on ait réussi, mon vieux. » ", "")],
    },
    {
        "title": "Roosevelt turned back to freer trade from 1934, but too late: the dictatorships had chosen autarky and would no longer trade on liberal terms",
        "example": "The Reciprocal Trade Agreements Act, 1934: by 1939 the United States had signed tariff-cutting agreements with about twenty countries, none of them Germany, Italy or Japan. This shows that the liberal order could be rebuilt only among the countries that still wanted it.\nAlso: in 1933 Roosevelt had taken the United States off the gold standard.",
        "fr_title": "Roosevelt revient à un commerce plus libre à partir de 1934, mais trop tard : les dictatures ont choisi l'autarcie et ne commercent plus selon les règles libérales",
        "fr_ex": "Le Reciprocal Trade Agreements Act, 1934 : en 1939, les États-Unis ont signé des accords de baisse des tarifs avec une vingtaine de pays, dont ni l'Allemagne, ni l'Italie, ni le Japon. Cela montre que l'ordre libéral ne peut se reconstruire qu'entre les pays qui le veulent encore.\nAussi : dès 1933, Roosevelt a fait sortir les États-Unis de l'étalon-or.",
        "text_sub": [("Smoot–Hawley goes with a second box: \"FDR, off Gold Standard\". ", "")],
        "fr_text_sub": [("Smoot-Hawley va avec une seconde case : « FDR — hors de l'étalon-or ». ", "")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H1", "II.1", IDEES)
