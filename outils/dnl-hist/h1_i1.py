"""Schéma idée / exemple : H1, partie I.1 « What is the 1929 Great Crash? » (05/12/2026). Voir commun.py et CAHIER.md."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "A share rewards its holder twice, by the dividend and by resale, and the second reward depends only on what the next buyer will pay",
        "example": "RCA (Radio Corporation of America), the star stock of the late 1920s: it paid no dividend at all, yet its share price multiplied several times in 1928–29. This shows buyers paying for the next buyer's price, not for profits.",
        "fr_title": "Une action rapporte deux fois, par le dividende et par la revente, et le second gain ne dépend que de ce que paiera l'acheteur suivant",
        "fr_ex": "RCA (Radio Corporation of America), valeur vedette de la fin des années 1920 : elle ne verse aucun dividende, et pourtant son cours est multiplié plusieurs fois en 1928-1929. Cela montre des acheteurs qui paient le prix de l'acheteur suivant, pas les bénéfices.",
    },
    {
        "title": "Republican policy and consumer credit produced a boom that felt permanent",
        "example": "The car: about 8 million registered in the United States in 1920, about 23 million in 1929, most of them bought on instalment credit. This shows a prosperity built on credit as much as on wealth.\nAlso: The Great Gatsby (1925) is the decade's literary portrait.",
        "fr_title": "La politique républicaine et le crédit à la consommation produisent un boom qui semble permanent",
        "fr_ex": "L'automobile : environ 8 millions de voitures immatriculées aux États-Unis en 1920, environ 23 millions en 1929, achetées pour la plupart à crédit. Cela montre une prospérité bâtie sur le crédit autant que sur la richesse.\nAussi : Gatsby le Magnifique (1925) est le portrait littéraire de la décennie.",
    },
    {
        "title": "Mass production put consumer goods within reach of ordinary households, but concentrated economic power in a few giant firms",
        "example": "The Ford Model T fell to roughly $260 by 1925, within reach of a middle-class family, while giants such as US Steel and General Motors dominated their markets. This shows that the industry which widened consumption narrowed competition.",
        "fr_title": "La production de masse met les biens de consommation à la portée des ménages ordinaires, mais concentre le pouvoir économique dans quelques firmes géantes",
        "fr_ex": "La Ford T tombe à environ 260 dollars vers 1925, à la portée d'une famille de classe moyenne, tandis que des géants comme US Steel et General Motors dominent leurs marchés. Cela montre que l'industrie qui élargit la consommation réduit la concurrence.",
        "text_sub": [("which made the boom look more secure than it was.", "which made the boom look more secure than it was. Earlier trusts had set the pattern: Rockefeller's Standard Oil controlled extraction, refining, distribution and pumping until it was broken up in 1911, and Carnegie did the same for steel before selling out to form US Steel in 1901.")],
        "fr_text_sub": [("ce qui donne au boom une solidité trompeuse.", "ce qui donne au boom une solidité trompeuse. Les trusts plus anciens ont montré la voie : la Standard Oil de Rockefeller contrôle l'extraction, le raffinage, la distribution et la vente jusqu'à son démantèlement en 1911, et Carnegie fait de même pour l'acier avant de vendre pour former US Steel en 1901.")],
    },
    {
        "title": "Speculation on credit pushed share prices beyond what companies were worth, so that a moderate fall could ruin the buyers",
        "example": "Buying on margin: brokers lent clients up to 90% of a share's price, so a 10% fall in the market wiped such a buyer out entirely. This shows why a moderate fall turned into a stampede.",
        "fr_title": "La spéculation à crédit pousse les cours au-delà de la valeur réelle des entreprises, si bien qu'une baisse modérée peut ruiner les acheteurs",
        "fr_ex": "L'achat sur marge : les courtiers prêtent à leurs clients jusqu'à 90 % du prix d'une action, si bien qu'une baisse de 10 % du marché ruine entièrement un tel acheteur. Cela montre pourquoi une baisse modérée tourne à la débandade.",
    },
    {
        "title": "The real economy was already slowing while share prices still rose: production outran what a largely poor market could buy",
        "example": "American farmers: prices had been falling since 1920, and those who had borrowed to mechanise during the war kept their debts. This shows a rural crisis nine years older than the Crash.",
        "fr_title": "L'économie réelle ralentit déjà quand la Bourse monte encore : la production dépasse ce qu'un marché en grande partie pauvre peut acheter",
        "fr_ex": "Les fermiers américains : les prix baissent depuis 1920, et ceux qui ont emprunté pour se mécaniser pendant la guerre gardent leurs dettes. Cela montre une crise rurale plus vieille de neuf ans que le krach.",
        "text_sub": [("One diagram makes the point: farming,", "Farming,")],
        "fr_text_sub": [("Un schéma le dit : l'agriculture,", "L'agriculture,")],
    },
    {
        "title": "Once prices began to fall, the panic fed on itself: everyone sold because everyone else was selling",
        "example": "Wall Street, Tuesday 29 October 1929: about 16 million shares changed hands, a record that stood for forty years. This shows a market where sellers no longer found buyers at any price.\nAlso: by July 1932 the Dow Jones had lost 89%.",
        "fr_title": "Une fois que les cours baissent, la panique s'entretient d'elle-même : chacun vend parce que tous les autres vendent",
        "fr_ex": "Wall Street, mardi 29 octobre 1929 : environ 16 millions d'actions changent de mains, un record qui tient quarante ans. Cela montre un marché où les vendeurs ne trouvent plus d'acheteurs à aucun prix.\nAussi : en juillet 1932, le Dow Jones a perdu 89 %.",
        "text_sub": [("they were selling because everyone else was.", "they were selling because everyone else was. From its September 1929 peak of 381, the Dow Jones fell to 41 in July 1932 (a loss of 89%) and did not regain its 1929 level until 1954.")],
        "fr_text_sub": [("ils vendent parce que tous les autres vendent.", "ils vendent parce que tous les autres vendent. De son sommet de 381 en septembre 1929, le Dow Jones tombe à 41 en juillet 1932 (une perte de 89 %) et ne retrouve son niveau de 1929 qu'en 1954.")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H1", "I.1", IDEES)
