"""Schéma idée / exemple : H1, partie II.3 « Great democracies reluctant to defend the Liberal order established in 1919 » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "The liberal world order rested on Wilson's principles, but the United States never joined the League its own president had conceived",
        "example": "The US Senate, 1919–20: Republicans led by Henry Cabot Lodge refused to ratify the Treaty of Versailles, which contained the League's covenant. This shows the order's chief architect staying outside it.",
        "fr_title": "L'ordre mondial libéral repose sur les principes de Wilson, mais les États-Unis ne rejoignent jamais la SDN que leur propre président a conçue",
        "fr_ex": "Le Sénat américain, 1919-1920 : les républicains menés par Henry Cabot Lodge refusent de ratifier le traité de Versailles, qui contient le pacte de la SDN. Cela montre le principal architecte de l'ordre qui reste en dehors.",
    },
    {
        "title": "The League of Nations was weak by construction, and the aggressions of the dictatorships only exposed it",
        "example": "The Kellogg–Briand Pact, 1928: it declared war illegal but contained no mechanism to enforce that promise, while the League had no army of its own. This shows a peace order built on promises, without the means to impose them.",
        "fr_title": "La SDN est faible par construction, et les agressions des dictatures ne font que le révéler",
        "fr_ex": "Le pacte Briand-Kellogg, 1928 : il déclare la guerre illégale mais ne prévoit aucun moyen de faire respecter cette promesse, et la SDN n'a pas d'armée propre. Cela montre un ordre de paix bâti sur des promesses, sans moyens de les imposer.",
    },
    {
        "title": "The League proved unable to stop the aggression of a great power",
        "example": "Manchuria, 1931–33: Japan set up the puppet state of Manchukuo; when the League adopted the Lytton report condemning it, Japan simply left the League (March 1933). This shows that condemnation without force had no effect.",
        "fr_title": "La SDN se révèle incapable d'arrêter l'agression d'une grande puissance",
        "fr_ex": "Mandchourie, 1931-1933 : le Japon crée l'État fantoche du Mandchoukouo ; quand la SDN adopte le rapport Lytton qui le condamne, le Japon quitte tout simplement la SDN (mars 1933). Cela montre qu'une condamnation sans la force reste sans effet.",
    },
    {
        "title": "The United States condemned aggression in words but refused to act",
        "example": "The Stimson note, 7 January 1932: Washington refused to recognise any conquest by force in China; Japan bombed Shanghai that year, and no American response followed. This shows non-recognition without action.",
        "fr_title": "Les États-Unis condamnent l'agression en paroles mais refusent d'agir",
        "fr_ex": "La note Stimson, 7 janvier 1932 : Washington refuse de reconnaître toute conquête par la force en Chine ; le Japon bombarde Shanghai la même année, sans aucune réponse américaine. Cela montre une non-reconnaissance sans action.",
    },
    {
        "title": "Isolationism in Congress took the largest democracy out of the defence of peace, and the aggressors read it as a licence",
        "example": "The USS Panay, December 1937: Japan bombed an American gunboat in China; an apology and an indemnity closed the affair. This shows aggressors learning that America would not respond.",
        "fr_title": "L'isolationnisme du Congrès retire la première démocratie de la défense de la paix, et les agresseurs y lisent une licence",
        "fr_ex": "L'USS Panay, décembre 1937 : le Japon bombarde une canonnière américaine en Chine ; des excuses et une indemnité closent l'affaire. Cela montre des agresseurs qui comprennent que l'Amérique ne répondra pas.",
        "text_sub": [("favouring protectionism and a welfare state.", "favouring protectionism and a welfare state. The Nye Committee (1934–36) had spent two years arguing that arms manufacturers and bankers had dragged America into the First World War.")],
        "fr_text_sub": [("protectionnisme et État-providence.", "protectionnisme et État-providence. La commission Nye (1934-1936) a passé deux ans à soutenir que les fabricants d'armes et les banquiers avaient entraîné l'Amérique dans la Première Guerre mondiale.")],
    },
    {
        "title": "Only once war had begun did the United States supply the democracies, and rearmament, more than the New Deal, ended the Depression",
        "example": "The Neutrality Act of 1939, “cash and carry”: the democracies could buy American weapons if they paid cash and carried them on their own ships. This shows aid that favoured Britain and France, but only if they could pay.\nAlso: the Detroit Tank Arsenal, built after 1939, turned out Sherman tanks.",
        "fr_title": "C'est seulement une fois la guerre commencée que les États-Unis fournissent les démocraties, et le réarmement, plus que le New Deal, met fin à la dépression",
        "fr_ex": "La loi de neutralité de 1939, « cash and carry » : les démocraties peuvent acheter des armes américaines si elles paient comptant et les transportent sur leurs propres navires. Cela montre une aide qui favorise le Royaume-Uni et la France, à condition qu'ils puissent payer.\nAussi : le Detroit Tank Arsenal, construit après 1939, produit des chars Sherman.",
    },
    {
        "title": "Britain and France chose appeasement for reasons that were rational at the time, and so let the dictators act unopposed",
        "example": "The Rhineland, 1936: German troops entered a zone demilitarised by the Treaty of Versailles, and France and Britain did not intervene. This shows the democracies yielding rather than risking war.\nAlso: the troops had orders to withdraw at the first French resistance.",
        "fr_title": "Le Royaume-Uni et la France choisissent l'appeasement pour des raisons rationnelles sur le moment, et laissent ainsi les dictateurs agir sans opposition",
        "fr_ex": "La Rhénanie, 1936 : les troupes allemandes entrent dans une zone démilitarisée par le traité de Versailles, et la France et le Royaume-Uni n'interviennent pas. Cela montre des démocraties qui cèdent plutôt que de risquer la guerre.\nAussi : les troupes ont ordre de se retirer à la première résistance française.",
    },
    {
        "title": "Each concession let Nazi Germany go further, until the democracies had nothing left to concede but war",
        "example": "Poland, 1 September 1939: Germany invaded, after taking Austria and Czechoslovakia without war; only then did France and Britain declare war. This shows appeasement ending when there was nothing left to concede.",
        "fr_title": "Chaque concession permet à l'Allemagne nazie d'aller plus loin, jusqu'à ce que les démocraties n'aient plus rien à céder que la guerre",
        "fr_ex": "La Pologne, 1er septembre 1939 : l'Allemagne l'envahit, après avoir pris l'Autriche et la Tchécoslovaquie sans guerre ; alors seulement la France et le Royaume-Uni déclarent la guerre. Cela montre l'appeasement qui prend fin quand il n'y a plus rien à céder.",
        "text_sub": [("This chain is the chapter's conclusion, and it should be learned in order. ", "")],
        "fr_text_sub": [("Cette chaîne est la conclusion du chapitre, et il faut l'apprendre dans l'ordre. ", "")],
    },
]

if __name__ == "__main__":
    remplacer_idees("H1", "II.3", IDEES)
