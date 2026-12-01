/* Par cœur — apprendre par cœur dans le site lui-même (formules, dates, définitions, citations…).
   Même mécanique que les applis Wordsmith et Pouls : paquets de cartes nouvelles, cartes qui
   reviennent à intervalles croissants (boîtes de Leitner 1, 3, 7, 14, 30, 60 jours), QCM puis
   rappel, XP, niveaux, série comptée en semaines, mascotte « Bristol » (une fiche bristol).
   Pas de séance du jour : les cartes dues attendent, rien n'est perdu à ne pas venir.

   Le même fichier est copié dans chaque site par outils/par-coeur/build.py ; seul le bloc
   CONFIG change. Les cartes du site sont dans par-coeur-data.js, chargé à la première ouverture.
   L'appli s'ouvre en calque plein écran dans un Shadow DOM : le style du site ne la touche pas
   et elle ne touche pas au site (elle lit seulement ses variables de couleur).

   Progression : localStorage, clé « par-coeur », COMMUNE à tous les sites (même origine) :
   un seul niveau, une seule série, et chaque site voit les cartes dues des autres.
   Exception à la règle « pas de localStorage » du projet, comme Pouls.
   Mouvement : coupé si l'appareil demande moins d'animations.

   Deux modes, un seul moteur :
   - dans un site (APPLI = null) : bouton d'en-tête, calque, cartes du seul site SITE ;
   - dans l'appli à part par-coeur/ (APPLI = { sources: [{site, url, nom}], … }) : page pleine, cartes de
     plusieurs sites chargées à la demande (une source par site), identifiants préfixés par le site de chaque
     carte, mascotte de la matière de chaque carte (MASCOTTES). Le code propre à l'appli (accueil, dose du jour)
     est inséré à la place du repère APPLI-CODE par outils/par-coeur/appli.py ; les sites ne l'ont pas. */
