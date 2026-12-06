# « Par cœur » — cahier des charges d'un site

« Par cœur » est l'appli d'apprentissage par cœur intégrée à chaque site de révision (bouton dans l'en-tête, calque plein écran dans un Shadow DOM). Même mécanique partout : paquets de cartes nouvelles, révisions espacées (boîtes de Leitner), XP, niveaux, mascotte, compte Google commun à tous les sites (profil, synchronisation). **Chaque matière a sa propre identité visuelle et sa propre mascotte** : il ne doit y avoir aucune ressemblance frappante entre deux matières, ni avec Wordsmith (`vocab/`) ou Pouls (`medecine/`) (style « autocollant » à contours épais et ombres pleines : c'est le style de base du moteur, à remplacer).

Lire d'abord `CLAUDE.md` (racine) : règles du projet, section du site concerné, section « Par cœur ».

## Ce qu'on fait pour un site

1. `outils/par-coeur/sites/<site>.py` : l'**extracteur** (modèle : `sites/pc.py`). Il expose `NOM`, `SOURCE` (chemin de l'`index.html`), `CONFIG` et `extraire(html)`.
2. `outils/par-coeur/skins/<skin>/` : l'**identité** : `style.css`, `mascotte.svg`, `mascotte.json` (`{"nom": "…"}`).
3. Construire et tester : `python3 outils/par-coeur/build.py <site>` (écrit `<site>/par-coeur.js`, `<site>/par-coeur-data.js`, le bloc dans `index.html`, le précache et le cache du `sw.js`). **Toujours passer le nom du site** (plusieurs sites sont construits en parallèle).

Ne pas modifier : `moteur.js`, `style.css` (base), `build.py`, `commun.py`, `outils/compte/`, `commun/`, les fichiers d'un autre site, `CLAUDE.md`, ni le `sw.js` à la main. Ne pas faire de commit. Si le moteur doit changer, le dire dans le compte rendu.

## Règles de contenu (impératives)

- **Seulement ce qui est déjà publié sur le site** (le site ne contient que ce qui a été vu en cours) : on transforme, on n'invente pas. Un chapitre ou une partie en attente (placeholder) ne donne aucune carte.
- **Aucune information personnelle** : ni prénom d'élève, ni nom de professeur, ni établissement, ni « le cours », « le prof ». Contenu énoncé directement.
- **Droit d'auteur** : citations courtes seulement (une ou deux phrases), comme dans les banques de citations des sites.
- Exactitude : chaque carte doit dire ce que dit le site. Si le site contient une erreur manifeste, ne pas la reproduire en carte et la signaler dans le compte rendu.
- Cartes **utiles à savoir par cœur** pour le bac : pas de remplissage. Question précise, réponse courte et nette ; le détail va dans `x`.
- Interface en français ; contenu dans la langue de la matière (DNL et ACL en anglais).

## Format des données (rendu par `extraire`)

```
{ "nom": "Histoire-géo (DNL)", "css": "règles CSS du site utiles au rendu des cartes (facultatif)",
  "liens": [ {"ancre": "sélecteur CSS", "unite": "id d'unité", "texte": "Apprendre ce chapitre par cœur", "sous": "…", "place": "apres|avant|dans"} ],
  "unites": [ { "id": "h1", "titre": "Chapitre 1 — …", "court": "Titre court", "paquets": [ {"titre": "…", "cartes": [ CARTE, … ]} ] } ] }
```
Utiliser `commun.paquets([(titre_du_groupe, [cartes]), …])` pour faire les paquets (6 cartes, petits groupes fusionnés). Une unité = un chapitre (ou une œuvre, une notion…).

CARTE (champs autorisés, `build.py` refuse les autres) :

