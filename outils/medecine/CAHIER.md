# Cahier des charges — contenu de l'appli « médecine »

L'appli `medecine/` aide un élève de Terminale (spé SVT et physique-chimie, **sans maths**) à prendre
de l'avance sur la première année de santé (licence portail santé, rentrée 2027). Il l'ouvre quand il a
du temps (mercredi, week-end), pas tous les jours. Il veut **apprendre du vrai contenu**, exigeant.

Les sources sont dans `outils/medecine/contenu/<id>.json` (un fichier par chapitre), reprises d'un
ancien site. `python3 outils/medecine/build.py` les injecte dans `medecine/index.html`.

## Format d'un chapitre

```json
{
  "id": "bc4", "mat": "bc", "titre": "…", "intro": "<p class=\"lead\">…</p>",
  "prerequis": [ { "t": "Titre court", "x": "Rappel en 1 à 3 phrases, autosuffisant.", "site": "svt" } ],
  "lecons": [
    {
      "titre": "Les microtubules",
      "html": "… le cours (HTML) …",
      "retenir": ["3 à 5 phrases courtes : l'essentiel de la leçon"],
      "cartes": [ { "q": "Question", "r": "Réponse courte" } ],
      "qcm": [ { "q": "À propos de … :", "p": [ ["proposition", 1, "explication"], … 5 propositions ] } ]
    }
  ],
  "examen": [ … QCM du même format, sur tout le chapitre … ],
  "signalements": ["ce que tu as corrigé ou qui te semble douteux dans le cours, avec la leçon"]
}
```

Supprimer les champs `cartes_existantes` et `entrain_existant` une fois leur contenu réparti.

## Règles

**Prérequis** (`prerequis`, 3 à 6) : ce qu'il faut savoir du lycée pour suivre le chapitre (Première et
Terminale : SVT, physique-chimie, éventuellement collège). Chaque rappel est **expliqué**, pas seulement
nommé (« Un acide cède un ion H⁺ ; une base le capte. pH = −log[H₃O⁺] : plus il est bas, plus c'est
acide. »). `site` vaut `"svt"`, `"pc"` ou `null`. Pas de maths au-delà de la 2de (l'élève n'en fait plus).

**Leçons** : une leçon = 4 à 8 minutes de lecture (environ 1 500 à 7 000 caractères de HTML).
- Regrouper les sections trop courtes avec leur voisine (titre commun), découper les trop longues à un `<h3>`.
- **Le texte du cours ne change pas**, sauf erreur factuelle (corrigée et signalée dans `signalements`).
  Garder les classes existantes (`def`, `lead`, `ex`, tableaux…). Tout `<h2>` restant devient `<h3>`.
- `retenir` : 3 à 5 phrases, chacune une idée, chiffres et mots clés compris.

**Cartes** (`cartes`, 6 à 12 par leçon, davantage pour une leçon de pure mémoire, ex. les 20 acides aminés) :
- une seule chose demandée par carte ; réponse de 30 mots au plus (une liste courte est permise) ;
- **tout est dans le texte de la leçon** : rien d'ajouté ;
- variées : définition, chiffre ou ordre de grandeur, comparaison (A ≠ B), mécanisme (« pourquoi… ? »),
  exemple clinique, piège classique, classement, « citez les trois… » ;
- formulée pour être répondue sans voir le cours (pas de « selon le texte », « dans cette leçon ») ;
- reprendre les cartes de `cartes_existantes` en les rangeant dans la bonne leçon (corriger si besoin).

**QCM** (format concours : 5 propositions, de 1 à 5 vraies, chacune `[texte, 1 ou 0, explication]`) :
- 2 ou 3 par leçon (`qcm`), sur cette leçon seulement ; reprendre les questions de `entrain_existant`
  dans la leçon qui leur correspond (ou dans `examen` si elles croisent plusieurs leçons) ;
- `examen` : garder les 9 QCM existants (corriger si besoin), en ajouter jusqu'à 12 au total ;
- **explication obligatoire pour chaque proposition fausse** (ce qui est vrai à la place), conseillée
  pour les vraies quand elle apprend quelque chose ;
