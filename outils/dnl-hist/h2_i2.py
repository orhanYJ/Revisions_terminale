"""Schéma idée / exemple : H2, partie I.2 « The seizure of power » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Fascism was built as a mass movement around one leader, a promise of order, a symbol of past greatness and armed squads",
        "example": "The fasces, a bundle of rods around an axe carried before Roman magistrates, gave the movement its name and its emblem. This shows fascism borrowing the prestige of imperial Rome.",
        "fr_title": "Le fascisme se construit comme un mouvement de masse autour d'un chef, d'une promesse d'ordre, d'un symbole de grandeur passée et de bandes armées",
        "fr_ex": "Les faisceaux, un fagot de verges autour d'une hache porté devant les magistrats romains, donnent au mouvement son nom et son emblème. Cela montre un fascisme qui emprunte le prestige de la Rome impériale.",
    },
    {
        "title": "Mussolini came to power by intimidation rather than by a coup: the threat of violence forced a legal appointment",
        "example": "The March on Rome, October 1922: only about 20,000 Blackshirts came, yet King Victor Emmanuel III appointed Mussolini Prime Minister on 30 October. This shows a threat achieving what force alone could not.",
        "fr_title": "Mussolini arrive au pouvoir par l'intimidation plutôt que par un coup d'État : la menace de la violence impose une nomination légale",
        "fr_ex": "La marche sur Rome, octobre 1922 : seules 20 000 Chemises noires environ viennent, et pourtant le roi Victor-Emmanuel III nomme Mussolini président du Conseil le 30 octobre. Cela montre une menace qui obtient ce que la force seule n'aurait pas obtenu.",
        "text_sub": [("The threat was enough: the king appointed Mussolini.", "The threat was enough: King Victor Emmanuel III refused to declare martial law and appointed Mussolini Prime Minister on 30 October.")],
        "fr_text_sub": [("La menace suffit : le roi nomme Mussolini.", "La menace suffit : le roi Victor-Emmanuel III refuse l'état de siège et nomme Mussolini président du Conseil le 30 octobre.")],
    },
    {
        "title": "Nazism shared fascism's components, with a programme that combined revenge, national unity and the exclusion of the Jews",
        "example": "Mein Kampf, written in 1924: abolish the Treaty of Versailles, unite Germany and Austria, exclude the Jews from German society. This shows a programme announced long before power.",
        "fr_title": "Le nazisme partage les éléments du fascisme, avec un programme qui associe revanche, unité nationale et exclusion des Juifs",
        "fr_ex": "Mein Kampf, rédigé en 1924 : abolir le traité de Versailles, unir l'Allemagne et l'Autriche, exclure les Juifs de la société allemande. Cela montre un programme annoncé bien avant le pouvoir.",
    },
    {
        "title": "Nazism conquered the street through paramilitary violence: a mass force to fight, and an elite chosen by selection",
        "example": "The SA in 1933: several hundred thousand men, several times the 100,000-man army that Germany was allowed. This shows violence as a tool of conquest, not a side effect.",
        "fr_title": "Le nazisme conquiert la rue par la violence paramilitaire : une force de masse pour se battre, et une élite choisie par sélection",
        "fr_ex": "La SA en 1933 : plusieurs centaines de milliers d'hommes, plusieurs fois l'armée de 100 000 hommes autorisée à l'Allemagne. Cela montre la violence comme instrument de conquête, pas comme effet secondaire.",
    },
    {
        "title": "The crisis turned the Nazis from a fringe party into the largest party, without ever giving them a majority",
        "example": "Germany, 1928–1932: the Nazi vote rose from 2.6% to 37.3% as unemployment reached about 5.6 million. This shows the crisis creating the Nazi electorate.",
        "fr_title": "La crise fait des nazis, parti marginal, le premier parti du pays, sans jamais leur donner la majorité",
        "fr_ex": "Allemagne, 1928-1932 : le vote nazi passe de 2,6 % à 37,3 % tandis que le chômage atteint environ 5,6 millions. Cela montre la crise qui crée l'électorat nazi.",
        "text_sub": [("and it even lost ground in November 1932.", "and it even lost ground in November 1932: its vote went from 2.6% (May 1928) to 18.3% (September 1930), 37.3% (July 1932) and 33.1% (November 1932), while unemployment rose to about 5.6 million in 1932.")],
        "fr_text_sub": [("et il recule même en novembre 1932.", "et il recule même en novembre 1932 : son vote passe de 2,6 % (mai 1928) à 18,3 % (septembre 1930), 37,3 % (juillet 1932) et 33,1 % (novembre 1932), tandis que le chômage atteint environ 5,6 millions en 1932.")],
    },
    {
        "title": "Conservative elites handed power to Hitler legally, convinced they could control him",
        "example": "30 January 1933: President Hindenburg, an old general of the Empire, appointed Hitler chancellor. This shows power handed over by the old elites, not seized.\nAlso: at Potsdam, on 21 March 1933, Hitler bowed to Hindenburg.",
        "fr_title": "Les élites conservatrices remettent légalement le pouvoir à Hitler, convaincues de pouvoir le contrôler",
        "fr_ex": "30 janvier 1933 : le président Hindenburg, vieux général de l'Empire, nomme Hitler chancelier. Cela montre un pouvoir remis par les anciennes élites, non conquis.\nAussi : à Potsdam, le 21 mars 1933, Hitler s'incline devant Hindenburg.",
    },
    {
        "title": "The new regime used an emergency to suspend freedoms and crush the communists",
        "example": "The Reichstag fire, 27 February 1933: the next day a decree suspended freedom of the press, of assembly and of opinion, and thousands of communists were arrested within days. This shows a crisis turned into a weapon.",
        "fr_title": "Le nouveau régime se sert d'une situation d'urgence pour suspendre les libertés et écraser les communistes",
        "fr_ex": "L'incendie du Reichstag, 27 février 1933 : dès le lendemain, un décret suspend les libertés de presse, de réunion et d'opinion, et des milliers de communistes sont arrêtés en quelques jours. Cela montre une crise transformée en arme.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H2", "I.2", IDEES)
