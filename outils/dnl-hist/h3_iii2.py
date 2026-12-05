"""Schéma idée / exemple : H3, partie III.2 « Role of the Einsatzgruppen » (05/12/2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import remplacer_idees

IDEES = [
    {
        "title": "Mobile killing squads followed the army into the USSR: the war of annihilation was from the start a war against the Jews",
        "text": "When Germany invaded the USSR on 22 June 1941, four Einsatzgruppen (A, B, C and D) followed the army. They were mobile killing squads of the SS and the police (Security Police and SD), about 3,000 men in all (US Holocaust Memorial Museum). Group A went through the Baltic states, B towards Belarus and Moscow, C into Ukraine, D into southern Ukraine and the Crimea. Their work is often called “the first step of the Final Solution”: the war of annihilation against the USSR was also, from its first days, a war against the Jews. In the Baltic states the Jewish communities were almost wiped out: in Lithuania, 140,000 Jews killed out of 145,000 (97%); in Latvia, 70,000 out of 95,000 (75%).",
        "example": "The Einsatzgruppen, June 1941: four squads of about 3,000 men in all; in Lithuania, 140,000 of 145,000 Jews were killed. This shows the first step of the “Final Solution”.",
        "fr_title": "Des unités mobiles de tuerie suivent l'armée en URSS : la guerre d'anéantissement est dès le départ une guerre contre les Juifs",
        "fr_text": "Quand l'Allemagne envahit l'URSS le 22 juin 1941, quatre Einsatzgruppen (A, B, C et D) suivent l'armée. Ce sont des unités mobiles de tuerie de la SS et de la police (police de sécurité et SD), environ 3 000 hommes en tout (Mémorial de l'Holocauste des États-Unis). Le groupe A traverse les pays baltes, le B va vers la Biélorussie et Moscou, le C en Ukraine, le D dans le sud de l'Ukraine et en Crimée. On appelle souvent leur action « la première étape de la solution finale » : la guerre d'anéantissement contre l'URSS est aussi, dès ses premiers jours, une guerre contre les Juifs. Dans les pays baltes, les communautés juives sont presque anéanties : en Lituanie, 140 000 Juifs tués sur 145 000 (97 %) ; en Lettonie, 70 000 sur 95 000 (75 %).",
        "fr_ex": "Les Einsatzgruppen, juin 1941 : quatre unités, environ 3 000 hommes en tout ; en Lituanie, 140 000 Juifs sur 145 000 sont tués. Cela montre la première étape de la « solution finale ».",
    },
    {
        "title": "Their main targets were the Jews, killed by mass shooting: first the men, then whole communities",
        "text": "The Einsatzgruppen were ordered to kill the “enemies” of the Reich behind the front: Jews above all, but also communist officials and Roma. At first they shot mostly Jewish men; from August 1941 they killed whole communities, women and children included (US Holocaust Memorial Museum). The method was mass shooting: the victims were led out of town and shot at the edge of pits or ravines. This is why historians speak of the “Shoah by bullets” (Shoah par balles).",
        "example": "Babi Yar, near Kiev, 29–30 September 1941: 33,771 Jews were shot in two days. This shows the “Shoah by bullets”.",
        "fr_title": "Leurs cibles principales sont les Juifs, tués par fusillades de masse : d'abord les hommes, puis des communautés entières",
        "fr_text": "Les Einsatzgruppen ont l'ordre de tuer les « ennemis » du Reich derrière le front : les Juifs avant tout, mais aussi les responsables communistes et les Roms. Au début, ils fusillent surtout des hommes juifs ; à partir d'août 1941, ils tuent des communautés entières, femmes et enfants compris (Mémorial de l'Holocauste des États-Unis). La méthode est la fusillade de masse : les victimes sont conduites hors de la ville et abattues au bord de fosses ou de ravins. C'est pourquoi les historiens parlent de « Shoah par balles ».",
        "fr_ex": "Babi Yar, près de Kiev, 29 et 30 septembre 1941 : 33 771 Juifs sont fusillés en deux jours. Cela montre la « Shoah par balles ».",
    },
    {
        "title": "The killers were few but did not act alone: the army, the police and local auxiliaries helped them kill more than a million Jews",
        "text": "The Einsatzgruppen were few, but they did not act alone: battalions of the Order Police, units of the Wehrmacht and local auxiliaries recruited in the occupied territories (Lithuanians, Latvians, Ukrainians) helped them round up, guard and shoot the victims. By the spring of 1943, the Einsatzgruppen had killed more than a million Soviet Jews (US Holocaust Memorial Museum), almost all by shooting, since the killing centres were in Poland. These killings were seen, and even filmed, by German soldiers, as at Liepaja, in Latvia, in 1941.",
        "example": "The Jews of the USSR: about 1,000,000 of 3,020,000 were killed, a third, almost all by shooting. This shows mass murder carried out far from any camp.",
        "fr_title": "Les tueurs sont peu nombreux mais n'agissent pas seuls : l'armée, la police et des auxiliaires locaux les aident à tuer plus d'un million de Juifs",
        "fr_text": "Les Einsatzgruppen sont peu nombreux, mais ils n'agissent pas seuls : des bataillons de la police d'ordre, des unités de la Wehrmacht et des auxiliaires locaux recrutés dans les territoires occupés (Lituaniens, Lettons, Ukrainiens) les aident à rassembler, garder et fusiller les victimes. Au printemps 1943, les Einsatzgruppen ont tué plus d'un million de Juifs soviétiques (Mémorial de l'Holocauste des États-Unis), presque tous par balles, puisque les centres de mise à mort sont en Pologne. Ces tueries sont vues, et même filmées, par des soldats allemands, comme à Liepaja, en Lettonie, en 1941.",
        "fr_ex": "Les Juifs d'URSS : environ 1 000 000 sur 3 020 000 sont tués, un tiers, presque tous par balles. Cela montre un meurtre de masse commis loin de tout camp.",
    },
]

if __name__ == "__main__":
    remplacer_idees("H3", "III.2", IDEES)
