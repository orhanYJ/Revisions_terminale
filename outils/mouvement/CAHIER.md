# Couche de mouvement des spécialités : cahier des charges

Demande (08/12/2026) : « de belles animations dans tous les sites de spécialités, à la manière de SVT ou PC ; des animations partout, pas de coupure brute entre avant qu'on clique quelque part et l'écran d'après avoir cliqué ». Sites : `maths` (CQFD), `ses` (Faits & Courbes), `hggsp` (Ligne rouge), `hlp` (Ex libris), `nsi` (import bac).

## Architecture

- `outils/mouvement/moteur.js` + `moteur.css` : moteur commun (lis son commentaire de tête). Il assure déjà :
  A. changement de page (hashchange) dans une transition de vue (`document.startViewTransition`) : `html[data-mv="page"|"onglet"]` et `html[data-mv-sens="avant"|"arriere"]` pendant la transition ; capture de la page **entière** (root, taille de l'écran) ;
  B. cascade des premiers blocs visibles de la page ; C. blocs révélés au défilement (`blocs`) ;
  D. après un clic, nœuds ajoutés qui apparaissent, hauteur qui glisse, et fondu enchaîné d'une « zone » dont le contenu est remplacé (copie fantôme `.mv-fantome` de l'ancien contenu, posée dans le même parent) ;
  E. `<details>` qui s'ouvrent et se referment en douceur.
- `outils/mouvement/sites/<site>.js` : `window.MOUV_SITE = { main, blocs, zones, zonesHors, exclure, detailsExclus, cascade, duree, entree, apparait, revele, disparait, typePage(avant, apres, type), apres(main, type), depart() }` (clés lues par le moteur ; `entree`, `apparait`, `revele`, `disparait` sont des images clés WAAPI). Tu peux y ajouter ton propre code de signature (écouteurs, petites animations), exécuté avant le moteur : ce qui a besoin de `window.MOUV` ou du DOM attend `DOMContentLoaded`.
- `outils/mouvement/sites/<site>.css` : ajoutée après `moteur.css` ; c'est là que la transition de vue prend l'identité du site (`::view-transition-old(root)`, `::view-transition-new(root)`, selon `html[data-mv=…]` et `html[data-mv-sens=…]`) et que vont les autres animations CSS de la couche.
- `python3 outils/mouvement/installer.py <site>` assemble `<site>/mouvement.js` et `<site>/mouvement.css`, pose le bloc dans `<site>/index.html` et `src/shell.html`, met à jour le `sw.js`. Relance-le après chaque modification ; pas besoin de `build.py`.

## Ce qu'on attend de chaque site

1. **Une transition de page à l'identité du site**, belle et rapide (0,35 à 0,6 s), différente pour un changement d'onglet (plus légère) et pour un retour en arrière (sens inverse). Comme la capture est l'écran entier (menu et en-tête compris, identiques avant et après), privilégie fondus, balayages par `mask-image`/`clip-path`, petits décalages ; pas de grand déplacement ni de rotation de tout l'écran.
2. **Aucune coupure brute** après un clic : parcours tous les écrans du site (accueil, chapitre et chacun de ses onglets, QCM — bonne et mauvaise réponse, question suivante, score —, flashcards, exercices et corrigés dépliables, entraînement, épreuve, ressources, recherche, menu sur téléphone, thème clair / sombre) et vérifie que chaque changement est animé, par le moteur ou par ta signature. Règle `zones`, `blocs`, `exclure`, `cascade` en conséquence.
3. **Une signature propre au site**, dans l'esprit de son identité (voir `.claude/CLAUDE.md`, §4 « Spécialités ouvertes au public », et le style du site) et de ce que font PC (`pc/motion.js`) et SVT : de petites choses vivantes qui rendent le geste satisfaisant (réponse juste ou fausse au QCM, carte retournée, titre de chapitre qui s'écrit, onglet actif qui glisse, compteur qui défile…). Regarde d'abord ce que le site anime déjà (`html.mo …` dans `outils/specialites/<site>/src/style.css` et `app.js`) : ne le refais pas, ne le contredis pas, complète-le.
4. **Sobre et léger** : seulement `transform`, `opacity`, `clip-path`, `mask` ; pas de flou ni d'ombre animés sur de grandes surfaces, pas de boucle permanente hors de l'écran ; une tablette de lycée peu puissante doit rester fluide. Tout mouvement sous `@media (prefers-reduced-motion: no-preference)` (CSS) ou derrière `MOUV.calme()` (JS) : en mode léger (`?anim=leger`), aucune animation de la couche. **Rien n'est caché en attendant une animation** (pas d'`opacity:0` posée d'avance hors d'une animation en cours).
5. Pas de texte ajouté à la page (ni phrase d'accroche, ni indication), pas de son, pas de `localStorage`.

## Limites

- Ne modifie que `outils/mouvement/sites/<ton site>.js` et `.css` (et les fichiers que l'installateur écrit pour ton site). **Ne touche ni au moteur commun, ni aux sources du site (`outils/specialites/<site>/src/`), ni aux autres sites** ; ne lance pas `build.py`. Si le moteur a un défaut ou s'il manque un point d'accroche, décris-le précisément dans ton compte rendu (avec la correction proposée) au lieu de le corriger.
- Tests : serveur local `http://localhost:8799/` (déjà lancé ; sinon `python3 -m http.server 8799` depuis la racine du dépôt), Playwright avec `serviceWorkers: 'block'`. À 390 px et 1280 px, clair et sombre, `?anim=leger`, `reducedMotion: 'reduce'` : aucune erreur de console, aucun débordement horizontal, aucun élément qui reste invisible ou décalé après l'animation, aucune copie `.mv-fantome` qui traîne, aucun clignotement. Captures en cours d'animation pour juger du rendu (regarde-les). Range tes scripts de test dans `/tmp/claude-0/-home-user-Revisions-terminale/fff42ffb-84de-5a16-bbb0-8b71652759ff/scratchpad/mv-<site>/`.
- `node --check` sur `outils/mouvement/sites/<site>.js` et `<site>/mouvement.js`.

## Compte rendu

Court, en français : ce que fait la transition de page, la liste des écrans vérifiés et de ce qui les anime, la signature, les mesures de fluidité si tu en as, ce qui reste abrupt et pourquoi, les défauts du moteur relevés.
