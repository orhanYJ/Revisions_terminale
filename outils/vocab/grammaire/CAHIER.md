# Cahier des charges — la grammaire de Wordsmith

Wordsmith (`vocab/`) est une appli quotidienne de vocabulaire anglais pour un élève de Terminale francophone, niveau B1+ / B2 qui vise C1. Elle intègre une partie grammaire : **un point de grammaire nouveau par jour** (une fiche de règle, puis trois exercices), puis des **révisions espacées** (1, 3, 7, 14, 30 jours), où le point revient sous la forme d'**un seul exercice tiré au hasard** parmi ses huit. Chaque exercice doit donc tenir seul, sans la fiche sous les yeux.

Le programme (ordre, niveau, contenu attendu de chaque point) est dans `programme.py`. Le « contenu » de chaque point dit ce qu'il faut couvrir : **tout ce qui y est listé doit apparaître dans la fiche ou dans les exercices.**

## Format

Un fichier JSON par lot : `lot-A.json`, `lot-B.json`… = un tableau d'objets, un par point, dans l'ordre de `programme.py`.

```json
{
  "id": "pp-preterit",
  "titre": "Present perfect ou prétérit ?",
  "accroche": "Un moment passé et terminé → prétérit. Un lien avec maintenant → present perfect.",
  "regle": [
    "<b>Prétérit</b> (<i>I lost, she went</i>) : l'action est datée dans un passé terminé — <i>yesterday, last week, ago, in 2019, when I was young</i>.",
    "<b>Present perfect</b> (<i>have/has + participe passé</i>) : pas de moment précis, mais un lien avec le présent — expérience (<i>I've been to London</i>), résultat visible (<i>I've lost my keys</i> : je ne les ai pas), période pas finie (<i>today, this week, so far</i>).",
    "Une question en <i>When…?</i> ou <i>What time…?</i> appelle toujours le prétérit."
  ],
  "exemples": [
    { "en": "I [[lost]] my keys yesterday.", "fr": "J'ai perdu mes clés hier." },
    { "en": "I [[have lost]] my keys: I can't get in.", "fr": "J'ai perdu mes clés : je ne peux pas rentrer." },
    { "en": "[[Have]] you ever [[been]] to Scotland?", "fr": "Tu es déjà allé en Écosse ?" }
  ],
  "piege": {
    "faux": "Yesterday I have lost my keys.",
    "vrai": "Yesterday I lost my keys.",
    "pourquoi": "Le passé composé français (« j'ai perdu ») se traduit par un prétérit dès que le moment est passé et précisé."
  },
  "exos": [ … huit exercices, voir ci-dessous … ]
}
```

### La fiche

- `titre` : recopié de `programme.py`.
- `accroche` : l'idée en une phrase en français (160 caractères au plus).
- `regle` : 2 à 5 puces en français, claires et courtes (40 mots au plus chacune), qui couvrent le contenu du point. Seules balises permises : `<b>` et `<i>` (exemples anglais en `<i>`). Pas de jargon inutile ; quand un terme technique sert (participe passé, auxiliaire), il est employé simplement.
- `exemples` : exactement 3 phrases anglaises naturelles, la structure étudiée entre `[[ ]]`, avec leur traduction française naturelle.
- `piege` : l'erreur typique d'un francophone sur ce point (`faux`), la phrase corrigée (`vrai`), et pourquoi en une phrase (`pourquoi`). Pas de balises dans `faux` / `vrai`.

### Les huit exercices (`exos`), dans cet ordre

**3 × `choix`** (choisir la bonne forme) :
```json
{ "t": "choix", "q": "I ___ in this town since 2019.", "o": ["have lived", "live", "am living", "lived"], "r": 0, "ex": "Depuis + point de départ (since 2019) → present perfect, jamais le présent." }
```
- `q` contient `___` exactement une fois ; `o` : 3 ou 4 options distinctes ; `r` : indice (à partir de 0) de la **seule** bonne réponse. Varie la position de la bonne réponse d'un exercice à l'autre (pas toujours 0).
- Les mauvaises options sont des erreurs plausibles de francophone, mais **indiscutablement fausses** dans ce contexte. Si une option pourrait se défendre (anglais américain, oral familier, autre sens), change la phrase.

**2 × `faute`** (trouver la faute en touchant le mot) :
```json
{ "t": "faute", "q": "Yesterday I {have lost} my keys.", "c": "Yesterday I lost my keys.", "ex": "Yesterday date l'action dans un passé terminé → prétérit." }
```
- La phrase contient **une seule** faute, entourée d'accolades `{ }` (un ou plusieurs mots entiers, ponctuation collée laissée hors des accolades si possible). Tout le reste est parfaitement correct.
- `c` : la phrase entière corrigée. L'élève touche un mot de la phrase ; il a juste s'il touche un mot entre accolades.
- La faute porte sur le point étudié, et elle doit se voir à la lecture attentive, sans piège sur l'orthographe ou la ponctuation.

