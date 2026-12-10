# Onglet « Ressources » : cahier des charges

Chaque site a, dans son menu, un lien « Ressources » (posé par `commun/retour.js`) qui ouvre un panneau listant
des ressources externes vérifiées. Les données d'un site sont dans `commun/ressources/<site>.json`.
Les cinq spécialités publiques (maths, SES, HGGSP, HLP, NSI) gardent leur page « Ressources » à elles,
enrichie dans leurs sources `outils/specialites/<site>/src/` (même contenu attendu, même règles).

## Format

```json
{
  "groupes": [
    { "t": "Programme et épreuve",
      "l": [
        { "t": "Programme d'enseignement de spécialité de SVT, classe terminale",
          "u": "https://…",
          "d": "Bulletin officiel spécial n° 8 du 25 juillet 2019 : notions et capacités exigibles.",
          "k": "pdf" }
      ] }
  ]
}
```

- `t` titre exact de la ressource (titre de la page, du livre, de la vidéo, de l'article), sans guillemets décoratifs.
- `u` adresse https complète, vérifiée (voir plus bas).
- `d` une phrase factuelle, 8 à 25 mots : ce qu'on y trouve (auteur, éditeur ou chaîne, date, contenu précis).
  Jamais de phrase d'accroche, d'enthousiasme, de conseil général (« incontournable », « idéal pour réviser »,
  « à consulter absolument »), jamais de « je », jamais de tiret cadratin d'incise (virgule, deux-points, parenthèses).
- `k` nature : `site`, `pdf`, `video` (une vidéo), `chaine` (chaîne ou playlist), `article` (article savant ou de presse),
  `livre`, `outil` (simulateur, logiciel, base de données interactive), `donnees`, `images`, `annales`.
- `s` (facultatif) : `true` si le site s'en est servi pour rédiger son contenu (manuel, sujet de bac, article, base
  d'images, fond de carte, texte de l'œuvre…). Le panneau signale ces entrées « Source du site ».

## Groupes (dans cet ordre, ne garder que ceux qui ont du contenu ; titres libres si la matière l'exige)

1. **Programme et épreuve** : programme officiel (BO, Eduscol), définition de l'épreuve, grilles, calendrier.
2. **Sujets et annales** : banques de sujets officielles et sujets corrigés fiables (sites d'associations de professeurs,
   d'académies). Pas de site de sujets payant ni de contenu piraté.
3. **Manuels et cours en ligne** : manuels en accès libre (Lelivrescolaire en ligne, Sésamath…), cours d'académies,
   sites d'enseignants reconnus, encyclopédies.
4. **Vidéos** : chaînes et vidéos précises (Lumni, Arte, CNRS, Collège de France, France Culture, chaînes de
   vulgarisation reconnues, cours d'université). Vidéo précise préférée à une chaîne quand elle colle à un chapitre.
5. **Sources savantes** : articles de recherche, ouvrages de référence, revues (Persée, OpenEdition, PubMed, Cairn
   accès libre, HAL, encyclopédies savantes : Stanford Encyclopedia of Philosophy, Universalis…).
6. **Schémas, images et cartes** : banques d'images libres (Wikimedia Commons, Servier Medical Art, Natural Earth…),
   atlas, collections de musées.
7. **Outils et données** : simulateurs (PhET, GeoGebra…), logiciels, bases de données (NCBI, Insee, Gallica…).
8. **Sources de ce site** : peut rester vide si chaque source est déjà marquée `"s": true` dans les groupes précédents
   (préféré : marquer `s` plutôt que dupliquer).

Volume : 35 à 70 liens pour un grand site (SVT, PC, DNL, philo, spécialités), 15 à 35 pour un petit site
(une œuvre d'ACL, italien, Red Pen, Wordsmith). Qualité d'abord : chaque lien doit être utile pour un élève
de Terminale qui révise ce que le site contient (chapitres réellement présents sur le site).

## Règles

- **Vérifier chaque adresse** avant de l'écrire : `curl -s -L -m 15 -o /dev/null -w '%{http_code}' URL` doit donner 200
  (ou la page doit être lue avec WebFetch quand le site refuse les robots : Eduscol, education.gouv.fr, Cairn, Gallica
  répondent 403 depuis le conteneur). Vidéos YouTube : `https://www.youtube.com/oembed?url=<URL>&format=json` doit
  répondre 200 ; reprendre le titre et la chaîne qu'il donne. Une adresse qu'on n'a pas pu vérifier n'entre pas.
- Préférer les adresses stables (page officielle, DOI `https://doi.org/…`) aux adresses de recherche ou de session.
- **Aucune information personnelle** : ni prénom d'élève, ni nom de professeur, ni établissement, ni ville, ni padlet
  ou espace de classe (même s'il a servi de source), ni « le cours », « ton prof », « vu en classe ».
- **Droit d'auteur** : jamais de lien vers une copie non autorisée d'une œuvre protégée (roman, pièce, manuel scanné).
  Textes du domaine public : Wikisource, Gutenberg, Gallica. Pour une œuvre protégée : page de l'éditeur, extraits
  officiels, ressources pédagogiques.
- Langue : la langue de la matière (anglais pour les ressources anglophones de DNL, ACL, Red Pen, Wordsmith ;
  italien pour l'italien) ; titres et descriptions des entrées en français, sauf titre d'origine.
- Pas de lien vers un réseau social personnel, ni vers un site commercial de soutien scolaire payant.
- Le fichier JSON doit être valide (`python3 -m json.tool`), en UTF-8, avec les vraies lettres accentuées.
