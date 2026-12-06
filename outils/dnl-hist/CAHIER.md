# DNL histoire : le schéma idée / exemple (05/12/2026)

Même schéma que la géographie (`outils/dnl-geo/CAHIER_IDEE_EXEMPLE.md`), adapté à l'histoire d'après les remarques du père
du 05/12/2026 sur le pilote (H2 III.2, H1 II.1, H3 II.2).

## L'idée (`title` / `fr.title`)
- Une phrase qu'on peut affirmer telle quelle en tête d'un paragraphe d'essay, et que l'exemple démontre aussitôt.
- **Ni date, ni événement, ni bataille, ni traité, ni conférence** (le père : « une idée ne doit pas contenir de date,
  d'événement ») : pas « Munich », « Stalingrad », « Barbarossa », « from 1934 », « in 1941 », « Versailles », « Before the
  Crash ». Un phénomène, un mécanisme, un rapport de force, un choix politique. Les acteurs (États, dirigeants, régimes,
  institutions) restent permis : « Britain and France courted Mussolini », « the League », « Roosevelt ».
- Pas trop de détails : le mécanisme, pas le récit (« a promise to farmers grew, through vote-trading in Congress… » est
  trop précis ; « shutting out foreign goods promised recovery, against the advice of economists » suffit).
- Garder la nuance (« mais », « en partie », « à la fois… et… », « trop tard », « malgré tout »).
- Deux idées ne disent jamais la même chose.

## L'exemple (`example` / `fr.ex`)
- Le cas nommé (lieu, date, acteur, événement) et **un ou deux faits** qui prouvent, puis **une seule** phrase
  « This shows… » / « Cela montre… ». Au plus une ligne « Also: » / « Aussi : », courte, sans phrase de lien.
- **Court et facile à retenir** (le père, 05/12/2026 : « pas les exemples plus précis, surtout pas, ça devient inretenable pour
  un essai ; des explications un peu plus précises ») : 48 mots au plus avant la ligne « Also », 16 au plus pour celle-ci
  (contrôlé par `commun.py`). Un chiffre ou deux, pas une série de chiffres ni une chronologie.

## L'explication (`text` / `fr.text`)
- C'est elle qui porte la précision : le mécanisme pas à pas (cause, enchaînement, conséquence), les chiffres et les noms
  du chapitre. Un fait retiré d'un ancien exemple trop chargé y est reporté s'il n'y est pas déjà (`text_sub`, ancré sur
  une phrase existante, dans les deux langues).
- Aucun fait nouveau hors du chapitre ; pas de phrase sur la page elle-même (« This sentence is the hinge of the chapter »,
  « a classic oral-presentation topic », « One diagram makes the point »).
- Seulement des faits déjà présents dans le chapitre ; un fait pris ailleurs est marqué « Complementary example: » /
  « Exemple complémentaire : ».
- Pas de renvoi à un document, une étude de documents, une carte ou un tableau du site (« the map shows », « Source 7 »,
  « DBQ 2 below »).

## Le plan
- **Les sous-parties restent** (I.1, I.2…) : en histoire ce sont des arguments d'essay, et les notes d'oral et les vidéos y
  renvoient (le père, 05/12/2026 : « garde les sous-parties »).

## Ce qui reste
- Le texte d'explication garde tous ses faits ; les renvois à des documents en sont retirés (`text_sub`). Essai sans écrire : `DNL_ESSAI=1 python3 outils/dnl-hist/<script>.py` ; lecture d'une partie : `python3 outils/dnl-hist/voir.py H2 I.1`.
- Même nombre d'idées et même ordre : `QCM_REFS` ne bouge pas. Les clés « Par cœur » changées sont reportées par
  `commun.py` dans `outils/par-coeur/cles-anciennes.json`.
- Après chaque partie : `python3 outils/par-coeur/build.py dnl`, `node outils/fiches-dnl/generer.js H<n>`.
- Un script par sous-partie (`h<chap>_<partie>.py`), rejouable.
