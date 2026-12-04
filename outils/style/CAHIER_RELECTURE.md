# Relecture avant envoi aux professeurs (décembre 2026)

Les sites vont être montrés aux professeurs de la classe. Le contenu doit être exact, écrit sobrement, et ne pas
donner l'impression de corriger leurs documents. Ce cahier vaut aussi pour tout nouveau texte.

On ne retire pas l'information : on la rend juste et sobre. On n'ajoute aucun contenu nouveau (règle du « content gate »).

## 1. Exactitude (priorité absolue)

- **Citations** : toute phrase entre guillemets attribuée à un auteur doit être exacte, au mot près, dans une traduction
  courante, et attribuée à la bonne œuvre. Vérifier sur une source fiable (Wikisource, édition de référence, site
  institutionnel). Si elle ne se vérifie pas :
  - c'est un résumé : retirer les guillemets et le dire comme une idée (« Pour Platon, le désir est manque »), ou garder
    le badge « ≈ paraphrase » s'il existe ;
  - c'est une attribution douteuse : corriger l'auteur, ou écrire « attribué à… » ;
  - c'est introuvable : la retirer plutôt que la laisser.
- **Dates, chiffres, noms, définitions** : vérifier ceux du contenu (pas besoin de tout revérifier deux fois quand une
  note du dépôt dit que c'est déjà fait ; s'appuyer sur la section du site dans `CLAUDE.md`, §4 et §9 « Encore à vérifier »).
- **Cohérence interne** : un même fait doit avoir la même valeur partout (cours, QCM, fiches, cartes « Par cœur »).
  La réponse donnée juste dans un QCM doit être juste.
- Chaque correction est notée dans le compte rendu (avant → après, source).

## 2. Style : ce qui fait « texte de machine »

À retirer ou réécrire, dans le texte affiché (pas dans le code) :

- **Mots gonflés** : essentiel / crucial / fondamental / véritable / incontournable / clé (adjectif d'emphase : « un rôle clé »,
  « la notion clé ») / fascinant / puissant / riche / « au cœur de » / « jouer un rôle majeur ». En anglais : crucial, key
  (emphase), pivotal, delve, tapestry, testament, underscore(s), highlight(s) (au sens « souligne »), showcase, realm,
  landscape (figuré), multifaceted, nuanced (en remplissage), « serves as », « a powerful », « In essence », « Ultimately, »
  en tête de phrase à répétition, « It's not just X, it's Y ». Garder un mot quand il est juste et technique (« acide
  aminé essentiel », « key issue », « Key Terms », « poignant » dans une vraie analyse littéraire bien argumentée).
- **Tournures** : « Il est important de noter que », « Retiens bien », « N'oublie pas », « Pas de panique », « En somme »,
  « Bref, », « Autrement dit » répété, « Ce n'est pas X, c'est Y » utilisé comme effet, « non seulement… mais aussi »
  en série, questions rhétoriques suivies de leur réponse (« Pourquoi ? Parce que… ») quand elles ne servent à rien,
  listes systématiques de trois adjectifs, phrases de transition qui annoncent ce qui suit.
- **Ponctuation et signes** : points d'exclamation (sauf citation ou exemple de langue), emojis décoratifs dans le texte
  et les titres (un emoji qui sert d'icône à un type d'encadré récurrent peut être remplacé par l'icône ou le libellé du site,
  ou gardé s'il est vraiment fonctionnel ; jamais d'emoji dans une phrase), flèches « → » en remplacement d'un verbe
  dans des phrases rédigées (elles restent dans les schémas, chaînes causales et listes télégraphiques), gras semé sur
  des mots ordinaires.
- **Ton** : pas d'encouragement, de félicitations, de motivation ; pas de « tu vas voir », « facile », « simple comme… ».
  Le tutoiement reste. Phrases de longueurs variées ; ne pas aligner des blocs tous bâtis pareil quand le contenu diffère.
- Les règles déjà en place restent : pas de phrase d'accroche ni de phrase qui décrit la page, pas de tiret cadratin
  d'incise (`outils/style/tirets.py`), aucune information personnelle, aucun renvoi à « le cours », « le diaporama »,
  « en classe ».

Ne pas toucher : citations d'œuvres (texte cité), exemples de langue (italien, anglais) quand ils montrent une tournure,
noms propres, code, contenu des vidéos (`serie/`), voix.

## 3. Relation au professeur

Le site reprend la matière d'un cours. Le professeur ne doit pas y lire qu'on corrige ses documents.

- Retirer toute formulation qui présente un document de la classe comme fautif : « la correction indique… (les bases
  disent…) », « la diapositive date… : en réalité… », « le corrigé dit 90 % », « coquille du document », « erreur du
  diaporama », « l'exposé des élèves contenait des erreurs ». **Énoncer simplement le fait juste**, sans commentaire.
  Si deux sources sérieuses donnent deux valeurs, le dire sobrement sans désigner le document de la classe (« selon les
  sources, 37,3 % ou 37,4 % »).
- Les erreurs d'un **manuel publié** (Lelivrescolaire, Hachette…) ou d'un corrigé de bac public peuvent rester signalées,
  en une ligne neutre (« Le corrigé du manuel donne 110 dB ; le calcul donne 112 dB »).
- « Réponse proposée », « proposition » pour une réponse que le site construit : garder, c'est honnête.
- Pas de passage qui recopie mot pour mot un long texte de professeur (corrigé, diapositive) : reformuler si c'est le cas,
  sans changer le sens.

## 4. Contrôles avant de rendre

- `node --check` sur tous les scripts inline modifiés (procédure de `CLAUDE.md` §8) ; pour un site React précompilé, même chose.
- `python3 outils/par-coeur/build.py <site>` doit passer (ses extracteurs comparent certaines phrases à la page :
  s'il échoue parce qu'une phrase a changé, mettre à jour l'extracteur `outils/par-coeur/sites/<site>.py`).
  Si la clé `k` d'une carte change, ne pas modifier `outils/par-coeur/cles-anciennes.json` : donner dans le compte rendu
  la paire « clé nouvelle → clé ancienne ».
- Capture Playwright de quelques pages modifiées (téléphone 390 px, clair et sombre) : rien de cassé.
- Sites bilingues : la même correction dans les deux langues.
