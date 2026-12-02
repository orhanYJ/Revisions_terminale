"""NSI, chapitre 2 : « Récursivité » — le cours en vidéo (site « import bac »), sur le modèle de la vidéo pilote nsi-ch1.

Chaîne des vidéos des spécialités : outils/serie-philo/generer.py, voix clonée, calage des visuels sur les mots ; moteur
nsi/serie/moteur.js (identité « flux de données ») ; type code (éditeur et terminal) ; illustrations propres à la vidéo
dans nsi/serie/illu-nsi-ch2.js (pile : la pile d'exécution ; arbre : l'arbre des appels de Fibonacci ; hanoi : les tours de
Hanoï ; dicho : la recherche dichotomique ; sierpinski : le triangle de Sierpinski).
Contenu : le chapitre 2 du site (outils/specialites/nsi/src/ch2_recursivite.js), rien au-delà ; ce qui dépasse le
programme est dit « pour aller plus loin ». Les programmes affichés sont ceux du site, parfois abrégés (documentation et
commentaires raccourcis, deux fonctions séparées) ; chaque sortie annoncée est vérifiée en exécutant le programme :
outils/serie-nsi/verif_ch2.py.
Le texte lu ne contient pas de code : il le dit avec des mots (« n moins un ») ; l'écran montre le code.
Usage : python3 outils/serie-philo/verifier.py nsi_ch2
        python3 outils/serie-nsi/verif_ch2.py
        SERIE_MOTEUR=muet PYTHONPATH=outils/serie-nsi python3 outils/serie-philo/generer.py nsi_ch2   (brouillon sans voix)
        python3 outils/serie-philo/chevauchements.py nsi-ch2

POINTS À FAIRE VÉRIFIER (contrôle indépendant avant la voix) :
- les nombres d'appels (Fibonacci : 9, 177, 21 891, 2 692 537 ; puissance rapide : 5, 11, 21 ; ⌊log₂ n⌋ + 2) et le
  nombre de déplacements de Hanoï (2ⁿ − 1) ;
- l'histoire (LISP 1958, John McCarthy ; ALGOL 60 ; Édouard Lucas 1883) : comme sur le site ;
- l'exercice 3 (Syracuse) est celui du site, « inventé pour le site, au format de l'épreuve écrite » ;
- les messages d'erreur affichés sont ceux de Python 3.13.
"""

SITE = "nsi"
CODE = "nsi-ch2"
NOTION = "Récursivité"
NUM = 2
TITRE = "Récursivité"
SUIVANT = "Chapitre 3 · Listes, piles, files"
RYTHME = "vivant"
# graphies données à la voix seulement (sous-titres et écran gardent l'orthographe normale) ; « §x » : lettre isolée
# (variable), jamais un morceau de mot ni une élision
PRONONCIATION = {
    "RecursionError": "rikeurjeune-érreur", "TypeError": "taïpe-érreur", "AssertionError": "assèrcheune-érreur",
    "None": "nonne", "True": "trou", "False": "folse", "print": "printe", "return": "riteurne", "assert": "assèrte",
    "Print": "Prinnte", "Return": "Riteurne", "else": "èlse", "len": "lène", "extend": "extènde", "append": "appennde",
    "LISP": "Lispe", "ALGOL": "Algol", "John McCarthy": "Djone Mac-Carthy", "Sierpinski": "Sierpinnski",
    "turtle": "teurteule", "sys": "sisse", "von Koch": "vonne Koke", "dicho": "dico", "kayak": "kayak", "NSI": "N-S-I", "Python Tutor": "Païtonne-Tioutor",
    "§g": "gé", "§d": "dé", "§m": "èmme", "§t": "té", "§x": "ixe", "§n": "ènne", "§f": "èffe", "§F": "èffe",
}
LIAISONS = "maths"   # jamais de liaison devant une lettre ou un nombre


def L(s):
    """Lignes d'un programme écrit dans une chaîne (la première ligne vide est ignorée)."""
    return s.strip("\n").split("\n")


# ------------------------------------------------------------------ les programmes affichés (vérifiés par verif_ch2.py)
SOMME = L('''
def somme(n):
    """Renvoie 0 + 1 + ... + n, pour n >= 0."""
    if n == 0:                  # cas de base
        return 0
    return n + somme(n - 1)     # cas récursif

print(somme(4), somme(100))
''')
FACT = L('''
def factorielle(n):
    """Renvoie n! = 1 x 2 x ... x n, avec 0! = 1."""
    if n == 0:
        return 1
    return n * factorielle(n - 1)

for k in range(6):
    print(k, factorielle(k))
''')
TRACE = L('''
def factorielle(n, prof=0):
    marge = "    " * prof
    print(marge + "appel factorielle(" + str(n) + ")")
    if n == 0:
        resultat = 1
    else:
        resultat = n * factorielle(n - 1, prof + 1)
    print(marge + "factorielle(" + str(n) + ") renvoie " + str(resultat))
    return resultat

factorielle(3)
''')
TRACE_S = """appel factorielle(3)
    appel factorielle(2)
        appel factorielle(1)
            appel factorielle(0)
            factorielle(0) renvoie 1
        factorielle(1) renvoie 1
    factorielle(2) renvoie 2
factorielle(3) renvoie 6"""
LIMITE = L('''
import sys
print(sys.getrecursionlimit())     # 1000 par défaut

def factorielle(n):
    if n == 0:
        return 1
    return n * factorielle(n - 1)

factorielle(5000)                  # 5001 appels imbriqués
''')
NEGATIF = L('''
def factorielle(n):
    if n == 0:
        return 1
    return n * factorielle(n - 1)

factorielle(-1)     # -1, -2, -3... n n'atteint jamais 0
''')
PRECOND = L('''
def factorielle(n):
    assert n >= 0, "n doit être un entier positif ou nul"
    if n == 0:
        return 1
    return n * factorielle(n - 1)

factorielle(-1)
''')
ITER = L('''
def factorielle_iter(n):
    resultat = 1
    for k in range(2, n + 1):
        resultat = resultat * k
    return resultat

print(factorielle_iter(5))
print(factorielle_iter(5000) > 10 ** 16000)   # aucun souci de pile
''')
FIB = L('''
appels = 0

def fibonacci(n):
    global appels
    appels = appels + 1
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for n in [4, 10, 20, 30]:
    appels = 0
    print(n, fibonacci(n), appels)
''')
MEMO = L('''
def fibonacci_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:          # chaque valeur n'est calculée qu'une fois
        memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]

print(fibonacci_memo(30), fibonacci_memo(100))
''')
PUIS_NAIVE = L('''
def puissance(a, n):           # a^n = a x a^(n-1)
    if n == 0:
        return 1
    return a * puissance(a, n - 1)

print(puissance(2, 10))
puissance(2, 1000000)
''')
PUIS_RAPIDE = L('''
def puissance_rapide(a, n):
    if n == 0:
        return 1
    m = puissance_rapide(a, n // 2)
    if n % 2 == 0:
        return m * m           # n pair
    return a * m * m           # n impair

print(puissance_rapide(2, 10), puissance_rapide(3, 13) == 3 ** 13)
print(puissance_rapide(2, 1000000).bit_length())   # 21 appels
''')
CHAINES = L('''
def longueur(ch):
    if ch == "":
        return 0
    return 1 + longueur(ch[1:])      # ch sans son premier caractère

def est_palindrome(mot):
    if len(mot) <= 1:
        return True
    if mot[0] != mot[-1]:
        return False
    return est_palindrome(mot[1:-1]) # sans le premier ni le dernier

print(longueur("récursif"), est_palindrome("kayak"), est_palindrome("nsi"))
''')
SOMLISTE = L('''
def somme_liste(t, i=0):
    if i == len(t):
        return 0
    return t[i] + somme_liste(t, i + 1)

print(somme_liste([4, 8, 15]))
''')
DICHO = L('''
def recherche(t, x, g, d):
    """Indice de x dans t trié, entre g et d inclus, ou -1."""
    if g > d:                              # zone vide
        return -1
    m = (g + d) // 2
    if t[m] == x:
        return m
    if t[m] < x:
        return recherche(t, x, m + 1, d)   # x est à droite
    return recherche(t, x, g, m - 1)       # ou à gauche

t = [2, 3, 5, 7, 11, 13, 17, 19, 23]
print(recherche(t, 13, 0, len(t) - 1), recherche(t, 4, 0, len(t) - 1))
''')
HANOI = L('''
def hanoi(n, depart, arrivee, intermediaire):
    """Affiche les déplacements de n disques."""
    if n == 0:
        return
    hanoi(n - 1, depart, intermediaire, arrivee)    # libérer
    print("disque", n, ":", depart, "->", arrivee)  # déplacer
    hanoi(n - 1, intermediaire, arrivee, depart)    # reposer

hanoi(3, "A", "C", "B")
''')
HANOI_S = """disque 1 : A -> C
disque 2 : A -> B
disque 1 : C -> B
disque 3 : A -> C
disque 1 : B -> A
disque 2 : B -> C
disque 1 : A -> C"""
SIERP = L('''
def sierpinski(n):
    """Liste des lignes d'un triangle de Sierpinski d'ordre n."""
    if n == 0:
        return ["*"]
    t = sierpinski(n - 1)
    marge = " " * 2 ** (n - 1)
    haut = [marge + ligne + marge for ligne in t]   # centré
    bas = [ligne + " " + ligne for ligne in t]      # côte à côte
    return haut + bas

for ligne in sierpinski(3):
    print(ligne)
''')
SIERP_S = """       *
      * *
     *   *
    * * * *
   *       *
  * *     * *
 *   *   *   *
* * * * * * * *"""
P_RETURN = L('''
def somme(n):
    if n == 0:
        return 0
    n + somme(n - 1)          # calculé... puis perdu

print(somme(3))
''')
P_PAIR = L('''
def est_pair(n):
    if n == 0:
        return True
    return est_pair(n - 2)    # 3, 1, -1, -3... on saute 0

est_pair(3)
''')
P_PRINT = L('''
def double(n):
    if n == 0:
        print(0)              # affiche au lieu de renvoyer
    else:
        print(2 + double(n - 1))

double(2)
''')
X1 = L('''
def mystere(n):
    if n == 0:
        return 0
    return n % 10 + mystere(n // 10)

print(mystere(2026))
''')
X2 = L('''
def f(n):
    if n > 0:
        print(n, end=" ")
        f(n - 1)
        print(n, end=" ")

f(3)
''')
EP_FOURNI = L('''
def recherche_dicho(t, x, g, d):
    """t est trié dans l'ordre croissant. Renvoie un indice de x
    dans t entre g et d inclus, ou -1 s'il n'y est pas."""
    if @1:
        return -1
    m = (g + d) // 2
    if t[m] == x:
        return m
    elif t[m] < x:
        return recherche_dicho(t, x, @2)
    else:
        return recherche_dicho(t, x, @3)

def cherche(t, x):
    """Renvoie un indice de x dans le tableau trié t, ou -1."""
    @4
''')
EP_REP = ["g > d", "m + 1, d", "g, m - 1", "return recherche_dicho(t, x, 0, len(t) - 1)"]
EP_BUG = L('''
def recherche_bug(t, x, g, d):
    if g > d:
        return -1
    m = (g + d) // 2
    if t[m] == x:
        return m
    elif t[m] < x:
        return recherche_bug(t, x, m, d)      # m au lieu de m + 1
    else:
        return recherche_bug(t, x, g, m - 1)

print(recherche_bug([1, 3], 3, 0, 1))
''')
EP_TESTS = L('''
def test_cherche():
    t = [1, 4, 9, 16, 25, 36, 49]
    assert cherche(t, 16) == 3
    assert cherche(t, 1) == 0          # première case
    assert cherche(t, 49) == 6         # dernière case
    assert cherche(t, 10) == -1        # absent
    assert cherche([], 5) == -1        # tableau vide
    assert cherche([7], 7) == 0        # un seul élément
    assert cherche([1, 3], 3) == 1     # le cas du bug

test_cherche()
print("tous les tests passent")
''')
VOL = L('''
def vol(n):
    """Nombre d'étapes pour atteindre 1."""
    if n == 1:
        return 0
    if n % 2 == 0:
        return 1 + vol(n // 2)
    return 1 + vol(3 * n + 1)

print(vol(6), vol(27))
''')
ALTITUDE = L('''
def altitude(n):
    """Plus grande valeur rencontrée."""
    if n == 1:
        return 1
    if n % 2 == 0:
        suivant = n // 2
    else:
        suivant = 3 * n + 1
    return max(n, altitude(suivant))

print(altitude(6), altitude(27))
''')
VOL_ITER = L('''
def vol_iter(n):
    etapes = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        etapes = etapes + 1
    return etapes

print(vol_iter(6), vol_iter(97))
''')
SQUELETTE = L('''
def f(n):
    if n == 0:            # 1. cas de base : réponse directe, sans appel
        return 1
    return n * f(n - 1)   # 2. cas récursif : appel sur un problème PLUS PETIT
                          # 3. on combine (n * ...) et on RENVOIE
''')