| champ | rôle |
|---|---|
| `k` | **clé stable et unique** (ex. `"h1|date|Wall Street Crash"`) : la progression y est attachée, ne pas la changer ensuite |
| `t` | étiquette du type (« Date », « Définition », « Key term », « Citation »…) |
| `q` | question (HTML court) |
| `qq` | consigne (« When? », « Quelle est la définition ? »…) |
| `r` | réponse (HTML), courte |
| `x` | détail montré après la réponse (HTML, facultatif) |
| `g` | groupe : les cartes d'un même groupe servent de mauvaises réponses au QCM (même nature de réponse : des dates entre elles, des définitions entre elles…) et à l'exercice « relier » |
| `fr` | complément en français (DNL, ACL) : texte montré dans un volet « En français » |
| `inv` / `qqi` | la carte peut aussi être posée à l'envers (réponse → question), avec la consigne `qqi` |
| `date` / `dl` / `ev` | date triable (nombre `AAAA.MMJJ`, ex. 1939.0901) → exercice « remettre dans l'ordre » ; `dl` = date affichée courte, `ev` = libellé court de l'événement |
| `cit` | texte exact d'une citation → exercice « citation à trous » (`q` = qui parle / où, `r` = localisation) |
| `pts` | liste de 3 à 6 points clés → exercice « réponse détaillée » (l'élève coche ce qu'il avait dit) ; `r` = phrase d'amorce |
| `qc` / `rc` | versions courtes (≤ 110 caractères) de q et r pour l'exercice « relier » (sinon q / r s'ils sont courts) |

Exercices produits par le moteur : découverte, QCM à 4 réponses (même `g`), carte de tête (ou `cit` → trous, `pts` → points clés), relier (4 cartes d'un même `g`), remettre dans l'ordre (cartes à `date`), carte à l'envers (`inv`). Réponse tapée (environ 2 fois sur 3 à la place de la carte de tête) pour les groupes à réponse courte et précise : sens direct pour `g` = `date`, `auteur`, `qui`, `poeme`, `oeuvre`, `issue` ; sens inverse (cartes `inv`) pour `def`, `def1`…`def4`, `definition`, `oral-def`, `terme`, `concept`, `personne`, `perso`, `oeuvre` ; réponse en texte brut de 30 caractères au plus (voir le commentaire « RÉPONSE TAPÉE » de `moteur.js`). Un nouveau groupe de ce genre s'ajoute à `TAPE_DIRECT` / `TAPE_INVERSE`.

## CONFIG

```python
CONFIG = {
  "couleurs": {   # valeurs CSS, de préférence les variables du site (mode sombre suivi)
    "fond": "…", "fond2": "…", "encre": "…", "encre2": "…", "trait": "…",
    "acc": "…", "acc-fonce": "…", "sur-acc": "…", "vert": "…", "rouge": "…" },
  "polices": {"texte": "…", "titre": "…"},       # familles déjà chargées par la page (@font-face du document)
  "bouton": {"avant" | "apres" | "dans": "sélecteur", "classe": "classes du site", "libelle": "Par cœur",
             "flottant": "right:16px;bottom:90px"},   # flottant = position si aucun en-tête n'est trouvé
  "css_hote": "",   # retouches de l'en-tête du site pour que le bouton tienne à 360 px
  "skin": "<skin>",
}
```
Les noms de couleurs internes (`--fond`, `--encre`, `--acc`, `--vert`, `--rouge`…) sont distincts de ceux du site : **ne jamais écrire `"vert": "var(--vert)"`** (boucle). Le bouton est reposé automatiquement si le site (React) redessine son en-tête.

## Identité (`skins/<skin>/`)

- `style.css` est ajoutée **après** la feuille de base, dans le Shadow DOM : elle redéfinit tout ce qu'il faut pour une identité propre (formes, bordures, ombres, textures, typographie, couleurs, mouvements). Classes du moteur : `.voile` (calque), `.barre`, `.rond`, `.b-titre`, `.pastille`, `.prog`, `.combo`, `.ecran`, `.tete`, `.bulle`, `.actions`, `.btn` (`.acc`, `.grand`, `.large`, `.ok`, `.ko`, `.petit`), `.ailleurs`, `.stats`, `.sec`, `.unite`, `.u-tete`, `.u-jauge`, `.noeuds`, `.noeud` (`.fait`, `.acq`, `.prochain`), `.n-t`, `.profil`, `.p-niv`, `.jauge`, `.compte-pq` et `.cpt-*` (carte Compte), `.etape`, `.carte` (`.decouvre`, `.flash`), `.ctx`, `.q`, `.qq`, `.r`, `.x`, `.fr-pli`, `.cit`, `.trou`, `.tuiles` / `.tuile`, `.pts`, `.opts` / `.opt` (`.bien`, `.faux`, `.lettre`), `.ordre-el` / `.rang`, `.relier` / `.rel` (`.sel`, `.paire`, `.non`), `.tape` / `.saisie` (réponse tapée : `.juste`, `.presque`, `.faux`), `.pied` (`.ok`, `.ko`), `.retour`, `.bilan`, `.gains` / `.gain`, `.niveau-up`, `.confettis`, `.xp-vol`. Lire `outils/par-coeur/style.css` pour la structure.
- Variables disponibles : `--fond --fond2 --encre --encre2 --trait --acc --acc-fonce --sur-acc --vert --rouge --f-texte --f-titre` (et toutes les variables du site, héritées). Le mode sombre du site doit rester lisible (contraste AA).
- Mouvement : seulement sous `@media (prefers-reduced-motion: no-preference)` ; rien n'est caché en attendant une animation.
- `mascotte.svg` : `<svg viewBox="0 0 120 132" aria-hidden="true">…</svg>`, **originale** (pas un personnage existant), liée à la matière, couleurs par variables (`var(--acc)`, `var(--trait)`…) pour suivre le mode sombre. Classes obligatoires, que la feuille de base montre ou cache selon l'humeur : `b-yeux` (yeux ouverts), `b-yeux-joie`, `b-yeux-dort`, `b-sourire`, `b-ouverte` (bouche ouverte, joie), `b-moue` (tristesse), `b-zzz` (texte « z » du sommeil), `b-fete` (accessoire montré à l'accueil et aux fêtes) ; les autres formes avec des classes propres préfixées `m-`, stylées dans `style.css`. Elle doit rester lisible en 44 px (retours) comme en 140 px (bilan). Le texte d'accueil la présente : « Je suis <nom>. »

