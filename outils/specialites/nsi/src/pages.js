/* ===================== Pages transversales : l'épreuve, les ressources ===================== */
C("ep-mystere", String.raw`
def mystere(t, i):
    if i == len(t):
        return 0
    if t[i] % 2 == 0:
        return 1 + mystere(t, i + 1)
    return mystere(t, i + 1)`, { fichier: "sujet.py", verif: "print(mystere([4, 7, 2, 9, 6], 0))", out: "3", montrer: false });

C("ep-copie-q4", String.raw`
def nb_pairs(t):
    """Renvoie le nombre d'éléments pairs de la liste d'entiers t."""
    n = 0
    for x in t:
        if x % 2 == 0:
            n = n + 1
    return n

print(nb_pairs([4, 7, 2, 9, 6]), nb_pairs([]))`, { fichier: "copie.py", out: "3 0" });

var PAGE_EPREUVE = {
  titre: "L’épreuve de NSI",
  sous: "",
  html: `
<div class="chiffres"><div><b>3 h 30</b><span>partie écrite, sur 20, coefficient 0,75</span></div><div><b>1 h</b><span>partie pratique sur ordinateur, sur 20, coefficient 0,25</span></div><div><b>16</b><span>coefficient de la spécialité dans le bac</span></div><div><b>2 / 20</b><span>maîtrise de la langue à l’écrit (nouveau en 2027)</span></div></div>

<h2>Le format officiel</h2>
<p>Texte de référence : <b>note de service du 11 septembre 2026</b> (BO spécial n° 4 du 17 septembre 2026), applicable <b>à partir de la session 2027</b>. Elle remplace la note du 4 juillet 2025 (session 2026), dont elle garde la structure. L’organisation de la partie pratique est précisée par une seconde <b>note de service du 21 septembre 2026</b> (BO n° 38 du 8 octobre 2026).</p>
<div class="tab-wrap"><table>
<tr><th></th><th>partie écrite</th><th>partie pratique</th></tr>
<tr><td>durée</td><td>3 h 30</td><td>1 h</td></tr>
<tr><td>note</td><td>sur 20, coefficient 0,75</td><td>sur 20 (au demi-point), coefficient 0,25</td></tr>
<tr><td>contenu</td><td>3 exercices indépendants, tous à traiter</td><td>« programmer sur ordinateur une application informatique à partir d’un document fourni »</td></tr>
<tr><td>matériel</td><td>calculatrice non autorisée (mention portée sur les sujets)</td><td>un ordinateur avec Python</td></tr>
<tr><td>évaluation</td><td>copie corrigée ; 2 points sur 20 pour la maîtrise de la langue</td><td>dialogue avec un professeur-examinateur, qui suit au plus 4 candidats à la fois et ne peut pas être ton professeur de l’année</td></tr>
</table></div>
<p><b>Note de l’épreuve</b> = 0,75 × écrit + 0,25 × pratique, sur 20. Exemple : 12 à l’écrit et 16 en pratique donnent 0,75 × 12 + 0,25 × 16 = <b>13</b>. Cette note compte avec un <b>coefficient 16</b> dans le baccalauréat. Les candidats individuels ou d’établissements hors contrat sont dispensés de la pratique : leur note est celle de l’écrit.</p>
<h3>Sur quoi porte l’épreuve</h3>
<p>Sur <b>tout le programme de Terminale</b>. Les notions de Première non approfondies en Terminale « doivent être connues et mobilisables », mais elles « ne peuvent cependant pas constituer un ressort essentiel du sujet ».</p>
<div class="boite ex"><div class="lab"># et les parties exclues ?</div><p>Pour les sessions 2022 et 2023, quand l’écrit avait lieu au printemps, une note de service du 12 juillet 2021 retirait certaines parties du programme de l’évaluation. Ces dispositions ont été <b>abrogées</b>, et les notes de service en vigueur (session 2026 et session 2027) n’excluent <b>aucune</b> partie : tout le programme de Terminale peut tomber à l’écrit. Les sujets récents mélangent d’ailleurs plusieurs rubriques dans un même exercice (par exemple, en 2025 : « graphes et programmation orientée objet », « algorithmique, récursivité et files »).</p></div>
<h3>La partie pratique en détail</h3>
<p>Les sujets sont tirés d’une <b>banque nationale</b> publiée au plus tard le 24 mars de chaque session (adresse officielle donnée par la note de service : <code>sujets.examens-concours.gouv.fr/delos/public/bgt/nsi</code>). L’établissement retient une liste de sujets, le jury en attribue un à chaque candidat. L’examinateur remplit une fiche individuelle : une note sur 20 au demi-point et un commentaire.</p>
<p>Depuis la session 2026, un sujet est un petit projet : un document et un fichier Python fournis, puis une série de questions (compléter une fonction, écrire des tests, trouver et corriger une erreur, expliquer un résultat), avec des moments d’échange avec l’examinateur. Pour la session 2026, la banque comptait 23 sujets, publiés le 26 mars 2026, et la grille nationale évaluait quatre compétences : <b>programmation (35 %)</b>, <b>compréhension (25 %)</b>, <b>autonomie (20 %)</b> et <b>oral (20 %)</b>, chacune notée « insuffisant, fragile, suffisant ou maîtrisé » puis convertie en note sur 20 (d’après les documents académiques de la session 2026, par exemple celui de l’IREM de Lyon, juin 2026 ; la grille de 2027 sera confirmée avec la banque).</p>
<p class="muet petit">Avant 2026, la pratique comportait deux exercices notés sur 10 : un algorithme du programme à écrire, puis un programme « à trous » à compléter. Beaucoup d’annales en ligne suivent encore ce format : elles restent un bon entraînement.</p>
<h3>Oral de contrôle (second groupe)</h3>
<p>20 minutes de préparation, 20 minutes d’oral. L’examinateur propose au moins deux questions portant sur des parties différentes du programme.</p>

<h2>Méthode pour l’écrit, pas à pas</h2>
<ol>
<li><b>Lire tout le sujet (10 min).</b> Chaque exercice commence par « Cet exercice porte sur… » : repère les thèmes, commence par celui que tu maîtrises le mieux, et numérote clairement (Exercice 2, question 3.b).</li>
<li><b>Répartir le temps.</b> Environ 1 h par exercice, proportionnellement aux points, et 20 à 30 min de relecture. Ne reste jamais bloqué plus de 5 min sur une question : les questions suivantes sont souvent faisables en admettant le résultat d’avant.</li>
<li><b>Questions « que renvoie / qu’affiche ».</b> Fais un tableau des variables à chaque tour de boucle ou dessine la pile des appels (chapitre 2). Écris le résultat <b>et</b> la justification.</li>
<li><b>Questions de code.</b> Recopie la signature (<code>def f(t, x):</code>), indente nettement (des traits verticaux aident), réutilise les fonctions déjà définies dans le sujet, respecte l’interface imposée (pile, file, classe) et n’importe pas de bibliothèque que l’énoncé n’autorise pas.</li>
<li><b>Questions de justification.</b> Une phrase complète avec le vocabulaire exact : « cas de base », « appel récursif », « LIFO », « clé primaire », « coût linéaire ». À partir de la session 2027, l’orthographe, la syntaxe, le lexique et l’organisation du propos valent 2 points.</li>
<li><b>Relecture.</b> Un <code>return</code> mal placé (dans la boucle), un <code>self</code> oublié, un cas vide non traité : ce sont les erreurs qui coûtent le plus de points.</li>
</ol>

<h2>Méthode pour la partie pratique</h2>
<ol>
<li><b>Lis le document</b> et <b>exécute le fichier fourni tel quel</b> avant de toucher à quoi que ce soit : tu vois ce qui marche déjà.</li>
<li><b>Avance par petits pas</b> : une fonction, puis tout de suite un essai dans la console, puis des <code>assert</code> (chapitre 4).</li>
<li><b>Pour une question « trouver l’erreur »</b> : reproduis-la sur l’entrée la plus simple, lis la dernière ligne de la trace, formule la cause avant de corriger.</li>
<li><b>Prépare-toi à expliquer</b>, c’est une partie de la note. Questions typiques d’un examinateur : quels sont les paramètres et leurs types ? que renvoie la fonction ? écris sa docstring ; la fonction est-elle récursive, quel est son cas de base ? pourquoi la boucle se termine-t-elle ? pourquoi <code>for</code> plutôt que <code>while</code> ? quelle différence entre <code>/</code> et <code>//</code>, entre <code>==</code> et <code>is</code>, entre <code>sorted(t)</code> et <code>t.sort()</code> ? que représente <code>self</code> ? quel est le coût ?</li>
<li><b>Autonomie</b> : cherche d’abord seul, mais si tu es bloqué, demande à l’examinateur plutôt que de perdre tout le temps restant.</li>
</ol>

<h2>Copie modèle commentée</h2>
<p class="muet">Exercice inventé pour le site (4 points)</p>
<div class="exo"><div class="tete"><span class="t">sujet · récursivité</span><span class="etiq a">4 points</span></div><div class="corps">
<p>On considère la fonction suivante, où <code>t</code> est une liste d’entiers et <code>i</code> un indice.</p>[[ep-mystere|nosortie]]
<ol><li>Que renvoie <code>mystere([4, 7, 2, 9, 6], 0)</code> ? Détailler les appels. <span class="bareme">(1 pt)</span></li>
<li>Quel est le rôle de cette fonction ? Proposer un nom plus explicite. <span class="bareme">(1 pt)</span></li>
<li>Combien d’appels sont faits pour une liste de <i>n</i> éléments ? Que se passe-t-il avec une liste de 5 000 éléments ? <span class="bareme">(1 pt)</span></li>
<li>Écrire une version itérative. <span class="bareme">(1 pt)</span></li></ol></div></div>
<div class="copie">
<div class="ligne-c"><div><p><b>1.</b> mystere(t, 0) → 4 est pair : 1 + mystere(t, 1) → 7 impair : mystere(t, 2) → 2 pair : 1 + mystere(t, 3) → 9 impair : mystere(t, 4) → 6 pair : 1 + mystere(t, 5) → i = 5 = len(t) : cas de base, renvoie 0. En remontant : 0, 1, 1, 2, 2, 3. La fonction renvoie <b>3</b>.</p></div><div class="marge ok">Descente et remontée détaillées, cas de base nommé : 1/1.</div></div>
<div class="ligne-c"><div><p><b>2.</b> Elle compte les éléments pairs de t à partir de l’indice i. Nom proposé : <code>nb_pairs_depuis</code>.</p></div><div class="marge ok">Réponse précise (« à partir de l’indice i ») et nom explicite : 1/1.</div></div>
<div class="ligne-c"><div><p><b>3.</b> Il y a un appel par indice de 0 à n, donc n + 1 appels. Avec 5 000 éléments il y aurait 5 001 appels imbriqués, ça fait trop.</p></div><div class="marge">« Ça fait trop » est insuffisant : il fallait dire que la pile d’exécution dépasse la limite de 1 000 appels de Python, qui lève une <code>RecursionError</code>. 0,5/1.</div></div>
<div class="ligne-c"><div>[[ep-copie-q4|nosortie]]</div><div class="marge ok">Version itérative juste, avec docstring ; le cas de la liste vide fonctionne (renvoie 0). 1/1.</div></div>
</div>
<p><b>Total : 3,5 / 4.</b> Ce qui fait la différence : nommer les notions (cas de base, pile d’exécution, RecursionError) et justifier chaque réponse au lieu de donner seulement le résultat.</p>

<h2>Le Grand oral</h2>
<p>Note de service du 10 septembre 2026, applicable à partir de la session 2027 : <b>20 minutes de préparation, 20 minutes d’épreuve, coefficient 8</b>.</p>
<ul><li>Tu présentes au jury <b>deux questions</b> adossées à tes deux spécialités (une par spécialité, ou transversales). Le jury en choisit une.</li>
<li><b>Premier temps (10 min)</b>, debout : tu expliques pourquoi tu as choisi cette question, puis tu la développes et tu y réponds. Tu peux préparer un support pendant les 20 minutes ; il n’est pas évalué.</li>
<li><b>Second temps (10 min)</b> : échange avec le jury (deux professeurs, dont l’un représente une de tes spécialités), qui peut t’interroger sur tout le programme de cycle terminal de tes spécialités, en lien avec ta question.</li></ul>
<p>Pistes de questions en NSI : « Un programme peut-il détecter tous les bugs d’un autre programme ? » (calculabilité, problème de l’arrêt) ; « Comment un GPS trouve-t-il un itinéraire ? » (graphes, recherche de chemin) ; « Pourquoi le cadenas HTTPS protège-t-il un paiement en ligne ? » (chiffrement symétrique et asymétrique) ; « La récursivité, élégance ou danger ? » (pile d’exécution, coût) ; « Comment une base de données gère-t-elle des millions d’accès en même temps ? » (SGBD).</p>`
};