**2 × `forme`** (écrire la bonne forme) :
```json
{ "t": "forme", "q": "She ___ (not / see) him since Monday.", "r": ["hasn't seen"], "ex": "Since Monday : période qui dure jusqu'à maintenant → present perfect." }
```
- `q` contient `___` une fois et, juste après, entre parenthèses, la base à mettre à la bonne forme (verbe, adjectif, mots à ordonner…). Les mots entre parenthèses ne disent jamais la réponse toute faite.
- `r` : toutes les réponses justes. **Les contractions sont gérées par l'appli** (`hasn't` = `has not`, `I'd` = `I had` / `I would`, `it's` = `it is` / `it has`) : n'en écris qu'une forme ; ajoute seulement les vraies variantes (autre mot, autre ordre).
- Une seule forme doit convenir (sinon, liste toutes celles qui conviennent). Réponse de 1 à 5 mots.

**1 × `reecrire`** (transformer une phrase) :
```json
{ "t": "reecrire", "q": "I started living in this town in 2019.", "consigne": "Même sens, avec « since » et le present perfect.", "debut": "I", "r": ["I have lived in this town since 2019.", "I have been living in this town since 2019."], "ex": "since + point de départ, avec have lived (ou have been living)." }
```
- `consigne` : en français, précise (le mot à employer, la structure attendue).
- `debut` (facultatif) : le début imposé, pré-écrit dans le champ ; **chaque** réponse de `r` commence alors par `debut`.
- `r` : 1 à 5 réponses complètes acceptées, avec la ponctuation finale. Pense aux variantes réellement possibles (ordre, synonyme raisonnable). L'appli ignore la casse, la ponctuation, les espaces et les contractions ; elle propose aussi « J'avais bon » si l'élève est sûr d'une autre formulation.
- Phrase de 6 à 20 mots.

Pour chaque exercice, `ex` = l'explication en français, 30 mots au plus, qui dit **pourquoi** (la règle appliquée à ce cas), pas seulement la réponse.

## Qualité exigée

- **Une seule bonne réponse, sans discussion.** Relis chaque exercice comme un correcteur pointilleux : anglais britannique standard, registre écrit neutre. Une option défendable est une faute du cahier.
- Anglais naturel, idiomatique, vérifié. Orthographe britannique (*colour, realise, behaviour, travelled*).
- Phrases variées et concrètes : vie quotidienne, lycée, famille, sport, voyage, actualité, travail, sciences, et, pour les points B2 / C1, des phrases d'essay (société, histoire, littérature, environnement). Pas deux exercices sur la même phrase ; pas de reprise mot pour mot des exemples de la fiche.
- Progressivité : les exercices `choix` sont les plus simples, `reecrire` le plus exigeant.
- Les distracteurs reprennent les **calques du français** (présent avec « depuis », *depend of*, *I am agree*, *informations*, *say me*, *since three years*…).
- **Aucune** personne réelle vivante désignée de façon négative, aucune information personnelle, aucun prénom d'élève ou de professeur réel, aucune mention d'un cours, d'une classe, d'un professeur ou d'un manuel (« ton cours », « ta prof »…). Prénoms anglophones variés et neutres pour les personnages (Sam, Priya, Tom, Aisha, Ben…).
- Contenu original (pas de phrases recopiées d'un manuel ou d'un site).
- Français correct et naturel, tutoiement possible dans les explications, apostrophe droite `'`.
- JSON valide (guillemets droits, pas de virgule finale). Dans les chaînes, pas de `{` ni `}` ailleurs que pour marquer la faute dans `faute`, pas de `[[ ]]` ailleurs que dans `exemples`.

## Contrôle

Lancer `python3 outils/vocab/grammaire/integrer.py --verifier lot-X.json` : il contrôle le format (champs, nombre et ordre des exercices, `___`, accolades, indices, `debut`), puis signale les réponses visibles dans l'énoncé. Corriger jusqu'à « 0 erreur ».

## Leçons (`lecons/<id>.json`)

Une leçon par point, dans un fichier dont le nom est l'id du point. C'est ce que l'élève lit **avant** les exercices : elle doit lui permettre de trouver la règle seul. 3 à 8 écrans (`pages`), 1 à 6 blocs par écran, un titre court par écran. Ordre conseillé : l'idée (le sens, souvent avec une `frise`), la forme, les emplois un par un, les mots repères, le piège du francophone. La fiche du point (accroche, règle, exemples, piège) s'affiche après, comme écran « L'essentiel à retenir » : ne pas la recopier.

```json
{ "id": "for-since", "pages": [ { "titre": "L'idée", "blocs": [ { "t": "texte", "h": "…" } ] } ] }
```

Blocs (`t`) :
- `texte` `{h}` : un paragraphe court (3 lignes au plus sur téléphone).
- `puces` `{l: [...]}` : 2 à 5 puces.
- `tableau` `{tetes: [...], lignes: [[...]]}` : si la première tête est vide, la première colonne devient l'en-tête des lignes. 2 ou 3 colonnes (le téléphone fait 360 px).
- `exemples` `{l: [{en, fr}]}` : 2 ou 3 phrases, la forme étudiée entre `[[ ]]`.
- `frise` `{l: [{sorte, de, a, txt, rep}]}` : schéma du temps ; `sorte` = `point` (action datée), `periode` (de `de` à `a`, `a` = 0 par défaut) ou `lien` (arc qui relie `de` à maintenant) ; échelle de −4 à 1, 0 = maintenant ; `rep` = étiquette courte sous l'axe ; `txt` = la phrase, au-dessus.
- `compare` `{fr, faux, vrai, pourquoi}` : le calque du français et la bonne phrase.
- `astuce` `{h}`, `attention` `{h}` : encadrés d'une ou deux phrases.
- `verifie` `{q, o: [2 à 4], r, ex}` : question « À toi » ; `q` contient 1 ou 2 `___` ; `r` = indice de la bonne option ; `ex` = pourquoi. **Au moins deux par leçon**, sans reprendre les phrases des exercices.

Balises permises : `<b>`, `<i>`, `<sup>` ; `[[ ]]` surligne. Mêmes règles de qualité et d'anonymat que les exercices. Contrôle : `python3 outils/vocab/grammaire/integrer.py` (refuse une leçon mal formée).
