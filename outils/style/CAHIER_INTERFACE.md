# Passe « texte d'interface sobre » (08/12/2026)

Dépôt : /home/user/Revisions_terminale (sites de révision statiques, PWA). Lis d'abord `.claude/CLAUDE.md` en entier
(règles permanentes, carte du dépôt, section de tes sites). Demande d'Orhan, mot pour mot ou presque :

> « Sur toutes les phrases de description, d'information, enlève vraiment les inutiles. Par exemple sur l'index
> principal il y a marqué "Glisse ou touche une carte" : pas nécessaire, on sait comment ça marche. En parallèle, tu
> vas enlever tous les points finaux : ce n'est pas du tout naturel. Quand tu dis un truc utile, par exemple pour
> installer l'application, la petite phrase au-dessus du bouton, rends-la naturelle et ne mets pas de point à la fin.
> Et ça sur tous les sites. »

## Ce que tu fais, uniquement sur le TEXTE D'INTERFACE de tes sites

Texte d'interface = tout ce qui entoure le contenu de révision : indications d'usage, notes sous un bouton ou un champ,
messages vides (« Aucun résultat »), messages d'état et d'erreur, toasts, bulles d'aide, `placeholder`, `title`,
légendes de commandes, textes des écrans d'accueil d'une appli, bilans de séance, phrases des mascottes, encarts
d'installation, de compte, de réglages, bandeaux « En travaux », lignes d'avancement.

1. **Supprimer les indications inutiles** : toute phrase qui explique un geste ou une commande évidente (« Glisse,
   ou touche une carte sur le côté », « Clique sur une carte pour la retourner », « Choisis un chapitre ci-dessous »,
   « Touche une question pour voir la réponse », « Utilise les flèches pour naviguer »), qui décrit la page ou ce qu'on
   va y faire, qui répète le libellé d'un bouton, ou qui encourage. Supprimer aussi le balisage, le CSS et le JS qui
   ne servaient qu'à elle (sans casser un script qui la référence : vérifier les `getElementById`, `querySelector`).
   **Garder** ce qui apprend quelque chose qu'on ne devine pas : format et barème d'épreuve, méthode, signalements
   (« Exercices inventés », « D'après des sujets du bac », hors programme, erreur d'un manuel), une contrainte réelle
   (« Hors ligne, la synchronisation reprend au retour du réseau »), un message d'erreur utile.
2. **Plus de point final** sur le texte d'interface : une phrase ou un petit bloc de phrases d'interface ne finit pas
   par « . ». Garder les points à l'intérieur d'un bloc de plusieurs phrases (« Code faux. Réessaie »), garder « ? »,
   « … », les abréviations (« etc. », « p. 12 », « env. »). Pas de point d'exclamation non plus (règle existante).
3. **Rendre naturel** ce qui reste : phrase courte, tutoiement, comme on le dirait à voix haute, sans tournure de
   notice (« Il est possible de… », « Afin de… », « Veuillez… »). Exemple de la page d'accueil :
   avant « Chaque matière s'installe aussi comme une appli sur ton téléphone : ouvre-la, va dans **Profil** et touche
   « Installer l'application ». » → après « Chaque matière s'installe aussi en appli : ouvre-la, puis Profil ›
   Installer l'application ».
4. Sites en anglais (DNL, ACL, Red Pen…) : même chose en anglais, et en français dans les traductions FR. Garder la
   parité FR / EN.

## Ce que tu ne touches PAS

- Le **contenu de révision** : cours, idées, exemples, définitions, explications, corrigés, énoncés et explications de
  QCM, flashcards, fiches, résumés, analyses, citations, méthode rédigée, notes d'oral. Ses points restent.
- Les pages de texte suivi (À propos, Confidentialité, Mentions légales, guides de méthode rédigés) : ce sont des
  paragraphes, leurs points restent.
- Les **titres et textes qui servent d'identifiant** : titres de citations, de scènes, de chapitres et de parties
  (empreintes de « Mon analyse »), questions et réponses des cartes « Par cœur » (clés), énoncés anglais des QCM de la
  DNL (`QCM_REFS`), identifiants, ancres, clés de `localStorage`.
- Les vidéos (`*/serie/*.data.js`, scripts `outils/serie-*`), les animations (`*/anim/*.html`, `dnl/cartes/`), les
  fiches PDF.
- Les fichiers communs à tous les sites (`commun/`, `*/assistant.js`, `*/par-coeur.js`, `*/par-coeur-data.js`,
  `*/mouvement.js`, `retour.js`, `compte.js`, `analyse.js`) et les blocs `<!-- retour:… -->`, `<!-- compte:… -->`,
  `<!-- par-coeur:… -->`, `<!-- analyse:… -->`, `<!-- leger:… -->`, `<!-- apercu:… -->`, `<!-- reserve:… -->`,
  `<!-- mouvement:… -->` des pages : une autre personne s'en occupe. Ne lance **aucun** installateur de
  `outils/retour`, `outils/compte`, `outils/analyse`, `outils/leger`, `outils/apercu`, `outils/mouvement`,
  `outils/reserve`, `outils/demenagement`, ni `outils/par-coeur/build.py` (sauf s'il est appelé tout seul par un
  `build.py` de spécialité).
- Pas de `git commit` ni de `git push` : la session qui t'a lancé s'en charge.

## Méthode

- Sites générés : modifier les sources (`outils/specialites/<site>/src/`, `outils/medecine/modele/`, `outils/vocab/…`)
  puis relancer leur générateur ; jamais d'édition directe de la page générée.
- Gros fichiers : éditions ciblées (Edit, ou script Python à ancre unique avec `assert texte.count(ancre) == 1`). Pour
  repérer les candidats : chercher les chaînes entre guillemets et les nœuds texte qui finissent par `."`, `.'`,
  `.</p>`, `.</small>`, `.</span>`, `.</div>`, `.<\/`… et trier à la main interface / contenu. Dans le doute, c'est
  du contenu : n'y touche pas.
- Contrôle : `node --check` sur chaque script modifié (voir §8 de CLAUDE.md pour les scripts en ligne), puis un rendu
  Playwright (Chromium déjà installé, `require('playwright')`) de l'accueil et d'un ou deux écrans touchés, sans erreur
  de console. Monte le nom de cache du `sw.js` de chaque site modifié (et `?v=` d'un fichier annexe modifié).
- Juste avant de finir, re-vérifie par `grep` que tes modifications sont toujours dans les fichiers (une autre
  personne lance des installateurs sur les mêmes pages ; si l'une a disparu, refais-la).

## Ton rapport (court)

Par site : les phrases supprimées (citées), le nombre de points finaux retirés, les phrases réécrites (avant → après),
les caches montés, les contrôles faits. Signale ce que tu n'as pas osé toucher.
