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
  var APPLI = {"sources": [{"site": "pc", "url": "../pc/par-coeur-data.js?v=325b418b", "nom": "Physique-chimie"}, {"site": "dnl", "url": "../dnl/par-coeur-data.js?v=e70548a5", "nom": "Histoire-géo (DNL)"}, {"site": "svt", "url": "../svt/par-coeur-data.js?v=5cb1bdac", "nom": "SVT"}, {"site": "philo", "url": "../philo/par-coeur-data.js?v=0ffc0c65", "nom": "Philosophie"}, {"site": "acl-ecrit", "url": "../acl-ecrit/par-coeur-data.js?v=aabbe152", "nom": "ACL écrit : méthode"}, {"site": "acl-bricklane", "url": "../acl-bricklane/par-coeur-data.js?v=75355182", "nom": "Brick Lane"}, {"site": "acl-lughnasa", "url": "../acl-lughnasa/par-coeur-data.js?v=e21c5a1a", "nom": "Dancing at Lughnasa"}, {"site": "acl-oral", "url": "../acl-oral/par-coeur-data.js?v=395cc323", "nom": "ACL oral · Dystopie"}, {"site": "acl-oral-1984", "url": "../acl-oral-1984/par-coeur-data.js?v=e665b637", "nom": "1984"}, {"site": "acl-oral-butler", "url": "../acl-oral-butler/par-coeur-data.js?v=243a9081", "nom": "Parable of the Sower"}, {"site": "maths", "url": "../maths/par-coeur-data.js?v=c188907d", "nom": "Maths"}, {"site": "ses", "url": "../ses/par-coeur-data.js?v=212b3853", "nom": "SES"}, {"site": "hggsp", "url": "../hggsp/par-coeur-data.js?v=4dd584e8", "nom": "HGGSP"}, {"site": "hlp", "url": "../hlp/par-coeur-data.js?v=a9f6be46", "nom": "HLP"}, {"site": "nsi", "url": "../nsi/par-coeur-data.js?v=7703fc82", "nom": "NSI"}], "matieres": [{"id": "pc", "nom": "Physique-chimie", "court": "la physique-chimie", "etiquette": "Physique-chimie", "g": "spe", "sites": ["pc"], "url": "../pc/", "total": 180, "publiques": 180}, {"id": "dnl", "nom": "Histoire-géo (DNL)", "court": "l'histoire-géo", "etiquette": "Histoire-géo", "g": "gb", "sites": ["dnl"], "url": "../dnl/", "total": 830, "publiques": 725}, {"id": "svt", "nom": "SVT", "court": "la SVT", "etiquette": "SVT", "g": "spe", "sites": ["svt"], "url": "../svt/", "total": 214, "publiques": 214}, {"id": "philo", "nom": "Philosophie", "court": "la philo", "etiquette": "Philo", "g": "commun", "sites": ["philo"], "url": "../philo/", "total": 575, "publiques": 37}, {"id": "acl-ecrit", "nom": "ACL écrit", "court": "l'ACL écrit", "etiquette": "ACL écrit", "g": "gb", "sites": ["acl-ecrit", "acl-bricklane", "acl-lughnasa"], "url": "../acl-ecrit/", "total": 503, "publiques": 312}, {"id": "acl-oral", "nom": "ACL oral", "court": "l'ACL oral", "etiquette": "ACL oral", "g": "gb", "sites": ["acl-oral", "acl-oral-1984", "acl-oral-butler"], "url": "../acl-oral/", "total": 385, "publiques": 361}, {"id": "maths", "nom": "Mathématiques", "court": "les maths", "etiquette": "Maths", "g": "spe", "sites": ["maths"], "url": "../maths/", "total": 352, "publiques": 352}, {"id": "ses", "nom": "SES", "court": "les SES", "etiquette": "SES", "g": "spe", "sites": ["ses"], "url": "../ses/", "total": 228, "publiques": 228}, {"id": "hggsp", "nom": "HGGSP", "court": "l'HGGSP", "etiquette": "HGGSP", "g": "spe", "sites": ["hggsp"], "url": "../hggsp/", "total": 119, "publiques": 119}, {"id": "hlp", "nom": "HLP", "court": "la HLP", "etiquette": "HLP", "g": "spe", "sites": ["hlp"], "url": "../hlp/", "total": 185, "publiques": 185}, {"id": "nsi", "nom": "NSI", "court": "la NSI", "etiquette": "NSI", "g": "spe", "sites": ["nsi"], "url": "../nsi/", "total": 120, "publiques": 120}], "epreuve": "2027-06-25"};
  var MASCOTTES = {"pc": {"nom": "Bromo", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"38\" ry=\"3.5\" style=\"fill:color(srgb 0.105882 0.101961 0.117647 / 0.16)\"><\/ellipse><g class=\"b-corps\"><path d=\"M18 114 H102\" style=\"stroke:rgb(76, 74, 82);stroke-width:5px;stroke-linecap:round\"><\/path><circle cx=\"14\" cy=\"114\" r=\"8.5\" style=\"fill:rgb(27, 26, 30)\"><\/circle><circle cx=\"106\" cy=\"114\" r=\"8.5\" style=\"fill:rgb(27, 26, 30)\"><\/circle><circle cx=\"11\" cy=\"111\" r=\"2.4\" style=\"fill:rgb(255, 255, 255);opacity:0.4\"><\/circle><circle cx=\"103\" cy=\"111\" r=\"2.4\" style=\"fill:rgb(255, 255, 255);opacity:0.4\"><\/circle><path d=\"M78 101 C98 106 110 88 101 77 C94 69 83 74 86 82 C88 87 95 86 94 81\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:10.5px;stroke-linecap:round\"><\/path><path d=\"M78 101 C98 106 110 88 101 77 C94 69 83 74 86 82 C88 87 95 86 94 81\" style=\"fill:none;stroke:rgb(234, 88, 12);stroke-width:7px;stroke-linecap:round\"><\/path><path d=\"M37 108 C31 90 42 75 60 75 C78 75 89 90 83 108 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M48 108 C46 95 52 86 60 86 C68 86 74 95 72 108 Z\" style=\"fill:color(srgb 0.962941 0.690196 0.536667)\"><\/path><path d=\"M60 91 l4.3 2.5 v5 l-4.3 2.5 l-4.3 -2.5 v-5 Z M60 101 v4\" style=\"fill:none;stroke:color(srgb 0.665882 0.255686 0.0423529);stroke-width:1.4px;stroke-linejoin:round;opacity:0.7\"><\/path><path d=\"M38 109 C40 104 49 104 51 109 C51 113 38 113 38 109 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M69 109 C71 104 80 104 82 109 C82 113 69 113 69 109 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M25 63 C23 45 39 33 60 19 C81 33 97 45 95 63 C93 80 79 89 60 89 C41 89 27 80 25 63 Z\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M60 21 C55 31 53 40 55 49\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.6px;stroke-linecap:round;opacity:0.7\"><\/path><ellipse cx=\"47\" cy=\"39\" rx=\"8\" ry=\"3.6\" transform=\"rotate(-35 47 39)\" style=\"fill:rgb(255, 255, 255);opacity:0.32\"><\/ellipse><circle cx=\"37\" cy=\"58\" r=\"13\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/circle><circle cx=\"83\" cy=\"58\" r=\"13\" style=\"fill:rgb(234, 88, 12);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:1.8px;stroke-linejoin:round\"><\/circle><g class=\"b-yeux\"><circle cx=\"37\" cy=\"58\" r=\"7.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"83\" cy=\"58\" r=\"7.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"39\" cy=\"59\" r=\"3.9\" style=\"fill:rgb(23, 18, 28)\"><\/circle><circle cx=\"81\" cy=\"59\" r=\"3.9\" style=\"fill:rgb(23, 18, 28)\"><\/circle><circle cx=\"40.4\" cy=\"57.4\" r=\"1.3\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"82.4\" cy=\"57.4\" r=\"1.3\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M30 60 q7 -8 14 0M76 60 q7 -8 14 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M30 58 q7 5 14 0M76 58 q7 5 14 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.6px;stroke-linecap:round\"><\/path><ellipse cx=\"30\" cy=\"73\" rx=\"4.6\" ry=\"2.8\" style=\"fill:rgb(255, 111, 138);opacity:0.5\"><\/ellipse><ellipse cx=\"90\" cy=\"73\" rx=\"4.6\" ry=\"2.8\" style=\"fill:rgb(255, 111, 138);opacity:0.5\"><\/ellipse><path class=\"b-sourire\" d=\"M45 75 q15 9 30 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.5px;stroke-linecap:round\"><\/path><path class=\"b-ouverte\" d=\"M45 74 q15 15 30 0 z\" style=\"fill:rgb(107, 30, 42);stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2px;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M47 80 q13 -6 26 0\" style=\"fill:none;stroke:color(srgb 0.330196 0.136471 0.0360784);stroke-width:2.5px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M27 44 Q60 25 93 44\" style=\"fill:none;stroke:rgb(44, 41, 48);stroke-width:3.2px;stroke-linecap:round\"><\/path><rect x=\"39\" y=\"27\" width=\"18\" height=\"12\" rx=\"5\" style=\"fill:rgb(189, 231, 250);fill-opacity:0.9;stroke:rgb(44, 41, 48);stroke-width:2.2px\"><\/rect><rect x=\"63\" y=\"27\" width=\"18\" height=\"12\" rx=\"5\" style=\"fill:rgb(189, 231, 250);fill-opacity:0.9;stroke:rgb(44, 41, 48);stroke-width:2.2px\"><\/rect><path d=\"M57 33 h6\" style=\"stroke:rgb(44, 41, 48);stroke-width:3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"96\" y=\"30\" style=\"fill:rgb(76, 74, 82);font-family:&quot;Plex Mono&quot;, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;font-size:13px;font-weight:700\">z<\/text><text x=\"104\" y=\"19\" style=\"fill:rgb(76, 74, 82);font-family:&quot;Plex Mono&quot;, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;font-size:13px;font-weight:700\">z<\/text><text x=\"111\" y=\"10\" style=\"fill:rgb(76, 74, 82);font-family:&quot;Plex Mono&quot;, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;font-size:13px;font-weight:700\">z<\/text><\/g><\/svg>"}, "dnl": {"nom": "Caret", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><defs><clipPath id=\"pq-caret-globe\"><circle cx=\"60\" cy=\"86\" r=\"32.5\"><\/circle><\/clipPath><\/defs><ellipse cx=\"60\" cy=\"126\" rx=\"36\" ry=\"4\" style=\"fill:color(srgb 0.121569 0.141176 0.2 / 0.16)\"><\/ellipse><g><ellipse cx=\"43\" cy=\"117\" rx=\"10\" ry=\"6.5\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/ellipse><ellipse cx=\"77\" cy=\"117\" rx=\"10\" ry=\"6.5\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/ellipse><path d=\"M31 80 C17 74 5 84 6 97 C17 97 27 92 35 87 Z\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M89 80 C103 74 115 84 114 97 C103 97 93 92 85 87 Z\" style=\"fill:rgb(134, 169, 154);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/path><circle cx=\"60\" cy=\"86\" r=\"34\" style=\"fill:rgb(23, 35, 63)\"><\/circle><g clip-path=\"url(#pq-caret-globe)\"><g><path d=\"M28 72 q7 -7 15 -3 q6 4 2 10 q-5 3 -6 9 q-1 6 -6 5 q-5 -3 -4 -10 q-6 -4 -1 -11z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M62 92 q8 -5 14 0 q4 7 -3 12 q-5 4 -6 9 q-6 -1 -6 -9 q-4 -7 1 -12z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M74 68 q6 -3 10 1 q1 5 -5 6 q-6 0 -5 -7z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M96 72 q7 -7 15 -3 q6 4 2 10 q-5 3 -6 9 q-1 6 -6 5 q-5 -3 -4 -10 q-6 -4 -1 -11z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M130 92 q8 -5 14 0 q4 7 -3 12 q-5 4 -6 9 q-6 -1 -6 -9 q-4 -7 1 -12z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><path d=\"M142 68 q6 -3 10 1 q1 5 -5 6 q-6 0 -5 -7z\" style=\"fill:rgb(230, 216, 182);opacity:0.9\"><\/path><\/g><g><ellipse cx=\"60\" cy=\"86\" rx=\"13\" ry=\"34\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/ellipse><ellipse cx=\"60\" cy=\"86\" rx=\"25\" ry=\"34\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/ellipse><path d=\"M60 52 V120\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/path><path d=\"M31 69 Q60 75 89 69\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/path><path d=\"M31 103 Q60 109 89 103\" style=\"fill:none;stroke:rgb(184, 146, 79);stroke-width:1.1px;opacity:0.75\"><\/path><\/g><path d=\"M26 86 Q60 92 94 86\" style=\"fill:none;stroke:rgb(217, 181, 110);stroke-width:1.8px\"><\/path><\/g><circle cx=\"60\" cy=\"86\" r=\"34\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.2px\"><\/circle><path d=\"M48 58 Q60 66 72 58 L70 50 L50 50 Z\" style=\"fill:rgb(111, 149, 133);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/path><ellipse cx=\"60\" cy=\"40\" rx=\"24\" ry=\"21\" style=\"fill:rgb(143, 178, 162);stroke:rgb(31, 36, 51);stroke-width:2px;stroke-linejoin:round\"><\/ellipse><path d=\"M49 24 q11 -6 22 0\" style=\"fill:none;stroke:color(srgb 0.121569 0.141176 0.2 / 0.45);stroke-width:1.6px;stroke-linecap:round\"><\/path><g class=\"b-yeux\"><ellipse cx=\"50\" cy=\"40\" rx=\"6.4\" ry=\"7.4\" style=\"fill:rgb(255, 253, 247);stroke:rgb(31, 36, 51);stroke-width:1.8px\"><\/ellipse><ellipse cx=\"70\" cy=\"40\" rx=\"6.4\" ry=\"7.4\" style=\"fill:rgb(255, 253, 247);stroke:rgb(31, 36, 51);stroke-width:1.8px\"><\/ellipse><circle cx=\"51.2\" cy=\"41.5\" r=\"3.6\" style=\"fill:rgb(31, 36, 51)\"><\/circle><circle cx=\"71.2\" cy=\"41.5\" r=\"3.6\" style=\"fill:rgb(31, 36, 51)\"><\/circle><circle cx=\"52.6\" cy=\"39.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"39.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M43.5 42 q6.5 -8 13 0M63.5 42 q6.5 -8 13 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M43.5 40 q6.5 6 13 0M63.5 40 q6.5 6 13 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.6px;stroke-linecap:round\"><\/path><ellipse cx=\"40.5\" cy=\"49\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(217, 140, 122);opacity:0.5\"><\/ellipse><ellipse cx=\"79.5\" cy=\"49\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(217, 140, 122);opacity:0.5\"><\/ellipse><path class=\"b-sourire\" d=\"M53.5 51 q6.5 6 13 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-ouverte\" d=\"M52 50 q8 12 16 0z\" style=\"fill:rgb(122, 46, 42);stroke:rgb(31, 36, 51);stroke-width:2px\"><\/path><path class=\"b-moue\" d=\"M54 54.5 q6 -4.5 12 0\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M108 98 V52\" style=\"fill:none;stroke:rgb(31, 36, 51);stroke-width:2.4px;stroke-linecap:round\"><\/path><path d=\"M108 53 L119 57.5 L108 62 Z\" style=\"fill:rgb(142, 47, 42);stroke:rgb(31, 36, 51);stroke-width:1.6px;stroke-linejoin:round\"><\/path><circle cx=\"108\" cy=\"51\" r=\"2\" style=\"fill:rgb(184, 146, 79)\"><\/circle><\/g><\/g><g class=\"b-zzz\"><text x=\"88\" y=\"26\" style=\"fill:rgb(23, 35, 63);font-family:&quot;Cormorant Garamond&quot;, Georgia, &quot;Times New Roman&quot;, serif;font-size:15px;font-weight:700\">z<\/text><text x=\"96\" y=\"16\" style=\"fill:rgb(23, 35, 63);font-family:&quot;Cormorant Garamond&quot;, Georgia, &quot;Times New Roman&quot;, serif;font-size:15px;font-weight:700\">z<\/text><text x=\"104\" y=\"7\" style=\"fill:rgb(23, 35, 63);font-family:&quot;Cormorant Garamond&quot;, Georgia, &quot;Times New Roman&quot;, serif;font-size:15px;font-weight:700\">z<\/text><\/g><\/svg>"}, "svt": {"nom": "Mélano", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"126\" rx=\"30\" ry=\"4\" style=\"fill:color(srgb 0.0901961 0.156863 0.117647 / 0.15)\"><\/ellipse><g><g><path d=\"M47 84 q-13 2 -20 12 l-5 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M46 92 q-11 7 -14 18 l-3 7\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M50 100 q-6 9 -7 19 l-1 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M73 84 q13 2 20 12 l5 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M74 92 q11 7 14 18 l3 7\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path d=\"M70 100 q6 9 7 19 l1 6\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g><g><path d=\"M50 72 C34 62 10 58 6 68 C2 78 22 86 50 80 Z\" style=\"fill:rgba(214, 234, 240, 0.62);stroke:rgba(70, 96, 108, 0.7);stroke-width:1.3px;stroke-linejoin:round\"><\/path><path d=\"M48 75 C34 71 18 69 9 70 M44 78 C32 78 20 79 13 77\" style=\"fill:none;stroke:rgba(70, 96, 108, 0.45);stroke-linecap:round\"><\/path><\/g><g><path d=\"M70 72 C86 62 110 58 114 68 C118 78 98 86 70 80 Z\" style=\"fill:rgba(214, 234, 240, 0.62);stroke:rgba(70, 96, 108, 0.7);stroke-width:1.3px;stroke-linejoin:round\"><\/path><path d=\"M72 75 C86 71 102 69 111 70 M76 78 C88 78 100 79 107 77\" style=\"fill:none;stroke:rgba(70, 96, 108, 0.45);stroke-linecap:round\"><\/path><\/g><\/g><ellipse cx=\"60\" cy=\"102\" rx=\"16\" ry=\"18\" style=\"fill:rgb(226, 180, 110);stroke:rgb(74, 50, 24);stroke-width:2.2px\"><\/ellipse><path d=\"M45.5 98 q14.5 6 29 0\" style=\"fill:none;stroke:rgb(91, 58, 28);stroke-width:4.2px;stroke-linecap:round\"><\/path><path d=\"M46.5 107 q13.5 5.5 27 0\" style=\"fill:none;stroke:rgb(91, 58, 28);stroke-width:4.2px;stroke-linecap:round\"><\/path><path d=\"M50 115 q10 4 20 0\" style=\"fill:none;stroke:rgb(91, 58, 28);stroke-width:4.2px;stroke-linecap:round\"><\/path><ellipse cx=\"60\" cy=\"80\" rx=\"17\" ry=\"11\" style=\"fill:rgb(201, 142, 72);stroke:rgb(74, 50, 24);stroke-width:2.2px\"><\/ellipse><g><path d=\"M53 29 q-4 -11 -13 -15\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.2px;stroke-linecap:round\"><\/path><path d=\"M67 29 q4 -11 13 -15\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.2px;stroke-linecap:round\"><\/path><path d=\"M44 17 l-3 -4 M47 21 l-4 -2 M76 17 l3 -4 M73 21 l4 -2\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:1.4px;stroke-linecap:round\"><\/path><\/g><circle cx=\"60\" cy=\"51\" r=\"24\" style=\"fill:rgb(221, 167, 94);stroke:rgb(74, 50, 24);stroke-width:2.2px\"><\/circle><ellipse cx=\"44.5\" cy=\"48\" rx=\"11\" ry=\"13\" style=\"fill:rgb(198, 47, 40);stroke:rgb(110, 23, 18);stroke-width:1.6px\"><\/ellipse><ellipse cx=\"75.5\" cy=\"48\" rx=\"11\" ry=\"13\" style=\"fill:rgb(198, 47, 40);stroke:rgb(110, 23, 18);stroke-width:1.6px\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"46\" cy=\"50\" r=\"4.6\" style=\"fill:rgb(58, 15, 12)\"><\/circle><circle cx=\"74\" cy=\"50\" r=\"4.6\" style=\"fill:rgb(58, 15, 12)\"><\/circle><circle cx=\"47.8\" cy=\"47.6\" r=\"1.8\" style=\"fill:rgb(255, 244, 232)\"><\/circle><circle cx=\"75.8\" cy=\"47.6\" r=\"1.8\" style=\"fill:rgb(255, 244, 232)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M38 51 q6.5 -8 13 0 M69 51 q6.5 -8 13 0\" style=\"fill:none;stroke:rgb(58, 15, 12);stroke-width:3px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M38 48 q6.5 6 13 0 M69 48 q6.5 6 13 0\" style=\"fill:none;stroke:rgb(58, 15, 12);stroke-width:3px;stroke-linecap:round\"><\/path><ellipse cx=\"41\" cy=\"63\" rx=\"4.2\" ry=\"2.4\" style=\"fill:rgb(240, 138, 122);opacity:0.5\"><\/ellipse><ellipse cx=\"79\" cy=\"63\" rx=\"4.2\" ry=\"2.4\" style=\"fill:rgb(240, 138, 122);opacity:0.5\"><\/ellipse><path class=\"b-bouche b-sourire\" d=\"M54 63 q6 5 12 0\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M53 61.5 q7 10 14 0 z\" style=\"fill:rgb(122, 34, 48);stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M54 66 q6 -4 12 0\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M103 104 l10 13\" style=\"fill:none;stroke:rgb(107, 74, 42);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"97\" cy=\"96\" r=\"10\" style=\"fill:color(srgb 0.839216 0.917647 0.941176 / 0.55);stroke:rgb(107, 74, 42);stroke-width:2.6px\"><\/circle><path d=\"M92 91 q3 -3 7 -2\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:1.6px;stroke-linecap:round;opacity:0.85\"><\/path><path d=\"M75 96 q10 2 17 0\" style=\"fill:none;stroke:rgb(74, 50, 24);stroke-width:2.4px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"88\" y=\"26\" style=\"fill:rgb(94, 114, 99);font-family:&quot;PQ Caveat&quot;, &quot;Segoe Print&quot;, &quot;Bradley Hand&quot;, cursive;font-size:15px;font-weight:700\">z<\/text><text x=\"97\" y=\"16\" style=\"fill:rgb(94, 114, 99);font-family:&quot;PQ Caveat&quot;, &quot;Segoe Print&quot;, &quot;Bradley Hand&quot;, cursive;font-size:15px;font-weight:700\">z<\/text><text x=\"105\" y=\"8\" style=\"fill:rgb(94, 114, 99);font-family:&quot;PQ Caveat&quot;, &quot;Segoe Print&quot;, &quot;Bradley Hand&quot;, cursive;font-size:15px;font-weight:700\">z<\/text><\/g><\/svg>"}, "philo": {"nom": "Noctua", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"40\" ry=\"3.6\" style=\"fill:color(srgb 0.109804 0.141176 0.219608 / 0.16)\"><\/ellipse><g><path d=\"M20 113 h80 a3 3 0 0 1 3 3 v6 a3 3 0 0 1 -3 3 h-80 a3 3 0 0 1 -3 -3 v-6 a3 3 0 0 1 3 -3z\" style=\"fill:rgb(143, 58, 47);stroke:rgb(28, 36, 56);stroke-width:1.6px\"><\/path><path d=\"M24 116.5 h70 M24 121.5 h70\" style=\"fill:none;stroke:color(srgb 0.980392 0.968627 0.933333 / 0.7)\"><\/path><path d=\"M28 103 h64 a3 3 0 0 1 3 3 v4.5 a2.5 2.5 0 0 1 -2.5 2.5 h-64.5 a3 3 0 0 1 -3 -3 v-4 a3 3 0 0 1 3 -3z\" style=\"fill:rgb(47, 107, 99);stroke:rgb(28, 36, 56);stroke-width:1.6px\"><\/path><path d=\"M78 103 v14 l3 -3 l3 3 v-14\" style=\"fill:rgb(200, 129, 31);stroke:rgb(28, 36, 56);stroke-width:1.2px;stroke-linejoin:round\"><\/path><\/g><g><path d=\"M52 101 l8 8 l8 -8z\" style=\"fill:color(srgb 0.563725 0.376471 0.171569);stroke:rgb(28, 36, 56);stroke-width:1.6px;stroke-linejoin:round\"><\/path><path d=\"M60 22 C83 22 95 40 95 62 C95 86 82 104 60 104 C38 104 25 86 25 62 C25 40 37 22 60 22z\" style=\"fill:color(srgb 0.658039 0.44549 0.209412);stroke:rgb(28, 36, 56);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M60 70 C76 70 83 82 81 92 C78 100 70 103 60 103 C50 103 42 100 39 92 C37 82 44 70 60 70z\" style=\"fill:rgb(243, 231, 207)\"><\/path><path d=\"M50 80 q2 3 4 0 M60 78 q2 3 4 0 M66 86 q2 3 4 0 M53 89 q2 3 4 0 M60 95 q2 3 4 0 M45 89 q1.5 2.5 3 0 M71 94 q1.5 2.5 3 0\" style=\"fill:none;stroke:color(srgb 0.534314 0.359216 0.178235);stroke-width:1.6px;stroke-linecap:round\"><\/path><g><circle cx=\"43\" cy=\"42\" r=\"2\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"52\" cy=\"35\" r=\"1.8\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"68\" cy=\"35\" r=\"1.8\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"77\" cy=\"42\" r=\"2\" style=\"fill:rgb(246, 236, 216)\"><\/circle><circle cx=\"60\" cy=\"31\" r=\"1.6\" style=\"fill:rgb(246, 236, 216)\"><\/circle><\/g><g><path d=\"M30 58 C22 70 24 90 38 100 C40 88 39 72 34 60z\" style=\"fill:color(srgb 0.54902 0.367843 0.174902);stroke:rgb(28, 36, 56);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M29 74 l6 3 M29 82 l6 3 M32 90 l5 3\" style=\"fill:none;stroke:rgb(243, 231, 207);stroke-width:1.5px;stroke-linecap:round\"><\/path><\/g><g><path d=\"M90 58 C98 70 96 90 82 100 C80 88 81 72 86 60z\" style=\"fill:color(srgb 0.54902 0.367843 0.174902);stroke:rgb(28, 36, 56);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M91 74 l-6 3 M91 82 l-6 3 M88 90 l-5 3\" style=\"fill:none;stroke:rgb(243, 231, 207);stroke-width:1.5px;stroke-linecap:round\"><\/path><\/g><path d=\"M60 47 C66 41 82 41 86 53 C89 63 84 72 75 73 C69 74 63 71 60 68 C57 71 51 74 45 73 C36 72 31 63 34 53 C38 41 54 41 60 47z\" style=\"fill:rgb(246, 236, 216);stroke:color(srgb 0.490196 0.333333 0.188235 / 0.6);stroke-width:1.2px\"><\/path><g class=\"b-yeux\"><circle cx=\"47.5\" cy=\"58\" r=\"9.2\" style=\"fill:rgb(233, 181, 58);stroke:rgb(42, 33, 22);stroke-width:1.8px\"><\/circle><circle cx=\"72.5\" cy=\"58\" r=\"9.2\" style=\"fill:rgb(233, 181, 58);stroke:rgb(42, 33, 22);stroke-width:1.8px\"><\/circle><circle cx=\"48.5\" cy=\"58.5\" r=\"4.6\" style=\"fill:rgb(29, 24, 18)\"><\/circle><circle cx=\"73.5\" cy=\"58.5\" r=\"4.6\" style=\"fill:rgb(29, 24, 18)\"><\/circle><circle cx=\"50.5\" cy=\"56\" r=\"1.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"75.5\" cy=\"56\" r=\"1.6\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M39.5 60 q8 -10 16 0 M64.5 60 q8 -10 16 0\" style=\"fill:none;stroke:rgb(42, 33, 22);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M39.5 57 q8 7 16 0 M64.5 57 q8 7 16 0\" style=\"fill:none;stroke:rgb(42, 33, 22);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M37 47 q11 -5 21 4 M83 47 q-11 -5 -21 4\" style=\"fill:none;stroke:rgb(255, 250, 240);stroke-width:3.2px;stroke-linecap:round\"><\/path><path class=\"b-moue\" d=\"M37 51 q11 -9 21 -6 M83 51 q-11 -9 -21 -6\" style=\"fill:none;stroke:rgb(255, 250, 240);stroke-width:3.2px;stroke-linecap:round\"><\/path><path d=\"M56.5 64 q3.5 -2 7 0 l-3.5 8z\" style=\"fill:rgb(217, 164, 65);stroke:rgb(42, 33, 22);stroke-width:1.4px;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M57 68.5 q3 2.5 6 0 l-3 5.5z\" style=\"fill:rgb(107, 42, 34);stroke:rgb(42, 33, 22);stroke-width:1.2px;stroke-linejoin:round\"><\/path><path d=\"M47 102 v3 M50 102 v3.5 M53 102 v3 M67 102 v3 M70 102 v3.5 M73 102 v3\" style=\"stroke:rgb(28, 36, 56);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><g class=\"b-fete\"><path d=\"M36 30 q8 -14 24 -14 M84 30 q-8 -14 -24 -14\" style=\"fill:none;stroke:rgb(47, 107, 99);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M36 30 q-6 -5 -4 -12 q6 4 4 12z M41 22 q-4 -6 0 -12 q5 5 0 12z M48 17 q-2 -7 4 -11 q3 6 -4 11z M84 30 q6 -5 4 -12 q-6 4 -4 12z M79 22 q4 -6 0 -12 q-5 5 0 12z M72 17 q2 -7 -4 -11 q-3 6 4 11z\" style=\"fill:color(srgb 0.383333 0.556863 0.52451);stroke:rgb(47, 107, 99)\"><\/path><circle cx=\"60\" cy=\"15.5\" r=\"2.4\" style=\"fill:rgb(143, 58, 47)\"><\/circle><\/g><g class=\"b-zzz\"><text x=\"92\" y=\"30\" style=\"fill:rgb(55, 64, 90);font-family:Spectral, Georgia, serif;font-size:14px;font-weight:600;font-style:italic\">z<\/text><text x=\"100\" y=\"20\" style=\"fill:rgb(55, 64, 90);font-family:Spectral, Georgia, serif;font-size:14px;font-weight:600;font-style:italic\">z<\/text><text x=\"107\" y=\"11\" style=\"fill:rgb(55, 64, 90);font-family:Spectral, Georgia, serif;font-size:14px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-ecrit": {"nom": "Quarto", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"46\" ry=\"4\" style=\"fill:rgba(22, 35, 63, 0.14)\"><\/ellipse><path d=\"M6 104 L60 112 L114 104 L114 120 L60 126 L6 120 Z\" style=\"fill:rgb(22, 35, 63);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M10 98 Q34 92 60 102 L60 118 Q34 110 10 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M110 98 Q86 92 60 102 L60 118 Q86 110 110 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M17 101 Q34 97 52 103 M17 106 Q34 102 52 108 M68 103 Q86 97 103 101 M68 108 Q86 102 103 106\" style=\"fill:none;stroke:rgb(196, 160, 82);stroke-width:1.6px;stroke-linecap:round;opacity:0.75\"><\/path><path d=\"M63 116 L63 131 L66.5 127.5 L70 131 L70 115 Z\" style=\"fill:rgb(142, 36, 54)\"><\/path><g><circle cx=\"58\" cy=\"98\" r=\"11\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"51\" cy=\"86\" r=\"12.5\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"54\" cy=\"72\" r=\"14\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><path d=\"M49 95 q9 5 18 0 M41 83 q10 6 21 0 M43 68 q11 6 23 0\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><circle cx=\"67\" cy=\"50\" r=\"22\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><ellipse cx=\"52\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><ellipse cx=\"84\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"60\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"61.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"78.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M54.5 53 q5.5 -6.5 11 0 M71.5 53 q5.5 -6.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M54.5 51 q5.5 4.5 11 0 M71.5 51 q5.5 4.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><g><circle cx=\"60\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><path d=\"M68.2 50 q0.3 -2 0.6 0 M51.8 50 L46 47.5 M85.2 50 L88.5 47\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><path class=\"b-bouche b-sourire\" d=\"M63 62 q5 4.5 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M62 60.5 q6 10 12 0 z\" style=\"fill:rgb(142, 36, 54);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M63 65 q5 -4 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M86 46 C90 30 100 16 114 6 C111 20 104 34 90 47 Z\" style=\"fill:rgb(251, 246, 232);stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M84 50 L108 13\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M94 34 l5 -1 M98 28 l5 -1.5 M102 22 l4.5 -1.5\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"32\" y=\"36\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"23\" y=\"25\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"14\" y=\"14\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-bricklane": {"nom": "Quarto", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"46\" ry=\"4\" style=\"fill:rgba(22, 35, 63, 0.14)\"><\/ellipse><path d=\"M6 104 L60 112 L114 104 L114 120 L60 126 L6 120 Z\" style=\"fill:rgb(22, 35, 63);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M10 98 Q34 92 60 102 L60 118 Q34 110 10 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M110 98 Q86 92 60 102 L60 118 Q86 110 110 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M17 101 Q34 97 52 103 M17 106 Q34 102 52 108 M68 103 Q86 97 103 101 M68 108 Q86 102 103 106\" style=\"fill:none;stroke:rgb(196, 160, 82);stroke-width:1.6px;stroke-linecap:round;opacity:0.75\"><\/path><path d=\"M63 116 L63 131 L66.5 127.5 L70 131 L70 115 Z\" style=\"fill:rgb(142, 36, 54)\"><\/path><g><circle cx=\"58\" cy=\"98\" r=\"11\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"51\" cy=\"86\" r=\"12.5\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"54\" cy=\"72\" r=\"14\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><path d=\"M49 95 q9 5 18 0 M41 83 q10 6 21 0 M43 68 q11 6 23 0\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><circle cx=\"67\" cy=\"50\" r=\"22\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><ellipse cx=\"52\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><ellipse cx=\"84\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"60\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"61.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"78.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M54.5 53 q5.5 -6.5 11 0 M71.5 53 q5.5 -6.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M54.5 51 q5.5 4.5 11 0 M71.5 51 q5.5 4.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><g><circle cx=\"60\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><path d=\"M68.2 50 q0.3 -2 0.6 0 M51.8 50 L46 47.5 M85.2 50 L88.5 47\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><path class=\"b-bouche b-sourire\" d=\"M63 62 q5 4.5 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M62 60.5 q6 10 12 0 z\" style=\"fill:rgb(142, 36, 54);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M63 65 q5 -4 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M86 46 C90 30 100 16 114 6 C111 20 104 34 90 47 Z\" style=\"fill:rgb(251, 246, 232);stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M84 50 L108 13\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M94 34 l5 -1 M98 28 l5 -1.5 M102 22 l4.5 -1.5\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"32\" y=\"36\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"23\" y=\"25\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"14\" y=\"14\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-lughnasa": {"nom": "Quarto", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"46\" ry=\"4\" style=\"fill:rgba(22, 35, 63, 0.14)\"><\/ellipse><path d=\"M6 104 L60 112 L114 104 L114 120 L60 126 L6 120 Z\" style=\"fill:rgb(22, 35, 63);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M10 98 Q34 92 60 102 L60 118 Q34 110 10 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M110 98 Q86 92 60 102 L60 118 Q86 110 110 115 Z\" style=\"fill:rgb(255, 254, 250);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M17 101 Q34 97 52 103 M17 106 Q34 102 52 108 M68 103 Q86 97 103 101 M68 108 Q86 102 103 106\" style=\"fill:none;stroke:rgb(196, 160, 82);stroke-width:1.6px;stroke-linecap:round;opacity:0.75\"><\/path><path d=\"M63 116 L63 131 L66.5 127.5 L70 131 L70 115 Z\" style=\"fill:rgb(142, 36, 54)\"><\/path><g><circle cx=\"58\" cy=\"98\" r=\"11\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"51\" cy=\"86\" r=\"12.5\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><circle cx=\"54\" cy=\"72\" r=\"14\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><path d=\"M49 95 q9 5 18 0 M41 83 q10 6 21 0 M43 68 q11 6 23 0\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><circle cx=\"67\" cy=\"50\" r=\"22\" style=\"fill:rgb(230, 203, 139);stroke:rgb(22, 35, 63);stroke-width:2.4px\"><\/circle><ellipse cx=\"52\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><ellipse cx=\"84\" cy=\"61\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(142, 36, 54);opacity:0.25\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"60\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"3.6\" style=\"fill:rgb(22, 35, 63)\"><\/circle><circle cx=\"61.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"78.3\" cy=\"49.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M54.5 53 q5.5 -6.5 11 0 M71.5 53 q5.5 -6.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M54.5 51 q5.5 4.5 11 0 M71.5 51 q5.5 4.5 11 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.6px;stroke-linecap:round\"><\/path><g><circle cx=\"60\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><circle cx=\"77\" cy=\"51\" r=\"8.2\" style=\"fill:rgba(255, 255, 255, 0.35);stroke:rgb(22, 35, 63);stroke-width:2.2px\"><\/circle><path d=\"M68.2 50 q0.3 -2 0.6 0 M51.8 50 L46 47.5 M85.2 50 L88.5 47\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.2px;stroke-linecap:round\"><\/path><\/g><path class=\"b-bouche b-sourire\" d=\"M63 62 q5 4.5 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M62 60.5 q6 10 12 0 z\" style=\"fill:rgb(142, 36, 54);stroke:rgb(22, 35, 63);stroke-width:2px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M63 65 q5 -4 10 0\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M86 46 C90 30 100 16 114 6 C111 20 104 34 90 47 Z\" style=\"fill:rgb(251, 246, 232);stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M84 50 L108 13\" style=\"fill:none;stroke:rgb(22, 35, 63);stroke-width:1.8px;stroke-linecap:round\"><\/path><path d=\"M94 34 l5 -1 M98 28 l5 -1.5 M102 22 l4.5 -1.5\" style=\"fill:none;stroke:rgb(169, 135, 63);stroke-width:1.3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"32\" y=\"36\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"23\" y=\"25\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"14\" y=\"14\" style=\"fill:rgb(122, 91, 28);font-family:&quot;EB Garamond&quot;, &quot;Palatino Linotype&quot;, Palatino, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-oral": {"nom": "Écho", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse class=\"b-ombre\" cx=\"60\" cy=\"127\" rx=\"30\" ry=\"3.5\" style=\"fill:color(srgb 0.870588 0.827451 0.788235 / 0.18)\"><\/ellipse><g><circle cx=\"60\" cy=\"52\" r=\"52\" style=\"fill:rgb(213, 100, 42);opacity:0.07\"><\/circle><circle cx=\"60\" cy=\"52\" r=\"40\" style=\"fill:rgb(213, 100, 42);opacity:0.09\"><\/circle><\/g><g class=\"b-fete\" style=\"fill:none;stroke:rgb(240, 184, 119);stroke-width:2.6px;stroke-linecap:round\"><path d=\"M20 38 q-9 15 0 30\"><\/path><path d=\"M11 31 q-14 22 0 44\"><\/path><path d=\"M100 38 q9 15 0 30\"><\/path><path d=\"M109 31 q14 22 0 44\"><\/path><path d=\"M100 12 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z\" style=\"fill:rgb(201, 162, 74);stroke:none\"><\/path><\/g><g><path d=\"M38 124 q0 -6 8 -6 h28 q8 0 8 6z\" style=\"fill:rgb(154, 143, 132)\"><\/path><rect x=\"57\" y=\"96\" width=\"6\" height=\"23\" rx=\"2\" style=\"fill:rgb(154, 143, 132)\"><\/rect><path d=\"M27 50 v20 q0 27 33 27 q33 0 33 -27 v-20\" style=\"fill:none;stroke:rgb(154, 143, 132);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"27\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><circle cx=\"93\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><rect x=\"52\" y=\"84\" width=\"16\" height=\"9\" rx=\"2\" style=\"fill:color(srgb 0.497255 0.461176 0.425098)\"><\/rect><path d=\"M32 38 A28 28 0 0 1 88 38 V77 Q88 86 79 86 H41 Q32 86 32 77 Z\" style=\"fill:rgb(222, 211, 201);stroke:color(srgb 0.0705882 0.0627451 0.054902 / 0.7);stroke-width:1.6px\"><\/path><path d=\"M40 18 h40 M35 25 h50 M33 32 h54\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;opacity:0.32\"><\/path><rect x=\"32\" y=\"67\" width=\"56\" height=\"8\" style=\"fill:rgb(213, 100, 42)\"><\/rect><path d=\"M38 30 q2 -12 12 -16\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.55\"><\/path><ellipse cx=\"42\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><ellipse cx=\"78\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><g class=\"b-yeux\"><ellipse cx=\"49\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><ellipse cx=\"71\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><circle cx=\"50.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M44 48 q5 -8 10 0M66 48 q5 -8 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M44 46 q5 5 10 0M66 46 q5 5 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M54 57 q6 6 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M53 55 q7 12 14 0z\" style=\"fill:rgb(143, 51, 36);stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M54 60 q6 -5 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"24\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"102\" y=\"14\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"109\" y=\"6\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-oral-1984": {"nom": "Écho", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse class=\"b-ombre\" cx=\"60\" cy=\"127\" rx=\"30\" ry=\"3.5\" style=\"fill:color(srgb 0.870588 0.827451 0.788235 / 0.18)\"><\/ellipse><g><circle cx=\"60\" cy=\"52\" r=\"52\" style=\"fill:rgb(213, 100, 42);opacity:0.07\"><\/circle><circle cx=\"60\" cy=\"52\" r=\"40\" style=\"fill:rgb(213, 100, 42);opacity:0.09\"><\/circle><\/g><g class=\"b-fete\" style=\"fill:none;stroke:rgb(240, 184, 119);stroke-width:2.6px;stroke-linecap:round\"><path d=\"M20 38 q-9 15 0 30\"><\/path><path d=\"M11 31 q-14 22 0 44\"><\/path><path d=\"M100 38 q9 15 0 30\"><\/path><path d=\"M109 31 q14 22 0 44\"><\/path><path d=\"M100 12 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z\" style=\"fill:rgb(201, 162, 74);stroke:none\"><\/path><\/g><g><path d=\"M38 124 q0 -6 8 -6 h28 q8 0 8 6z\" style=\"fill:rgb(154, 143, 132)\"><\/path><rect x=\"57\" y=\"96\" width=\"6\" height=\"23\" rx=\"2\" style=\"fill:rgb(154, 143, 132)\"><\/rect><path d=\"M27 50 v20 q0 27 33 27 q33 0 33 -27 v-20\" style=\"fill:none;stroke:rgb(154, 143, 132);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"27\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><circle cx=\"93\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><rect x=\"52\" y=\"84\" width=\"16\" height=\"9\" rx=\"2\" style=\"fill:color(srgb 0.497255 0.461176 0.425098)\"><\/rect><path d=\"M32 38 A28 28 0 0 1 88 38 V77 Q88 86 79 86 H41 Q32 86 32 77 Z\" style=\"fill:rgb(222, 211, 201);stroke:color(srgb 0.0705882 0.0627451 0.054902 / 0.7);stroke-width:1.6px\"><\/path><path d=\"M40 18 h40 M35 25 h50 M33 32 h54\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;opacity:0.32\"><\/path><rect x=\"32\" y=\"67\" width=\"56\" height=\"8\" style=\"fill:rgb(213, 100, 42)\"><\/rect><path d=\"M38 30 q2 -12 12 -16\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.55\"><\/path><ellipse cx=\"42\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><ellipse cx=\"78\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><g class=\"b-yeux\"><ellipse cx=\"49\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><ellipse cx=\"71\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><circle cx=\"50.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M44 48 q5 -8 10 0M66 48 q5 -8 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M44 46 q5 5 10 0M66 46 q5 5 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M54 57 q6 6 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M53 55 q7 12 14 0z\" style=\"fill:rgb(143, 51, 36);stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M54 60 q6 -5 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"24\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"102\" y=\"14\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"109\" y=\"6\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "acl-oral-butler": {"nom": "Écho", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse class=\"b-ombre\" cx=\"60\" cy=\"127\" rx=\"30\" ry=\"3.5\" style=\"fill:color(srgb 0.870588 0.827451 0.788235 / 0.18)\"><\/ellipse><g><circle cx=\"60\" cy=\"52\" r=\"52\" style=\"fill:rgb(213, 100, 42);opacity:0.07\"><\/circle><circle cx=\"60\" cy=\"52\" r=\"40\" style=\"fill:rgb(213, 100, 42);opacity:0.09\"><\/circle><\/g><g class=\"b-fete\" style=\"fill:none;stroke:rgb(240, 184, 119);stroke-width:2.6px;stroke-linecap:round\"><path d=\"M20 38 q-9 15 0 30\"><\/path><path d=\"M11 31 q-14 22 0 44\"><\/path><path d=\"M100 38 q9 15 0 30\"><\/path><path d=\"M109 31 q14 22 0 44\"><\/path><path d=\"M100 12 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z\" style=\"fill:rgb(201, 162, 74);stroke:none\"><\/path><\/g><g><path d=\"M38 124 q0 -6 8 -6 h28 q8 0 8 6z\" style=\"fill:rgb(154, 143, 132)\"><\/path><rect x=\"57\" y=\"96\" width=\"6\" height=\"23\" rx=\"2\" style=\"fill:rgb(154, 143, 132)\"><\/rect><path d=\"M27 50 v20 q0 27 33 27 q33 0 33 -27 v-20\" style=\"fill:none;stroke:rgb(154, 143, 132);stroke-width:4.5px;stroke-linecap:round\"><\/path><circle cx=\"27\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><circle cx=\"93\" cy=\"50\" r=\"4.5\" style=\"fill:rgb(18, 16, 14);stroke:rgb(154, 143, 132);stroke-width:2.4px\"><\/circle><rect x=\"52\" y=\"84\" width=\"16\" height=\"9\" rx=\"2\" style=\"fill:color(srgb 0.497255 0.461176 0.425098)\"><\/rect><path d=\"M32 38 A28 28 0 0 1 88 38 V77 Q88 86 79 86 H41 Q32 86 32 77 Z\" style=\"fill:rgb(222, 211, 201);stroke:color(srgb 0.0705882 0.0627451 0.054902 / 0.7);stroke-width:1.6px\"><\/path><path d=\"M40 18 h40 M35 25 h50 M33 32 h54\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;opacity:0.32\"><\/path><rect x=\"32\" y=\"67\" width=\"56\" height=\"8\" style=\"fill:rgb(213, 100, 42)\"><\/rect><path d=\"M38 30 q2 -12 12 -16\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.55\"><\/path><ellipse cx=\"42\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><ellipse cx=\"78\" cy=\"56\" rx=\"4.5\" ry=\"2.6\" style=\"fill:rgb(213, 100, 42);opacity:0.42\"><\/ellipse><g class=\"b-yeux\"><ellipse cx=\"49\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><ellipse cx=\"71\" cy=\"46\" rx=\"4.4\" ry=\"5.4\" style=\"fill:rgb(18, 16, 14)\"><\/ellipse><circle cx=\"50.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"72.6\" cy=\"44\" r=\"1.5\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M44 48 q5 -8 10 0M66 48 q5 -8 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M44 46 q5 5 10 0M66 46 q5 5 10 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.8px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M54 57 q6 6 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M53 55 q7 12 14 0z\" style=\"fill:rgb(143, 51, 36);stroke:rgb(18, 16, 14);stroke-width:2px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M54 60 q6 -5 12 0\" style=\"fill:none;stroke:rgb(18, 16, 14);stroke-width:2.6px;stroke-linecap:round;stroke-linejoin:round\"><\/path><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"24\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"102\" y=\"14\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"109\" y=\"6\" style=\"fill:rgb(240, 184, 119);font-family:&quot;Cormorant Garamond&quot;, Georgia, serif;font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "maths": {"nom": "Radian", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"34\" ry=\"4\" style=\"fill:color(srgb 0.105882 0.164706 0.368627 / 0.15)\"><\/ellipse><g><path d=\"M45 109 v11 M75 109 v11\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:3.4px;stroke-linecap:round\"><\/path><ellipse cx=\"41.5\" cy=\"121.5\" rx=\"7\" ry=\"3.4\" style=\"fill:rgb(26, 50, 133)\"><\/ellipse><ellipse cx=\"78.5\" cy=\"121.5\" rx=\"7\" ry=\"3.4\" style=\"fill:rgb(26, 50, 133)\"><\/ellipse><path d=\"M10 95 q-7 5 -5 15\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:3.4px;stroke-linecap:round\"><\/path><path d=\"M110 95 q7 5 5 15\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:3.4px;stroke-linecap:round;display:none\"><\/path><path d=\"M8 100 A52 52 0 0 1 112 100 Z\" style=\"fill:color(srgb 0.879216 0.890039 0.925255);stroke:rgb(26, 50, 133);stroke-width:2.4px;stroke-linejoin:round\"><\/path><path d=\"M18.5 100 A41.5 41.5 0 0 1 101.5 100\" style=\"fill:none;stroke:color(srgb 0.137255 0.262745 0.658824 / 0.45);stroke-width:1.2px\"><\/path><path d=\"M111.2 91.0 L107.3 91.7 M108.9 82.2 L105.1 83.6 M99.8 66.6 L96.8 69.1 M93.4 60.2 L90.9 63.2 M77.8 51.1 L76.4 54.9 M69.0 48.8 L68.3 52.7 M51.0 48.8 L51.7 52.7 M42.2 51.1 L43.6 54.9 M26.6 60.2 L29.1 63.2 M20.2 66.6 L23.2 69.1 M11.1 82.2 L14.9 83.6 M8.8 91.0 L12.7 91.7\" style=\"fill:none;stroke:rgb(35, 67, 168);stroke-width:1.5px;stroke-linecap:round\"><\/path><path d=\"M105.0 74.0 L98.5 77.8 M86.0 55.0 L82.2 61.5 M60.0 48.0 L60.0 55.5 M34.0 55.0 L37.8 61.5 M15.0 74.0 L21.5 77.8\" style=\"fill:none;stroke:rgb(35, 67, 168);stroke-width:2.1px;stroke-linecap:round\"><\/path><rect x=\"5\" y=\"99\" width=\"110\" height=\"10\" rx=\"2.5\" style=\"fill:color(srgb 0.775686 0.80251 0.888078);stroke:rgb(26, 50, 133);stroke-width:2.4px\"><\/rect><path d=\"M15 99 v3.5 M25 99 v3.5 M35 99 v3.5 M45 99 v3.5 M75 99 v3.5 M85 99 v3.5 M95 99 v3.5 M105 99 v3.5\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:1.3px\"><\/path><path d=\"M60 99 v5\" style=\"fill:none;stroke:rgb(194, 55, 43);stroke-width:1.6px;stroke-linecap:round\"><\/path><ellipse cx=\"46\" cy=\"74.0\" rx=\"7.5\" ry=\"8.5\" style=\"fill:rgb(255, 253, 247);stroke:rgb(26, 50, 133);stroke-width:1.6px\"><\/ellipse><ellipse cx=\"74\" cy=\"74.0\" rx=\"7.5\" ry=\"8.5\" style=\"fill:rgb(255, 253, 247);stroke:rgb(26, 50, 133);stroke-width:1.6px\"><\/ellipse><g class=\"b-yeux\"><circle cx=\"47.2\" cy=\"75.5\" r=\"3.8\" style=\"fill:rgb(26, 50, 133)\"><\/circle><circle cx=\"75.2\" cy=\"75.5\" r=\"3.8\" style=\"fill:rgb(26, 50, 133)\"><\/circle><circle cx=\"48.6\" cy=\"73.8\" r=\"1.3\" style=\"fill:rgb(255, 253, 247)\"><\/circle><circle cx=\"76.6\" cy=\"73.8\" r=\"1.3\" style=\"fill:rgb(255, 253, 247)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M40 76 q6 -8 12 0 M68 76 q6 -8 12 0\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M40 74 q6 6 12 0 M68 74 q6 6 12 0\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:2.6px;stroke-linecap:round\"><\/path><ellipse cx=\"36.5\" cy=\"86.0\" rx=\"4.2\" ry=\"2.4\" style=\"fill:rgb(194, 55, 43);opacity:0.28\"><\/ellipse><ellipse cx=\"83.5\" cy=\"86.0\" rx=\"4.2\" ry=\"2.4\" style=\"fill:rgb(194, 55, 43);opacity:0.28\"><\/ellipse><path class=\"b-bouche b-sourire\" d=\"M53.5 84.5 q6.5 5.5 13 0\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-ouverte\" d=\"M52.5 84 q7.5 9.5 15 0 z\" style=\"fill:rgb(194, 55, 43);stroke:rgb(26, 50, 133);stroke-width:2px;stroke-linecap:round\"><\/path><path class=\"b-bouche b-moue\" d=\"M54 89 q6 -4.5 12 0\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M110 94 q9 -4 9 -15\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:3.4px;stroke-linecap:round\"><\/path><g><path d=\"M104.5 44 l7 -2.2 l8.6 29 l-7 2.2 z\" style=\"fill:rgb(194, 55, 43);stroke:rgb(26, 50, 133);stroke-width:1.2px;stroke-linejoin:round\"><\/path><path d=\"M113.1 73 l7 -2.2 l-1.6 7.4 z\" style=\"fill:rgb(26, 50, 133)\"><\/path><path d=\"M106.2 49.6 l7 -2.2\" style=\"stroke:rgb(255, 253, 247);stroke-width:1.6px\"><\/path><\/g><path d=\"M10 94 q-8 -5 -7 -16\" style=\"fill:none;stroke:rgb(26, 50, 133);stroke-width:3.4px;stroke-linecap:round\"><\/path><rect x=\"-1.5\" y=\"68\" width=\"9\" height=\"9\" rx=\"1\" style=\"fill:rgb(26, 50, 133)\"><\/rect><\/g><\/g><g class=\"b-zzz\"><text x=\"88\" y=\"38\" style=\"fill:rgb(35, 67, 168);font-family:&quot;Iowan Old Style&quot;, &quot;Palatino Linotype&quot;, Palatino, &quot;Book Antiqua&quot;, &quot;URW Palladio L&quot;, Georgia, serif;font-size:13px;font-weight:900;font-style:italic\">z<\/text><text x=\"97\" y=\"28\" style=\"fill:rgb(35, 67, 168);font-family:&quot;Iowan Old Style&quot;, &quot;Palatino Linotype&quot;, Palatino, &quot;Book Antiqua&quot;, &quot;URW Palladio L&quot;, Georgia, serif;font-size:13px;font-weight:900;font-style:italic\">z<\/text><text x=\"105\" y=\"19\" style=\"fill:rgb(35, 67, 168);font-family:&quot;Iowan Old Style&quot;, &quot;Palatino Linotype&quot;, Palatino, &quot;Book Antiqua&quot;, &quot;URW Palladio L&quot;, Georgia, serif;font-size:13px;font-weight:900;font-style:italic\">z<\/text><\/g><\/svg>"}, "ses": {"nom": "Ceteris", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"34\" ry=\"3.5\" style=\"fill:color(srgb 0.0784314 0.137255 0.168627 / 0.16)\"><\/ellipse><g class=\"b-corps\"><path d=\"M50 112 L47 123 M70 112 L73 123\" style=\"fill:none;stroke:rgb(20, 35, 43);stroke-width:3.2px;stroke-linecap:round\"><\/path><ellipse cx=\"44.5\" cy=\"124.5\" rx=\"6\" ry=\"3.2\" style=\"fill:rgb(20, 35, 43)\"><\/ellipse><ellipse cx=\"75.5\" cy=\"124.5\" rx=\"6\" ry=\"3.2\" style=\"fill:rgb(20, 35, 43)\"><\/ellipse><path d=\"M18 76 C12 80 9 85 8 90\" style=\"fill:none;stroke:rgb(20, 35, 43);stroke-width:3.2px;stroke-linecap:round\"><\/path><path d=\"M102 80 C108 84 111 88 112 93\" style=\"fill:none;stroke:rgb(20, 35, 43);stroke-width:3.2px;stroke-linecap:round\"><\/path><circle cx=\"8\" cy=\"91\" r=\"3.8\" style=\"fill:rgb(20, 35, 43)\"><\/circle><circle cx=\"112\" cy=\"94\" r=\"3.8\" style=\"fill:rgb(20, 35, 43)\"><\/circle><path d=\"M53.9 115.6 A44 44 0 0 1 60 28 L60 45 A27 27 0 0 0 56.2 98.7 Z\" style=\"fill:rgb(11, 85, 99);stroke:rgb(20, 35, 43);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M103 62.9 A44 44 0 0 1 53.9 115.6 L56.2 98.7 A27 27 0 0 0 86.4 66.4 Z\" style=\"fill:rgb(217, 154, 30);stroke:rgb(20, 35, 43);stroke-width:2px;stroke-linejoin:round\"><\/path><g><path d=\"M63.2 24.2 A44 44 0 0 1 106.2 59 L89.6 62.6 A27 27 0 0 0 63.2 41.2 Z\" style=\"fill:rgb(229, 83, 63);stroke:rgb(20, 35, 43);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M70 31 A36 36 0 0 1 92 44\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.35\"><\/path><\/g><path d=\"M28 54 A36 36 0 0 1 40 40\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-linecap:round;opacity:0.35\"><\/path><circle cx=\"60\" cy=\"72\" r=\"25.5\" style=\"fill:rgb(255, 253, 248);stroke:rgb(20, 35, 43);stroke-width:2px\"><\/circle><g class=\"b-yeux\"><ellipse cx=\"51\" cy=\"68\" rx=\"3.6\" ry=\"4.3\" style=\"fill:rgb(20, 35, 43)\"><\/ellipse><ellipse cx=\"69\" cy=\"68\" rx=\"3.6\" ry=\"4.3\" style=\"fill:rgb(20, 35, 43)\"><\/ellipse><circle cx=\"52.3\" cy=\"66.4\" r=\"1.3\" style=\"fill:rgb(255, 253, 248)\"><\/circle><circle cx=\"70.3\" cy=\"66.4\" r=\"1.3\" style=\"fill:rgb(255, 253, 248)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M46 69 q5 -6 10 0M64 69 q5 -6 10 0\" style=\"fill:none;stroke:rgb(20, 35, 43);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M46 68 q5 4 10 0M64 68 q5 4 10 0\" style=\"fill:none;stroke:rgb(20, 35, 43);stroke-width:2.4px;stroke-linecap:round\"><\/path><ellipse cx=\"44.5\" cy=\"77\" rx=\"3.6\" ry=\"2.2\" style=\"fill:rgb(229, 83, 63);opacity:0.45\"><\/ellipse><ellipse cx=\"75.5\" cy=\"77\" rx=\"3.6\" ry=\"2.2\" style=\"fill:rgb(229, 83, 63);opacity:0.45\"><\/ellipse><path class=\"b-sourire\" d=\"M53 78 q7 6 14 0\" style=\"fill:none;stroke:rgb(20, 35, 43);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-ouverte\" d=\"M52 77 q8 11 16 0 z\" style=\"fill:rgb(185, 56, 31);stroke:rgb(20, 35, 43);stroke-width:2px;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M54 82 q6 -4 12 0\" style=\"fill:none;stroke:rgb(20, 35, 43);stroke-width:2.4px;stroke-linecap:round\"><\/path><g class=\"b-fete\"><path d=\"M36 34 L58 4 L84 34 Z\" style=\"fill:rgb(255, 253, 248);stroke:rgb(20, 35, 43);stroke-width:1.8px;stroke-linejoin:round\"><\/path><path d=\"M50 22 h14 M47 26 h22 M44 30 h10 M58 30 h14\" style=\"stroke:rgb(86, 99, 107);stroke-width:1.4px;stroke-linecap:round;opacity:0.8\"><\/path><rect x=\"33\" y=\"31\" width=\"54\" height=\"7\" rx=\"1\" style=\"fill:rgb(255, 253, 248);stroke:rgb(20, 35, 43);stroke-width:1.8px;stroke-linejoin:round\"><\/rect><path d=\"M52 12 h8\" style=\"stroke:rgb(229, 83, 63);stroke-width:3px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"22\" style=\"fill:rgb(86, 99, 107);font-family:system-ui, sans-serif;font-size:13px;font-weight:900\">z<\/text><text x=\"102\" y=\"13\" style=\"fill:rgb(86, 99, 107);font-family:system-ui, sans-serif;font-size:13px;font-weight:900\">z<\/text><text x=\"109\" y=\"5\" style=\"fill:rgb(86, 99, 107);font-family:system-ui, sans-serif;font-size:13px;font-weight:900\">z<\/text><\/g><\/svg>"}, "hggsp": {"nom": "Dring", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"126\" rx=\"40\" ry=\"4\" style=\"fill:color(srgb 0.109804 0.109804 0.117647 / 0.18)\"><\/ellipse><g><path d=\"M104 96 q9 1 8 8 q-1 6 -7 5 q-5 -1 -2 -5 q4 -4 8 1 q3 5 -1 9 q-4 3 -6 -1 q-1 -4 4 -4 q6 1 6 8 q0 6 -6 9\" style=\"fill:none;stroke:rgb(179, 36, 27);stroke-width:2.6px;stroke-linecap:round\"><\/path><rect x=\"24\" y=\"115\" width=\"14\" height=\"6\" rx=\"2.5\" style=\"fill:rgb(28, 28, 30)\"><\/rect><rect x=\"82\" y=\"115\" width=\"14\" height=\"6\" rx=\"2.5\" style=\"fill:rgb(28, 28, 30)\"><\/rect><path d=\"M32 50 H88 Q97 50 99 59 L109 108 Q111 118 101 118 H19 Q9 118 11 108 L21 59 Q23 50 32 50 Z\" style=\"fill:rgb(198, 45, 34);stroke:rgb(28, 28, 30);stroke-width:2.2px;stroke-linejoin:round\"><\/path><path d=\"M27 60 L22 86\" style=\"fill:none;stroke:rgb(255, 255, 255);stroke-width:3px;stroke-opacity:0.38;stroke-linecap:round\"><\/path><path d=\"M36 50 V40 M84 50 V40\" style=\"fill:none;stroke:rgb(28, 28, 30);stroke-width:3px;stroke-linecap:round\"><\/path><g style=\"fill:rgb(166, 31, 23);stroke:rgb(28, 28, 30);stroke-width:2.2px;stroke-linejoin:round\"><path d=\"M12 38 Q11 24 26 24 H94 Q109 24 108 38 Q107 46 97 46 Q90 46 88 39 L86 34 H34 L32 39 Q30 46 23 46 Q13 46 12 38 Z\"><\/path><\/g><g class=\"b-yeux\"><ellipse cx=\"47\" cy=\"68\" rx=\"6.4\" ry=\"7.4\" style=\"fill:rgb(255, 253, 247);stroke:rgb(28, 28, 30);stroke-width:1.8px\"><\/ellipse><ellipse cx=\"73\" cy=\"68\" rx=\"6.4\" ry=\"7.4\" style=\"fill:rgb(255, 253, 247);stroke:rgb(28, 28, 30);stroke-width:1.8px\"><\/ellipse><circle cx=\"48\" cy=\"69.5\" r=\"3.6\" style=\"fill:rgb(28, 28, 30)\"><\/circle><circle cx=\"74\" cy=\"69.5\" r=\"3.6\" style=\"fill:rgb(28, 28, 30)\"><\/circle><circle cx=\"49.4\" cy=\"67.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"75.4\" cy=\"67.6\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M40.5 70 q6.5 -8 13 0M66.5 70 q6.5 -8 13 0\" style=\"fill:none;stroke:rgb(28, 28, 30);stroke-width:2.6px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M40.5 68 q6.5 6 13 0M66.5 68 q6.5 6 13 0\" style=\"fill:none;stroke:rgb(28, 28, 30);stroke-width:2.6px;stroke-linecap:round\"><\/path><ellipse cx=\"35.5\" cy=\"78\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(255, 154, 140);opacity:0.55\"><\/ellipse><ellipse cx=\"84.5\" cy=\"78\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(255, 154, 140);opacity:0.55\"><\/ellipse><path class=\"b-sourire\" d=\"M54 79 q6 5 12 0\" style=\"fill:none;stroke:rgb(42, 13, 10);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-ouverte\" d=\"M53 78 q7 10 14 0z\" style=\"fill:rgb(74, 14, 10);stroke:rgb(42, 13, 10);stroke-width:2px\"><\/path><path class=\"b-moue\" d=\"M54.5 82.5 q5.5 -4 11 0\" style=\"fill:none;stroke:rgb(42, 13, 10);stroke-width:2.4px;stroke-linecap:round\"><\/path><circle cx=\"60\" cy=\"102\" r=\"12.5\" style=\"fill:rgb(248, 243, 230);stroke:rgb(28, 28, 30);stroke-width:2px\"><\/circle><circle cx=\"52.5\" cy=\"104.7\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"52.3\" cy=\"99.8\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"55.1\" cy=\"95.7\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"59.7\" cy=\"94.0\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"64.5\" cy=\"95.4\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"67.5\" cy=\"99.3\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"67.7\" cy=\"104.2\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"64.9\" cy=\"108.3\" r=\"1.9\" style=\"fill:rgb(28, 28, 30);opacity:0.78\"><\/circle><circle cx=\"60\" cy=\"102\" r=\"3.6\" style=\"fill:rgb(179, 36, 27);stroke:rgb(28, 28, 30)\"><\/circle><g class=\"b-fete\"><path d=\"M7 22 q-4 7 0 14 M2 17 q-7 12 0 24\" style=\"fill:none;stroke:rgb(179, 36, 27);stroke-width:2.6px;stroke-linecap:round\"><\/path><path d=\"M113 22 q4 7 0 14 M118 17 q7 12 0 24\" style=\"fill:none;stroke:rgb(179, 36, 27);stroke-width:2.6px;stroke-linecap:round\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"92\" y=\"17\" style=\"fill:rgb(91, 84, 70);font-family:ui-monospace, &quot;SF Mono&quot;, &quot;Cascadia Mono&quot;, &quot;Roboto Mono&quot;, Menlo, Consolas, &quot;Liberation Mono&quot;, monospace;font-size:14px;font-weight:700\">z<\/text><text x=\"100\" y=\"9\" style=\"fill:rgb(91, 84, 70);font-family:ui-monospace, &quot;SF Mono&quot;, &quot;Cascadia Mono&quot;, &quot;Roboto Mono&quot;, Menlo, Consolas, &quot;Liberation Mono&quot;, monospace;font-size:14px;font-weight:700\">z<\/text><text x=\"108\" y=\"2\" style=\"fill:rgb(91, 84, 70);font-family:ui-monospace, &quot;SF Mono&quot;, &quot;Cascadia Mono&quot;, &quot;Roboto Mono&quot;, Menlo, Consolas, &quot;Liberation Mono&quot;, monospace;font-size:14px;font-weight:700\">z<\/text><\/g><\/svg>"}, "hlp": {"nom": "Lumignon", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"127\" rx=\"40\" ry=\"3.6\" style=\"fill:color(srgb 0.168627 0.109804 0.0666667 / 0.16)\"><\/ellipse><g class=\"b-fete\"><path d=\"M38.3 33.4 L33.3 34.2 M39.5 25.3 L30.8 23.3 M42.0 17.4 L37.9 14.5 M48.6 12.4 L43.7 4.8 M55.8 8.4 L54.8 3.5 M64.0 9.4 L65.7 0.6 M72.0 11.5 L74.7 7.4 M77.2 18.0 L84.6 12.8 M81.4 25.1 L86.3 23.9 M80.7 33.3 L89.6 34.7\" style=\"fill:none;stroke:rgb(122, 85, 22);stroke-width:2.2px;stroke-linecap:round\"><\/path><path d=\"M24 22 l1.6 4 l4 1.6 l-4 1.6 l-1.6 4 l-1.6 -4 l-4 -1.6 l4 -1.6z M96 18 l1.3 3.2 l3.2 1.3 l-3.2 1.3 l-1.3 3.2 l-1.3 -3.2 l-3.2 -1.3 l3.2 -1.3z\" style=\"fill:rgb(156, 42, 27)\"><\/path><\/g><g><path d=\"M100 115 c11 -2 14 10 3 12\" style=\"fill:none;stroke:rgb(138, 100, 32);stroke-width:4px;stroke-linecap:round\"><\/path><path d=\"M17 115 v3.5 a43 7.5 0 0 0 86 0 v-3.5z\" style=\"fill:rgb(167, 122, 38);stroke:rgb(91, 63, 16);stroke-width:1.6px;stroke-linejoin:round\"><\/path><ellipse cx=\"60\" cy=\"115\" rx=\"43\" ry=\"7.5\" style=\"fill:rgb(214, 169, 67);stroke:rgb(91, 63, 16);stroke-width:1.6px\"><\/ellipse><path d=\"M35 108 h50 l-3 9 q-22 4 -44 0z\" style=\"fill:rgb(201, 150, 54);stroke:rgb(91, 63, 16);stroke-width:1.6px;stroke-linejoin:round\"><\/path><path d=\"M30 114 q8 3 18 3.4\" style=\"fill:none;stroke:rgb(244, 220, 149);stroke-width:1.8px;stroke-linecap:round\"><\/path><\/g><g><path d=\"M38 108 V58 q0 -8 9 -8 h26 q9 0 9 8 V108 z\" style=\"fill:rgb(245, 232, 200);stroke:rgb(58, 38, 22);stroke-width:2px;stroke-linejoin:round\"><\/path><path d=\"M74 56 q4 1 4 6 V106 h4 V58 q0 -6 -8 -8z\" style=\"fill:rgb(228, 207, 159)\"><\/path><ellipse cx=\"60\" cy=\"53\" rx=\"20\" ry=\"4\" style=\"fill:rgb(251, 242, 218);stroke:rgb(58, 38, 22);stroke-width:1.4px\"><\/ellipse><path d=\"M41 55 q-2 12 3 16 q4 2 4 -4 q0 -6 2 -11z M72 56 q2 8 -1 11 q-3 2 -3 -3 v-7z\" style=\"fill:rgb(251, 242, 218);stroke:rgb(58, 38, 22);stroke-width:1.4px;stroke-linejoin:round\"><\/path><path d=\"M60 50 q-1 -4 0 -7\" style=\"fill:none;stroke:rgb(42, 26, 14);stroke-width:2.2px;stroke-linecap:round\"><\/path><ellipse cx=\"45.5\" cy=\"88\" rx=\"4.4\" ry=\"2.6\" style=\"fill:rgb(200, 85, 63);opacity:0.32\"><\/ellipse><ellipse cx=\"74.5\" cy=\"88\" rx=\"4.4\" ry=\"2.6\" style=\"fill:rgb(200, 85, 63);opacity:0.32\"><\/ellipse><g class=\"b-yeux\"><ellipse cx=\"51\" cy=\"79\" rx=\"3.3\" ry=\"4.4\" style=\"fill:rgb(42, 26, 14)\"><\/ellipse><ellipse cx=\"69\" cy=\"79\" rx=\"3.3\" ry=\"4.4\" style=\"fill:rgb(42, 26, 14)\"><\/ellipse><circle cx=\"52.2\" cy=\"77.4\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><circle cx=\"70.2\" cy=\"77.4\" r=\"1.2\" style=\"fill:rgb(255, 255, 255)\"><\/circle><\/g><path class=\"b-yeux-joie\" d=\"M46.5 80.5 q4.5 -6 9 0 M64.5 80.5 q4.5 -6 9 0\" style=\"fill:none;stroke:rgb(42, 26, 14);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-yeux-dort\" d=\"M46.5 78.5 q4.5 4.5 9 0 M64.5 78.5 q4.5 4.5 9 0\" style=\"fill:none;stroke:rgb(42, 26, 14);stroke-width:2.4px;stroke-linecap:round\"><\/path><path class=\"b-moue\" d=\"M46 71 q5 -3 9 1 M74 71 q-5 -3 -9 1\" style=\"fill:none;stroke:rgb(42, 26, 14);stroke-width:1.8px;stroke-linecap:round\"><\/path><path class=\"b-sourire\" d=\"M55 88 q5 5 10 0\" style=\"fill:none;stroke:rgb(42, 26, 14);stroke-width:2.2px;stroke-linecap:round\"><\/path><path class=\"b-ouverte\" d=\"M54 87 q6 10 12 0z\" style=\"fill:rgb(140, 42, 28);stroke:rgb(42, 26, 14);stroke-width:1.6px;stroke-linejoin:round\"><\/path><path class=\"b-moue\" d=\"M55 92 q5 -4.5 10 0\" style=\"fill:none;stroke:rgb(42, 26, 14);stroke-width:2.2px;stroke-linecap:round\"><\/path><path d=\"M38 93 q-8 1 -10 -6 M82 93 q8 1 10 -6\" style=\"fill:none;stroke:rgb(58, 38, 22);stroke-width:2.6px;stroke-linecap:round\"><\/path><\/g><g><circle cx=\"60\" cy=\"31\" r=\"17\" style=\"fill:rgb(255, 197, 97);opacity:0.22\"><\/circle><g><path d=\"M60 9 C67 20 72 28 70.5 35.5 C69 42 65 45.5 60 45.5 C55 45.5 51 42 49.5 35.5 C48 28 53.5 20 60 9z\" style=\"fill:rgb(240, 162, 46);stroke:rgb(163, 82, 15);stroke-width:1.2px;stroke-linejoin:round\"><\/path><path d=\"M60 23 C63.5 29 65 34 63.6 38.5 C62.6 41.6 61.4 43 60 43 C58.6 43 57.4 41.6 56.4 38.5 C55 34 56.5 29 60 23z\" style=\"fill:rgb(255, 240, 184)\"><\/path><\/g><\/g><g class=\"b-zzz\"><text x=\"84\" y=\"40\" style=\"fill:rgb(106, 84, 64);font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"93\" y=\"29\" style=\"fill:rgb(106, 84, 64);font-size:15px;font-weight:600;font-style:italic\">z<\/text><text x=\"101\" y=\"18\" style=\"fill:rgb(106, 84, 64);font-size:15px;font-weight:600;font-style:italic\">z<\/text><\/g><\/svg>"}, "nsi": {"nom": "Tilde", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse cx=\"60\" cy=\"126\" rx=\"36\" ry=\"4\" style=\"fill:color(srgb 0.113725 0.137255 0.27451 / 0.16)\"><\/ellipse><g class=\"b-corps\"><rect x=\"33\" y=\"106\" width=\"17\" height=\"14\" rx=\"6\" style=\"fill:rgb(29, 35, 70)\"><\/rect><rect x=\"70\" y=\"106\" width=\"17\" height=\"14\" rx=\"6\" style=\"fill:rgb(29, 35, 70)\"><\/rect><path d=\"M17 80 C8 84 7 92 10 99\" style=\"fill:none;stroke:rgb(29, 35, 70);stroke-width:4px;stroke-linecap:round\"><\/path><path d=\"M103 80 C112 76 114 68 111 60\" style=\"fill:none;stroke:rgb(29, 35, 70);stroke-width:4px;stroke-linecap:round\"><\/path><path d=\"M60 31 V20\" style=\"fill:none;stroke:rgb(29, 35, 70);stroke-width:4px;stroke-linecap:round\"><\/path><path d=\"M46 15 C49 8 55 8 58 13 C61 18 67 18 74 11\" style=\"fill:none;stroke:rgb(23, 115, 63);stroke-width:5px;stroke-linecap:round;stroke-linejoin:round\"><\/path><rect x=\"15\" y=\"30\" width=\"90\" height=\"80\" rx=\"14\" style=\"fill:rgb(255, 254, 248);stroke:rgb(29, 35, 70);stroke-width:3px\"><\/rect><path d=\"M29 31.5 H91 A12.5 12.5 0 0 1 103.5 44 V47 H16.5 V44 A12.5 12.5 0 0 1 29 31.5 Z\" style=\"fill:color(srgb 0.859451 0.873098 0.916078)\"><\/path><circle cx=\"27\" cy=\"39.5\" r=\"2.8\" style=\"fill:rgb(229, 103, 92);stroke:color(srgb 0.113725 0.137255 0.27451 / 0.35);stroke-width:0.8px\"><\/circle><circle cx=\"35\" cy=\"39.5\" r=\"2.8\" style=\"fill:rgb(232, 176, 74);stroke:color(srgb 0.113725 0.137255 0.27451 / 0.35);stroke-width:0.8px\"><\/circle><circle cx=\"43\" cy=\"39.5\" r=\"2.8\" style=\"fill:rgb(93, 190, 106);stroke:color(srgb 0.113725 0.137255 0.27451 / 0.35);stroke-width:0.8px\"><\/circle><rect x=\"23\" y=\"52\" width=\"74\" height=\"51\" rx=\"7\" style=\"fill:rgb(12, 21, 24);stroke:color(srgb 0.113725 0.137255 0.27451 / 0.55);stroke-width:1.6px\"><\/rect><path d=\"M28.5 57.5 l3.5 2.6 -3.5 2.6 M34 63 h4\" style=\"fill:none;stroke:rgb(79, 224, 140);stroke-width:1.6px;stroke-linecap:round;stroke-linejoin:round;opacity:0.65\"><\/path><g class=\"b-yeux\"><rect x=\"41\" y=\"66\" width=\"9\" height=\"13\" rx=\"2\" style=\"fill:rgb(79, 224, 140)\"><\/rect><rect x=\"70\" y=\"66\" width=\"9\" height=\"13\" rx=\"2\" style=\"fill:rgb(79, 224, 140)\"><\/rect><rect x=\"43\" y=\"68\" width=\"2.6\" height=\"3.4\" rx=\"1\" style=\"fill:rgb(233, 255, 242);opacity:0.9\"><\/rect><rect x=\"72\" y=\"68\" width=\"2.6\" height=\"3.4\" rx=\"1\" style=\"fill:rgb(233, 255, 242);opacity:0.9\"><\/rect><\/g><path class=\"b-yeux-joie\" d=\"M40 76 l5.5 -6.5 5.5 6.5 M69 76 l5.5 -6.5 5.5 6.5\" style=\"fill:none;stroke:rgb(79, 224, 140);stroke-width:3px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-yeux-dort\" d=\"M40 73 h11 M69 73 h11\" style=\"fill:none;stroke:rgb(79, 224, 140);stroke-width:3px;stroke-linecap:round;stroke-linejoin:round\"><\/path><ellipse cx=\"34\" cy=\"88\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(255, 143, 163);opacity:0.38\"><\/ellipse><ellipse cx=\"86\" cy=\"88\" rx=\"4.6\" ry=\"2.6\" style=\"fill:rgb(255, 143, 163);opacity:0.38\"><\/ellipse><path class=\"b-sourire\" d=\"M51 87 q9 7 18 0\" style=\"fill:none;stroke:rgb(79, 224, 140);stroke-width:3px;stroke-linecap:round;stroke-linejoin:round\"><\/path><path class=\"b-ouverte\" d=\"M50 85 h20 v2.5 a10 10 0 0 1 -20 0 z\" style=\"fill:rgb(79, 224, 140);stroke-width:2.2px\"><\/path><path class=\"b-moue\" d=\"M51 93 q9 -6.5 18 0\" style=\"fill:none;stroke:rgb(79, 224, 140);stroke-width:3px;stroke-linecap:round;stroke-linejoin:round\"><\/path><g class=\"b-fete\"><path d=\"M83 30 v-5 q9 5 18 0 v5 q-9 5 -18 0 z\" style=\"fill:color(srgb 0.273255 0.291843 0.400157)\"><\/path><path d=\"M73 19 L92 11 L111 19 L92 27 Z\" style=\"fill:rgb(29, 35, 70);stroke:rgb(29, 35, 70);stroke-width:1.5px;stroke-linejoin:round\"><\/path><path d=\"M92 19 L107 22 V31\" style=\"fill:none;stroke:rgb(232, 176, 74);stroke-width:1.8px;stroke-linecap:round\"><\/path><circle cx=\"107\" cy=\"32.5\" r=\"2.4\" style=\"fill:rgb(232, 176, 74)\"><\/circle><\/g><\/g><g class=\"b-zzz\"><text x=\"94\" y=\"20\" style=\"fill:rgb(99, 103, 123);font-family:ui-monospace, &quot;Cascadia Code&quot;, &quot;JetBrains Mono&quot;, &quot;SF Mono&quot;, &quot;Fira Code&quot;, Menlo, Consolas, &quot;DejaVu Sans Mono&quot;, &quot;Liberation Mono&quot;, monospace;font-size:13px;font-weight:700\">z<\/text><text x=\"102\" y=\"11\" style=\"fill:rgb(99, 103, 123);font-family:ui-monospace, &quot;Cascadia Code&quot;, &quot;JetBrains Mono&quot;, &quot;SF Mono&quot;, &quot;Fira Code&quot;, Menlo, Consolas, &quot;DejaVu Sans Mono&quot;, &quot;Liberation Mono&quot;, monospace;font-size:13px;font-weight:700\">z<\/text><text x=\"110\" y=\"4\" style=\"fill:rgb(99, 103, 123);font-family:ui-monospace, &quot;Cascadia Code&quot;, &quot;JetBrains Mono&quot;, &quot;SF Mono&quot;, &quot;Fira Code&quot;, Menlo, Consolas, &quot;DejaVu Sans Mono&quot;, &quot;Liberation Mono&quot;, monospace;font-size:13px;font-weight:700\">z<\/text><\/g><\/svg>"}};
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
  var apresEnregistrer = null;   /* appli à part : rappel quotidien (IndexedDB, pastille de l'icône) */
  function enregistrer() {
    elaguer();
    try { localStorage.setItem(CLE, JSON.stringify(etat)); stockageOk = true; } catch (x) { stockageOk = false; }
    if (window.Compte) Compte.modifie(CLE);   /* synchronisation en ligne si un compte est connecté (commun/compte) */
    if (apresEnregistrer) try { apresEnregistrer(); } catch (x) {}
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
        DATA[src.site] = filtrerReserve(D); styleSite(D);
        if (--reste === 0 && !rate) { preparer(); fin(); }
      };
      s.onerror = erreur;
      document.head.appendChild(s);
    });
    function erreur() { if (rate) return; rate = true; (ko || erreurChargement)(); }
  }
  /* sans l'espace réservé : les cartes « rs » (analyse rédigée) disparaissent, le détail des cartes « xrs » aussi */
  function reserveOuverte() { try { return !!window.RESERVE || localStorage.getItem("hub-reserve") === "1"; } catch (e) { return !!window.RESERVE; } }
  function filtrerReserve(D) {
    if (reserveOuverte() || D.filtre) return D;
    D.unites = D.unites.filter(function (u) {
      u.paquets = u.paquets.filter(function (p) {
        p.cartes = p.cartes.filter(function (k) { if (k.xrs) { delete k.x; delete k.xfr; } return !k.rs; });
        return p.cartes.length > 0;
      });
      return u.paquets.length > 0;
    });
    D.filtre = true;
    return D;
  }
  function erreurChargement() { ecran.innerHTML = '<div class="vide"><p>Les cartes n\'ont pas pu être chargées. Vérifie la connexion</p><button class="btn" data-a="fermer">' + (APPLI ? "Revenir" : "Fermer") + '</button></div>'; }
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

  /* Carte « difficile » : déjà ratée au moins 2 fois et pas encore surmontée, c'est-à-dire avec plus d'échecs que
     de réussites, ou encore dans les petites boîtes (1 ou 2). Elle cesse de l'être quand elle remonte en boîte 3
     avec au moins autant de réussites que d'échecs. Se lit sur l'état seul (s = etat.cartes[id]), sans les cartes. */
  function difficile(s) { return !!s && (s.ko || 0) >= 2 && ((s.ko || 0) > (s.ok || 0) || (s.b || 0) <= 2); }
  /* fragilité : plus elle est haute, plus la carte passe tôt (échecs, petite boîte) */
  function fragilite(s) { return !s ? 0 : (s.ko || 0) * 2 - (s.ok || 0) + (7 - Math.max(1, s.b || 1)) * 1.2 + (difficile(s) ? 20 : 0); }
  function cartesDifficiles(liste) {
    return (liste || CARTES).filter(function (k) { return difficile(etat.cartes[k.id]); })
      .sort(function (a, b) { return fragilite(etat.cartes[b.id]) - fragilite(etat.cartes[a.id]); });
  }
  /* Journal du jour, pour le bilan de la semaine de l'appli : etat.stats[jour][site] = { n: réponses, b: bonnes
     réponses, v: cartes nouvelles, a: cartes devenues acquises (passées en boîte 4) }. Des objets à champs
     numériques : la synchronisation les fusionne en maximum par champ, comme temps et derniers. 60 jours gardés. */
  var JOURNAL_JOURS = 60;
  function journal(site, champ) {
    var d = aujourdhui(), st = etat.stats = etat.stats || {}, j = st[d] = st[d] || {}, x = j[site] = j[site] || {};
    x[champ] = (x[champ] || 0) + 1;
  }
  function elaguer() {
    var st = etat.stats, lim = aujourdhui() - JOURNAL_JOURS;
    if (st) for (var d in st) if (+d < lim) delete st[d];
  }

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
    voile.addEventListener("click", volets, true);
    voile.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); retour(); } });
  }
  function styleSite(D) {   /* règles CSS du site utiles au rendu de ses cartes (fractions de PC…), une fois par site */
    if (D.css && !D.__style) {
      var s = document.createElement("style"); s.className = "site"; s.textContent = D.css; racine.insertBefore(s, voile); D.__style = true;
    }
  }
  function annonce(t) { var a = voile.querySelector(".annonce"); a.textContent = ""; setTimeout(function () { a.textContent = t; }, 30); }

  /* ---------- passage d'un écran à l'autre ----------
     sortie(sens) : juste avant que l'écran soit remplacé, une copie de l'écran qui s'en va est posée par-dessus et
     s'efface en glissant (« avant » vers la gauche, « retour » vers la droite, « fondu » sur place) ; l'écran suivant
     arrive en cascade (classe « arrive »). Sous mouvement réduit ou en mode léger, jamais de coupure : la copie
     s'efface sur place (opacité seule) par-dessus l'écran suivant, sans cascade. */
  function calmeMv() { return reduit || document.documentElement.classList.contains("leger"); }
  function mouvementOk() { return !calmeMv() && !document.hidden && !!voile && voile.classList.contains("on"); }
  /* mode calme : un fondu d'opacité (WAAPI, que la règle du mode léger ne touche pas) */
  function fonduCalme(el, de, a, ms, fin) {
    var x = null;
    if (el && el.animate && calmeMv() && !document.hidden) try { x = el.animate([{ opacity: de }, { opacity: a }], { duration: ms || 180, easing: "ease-out", fill: fin ? "forwards" : "none" }); } catch (e) { x = null; }
    if (fin) { if (!x) fin(); else { var f = false, g = function () { if (f) return; f = true; fin(); try { x.cancel(); } catch (e) {} }; x.onfinish = x.oncancel = g; setTimeout(g, (ms || 180) + 300); } }
    return x;
  }
  var derniereSortie = 0;
  function sortie(sens) {
    var doux = calmeMv();
    if (document.hidden || !voile || !voile.classList.contains("on")) return;
    if (!ecran.firstElementChild || !ecran.animate || Date.now() - derniereSortie < 120) return;
    var r = ecran.getBoundingClientRect();
    if (!r.width || !r.height) return;
    derniereSortie = Date.now();
    var c = ecran.cloneNode(true), y = ecran.scrollTop, nav = ecran.querySelector(".ap-nav"), bas = nav ? Math.max(0, r.bottom - nav.getBoundingClientRect().top) : 0;
    [].forEach.call(c.querySelectorAll(".ap-nav"), function (n) { n.remove(); });   /* la barre d'onglets de l'appli reste en place */
    [].forEach.call(c.querySelectorAll("[id]"), function (n) { n.removeAttribute("id"); });
    c.className = "ecran pc-fantome"; c.removeAttribute("tabindex"); c.setAttribute("aria-hidden", "true"); c.inert = true;
    c.style.cssText = "position:absolute;margin:0;box-sizing:border-box;left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px;overflow:hidden;pointer-events:none;z-index:1";
    if (bas) c.style.clipPath = "inset(0 0 " + bas + "px 0)";   /* la barre d'onglets du bas reste nette */
    voile.appendChild(c);
    c.scrollTop = y;
    var dx = doux || sens === "fondu" ? 0 : sens === "retour" ? 26 : -26;
    var a = c.animate([{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateX(" + dx + "px)" }], { duration: doux ? 220 : 200, easing: doux ? "ease-out" : "cubic-bezier(.4,0,1,1)", fill: "forwards" });
    function ote() { c.remove(); }
    a.onfinish = a.oncancel = ote;
    setTimeout(ote, 800);
    if (doux) return;   /* mode calme : pas de cascade, l'écran suivant est déjà là sous la copie qui s'efface */
    ecran.classList.remove("arrive", "arrive-r"); void ecran.offsetWidth;
    ecran.classList.add(sens === "retour" ? "arrive-r" : "arrive");
    clearTimeout(sortie.t);
    sortie.t = setTimeout(function () {   /* fin de l'arrivée : les blocs arrivés ne rejouent pas leur propre animation */
      [].forEach.call(ecran.children, function (n) { if (!/\b(pied|ap-nav|ap-go|ap-cale)\b/.test(n.className)) n.style.animation = "none"; });
      ecran.classList.remove("arrive", "arrive-r");
    }, 700);
  }
  /* un chapitre du parcours se déplie ou se replie en glissant */
  function plier(sec, o) {
    if (!mouvementOk() || !sec.animate) { sec.classList.toggle("ouverte", o); fonduCalme(sec, .3, 1, 180); return; }
    if (sec._pl) sec._pl.cancel();
    var h0 = sec.offsetHeight, h1, cs = getComputedStyle(sec), t = sec.firstElementChild;
    if (o) { sec.classList.add("ouverte"); h1 = sec.offsetHeight; }
    else h1 = t.offsetHeight + (parseFloat(cs.borderTopWidth) || 0) + (parseFloat(cs.borderBottomWidth) || 0) + (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.paddingBottom) || 0);   /* repliée seulement à la fin du glissé */
    var a = sec.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(420, 180 + Math.abs(h1 - h0) * .3), easing: "cubic-bezier(.2,.8,.2,1)" });
    sec._pl = a;
    a.onfinish = function () { sec._pl = null; if (!o) sec.classList.remove("ouverte"); };
    a.oncancel = function () { sec._pl = null; };
  }
  /* les volets (En français, Le détail, Comment ça marche) s'ouvrent et se referment en douceur */
  function volets(e) {
    if (document.hidden) return;
    var s = e.target.closest ? e.target.closest("summary") : null;
    if (!s || e.target.closest("a, button, input")) return;
    var d = s.parentElement;
    if (!d || d.tagName !== "DETAILS" || !d.animate) return;
    if (!mouvementOk()) {   /* mode calme : le volet s'ouvre ou se ferme en fondu */
      if (!calmeMv()) return;
      e.preventDefault();
      d.open = !d.open;
      fonduCalme(d, .3, 1, 180);
      return;
    }
    e.preventDefault();
    if (d._mv) d._mv.cancel();
    var ouvrir = !d.open, h0 = d.offsetHeight;
    if (ouvrir) d.open = true;
    var cs = getComputedStyle(d), hs = s.offsetHeight + (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.paddingBottom) || 0) + (parseFloat(cs.borderTopWidth) || 0) + (parseFloat(cs.borderBottomWidth) || 0);
    var h1 = ouvrir ? d.offsetHeight : hs, ov = d.style.overflow;
    d.style.overflow = "clip";
    var a = d.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(400, 180 + Math.abs(h1 - h0) * .3), easing: "cubic-bezier(.2,.8,.2,1)" });
    d._mv = a;
    a.onfinish = function () { d._mv = null; d.style.overflow = ov; if (!ouvrir) d.open = false; };
    a.oncancel = function () { d._mv = null; d.style.overflow = ov; };
  }

  function ouvrir(uniteId) {
    construire();
    etat = lire();
    if (!APPLI) etat.sites[SITE] = { nom: NOM, url: location.pathname };
    if (ouvert) return;
    ouvert = true;
    dernierFocus = document.activeElement;
    document.documentElement.style.overflow = "hidden";
    voile.classList.remove("sort");
    voile.classList.add("on");
    if (APPLI) { voile.classList.add("page"); return APPLI_DEBUT(); }   /* appli : page pleine, jamais fermée */
    if (!calmeMv()) { voile.classList.remove("entre"); void voile.offsetWidth; voile.classList.add("entre"); }
    else fonduCalme(voile, 0, 1, 200);
    history.pushState({ parCoeur: 1 }, "");
    ecran.innerHTML = '<div class="vide">' + bristol("", 90, "flotte") + '<p>Chargement des cartes…</p></div>';
    charger(function () {
      uniteChoisie = null;
      UNITES.forEach(function (u) { if (u.id === uniteId) uniteChoisie = u; });
      if (uniteId) deplies[uniteId] = true;
      sortie("fondu");
      accueil();
    });
  }
  function fermer(parHistorique) {
    if (!ouvert || APPLI) return;
    if (S) S = null;
    ouvert = false;
    if (mouvementOk() && voile.animate) {   /* le calque s'efface avant de disparaître */
      voile.classList.add("sort");
      setTimeout(function () { if (!ouvert) voile.classList.remove("on", "seance", "sort"); }, 220);
    } else if (calmeMv() && voile.animate && !document.hidden) {   /* mode calme : en fondu */
      voile.style.pointerEvents = "none";
      fonduCalme(voile, 1, 0, 180, function () { voile.style.pointerEvents = ""; if (!ouvert) voile.classList.remove("on", "seance"); });
    } else voile.classList.remove("on", "seance");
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
      sortie("retour");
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
    var salut = (h >= 5 && h < 18 ? "Bonjour" : "Bonsoir") + (pr ? " " + pr : "") + ".";
    if (!vues(CARTES).length) return salut + " " + pluriel(CARTES.length, "carte") + " à découvrir";
    if (nd) return salut + " " + pluriel(nd, "carte à revoir", "cartes à revoir") + " aujourd'hui";
    if (pro) return salut + " Rien à revoir pour l'instant";
    return "Toutes les cartes de ce site sont vues";
  }
  function accueil() {
    S = null;
    voile.classList.remove("seance");
    ecran.style.paddingBottom = ""; if (obsPied) obsPied.disconnect();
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
    if (nv >= 4) h += '<button class="btn grand" data-a="libre">' + IC.de + '<span>Entraînement libre <small>boîtes inchangées</small></span></button>';
    var ndif = cartesDifficiles().length;
    if (ndif >= 3) h += '<button class="btn grand" data-a="difficiles">' + IC.cible + '<span>Mes cartes difficiles <small>' + pluriel(ndif, "carte ratée plusieurs fois", "cartes ratées plusieurs fois") + (ndif > LIBRE_N ? ' · ' + LIBRE_N + ' par séance' : '') + '</small></span></button>';
    h += '</div>';
    if (ailH) h += '<div class="ailleurs"><b>À revoir dans tes autres matières</b>' + ailH + '</div>';
    h += '<div class="stats"><div><b>' + nv + '</b><span>vues sur ' + CARTES.length + '</span></div><div><b>' + na + '</b><span>acquises</span></div><div><b>' + nd + '</b><span>à revoir</span></div></div>';
    h += '<h2 class="sec">Le parcours</h2>';
    var D = dues();
    UNITES.forEach(function (u) { h += uniteHTML(u, D, pro); });
    h += '<h2 class="sec">Profil</h2><div class="profil">' +
      '<div class="p-niv">' + bristol("joie", 64) + '<div><b>Niveau ' + n + ' · ' + esc(titre(n)) + '</b><div class="jauge"><i style="width:' + Math.round((etat.xp - bas) / (haut - bas) * 100) + '%"></i></div><small>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP · série de ' + pluriel(serie(), "semaine") + '</small></div></div>' +
      '<label class="ligne"><input type="checkbox" data-a="son"' + (etat.son !== false ? ' checked' : '') + '> Sons et vibrations</label>' +
      (window.Compte ? '<div class="compte-pq"></div>' : '') +
      '<details><summary>Comment ça marche</summary><p>Un paquet = quelques cartes nouvelles : tu les découvres, tu les reconnais parmi d\'autres, puis tu les retrouves de tête. Ensuite chaque carte revient le lendemain, puis à 3, 7, 14, 30 et 60 jours si tu la sais ; une carte ratée revient le lendemain. Elle est acquise à partir de la boîte 4. Pas de séance obligatoire</p>' +
      '<p>Progression commune à tous les sites de révision : un seul niveau, une seule série. Sur un autre appareil : connexion Google (carte « Compte »), ou fichier enregistré ici puis rouvert là-bas</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="exporter">Enregistrer ma progression</button><label class="btn petit">Reprendre une progression<input type="file" accept=".json,application/json" data-a="importer" hidden></label></div></details>' +
      (stockageOk ? '' : '<p class="alerte">Ce navigateur refuse l\'enregistrement : ta progression sera perdue en fermant la page</p>') + '</div>';
    ecran.innerHTML = h;
    ecran.scrollTop = 0;
    if (window.Compte) Compte.carte(ecran.querySelector(".compte-pq"));
    var f = ecran.querySelector(".actions .btn"); if (f) f.focus({ preventScroll: true });
    var cb = ecran.querySelector("[data-a=son]"); if (cb) cb.onchange = function () { etat.son = cb.checked; enregistrer(); };
    var fi = ecran.querySelector("[data-a=importer]"); if (fi) fi.onchange = function () { importer(fi.files[0]); };
  }
  /* un chapitre (une unité) du parcours : en-tête qui se déplie, boutons du chapitre, paquets */
  function uniteHTML(u, D, pro) {
    var t = cartesU(u), v = vues(t).length, a = acquises(t).length, ouv = deplies[u.id] !== undefined ? deplies[u.id] : (pro && pro.u === u);
    return '<section class="unite' + (ouv ? ' ouverte' : '') + '" id="u-' + esc(u.id) + '"><button class="u-tete" data-a="deplier" data-u="' + u.n + '" aria-expanded="' + !!ouv + '">' +
      '<span class="u-t"><b>' + esc(u.court) + '</b><small>' + v + ' / ' + t.length + ' vues · ' + a + ' acquises</small></span>' +
      '<span class="u-jauge" aria-hidden="true"><i style="width:' + Math.round(v / t.length * 100) + '%"></i><i class="a" style="width:' + Math.round(a / t.length * 100) + '%"></i></span>' + IC.chevron + '</button>' +
      actionsU(u, t, D) +
      '<ol class="noeuds">' + u.paquets.map(function (p, i) {
        var fait = paquetFait(p), acq = fait && acquises(p.cartes).length === p.cartes.length, prochain = p === pro;
        return '<li style="--dx:' + [0, 44, 66, 44, 0, -44, -66, -44][i % 8] + 'px"><button class="noeud' + (fait ? ' fait' : '') + (acq ? ' acq' : '') + (prochain ? ' prochain' : '') + '" data-a="paquet" data-u="' + u.n + '" data-p="' + i + '" aria-label="' + esc(p.titre) + (fait ? ' (vu)' : '') + '">' +
          (acq ? IC.etoile : fait ? IC.coche : '<span>' + (i + 1) + '</span>') + '</button><span class="n-t">' + esc(p.titre) + ' <small>' + pluriel(p.cartes.length, "carte") + '</small></span></li>';
      }).join("") + '</ol></section>';
  }
  /* boutons d'un chapitre déplié : réviser ses cartes dues, s'entraîner sur ses cartes vues, ses cartes difficiles */
  function actionsU(u, t, D) {
    var nd = D.filter(function (k) { return k.u === u; }).length, nv = vues(t).length, ndif = cartesDifficiles(t).length, h = "";
    if (APPLI && premierNonFait(u)) h += '<button class="btn petit' + (nd ? '' : ' acc') + '" data-a="u-apprendre" data-u="' + u.n + '">' + IC.plus + '<span>Apprendre</span></button>';
    if (nd) h += '<button class="btn petit acc" data-a="u-reviser" data-u="' + u.n + '">' + IC.boucle + '<span>Réviser · ' + Math.min(nd, PAQUET_REV) + '</span></button>';
    if (nv >= 4) h += '<button class="btn petit" data-a="u-libre" data-u="' + u.n + '">' + IC.de + '<span>S\'entraîner</span></button>';
    if (ndif >= 3) h += '<button class="btn petit" data-a="u-difficiles" data-u="' + u.n + '">' + IC.cible + '<span>Difficiles · ' + Math.min(ndif, LIBRE_N) + '</span></button>';
    return h ? '<div class="u-act" role="group" aria-label="' + esc(u.court) + '">' + h + '</div>' : '';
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
      } catch (x) { alert("Ce fichier n'est pas une progression « Par cœur »"); }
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
    if (a === "difficiles") return demarrer("difficiles");
    if (a === "exporter") return exporter();
    if (a === "u-reviser" || a === "u-libre" || a === "u-difficiles")
      return demarrer({ "u-reviser": "revision", "u-libre": "libre", "u-difficiles": "difficiles" }[a], null, null, UNITES[+b.getAttribute("data-u")]);
    if (a === "u-apprendre") { var uu = UNITES[+b.getAttribute("data-u")], pp = premierNonFait(uu); return pp && demarrer("apprendre", pp, null, uu); }
    if (a === "apprendre" || a === "paquet") {
      var p = UNITES[+b.getAttribute("data-u")].paquets[+b.getAttribute("data-p")];
      return demarrer(paquetFait(p) ? "repasse" : "apprendre", p, null, APPLI ? p.u : null);
    }
    if (a === "deplier") {
      var u = UNITES[+b.getAttribute("data-u")], sec = b.parentNode, o = !sec.classList.contains("ouverte");
      deplies[u.id] = o; plier(sec, o); b.setAttribute("aria-expanded", o);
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
  /* ============================================================
     RÉPONSE TAPÉE : pour les cartes dont la réponse est courte et précise (une date, un nom, un terme).
     Règle, tirée des groupes g que posent les extracteurs (outils/par-coeur/sites/*.py) :
     - sens direct (q → r) : g date (DNL : la date d'un événement), auteur (philo : l'auteur d'une idée, d'un
       concept), qui (ACL : qui le dit ?), poeme (ACL oral : quel poème ?), oeuvre (ACL oral : l'auteur d'une
       œuvre), issue (ACL oral : la key issue) ;
     - sens inverse (r → q, cartes inv seulement) : définition → terme (g def, def1 à def4, definition, oral-def,
       terme, concept), portrait → personne (personne, perso), auteur et date → titre (oeuvre) ;
     - et la réponse attendue est du texte brut (au plus i, b, em, strong, q et les span pq-date / pq-nom) qui fait
       30 caractères au plus, une fois ôtés les compléments entre parenthèses et ce qui suit « · ».
     Jamais pour une carte à citation (cit) ou à points clés (pts), ni pour une formule ou une unité (HTML de PC).
     Tolérance : casse, accents, ponctuation et article de tête ignorés ; une faute de frappe (une lettre en trop,
     en moins, changée ou deux lettres inversées) dans un mot de plus de 4 lettres = « Presque », compté juste ;
     un nom de personne : le nom de famille seul suffit (avec sa particule ou sans) ; plusieurs personnes : toutes,
     dans n'importe quel ordre ; un personnage : un de ses noms ; une date : l'année suffit, mais un jour ou un mois
     tapé en plus doit être juste (mois en anglais ou en français, ou 24/10/1929).
     ============================================================ */
  var TAPE_DIRECT = { date: "date", auteur: "nom", qui: "perso", poeme: "titre", oeuvre: "nom", issue: "terme" };
  var TAPE_INVERSE = { def: "terme", def1: "terme", def2: "terme", def3: "terme", def4: "terme", definition: "terme", "oral-def": "terme",
    terme: "terme", concept: "terme", personne: "nom", perso: "perso", oeuvre: "titre" };
  var TAPE_PART = 2 / 3;   /* part des cartes concernées posées en réponse tapée plutôt que de tête */
  function brut(h) {
    var t = String(h).replace(/<\/?(?:i|b|em|strong|q)>/g, "").replace(/<span class="pq-(?:date|nom)">|<\/span>/g, "");
    return /</.test(t) ? null : sansBalises(t);
  }
  function sansParentheses(t) { return t.replace(/\s*\([^)]*\)/g, "").trim(); }
  function principale(t) { return sansParentheses(t.split(" · ")[0]); }
  /* ce qu'il faut taper pour la carte k, posée à l'endroit ou à l'envers ; null si elle ne s'y prête pas */
  function tapeInfo(k, inv) {
    var memo = k.__tape || (k.__tape = {}), c = inv ? "i" : "d";
    if (c in memo) return memo[c];
    var info = null, genre = k.cit || k.pts || !k.g ? null : inv ? (k.inv && TAPE_INVERSE[k.g]) : TAPE_DIRECT[k.g];
    var t = genre ? brut(inv ? k.q : k.r) : null;
    if (t && genre === "date") { var d = lireDate(t); if (d.annees.length) info = { genre: genre, d: d }; }
    else if (t) { var p = principale(t); if (p && p.length <= 30 && normT(p).length >= 2) info = { genre: genre, t: t, p: p }; }
    return (memo[c] = info);
  }
  function sensTape(k) { var s = []; if (tapeInfo(k, false)) s.push(false); if (tapeInfo(k, true)) s.push(true); return s; }
  /* texte comparable : minuscules, sans accents ni ponctuation, sans article de tête */
  function normT(s) {
    var t = " " + String(s).toLowerCase().replace(/œ/g, "oe").replace(/æ/g, "ae").replace(/ß/g, "ss").normalize("NFD").replace(/[\u0300-\u036f]/g, "")
      .replace(/&/g, " and ").replace(/[^\p{L}\p{N}]+/gu, " ") + " ";
    return t.replace(/^ (?:the|a|an|le|la|les|l|un|une|des) (?=\S)/, " ").trim();
  }
  /* une seule faute de frappe : une lettre changée, en trop, en moins, ou deux lettres voisines inversées */
  function unPres(a, b) {
    if (a === b) return true;
    var la = a.length, lb = b.length, i = 0;
    if (Math.abs(la - lb) > 1) return false;
    while (i < la && i < lb && a[i] === b[i]) i++;
    if (la === lb) return a.slice(i + 1) === b.slice(i + 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
    return la > lb ? a.slice(i + 1) === b.slice(i) : a.slice(i) === b.slice(i + 1);
  }
  function comparer(x, f) {   /* x tapé, f forme attendue, tous deux normalisés */
    if (!x || !f) return null;
    if (x === f) return "exact";
    if (x.replace(/ /g, "") === f.replace(/ /g, "")) return "presque";
    var a = x.split(" "), b = f.split(" "), diff = -1;
    if (a.length !== b.length) return null;
    for (var i = 0; i < b.length; i++) if (a[i] !== b[i]) { if (diff >= 0) return null; diff = i; }
    return b[diff].length > 4 && unPres(a[diff], b[diff]) ? "presque" : null;
  }
  function meilleur(x, formes) {
    var r = null;
    formes.forEach(function (f) { var c = comparer(x, f); if (c === "exact" || (c && !r)) r = c; });
    return r;
  }
  var PARTICULES = { von: 1, van: 1, de: 1, d: 1, du: 1, der: 1, den: 1, da: 1, di: 1, del: 1, della: 1, la: 1, le: 1, ten: 1, ter: 1, al: 1, el: 1, bin: 1, ibn: 1 };
  function formesPersonne(n) {
    var w = normT(sansParentheses(n)).split(" ").filter(Boolean), out = [w.join(" ")], j = w.length - 1;
    if (w.length < 2) return out;
    if (/^(?:i|ii|iii|iv|v|vi|vii|viii|ix|x|xi|xii|xiv|xv|xvi|jr|sr)$/.test(w[j])) { out.push(w.slice(0, j).join(" ")); return out; }   /* Nicholas II, Victor Emmanuel III */
    out.push(w[j]);
    while (j > 0 && PARTICULES[w[j - 1]]) { j--; out.push(w.slice(j).join(" ")); }   /* de Gaulle, von Hindenburg */
    return out;
  }
  var TITRES_PERSO = { mr: 1, mrs: 1, miss: 1, ms: 1, dr: 1, sir: 1, lady: 1, lord: 1, father: 1, mother: 1, uncle: 1, aunt: 1, sister: 1, brother: 1, the: 1 };
  function formesPerso(t) {
    var main = t.split(" · ")[0], sans = sansParentheses(main), out = [normT(sans)];
    (main.match(/\(([^)]*)\)/g) || []).forEach(function (x) { out.push(normT(x.slice(1, -1))); });
    sans.split(/\s*,\s*/).forEach(function (x) { out.push(normT(x)); });
    sans.split(/\s+/).forEach(function (w) {
      if (/^\p{Lu}/u.test(w) && !/['’]s$/.test(w) && !TITRES_PERSO[normT(w)] && normT(w).length >= 3) out.push(normT(w));
    });
    return out.filter(Boolean);
  }
  function formesTerme(t, p) {
    var out = [normT(p), normT(t.split(" · ")[0])];
    p.split(/\s+\/\s+/).forEach(function (x) { out.push(normT(x)); });   /* « stock market / stock exchange » : l'un ou l'autre */
    return out.filter(Boolean);
  }
  /* dates : années, mois, jours d'un texte (« 24 Oct. 1929 », « 1918–19 », « 28–29 Oct. 1929 », « 1980s », « 24/10/1929 ») */
  var MOIS = { jan: 1, january: 1, janv: 1, janvier: 1, feb: 2, february: 2, fev: 2, fevr: 2, fevrier: 2, mar: 3, march: 3, mars: 3, apr: 4, april: 4, avr: 4, avril: 4,
    may: 5, mai: 5, jun: 6, june: 6, juin: 6, jul: 7, july: 7, juil: 7, juillet: 7, aug: 8, august: 8, aou: 8, aout: 8, sep: 9, sept: 9, september: 9, septembre: 9,
    oct: 10, october: 10, octobre: 10, nov: 11, november: 11, novembre: 11, dec: 12, december: 12, decembre: 12 };
  function lireDate(t) {
    var s = " " + String(t).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[–—‑]/g, "-") + " ", A = {}, M = {}, J = {};
    function plage(o, a, b) { if (b >= a && b - a <= 40) for (var x = a; x <= b; x++) o[x] = 1; else { o[a] = 1; o[b] = 1; } }
    s = s.replace(/\b(\d{1,2})[\/.](\d{1,2})[\/.](\d{4})\b/g, function (_, d, m, y) { J[+d] = 1; M[+m] = 1; A[+y] = 1; return " "; })
      .replace(/\b(\d{4})-(\d{1,2})-(\d{1,2})\b/g, function (_, y, m, d) { J[+d] = 1; M[+m] = 1; A[+y] = 1; return " "; })
      .replace(/\b(\d{3})0s\b/g, function (_, x) { plage(A, +x * 10, +x * 10 + 9); return " "; })
      .replace(/\b(\d{4})\s*-\s*(\d{4}|\d{2})\b/g, function (_, a, b) { a = +a; b = b.length === 2 ? Math.floor(a / 100) * 100 + +b : +b; plage(A, a, b); return " "; })
      .replace(/\b(\d{4})\b/g, function (_, y) { A[+y] = 1; return " "; })
      .replace(/\b(\d{1,2})\s*-\s*(\d{1,2})\b/g, function (_, a, b) { plage(J, +a, +b); return " "; });
    s.replace(/\b(\d{1,2})(?:st|nd|rd|th|er|e)?\b/g, function (_, d) { if (+d >= 1 && +d <= 31) J[+d] = 1; return _; });
    s.replace(/[a-z]+/g, function (w) { if (MOIS[w]) M[MOIS[w]] = 1; return w; });
    function cles(o) { return Object.keys(o).map(Number); }
    return { annees: cles(A), mois: cles(M), jours: cles(J) };
  }
  function dans(t, e) { return t.every(function (x) { return e.indexOf(x) >= 0; }); }
  /* « exact », « presque » (une petite faute, compté juste) ou « faux » */
  function verifierTape(info, saisie) {
    var x = normT(saisie);
    if (!x) return "faux";
    if (info.genre === "date") {
      var e = info.d, u = lireDate(saisie);
      if (!u.annees.length || !dans(u.annees, e.annees)) return "faux";
      if (u.mois.length && e.mois.length && !dans(u.mois, e.mois)) return "faux";
      if (u.jours.length && e.jours.length && !dans(u.jours, e.jours)) return "faux";
      return "exact";
    }
    if (info.genre === "nom") {
      var pers = info.p.split(/\s+(?:and|et)\s+|\s*&\s*|\s*,\s*/).filter(Boolean).map(formesPersonne);
      var parts = saisie.split(/\s+(?:and|et)\s+|\s*[&,\/+]\s*/i).map(normT).filter(Boolean);
      if (pers.length === 1) return meilleur(x, pers[0]) || "faux";
      if (parts.length !== pers.length) return "faux";
      var res = "exact", pris = {};
      for (var i = 0; i < pers.length; i++) {
        var trouve = null;
        for (var j = 0; j < parts.length; j++) { if (pris[j]) continue; var c = meilleur(parts[j], pers[i]); if (c) { trouve = c; pris[j] = 1; break; } }
        if (!trouve) return "faux";
        if (trouve === "presque") res = "presque";
      }
      return res;
    }
    var formes = info.genre === "perso" ? formesPerso(info.t) : info.genre === "titre" ? formesTerme(info.t, info.p).concat([normT(principale(info.t))]) : formesTerme(info.t, info.p);
    return meilleur(x, formes) || "faux";
  }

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
    melange(neuves).forEach(function (k) {   /* de tête, ou tapée pour une carte à réponse courte et précise */
      var sens = sensTape(k);
      et.push(sens.length && Math.random() < TAPE_PART ? { k: "tape", id: k.id, inv: sens[0], neuve: true, mode: "apprendre" } : { k: principal(k), id: k.id, neuve: true, mode: "apprendre" });
    });
    gr.filter(function (e) { return e.k === "ordre"; }).forEach(function (e) { et.push(e); });
    return et;
  }
  /* une étape par carte déjà vue (QCM en boîte 1, de tête ou tapée ensuite) ; mode = revision, libre, repasse ou difficiles */
  function etapeRevue(k, mode) {
    var s = etat.cartes[k.id], b = s ? s.b : 1;
    if ((b <= 1 || (mode !== "revision" && Math.random() < .4)) && peutQCM(k)) return { k: "qcm", id: k.id, mode: mode };
    var sens = sensTape(k);
    if (sens.length && Math.random() < TAPE_PART) return { k: "tape", id: k.id, inv: pick(sens), mode: mode };
    if (k.inv && b >= 2 && !k.cit && !k.pts && Math.random() < .35) return { k: "rappel", id: k.id, inv: true, mode: mode };
    return { k: principal(k), id: k.id, mode: mode };
  }
  /* carte difficile à retrouver de tête (ou à taper) : un QCM sur la même carte d'abord, s'il est possible ;
     ce QCM d'aide ne fait pas bouger la boîte (c'est l'étape suivante qui compte) */
  function etapesRevue(k, mode) {
    var e = etapeRevue(k, mode);
    if ((e.k === "rappel" || e.k === "tape") && difficile(etat.cartes[k.id]) && peutQCM(k)) return [{ k: "qcm", id: k.id, mode: mode, aide: true }, e];
    return [e];
  }
  /* imposee : liste de cartes choisie ailleurs (cartes fragiles du bilan de la semaine de l'appli) ;
     u : un chapitre (une unité) choisi par l'élève, la séance ne prend que ses cartes */
  function premierNonFait(u) { for (var i = 0; i < u.paquets.length; i++) if (!paquetFait(u.paquets[i])) return u.paquets[i]; return null; }
  function duesDe(u) { return u ? dues().filter(function (k) { return k.u === u; }) : dues(); }
  function demarrer(type, p, imposee, u) {
    var et = [], pool = u ? cartesU(u) : CARTES;
    if (type === "apprendre") et = etapesApprendre(p);
    else {
      var liste;
      if (type === "revision") liste = duesDe(u).sort(function (a, b) { return etat.cartes[a.id].due - etat.cartes[b.id].due; }).slice(0, PAQUET_REV);
      else if (type === "repasse") liste = p.cartes.slice();
      else if (type === "difficiles") liste = (imposee || cartesDifficiles(u ? pool : null)).slice(0, LIBRE_N);   /* les plus fragiles d'abord */
      else liste = vues(pool).map(function (k) { var s = etat.cartes[k.id]; return { k: k, p: (7 - s.b) * 1.2 + Math.max(0, s.ko * 2 - s.ok) + Math.random() * 4 }; })
        .sort(function (a, b) { return b.p - a.p; }).slice(0, LIBRE_N).map(function (x) { return x.k; });
      if (!liste.length) return;
      (type === "difficiles" ? liste : melange(liste)).forEach(function (k) { et = et.concat(etapesRevue(k, type)); });
      if (type !== "difficiles") inserer(et, exosGroupe(liste, vues(pool)));
    }
    lancer(type, et, { p: p, imposee: !!imposee, u: u || null });
  }
  function lancer(type, et, extra) {
    var premiere = !((etat.temps || {})[aujourdhui()] > 0);
    S = nouvelleS(type, et, extra);
    S.premiere = premiere;   /* première séance du jour (le bilan de l'appli propose alors un rappel) */
    voile.classList.add("seance");
    history.pushState({ parCoeur: 2 }, "");
    majBarre(true);
    etape();
  }
  function quitterSeance() {
    if (!S) return;
    if (S.j > 0 && S.j < S.etapes.length && !confirm("Quitter la séance ? Ce qui est fait reste enregistré")) return;
    history.back();   /* popstate revient à l'accueil */
  }
  function progres() { var i = barre.querySelector(".prog i"); if (i) i.style.width = Math.min(100, Math.round(S.j / Math.max(1, S.etapes.length) * 100)) + "%"; }
  function etape() {
    sortie("avant");
    progres();
    ecran.scrollTop = 0;
    ecran.style.paddingBottom = ""; if (obsPied) obsPied.disconnect();
    if (S.j >= S.etapes.length) return bilan();
    var it = S.etapes[S.j];
    S.site = siteDe(it.id || it.ids[0]);
    ({ decouvre: etDecouvre, qcm: etQCM, rappel: etRappel, tape: etTape, trous: etTrous, points: etPoints, ordre: etOrdre, relier: etRelier })[it.k](it);
  }
  function suivant() { S.j++; etape(); }
  function nomS() { return { apprendre: "Nouvelles cartes", revision: "Révisions", libre: "Entraînement libre", repasse: "Revoir le paquet", dose: "Dose du jour", difficiles: S.imposee ? "Cartes fragiles" : "Cartes difficiles" }[S.type]; }
  function compte(k) {
    var n = 0, i = 0;
    S.etapes.forEach(function (e, j) { if (e.k === k) { n++; if (j <= S.j) i++; } });
    return i + "\u00a0/\u00a0" + n;
  }
  function entete(it, label) { return '<div class="etape">' + (it.reprise ? "Encore une fois" : nomS()) + ' · ' + label + (it.aide ? ' · un indice d\'abord' : '') + '</div>'; }
  function frHTML(k, ouvert) { return k.fr ? '<details class="fr-pli"' + (ouvert ? ' open' : '') + '><summary>En français</summary><div class="fr">' + k.fr + '</div></details>' : ''; }
  function xHTML(k, ouvert) { return k.x ? '<details class="x-pli"' + (ouvert ? ' open' : '') + '><summary>Le détail</summary><div class="x">' + k.x + '</div></details>' : ''; }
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
      pied(bouton("cont", "J'ai lu"));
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
      pied(bouton("voir", "Voir la réponse"));
    surClic("voir", function () {
      son("tourne");
      var f = $("flash"); f.classList.remove("tourne"); void f.offsetWidth; f.classList.add("tourne");
      $("rep").innerHTML = '<div class="r">' + r + '</div>' + xHTML(k) + frHTML(k);
      $("btns").innerHTML = '<button class="btn large ko" id="non">Pas su</button><button class="btn large ok" id="oui">Je savais</button>';
      $("oui").onclick = function () { var g = noter(it, true, 6); son("ok"); vibre(12); plusXP(g, this); suivant(); };
      $("non").onclick = function () {
        noter(it, false, 6); son("ko"); vibre([30, 40, 30]);
        if (difficile(etat.cartes[it.id])) aideDifficile(k); else suivant();
      };
      $("oui").focus({ preventScroll: true });
    });
  }

  /* après « Pas su » (ou une réponse tapée fausse) sur une carte difficile : on ne passe pas aussitôt à la suite ;
     la réponse, son détail et le français restent ouverts, avec un bouton « Continuer » */
  function aideDifficile(k) {
    ecran.querySelectorAll(".carte details").forEach(function (d) { d.open = true; });
    $("retour").innerHTML = retourHTML("ko", "Carte difficile", '<p class="pq-ctx">Relis la réponse' + (k.x || k.fr ? ' et le détail' : '') + ' : elle reviendra demain</p>');
    colorer(); animer(ecran.querySelector(".retour .bristol"), "secoue");
    var a = ecran.querySelector(".astuce"); if (a) a.textContent = "";
    $("btns").innerHTML = bouton("cont", "Continuer");
    surClic("cont", suivant);
  }
  /* la carte deviendrait-elle difficile si cette réponse était comptée fausse ? (même calcul que noter) */
  function difficileSiRate(it) {
    var s = etat.cartes[it.id];
    if (!s || it.reprise || it.aide) return difficile(s);
    var mode = it.mode || S.type, libre = mode === "libre" || mode === "repasse" || mode === "difficiles";
    return difficile({ b: libre || mode === "apprendre" ? s.b : 1, ok: s.ok, ko: (s.ko || 0) + 1 });
  }

  /* ---- réponse tapée : champ de saisie, puis correction (exact, presque, pas tout à fait) ---- */
  function etTape(it) {
    var k = CARTE[it.id], info = tapeInfo(k, !!it.inv);
    if (!info) { it.k = principal(k); return etape(); }
    var q = it.inv ? k.r : k.q, r = it.inv ? k.q : k.r, qq = it.inv ? (k.qqi || "Quel est le mot ?") : (k.qq || "La réponse ?");
    var aide = { date: "Tape l'année ; le jour et le mois si tu les sais", nom: "Tape le nom : le nom de famille suffit", perso: "Tape le nom du personnage",
      terme: "Tape le mot exact", titre: "Tape le titre" }[info.genre];
    ecran.innerHTML = entete(it, "écrire " + compte("tape")) +
      '<div class="carte flash' + (it.inv ? ' inv' : '') + '" id="flash">' + ctx(k) + '<div class="q">' + q + '</div><p class="qq">' + esc(qq) + '</p>' +
      '<form class="tape" id="tape" autocomplete="off" novalidate><input class="saisie" id="saisie" type="text" autocomplete="off" autocorrect="off" autocapitalize="none" spellcheck="false" enterkeyhint="done" placeholder="Ta réponse" aria-label="Ta réponse"></form>' +
      '<div id="rep"></div></div>' +
      '<p class="astuce">' + esc(aide) + '</p>' + pied('<button class="btn" id="passe">Je ne sais pas</button>' + bouton("valider", "Valider"));
    var champ = $("saisie");
    function valider(passe) {
      if (it.fait) return;
      var x = passe ? "" : champ.value.trim();
      if (!x && !passe) { champ.focus(); return; }
      it.fait = true;
      var res = passe ? "faux" : verifierTape(info, x), bon = res !== "faux", ouvrir = !bon && difficileSiRate(it);
      champ.readOnly = true; champ.classList.add(res === "exact" ? "juste" : res);
      if (passe) champ.placeholder = "—";
      son("tourne");
      $("rep").innerHTML = (res === "exact" ? '' : '<p class="pq-ctx">' + (bon ? "La réponse exacte :" : "La bonne réponse :") + '</p>') + '<div class="r">' + r + '</div>' + xHTML(k, ouvrir) + frHTML(k, ouvrir);
      $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", res === "exact" ? "Exact" : res === "presque" ? "Presque (petite faute)" : passe ? "À retenir" : "Pas tout à fait",
        res === "presque" ? '<p class="pq-ctx">Compté juste. Regarde l\'orthographe exacte sur la carte</p>' :
        ouvrir ? '<p class="pq-ctx">Carte difficile, elle reviendra demain</p>' : '');
      colorer(); reagir(bon);
      var a = ecran.querySelector(".astuce"); if (a) a.textContent = bon || passe ? "" : "Même sens ? Touche « J'avais bon »";
      if (bon) {
        var g = noter(it, true, 8);
        $("btns").innerHTML = bouton("cont", "Continuer");
        surClic("cont", suivant);
        if (g) plusXP(g, $("cont"));
      } else {   /* compté seulement en continuant : « J'avais bon » corrige un refus injuste */
        $("btns").innerHTML = (passe ? '' : '<button class="btn" id="javais">J\'avais bon</button>') + bouton("cont", "Continuer");
        surClic("cont", function () { noter(it, false, 8); suivant(); });
        var jb = $("javais");
        if (jb) jb.onclick = function () { var g = noter(it, true, 8); son("ok"); plusXP(g, jb); suivant(); };
      }
    }
    $("tape").onsubmit = function (e) { e.preventDefault(); valider(false); };
    $("valider").onclick = function () { valider(false); };
    $("passe").onclick = function () { valider(true); };
    try { champ.focus({ preventScroll: true }); } catch (x) {}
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
      '<div class="carte">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Complète la citation") + '</p>' +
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
      '<div class="carte flash" id="flash">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Explique, avec les points clés") + '</p><div id="rep"></div></div>' +
      '<p class="astuce" hidden></p>' + pied(bouton("voir", "Voir les points clés"));
    surClic("voir", function () {
      son("tourne");
      $("rep").innerHTML = '<div class="r">' + k.r + '</div><ul class="pts coche">' + k.pts.map(function (x, i) {
        return '<li><label><input type="checkbox" data-p="' + i + '"><span>' + x + '</span></label></li>';
      }).join("") + '</ul>' + (k.x ? '<details class="x-pli"><summary>Le détail</summary><div class="x">' + k.x + '</div></details>' : '') + frHTML(k);
      var as = ecran.querySelector(".astuce"); as.textContent = "Coche les points que tu avais dits, il en faut au moins " + Math.ceil(k.pts.length * .7) + " sur " + k.pts.length; as.hidden = false;
      $("btns").innerHTML = bouton("valider", "Valider");
      surClic("valider", function () {
        var n = ecran.querySelectorAll(".pts input:checked").length, bon = n >= Math.ceil(k.pts.length * .7);
        ecran.querySelectorAll(".pts input").forEach(function (c) { c.disabled = true; });
        var g = noter(it, bon, 8);
        $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", n + " point" + (n > 1 ? "s" : "") + " sur " + k.pts.length, bon ? "" : '<p class="petit">Elle reviendra vite</p>');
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
    journal(S.site, "n"); if (bon) journal(S.site, "b");
    var g = 0;
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); g = S.type === "libre" || S.type === "repasse" || S.type === "difficiles" ? Math.ceil(base / 3) : base; }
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
      '<div class="carte"><div class="q">Remets dans l\'ordre chronologique</div><p class="qq">Touche du plus ancien au plus récent</p></div>' +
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
      '<div class="carte"><div class="q">Relie chaque élément à sa réponse</div></div>' +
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
    var d = aujourdhui(), s = etat.cartes[it.id] || { b: 0, due: 0, ok: 0, ko: 0 }, site = siteDe(it.id), avant = s.b || 0;
    S.total++; etat.jours[d] = (etat.jours[d] || 0) + 1;
    /* mode de la carte : celui de la séance, ou (dose du jour de l'appli) celui de l'étape : apprendre / revision */
    var mode = it.mode || S.type, g = 0, libre = mode === "libre" || mode === "repasse" || mode === "difficiles";
    chrono(it.k); activite(site, bon);
    journal(site, "n"); if (bon) journal(site, "b");
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); g = libre || it.reprise || it.aide ? Math.ceil(base / 3) : base; }
    else S.combo = 0;
    majCombo();
    if (!it.reprise && !it.aide) {   /* une reprise ou un QCM d'aide ne fait pas bouger la boîte */
      if (libre) { if (!bon && s.b) s.due = Math.min(s.due, d + 1); }
      else if (mode === "apprendre") { if (!s.b) { s.b = 1; s.due = d + 1; } }
      else if (bon) { s.b = Math.min(6, s.b + 1); s.due = d + INTERVALLES[s.b]; }
      else { s.b = 1; s.due = d + 1; }
      if (bon) s.ok++; else s.ko++;
      if (!avant && s.b) journal(site, "v");
      if (avant < MAITRISE && s.b >= MAITRISE) journal(site, "a");
    }
    if (!bon) {
      var k = CARTE[it.id];
      if (S.rates.indexOf(k) < 0) S.rates.push(k);
      if (!S.reprises[it.id] && !it.aide) { S.reprises[it.id] = 1; S.etapes.push({ k: principal(k), id: it.id, reprise: true }); }
    }
    s.t = Date.now();   /* date de la dernière révision : la plus récente gagne quand deux appareils se synchronisent */
    etat.cartes[it.id] = s;
    S.xp += g; etat.xp += g;
    enregistrer();
    return g;
  }
  var BRAVO = ["Exact", "Juste", "Bonne réponse"];
  function retourHTML(c, t, corps) {
    return '<div class="retour ' + c + '" role="status"><div class="r-tete">' + bristol(c === "ok" ? "joie" : "triste", 44, "mini", S && S.site) + '<b>' + t + '</b></div>' + (corps || "") + '</div>';
  }
  function reagir(bon) { animer(ecran.querySelector(".retour .bristol"), bon ? "saute" : "secoue"); son(bon ? "ok" : "ko"); vibre(bon ? 12 : [30, 40, 30]); }
  function colorer() {
    var p = $("pied"), r = ecran.querySelector(".retour"); if (p && r) p.className = "pied " + (r.classList.contains("ok") ? "ok" : "ko");
    calerPied();
    if (p && window.ResizeObserver) { obsPied = obsPied || new ResizeObserver(calerPied); obsPied.disconnect(); obsPied.observe(p); }
  }
  /* le pied grandit avec la correction : l'écran garde assez de marge en bas pour qu'on puisse faire défiler
     jusqu'à la dernière réponse au-dessus de lui */
  var obsPied = null;
  function calerPied() {
    var p = $("pied"); ecran.style.paddingBottom = "";
    if (!p) return;
    var base = parseFloat(getComputedStyle(ecran).paddingBottom) || 0, h = p.offsetHeight + 24;
    if (h > base) ecran.style.paddingBottom = h + "px";
  }
  function majCombo() {
    var c = barre.querySelector(".combo");
    if (!c) return;
    if (S && S.combo >= 3) { c.innerHTML = IC.feu + S.combo; c.classList.add("on"); c.classList.remove("pop"); void c.offsetWidth; c.classList.add("pop"); }
    else c.classList.remove("on");
  }

  function bilan() {
    var bonus = { apprendre: 20, revision: 10, libre: 0, repasse: 0, dose: 20, difficiles: 0 }[S.type], titreB = "Séance terminée", sous = "", suite = "";
    chrono();
    if (S.type === "dose") {   /* appli : titre selon la dose du jour */
      var tt = APPLI_TITRE(S); titreB = tt[0]; sous = tt[1];
      suite = '<button class="btn large" id="b-dose">Encore 5 minutes</button>';
    } else if (S.type === "apprendre") {
      titreB = "Paquet appris";
      sous = "Cartes à revoir demain";
      var nx = S.u ? premierNonFait(S.u) : prochainPaquet();
      if (nx) { S.suite = nx; suite = '<button class="btn large" id="b-suite">Paquet suivant</button>'; }
    } else if (S.type === "revision") {
      var reste = duesDe(S.u).length;
      sous = reste ? "Encore " + pluriel(reste, "carte à revoir", "cartes à revoir") + (S.u ? " dans ce chapitre" : "") : S.u ? "Les cartes de ce chapitre sont à jour" : "Toutes tes cartes" + (APPLI ? " de toutes les matières" : "") + " sont à jour";
      if (reste) suite = '<button class="btn large" id="b-encore">Encore ' + Math.min(PAQUET_REV, reste) + '</button>';
    } else if (S.type === "difficiles") {
      titreB = S.imposee ? "Cartes fragiles revues" : "Cartes difficiles revues";
      sous = "Boîtes inchangées, une carte ratée revient demain";
      if (!S.imposee && cartesDifficiles(S.u ? cartesU(S.u) : null).length >= 3) suite = '<button class="btn large" id="b-diff">Encore un tour</button>';
    } else {
      titreB = "Entraînement terminé";
      sous = "Boîtes inchangées, cartes ratées à revoir demain";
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
    ecran.innerHTML = '<div class="bilan">' + bristol("joie", 130, "fete", S.site) + '<h1>' + titreB + '</h1>' + (sous ? '<p class="muted">' + esc(sous) + '</p>' : '') +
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
    var su = S.u;   /* une séance lancée sur un chapitre continue sur ce chapitre */
    if ((b = $("b-suite"))) b.onclick = function () { var x = S.suite; puis(function () { demarrer("apprendre", x, null, su); }); };
    if ((b = $("b-encore"))) b.onclick = function () { puis(function () { demarrer("revision", null, null, su); }); };
    if ((b = $("b-libre"))) b.onclick = function () { puis(function () { demarrer("libre", null, null, su); }); };
    if ((b = $("b-diff"))) b.onclick = function () { puis(function () { demarrer("difficiles", null, null, su); }); };
    if ((b = $("b-rappel"))) b.onclick = function () { puis(function () { APPLI_RAPPEL(); }); };
    if ((b = $("b-dose"))) b.onclick = function () { puis(function () { APPLI_ENCORE(); }); };
    if (nAp > nAv) setTimeout(function () { montrerNiveau(nAp); }, 1400);
  }
  function montrerNiveau(n) {
    var o = document.createElement("div");
    o.className = "niveau-up"; o.setAttribute("role", "dialog"); o.setAttribute("aria-label", "Niveau supérieur");
    o.innerHTML = '<div class="nu-carte">' + bristol("joie", 130, "fete", S && S.site) + '<div class="etape">Niveau supérieur</div><div class="nu-n">' + n + '</div><p class="nu-t">' + esc(titre(n)) + '</p><button class="btn large acc">Continuer</button></div>';
    voile.appendChild(o);
    fonduCalme(o, 0, 1, 200);
    son("niveau"); confettis(110); vibre([20, 60, 20]);
    var b = o.querySelector("button"); b.focus();
    b.onclick = function () {   /* l'écran s'efface au lieu de disparaître d'un coup */
      if (o._part) return;
      o._part = true;
      if (calmeMv()) { fonduCalme(o, 1, 0, 180, function () { o.remove(); }); return; }
      var a = null, c = o.querySelector(".nu-carte");
      try {
        if (o.animate && !document.hidden) {
          a = o.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 240, easing: "ease-in", fill: "forwards" });
          if (c && c.animate) c.animate([{ transform: "none" }, { transform: "translateY(14px) scale(.94)" }], { duration: 240, easing: "cubic-bezier(.4,0,1,1)", fill: "forwards" });
        }
      } catch (e) { a = null; }
      if (!a) { o.remove(); return; }
      a.onfinish = a.oncancel = function () { o.remove(); };
      setTimeout(function () { o.remove(); }, 700);
    };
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
      regles: { items: ["cartes"], jours: ["jours", "temps", "derniers", "stats"], compteurs: ["xp", "seances"], union: ["sites"] }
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
          b.innerHTML = '<span class="pq-i">' + IC.cartes + '</span><span>' + esc(l.texte) + '</span>';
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
      /* les liens sont posés dans le même rendu que le contenu (sans quoi ils surgissent après coup et la page saute) */
      placerLiens();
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
    eclair: svg('<path d="M13 2L4 14h7l-1 8 9-12h-7z" fill="currentColor" stroke="none"/>'),
    cible: svg('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.6"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>')
  };

  /* tests (?pqtest) : accès aux règles de la réponse tapée et des cartes difficiles */
  if (/[?&]pqtest\b/.test(location.search)) window.__parCoeurTest = { tapeInfo: tapeInfo, sensTape: sensTape, verifierTape: verifierTape, lireDate: lireDate,
    difficile: difficile, cartes: function () { return CARTES; }, lancer: function (type, et) { lancer(type, et); }, charger: function (f) { construire(); chargerSites(SOURCES.map(function (s) { return s.site; }), f); } };

  /* ============================================================
     APPLI À PART (par-coeur/) : la dose du jour, toutes matières réunies.
     Ce bloc est inséré dans le moteur par outils/par-coeur/appli.py (absent des sites).
     Il réutilise tout le moteur (progression, exercices, bilan) et remplace l'accueil.
     APPLI = { sources, matieres: [{ id, nom, court, etiquette, g, sites, url, total, publiques }], epreuve: "AAAA-MM-JJ" }
     ============================================================ */
  /* une matière « reserve » (site masqué) n'apparaît qu'avec l'espace réservé, et ses cartes ne se chargent pas */
  var MATS = APPLI.matieres.filter(function (m) { return !m.reserve || reserveOuverte(); }), MATI = {}, MAT_DE = {};
  MATS.forEach(function (m) { MATI[m.id] = m; m.sites.forEach(function (s) { MAT_DE[s] = m; }); });
  SOURCES = SOURCES.filter(function (s) { return MAT_DE[s.site]; });
  var DOSES = [10, 15, 20, 25, 30];

  /* ---------- « Mon parcours » : les deux spécialités et la section (etat.parcours, synchronisé comme un réglage) ----------
     Matières : g = "spe" (spécialité, montrée si elle est choisie), "commun" (tout le monde), "gb" (section internationale
     britannique : DNL et ACL en anglais). Section espagnole : spécialités et philo seulement (pas d'ACL anglais). Sans parcours, tout est montré. */
  var SECTIONS = [
    ["gb", "Section internationale britannique", "DNL histoire-géo en anglais et ACL"],
    ["es", "Section internationale espagnole", "tes spécialités et la philo"],
    ["aucune", "Pas de section internationale", "tes spécialités et la philo"]
  ];
  function parcours() { var p = etat.parcours; return p && p.section && Array.isArray(p.specs) ? p : null; }
  function visible(m) {
    var p = parcours();
    if (!p) return true;
    if (m.g === "spe") return p.specs.indexOf(m.id) >= 0;
    if (m.g === "gb") return p.section === "gb";
    return true;
  }
  function VIS() { return MATS.filter(visible); }
  var brouillon = null;   /* choix en cours dans l'éditeur du parcours, avant « Enregistrer » */
  function parcoursDevine() {   /* première fois : les spécialités et la section déjà travaillées */
    var sp = MATS.filter(function (m) { return m.g === "spe" && stats(m).vues; }).sort(function (a, b) { return stats(b).vues - stats(a).vues; }).slice(0, 2).map(function (m) { return m.id; });
    var gb = MATS.some(function (m) { return m.g === "gb" && stats(m).vues; });
    return { specs: sp, section: gb ? "gb" : "" };
  }
  function parcoursHTML(premiere) {
    var b = brouillon || (brouillon = parcours() ? { specs: parcours().specs.slice(), section: parcours().section } : parcoursDevine());
    var ok = b.section && b.specs.length <= 2;
    return '<div class="parcours' + (premiere ? ' premiere' : '') + '">' +
      '<div class="champ">Mes spécialités<small>Deux au plus</small><div class="pc-specs">' +
      MATS.filter(function (m) { return m.g === "spe"; }).map(function (m) {
        var on = b.specs.indexOf(m.id) >= 0;
        return '<button class="pc-spe' + (on ? ' on' : '') + '" data-a="pc-spe" data-m="' + esc(m.id) + '" aria-pressed="' + on + '" data-s="' + esc(m.sites[0]) + '">' +
          '<span class="medaille" data-s="' + esc(m.sites[0]) + '">' + masc(m, on ? "joie" : "dort", 30) + '</span>' + esc(m.nom) + '</button>';
      }).join("") + '</div></div>' +
      '<div class="champ">Ma section<div class="pc-sections" role="radiogroup" aria-label="Section">' + SECTIONS.map(function (s) {
        var on = b.section === s[0];
        return '<button role="radio" aria-checked="' + on + '" class="pc-sec' + (on ? ' on' : '') + '" data-a="pc-sec" data-v="' + s[0] + '"><b>' + esc(s[1]) + '</b><small>' + esc(s[2]) + '</small></button>';
      }).join("") + '</div></div>' +
      '<div class="ligne-btn"><button class="btn acc petit" data-a="pc-ok"' + (ok ? '' : ' disabled') + '>Enregistrer mon parcours</button></div></div>';
  }
  /* durée estimée de chaque exercice (secondes), remplacée par la moyenne mesurée (etat.durees, voir chrono) */
  var DUREE = { decouvre: 14, qcm: 11, rappel: 12, tape: 18, trous: 26, points: 35, ordre: 30, relier: 35 };
  function duree(t) { var d = etat.durees && etat.durees[t]; return Math.max(5, Math.min(120, typeof d === "number" ? d : (DUREE[t] || 15))); }
  function dose() { var d = +etat.dose; return DOSES.indexOf(d) >= 0 ? d : 15; }
  function faitSec() { return (etat.temps && etat.temps[aujourdhui()]) || 0; }
  function minutes(s) { return Math.round(s / 60); }
  function dateEpreuve() { return /^\d{4}-\d{2}-\d{2}$/.test(etat.epreuve || "") ? etat.epreuve : APPLI.epreuve; }
  function joursAvant() { var p = dateEpreuve().split("-"); return Math.floor(Date.UTC(+p[0], +p[1] - 1, +p[2]) / 864e5) - aujourdhui(); }

  /* ---------- ce que dit la progression enregistrée, matière par matière (sans charger les cartes) ---------- */
  /* cartes de la matière : sans l'espace réservé, les cartes « rs » ne sont pas proposées et ne comptent pas */
  function totalDe(m) { return reserveOuverte() || m.publiques == null ? m.total : m.publiques; }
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
    st.nouvelles = Math.max(0, totalDe(m) - st.vues);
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
    if (st.rep >= 12 && st.taux < .8) P.push({ p: (.8 - st.taux) * 120, t: Math.round(st.taux * 100) + "\u00a0% de réussite" });
    if (st.nouvelles) P.push({ p: Math.min(20, st.nouvelles / J * 5), t: pluriel(st.nouvelles, "carte", "cartes") + " à découvrir avant l'épreuve" });
    P.sort(function (a, b) { return b.p - a.p; });
    var score = P.reduce(function (a, x) { return a + x.p; }, 0);
    return { m: m, st: st, score: score, raison: P.length ? P[0].t : "à jour : rien à revoir", motifs: P };
  }
  /* conseillées : les trois premières qui ont au moins 8 points (au moins la première), et toute matière qui a
     5 cartes à revoir ou plus (des cartes dues qu'on laisse attendre s'oublient) */
  var SEUIL = 8, MAX_CONSEIL = 3, DUES_CONSEIL = 5;
  function classement() {
    var L = VIS().map(priorite).sort(function (a, b) { return b.score - a.score; });
    L.forEach(function (x, i) { x.conseil = (x.score >= SEUIL && i < MAX_CONSEIL) || (i === 0 && x.score > 0) || x.st.dues >= DUES_CONSEIL; });
    return L;
  }
  /* matières cochées : le choix fait aujourd'hui s'il y en a un, sinon les conseillées */
  function choisies(L) {
    var c = etat.choix, d = aujourdhui();
    if (c && c.j === d && c.ids) return c.ids.filter(function (id) { return MATI[id] && visible(MATI[id]); });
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
      var es = etapesRevue(f.c[0], "revision"), c = es.reduce(function (a, y) { return a + duree(y.k); }, 0);   /* carte difficile : QCM d'aide, puis l'étape */
      if (total + c > budget) break;
      (revues[f.m.id] = revues[f.m.id] || []).push(f.c.shift());
      et = et.concat(es); total += c; dernier = f.m;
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
    patienter("Préparation de la séance…", ids);
    chargerSites(sites, function () {
      var pl = planifier(ids, budget);
      if (!pl.et.length) { accueil(); annonce("Rien à revoir ni à découvrir dans ces matières pour l'instant"); return; }
      lancer("dose", pl.et, { budget: budget, prevu: pl.total, mats: ids });
    }, erreurAppli);
  }
  function libre() {
    var L = classement(), ids = choisies(L).filter(function (id) { return stats(MATI[id]).vues; });
    if (!ids.length) ids = VIS().filter(function (m) { return stats(m).vues; }).map(function (m) { return m.id; });
    var sites = [];
    ids.forEach(function (id) { sites = sites.concat(MATI[id].sites); });
    patienter("Mélange des cartes…", ids);
    chargerSites(sites, function () {
      var garde = CARTES; CARTES = CARTES.filter(function (k) { return sites.indexOf(k.site) >= 0; });
      demarrer("libre");
      CARTES = garde;
      if (!S) accueil();
    }, erreurAppli);
  }
  /* ---------- cartes difficiles des matières cochées (toutes les matières s'il y en a moins de 3) ---------- */
  function sitesDe(ids) { var s = []; ids.forEach(function (id) { s = s.concat(MATI[id].sites); }); return s; }
  function nbDifficiles(sites) { var n = 0; for (var id in etat.cartes) if (sites.indexOf(siteDe(id)) >= 0 && difficile(etat.cartes[id])) n++; return n; }
  function choixDifficiles() {
    var ids = choisies(classement()), sites = sitesDe(ids), n = nbDifficiles(sites);
    if (n < 3) { sites = sitesDe(VIS().map(function (m) { return m.id; })); n = nbDifficiles(sites); }
    return { sites: sites, n: n };
  }
  /* séance sur des cartes chargées pour l'occasion : CARTES limité aux sites voulus le temps de la préparer */
  function seanceSur(sites, texte, prep) {
    patienter(texte, MATS.filter(function (m) { return m.sites.some(function (s) { return sites.indexOf(s) >= 0; }); }).map(function (m) { return m.id; }));
    chargerSites(sites, function () {
      var garde = CARTES; CARTES = CARTES.filter(function (k) { return sites.indexOf(k.site) >= 0; });
      prep();
      CARTES = garde;
      if (!S) { accueil(); annonce("Aucune carte à revoir ici pour l'instant"); }
    }, erreurAppli);
  }
  /* ---------- un chapitre précis : une matière, puis un chapitre et ce qu'on y fait (réviser, apprendre,
     s'entraîner, un paquet). Écran à part avec une entrée d'historique : le retour du téléphone y ramène. ---------- */
  var vueChap = null;
  function ouvrirChap(id) {
    var m = MATI[id]; if (!m) return;
    if (!(history.state && history.state.apChap)) history.pushState({ apChap: 1 }, "");
    vueChap = id;
    patienter("Ouverture des chapitres…", [id]);
    chargerSites(m.sites, function () { if (vueChap === id && !S) { sortie("fondu"); accueil(); } }, erreurAppli);
  }
  window.addEventListener("popstate", function () {
    if (!S && vueChap && !(history.state && history.state.apChap)) { vueChap = null; sortie("retour"); accueil(); }
  });
  function chapHTML() {
    var m = MATI[vueChap], D = dues(), L = VIS();
    if (L.indexOf(m) < 0) L = [m].concat(L);
    var h = '<div class="ch-tete"><button class="rond" data-a="chap-retour" aria-label="Revenir">' + IC.retour + '</button><h2>Un chapitre précis</h2></div>' +
      '<div class="ch-mats" role="radiogroup" aria-label="Matière">' + L.map(function (x) {
        var on = x === m;
        return '<button role="radio" aria-checked="' + on + '" class="ch-m' + (on ? ' on' : '') + '" data-a="chap" data-m="' + esc(x.id) + '" data-s="' + esc(x.sites[0]) + '">' + esc(x.etiquette || x.court) + '</button>';
      }).join("") + '</div>';
    var n = 0;
    m.sites.forEach(function (s) {
      var us = UNITES.filter(function (u) { return u.site === s; });
      if (!us.length) return;
      if (m.sites.length > 1) h += '<h2 class="sec">' + esc((SOURCES.filter(function (x) { return x.site === s; })[0] || {}).nom || s) + '</h2>';
      us.forEach(function (u) { h += uniteHTML(u, D, null); n++; });
    });
    if (!n) h += '<p class="muted">Pas encore de cartes dans cette matière</p>';
    return h;
  }
  function difficilesAppli() { var c = choixDifficiles(); seanceSur(c.sites, "Chargement des cartes difficiles…", function () { demarrer("difficiles"); }); }

  function erreurAppli() {
    ecran.innerHTML = '<div class="vide">' + menagerie([], "dort") + '<p>Les cartes n\'ont pas pu être chargées. Vérifie la connexion</p><button class="btn acc" data-a="fermer">Revenir</button></div>';
  }
  function patienter(t, ids) {
    sortie("avant");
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
    var L = VIS();
    if (L.length > 7) {   /* sans parcours : les matières en jeu, sinon les premières */
      var j = L.filter(function (m) { return ids.indexOf(m.id) >= 0 || stats(m).vues; });
      L = (j.length >= 3 ? j : L).slice(0, 7);
    }
    return '<div class="menagerie" aria-hidden="true">' + L.map(function (m, i) {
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
    return (h >= 5 && h < 18 ? "Bonjour" : "Bonsoir") + (pr ? " " + pr : "");
  }
  function anneau(fait, but) {
    var k = Math.min(1, fait / but), R = 34, L = 2 * Math.PI * R;
    return '<svg class="anneau" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="' + R + '" class="an-fond"/>' +
      '<circle cx="42" cy="42" r="' + R + '" class="an-plein" style="stroke-dasharray:' + L.toFixed(1) + ';stroke-dashoffset:' + (L * (1 - k)).toFixed(1) + '"/></svg>' +
      '<div class="an-t"><b>' + minutes(fait) + '</b><span>/ ' + minutes(but) + ' min</span></div>';
  }
  var gardeScroll = false;
  /* trois onglets en bas : « Aujourd'hui » (la dose et les matières), « Semaine » (le bilan), « Profil » (parcours, compte, réglages).
     Un onglet autre qu'« Aujourd'hui » pose une entrée d'historique : le bouton retour du téléphone y ramène. */
  var onglet = "jour", ONGLETS = [["jour", "Aujourd'hui"], ["semaine", "Semaine"], ["profil", "Profil"]];
  function changerOnglet(o) {
    if (o === onglet) { ecran.scrollTop = 0; return; }
    var dansHist = history.state && history.state.apOnglet;
    if (o === "jour") { if (dansHist) { history.back(); return; } }
    else if (dansHist) history.replaceState({ apOnglet: 1 }, "");
    else history.pushState({ apOnglet: 1 }, "");
    sortie(rangOnglet(o) > rangOnglet(onglet) ? "avant" : "retour");
    onglet = o; brouillon = null; accueil();
  }
  function rangOnglet(o) { for (var i = 0; i < ONGLETS.length; i++) if (ONGLETS[i][0] === o) return i; return 0; }
  window.addEventListener("popstate", function () {
    if (!S && onglet !== "jour" && !(history.state && history.state.apOnglet)) { onglet = "jour"; sortie("retour"); accueil(); }
  });
  function navHTML() {
    return '<nav class="ap-nav" aria-label="Sections de l\'appli">' + ONGLETS.map(function (o) {
      var on = o[0] === onglet;
      return '<button class="ap-on' + (on ? ' on' : '') + '" data-a="onglet" data-v="' + o[0] + '"' + (on ? ' aria-current="page"' : '') + '>' + IC["o-" + o[0]] + '<span>' + o[1] + '</span></button>';
    }).join("") + '</nav>';
  }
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
    if (!nv) bulle = salut();
    else if (restant <= 60) bulle = salut() + ". Dose du jour faite : " + minutes(fait) + " min";
    else if (premier && premier.score > 0) bulle = salut() + ". " + nomMasc(premier.m) + " te conseille " + premier.m.court + " en premier : " + premier.raison;
    else bulle = salut() + ". Tout est à jour";
    var h = '';
    if (vueChap) h = chapHTML();
    else if (onglet === "semaine") h = semaineHTML(true);
    else if (onglet === "profil") h = profilHTML(premier);
    else {
    h += '<div class="ap-tete">' + menagerie(L.filter(function (x) { return x.conseil; }).map(function (x) { return x.m.id; }), "") +
      '<div class="ap-bulle"><span class="ap-qui" data-s="' + esc(premier ? premier.m.sites[0] : "") + '">' + (premier ? bristol("joie", 34, "mini", premier.m.sites[0]) : "") + '</span><p>' + esc(bulle) + '</p></div></div>';
    if (!parcours()) h += '<button class="ap-pc" data-a="onglet" data-v="profil"><span class="pc-t">Choisis ton parcours</span><small>Deux spécialités et une section</small>' + IC.fleche + '</button>';
    /* la dose */
    h += '<section class="dose" aria-label="Dose du jour"><div class="dose-l"><div class="an">' + anneau(fait, d) + '</div><div class="dose-t"><b>Ta dose du jour</b>' +
      '<span>' + (restant <= 60 ? "Faite : " + minutes(fait) + " min aujourd'hui" : minutes(fait) ? minutes(fait) + " min faites, encore " + minutes(restant) + " min" : "Pas encore commencée aujourd'hui") + '</span></div></div>' +
      '<div class="doses" role="radiogroup" aria-label="Minutes par jour">' + DOSES.map(function (x) {
        return '<button role="radio" aria-checked="' + (x === dose()) + '" class="ds' + (x === dose() ? ' on' : '') + '" data-a="dose" data-v="' + x + '">' + x + '<small>min</small></button>';
      }).join("") + '</div></section>';
    /* les matières */
    h += '<h2 class="sec">Les matières <small>' + (J > 0 ? "épreuves dans " + pluriel(J, "jour") : "épreuves passées") + '</small></h2><ul class="mats">';
    L.forEach(function (x) {
      var m = x.m, st = x.st, on = ids.indexOf(m.id) >= 0;
      var ligne = [];
      if (st.dues) ligne.push(pluriel(st.dues, "à revoir", "à revoir"));
      ligne.push(st.vues ? st.vues + " / " + totalDe(m) + " vues" : "pas encore commencée · " + totalDe(m) + " cartes");
      if (st.rep >= 12 && x.raison.indexOf("% de réussite") < 0) ligne.push(Math.round(st.taux * 100) + "\u00a0% de réussite");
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
    if (nv >= 4) h += '<button class="btn grand ap-libre" data-a="libre-ap">' + IC.de + '<span>Entraînement libre <small>12 cartes déjà vues, boîtes inchangées</small></span></button>';
    var dif = choixDifficiles();
    if (dif.n >= 3) h += '<button class="btn grand ap-libre" data-a="difficiles-ap">' + IC.cible + '<span>Mes cartes difficiles <small>' + pluriel(dif.n, "carte ratée plusieurs fois", "cartes ratées plusieurs fois") + ' · ' + Math.min(dif.n, LIBRE_N) + ' par séance</small></span></button>';
    var mc = (ids.length ? MATI[ids[0]] : premier && premier.m) || VIS()[0];
    if (mc) h += '<button class="btn grand ap-libre" data-a="chap" data-m="' + esc(mc.id) + '">' + IC.chap + '<span>Un chapitre précis</span></button>';
    h += '<div class="ap-go">' +
      '<button class="btn grand acc go" data-a="commencer"' + (peut ? '' : ' disabled') + '>' + IC.eclair + '<span>' +
      (restant <= 60 ? 'Encore 5 minutes' : 'Commencer') + ' <small>' + (peut ? '≈ ' + Math.max(1, minutes(Math.min(restant <= 60 ? 300 : budget, estime))) + ' min · ' + pluriel(ids.length, "matière") : ids.length ? "rien à revoir ni à découvrir" : "coche au moins une matière") + '</small></span></button></div>';
    }
    if (!vueChap) h += '<div class="ap-cale"></div>' + navHTML();
    var y = ecran.scrollTop;
    ecran.innerHTML = h;
    ecran.scrollTop = gardeScroll ? y : 0;
    gardeScroll = false;
    if (window.Compte) Compte.carte(ecran.querySelector(".compte-pq"));
    if (window.RTInstall) RTInstall.carte(ecran.querySelector(".inst-pq"));
    var cb = ecran.querySelector("[data-a=son]"); if (cb) cb.onchange = function () { etat.son = cb.checked; enregistrer(); };
    var fi = ecran.querySelector("[data-a=importer]"); if (fi) fi.onchange = function () { importer(fi.files[0]); };
    brancherRappel(); brancherSemaine(); synchroRappel();
    var ep = ecran.querySelector("[data-a=epreuve]"); if (ep) ep.onchange = function () { if (/^\d{4}-\d{2}-\d{2}$/.test(ep.value)) { etat.epreuve = ep.value; enregistrer(); rafraichir(); } };
    ecran.querySelectorAll("[data-a=mat]").forEach(function (c) {
      c.onchange = function () {
        var cur = choisies(classement()), id = c.getAttribute("data-m"), i = cur.indexOf(id);
        if (c.checked && i < 0) cur.push(id); if (!c.checked && i >= 0) cur.splice(i, 1);
        etat.choix = { j: aujourdhui(), ids: cur }; enregistrer(); rafraichir();
      };
    });
  };
  function profilHTML(premier) {
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1), th = etat.theme || "auto";
    return '<h2 class="sec">Profil</h2><div class="profil">' +
      '<div class="p-niv">' + masc(premier ? premier.m : MATS[0], "joie", 60) + '<div><b>Niveau ' + n + ' · ' + esc(titre(n)) + '</b><div class="jauge"><i style="width:' + Math.round((etat.xp - bas) / (haut - bas) * 100) + '%"></i></div><small>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP · série de ' + pluriel(serie(), "semaine") + '</small></div></div>' +
      '<p class="p-commun">Même progression que « Par cœur » dans chaque site</p></div>' +
      '<h2 class="sec">Mon parcours' + (parcours() ? ' <small>' + esc(resumeParcours()) + '</small>' : '') + '</h2><div class="profil">' + parcoursHTML(!parcours()) + '</div>' +
      (window.Compte ? '<h2 class="sec">Compte</h2><div class="profil compte-pq"></div>' : '') +
      (window.RTInstall ? '<div class="profil inst-pq"></div>' : '') +
      '<h2 class="sec">Réglages</h2><div class="profil">' +
      '<label class="champ">Date des épreuves<input type="date" data-a="epreuve" value="' + esc(dateEpreuve()) + '"><small>Fin juin par défaut</small></label>' +
      '<div class="champ">Affichage<div class="seg" role="radiogroup" aria-label="Affichage">' + [["auto", "Auto"], ["clair", "Clair"], ["sombre", "Sombre"]].map(function (t) {
        return '<button role="radio" aria-checked="' + (th === t[0]) + '" class="' + (th === t[0] ? 'on' : '') + '" data-a="theme" data-v="' + t[0] + '">' + t[1] + '</button>';
      }).join("") + '</div></div>' +
      '<label class="ligne"><input type="checkbox" data-a="son"' + (etat.son !== false ? ' checked' : '') + '> Sons et vibrations</label>' +
      rappelHTML() +
      '<details><summary>Comment ça marche</summary><p>Chaque jour, une dose de 10 à 30 minutes. La séance commence par les cartes à revoir des matières cochées, les plus en retard d\'abord, en passant d\'une matière à l\'autre ; s\'il reste du temps, elle ajoute des cartes nouvelles. Une carte sue revient à 1, 3, 7, 14, 30 puis 60 jours ; une carte ratée revient le lendemain</p>' +
      '<p><b>Les conseils</b> viennent de ta progression : les cartes à revoir (et leur retard), le temps depuis la dernière révision de la matière, ta réussite quand elle passe sous 80 %, et les cartes qu\'il reste à découvrir, rapportées aux jours avant les épreuves. La raison la plus forte est écrite sous la matière. Sont conseillées les trois matières les plus urgentes, et toute matière où 5 cartes ou plus attendent d\'être revues</p>' +
      '<p>Les cartes viennent des sites de chaque matière ; chacun garde aussi son bouton « Par cœur ». Sur un autre appareil : connexion Google (carte « Compte »), ou fichier enregistré ici</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="exporter">Enregistrer ma progression</button><label class="btn petit">Reprendre une progression<input type="file" accept=".json,application/json" data-a="importer" hidden></label></div></details>' +
      (stockageOk ? '' : '<p class="alerte">Ce navigateur refuse l\'enregistrement : ta progression sera perdue en fermant la page</p>') + '</div>';
  }
  function resumeParcours() {
    var p = parcours(); if (!p) return "";
    var s = p.specs.map(function (id) { return MATI[id] ? MATI[id].nom : id; });
    return (s.length ? s.join(" et ") : "aucune spécialité") + " · " + (p.section === "gb" ? "section britannique" : p.section === "es" ? "section espagnole" : "sans section internationale");
  }
  function rafraichir() { gardeScroll = true; accueil(); }
  function appliquerTheme() {
    var t = etat.theme || "auto";
    if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t);
  }
  function clicAppli(e) {
    var b = e.target.closest("[data-a]");
    if (!b || S) return;
    var a = b.getAttribute("data-a");
    if (a === "onglet") changerOnglet(b.getAttribute("data-v"));
    else if (a === "dose") { etat.dose = +b.getAttribute("data-v"); enregistrer(); rafraichir(); }
    else if (a === "theme") { etat.theme = b.getAttribute("data-v"); enregistrer(); appliquerTheme(); rafraichir(); }
    else if (a === "commencer") { var r = dose() * 60 - faitSec(); commencer(r > 60 ? Math.max(r, 240) : 300); }
    else if (a === "libre-ap") libre();
    else if (a === "chap") { if (vueChap !== b.getAttribute("data-m")) ouvrirChap(b.getAttribute("data-m")); }
    else if (a === "chap-retour") history.back();
    else if (a === "difficiles-ap") difficilesAppli();
    else if (a === "fragiles") fragilesAppli();
    else if (a === "copier-semaine") copierSemaine(b);
    else if (a === "r-google") agendaGoogle();
    else if (a === "r-ics") agendaIcs();
    else if (a === "pc-spe") {
      var id = b.getAttribute("data-m"), sp = brouillon.specs, i = sp.indexOf(id);
      if (i >= 0) sp.splice(i, 1); else { sp.push(id); if (sp.length > 2) sp.shift(); }
      rafraichir();
    }
    else if (a === "pc-sec") { brouillon.section = b.getAttribute("data-v"); rafraichir(); }
    else if (a === "pc-ok" && brouillon && brouillon.section) {
      var avant = parcours();
      etat.parcours = { specs: brouillon.specs.slice(0, 2), section: brouillon.section };
      brouillon = null; enregistrer(); annonce("Parcours enregistré : " + resumeParcours());
      if (avant) rafraichir(); else changerOnglet("jour");   /* premier choix : retour à la séance, qui ne montre plus que ses matières */
    }
  }

  /* ---------- bilan : temps et détail par matière ---------- */
  var APPLI_TITRE = function (S) {
    var reste = dose() * 60 - faitSec(), neuves = 0;
    Object.keys(S.parSite).forEach(function (s) { neuves += S.parSite[s].neuves; });
    return [reste <= 60 ? "Dose du jour faite" : "Séance terminée",
      ((neuves ? pluriel(neuves, "carte nouvelle", "cartes nouvelles") + " à revoir demain" : "") +
      (reste > 60 ? " Encore " + minutes(reste) + " min pour ta dose du jour" : "")).trim()];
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
    if (S.premiere && !rappelRegle()) h += '<div class="carte revient ap-r-propose"><button class="btn petit" id="b-rappel">Régler un rappel quotidien</button></div>';
    if (L.length) h += '<ul class="ap-detail">' + L.map(function (p) {
      var t = [];
      if (p.neuves) t.push(pluriel(p.neuves, "nouvelle", "nouvelles"));
      if (p.total) t.push(pluriel(p.total, "réponse") + " · " + Math.round(p.bons / p.total * 100) + "\u00a0% justes");
      return '<li><span class="medaille" data-s="' + esc(p.m.sites[0]) + '">' + masc(p.m, p.total && p.bons / p.total < .6 ? "triste" : "joie", 40) + '</span><span><b>' + esc(p.m.nom) + '</b><small>' + esc(t.join(" · ")) + '</small></span></li>';
    }).join("") + '</ul>';
    return h;
  };

  var APPLI_DEBUT = function () {
    voile.addEventListener("click", clicAppli);
    apresEnregistrer = synchroRappel;
    appliquerTheme();
    accueil();
  };
  IC["o-jour"] = svg('<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>');
  IC["o-semaine"] = svg('<path d="M4 20V10"/><path d="M10 20V4"/><path d="M16 20v-7"/><path d="M22 20H2"/>');
  IC["o-profil"] = svg('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>');
  IC.retour = svg('<path d="M15 6l-6 6 6 6"/>');
  IC.chap = svg('<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h10"/>');
  IC.fleche = svg('<path d="M9 6l6 6-6 6"/>', ' class="chev"');
  IC.sortie = svg('<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"/>');

  /* ---------- « Ta semaine » : temps, réponses, cartes nouvelles et acquises, révisions à venir, cartes fragiles ----------
     Lu dans etat.temps (secondes par jour), etat.stats (journal par jour et par site, voir journal() du moteur) et
     etat.cartes (échéances). Repliable ; ouvert, il charge les cartes des 5 plus fragiles pour en montrer la question. */
  var semaineOuverte = false, JOURS_C = ["dim.", "lun.", "mar.", "mer.", "jeu.", "ven.", "sam."], JOURS_L = ["D", "L", "M", "M", "J", "V", "S"];
  function jourSem(d) { return ((d + 4) % 7 + 7) % 7; }   /* jour 0 = jeudi 1er janvier 1970 */
  function dateC(d) { try { return new Date(d * 864e5).toLocaleDateString("fr-FR", { day: "numeric", month: "short", timeZone: "UTC" }); } catch (x) { return ""; } }
  function hm(s) { var m = Math.round(s / 60); return m < 60 ? m + " min" : Math.floor(m / 60) + " h " + String(m % 60).padStart(2, "0"); }
  function pct(b, n) { return n ? Math.round(b / n * 100) : 0; }
  function semaine() {
    var d = aujourdhui(), st = etat.stats || {}, tps = etat.temps || {}, w = { jours: [], sec: 0, tot: { n: 0, b: 0, v: 0, a: 0 }, mats: [], prev: [] }, parM = {};
    for (var i = 6; i >= 0; i--) {
      var j = d - i, s = Math.round(+tps[j] || 0), x = st[j] || {};
      w.sec += s; w.jours.push({ j: j, s: s });
      Object.keys(x).forEach(function (site) {
        var m = MAT_DE[site]; if (!m) return;
        var p = parM[m.id] = parM[m.id] || { m: m, n: 0, b: 0, v: 0, a: 0 };
        ["n", "b", "v", "a"].forEach(function (c) { var v = +x[site][c] || 0; p[c] += v; w.tot[c] += v; });
      });
    }
    w.mats = Object.keys(parM).map(function (k) { return parM[k]; }).sort(function (a, b) { return b.n - a.n; });
    for (var k = 0; k < 7; k++) w.prev.push({ j: d + k, n: 0 });
    for (var id in etat.cartes) {
      var c = etat.cartes[id];
      if (MAT_DE[siteDe(id)] && c.b > 0) { var r = Math.max(0, c.due - d); if (r < 7) w.prev[r].n++; }   /* aujourd'hui : cartes en retard comprises */
    }
    w.aRevoir = w.prev.reduce(function (a, x) { return a + x.n; }, 0);
    return w;
  }
  /* les cartes les plus fragiles : déjà ratées, les plus difficiles d'abord */
  function fragiles(n) {
    return Object.keys(etat.cartes).filter(function (id) { var s = etat.cartes[id]; return MAT_DE[siteDe(id)] && s.b > 0 && (s.ko || 0) > 0; })
      .sort(function (a, b) { return fragilite(etat.cartes[b]) - fragilite(etat.cartes[a]); }).slice(0, n);
  }
  function barres(t, cls, label) {
    var max = Math.max.apply(null, t.map(function (x) { return x.v; }).concat([1]));
    return '<div class="sem-barres ' + cls + '" role="img" aria-label="' + esc(label) + '">' + t.map(function (x) {
      return '<div class="sem-j' + (x.auj ? ' auj' : '') + '"><span class="sem-v">' + esc(x.txt) + '</span><span class="sem-col"><i style="height:' + (x.v ? Math.max(8, Math.round(x.v / max * 100)) : 0) + '%"></i></span><small>' + esc(x.l) + '</small></div>';
    }).join("") + '</div>';
  }
  function semaineHTML(plein) {
    var w = semaine(), taux = w.tot.n ? pct(w.tot.b, w.tot.n) : null;
    var resume = [hm(w.sec), pluriel(w.tot.n, "réponse")].concat(taux === null ? [] : [taux + "\u00a0% justes"]).join(" · ");
    var h = plein ? '<section class="semaine plein"><div class="sem-tete"><span class="sem-t"><b>Ta semaine</b><small>' + esc(resume) + '</small></span></div><div class="sem-corps">'
      : '<details class="semaine"' + (semaineOuverte ? ' open' : '') + '><summary><span class="sem-t"><b>Ta semaine</b><small>' + esc(resume) + '</small></span>' + IC.chevron + '</summary><div class="sem-corps">';
    h += '<div class="sem-bloc"><div class="sem-tt"><b>Temps</b><span>' + hm(w.sec) + ' sur 7 jours</span></div>' +
      barres(w.jours.map(function (j, i) { var m = Math.round(j.s / 60); return { v: j.s, txt: j.s ? (m ? m : "<1") : "", l: JOURS_L[jourSem(j.j)], auj: i === 6 }; }), "temps",
        "Minutes par jour : " + w.jours.map(function (j) { return JOURS_C[jourSem(j.j)] + " " + Math.round(j.s / 60) + " min"; }).join(", ")) + '</div>';
    h += '<div class="sem-chiffres"><div><b>' + w.tot.n + '</b><span>réponses</span></div><div><b>' + (taux === null ? "—" : taux + "\u00a0%") + '</b><span>justes</span></div>' +
      '<div><b>' + w.tot.v + '</b><span>nouvelles</span></div><div><b>' + w.tot.a + '</b><span>acquises</span></div></div>';
    if (w.mats.length) h += '<ul class="sem-mats">' + w.mats.map(function (p) {
      var t = [pluriel(p.n, "réponse")]; if (p.n) t.push(pct(p.b, p.n) + "\u00a0% justes"); if (p.v) t.push(pluriel(p.v, "nouvelle")); if (p.a) t.push(pluriel(p.a, "acquise"));
      return '<li data-s="' + esc(p.m.sites[0]) + '"><span class="medaille" data-s="' + esc(p.m.sites[0]) + '">' + masc(p.m, p.n && p.b / p.n < .6 ? "triste" : "joie", 30) + '</span>' +
        '<span class="sem-mn"><b>' + esc(p.m.nom) + '</b><small>' + esc(t.join(" · ")) + '</small></span><span class="sem-jauge" aria-hidden="true"><i style="width:' + pct(p.b, p.n) + '%"></i></span></li>';
    }).join("") + '</ul>';
    h += '<div class="sem-bloc"><div class="sem-tt"><b>À revoir</b><span>' + pluriel(w.aRevoir, "carte") + ' dans les 7 prochains jours</span></div>' +
      barres(w.prev.map(function (x, i) { return { v: x.n, txt: x.n ? String(x.n) : "", l: i ? JOURS_L[jourSem(x.j)] : "auj.", auj: !i }; }), "prev",
        "Cartes à revoir : " + w.prev.map(function (x, i) { return (i ? JOURS_C[jourSem(x.j)] : "aujourd'hui") + " " + x.n; }).join(", ")) + '</div>';
    var fr = fragiles(5);
    if (fr.length) h += '<div class="sem-bloc"><div class="sem-tt"><b>Les plus fragiles</b><span>les cartes que tu rates le plus</span></div><ol class="sem-frag" id="sem-frag">' + fr.map(function (id) {
      var s = etat.cartes[id];
      return '<li data-id="' + esc(id) + '"><span class="ctx-m" data-s="' + esc(siteDe(id)) + '">' + bristol("", 24, "mini", siteDe(id)) + '</span><span class="sem-fq"><span class="sem-q">…</span><small>' +
        pluriel(s.ko || 0, "échec") + ' · ' + pluriel(s.ok || 0, "réussite") + '</small></span></li>';
    }).join("") + '</ol><button class="btn petit" data-a="fragiles">' + IC.cible + '<span>Revoir ' + (fr.length > 1 ? 'ces ' + fr.length + ' cartes' : 'cette carte') + '</span></button></div>';
    h += '<div class="sem-act"><button class="btn petit" data-a="copier-semaine">Copier le bilan</button><span class="sem-copie" aria-live="polite"></span></div>';
    return h + (plein ? '</div></section>' : '</div></details>');
  }
  function brancherSemaine() {
    if (ecran.querySelector(".semaine.plein")) return remplirFragiles();
    var d = ecran.querySelector("details.semaine");
    if (!d) return;
    d.addEventListener("toggle", function () { semaineOuverte = d.open; if (d.open) remplirFragiles(); });
    if (d.open) remplirFragiles();
  }
  function remplirFragiles() {
    var ol = ecran.querySelector("#sem-frag");
    if (!ol || ol.__rempli) return;
    var ids = [].map.call(ol.querySelectorAll("li"), function (li) { return li.getAttribute("data-id"); }), sites = [];
    ids.forEach(function (id) { if (sites.indexOf(siteDe(id)) < 0) sites.push(siteDe(id)); });
    chargerSites(sites, function () {
      var o = ecran.querySelector("#sem-frag"); if (!o) return;
      o.__rempli = true;
      o.querySelectorAll("li").forEach(function (li) {
        var k = CARTE[li.getAttribute("data-id")], q = li.querySelector(".sem-q"), t = k ? (k.qc || sansBalises(k.q)) : "Carte retirée du site";
        q.textContent = t.length > 110 ? t.slice(0, 107) + "…" : t;
      });
    }, function () {});
  }
  function fragilesAppli() {
    var ids = fragiles(5), sites = [];
    ids.forEach(function (id) { if (sites.indexOf(siteDe(id)) < 0) sites.push(siteDe(id)); });
    seanceSur(sites, "Chargement des cartes fragiles…", function () { demarrer("difficiles", null, ids.map(function (id) { return CARTE[id]; }).filter(Boolean)); });
  }
  /* le bilan en texte court, à envoyer à un parent */
  function texteSemaine() {
    var w = semaine(), d = aujourdhui(), L = ["Par cœur, ma semaine (du " + dateC(d - 6) + " au " + dateC(d) + ")"];
    L.push("Temps : " + hm(w.sec) + " (" + w.jours.map(function (j) { return JOURS_C[jourSem(j.j)] + " " + Math.round(j.s / 60); }).join(", ") + " min)");
    L.push("Réponses : " + w.tot.n + (w.tot.n ? ", dont " + pct(w.tot.b, w.tot.n) + " % justes" : ""));
    w.mats.forEach(function (p) { L.push("- " + p.m.nom + " : " + pluriel(p.n, "réponse") + (p.n ? ", " + pct(p.b, p.n) + " % justes" : "")); });
    L.push("Cartes nouvelles : " + w.tot.v + " ; devenues acquises : " + w.tot.a);
    L.push("À revoir dans les 7 prochains jours : " + pluriel(w.aRevoir, "carte"));
    L.push("Niveau " + niveau(etat.xp) + ", série de " + pluriel(serie(), "semaine"));
    return L.join("\n");
  }
  function copierSemaine() {
    var t = texteSemaine(), msg = ecran.querySelector(".sem-copie");
    function ok() { if (msg) msg.textContent = "Copié"; }
    function secours() {
      var a = document.createElement("textarea"), r = false;
      a.value = t; a.setAttribute("readonly", ""); a.style.cssText = "position:fixed;top:0;left:0;opacity:0";
      document.body.appendChild(a); a.select();
      try { r = document.execCommand("copy"); } catch (x) {}
      a.remove();
      if (r) ok(); else if (msg) msg.textContent = "Ce navigateur bloque la copie";
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok, secours); else secours();
  }

  /* ---------- rappel quotidien (même principe que Wordsmith) ----------
     (a) agenda : un événement quotidien de 15 minutes avec alarme, Google Agenda ou fichier .ics : le moyen fiable ;
     (b) notifications de l'appli (Chrome Android, appli installée) : la page écrit dans IndexedDB (par-coeur-rappel /
         kv / etat) l'état utile au service worker (actif, heure, dernier jour où la dose a été faite, cartes dues) ;
         sw.js (periodicsync) notifie au plus une fois par jour, après l'heure choisie, si la dose n'est pas faite ;
         appli ouverte, un minuteur de la page fait de même ;
     (c) pastille sur l'icône : le nombre de cartes à revoir.
     Le réglage est dans l'état synchronisé (etat.rappel = { heure, notif, agenda }). */
  var RAPPEL_TAG = "par-coeur-rappel", TITRE_RAPPEL = "Par cœur : ta dose du jour";
  function lireRappel() { return etat.rappel || { heure: "18:30", notif: false }; }
  function ecrireRappel(champs) { var r = etat.rappel = etat.rappel || { heure: "18:30", notif: false }; for (var c in champs) r[c] = champs[c]; enregistrer(); return r; }
  function rappelRegle() { var r = etat.rappel; return !!(r && (r.agenda || r.notif)); }
  var RappelDB = {
    ouvrir: function () {
      return new Promise(function (ok, ko) {
        if (!("indexedDB" in window)) return ko(new Error("pas d'IndexedDB"));
        var r = indexedDB.open("par-coeur-rappel", 1);
        r.onupgradeneeded = function () { r.result.createObjectStore("kv"); };
        r.onsuccess = function () { ok(r.result); };
        r.onerror = function () { ko(r.error); };
      });
    },
    ecrire: function (v) {
      return RappelDB.ouvrir().then(function (db) {
        return new Promise(function (ok) {
          var tx = db.transaction("kv", "readwrite");
          tx.objectStore("kv").get("etat").onsuccess = function (e) {
            v.notifie = (e.target.result || {}).notifie || 0;   /* jour de la dernière notification, tenu par le service worker */
            tx.objectStore("kv").put(v, "etat");
          };
          tx.oncomplete = function () { db.close(); ok(); };
          tx.onerror = function () { db.close(); ok(); };
        });
      }).catch(function () {});
    }
  };
  /* dernier jour où la dose du jour a été faite (à une minute près), dans la numérotation de la page */
  function doseFaiteLe() {
    var t = etat.temps || {}, but = dose() * 60 - 60, f = null;
    for (var d in t) if (+t[d] >= but && (f === null || +d > f)) f = +d;
    return f;
  }
  function doseFaite() { return doseFaiteLe() === aujourdhui(); }
  function duesToutes() { var d = aujourdhui(), n = 0; for (var id in etat.cartes) { var s = etat.cartes[id]; if (MAT_DE[siteDe(id)] && s.b > 0 && s.due <= d) n++; } return n; }
  function texteRappel(n) { return n > 0 ? "Dose du jour : " + pluriel(n, "carte à revoir", "cartes à revoir") : "Dose du jour pas encore faite"; }
  var tSynchro = 0, tLocal = 0;
  function synchroRappel() {
    clearTimeout(tSynchro);
    tSynchro = setTimeout(function () {
      var r = lireRappel(), f = doseFaiteLe(), n = duesToutes();
      /* jours réels pour le service worker (sans le décalage des tests) */
      RappelDB.ecrire({ actif: !!r.notif, heure: r.heure || "18:30", fait: f === null ? -1 : f - DECALAGE, dues: n, dose: dose() });
      pastille(n);
      planifierLocal(n);
    }, 250);
  }
  function pastille(n) {
    try {
      if (n > 0 && navigator.setAppBadge) navigator.setAppBadge(n).catch(function () {});
      else if (navigator.clearAppBadge) navigator.clearAppBadge().catch(function () {});
    } catch (x) {}
  }
  function minutesDe(h) { var p = (h || "18:30").split(":"); return (+p[0] || 0) * 60 + (+p[1] || 0); }
  /* appli ouverte (ou en arrière-plan) : un minuteur jusqu'à l'heure choisie */
  function planifierLocal(n) {
    clearTimeout(tLocal);
    var r = lireRappel();
    if (!r.notif || !("Notification" in window) || Notification.permission !== "granted" || !navigator.serviceWorker || doseFaite()) return;
    var now = new Date(), ms = (minutesDe(r.heure) - (now.getHours() * 60 + now.getMinutes())) * 6e4 - now.getSeconds() * 1000;
    if (ms < 0 || ms > 864e5) return;
    tLocal = setTimeout(function () {
      if (doseFaite()) return;
      navigator.serviceWorker.ready.then(function (reg) {
        reg.showNotification("Par cœur", { body: texteRappel(duesToutes()), icon: "icon-192.png", badge: "icon-192.png", tag: RAPPEL_TAG });
      }).catch(function () {});
    }, ms);
  }
  function debutRappel(heure) {
    var m = minutesDe(heure), d = new Date(), now = d.getHours() * 60 + d.getMinutes();
    if (m <= now) d.setDate(d.getDate() + 1);
    d.setHours(Math.floor(m / 60), m % 60, 0, 0);
    return d;
  }
  function horo(d) { function z(n) { return (n < 10 ? "0" : "") + n; } return d.getFullYear() + z(d.getMonth() + 1) + z(d.getDate()) + "T" + z(d.getHours()) + z(d.getMinutes()) + "00"; }
  function adresseAppli() { return new URL("./", location.href).href; }
  function detailRappel() { return "Quelques minutes de cartes : celles à revoir d'abord, puis des nouvelles. " + adresseAppli(); }
  function msgRappel(s) { var e = ecran.querySelector("#r-msg"); if (e) e.textContent = s; }
  function agendaGoogle() {
    var r = lireRappel(), a = debutRappel(r.heure), b = new Date(a.getTime() + 15 * 6e4), tz = "";
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (x) {}
    var u = "https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + encodeURIComponent(TITRE_RAPPEL) +
      "&details=" + encodeURIComponent(detailRappel()) + "&dates=" + horo(a) + "/" + horo(b) +
      (tz ? "&ctz=" + encodeURIComponent(tz) : "") + "&recur=" + encodeURIComponent("RRULE:FREQ=DAILY");
    ecrireRappel({ agenda: true });
    msgRappel("Google Agenda s'ouvre : enregistre l'événement, il reviendra chaque jour à " + (r.heure || "18:30"));
    var w = window.open(u, "_blank");
    if (w) { try { w.opener = null; } catch (x) {} } else location.href = u;
  }
  function agendaIcs() {
    var r = lireRappel(), a = debutRappel(r.heure);
    function ech(s) { return s.replace(/\\/g, "\\\\").replace(/;/g, "\;").replace(/,/g, "\\,"); }
    var maintenant = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var l = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Par coeur//Rappel//FR", "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
      "BEGIN:VEVENT", "UID:par-coeur-rappel-" + Date.now() + "@par-coeur", "DTSTAMP:" + maintenant, "DTSTART:" + horo(a), "DURATION:PT15M",
      "RRULE:FREQ=DAILY", "SUMMARY:" + ech(TITRE_RAPPEL), "DESCRIPTION:" + ech(detailRappel()), "URL:" + adresseAppli(),
      "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + ech(TITRE_RAPPEL), "TRIGGER:-PT0M", "END:VALARM",
      "END:VEVENT", "END:VCALENDAR"];
    var url = URL.createObjectURL(new Blob([l.join("\r\n") + "\r\n"], { type: "text/calendar" })), lien = document.createElement("a");
    lien.href = url; lien.download = "par-coeur-rappel.ics";
    document.body.appendChild(lien); lien.click(); lien.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
    ecrireRappel({ agenda: true });
    msgRappel("Fichier enregistré, ouvre-le pour ajouter le rappel à ton agenda");
  }
  function activerNotif(box) {
    if (!box.checked) {
      ecrireRappel({ notif: false });
      if (navigator.serviceWorker) navigator.serviceWorker.ready.then(function (reg) { if (reg.periodicSync) reg.periodicSync.unregister(RAPPEL_TAG).catch(function () {}); }).catch(function () {});
      msgRappel("Notifications coupées");
      return;
    }
    if (!("Notification" in window) || !navigator.serviceWorker) {
      box.checked = false;
      msgRappel("Ce navigateur ne gère pas les notifications, passe par l'agenda");
      return;
    }
    Promise.resolve(Notification.requestPermission()).then(function (p) {
      if (p !== "granted") {
        box.checked = false;
        msgRappel("Notifications refusées dans les réglages du navigateur. L'agenda reste possible");
        return;
      }
      var r = ecrireRappel({ notif: true });
      msgRappel("Notifications autorisées");
      navigator.serviceWorker.ready.then(function (reg) {
        reg.showNotification("Par cœur", { body: "Rappel activé : une notification vers " + (r.heure || "18:30") + " si ta dose du jour n'est pas faite", icon: "icon-192.png", badge: "icon-192.png", tag: RAPPEL_TAG }).catch(function () {});
        if (!reg.periodicSync) {
          msgRappel("Notifications autorisées, mais pas appli fermée sur ce navigateur : ajoute aussi l'agenda");
          return;
        }
        (navigator.permissions ? navigator.permissions.query({ name: "periodic-background-sync" }) : Promise.resolve({ state: "granted" }))
          .then(function (st) {
            if (st.state !== "granted") throw new Error("refus");
            return reg.periodicSync.register(RAPPEL_TAG, { minInterval: 6 * 3600 * 1000 }).then(function () {
              msgRappel("Notifications activées. Le téléphone choisit le moment exact, l'agenda est plus précis");
            });
          })
          .catch(function () {
            msgRappel("Notifications autorisées. Pour les recevoir appli fermée, installe Par cœur sur l'écran d'accueil (Chrome, Android) ou passe par l'agenda");
          });
      }).catch(function () {});
    });
  }
  function rappelHTML() {
    var r = lireRappel(), notifOk = "Notification" in window;
    return '<div class="ap-rappel" id="rappel"><b class="ap-r-t">Rappel quotidien</b>' +
      '<label class="champ">Heure du rappel<input type="time" data-a="r-heure" value="' + esc(r.heure || "18:30") + '"></label>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="r-google">Ajouter à Google Agenda</button><button class="btn petit" data-a="r-ics">Autre agenda (iPhone…)</button></div>' +
      (notifOk ? '<label class="ligne"><input type="checkbox" data-a="r-notif"' + (r.notif && Notification.permission === "granted" ? ' checked' : '') + '> Notifications de l\'appli</label>' : '') +
      '<p class="ap-r-n" id="r-msg" aria-live="polite">' + (notifOk ? "Sur Android, appli installée : une notification si la dose du jour n'est pas faite" : "") + '</p></div>';
  }
  function brancherRappel() {
    var h = ecran.querySelector("[data-a=r-heure]"), n = ecran.querySelector("[data-a=r-notif]");
    if (h) h.onchange = function () { if (/^\d\d:\d\d$/.test(h.value)) { ecrireRappel({ heure: h.value }); msgRappel("Heure enregistrée : " + h.value + ". Change-la aussi dans ton agenda"); } };
    if (n) n.onchange = function () { activerNotif(n); };
  }
  /* bouton du bilan « Régler un rappel quotidien » : retour à l'accueil, sur le réglage */
  var APPLI_RAPPEL = function () {
    accueil();
    setTimeout(function () { var e = ecran.querySelector("#rappel"); if (e) e.scrollIntoView({ behavior: reduit ? "auto" : "smooth", block: "center" }); }, 80);
  };

  var CSS = ":host{all:initial}\n*,*::before,*::after{box-sizing:border-box}\n.voile{position:fixed;inset:0;z-index:2147483000;display:none;flex-direction:column;background:var(--fond2);color:var(--encre);\nfont-family:var(--f-texte);font-size:16px;line-height:1.45;-webkit-text-size-adjust:100%;\nbackground-image:radial-gradient(color-mix(in srgb,var(--encre) 9%,transparent) 1.2px,transparent 1.3px);background-size:22px 22px}\n.voile.on{display:flex}\nbutton,input,summary{font:inherit;color:inherit}\nbutton{cursor:pointer}\n:focus-visible{outline:3px solid var(--acc);outline-offset:2px}\nsmall{font-size:.82em}\n.annonce{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}\n.barre{flex:none;display:flex;align-items:center;gap:12px;padding:10px 14px;padding-top:max(10px,env(safe-area-inset-top));background:var(--fond);border-bottom:2.5px solid var(--trait)}\n.rond{flex:none;width:40px;height:40px;border-radius:50%;border:2.5px solid var(--trait);background:var(--fond);display:grid;place-items:center;box-shadow:0 3px 0 var(--trait);padding:0}\n.rond:active{transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.rond svg{width:20px;height:20px}\n.b-titre{display:flex;flex-direction:column;line-height:1.15;min-width:0}\n.b-titre b{font-family:var(--f-titre);font-size:1.15rem}\n.b-titre span{font-size:.8rem;color:var(--encre2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.pastilles{margin-left:auto;display:flex;gap:8px;flex:none}\n.pastille{display:inline-flex;align-items:center;gap:4px;padding:4px 10px;border:2px solid var(--trait);border-radius:999px;background:var(--fond);font-weight:800;font-size:.85rem}\n.pastille svg{width:16px;height:16px;color:#F06A2A}\n.pastille.niv{background:var(--acc);color:var(--sur-acc)}\n.prog{flex:1;height:14px;border:2.5px solid var(--trait);border-radius:999px;background:var(--fond);overflow:hidden}\n.prog i{display:block;height:100%;background:var(--acc);border-radius:999px;transition:width .35s ease}\n.combo{flex:none;display:none;align-items:center;gap:3px;font-weight:900;color:#F06A2A}\n.combo.on{display:inline-flex}\n.combo svg{width:18px;height:18px}\n.ecran{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:18px 16px 150px;-webkit-overflow-scrolling:touch}\n.ecran>*{max-width:640px;margin-left:auto;margin-right:auto}\n.vide{text-align:center;padding:60px 10px;color:var(--encre2)}\n.vide .bristol{margin:0 auto 14px}\n.muted{color:var(--encre2)}\n.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:10px 18px;border:2.5px solid var(--trait);border-radius:16px;\nbackground:var(--fond);color:var(--encre);font-weight:800;font-size:1rem;box-shadow:0 4px 0 var(--trait);text-align:left;transition:transform .08s,box-shadow .08s}\n.btn:active:not(:disabled){transform:translateY(3px);box-shadow:0 1px 0 var(--trait)}\n.btn:disabled{opacity:.55;cursor:default}\n.btn.acc{background:var(--acc);color:var(--sur-acc)}\n.btn.ok{background:var(--vert);color:var(--fond)}\n.btn.ko{background:var(--fond);color:var(--rouge)}\n.btn.large{flex:1}\n.btn.petit{min-height:40px;font-size:.88rem;padding:6px 12px;box-shadow:0 3px 0 var(--trait)}\n.btn.grand{width:100%;justify-content:flex-start;min-height:64px;font-size:1.08rem}\n.btn.grand svg{width:26px;height:26px;flex:none}\n.btn.grand small{display:block;font-weight:600;font-size:.8rem;opacity:.85;margin-top:1px}\n.ligne-btn{display:flex;gap:10px;flex-wrap:wrap}\n.tete{display:flex;align-items:flex-end;gap:12px;margin:4px auto 18px}\n.tete .bristol{flex:none}\n.bulle{position:relative;flex:1;background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;padding:12px 14px;box-shadow:0 4px 0 var(--trait);font-weight:600;font-size:.95rem;margin-bottom:26px}\n.bulle::before{content:\"\";position:absolute;left:-11px;bottom:16px;width:18px;height:18px;background:var(--fond);border-left:2.5px solid var(--trait);border-bottom:2.5px solid var(--trait);transform:rotate(45deg)}\n.actions{display:flex;flex-direction:column;gap:12px}\n.ailleurs{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:.85rem}\n.ailleurs b{width:100%;color:var(--encre2);font-weight:700}\n.ailleurs a{color:var(--encre);font-weight:800;text-decoration:none;border:2px solid var(--trait);border-radius:999px;padding:4px 11px;background:var(--fond)}\n.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:18px}\n.stats div{background:var(--fond);border:2.5px solid var(--trait);border-radius:14px;padding:8px 6px;text-align:center;box-shadow:0 3px 0 var(--trait)}\n.stats b{display:block;font-family:var(--f-titre);font-size:1.5rem;line-height:1.1}\n.stats span{font-size:.75rem;color:var(--encre2);font-weight:600}\n.sec{font-family:var(--f-titre);font-size:1.3rem;margin:30px auto 12px}\n.unite{background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;margin-bottom:12px;box-shadow:0 4px 0 var(--trait);overflow:hidden}\n.u-tete{display:flex;align-items:center;gap:12px;width:100%;padding:12px 14px;background:none;border:0;text-align:left}\n.u-t{flex:1;min-width:0;display:flex;flex-direction:column}\n.u-t b{font-size:1rem;line-height:1.25}\n.u-t small{color:var(--encre2);font-weight:600}\n.u-jauge{flex:none;position:relative;width:54px;height:10px;border:2px solid var(--trait);border-radius:999px;overflow:hidden;background:var(--fond2)}\n.u-jauge i{position:absolute;left:0;top:0;bottom:0;background:color-mix(in srgb,var(--acc) 40%,var(--fond))}\n.u-jauge i.a{background:var(--acc)}\n.chev{width:20px;height:20px;flex:none;transition:transform .2s}\n.ouverte .chev{transform:rotate(180deg)}\n.noeuds{display:none;list-style:none;margin:0;padding:6px 14px 18px}\n.ouverte .noeuds{display:block}\n.u-act{display:none;flex-wrap:wrap;gap:8px;padding:2px 14px 4px}\n.ouverte .u-act{display:flex}\n.u-act .btn{gap:6px}\n.u-act .btn svg{width:18px;height:18px;flex:none}\n.noeuds li{display:flex;align-items:center;gap:12px;margin:10px 0 10px calc(var(--dx) + 66px);max-width:100%}\n.noeud{flex:none;width:58px;height:58px;border-radius:50%;border:3px solid var(--trait);background:var(--fond2);box-shadow:0 5px 0 var(--trait);font-family:var(--f-titre);font-weight:800;font-size:1.25rem;display:grid;place-items:center;padding:0}\n.noeud:active{transform:translateY(3px);box-shadow:0 2px 0 var(--trait)}\n.noeud svg{width:28px;height:28px}\n.noeud.fait{background:color-mix(in srgb,var(--acc) 35%,var(--fond))}\n.noeud.acq{background:#F2C14E;color:#3b2a00}\n.noeud.prochain{background:var(--acc);color:var(--sur-acc)}\n.n-t{font-size:.88rem;font-weight:700;line-height:1.25;min-width:0}\n.n-t small{display:block;font-weight:600;color:var(--encre2)}\n@media (max-width:420px){.noeuds li{margin-left:calc((var(--dx) + 66px) * .45)}}\n.profil{background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;padding:14px;box-shadow:0 4px 0 var(--trait);display:flex;flex-direction:column;gap:12px}\n.p-niv{display:flex;align-items:center;gap:12px}\n.p-niv>div:last-child{flex:1;min-width:0}\n.p-niv small{color:var(--encre2);font-weight:600}\n.jauge{height:14px;border:2.5px solid var(--trait);border-radius:999px;background:var(--fond2);overflow:hidden;margin:6px 0 4px}\n.jauge i{display:block;height:100%;background:var(--acc);transition:width 1s cubic-bezier(.2,.8,.2,1)}\n.ligne{display:flex;align-items:center;gap:10px;font-weight:700}\n.ligne input{width:20px;height:20px;accent-color:var(--acc)}\ndetails summary{cursor:pointer;font-weight:800}\ndetails p{font-size:.9rem;color:var(--encre2)}\n.alerte{color:var(--rouge);font-weight:700;font-size:.9rem}\n.compte-pq{border-top:2px dashed color-mix(in srgb,var(--encre) 20%,transparent);padding-top:12px}\n.cpt-tete{display:flex;gap:12px;align-items:flex-start}\n.cpt-g{width:22px;height:22px;flex:none}\n.cpt-tete .cpt-g{width:30px;height:30px;margin-top:2px}\n.cpt-titre{display:block;font-weight:800}\n.cpt-txt{margin:3px 0 0;font-size:.88rem;color:var(--encre2)}\n.cpt-liste{margin:8px 0;padding-left:1.2em;font-size:.88rem;color:var(--encre2)}\n.cpt-liste li{margin:4px 0}\n.cpt-lien{color:var(--acc-fonce);font-weight:700}\n.cpt-avatar{flex:none;width:38px;height:38px;border-radius:50%;border:2.5px solid var(--trait);background:var(--acc);color:var(--sur-acc);display:grid;place-items:center;font-weight:900}\n.cpt-avatar{overflow:hidden}\n.cpt-avatar img{width:100%;height:100%;object-fit:cover;display:block}\n.cpt-edit{display:flex;gap:14px;align-items:center;margin-top:10px}\n.cpt-edit .cpt-act{margin-top:0;flex:1}\n.cpt-grand{width:72px;height:72px;font-size:1.6rem}\n.cpt-champ{display:flex;flex-direction:column;gap:4px;margin-top:12px;font-weight:800;font-size:.88rem}\n.cpt-champ input{font:inherit;font-weight:600;font-size:1rem;padding:10px 12px;border:2.5px solid var(--trait);border-radius:12px;background:var(--fond2);color:var(--encre)}\n.cpt-etat{margin:10px 0 0;font-size:.85rem;font-weight:700}\n.cpt-hl{color:var(--rouge)}\n.cpt-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}\n.cpt-btn{display:inline-flex;align-items:center;gap:8px;min-height:42px;padding:6px 14px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond);color:var(--encre);font-weight:800;font-size:.9rem;box-shadow:0 3px 0 var(--trait)}\n.cpt-btn:active:not(:disabled){transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.cpt-btn:disabled{opacity:.55}\n.cpt-prim{background:var(--fond);border-color:var(--trait)}\n.cpt-danger{color:var(--rouge);margin-top:8px}\n.cpt-plus{margin-top:10px}\n.cpt-plus summary{font-size:.85rem;color:var(--encre2);font-weight:700}\n.cpt-err{margin:10px 0 0;color:var(--rouge);font-weight:700;font-size:.88rem}\n.etape{font-size:.78rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--encre2);margin-bottom:10px}\n.carte{background:var(--fond);border:2.5px solid var(--trait);border-radius:20px;padding:16px;box-shadow:0 5px 0 var(--trait)}\n.ctx{font-size:.75rem;font-weight:800;color:var(--acc-fonce);text-transform:uppercase;letter-spacing:.04em;margin-bottom:8px}\n.q{font-family:var(--f-titre);font-size:1.3rem;line-height:1.3;font-weight:700}\n.qq{margin:8px 0 0;color:var(--encre2);font-weight:600}\n.r{margin-top:14px}\n.decouvre .r{margin-top:12px}\n.x{margin-top:12px;font-size:.93rem}\n.x-pli{margin-top:12px}\n.x-pli summary{font-size:.9rem;color:var(--encre2)}\n.astuce{font-size:.85rem;color:var(--encre2);text-align:center;margin:14px auto}\n.opts{display:flex;flex-direction:column;gap:10px;margin-top:16px}\n.opt{display:flex;align-items:center;gap:12px;width:100%;padding:10px 12px;border:2.5px solid var(--trait);border-radius:16px;background:var(--fond);box-shadow:0 4px 0 var(--trait);text-align:left;min-height:56px}\n.opt:active:not(:disabled){transform:translateY(3px);box-shadow:0 1px 0 var(--trait)}\n.opt:disabled{cursor:default}\n.opt .lettre{flex:none;width:30px;height:30px;border-radius:9px;border:2px solid var(--trait);display:grid;place-items:center;font-weight:900;font-size:.85rem}\n.o-r{flex:1;min-width:0;overflow-x:auto}\n.opt.bien{background:color-mix(in srgb,var(--vert) 18%,var(--fond));border-color:var(--vert)}\n.opt.bien .lettre{background:var(--vert);color:var(--fond);border-color:var(--vert)}\n.opt.faux{background:color-mix(in srgb,var(--rouge) 14%,var(--fond));border-color:var(--rouge)}\n.opt.faux .lettre{background:var(--rouge);color:var(--fond);border-color:var(--rouge)}\n.pied{position:fixed;left:0;right:0;bottom:0;z-index:2;padding:12px 16px;padding-bottom:max(14px,env(safe-area-inset-bottom));background:var(--fond);border-top:2.5px solid var(--trait)}\n.pied>*{max-width:640px;margin-left:auto;margin-right:auto}\n.pied.ok{background:color-mix(in srgb,var(--vert) 16%,var(--fond))}\n.pied.ko{background:color-mix(in srgb,var(--rouge) 12%,var(--fond))}\n.retour{margin-bottom:10px;max-height:42vh;overflow-y:auto}\n.retour .pq-ctx{margin-top:8px}\n.retour .r{margin-top:6px}\n.r-tete{display:flex;align-items:center;gap:10px}\n.r-tete b{font-family:var(--f-titre);font-size:1.2rem}\n.retour.ok b{color:var(--vert)}\n.retour.ko b{color:var(--rouge)}\n.retour .x{font-size:.88rem}\n.pq-ctx{margin:0;color:var(--encre2);font-size:.88rem}\n.revient{margin-top:16px;text-align:left}\n.revient ul{margin:6px 0 0;padding-left:1.2em;font-size:.92rem}\n.cit{margin:12px 0 0;padding:12px 14px;border-left:4px solid var(--acc);background:color-mix(in srgb,var(--acc) 7%,var(--fond));border-radius:0 12px 12px 0;font-size:1.02rem;line-height:1.9;font-style:italic}\n.cit.trous{font-style:normal}\n.trou{display:inline-block;min-width:4.2em;min-height:1.7em;padding:0 8px;margin:0 2px;vertical-align:baseline;border:0;border-bottom:3px solid var(--acc);border-radius:6px 6px 0 0;background:color-mix(in srgb,var(--acc) 12%,var(--fond));font:inherit;font-weight:800;color:var(--encre);line-height:1.5}\n.trou.plein{background:color-mix(in srgb,var(--acc) 22%,var(--fond))}\n.trou.juste{border-color:var(--vert);background:color-mix(in srgb,var(--vert) 18%,var(--fond))}\n.trou.faux{border-color:var(--rouge);background:color-mix(in srgb,var(--rouge) 14%,var(--fond));text-decoration:line-through}\n.corr{font-weight:800;color:var(--vert);margin-left:4px}\n.tuiles{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;justify-content:center}\n.tuile{padding:8px 13px;border:2.5px solid var(--trait);border-radius:12px;background:var(--fond);box-shadow:0 3px 0 var(--trait);font-weight:800;font-size:.98rem}\n.tuile:active:not(:disabled){transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.tuile:disabled{opacity:.25;box-shadow:none}\n.pts{margin:10px 0 0;padding-left:1.2em}\n.pts li{margin:5px 0}\n.pts.coche{list-style:none;padding:0}\n.pts.coche label{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;border:2px solid color-mix(in srgb,var(--encre) 18%,transparent);border-radius:12px;margin:6px 0;cursor:pointer}\n.pts.coche input{width:20px;height:20px;flex:none;margin-top:2px;accent-color:var(--vert)}\n.pts.coche label:has(input:checked){border-color:var(--vert);background:color-mix(in srgb,var(--vert) 10%,var(--fond))}\n.ordre-el{display:flex;align-items:center;gap:12px;width:100%;padding:10px 12px;border:2.5px solid var(--trait);border-radius:16px;background:var(--fond);box-shadow:0 4px 0 var(--trait);text-align:left;min-height:54px;font-weight:700}\n.ordre-el .rang{flex:none;width:30px;height:30px;border-radius:50%;border:2px dashed var(--trait);display:grid;place-items:center;font-weight:900}\n.ordre-el.choisi .rang{border-style:solid;background:var(--acc);color:var(--sur-acc)}\n.ordre-corr{margin:8px 0 0;padding-left:1.3em;font-size:.92rem}\n.ordre-corr li{margin:4px 0}\n.relier{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}\n.relier .col{display:flex;flex-direction:column;gap:10px}\n.rel{flex:1 0 auto;padding:10px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond);box-shadow:0 3px 0 var(--trait);font-weight:700;font-size:.88rem;line-height:1.3;text-align:left;min-height:56px}\n.rel.sel{background:color-mix(in srgb,var(--acc) 20%,var(--fond));border-color:var(--acc)}\n.rel.paire{--c:hsl(calc(140 + var(--n,0) * 55) 55% 45%);border-color:var(--c);background:color-mix(in srgb,var(--c) 16%,var(--fond));box-shadow:none;opacity:.85}\n.rel.non{border-color:var(--rouge)}\n.fr-pli{margin-top:10px;font-size:.92rem}\n.fr-pli summary{cursor:pointer;font-weight:800;color:var(--encre2)}\n.fr-pli .fr{margin-top:6px;color:var(--encre2)}\n.flash.inv .q{font-weight:600}\n.tape{margin:14px 0 0}\n.saisie{display:block;width:100%;min-height:52px;padding:10px 14px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond2);color:var(--encre);\nfont:inherit;font-size:1.12rem;font-weight:700;-webkit-appearance:none;appearance:none;box-shadow:inset 0 3px 0 color-mix(in srgb,var(--encre) 7%,transparent)}\n.saisie::placeholder{color:var(--encre2);opacity:.8;font-weight:600}\n.saisie:focus{outline:3px solid var(--acc);outline-offset:2px}\n.saisie[readonly]{outline:0}\n.saisie.juste{border-color:var(--vert);background:color-mix(in srgb,var(--vert) 14%,var(--fond))}\n.saisie.presque{border-color:var(--vert);border-style:dashed;background:color-mix(in srgb,var(--vert) 8%,var(--fond))}\n.saisie.faux{border-color:var(--rouge);background:color-mix(in srgb,var(--rouge) 9%,var(--fond));text-decoration:line-through;text-decoration-color:var(--rouge);text-decoration-thickness:2px}\n#rep>.pq-ctx{margin:12px 0 0}\n#rep>.pq-ctx+.r{margin-top:4px}\n@media (prefers-reduced-motion:no-preference){\n.rel.non{animation:secoueBtn .35s}\n@keyframes secoueBtn{25%,75%{transform:translateX(-4px)}50%{transform:translateX(4px)}}\n.rel.paire,.trou.plein{animation:pop .3s}\n.saisie.faux{animation:secoueBtn .35s}\n.saisie.juste,.saisie.presque{animation:pop .3s}\n}\n.bilan{text-align:center}\n.bilan .bristol{margin:0 auto}\n.bilan h1{font-family:var(--f-titre);font-size:1.8rem;margin:8px 0 4px}\n.gains{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:18px 0}\n.gain{border:2.5px solid var(--trait);border-radius:14px;overflow:hidden;box-shadow:0 3px 0 var(--trait);background:var(--fond)}\n.gain>span{display:block;font-size:.66rem;font-weight:900;letter-spacing:.05em;padding:4px 2px;color:#fff}\n.gain b{display:flex;align-items:center;justify-content:center;gap:4px;font-size:1.35rem;padding:8px 2px;font-family:var(--f-titre)}\n.gain b svg{width:20px;height:20px}\n.g1>span{background:#E0A800}.g1 b svg{color:#E0A800}\n.g2>span{background:var(--vert);color:var(--fond)}\n.g3>span{background:#F06A2A}.g3 b svg{color:#F06A2A}\n.niv-l{display:flex;justify-content:space-between;gap:10px;font-size:.9rem}\n.niv-l span{color:var(--encre2);font-weight:700}\n.niveau-up{position:fixed;inset:0;z-index:5;display:grid;place-items:center;background:color-mix(in srgb,var(--encre) 55%,transparent);padding:20px}\n.nu-carte{background:var(--fond);border:3px solid var(--trait);border-radius:24px;padding:22px;text-align:center;box-shadow:0 6px 0 var(--trait);max-width:340px;width:100%}\n.nu-carte .bristol{margin:0 auto}\n.nu-n{font-family:var(--f-titre);font-size:3.4rem;line-height:1;color:var(--acc)}\n.nu-t{font-weight:800}\n.r .fx-eq,.x .fx-eq{margin:0}\n.o-r .fx-eq{font-size:1.15rem;padding:10px 8px;border-radius:9px}\n.r .fx-u,.o-r .fx-u{font-size:1.05rem;padding:4px 10px}\n.pq-fx{background:none!important;border:0!important;box-shadow:none!important;padding:0!important}\n.bristol{display:block;line-height:0}\n.bristol svg{width:100%;height:auto;overflow:visible}\n.b-ombre{fill:color-mix(in srgb,var(--encre) 18%,transparent)}\n.b-fiche{fill:#FFFDF6;stroke:var(--trait);stroke-width:3}\n.b-bandeau{fill:var(--acc);stroke:var(--trait);stroke-width:3;stroke-linejoin:round}\n.b-ligne{stroke:color-mix(in srgb,var(--acc) 55%,#9fb6d6);stroke-width:2;fill:none;stroke-linecap:round}\n.b-trou{fill:var(--fond2);stroke:var(--trait);stroke-width:2}\n.b-bras{fill:none;stroke:var(--trait);stroke-width:5;stroke-linecap:round}\n.b-pied{fill:var(--trait)}\n.b-pup{fill:var(--trait)}\n.b-joue{fill:#FF8FA3;opacity:.55}\n.b-bouche{fill:none;stroke:var(--trait);stroke-width:2.6;stroke-linecap:round}\n.b-ouverte{fill:#7a2230;stroke:var(--trait);stroke-width:2.2}\n.b-yeux-joie,.b-yeux-dort{fill:none;stroke:var(--trait);stroke-width:2.8;stroke-linecap:round;display:none}\n.b-ouverte,.b-moue,.b-zzz,.b-crayon,.b-fete{display:none}\n.b-zzz text{font:900 13px/1 system-ui,sans-serif;fill:var(--encre2)}\n.bristol.joie .b-yeux{display:none}.bristol.joie .b-yeux-joie{display:inline}\n.bristol.joie .b-sourire{display:none}.bristol.joie .b-ouverte{display:inline}\n.bristol.triste .b-sourire{display:none}.bristol.triste .b-moue{display:inline}\n.bristol.dort .b-yeux{display:none}.bristol.dort .b-yeux-dort,.bristol.dort .b-zzz{display:inline}\n.bristol.fete .b-crayon,.tete .bristol .b-crayon,.bristol.fete .b-fete,.tete .bristol .b-fete{display:inline}\n.bristol.mini{flex:none}\n.confettis{position:fixed;inset:0;pointer-events:none;z-index:6;overflow:hidden}\n.confettis i{position:absolute;top:-20px;left:var(--x);width:9px;height:14px;border-radius:2px;animation:tombe var(--d) var(--t) cubic-bezier(.25,.6,.45,1) forwards}\n@keyframes tombe{to{transform:translate(var(--dx),110vh) rotate(var(--r))}}\n.xp-vol{position:fixed;z-index:6;transform:translate(-50%,0);font-weight:900;color:#E0A800;pointer-events:none;animation:vole 1.2s ease-out forwards;text-shadow:0 2px 0 var(--fond)}\n@keyframes vole{to{transform:translate(-50%,-60px);opacity:0}}\n@media (prefers-reduced-motion:no-preference){\n.voile.entre{animation:entre .32s cubic-bezier(.2,.9,.3,1.1)}\n@keyframes entre{from{opacity:0;transform:translateY(24px) scale(.98)}}\n.flotte svg{animation:flotte 3.2s ease-in-out infinite}\n@keyframes flotte{50%{transform:translateY(-5px) rotate(-2deg)}}\n.b-yeux{animation:cligne 4.5s infinite;transform-origin:60px 70px}\n@keyframes cligne{0%,94%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}\n.saute svg{animation:saute .55s cubic-bezier(.3,1.6,.5,1)}\n@keyframes saute{40%{transform:translateY(-12px) scale(1.06)}}\n.secoue svg{animation:secoue .45s}\n@keyframes secoue{20%,60%{transform:translateX(-5px) rotate(-4deg)}40%,80%{transform:translateX(5px) rotate(4deg)}}\n.fete svg{animation:fete 1s cubic-bezier(.3,1.5,.5,1) 2}\n@keyframes fete{30%{transform:translateY(-16px) rotate(-6deg)}60%{transform:translateY(0) rotate(5deg)}}\n.noeud.prochain{animation:pulse 1.8s ease-in-out infinite}\n@keyframes pulse{50%{box-shadow:0 5px 0 var(--trait),0 0 0 9px color-mix(in srgb,var(--acc) 25%,transparent)}}\n.flash.tourne{animation:tourne .38s ease-out}\n@keyframes tourne{0%{transform:perspective(700px) rotateY(0)}50%{transform:perspective(700px) rotateY(80deg)}100%{transform:perspective(700px) rotateY(0)}}\n.combo.pop{animation:pop .35s cubic-bezier(.3,1.7,.5,1)}\n@keyframes pop{50%{transform:scale(1.35)}}\n.ouverte .noeuds li{animation:monte .35s both}\n.ouverte .noeuds li:nth-child(2){animation-delay:.04s}.ouverte .noeuds li:nth-child(3){animation-delay:.08s}.ouverte .noeuds li:nth-child(4){animation-delay:.12s}\n.ouverte .noeuds li:nth-child(5){animation-delay:.16s}.ouverte .noeuds li:nth-child(n+6){animation-delay:.2s}\n@keyframes monte{from{opacity:0;translate:0 10px}}\n.carte,.opts .opt,.retour{animation:monte .3s both}\n.opts .opt:nth-child(2){animation-delay:.05s}.opts .opt:nth-child(3){animation-delay:.1s}.opts .opt:nth-child(4){animation-delay:.15s}\n.nu-carte{animation:entre .4s cubic-bezier(.3,1.5,.5,1)}\n.jauge i,.prog i{transition-duration:1s}\n.pc-fantome,.pc-fantome *{animation:none!important;transition:none!important}\n.ecran.arrive>:not(.pied):not(.ap-nav):not(.ap-go):not(.ap-cale){animation:arrive .34s cubic-bezier(.2,.8,.2,1) both}\n.ecran.arrive-r>:not(.pied):not(.ap-nav):not(.ap-go):not(.ap-cale){animation:arrive-r .34s cubic-bezier(.2,.8,.2,1) both}\n.ecran.arrive>:nth-child(2),.ecran.arrive-r>:nth-child(2){animation-delay:.04s}\n.ecran.arrive>:nth-child(3),.ecran.arrive-r>:nth-child(3){animation-delay:.08s}\n.ecran.arrive>:nth-child(4),.ecran.arrive-r>:nth-child(4){animation-delay:.12s}\n.ecran.arrive>:nth-child(n+5),.ecran.arrive-r>:nth-child(n+5){animation-delay:.16s}\n@keyframes arrive{from{opacity:0;transform:translateX(24px)}}\n@keyframes arrive-r{from{opacity:0;transform:translateX(-24px)}}\n.voile.sort{animation:sort .22s cubic-bezier(.4,0,1,1) both;pointer-events:none}\n@keyframes sort{to{opacity:0;transform:translateY(20px) scale(.985)}}\n}\n:host{\n--ligne:var(--ap-ligne);--doux:var(--ap-doux);--ombre:var(--ap-ombre);--ombre2:var(--ap-ombre2);\n--ink:var(--encre);--ink-2:var(--encre2);--surface:var(--fond);--line:var(--ligne);--orange:#E45C10;--orange-deep:var(--ap-orange-fonce);\n--graphite:#241C2E;--halo:color-mix(in srgb,#E45C10 14%,var(--fond));--code:color-mix(in srgb,var(--encre) 6%,var(--fond));--shadow:none;--ko:var(--rouge);\n--f-mono:ui-monospace,\"SF Mono\",Menlo,Consolas,monospace;--prusse:var(--ap-prusse)\n}\n.voile{background:var(--fond2);background-image:none;font-size:16px}\n.voile::before{content:\"\";position:fixed;inset:-20% -20% auto;height:70vh;pointer-events:none;z-index:0;opacity:var(--ap-aurore-o);\nbackground:radial-gradient(40% 50% at 12% 30%,#E45C1033,transparent 70%),radial-gradient(35% 45% at 35% 10%,#2A5BD733,transparent 70%),\nradial-gradient(35% 45% at 58% 26%,#3E9B4F33,transparent 70%),radial-gradient(35% 45% at 80% 8%,#D4A24C3a,transparent 70%),\nradial-gradient(40% 50% at 95% 34%,#C2255C2e,transparent 70%)}\n.voile.seance::before{opacity:calc(var(--ap-aurore-o) * .45)}\n.barre,.ecran,.pied{position:relative;z-index:1}\n.pied{position:fixed}\n:focus-visible{outline:3px solid var(--acc);outline-offset:2px;border-radius:10px}\n.barre{background:color-mix(in srgb,var(--fond2) 82%,transparent);border-bottom:1px solid var(--ligne);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);gap:10px;min-height:58px}\n.logo{flex:none;width:34px;height:34px}\n.logo svg{width:100%;height:100%;display:block}\n.lg-a{fill:var(--ap-logo-a)}.lg-b{fill:var(--fond);stroke:var(--encre);stroke-width:2.2}.lg-c{fill:var(--acc)}\n.b-titre b{font-family:var(--f-titre);font-weight:800;font-size:1.2rem;letter-spacing:-.01em}\n.b-titre span{font-size:.74rem;letter-spacing:.04em;text-transform:uppercase;font-weight:700}\n@media (max-width:374px){.barre{gap:6px;padding-left:10px;padding-right:10px}.b-titre span{font-size:.66rem;letter-spacing:.02em}}\n.rond{border:1px solid var(--ligne);box-shadow:var(--ombre);background:var(--fond)}\n.rond:active{transform:scale(.94);box-shadow:none}\n.pastille{border:1px solid var(--ligne);background:var(--fond);font-weight:800;box-shadow:none}\n.pastille svg{color:#FF6A3D}\n.pastille.niv{background:var(--encre);color:var(--fond2);border-color:var(--encre)}\n.prog{border:0;height:10px;background:color-mix(in srgb,var(--encre) 10%,transparent)}\n.prog i{background:linear-gradient(90deg,var(--acc),color-mix(in srgb,var(--acc) 55%,#FFB86B))}\n.btn{border:1px solid var(--ligne);border-radius:16px;box-shadow:var(--ombre);background:var(--fond);font-weight:700;transition:transform .12s,box-shadow .12s,background .2s}\n.btn:active:not(:disabled){transform:scale(.97);box-shadow:none}\n.btn.acc{border-color:transparent;background:linear-gradient(135deg,var(--acc),color-mix(in srgb,var(--acc) 72%,#7A3CF0));color:var(--sur-acc);box-shadow:0 10px 24px -12px color-mix(in srgb,var(--acc) 85%,transparent)}\n.btn.ok{background:var(--vert);border-color:transparent;color:var(--ap-sur-vert)}\n.btn.ko{background:var(--fond);color:var(--rouge);border-color:color-mix(in srgb,var(--rouge) 45%,var(--ligne))}\n.btn.petit{box-shadow:none}\n.btn.grand{border-radius:20px}\n.btn.grand small{font-weight:600}\n.ligne-btn{gap:8px}\n.ap-tete{margin:2px auto 16px}\n.menagerie{display:flex;justify-content:space-between;align-items:flex-end;gap:2px;padding:6px 4px 0;position:relative}\n.menagerie::after{content:\"\";position:absolute;left:2%;right:2%;bottom:-2px;height:10px;border-radius:50%;background:radial-gradient(closest-side,color-mix(in srgb,var(--encre) 14%,transparent),transparent)}\n.mg{flex:1;display:flex;justify-content:center;opacity:.55;filter:saturate(.55);transition:opacity .3s,filter .3s}\n.mg.on{opacity:1;filter:none}\n.mg{min-width:0}\n.mg .bristol{max-width:100%}\n.vide .menagerie{max-width:380px;margin:0 auto 16px}\n.ap-bulle{display:flex;gap:10px;align-items:flex-start;margin-top:14px;background:var(--fond);border:1px solid var(--ligne);border-radius:20px 20px 20px 6px;padding:12px 14px;box-shadow:var(--ombre)}\n.ap-bulle p{margin:0;font-weight:600;font-size:.95rem;line-height:1.4}\n.ap-qui{flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--m,var(--acc)) 22%,var(--ap-medaille));overflow:hidden}\n.dose{background:var(--fond);border:1px solid var(--ligne);border-radius:24px;padding:14px;box-shadow:var(--ombre);display:flex;flex-direction:column;gap:12px}\n.dose-l{display:flex;align-items:center;gap:14px}\n.an{position:relative;flex:none;width:76px;height:76px}\n.anneau{width:100%;height:100%;transform:rotate(-90deg)}\n.an-fond{fill:none;stroke:color-mix(in srgb,var(--encre) 9%,transparent);stroke-width:8}\n.an-plein{fill:none;stroke:var(--acc);stroke-width:8;stroke-linecap:round;transition:stroke-dashoffset 1s cubic-bezier(.2,.8,.2,1)}\n.an-t{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}\n.an-t b{font-family:var(--f-titre);font-weight:800;font-size:1.45rem}\n.an-t span{font-size:.68rem;font-weight:700;color:var(--encre2);margin-top:2px}\n.dose-t{display:flex;flex-direction:column;gap:2px;min-width:0}\n.dose-t b{font-family:var(--f-titre);font-weight:800;font-size:1.2rem}\n.dose-t span{font-size:.88rem;color:var(--encre2);font-weight:600}\n.doses{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;background:color-mix(in srgb,var(--encre) 6%,transparent);padding:4px;border-radius:14px}\n.ds{border:0;background:none;border-radius:11px;padding:7px 0 6px;font-family:var(--f-titre);font-weight:800;font-size:1.1rem;line-height:1;color:var(--encre2);display:flex;flex-direction:column;align-items:center;gap:2px}\n.ds small{font-family:var(--f-texte);font-size:.66rem;font-weight:700}\n.ds.on{background:var(--fond);color:var(--acc-fonce);box-shadow:0 2px 8px -3px var(--ap-ombre-c)}\n.sec{font-family:var(--f-titre);font-weight:800;letter-spacing:-.01em;display:flex;align-items:baseline;justify-content:space-between;gap:10px;flex-wrap:wrap}\n.sec small{font-family:var(--f-texte);font-size:.78rem;font-weight:700;color:var(--encre2);letter-spacing:0}\n.mats{list-style:none;margin:0 auto;padding:0;display:flex;flex-direction:column;gap:10px}\n.mat{position:relative;display:flex;align-items:stretch;background:var(--fond);border:1px solid var(--ligne);border-radius:20px;box-shadow:var(--ombre);transition:border-color .2s,background .2s}\n.mat.on{border-color:color-mix(in srgb,color-mix(in srgb,var(--m) var(--ap-m-pct),#fff) 60%,var(--ligne));background:color-mix(in srgb,var(--m) 5%,var(--fond))}\n.mat-l{flex:1;min-width:0;display:flex;align-items:center;gap:12px;padding:10px 6px 10px 10px;cursor:pointer}\n.mat-l input{position:absolute;opacity:0;width:1px;height:1px}\n.mat-l:has(input:focus-visible){outline:3px solid var(--acc);outline-offset:2px;border-radius:20px}\n.medaille{flex:none;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 35% 30%,color-mix(in srgb,var(--m) 10%,var(--ap-medaille)),color-mix(in srgb,var(--m) 30%,var(--ap-medaille)));box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--m) 35%,transparent);overflow:hidden}\n.medaille .bristol{margin-top:6px}\n.mat-t{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}\n.mat-t b{font-size:1rem;line-height:1.2}\n.mat-t small{color:var(--encre2);font-weight:600;font-size:.78rem}\n.raison{font-size:.82rem;font-weight:700;color:var(--encre);line-height:1.3;margin-top:3px}\n.raison i{font-style:normal;display:inline-block;margin-right:6px;padding:1px 7px;border-radius:999px;background:var(--acc);color:var(--sur-acc);font-size:.68rem;font-weight:800;letter-spacing:.04em;text-transform:uppercase;vertical-align:1px}\n.mat:not(.conseil) .raison{color:var(--encre2);font-weight:600}\n.mcoche{flex:none;width:26px;height:26px;border-radius:8px;border:1.5px solid color-mix(in srgb,var(--encre) 28%,transparent);display:grid;place-items:center;color:transparent;transition:background .15s,border-color .15s}\n.mcoche svg{width:16px;height:16px}\n.mat.on .mcoche{background:color-mix(in srgb,var(--m) var(--ap-m-pct),#fff);border-color:transparent;color:#fff}\n.mat-site{flex:none;width:44px;display:grid;place-items:center;color:var(--encre2);border-left:1px solid var(--ligne);border-radius:0 20px 20px 0}\n.mat-site svg{width:19px;height:19px}\n.mat-site:active{background:var(--doux)}\n.ap-go{position:fixed;left:0;right:0;bottom:calc(var(--ap-nav-h) + max(0px,env(safe-area-inset-bottom)));z-index:3;max-width:none!important;padding:10px 16px 10px;\nbackground:linear-gradient(to top,var(--fond2) 55%,color-mix(in srgb,var(--fond2) 0%,transparent))}\n.ap-go .btn{display:flex;max-width:640px;margin:0 auto;min-height:62px}\n.ap-libre{display:flex;margin-top:14px}\n.go svg{width:24px;height:24px}\n.btn.go:disabled{opacity:.6;background:color-mix(in srgb,var(--encre) 18%,var(--fond));color:var(--encre);box-shadow:none}\n.profil{border:1px solid var(--ligne);box-shadow:var(--ombre);border-radius:22px}\n.p-commun{margin:-4px 0 0;font-size:.82rem;color:var(--encre2)}\n.jauge{border:0;height:10px;background:color-mix(in srgb,var(--encre) 9%,transparent)}\n.jauge i{background:linear-gradient(90deg,var(--acc),color-mix(in srgb,var(--acc) 55%,#FFB86B));border-radius:999px}\n.champ{display:flex;flex-direction:column;gap:6px;font-weight:800;font-size:.9rem}\n.champ small{font-weight:600;color:var(--encre2);font-size:.78rem}\n.champ input[type=date]{font:inherit;font-weight:700;padding:9px 12px;border:1px solid var(--ligne);border-radius:12px;background:var(--fond2);color:var(--encre);max-width:220px;color-scheme:light dark}\n.seg{display:inline-flex;gap:4px;padding:4px;border-radius:12px;background:color-mix(in srgb,var(--encre) 6%,transparent);align-self:flex-start}\n.seg button{border:0;background:none;border-radius:9px;padding:6px 14px;font-weight:700;color:var(--encre2)}\n.seg button.on{background:var(--fond);color:var(--encre);box-shadow:0 2px 8px -3px var(--ap-ombre-c)}\n.cpt-btn{border:1px solid var(--ligne);box-shadow:none;border-radius:12px;font-weight:700}\n.cpt-btn:active:not(:disabled){transform:scale(.97);box-shadow:none}\n.in{font-size:.92rem;line-height:1.5}.in[hidden],.in-ici[hidden]{display:none}.in p{margin:8px 0 0;color:var(--encre2)}.in-ok{font-weight:700}\n.in-btn{display:flex;width:100%;justify-content:center;align-items:center;min-height:44px;padding:8px 16px;border:0;border-radius:12px;background:var(--acc);color:var(--sur-acc,#fff);font:inherit;font-weight:800;cursor:pointer}\n.cpt-prim{background:var(--encre);color:var(--fond);border-color:var(--encre)}\n.cpt-avatar{border:0;background:var(--acc);color:var(--sur-acc)}\n.cpt-champ input{border:1px solid var(--ligne)}\n.etape{letter-spacing:.08em;font-weight:800;font-size:.72rem}\n.carte{border:1px solid var(--ligne);border-radius:24px;box-shadow:var(--ombre2);padding:18px}\n.ctx{display:flex;align-items:center;gap:8px;color:var(--encre2);text-transform:none;letter-spacing:0;font-size:.8rem;font-weight:700;margin-bottom:12px}\n.ctx>span:last-child{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n.ctx-m{flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;overflow:hidden;background:color-mix(in srgb,var(--m) 25%,var(--ap-medaille))}\n.ctx-m .bristol{margin-top:5px}\n.q{font-family:var(--f-titre);font-weight:700;letter-spacing:-.005em;font-size:1.28rem}\n.opt,.ordre-el,.rel,.tuile{border:1px solid var(--ligne);box-shadow:var(--ombre);border-radius:16px;background:var(--fond)}\n.opt:active:not(:disabled),.ordre-el:active,.rel:active,.tuile:active:not(:disabled){transform:scale(.98);box-shadow:none}\n.opt .lettre{border:0;background:color-mix(in srgb,var(--encre) 8%,transparent);border-radius:10px}\n.opt.bien,.opt.faux{box-shadow:none}\n.ordre-el .rang{border:1.5px dashed color-mix(in srgb,var(--encre) 35%,transparent)}\n.ordre-el.choisi .rang{border:0}\n.tuile{box-shadow:0 2px 8px -4px var(--ap-ombre-c)}\n.tuile:disabled{box-shadow:none}\n.rel.paire{box-shadow:none}\n.cit{border-left:3px solid var(--acc);background:var(--doux);border-radius:0 14px 14px 0}\n.trou{border-bottom:2.5px solid var(--acc);background:color-mix(in srgb,var(--acc) 10%,var(--fond))}\n.pts.coche label{border:1px solid var(--ligne)}\n.pied{background:color-mix(in srgb,var(--fond) 90%,transparent);border-top:1px solid var(--ligne);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}\n.pied.ok{background:color-mix(in srgb,var(--vert) 13%,var(--fond))}\n.pied.ko{background:color-mix(in srgb,var(--rouge) 10%,var(--fond))}\n.retour .bristol[data-s],.r-tete .bristol[data-s]{border-radius:50%;background:color-mix(in srgb,var(--m) 25%,var(--ap-medaille));padding:5px 4px 0;overflow:hidden}\n.flash.tourne{animation:none}\n.pq-date,.pq-chiffre{font-family:var(--f-titre);font-weight:800;font-size:1.45rem;line-height:1.1;font-variant-numeric:lining-nums;color:var(--ap-prusse)}\n.pq-chiffre{color:var(--acc-fonce)}\n.o-r .pq-date,.o-r .pq-chiffre{font-size:1.15rem}\n.q .pq-date,.q .pq-chiffre{font-size:1.1em}\n.pq-def{margin:0;font-size:1.02rem;line-height:1.55}\n.pq-idee,.pq-citq{font-style:italic;font-weight:500}\n.pq-formule,.pq-concept{display:block}\n.pq-formule::before{content:\"≈ \";color:var(--acc)}\n.pq-concept{font-variant:small-caps;letter-spacing:.02em}\n.pq-nom{display:block;font-size:1.45rem}\n.pq-dates{display:block;margin-top:4px;font-family:var(--f-mono);font-size:.7rem;letter-spacing:.06em;color:var(--encre2)}\n.pq-src{font-family:var(--f-mono);font-size:.72rem;letter-spacing:.03em;color:var(--acc-fonce)}\n.pq-para{font-size:.85rem;color:var(--rouge)}\n.pq-discute{border-left:2px solid var(--acc);padding-left:10px}\n.pq-faux{color:var(--rouge)}\n.pq-ex{display:block;margin-top:4px;font-size:.95rem;font-style:italic;font-weight:400;color:var(--encre2)}\n.o-r .fx-eq{color:#FFF6EC}\n.bilan h1{font-family:var(--f-titre);font-weight:800;letter-spacing:-.01em}\n.bilan>.bristol{border-radius:50%;width:150px!important;height:150px;margin:0 auto;padding:20px 14px 0;background:radial-gradient(circle at 35% 30%,color-mix(in srgb,var(--m) 12%,var(--ap-medaille)),color-mix(in srgb,var(--m) 32%,var(--ap-medaille)));overflow:hidden}\n.gain{border:1px solid var(--ligne);box-shadow:var(--ombre);border-radius:16px}\n.gain>span{color:#fff}\n.g1>span{background:#B8860B}.g1 b svg{color:#D49A0B}\n.g2>span{background:var(--vert);color:var(--ap-sur-vert)}\n.g3>span{background:#E5533A}\n.ap-temps{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:14px 0 4px}\n.ap-temps div{background:var(--fond);border:1px solid var(--ligne);border-radius:16px;padding:8px 10px;display:flex;flex-direction:column;gap:2px;box-shadow:var(--ombre)}\n.ap-temps span{font-size:.68rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--encre2)}\n.ap-temps b{font-family:var(--f-titre);font-weight:800;font-size:1.25rem}\n.ap-detail{list-style:none;margin:12px 0 0;padding:0;display:flex;flex-direction:column;gap:8px;text-align:left}\n.ap-detail li{display:flex;align-items:center;gap:12px;background:var(--fond);border:1px solid var(--ligne);border-radius:16px;padding:8px 12px 8px 8px}\n.ap-detail .medaille{width:44px;height:44px}\n.ap-detail .medaille .bristol{margin-top:5px}\n.ap-detail span:last-child{display:flex;flex-direction:column;min-width:0}\n.ap-detail small{color:var(--encre2);font-weight:600}\n.nu-carte{border:1px solid var(--ligne);box-shadow:var(--ombre2);border-radius:28px}\n.nu-carte>.bristol{border-radius:50%;width:140px!important;height:140px;padding:18px 12px 0;background:color-mix(in srgb,var(--m,var(--acc)) 25%,var(--ap-medaille));overflow:hidden}\n.niveau-up{background:color-mix(in srgb,#0B0A14 55%,transparent);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}\n.vide.attente p{font-weight:700;color:var(--encre)}\n.saisie{border:1px solid var(--ligne);border-radius:14px;background:var(--fond2);box-shadow:inset 0 1px 3px color-mix(in srgb,var(--encre) 8%,transparent);font-family:var(--f-texte);font-weight:600}\n.saisie:focus{outline:0;border-color:var(--acc);box-shadow:0 0 0 4px color-mix(in srgb,var(--acc) 18%,transparent)}\n.saisie.juste,.saisie.presque{border-color:var(--vert);box-shadow:none}\n.saisie.faux{border-color:var(--rouge);box-shadow:none}\n.semaine{margin-top:22px;background:var(--fond);border:1px solid var(--ligne);border-radius:22px;box-shadow:var(--ombre);overflow:hidden}\n.semaine>summary{display:flex;align-items:center;gap:12px;padding:14px 16px;list-style:none;cursor:pointer}\n.semaine>summary::-webkit-details-marker{display:none}\n.semaine>summary .chev{color:var(--encre2)}\n.semaine[open]>summary .chev{transform:rotate(180deg)}\n.sem-t{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}\n.sem-t b{font-family:var(--f-titre);font-weight:800;font-size:1.2rem;letter-spacing:-.01em}\n.sem-t small{color:var(--encre2);font-weight:700;font-size:.82rem}\n.sem-corps{padding:0 16px 16px;display:flex;flex-direction:column;gap:16px}\n.sem-tt{display:flex;align-items:baseline;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:8px}\n.sem-tt b{font-family:var(--f-titre);font-weight:800;font-size:1rem}\n.sem-tt span{font-size:.78rem;font-weight:700;color:var(--encre2)}\n.sem-barres{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;align-items:end;height:112px;padding:4px 6px 0;border-radius:14px;background:color-mix(in srgb,var(--encre) 4%,transparent)}\n.sem-j{display:flex;flex-direction:column;align-items:center;gap:3px;height:100%;min-width:0}\n.sem-v{font-size:.68rem;font-weight:800;color:var(--encre2);min-height:1em;line-height:1}\n.sem-col{flex:1;width:100%;max-width:26px;display:flex;align-items:flex-end}\n.sem-col i{display:block;width:100%;border-radius:7px 7px 3px 3px;background:color-mix(in srgb,var(--acc) 45%,var(--fond));transition:height .6s cubic-bezier(.2,.8,.2,1)}\n.sem-j.auj .sem-col i{background:linear-gradient(180deg,var(--acc),color-mix(in srgb,var(--acc) 72%,#7A3CF0))}\n.sem-barres.prev .sem-col i{background:color-mix(in srgb,var(--ap-prusse) 45%,var(--fond))}\n.sem-barres.prev .sem-j.auj .sem-col i{background:var(--ap-prusse)}\n.sem-j small{font-size:.66rem;font-weight:800;color:var(--encre2);padding-bottom:5px;white-space:nowrap}\n.sem-j.auj small{color:var(--encre)}\n.sem-chiffres{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}\n.sem-chiffres div{background:color-mix(in srgb,var(--encre) 4%,transparent);border-radius:14px;padding:8px 4px;text-align:center;display:flex;flex-direction:column;gap:2px;min-width:0}\n.sem-chiffres b{font-family:var(--f-titre);font-weight:800;font-size:1.25rem;line-height:1.1}\n.sem-chiffres span{font-size:.66rem;font-weight:800;letter-spacing:.03em;text-transform:uppercase;color:var(--encre2)}\n.sem-mats,.sem-frag{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}\n.sem-mats li{display:flex;align-items:center;gap:10px}\n.sem-mats .medaille{width:36px;height:36px}\n.sem-mats .medaille .bristol{margin-top:4px}\n.sem-mn{flex:1;min-width:0;display:flex;flex-direction:column}\n.sem-mn b{font-size:.92rem;line-height:1.2}\n.sem-mn small{font-size:.75rem;font-weight:600;color:var(--encre2)}\n.sem-jauge{flex:none;width:56px;height:8px;border-radius:999px;background:color-mix(in srgb,var(--encre) 9%,transparent);overflow:hidden}\n.sem-jauge i{display:block;height:100%;border-radius:999px;background:color-mix(in srgb,var(--m) var(--ap-m-pct),#fff)}\n.sem-frag{margin-bottom:10px}\n.sem-frag li{display:flex;align-items:center;gap:10px;padding:8px 10px;border:1px solid var(--ligne);border-radius:14px}\n.sem-frag .ctx-m{width:30px;height:30px}\n.sem-fq{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}\n.sem-q{font-weight:700;font-size:.88rem;line-height:1.3}\n.sem-fq small{font-size:.72rem;font-weight:700;color:var(--rouge)}\n.sem-bloc .btn.petit svg{width:18px;height:18px}\n.sem-act{display:flex;align-items:center;gap:12px;flex-wrap:wrap;border-top:1px solid var(--ligne);padding-top:14px}\n.sem-copie{font-size:.82rem;font-weight:700;color:var(--vert)}\n.ap-rappel{display:flex;flex-direction:column;gap:10px;border-top:1px solid var(--ligne);padding-top:12px}\n.ap-r-t{font-family:var(--f-titre);font-weight:800;font-size:1.05rem}\n.ap-r-n{margin:0;font-size:.82rem;color:var(--encre2);font-weight:600}\n.champ input[type=time]{font:inherit;font-weight:700;padding:9px 12px;border:1px solid var(--ligne);border-radius:12px;background:var(--fond2);color:var(--encre);max-width:160px;color-scheme:light dark}\n.ap-r-propose{margin-top:14px;display:flex;flex-direction:column;gap:6px;align-items:flex-start;padding:14px 16px}\n.ap-r-propose p{margin:0;font-size:.88rem;color:var(--encre2)}\n@media (prefers-reduced-motion:no-preference){\n.mg .flotte svg{animation-duration:3.6s}\n.mg:nth-child(2) .flotte svg{animation-delay:-.6s}.mg:nth-child(3) .flotte svg{animation-delay:-1.2s}\n.mg:nth-child(4) .flotte svg{animation-delay:-1.8s}.mg:nth-child(5) .flotte svg{animation-delay:-2.4s}.mg:nth-child(6) .flotte svg{animation-delay:-3s}\n.mg{animation:mg-entre .5s cubic-bezier(.3,1.4,.5,1) both;animation-delay:calc(var(--i) * 60ms)}\n@keyframes mg-entre{from{opacity:0;transform:translateY(16px) scale(.85)}}\n.attente .mg.on .bristol svg{animation:mg-saut 1.1s cubic-bezier(.3,1.5,.5,1) infinite;animation-delay:calc(var(--i) * 140ms)}\n@keyframes mg-saut{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-12px)}}\n.ap-bulle,.dose,.mat,.ap-go,.profil{animation:monte .4s both}\n.dose{animation-delay:.08s}.mats .mat:nth-child(1){animation-delay:.12s}.mats .mat:nth-child(2){animation-delay:.16s}\n.mats .mat:nth-child(3){animation-delay:.2s}.mats .mat:nth-child(4){animation-delay:.24s}.mats .mat:nth-child(n+5){animation-delay:.28s}\n.mat.on .mcoche{animation:pop .3s}\n.ds.on{transition:background .2s}\n.btn.acc.go:not(:disabled){background-size:200% 100%;background-image:linear-gradient(110deg,var(--acc) 0%,color-mix(in srgb,var(--acc) 72%,#7A3CF0) 45%,var(--acc) 90%);animation:luit 5s ease-in-out infinite}\n@keyframes luit{50%{background-position:100% 0}}\n.ap-detail li{animation:monte .4s both}\n.semaine[open] .sem-corps>*{animation:monte .35s both}\n.semaine[open] .sem-corps>:nth-child(2){animation-delay:.05s}.semaine[open] .sem-corps>:nth-child(3){animation-delay:.1s}.semaine[open] .sem-corps>:nth-child(n+4){animation-delay:.15s}\n.semaine[open] .sem-col i{animation:sem-pousse .7s cubic-bezier(.2,.8,.2,1) both}\n@keyframes sem-pousse{from{transform:scaleY(0);transform-origin:bottom}}\n.ap-detail li:nth-child(2){animation-delay:.08s}.ap-detail li:nth-child(3){animation-delay:.16s}.ap-detail li:nth-child(n+4){animation-delay:.24s}\n}\n.voile{--ap-nav-h:64px}\n.ap-cale{height:calc(var(--ap-nav-h) - 40px)}\n.ap-nav{position:fixed;left:0;right:0;bottom:0;z-index:4;display:flex;justify-content:center;gap:4px;max-width:none!important;\npadding:6px 10px max(6px,env(safe-area-inset-bottom));background:var(--fond);border-top:1px solid var(--ligne);box-shadow:0 -6px 20px -14px var(--ap-ombre-c)}\n.ap-on{flex:1;max-width:180px;min-height:52px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;border:0;border-radius:14px;background:none;\ncolor:var(--encre2);font:inherit;font-size:.74rem;font-weight:800;letter-spacing:.01em;cursor:pointer;-webkit-tap-highlight-color:transparent}\n.ap-on svg{width:22px;height:22px}\n.ap-on.on{color:var(--acc);background:color-mix(in srgb,var(--acc) 11%,transparent)}\n.ap-on:active{transform:scale(.96)}\n.ap-on:focus-visible{outline:2px solid var(--acc);outline-offset:2px}\n.ap-pc{display:flex;flex-wrap:wrap;align-items:center;gap:2px 10px;width:100%;margin:2px 0 14px;padding:14px 16px;text-align:left;font:inherit;color:var(--encre);cursor:pointer;\nbackground:color-mix(in srgb,var(--acc) 9%,var(--fond));border:1.5px dashed color-mix(in srgb,var(--acc) 55%,transparent);border-radius:20px}\n.ap-pc .pc-t{font-family:var(--f-titre);font-weight:800;font-size:1.05rem;flex:1}\n.ap-pc small{order:3;flex-basis:100%;color:var(--encre2);font-weight:600;font-size:.84rem}\n.ap-pc .chev{width:20px;height:20px;color:var(--acc)}\n.semaine.plein{margin-top:4px}\n.sem-tete{padding:14px 16px}\n.sem-tete .sem-t b{font-size:1.35rem}\n.parcours{display:flex;flex-direction:column;gap:14px}\n.parcours.premiere{background:var(--fond);border:1px solid var(--ligne);border-radius:24px;padding:16px;box-shadow:var(--ombre);margin-bottom:14px}\n.profil .parcours.premiere{background:none;border:0;border-radius:0;padding:0;box-shadow:none;margin:0}\n.parcours .pc-t{font-family:var(--f-titre);font-size:1.15rem}\n.parcours p{margin:-6px 0 0;color:var(--encre2);font-weight:600;font-size:.88rem}\n.pc-specs{display:flex;flex-wrap:wrap;gap:8px}\n.pc-spe{display:inline-flex;align-items:center;gap:6px;padding:4px 12px 4px 4px;border-radius:999px;border:1px solid var(--ligne);background:var(--fond2);color:var(--encre);font:inherit;font-weight:700;font-size:.88rem;cursor:pointer}\n.pc-spe .medaille{width:30px;height:30px}\n.pc-spe.on{border-color:color-mix(in srgb,var(--m) 70%,var(--ligne));background:color-mix(in srgb,var(--m) 14%,var(--fond));box-shadow:0 0 0 2px color-mix(in srgb,var(--m) 40%,transparent)}\n.pc-sections{display:flex;flex-direction:column;gap:6px}\n.pc-sec{display:flex;flex-direction:column;align-items:flex-start;gap:1px;text-align:left;padding:9px 12px;border-radius:14px;border:1px solid var(--ligne);background:var(--fond2);color:var(--encre);font:inherit;cursor:pointer}\n.pc-sec small{color:var(--encre2);font-weight:600;font-size:.76rem}\n.pc-sec.on{border-color:var(--acc);background:color-mix(in srgb,var(--acc) 10%,var(--fond));box-shadow:0 0 0 2px color-mix(in srgb,var(--acc) 35%,transparent)}\n.ch-tete{display:flex;align-items:center;gap:12px;margin:2px 0 12px}\n.ch-tete h2{margin:0;font-family:var(--f-titre);font-size:1.25rem}\n.ch-tete .rond svg{width:22px;height:22px}\n.ch-mats{display:flex;gap:8px;overflow-x:auto;padding:2px 2px 10px;margin-bottom:6px;scrollbar-width:none}\n.ch-mats::-webkit-scrollbar{display:none}\n.ch-m{flex:none;font:inherit;font-weight:700;font-size:.9rem;padding:7px 14px;border-radius:999px;border:2px solid var(--trait);background:var(--fond);color:var(--encre);cursor:pointer}\n.ch-m.on{background:var(--acc);color:var(--sur-acc)}\n[data-s=\"pc\"]{--m:#EA580C}[data-s=\"dnl\"]{--m:#2F5DB8}[data-s=\"svt\"]{--m:#2F7D52}[data-s=\"philo\"]{--m:rgb(200,129,31)}[data-s=\"acl-ecrit\"]{--m:#A8832C}[data-s=\"acl-bricklane\"]{--m:#A8832C}[data-s=\"acl-lughnasa\"]{--m:#A8832C}[data-s=\"acl-oral\"]{--m:#4E4640}[data-s=\"acl-oral-1984\"]{--m:#4E4640}[data-s=\"acl-oral-butler\"]{--m:#4E4640}[data-s=\"maths\"]{--m:#6D3FD0}[data-s=\"ses\"]{--m:#0B7285}[data-s=\"hggsp\"]{--m:#B3241B}[data-s=\"hlp\"]{--m:#8A5A2B}[data-s=\"nsi\"]{--m:#5C940D}";

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poser); else poser();
})();
