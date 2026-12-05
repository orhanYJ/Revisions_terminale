"""Schéma idée / exemple : H1, partie II.2 « Political responses to the crisis » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Germany, dependent on American credit and burdened with reparations, was the most exposed economy, and its society broke under the crisis",
        "example": "Germany: unemployment among insured workers rose from 8.6% in 1928 to 43.8% in 1932. This shows the scale of the shock that fed protest.\nAlso: adults blamed the reparations, not the world crisis.",
        "fr_title": "L'Allemagne, dépendante du crédit américain et accablée par les réparations, est l'économie la plus exposée, et sa société se brise sous la crise",
        "fr_ex": "L'Allemagne : le chômage des travailleurs assurés passe de 8,6 % en 1928 à 43,8 % en 1932. Cela montre l'ampleur du choc qui nourrit la contestation.\nAussi : les adultes accusent les réparations, pas la crise mondiale.",
        "text_sub": [("and the protest found a party.", "and the protest found a party. Melita Maschmann remembered adults talking of “six million unemployed” and blaming the reparations, not the world crisis.")],
        "fr_text_sub": [("et la protestation trouve un parti.", "et la protestation trouve un parti. Melita Maschmann se souvient d'adultes qui parlent de « six millions de chômeurs » et accusent les réparations, pas la crise mondiale.")],
    },
    {
        "title": "The Nazis never won a majority: the crisis gave them voters, but the conservatives' fear of communism opened the door to power",
        "example": "Germany, 1932: the Nazi vote fell from 37.3% in July to 33.1% in November, yet conservatives had Hitler appointed chancellor in January 1933. This shows that power was handed to him, not won.",
        "fr_title": "Les nazis n'obtiennent jamais la majorité : la crise leur donne des électeurs, mais la peur du communisme chez les conservateurs leur ouvre le pouvoir",
        "fr_ex": "Allemagne, 1932 : le vote nazi recule de 37,3 % en juillet à 33,1 % en novembre, et pourtant les conservateurs font nommer Hitler chancelier en janvier 1933. Cela montre que le pouvoir lui est remis, pas conquis.",
        "text_sub": [("even the communist worker.", "even the communist worker. Their vote followed the unemployment curve almost exactly: 2.6% in 1928, 18.3% in 1930, 37.3% in July 1932.")],
        "fr_text_sub": [("y compris l'ouvrier communiste.", "y compris l'ouvrier communiste. Leur vote suit presque exactement la courbe du chômage : 2,6 % en 1928, 18,3 % en 1930, 37,3 % en juillet 1932.")],
    },
    {
        "title": "Nazi economic policy reached stability and full employment by coercion, rearmament and plunder, a recovery that pointed to war",
        "example": "Germany: registered unemployment fell from six million in 1933 to under one million by 1937, as rearmament absorbed the unemployed. This shows a recovery that only made sense if war followed.",
        "fr_title": "La politique économique nazie obtient stabilité et plein emploi par la contrainte, le réarmement et le pillage, une reprise qui mène à la guerre",
        "fr_ex": "Allemagne : le chômage déclaré tombe de six millions en 1933 à moins d'un million en 1937, à mesure que le réarmement absorbe les chômeurs. Cela montre une reprise qui n'a de sens que si la guerre suit.",
    },
    {
        "title": "Militarism took hold of three regimes at once: a larger army, military control of government, and an aggressive foreign policy",
        "example": "Japan, September 1931: the Kwantung Army acted in Manchuria first and left the civilian government in Tokyo to explain afterwards. This shows the military taking control of policy.",
        "fr_title": "Le militarisme gagne trois régimes à la fois : une armée plus forte, le contrôle du gouvernement par les militaires, une politique étrangère agressive",
        "text_sub": [(" The chapter's Key Issue follows directly: economic factors and/or ideology?", "")],
        "fr_text_sub": [(" Le Key Issue du chapitre en découle directement : facteurs économiques et/ou idéologie ?", "")],
        "fr_ex": "Japon, septembre 1931 : l'armée du Kwantung agit d'abord en Mandchourie et laisse le gouvernement civil de Tokyo s'expliquer ensuite. Cela montre les militaires qui prennent la main sur la politique.",
    },
    {
        "title": "The United States chose the opposite road: Roosevelt's New Deal spent public money on relief, recovery and reform",
        "example": "The “first hundred days” of 1933: the Civilian Conservation Corps, the Tennessee Valley Authority, insured bank deposits. This shows a state fighting unemployment with public works and rights, not with an army.\nAlso: the Social Security Act of 1935.",
        "fr_title": "Les États-Unis choisissent la voie opposée : le New Deal de Roosevelt dépense l'argent public pour le secours, la reprise et la réforme",
        "fr_ex": "Les « cent premiers jours » de 1933 : le Civilian Conservation Corps, la Tennessee Valley Authority, la garantie des dépôts bancaires. Cela montre un État qui combat le chômage par les grands travaux et les droits, pas par une armée.\nAussi : le Social Security Act de 1935.",
        "text_sub": [("The Second New Deal of 1935 turned relief into rights.", "The Second New Deal of 1935 turned relief into rights: the Social Security Act brought pensions and unemployment insurance, and the Works Progress Administration gave work. San Francisco's Golden Gate Bridge went up from 1933 under the same impulse.")],
        "fr_text_sub": [("Le second New Deal de 1935 transforme le secours en droits.", "Le second New Deal de 1935 transforme le secours en droits : le Social Security Act crée retraites et assurance chômage, et la Works Progress Administration donne du travail. Le Golden Gate Bridge de San Francisco s'élève à partir de 1933 dans le même élan.")],
    },
    {
        "title": "New Deal diplomacy tried to reopen the world economically, with freer trade and new partners, but without any alliance",
        "example": "Washington recognised the USSR in November 1933, sixteen years after the revolution, hoping for help against Japan and for trade. This shows a president seeking partners without commitments.",
        "fr_title": "La diplomatie du New Deal cherche à rouvrir le monde économiquement, par un commerce plus libre et de nouveaux partenaires, mais sans aucune alliance",
        "fr_ex": "Washington reconnaît l'URSS en novembre 1933, seize ans après la révolution, en espérant une aide contre le Japon et du commerce. Cela montre un président qui cherche des partenaires sans engagement.",
    },
    {
        "title": "France answered late and from the left: social reform at home, appeasement abroad",
        "example": "The Matignon Agreements, June 1936: wages raised by 7 to 15% in a week, then the 40-hour week and two weeks' paid holiday. This shows the Front populaire's bet on demand.\nAlso: by 1938 the 40-hour week was being dismantled.",
        "fr_title": "La France répond tard et par la gauche : réformes sociales à l'intérieur, appeasement à l'extérieur",
        "fr_ex": "Les accords Matignon, juin 1936 : salaires relevés de 7 à 15 % en une semaine, puis la semaine de 40 heures et deux semaines de congés payés. Cela montre le pari du Front populaire sur la demande.\nAussi : dès 1938, la semaine de 40 heures est démantelée.",
        "text_sub": [("non-intervention in the Spanish Civil War.", "non-intervention in the Spanish Civil War. But France left the Gold Standard only in the autumn of 1936, and the fall of the franc ate the wage gains.")],
        "fr_text_sub": [("la non-intervention dans la guerre d'Espagne.", "la non-intervention dans la guerre d'Espagne. Mais la France ne quitte l'étalon-or qu'à l'automne 1936, et la chute du franc absorbe les hausses de salaire.")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H1", "II.2", IDEES)