- pièges réalistes (inversion, mauvais chiffre, mauvais organite), pas de mots qui trahissent la réponse
  (« toujours », « jamais » uniquement quand c'est le sujet) ; pas d'énoncé négatif ;
- varier le nombre de propositions vraies (pas toujours 2 ou 3).

**Langue et ton** : français clair, tutoiement interdit dans les cartes et QCM (forme impersonnelle),
unités et symboles corrects (µm, Da, K⁺, Na⁺/K⁺-ATPase, 10⁻³), espaces avant `: ; ? !`.
Pas de nom de personne réelle autre que les savants et les maladies éponymes. Pas de mention d'un
« cours », d'un « professeur » ou de « l'ancien site ».

**Exactitude** : niveau début de première année de santé, conforme aux ouvrages de référence. En cas de
doute sur un fait du cours, le vérifier ; corriger et signaler. Ne rien inventer.

## Contrôle

`python3 outils/medecine/verifier.py [id …]` : champs, nombre de cartes et de QCM, 5 propositions dont au
moins une vraie, explication de chaque fausse, taille des leçons, HTML équilibré. Doit finir sans erreur.

## Format des leçons, version 2 (décision de l'élève, 01/12/2026)

> « Il manque cruellement d'illustrations : les images, les schémas, c'est très important, au moins sur ce que
> je n'ai pas vu en Terminale. Évite absolument les gros textes compacts. Des mots-clés, des listes, des
> bullet points. Synthétique, mais en rentrant dans les détails : synthétique sans être résumé. »

**Rien n'est supprimé du fond** : chaque fait, chiffre, mécanisme, exemple clinique et piège de la version 1
reste, reformulé en éléments courts. Ce qui change, c'est la forme.

**Règles d'écriture**
- Pas de paragraphe de plus de deux lignes (≈ 200 caractères). Le texte courant devient des listes.
- Chaque puce = une idée : **mot-clé en gras** + deux-points + détail court (chiffre, mécanisme, exemple).
  Sous-puces permises pour détailler (un seul niveau).
- Mots-clés du cours en `<strong>` ; pas de phrases d'introduction ni de transition (« Voyons maintenant… »).
- Titre de leçon inchangé (il sert d'identifiant à la progression), sauf nécessité.

**Illustrations : au moins deux par leçon, trois ou plus quand le sujet s'y prête** (l'élève, après le pilote du cœur : « tu peux même ajouter un peu plus de schémas »), en priorité sur ce qui n'est pas au
programme de Terminale. Schéma qui montre le phénomène (structure légendée, trajet, cycle, comparaison,
graphe), pas une décoration.
- Schéma SVG dessiné : `<figure class="schema"><svg viewBox="0 0 340 H" role="img" aria-label="…">…</svg>
  <figcaption>…</figcaption></figure>`. Largeur 340, texte ≥ 11 unités, `font-family="inherit"`.
  Couleurs **uniquement** par variables, pour suivre le thème clair / sombre : `currentColor` (traits, texte),
  `var(--accent)`, `var(--m2)` (ocre), `var(--m3)` (violet), `var(--m4)` (rouge : sang oxygéné, artères),
  `var(--m5)` (vert), `var(--or)`, `var(--carte)` (fond d'une forme), `var(--doux)` (légende secondaire) ;
  `fill-opacity` pour les aplats. Pas de noir, de blanc ou de couleur écrite en dur (sauf `#fff` sur un aplat
  foncé). Identifiants internes (`marker`, `pattern`) préfixés par le chapitre (`ana3-…`). Légendes reliées par
  des traits fins, sans chevauchement.
- Photo (microscopie, pièce anatomique, imagerie) quand elle apporte quelque chose qu'un schéma ne donne pas :
  `<figure class="photo"><img src="img/<chap>-<nom>.webp" alt="…" loading="lazy" width="W" height="H">
  <figcaption>Légende.<small>Auteur, licence, Wikimedia Commons</small></figcaption></figure>`.
  Fichier dans `medecine/img/`, WebP, 900 px de large au plus, moins de 120 Ko. Licence libre (domaine public,
  CC0, CC BY, CC BY-SA) ; auteur et licence toujours écrits. Recherche par la skill `image-deep-research`
  (Wikimedia Commons ; le téléchargement direct de Wikimedia renvoie souvent 429, passer par les adresses
  qu'elle donne). Pas de photo choquante inutile.

**Blocs disponibles** (styles dans `modele/ajouts.css`) :
- `<p class="accroche">` : une phrase en tête de leçon, ce qu'on va comprendre.
- `<div class="cles"><span>mot</span>…</div>` : 4 à 8 mots-clés de la leçon, juste après l'accroche.
- `<ul class="pts"><li><b>Mot-clé</b> : détail</li>…</ul>` : la liste principale.
- `<ol class="etapes"><li><b>Étape</b> : détail</li>…</ol>` : une suite d'étapes (cycle, trajet, mécanisme).
- `<div class="duo"><div><h4>A</h4><ul><li>…</li></ul></div><div><h4>B</h4><ul>…</ul></div></div>` : comparaison.
- `<div class="chiffres"><div><b>70</b><span>battements / min au repos</span></div>…</div>` : 2 à 4 chiffres clés.
- `<div class="def"><b>Définition</b>…</div>`, `.cle` (à retenir), `.piege`, `.hp` (hors programme), `.lienT`
  (lien avec la Terminale) : une ou deux phrases au plus.
- Tableaux dans `<div class="defile"><table>…</table></div>` ; `<h3>` pour les sous-parties.

**Cartes et QCM** : garder les questions telles quelles (leur texte sert d'identifiant) ; vérifier que chaque
réponse et chaque proposition reste justifiée par la nouvelle leçon. `retenir` peut être resserré.

**Contrôle visuel obligatoire** : `python3 outils/medecine/build.py && node outils/medecine/apercu.js <id>` produit
une capture par leçon en clair et en sombre (390 px) ; regarder chacune (schémas lisibles, légendes à leur place,
rien qui déborde, couleurs justes dans les deux thèmes).

## Nouveau chapitre écrit de zéro (chimie, 02/12/2026)

Mêmes règles que ci-dessus (format version 2, au moins deux illustrations par leçon), avec en plus :
- `id` = `<mat><n>` (`chim1`…), `mat` = la matière (`chim`), `titre`, `intro` (`<p class="lead">` de deux phrases au plus).
- 6 à 8 leçons de 4 à 8 minutes, du plus simple au plus précis, chacune avec `titre`, `html`, `retenir`,
  `cartes` (8 à 14), `qcm` (2 ou 3) ; `examen` de 12 QCM sur tout le chapitre ; `prerequis` (4 à 6, `site`
  vaut `"pc"` ou `"svt"` quand le rappel est dans le programme de Terminale ou de Première de ces matières).
- Niveau : début de première année de santé (licence portail santé, ex-PASS / LAS), contenu commun à toutes les
  facultés ; **aucune maths au-delà de la Seconde** (l'élève n'en fait plus) : pas de calcul de logarithme ni
  d'exponentielle à faire, les ordres de grandeur suffisent. Ce qui dépasse le niveau attendu est marqué
  « Pour aller plus loin ».
- Chaque notion abstraite reçoit un **exemple du vivant ou de la médecine** (molécule du corps, médicament,
  examen) : c'est ce qui rend la chimie utile à un futur soignant.
- Contenu original, rédigé à partir des connaissances de référence (Atkins, Clayden, Arnaud, Vollhardt) ;
  rien de recopié. `signalements` : ce qui est simplifié, ce qui varie selon les facultés, les points délicats.

## Lexique (mots surlignés et index, 02/12/2026)

Demande de l'élève : « comme en SVT, un index avec la définition des mots surlignés ». Un fichier par matière,
`outils/medecine/lexique/<mat>.json` : une liste d'entrées

```json
{ "id": "mitochondrie", "mot": "Mitochondrie", "mots": ["mitochondrie", "mitochondries"],
  "def": "Organite à deux membranes qui produit l'essentiel de l'ATP par la respiration cellulaire.",
  "place": "Où ça intervient : 1 à 3 phrases qui situent la notion et la relient aux autres.",
  "piege": "Facultatif : la confusion classique, en une phrase.",
  "voir": ["atp", "chaine-respiratoire"], "ch": "bc5", "lecon": "La structure de la mitochondrie" }
```

- `id` : minuscules, sans accent, tirets ; unique dans **tous** les fichiers (`verifier.py` contrôle).
- `mots` : les formes exactes à repérer dans le texte des leçons (singulier, pluriel, sigle) ; jamais un mot
  courant ou ambigu (« cellule » seul, « eau », « base ») ni une forme de moins de trois lettres.
- `def` : une ou deux phrases, juste et autosuffisante ; `place` : 1 à 3 phrases ; `voir` : 1 à 4 `id`
  existants ; `ch` : le chapitre où la notion est expliquée ; `lecon` : le titre exact de la leçon.
- Seulement des notions qui figurent réellement dans les leçons ; chaque fait est justifié par le cours.
- Repérage dans l'appli : les deux premières occurrences de chaque mot par leçon, hors titres, schémas, mots-clés.
- `hors` (facultatif) : matières où le mot n'est pas souligné parce qu'il y a un autre sens
  (ex. `adh` : `"hors": ["chim"]`, en chimie ADH = alcool déshydrogénase).