# états de la pile d'exécution pour factorielle(3)
PILE_FACT = [
    dict(c=[]),
    dict(c=[dict(f="factorielle(3)", v="n = 3", a="attend 3 × factorielle(2)")], note="appel factorielle(3) : un cadre"),
    dict(c=[dict(f="factorielle(3)", v="n = 3", a="attend 3 × factorielle(2)"),
            dict(f="factorielle(2)", v="n = 2", a="attend 2 × factorielle(1)")], note="descente : on empile"),
    dict(c=[dict(f="factorielle(3)", v="n = 3", a="attend 3 × factorielle(2)"),
            dict(f="factorielle(2)", v="n = 2", a="attend 2 × factorielle(1)"),
            dict(f="factorielle(1)", v="n = 1", a="attend 1 × factorielle(0)")], note="chaque cadre a son propre n"),
    dict(c=[dict(f="factorielle(3)", v="n = 3", a="attend 3 × factorielle(2)"),
            dict(f="factorielle(2)", v="n = 2", a="attend 2 × factorielle(1)"),
            dict(f="factorielle(1)", v="n = 1", a="attend 1 × factorielle(0)"),
            dict(f="factorielle(0)", v="n = 0", a="renvoie 1 : cas de base")], note="cas de base : 4 cadres empilés"),
    dict(c=[dict(f="factorielle(3)", v="n = 3", a="attend 3 × factorielle(2)"),
            dict(f="factorielle(2)", v="n = 2", a="attend 2 × factorielle(1)"),
            dict(f="factorielle(1)", v="n = 1", a="renvoie 1 × 1 = 1")], r="renvoie 1", note="remontée : on dépile"),
    dict(c=[dict(f="factorielle(3)", v="n = 3", a="attend 3 × factorielle(2)"),
            dict(f="factorielle(2)", v="n = 2", a="renvoie 2 × 1 = 2")], r="renvoie 1", note="l'appel du dessous reprend"),
    dict(c=[dict(f="factorielle(3)", v="n = 3", a="renvoie 3 × 2 = 6")], r="renvoie 2", note="dernier commencé, premier terminé"),
    dict(c=[], r="renvoie 6", note="la pile est vide : le résultat est 6"),
]
# pile de somme_liste([4, 8, 15]) : chaque cadre a son i, tous partagent la même liste
PILE_SL = [
    dict(c=[]),
    dict(c=[dict(f="somme_liste(t, 0)", v="i = 0", a="attend 4 + …")]),
    dict(c=[dict(f="somme_liste(t, 0)", v="i = 0", a="attend 4 + …"),
            dict(f="somme_liste(t, 1)", v="i = 1", a="attend 8 + …")]),
    dict(c=[dict(f="somme_liste(t, 0)", v="i = 0", a="attend 4 + …"),
            dict(f="somme_liste(t, 1)", v="i = 1", a="attend 8 + …"),
            dict(f="somme_liste(t, 2)", v="i = 2", a="attend 15 + …")]),
    dict(c=[dict(f="somme_liste(t, 0)", v="i = 0", a="attend 4 + …"),
            dict(f="somme_liste(t, 1)", v="i = 1", a="attend 8 + …"),
            dict(f="somme_liste(t, 2)", v="i = 2", a="attend 15 + …"),
            dict(f="somme_liste(t, 3)", v="i = 3", a="renvoie 0 : i == len(t)")], note="cas de base"),
    dict(c=[dict(f="somme_liste(t, 0)", v="i = 0", a="attend 4 + …"),
            dict(f="somme_liste(t, 1)", v="i = 1", a="attend 8 + …"),
            dict(f="somme_liste(t, 2)", v="i = 2", a="renvoie 15 + 0 = 15")], r="renvoie 0"),
    dict(c=[dict(f="somme_liste(t, 0)", v="i = 0", a="attend 4 + …"),
            dict(f="somme_liste(t, 1)", v="i = 1", a="renvoie 8 + 15 = 23")], r="renvoie 15"),
    dict(c=[dict(f="somme_liste(t, 0)", v="i = 0", a="renvoie 4 + 23 = 27")], r="renvoie 23"),
    dict(c=[], r="renvoie 27", note="résultat : 27"),
]
# pile de f(3) (exercice 1) : affichage à la descente et à la remontée
PILE_X2 = [
    dict(c=[]),
    dict(c=[dict(f="f(3)", v="n = 3", a="affiche 3, puis appelle f(2)")], note="affiché : 3"),
    dict(c=[dict(f="f(3)", v="n = 3", a="en attente"), dict(f="f(2)", v="n = 2", a="affiche 2, puis appelle f(1)")], note="affiché : 3 2"),
    dict(c=[dict(f="f(3)", v="n = 3", a="en attente"), dict(f="f(2)", v="n = 2", a="en attente"),
            dict(f="f(1)", v="n = 1", a="affiche 1, puis appelle f(0)")], note="affiché : 3 2 1"),
    dict(c=[dict(f="f(3)", v="n = 3", a="en attente"), dict(f="f(2)", v="n = 2", a="en attente"),
            dict(f="f(1)", v="n = 1", a="en attente"), dict(f="f(0)", v="n = 0", a="n > 0 est faux : rien")], note="affiché : 3 2 1"),
    dict(c=[dict(f="f(3)", v="n = 3", a="en attente"), dict(f="f(2)", v="n = 2", a="en attente"),
            dict(f="f(1)", v="n = 1", a="reprend : affiche 1")], note="affiché : 3 2 1 1"),
    dict(c=[dict(f="f(3)", v="n = 3", a="en attente"), dict(f="f(2)", v="n = 2", a="reprend : affiche 2")], note="affiché : 3 2 1 1 2"),
    dict(c=[dict(f="f(3)", v="n = 3", a="reprend : affiche 3")], note="affiché : 3 2 1 1 2 3"),
]


SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", humeur="mystere", carton=False, beats=[
        "{o_q}Comment calculer zéro plus un plus deux, et ainsi de suite jusqu'à cent… sans écrire une seule boucle ?",
        "{-o_q}{o_code}{o_code.1}Regarde cette fonction, somme. {o_code.3}Si n vaut zéro, elle renvoie zéro. "
        "{o_code.5}Sinon, elle renvoie n, plus… somme de n moins un. Elle s'appelle elle-même !",
        "{o_code.7}On l'essaie : {o_code.s}somme de quatre donne dix, et somme de cent, cinq mille cinquante. "
        "Pas de boucle, et pourtant le résultat est juste.",
        ("P", 0.4),
        "{-o_code}{o_q2}Comment une fonction peut-elle s'utiliser elle-même, sans tourner en rond pour toujours ? "
        "C'est tout le sujet de ce chapitre : la récursivité.",
        "{-o_q2}{plan}Voici le chemin. {plan.1}D'abord le principe, et la méthode pour écrire une fonction récursive. "
        "{plan.2}Puis ce qui se passe dans la machine : la pile d'exécution. "
        "{plan.3}Pourquoi une fonction récursive s'arrête, ou pas. "
        "{plan.4}Le coût : Fibonacci, qui explose, et la puissance rapide, qui va très vite. "
        "{plan.5}Des exemples variés : chaînes, tableaux, dichotomie, tours de Hanoï, fractales. "
        "{plan.6}Et pour finir, les pièges, et trois exercices corrigés : prédire une sortie, une épreuve pratique, et un sujet type bac.",
        "{-plan}{titre}",
        ("P", 3.4),
    ], vis={
        "o_q": dict(type="question", t="Calculer 0 + 1 + 2 + … + 100… sans aucune boucle ?"),
        "o_code": dict(type="code", fichier="somme.py", x=150, y=96, w=980, taille=25, lignes=SOMME, sortie="10 5050"),
        "o_q2": dict(type="question", t="Une fonction qui s'appelle elle-même… sans tourner en rond ?"),
        "plan": dict(type="liste", titre="Le chemin", items=[
            "Le principe, la méthode", "La pile d'exécution", "Terminaison et `RecursionError`",
            "Le coût : Fibonacci, puissance rapide", "Chaînes, tableaux, Hanoï, fractales",
            "Les pièges, trois exercices corrigés"], x=200, y=96, w=880),
        "titre": dict(type="titre", sur="NSI · Chapitre 2", t="Récursivité", sous="Le cours complet, de zéro au bac"),
    }),

    # ================================================================ I. le principe
    dict(id="principe", chap="Le principe : un problème plus petit", humeur="lumiere",
         retenir="Une fonction **récursive** s'appelle elle-même sur une donnée **plus petite**, jusqu'à un **cas de base** résolu directement.",
         beats=[
        "{def_rec}Une fonction est récursive lorsqu'elle s'appelle elle-même. "
        "Elle résout un problème en le ramenant au même problème, sur une donnée plus petite, "
        "jusqu'à un cas assez simple pour être résolu directement.",
        "{def_rec.1}Pour calculer zéro plus un, jusqu'à n, il suffit de savoir calculer la somme jusqu'à n moins un, et d'ajouter n. "
        "Et quand n vaut zéro, la réponse est zéro, sans aucun calcul.",
        "{-def_rec}{desc}Suivons somme de quatre. {desc.1}Somme de quatre, c'est quatre plus somme de trois. "
        "Mais somme de trois, on ne la connaît pas encore : l'appel attend. "
        "{desc.2}Somme de trois, c'est trois plus somme de deux. {desc.3}Somme de deux : deux plus somme de un. "
        "{desc.4}Somme de un : un plus somme de zéro. {desc.5}Et somme de zéro… vaut zéro. C'est le cas de base : enfin une réponse directe !",
        "{rem}Maintenant, les réponses remontent. {rem.1}Somme de un vaut un plus zéro : un. "
        "{rem.2}Somme de deux : deux plus un, trois. {rem.3}Somme de trois : trois plus trois, six. "
        "{rem.4}Et somme de quatre : quatre plus six, dix.",
        "{-desc}{-rem}{poup}C'est comme des poupées russes. Pour ouvrir la plus grande, on ouvre celle qu'elle contient, "
        "et ainsi de suite, jusqu'à la plus petite, qui ne s'ouvre pas. "
        "{poup.1}Il y a donc toujours deux temps : la descente, où les appels s'enchaînent et attendent, "
        "puis la remontée, où les réponses reviennent.",
        "{-poup}",
    ], vis={
        "def_rec": dict(type="def", terme="Fonction récursive", cles=["elle-même", "plus petite"],
                        t="Une fonction qui **s'appelle elle-même**. Elle ramène un problème au **même problème** sur une donnée **plus petite**, jusqu'à un cas résolu directement.",
                        etape="Somme jusqu'à $n$ = somme jusqu'à $n − 1$, plus $n$ ; pour $n = 0$, la réponse est $0$.",
                        x=150, y=160, w=980),
        "desc": dict(type="formule", titre="La descente", x=60, y=100, w=560, lignes=[
            dict(f="`somme(4) = 4 + somme(3)`"), dict(f="`somme(3) = 3 + somme(2)`", ind=True),
            dict(f="`somme(2) = 2 + somme(1)`", ind=True), dict(f="`somme(1) = 1 + somme(0)`", ind=True),
            dict(f="`somme(0) = 0`", lab="cas de base", ok=True)]),
        "rem": dict(type="formule", titre="La remontée", x=660, y=100, w=560, lignes=[
            dict(f="`somme(1) = 1 + 0 = 1`"), dict(f="`somme(2) = 2 + 1 = 3`"),
            dict(f="`somme(3) = 3 + 3 = 6`"), dict(f="`somme(4) = 4 + 6 = 10`", cadre=True)]),
        "poup": dict(type="note", titre="Des poupées russes",
                     t="On ouvre chaque poupée jusqu'à la plus petite, qui ne s'ouvre pas : c'est le **cas de base**.",
                     etape="Deux temps : la **descente** (les appels attendent), puis la **remontée** (les réponses reviennent).",
                     x=150, y=180, w=980),
    }),

    # ================================================================ II. la méthode
    dict(id="methode", chap="Cas de base, cas récursif : la méthode", humeur="calme",
         retenir="Trois questions : le **cas de base** ? la **réduction** vers une donnée plus petite ? la **combinaison**, en supposant que l'appel récursif est juste ?",
         beats=[
        "{fdef}Beaucoup de définitions mathématiques sont déjà récursives. Prenons la factorielle. "
        "{fdef.1}Factorielle de zéro vaut un. {fdef.2}Et pour n supérieur ou égal à un, factorielle de n, "
        "c'est n fois factorielle de n moins un.",
        "{-fdef}{fact}Le code recopie cette définition presque mot pour mot. "
        "{fact.3}{fact.l3-4}Si n vaut zéro, on renvoie un. {fact.5}{fact.l5}Sinon, on renvoie n fois factorielle de n moins un.",
        "{fact.l0}{fact.7}On affiche les factorielles de zéro à cinq : {fact.s}un, un, deux, six, vingt-quatre, et cent vingt.",
        "{-fact}{m3}Voici la méthode pour écrire n'importe quelle fonction récursive. Trois questions. "
        "{m3.1}Un : le cas de base. Quelle est la plus petite donnée possible, et sa réponse ? "
        "n égal zéro, une liste vide, une chaîne vide, un seul élément…",
        "{m3.2}Deux : la réduction. Comment se ramener à une donnée plus petite ? n moins un, n divisé par deux, la liste sans son premier élément…",
        "{m3.3}Trois : la combinaison. En supposant que l'appel récursif renvoie la bonne réponse pour la donnée plus petite, "
        "comment obtenir la réponse pour la donnée entière ?",
        "{-m3}{rec}Ce « supposer que l'appel marche » est le cœur de la récursivité. "
        "Ne cherche pas à suivre tous les appels dans ta tête : fais confiance à l'appel sur la donnée plus petite. "
        "{rec.1}C'est exactement le raisonnement d'une démonstration par récurrence en mathématiques.",
        "{-rec}",
    ], vis={
        "fdef": dict(type="formule", titre="La factorielle", x=200, y=170, w=880, lignes=[
            dict(f="$0! = 1$", lab="cas de base"),
            dict(f="$n! = n \\times (n-1)!$   pour $n \\geq 1$", lab="cas récursif")]),
        "fact": dict(type="code", fichier="factorielle.py", x=60, y=96, w=860, taille=23, lignes=FACT, term="droite", tw=300,
                     sortie="0 1\n1 1\n2 2\n3 6\n4 24\n5 120"),
        "m3": dict(type="liste", titre="Écrire une fonction récursive", items=[
            "**Le cas de base** : la plus petite donnée, et sa réponse directe",
            "**La réduction** : se ramener à une donnée plus petite ($n − 1$, $n$ // 2, le reste de la liste…)",
            "**La combinaison** : en **supposant** l'appel récursif juste, obtenir la réponse"], x=120, y=150, w=1040),
        "rec": dict(type="note", titre="Faire confiance à l'appel récursif",
                    t="On **suppose** que l'appel sur la donnée plus petite renvoie la bonne réponse : inutile de suivre tous les appels.",
                    etape="C'est le raisonnement d'une **démonstration par récurrence**.", x=150, y=190, w=980),
    }),

    # ================================================================ III. la pile d'exécution
    dict(id="pile", chap="La pile d'exécution", humeur="mystere",
         retenir="Chaque appel en cours a son **cadre** sur la **pile d'exécution** (paramètres, variables locales, point de reprise) : empilé à l'appel, dépilé au retour. Dernier commencé, premier terminé.",
         beats=[
        "{q_pile}Que se passe-t-il vraiment dans la machine, pendant que les appels attendent ?",
        "{-q_pile}{def_pile}Quand une fonction en appelle une autre, ou s'appelle elle-même, l'appel en cours est mis en attente. "
        "Python range alors, dans une zone de mémoire appelée la pile d'exécution, ou pile d'appels, un cadre par appel en cours. "
        "{def_pile.1}Un cadre contient les paramètres de l'appel, ses variables locales, et l'endroit où il devra reprendre.",
        "{-def_pile}{pf}{pfc}Regardons factorielle de trois. {pf.1}{pfc.l6}Premier appel : un cadre, avec n égal trois. "
        "{pfc.l4}Il calcule n fois factorielle de deux. Mais il doit d'abord attendre ce résultat.",
        "{pf.2}Deuxième cadre : factorielle de deux, avec n égal deux. {pf.3}Puis factorielle de un. "
        "Regarde bien : chaque cadre a son propre n. Ce sont des variables différentes, qui portent le même nom.",
        "{pf.4}{pfc.l2-3}Enfin factorielle de zéro : c'est le cas de base, il renvoie un directement. Quatre cadres sont empilés : c'est la descente.",
        "{pf.5}{pfc.l4}Maintenant, la remontée. Le cadre de factorielle de zéro est dépilé, et sa valeur, un, descend vers le cadre du dessous. "
        "Factorielle de un reprend là où elle s'était arrêtée : un fois un, un.",
        "{pf.6}Dépilé à son tour. Factorielle de deux reprend : deux fois un, deux. "
        "{pf.7}Et factorielle de trois : trois fois deux, six. {pf.8}La pile est vide, et le résultat est six.",
        "{pfc.l0}Le dernier appel commencé est le premier terminé. C'est exactement le principe d'une pile, "
        "la structure que tu étudieras dans le chapitre Listes, piles, files.",
        "{-pf}{-pfc}{tr}On peut même voir la pile en affichant les appels, avec une marge qui grandit avec la profondeur. "
        "{tr.l3}Chaque appel affiche qu'il commence, {tr.l8}puis ce qu'il renvoie. "
        "{tr.l0}{tr.s}La sortie dessine la descente, puis la remontée, comme un escalier.",
        "{-tr}",
    ], vis={
        "q_pile": dict(type="question", t="Pendant que les appels attendent, que se passe-t-il dans la machine ?"),
        "def_pile": dict(type="def", terme="Pile d'exécution", cles=["cadre"],
                         t="La mémoire des appels en cours : un **cadre** par appel, **empilé** à l'appel, **dépilé** quand il renvoie son résultat.",
                         etape="Un cadre : les **paramètres**, les **variables locales**, et l'endroit où **reprendre**.", x=150, y=170, w=980),
        "pfc": dict(type="code", fichier="factorielle.py", instant=True, x=24, y=110, w=480, taille=20, lignes=[FACT[0]] + FACT[2:5] + ["", "factorielle(3)"]),
        "pf": dict(type="illu", nom="pile", x=540, y=96, w=716, h=590, fw=400, cx=350, base="programme principal", etats=PILE_FACT),
        "tr": dict(type="code", fichier="trace.py", instant=True, x=40, y=78, w=1200, taille=17, lignes=TRACE, sortie=TRACE_S),
    }),

    # ================================================================ IV. terminaison
    dict(id="terminaison", chap="Terminaison et RecursionError", humeur="tension",
         retenir="Une fonction récursive **se termine** si un **variant** (entier positif) diminue strictement à chaque appel. Au-delà de **1 000** appels imbriqués : `RecursionError`.",
         beats=[
        "{q_fin}Une fonction récursive va-t-elle toujours s'arrêter ?",
        "{-q_fin}{var}Elle se termine si chaque chaîne d'appels finit par atteindre un cas de base. "
        "Pour le justifier, on exhibe une quantité entière positive qui diminue strictement à chaque appel : on l'appelle un variant. "
        "{var.1}Pour la factorielle, c'est n : il passe à n moins un, et s'arrête à zéro. Un entier positif ne peut pas diminuer indéfiniment.",
        "{-var}{lim}Mais attention : la pile d'exécution a une taille limitée. {lim.1}{lim.l1-2}On demande la limite à Python : "
        "{lim.s1}mille, par défaut. {lim.9}{lim.l9}On calcule factorielle de cinq mille : cinq mille un appels imbriqués. "
        "{lim.e}Python refuse : RecursionError. La profondeur maximale est dépassée, alors que la fonction est juste !",
        "{-lim}{neg}Et si le cas de base n'est jamais atteint ? {neg.x6}Factorielle de moins un : n vaut moins un, "
        "puis moins deux, moins trois… Il n'atteindra jamais zéro. "
        "{neg.e}On obtient la même erreur. C'est l'équivalent récursif d'une boucle infinie.",
        "{-neg}{pre}Pour s'en protéger, on écrit la précondition avec une assertion. "
        "{pre.l2}n doit être un entier positif ou nul. {pre.l7}Avec moins un, {pre.e}le programme s'arrête tout de suite, avec un message clair : AssertionError.",
        "{-pre}{plus_lim}Pour aller plus loin. Une fonction du module sys permet de relever la limite, par exemple à dix mille. "
        "{plus_lim.1}Mais la pile réelle du système peut alors déborder, et faire planter Python : c'est une rustine, pas une solution.",
        "{-plus_lim}",
    ], vis={
        "q_fin": dict(type="question", t="Une fonction récursive s'arrête-t-elle toujours ?"),
        "var": dict(type="def", terme="Variant", cles=["variant", "diminue"],
                    t="Un **entier positif** qui **diminue strictement** à chaque appel : il prouve que la fonction se termine.",
                    etape="Factorielle : $n$ devient $n − 1$… et s'arrête à $0$.", x=150, y=170, w=980),
        "lim": dict(type="code", fichier="limite.py", x=120, y=90, w=1040, taille=22, lignes=LIMITE, sortie="1000",
                    erreur="RecursionError: maximum recursion depth exceeded"),
        "neg": dict(type="code", fichier="negatif.py", instant=True, x=120, y=110, w=1040, taille=23, lignes=NEGATIF,
                    erreur="RecursionError: maximum recursion depth exceeded"),
        "pre": dict(type="code", fichier="precondition.py", instant=True, x=90, y=110, w=1100, taille=22, lignes=PRECOND,
                    erreur="AssertionError: n doit être un entier positif ou nul"),
        "plus_lim": dict(type="note", titre="Pour aller plus loin", plus=True,
                         t="`sys.setrecursionlimit(10000)` relève la limite…",
                         etape="… mais la pile du système peut déborder : une **rustine**, pas une solution.", x=150, y=200, w=980),
    }),

    # ================================================================ V. récursif ou itératif
    dict(id="iteratif", chap="Récursif ou itératif ?", humeur="calme",
         retenir="Tout algorithme récursif peut s'écrire avec des boucles, et inversement. Récursif : proche d'une définition, un cadre par appel. Itératif : quelques variables, pas de limite de pile.",
         beats=[
        "{it}Tout algorithme récursif peut s'écrire avec des boucles, au besoin en gérant soi-même une pile. Et inversement. "
        "{it.l2}Voici la factorielle itérative. Une variable résultat, qui vaut un au départ. "
        "{it.l3-4}Une boucle, qui la multiplie par deux, trois, et ainsi de suite, jusqu'à n.",
        "{it.l7}Factorielle de cinq : {it.s1}cent vingt. {it.l8}Et factorielle de cinq mille ? Aucun souci : "
        "{it.s2}on obtient bien un nombre de plus de seize mille chiffres. Aucun cadre n'est empilé.",
        "{-it}{cmp}Comparons. {cmp.1}La lisibilité : le récursif est très proche d'une définition mathématique, "
        "ou d'une structure récursive, comme un arbre. L'itératif est naturel pour un parcours simple. "
        "{cmp.2}La mémoire : un cadre de pile par appel en cours, contre quelques variables. "
        "{cmp.3}Et la limite en Python : environ mille appels imbriqués en récursif ; aucune en itératif.",
        "{cmp.4}À l'écrit, on te demande souvent l'un, puis l'autre. Sache passer de : renvoyer n fois f de n moins un, "
        "à une boucle qui accumule le résultat.",
        "{-cmp}{hist}Un mot d'histoire. {hist.1}En mille neuf cent cinquante-huit, John McCarthy conçoit LISP, "
        "un langage où la récursivité est l'outil central. "
        "{hist.2}Et en mille neuf cent soixante, ALGOL soixante autorise les procédures récursives, qui s'appuient sur une pile d'exécution.",
        "{-hist}",
    ], vis={
        "it": dict(type="code", fichier="iteratif.py", x=110, y=100, w=1060, taille=24, lignes=ITER, sortie="120\nTrue"),
        "cmp": dict(type="liste", titre="Récursif ou itératif ?", items=[
            "**Lisibilité** : récursif proche d'une définition, d'un arbre ; itératif pour un parcours simple",
            "**Mémoire** : un cadre de pile par appel en cours, contre quelques variables",
            "**Limite en Python** : environ 1 000 appels imbriqués, contre aucune",
            "**À l'écrit** : savoir passer de `return n * f(n - 1)` à une boucle"], x=110, y=130, w=1060),
        "hist": dict(type="liste", titre="L'histoire", css="dates", items=[
            "**LISP** · la récursivité comme outil central (John McCarthy)",
            "**ALGOL 60** · des procédures récursives, sur une pile d'exécution"],
            marques=["1958", "1960"], x=120, y=200, w=1040),
    }),

    # ================================================================ VI. Fibonacci
    dict(id="fibo", chap="Deux appels : Fibonacci et l'arbre d'appels", humeur="tension",
         retenir="Deux appels récursifs : les appels forment un **arbre**. Fibonacci naïf recalcule les mêmes valeurs : coût **exponentiel** (2 692 537 appels pour F(30)). Profondeur de la pile : au plus $n$.",
         beats=[
        "{fdef2}La suite de Fibonacci est définie ainsi. {fdef2.1}F de zéro vaut zéro, F de un vaut un. "
        "{fdef2.2}Et F de n, c'est F de n moins un, plus F de n moins deux. Chaque terme est la somme des deux précédents.",
        "{-fdef2}{fib}La traduction directe en Python fait deux appels récursifs. {fib.l6-7}Si n est inférieur à deux, on renvoie n. "
        "{fib.l8}Sinon, on renvoie fibonacci de n moins un, plus fibonacci de n moins deux. "
        "{fib.l4-5}On ajoute un compteur, pour savoir combien d'appels ont lieu.",
        "{fib.l0}{fib.s1}Pour quatre : F vaut trois, en neuf appels. {fib.s2}Pour dix : cinquante-cinq, en cent soixante-dix-sept appels. "
        "{fib.s3}Pour vingt : déjà plus de vingt et un mille appels. {fib.s4}Et pour trente : deux millions six cent quatre-vingt-douze mille cinq cent trente-sept appels !",
        "{-fib}{arb}Pourquoi une telle explosion ? Dessinons les appels de F de quatre. {arb.1}F de quatre appelle {arb.n1}F de trois, "
        "qui appelle {arb.n2}F de deux, qui appelle {arb.n3}F de un, puis {arb.n4}F de zéro. Puis F de trois appelle {arb.n5}F de un. "
        "Et F de quatre appelle enfin {arb.n6}F de deux, qui appelle à son tour {arb.n7}F de un, et {arb.n8}F de zéro. Les appels forment un arbre.",
        "{arb.2}Les valeurs remontent, des feuilles vers la racine : F de quatre vaut trois.",
        "{arb.3}Mais regarde : F de deux est calculé deux fois. Et F de un, trois fois. "
        "Les mêmes valeurs sont recalculées encore et encore. Pour F de trente, F de vingt-huit est calculé deux fois, "
        "F de vingt-sept trois fois, F de vingt-six cinq fois… Le coût est exponentiel.",
        "{-arb}{prof}Et la pile ? Sa hauteur, elle, ne dépasse pas n : l'arbre est large, mais pas profond. "
        "{prof.1}Le problème de Fibonacci naïf, ce n'est pas la RecursionError : c'est le temps de calcul.",
        "{-prof}{memo}Pour aller plus loin : la mémoïsation. {memo.l6-7}On mémorise chaque résultat dans un dictionnaire, "
        "pour ne le calculer qu'une seule fois. {memo.l0}{memo.s}F de trente, et même F de cent, s'obtiennent instantanément. "
        "C'est le point de départ de la programmation dynamique, un autre chapitre du programme.",
        "{-memo}",
    ], vis={
        "fdef2": dict(type="formule", titre="La suite de Fibonacci", x=180, y=170, w=920, lignes=[
            dict(f="$F(0) = 0$  et  $F(1) = 1$", lab="cas de base"),
            dict(f="$F(n) = F(n-1) + F(n-2)$   pour $n \\geq 2$", lab="cas récursif")]),
        "fib": dict(type="code", fichier="fibonacci.py", instant=True, x=40, y=84, w=780, taille=21, lignes=FIB, term="droite", tw=420,
                    sortie="4 3 9\n10 55 177\n20 6765 21891\n30 832040 2692537"),
        "arb": dict(type="illu", nom="arbre", x=140, y=100, w=1000, h=560, nw=130, pas=.75, doublons=["F(2)", "F(1)", "F(0)"], noeuds=[
            ["F(4)", -1, 3], ["F(3)", 0, 2], ["F(2)", 1, 1], ["F(1)", 2, 1], ["F(0)", 2, 0], ["F(1)", 1, 1],
            ["F(2)", 0, 1], ["F(1)", 6, 1], ["F(0)", 6, 0]]),
        "prof": dict(type="note", titre="Large, mais pas profond",
                     t="La pile ne dépasse pas $n$ cadres : l'arbre est **large**, pas **profond**.",
                     etape="Le problème de Fibonacci naïf : le **temps** (coût exponentiel), pas la `RecursionError`.", x=150, y=190, w=980),
        "memo": dict(type="code", titre="Pour aller plus loin · la mémoïsation", fichier="memo.py", instant=True, x=40, y=110, w=1200,
                     taille=20, lignes=MEMO, sortie="832040 354224848179261915075"),
    }),

    # ================================================================ VII. puissance rapide
    dict(id="puissance", chap="Diviser l'exposant par deux : la puissance rapide", humeur="lumiere",
         retenir="Puissance naïve : $n + 1$ appels. Puissance rapide : on divise l'exposant par 2, ⌊log₂ n⌋ + 2 appels. De $n$ à log₂ n : un premier **diviser pour régner**.",
         beats=[
        "{pn}Pour calculer a puissance n, la méthode naïve dit : a puissance n, c'est a fois a puissance n moins un. "
        "{pn.l1-4}C'est une fonction récursive toute simple, qui fait n plus un appels. "
        "{pn.l6}Deux puissance dix : {pn.s}mille vingt-quatre. {pn.l7}Mais deux puissance un million : {pn.e}RecursionError. Un million d'appels imbriqués, c'est beaucoup trop.",
        "{-pn}{dec}Or il y a une astuce. {dec.1}a puissance dix, c'est le carré de a puissance cinq. "
        "{dec.2}a puissance cinq, c'est a, fois le carré de a puissance deux. {dec.3}a puissance deux, c'est le carré de a puissance un. "
        "{dec.4}Et a puissance un, c'est a, fois le carré de a puissance zéro. "
        "En divisant l'exposant par deux à chaque étape, on ne fait que cinq appels, au lieu de onze.",
        "{-dec}{pr}{pr.l4}En Python : on calcule m, la puissance de a pour l'exposant n divisé par deux, en division entière. "
        "{pr.l5-6}Si n est pair, on renvoie m fois m. {pr.l7}S'il est impair, a fois m fois m.",
        "{pr.l9}On vérifie : {pr.s1}mille vingt-quatre, et trois puissance treize est juste. "
        "{pr.l10}Et deux puissance un million ? {pr.s2}Un nombre d'un million et un chiffres en binaire, obtenu en vingt et un appels seulement.",
        "{-pr}{tab}Comparons le nombre d'appels. {tab.1}Pour un exposant de dix : onze appels naïfs, contre cinq. "
        "{tab.2}Pour mille : mille un, contre onze. {tab.3}Pour un million : la méthode naïve échoue, la méthode rapide fait vingt et un appels.",
        "{tab.4}Le nombre d'appels de la version rapide est la partie entière de log en base deux de n, plus deux. "
        "C'est un coût logarithmique. Le programme officiel insiste sur ce passage de n à log de n. "
        "Et c'est un premier exemple de la méthode diviser pour régner.",
        "{-tab}",
    ], vis={
        "pn": dict(type="code", fichier="puissance.py", instant=True, x=110, y=110, w=1060, taille=24, lignes=PUIS_NAIVE, sortie="1024",
                   erreur="RecursionError: maximum recursion depth exceeded"),
        "dec": dict(type="formule", titre="Diviser l'exposant par 2", x=180, y=110, w=920, lignes=[
            dict(f="$a^{10} = (a^{5})^2$", lab="10 est pair."), dict(f="$a^{5} = a \\times (a^{2})^2$", lab="5 est impair."),
            dict(f="$a^{2} = (a^{1})^2$"), dict(f="$a^{1} = a \\times (a^{0})^2$", n="5 appels : exposants 10, 5, 2, 1, 0")]),
        "pr": dict(type="code", fichier="puissance_rapide.py", x=60, y=100, w=1160, taille=22, lignes=PUIS_RAPIDE, sortie="1024 True\n1000001"),
        "tab": dict(type="liste", titre="Nombre d'appels", items=[
            "Exposant **10** : 11 (naïf) contre **5** (rapide)", "Exposant **1 000** : 1 001 contre **11**",
            "Exposant **1 000 000** : `RecursionError` contre **21**",
            "Rapide : ⌊log₂ n⌋ + 2 appels, un coût **logarithmique** : diviser pour régner"], x=120, y=140, w=1040),
    }),

    # ================================================================ VIII. chaînes et tableaux
    dict(id="tableaux", chap="Récursivité sur les chaînes et les tableaux", humeur="lumiere",
         retenir="Une chaîne ou une liste : « vide », ou « un premier élément suivi du reste ». Pour un tableau, on passe un **indice** plutôt que de copier (`t[1:]`). Dichotomie récursive : environ log₂ n appels.",
         beats=[
        "{ch}Une chaîne de caractères, ou une liste, peut se voir récursivement : soit elle est vide, soit c'est un premier élément suivi du reste. "
        "{ch.l1-4}La longueur d'une chaîne : zéro si elle est vide ; sinon, un, plus la longueur de la chaîne sans son premier caractère.",
        "{ch.l6-11}Un palindrome, comme kayak : un mot d'au plus une lettre en est un. Si la première et la dernière lettre diffèrent, ce n'en est pas un. "
        "Sinon, on recommence sans la première ni la dernière lettre.",
        "{ch.l0}{ch.s}Résultat : huit lettres pour récursif ; kayak est un palindrome ; N-S-I n'en est pas un.",
        "{-ch}{sl}{psl}Attention : découper une chaîne ou une liste en crée une copie, à chaque appel, ce qui coûte du temps. "
        "Pour un tableau, on préfère passer un indice en paramètre. {sl.l1}Voici somme liste, avec un indice i. "
        "{sl.l2-3}Si i atteint la longueur du tableau, il n'y a plus rien à ajouter : zéro. {sl.l4}Sinon, la case i, plus la somme à partir de i plus un.",
        "{sl.l6}Suivons-la sur la liste quatre, huit, quinze. {psl.1}Un cadre, avec i égal zéro. {psl.2}Puis i égal un. {psl.3}Puis deux. "
        "{psl.4}Et i égal trois : c'est la longueur de la liste, le cas de base renvoie zéro.",
        "Regarde les liens verts : chaque cadre a son propre i, mais tous partagent la même liste. Aucune copie n'est faite. "
        "{psl.5}La remontée : quinze plus zéro, {psl.6}huit plus quinze, vingt-trois, {psl.7}et quatre plus vingt-trois, {psl.8}{sl.s}vingt-sept.",
        "{-sl}{-psl}{dc}C'est ainsi qu'on écrit la recherche dichotomique, vue en Première, en version récursive. "
        "{dc.l3-4}Si la zone de recherche est vide, g plus grand que d, on renvoie moins un. "
        "{dc.l5}Sinon, on regarde la case du milieu. {dc.l6-7}Si c'est x, on a trouvé. "
        "{dc.l8-9}Si elle est plus petite que x, on cherche à droite, de m plus un à d. {dc.l10}Sinon, à gauche, de g à m moins un.",
        "{dc.l0}{dd}On cherche treize. {dd.1}Le milieu est la case quatre : onze, trop petit. On cherche à droite. "
        "{dd.2}Nouvelle zone, de cinq à huit. Le milieu est la case six : dix-sept, trop grand. On cherche à gauche. "
        "{dd.3}La zone se réduit à la case cinq : treize. Trouvé, à l'indice cinq.",
        "{dc.s}Le programme affiche cinq, et moins un pour quatre, qui est absent. "
        "Le variant est la taille de la zone, d moins g plus un, divisée environ par deux à chaque appel : "
        "une vingtaine d'appels suffit pour un tableau d'un million d'éléments.",
        "{-dc}{-dd}",
    ], vis={
        "ch": dict(type="code", fichier="chaines.py", instant=True, x=60, y=96, w=1160, taille=21, lignes=CHAINES, sortie="8 True False"),
        "sl": dict(type="code", fichier="somme_liste.py", instant=True, x=20, y=130, w=470, taille=16, lignes=SOMLISTE, sortie="27"),
        "psl": dict(type="illu", nom="pile", x=500, y=96, w=760, h=590, fw=360, cx=300, base="programme principal", partage="[4, 8, 15]",
                    partage_leg="t : une seule liste", pw=180, py=8, etats=PILE_SL),
        "dc": dict(type="code", fichier="dichotomie.py", instant=True, x=20, y=84, w=740, taille=15, lignes=DICHO, sortie="5 -1"),
        "dd": dict(type="illu", nom="dicho", x=780, y=170, w=480, h=380, t=[2, 3, 5, 7, 11, 13, 17, 19, 23], cherche=13, etats=[
            dict(g=0, d=8, m=None, note=""), dict(g=0, d=8, m=4, note="t[4] = 11 < 13 : à droite"),
            dict(g=5, d=8, m=6, note="t[6] = 17 > 13 : à gauche"), dict(g=5, d=5, m=5, ok=True, note="t[5] = 13 : trouvé, indice 5")]),
    }),

    # ================================================================ IX. Hanoï et fractales
    dict(id="hanoi", chap="Hanoï et les fractales", humeur="mystere",
         retenir="Hanoï : déplacer $n − 1$ disques, le grand, puis $n − 1$ disques : $2^n − 1$ déplacements. Une fractale contient des copies réduites d'elle-même : la récursivité la dessine naturellement.",
         beats=[
        "{hq}Un casse-tête célèbre : les tours de Hanoï. Il faut déplacer une pile de disques du piquet A au piquet C. "
        "Un seul disque à la fois, et jamais un disque sur un plus petit.",
        "{-hq}{hn}L'idée récursive tient en trois temps. Avec trois disques : d'abord, déplacer les deux disques du dessus sur le piquet intermédiaire, B. "
        "{hn.1}Le petit va en C, {hn.2}le moyen en B, {hn.3}et le petit le rejoint. Le grand disque est libéré.",
        "{hn.4}Ensuite, on déplace le grand disque, de A vers C.",
        "{hn.5}Enfin, on repose les deux disques sur lui : le petit en A, {hn.6}le moyen en C, {hn.7}et le petit par-dessus. Sept coups.",
        "Et pour déplacer deux disques, on refait la même chose avec un disque… C'est un problème plus petit : la récursivité.",
        "{-hn}{hc}{hc.l5}Le code tient en trois lignes. Déplacer n moins un disques de départ vers l'intermédiaire. "
        "{hc.l6}Afficher le déplacement du grand disque. {hc.l7}Puis déplacer les n moins un disques de l'intermédiaire vers l'arrivée. "
        "{hc.l3-4}Et le cas de base : zéro disque, rien à faire.",
        "{hc.l0}{hc.s}Les sept déplacements s'affichent, exactement ceux de l'animation.",
        "{-hc}{hcout}Combien de coups en tout ? Deux puissance n, moins un. Sept pour trois disques, mille vingt-trois pour dix. "
        "{hcout.1}Le casse-tête a été publié en mille huit cent quatre-vingt-trois par le mathématicien français Édouard Lucas.",
        "{-hcout}{sp}Autre domaine : les fractales, des figures qui contiennent des copies réduites d'elles-mêmes. Voici le triangle de Sierpinski. "
        "{sp.1}À l'ordre un, un triangle devient trois triangles deux fois plus petits. {sp.2}Puis chacun devient trois triangles. "
        "{sp.3}Et ainsi de suite. {sp.4}Une figure définie à partir d'elle-même : la récursivité la dessine naturellement.",
        "{-sp}{sc}{sc.l3-4}En version texte : à l'ordre zéro, une étoile. {sc.l5}Sinon, on calcule le triangle d'ordre n moins un. "
        "{sc.l7}On le place une fois en haut, centré, {sc.l8}et deux fois en bas, côte à côte. {sc.l0}{sc.s}Voici l'ordre trois.",
        "{-sc}{sp_note}Le module turtle permet de dessiner de la même façon le flocon de von Koch, ou un arbre fractal : chaque branche porte deux branches plus petites. "
        "{sp_note.1}Et tu retrouveras la récursivité partout : arbres, parcours de graphes, tri fusion.",
        "{-sp_note}",
    ], vis={
        "hq": dict(type="question", t="Déplacer la tour de A vers C : un disque à la fois, jamais sur un plus petit."),
        "hn": dict(type="illu", nom="hanoi", x=110, y=100, w=1060, h=560, n=3),
        "hc": dict(type="code", fichier="hanoi.py", instant=True, x=40, y=84, w=890, taille=19, lignes=HANOI, term="droite", tw=310, sortie=HANOI_S),
        "hcout": dict(type="def", terme="Tours de Hanoï", cles=["2"],
                      t="$2^n − 1$ déplacements : **7** pour 3 disques, **1 023** pour 10.",
                      etape="Casse-tête publié en 1883 par le mathématicien français Édouard Lucas.", x=150, y=190, w=980),
        "sp": dict(type="illu", nom="sierpinski", x=200, y=96, w=880, h=600, ordre=4),
        "sc": dict(type="code", fichier="sierpinski.py", instant=True, x=40, y=96, w=900, taille=19, lignes=SIERP, term="droite", tw=300, sortie=SIERP_S),
        "sp_note": dict(type="note", titre="Des domaines variés",
                        t="Avec `turtle` : le flocon de von Koch, un arbre fractal (chaque branche porte deux branches plus petites).",
                        etape="Plus tard : arbres, parcours de graphes, tri fusion.", x=150, y=190, w=980),
    }),

    # ================================================================ X. pièges
    dict(id="pieges", chap="Les pièges classiques", humeur="tension",
         retenir="`return` devant la combinaison ; **toutes** les valeurs doivent atteindre un cas de base ; **renvoyer**, pas afficher ; chaque appel a ses variables, mais une liste est partagée ; Fibonacci naïf : coût exponentiel.",
         beats=[
        "{p1}Faisons le tour des pièges. Premier piège : oublier le return devant l'appel récursif. "
        "{p1.x4}Ici, la somme est calculée… puis perdue. {p1.l6}On affiche somme de trois. "
        "{p1.e}TypeError ! Sans return, la fonction renvoie None. L'appel du dessus essaie alors d'ajouter un entier et None. "
        "Le cas récursif doit renvoyer la combinaison.",
        "{-p1}{p2}Deuxième piège : un cas de base jamais atteint. {p2.x4}Cette fonction, qui teste si n est pair, enlève deux à chaque appel. "
        "{p2.l6}Avec trois : un, puis moins un, moins trois… On saute par-dessus zéro. {p2.e}RecursionError. "
        "Il faut un cas de base pour un, ou un test : n inférieur ou égal à un. Vérifie toujours que toutes les valeurs atteignent un cas de base.",
        "{-p2}{p3}Troisième piège : afficher au lieu de renvoyer. {p3.x3}Print montre une valeur à l'écran, mais la fonction renvoie None. "
        "{p3.s}On voit s'afficher zéro, {p3.e}puis l'erreur : deux plus None. "
        "Une fonction récursive qui calcule doit renvoyer ; on affiche seulement le résultat final.",
        "{-p3}{p4}Deux derniers pièges. {p4.1}Croire que les variables sont partagées entre les appels : chaque appel a ses propres variables locales. "
        "Modifier n dans un appel ne change pas le n de l'appel qui attend. En revanche, une liste passée en paramètre est le même objet pour tous les appels : "
        "la modifier se voit partout.",
        "{p4.2}Et écrire Fibonacci naïf pour de grands n. Le résultat est juste, mais F de quarante demande plus de trois cents millions d'appels. "
        "Si on te demande ce qu'on peut reprocher à cette fonction : des calculs redondants, un coût exponentiel. La solution : la mémoïsation.",
        "{-p4}",
    ], vis={
        "p1": dict(type="code", fichier="piege1.py", instant=True, x=90, y=110, w=1100, taille=24, lignes=P_RETURN,
                   erreur="TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'"),
        "p2": dict(type="code", fichier="piege2.py", instant=True, x=90, y=110, w=1100, taille=24, lignes=P_PAIR,
                   erreur="RecursionError: maximum recursion depth exceeded"),
        "p3": dict(type="code", fichier="piege3.py", instant=True, x=90, y=110, w=1100, taille=24, lignes=P_PRINT, sortie="0",
                   erreur="TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'"),
        "p4": dict(type="liste", titre="Deux autres pièges", items=[
            "Chaque appel a **ses** variables locales… mais une **liste** passée en paramètre est **partagée**",
            "Fibonacci naïf pour de grands $n$ : F(40) demande plus de 300 millions d'appels"],
            marques=["!", "!"], x=120, y=170, w=1040),
    }),

    # ================================================================ XI. exercice 1 : prédis la sortie
    dict(id="exo1", chap="Exercice 1 · prédis la sortie", humeur="tension", beats=[
        "{ex1}Place à l'entraînement. Premier exercice : prédis la sortie. Lis ce programme sans l'exécuter, et écris ce qu'il affiche. "
        "{ex1.l2-3}Attention : la fonction f affiche n une première fois, {ex1.l4}s'appelle sur n moins un, {ex1.l5}puis affiche n une seconde fois.",
        "{ex1.l0}{pa1}À toi. Mets la vidéo sur pause, et écris exactement ce que le programme affiche. {pa1.stop}",
        ("P", 1.0),
        "{-pa1}{-ex1}{ex1c}{px}Correction, avec la pile. {px.1}{ex1c.l3}L'appel f de trois affiche trois, puis appelle f de deux. "
        "{px.2}Qui affiche deux. {px.3}Puis f de un affiche un. "
        "{px.4}{ex1c.l2}Et f de zéro ? n plus grand que zéro est faux : il n'affiche rien. C'est le cas de base.",
        "{px.5}{ex1c.l5}La remontée : f de un reprend, après son appel, et affiche un. {px.6}Puis f de deux affiche deux. {px.7}Et f de trois affiche trois.",
        "{ex1c.l0}{ex1c.s}Résultat : trois, deux, un, un, deux, trois. Ce qui est avant l'appel s'affiche à la descente ; ce qui est après, à la remontée.",
        "{-ex1c}{-px}{ex1b}Une deuxième, plus rapide. {ex1b.l4}Mystère de n renvoie n modulo dix, plus mystère de n divisé par dix, division entière. "
        "{ex1b.l6}Que vaut mystère de deux mille vingt-six ?",
        "{ex1b.l0}{pa1b}À toi : une seule valeur à trouver. Mets sur pause, et écris-la avant la correction. {pa1b.stop}",
        ("P", 1.0),
        "{-pa1b}{-ex1b}{ex1bc}{ex1bc.l4}Le reste de n par dix, c'est le dernier chiffre. Et n divisé par dix, c'est le nombre sans son dernier chiffre. "
        "{ex1bc.s}Mystère calcule donc la somme des chiffres : six, plus deux, plus zéro, plus deux : dix.",
        "{-ex1bc}",
    ], vis={
        "ex1": dict(type="code", titre="Exercice 1 · prédis la sortie", fichier="mystere1.py", instant=True, x=30, y=110, w=700, taille=25, lignes=X2),
        "pa1": dict(type="pause", t="Qu'affiche `f(3)` ?", x=760, y=150, w=490),
        "ex1c": dict(type="code", fichier="mystere1.py", instant=True, x=24, y=110, w=520, taille=22, lignes=X2, sortie="3 2 1 1 2 3"),
        "px": dict(type="illu", nom="pile", x=560, y=96, w=700, h=590, fw=460, cx=280, sommet="droite", base="programme principal", etats=PILE_X2),
        "ex1b": dict(type="code", titre="Exercice 1 · deuxième programme", fichier="mystere2.py", instant=True, x=30, y=110, w=700, taille=25, lignes=X1),
        "pa1b": dict(type="pause", t="Que vaut `mystere(2026)` ?", x=760, y=150, w=490),
        "ex1bc": dict(type="code", fichier="mystere2.py", instant=True, x=200, y=110, w=880, taille=25, lignes=X1, sortie="10"),
    }),

    # ================================================================ XII. exercice 2 : épreuve pratique
    dict(id="exo2", chap="Exercice 2 · épreuve pratique : la dichotomie", humeur="tension", beats=[
        "{epq}Deuxième exercice, au format de l'épreuve pratique : sur machine, avec un programme fourni. "
        "On veut la recherche dichotomique, en version récursive.",
        "{epq.1}Un : compléter la fonction recherche dicho. {epq.2}Deux : compléter la fonction cherche, qui l'appelle sur tout le tableau. "
        "{epq.3}Trois : une version écrite par un camarade plante ; expliquer pourquoi. {epq.4}Quatre : écrire des tests, avec des cas limites. "
        "{epq.5}Et cinq, à l'oral : pourquoi la fonction se termine-t-elle, et combien d'appels au plus, pour un million d'éléments ?",
        "{-epq}{ep}Voici le programme fourni, avec ses trous. {ep.l4}Ligne quatre, la condition d'arrêt. "
        "{ep.l10}Ligne dix, et {ep.l12}ligne douze, les arguments des appels récursifs. {ep.l16}Et la fonction cherche, à écrire.",
        "{ep.l0}{pa_ep}À toi. Mets sur pause, et réponds aux cinq questions. Si tu as un ordinateur, tape le programme et teste-le. {pa_ep.stop}",
        ("P", 1.0),
        "{-pa_ep}{-ep}{epc}{epc.q1}{ec}Correction. Question un. {ec.r1}Ligne quatre : g plus grand que d. La zone de recherche est vide, x n'y est pas. "
        "{ec.r2}Ligne dix : m plus un, et d. {ec.r3}Ligne douze : g, et m moins un. "
        "On exclut m, la case déjà testée : c'est ce qui garantit que la zone rétrécit.",
        "{epc.q2}{ec.r4}Question deux : cherche renvoie recherche dicho de t, x, zéro, et la longueur de t moins un. "
        "Cette fonction enveloppe cache les paramètres techniques g et d à l'utilisateur.",
        "{-ec}{epc.q3}{eb}Question trois : la version du camarade. {eb.x8}Elle rappelle la fonction avec m, au lieu de m plus un. "
        "{eb.l12}Avec la liste un, trois, on cherche trois : g vaut zéro, d vaut un, donc m vaut zéro. "
        "La case zéro contient un, plus petit que trois : on appelle la fonction avec zéro et un… exactement les mêmes arguments !",
        "{eb.e}La zone ne rétrécit jamais, le cas de base n'est jamais atteint : RecursionError. Il faut écrire m plus un.",
        "{-eb}{epc.q4}{et}Question quatre : les tests. {et.l3}Un cas courant, {et.l4}la première case, {et.l5}la dernière, "
        "{et.l6}une valeur absente, {et.l7}le tableau vide, {et.l8}un seul élément, {et.l9}et le cas qui piégeait la version du camarade. "
        "{et.l0}{et.s}Tous les tests passent.",
        "{-et}{epc.q5}{eo}Question cinq, à l'oral. {eo.1}La taille de la zone, d moins g plus un, est un entier positif "
        "qui diminue strictement : elle est au moins divisée par deux à chaque appel. Quand elle devient nulle, g dépasse d, et on s'arrête. "
        "{eo.2}Un million, c'est environ deux puissance vingt : une vingtaine d'appels au plus. Contre un million de comparaisons pour une recherche séquentielle.",
        "{-eo}{-epc}",
    ], vis={
        "epq": dict(type="exo", niveau="difficile", etiquette="Exercice 2 · épreuve pratique", titre="La dichotomie récursive",
                    enonce=["`recherche_dicho(t, x, g, d)` cherche `x` dans le tableau trié `t`, entre les indices `g` et `d` inclus."],
                    questions=["Compléter `recherche_dicho` (lignes 4, 10 et 12).",
                               "Compléter `cherche(t, x)`, qui l'appelle sur tout le tableau.",
                               "Une version bugguée lève `RecursionError` : expliquer et corriger.",
                               "Écrire des tests, dont des cas limites.",
                               "À l'oral : pourquoi la fonction se termine-t-elle ? Combien d'appels pour un million d'éléments ?"]),
        "ep": dict(type="code", fichier="dichotomie.py", instant=True, x=24, y=84, w=830, taille=17, lignes=EP_FOURNI, rep=EP_REP),
        "pa_ep": dict(type="pause", t="Compléter, expliquer, tester.", sous="Mets la vidéo sur pause, puis reprends pour la correction.",
                      x=876, y=110, w=384),
        "epc": dict(type="exo", mode="coin", niveau="difficile", etiquette="Exercice 2 · épreuve pratique", titre="La dichotomie",
                    donnees=["`t` trié, zone `[g, d]`"], questions=["compléter", "`cherche`", "le bug", "les tests", "l'oral"]),
        "ec": dict(type="code", fichier="dichotomie.py", instant=True, x=520, y=96, w=736, taille=15, lignes=EP_FOURNI, rep=EP_REP),
        "eb": dict(type="code", fichier="version_bugguee.py", instant=True, x=520, y=96, w=736, taille=16, lignes=EP_BUG,
                   erreur="RecursionError: maximum recursion depth exceeded"),
        "et": dict(type="code", fichier="tests.py", instant=True, x=520, y=96, w=736, taille=16, lignes=EP_TESTS, sortie="tous les tests passent"),
        "eo": dict(type="liste", titre="À l'oral", items=[
            "**Terminaison** : `d − g + 1` est un entier positif, au moins divisé par 2 à chaque appel",
            "**Un million** ≈ $2^{20}$ : une vingtaine d'appels, contre un million de comparaisons"],
            marques=["?", "?"], x=530, y=170, w=720),
    }),

    # ================================================================ XIII. exercice 3 : type bac (écrit)
    dict(id="exo3", chap="Exercice 3 · type bac : la suite de Syracuse", humeur="tension", beats=[
        "{ex3}Troisième exercice, au format de l'épreuve écrite. On part d'un entier n, supérieur ou égal à un. "
        "S'il est pair, on le divise par deux. S'il est impair, on le multiplie par trois, et on ajoute un. Et on recommence. "
        "La conjecture de Syracuse affirme qu'on finit toujours par atteindre un.",
        "Le temps de vol de n est le nombre d'étapes pour atteindre un ; l'altitude, la plus grande valeur rencontrée. "
        "{ex3.1}Six questions. Un : la suite qui part de six, son temps de vol, son altitude. {ex3.2}Deux : une fonction récursive, vol. "
        "{ex3.3}Trois : le cas de base, le cas récursif, et peut-on prouver que vol se termine ? "
        "{ex3.4}Quatre : combien de cadres dans la pile pour vol de vingt-sept, qui vaut cent onze ? {ex3.5}Cinq : une fonction récursive, altitude. "
        "{ex3.6}Et six : une version itérative de vol.",
        "{pa3}C'est un exercice au format du bac. Prends le temps : mets sur pause, et rédige tout sur une feuille. {pa3.stop}",
        ("P", 1.0),
        "{-pa3}{-ex3}{ex3c}{ex3c.q1}{s1}Correction. Question un. {s1.1}Six est pair : trois. Trois est impair : dix. "
        "Puis cinq, seize, huit, quatre, deux, et un. {s1.2}Huit étapes : le temps de vol de six est huit. Et l'altitude est seize.",
        "{-s1}{ex3c.q2}{vo}Question deux. {vo.l3-4}Cas de base : le temps de vol de un est zéro. "
        "{vo.l5-6}Si n est pair, une étape de plus que le temps de vol de n divisé par deux. {vo.l7}Sinon, une étape de plus que celui de trois n plus un. "
        "Utilise bien la division entière, pour garder un entier. {vo.l0}{vo.s}On retrouve huit pour six, et cent onze pour vingt-sept.",
        "{-vo}{ex3c.q3}{s3}Question trois. {s3.1}Le cas de base, c'est n égal un ; le cas récursif, l'appel sur le nombre suivant. "
        "Mais peut-on prouver que vol se termine ? {s3.2}Non ! Contrairement à la factorielle, on ne connaît aucun variant : "
        "le nombre suivant peut être plus grand, trois n plus un. "
        "{s3.3}Prouver que vol se termine pour tout n, ce serait démontrer la conjecture de Syracuse, qui reste un problème ouvert. "
        "On sait seulement, par des calculs sur ordinateur, qu'elle est vraie pour un très grand nombre d'entiers.",
        "{-s3}{ex3c.q4}{s4}Question quatre. {s4.1}Les appels vol de vingt-sept, vol de quatre-vingt-deux, et ainsi de suite jusqu'à vol de un, "
        "sont tous en attente en même temps : cent onze plus un, cent douze cadres. "
        "{s4.2}C'est bien en dessous de la limite de mille : Python fait le calcul sans problème.",
        "{-s4}{ex3c.q5}{al}Question cinq : altitude. {al.l3-4}Cas de base : l'altitude de un est un. "
        "{al.l5-8}Sinon, on calcule le nombre suivant. {al.l9}Et on renvoie le maximum entre n et l'altitude du suivant. "
        "{al.l0}{al.s}Seize pour six, et neuf mille deux cent trente-deux pour vingt-sept.",
        "{-al}{ex3c.q6}{vi}Question six : la version itérative. {vi.l3}Tant que n est différent de un, "
        "{vi.l4-7}on remplace n par le suivant, {vi.l8}et on compte une étape. {vi.l0}{vi.s}Huit pour six, cent dix-huit pour quatre-vingt-dix-sept.",
        "{-vi}{-ex3c}{meth}Pour finir, la méthode de l'écrit. {meth.1}Écris le cas de base en premier. "
        "{meth.2}Vérifie que chaque appel se rapproche du cas de base, et justifie la terminaison par un variant. "
        "{meth.3}Mets le return devant la combinaison. {meth.4}Et soigne le vocabulaire : cas de base, appel récursif, pile d'exécution. "
        "À partir de la session deux mille vingt-sept, la maîtrise de la langue compte pour deux points sur vingt.",
        "{-meth}",
    ], vis={
        "ex3": dict(type="exo", niveau="bac", etiquette="Exercice 3 · type bac", titre="La suite de Syracuse", x=30, y=70, w=830,
                    enonce=["$n$ pair : $n$ // 2 ; impair : $3n + 1$ ; jusqu'à 1. **Vol** : nombre d'étapes ; **altitude** : valeur maximale."],
                    questions=["Partir de 6 : vol, altitude.", "Écrire `vol(n)`, récursive.",
                               "Cas de base, cas récursif. `vol` se termine-t-elle ?",
                               "`vol(27)` = 111 : cadres dans la pile ?",
                               "Écrire `altitude(n)`, récursive.", "Écrire `vol_iter(n)`, itérative."]),
        "pa3": dict(type="pause", t="Les six questions, rédigées comme sur une copie.",
                    sous="Mets la vidéo sur pause, puis reprends pour la correction.", x=884, y=150, w=376),
        "ex3c": dict(type="exo", mode="coin", niveau="bac", etiquette="Exercice 3 · type bac", titre="Syracuse",
                     donnees=["pair : $n$ // 2", "impair : $3n + 1$"],
                     questions=["partir de 6", "`vol`", "terminaison", "la pile", "`altitude`", "itératif"]),
        "s1": dict(type="formule", x=540, y=150, w=700, lignes=[
            dict(f="6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1", taille=24), dict(f="temps de vol : **8** ; altitude : **16**", ok=True)]),
        "vo": dict(type="code", fichier="syracuse.py", instant=True, x=530, y=110, w=726, taille=18, lignes=VOL, sortie="8 111"),
        "s3": dict(type="liste", titre="Terminaison ?", items=[
            "Cas de base : $n = 1$ ; cas récursif : l'appel sur le nombre suivant",
            "**Aucun variant connu** : le suivant peut être plus grand ($3n + 1$)",
            "Le prouver, c'est démontrer la conjecture : un **problème ouvert**"], x=530, y=140, w=726),
        "s4": dict(type="liste", titre="La pile", items=[
            "`vol(27)`, `vol(82)`, …, `vol(1)` en attente : **112 cadres**",
            "Bien moins que la limite de 1 000 : aucun problème"], x=530, y=170, w=726),
        "al": dict(type="code", fichier="syracuse.py", instant=True, x=530, y=96, w=726, taille=17, lignes=ALTITUDE, sortie="16 9232"),
        "vi": dict(type="code", fichier="syracuse.py", instant=True, x=530, y=96, w=726, taille=18, lignes=VOL_ITER, sortie="8 118"),
        "meth": dict(type="liste", titre="À l'écrit", items=[
            "Le **cas de base** en premier", "Chaque appel se rapproche du cas de base : un **variant**",
            "`return` devant la combinaison", "Le vocabulaire : cas de base, appel récursif, pile d'exécution"],
            marques=["✓"] * 4, x=150, y=150, w=980),
    }),

    # ================================================================ XIV. récapitulatif
    dict(id="recap", chap="Ce qu'il faut savoir pour le bac", humeur="lumiere", beats=[
        "{carte}Récapitulons. {carte.1}Une fonction récursive s'appelle elle-même sur une donnée plus petite, avec un cas de base. "
        "{carte.2}Chaque appel a son cadre sur la pile d'exécution : on empile à la descente, on dépile à la remontée. "
        "{carte.3}Elle se termine grâce à un variant ; au-delà de mille appels imbriqués, RecursionError. "
        "{carte.4}Et le coût se compte en appels : linéaire pour la factorielle, exponentiel pour Fibonacci naïf, logarithmique pour la puissance rapide.",
        "{-carte}{sq}Voici le squelette à connaître. {sq.l2-3}Un : le cas de base, une réponse directe, sans appel. "
        "{sq.l4}Deux : le cas récursif, un appel sur un problème plus petit. {sq.l5}Trois : on combine, et on renvoie.",
        "{-sq}{couts}Et les coûts à connaître. {couts.1}Factorielle et somme : n plus un appels, linéaire. "
        "{couts.2}Fibonacci naïf : exponentiel. {couts.3}Puissance rapide et dichotomie : environ log de n, logarithmique. "
        "{couts.4}Et Hanoï : deux puissance n, moins un, déplacements : exponentiel.",
        "{-couts}{bac}Ce que le bac peut te demander, à cocher. {bac.1}Écrire une fonction récursive. "
        "{bac.2}Analyser un programme récursif : suivre les appels, prévoir la sortie, justifier qu'il se termine. "
        "{bac.3}Faire le lien avec la pile d'exécution. {bac.4}Comparer le coût de deux algorithmes. "
        "{bac.5}Et passer d'une version récursive à une version itérative.",
        "Si tu sais faire ces cinq choses, ce chapitre est à toi. Les fiches, le QCM et les exercices du chapitre sont sur le site : "
        "le lien est dans la description. Et pour vérifier tout de suite, un quiz sur cette vidéo t'y attend aussi.",
        "{-bac}",
    ], vis={
        "carte": dict(type="carte", centre="RÉCURSIVITÉ", branches=[
            dict(t="Le principe", items=["s'appeler soi-même", "donnée plus petite", "cas de base"]),
            dict(t="La pile", items=["un cadre par appel", "descente, remontée", "dernier entré, premier sorti"]),
            dict(t="Terminaison", items=["un variant", "limite : 1 000", "`RecursionError`"]),
            dict(t="Le coût", items=["factorielle : $n$", "Fibonacci naïf : exponentiel", "puissance rapide : log₂ n"])]),
        "sq": dict(type="code", titre="Le squelette à connaître", fichier="squelette.py", instant=True, x=40, y=150, w=1200, taille=20,
                   lignes=SQUELETTE),
        "couts": dict(type="liste", titre="Les coûts à connaître", items=[
            "`factorielle(n)`, `somme(n)` : $n + 1$ appels · linéaire",
            "`fibonacci(n)` naïf : 2 692 537 appels pour $n = 30$ · exponentiel",
            "Puissance rapide, dichotomie : environ log₂ n · logarithmique",
            "Hanoï : $2^n − 1$ déplacements · exponentiel"], x=120, y=130, w=1040),
        "bac": dict(type="liste", titre="Pour le bac · à cocher", items=[
            "Écrire une fonction récursive", "Analyser : suivre les appels, prévoir, justifier la terminaison",
            "Le lien avec la pile d'exécution", "Comparer le coût de deux algorithmes",
            "Passer du récursif à l'itératif"], marques=["✓"] * 5, x=140, y=110, w=1000),
    }),
]

