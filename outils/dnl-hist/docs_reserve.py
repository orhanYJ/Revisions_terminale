"""DNL : les études de documents du cours ne s'affichent que dans l'espace réservé.

Consigne de Cengiz (23/12/2026) : « les "fig" des documents, ne les mets jamais dans
l'espace commun ; pas de mention des activités du cours ».

1. SchemaFor ne rend rien pour une étude de documents (worksheet, DBQ, questions des
   vidéos, exercice du cours) sans window.RESERVE : identifiants de DOCS, plus tout
   identifiant de la forme h<N>ws<N> / g<N>ws<N> et les clés de H4_WS.
2. Le texte visible ne renvoie plus à « l'étude de documents », à une « source N »
   ni à une worksheet (personnages, chiffres clés, frise, points de vigilance, QCM,
   notes de cartes).

Rejouable : python3 outils/dnl-hist/docs_reserve.py
"""
import pathlib

PAGE = pathlib.Path(__file__).resolve().parents[2] / "dnl" / "index.html"

DOCS = ["h1factors", "h1germany", "h2collect", "h2terror", "h2dbq1", "h2dbq2", "h2dbq3",
        "h3sources", "h3hilberg", "h3einsatz"]

GARDE = ('/*docs-reserve*/const DOCS_RESERVE = new Set(' + str(DOCS).replace("'", '"') + '); '
         'const docReserve = id => DOCS_RESERVE.has(id) || /^[hg]\\d+ws\\d+$/.test(id) '
         '|| (typeof H4_WS !== "undefined" && !!H4_WS[id]);\n')
DEBUT = "function SchemaFor({\n  id,\n  lang\n}) {\n"
TEST = '  if (!window.RESERVE && docReserve(id)) return null;\n'

