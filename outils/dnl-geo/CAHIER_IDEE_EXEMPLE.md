# DNL géographie : le schéma idée / exemple (04/12/2026)

Remplace le cahier du 01/12/2026, dont la réécriture de G1 n'avait pas convaincu Cengiz (idées qui étaient déjà des exemples,
exemples bourrés de chiffres, idées qui se répétaient, nuance perdue). Règles tirées de ses remarques du 04/12/2026, après
la partie pilote sur les choke points (« C'est vraiment parfait »).

## Le but
L'idée est **une phrase qu'on peut affirmer telle quelle en tête d'une partie ou d'un paragraphe d'essay**, et l'exemple
**la démontre aussitôt**. Test à faire sur chaque idée : « j'écris ce titre dans ma copie, je cite cet exemple juste après :
est-ce que le paragraphe tient ? »

## L'idée (`title` / `fr.title`)
- Un phénomène, un processus, un mécanisme, un rapport de force : jamais un cas particulier. « The Northwest Passage » n'est pas
  une idée, c'est un exemple.
- **Garder la nuance** : « la géographie, c'est ni tout noir ni tout blanc ». Elle vit dans l'idée elle-même (« mais »,
  « en partie », « surtout », « sans… », « à la fois… et… ») et, si besoin, dans le second exemple, qui peut montrer l'autre face.
  Ne pas perdre les subtilités pour gagner en netteté (ex. Ormuz : la dépendance au pétrole des importateurs **et** l'arme du
  riverain).
- Deux idées ne disent jamais la même chose.

## L'exemple (`example` / `fr.ex`)
- **Un ou deux exemples.** Le premier : un cas nommé (lieu, événement, acteur, date) et le fait qui prouve, puis **une seule**
  phrase de lien « This shows… » / « Cela montre… ». Le second, facultatif, sur une ligne à part « Also: » / « Aussi : », court,
  sans phrase de lien.
- L'exemple peut être un événement, un fait, un chiffre, mais **aussi un exemple simple et non chiffré** qui illustre tout
  aussi bien (Apple conçoit aux États-Unis et assemble en Asie). Choisir le fait qui prouve, pas tous les faits.
- **Un même exemple peut servir plusieurs fois, sous des aspects différents** (Malacca : la dépendance à plusieurs échelles
  dans une idée, le regard des riverains dans une autre ; Huizhou 19-6 : l'indépendance pétrolière, puis la richesse qui rend
  les îles disputées).
- Exemple pris hors des faits du site : « Complementary example: » / « Exemple complémentaire : », et vérifiable.
- Jamais de tableau de chiffres sans lieu, de renvoi à une vidéo, un document, une étude de documents, une diapositive, ni de
  mention du cours, de la classe ou du professeur.

## Le plan
- **Un thème de géographie = ses grandes parties (I, II, III…), sans sous-parties** (Cengiz, 04/12/2026 : « 1, 2, 3, 4, 5, ça
  suffit largement » ; une sous-partie comme « The Northwest Passage » est un exemple en elle-même). Champ `num` = « I », « II »…
- Les schémas, cartes et études de documents se rangent **après l'idée qu'ils illustrent** (champ `schemas` de l'idée), plus
  à la fin de la partie.

## Ce qui reste
- `text` / `fr.text` : l'explication **dit pourquoi l'idée est vraie** (le mécanisme, la cause), avec le vocabulaire géographique,
  **sans aucun chiffre** (10/12/2026, Cengiz : « les données chiffrées sont réservées à l'exemple, pas l'explication ; dans
  l'explication, il faut que tu expliques pourquoi tu affirmes l'idée principale »). Seuls restent des noms propres qui
  contiennent un chiffre (Covid-19, COP15). Les chiffres utiles passent dans l'exemple ou dans sa ligne « Also: » / « Aussi : »
  (un chiffre demandé par le quiz doit rester dans le titre, l'exemple ou un schéma de l'idée), les autres restent dans les
  schémas et études de documents rangés après l'idée, ou disparaissent.
- Les renvois du quiz (`QCM_REFS`, `"G1|partie|idée"`) suivent les indices : toute fusion ou tout déplacement d'idée oblige à les
  recalculer ; les clés des cartes « Par cœur » changées s'inscrivent dans `outils/par-coeur/cles-anciennes.json` (nouvelle clé →
  ancienne) pour garder la progression.
- Français : même sens que l'anglais, typographie française (U+00A0 avant : et dans « », U+202F avant ; ? !). Pas de tiret
  cadratin d'incise, pas de phrase d'accroche.

## Comment G1 a été refait (04/12/2026)
Écrit par une seule main, partie par partie (pas de sous-agents), d'après le pilote validé ; Cengiz relit et corrige. Les
quatorze sous-parties sont devenues cinq parties (I : 18 idées, II : 14, III : 7, IV : 8, V : 14) ; trois paires d'idées qui se
répétaient ont été fusionnées (définition de la mondialisation et poids du commerce maritime ; ouverture des routes arctiques
et présentation du passage du Nord-Ouest ; ressources halieutiques et poids de l'économie maritime en France).

## Explications sans chiffres (10/12/2026)
Les 61 explications de G1 réécrites par une seule main (scripts de travail non versionnés) : chacune dit pourquoi l'idée est vraie,
sans chiffre ; titres inchangés, donc `QCM_REFS` et les clés « Par cœur » aussi ; lignes « Also » / « Aussi » refaites pour
porter les chiffres que le quiz demande (part de la flotte, Suez, convention de 1982, Malacca, piraterie, ZEE française,
66 ports, économie maritime, aires marines protégées…).