## Tests avant de rendre

- `python3 outils/par-coeur/build.py <site>` sans erreur ; `node --check <site>/par-coeur.js`.
- Le serveur local tourne (`http://localhost:8765/`, sinon `python3 outils/serie-philo/serveur.py &`). Playwright (déjà installé) : contexte `serviceWorkers: 'block'`, 390 × 820 et 360 px : le bouton est dans l'en-tête et ne le fait pas déborder (`document.documentElement.scrollWidth` égal à la largeur), les liens apparaissent dans les chapitres, l'appli s'ouvre, un paquet complet se joue (tous les types d'exercices présents), le bilan, le profil ; aussi en mode sombre du site. Aucune erreur de console. Les éléments du calque sont dans le Shadow DOM de `#par-coeur` (`page.locator('#par-coeur').locator('.btn')`).
- Captures à `deviceScaleFactor: 1`, dans `/tmp/claude-0/…/scratchpad/<site>/` ; les regarder.
- Relire un échantillon de cartes contre le site.

## Compte rendu

Fichiers créés ; nombre de cartes par unité et par type ; poids de `par-coeur-data.js` ; l'identité et la mascotte en deux phrases ; les chemins de deux ou trois captures ; les erreurs du site repérées ; ce qui n'a pas pu être fait.


## Cartes réservées (06/12/2026)

`"rs": 1` : carte invisible sans l'espace réservé (`hub-reserve`), par exemple une carte d'analyse d'ACL. `"xrs": 1` : la carte reste, mais son détail `x` (et `xfr`) est retiré sans l'espace réservé. Le moteur les filtre au chargement (`filtrerReserve`). Ne jamais changer la clé `k` pour cela.