TEXTES = [
    # H1, personnages et chiffres clés
    ("Former Hitler Youth member; her 1963 memoir is Source 5 of the document study on German unemployment",
     "Former Hitler Youth member; her 1963 memoir recalls the promise of work that drew the young to Nazism"),
    ("Ancienne des Jeunesses hitlériennes ; ses mémoires de 1963 sont la source 5 de l'étude de documents sur le chômage allemand",
     "Ancienne des Jeunesses hitlériennes ; ses mémoires de 1963 rappellent la promesse de travail qui attirait les jeunes vers le nazisme"),
    ("German unemployment in 1932 among insured workers (document study, Source 2)",
     "German unemployment in 1932 among insured workers"),
    ("Chômage allemand en 1932 chez les travailleurs assurés (étude de documents, source 2)",
     "Chômage allemand en 1932 chez les travailleurs assurés"),
    ("This figure (Source 2 of the document study) measures insured workers",
     "This figure measures insured workers"),
    ("Ce chiffre (source 2 de l'étude de documents) mesure les travailleurs assurés",
     "Ce chiffre mesure les travailleurs assurés"),
    # H2, frise, personnages, chiffres clés
    ("First Five-Year Plan; forced collectivisation (document study)", "First Five-Year Plan; forced collectivisation"),
    ("Premier plan quinquennal ; collectivisation forcée (étude de documents)", "Premier plan quinquennal ; collectivisation forcée"),
    ("his speech of 7 January 1933 is source 1 of the document study on collectivisation",
     "in his speech of 7 January 1933 he presented the Five-Year Plan as a success"),
    ("son discours du 7 janvier 1933 est la source 1 de l'étude de documents sur la collectivisation",
     "dans son discours du 7 janvier 1933, il présente le plan quinquennal comme un succès"),
    ("Historian of the Ukrainian famine of 1932–33 (document study on collectivisation, source 4)",
     "Historian of the Ukrainian famine of 1932–33"),
    ("Historien de la famine ukrainienne de 1932-1933 (étude de documents sur la collectivisation, source 4)",
     "Historien de la famine ukrainienne de 1932-1933"),
    ("Share of Soviet peasant households collectivised, 1928 → 1936 (document study on collectivisation)",
     "Share of Soviet peasant households collectivised, 1928 → 1936"),
    ("Part des foyers paysans soviétiques collectivisés, 1928 → 1936 (étude de documents sur la collectivisation)",
     "Part des foyers paysans soviétiques collectivisés, 1928 → 1936"),
    ("reached 90% by 1936 (document study on collectivisation).", "reached 90% by 1936."),
    ("atteint 90 % en 1936 (étude de documents sur la collectivisation).", "atteint 90 % en 1936."),
    ("the common logic of the document study on terror (II.3).", "the common logic of terror in the three regimes (II.3)."),
    ("la logique commune de l'étude de documents sur la terreur (II.3).", "la logique commune de la terreur dans les trois régimes (II.3)."),
    # H3, points de vigilance et QCM
    ("2 million dead by February 1942 according to Source 8 of the document study on Stalingrad. Quote the document you are using.",
     "2 million dead by February 1942 according to another. Say which source you are using."),
    ("2 millions de morts en février 1942 selon la source 8 de l'étude de documents sur Stalingrad. Citer le document qu'on utilise.",
     "2 millions de morts en février 1942 selon une autre. Dire quelle source on utilise."),
    ("” (document study on Stalingrad, Source 1).", "” (the Commissar Order, June 1941)."),
    (" » (étude de documents sur Stalingrad, source 1).", " » (ordre des commissaires, juin 1941)."),
    ("every metre of Soviet land was to be defended (document study on Stalingrad, Source 3).",
     "every metre of Soviet land was to be defended (Order No. 227, July 1942)."),
    ("chaque mètre du sol soviétique doit être défendu (étude de documents sur Stalingrad, source 3).",
     "chaque mètre du sol soviétique doit être défendu (ordre n° 227, juillet 1942)."),
    ("and 2,000 Roma (document study on Treblinka).", "and 2,000 Roma."),
    ("et 2 000 Roms (étude de documents sur Treblinka).", "et 2 000 Roms."),
    ("\"The German soldier's letters from Stalingrad (Source 6) are most useful for understanding…\"",
     "\"The German soldier's letters from Stalingrad are most useful for understanding…\""),
    ("\"Les lettres de soldat allemand de Stalingrad (source 6) sont surtout utiles pour comprendre…\"",
     "\"Les lettres de soldat allemand de Stalingrad sont surtout utiles pour comprendre…\""),
    # compte « N figures » des parties : sans les études de documents réservées
    ('const nSchemas = (sec) => (sec.schemas ? sec.schemas.length : sec.schema ? 1 : 0) + sec.ideas.reduce((n, id) => n + (id.schemas ? id.schemas.length : 0), 0);',
     'const nSchemas = (sec) => { const vu = id => window.RESERVE || !docReserve(id); return (sec.schemas ? sec.schemas.filter(vu).length : sec.schema && vu(sec.schema) ? 1 : 0) + sec.ideas.reduce((n, id) => n + (id.schemas ? id.schemas.filter(vu).length : 0), 0); };'),
    # renvoi du QCM : empreinte de l'énoncé anglais changé
    ('"8l39be":"H3|4|5"', '"1pe3rj4":"H3|4|5"'),
    # G1, idée de méthode (Sujets corrigés) : plus de renvoi aux copies étudiées
    (" Two real anonymised scripts of this exam, copies 2-040 and 2-048, are summarised below with comments; this reading is not an official marking.", ""),
    (" Deux vraies copies anonymes de cet examen, les copies 2-040 et 2-048, sont résumées et commentées ci-dessous\u202f; cette lecture n'est pas une correction officielle.", ""),
    ("Copy 2-040, June 2025: after the sea's weight in trade, Malacca, Hormuz and Suez, it confronts",
     "A paragraph that weighs: after the sea's weight in trade, Malacca, Hormuz and Suez, it confronts"),
    ("La copie 2-040, juin 2025\xa0: après le poids de la mer dans le commerce, Malacca, Ormuz et Suez, elle confronte",
     "Un paragraphe qui pèse\xa0: après le poids de la mer dans le commerce, Malacca, Ormuz et Suez, il confronte"),
    # H3, titres de parties : plus de numérotation des études de cas du cours
    ('"Operation Barbarossa: a war of annihilation (case study #2)"', '"Operation Barbarossa: a war of annihilation"'),
    ("\"L'opération Barbarossa : une guerre d'anéantissement (étude de cas n° 2)\"", "\"L'opération Barbarossa : une guerre d'anéantissement\""),
    ('"Killing centres (case study #3: Treblinka)"', '"Killing centres (case study: Treblinka)"'),
    ('"Les centres de mise à mort (étude de cas n° 3 : Treblinka)"', '"Les centres de mise à mort (étude de cas : Treblinka)"'),
    # G1, notes de schéma et de carte
    (" Source : tableau de l'étude de documents sur les ressources des océans.", ""),
    (" Source: table of the document study on ocean resources.", ""),
    ("Événements : étude de documents sur les différends maritimes de la Chine.", "Événements : principaux incidents entre la Chine et ses voisins."),
    ("Events: document study on China's maritime disputes.", "Events: main incidents between China and its neighbours."),
]


def main():
    html = PAGE.read_text(encoding="utf-8")
    if "/*docs-reserve*/" not in html:
        assert html.count(DEBUT) == 1
        html = html.replace(DEBUT, GARDE + DEBUT + TEST)
    else:
        a = html.index("/*docs-reserve*/")
        b = html.index("\n", a) + 1
        html = html[:a] + GARDE + html[b:]
    assert html.count(TEST) == 1
    for avant, apres in TEXTES:
        n = html.count(avant)
        assert n == 1 or (n == 0 and (not apres or apres in html)), avant
        html = html.replace(avant, apres)
    PAGE.write_text(html, encoding="utf-8")
    print("études de documents réservées :", len(DOCS), "+ h<N>ws<N>, g<N>ws<N>, H4_WS ;", len(TEXTES), "textes")


if __name__ == "__main__":
    main()