var PAGE_RESSOURCES = {
  titre: "Ressources",
  sous: "",
  /* Ressources vérifiées (10 décembre 2026) : t titre, u adresse, d description, k nature, r référence,
     s source dont le site s'est servi (étiquette « source du site »). La page est écrite par ressourcesHTML(). */
  groupes: [
  { t: "Textes officiels", l: [
    {"t": "Programme de NSI de Terminale", "u": "https://eduscol.education.fr/document/30010/download", "d": "Annexe de l’arrêté du 19 juillet 2019 : les six rubriques du programme, contenus, capacités attendues et commentaires.", "k": "pdf", "r": "Ministère de l’Éducation nationale, Bulletin officiel spécial n° 8, 25 juillet 2019", "s": true},
    {"t": "Programme de NSI de Première", "u": "https://eduscol.education.fr/document/30007/download", "d": "Les notions de Première que le programme de Terminale suppose acquises : types, algorithmes, réseaux, systèmes.", "k": "pdf", "r": "Ministère de l’Éducation nationale, Bulletin officiel spécial n° 1, 22 janvier 2019"},
    {"t": "Programmes et ressources en numérique et sciences informatiques, voie générale", "u": "https://eduscol.education.gouv.fr/5823/programmes-et-ressources-en-numerique-et-sciences-informatiques-voie-g", "d": "Page Eduscol de la spécialité : programmes, ressources d’accompagnement officielles et informations sur l’épreuve.", "k": "site", "r": "Ministère de l’Éducation nationale, Eduscol"},
    {"t": "Note de service du 11 septembre 2026 : épreuve de NSI à partir de 2027", "u": "https://www.education.gouv.fr/bo/2026/Special4/MENE2622643N", "d": "Définition de l’épreuve écrite et pratique de NSI à partir de la session 2027, avec la maîtrise de la langue.", "k": "site", "r": "Ministère de l’Éducation nationale, Bulletin officiel spécial n° 4, 17 septembre 2026", "s": true},
    {"t": "Note de service du 21 septembre 2026 : partie pratique de NSI à partir de 2027", "u": "https://www.education.gouv.fr/bo/2026/Hebdo38/MENE2624043N", "d": "Banque de sujets, choix du sujet par le candidat, déroulement et fiche d’évaluation de la partie pratique.", "k": "site", "r": "Ministère de l’Éducation nationale, Bulletin officiel n° 38, 8 octobre 2026", "s": true},
    {"t": "Note de service du 10 septembre 2026 : le Grand oral à partir de 2027", "u": "https://www.education.gouv.fr/bo/2026/Special4/MENE2622694N", "d": "Déroulement, durée, coefficient et critères d’évaluation de l’épreuve orale terminale du baccalauréat général.", "k": "site", "r": "Ministère de l’Éducation nationale, Bulletin officiel spécial n° 4, 17 septembre 2026", "s": true},
    {"t": "Calendrier 2027 des épreuves du baccalauréat", "u": "https://www.education.gouv.fr/bo/2026/Special2/MENE2622686N", "d": "Dates de la session 2027 du brevet, du baccalauréat et du CAP, dont les écrits de spécialité de juin 2027.", "k": "site", "r": "Ministère de l’Éducation nationale, Bulletin officiel spécial n° 2, 25 août 2026"},
    {"t": "Banque nationale des sujets de la partie pratique", "u": "https://sujets.examens-concours.gouv.fr/delos/public/bgt/nsi", "d": "Adresse officielle donnée par la note de service ; la banque est publiée au plus tard le 24 mars de chaque session.", "k": "annales", "r": "Ministère de l’Éducation nationale"}
  ] },
  { t: "Annales de l’écrit et de la pratique", l: [
    {"t": "Brevet, Bac et CAP : les sujets des examens 2026", "u": "https://www.education.gouv.fr/brevet-bac-et-cap-les-sujets-des-examens-2026-504911", "d": "Page du ministère qui rassemble les sujets officiels de la session 2026 en PDF, classés par épreuve et par zone.", "k": "annales", "r": "Ministère de l’Éducation nationale, 2026"},
    {"t": "Annales des épreuves du baccalauréat des voies générale et technologique", "u": "https://eduscol.education.gouv.fr/5199/annales-des-epreuves-du-baccalaureat-des-voies-generale-et-technologique", "d": "Page Eduscol qui rassemble les sujets officiels des épreuves écrites de spécialité depuis la session 2021.", "k": "annales", "r": "Ministère de l’Éducation nationale, Eduscol"},
    {"t": "Sujets officiels de NSI 2025, centres étrangers (jours 1 et 2)", "u": "https://sti.eduscol.education.fr/print/18214", "d": "Site Eduscol STI : sujets officiels de la session 2025 ; les corrigés y restent réservés aux enseignants pendant un an.", "k": "annales", "r": "Ministère de l’Éducation nationale, Eduscol STI, 2025"},
    {"t": "Pixees : sujets des épreuves écrites de 2021 à 2026", "u": "https://pixees.fr/informatiquelycee/term/", "d": "Tous les sujets de l’écrit de NSI classés par année et par centre, sur le site de médiation scientifique soutenu par Inria.", "k": "annales"},
    {"t": "Spécialité NSI : sujets et corrigés du bac 2026", "u": "https://www.lumni.fr/article/specialite-nsi-sujets-et-corriges-bac-2026", "d": "Lumni, plateforme éducative de l’audiovisuel public : les sujets de l’écrit de juin 2026 et leurs corrigés.", "k": "annales"},
    {"t": "Épreuve pratique de NSI, juin 2026", "u": "https://nsi.enseigne.ac-lyon.fr/spip/IMG/pdf/irem_-_ep_2026.pdf", "d": "Sujets retenus, barème par compétences (programmation, compréhension, autonomie, oral) et questions possibles à l’oral.", "k": "pdf", "r": "IREM de Lyon, groupe NSI, 2026", "s": true}
  ] },
  { t: "S’entraîner à programmer", l: [
    {"t": "CodEx : le code par les exercices", "u": "https://codex.forge.apps.education.fr/", "d": "Exercices Python et SQL corrigés, écrits par des professeurs, sans inscription, exécutés dans le navigateur.", "k": "outil"},
    {"t": "France-IOI", "u": "https://www.france-ioi.org/", "d": "Association qui prépare aux olympiades d’informatique : parcours progressif d’algorithmique avec correction automatique.", "k": "outil"},
    {"t": "Python Tutor", "u": "https://pythontutor.com/", "d": "Outil de Philip Guo qui dessine pas à pas les variables, les objets, les références et la pile des appels.", "k": "outil"},
    {"t": "Concours Castor informatique", "u": "https://castor-informatique.fr/", "d": "Concours gratuit de découverte de l’informatique, inscription par les enseignants ; sujets des années passées en ligne.", "k": "outil"},
    {"t": "Concours Algoréa", "u": "https://algorea.org/", "d": "Concours de programmation en plusieurs tours, en Python ou par blocs, avec entraînement en ligne.", "k": "outil"},
    {"t": "Pix", "u": "https://pix.fr/", "d": "Service public d’évaluation et de certification des compétences numériques, utilisé au lycée.", "k": "outil"},
    {"t": "Basthon", "u": "https://basthon.fr/", "d": "Console et carnets Python dans le navigateur, sans installation ni compte, développés pour l’enseignement.", "k": "outil"},
    {"t": "Capytale", "u": "https://capytale2.ac-paris.fr/", "d": "Service de l’Éducation nationale pour programmer en Python dans le navigateur ; accès par l’ENT de l’établissement.", "k": "outil"},
    {"t": "Thonny", "u": "https://thonny.org/", "d": "Environnement Python pour débuter, avec un débogueur qui montre les appels et les variables pas à pas.", "k": "outil", "r": "Université de Tartu, logiciel libre"}
  ] },
  { t: "Cours en ligne", l: [
    {"t": "Cours de Terminale NSI d’un professeur de lycée (glassus.github.io)", "u": "https://glassus.github.io/terminale_nsi/", "d": "Site d’un professeur de lycée : tout le programme, exercices corrigés, sujets de la banque pratique commentés.", "k": "site"},
    {"t": "Progression de Terminale NSI d’un professeur de lycée (forge.apps.education.fr)", "u": "https://fjunier.forge.apps.education.fr/tnsi/", "d": "Progression complète et synthèses de cours d’un professeur, sur la forge des communs numériques éducatifs.", "k": "site"},
    {"t": "Numérique et sciences informatiques : les fondamentaux", "u": "https://www.fun-mooc.fr/fr/cours/numerique-et-sciences-informatiques-les-fondamentaux/", "d": "Cours en ligne gratuit sur FUN MOOC : données, algorithmique, programmation, architecture, réseaux, systèmes d’exploitation.", "k": "site"},
    {"t": "Python 3 : des fondamentaux aux concepts avancés du langage", "u": "https://www.fun-mooc.fr/fr/cours/python-3-des-fondamentaux-aux-concepts-avances-du-langage/", "d": "Cours en ligne gratuit sur FUN MOOC : types, fonctions, classes, exceptions et modules de Python 3.", "k": "site", "r": "Inria et Université Côte d’Azur"},
    {"t": "Pixees : informatique au lycée", "u": "https://pixees.fr/informatiquelycee/", "d": "Cours de Première et de Terminale NSI, activités et sujets d’épreuves, sur un site de médiation scientifique.", "k": "site"},
    {"t": "CS50x : Introduction to Computer Science", "u": "https://cs50.harvard.edu/x/", "d": "Cours d’introduction de l’université Harvard, en anglais : algorithmes, structures de données, Python, SQL, avec vidéos et exercices.", "k": "site", "r": "David J. Malan, Harvard University"},
    {"t": "Introduction to Algorithms (6.006), printemps 2020", "u": "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/", "d": "Cours complet du MIT en accès libre, en anglais : complexité, structures de données, tris, graphes, programmation dynamique.", "k": "site", "r": "Erik Demaine, Jason Ku, Justin Solomon, MIT OpenCourseWare, 2020"}
  ] },
  { t: "Documentation de Python (en français)", l: [
    {"t": "Tutoriel : les classes", "u": "https://docs.python.org/fr/3/tutorial/classes.html", "d": "Classes, instances, attributs et méthodes, héritage : la référence de la programmation orientée objet en Python.", "k": "site", "r": "Python Software Foundation, documentation de Python 3"},
    {"t": "Tutoriel : structures de données", "u": "https://docs.python.org/fr/3/tutorial/datastructures.html", "d": "Listes utilisées comme piles et comme files, tuples, ensembles et dictionnaires, avec leurs méthodes.", "k": "site", "r": "Python Software Foundation, documentation de Python 3"},
    {"t": "Le module collections", "u": "https://docs.python.org/fr/3/library/collections.html", "d": "Dont le type deque, la file à deux bouts dont les ajouts et retraits aux extrémités sont en temps constant.", "k": "site", "r": "Python Software Foundation, documentation de Python 3", "s": true},
    {"t": "Types natifs", "u": "https://docs.python.org/fr/3/library/stdtypes.html", "d": "Types natifs de Python, dont dict : clés hachables, opérations, vues sur les clés, les valeurs et les couples.", "k": "site", "r": "Python Software Foundation, documentation de Python 3"},
    {"t": "Nouveautés de Python 3.7", "u": "https://docs.python.org/fr/3/whatsnew/3.7.html", "d": "L’ordre d’insertion des clés d’un dictionnaire devient une garantie officielle du langage à partir de cette version.", "k": "site", "r": "Python Software Foundation, documentation de Python 3", "s": true},
    {"t": "Tutoriel : erreurs et exceptions", "u": "https://docs.python.org/fr/3/tutorial/errors.html", "d": "Lever, intercepter et définir des exceptions : try, except, raise, finally, et les messages d’erreur.", "k": "site", "r": "Python Software Foundation, documentation de Python 3"},
    {"t": "Tutoriel : les modules", "u": "https://docs.python.org/fr/3/tutorial/modules.html", "d": "Importer un module, écrire le sien, organiser des paquets et lire la documentation avec help().", "k": "site", "r": "Python Software Foundation, documentation de Python 3"},
    {"t": "Le module doctest", "u": "https://docs.python.org/fr/3/library/doctest.html", "d": "Tester une fonction à partir des exemples écrits dans sa docstring, comme dans les exercices du site.", "k": "site", "r": "Python Software Foundation, documentation de Python 3", "s": true},
    {"t": "PEP 257 : conventions pour les docstrings", "u": "https://peps.python.org/pep-0257/", "d": "Le texte de référence sur la façon d’écrire la chaîne de documentation d’une fonction, d’une classe ou d’un module.", "k": "site", "r": "David Goodger, Guido van Rossum, Python Enhancement Proposals, 2001"},
    {"t": "Le module sqlite3", "u": "https://docs.python.org/fr/3/library/sqlite3.html", "d": "Interroger une base SQLite depuis Python avec des requêtes paramétrées, comme dans le chapitre sur les bases de données.", "k": "site", "r": "Python Software Foundation, documentation de Python 3", "s": true},
    {"t": "Le module sys", "u": "https://docs.python.org/fr/3/library/sys.html", "d": "Dont sys.setrecursionlimit et sys.getrecursionlimit, la limite de profondeur des appels récursifs.", "k": "site", "r": "Python Software Foundation, documentation de Python 3"}
  ] },
  { t: "Bases de données et SQL", l: [
    {"t": "A Relational Model of Data for Large Shared Data Banks", "u": "https://doi.org/10.1145/362384.362685", "d": "L’article fondateur du modèle relationnel, cité dans l’histoire du chapitre sur les bases de données.", "k": "article", "r": "Edgar F. Codd, Communications of the ACM, vol. 13, n° 6, 1970", "s": true},
    {"t": "SQL As Understood By SQLite", "u": "https://www.sqlite.org/lang.html", "d": "Documentation officielle de SELECT, INSERT, UPDATE, DELETE et CREATE TABLE dans SQLite, en anglais.", "k": "site", "r": "Projet SQLite", "s": true},
    {"t": "The SELECT statement", "u": "https://www.sqlite.org/lang_select.html", "d": "Syntaxe complète de SELECT dans SQLite : jointures, WHERE, ORDER BY, fonctions d’agrégation, en anglais.", "k": "site", "r": "Projet SQLite"},
    {"t": "SQLite Foreign Key Support", "u": "https://www.sqlite.org/foreignkeys.html", "d": "Pourquoi SQLite ne vérifie les clés étrangères qu’après PRAGMA foreign_keys = ON, remarque technique du site.", "k": "site", "r": "Projet SQLite", "s": true},
    {"t": "Datatypes In SQLite", "u": "https://www.sqlite.org/datatype3.html", "d": "Le typage souple de SQLite par affinité de colonne, à l’origine de la remarque du site sur les domaines.", "k": "site", "r": "Projet SQLite", "s": true},
    {"t": "Basthon : carnet SQL", "u": "https://notebook.basthon.fr/?kernel=sql", "d": "Écrire et exécuter des requêtes SQL dans le navigateur, sans installation, sur une base SQLite.", "k": "outil"}
  ] },
  { t: "Algorithmes, réseaux et sécurité", l: [
    {"t": "VisuAlgo", "u": "https://visualgo.net/en", "d": "Animations des structures de données et des algorithmes (tris, arbres, graphes, plus courts chemins), en anglais.", "k": "outil", "r": "Steven Halim, National University of Singapore"},
    {"t": "Data Structure Visualizations", "u": "https://www.cs.usfca.edu/~galles/visualization/Algorithms.html", "d": "Piles, files, arbres, tables de hachage et graphes animés pas à pas, en anglais.", "k": "outil", "r": "David Galles, University of San Francisco"},
    {"t": "Le plus court chemin", "u": "https://interstices.info/le-plus-court-chemin/", "d": "L’algorithme de Dijkstra expliqué par des chercheurs, celui qu’utilise le protocole de routage OSPF.", "k": "article", "r": "Interstices, Inria"},
    {"t": "Le hachage", "u": "https://interstices.info/le-hachage/", "d": "À quoi servent les fonctions de hachage et comment elles fonctionnent, base des dictionnaires.", "k": "article", "r": "Interstices, Inria"},
    {"t": "Nombres premiers et cryptologie : l’algorithme RSA", "u": "https://interstices.info/nombres-premiers-et-cryptologie-lalgorithme-rsa/", "d": "Principe du chiffrement asymétrique RSA et rôle des nombres premiers dans sa sécurité.", "k": "article", "r": "Interstices, Inria"},
    {"t": "Vérifier la sécurité de nos communications", "u": "https://interstices.info/verifier-la-securite-de-nos-communications/", "d": "Protocoles d’authentification et attaque de l’homme du milieu sur le protocole de Needham-Schroeder.", "k": "article", "r": "Interstices, Inria"},
    {"t": "RFC 1058 : Routing Information Protocol", "u": "https://www.rfc-editor.org/rfc/rfc1058", "d": "Le texte de référence du protocole de routage RIP, fondé sur le nombre de sauts, en anglais.", "k": "pdf", "r": "Charles Hedrick, Internet Engineering Task Force, 1988"},
    {"t": "RFC 2328 : OSPF Version 2", "u": "https://www.rfc-editor.org/rfc/rfc2328", "d": "Le texte de référence du protocole de routage OSPF, fondé sur le coût des liaisons, en anglais.", "k": "pdf", "r": "John Moy, Internet Engineering Task Force, 1998"},
    {"t": "SecNumacadémie", "u": "https://secnumacademie.gouv.fr/", "d": "Cours en ligne gratuit sur la sécurité du numérique : authentification, internet, poste de travail.", "k": "site", "r": "Agence nationale de la sécurité des systèmes d’information (ANSSI)"}
  ] },
  { t: "Histoire et sources savantes", l: [
    {"t": "Recursive Functions of Symbolic Expressions and Their Computation by Machine, Part I", "u": "http://jmc.stanford.edu/articles/recursive.html", "d": "L’article qui présente LISP, langage fondé sur la récursivité, sur le site de son auteur à Stanford.", "k": "article", "r": "John McCarthy, Communications of the ACM, 1960"},
    {"t": "Notes on Structured Programming (EWD 249)", "u": "https://www.cs.utexas.edu/~EWD/ewd02xx/EWD249.PDF", "d": "Manuscrit où figure la remarque selon laquelle les tests montrent la présence des bugs, jamais leur absence.", "k": "pdf", "r": "Edsger W. Dijkstra, 1969, archives de l’université du Texas à Austin"},
    {"t": "Alan Turing, du calculable à l’indécidable", "u": "https://interstices.info/alan-turing-du-calculable-a-lindecidable/", "d": "La machine de Turing et les limites du calcul, racontées par un chercheur.", "k": "article", "r": "Interstices, Inria"},
    {"t": "Interstices", "u": "https://interstices.info/", "d": "Revue en ligne de culture scientifique en informatique publiée par Inria, avec des articles écrits par des chercheurs.", "k": "site"},
    {"t": "Gérard Berry : Algorithmes, machines et langages", "u": "https://www.college-de-france.fr/fr/chaire/gerard-berry-algorithmes-machines-et-langages-chaire-statutaire", "d": "Page de la chaire du Collège de France : cours en vidéo sur les algorithmes, les machines et les langages.", "k": "site", "r": "Gérard Berry, Collège de France, 2012-2019"},
    {"t": "Pourquoi et comment le monde devient numérique", "u": "https://www.college-de-france.fr/fr/agenda/lecon-inaugurale/pourquoi-et-comment-le-monde-devient-numerique", "d": "Leçon inaugurale de la chaire d’innovation technologique Liliane Bettencourt au Collège de France, en vidéo.", "k": "video", "r": "Gérard Berry, Collège de France, 17 janvier 2008"},
    {"t": "Computer History Museum", "u": "https://computerhistory.org/", "d": "Musée de l’histoire de l’informatique en Californie : collections, chronologies et expositions en ligne, en anglais.", "k": "site"},
    {"t": "CPython : Objects/stringlib/fastsearch.h", "u": "https://github.com/python/cpython/blob/main/Objects/stringlib/fastsearch.h", "d": "Code de la recherche de sous-chaîne de Python, mélange des algorithmes de Boyer-Moore et de Horspool.", "k": "site", "r": "Python Software Foundation, dépôt CPython", "s": true},
    {"t": "Société informatique de France", "u": "https://www.societe-informatique-de-france.fr/", "d": "Société savante des chercheurs et enseignants en informatique : bulletin 1024, prises de position sur l’enseignement.", "k": "site"},
    {"t": "AEIF, Association des enseignants d’informatique de France", "u": "https://aeif.fr/", "d": "Association de professeurs d’informatique : ressources, actualité de l’enseignement de NSI et de ses épreuves.", "k": "site"}
  ] },
  { t: "Vidéos", l: [
    {"t": "What on Earth is Recursion? - Computerphile", "u": "https://www.youtube.com/watch?v=Mv9NEXX1VHc", "d": "Computerphile, chaîne de l’université de Nottingham : la récursivité expliquée par le professeur David Brailsford, en anglais.", "k": "video"},
    {"t": "Programming Loops vs Recursion - Computerphile", "u": "https://www.youtube.com/watch?v=HXNhEYqFo0o", "d": "Computerphile : pourquoi certaines fonctions ne s’écrivent pas avec des boucles simples, en anglais avec sous-titres.", "k": "video"},
    {"t": "CS50x 2023 - Lecture 7 - SQL", "u": "https://www.youtube.com/watch?v=zrCLRC3Ci1c", "d": "Cours de l’université Harvard sur les bases de données relationnelles et SQL, avec SQLite, en anglais.", "k": "video"},
    {"t": "Le routage dynamique : OSPF – ch 4.3 (2/3)", "u": "https://www.youtube.com/watch?v=5NbsGRKm6fY", "d": "Vidéo du cours en ligne MOOC NSI : principe du protocole OSPF et calcul des plus courts chemins.", "k": "video"},
    {"t": "Dijkstra’s Algorithm - Computerphile", "u": "https://www.youtube.com/watch?v=GazC3A4OQTE", "d": "Computerphile : l’algorithme de Dijkstra déroulé à la main sur un graphe, en anglais avec sous-titres.", "k": "video"},
    {"t": "Turing & The Halting Problem - Computerphile", "u": "https://www.youtube.com/watch?v=macM_MtS_w4", "d": "Computerphile : la démonstration de Turing selon laquelle aucun programme ne peut décider de l’arrêt de tous les autres.", "k": "video"},
    {"t": "MOOC NSI : Numérique et Sciences Informatiques", "u": "https://www.youtube.com/@moocnsi", "d": "Chaîne des vidéos du cours en ligne NSI : données, programmation, architecture, réseaux et systèmes.", "k": "chaine"}
  ] }
  ],
  livres: [
    {"t": "Spécialité NSI Terminale, 24 leçons avec exercices corrigés", "d": "Cours complet et exigeant écrit par des enseignants-chercheurs, avec exercices corrigés ; édition payante.", "k": "livre", "r": "Thibaut Balabonski, Sylvain Conchon, Jean-Christophe Filliâtre, Kim Nguyen, Ellipses, 2024, ISBN 978-2-340-09653-0"}
  ]
};
PAGE_RESSOURCES.html = (function (R) {
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function item(e) {
    var tete = e.u ? '<a href="' + esc(e.u) + '" target="_blank" rel="noopener">' + esc(e.t) + "</a>" : "<b>" + esc(e.t) + "</b>";
    return "<li>" + tete + (e.s ? ' <span class="src-site">source du site</span>' : "") + (e.k === "livre" ? ' <span class="payant">payant</span>' : "") +
      '<br><span class="src">' + esc(e.d) + "</span>" + (e.r ? '<br><span class="ref">' + esc(e.r) + "</span>" : "") + "</li>";
  }
  var h = "";
  R.groupes.forEach(function (g) { h += "\n<h2>" + esc(g.t) + '</h2>\n<ul class="liens">' + g.l.map(item).join("") + "</ul>"; });
  h += '\n<h2>Manuels</h2>\n<ul class="liens">' + R.livres.map(item).join("") + "</ul>";
  return h;
})(PAGE_RESSOURCES);