QUIZ = [
    dict(q="Qu'est-ce qu'une fonction récursive ?", r=["Une fonction qui contient une boucle", "Une fonction qui s'appelle elle-même", "Une fonction sans paramètre"],
         ok=1, ex="Elle résout un problème en s'appelant sur une donnée plus petite.", voir="def_rec"),
    dict(q="Que vaut factorielle(4) ?", r=["10", "24", "120"],
         ok=1, ex="4 × 3 × 2 × 1 = 24.", voir="fact"),
    dict(q="Pendant l'appel factorielle(3), combien de cadres au plus sur la pile (sans compter le programme principal) ?", r=["3", "4", "6"],
         ok=1, ex="factorielle(3), (2), (1) et (0) sont en attente en même temps : 4 cadres.", voir="pf"),
    dict(q="Que contient un cadre de la pile d'exécution ?", r=["Le code source", "Les paramètres et variables locales d'un appel en cours", "Toutes les variables globales"],
         ok=1, ex="Chaque appel a son propre cadre ; les variables de deux appels sont distinctes.", voir="def_pile"),
    dict(q="Quelle est la limite par défaut du nombre d'appels imbriqués en Python ?", r=["100", "1 000", "Il n'y en a pas"],
         ok=1, ex="sys.getrecursionlimit() renvoie 1000 ; au-delà : RecursionError.", voir="lim"),
    dict(q="Comment justifier qu'une fonction récursive se termine ?", r=["Elle contient un return", "Un entier positif diminue strictement à chaque appel", "On l'exécute une fois"],
         ok=1, ex="Un variant entier positif strictement décroissant ne peut pas décroître indéfiniment.", voir="var"),
    dict(q="Combien d'appels fait fibonacci(4), version naïve ?", r=["4", "5", "9"],
         ok=2, ex="C(4) = C(3) + C(2) + 1 = 5 + 3 + 1 = 9.", voir="arb"),
    dict(q="Combien d'appels fait puissance_rapide(2, 10) ?", r=["5", "10", "11"],
         ok=0, ex="Exposants 10, 5, 2, 1, 0 : 5 appels.", voir="dec"),
    dict(q="Sans return devant n + somme(n - 1), on obtient…", r=["le bon résultat", "une TypeError (un entier plus None)", "une boucle infinie"],
         ok=1, ex="La fonction renvoie None ; l'appel du dessus calcule n + None.", voir="p1"),
    dict(q="Combien de déplacements pour les tours de Hanoï à 4 disques ?", r=["8", "15", "16"],
         ok=1, ex="2⁴ − 1 = 15.", voir="hcout"),
]

CREDITS = [
    "Animations, schémas et programmes : faits pour le site (programmes exécutés avec Python 3). "
    "Polices : Space Grotesk, JetBrains Mono, Carnet Math (sous-ensemble de STIX Two Math), sous licence SIL OFL.",
]
