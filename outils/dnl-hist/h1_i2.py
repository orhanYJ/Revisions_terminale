"""Schéma idée / exemple : H1, partie I.2 « From the US Great Crash to a world-wide financial crisis » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The crash became a depression when bank failures carried it from the stock market into the real economy",
        "example": "The United States before 1933: there was no deposit insurance, so when a bank failed its customers' savings were simply gone; about 5,000 banks had failed by 1932. This shows why a rumour alone could empty a bank.",
        "fr_title": "Le krach devient une dépression quand les faillites bancaires le font passer de la Bourse à l'économie réelle",
        "fr_ex": "Les États-Unis avant 1933 : aucune assurance des dépôts, si bien que l'épargne des clients d'une banque en faillite disparaît purement et simplement ; environ 5 000 banques ont fait faillite en 1932. Cela montre pourquoi une simple rumeur peut vider une banque.",
        "text_sub": [("This sentence is the hinge of the chapter. ", "")],
        "fr_text_sub": [("Cette phrase est la charnière du chapitre. ", "")],
    },
    {
        "title": "The crisis crossed borders through two channels: the sudden recall of American loans, and weaknesses that all economies already shared",
        "example": "Austria, May 1931: the Creditanstalt, the country's largest bank, failed; German banks followed in July, and Britain left the Gold Standard in September. This shows the international chain at work, one domino after another.",
        "fr_title": "La crise franchit les frontières par deux canaux : le rappel brutal des prêts américains, et des faiblesses que toutes les économies partagent déjà",
        "fr_ex": "Autriche, mai 1931 : la Creditanstalt, première banque du pays, fait faillite ; les banques allemandes suivent en juillet, et le Royaume-Uni quitte l'étalon-or en septembre. Cela montre la chaîne internationale à l'œuvre, un domino après l'autre.",
    },
    {
        "title": "Europe's finances depended on American credit, which tied reparations and war debts to Wall Street",
        "example": "The Dawes Plan, 1924: an international loan of 800 million gold marks to Germany, raised largely in New York, kept reparations and war debts flowing. This shows why the recall of American loans after 1929 broke every link of the chain at once.",
        "fr_title": "Les finances de l'Europe dépendent du crédit américain, qui lie les réparations et les dettes de guerre à Wall Street",
        "fr_ex": "Le plan Dawes, 1924 : un emprunt international de 800 millions de marks-or à l'Allemagne, levé surtout à New York, fait circuler réparations et dettes de guerre. Cela montre pourquoi le rappel des prêts américains après 1929 brise d'un coup tous les maillons de la chaîne.",
    },
    {
        "title": "The Gold Standard transmitted the crisis: defending gold forced every country to raise its interest rates, and the first to leave gold recovered first",
        "example": "France defended the franc's gold value until 1936 and was the worst-performing developed economy of the decade. This shows that loyalty to gold prolonged the Depression.\nAlso: Britain left gold in September 1931.",
        "fr_title": "L'étalon-or transmet la crise : défendre l'or oblige chaque pays à relever ses taux, et les premiers à en sortir se redressent les premiers",
        "fr_ex": "La France défend la parité-or du franc jusqu'en 1936 et connaît les pires résultats des économies développées de la décennie. Cela montre que la fidélité à l'or prolonge la dépression.\nAussi : le Royaume-Uni quitte l'or en septembre 1931.",
        "text_sub": [("France, last out, recovered last.", "France, last out, recovered last. Germany's output, by contrast, recovered strongly after 1932, once monetary constraint gave way to state spending.")],
        "fr_text_sub": [("la France, sortie la dernière, se redresse la dernière.", "la France, sortie la dernière, se redresse la dernière. La production allemande, à l'inverse, se redresse nettement après 1932, quand la contrainte monétaire cède la place à la dépense publique.")],
    },
    {
        "title": "The Depression reached Europe by a domino effect, and the rest of the world through the collapse of commodity prices",
        "example": "Brazil, whose economy depended on coffee, burned some 78 million bags of it between 1931 and 1944 to hold the price up. This shows that a country selling one commodity had no cushion.\nAlso: Chile's nitrate export earnings fell by more than 80%.",
        "fr_title": "La dépression atteint l'Europe par effet domino, et le reste du monde par l'effondrement des prix des matières premières",
        "fr_ex": "Le Brésil, dont l'économie dépend du café, en brûle quelque 78 millions de sacs entre 1931 et 1944 pour soutenir les cours. Cela montre qu'un pays qui vend un seul produit n'a aucun amortisseur.\nAussi : les recettes d'exportation de nitrate du Chili chutent de plus de 80 %.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H1", "I.2", IDEES)
