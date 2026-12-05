"""Schéma idée / exemple : H1, partie I.3 « One of the defining traumas of the 20th century » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The Depression destroyed jobs, wages and savings on a massive scale, in a country with no social safety net",
        "example": "The United States: unemployment rose from 3% in 1929 to 25% in 1933, with no federal unemployment insurance and no public pension. This shows how a family could fall from comfort to destitution within a month.",
        "fr_title": "La dépression détruit emplois, salaires et épargne à une échelle massive, dans un pays sans filet de protection sociale",
        "fr_ex": "Les États-Unis : le chômage passe de 3 % en 1929 à 25 % en 1933, sans assurance chômage fédérale ni retraite publique. Cela montre comment une famille peut passer de l'aisance à la misère en un mois.",
    },
    {
        "title": "Poverty became visible in the heart of American cities, and the shanty towns named after the president turned it into a political verdict",
        "example": "The Hoovervilles: the largest stood in St Louis, another occupied part of Central Park in New York. This shows destitution in the centre of the wealthiest country in the world.\nAlso: Al Capone opened a soup kitchen in Chicago in 1930.",
        "fr_title": "La pauvreté devient visible au cœur des villes américaines, et les bidonvilles qui portent le nom du président en font un verdict politique",
        "fr_ex": "Les Hoovervilles : la plus grande se trouve à Saint-Louis, une autre occupe une partie de Central Park à New York. Cela montre la misère au centre du pays le plus riche du monde.\nAussi : Al Capone ouvre une soupe populaire à Chicago en 1930.",
        "text_sub": [(", and a classic oral-presentation topic (what, where, who, when)", "")],
        "fr_text_sub": [(", et un sujet d'exposé oral classique (quoi, où, qui, quand)", "")],
    },
    {
        "title": "The federal state documented poverty itself, turning photography into an argument for relief",
        "example": "Migrant Mother, Dorothea Lange, Nipomo (California), March 1936: Florence Owens Thompson, 32, with her children in a pea-pickers' camp. This shows a composed image made to win support for federal relief.\nAlso: published at once, it helped bring relief to the camp.",
        "fr_title": "L'État fédéral documente lui-même la pauvreté et fait de la photographie un argument pour l'aide",
        "fr_ex": "Migrant Mother, Dorothea Lange, Nipomo (Californie), mars 1936 : Florence Owens Thompson, 32 ans, avec ses enfants dans un camp de cueilleurs de pois. Cela montre une image composée pour gagner l'opinion à l'aide fédérale.\nAussi : publiée aussitôt, elle contribue à faire venir l'aide au camp.",
        "text_sub": [("Lange's own account matters for source analysis:", "Lange's own account shows how the image was made:")],
        "fr_text_sub": [("Le récit de Lange elle-même compte pour l'analyse de source :", "Le récit de Lange elle-même montre comment l'image est faite :")],
    },
    {
        "title": "Drought combined with farming methods that ignored the soil turned the economic crisis into an ecological one",
        "example": "Black Sunday, 14 April 1935: a dust storm turned day into night across Oklahoma and Texas. This shows a disaster striking farmers already ruined by low prices.\nAlso: “dust pneumonia” killed children and the old.",
        "fr_title": "La sécheresse, ajoutée à des méthodes agricoles qui négligent le sol, fait de la crise économique une crise écologique",
        "fr_ex": "Le « dimanche noir », 14 avril 1935 : une tempête de poussière change le jour en nuit sur l'Oklahoma et le Texas. Cela montre une catastrophe qui frappe des fermiers déjà ruinés par la chute des prix.\nAussi : la « pneumonie des poussières » tue enfants et vieillards.",
    },
    {
        "title": "The trauma was world-wide but uneven: economies outside world markets were largely spared, which lent prestige to other political models",
        "example": "The USSR, outside the capitalist trading system and in the middle of its first Five-Year Plan, was barely touched. This shows why Western visitors of the early 1930s came home impressed by planning.",
        "fr_title": "Le traumatisme est mondial mais inégal : les économies tenues à l'écart des marchés mondiaux sont en grande partie épargnées, ce qui donne du prestige à d'autres modèles politiques",
        "fr_ex": "L'URSS, hors du système commercial capitaliste et en plein premier plan quinquennal, est à peine touchée. Cela montre pourquoi des visiteurs occidentaux du début des années 1930 reviennent impressionnés par la planification.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H1", "I.3", IDEES)