(function () {
  "use strict";
  if (window.__parCoeur) return;
  window.__parCoeur = true;

  /* ---------- CONFIG de l'appli à part (écrit par outils/par-coeur/appli.py) ---------- */
  var SITE = "par-coeur";
  var NOM = "Toutes les matières";
  var DONNEES = null;
  var COULEURS = {"fond": "var(--ap-carte)", "fond2": "var(--ap-fond)", "encre": "var(--ap-encre)", "encre2": "var(--ap-encre2)", "trait": "var(--ap-ligne)", "acc": "var(--ap-acc)", "acc-fonce": "var(--ap-acc-fonce)", "sur-acc": "var(--ap-sur-acc)", "vert": "var(--ap-vert)", "rouge": "var(--ap-rouge)"};
  var POLICES = {"texte": "\"PQ Texte\", system-ui, sans-serif", "titre": "\"PQ Titre\", \"PQ Texte\", system-ui, sans-serif"};
  var BOUTON = {};
  var LIENS = [];
  var CSS_HOTE = "";
  var MASCOTTE = null;
  var REGLAGES = null;
  var APPLI = {"sources": [{"site": "pc", "url": "../pc/par-coeur-data.js?v=164b99c1", "nom": "Physique-chimie"}, {"site": "dnl", "url": "../dnl/par-coeur-data.js?v=3137e8ac", "nom": "Histoire-géo (DNL)"}, {"site": "svt", "url": "../svt/par-coeur-data.js?v=c7602ba6", "nom": "SVT"}, {"site": "philo", "url": "../philo/par-coeur-data.js?v=91e14e61", "nom": "Philosophie"}, {"site": "acl-ecrit", "url": "../acl-ecrit/par-coeur-data.js?v=d4d4af83", "nom": "ACL écrit — méthode"}, {"site": "acl-bricklane", "url": "../acl-bricklane/par-coeur-data.js?v=82686d71", "nom": "Brick Lane"}, {"site": "acl-lughnasa", "url": "../acl-lughnasa/par-coeur-data.js?v=ea90e1ab", "nom": "Dancing at Lughnasa"}, {"site": "acl-oral", "url": "../acl-oral/par-coeur-data.js?v=0ea9ec91", "nom": "ACL oral · Dystopie"}, {"site": "acl-oral-1984", "url": "../acl-oral-1984/par-coeur-data.js?v=6a8db78f", "nom": "1984"}, {"site": "acl-oral-butler", "url": "../acl-oral-butler/par-coeur-data.js?v=2e7b7284", "nom": "Parable of the Sower"}], "matieres": [{"id": "pc", "nom": "Physique-chimie", "court": "la physique-chimie", "etiquette": "Physique-chimie", "sites": ["pc"], "url": "../pc/", "total": 180}, {"id": "dnl", "nom": "Histoire-géo (DNL)", "court": "l'histoire-géo", "etiquette": "Histoire-géo", "sites": ["dnl"], "url": "../dnl/", "total": 769}, {"id": "svt", "nom": "SVT", "court": "la SVT", "etiquette": "SVT", "sites": ["svt"], "url": "../svt/", "total": 214}, {"id": "philo", "nom": "Philosophie", "court": "la philo", "etiquette": "Philo", "sites": ["philo"], "url": "../philo/", "total": 560}, {"id": "acl-ecrit", "nom": "ACL écrit", "court": "l'ACL écrit", "etiquette": "ACL écrit", "sites": ["acl-ecrit", "acl-bricklane", "acl-lughnasa"], "url": "../acl-ecrit/", "total": 312}, {"id": "acl-oral", "nom": "ACL oral", "court": "l'ACL oral", "etiquette": "ACL oral", "sites": ["acl-oral", "acl-oral-1984", "acl-oral-butler"], "url": "../acl-oral/", "total": 376}], "epreuve": "2027-06-25"};
  var MASCOTTES = {"pc": {"nom": "Bromo", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"38\" ry=\"3.5\" style=\"fill:color(srgb 0.105882 0.101961 0.117647 / 0.16)\"><\/ellipse><g class=\"b-corps\"><path d=\"M18 114 H102\" style=\"stroke:rgb(76, 74, 82);stroke-width:5px;stroke-linecap:round\"><\/path><circle cx=\"14\" cy=\"114\" r=\"8.5\" style=\"fill:rgb(27, 26, 30)\"><\/circle><circle cx=\"106\" cy=\"114\" r=\"8.5\" style=\"fill:rgb(27, 26, 30)\"><\/circle><circle cx=\"11\" cy=\"111\" r=\"2.4\" style=\"fill:rgb(255, 255, 255);opacity:0.4\"><\/circle><circle cx=\"103\" cy=\"111\" r=\"2.4\" style=\"fill:rgb(255, 255, 255);opacity:0.4\"><\/circle><path d=\"M78 101 C98 106 110 88 101 77 C94 69 83 74 86 82 C88 87 95 86 94 81\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:10.5px;stroke-linecap:round\"><\/path><path d=\"M78 101 C98 106 110 88 101 77 C94 69 83 74 86 82 C88 87 95 86 94 81\" style=\"fill:none;stroke:rgb(234, 88, 12);stroke-width:7px;stroke-linecap:round\"><\/path><path d=\"M37 108 C31 90 42 75 60 75 C78 75 89 90 83 108 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M48 108 C46 95 52 86 60 86 C68 86 74 95 72 108 Z\" style=\"fill:color(srgb 0.962941 0.690196 0.536667)\"><\/path><path d=\"M60 91 l4.3 2.5 v5 l-4.3 2.5 l-4.3 -2.5 v-5 Z M60 101 v4\" style=\"fill:none;stroke:color(srgb 0.665882 0.255686 0.0423529);stroke-width:1.4px;stroke-linejoin:round;opacity:0.7\"><\/path><path d=\"M38 109 C40 104 49 104 51 109 C51 113 38 113 38 109 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M69 109 C71 104 80 104 82 109 C82 113 69 113 69 109 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M25 63 C23 45 39 33 60 19 C81 33 97 45 95 63 C93 80 79 89 60 89 C41 89 27 80 25 63 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M60 21 C55 31 53 40 55 49\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.6px;stroke-linecap:round;opacity:0.7\"><\/path><ellipse cx=\"47\" cy=\"39\" rx=\"8\" ry=\"3.6\" transform=\"rotate(-35 47 39)\" style=\"fill:rgb(255, 255, 255);opacity:0.32\"><\/ellipse><circle cx=\"37\" cy=\"58\" r=\"13\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/circle><circle cx=\"83\" cy=\"58\" r=\"13\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/circle><g class=\"b-yeux\"><circle cx=\"37\" cy=\"58\" r=\"7.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"83\" cy=\"58\" r=\"7.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"39\" cy=\"59\" r=\"3.9\" style=\"fill:rgb(23, 18, 28)\"><\/circle><circle cx=\"81\" cy=\"59\" r=\"3.9\" style=\"fill:rgb(23, 18, 28)\"><\/circle><circle cx=\"40.4\" cy=\"57.4\" r=\"1.3\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"82.4\" cy=\"57.4\" r=\"1.3\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M30 60 q7 -8 14 0M76 60 q7 -8 14 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M30 58 q7 5 14 0M76 58 q7 5 14 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.6px;stroke-linecap:round\"><\/path><ellipse cx=\"30\" cy=\"73\" rx=\"4.6\" ry=\"2.8\" style=\"fill:rgb(255, 111, 138);opacity:0.5\"><\/ellipse><ellipse cx=\"90\" cy=\"73\" rx=\"4.6\" ry=\"2.8\" style=\"fill:rgb(255, 111, 138);opacity:0.5\"><\/ellipse><path class=\"b-sourire\" d=\"M45 75 q15 9 30 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.5px;stroke-linecap:round\"><\/path><path class=\"b-ouverte\" d=\"M45 74 q15 15 30 0 z\" style=\"fill:rgb(107, 30, 42);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2px;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M47 80 q13 -6 26 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.5px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M27 44 Q60 25 93 44\" style=\"fill:none;stroke:rgb(44, 41, 48);stroke-width:3.2px;stroke-linecap:round\"><\/path><rect x=\"39\" y=\"27\" width=\"18\" height=\"12\" rx=\"5\" style=\"fill:rgb(189, 231, 250);fill-opacity:0.9;stroke:rgb(44, 41, 48);stroke-width:2.2px\"><\/rect><rect x=\"63\" y=\"27\" width=\"18\" height=\"12\" rx=\"5\" style=\"fill:rgb(189, 231, 250);fill-opacity:0.9;stroke:rgb(44, 41, 48);stroke-width:2.2px\"><\/rect><path d=\"M57 33 h6\" style=\"stroke:rgb(44, 41, 48);stroke-width:3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"96\" y=\"30\" style=\"fill:rgb(76, 74, 82);font-family:&quot;Plex Mono&quot;, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;font-size:13px;font-weight:700\">z<\/text><text x=\"104\" y=\"19\" style=\"fill:rgb(76, 74, 82);font-family:&quot;Plex Mono&quot;, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;font-size:13px;font-weight:700\">z<\/text><text x=\"111\" y=\"10\" style=\"fill:rgb(76, 74, 82);font-family:&quot;Plex Mono&quot;, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;font-size:13px;font-weight:700\">z<\/text><\/g><\/svg>"}, "dnl": {"nom": "Caret", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><defs><clipPath id=\"pq-caret-globe\"><circle cx=\"60\" cy=\"86\" r=\"32.5\"><\/circle><\/clipPath><\/defs><ellipse cx=\"60\" cy=\"126\" rx=\"36\" ry=\"4\" style=\"fill:color(srgb 0.121569 0.141176 0.2 / 0.16)\"><\/ellipse><g><ellipse cx=\"43\" cy=\"117\" rx=\"10\" ry=\"6.5\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/ellipse><ellipse cx=\"77\" cy=\"117\" rx=\"10\" ry=\"6.5\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/ellipse><path d=\"M31 80 C17 74 5 84 6 97 C17 97 27 92 35 87 Z\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M89 80 C103 74 115 84 114 97 C103 97 93 92 85 87 Z\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/path><circle cx=\"60\" cy=\"86\" r=\"34\" style=\"fill:rgb(23, 35, 63)\"><\/circle><g clip-path=\"url(#pq-caret-globe)\"><g><path d=\"M28 72 q7 -7 15 -3 q6 4 2 10 q-5 3 -6 9 q-1 6 -6 5 q-5 -3 -4 -10 q-6 -4 -1 -11z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M62 92 q8 -5 14 0 q4 7 -3 12 q-5 4 -6 9 q-6 -1 -6 -9 q-4 -7 1 -12z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M74 68 q6 -3 10 1 q1 5 -5 6 q-6 0 -5 -7z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M96 72 q7 -7 15 -3 q6 4 2 10 q-5 3 -6 9 q-1 6 -6 5 q-5 -3 -4 -10 q-6 -4 -1 -11z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M130 92 q8 -5 14 0 q4 7 -3 12 q-5 4 -6 9 q-6 -1 -6 -9 q-4 -7 1 -12z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M142 68 q6 -3 10 1 q1 5 -5 6 q-6 0 -5 -7z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><\/g><g><ellipse cx=\"60\" cy=\"86\" rx=\"13\" ry=\"34\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/ellipse><ellipse cx=\"60\" cy=\"86\" rx=\"25\" ry=\"34\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/ellipse><path d=\"M60 52 V120\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/path><path d=\"M31 69 Q60 75 89 69\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/path><path d=\"M31 103 Q60 109 89 103\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/path><\/g><path d=\"M26 86 Q60 92 94 86\" style=\"fill:none;stroke:rgb(217, 181, 110);stroke-width:1.8px\"><\/path><\/g><circle cx=\"60\" cy=\"86\" r=\"34\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.2px\"><\/circle><path d=\"M48 58 Q60 66 72 58 L70 50 L50 50 Z\" style=\"fill:rgb(111, 149, 133);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/path><ellipse cx=\"60\" cy=\"40\" rx=\"24\" ry=\"21\" style=\"fill:rgb(143, 178, 162);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/ellipse><path d=\"M49 24 q11 -6 22 0\" style=\"fill:none;stroke:color(srgb 0.121569 0.141176 0.2 / 0.45);stroke-width:1.6px;stroke-linecap:round\"><\/path><g class=\"b-yeux\"><ellipse cx=\"50\" cy=\"40\" rx=\"6.4\" ry=\"7.4\" style=\"fill:rgb(255, 253, 247);stroke:rgb(31, 36, 51);stroke-width:1.8px\"><\/ellipse><ellipse cx=\"70\" cy=\"40\" rx=\"6.4\" ry=\"7.4\" style=\"fill:rgb(255, 253, 247);stroke:rgb(31, 36, 51);stroke-width:1.8px\"><\/ellipse><circle cx=\"51.2\" cy=\"41.5\" r=\"3.6\" style=\"fill:rgb(31, 36, 51)\"><\/circle><circle cx=\"71.2\" cy=\"41.5\" r=\"3.6\" style=\"fill:rgb(31, 36, 51)\"><\/circle><circle cx=\"52.6\" cy=\"39.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"39.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M43.5 42 q6.5 -8 13 0M63.5 42 q6.5 -8 13 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M43.5 40 q6.5 6 13 0M63.5 40 q6.5 6 13 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.6px;stroke-linecap:round\"><\/path><ellipse cx=\"40.5\" cy=\"49\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(217, 140, 122);opacity:0.5\"><\/ellipse><ellipse cx=\"79.5\" cy=\"49\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(217, 140, 122);opacity:0.5\"><\/ellipse><path class=\"b-sourire\" d=\"M53.5 51 q6.5 6 13 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-ouverte\" d=\"M52 50 q8 12 16 0z\" style=\"fill:rgb(122, 46, 42);stroke:rgb(31, 36, 51);stroke-width:2px\"><\/path><path class=\"b-moue\" d=\"M54 54.5 q6 -4.5 12 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M108 98 V52\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.4px;stroke-linecap:round\"><\/path><path d=\"M108 53 L119 57.5 L108 62 Z\" style=\"fill:rgb(142, 47, 42);stroke:rgb(31, 36, 51);stroke-width:1.6px;stroke-linejoin:round\"><\/path><circle cx=\"108\" cy=\"51\" r=\"2\" style=\"fill:rgb(184, 146, 79)\"><\/circle><\/g><\/g><g class=\"b-zzz\"><text x=\"88\" y=\"26\" style=\"fill:rgb(23, 35, 63);font-family:&quot;Cormorant Garamond&quot;, Georgia, &quot;Times New Roman&quot;, serif;font-size:15px;font-weight:700\">z<\/text><text x=\"96\" y=\"16\" style=\"fill:rgb(23, 35, 63);font-family:&quot;Cormorant Garamond&quot;, Georgia, &quot;Times New Roman&quot;, serif;font-size:15px;font-weight:700\">z<\/text><text x=\"104\" y=\"7\" style=\"fill:rgb(23, 35, 63);font-family:&quot;Cormorant Garamond&quot;, Georgia, &quot;Times New Roman&quot;, serif;font-size:15px;font-weight:700\">z<\/text><\/g><\/svg>"}, "svt": {"nom": "Mélano", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"126\" rx=\"30\" ry=\"4\" style=\"fill:color(srgb 0.0901961 0.156863 0.117647 / 0.15)\"><\/ellipse><g><g><path d=\"M47 84 q-13 2 -20 12 l-5 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M46 92 q-11 7 -14 18 l-3 7\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M50 100 q-6 9 -7 19 l-1 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M73 84 q13 2 20 12 l5 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M74 92 q11 7 14 18 l3 7\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M70 100 q6 9 7 19 l1 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g><g><path d=\"M50 72 C34 62 10 58 6 68 C2 78 22 86 50 80 Z\" style=\"fill:rgba(214, 234, 240, 0.62);stroke:rgba(70, 96, 108, 0.7);stroke-width:1.3px;stroke-linejoin:round\"><\/path><path d=\"M48 75 C34 71 18 69 9 70 M44 78 C32 78 20 79 13 77\" style=\"fill:none;stroke:rgba(70, 96, 108, 0.45);stroke-linecap:round\"><\/path><\/g><g><path d=\"M70 72 C86 62 110 58 114 68 C118 78 98 86 70 80 Z\" style=\"fill:rgba(214, 234, 240, 0.62);stroke:rgba(70, 96, 108, 0.7);stroke-width:1.3px;stroke-linejoin:round\"><\/path><path d=\"M72 75 C86 71 102 69 111 70 M76 78 C88 78 100 79 107 77\" style=\"fill:none;stroke:rgba(70, 96, 108, 0.45);stroke-linecap:round\"><\/path><\/g><\/g><ellipse cx=\"60\" cy=\"102\" rx=\"16\" ry=\"18\" style=\"fill:rgb(226, 180, 110);stroke:rgb(74, 50, 24);stroke-width:2.2px\"><\/ellipse><path d=\"M45.5 98 q14.5 6 29 0\" style=\"fill:none;stroke:rgb(91, 58, 28);stroke-width:4.2px;stroke-linecap:round\"><\/path><path d=\"M46.5 107 q13.5 5.5 27 0\" style=\"fill:none;stroke:rgb(91, 58, 28);stroke-width:4.2px;stroke-linecap:round\"><\/path><path d=\"M50 115 q10 4 20 0\" style=\"fill:none;stroke:rgb(91, 58, 28);stroke-width:4.2px;stroke-linecap:round\"><\/path><ellipse cx=\"60\" cy=\"80\" rx=\"17\" ry=\"11\" style=\"fill:rgb(201, 142, 72);stroke:rgb(74, 50, 24);stroke-width:2.2px\"><\/ellipse><g><path d=\"M53 29 q-4 -11 -13 -15\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.2px;stroke-linecap:round\"><\/path><path d=\"M67 29 q4 -11 13 -15\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.2px;stroke-linecap:round\"><\/path><path d=\"M44 17 l-3 -4 M47 21 l-4 -2 M76 17 l3 -4 M73 21 l4 -2\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:1.4px;stroke-linecap:round\"><\/path><\/g><circle cx=\"60\" cy=\"51\" r=\"24\" style=\"fill:rgb(221, 167, 94);stroke:rgb(74, 50, 24);stroke-width:2.2px\"><\/circle><ellipse cx=\"44.5\" cy=\"48\" rx=\"11\" ry=\"13\" style=\"fill:rgb(198, 47, 40);stroke:rgb(110, 23, 18);stroke-width:1.6px\"><\/ellipse><ellipse cx=\"75.5\" cy=\"48\" rx=\"11\" ry=\"13\" style=\"fill:rgb(198, 47, 40);stroke:rgb(110, 23, 18);stroke-width:1.6px\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"46\" cy=\"50\" r=\"4.6\" style=\"fill:rgb(58, 15, 12)\"><\/circle><circle cx=\"74\" cy=\"50\" r=\"4.6\" style=\"fill:rgb(58, 15, 12)\"><\/circle><circle cx=\"47.8\" cy=\"47.6\" r=\"1.8\" style=\"fill:rgb(255, 244, 232)\"><\/circle><circle cx=\"75.8\" cy=\"47.6\" r=\"1.8\" style=\"fill:rgb(255, 244, 232)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M38 51 q6.5 -8 13 0 M69 51 q6.5 -8 13 0\" style=\"fill:none;stroke:rgb(58, 15, 12);stroke-width:3px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M38 48 q6.5 6 13 0 M69 48 q6.5 6 13 0\" style=\"fill:none;stroke:rgb(58, 15, 12);stroke-width:3px;stroke-linecap:round\"><\/path><ellipse cx=\"41\" cy=\"63\" rx=\"4.2\" ry=\"2.4\" style=\"fill:rgb(240, 138, 122);opacity:0.5\"><\/ellipse><ellipse cx=\"79\" cy=\"63\" rx=\"4.2\" ry=\"2.4\" style=\"fill:rgb(240, 138, 122);opacity:0.5\"><\/ellipse><path class=\"b-bouche b-sourire\" d=\"M54 63 q6 5 12 0\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M53 61.5 q7 10 14 0 z\" style=\"fill:rgb(122, 34, 48);stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M54 66 q6 -4 12 0\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M103 104 l10 13\" style=\"fill:none;stroke:rgb(107, 74, 42);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"97\" cy=\"96\" r=\"10\" style=\"fill:color(srgb 0.839216 0.917647 0.941176 / 0.55);stroke:rgb(107, 74, 42);stroke-width:2.6px\"><\/circle><path d=\"M92 91 q3 -3 7 -2\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:1.6px;stroke-linecap:round;opacity:0.85\"><\/path><path d=\"M75 96 q10 2 17 0\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"88\" y=\"26\" style=\"fill:rgb(94, 114, 99);font-family:&quot;PQ Caveat&quot;, &quot;Segoe Print&quot;, &quot;Bradley Hand&quot;, cursive;font-size:15px;font-weight:700\">z<\/text><text x=\"97\" y=\"16\" style=\"fill:rgb(94, 114, 99);font-family:&quot;PQ Caveat&quot;, &quot;Segoe Print&quot;, &quot;Bradley Hand&quot;, cursive;font-size:15px;font-weight:700\">z<\/text><text x=\"105\" y=\"8\" style=\"fill:rgb(94, 114, 99);font-family:&quot;PQ Caveat&quot;, &quot;Segoe Print&quot;, &quot;Bradley Hand&quot;, cursive;font-size:15px;font-weight:700\">z<\/text><\/g><\/svg>"}, "philo": {"nom": "Noctua", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"40\" ry=\"3.6\" style=\"fill:color(srgb 0.109804 0.141176 0.219608 / 0.16)\"><\/ellipse><g><path d=\"M20 113 h80 a3 3 0 0 1 3 3 v6 a3 3 0 0 1 -3 3 h-80 a3 3 0 0 1 -3 -3 v-6 a3 3 0 0 1 3 -3z\" style=\"fill:rgb(143, 58, 47);stroke:rgb(28, 36, 56);stroke-width:1.6px\"><\/path><path d=\"M24 116.5 h70 M24 121.5 h70\" style=\"fill:none;stroke:color(srgb 0.980392 0.968627 0.933333 / 0.7)\"><\/path><path d=\"M28 103 h64 a3 3 0 0 1 3 3 v4.5 a2.5 2.5 0 0 1 -2.5 2.5 h-64.5 a3 3 0 0 1 -3 -3 v-4 a3 3 0 0 1 3 -3z\" style=\"fill:rgb(47, 107, 99);stroke:rgb(28, 36, 56);stroke-width:1.6px\"><\/path><path d=\"M78 103 v14 l3 -3 l3 3 v-14\" style=\"fill:rgb(200, 129, 31);stroke:rgb(28, 36, 56);stroke-width:1.2px;stroke-linejoin:round\"><\/path><\/g><g><path d=\"M52 101 l8 8 l8 -8z\" style=\"fill:color(srgb 0.563725 0.376471 0.171569);stroke:rgb(28, 36, 56);stroke-width:1.6px;stroke-linejoin:round\"><\/path><path d=\"M60 22 C83 22 95 40 95 62 C95 86 82 104 60 104 C38 104 25 86 25 62 C25 40 37 22 60 22z\" style=\"fill:color(srgb 0.658039 0.44549 0.209412);stroke:rgb(28, 36, 56);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M60 70 C76 70 83 82 81 92 C78 100 70 103 60 103 C50 103 42 100 39 92 C37 82 44 70 60 70z\" style=\"fill:rgb(243, 231, 207)\"><\/path><path d=\"M50 80 q2 3 4 0 M60 78 q2 3 4 0 M66 86 q2 3 4 0 M53 89 q2 3 4 0 M60 95 q2 3 4 0 M45 89 q1.5 2.5 3 0 M71 94 q1.5 2.5 3 0\" style=\"fill:none;stroke:color(srgb 0.534314 0.359216 0.178235);stroke-width:1.6px;stroke-linecap:round\"><\/path><g><circle cx=\"43\" cy=\"42\" r=\"2\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"52\" cy=\"35\" r=\"1.8\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"68\" cy=\"35\" r=\"1.8\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"77\" cy=\"42\" r=\"2\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"60\" cy=\"31\" r=\"1.6\" style=\"fill:rgb(246, 236, 216)\"><\/circle><\/g><g><path d=\"M30 58 C22 70 24 90 38 100 C40 88 39 72 34 60z\" style=\"fill:color(srgb 0.54902 0.367843 0.174902);stroke:rgb(28, 36, 56);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M29 74 l6 3 M29 82 l6 3 M32 90 l5 3\" style=\"fill:none;stroke:rgb(243, 231, 207);stroke-width:1.5px;stroke-linecap:round\"><\/path><\/g><g><path d=\"M90 58 C98 70 96 90 82 100 C80 88 81 72 86 60z\" style=\"fill:color(srgb 0.54902 0.367843 0.174902);stroke:rgb(28, 36, 56);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M91 74 l-6 3 M91 82 l-6 3 M88 90 l-5 3\" style=\"fill:none;stroke:rgb(243, 231, 207);stroke-width:1.5px;stroke-linecap:round\"><\/path><\/g><path d=\"M60 47 C66 41 82 41 86 53 C89 63 84 72 75 73 C69 74 63 71 60 68 C57 71 51 74 45 73 C36 72 31 63 34 53 C38 41 54 41 60 47z\" style=\"fill:rgb(246, 236, 216);stroke:color(srgb 0.490196 0.333333 0.188235 / 0.6);stroke-width:1.2px\"><\/path><g class=\"b-yeux\"><circle cx=\"47.5\" cy=\"58\" r=\"9.2\" style=\"fill:rgb(233, 181, 58);stroke:rgb(42, 33, 22);stroke-width:1.8px\"><\/circle><circle cx=\"72.5\" cy=\"58\" r=\"9.2\" style=\"fill:rgb(233, 181, 58);stroke:rgb(42, 33, 22);stroke-width:1.8px\"><\/circle><circle cx=\"48.5\" cy=\"58.5\" r=\"4.6\" style=\"fill:rgb(29, 24, 18)\"><\/circle><circle cx=\"73.5\" cy=\"58.5\" r=\"4.6\" style=\"fill:rgb(29, 24, 18)\"><\/circle><circle cx=\"50.5\" cy=\"56\" r=\"1.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"75.5\" cy=\"56\" r=\"1.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M39.5 60 q8 -10 16 0 M64.5 60 q8 -10 16 0\" style=\"fill:none;stroke:rgb(42, 33, 22);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M39.5 57 q8 7 16 0 M64.5 57 q8 7 16 0\" style=\"fill:none;stroke:rgb(42, 33, 22);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M37 47 q11 -5 21 4 M83 47 q-11 -5 -21 4\" style=\"fill:none;stroke:rgb(255, 250, 240);stroke-width:3.2px;stroke-linecap:round\"><\/path><path class=\"b-moue\" d=\"M37 51 q11 -9 21 -6 M83 51 q-11 -9 -21 -6\" style=\"fill:none;stroke:rgb(255, 250, 240);stroke-width:3.2px;stroke-linecap:round\"><\/path><path d=\"M56.5 64 q3.5 -2 7 0 l-3.5 8z\" style=\"fill:rgb(217, 164, 65);stroke:rgb(42, 33, 22);stroke-width:1.4px;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M57 68.5 q3 2.5 6 0 l-3 5.5z\" style=\"fill:rgb(107, 42, 34);stroke:rgb(42, 33, 22);stroke-width:1.2px;stroke-linejoin:round\"><\/path><path d=\"M47 102 v3 M50 102 v3.5 M53 102 v3 M67 102 v3 M70 102 v3.5 M73 102 v3\" style=\"stroke:rgb(28, 36, 56);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><g class=\"b-fete\"><path d=\"M36 30 q8 -14 24 -14 M84 30 q-8 -14 -24 -14\" style=\"fill:none;stroke:rgb(47, 107, 99);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M36 30 q-6 -5 -4 -12 q6 4 4 12z M41 22 q-4 -6 0 -12 q5 5 0 12z M48 17 q-2 -7 4 -11 q3 6 -4 11z M84 30 q6 -5 4 -12 q-6 4 -4 12z M79 22 q4 -6 0 -12 q-5 5 0 12z M72 17 q2 -7 -4 -11 q-3 6 4 11z\" style=\"fill:color(srgb 0.383333 0.556863 0.52451);stroke:rgb(47, 107, 99)\"><\/path><circle cx=\"60\" cy=\"15.5\" r=\"2.4\" style=\"fill:rgb(143, 58, 47)\"><\/circle><\/g><g class=\"b-zzz\"><text x=\"92\" y=\"30\" style=\"fill:rgb(55, 64, 90);font-family:Spectral, Georgia, serif;font-size:14px;font-weight:600;font-style:italic\">z<\/text><text x=\"100\" y=\"20\" style=\"fill:rgb(55, 64, 90);font-family:Spectral, Georgia, serif;font-size:14px;font-weight:600;font-style:italic\">z<\/text><text x=\"107\" y=\"11\" style=\"fill:rgb(55, 64, 90);font-family:Spectral, Georgia, serif;font-size:14px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-ecrit": {"nom": "Quarto", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"46\" ry=\"4\" style=\"fill:rgba(22, 35, 63, 0.14)\"><\/ellipse><path d=\"M6 104 L60 112 L114 104 L114 120 L60 126 L6 120 Z\" style=\"fill:rgb(22, 35, 63);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M10 98 Q34 92 60 102 L60 118 Q34 110 10 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M110 98 Q86 92 60 102 L60 118 Q86 110 110 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M17 101 Q34 97 52 103 M17 106 Q34 102 52 108 M68 103 Q86 97 103 101 M68 108 Q86 102 103 106\" style=\"fill:none;stroke:rgb(196, 160, 82);stroke-width:1.6px;stroke-linecap:round;opacity:0.75\"><\/path><path d=\"M63 116 L63 131 L66.5 127.5 L70 131 L70 115 Z\" style=\"fill:rgb(142, 36, 54)\"><\/path><g><circle cx=\"58\" cy=\"98\" r=\"11\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"51\" cy=\"86\" r=\"12.5\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"54\" cy=\"72\" r=\"14\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><path d=\"M49 95 q9 5 18 0 M41 83 q10 6 21 0 M43 68 q11 6 23 0\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><circle cx=\"67\" cy=\"50\" r=\"22\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><ellipse cx=\"52\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><ellipse cx=\"84\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"60\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"61.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"78.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M54.5 53 q5.5 -6.5 11 0 M71.5 53 q5.5 -6.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M54.5 51 q5.5 4.5 11 0 M71.5 51 q5.5 4.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><g><circle cx=\"60\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><path d=\"M68.2 50 q0.3 -2 0.6 0 M51.8 50 L46 47.5 M85.2 50 L88.5 47\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><path class=\"b-bouche b-sourire\" d=\"M63 62 q5 4.5 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M62 60.5 q6 10 12 0 z\" style=\"fill:rgb(142, 36, 54);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M63 65 q5 -4 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M86 46 C90 30 100 16 114 6 C111 20 104 34 90 47 Z\" style=\"fill:rgb(251, 246, 232);stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M84 50 L108 13\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M94 34 l5 -1 M98 28 l5 -1.5 M102 22 l4.5 -1.5\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"32\" y=\"36\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"23\" y=\"25\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"14\" y=\"14\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-bricklane": {"nom": "Quarto", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"46\" ry=\"4\" style=\"fill:rgba(22, 35, 63, 0.14)\"><\/ellipse><path d=\"M6 104 L60 112 L114 104 L114 120 L60 126 L6 120 Z\" style=\"fill:rgb(22, 35, 63);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M10 98 Q34 92 60 102 L60 118 Q34 110 10 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M110 98 Q86 92 60 102 L60 118 Q86 110 110 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M17 101 Q34 97 52 103 M17 106 Q34 102 52 108 M68 103 Q86 97 103 101 M68 108 Q86 102 103 106\" style=\"fill:none;stroke:rgb(196, 160, 82);stroke-width:1.6px;stroke-linecap:round;opacity:0.75\"><\/path><path d=\"M63 116 L63 131 L66.5 127.5 L70 131 L70 115 Z\" style=\"fill:rgb(142, 36, 54)\"><\/path><g><circle cx=\"58\" cy=\"98\" r=\"11\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"51\" cy=\"86\" r=\"12.5\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"54\" cy=\"72\" r=\"14\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><path d=\"M49 95 q9 5 18 0 M41 83 q10 6 21 0 M43 68 q11 6 23 0\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><circle cx=\"67\" cy=\"50\" r=\"22\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><ellipse cx=\"52\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><ellipse cx=\"84\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"60\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"61.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"78.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M54.5 53 q5.5 -6.5 11 0 M71.5 53 q5.5 -6.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M54.5 51 q5.5 4.5 11 0 M71.5 51 q5.5 4.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><g><circle cx=\"60\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><path d=\"M68.2 50 q0.3 -2 0.6 0 M51.8 50 L46 47.5 M85.2 50 L88.5 47\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><path class=\"b-bouche b-sourire\" d=\"M63 62 q5 4.5 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M62 60.5 q6 10 12 0 z\" style=\"fill:rgb(142, 36, 54);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M63 65 q5 -4 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M86 46 C90 30 100 16 114 6 C111 20 104 34 90 47 Z\" style=\"fill:rgb(251, 246, 232);stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M84 50 L108 13\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M94 34 l5 -1 M98 28 l5 -1.5 M102 22 l4.5 -1.5\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"32\" y=\"36\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"23\" y=\"25\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"14\" y=\"14\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-lughnasa": {"nom": "Quarto", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"46\" ry=\"4\" style=\"fill:rgba(22, 35, 63, 0.14)\"><\/ellipse><path d=\"M6 104 L60 112 L114 104 L114 120 L60 126 L6 120 Z\" style=\"fill:rgb(22, 35, 63);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M10 98 Q34 92 60 102 L60 118 Q34 110 10 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M110 98 Q86 92 60 102 L60 118 Q86 110 110 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M17 101 Q34 97 52 103 M17 106 Q34 102 52 108 M68 103 Q86 97 103 101 M68 108 Q86 102 103 106\" style=\"fill:none;stroke:rgb(196, 160, 82);stroke-width:1.6px;stroke-linecap:round;opacity:0.75\"><\/path><path d=\"M63 116 L63 131 L66.5 127.5 L70 131 L70 115 Z\" style=\"fill:rgb(142, 36, 54)\"><\/path><g><circle cx=\"58\" cy=\"98\" r=\"11\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"51\" cy=\"86\" r=\"12.5\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"54\" cy=\"72\" r=\"14\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><path d=\"M49 95 q9 5 18 0 M41 83 q10 6 21 0 M43 68 q11 6 23 0\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><circle cx=\"67\" cy=\"50\" r=\"22\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><ellipse cx=\"52\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><ellipse cx=\"84\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"60\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"61.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"78.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M54.5 53 q5.5 -6.5 11 0 M71.5 53 q5.5 -6.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M54.5 51 q5.5 4.5 11 0 M71.5 51 q5.5 4.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><g><circle cx=\"60\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><path d=\"M68.2 50 q0.3 -2 0.6 0 M51.8 50 L46 47.5 M85.2 50 L88.5 47\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><path class=\"b-bouche b-sourire\" d=\"M63 62 q5 4.5 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M62 60.5 q6 10 12 0 z\" style=\"fill:rgb(142, 36, 54);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M63 65 q5 -4 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M86 46 C90 30 100 16 114 6 C111 20 104 34 90 47 Z\" style=\"fill:rgb(251, 246, 232);stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M84 50 L108 13\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M94 34 l5 -1 M98 28 l5 -1.5 M102 22 l4.5 -1.5\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"32\" y=\"36\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"23\" y=\"25\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"14\" y=\"14\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-oral": {"nom": "Écho", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse class=\"b-ombre\" cx=\"60\" cy=\"127\" rx=\"30\" ry=\"3.5\" style=\"fill:color(srgb 0.870588 0.827451 0.788235 / 0.18)\"><\/ellipse><g><circle cx=\"60\" cy=\"52\" r=\"52\" style=\"fill:rgb(213, 100, 42);opacity:0.07\"><\/circle><circle cx=\"60\" cy=\"52\" r=\"40\" style=\"fill:rgb(213, 100, 42);opacity:0.09\"><\/circle><\/g><g class=\"b-fete\" style=\"fill:none;stroke:rgb(240, 184, 119);stroke-width:2.6px;stroke-linecap:round\"><path d=\"M20 38 q-9 15 0 30\"><\/path><path d=\"M11 31 q-14 22 0 44\"><\/path><path d=\"M100 38 q9 15 0 30\"><\/path><path d=\"M109 31 q14 22 0 44\"><\/path><path d=\"M100 12 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z\" style=\"fill:rgb(201, 162, 74);stroke:none\"><\/path><\/g><g><path d=\"M38 124 q0 -6 8 -6 h28 q8 0 8 6z\" style=\"fill:rgb(154, 143, 132)\"><\/path><rect x=\"57\" y=\"96\" width=\"6\" height=\"23\" rx=\"2\" style=\"fill:rgb(154, 143, 132)\"><\/rect><path d=\"M27 50 v20 q0 27 33 27 q33 0 33 -27 v-20\" style=\"fill:none;stroke:rgb(154, 143, 132);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"27\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><circle cx=\"93\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><rect x=\"52\" y=\"84\" width=\"16\" height=\"9\" rx=\"2\" style=\"fill:color(srgb 0.497255 0.461176 0.425098)\"><\/rect><path d=\"M32 38 A28 28 0 0 1 88 38 V77 Q88 86 79 86 H41 Q32 86 32 77 Z\" style=\"fill:rgb(222, 211, 201);stroke:color(srgb 0.0705882 0.0627451 0.054902 / 0.7);stroke-width:1.6px\"><\/path><path d=\"M40 18 h40 M35 25 h50 M33 32 h54\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;opacity:0.32\"><\/path><rect x=\"32\" y=\"67\" width=\"56\" height=\"8\" style=\"fill:rgb(213, 100, 42)\"><\/rect><path d=\"M38 30 q2 -12 12 -16\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.55\"><\/path><ellipse cx=\"42\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><ellipse cx=\"78\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><g class=\"b-yeux\"><ellipse cx=\"49\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><ellipse cx=\"71\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><circle cx=\"50.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M44 48 q5 -8 10 0M66 48 q5 -8 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M44 46 q5 5 10 0M66 46 q5 5 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M54 57 q6 6 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M53 55 q7 12 14 0z\" style=\"fill:rgb(143, 51, 36);stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M54 60 q6 -5 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"24\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"102\" y=\"14\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"109\" y=\"6\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-oral-1984": {"nom": "Écho", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse class=\"b-ombre\" cx=\"60\" cy=\"127\" rx=\"30\" ry=\"3.5\" style=\"fill:color(srgb 0.870588 0.827451 0.788235 / 0.18)\"><\/ellipse><g><circle cx=\"60\" cy=\"52\" r=\"52\" style=\"fill:rgb(213, 100, 42);opacity:0.07\"><\/circle><circle cx=\"60\" cy=\"52\" r=\"40\" style=\"fill:rgb(213, 100, 42);opacity:0.09\"><\/circle><\/g><g class=\"b-fete\" style=\"fill:none;stroke:rgb(240, 184, 119);stroke-width:2.6px;stroke-linecap:round\"><path d=\"M20 38 q-9 15 0 30\"><\/path><path d=\"M11 31 q-14 22 0 44\"><\/path><path d=\"M100 38 q9 15 0 30\"><\/path><path d=\"M109 31 q14 22 0 44\"><\/path><path d=\"M100 12 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z\" style=\"fill:rgb(201, 162, 74);stroke:none\"><\/path><\/g><g><path d=\"M38 124 q0 -6 8 -6 h28 q8 0 8 6z\" style=\"fill:rgb(154, 143, 132)\"><\/path><rect x=\"57\" y=\"96\" width=\"6\" height=\"23\" rx=\"2\" style=\"fill:rgb(154, 143, 132)\"><\/rect><path d=\"M27 50 v20 q0 27 33 27 q33 0 33 -27 v-20\" style=\"fill:none;stroke:rgb(154, 143, 132);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"27\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><circle cx=\"93\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><rect x=\"52\" y=\"84\" width=\"16\" height=\"9\" rx=\"2\" style=\"fill:color(srgb 0.497255 0.461176 0.425098)\"><\/rect><path d=\"M32 38 A28 28 0 0 1 88 38 V77 Q88 86 79 86 H41 Q32 86 32 77 Z\" style=\"fill:rgb(222, 211, 201);stroke:color(srgb 0.0705882 0.0627451 0.054902 / 0.7);stroke-width:1.6px\"><\/path><path d=\"M40 18 h40 M35 25 h50 M33 32 h54\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;opacity:0.32\"><\/path><rect x=\"32\" y=\"67\" width=\"56\" height=\"8\" style=\"fill:rgb(213, 100, 42)\"><\/rect><path d=\"M38 30 q2 -12 12 -16\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.55\"><\/path><ellipse cx=\"42\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><ellipse cx=\"78\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><g class=\"b-yeux\"><ellipse cx=\"49\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><ellipse cx=\"71\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><circle cx=\"50.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M44 48 q5 -8 10 0M66 48 q5 -8 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M44 46 q5 5 10 0M66 46 q5 5 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M54 57 q6 6 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M53 55 q7 12 14 0z\" style=\"fill:rgb(143, 51, 36);stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M54 60 q6 -5 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"24\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"102\" y=\"14\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"109\" y=\"6\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-oral-butler": {"nom": "Écho", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse class=\"b-ombre\" cx=\"60\" cy=\"127\" rx=\"30\" ry=\"3.5\" style=\"fill:color(srgb 0.870588 0.827451 0.788235 / 0.18)\"><\/ellipse><g><circle cx=\"60\" cy=\"52\" r=\"52\" style=\"fill:rgb(213, 100, 42);opacity:0.07\"><\/circle><circle cx=\"60\" cy=\"52\" r=\"40\" style=\"fill:rgb(213, 100, 42);opacity:0.09\"><\/circle><\/g><g class=\"b-fete\" style=\"fill:none;stroke:rgb(240, 184, 119);stroke-width:2.6px;stroke-linecap:round\"><path d=\"M20 38 q-9 15 0 30\"><\/path><path d=\"M11 31 q-14 22 0 44\"><\/path><path d=\"M100 38 q9 15 0 30\"><\/path><path d=\"M109 31 q14 22 0 44\"><\/path><path d=\"M100 12 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z\" style=\"fill:rgb(201, 162, 74);stroke:none\"><\/path><\/g><g><path d=\"M38 124 q0 -6 8 -6 h28 q8 0 8 6z\" style=\"fill:rgb(154, 143, 132)\"><\/path><rect x=\"57\" y=\"96\" width=\"6\" height=\"23\" rx=\"2\" style=\"fill:rgb(154, 143, 132)\"><\/rect><path d=\"M27 50 v20 q0 27 33 27 q33 0 33 -27 v-20\" style=\"fill:none;stroke:rgb(154, 143, 132);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"27\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><circle cx=\"93\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><rect x=\"52\" y=\"84\" width=\"16\" height=\"9\" rx=\"2\" style=\"fill:color(srgb 0.497255 0.461176 0.425098)\"><\/rect><path d=\"M32 38 A28 28 0 0 1 88 38 V77 Q88 86 79 86 H41 Q32 86 32 77 Z\" style=\"fill:rgb(222, 211, 201);stroke:color(srgb 0.0705882 0.0627451 0.054902 / 0.7);stroke-width:1.6px\"><\/path><path d=\"M40 18 h40 M35 25 h50 M33 32 h54\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;opacity:0.32\"><\/path><rect x=\"32\" y=\"67\" width=\"56\" height=\"8\" style=\"fill:rgb(213, 100, 42)\"><\/rect><path d=\"M38 30 q2 -12 12 -16\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.55\"><\/path><ellipse cx=\"42\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><ellipse cx=\"78\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><g class=\"b-yeux\"><ellipse cx=\"49\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><ellipse cx=\"71\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><circle cx=\"50.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M44 48 q5 -8 10 0M66 48 q5 -8 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M44 46 q5 5 10 0M66 46 q5 5 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M54 57 q6 6 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M53 55 q7 12 14 0z\" style=\"fill:rgb(143, 51, 36);stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M54 60 q6 -5 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"24\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"102\" y=\"14\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"109\" y=\"6\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}};
  /* ---------- fin CONFIG ---------- */
  if (typeof APPLI === "undefined") var APPLI = null;   /* ancien bloc CONFIG sans APPLI : mode site */
  if (typeof MASCOTTES === "undefined") var MASCOTTES = null;
  /* sources des cartes : le site lui-même, ou (appli) chaque site, chargé seulement quand il sert */
  var SOURCES = APPLI ? APPLI.sources : [{ site: SITE, url: DONNEES, nom: NOM }];
  var MASC = MASCOTTES || {};
  if (!APPLI) MASC[SITE] = MASCOTTE;

  /* ============================================================
     PROGRESSION
     ============================================================ */
  var CLE = "par-coeur";
  var INTERVALLES = [0, 1, 3, 7, 14, 30, 60];
  var MAITRISE = 4;   /* boîte à partir de laquelle une carte compte comme acquise */
  var PAQUET_REV = 20, LIBRE_N = 12;

  function etatNeuf() { return { app: "par-coeur", v: 1, cartes: {}, xp: 0, jours: {}, seances: 0, son: true, sites: {} }; }
  function lire() {
    try {
      var t = localStorage.getItem(CLE), e = t && JSON.parse(t);
      if (e && e.app === "par-coeur" && typeof e.cartes === "object") {
        e.jours = e.jours || {}; e.sites = e.sites || {}; e.xp = e.xp || 0;
        return e;
      }
    } catch (x) {}
    return etatNeuf();
  }
  var etat = lire(), stockageOk = true;
  function enregistrer() {
    try { localStorage.setItem(CLE, JSON.stringify(etat)); stockageOk = true; } catch (x) { stockageOk = false; }
    if (window.Compte) Compte.modifie(CLE);   /* synchronisation en ligne si un compte est connecté (commun/compte) */
  }
  var DECALAGE = parseInt(new URLSearchParams(location.search).get("decalage") || "0", 10) || 0;   /* tests : ?decalage=3 */
  function jourNum(d) { return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }
  function aujourdhui() { return jourNum(new Date()) + DECALAGE; }
  function semaine(d) { return Math.floor((d + 3) / 7); }
  function serie() {
    var s = {}, n = 0, w = semaine(aujourdhui());
    Object.keys(etat.jours).forEach(function (d) { s[semaine(+d)] = 1; });
    if (!s[w]) w--;   /* la semaine en cours ne casse pas la série tant qu'elle n'est pas finie */
    while (s[w]) { n++; w--; }
    return n;
  }
  function suivi(id) { return etat.cartes[id] || null; }
  function dueIci() { var d = aujourdhui(), n = 0; for (var id in etat.cartes) { var s = etat.cartes[id]; if (id.indexOf(SITE + ":") === 0 && s.b > 0 && s.due <= d) n++; } return n; }
  function duesAilleurs() {
    var d = aujourdhui(), out = {};
    for (var id in etat.cartes) {
      var s = etat.cartes[id], site = id.split(":")[0];
      if (site !== SITE && s.b > 0 && s.due <= d) out[site] = (out[site] || 0) + 1;
    }
    return out;
  }
  if (navigator.storage && navigator.storage.persist) { try { navigator.storage.persist(); } catch (x) {} }

  /* ============================================================
     CARTES DU SITE
     ============================================================ */
  var DATA = {}, UNITES = [], CARTES = [], CARTE = {};
  function h36(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); }
  /* toutes les cartes chargées, dans l'ordre des sources ; identifiant = site de la carte + empreinte de sa clé */
  function preparer() {
    UNITES = []; CARTES = []; CARTE = {};
    SOURCES.forEach(function (src) {
      var D = DATA[src.site];
      if (!D) return;
      D.unites.forEach(function (u) {
        u.n = UNITES.length; u.site = src.site; UNITES.push(u);
        u.paquets.forEach(function (p, pi) {
          p.u = u; p.n = pi;
          p.cartes.forEach(function (k) {
            k.id = src.site + ":" + h36(k.k);
            k.p = p; k.u = u; k.site = src.site;
            if (!CARTE[k.id]) { CARTE[k.id] = k; CARTES.push(k); }
          });
        });
      });
    });
  }
  /* charge les cartes des sites demandés (tous ceux de SOURCES par défaut), puis fin() ; ko() si l'un échoue */
  function chargerSites(sites, fin, ko) {
    var manque = SOURCES.filter(function (s) { return sites.indexOf(s.site) >= 0 && !DATA[s.site]; }), reste = manque.length, rate = false;
    if (!reste) return fin();
    manque.forEach(function (src) {
      var s = document.createElement("script");
      s.src = src.url;
      s.onload = function () {
        var D = window.PAR_COEUR_DATA && window.PAR_COEUR_DATA[src.site];
        if (!D) return erreur();
        DATA[src.site] = D; styleSite(D);
        if (--reste === 0 && !rate) { preparer(); fin(); }
      };
      s.onerror = erreur;
      document.head.appendChild(s);
    });
    function erreur() { if (rate) return; rate = true; (ko || erreurChargement)(); }
  }
  function erreurChargement() { ecran.innerHTML = '<div class="vide"><p>Les cartes n\'ont pas pu être chargées. Vérifie la connexion, puis réessaie.</p><button class="btn" data-a="fermer">' + (APPLI ? "Revenir" : "Fermer") + '</button></div>'; }
  function charger(fin) { chargerSites(SOURCES.map(function (s) { return s.site; }), fin); }
  function siteDe(id) { return String(id).split(":")[0]; }
  function vues(liste) { return liste.filter(function (k) { return etat.cartes[k.id]; }); }
  function acquises(liste) { return liste.filter(function (k) { var s = etat.cartes[k.id]; return s && s.b >= MAITRISE; }); }
  function cartesU(u) { var t = []; u.paquets.forEach(function (p) { t = t.concat(p.cartes); }); return t; }
  function paquetFait(p) { return p.cartes.every(function (k) { return etat.cartes[k.id]; }); }
  var uniteChoisie = null;   /* chapitre d'où l'appli a été ouverte : « Apprendre » commence par lui */
  function prochainPaquet() {
    if (uniteChoisie) for (var k = 0; k < uniteChoisie.paquets.length; k++) if (!paquetFait(uniteChoisie.paquets[k])) return uniteChoisie.paquets[k];
    for (var i = 0; i < UNITES.length; i++) for (var j = 0; j < UNITES[i].paquets.length; j++) if (!paquetFait(UNITES[i].paquets[j])) return UNITES[i].paquets[j];
    return null;
  }
  function dues() { var d = aujourdhui(); return CARTES.filter(function (k) { var s = etat.cartes[k.id]; return s && s.b > 0 && s.due <= d; }); }

  /* ============================================================
     OUTILS
     ============================================================ */
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function sansBalises(h) { var d = document.createElement("div"); d.innerHTML = h; return d.textContent.replace(/\s+/g, " ").trim(); }
  function melange(t) { t = t.slice(); for (var i = t.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = t[i]; t[i] = t[j]; t[j] = x; } return t; }
  function pick(t) { return t[Math.floor(Math.random() * t.length)]; }
  function pluriel(n, s, p) { return n + " " + (n > 1 ? (p || s + "s") : s); }
  var reduit = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* niveaux */
  var TITRES = ["Page blanche", "Curieux", "Apprenti", "Fiche bristol", "Surligneur", "Tête bien faite", "Habitué du CDI", "Machine à cartes", "Mémoire vive",
    "Archiviste", "Encyclopédie de poche", "Bachelier en herbe", "Mémoire d'éléphant", "Érudit", "Grand oral", "Mention bien", "Mention très bien",
    "Félicitations du jury", "Major de promo", "Légende du bac"];
  function seuil(n) { return 50 * n * (n - 1); }
  function niveau(xp) { var n = 1; while (xp >= seuil(n + 1)) n++; return n; }
  function titre(n) { return n <= TITRES.length ? TITRES[n - 1] : "Légende du bac ★" + (n - TITRES.length); }

  /* La mascotte : celle du site (CONFIG MASCOTTE = { nom, svg }), sinon Bristol, une fiche bristol à anneau.
     Contrat du SVG (viewBox 0 0 120 132) : classes b-yeux, b-yeux-joie, b-yeux-dort, b-sourire, b-ouverte, b-moue,
     b-zzz, b-fete (accessoire montré à l'accueil et au bilan) ; les humeurs joie / triste / dort les montrent ou les cachent. */
  var SVG_BRISTOL = '<svg viewBox="0 0 120 132" aria-hidden="true">' +
      '<ellipse class="b-ombre" cx="60" cy="127" rx="34" ry="4"/>' +
      '<g class="b-corps">' +
      '<path class="b-bras" d="M20 84 q-12 2 -15 -11"/><path class="b-bras" d="M100 84 q12 2 15 -11"/>' +
      '<path class="b-pied" d="M38 117 h16 v6 h-16z"/><path class="b-pied" d="M66 117 h16 v6 h-16z"/>' +
      '<rect class="b-fiche" x="16" y="30" width="88" height="88" rx="9"/>' +
      '<path class="b-bandeau" d="M25 30 h70 a9 9 0 0 1 9 9 v9 h-88 v-9 a9 9 0 0 1 9 -9z"/>' +
      '<path class="b-ligne" d="M28 100 h64M28 109 h44"/>' +
      '<circle class="b-trou" cx="60" cy="39" r="3.2"/>' +
      '<g class="b-yeux"><ellipse cx="46" cy="70" rx="7" ry="8.5" fill="#fff" stroke="var(--trait)" stroke-width="2.4"/><ellipse cx="74" cy="70" rx="7" ry="8.5" fill="#fff" stroke="var(--trait)" stroke-width="2.4"/>' +
      '<circle class="b-pup" cx="47.5" cy="72" r="3.8"/><circle class="b-pup" cx="75.5" cy="72" r="3.8"/><circle cx="49" cy="70" r="1.3" fill="#fff"/><circle cx="77" cy="70" r="1.3" fill="#fff"/></g>' +
      '<path class="b-yeux-joie" d="M39 73 q7 -9 14 0M67 73 q7 -9 14 0"/>' +
      '<path class="b-yeux-dort" d="M39 71 q7 6 14 0M67 71 q7 6 14 0"/>' +
      '<ellipse class="b-joue" cx="34" cy="84" rx="5" ry="3"/><ellipse class="b-joue" cx="86" cy="84" rx="5" ry="3"/>' +
      '<path class="b-bouche b-sourire" d="M53 85 q7 7 14 0"/>' +
      '<path class="b-bouche b-ouverte" d="M51 83 q9 13 18 0z"/>' +
      '<path class="b-bouche b-moue" d="M53 89 q7 -5 14 0"/>' +
      '<g class="b-fete b-crayon"><path d="M98 22 l14 -14 l6 6 l-14 14z" fill="#f2c14e" stroke="var(--trait)" stroke-width="2" stroke-linejoin="round"/><path d="M98 22 l-3 9 l9 -3z" fill="#f6e3c0" stroke="var(--trait)" stroke-width="2" stroke-linejoin="round"/></g>' +
      '</g><g class="b-zzz"><text x="96" y="30">z</text><text x="104" y="19">z</text><text x="111" y="10">z</text></g></svg>';
  var NOM_MASCOTTE = (MASCOTTE && MASCOTTE.nom) || "Bristol";
  /* site : mascotte de la matière de ce site (appli : celle de la carte en cours) ; sinon celle du site, ou Bristol */
  function bristol(humeur, taille, extra, site) {
    var m = (site && MASC[site]) || MASCOTTE;
    return '<div class="bristol ' + (humeur || "") + ' ' + (extra || "") + '"' + (site && APPLI ? ' data-s="' + esc(site) + '"' : '') + ' style="width:' + (taille || 96) + 'px">' + ((m && m.svg) || SVG_BRISTOL) + '</div>';
  }
  function animer(el, c) { if (!el) return; el.classList.remove("saute", "secoue", "fete"); void el.offsetWidth; el.classList.add(c); }

  /* sons (petits, synthétisés, coupables) */
  var audio = null;
  function son(type) {
    if (etat.son === false) return;
    try {
      audio = audio || new (window.AudioContext || window.webkitAudioContext)();
      if (audio.state === "suspended") audio.resume();
      var N = { ok: [[660, 0], [990, .09]], ko: [[247, 0], [196, .12]], niveau: [[523, 0], [659, .1], [784, .2], [1047, .32]],
        fin: [[523, 0], [659, .12], [784, .24], [1047, .4], [784, .55], [1047, .7]], tourne: [[440, 0]] }[type];
      var t0 = audio.currentTime + .02;
      N.forEach(function (n) {
        var o = audio.createOscillator(), g = audio.createGain();
        o.type = type === "ko" ? "sine" : "triangle"; o.frequency.value = n[0];
        g.gain.setValueAtTime(0, t0 + n[1]);
        g.gain.linearRampToValueAtTime(type === "ko" ? .09 : type === "tourne" ? .05 : .12, t0 + n[1] + .015);
        g.gain.exponentialRampToValueAtTime(.0008, t0 + n[1] + (type === "ko" ? .32 : .28));
        o.connect(g); g.connect(audio.destination); o.start(t0 + n[1]); o.stop(t0 + n[1] + .35);
      });
    } catch (x) {}
  }
  function vibre(ms) { try { if (etat.son !== false && navigator.vibrate) navigator.vibrate(ms); } catch (x) {} }
  function confettis(n) {
    if (reduit) return;
    var box = document.createElement("div"); box.className = "confettis"; box.setAttribute("aria-hidden", "true");
    var c = ["var(--acc)", "#E8473F", "#0E8F87", "#7656E0", "#2FA968", "#F0C24A"];
    for (var i = 0; i < (n || 60); i++) {
      var s = document.createElement("i");
      s.style.cssText = "--x:" + Math.random() * 100 + "vw;--dx:" + (Math.random() * 30 - 15) + "vw;--r:" + (Math.random() * 900 - 450) + "deg;--d:" + (1.6 + Math.random() * 1.6) + "s;--t:" + Math.random() * .4 + "s;background:" + c[i % c.length] + (i % 3 ? "" : ";border-radius:50%");
      box.appendChild(s);
    }
    voile.appendChild(box);
    setTimeout(function () { box.remove(); }, 3800);
  }
  function plusXP(n, ancre) {
    if (reduit || !ancre || !n) return;
    var r = ancre.getBoundingClientRect(), s = document.createElement("div");
    s.className = "xp-vol"; s.textContent = "+" + n + " XP";
    s.style.left = (r.left + r.width / 2) + "px"; s.style.top = (r.top - 6) + "px";
    voile.appendChild(s); setTimeout(function () { s.remove(); }, 1300);
  }
  function compter(el, de, a, ms) {
    if (!el) return;
    if (reduit) { el.textContent = a; return; }
    var t0 = performance.now();
    (function pas(t) { var k = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(de + (a - de) * e); if (k < 1) requestAnimationFrame(pas); })(t0);
  }

  /* ============================================================
     CALQUE (Shadow DOM)
     ============================================================ */
  var hote, racine, voile, barre, ecran, dernierFocus = null, ouvert = false, S = null;
  function construire() {
    if (hote) return;
    hote = document.createElement("div");
    hote.id = "par-coeur";
    document.body.appendChild(hote);
    racine = hote.attachShadow({ mode: "open" });
    var st = document.createElement("style");
    /* noms internes (fond, encre, acc, vert, rouge…) distincts de ceux du site : --ok: var(--ok) serait une boucle */
    st.textContent = ":host{" + Object.keys(COULEURS).map(function (k) { return "--" + k + ":" + COULEURS[k] + ";"; }).join("") +
      "--f-texte:" + POLICES.texte + ";--f-titre:" + POLICES.titre + "}" + CSS;
    racine.appendChild(st);
    voile = document.createElement("div");
    voile.className = "voile";
    voile.setAttribute("role", "dialog");
    voile.setAttribute("aria-modal", "true");
    voile.setAttribute("aria-label", "Par cœur · " + NOM);
    voile.innerHTML = '<div class="barre"></div><div class="ecran" tabindex="-1"></div><div class="annonce" aria-live="polite"></div>';
    racine.appendChild(voile);
    barre = voile.querySelector(".barre"); ecran = voile.querySelector(".ecran");
    voile.addEventListener("click", clic);
    voile.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); retour(); } });
  }
  function styleSite(D) {   /* règles CSS du site utiles au rendu de ses cartes (fractions de PC…), une fois par site */
    if (D.css && !D.__style) {
      var s = document.createElement("style"); s.className = "site"; s.textContent = D.css; racine.insertBefore(s, voile); D.__style = true;
    }
  }
  function annonce(t) { var a = voile.querySelector(".annonce"); a.textContent = ""; setTimeout(function () { a.textContent = t; }, 30); }

  function ouvrir(uniteId) {
    construire();
    etat = lire();
    if (!APPLI) etat.sites[SITE] = { nom: NOM, url: location.pathname };
    if (ouvert) return;
    ouvert = true;
    dernierFocus = document.activeElement;
    document.documentElement.style.overflow = "hidden";
    voile.classList.add("on");
    if (APPLI) { voile.classList.add("page"); return APPLI_DEBUT(); }   /* appli : page pleine, jamais fermée */
    if (!reduit) { voile.classList.remove("entre"); void voile.offsetWidth; voile.classList.add("entre"); }
    history.pushState({ parCoeur: 1 }, "");
    ecran.innerHTML = '<div class="vide">' + bristol("", 90, "flotte") + '<p>Chargement des cartes…</p></div>';
    charger(function () {
      uniteChoisie = null;
      UNITES.forEach(function (u) { if (u.id === uniteId) uniteChoisie = u; });
      if (uniteId) deplies[uniteId] = true;
      accueil();
    });
  }
  function fermer(parHistorique) {
    if (!ouvert || APPLI) return;
    if (S) S = null;
    ouvert = false;
    voile.classList.remove("on", "seance");
    document.documentElement.style.overflow = "";
    majBouton();
    if (!parHistorique) history.back();
    if (dernierFocus && dernierFocus.focus) try { dernierFocus.focus({ preventScroll: true }); } catch (x) {}
  }
  function retour() { if (S) quitterSeance(); else if (!APPLI) fermer(); }
  var attente = null;   /* action à lancer une fois revenu à l'accueil de l'appli (bouton « Paquet suivant »…) */
  function puis(f) { attente = f; history.back(); }
  window.addEventListener("popstate", function () {
    if (!ouvert) return;
    if (S) {
      S = null; voile.classList.remove("seance");
      var f = attente; attente = null;
      if (f) f(); else accueil();
    } else if (!APPLI) fermer(true);
  });

  /* ============================================================
     ACCUEIL DE L'APPLI
     ============================================================ */
  var deplies = {};
  function majBarre(enSeance) {
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1);
    barre.innerHTML = enSeance
      ? '<button class="rond" data-a="quitter" aria-label="Quitter la séance">' + IC.x + '</button><div class="prog" aria-hidden="true"><i style="width:0"></i></div><div class="combo" aria-live="polite"></div>'
      : '<button class="rond" data-a="fermer" aria-label="Revenir au site">' + IC.x + '</button>' +
        '<div class="b-titre"><b>Par cœur</b><span>' + esc(NOM) + '</span></div>' +
        '<div class="pastilles"><span class="pastille" title="Série de semaines">' + IC.feu + serie() + '</span>' +
        '<span class="pastille niv" title="' + esc(titre(n)) + ' · ' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP">Niv. ' + n + '</span></div>';
  }
  function message(nd, pro) {
    var h = new Date().getHours(), pr = window.Compte && Compte.profil() ? Compte.profil().nom : "";
    var salut = (h < 12 ? "Bonjour" : h < 18 ? "Salut" : "Bonsoir") + (pr ? " " + pr : "") + " !";
    if (!vues(CARTES).length) return salut + " Je suis " + NOM_MASCOTTE + ". Ici, on apprend par cœur ce qu'il faut savoir sans réfléchir le jour du bac. Commence par le premier paquet : quelques cartes, cinq minutes.";
    if (nd) return salut + " " + pluriel(nd, "carte t'attend", "cartes t'attendent") + " aujourd'hui. Les revoir maintenant, c'est ce qui les fait rester.";
    if (pro) return salut + " Rien à revoir pour l'instant. Un paquet de plus ?";
    return "Tu as vu toutes les cartes de ce site. Reviens quand elles seront dues, ou entraîne-toi librement.";
  }
  function accueil() {
    S = null;
    voile.classList.remove("seance");
    majBarre(false);
    var nd = dues().length, pro = prochainPaquet(), nv = vues(CARTES).length, na = acquises(CARTES).length;
    var ail = duesAilleurs(), ailH = Object.keys(ail).filter(function (s) { return etat.sites[s]; }).map(function (s) {
      return '<a href="' + esc(etat.sites[s].url) + '">' + esc(etat.sites[s].nom) + ' : ' + ail[s] + '</a>';
    }).join("");
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1);
    var h = '<div class="tete">' + bristol(nd ? "" : (pro ? "" : "dort"), 92, "flotte") + '<div class="bulle">' + esc(message(nd, pro)) + '</div></div>';
    h += '<div class="actions">';
    if (nd) h += '<button class="btn grand acc" data-a="reviser">' + IC.boucle + '<span>Réviser <small>' + pluriel(Math.min(nd, PAQUET_REV), "carte") + (nd > PAQUET_REV ? ' sur ' + nd : '') + '</small></span></button>';
    if (pro) h += '<button class="btn grand ' + (nd ? '' : 'acc') + '" data-a="apprendre" data-u="' + pro.u.n + '" data-p="' + pro.n + '">' + IC.plus + '<span>Apprendre <small>' + esc(pro.u.court) + ' · ' + esc(pro.titre) + '</small></span></button>';
    if (nv >= 4) h += '<button class="btn grand" data-a="libre">' + IC.de + '<span>Entraînement libre <small>sans toucher aux boîtes</small></span></button>';
    h += '</div>';
    if (ailH) h += '<div class="ailleurs"><b>À revoir dans tes autres matières</b>' + ailH + '</div>';
    h += '<div class="stats"><div><b>' + nv + '</b><span>vues sur ' + CARTES.length + '</span></div><div><b>' + na + '</b><span>acquises</span></div><div><b>' + nd + '</b><span>à revoir</span></div></div>';
    h += '<h2 class="sec">Le parcours</h2>';
    UNITES.forEach(function (u) {
      var t = cartesU(u), v = vues(t).length, a = acquises(t).length, ouv = deplies[u.id] !== undefined ? deplies[u.id] : (pro && pro.u === u);
      h += '<section class="unite' + (ouv ? ' ouverte' : '') + '" id="u-' + esc(u.id) + '"><button class="u-tete" data-a="deplier" data-u="' + u.n + '" aria-expanded="' + !!ouv + '">' +
        '<span class="u-t"><b>' + esc(u.court) + '</b><small>' + v + ' / ' + t.length + ' vues · ' + a + ' acquises</small></span>' +
        '<span class="u-jauge" aria-hidden="true"><i style="width:' + Math.round(v / t.length * 100) + '%"></i><i class="a" style="width:' + Math.round(a / t.length * 100) + '%"></i></span>' + IC.chevron + '</button>' +
        '<ol class="noeuds">' + u.paquets.map(function (p, i) {
          var fait = paquetFait(p), acq = fait && acquises(p.cartes).length === p.cartes.length, prochain = p === pro;
          return '<li style="--dx:' + [0, 44, 66, 44, 0, -44, -66, -44][i % 8] + 'px"><button class="noeud' + (fait ? ' fait' : '') + (acq ? ' acq' : '') + (prochain ? ' prochain' : '') + '" data-a="paquet" data-u="' + u.n + '" data-p="' + i + '" aria-label="' + esc(p.titre) + (fait ? ' (vu)' : '') + '">' +
            (acq ? IC.etoile : fait ? IC.coche : '<span>' + (i + 1) + '</span>') + '</button><span class="n-t">' + esc(p.titre) + ' <small>' + pluriel(p.cartes.length, "carte") + '</small></span></li>';
        }).join("") + '</ol></section>';
    });
    h += '<h2 class="sec">Profil</h2><div class="profil">' +
      '<div class="p-niv">' + bristol("joie", 64) + '<div><b>Niveau ' + n + ' · ' + esc(titre(n)) + '</b><div class="jauge"><i style="width:' + Math.round((etat.xp - bas) / (haut - bas) * 100) + '%"></i></div><small>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP · série de ' + pluriel(serie(), "semaine") + '</small></div></div>' +
      '<label class="ligne"><input type="checkbox" data-a="son"' + (etat.son !== false ? ' checked' : '') + '> Sons et vibrations</label>' +
      (window.Compte ? '<div class="compte-pq"></div>' : '') +
      '<details><summary>Comment ça marche</summary><p>Un paquet = quelques cartes nouvelles : tu les découvres, tu les reconnais parmi d\'autres, puis tu les retrouves de tête. Ensuite chaque carte revient le lendemain, puis à 3, 7, 14, 30 et 60 jours si tu la sais ; une carte ratée revient le lendemain. Elle est acquise à partir de la boîte 4. Pas de séance obligatoire : les cartes dues t\'attendent.</p>' +
      '<p>Ta progression est enregistrée sur ce téléphone et partagée entre tous les sites de révision : un seul niveau, une seule série. Pour la retrouver sur un autre appareil, connecte-toi avec Google (carte « Compte ») ; sans compte, enregistre-la dans un fichier, puis ouvre ce fichier sur l\'autre appareil.</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="exporter">Enregistrer ma progression</button><label class="btn petit">Reprendre une progression<input type="file" accept=".json,application/json" data-a="importer" hidden></label></div></details>' +
      (stockageOk ? '' : '<p class="alerte">Ce navigateur refuse l\'enregistrement : ta progression sera perdue en fermant la page.</p>') + '</div>';
    ecran.innerHTML = h;
    ecran.scrollTop = 0;
    if (window.Compte) Compte.carte(ecran.querySelector(".compte-pq"));
    var f = ecran.querySelector(".actions .btn"); if (f) f.focus({ preventScroll: true });
    var cb = ecran.querySelector("[data-a=son]"); if (cb) cb.onchange = function () { etat.son = cb.checked; enregistrer(); };
    var fi = ecran.querySelector("[data-a=importer]"); if (fi) fi.onchange = function () { importer(fi.files[0]); };
  }
  function importer(f) {
    if (!f) return;
    var r = new FileReader();
    r.onload = function () {
      try {
        var e = JSON.parse(r.result);
        if (!e || e.app !== "par-coeur" || typeof e.cartes !== "object") throw 0;
        if (!confirm("Remplacer la progression de ce téléphone par celle du fichier ?")) return;
        etat = e; etat.jours = etat.jours || {}; etat.sites = etat.sites || {}; enregistrer(); accueil();
      } catch (x) { alert("Ce fichier n'est pas une progression « Par cœur »."); }
    };
    r.readAsText(f);
  }
  function exporter() {
    var a = document.createElement("a"), d = new Date();
    a.href = URL.createObjectURL(new Blob([JSON.stringify(etat)], { type: "application/json" }));
    a.download = "par-coeur-" + d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0") + ".json";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  }

  function clic(e) {
    var b = e.target.closest("[data-a]");
    if (!b || b.tagName === "INPUT") return;
    var a = b.getAttribute("data-a");
    if (b.tagName === "A") return;
    if (a === "fermer") return APPLI ? accueil() : fermer();
    if (a === "quitter") return quitterSeance();
    if (a === "reviser") return demarrer("revision");
    if (a === "libre") return demarrer("libre");
    if (a === "exporter") return exporter();
    if (a === "apprendre" || a === "paquet") {
      var p = UNITES[+b.getAttribute("data-u")].paquets[+b.getAttribute("data-p")];
      return demarrer(paquetFait(p) ? "repasse" : "apprendre", p);
    }
    if (a === "deplier") {
      var u = UNITES[+b.getAttribute("data-u")], sec = b.parentNode, o = !sec.classList.contains("ouverte");
      deplies[u.id] = o; sec.classList.toggle("ouverte", o); b.setAttribute("aria-expanded", o);
    }
  }

  /* ============================================================
     SÉANCES
     type : apprendre (cartes nouvelles d'un paquet), revision (cartes dues),
            libre (cartes vues, boîtes inchangées), repasse (un paquet déjà vu, boîtes inchangées)
     étapes : decouvre, qcm, rappel
     ============================================================ */
  function nouvelleS(type, etapes, extra) {
    var s = { type: type, etapes: etapes, j: 0, reprises: {}, bons: 0, total: 0, rates: [], xp: 0, combo: 0, comboMax: 0, xpAvant: etat.xp,
              tm: Date.now(), duree: 0, parSite: {} };
    for (var k in (extra || {})) s[k] = extra[k];
    return s;
  }
  /* temps réellement passé : chaque réponse ajoute le temps écoulé depuis la précédente (plafonné à 2 min 30,
     page cachée exclue) au total de la séance et à celui du jour ; il affine aussi la durée moyenne de chaque
     type d'exercice (etat.durees, en secondes), qui sert à remplir la dose du jour de l'appli */
  function chrono(type) {
    if (!S) return;
    var t = Date.now(), dt = Math.min(t - S.tm, 150000), d = aujourdhui();
    S.tm = t;
    if (dt <= 0) return;
    S.duree += dt;
    etat.temps = etat.temps || {};
    etat.temps[d] = Math.round((etat.temps[d] || 0) + dt / 1000);
    if (type && dt >= 2000 && dt < 150000) {   /* une réponse en moins de 2 s ne dit rien de la durée d'un exercice */
      etat.durees = etat.durees || {};
      var m = etat.durees[type];
      etat.durees[type] = Math.round(typeof m === "number" ? m * .8 + dt / 1000 * .2 : dt / 1000);
    }
  }
  document.addEventListener("visibilitychange", function () {
    if (!S) return;
    if (document.hidden) { chrono(); S.cache = true; } else if (S.cache) { S.tm = Date.now(); S.cache = false; }
  });
  /* activité par matière (site) : dernier jour, et bilan de la séance */
  function activite(site, bon, neuve) {
    var d = aujourdhui();
    etat.derniers = etat.derniers || {};
    etat.derniers[site] = d;
    var p = S.parSite[site] = S.parSite[site] || { bons: 0, total: 0, neuves: 0 };
    if (neuve) p.neuves++; else { p.total++; if (bon) p.bons++; }
  }
  function distracteurs(k, n) {
    var rt = sansBalises(k.r), vus = {}; vus[rt] = 1;
    var memeU = [], autres = [];
    melange(CARTES).forEach(function (c) {
      if (c === k || c.g !== k.g || c.site !== k.site) return;
      var t = sansBalises(c.r); if (vus[t]) return; vus[t] = 1;
      (c.u === k.u ? memeU : autres).push(c);
    });
    return memeU.concat(autres).slice(0, n);
  }
  function peutQCM(k) { return k.g && distracteurs(k, 3).length === 3; }
  /* exercice principal d'une carte : citation à trous, réponse à points clés, ou carte de tête */
  function principal(k) { return k.cit ? "trous" : k.pts ? "points" : "rappel"; }
  function court(h, n) { var t = sansBalises(h); return t.length <= (n || 110) ? t : ""; }
  /* exercices sur plusieurs cartes : remettre des dates dans l'ordre, relier deux colonnes */
  function exosGroupe(liste, reserve) {
    /* les cartes d'un exercice viennent toutes du même site (l'appli mêle plusieurs matières) */
    var et = [], vusD = {}, datees = liste.filter(function (k) { return typeof k.date === "number"; });
    var sd = datees.length ? pick(datees).site : null;
    var dat = melange(liste.concat(melange(reserve || []))).filter(function (k) {
      if (typeof k.date !== "number" || k.site !== sd || vusD[k.date]) return false; vusD[k.date] = 1; return true;
    });
    if (dat.length >= 4 && datees.length) et.push({ k: "ordre", ids: dat.slice(0, Math.min(5, dat.length)).map(function (k) { return k.id; }) });
    var parG = {};
    function cg(k) { return k.site + "|" + k.g; }
    liste.concat(reserve || []).forEach(function (k) {
      if (!k.g || !(k.qc || court(k.q)) || !(k.rc || court(k.r))) return;
      var t = k.rc || court(k.r), g = cg(k); (parG[g] = parG[g] || {})[t] = parG[g][t] || k;
    });
    var gs = Object.keys(parG).filter(function (g) { return Object.keys(parG[g]).length >= 4 && liste.some(function (k) { return cg(k) === g; }); });
    if (gs.length) {
      var g = pick(gs), cand = Object.keys(parG[g]).map(function (t) { return parG[g][t]; });
      var dans = melange(cand.filter(function (k) { return liste.indexOf(k) >= 0; })), hors = melange(cand.filter(function (k) { return liste.indexOf(k) < 0; }));
      et.push({ k: "relier", ids: dans.concat(hors).slice(0, 4).map(function (k) { return k.id; }) });
    }
    return et;
  }
  function inserer(et, extra) { extra.forEach(function (e) { et.splice(Math.floor(et.length / 2 + Math.random() * (et.length / 2 + 1)), 0, e); }); return et; }
  /* étapes d'un paquet de cartes nouvelles : découverte, QCM, relier, de tête, ordre (mode « apprendre ») */
  function etapesApprendre(p) {
    var et = [], neuves = p.cartes.filter(function (k) { return !etat.cartes[k.id]; });
    neuves.forEach(function (k) { et.push({ k: "decouvre", id: k.id }); });
    melange(neuves.filter(peutQCM)).forEach(function (k) { et.push({ k: "qcm", id: k.id, mode: "apprendre" }); });
    var gr = exosGroupe(neuves, vues(cartesU(p.u)));
    gr.filter(function (e) { return e.k === "relier"; }).forEach(function (e) { et.push(e); });
    melange(neuves).forEach(function (k) { et.push({ k: principal(k), id: k.id, neuve: true, mode: "apprendre" }); });
    gr.filter(function (e) { return e.k === "ordre"; }).forEach(function (e) { et.push(e); });
    return et;
  }
  /* une étape par carte déjà vue (QCM en boîte 1, de tête ensuite) ; mode = revision, libre ou repasse */
  function etapeRevue(k, mode) {
    var s = etat.cartes[k.id], b = s ? s.b : 1;
    if ((b <= 1 || (mode !== "revision" && Math.random() < .4)) && peutQCM(k)) return { k: "qcm", id: k.id, mode: mode };
    if (k.inv && b >= 2 && !k.cit && !k.pts && Math.random() < .35) return { k: "rappel", id: k.id, inv: true, mode: mode };
    return { k: principal(k), id: k.id, mode: mode };
  }
  function demarrer(type, p) {
    var et = [];
    if (type === "apprendre") et = etapesApprendre(p);
    else {
      var liste;
      if (type === "revision") liste = dues().sort(function (a, b) { return etat.cartes[a.id].due - etat.cartes[b.id].due; }).slice(0, PAQUET_REV);
      else if (type === "repasse") liste = p.cartes.slice();
      else liste = vues(CARTES).map(function (k) { var s = etat.cartes[k.id]; return { k: k, p: (7 - s.b) * 1.2 + Math.max(0, s.ko * 2 - s.ok) + Math.random() * 4 }; })
        .sort(function (a, b) { return b.p - a.p; }).slice(0, LIBRE_N).map(function (x) { return x.k; });
      if (!liste.length) return;
      melange(liste).forEach(function (k) { et.push(etapeRevue(k, type)); });
      inserer(et, exosGroupe(liste, vues(CARTES)));
    }
    lancer(type, et, { p: p });
  }
  function lancer(type, et, extra) {
    S = nouvelleS(type, et, extra);
    voile.classList.add("seance");
    history.pushState({ parCoeur: 2 }, "");
    majBarre(true);
    etape();
  }
  function quitterSeance() {
    if (!S) return;
    if (S.j > 0 && S.j < S.etapes.length && !confirm("Quitter la séance ? Ce que tu as déjà fait est enregistré.")) return;
    history.back();   /* popstate revient à l'accueil */
  }
  function progres() { var i = barre.querySelector(".prog i"); if (i) i.style.width = Math.min(100, Math.round(S.j / Math.max(1, S.etapes.length) * 100)) + "%"; }
  function etape() {
    progres();
    ecran.scrollTop = 0;
    if (S.j >= S.etapes.length) return bilan();
    var it = S.etapes[S.j];
    S.site = siteDe(it.id || it.ids[0]);
    ({ decouvre: etDecouvre, qcm: etQCM, rappel: etRappel, trous: etTrous, points: etPoints, ordre: etOrdre, relier: etRelier })[it.k](it);
  }
  function suivant() { S.j++; etape(); }
  function nomS() { return { apprendre: "Nouvelles cartes", revision: "Révisions", libre: "Entraînement libre", repasse: "Revoir le paquet", dose: "Dose du jour" }[S.type]; }
  function compte(k) {
    var n = 0, i = 0;
    S.etapes.forEach(function (e, j) { if (e.k === k) { n++; if (j <= S.j) i++; } });
    return i + " / " + n;
  }
  function entete(it, label) { return '<div class="etape">' + (it.reprise ? "Encore une fois" : nomS()) + ' · ' + label + '</div>'; }
  function frHTML(k) { return k.fr ? '<details class="fr-pli"><summary>En français</summary><div class="fr">' + k.fr + '</div></details>' : ''; }
  function ctx(k) { return '<div class="ctx">' + esc(k.u.court) + ' · ' + esc(k.t || "") + '</div>'; }
  function pied(btns) { return '<div class="pied" id="pied"><div id="retour"></div><div class="ligne-btn" id="btns">' + btns + '</div></div>'; }
  function bouton(id, txt, cls) { return '<button class="btn ' + (cls || "large acc") + '" id="' + id + '">' + txt + '</button>'; }
  function $(id) { return racine.getElementById(id); }
  function surClic(id, f) { var b = $(id); if (b) { b.onclick = f; b.focus({ preventScroll: true }); } }

  function etDecouvre(it) {
    var k = CARTE[it.id];
    ecran.innerHTML = entete(it, "découverte " + compte("decouvre")) +
      '<div class="carte decouvre">' + ctx(k) + '<div class="q">' + k.q + '</div>' + (k.cit ? '<blockquote class="cit">' + esc(k.cit) + '</blockquote>' : '') +
      '<div class="r">' + k.r + '</div>' + (k.pts ? '<ul class="pts">' + k.pts.map(function (x) { return '<li>' + x + '</li>'; }).join("") + '</ul>' : '') +
      (k.x ? '<div class="x">' + k.x + '</div>' : '') + frHTML(k) + '</div>' +
      '<p class="astuce">Lis la carte, redis-la dans ta tête. Tu vas la retrouver juste après.</p>' + pied(bouton("cont", "J'ai lu"));
    surClic("cont", function () { S.xp += 1; etat.xp += 1; chrono("decouvre"); activite(k.site, true, true); suivant(); });
  }

  function etQCM(it) {
    var k = CARTE[it.id];
    if (!it.opts) it.opts = melange([k].concat(distracteurs(k, 3)));
    ecran.innerHTML = entete(it, "reconnaître " + compte("qcm")) +
      '<div class="carte">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Quelle est la bonne réponse ?") + '</p></div>' +
      '<div class="opts" role="group" aria-label="Réponses possibles">' + it.opts.map(function (o, i) {
        return '<button class="opt" data-i="' + i + '"><span class="lettre">' + "ABCD"[i] + '</span><span class="o-r">' + o.r + '</span></button>';
      }).join("") + '</div>' + pied("");
    var opts = ecran.querySelectorAll(".opt");
    opts.forEach(function (b) {
      b.onclick = function () {
        var o = it.opts[+b.getAttribute("data-i")], bon = o === k;
        opts.forEach(function (x) { x.disabled = true; if (it.opts[+x.getAttribute("data-i")] === k) x.classList.add("bien"); });
        if (!bon) b.classList.add("faux");
        var g = noter(it, bon, 4);
        $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", bon ? pick(BRAVO) : "Ce n'était pas celle-là", bon ? "" : '<p class="pq-ctx">La bonne réponse :</p><div class="r">' + k.r + '</div>' + frHTML(k));
        colorer(); reagir(bon);
        $("btns").innerHTML = bouton("cont", "Continuer");
        surClic("cont", suivant);
        if (g) plusXP(g, $("cont"));
      };
    });
    if (opts[0]) opts[0].focus({ preventScroll: true });
  }

  function etRappel(it) {
    var k = CARTE[it.id], q = it.inv ? k.r : k.q, r = it.inv ? k.q : k.r, qq = it.inv ? (k.qqi || "À quoi cela correspond-il ?") : (k.qq || "La réponse ?");
    ecran.innerHTML = entete(it, "de tête " + compte("rappel")) +
      '<div class="carte flash' + (it.inv ? ' inv' : '') + '" id="flash">' + ctx(k) + '<div class="q">' + q + '</div><p class="qq">' + esc(qq) + '</p><div id="rep"></div></div>' +
      '<p class="astuce">Dis la réponse dans ta tête (ou écris-la au brouillon), puis retourne la carte.</p>' + pied(bouton("voir", "Voir la réponse"));
    surClic("voir", function () {
      son("tourne");
      var f = $("flash"); f.classList.remove("tourne"); void f.offsetWidth; f.classList.add("tourne");
      $("rep").innerHTML = '<div class="r">' + r + '</div>' + (k.x ? '<details class="x-pli"><summary>Le détail</summary><div class="x">' + k.x + '</div></details>' : '') + frHTML(k);
      ecran.querySelector(".astuce").textContent = "Sois honnête : une carte « pas sue » revient plus vite, c'est fait pour.";
      $("btns").innerHTML = '<button class="btn large ko" id="non">Pas su</button><button class="btn large ok" id="oui">Je savais</button>';
      $("oui").onclick = function () { var g = noter(it, true, 6); son("ok"); vibre(12); plusXP(g, this); suivant(); };
      $("non").onclick = function () { noter(it, false, 6); son("ko"); vibre([30, 40, 30]); suivant(); };
      $("oui").focus({ preventScroll: true });
    });
  }

  /* ---- citation à trous : un mot au début et quelques mots à la fin, ou un mot fort au milieu ---- */
  function decouper(t) {
    return t.split(/\s+/).filter(Boolean).map(function (w) {
      var m = w.match(/^([^\p{L}\p{N}]*)(.*?)([^\p{L}\p{N}]*)$/u);
      return { avant: m[1], mot: m[2], apres: m[3] };
    });
  }
  function normMot(w) { return String(w).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’‘]/g, "'"); }
  function choisirTrous(toks) {
    var idx = toks.map(function (t, i) { return t.mot ? i : -1; }).filter(function (i) { return i >= 0; });
    var long = idx.slice().sort(function (a, b) { return toks[b].mot.length - toks[a].mot.length; });
    if (idx.length <= 5) return [long[0]];
    var fin = idx.slice(-Math.min(3, Math.max(2, Math.floor(idx.length / 4))));
    if (Math.random() < .55) {
      var debut = idx.slice(0, 2).filter(function (i) { return fin.indexOf(i) < 0 && toks[i].mot.length > 2; })[0];
      return (debut !== undefined ? [debut] : []).concat(fin);
    }
    var milieu = long.filter(function (i) { return fin.indexOf(i) < 0; })[0];
    return [milieu].concat(fin.slice(-2)).sort(function (a, b) { return a - b; });
  }
  function etTrous(it) {
    var k = CARTE[it.id];
    if (!it.toks) {
      it.toks = decouper(k.cit);
      it.trous = choisirTrous(it.toks);
      var rep = it.trous.map(function (i) { return it.toks[i].mot; }), deja = {};
      rep.forEach(function (w) { deja[normMot(w)] = 1; });
      var autres = [];
      melange(CARTES).some(function (c) {
        if (!c.cit || c === k || c.site !== k.site) return false;
        decouper(c.cit).forEach(function (t) { if (t.mot.length >= 4 && !deja[normMot(t.mot)] && autres.length < 3) { deja[normMot(t.mot)] = 1; autres.push(t.mot); } });
        return autres.length >= 3;
      });
      it.tuiles = melange(rep.concat(autres));
      it.mis = it.trous.map(function () { return -1; });
    }
    var fini = it.fait;
    function texte() {
      return it.toks.map(function (t, i) {
        var n = it.trous.indexOf(i);
        if (n < 0) return esc(t.avant + t.mot + t.apres);
        var w = it.mis[n] >= 0 ? it.tuiles[it.mis[n]] : "", etat2 = fini ? (normMot(w) === normMot(t.mot) ? " juste" : " faux") : "";
        return esc(t.avant) + '<button class="trou' + (w ? " plein" : "") + etat2 + '" data-n="' + n + '"' + (fini ? " disabled" : "") + '>' + (w ? esc(w) : "&nbsp;") + '</button>' +
          (fini && etat2 === " faux" ? '<span class="corr">' + esc(t.mot) + '</span>' : '') + esc(t.apres);
      }).join(" ");
    }
    ecran.innerHTML = entete(it, "compléter " + compte("trous")) +
      '<div class="carte">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Complète la citation.") + '</p>' +
      '<blockquote class="cit trous" id="cit">' + texte() + '</blockquote></div>' +
      '<div class="tuiles" id="tuiles">' + it.tuiles.map(function (w, i) { return '<button class="tuile" data-t="' + i + '"' + (it.mis.indexOf(i) >= 0 || fini ? " disabled" : "") + '>' + esc(w) + '</button>'; }).join("") + '</div>' +
      pied(fini ? "" : bouton("valider", "Valider", "large acc"));
    function maj() { ecran.querySelector("#cit").innerHTML = texte(); ecran.querySelectorAll(".tuile").forEach(function (b) { b.disabled = it.mis.indexOf(+b.getAttribute("data-t")) >= 0; }); var v = $("valider"); if (v) v.disabled = it.mis.indexOf(-1) >= 0; brancher(); }
    function brancher() {
      ecran.querySelectorAll(".trou").forEach(function (b) { b.onclick = function () { it.mis[+b.getAttribute("data-n")] = -1; son("tourne"); maj(); }; });
    }
    ecran.querySelectorAll(".tuile").forEach(function (b) {
      b.onclick = function () { var n = it.mis.indexOf(-1); if (n < 0) return; it.mis[n] = +b.getAttribute("data-t"); son("tourne"); maj(); };
    });
    brancher();
    var v = $("valider");
    if (v) { v.disabled = true; v.onclick = function () {
      it.fait = true; fini = true;
      var bon = it.trous.every(function (i, n) { return normMot(it.tuiles[it.mis[n]]) === normMot(it.toks[i].mot); });
      ecran.querySelector("#cit").innerHTML = texte();
      ecran.querySelectorAll(".tuile").forEach(function (b) { b.disabled = true; });
      var g = noter(it, bon, 8);
      $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", bon ? pick(BRAVO) : "Presque : relis la citation", (k.r && !bon ? '<div class="r">' + k.r + '</div>' : '') + (k.x ? '<div class="x">' + k.x + '</div>' : '') + frHTML(k));
      colorer(); reagir(bon);
      $("btns").innerHTML = bouton("cont", "Continuer");
      surClic("cont", suivant);
      if (g) plusXP(g, $("cont"));
    }; }
  }

  /* ---- réponse détaillée : on coche les points clés qu'on avait trouvés ---- */
  function etPoints(it) {
    var k = CARTE[it.id];
    ecran.innerHTML = entete(it, "expliquer " + compte("points")) +
      '<div class="carte flash" id="flash">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Explique, avec les points clés.") + '</p><div id="rep"></div></div>' +
      '<p class="astuce">Réponds dans ta tête, à voix haute ou au brouillon, puis compare point par point.</p>' + pied(bouton("voir", "Voir les points clés"));
    surClic("voir", function () {
      son("tourne");
      $("rep").innerHTML = '<div class="r">' + k.r + '</div><ul class="pts coche">' + k.pts.map(function (x, i) {
        return '<li><label><input type="checkbox" data-p="' + i + '"><span>' + x + '</span></label></li>';
      }).join("") + '</ul>' + (k.x ? '<details class="x-pli"><summary>Le détail</summary><div class="x">' + k.x + '</div></details>' : '') + frHTML(k);
      ecran.querySelector(".astuce").textContent = "Coche les points que tu avais dits. Il en faut au moins " + Math.ceil(k.pts.length * .7) + " sur " + k.pts.length + ".";
      $("btns").innerHTML = bouton("valider", "Valider");
      surClic("valider", function () {
        var n = ecran.querySelectorAll(".pts input:checked").length, bon = n >= Math.ceil(k.pts.length * .7);
        ecran.querySelectorAll(".pts input").forEach(function (c) { c.disabled = true; });
        var g = noter(it, bon, 8);
        $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", n + " point" + (n > 1 ? "s" : "") + " sur " + k.pts.length, bon ? "" : '<p class="petit">Elle reviendra vite : relis les points oubliés.</p>');
        colorer(); reagir(bon);
        $("btns").innerHTML = bouton("cont", "Continuer");
        surClic("cont", suivant);
        if (g) plusXP(g, $("cont"));
      });
    });
  }

  /* exercices sur plusieurs cartes : les boîtes ne bougent pas, ils rapportent de l'XP */
  function noterGroupe(bon, base, type) {
    var d = aujourdhui();
    S.total++; etat.jours[d] = (etat.jours[d] || 0) + 1;
    chrono(type); activite(S.site, bon);
    var g = 0;
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); g = S.type === "libre" || S.type === "repasse" ? Math.ceil(base / 3) : base; }
    else S.combo = 0;
    majCombo();
    S.xp += g; etat.xp += g;
    enregistrer();
    return g;
  }
  function finGroupe(bon, titreOk, titreKo, corps) {
    var g = noterGroupe(bon, 8, S.etapes[S.j].k);
    $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", bon ? titreOk : titreKo, corps || "");
    colorer(); reagir(bon);
    $("btns").innerHTML = bouton("cont", "Continuer");
    surClic("cont", suivant);
    if (g) plusXP(g, $("cont"));
  }
  function libelle(k) { return k.ev || k.qc || sansBalises(k.q); }
  function etOrdre(it) {
    var ks = it.ids.map(function (id) { return CARTE[id]; });
    if (!it.mel) { it.mel = melange(ks); it.rang = []; }
    function rendre(fini) {
      return it.mel.map(function (k, i) {
        var n = it.rang.indexOf(i);
        return '<button class="ordre-el' + (n >= 0 ? " choisi" : "") + '" data-i="' + i + '"' + (fini ? " disabled" : "") + '><span class="rang">' + (n >= 0 ? n + 1 : "") + '</span><span class="o-r">' + esc(libelle(k)) + '</span></button>';
      }).join("");
    }
    ecran.innerHTML = '<div class="etape">' + nomS() + ' · dans l\'ordre</div>' +
      '<div class="carte"><div class="q">Remets dans l\'ordre chronologique</div><p class="qq">Touche du plus ancien au plus récent.</p></div>' +
      '<div class="opts ordre" id="ordre">' + rendre(false) + '</div>' + pied(bouton("valider", "Valider"));
    function brancher() {
      ecran.querySelectorAll(".ordre-el").forEach(function (b) {
        b.onclick = function () {
          var i = +b.getAttribute("data-i"), n = it.rang.indexOf(i);
          if (n >= 0) it.rang = it.rang.slice(0, n); else it.rang.push(i);
          son("tourne"); $("ordre").innerHTML = rendre(false); brancher(); $("valider").disabled = it.rang.length < it.mel.length;
        };
      });
    }
    brancher();
    $("valider").disabled = true;
    $("valider").onclick = function () {
      var juste = ks.slice().sort(function (a, b) { return a.date - b.date; });
      var bon = it.rang.every(function (i, n) { return it.mel[i] === juste[n]; });
      $("ordre").innerHTML = rendre(true);
      finGroupe(bon, pick(BRAVO), "Pas tout à fait", '<ol class="ordre-corr">' + juste.map(function (k) { return '<li><b>' + esc(k.dl || sansBalises(k.r)) + '</b> · ' + esc(libelle(k)) + '</li>'; }).join("") + '</ol>');
    };
  }
  function etRelier(it) {
    var ks = it.ids.map(function (id) { return CARTE[id]; });
    if (!it.d) { it.g = melange(ks); it.d = melange(ks); it.ok = []; it.err = 0; it.sel = -1; }
    ecran.innerHTML = '<div class="etape">' + nomS() + ' · relier</div>' +
      '<div class="carte"><div class="q">Relie chaque élément à sa réponse</div><p class="qq">Touche un élément à gauche, puis sa réponse à droite.</p></div>' +
      '<div class="relier"><div class="col" id="col-g">' + it.g.map(function (k, i) { return '<button class="rel g" data-i="' + i + '">' + esc(k.qc || sansBalises(k.q)) + '</button>'; }).join("") + '</div>' +
      '<div class="col" id="col-d">' + it.d.map(function (k, i) { return '<button class="rel d" data-i="' + i + '">' + esc(k.rc || sansBalises(k.r)) + '</button>'; }).join("") + '</div></div>' + pied("");
    var G = ecran.querySelectorAll(".rel.g"), Dd = ecran.querySelectorAll(".rel.d");
    G.forEach(function (b) { b.onclick = function () { G.forEach(function (x) { x.classList.remove("sel"); }); b.classList.add("sel"); it.sel = +b.getAttribute("data-i"); son("tourne"); }; });
    Dd.forEach(function (b) {
      b.onclick = function () {
        if (it.sel < 0) return;
        var kg = it.g[it.sel], kd = it.d[+b.getAttribute("data-i")], bg = G[it.sel];
        if (kg === kd) {
          bg.classList.remove("sel"); bg.classList.add("paire"); b.classList.add("paire"); bg.disabled = b.disabled = true;
          bg.style.setProperty("--n", it.ok.length); b.style.setProperty("--n", it.ok.length);
          it.ok.push(kg); it.sel = -1; son("ok"); vibre(8);
          if (it.ok.length === ks.length) finGroupe(it.err === 0, pick(BRAVO), it.err + " erreur" + (it.err > 1 ? "s" : ""), "");
        } else {
          it.err++; son("ko"); vibre([20, 30, 20]);
          [bg, b].forEach(function (x) { x.classList.remove("non"); void x.offsetWidth; x.classList.add("non"); });
        }
      };
    });
  }

  function noter(it, bon, base) {
    var d = aujourdhui(), s = etat.cartes[it.id] || { b: 0, due: 0, ok: 0, ko: 0 };
    S.total++; etat.jours[d] = (etat.jours[d] || 0) + 1;
    /* mode de la carte : celui de la séance, ou (dose du jour de l'appli) celui de l'étape : apprendre / revision */
    var mode = it.mode || S.type, g = 0, libre = mode === "libre" || mode === "repasse";
    chrono(it.k); activite(siteDe(it.id), bon);
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); g = libre || it.reprise ? Math.ceil(base / 3) : base; }
    else S.combo = 0;
    majCombo();
    if (!it.reprise) {
      if (libre) { if (!bon && s.b) s.due = Math.min(s.due, d + 1); }
      else if (mode === "apprendre") { if (!s.b) { s.b = 1; s.due = d + 1; } }
      else if (bon) { s.b = Math.min(6, s.b + 1); s.due = d + INTERVALLES[s.b]; }
      else { s.b = 1; s.due = d + 1; }
      if (bon) s.ok++; else s.ko++;
    }
    if (!bon) {
      var k = CARTE[it.id];
      if (S.rates.indexOf(k) < 0) S.rates.push(k);
      if (!S.reprises[it.id]) { S.reprises[it.id] = 1; S.etapes.push({ k: principal(k), id: it.id, reprise: true }); }
    }
    s.t = Date.now();   /* date de la dernière révision : la plus récente gagne quand deux appareils se synchronisent */
    etat.cartes[it.id] = s;
    S.xp += g; etat.xp += g;
    enregistrer();
    return g;
  }
  var BRAVO = ["Exact !", "Bien vu !", "Parfait !", "Nickel !", "Bravo !", "Impeccable !"];
  function retourHTML(c, t, corps) {
    return '<div class="retour ' + c + '" role="status"><div class="r-tete">' + bristol(c === "ok" ? "joie" : "triste", 44, "mini", S && S.site) + '<b>' + t + '</b></div>' + (corps || "") + '</div>';
  }
  function reagir(bon) { animer(ecran.querySelector(".retour .bristol"), bon ? "saute" : "secoue"); son(bon ? "ok" : "ko"); vibre(bon ? 12 : [30, 40, 30]); }
  function colorer() { var p = $("pied"), r = ecran.querySelector(".retour"); if (p && r) p.className = "pied " + (r.classList.contains("ok") ? "ok" : "ko"); }
  function majCombo() {
    var c = barre.querySelector(".combo");
    if (!c) return;
    if (S && S.combo >= 3) { c.innerHTML = IC.feu + S.combo; c.classList.add("on"); c.classList.remove("pop"); void c.offsetWidth; c.classList.add("pop"); }
    else c.classList.remove("on");
  }

  function bilan() {
    var bonus = { apprendre: 20, revision: 10, libre: 0, repasse: 0, dose: 20 }[S.type], titreB = "Séance terminée !", sous = "", suite = "";
    chrono();
    if (S.type === "dose") {   /* appli : titre selon la dose du jour */
      var tt = APPLI_TITRE(S); titreB = tt[0]; sous = tt[1];
      suite = '<button class="btn large" id="b-dose">Encore 5 minutes</button>';
    } else if (S.type === "apprendre") {
      titreB = "Paquet appris !";
      sous = "Ces cartes reviendront demain, puis de plus en plus espacées.";
      var nx = prochainPaquet();
      if (nx) { S.suite = nx; suite = '<button class="btn large" id="b-suite">Paquet suivant</button>'; }
    } else if (S.type === "revision") {
      var reste = dues().length;
      sous = reste ? "Encore " + pluriel(reste, "carte à revoir", "cartes à revoir") + "." : "Toutes tes cartes de " + NOM.toLowerCase() + " sont à jour.";
      if (reste) suite = '<button class="btn large" id="b-encore">Encore ' + Math.min(PAQUET_REV, reste) + '</button>';
    } else {
      titreB = "Entraînement terminé";
      sous = "Tes boîtes n'ont pas bougé ; les cartes ratées reviendront dès demain.";
      if (S.type === "libre") suite = '<button class="btn large" id="b-libre">Encore un tour</button>';
    }
    etat.seances = (etat.seances || 0) + 1;
    S.xp += bonus; etat.xp += bonus;
    var nAv = niveau(S.xpAvant), nAp = niveau(etat.xp), bas = seuil(nAp), haut = seuil(nAp + 1);
    enregistrer();
    var pr = barre.querySelector(".prog i"); if (pr) pr.style.width = "100%";
    var taux = S.total ? Math.round(S.bons / S.total * 100) : 100;
    var depart = nAp > nAv ? 0 : Math.max(0, Math.round((S.xpAvant - bas) / (haut - bas) * 100));
    if (APPLI) { var plus = -1; Object.keys(S.parSite).forEach(function (s) { var x = S.parSite[s].total + S.parSite[s].neuves; if (x > plus) { plus = x; S.site = s; } }); }
    ecran.innerHTML = '<div class="bilan">' + bristol("joie", 130, "fete", S.site) + '<h1>' + titreB + '</h1><p class="muted">' + esc(sous) + '</p>' +
      '<div class="gains"><div class="gain g1"><span>XP GAGNÉS</span><b>' + IC.eclair + '<span id="g-xp">0</span></b></div>' +
      '<div class="gain g2"><span>RÉUSSITE</span><b>' + taux + ' %</b></div>' +
      '<div class="gain g3"><span>MEILLEURE SÉRIE</span><b>' + IC.feu + S.comboMax + '</b></div></div>' +
      '<div class="niv-l"><b>Niveau ' + nAp + ' · ' + esc(titre(nAp)) + '</b><span>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP</span></div>' +
      '<div class="jauge"><i id="g-jauge" style="width:' + depart + '%"></i></div>' + (APPLI ? APPLI_BILAN(S) : '') +
      (S.rates.length ? '<div class="carte revient"><b>À revoir bientôt :</b><ul>' + S.rates.slice(0, 8).map(function (k) { return '<li>' + k.q + '</li>'; }).join("") + '</ul></div>' : '') +
      '</div>' + pied(suite + '<button class="btn large acc" id="b-fin">Terminer</button>');
    compter($("g-xp"), 0, S.xp, 1100);
    setTimeout(function () { var g = $("g-jauge"); if (g) g.style.width = Math.round((etat.xp - bas) / (haut - bas) * 100) + "%"; }, 350);
    son("fin"); if (taux >= 70 || S.type === "apprendre") confettis(S.type === "apprendre" ? 70 : 40);
    surClic("b-fin", function () { history.back(); });
    var b;
    if ((b = $("b-suite"))) b.onclick = function () { var x = S.suite; puis(function () { demarrer("apprendre", x); }); };
    if ((b = $("b-encore"))) b.onclick = function () { puis(function () { demarrer("revision"); }); };
    if ((b = $("b-libre"))) b.onclick = function () { puis(function () { demarrer("libre"); }); };
    if ((b = $("b-dose"))) b.onclick = function () { puis(function () { APPLI_ENCORE(); }); };
    if (nAp > nAv) setTimeout(function () { montrerNiveau(nAp); }, 1400);
  }
  function montrerNiveau(n) {
    var o = document.createElement("div");
    o.className = "niveau-up"; o.setAttribute("role", "dialog"); o.setAttribute("aria-label", "Niveau supérieur");
    o.innerHTML = '<div class="nu-carte">' + bristol("joie", 130, "fete", S && S.site) + '<div class="etape">Niveau supérieur !</div><div class="nu-n">' + n + '</div><p class="nu-t">' + esc(titre(n)) + '</p><button class="btn large acc">Continuer</button></div>';
    voile.appendChild(o);
    son("niveau"); confettis(110); vibre([20, 60, 20]);
    var b = o.querySelector("button"); b.focus(); b.onclick = function () { o.remove(); };
  }

  /* ============================================================
     DANS LA PAGE DU SITE : bouton d'en-tête et liens dans les chapitres
     ============================================================ */
  var bouton1 = null;
  function majBouton() {
    if (!bouton1) return;
    etat = lire();
    var n = dueIci(), p = bouton1.querySelector(".pq-pastille");
    p.textContent = n > 99 ? "99+" : n;
    p.hidden = !n;
    bouton1.setAttribute("aria-label", "Par cœur" + (n ? " : " + pluriel(n, "carte à revoir", "cartes à revoir") : ""));
  }
  function poser() {
    if (window.Compte) Compte.brancher(CLE, {
      lire: lire,
      appliquer: function (e) {   /* progression fusionnée avec la copie en ligne */
        etat = e;
        try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (x) {}
        majBouton();
        if (ouvert && !S) accueil();
      },
      regles: { items: ["cartes"], jours: ["jours", "temps", "derniers"], compteurs: ["xp", "seances"], union: ["sites"] }
    });
    if (APPLI) {   /* appli à part : pas de bouton ni de liens, la page est l'appli */
      window.addEventListener("storage", function (e) { if (e.key === CLE && ouvert && !S) { etat = lire(); accueil(); } });
      document.addEventListener("visibilitychange", function () { if (!document.hidden && ouvert && !S) { etat = lire(); accueil(); } });
      return ouvrir();
    }
    var css = document.createElement("style");
    css.id = "par-coeur-hote";
    css.textContent = ".pq-ouvrir{position:relative}.pq-ouvrir svg{width:1.15em;height:1.15em;flex:none}" +
      ".pq-pastille{position:absolute;top:-6px;right:-6px;min-width:18px;height:18px;padding:0 5px;border-radius:9px;background:" + COULEURS.acc + ";color:" + COULEURS["sur-acc"] + ";font:700 11px/18px system-ui,sans-serif;text-align:center;box-shadow:0 0 0 2px " + COULEURS.fond + "}" +
      ".pq-pastille[hidden]{display:none}" +
      ".pq-lien{display:flex;align-items:center;gap:12px;width:100%;margin:12px 0 16px;padding:12px 14px;border:2px solid " + COULEURS.trait + ";border-radius:14px;background:" + COULEURS.fond + ";color:" + COULEURS.encre + ";box-shadow:0 3px 0 " + COULEURS.trait + ";font:inherit;font-weight:700;text-align:left;cursor:pointer}" +
      ".pq-lien:active{transform:translateY(2px);box-shadow:0 1px 0 " + COULEURS.trait + "}" +
      ".pq-lien .pq-i{flex:none;width:38px;height:38px;border-radius:10px;display:grid;place-items:center;background:" + COULEURS.acc + ";color:" + COULEURS["sur-acc"] + "}" +
      ".pq-lien .pq-i svg{width:22px;height:22px}.pq-lien small{display:block;font-weight:500;opacity:.75;font-size:.85em}" +
      ".pq-flottant{position:fixed;" + (BOUTON.flottant || "right:16px;bottom:16px") + ";z-index:60;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;border:2px solid " + COULEURS.trait + ";background:" + COULEURS.acc + ";color:" + COULEURS["sur-acc"] + ";box-shadow:0 3px 0 " + COULEURS.trait + ";cursor:pointer;padding:0}" +
      ".pq-flottant span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.pq-flottant svg{width:24px;height:24px}" +
      "@media print{.pq-ouvrir,.pq-lien{display:none!important}}" + (CSS_HOTE || "");
    document.head.appendChild(css);
    bouton1 = document.createElement("button");
    bouton1.type = "button";
    bouton1.title = "Apprendre par cœur";
    bouton1.innerHTML = IC.cartes + '<span>' + esc(BOUTON.libelle || "Par cœur") + '</span><b class="pq-pastille" hidden></b>';
    bouton1.onclick = function () { ouvrir(); };
    majBouton();
    /* le bouton se pose dans l'en-tête du site (avant / après / dans un élément) ; les sites construits
       en React affichent leur en-tête plus tard ou le redessinent : on le repose tant qu'il le faut.
       Sans en-tête trouvé, bouton rond flottant. */
    function placer() {
      var sel = BOUTON.avant || BOUTON.apres || BOUTON.dans, a = null;
      try { a = sel && document.querySelector(sel); } catch (x) {}
      if (a) {
        if (bouton1.isConnected && !bouton1.classList.contains("pq-flottant") && (BOUTON.dans ? bouton1.parentNode === a : bouton1.parentNode === a.parentNode)) return;
        bouton1.className = "pq-ouvrir " + (BOUTON.classe || "");
        if (BOUTON.dans) a.appendChild(bouton1);
        else a.parentNode.insertBefore(bouton1, BOUTON.avant ? a : a.nextSibling);
      } else if (!bouton1.isConnected) {
        bouton1.className = "pq-ouvrir pq-flottant";
        document.body.appendChild(bouton1);
      }
    }
    var poses = [];
    function placerLiens() {
      /* un site React peut réutiliser un élément pour un autre chapitre : un lien dont l'ancre ne répond plus
         à son sélecteur est retiré, puis reposé là où il faut */
      poses = poses.filter(function (b) {
        var ok = false;
        try { ok = b.isConnected && b.__ancre.isConnected && b.__ancre.matches(b.__sel); } catch (x) {}
        if (!ok) { b.remove(); if (b.__ancre && b.__ancre.__pqLien === b) b.__ancre.__pqLien = null; }
        return ok;
      });
      (LIENS || []).forEach(function (l) {
        var els = [];
        try { els = document.querySelectorAll(l.ancre); } catch (x) {}   /* sélecteur que le navigateur ne connaît pas (ex. :has) : lien ignoré */
        els.forEach(function (el) {
          if (el.__pqLien && el.__pqLien.isConnected) return;
          var b = document.createElement("button");
          b.type = "button"; b.className = "pq-lien";
          b.innerHTML = '<span class="pq-i">' + IC.cartes + '</span><span>' + esc(l.texte) + '<small>' + esc(l.sous || "Des cartes qui reviennent jusqu'à ce que tu les saches") + '</small></span>';
          b.onclick = function () { ouvrir(l.unite); };
          if (l.place === "avant") el.parentNode.insertBefore(b, el);
          else if (l.place === "dans") el.appendChild(b);
          else el.parentNode.insertBefore(b, el.nextSibling);
          el.__pqLien = b; b.__ancre = el; b.__sel = l.ancre; poses.push(b);
        });
      });
    }
    placer(); placerLiens();
    var attenteMaj = 0;
    new MutationObserver(function () {
      if (attenteMaj) return;
      attenteMaj = setTimeout(function () { attenteMaj = 0; placer(); placerLiens(); }, 250);
    }).observe(document.body, { childList: true, subtree: true });
    if (window.Compte && REGLAGES && Compte.reglages) Compte.reglages(REGLAGES.cles, REGLAGES.appliquer);
    window.addEventListener("storage", function (e) { if (e.key === CLE) majBouton(); });
    document.addEventListener("visibilitychange", function () { if (!document.hidden) majBouton(); });
  }

  /* icônes */
  function svg(d, extra) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"' + (extra || "") + '>' + d + '</svg>'; }
  var IC = {
    x: svg('<path d="M6 6l12 12M18 6L6 18"/>'),
    cartes: svg('<rect x="3" y="7" width="14" height="13" rx="2.5"/><path d="M7 4h11.5A2.5 2.5 0 0 1 21 6.5V16"/><path d="M7 12h6M7 15.5h4"/>'),
    feu: svg('<path d="M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3-1-5 1-8.5z" fill="currentColor" stroke="none"/>'),
    boucle: svg('<path d="M4 12a8 8 0 0 1 14-5.3L20 9"/><path d="M20 4v5h-5"/><path d="M20 12a8 8 0 0 1-14 5.3L4 15"/><path d="M4 20v-5h5"/>'),
    plus: svg('<path d="M12 5v14M5 12h14"/>'),
    de: svg('<rect x="4" y="4" width="16" height="16" rx="3.5"/><circle cx="9" cy="9" r="1.2" fill="currentColor"/><circle cx="15" cy="15" r="1.2" fill="currentColor"/><circle cx="15" cy="9" r="1.2" fill="currentColor"/><circle cx="9" cy="15" r="1.2" fill="currentColor"/>'),
    chevron: svg('<path d="M6 9l6 6 6-6"/>', ' class="chev"'),
    coche: svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
    etoile: svg('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 17l-5.2 2.6 1-5.8-4.3-4.1 5.9-.9z" fill="currentColor"/>'),
    eclair: svg('<path d="M13 2L4 14h7l-1 8 9-12h-7z" fill="currentColor" stroke="none"/>')
  };

  /* ============================================================
     APPLI À PART (par-coeur/) : la dose du jour, toutes matières réunies.
     Ce bloc est inséré dans le moteur par outils/par-coeur/appli.py (absent des sites).
     Il réutilise tout le moteur (progression, exercices, bilan) et remplace l'accueil.
     APPLI = { sources, matieres: [{ id, nom, court, sites, url, total }], epreuve: "AAAA-MM-JJ" }
     ============================================================ */
  var MATS = APPLI.matieres, MATI = {}, MAT_DE = {};
  MATS.forEach(function (m) { MATI[m.id] = m; m.sites.forEach(function (s) { MAT_DE[s] = m; }); });
  var DOSES = [10, 15, 20, 25, 30];
  /* durée estimée de chaque exercice (secondes), remplacée par la moyenne mesurée (etat.durees, voir chrono) */
  var DUREE = { decouvre: 14, qcm: 11, rappel: 12, trous: 26, points: 35, ordre: 30, relier: 35 };
  function duree(t) { var d = etat.durees && etat.durees[t]; return Math.max(5, Math.min(120, typeof d === "number" ? d : (DUREE[t] || 15))); }
  function dose() { var d = +etat.dose; return DOSES.indexOf(d) >= 0 ? d : 15; }
  function faitSec() { return (etat.temps && etat.temps[aujourdhui()]) || 0; }
  function minutes(s) { return Math.round(s / 60); }
  function dateEpreuve() { return /^\d{4}-\d{2}-\d{2}$/.test(etat.epreuve || "") ? etat.epreuve : APPLI.epreuve; }
  function joursAvant() { var p = dateEpreuve().split("-"); return Math.floor(Date.UTC(+p[0], +p[1] - 1, +p[2]) / 864e5) - aujourdhui(); }

  /* ---------- ce que dit la progression enregistrée, matière par matière (sans charger les cartes) ---------- */
  function stats(m) {
    var d = aujourdhui(), st = { dues: 0, retard: 0, retardJ: 0, vues: 0, ok: 0, ko: 0, tmax: 0, dernier: null };
    for (var id in etat.cartes) {
      if (m.sites.indexOf(siteDe(id)) < 0) continue;
      var s = etat.cartes[id];
      st.vues++; st.ok += s.ok || 0; st.ko += s.ko || 0;
      if (s.t > st.tmax) st.tmax = s.t;
      if (s.b > 0 && s.due <= d) { st.dues++; if (s.due < d) { st.retard++; st.retardJ += Math.min(d - s.due, 30); } }
    }
    m.sites.forEach(function (s) { var x = etat.derniers && etat.derniers[s]; if (typeof x === "number" && (st.dernier === null || x > st.dernier)) st.dernier = x; });
    if (st.dernier === null && st.tmax) st.dernier = jourNum(new Date(st.tmax)) + DECALAGE;   /* progression d'avant la date d'activité */
    st.depuis = st.dernier === null ? null : d - st.dernier;
    st.rep = st.ok + st.ko; st.taux = st.rep ? st.ok / st.rep : null;
    st.nouvelles = Math.max(0, m.total - st.vues);
    return st;
  }
  /* priorité : des points par motif, la matière conseillée est celle qui en a le plus ; le motif le plus fort est la raison affichée.
     - cartes dues : 1 point par carte, plus 0,15 par jour de retard (au plus 30 jours par carte) ;
     - temps depuis la dernière révision : 2,2 points par jour à partir de 3 jours (au plus 30 jours) ;
     - réussite : sous 80 % (dès 12 réponses), 1,2 point par point de pourcentage manquant ;
     - cartes nouvelles : le rythme qu'il faudrait pour toutes les voir avant l'épreuve, 5 points par carte et par jour (au plus 20). */
  function priorite(m) {
    var st = stats(m), J = Math.max(7, joursAvant()), P = [];
    if (st.dues) P.push({ p: st.dues + st.retardJ * .15, t: st.retard ? pluriel(st.retard, "carte en retard", "cartes en retard") : pluriel(st.dues, "carte à revoir", "cartes à revoir") + " aujourd'hui" });
    if (st.vues && st.depuis !== null && st.depuis >= 3) P.push({ p: Math.min(st.depuis, 30) * 2.2, t: "pas révisée depuis " + pluriel(st.depuis, "jour") });
    if (st.rep >= 12 && st.taux < .8) P.push({ p: (.8 - st.taux) * 120, t: Math.round(st.taux * 100) + " % de réussite" });
    if (st.nouvelles) P.push({ p: Math.min(20, st.nouvelles / J * 5), t: pluriel(st.nouvelles, "carte", "cartes") + " à découvrir avant l'épreuve" });
    P.sort(function (a, b) { return b.p - a.p; });
    var score = P.reduce(function (a, x) { return a + x.p; }, 0);
    return { m: m, st: st, score: score, raison: P.length ? P[0].t : "à jour : rien à revoir", motifs: P };
  }
  /* conseillées : les trois premières qui ont au moins 8 points (au moins la première), et toute matière qui a
     5 cartes à revoir ou plus (des cartes dues qu'on laisse attendre s'oublient) */
  var SEUIL = 8, MAX_CONSEIL = 3, DUES_CONSEIL = 5;
  function classement() {
    var L = MATS.map(priorite).sort(function (a, b) { return b.score - a.score; });
    L.forEach(function (x, i) { x.conseil = (x.score >= SEUIL && i < MAX_CONSEIL) || (i === 0 && x.score > 0) || x.st.dues >= DUES_CONSEIL; });
    return L;
  }
  /* matières cochées : le choix fait aujourd'hui s'il y en a un, sinon les conseillées */
  function choisies(L) {
    var c = etat.choix, d = aujourdhui();
    if (c && c.j === d && c.ids) return c.ids.filter(function (id) { return MATI[id]; });
    return L.filter(function (x) { return x.conseil; }).map(function (x) { return x.m.id; });
  }
  /* temps qu'occuperait la matière (avant chargement) : cartes dues puis cartes nouvelles */
  function dispo(x) { return x.st.dues * (duree("qcm") + duree("rappel")) / 2 + x.st.nouvelles * (duree("decouvre") + duree("qcm") + duree("rappel")); }

  /* ---------- la dose : révisions dues d'abord (les plus en retard, en alternant les matières), puis cartes nouvelles ---------- */
  function cartesDe(m) { return CARTES.filter(function (k) { return m.sites.indexOf(k.site) >= 0; }); }
  function prochainDe(m, pris) {
    for (var i = 0; i < UNITES.length; i++) {
      var u = UNITES[i];
      if (m.sites.indexOf(u.site) < 0) continue;
      for (var j = 0; j < u.paquets.length; j++) { var p = u.paquets[j]; if (!pris[u.site + ":" + u.id + ":" + j] && !paquetFait(p)) return { p: p, cle: u.site + ":" + u.id + ":" + j }; }
    }
    return null;
  }
  function planifier(ids, budget) {
    var d = aujourdhui(), et = [], total = 0, mats = ids.map(function (id) { return MATI[id]; });
    var files = mats.map(function (m) {
      return { m: m, c: cartesDe(m).filter(function (k) { var s = etat.cartes[k.id]; return s && s.b > 0 && s.due <= d; })
        .sort(function (a, b) { return etat.cartes[a.id].due - etat.cartes[b.id].due; }) };
    });
    var dernier = null, revues = {};
    for (;;) {
      var cand = files.filter(function (f) { return f.c.length; });
      if (!cand.length) break;
      cand.sort(function (a, b) { return etat.cartes[a.c[0].id].due - etat.cartes[b.c[0].id].due; });
      var f = cand.filter(function (x) { return x.m !== dernier; })[0] || cand[0];
      var e = etapeRevue(f.c[0], "revision"), c = duree(e.k);
      if (total + c > budget) break;
      (revues[f.m.id] = revues[f.m.id] || []).push(f.c.shift());
      et.push(e); total += c; dernier = f.m;
    }
    var extra = [];
    Object.keys(revues).forEach(function (id) {
      if (revues[id].length < 6) return;
      exosGroupe(revues[id], vues(cartesDe(MATI[id]))).forEach(function (e) { var c = duree(e.k); if (total + c <= budget) { extra.push(e); total += c; } });
    });
    inserer(et, extra);
    /* cartes nouvelles : le prochain paquet de chaque matière, à tour de rôle, dans l'ordre des conseils */
    var pris = {}, ajout = 0, actives = mats.slice();
    while (actives.length && total < budget * .92) {
      var suite = [];
      actives.forEach(function (m) {
        if (total >= budget * .92) return;
        var x = prochainDe(m, pris);
        if (!x) return;
        var e = etapesApprendre(x.p), c = e.reduce(function (a, y) { return a + duree(y.k); }, 0);
        if (total + c <= budget * 1.1 || (!ajout && total + c <= budget * 1.5)) { pris[x.cle] = 1; et = et.concat(e); total += c; ajout++; suite.push(m); }
      });
      actives = suite;
    }
    return { et: et, total: total };
  }
  function commencer(budget) {
    var ids = choisies(classement());
    if (!ids.length) return;
    var sites = [];
    ids.forEach(function (id) { sites = sites.concat(MATI[id].sites); });
    patienter("Je prépare ta séance…", ids);
    chargerSites(sites, function () {
      var pl = planifier(ids, budget);
      if (!pl.et.length) { accueil(); annonce("Rien à revoir ni à découvrir dans ces matières pour l'instant."); return; }
      lancer("dose", pl.et, { budget: budget, prevu: pl.total, mats: ids });
    }, erreurAppli);
  }
  function libre() {
    var L = classement(), ids = choisies(L).filter(function (id) { return stats(MATI[id]).vues; });
    if (!ids.length) ids = MATS.filter(function (m) { return stats(m).vues; }).map(function (m) { return m.id; });
    var sites = [];
    ids.forEach(function (id) { sites = sites.concat(MATI[id].sites); });
    patienter("Je mélange tes cartes…", ids);
    chargerSites(sites, function () {
      var garde = CARTES; CARTES = CARTES.filter(function (k) { return sites.indexOf(k.site) >= 0; });
      demarrer("libre");
      CARTES = garde;
      if (!S) accueil();
    }, erreurAppli);
  }
  function erreurAppli() {
    ecran.innerHTML = '<div class="vide">' + menagerie([], "dort") + '<p>Les cartes n\'ont pas pu être chargées. Vérifie la connexion, puis réessaie.</p><button class="btn acc" data-a="fermer">Revenir</button></div>';
  }
  function patienter(t, ids) {
    ecran.innerHTML = '<div class="vide attente">' + menagerie(ids, "") + '<p>' + esc(t) + '</p></div>';
  }
  /* bouton « Encore 5 minutes » du bilan */
  var APPLI_ENCORE = function () {
    var ids = (S && S.mats) || choisies(classement());
    patienter("Encore un peu…", ids);
    chargerSites([].concat.apply([], ids.map(function (id) { return MATI[id].sites; })), function () {
      var pl = planifier(ids, 300);
      if (!pl.et.length) return accueil();
      lancer("dose", pl.et, { budget: 300, prevu: pl.total, mats: ids });
    }, erreurAppli);
  };

  /* ---------- les six mascotes ---------- */
  function masc(m, humeur, taille, extra) { return bristol(humeur, taille, extra, m.sites[0]); }
  function nomMasc(m) { var x = MASC[m.sites[0]]; return x ? x.nom : m.court; }
  function menagerie(ids, humeur) {
    return '<div class="menagerie" aria-hidden="true">' + MATS.map(function (m, i) {
      var on = !ids.length || ids.indexOf(m.id) >= 0;
      return '<span class="mg' + (on ? ' on' : '') + '" style="--i:' + i + '">' + masc(m, on ? humeur : "dort", 54, "flotte") + '</span>';
    }).join("") + '</div>';
  }

  /* ---------- accueil de l'appli ---------- */
  var majBarreSite = majBarre;
  majBarre = function (enSeance) {
    if (enSeance) return majBarreSite(true);
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1);
    barre.innerHTML = '<div class="logo" aria-hidden="true">' + LOGO + '</div>' +
      '<div class="b-titre"><b>Par cœur</b><span>Toutes les matières</span></div>' +
      '<div class="pastilles"><span class="pastille" title="Série de semaines">' + IC.feu + serie() + '</span>' +
      '<span class="pastille niv" title="' + esc(titre(n)) + ' · ' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP">Niv. ' + n + '</span></div>';
  };
  var LOGO = '<svg viewBox="0 0 48 48"><rect x="9" y="11" width="26" height="31" rx="6" transform="rotate(-10 22 26)" class="lg-a"/><rect x="14" y="7" width="26" height="31" rx="6" transform="rotate(6 27 22)" class="lg-b"/>' +
    '<path class="lg-c" d="M27 31c-5-3.4-8-6.2-8-9.4 0-2.3 1.8-4 3.9-4 1.6 0 3.1.9 4.1 2.4 1-1.5 2.5-2.4 4.1-2.4 2.1 0 3.9 1.7 3.9 4 0 3.2-3 6-8 9.4z" transform="rotate(6 27 22)"/></svg>';
  ctx = function (k) {
    var m = MAT_DE[k.site];
    return '<div class="ctx"><span class="ctx-m" data-s="' + esc(k.site) + '">' + bristol("", 26, "mini", k.site) + '</span><span>' + esc(m ? m.etiquette : "") + ' · ' + esc(k.u.court) + (k.t ? ' · ' + esc(k.t) : '') + '</span></div>';
  };
  function salut() {
    var h = new Date().getHours(), pr = window.Compte && Compte.profil() ? Compte.profil().nom : "";
    return (h < 12 ? "Bonjour" : h < 18 ? "Salut" : "Bonsoir") + (pr ? " " + pr : "") + " !";
  }
  function anneau(fait, but) {
    var k = Math.min(1, fait / but), R = 34, L = 2 * Math.PI * R;
    return '<svg class="anneau" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="' + R + '" class="an-fond"/>' +
      '<circle cx="42" cy="42" r="' + R + '" class="an-plein" style="stroke-dasharray:' + L.toFixed(1) + ';stroke-dashoffset:' + (L * (1 - k)).toFixed(1) + '"/></svg>' +
      '<div class="an-t"><b>' + minutes(fait) + '</b><span>/ ' + minutes(but) + ' min</span></div>';
  }
  var gardeScroll = false;
  accueil = function () {
    S = null;
    voile.classList.remove("seance");
    majBarre(false);
    var L = classement(), ids = choisies(L), d = dose() * 60, fait = faitSec(), restant = d - fait, J = joursAvant();
    var premier = L.filter(function (x) { return ids.indexOf(x.m.id) >= 0; })[0] || L[0];
    var nv = 0; for (var id in etat.cartes) if (MAT_DE[siteDe(id)]) nv++;
    var budget = restant > 60 ? Math.max(restant, 240) : 300;
    var dispoS = L.filter(function (x) { return ids.indexOf(x.m.id) >= 0; }).reduce(function (a, x) { return a + dispo(x); }, 0);
    var estime = Math.min(budget, dispoS);
    /* bulle : la mascotte de la matière la plus conseillée parle */
    var bulle;
    if (!nv) bulle = salut() + " Ici, tes six matières dans une seule séance. Choisis ta dose, coche tes matières, et c'est parti. On t'a déjà coché les plus utiles.";
    else if (restant <= 60) bulle = salut() + " Ta dose du jour est faite : " + minutes(fait) + " min. Tu peux t'arrêter là, ou faire encore cinq minutes.";
    else if (premier && premier.score > 0) bulle = salut() + " " + nomMasc(premier.m) + " te conseille " + premier.m.court + " en premier : " + premier.raison + ".";
    else bulle = salut() + " Tout est à jour. Un entraînement libre pour garder la main ?";
    var h = '<div class="ap-tete">' + menagerie(L.filter(function (x) { return x.conseil; }).map(function (x) { return x.m.id; }), "") +
      '<div class="ap-bulle"><span class="ap-qui" data-s="' + esc(premier ? premier.m.sites[0] : "") + '">' + (premier ? bristol("joie", 34, "mini", premier.m.sites[0]) : "") + '</span><p>' + esc(bulle) + '</p></div></div>';
    /* la dose */
    h += '<section class="dose" aria-label="Dose du jour"><div class="dose-l"><div class="an">' + anneau(fait, d) + '</div><div class="dose-t"><b>Ta dose du jour</b>' +
      '<span>' + (restant <= 60 ? "Faite ! " + minutes(fait) + " min aujourd'hui" : minutes(fait) ? minutes(fait) + " min faites, encore " + minutes(restant) + " min" : "Pas encore commencée aujourd'hui") + '</span></div></div>' +
      '<div class="doses" role="radiogroup" aria-label="Minutes par jour">' + DOSES.map(function (x) {
        return '<button role="radio" aria-checked="' + (x === dose()) + '" class="ds' + (x === dose() ? ' on' : '') + '" data-a="dose" data-v="' + x + '">' + x + '<small>min</small></button>';
      }).join("") + '</div></section>';
    /* les matières */
    h += '<h2 class="sec">Les matières <small>' + (J > 0 ? "épreuves dans " + pluriel(J, "jour") : "épreuves passées") + '</small></h2><ul class="mats">';
    L.forEach(function (x) {
      var m = x.m, st = x.st, on = ids.indexOf(m.id) >= 0;
      var ligne = [];
      if (st.dues) ligne.push(pluriel(st.dues, "à revoir", "à revoir"));
      ligne.push(st.vues ? st.vues + " / " + m.total + " vues" : "pas encore commencée · " + m.total + " cartes");
      if (st.rep >= 12 && x.raison.indexOf("% de réussite") < 0) ligne.push(Math.round(st.taux * 100) + " % de réussite");
      h += '<li class="mat' + (on ? ' on' : '') + (x.conseil ? ' conseil' : '') + '" data-s="' + esc(m.sites[0]) + '">' +
        '<label class="mat-l"><input type="checkbox" data-a="mat" data-m="' + esc(m.id) + '"' + (on ? ' checked' : '') + '>' +
        '<span class="medaille" data-s="' + esc(m.sites[0]) + '">' + masc(m, x.score > 0 ? "" : "dort", 46) + '</span>' +
        '<span class="mat-t"><b>' + esc(m.nom) + '</b><small>' + esc(ligne.join(" · ")) + '</small>' +
        '<span class="raison">' + (x.conseil ? '<i>Conseillé</i>' : '') + esc(x.raison) + '</span></span>' +
        '<span class="mcoche" aria-hidden="true">' + IC.coche + '</span></label>' +
        '<a class="mat-site" href="' + esc(m.url) + '" title="Ouvrir le site : ' + esc(m.nom) + '" aria-label="Ouvrir le site : ' + esc(m.nom) + '">' + IC.sortie + '</a></li>';
    });
    h += '</ul>';
    /* commencer */
    var peut = ids.length && estime >= 10;
    if (nv >= 4) h += '<button class="btn grand ap-libre" data-a="libre-ap">' + IC.de + '<span>Entraînement libre <small>12 cartes déjà vues, sans toucher aux boîtes</small></span></button>';
    h += '<div class="ap-go">' +
      '<button class="btn grand acc go" data-a="commencer"' + (peut ? '' : ' disabled') + '>' + IC.eclair + '<span>' +
      (restant <= 60 ? 'Encore 5 minutes' : 'Commencer') + ' <small>' + (peut ? '≈ ' + Math.max(1, minutes(Math.min(restant <= 60 ? 300 : budget, estime))) + ' min · ' + pluriel(ids.length, "matière") : ids.length ? "rien à revoir ni à découvrir" : "coche au moins une matière") + '</small></span></button></div>';
    /* profil */
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1), th = etat.theme || "auto";
    h += '<h2 class="sec">Profil</h2><div class="profil">' +
      '<div class="p-niv">' + masc(premier ? premier.m : MATS[0], "joie", 60) + '<div><b>Niveau ' + n + ' · ' + esc(titre(n)) + '</b><div class="jauge"><i style="width:' + Math.round((etat.xp - bas) / (haut - bas) * 100) + '%"></i></div><small>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP · série de ' + pluriel(serie(), "semaine") + '</small></div></div>' +
      '<p class="p-commun">Niveau, série et cartes sont les mêmes que dans « Par cœur » de chaque site.</p>' +
      '<label class="champ">Date des épreuves<input type="date" data-a="epreuve" value="' + esc(dateEpreuve()) + '"><small>Fin juin par défaut : toutes les épreuves tombent fin juin ou début juillet. Elle sert à répartir les cartes nouvelles jusque-là.</small></label>' +
      '<div class="champ">Affichage<div class="seg" role="radiogroup" aria-label="Affichage">' + [["auto", "Auto"], ["clair", "Clair"], ["sombre", "Sombre"]].map(function (t) {
        return '<button role="radio" aria-checked="' + (th === t[0]) + '" class="' + (th === t[0] ? 'on' : '') + '" data-a="theme" data-v="' + t[0] + '">' + t[1] + '</button>';
      }).join("") + '</div></div>' +
      '<label class="ligne"><input type="checkbox" data-a="son"' + (etat.son !== false ? ' checked' : '') + '> Sons et vibrations</label>' +
      (window.Compte ? '<div class="compte-pq"></div>' : '') +
      '<details><summary>Comment ça marche</summary><p>Chaque jour, une dose de 10 à 30 minutes. La séance commence par les cartes à revoir des matières cochées, les plus en retard d\'abord, en passant d\'une matière à l\'autre ; s\'il reste du temps, elle ajoute des cartes nouvelles. Une carte sue revient à 1, 3, 7, 14, 30 puis 60 jours ; une carte ratée revient le lendemain.</p>' +
      '<p><b>Les conseils</b> viennent de ta progression : les cartes à revoir (et leur retard), le temps depuis la dernière révision de la matière, ta réussite quand elle passe sous 80 %, et les cartes qu\'il reste à découvrir, rapportées aux jours avant les épreuves. La raison la plus forte est écrite sous la matière. Sont conseillées les trois matières les plus urgentes, et toute matière où 5 cartes ou plus attendent d\'être revues. Tu peux toujours cocher ou décocher.</p>' +
      '<p>Les cartes viennent des sites de chaque matière ; chacun garde aussi son bouton « Par cœur ». Pour retrouver ta progression sur un autre appareil, connecte-toi avec Google (carte « Compte ») ; sans compte, enregistre-la dans un fichier.</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="exporter">Enregistrer ma progression</button><label class="btn petit">Reprendre une progression<input type="file" accept=".json,application/json" data-a="importer" hidden></label></div></details>' +
      (stockageOk ? '' : '<p class="alerte">Ce navigateur refuse l\'enregistrement : ta progression sera perdue en fermant la page.</p>') + '</div>';
    var y = ecran.scrollTop;
    ecran.innerHTML = h;
    ecran.scrollTop = gardeScroll ? y : 0;
    gardeScroll = false;
    if (window.Compte) Compte.carte(ecran.querySelector(".compte-pq"));
    var cb = ecran.querySelector("[data-a=son]"); if (cb) cb.onchange = function () { etat.son = cb.checked; enregistrer(); };
    var fi = ecran.querySelector("[data-a=importer]"); if (fi) fi.onchange = function () { importer(fi.files[0]); };
    var ep = ecran.querySelector("[data-a=epreuve]"); if (ep) ep.onchange = function () { if (/^\d{4}-\d{2}-\d{2}$/.test(ep.value)) { etat.epreuve = ep.value; enregistrer(); rafraichir(); } };
    ecran.querySelectorAll("[data-a=mat]").forEach(function (c) {
      c.onchange = function () {
        var cur = choisies(classement()), id = c.getAttribute("data-m"), i = cur.indexOf(id);
        if (c.checked && i < 0) cur.push(id); if (!c.checked && i >= 0) cur.splice(i, 1);
        etat.choix = { j: aujourdhui(), ids: cur }; enregistrer(); rafraichir();
      };
    });
  };
  function rafraichir() { gardeScroll = true; accueil(); }
  function appliquerTheme() {
    var t = etat.theme || "auto";
    if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t);
  }
  function clicAppli(e) {
    var b = e.target.closest("[data-a]");
    if (!b || S) return;
    var a = b.getAttribute("data-a");
    if (a === "dose") { etat.dose = +b.getAttribute("data-v"); enregistrer(); rafraichir(); }
    else if (a === "theme") { etat.theme = b.getAttribute("data-v"); enregistrer(); appliquerTheme(); rafraichir(); }
    else if (a === "commencer") { var r = dose() * 60 - faitSec(); commencer(r > 60 ? Math.max(r, 240) : 300); }
    else if (a === "libre-ap") libre();
  }

  /* ---------- bilan : temps et détail par matière ---------- */
  var APPLI_TITRE = function (S) {
    var reste = dose() * 60 - faitSec(), neuves = 0;
    Object.keys(S.parSite).forEach(function (s) { neuves += S.parSite[s].neuves; });
    return [reste <= 60 ? "Dose du jour faite !" : "Séance terminée !",
      (neuves ? pluriel(neuves, "carte nouvelle reviendra", "cartes nouvelles reviendront") + " demain ; les autres, de plus en plus espacées." : "Tes cartes reviendront de plus en plus espacées.") +
      (reste > 60 ? " Encore " + minutes(reste) + " min pour ta dose du jour." : "")];
  };
  var APPLI_BILAN = function (S) {
    var d = dose() * 60, fait = faitSec(), sec = Math.round(S.duree / 1000);
    var h = '<div class="ap-temps"><div><span>Temps de la séance</span><b>' + (sec < 60 ? sec + " s" : minutes(sec) + " min") + '</b></div>' +
      '<div><span>Aujourd\'hui</span><b>' + minutes(fait) + ' / ' + minutes(d) + ' min</b></div></div>';
    var parM = {};
    Object.keys(S.parSite).forEach(function (s) {
      var m = MAT_DE[s]; if (!m) return;
      var p = parM[m.id] = parM[m.id] || { m: m, bons: 0, total: 0, neuves: 0 }, x = S.parSite[s];
      p.bons += x.bons; p.total += x.total; p.neuves += x.neuves;
    });
    var L = Object.keys(parM).map(function (k) { return parM[k]; });
    if (L.length) h += '<ul class="ap-detail">' + L.map(function (p) {
      var t = [];
      if (p.neuves) t.push(pluriel(p.neuves, "nouvelle", "nouvelles"));
      if (p.total) t.push(pluriel(p.total, "réponse") + " · " + Math.round(p.bons / p.total * 100) + " % justes");
      return '<li><span class="medaille" data-s="' + esc(p.m.sites[0]) + '">' + masc(p.m, p.total && p.bons / p.total < .6 ? "triste" : "joie", 40) + '</span><span><b>' + esc(p.m.nom) + '</b><small>' + esc(t.join(" · ")) + '</small></span></li>';
    }).join("") + '</ul>';
    return h;
  };

  var APPLI_DEBUT = function () {
    voile.addEventListener("click", clicAppli);
    appliquerTheme();
    accueil();
  };
  IC.sortie = svg('<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"/>');

  var CSS = ":host{all:initial}\n*,*::before,*::after{box-sizing:border-box}\n.voile{position:fixed;inset:0;z-index:2147483000;display:none;flex-direction:column;background:var(--fond2);color:var(--encre);\nfont-family:var(--f-texte);font-size:16px;line-height:1.45;-webkit-text-size-adjust:100%;\nbackground-image:radial-gradient(color-mix(in srgb,var(--encre) 9%,transparent) 1.2px,transparent 1.3px);background-size:22px 22px}\n.voile.on{display:flex}\nbutton,input,summary{font:inherit;color:inherit}\nbutton{cursor:pointer}\n:focus-visible{outline:3px solid var(--acc);outline-offset:2px}\nsmall{font-size:.82em}\n.annonce{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}\n.barre{flex:none;display:flex;align-items:center;gap:12px;padding:10px 14px;padding-top:max(10px,env(safe-area-inset-top));background:var(--fond);border-bottom:2.5px solid var(--trait)}\n.rond{flex:none;width:40px;height:40px;border-radius:50%;border:2.5px solid var(--trait);background:var(--fond);display:grid;place-items:center;box-shadow:0 3px 0 var(--trait);padding:0}\n.rond:active{transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.rond svg{width:20px;height:20px}\n.b-titre{display:flex;flex-direction:column;line-height:1.15;min-width:0}\n.b-titre b{font-family:var(--f-titre);font-size:1.15rem}\n.b-titre span{font-size:.8rem;color:var(--encre2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.pastilles{margin-left:auto;display:flex;gap:8px;flex:none}\n.pastille{display:inline-flex;align-items:center;gap:4px;padding:4px 10px;border:2px solid var(--trait);border-radius:999px;background:var(--fond);font-weight:800;font-size:.85rem}\n.pastille svg{width:16px;height:16px;color:#F06A2A}\n.pastille.niv{background:var(--acc);color:var(--sur-acc)}\n.prog{flex:1;height:14px;border:2.5px solid var(--trait);border-radius:999px;background:var(--fond);overflow:hidden}\n.prog i{display:block;height:100%;background:var(--acc);border-radius:999px;transition:width .35s ease}\n.combo{flex:none;display:none;align-items:center;gap:3px;font-weight:900;color:#F06A2A}\n.combo.on{display:inline-flex}\n.combo svg{width:18px;height:18px}\n.ecran{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:18px 16px 150px;-webkit-overflow-scrolling:touch}\n.ecran>*{max-width:640px;margin-left:auto;margin-right:auto}\n.vide{text-align:center;padding:60px 10px;color:var(--encre2)}\n.vide .bristol{margin:0 auto 14px}\n.muted{color:var(--encre2)}\n.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:10px 18px;border:2.5px solid var(--trait);border-radius:16px;\nbackground:var(--fond);color:var(--encre);font-weight:800;font-size:1rem;box-shadow:0 4px 0 var(--trait);text-align:left;transition:transform .08s,box-shadow .08s}\n.btn:active:not(:disabled){transform:translateY(3px);box-shadow:0 1px 0 var(--trait)}\n.btn:disabled{opacity:.55;cursor:default}\n.btn.acc{background:var(--acc);color:var(--sur-acc)}\n.btn.ok{background:var(--vert);color:var(--fond)}\n.btn.ko{background:var(--fond);color:var(--rouge)}\n.btn.large{flex:1}\n.btn.petit{min-height:40px;font-size:.88rem;padding:6px 12px;box-shadow:0 3px 0 var(--trait)}\n.btn.grand{width:100%;justify-content:flex-start;min-height:64px;font-size:1.08rem}\n.btn.grand svg{width:26px;height:26px;flex:none}\n.btn.grand small{display:block;font-weight:600;font-size:.8rem;opacity:.85;margin-top:1px}\n.ligne-btn{display:flex;gap:10px;flex-wrap:wrap}\n.tete{display:flex;align-items:flex-end;gap:12px;margin:4px auto 18px}\n.tete .bristol{flex:none}\n.bulle{position:relative;flex:1;background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;padding:12px 14px;box-shadow:0 4px 0 var(--trait);font-weight:600;font-size:.95rem;margin-bottom:26px}\n.bulle::before{content:\"\";position:absolute;left:-11px;bottom:16px;width:18px;height:18px;background:var(--fond);border-left:2.5px solid var(--trait);border-bottom:2.5px solid var(--trait);transform:rotate(45deg)}\n.actions{display:flex;flex-direction:column;gap:12px}\n.ailleurs{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:.85rem}\n.ailleurs b{width:100%;color:var(--encre2);font-weight:700}\n.ailleurs a{color:var(--encre);font-weight:800;text-decoration:none;border:2px solid var(--trait);border-radius:999px;padding:4px 11px;background:var(--fond)}\n.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:18px}\n.stats div{background:var(--fond);border:2.5px solid var(--trait);border-radius:14px;padding:8px 6px;text-align:center;box-shadow:0 3px 0 var(--trait)}\n.stats b{display:block;font-family:var(--f-titre);font-size:1.5rem;line-height:1.1}\n.stats span{font-size:.75rem;color:var(--encre2);font-weight:600}\n.sec{font-family:var(--f-titre);font-size:1.3rem;margin:30px auto 12px}\n.unite{background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;margin-bottom:12px;box-shadow:0 4px 0 var(--trait);overflow:hidden}\n.u-tete{display:flex;align-items:center;gap:12px;width:100%;padding:12px 14px;background:none;border:0;text-align:left}\n.u-t{flex:1;min-width:0;display:flex;flex-direction:column}\n.u-t b{font-size:1rem;line-height:1.25}\n.u-t small{color:var(--encre2);font-weight:600}\n.u-jauge{flex:none;position:relative;width:54px;height:10px;border:2px solid var(--trait);border-radius:999px;overflow:hidden;background:var(--fond2)}\n.u-jauge i{position:absolute;left:0;top:0;bottom:0;background:color-mix(in srgb,var(--acc) 40%,var(--fond))}\n.u-jauge i.a{background:var(--acc)}\n.chev{width:20px;height:20px;flex:none;transition:transform .2s}\n.ouverte .chev{transform:rotate(180deg)}\n.noeuds{display:none;list-style:none;margin:0;padding:6px 14px 18px}\n.ouverte .noeuds{display:block}\n.noeuds li{display:flex;align-items:center;gap:12px;margin:10px 0;transform:translateX(var(--dx));max-width:100%}\n.noeud{flex:none;width:58px;height:58px;border-radius:50%;border:3px solid var(--trait);background:var(--fond2);box-shadow:0 5px 0 var(--trait);font-family:var(--f-titre);font-weight:800;font-size:1.25rem;display:grid;place-items:center;padding:0}\n.noeud:active{transform:translateY(3px);box-shadow:0 2px 0 var(--trait)}\n.noeud svg{width:28px;height:28px}\n.noeud.fait{background:color-mix(in srgb,var(--acc) 35%,var(--fond))}\n.noeud.acq{background:#F2C14E;color:#3b2a00}\n.noeud.prochain{background:var(--acc);color:var(--sur-acc)}\n.n-t{font-size:.88rem;font-weight:700;line-height:1.25;min-width:0}\n.n-t small{display:block;font-weight:600;color:var(--encre2)}\n@media (max-width:420px){.noeuds li{transform:translateX(calc(var(--dx) * .45))}}\n.profil{background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;padding:14px;box-shadow:0 4px 0 var(--trait);display:flex;flex-direction:column;gap:12px}\n.p-niv{display:flex;align-items:center;gap:12px}\n.p-niv>div:last-child{flex:1;min-width:0}\n.p-niv small{color:var(--encre2);font-weight:600}\n.jauge{height:14px;border:2.5px solid var(--trait);border-radius:999px;background:var(--fond2);overflow:hidden;margin:6px 0 4px}\n.jauge i{display:block;height:100%;background:var(--acc);transition:width 1s cubic-bezier(.2,.8,.2,1)}\n.ligne{display:flex;align-items:center;gap:10px;font-weight:700}\n.ligne input{width:20px;height:20px;accent-color:var(--acc)}\ndetails summary{cursor:pointer;font-weight:800}\ndetails p{font-size:.9rem;color:var(--encre2)}\n.alerte{color:var(--rouge);font-weight:700;font-size:.9rem}\n.compte-pq{border-top:2px dashed color-mix(in srgb,var(--encre) 20%,transparent);padding-top:12px}\n.cpt-tete{display:flex;gap:12px;align-items:flex-start}\n.cpt-g{width:22px;height:22px;flex:none}\n.cpt-tete .cpt-g{width:30px;height:30px;margin-top:2px}\n.cpt-titre{display:block;font-weight:800}\n.cpt-txt{margin:3px 0 0;font-size:.88rem;color:var(--encre2)}\n.cpt-liste{margin:8px 0;padding-left:1.2em;font-size:.88rem;color:var(--encre2)}\n.cpt-liste li{margin:4px 0}\n.cpt-lien{color:var(--acc-fonce);font-weight:700}\n.cpt-avatar{flex:none;width:38px;height:38px;border-radius:50%;border:2.5px solid var(--trait);background:var(--acc);color:var(--sur-acc);display:grid;place-items:center;font-weight:900}\n.cpt-avatar{overflow:hidden}\n.cpt-avatar img{width:100%;height:100%;object-fit:cover;display:block}\n.cpt-edit{display:flex;gap:14px;align-items:center;margin-top:10px}\n.cpt-edit .cpt-act{margin-top:0;flex:1}\n.cpt-grand{width:72px;height:72px;font-size:1.6rem}\n.cpt-champ{display:flex;flex-direction:column;gap:4px;margin-top:12px;font-weight:800;font-size:.88rem}\n.cpt-champ input{font:inherit;font-weight:600;font-size:1rem;padding:10px 12px;border:2.5px solid var(--trait);border-radius:12px;background:var(--fond2);color:var(--encre)}\n.cpt-etat{margin:10px 0 0;font-size:.85rem;font-weight:700}\n.cpt-hl{color:var(--rouge)}\n.cpt-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}\n.cpt-btn{display:inline-flex;align-items:center;gap:8px;min-height:42px;padding:6px 14px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond);color:var(--encre);font-weight:800;font-size:.9rem;box-shadow:0 3px 0 var(--trait)}\n.cpt-btn:active:not(:disabled){transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.cpt-btn:disabled{opacity:.55}\n.cpt-prim{background:var(--fond);border-color:var(--trait)}\n.cpt-danger{color:var(--rouge);margin-top:8px}\n.cpt-plus{margin-top:10px}\n.cpt-plus summary{font-size:.85rem;color:var(--encre2);font-weight:700}\n.cpt-err{margin:10px 0 0;color:var(--rouge);font-weight:700;font-size:.88rem}\n.etape{font-size:.78rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--encre2);margin-bottom:10px}\n.carte{background:var(--fond);border:2.5px solid var(--trait);border-radius:20px;padding:16px;box-shadow:0 5px 0 var(--trait)}\n.ctx{font-size:.75rem;font-weight:800;color:var(--acc-fonce);text-transform:uppercase;letter-spacing:.04em;margin-bottom:8px}\n.q{font-family:var(--f-titre);font-size:1.3rem;line-height:1.3;font-weight:700}\n.qq{margin:8px 0 0;color:var(--encre2);font-weight:600}\n.r{margin-top:14px}\n.decouvre .r{margin-top:12px}\n.x{margin-top:12px;font-size:.93rem}\n.x-pli{margin-top:12px}\n.x-pli summary{font-size:.9rem;color:var(--encre2)}\n.astuce{font-size:.85rem;color:var(--encre2);text-align:center;margin:14px auto}\n.opts{display:flex;flex-direction:column;gap:10px;margin-top:16px}\n.opt{display:flex;align-items:center;gap:12px;width:100%;padding:10px 12px;border:2.5px solid var(--trait);border-radius:16px;background:var(--fond);box-shadow:0 4px 0 var(--trait);text-align:left;min-height:56px}\n.opt:active:not(:disabled){transform:translateY(3px);box-shadow:0 1px 0 var(--trait)}\n.opt:disabled{cursor:default}\n.opt .lettre{flex:none;width:30px;height:30px;border-radius:9px;border:2px solid var(--trait);display:grid;place-items:center;font-weight:900;font-size:.85rem}\n.o-r{flex:1;min-width:0;overflow-x:auto}\n.opt.bien{background:color-mix(in srgb,var(--vert) 18%,var(--fond));border-color:var(--vert)}\n.opt.bien .lettre{background:var(--vert);color:var(--fond);border-color:var(--vert)}\n.opt.faux{background:color-mix(in srgb,var(--rouge) 14%,var(--fond));border-color:var(--rouge)}\n.opt.faux .lettre{background:var(--rouge);color:var(--fond);border-color:var(--rouge)}\n.pied{position:fixed;left:0;right:0;bottom:0;z-index:2;padding:12px 16px;padding-bottom:max(14px,env(safe-area-inset-bottom));background:var(--fond);border-top:2.5px solid var(--trait)}\n.pied>*{max-width:640px;margin-left:auto;margin-right:auto}\n.pied.ok{background:color-mix(in srgb,var(--vert) 16%,var(--fond))}\n.pied.ko{background:color-mix(in srgb,var(--rouge) 12%,var(--fond))}\n.retour{margin-bottom:10px;max-height:42vh;overflow-y:auto}\n.retour .pq-ctx{margin-top:8px}\n.retour .r{margin-top:6px}\n.r-tete{display:flex;align-items:center;gap:10px}\n.r-tete b{font-family:var(--f-titre);font-size:1.2rem}\n.retour.ok b{color:var(--vert)}\n.retour.ko b{color:var(--rouge)}\n.retour .x{font-size:.88rem}\n.pq-ctx{margin:0;color:var(--encre2);font-size:.88rem}\n.revient{margin-top:16px;text-align:left}\n.revient ul{margin:6px 0 0;padding-left:1.2em;font-size:.92rem}\n.cit{margin:12px 0 0;padding:12px 14px;border-left:4px solid var(--acc);background:color-mix(in srgb,var(--acc) 7%,var(--fond));border-radius:0 12px 12px 0;font-size:1.02rem;line-height:1.9;font-style:italic}\n.cit.trous{font-style:normal}\n.trou{display:inline-block;min-width:4.2em;min-height:1.7em;padding:0 8px;margin:0 2px;vertical-align:baseline;border:0;border-bottom:3px solid var(--acc);border-radius:6px 6px 0 0;background:color-mix(in srgb,var(--acc) 12%,var(--fond));font:inherit;font-weight:800;color:var(--encre);line-height:1.5}\n.trou.plein{background:color-mix(in srgb,var(--acc) 22%,var(--fond))}\n.trou.juste{border-color:var(--vert);background:color-mix(in srgb,var(--vert) 18%,var(--fond))}\n.trou.faux{border-color:var(--rouge);background:color-mix(in srgb,var(--rouge) 14%,var(--fond));text-decoration:line-through}\n.corr{font-weight:800;color:var(--vert);margin-left:4px}\n.tuiles{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;justify-content:center}\n.tuile{padding:8px 13px;border:2.5px solid var(--trait);border-radius:12px;background:var(--fond);box-shadow:0 3px 0 var(--trait);font-weight:800;font-size:.98rem}\n.tuile:active:not(:disabled){transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.tuile:disabled{opacity:.25;box-shadow:none}\n.pts{margin:10px 0 0;padding-left:1.2em}\n.pts li{margin:5px 0}\n.pts.coche{list-style:none;padding:0}\n.pts.coche label{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;border:2px solid color-mix(in srgb,var(--encre) 18%,transparent);border-radius:12px;margin:6px 0;cursor:pointer}\n.pts.coche input{width:20px;height:20px;flex:none;margin-top:2px;accent-color:var(--vert)}\n.pts.coche label:has(input:checked){border-color:var(--vert);background:color-mix(in srgb,var(--vert) 10%,var(--fond))}\n.ordre-el{display:flex;align-items:center;gap:12px;width:100%;padding:10px 12px;border:2.5px solid var(--trait);border-radius:16px;background:var(--fond);box-shadow:0 4px 0 var(--trait);text-align:left;min-height:54px;font-weight:700}\n.ordre-el .rang{flex:none;width:30px;height:30px;border-radius:50%;border:2px dashed var(--trait);display:grid;place-items:center;font-weight:900}\n.ordre-el.choisi .rang{border-style:solid;background:var(--acc);color:var(--sur-acc)}\n.ordre-corr{margin:8px 0 0;padding-left:1.3em;font-size:.92rem}\n.ordre-corr li{margin:4px 0}\n.relier{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}\n.relier .col{display:flex;flex-direction:column;gap:10px}\n.rel{flex:1;padding:10px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond);box-shadow:0 3px 0 var(--trait);font-weight:700;font-size:.88rem;line-height:1.3;text-align:left;min-height:56px}\n.rel.sel{background:color-mix(in srgb,var(--acc) 20%,var(--fond));border-color:var(--acc)}\n.rel.paire{--c:hsl(calc(140 + var(--n,0) * 55) 55% 45%);border-color:var(--c);background:color-mix(in srgb,var(--c) 16%,var(--fond));box-shadow:none;opacity:.85}\n.rel.non{border-color:var(--rouge)}\n.fr-pli{margin-top:10px;font-size:.92rem}\n.fr-pli summary{cursor:pointer;font-weight:800;color:var(--encre2)}\n.fr-pli .fr{margin-top:6px;color:var(--encre2)}\n.flash.inv .q{font-weight:600}\n@media (prefers-reduced-motion:no-preference){\n.rel.non{animation:secoueBtn .35s}\n@keyframes secoueBtn{25%,75%{transform:translateX(-4px)}50%{transform:translateX(4px)}}\n.rel.paire,.trou.plein{animation:pop .3s}\n}\n.bilan{text-align:center}\n.bilan .bristol{margin:0 auto}\n.bilan h1{font-family:var(--f-titre);font-size:1.8rem;margin:8px 0 4px}\n.gains{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:18px 0}\n.gain{border:2.5px solid var(--trait);border-radius:14px;overflow:hidden;box-shadow:0 3px 0 var(--trait);background:var(--fond)}\n.gain>span{display:block;font-size:.66rem;font-weight:900;letter-spacing:.05em;padding:4px 2px;color:#fff}\n.gain b{display:flex;align-items:center;justify-content:center;gap:4px;font-size:1.35rem;padding:8px 2px;font-family:var(--f-titre)}\n.gain b svg{width:20px;height:20px}\n.g1>span{background:#E0A800}.g1 b svg{color:#E0A800}\n.g2>span{background:var(--vert);color:var(--fond)}\n.g3>span{background:#F06A2A}.g3 b svg{color:#F06A2A}\n.niv-l{display:flex;justify-content:space-between;gap:10px;font-size:.9rem}\n.niv-l span{color:var(--encre2);font-weight:700}\n.niveau-up{position:fixed;inset:0;z-index:5;display:grid;place-items:center;background:color-mix(in srgb,var(--encre) 55%,transparent);padding:20px}\n.nu-carte{background:var(--fond);border:3px solid var(--trait);border-radius:24px;padding:22px;text-align:center;box-shadow:0 6px 0 var(--trait);max-width:340px;width:100%}\n.nu-carte .bristol{margin:0 auto}\n.nu-n{font-family:var(--f-titre);font-size:3.4rem;line-height:1;color:var(--acc)}\n.nu-t{font-weight:800}\n.r .fx-eq,.x .fx-eq{margin:0}\n.o-r .fx-eq{font-size:1.15rem;padding:10px 8px;border-radius:9px}\n.r .fx-u,.o-r .fx-u{font-size:1.05rem;padding:4px 10px}\n.pq-fx{background:none!important;border:0!important;box-shadow:none!important;padding:0!important}\n.bristol{display:block;line-height:0}\n.bristol svg{width:100%;height:auto;overflow:visible}\n.b-ombre{fill:color-mix(in srgb,var(--encre) 18%,transparent)}\n.b-fiche{fill:#FFFDF6;stroke:var(--trait);stroke-width:3}\n.b-bandeau{fill:var(--acc);stroke:var(--trait);stroke-width:3;stroke-linejoin:round}\n.b-ligne{stroke:color-mix(in srgb,var(--acc) 55%,#9fb6d6);stroke-width:2;fill:none;stroke-linecap:round}\n.b-trou{fill:var(--fond2);stroke:var(--trait);stroke-width:2}\n.b-bras{fill:none;stroke:var(--trait);stroke-width:5;stroke-linecap:round}\n.b-pied{fill:var(--trait)}\n.b-pup{fill:var(--trait)}\n.b-joue{fill:#FF8FA3;opacity:.55}\n.b-bouche{fill:none;stroke:var(--trait);stroke-width:2.6;stroke-linecap:round}\n.b-ouverte{fill:#7a2230;stroke:var(--trait);stroke-width:2.2}\n.b-yeux-joie,.b-yeux-dort{fill:none;stroke:var(--trait);stroke-width:2.8;stroke-linecap:round;display:none}\n.b-ouverte,.b-moue,.b-zzz,.b-crayon,.b-fete{display:none}\n.b-zzz text{font:900 13px/1 system-ui,sans-serif;fill:var(--encre2)}\n.bristol.joie .b-yeux{display:none}.bristol.joie .b-yeux-joie{display:inline}\n.bristol.joie .b-sourire{display:none}.bristol.joie .b-ouverte{display:inline}\n.bristol.triste .b-sourire{display:none}.bristol.triste .b-moue{display:inline}\n.bristol.dort .b-yeux{display:none}.bristol.dort .b-yeux-dort,.bristol.dort .b-zzz{display:inline}\n.bristol.fete .b-crayon,.tete .bristol .b-crayon,.bristol.fete .b-fete,.tete .bristol .b-fete{display:inline}\n.bristol.mini{flex:none}\n.confettis{position:fixed;inset:0;pointer-events:none;z-index:6;overflow:hidden}\n.confettis i{position:absolute;top:-20px;left:var(--x);width:9px;height:14px;border-radius:2px;animation:tombe var(--d) var(--t) cubic-bezier(.25,.6,.45,1) forwards}\n@keyframes tombe{to{transform:translate(var(--dx),110vh) rotate(var(--r))}}\n.xp-vol{position:fixed;z-index:6;transform:translate(-50%,0);font-weight:900;color:#E0A800;pointer-events:none;animation:vole 1.2s ease-out forwards;text-shadow:0 2px 0 var(--fond)}\n@keyframes vole{to{transform:translate(-50%,-60px);opacity:0}}\n@media (prefers-reduced-motion:no-preference){\n.voile.entre{animation:entre .32s cubic-bezier(.2,.9,.3,1.1)}\n@keyframes entre{from{opacity:0;transform:translateY(24px) scale(.98)}}\n.flotte svg{animation:flotte 3.2s ease-in-out infinite}\n@keyframes flotte{50%{transform:translateY(-5px) rotate(-2deg)}}\n.b-yeux{animation:cligne 4.5s infinite;transform-origin:60px 70px}\n@keyframes cligne{0%,94%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}\n.saute svg{animation:saute .55s cubic-bezier(.3,1.6,.5,1)}\n@keyframes saute{40%{transform:translateY(-12px) scale(1.06)}}\n.secoue svg{animation:secoue .45s}\n@keyframes secoue{20%,60%{transform:translateX(-5px) rotate(-4deg)}40%,80%{transform:translateX(5px) rotate(4deg)}}\n.fete svg{animation:fete 1s cubic-bezier(.3,1.5,.5,1) 2}\n@keyframes fete{30%{transform:translateY(-16px) rotate(-6deg)}60%{transform:translateY(0) rotate(5deg)}}\n.noeud.prochain{animation:pulse 1.8s ease-in-out infinite}\n@keyframes pulse{50%{box-shadow:0 5px 0 var(--trait),0 0 0 9px color-mix(in srgb,var(--acc) 25%,transparent)}}\n.flash.tourne{animation:tourne .38s ease-out}\n@keyframes tourne{0%{transform:perspective(700px) rotateY(0)}50%{transform:perspective(700px) rotateY(80deg)}100%{transform:perspective(700px) rotateY(0)}}\n.combo.pop{animation:pop .35s cubic-bezier(.3,1.7,.5,1)}\n@keyframes pop{50%{transform:scale(1.35)}}\n.ouverte .noeuds li{animation:monte .35s both}\n.ouverte .noeuds li:nth-child(2){animation-delay:.04s}.ouverte .noeuds li:nth-child(3){animation-delay:.08s}.ouverte .noeuds li:nth-child(4){animation-delay:.12s}\n.ouverte .noeuds li:nth-child(5){animation-delay:.16s}.ouverte .noeuds li:nth-child(n+6){animation-delay:.2s}\n@keyframes monte{from{opacity:0;translate:0 10px}}\n.carte,.opts .opt,.retour{animation:monte .3s both}\n.opts .opt:nth-child(2){animation-delay:.05s}.opts .opt:nth-child(3){animation-delay:.1s}.opts .opt:nth-child(4){animation-delay:.15s}\n.nu-carte{animation:entre .4s cubic-bezier(.3,1.5,.5,1)}\n.jauge i,.prog i{transition-duration:1s}\n}\n:host{\n--ligne:var(--ap-ligne);--doux:var(--ap-doux);--ombre:var(--ap-ombre);--ombre2:var(--ap-ombre2);\n--ink:var(--encre);--ink-2:var(--encre2);--surface:var(--fond);--line:var(--ligne);--orange:#E45C10;--orange-deep:var(--ap-orange-fonce);\n--graphite:#241C2E;--halo:color-mix(in srgb,#E45C10 14%,var(--fond));--code:color-mix(in srgb,var(--encre) 6%,var(--fond));--shadow:none;--ko:var(--rouge);\n--f-mono:ui-monospace,\"SF Mono\",Menlo,Consolas,monospace;--prusse:var(--ap-prusse)\n}\n.voile{background:var(--fond2);background-image:none;font-size:16px}\n.voile::before{content:\"\";position:fixed;inset:-20% -20% auto;height:70vh;pointer-events:none;z-index:0;opacity:var(--ap-aurore-o);\nbackground:radial-gradient(40% 50% at 12% 30%,#E45C1033,transparent 70%),radial-gradient(35% 45% at 35% 10%,#2A5BD733,transparent 70%),\nradial-gradient(35% 45% at 58% 26%,#3E9B4F33,transparent 70%),radial-gradient(35% 45% at 80% 8%,#D4A24C3a,transparent 70%),\nradial-gradient(40% 50% at 95% 34%,#C2255C2e,transparent 70%)}\n.voile.seance::before{opacity:calc(var(--ap-aurore-o) * .45)}\n.barre,.ecran,.pied{position:relative;z-index:1}\n.pied{position:fixed}\n:focus-visible{outline:3px solid var(--acc);outline-offset:2px;border-radius:10px}\n.barre{background:color-mix(in srgb,var(--fond2) 82%,transparent);border-bottom:1px solid var(--ligne);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);gap:10px;min-height:58px}\n.logo{flex:none;width:34px;height:34px}\n.logo svg{width:100%;height:100%;display:block}\n.lg-a{fill:var(--ap-logo-a)}.lg-b{fill:var(--fond);stroke:var(--encre);stroke-width:2.2}.lg-c{fill:var(--acc)}\n.b-titre b{font-family:var(--f-titre);font-weight:800;font-size:1.2rem;letter-spacing:-.01em}\n.b-titre span{font-size:.74rem;letter-spacing:.04em;text-transform:uppercase;font-weight:700}\n.rond{border:1px solid var(--ligne);box-shadow:var(--ombre);background:var(--fond)}\n.rond:active{transform:scale(.94);box-shadow:none}\n.pastille{border:1px solid var(--ligne);background:var(--fond);font-weight:800;box-shadow:none}\n.pastille svg{color:#FF6A3D}\n.pastille.niv{background:var(--encre);color:var(--fond2);border-color:var(--encre)}\n.prog{border:0;height:10px;background:color-mix(in srgb,var(--encre) 10%,transparent)}\n.prog i{background:linear-gradient(90deg,var(--acc),color-mix(in srgb,var(--acc) 55%,#FFB86B))}\n.btn{border:1px solid var(--ligne);border-radius:16px;box-shadow:var(--ombre);background:var(--fond);font-weight:700;transition:transform .12s,box-shadow .12s,background .2s}\n.btn:active:not(:disabled){transform:scale(.97);box-shadow:none}\n.btn.acc{border-color:transparent;background:linear-gradient(135deg,var(--acc),color-mix(in srgb,var(--acc) 72%,#7A3CF0));color:var(--sur-acc);box-shadow:0 10px 24px -12px color-mix(in srgb,var(--acc) 85%,transparent)}\n.btn.ok{background:var(--vert);border-color:transparent;color:var(--ap-sur-vert)}\n.btn.ko{background:var(--fond);color:var(--rouge);border-color:color-mix(in srgb,var(--rouge) 45%,var(--ligne))}\n.btn.petit{box-shadow:none}\n.btn.grand{border-radius:20px}\n.btn.grand small{font-weight:600}\n.ligne-btn{gap:8px}\n.ap-tete{margin:2px auto 16px}\n.menagerie{display:flex;justify-content:space-between;align-items:flex-end;gap:2px;padding:6px 4px 0;position:relative}\n.menagerie::after{content:\"\";position:absolute;left:2%;right:2%;bottom:-2px;height:10px;border-radius:50%;background:radial-gradient(closest-side,color-mix(in srgb,var(--encre) 14%,transparent),transparent)}\n.mg{flex:1;display:flex;justify-content:center;opacity:.55;filter:saturate(.55);transition:opacity .3s,filter .3s}\n.mg.on{opacity:1;filter:none}\n.mg{min-width:0}\n.mg .bristol{max-width:100%}\n.vide .menagerie{max-width:380px;margin:0 auto 16px}\n.ap-bulle{display:flex;gap:10px;align-items:flex-start;margin-top:14px;background:var(--fond);border:1px solid var(--ligne);border-radius:20px 20px 20px 6px;padding:12px 14px;box-shadow:var(--ombre)}\n.ap-bulle p{margin:0;font-weight:600;font-size:.95rem;line-height:1.4}\n.ap-qui{flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--m,var(--acc)) 22%,var(--ap-medaille));overflow:hidden}\n.dose{background:var(--fond);border:1px solid var(--ligne);border-radius:24px;padding:14px;box-shadow:var(--ombre);display:flex;flex-direction:column;gap:12px}\n.dose-l{display:flex;align-items:center;gap:14px}\n.an{position:relative;flex:none;width:76px;height:76px}\n.anneau{width:100%;height:100%;transform:rotate(-90deg)}\n.an-fond{fill:none;stroke:color-mix(in srgb,var(--encre) 9%,transparent);stroke-width:8}\n.an-plein{fill:none;stroke:var(--acc);stroke-width:8;stroke-linecap:round;transition:stroke-dashoffset 1s cubic-bezier(.2,.8,.2,1)}\n.an-t{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}\n.an-t b{font-family:var(--f-titre);font-weight:800;font-size:1.45rem}\n.an-t span{font-size:.68rem;font-weight:700;color:var(--encre2);margin-top:2px}\n.dose-t{display:flex;flex-direction:column;gap:2px;min-width:0}\n.dose-t b{font-family:var(--f-titre);font-weight:800;font-size:1.2rem}\n.dose-t span{font-size:.88rem;color:var(--encre2);font-weight:600}\n.doses{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;background:color-mix(in srgb,var(--encre) 6%,transparent);padding:4px;border-radius:14px}\n.ds{border:0;background:none;border-radius:11px;padding:7px 0 6px;font-family:var(--f-titre);font-weight:800;font-size:1.1rem;line-height:1;color:var(--encre2);display:flex;flex-direction:column;align-items:center;gap:2px}\n.ds small{font-family:var(--f-texte);font-size:.66rem;font-weight:700}\n.ds.on{background:var(--fond);color:var(--acc-fonce);box-shadow:0 2px 8px -3px var(--ap-ombre-c)}\n.sec{font-family:var(--f-titre);font-weight:800;letter-spacing:-.01em;display:flex;align-items:baseline;justify-content:space-between;gap:10px;flex-wrap:wrap}\n.sec small{font-family:var(--f-texte);font-size:.78rem;font-weight:700;color:var(--encre2);letter-spacing:0}\n.mats{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}\n.mat{position:relative;display:flex;align-items:stretch;background:var(--fond);border:1px solid var(--ligne);border-radius:20px;box-shadow:var(--ombre);transition:border-color .2s,background .2s}\n.mat.on{border-color:color-mix(in srgb,color-mix(in srgb,var(--m) var(--ap-m-pct),#fff) 60%,var(--ligne));background:color-mix(in srgb,var(--m) 5%,var(--fond))}\n.mat-l{flex:1;min-width:0;display:flex;align-items:center;gap:12px;padding:10px 6px 10px 10px;cursor:pointer}\n.mat-l input{position:absolute;opacity:0;width:1px;height:1px}\n.mat-l:has(input:focus-visible){outline:3px solid var(--acc);outline-offset:2px;border-radius:20px}\n.medaille{flex:none;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,color-mix(in srgb,var(--m) 10%,var(--ap-medaille)),color-mix(in srgb,var(--m) 30%,var(--ap-medaille)));box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--m) 35%,transparent);overflow:hidden}\n.medaille .bristol{margin-top:6px}\n.mat-t{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}\n.mat-t b{font-size:1rem;line-height:1.2}\n.mat-t small{color:var(--encre2);font-weight:600;font-size:.78rem}\n.raison{font-size:.82rem;font-weight:700;color:var(--encre);line-height:1.3;margin-top:3px}\n.raison i{font-style:normal;display:inline-block;margin-right:6px;padding:1px 7px;border-radius:999px;background:var(--acc);color:var(--sur-acc);font-size:.68rem;font-weight:800;letter-spacing:.04em;text-transform:uppercase;vertical-align:1px}\n.mat:not(.conseil) .raison{color:var(--encre2);font-weight:600}\n.mcoche{flex:none;width:26px;height:26px;border-radius:8px;border:1.5px solid color-mix(in srgb,var(--encre) 28%,transparent);display:grid;place-items:center;color:transparent;transition:background .15s,border-color .15s}\n.mcoche svg{width:16px;height:16px}\n.mat.on .mcoche{background:color-mix(in srgb,var(--m) var(--ap-m-pct),#fff);border-color:transparent;color:#fff}\n.mat-site{flex:none;width:44px;display:grid;place-items:center;color:var(--encre2);border-left:1px solid var(--ligne);border-radius:0 20px 20px 0}\n.mat-site svg{width:19px;height:19px}\n.mat-site:active{background:var(--doux)}\n.ap-go{position:fixed;left:0;right:0;bottom:0;z-index:3;max-width:none!important;padding:10px 16px max(12px,env(safe-area-inset-bottom));\nbackground:linear-gradient(to top,var(--fond2) 55%,color-mix(in srgb,var(--fond2) 0%,transparent))}\n.ap-go .btn{display:flex;max-width:640px;margin:0 auto;min-height:62px}\n.ap-libre{margin-top:14px}\n.go svg{width:24px;height:24px}\n.btn.go:disabled{opacity:.6;background:color-mix(in srgb,var(--encre) 18%,var(--fond));color:var(--encre);box-shadow:none}\n.profil{border:1px solid var(--ligne);box-shadow:var(--ombre);border-radius:22px}\n.p-commun{margin:-4px 0 0;font-size:.82rem;color:var(--encre2)}\n.jauge{border:0;height:10px;background:color-mix(in srgb,var(--encre) 9%,transparent)}\n.jauge i{background:linear-gradient(90deg,var(--acc),color-mix(in srgb,var(--acc) 55%,#FFB86B));border-radius:999px}\n.champ{display:flex;flex-direction:column;gap:6px;font-weight:800;font-size:.9rem}\n.champ small{font-weight:600;color:var(--encre2);font-size:.78rem}\n.champ input[type=date]{font:inherit;font-weight:700;padding:9px 12px;border:1px solid var(--ligne);border-radius:12px;background:var(--fond2);color:var(--encre);max-width:220px;color-scheme:light dark}\n.seg{display:inline-flex;gap:4px;padding:4px;border-radius:12px;background:color-mix(in srgb,var(--encre) 6%,transparent);align-self:flex-start}\n.seg button{border:0;background:none;border-radius:9px;padding:6px 14px;font-weight:700;color:var(--encre2)}\n.seg button.on{background:var(--fond);color:var(--encre);box-shadow:0 2px 8px -3px var(--ap-ombre-c)}\n.compte-pq{border-top:1px solid var(--ligne)}\n.cpt-btn{border:1px solid var(--ligne);box-shadow:none;border-radius:12px;font-weight:700}\n.cpt-btn:active:not(:disabled){transform:scale(.97);box-shadow:none}\n.cpt-prim{background:var(--encre);color:var(--fond);border-color:var(--encre)}\n.cpt-avatar{border:0;background:var(--acc);color:var(--sur-acc)}\n.cpt-champ input{border:1px solid var(--ligne)}\n.etape{letter-spacing:.08em;font-weight:800;font-size:.72rem}\n.carte{border:1px solid var(--ligne);border-radius:24px;box-shadow:var(--ombre2);padding:18px}\n.ctx{display:flex;align-items:center;gap:8px;color:var(--encre2);text-transform:none;letter-spacing:0;font-size:.8rem;font-weight:700;margin-bottom:12px}\n.ctx>span:last-child{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n.ctx-m{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;overflow:hidden;background:color-mix(in srgb,var(--m) 25%,var(--ap-medaille))}\n.ctx-m .bristol{margin-top:5px}\n.q{font-family:var(--f-titre);font-weight:700;letter-spacing:-.005em;font-size:1.28rem}\n.opt,.ordre-el,.rel,.tuile{border:1px solid var(--ligne);box-shadow:var(--ombre);border-radius:16px;background:var(--fond)}\n.opt:active:not(:disabled),.ordre-el:active,.rel:active,.tuile:active:not(:disabled){transform:scale(.98);box-shadow:none}\n.opt .lettre{border:0;background:color-mix(in srgb,var(--encre) 8%,transparent);border-radius:10px}\n.opt.bien,.opt.faux{box-shadow:none}\n.ordre-el .rang{border:1.5px dashed color-mix(in srgb,var(--encre) 35%,transparent)}\n.ordre-el.choisi .rang{border:0}\n.tuile{box-shadow:0 2px 8px -4px var(--ap-ombre-c)}\n.tuile:disabled{box-shadow:none}\n.rel.paire{box-shadow:none}\n.cit{border-left:3px solid var(--acc);background:var(--doux);border-radius:0 14px 14px 0}\n.trou{border-bottom:2.5px solid var(--acc);background:color-mix(in srgb,var(--acc) 10%,var(--fond))}\n.pts.coche label{border:1px solid var(--ligne)}\n.pied{background:color-mix(in srgb,var(--fond) 90%,transparent);border-top:1px solid var(--ligne);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}\n.pied.ok{background:color-mix(in srgb,var(--vert) 13%,var(--fond))}\n.pied.ko{background:color-mix(in srgb,var(--rouge) 10%,var(--fond))}\n.retour .bristol[data-s],.r-tete .bristol[data-s]{border-radius:50%;background:color-mix(in srgb,var(--m) 25%,var(--ap-medaille));padding:5px 4px 0;overflow:hidden}\n.flash.tourne{animation:none}\n.pq-date,.pq-chiffre{font-family:var(--f-titre);font-weight:800;font-size:1.45rem;line-height:1.1;font-variant-numeric:lining-nums;color:var(--ap-prusse)}\n.pq-chiffre{color:var(--acc-fonce)}\n.o-r .pq-date,.o-r .pq-chiffre{font-size:1.15rem}\n.q .pq-date,.q .pq-chiffre{font-size:1.1em}\n.pq-def{margin:0;font-size:1.02rem;line-height:1.55}\n.pq-idee,.pq-citq{font-style:italic;font-weight:500}\n.pq-formule,.pq-concept{display:block}\n.pq-formule::before{content:\"≈ \";color:var(--acc)}\n.pq-concept{font-variant:small-caps;letter-spacing:.02em}\n.pq-nom{display:block;font-size:1.45rem}\n.pq-dates{display:block;margin-top:4px;font-family:var(--f-mono);font-size:.7rem;letter-spacing:.06em;color:var(--encre2)}\n.pq-src{font-family:var(--f-mono);font-size:.72rem;letter-spacing:.03em;color:var(--acc-fonce)}\n.pq-para{font-size:.85rem;color:var(--rouge)}\n.pq-discute{border-left:2px solid var(--acc);padding-left:10px}\n.pq-faux{color:var(--rouge)}\n.pq-ex{display:block;margin-top:4px;font-size:.95rem;font-style:italic;font-weight:400;color:var(--encre2)}\n.o-r .fx-eq{color:#FFF6EC}\n.bilan h1{font-family:var(--f-titre);font-weight:800;letter-spacing:-.01em}\n.bilan>.bristol{border-radius:50%;width:150px!important;height:150px;margin:0 auto;padding:20px 14px 0;background:radial-gradient(circle at 35% 30%,color-mix(in srgb,var(--m) 12%,var(--ap-medaille)),color-mix(in srgb,var(--m) 32%,var(--ap-medaille)));overflow:hidden}\n.gain{border:1px solid var(--ligne);box-shadow:var(--ombre);border-radius:16px}\n.gain>span{color:#fff}\n.g1>span{background:#B8860B}.g1 b svg{color:#D49A0B}\n.g2>span{background:var(--vert);color:var(--ap-sur-vert)}\n.g3>span{background:#E5533A}\n.ap-temps{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:14px 0 4px}\n.ap-temps div{background:var(--fond);border:1px solid var(--ligne);border-radius:16px;padding:8px 10px;display:flex;flex-direction:column;gap:2px;box-shadow:var(--ombre)}\n.ap-temps span{font-size:.68rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--encre2)}\n.ap-temps b{font-family:var(--f-titre);font-weight:800;font-size:1.25rem}\n.ap-detail{list-style:none;margin:12px 0 0;padding:0;display:flex;flex-direction:column;gap:8px;text-align:left}\n.ap-detail li{display:flex;align-items:center;gap:12px;background:var(--fond);border:1px solid var(--ligne);border-radius:16px;padding:8px 12px 8px 8px}\n.ap-detail .medaille{width:44px;height:44px}\n.ap-detail .medaille .bristol{margin-top:5px}\n.ap-detail span:last-child{display:flex;flex-direction:column;min-width:0}\n.ap-detail small{color:var(--encre2);font-weight:600}\n.nu-carte{border:1px solid var(--ligne);box-shadow:var(--ombre2);border-radius:28px}\n.nu-carte>.bristol{border-radius:50%;width:140px!important;height:140px;padding:18px 12px 0;background:color-mix(in srgb,var(--m,var(--acc)) 25%,var(--ap-medaille));overflow:hidden}\n.niveau-up{background:color-mix(in srgb,#0B0A14 55%,transparent);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}\n.vide.attente p{font-weight:700;color:var(--encre)}\n@media (prefers-reduced-motion:no-preference){\n.mg .flotte svg{animation-duration:3.6s}\n.mg:nth-child(2) .flotte svg{animation-delay:-.6s}.mg:nth-child(3) .flotte svg{animation-delay:-1.2s}\n.mg:nth-child(4) .flotte svg{animation-delay:-1.8s}.mg:nth-child(5) .flotte svg{animation-delay:-2.4s}.mg:nth-child(6) .flotte svg{animation-delay:-3s}\n.mg{animation:mg-entre .5s cubic-bezier(.3,1.4,.5,1) both;animation-delay:calc(var(--i) * 60ms)}\n@keyframes mg-entre{from{opacity:0;transform:translateY(16px) scale(.85)}}\n.attente .mg.on .bristol svg{animation:mg-saut 1.1s cubic-bezier(.3,1.5,.5,1) infinite;animation-delay:calc(var(--i) * 140ms)}\n@keyframes mg-saut{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-12px)}}\n.ap-bulle,.dose,.mat,.ap-go,.profil{animation:monte .4s both}\n.dose{animation-delay:.08s}.mats .mat:nth-child(1){animation-delay:.12s}.mats .mat:nth-child(2){animation-delay:.16s}\n.mats .mat:nth-child(3){animation-delay:.2s}.mats .mat:nth-child(4){animation-delay:.24s}.mats .mat:nth-child(n+5){animation-delay:.28s}\n.mat.on .mcoche{animation:pop .3s}\n.ds.on{transition:background .2s}\n.btn.acc.go:not(:disabled){background-size:200% 100%;background-image:linear-gradient(110deg,var(--acc) 0%,color-mix(in srgb,var(--acc) 72%,#7A3CF0) 45%,var(--acc) 90%);animation:luit 5s ease-in-out infinite}\n@keyframes luit{50%{background-position:100% 0}}\n.ap-detail li{animation:monte .4s both}\n.ap-detail li:nth-child(2){animation-delay:.08s}.ap-detail li:nth-child(3){animation-delay:.16s}.ap-detail li:nth-child(n+4){animation-delay:.24s}\n}\n[data-s=\"pc\"]{--m:#EA580C}[data-s=\"dnl\"]{--m:#2F5DB8}[data-s=\"svt\"]{--m:#2F7D52}[data-s=\"philo\"]{--m:rgb(200,129,31)}[data-s=\"acl-ecrit\"]{--m:#A8832C}[data-s=\"acl-bricklane\"]{--m:#A8832C}[data-s=\"acl-lughnasa\"]{--m:#A8832C}[data-s=\"acl-oral\"]{--m:#4E4640}[data-s=\"acl-oral-1984\"]{--m:#4E4640}[data-s=\"acl-oral-butler\"]{--m:#4E4640}";

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poser); else poser();
})();
