"""NSI, chapitre 3 : « Listes, piles, files » — le cours en vidéo (site « import bac »).

Chaîne des vidéos des spécialités : outils/serie-philo/generer.py, voix clonée, calage des visuels sur les mots ; moteur
nsi/serie/moteur.js (identité « flux de données ») ; type code (éditeur et terminal : lignes tapées aux repères {id.k},
ligne active {id.lk}, sortie {id.s} ou {id.sk}, erreur {id.e}, trous « @k » complétés au repère {id.rk}) ;
illustrations propres à la vidéo dans nsi/serie/illu-nsi-ch3.js (chaine : maillons et références ; boites : piles,
files, tableaux ; grille : tableaux des coûts et des choix).
Contenu : le chapitre 3 du site (outils/specialites/nsi/src/ch3_lineaires.js), rien au-delà ; ce qui dépasse le
programme est dit « pour aller plus loin ». Les programmes affichés sont ceux du site, parfois abrégés (docstrings
retirées, méthodes inutiles au propos retirées, programme d'essai raccourci) ; chaque sortie annoncée est vérifiée en
exécutant le programme : outils/serie-nsi/verif_ch3.py.
Le texte lu ne contient pas de code : il le dit avec des mots (« m point suivant ») ; l'écran montre le code.
Usage : python3 outils/serie-philo/verifier.py nsi_ch3
        python3 outils/serie-nsi/verif_ch3.py
        SERIE_MOTEUR=muet PYTHONPATH=outils/serie-nsi python3 outils/serie-philo/generer.py nsi_ch3   (brouillon sans voix)
        python3 outils/serie-philo/chevauchements.py nsi-ch3

POINTS À FAIRE VÉRIFIER (contrôle indépendant avant la voix) :
- l'histoire, comme sur le site : listes chaînées de Newell, Shaw et Simon pour le langage IPL (1955-1956) ; évaluation
  par pile de Bauer et Samelson, « Kellerprinzip » (1955) ; calculatrice HP-35 en notation polonaise inverse (1972) ;
- abrégés par rapport au site : la classe Pile (liste Python) sans la méthode taille (essai : est_vide au lieu de
  taille) ; les fonctions sur les maillons sans longueur (déjà vue en récursif) ; la classe ListeChainee montrée en
  deux morceaux, sans __str__ à l'écran (la sortie est celle de la classe complète du site) ;
- l'exercice d'épreuve pratique (parenthèses) et l'exercice type bac (navigateur) sont ceux du site ; Josèphe n'est pas
  traité dans la vidéo ;
- prononciation : LIFO et FIFO dits « lifo », « fifo » ; mots du code dans PRONONCIATION.
"""

SITE = "nsi"
CODE = "nsi-ch3"
NOTION = "Listes, piles, files"
NUM = 3
TITRE = "Listes, piles, files"
SUIVANT = "Chapitre 4 · Modularité et mise au point"
RYTHME = "vivant"
# graphies données à la voix seulement (sous-titres et écran gardent l'orthographe normale) ; un seul mot par graphie
# pour que le calage des mots reste juste
PRONONCIATION = {
    "Append": "Apennde", "Print": "Prinnte", "Pop": "Pope", "Insert": "Innsèrte", "ListeChainee": "Liste-chaînée",
    "append": "appennde", "print": "printe", "pop": "pope", "None": "nonne", "True": "trou", "False": "folse",
    "IndexError": "inndèxe-érreur", "deque": "dèk", "popleft": "pope-lèfte", "split": "splitte", "insert": "innsèrte",
    "len": "lène", "LIFO": "lifo", "FIFO": "fifo", "Last-In-First-Out": "laste-inne-feurste-aoute",
    "First-In-First-Out": "feurste-inne-feurste-aoute", "stack": "stak",
    "Alan": "Alanne", "Grace": "Gréïce", "Linus": "Linusse", "IPL": "I-P-L", "Newell": "Niouelle", "Shaw": "Chô",
    "Cliff": "Clif", "Herbert": "Èrbert", "Bauer": "Baoueur", "Samelson": "Zamelsonne", "Kellerprinzip": "Kèlleur-prinntsip",
    "Hewlett-Packard": "Hioulette-Packarde", "HP": "ache-pé", "NPI": "N-P-I", "collections": "collècchone",
    "init": "inite", "assert": "assèrte", "File2P": "File-deux-pé",
    "lst": "elle-esse-té", "str": "esse-té-erre", "Allen": "Aleune", "Friedrich": "Fridrich",
    # variables d'une lettre dites seules (jamais un morceau de mot ni une élision : « l'ancienne », « d'abord »)
    "§l": "L", "§m": "M", "§p": "P", "§b": "B", "§c": "C", "§d": "D", "§x": "X",
}
LIAISONS = "maths"   # jamais de liaison devant une lettre ou un nombre


def L(s):
    """Lignes d'un programme écrit dans une chaîne (la première ligne vide est ignorée)."""
    return s.strip("\n").split("\n")


# ------------------------------------------------------------------ les programmes affichés (vérifiés par verif_ch3.py)
TAD = L('''
def liste_vide():
    return None

def est_vide(lst):
    return lst is None

def ajoute(x, lst):     # nouvelle liste
    return (x, lst)

def tete(lst):
    return lst[0]

def queue(lst):
    return lst[1]

l = ajoute(3, ajoute(5, ajoute(8, liste_vide())))
print(l)
print(tete(l), tete(queue(l)), est_vide(queue(queue(queue(l)))))
''')
LONGUEUR = L('''
def longueur(lst):
    """N'utilise QUE l'interface."""
    if est_vide(lst):
        return 0
    return 1 + longueur(queue(lst))

print(longueur(l), longueur(liste_vide()))
''')
MAILLON = L('''
class Maillon:
    def __init__(self, valeur, suivant=None):
        self.valeur = valeur
        self.suivant = suivant    # ou None

lst = Maillon(3, Maillon(5, Maillon(8)))
''')
FONCS = L('''
def ieme(m, i):
    """Valeur du maillon d'indice i."""
    while i > 0:
        m = m.suivant
        i = i - 1
    return m.valeur

def appartient(m, x):
    while m is not None:
        if m.valeur == x:
            return True
        m = m.suivant
    return False

print(ieme(lst, 2), appartient(lst, 5), appartient(lst, 4))
''')
LC_A = L('''
class ListeChainee:
    def __init__(self):
        self.tete = None      # liste vide

    def est_vide(self):
        return self.tete is None

    def ajouter_tete(self, v):     # constant
        self.tete = Maillon(v, self.tete)

    def supprimer_tete(self):      # constant
        assert not self.est_vide(), "liste vide"
        v = self.tete.valeur
        self.tete = self.tete.suivant
        return v
''')
LC_B = L('''
    def ajouter_queue(self, v):    # linéaire
        if self.tete is None:
            self.tete = Maillon(v)
        else:
            m = self.tete
            while m.suivant is not None:
                m = m.suivant
            m.suivant = Maillon(v)

    def longueur(self):            # linéaire
        n = 0
        m = self.tete
        while m is not None:
            n = n + 1
            m = m.suivant
        return n
''')
# la classe complète du site (avec __str__) : exécutée avant LC_U par le vérificateur, jamais affichée en entier
LC_STR = L('''
    def __str__(self):
        morceaux = []
        m = self.tete
        while m is not None:
            morceaux.append(str(m.valeur))
            m = m.suivant
        return " -> ".join(morceaux + ["None"])
''')
LC_U = L('''
l = ListeChainee()
for v in [8, 5, 3]:
    l.ajouter_tete(v)
l.ajouter_queue(13)
print(l, "| longueur :", l.longueur())
print(l.supprimer_tete(), "|", l)
''')
PILE_L = L('''
class Pile:
    """Le sommet est la FIN de la liste."""
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        return len(self.contenu) == 0

    def empiler(self, x):
        self.contenu.append(x)        # constant

    def depiler(self):
        if self.est_vide():
            raise IndexError("dépiler une pile vide")
        return self.contenu.pop()     # constant

    def sommet(self):
        if self.est_vide():
            raise IndexError("pile vide")
        return self.contenu[-1]
''')
PILE_U = L('''
p = Pile()
for x in [1, 2, 3]:
    p.empiler(x)
print(p.depiler(), p.sommet(), p.est_vide())
''')
PILE_C = L('''
class Pile:
    """Le sommet est la TÊTE de la chaîne."""
    def __init__(self):
        self.haut = None

    def est_vide(self):
        return self.haut is None

    def empiler(self, x):
        self.haut = Maillon(x, self.haut)

    def depiler(self):
        if self.est_vide():
            raise IndexError("dépiler une pile vide")
        x = self.haut.valeur
        self.haut = self.haut.suivant
        return x

p = Pile()
for x in [1, 2, 3]:
    p.empiler(x)
print(p.depiler(), p.depiler(), p.est_vide())
''')
PILE_V = L('''
p = Pile()
p.empiler("a")
p.depiler()
p.depiler()
''')
TR_NPI = L('''
pile = []
for jeton in "3 4 + 2 *".split():
    if jeton == "+":
        b = pile.pop()
        a = pile.pop()
        pile.append(a + b)
    elif jeton == "*":
        b = pile.pop()
        a = pile.pop()
        pile.append(a * b)
    else:
        pile.append(int(jeton))
print(pile.pop())
''')
NPI = L('''
def evaluer_npi(expression):
    p = Pile()
    for jeton in expression.split():
        if jeton in ["+", "-", "*", "/"]:
            b = p.depiler()        # le 2e opérande est au sommet
            a = p.depiler()
            if jeton == "+":
                p.empiler(a + b)
            elif jeton == "-":
                p.empiler(a - b)
            elif jeton == "*":
                p.empiler(a * b)
            else:
                p.empiler(a / b)
        else:
            p.empiler(int(jeton))
    return p.depiler()

print(evaluer_npi("3 4 + 2 *"))          # (3 + 4) * 2
print(evaluer_npi("10 2 8 * + 3 -"))     # 10 + 2 * 8 - 3
''')
FILE_L = L('''
class FileListe:
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        return self.contenu == []

    def enfiler(self, x):
        self.contenu.append(x)      # à la queue : constant

    def defiler(self):
        return self.contenu.pop(0)  # TOUT est décalé

f = FileListe()
for x in "abc":
    f.enfiler(x)
print(f.defiler(), f.defiler(), f.est_vide())
''')
FILE_C = L('''
class File:
    def __init__(self):
        self.tete = None       # on défile ici
        self.queue = None      # on enfile ici

    def est_vide(self):
        return self.tete is None

    def enfiler(self, x):          # constant
        m = Maillon(x)
        if self.est_vide():
            self.tete = m
        else:
            self.queue.suivant = m
        self.queue = m

    def defiler(self):             # constant
        if self.est_vide():
            raise IndexError("défiler une file vide")
        x = self.tete.valeur
        self.tete = self.tete.suivant
        if self.tete is None:      # file devenue vide
            self.queue = None
        return x
''')
FILE_U = L('''
f = File()
for client in ["Ada", "Alan", "Grace"]:
    f.enfiler(client)
print(f.defiler(), f.defiler())
f.enfiler("Linus")
print(f.defiler(), f.defiler(), f.est_vide())
''')
FILE_2P = L('''
class File2P:
    def __init__(self):
        self.entree = []        # on empile ici à chaque enfiler
        self.sortie = []        # on dépile ici à chaque défiler

    def est_vide(self):
        return self.entree == [] and self.sortie == []

    def enfiler(self, x):
        self.entree.append(x)

    def defiler(self):
        if self.sortie == []:
            while self.entree != []:          # on renverse entree
                self.sortie.append(self.entree.pop())
        if self.sortie == []:
            raise IndexError("défiler une file vide")
        return self.sortie.pop()
''')
FILE_2P_U = L('''
f = File2P()
for x in [1, 2, 3]:
    f.enfiler(x)
print(f.defiler(), f.entree, f.sortie)
f.enfiler(4)
print(f.defiler(), f.defiler(), f.defiler(), f.est_vide())
''')
DEQUE = L('''
from collections import deque     # « double-ended queue »

f = deque()
f.append("Ada")                   # enfiler à droite
f.append("Alan")
print(f.popleft(), len(f))        # défiler à gauche : constant
''')
P_VIDE = L('''
p = []
p.append(1)
p.pop()
p.pop()
''')
P_TETE = L('''
def afficher(lst):          # une ListeChainee
    while lst.tete is not None:
        print(lst.tete.valeur, end=" ")
        lst.tete = lst.tete.suivant   # on déplace la tête !

l = ListeChainee()
for v in [8, 5, 3]:
    l.ajouter_tete(v)
afficher(l)
print("| vide ?", l.est_vide())
''')
P_ORDRE = L('''
p = Pile()
p.empiler(10)
p.empiler(4)
b = p.depiler()        # 4 : le DERNIER empilé
a = p.depiler()        # 10
print(a - b, b - a)
''')
X1 = L('''
p = []
for x in [4, 7, 1]:
    p.append(x)
p.pop()
p.append(9)
print(p.pop(), p.pop(), p)
''')
X3 = L('''
class Maillon:
    def __init__(self, valeur, suivant=None):
        self.valeur = valeur
        self.suivant = suivant

m = Maillon(1, Maillon(2, Maillon(3)))
m.suivant.suivant = Maillon(4)
m = Maillon(0, m)
c = m
while c is not None:
    print(c.valeur, end=" ")
    c = c.suivant
''')
EP1 = L('''
def bien_parenthesee(expr):
    """True si les parenthèses ( et ) de expr
    sont bien équilibrées."""
    p = []                          # pile des ouvrantes
    for c in expr:
        if c == "(":
            @1
        elif c == ")":
            if @2:
                return False
            p.pop()
    return True
''')
EP1_C = L('''
def bien_parenthesee(expr):
    p = []
    for c in expr:
        if c == "(":
            p.append(c)
        elif c == ")":
            if len(p) == 0:      # fermante seule
                return False
            p.pop()
    return len(p) == 0           # plus d'ouvrante
''')
EP1_M = L('''
def bien_parenthesee_multi(expr):
    ouvrante = {")": "(", "]": "[", "}": "{"}
    p = []
    for c in expr:
        if c in "([{":
            p.append(c)
        elif c in ")]}":
            if len(p) == 0 or p.pop() != ouvrante[c]:
                return False
    return len(p) == 0
''')
EP1_T = L('''
def test():
    assert bien_parenthesee("(a+b)*(c-d)")
    assert bien_parenthesee("")                   # chaîne vide
    assert not bien_parenthesee("((a)")
    assert not bien_parenthesee(")(")
    assert bien_parenthesee_multi("f(x[2]) + {y}")
    assert not bien_parenthesee_multi("(a]")
    assert not bien_parenthesee_multi("([)]")     # croisées
    assert not bien_parenthesee_multi("[")

test()
print("tous les tests passent")
''')
NAV_V = L('''
class Navigateur:
    def __init__(self, accueil):
        self.courante = accueil
        self.precedentes = Pile()
        self.suivantes = Pile()

    def visiter(self, url):
        self.precedentes.empiler(self.courante)
        self.courante = url
        self.suivantes = Pile()     # on vide

    def retour(self):
        if not self.precedentes.est_vide():
            self.suivantes.empiler(self.courante)
            self.courante = self.precedentes.depiler()
''')
NAV_A = L('''
    def avancer(self):
        if not self.suivantes.est_vide():
            self.precedentes.empiler(self.courante)
            self.courante = self.suivantes.depiler()
''')
NAV_U = L('''
n = Navigateur("accueil")
for page in ["a", "b", "c"]:
    n.visiter(page)
n.retour()
n.retour()
n.visiter("d")
n.retour()
print(n.courante, n.precedentes.contenu, n.suivantes.contenu)
n.avancer()
n.avancer()                 # sans effet
print(n.courante)
''')
RETENIR = L('''
p = []            # pile avec une liste Python
p.append(x)       # empiler : coût constant
p.pop()           # dépiler la fin : coût constant

f = []            # file avec une liste Python (simple mais lente)
f.append(x)       # enfiler à la queue
f.pop(0)          # défiler : coût LINÉAIRE (décalages)
''')

# chaîne de trois maillons 3 → 5 → 8 (illustration chaine, colonnes 0, 1, 2)
def ch3(r=None, **kw):
    e = dict(n=dict(n3=dict(v="3", s="n5", p=[0, 0]), n5=dict(v="5", s="n8", p=[1, 0]), n8=dict(v="8", s="None", p=[2, 0])))
    if r:
        e["r"] = r
    e.update(kw)
    return e


SCENES = [
    # ================================================================ ouverture
    dict(id="ouverture", chap="Ouverture", humeur="mystere", carton=False, beats=[
        "{o_bx}{o_bx.1}Tu tapes trois mots dans un éditeur de texte : pile, {o_bx.2}file, {o_bx.3}liste. "
        "Puis tu fais contrôle Z. Quel mot disparaît ? {o_bx.4}Le dernier tapé : liste.",
        "{o_bx.5}Maintenant, trois personnes arrivent à un guichet : Ada, {o_bx.6}Alan, {o_bx.7}puis Grace. "
        "Qui est servi en premier ? {o_bx.8}Ada : la première arrivée.",
        ("P", 0.4),
        "Mêmes gestes, ajouter puis retirer, mais deux règles opposées. "
        "D'un côté, le dernier arrivé sort le premier. De l'autre, le premier arrivé sort le premier.",
        "{-o_bx}{o_q}Ranger des données, ce n'est pas seulement les stocker. C'est décider dans quel ordre elles ressortent, "
        "et combien ça coûte de les ajouter ou de les retirer.",
        "{-o_q}{plan}C'est tout le sujet de ce chapitre. Voici le chemin. "
        "{plan.1}D'abord, une idée qui sert partout : l'interface et l'implémentation. "
        "{plan.2}Puis la liste, et la liste chaînée, faite de maillons. "
        "{plan.3}On comparera les coûts : tableau, ou liste chaînée ? "
        "{plan.4}Ensuite, la pile, et un joli usage : calculer sans parenthèses. "
        "{plan.5}Puis la file, avec trois implémentations. "
        "{plan.6}Et pour finir, comment choisir, les pièges classiques, et trois exercices corrigés.",
        "{-plan}{titre}",
        ("P", 3.4),
    ], vis={
        "o_bx": dict(type="illu", nom="boites", x=60, y=110, w=1160, h=560, bw=120, structs=[
            dict(id="z", k="pile", x=200, y=60, cap=4, titre="contrôle Z", coul="#FF9BC4"),
            dict(id="g", k="file", x=560, y=170, cap=4, bw=120, titre="le guichet", coul="#4FD8EB")],
            etats=[dict(),
                   dict(c=dict(z=["pile"])), dict(c=dict(z=["pile", "file"])), dict(c=dict(z=["pile", "file", "liste"])),
                   dict(c=dict(z=["pile", "file"]), note="annuler : le dernier tapé"),
                   dict(c=dict(g=["Ada"]), note=""), dict(c=dict(g=["Ada", "Alan"])), dict(c=dict(g=["Ada", "Alan", "Grace"])),
                   dict(c=dict(g=["Alan", "Grace"]), note="servir : le premier arrivé")]),
        "o_q": dict(type="question", t="Dans quel ordre les données ressortent-elles, et à quel coût ?"),
        "plan": dict(type="liste", titre="Le chemin", items=[
            "Interface et implémentation", "La liste et la liste chaînée", "Tableau ou liste chaînée : les coûts",
            "La pile, et la notation polonaise inverse", "La file : trois implémentations",
            "Choisir, les pièges, trois exercices corrigés"], x=200, y=96, w=880),
        "titre": dict(type="titre", sur="NSI · Chapitre 3", t="Listes, piles, files",
                      sous="Le cours complet, de zéro au bac"),
    }),

    # ================================================================ I. interface et implémentation
    dict(id="interface", chap="Interface et implémentation", humeur="lumiere",
         retenir="Un **type abstrait** est décrit par son **interface** : ce qu'on peut faire. Une **implémentation** dit comment c'est fait. Le code qui utilise la structure n'appelle que l'interface.",
         beats=[
        "{tad}Commençons par une idée qui traverse tout le chapitre. Un type abstrait de données est défini par son interface : "
        "la liste des opérations possibles, ce qu'elles prennent, et ce qu'elles renvoient. Parfois aussi, leur coût. "
        "{tad.1}Une implémentation, c'est une façon concrète de réaliser cette interface en Python : avec une liste, avec des maillons, avec deux piles…",
        "{-tad}{telec}Pense à une télécommande. Tu sais ce que fait chaque bouton : c'est l'interface. "
        "Tu ne sais pas comment le circuit est câblé : c'est l'implémentation. "
        "{telec.1}Et le fabricant peut changer le circuit, sans changer la façon de s'en servir.",
        "{-telec}{ops}Voici les interfaces des deux stars du chapitre, la pile et la file. "
        "{ops.1}Créer une structure vide. {ops.2}Tester si elle est vide. "
        "{ops.3}Ajouter un élément : on empile au sommet d'une pile, on enfile à la queue d'une file. "
        "{ops.4}Retirer un élément, et le renvoyer : on dépile le sommet, on défile la tête. "
        "{ops.5}Et parfois, consulter sans retirer : le sommet, ou la tête.",
        "{-ops}{regle}D'où une règle d'or. {regle.1}Le code qui utilise une pile n'appelle que ces opérations. "
        "{regle.2}Alors, il marche avec n'importe quelle implémentation. On peut travailler à plusieurs, "
        "et remplacer une implémentation lente par une rapide sans rien casser. "
        "{regle.3}Attention : les noms exacts varient d'un sujet à l'autre. L'énoncé te donne toujours l'interface à utiliser.",
        "{-regle}",
    ], vis={
        "tad": dict(type="def", terme="Type abstrait de données", cles=["interface", "implémentation"],
                    t="Défini par son **interface** : les opérations possibles, ce qu'elles prennent, ce qu'elles renvoient (et parfois leur coût).",
                    etape="Une **implémentation** : une façon concrète de réaliser cette interface en Python.", x=150, y=170, w=980),
        "telec": dict(type="note", titre="Comme une télécommande",
                      t="Ce que fait chaque bouton : l'**interface**. Le câblage du circuit : l'**implémentation**.",
                      etape="On peut changer le circuit sans changer la façon de s'en servir.", x=150, y=190, w=980),
        "ops": dict(type="illu", nom="grille", x=60, y=150, w=1160, h=440, l=[210, 270, 340, 340], rh=68, fs=22,
                    entetes=["opération", "rôle", "pile", "file"],
                    lignes=[["créer", "structure vide", "`Pile()`", "`File()`"],
                            ["tester", "est-elle vide ?", "`est_vide()`", "`est_vide()`"],
                            ["ajouter", "insérer un élément", "`empiler(x)` au sommet", "`enfiler(x)` à la queue"],
                            ["retirer", "enlever et renvoyer", "`depiler()` le sommet", "`defiler()` la tête"],
                            ["consulter", "lire sans retirer", "`sommet()`", "`tete()`"]]),
        "regle": dict(type="liste", titre="La règle d'or", items=[
            "Le code qui **utilise** une pile n'appelle que son interface",
            "Il marche alors avec **n'importe quelle** implémentation",
            "Les noms varient d'un sujet à l'autre : l'énoncé donne l'interface"],
            marques=["✓", "✓", "!"], x=150, y=170, w=980),
    }),

    # ================================================================ II. le type abstrait Liste
    dict(id="liste", chap="Le type abstrait Liste", humeur="calme",
         retenir="Une **liste** est soit vide, soit une **tête** suivie d'une **queue**, qui est elle-même une liste : une définition récursive. Le type `list` de Python est un **tableau dynamique**, pas une liste chaînée.",
         beats=[
        "{dl}Première structure : la liste, au sens des structures de données. "
        "Une liste est soit vide, soit formée d'une tête, son premier élément, suivie d'une queue : la liste des éléments suivants. "
        "{dl.1}Tu as remarqué ? La queue est elle-même une liste. C'est une définition récursive.",
        "{-dl}{tad_c}Son interface minimale : {tad_c.1}créer une liste vide, {tad_c.4}tester si elle est vide, "
        "{tad_c.7}ajouter un élément en tête, {tad_c.10}lire la tête, {tad_c.13}et obtenir la queue.",
        "{tad_c.l1-14}Ici, une implémentation toute simple, avec des couples. La liste vide, c'est None. "
        "{tad_c.l7-8}Et ajouter x en tête renvoie un nouveau couple : x, suivi de l'ancienne liste.",
        "{tad_c.16}{tad_c.l16}{tad_ch}On construit l en partant de la fin. {tad_ch.1}On ajoute huit à la liste vide. "
        "{tad_ch.2}Puis cinq devant. {tad_ch.3}Puis trois devant.",
        "{tad_c.17}{tad_c.l17}Affichons l : {tad_c.s1}trois, suivi d'un couple, cinq, suivi d'un couple, huit, suivi de None. "
        "Les couples s'emboîtent, comme des poupées russes.",
        "{tad_c.18}{tad_c.l18}{tad_ch.4}La tête de l : trois. {tad_ch.5}La tête de sa queue : cinq. "
        "{tad_ch.6}Et la queue de la queue de la queue : {tad_c.s2}la liste vide. Est vide renvoie donc True.",
        "{-tad_c}{-tad_ch}{lg}Une fonction qui n'utilise que l'interface est indépendante de l'implémentation. "
        "Et ici, elle s'écrit naturellement en récursif. {lg.l3-4}Si la liste est vide, sa longueur vaut zéro. "
        "{lg.l5}Sinon, c'est un, pour la tête, plus la longueur de la queue. "
        "{lg.l7}Résultat : {lg.s}trois pour notre liste, et zéro pour la liste vide.",
        "{-lg}{attn}Attention, piège de vocabulaire ! Le type list de Python n'est pas une liste chaînée. "
        "C'est un tableau dynamique : des cases contiguës en mémoire, qu'on agrandit au besoin. "
        "{attn.1}Le mot liste désigne donc deux choses différentes. Lis bien l'énoncé.",
        "{-attn}",
    ], vis={
        "dl": dict(type="def", terme="Liste (type abstrait)", cles=["tête", "queue"],
                   t="Soit **vide**, soit une **tête** (le premier élément) suivie d'une **queue** (la liste des éléments suivants).",
                   etape="Une définition **récursive** : la queue est elle-même une liste.", x=150, y=170, w=980),
        "tad_c": dict(type="code", fichier="liste_couples.py", x=24, y=84, w=660, taille=15, lignes=TAD,
                      term="bas", sortie="(3, (5, (8, None)))\n3 5 True"),
        "tad_ch": dict(type="illu", nom="chaine", x=700, y=150, w=580, h=470, nw=110, pas=150, x0=18, y0=150, etats=[
            dict(),
            dict(n=dict(n8=dict(v="8", s="None", p=[2, 0])), note="ajoute(8, liste_vide())"),
            dict(n=dict(n5=dict(v="5", s="n8", p=[1, 0])), note="ajoute(5, …)"),
            dict(n=dict(n3=dict(v="3", s="n5", p=[0, 0])), r=dict(l="n3"), note="ajoute(3, …)"),
            dict(hl="n3", note="tete(l) : 3"),
            dict(hl="n5", note="tete(queue(l)) : 5"),
            dict(hl=None, note="queue(queue(queue(l))) : None"),
        ]),
        "lg": dict(type="code", fichier="liste_couples.py", instant=True, x=170, y=120, w=940, taille=25, lignes=LONGUEUR, sortie="3 0"),
        "attn": dict(type="note", titre="Ne pas confondre",
                     t="Le type `list` de Python n'est **pas** une liste chaînée : c'est un **tableau dynamique** (cases contiguës en mémoire, agrandi au besoin).",
                     etape="Le mot « liste » désigne deux choses différentes : lis bien l'énoncé.", x=150, y=180, w=980),
    }),

    # ================================================================ III. la liste chaînée
    dict(id="chainee", chap="La liste chaînée", humeur="lumiere",
         retenir="Une **liste chaînée** est une suite de **maillons** : une valeur et une référence vers le suivant, `None` à la fin. On ne garde que la **tête**. Pour atteindre un maillon, on suit les liens : pas d'accès direct à la case i.",
         beats=[
        "{dch}Passons à l'implémentation la plus célèbre de la liste : la liste chaînée. "
        "C'est une suite de maillons. Chaque maillon contient une valeur, et une référence vers le maillon suivant. "
        "Le dernier pointe vers None. {dch.1}Et de toute la chaîne, on ne garde qu'une seule référence : celle du premier maillon, la tête.",
        "{-dch}{mai}{mai.1}En Python, un maillon est un objet. {mai.l2-4}La classe Maillon a deux attributs : "
        "{mai.l3}la valeur, {mai.l4}et suivant, qui vaut None par défaut.",
        "{mai.6}{mai.l6}{mch}On construit la chaîne trois, cinq, huit. Python évalue d'abord l'appel le plus intérieur : "
        "{mch.1}le maillon huit, sans suivant. {mch.2}Puis le maillon cinq, qui pointe vers huit. "
        "{mch.3}Puis le maillon trois, qui pointe vers cinq. {mch.4}Et la variable lst reçoit la référence du premier : c'est la tête.",
        "{-mai}{-mch}{fo}{ich}Pour atteindre un maillon, il faut suivre les liens depuis la tête. "
        "On ne peut pas sauter directement à la case numéro i, comme dans un tableau. "
        "{fo.l1-6}Regarde la fonction ième, qui renvoie la valeur du maillon d'indice i.",
        "{fo.l15}On cherche le maillon d'indice deux. {ich.1}Au départ, m désigne la tête, et i vaut deux. "
        "{fo.l3-5}{ich.2}Tant que i est positif, m avance : m égale m point suivant. Et i diminue de un. "
        "{ich.3}Encore une fois : i vaut zéro, on s'arrête. {fo.l6}{ich.4}On renvoie m point valeur : huit. "
        "Pour atteindre le maillon d'indice i, il a fallu suivre i liens.",
        "{fo.l8-13}La fonction appartient fonctionne de la même façon. Tant que m n'est pas None, "
        "on regarde la valeur du maillon, et on avance. On renvoie True dès qu'on trouve x. Sinon, après la boucle, False.",
        "{fo.l15b}{fo.s}Huit ; cinq appartient à la liste : True ; quatre n'y est pas : False.",
        "{-fo}{-ich}{hist}Un peu d'histoire. {hist.1}Les listes chaînées ont été inventées en mille neuf cent cinquante-cinq, cinquante-six, "
        "par Allen Newell, Cliff Shaw et Herbert Simon, pour leur langage IPL, consacré à l'intelligence artificielle.",
        "{-hist}",
    ], vis={
        "dch": dict(type="def", terme="Liste chaînée", cles=["maillons", "tête"],
                    t="Une suite de **maillons** : chacun contient une **valeur** et une **référence** vers le maillon suivant ; le dernier pointe vers `None`.",
                    etape="On ne garde que la référence du premier maillon : la **tête**.", x=150, y=170, w=980),
        "mai": dict(type="code", fichier="maillon.py", x=24, y=84, w=640, taille=19, lignes=MAILLON),
        "mch": dict(type="illu", nom="chaine", x=680, y=150, w=580, h=470, nw=110, pas=150, x0=18, y0=170, etiquettes=True, etats=[
            dict(),
            dict(n=dict(n8=dict(v="8", s="None", p=[2, 0])), note="Maillon(8)"),
            dict(n=dict(n5=dict(v="5", s="n8", p=[1, 0])), note="Maillon(5, …)"),
            dict(n=dict(n3=dict(v="3", s="n5", p=[0, 0])), note="Maillon(3, …)"),
            dict(r=dict(lst="n3"), note="lst : la tête"),
        ]),
        "fo": dict(type="code", fichier="maillons.py", instant=True, x=24, y=84, w=660, taille=16, lignes=FONCS, sortie="8 True False"),
        "ich": dict(type="illu", nom="chaine", x=680, y=150, w=580, h=470, nw=110, pas=150, x0=18, y0=170, etats=[
            ch3(r=dict(lst="n3")),
            dict(r=dict(m="n3"), hl="n3", note="ieme(lst, 2) : m = tête, i = 2"),
            dict(r=dict(m="n5"), hl="n5", note="m = m.suivant ; i = 1"),
            dict(r=dict(m="n8"), hl="n8", note="m = m.suivant ; i = 0"),
            dict(note="return m.valeur : 8"),
        ]),
        "hist": dict(type="liste", titre="L'histoire", css="dates", items=[
            "**IPL** · Newell, Shaw et Simon inventent les listes chaînées, pour l'intelligence artificielle"],
            marques=["1955-56"], x=120, y=200, w=1040),
    }),

    # ================================================================ IV. la classe ListeChainee
    dict(id="classe", chap="Une classe ListeChainee", humeur="calme",
         retenir="Ajouter ou supprimer **en tête** : coût **constant** (on ne touche qu'au premier maillon). Ajouter **en queue**, calculer la longueur : coût **linéaire** (on parcourt tout), sauf si l'on garde une référence vers le dernier maillon.",
         beats=[
        "{lca}On regroupe maintenant la tête et les opérations dans une classe, ListeChainee. "
        "{lca.l2-3}Au départ, la tête vaut None : la liste est vide. {lca.l5-6}Est vide teste simplement si la tête vaut None.",
        "{lca.l8-9}{lch}Ajouter en tête. {lch.1}On ajoute huit. Le nouveau maillon prend comme suivant l'ancienne tête, "
        "et il devient la nouvelle tête. {lch.2}On ajoute cinq, {lch.3}puis trois. "
        "Une seule ligne, quelle que soit la longueur de la liste : le coût est constant.",
        "{lca.l11-15}Supprimer en tête, c'est l'inverse. On vérifie d'abord que la liste n'est pas vide, avec assert. "
        "On garde la valeur de la tête, {lca.l14}puis la tête avance d'un maillon. Coût constant, lui aussi.",
        "{-lca}{-lch}{lcb}{lqh}Ajouter en queue, en revanche, c'est une autre histoire. {lcb.l5}On part de la tête, avec une variable m. "
        "{lqh.1}{lcb.l6-7}Et tant que m a un suivant, m avance. {lqh.2}Un maillon, {lqh.3}deux maillons… "
        "{lcb.l8}{lqh.4}Arrivé au dernier, on y accroche le nouveau maillon, treize.",
        "Il a fallu parcourir toute la chaîne : le coût est linéaire. Plus la liste est longue, plus c'est long. "
        "{lcb.l10-16}Même chose pour la longueur : on compte les maillons un par un.",
        "{lcb.l0}On pourrait rendre l'ajout en queue constant, en gardant aussi une référence vers le dernier maillon. "
        "Retiens cette idée : c'est exactement ce que fera la file, tout à l'heure.",
        "{-lcb}{-lqh}{lcu}{lcu.1}Essayons. {lcu.2}On ajoute en tête huit, cinq, puis trois. {lcu.4}On ajoute treize en queue. "
        "{lcu.5}Avec une méthode str, cachée ici, qui relie les valeurs par des flèches, l'affichage donne : "
        "{lcu.s1}trois, cinq, huit, treize, None. Et la longueur vaut quatre. "
        "{lcu.6}On supprime la tête : {lcu.s2}la méthode renvoie trois, et il reste cinq, huit, treize.",
        "{-lcu}",
    ], vis={
        "lca": dict(type="code", fichier="liste_chainee.py", x=24, y=84, w=640, taille=19, lignes=LC_A),
        "lch": dict(type="illu", nom="chaine", x=680, y=150, w=580, h=470, nw=110, pas=150, x0=18, y0=170, etats=[
            dict(r=dict(tete="None")),
            dict(n=dict(n8=dict(v="8", s="None", p=[0, 0])), r=dict(tete="n8"), note="ajouter_tete(8)"),
            dict(n=dict(n5=dict(v="5", s="n8", p=[0, 0]), n8=dict(p=[1, 0])), r=dict(tete="n5"), note="ajouter_tete(5)"),
            dict(n=dict(n3=dict(v="3", s="n5", p=[0, 0]), n5=dict(p=[1, 0]), n8=dict(p=[2, 0])), r=dict(tete="n3"), note="ajouter_tete(3)"),
        ]),
        "lcb": dict(type="code", fichier="liste_chainee.py", instant=True, x=24, y=84, w=640, taille=18, lignes=LC_B),
        "lqh": dict(type="illu", nom="chaine", x=680, y=150, w=580, h=470, nw=96, pas=132, x0=14, y0=170, etats=[
            ch3(r=dict(tete="n3")),
            dict(r=dict(m="n3"), hl="n3", note="m = self.tete"),
            dict(r=dict(m="n5"), hl="n5", note="m = m.suivant"),
            dict(r=dict(m="n8"), hl="n8", note="m.suivant est None : on s'arrête"),
            dict(n=dict(n8=dict(s="n13"), n13=dict(v="13", s="None", p=[3, 0])), hl="n13", note="m.suivant = Maillon(13)"),
        ]),
        "lcu": dict(type="code", fichier="essai.py", x=110, y=120, w=1060, taille=24, lignes=LC_U,
                    sortie="3 -> 5 -> 8 -> 13 -> None | longueur : 4\n3 | 5 -> 8 -> 13 -> None"),
    }),

    # ================================================================ V. comparer les coûts
    dict(id="couts", chap="Tableau ou liste chaînée ?", humeur="tension",
         retenir="Tableau (`list` de Python) : accès à `t[i]`, ajout et retrait **à la fin** en temps constant ; au **début**, tout est décalé. Liste chaînée : l'inverse. On choisit selon les opérations **les plus fréquentes**.",
         beats=[
        "{cmp}Comparons maintenant les deux implémentations : le tableau dynamique, c'est-à-dire la list de Python, et la liste chaînée.",
        "{cmp.1}Lire ou modifier l'élément d'indice i. Le tableau le fait en temps constant : il calcule directement l'adresse de la case. "
        "La liste chaînée doit suivre i liens : coût linéaire.",
        "{cmp.2}Ajouter ou retirer à la fin. Pour le tableau, append et pop sans argument : temps constant, en moyenne. "
        "Pour la liste chaînée : linéaire, il faut parcourir toute la chaîne. Avec une référence vers le dernier maillon, l'ajout à la fin devient constant.",
        "{cmp.3}Ajouter ou retirer au début. Là, tout s'inverse ! La liste chaînée le fait en temps constant. "
        "Mais pour le tableau, insert en zéro et pop de zéro doivent décaler tous les éléments : coût linéaire.",
        "{cmp.4}Et la longueur : constante pour le tableau, grâce à len. Linéaire pour la liste chaînée, sauf si l'on tient un compteur.",
        "{-cmp}{dec}Regardons ce décalage. {dec.1}Un tableau de cinq éléments. {dec.2}Pop de zéro retire le premier… "
        "et tous les autres doivent glisser d'une case vers la gauche. "
        "{dec.3}Insert en zéro, c'est pareil, dans l'autre sens : tout le monde glisse vers la droite pour faire de la place.",
        "{-dec}{choix}Conclusion : aucune structure n'est meilleure partout. On choisit selon les opérations les plus fréquentes. "
        "{choix.1}Imagine une file d'attente de cent mille clients, gérée avec pop de zéro. "
        "À chaque client servi, on décale quatre-vingt-dix-neuf mille neuf cent quatre-vingt-dix-neuf éléments. "
        "Avec une liste chaînée, on ne décale rien.",
        "{-choix}",
    ], vis={
        "cmp": dict(type="illu", nom="grille", x=40, y=130, w=1200, h=460, l=[340, 440, 420], rh=86, fs=22,
                    entetes=["opération", "tableau dynamique (`list`)", "liste chaînée"],
                    lignes=[["l'élément d'indice i", "constant : `t[i]`", "linéaire (suivre i liens)"],
                            ["ajouter / retirer à la fin", "constant (en moyenne) :\n`append`, `pop()`", "linéaire (ajout constant avec\nune référence vers la queue)"],
                            ["ajouter / retirer au début", "linéaire :\n`insert(0, x)`, `pop(0)`", "constant"],
                            ["longueur", "constant : `len(t)`", "linéaire (constant avec\nun compteur)"]]),
        "dec": dict(type="illu", nom="boites", x=100, y=140, w=1080, h=480, bw=120, structs=[
            dict(id="t", k="tableau", x=200, y=170, cap=6, titre="un tableau : t")],
            etats=[dict(),
                   dict(c=dict(t=["a", "b", "c", "d", "e"]), note="t = ['a', 'b', 'c', 'd', 'e']"),
                   dict(c=dict(t=["b", "c", "d", "e"]), note="t.pop(0) : tout glisse vers la gauche"),
                   dict(c=dict(t=["z", "b", "c", "d", "e"]), note="t.insert(0, 'z') : tout glisse vers la droite")]),
        "choix": dict(type="note", titre="Aucune structure n'est meilleure partout",
                      t="On choisit selon les opérations **les plus fréquentes**.",
                      etape="100 000 clients servis avec `pop(0)` : 99 999 décalages pour chaque client. Avec une liste chaînée : aucun.",
                      x=150, y=190, w=980),
    }),

    # ================================================================ VI. la pile
    dict(id="pile", chap="La pile : dernier entré, premier sorti", humeur="lumiere",
         retenir="Une **pile** est **LIFO** : on ajoute et on retire au **sommet**. Avec une `list` Python, le sommet est la fin : `append` et `pop()`, en temps constant. Avec des maillons, le sommet est la tête. Toujours tester `est_vide()` avant de dépiler.",
         beats=[
        "{dp}{pdemo}Première star : la pile. Dans une pile, on ajoute et on retire du même côté, le sommet. "
        "{pdemo.1}On empile un, {pdemo.2}deux, {pdemo.3}trois. {pdemo.4}On dépile : c'est trois qui sort, le dernier entré. "
        "{dp.1}Dernier entré, premier sorti. En anglais : Last-In-First-Out. LIFO.",
        "{-dp}{-pdemo}{ex}{ex.1}Des piles, tu en croises partout. La pile d'assiettes : on prend celle du dessus. "
        "{ex.2}Le bouton Retour du navigateur, qui ramène à la page la plus récente. "
        "{ex.3}Contrôle Z, qui annule la dernière action. "
        "{ex.4}Et la pile d'exécution des appels de fonction, qui gère la récursivité : la dernière fonction appelée est la première à se terminer.",
        "{-ex}{pl}Première implémentation, avec une liste Python. Le sommet, c'est la fin de la liste. "
        "{pl.l9-10}Empiler, c'est append. {pl.l12-15}Dépiler, c'est pop, sans argument. Les deux en temps constant.",
        "{pl.l13-14}Si la pile est vide, dépiler lève une exception : IndexError. {pl.l17-20}Et sommet lit le dernier élément sans le retirer.",
        "{pl.l0}{pu}{pu.1}On empile un, deux, trois. {pu.4}Puis on dépile : {pu.s}trois, le sommet. Le nouveau sommet est deux. "
        "Et la pile n'est pas vide : False.",
        "{-pl}{-pu}{pc}Deuxième implémentation, avec des maillons. Cette fois, le sommet, c'est la tête de la chaîne. "
        "{pc.l9-10}Empiler crée un maillon devant le haut de la pile. {pc.l12-17}Dépiler lit la valeur du haut, puis le haut avance d'un maillon.",
        "{pc.l19-22}On empile un, deux, trois, on dépile deux fois : {pc.s}trois, puis deux. Et la pile n'est pas vide : False.",
        "{pc.l0}L'interface est identique : empiler, dépiler, est vide. Un programme qui utilise la pile ne voit aucune différence.",
        "{-pc}{pv}Et si on dépile une pile vide ? {pv.2}On empile a. {pv.3}On le dépile. {pv.4}Et on dépile encore. "
        "{pv.e}Erreur : dépiler une pile vide. C'est voulu : le programme qui utilise la pile doit tester est vide avant de dépiler.",
        "{-pv}",
    ], vis={
        "dp": dict(type="def", terme="Pile (en anglais : stack)", cles=["sommet"], x=60, y=170, w=600,
                   t="On ajoute et on retire **du même côté** : le **sommet**.",
                   etape="**LIFO** : Last In, First Out. Dernier entré, premier sorti."),
        "pdemo": dict(type="illu", nom="boites", x=720, y=110, w=520, h=540, bw=130, structs=[
            dict(id="p", k="pile", x=190, y=90, cap=4, titre="une pile")],
            etats=[dict(), dict(c=dict(p=["1"]), note="empiler(1)"), dict(c=dict(p=["1", "2"]), note="empiler(2)"),
                   dict(c=dict(p=["1", "2", "3"]), note="empiler(3)"), dict(c=dict(p=["1", "2"]), note="depiler() → 3")]),
        "ex": dict(type="liste", titre="Des piles partout", items=[
            "La pile d'assiettes : on prend celle du dessus", "Le bouton **Retour** du navigateur",
            "**Ctrl+Z** : on annule la dernière action", "La **pile d'exécution** des appels de fonction (récursivité)"],
            x=150, y=150, w=980),
        "pl": dict(type="code", fichier="pile.py", instant=True, x=24, y=84, w=680, taille=17, lignes=PILE_L),
        "pu": dict(type="code", fichier="essai.py", x=724, y=120, w=536, taille=17, lignes=PILE_U, sortie="3 2 False"),
        "pc": dict(type="code", fichier="pile_chainee.py", instant=True, x=24, y=84, w=780, taille=17, lignes=PILE_C,
                   term="droite", tw=420, sortie="3 2 False"),
        "pv": dict(type="code", fichier="pile_vide.py", x=170, y=140, w=940, taille=26, lignes=PILE_V,
                   erreur="IndexError: dépiler une pile vide"),
    }),

    # ================================================================ VII. la notation polonaise inverse
    dict(id="npi", chap="Calculer avec une pile", humeur="mystere",
         retenir="En **notation polonaise inverse**, l'opérateur suit ses deux opérandes : `3 4 + 2 *` = (3 + 4) × 2. Un nombre est empilé ; un opérateur dépile deux nombres et empile le résultat. Le premier dépilé est le **second** opérande.",
         beats=[
        "{dn}Voici un très bel usage de la pile : calculer sans parenthèses. "
        "En notation polonaise inverse, l'opérateur s'écrit après ses deux opérandes. Trois, quatre, plus : cela signifie trois plus quatre. "
        "{dn.1}Et trois, quatre, plus, deux, fois signifie : trois plus quatre, le tout fois deux. Plus besoin de parenthèses !",
        "{-dn}{rg}La règle de calcul tient en deux lignes. {rg.1}Un nombre ? On l'empile. "
        "{rg.2}Un opérateur ? On dépile deux nombres, on calcule, et on empile le résultat.",
        "{-rg}{tr}{tp}Suivons-la pas à pas, avec une simple liste Python comme pile. {tr.l2}On découpe l'expression en jetons, avec split. "
        "{tr.l12}{tp.1}Le premier jeton est trois : un nombre, on l'empile. {tp.2}Puis quatre : on l'empile.",
        "{tr.l3-6}Puis le signe plus. {tr.l4}{tp.3}On dépile b : quatre. {tr.l5}{tp.4}On dépile a : trois. "
        "{tr.l6}{tp.5}Et on empile a plus b : sept.",
        "{tr.l12b}{tp.6}Le jeton deux : on l'empile. {tr.l7-10}Puis le signe fois. {tp.7}On dépile deux, {tp.8}puis sept, "
        "{tr.l10}{tp.9}et on empile sept fois deux : quatorze.",
        "{tr.l13}{tp.10}À la fin, le résultat est seul dans la pile. On le dépile, et on l'affiche : {tr.s}quatorze.",
        "{-tr}{-tp}{ordre}Attention à l'ordre ! Le premier nombre dépilé est le second opérande. "
        "Pour dix, trois, moins : on dépile trois, puis dix, et on calcule dix moins trois. Pas trois moins dix.",
        "{-ordre}{npi}{npi.l1-17}Voici la version complète, qui utilise notre classe Pile et les quatre opérations. "
        "{npi.l5-6}On retrouve l'ordre : b d'abord, a ensuite. "
        "{npi.l19}{npi.s1}Trois, quatre, plus, deux, fois donne bien quatorze. "
        "{npi.l20}Et dix, deux, huit, fois, plus, trois, moins : {npi.s2}vingt-trois. C'est dix, plus deux fois huit, moins trois.",
        "{-npi}{hist2}Cette idée a une histoire. {hist2.1}En mille neuf cent cinquante-cinq, à Munich, Friedrich Bauer et Klaus Samelson "
        "décrivent l'évaluation des expressions à l'aide d'une pile. Leur idée prendra le nom de principe de la cave : Kellerprinzip. "
        "{hist2.2}Et en mille neuf cent soixante-douze, la calculatrice de poche HP trente-cinq, de Hewlett-Packard, fonctionne en notation polonaise inverse.",
        "{-hist2}",
    ], vis={
        "dn": dict(type="def", terme="Notation polonaise inverse (NPI)", cles=["après"],
                   t="L'opérateur s'écrit **après** ses deux opérandes : `3 4 +` signifie 3 + 4.",
                   etape="`3 4 + 2 *` signifie (3 + 4) × 2 : plus besoin de parenthèses.", x=150, y=170, w=980),
        "rg": dict(type="liste", titre="La règle", items=[
            "Un **nombre** : on l'empile", "Un **opérateur** : on dépile deux nombres, on calcule, on empile le résultat"],
            x=150, y=200, w=980),
        "tr": dict(type="code", fichier="npi.py", instant=True, x=24, y=84, w=640, taille=19, lignes=TR_NPI, sortie="14"),
        "tp": dict(type="illu", nom="boites", x=690, y=110, w=560, h=560, bw=130, structs=[
            dict(id="p", k="pile", x=210, y=90, cap=4, titre="pile")],
            etats=[dict(), dict(c=dict(p=["3"]), note="3 : on empile"), dict(c=dict(p=["3", "4"]), note="4 : on empile"),
                   dict(c=dict(p=["3"]), note="+ : b = 4"), dict(c=dict(p=[]), note="a = 3"),
                   dict(c=dict(p=["7"]), note="a + b = 7"), dict(c=dict(p=["7", "2"]), note="2 : on empile"),
                   dict(c=dict(p=["7"]), note="* : b = 2"), dict(c=dict(p=[]), note="a = 7"),
                   dict(c=dict(p=["14"]), note="a * b = 14"), dict(c=dict(p=[]), note="print(pile.pop()) : 14")]),
        "ordre": dict(type="note", titre="Attention à l'ordre",
                      t="Le premier nombre dépilé est le **second** opérande.",
                      etape="Pour `10 3 -` : on dépile 3, puis 10, et on calcule 10 − 3.", x=150, y=190, w=980),
        "npi": dict(type="code", fichier="npi.py", instant=True, x=24, y=84, w=860, taille=16, lignes=NPI,
                    term="droite", tw=350, sortie="14\n23"),
        "hist2": dict(type="liste", titre="L'histoire", css="dates", items=[
            "**Bauer et Samelson** (Munich) : évaluer une expression avec une pile, le « principe de la cave »",
            "La calculatrice **HP-35** de Hewlett-Packard fonctionne en NPI"],
            marques=["1955", "1972"], x=120, y=180, w=1040),
    }),

    # ================================================================ VIII. la file
    dict(id="file", chap="La file : premier entré, premier sorti", humeur="lumiere",
         retenir="Une **file** est **FIFO** : on enfile à la **queue**, on défile la **tête**. Avec une `list` Python, `pop(0)` coûte cher. Avec des maillons et deux références (tête et queue), ou avec deux piles, enfiler et défiler se font en temps constant (amorti pour les deux piles).",
         beats=[
        "{df}{fdemo}Deuxième star : la file. Dans une file, on ajoute d'un côté, la queue, et on retire de l'autre, la tête. "
        "{fdemo.1}On enfile Ada, {fdemo.2}Alan, {fdemo.3}Grace. {fdemo.4}On défile : c'est Ada qui sort, la première arrivée. "
        "{df.1}Premier entré, premier sorti : First-In-First-Out. FIFO.",
        "{-df}{-fdemo}{fx}{fx.1}Exemples : la file d'attente d'un guichet. {fx.2}La file d'impression. "
        "{fx.3}Les touches tapées au clavier, qui attendent d'être traitées. {fx.4}L'ordonnancement des processus. "
        "{fx.5}Et le parcours en largeur d'un arbre ou d'un graphe, que tu verras plus tard.",
        "{-fx}{fl}Première implémentation, avec une liste Python. {fl.l8-9}Enfiler, c'est append, à la queue : coût constant. "
        "{fl.l11-12}Mais défiler, c'est pop de zéro : on retire la tête, et tout le reste est décalé. Coût linéaire.",
        "{fl.l14-17}Ça marche : on enfile a, b, c, et on défile {fl.s}a, puis b. Simple, mais lent sur une longue file.",
        "{-fl}{fcc}{fch}Deuxième implémentation, avec des maillons, et deux références : {fcc.l3}la tête, où l'on défile, "
        "{fcc.l4}et la queue, où l'on enfile. {fch.1}Au départ, les deux valent None.",
        "{fcc.l9-15}Enfiler Ada. On crée un maillon. {fcc.l11-12}{fch.2}La file était vide : la tête et la queue désignent ce maillon.",
        "{fcc.l13-15}{fch.3}On enfile Alan. Cette fois, on relie l'ancien dernier maillon au nouveau, avec self point queue point suivant, "
        "{fcc.l15}et on déplace la queue. {fch.4}Même chose pour Grace. Aucun parcours : coût constant.",
        "{fcc.l17-24}{fch.5}Défiler : on lit la valeur de la tête, et la tête avance d'un maillon. Coût constant. "
        "{fcc.l22-23}Un détail important : si la file devient vide, la queue doit aussi repasser à None.",
        "{-fcc}{-fch}{fcu}{fcu.1}Testons. {fcu.2}On enfile Ada, Alan et Grace. {fcu.4}On défile deux fois : {fcu.s1}Ada, puis Alan. "
        "{fcu.5}On enfile Linus. {fcu.6}On défile encore deux fois : {fcu.s2}Grace, puis Linus. Et la file est vide : True.",
        "{-fcu}{f2}{f2p}Troisième implémentation, citée par le programme : une file avec deux piles. "
        "{f2.l3-4}Une pile entrée, et une pile sortie. {f2.l9-10}Enfiler, c'est empiler dans entrée.",
        "{f2.l12-18}Pour défiler, on dépile sortie. Mais si sortie est vide, on y verse d'abord toute la pile entrée. "
        "Ce transfert inverse l'ordre, et remet le plus ancien au sommet.",
        "{f2.l0}{f2p.1}Regarde. On enfile un, deux, trois : ils s'empilent dans entrée. "
        "{f2p.2}On défile : sortie est vide, alors on transfère. Trois, deux, un passent dans sortie, dans l'ordre inverse. "
        "{f2p.3}Et on dépile sortie : un. C'est bien le premier entré.",
        "{f2p.4}On enfile quatre : il va dans entrée. {f2p.5}On défile : sortie n'est pas vide, on dépile directement : deux. "
        "{f2p.6}Puis trois. {f2p.7}Sortie est vide : on transfère quatre, {f2p.8}et on le dépile.",
        "{-f2}{-f2p}{f2u}{f2u.s1}Le programme le confirme : un, entrée vide, sortie contient trois et deux. {f2u.s2}Puis deux, trois, quatre, et la file est vide.",
        "{f2u.l0}Un transfert coûte cher, c'est vrai. Mais chaque élément n'est transféré qu'une seule fois. "
        "Sur une longue suite d'opérations, le coût moyen par opération reste constant. On dit que le coût est amorti.",
        "{-f2u}{dq}Pour aller plus loin : le module collections de Python fournit deque, une file à deux bouts, efficace. "
        "{dq.l4-5}Append enfile à droite. {dq.l6}Et popleft défile à gauche, en temps constant : {dq.s}Ada, et il reste un élément.",
        "{-dq}",
    ], vis={
        "df": dict(type="def", terme="File (en anglais : queue)", cles=["queue", "tête"], x=40, y=160, w=560,
                   t="On ajoute d'un côté (la **queue**) et on retire de l'autre (la **tête**).",
                   etape="**FIFO** : First In, First Out. Premier entré, premier sorti."),
        "fdemo": dict(type="illu", nom="boites", x=620, y=110, w=640, h=540, bw=120, structs=[
            dict(id="f", k="file", x=40, y=200, cap=4, titre="une file")],
            etats=[dict(), dict(c=dict(f=["Ada"]), note="enfiler(Ada)"), dict(c=dict(f=["Ada", "Alan"]), note="enfiler(Alan)"),
                   dict(c=dict(f=["Ada", "Alan", "Grace"]), note="enfiler(Grace)"), dict(c=dict(f=["Alan", "Grace"]), note="defiler() → Ada")]),
        "fx": dict(type="liste", titre="Des files partout", items=[
            "La file d'attente d'un guichet", "La file d'impression", "Les touches tapées au clavier, en attente",
            "L'ordonnancement des processus", "Le parcours en largeur d'un arbre ou d'un graphe"], x=150, y=130, w=980),
        "fl": dict(type="code", fichier="file_liste.py", instant=True, x=24, y=84, w=860, taille=19, lignes=FILE_L,
                   term="droite", tw=360, sortie="a b False"),
        "fcc": dict(type="code", fichier="file_chainee.py", instant=True, x=24, y=84, w=650, taille=15, lignes=FILE_C),
        "fch": dict(type="illu", nom="chaine", x=690, y=150, w=570, h=470, nw=128, pas=168, x0=14, y0=170, etats=[
            dict(r=dict(tete="None", queue="None")),
            dict(n=dict(a=dict(v="Ada", s="None", p=[0, 0])), r=dict(tete="a", queue="a"), note="enfiler(\"Ada\")"),
            dict(n=dict(a=dict(s="b"), b=dict(v="Alan", s="None", p=[1, 0])), r=dict(queue="b"), note="self.queue.suivant = m"),
            dict(n=dict(b=dict(s="g"), g=dict(v="Grace", s="None", p=[2, 0])), r=dict(queue="g"), note="enfiler(\"Grace\")"),
            dict(n=dict(a="-", b=dict(p=[0, 0]), g=dict(p=[1, 0])), r=dict(tete="b"), note="defiler() → \"Ada\""),
        ]),
        "fcu": dict(type="code", fichier="essai.py", x=110, y=120, w=1060, taille=24, lignes=FILE_U, sortie="Ada Alan\nGrace Linus True"),
        "f2": dict(type="code", fichier="file_deux_piles.py", instant=True, x=24, y=84, w=700, taille=16, lignes=FILE_2P),
        "f2p": dict(type="illu", nom="boites", x=740, y=100, w=520, h=580, bw=96, structs=[
            dict(id="e", k="pile", x=50, y=110, cap=4, titre="entree", coul="#9A8CFF"),
            dict(id="s", k="pile", x=300, y=110, cap=4, titre="sortie", coul="#6FE3A8")],
            etats=[dict(), dict(c=dict(e=["1", "2", "3"]), note="enfiler 1, 2, 3"),
                   dict(c=dict(e=[], s=["3", "2", "1"]), note="sortie vide : on transfère"),
                   dict(c=dict(s=["3", "2"]), note="defiler() → 1"),
                   dict(c=dict(e=["4"]), note="enfiler(4)"),
                   dict(c=dict(s=["3"]), note="defiler() → 2"),
                   dict(c=dict(s=[]), note="defiler() → 3"),
                   dict(c=dict(e=[], s=["4"]), note="sortie vide : on transfère"),
                   dict(c=dict(s=[]), note="defiler() → 4")]),
        "f2u": dict(type="code", fichier="essai.py", instant=True, x=110, y=120, w=1060, taille=24, lignes=FILE_2P_U,
                    sortie="1 [] [3, 2]\n2 3 4 True"),
        "dq": dict(type="code", titre="Pour aller plus loin", fichier="deque.py", x=110, y=130, w=1060, taille=22, lignes=DEQUE, sortie="Ada 1"),
    }),

    # ================================================================ IX. choisir la bonne structure
    dict(id="choisir", chap="Choisir la bonne structure", humeur="calme",
         retenir="Pile : quand le plus récent sort d'abord (annuler, parenthèses). File : premier arrivé, premier servi. Tableau : accès fréquent par indice. Liste chaînée : insertions en tête. Dictionnaire : recherche par clé. On justifie toujours par l'**ordre de sortie** ou par les **coûts**.",
         beats=[
        "{gr}Alors, quelle structure choisir ? Tout dépend de la situation. "
        "{gr.1}Annuler les dernières actions d'un éditeur : une pile, car on annule la plus récente d'abord. "
        "{gr.2}Vérifier des parenthèses, ou évaluer une expression : une pile aussi, car la dernière ouvrante doit être fermée en premier.",
        "{gr.3}Servir des clients, des impressions, des requêtes dans l'ordre d'arrivée : une file. Premier arrivé, premier servi. "
        "{gr.4}Accéder souvent à l'élément numéro i : un tableau, avec son accès en temps constant.",
        "{gr.5}Insérer et supprimer souvent en tête : une liste chaînée, sans aucun décalage. "
        "{gr.6}Et retrouver une valeur à partir d'une clé, un nom et un numéro de téléphone par exemple : un dictionnaire, que tu étudieras dans un autre chapitre.",
        "{-gr}{qc}À l'écrit, une question revient souvent : pourquoi utiliser une pile plutôt qu'une file, ici ? "
        "{qc.1}La réponse se justifie toujours par l'ordre de sortie voulu : le plus récent d'abord, c'est une pile ; le plus ancien d'abord, c'est une file.",
        "{-qc}",
    ], vis={
        "gr": dict(type="illu", nom="grille", x=40, y=110, w=1200, h=560, l=[530, 220, 450], rh=70, fs=21,
                   entetes=["situation", "structure", "pourquoi"],
                   lignes=[["annuler les dernières actions d'un éditeur", "pile", "la plus récente d'abord"],
                           ["vérifier des parenthèses, évaluer une expression", "pile", "la dernière ouvrante, fermée en premier"],
                           ["clients, impressions, requêtes", "file", "premier arrivé, premier servi"],
                           ["accéder souvent à l'élément n° i", "tableau (`list`)", "accès en temps constant"],
                           ["insérer, supprimer souvent en tête", "liste chaînée", "aucun décalage"],
                           ["retrouver une valeur par sa clé", "dictionnaire", "recherche par clé"]]),
        "qc": dict(type="note", titre="Question classique de l'écrit",
                   t="« Pourquoi une pile plutôt qu'une file ici ? »",
                   etape="On justifie par l'**ordre de sortie** : le plus récent d'abord (LIFO) ou le plus ancien d'abord (FIFO).",
                   x=150, y=190, w=980),
    }),

    # ================================================================ X. les pièges
    dict(id="pieges", chap="Les pièges classiques", humeur="tension",
         retenir="Pile : `append` + `pop()` ; file : `append` + `pop(0)`. Tester `est_vide()` avant de retirer. Parcourir avec une variable `m`, jamais en déplaçant la tête. Le premier dépilé est le second opérande. File chaînée : mettre à jour la queue. N'utiliser que l'interface donnée.",
         beats=[
        "{pg1}Faisons le tour des pièges. Premier piège : confondre la pile et la file. "
        "{pg1.1}Pile : on retire le dernier ajouté. Avec une liste Python : append, puis pop sans argument. "
        "{pg1.2}File : on retire le premier ajouté. Append, puis pop de zéro.",
        "{-pg1}{pg2}Deuxième piège : dépiler une structure vide. {pg2.2}On empile un. {pg2.3}On le dépile. {pg2.4}Et on dépile encore. "
        "{pg2.e}IndexError : on a fait pop sur une liste vide. Le réflexe : tester est vide avant de dépiler. Par exemple, tant que la pile n'est pas vide, on dépile.",
        "{-pg2}{pg3}{pg3c}Troisième piège, sournois : perdre la tête de la liste en la parcourant. {pg3.l1-4}Cette fonction afficher avance en déplaçant "
        "lst point tête elle-même. {pg3.l6-9}On crée la liste trois, cinq, huit, {pg3c.1}et on l'affiche.",
        "{pg3.l4}{pg3c.2}À chaque tour, la tête avance. {pg3c.3}Et encore. {pg3c.4}Jusqu'à None. "
        "{pg3.l10}{pg3.s}L'affichage est juste : trois, cinq, huit. Mais la liste est maintenant vide ! On l'a détruite en la parcourant.",
        "{pg3.l0}La bonne méthode : une variable de parcours. m égale lst point tête, puis m égale m point suivant. La tête, elle, ne bouge pas.",
        "{-pg3}{-pg3c}{pg4}Quatrième piège : inverser les opérandes en dépilant. {pg4.2}On empile dix, {pg4.3}puis quatre. "
        "{pg4.4}Le premier dépilé, b, vaut quatre : le dernier empilé. {pg4.5}Puis a vaut dix. "
        "{pg4.6}a moins b vaut {pg4.s}six. b moins a vaudrait moins six. Pour calculer a moins b, on dépile d'abord b.",
        "{-pg4}{pg5}Encore deux pièges. {pg5.1}Dans une file chaînée, enfiler doit faire deux choses : relier l'ancien dernier maillon au nouveau, "
        "et déplacer la référence queue. Et quand la file devient vide, la tête et la queue doivent toutes les deux valoir None.",
        "{pg5.2}Enfin : si l'énoncé donne une interface, empiler, dépiler, est vide, utilise-la. "
        "Ne va pas lire directement le dernier élément de p point contenu : tu supposerais une implémentation particulière, et la réponse serait comptée fausse.",
        "{-pg5}",
    ], vis={
        "pg1": dict(type="cols", g="Pile · LIFO", gq="`p.append(x)` puis `p.pop()` : le dernier ajouté",
                    d="File · FIFO", dq="`f.append(x)` puis `f.pop(0)` : le premier ajouté", vs="≠"),
        "pg2": dict(type="code", fichier="piege2.py", x=170, y=130, w=940, taille=26, lignes=P_VIDE,
                    erreur="IndexError: pop from empty list"),
        "pg3": dict(type="code", fichier="piege3.py", x=24, y=84, w=660, taille=17, lignes=P_TETE, sortie="3 5 8 | vide ? True"),
        "pg3c": dict(type="illu", nom="chaine", x=690, y=150, w=570, h=470, nw=110, pas=150, x0=14, y0=170, etats=[
            dict(),
            ch3(r=dict(tete="n3"), note="afficher(l)"),
            dict(n=dict(n3=dict(o=True)), r=dict(tete="n5"), note="lst.tete = lst.tete.suivant"),
            dict(n=dict(n5=dict(o=True)), r=dict(tete="n8")),
            dict(n=dict(n8=dict(o=True)), r=dict(tete="None"), note="la liste est perdue"),
        ]),
        "pg4": dict(type="code", fichier="piege4.py", x=170, y=110, w=940, taille=25, lignes=P_ORDRE, sortie="6 -6"),
        "pg5": dict(type="liste", titre="Encore deux pièges", items=[
            "File chaînée : relier l'ancien dernier maillon **et** déplacer `self.queue` ; vide : tête et queue à `None`",
            "N'utiliser que l'**interface** donnée : pas de `p.contenu[-1]`"],
            marques=["!", "!"], x=120, y=170, w=1040),
    }),

    # ================================================================ XI. exercice 1 : prédis la sortie
    dict(id="exo1", chap="Exercice 1 · prédis la sortie", humeur="tension", beats=[
        "{ex1}Place à l'entraînement. Premier exercice : prédis la sortie. Lis ce programme sans l'exécuter, "
        "et écris ce qu'il affiche. Ici, la liste Python sert de pile.",
        "{pa1}À toi. Mets la vidéo sur pause, et écris exactement ce qu'affiche la dernière ligne. {pa1.stop}",
        ("P", 1.0),
        "{-pa1}{-ex1}{ex1c}{x1p}Correction. {ex1c.l2-3}{x1p.1}On empile quatre, sept, un. {ex1c.l4}{x1p.2}Pop retire le sommet : un. "
        "{ex1c.l5}{x1p.3}On empile neuf.",
        "{ex1c.l6}Les arguments de print sont évalués de gauche à droite. {x1p.4}Le premier pop renvoie neuf, {x1p.5}le second sept, "
        "et il reste quatre dans la liste. {ex1c.s}Neuf, sept, et la liste qui contient quatre.",
        "{-ex1c}{-x1p}{ex1b}Une deuxième, avec des maillons. {ex1b.l6}On crée la chaîne un, deux, trois. "
        "{ex1b.l7}On modifie le suivant du deuxième maillon. {ex1b.l8}On ajoute un maillon devant. {ex1b.l9-12}Puis on parcourt la chaîne avec c.",
        "{ex1b.l0}{pa1b}À toi : qu'affiche la boucle ? Mets sur pause, et dessine la chaîne avant de répondre. {pa1b.stop}",
        ("P", 1.0),
        "{-pa1b}{-ex1b}{ex1bc}{x3c}{ex1bc.l6}{x3c.1}Correction. Au départ : un, deux, trois. "
        "{ex1bc.l7}{x3c.2}m point suivant point suivant, c'est le suivant du maillon deux : on le remplace par un nouveau maillon, quatre. "
        "Le maillon trois n'est plus accessible : il est perdu.",
        "{ex1bc.l8}{x3c.3}Puis on ajoute zéro en tête, et m désigne ce nouveau maillon. "
        "{ex1bc.l9-12}{x3c.4}Le parcours affiche donc : {ex1bc.s}zéro, un, deux, quatre.",
        "{-ex1bc}{-x3c}",
    ], vis={
        "ex1": dict(type="code", titre="Exercice 1 · prédis la sortie", fichier="pile_liste.py", instant=True, x=30, y=110, w=700, taille=25,
                    lignes=X1),
        "pa1": dict(type="pause", t="Qu'affiche la dernière ligne ?", x=760, y=150, w=490),
        "ex1c": dict(type="code", fichier="pile_liste.py", instant=True, x=30, y=110, w=640, taille=24, lignes=X1, sortie="9 7 [4]"),
        "x1p": dict(type="illu", nom="boites", x=700, y=110, w=556, h=560, bw=130, structs=[
            dict(id="p", k="pile", x=210, y=90, cap=4, titre="p")],
            etats=[dict(), dict(c=dict(p=["4", "7", "1"]), note="append 4, 7, 1"), dict(c=dict(p=["4", "7"]), note="p.pop() → 1"),
                   dict(c=dict(p=["4", "7", "9"]), note="p.append(9)"), dict(c=dict(p=["4", "7"]), note="1er pop() → 9"),
                   dict(c=dict(p=["4"]), note="2e pop() → 7 ; il reste [4]")]),
        "ex1b": dict(type="code", titre="Exercice 1 · deuxième programme", fichier="maillons.py", instant=True, x=30, y=96, w=700, taille=21,
                     lignes=X3),
        "pa1b": dict(type="pause", t="Qu'affiche la boucle ?", sous="Mets la vidéo sur pause, dessine la chaîne, puis reprends pour la correction.",
                     x=760, y=150, w=490),
        "ex1bc": dict(type="code", fichier="maillons.py", instant=True, x=24, y=84, w=620, taille=19, lignes=X3, sortie="0 1 2 4"),
        "x3c": dict(type="illu", nom="chaine", x=660, y=150, w=600, h=470, nw=96, pas=132, x0=14, y0=230, rh=130, etats=[
            dict(),
            dict(n=dict(a1=dict(v="1", s="a2", p=[1, 0]), a2=dict(v="2", s="a3", p=[2, 0]), a3=dict(v="3", s="None", p=[3, 0])),
                 r=dict(m="a1"), note="1 → 2 → 3"),
            dict(n=dict(a2=dict(s="a4"), a3=dict(o=True, p=[3, 1]), a4=dict(v="4", s="None", p=[3, 0])),
                 note="m.suivant.suivant = Maillon(4)"),
            dict(n=dict(a0=dict(v="0", s="a1", p=[0, 0])), r=dict(m="a0"), note="m = Maillon(0, m)"),
            dict(note="0 1 2 4"),
        ]),
    }),

    # ================================================================ XII. exercice 2 : épreuve pratique
    dict(id="exo2", chap="Exercice 2 · épreuve pratique : les parenthèses", humeur="tension", beats=[
        "{epq}Deuxième exercice, au format de l'épreuve pratique : sur machine, avec un programme fourni. "
        "On veut vérifier qu'une expression est bien parenthésée : chaque parenthèse fermante correspond à une ouvrante qui la précède, "
        "et il n'en reste aucune ouverte à la fin.",
        "{epq.1}Cinq questions. Un : compléter les lignes sept et neuf. {epq.2}Deux : tester avec deux ouvrantes, a, une fermante, et corriger la dernière ligne. "
        "{epq.3}Trois : gérer aussi les crochets et les accolades. {epq.4}Quatre : écrire des tests. "
        "{epq.5}Cinq, à l'oral : pourquoi une pile, et pas un simple compteur ?",
        "{-epq}{ep}Voici le programme fourni. {ep.l4}La pile des ouvrantes est une liste Python. "
        "{ep.l5-11}On parcourt les caractères : {ep.l6-7}une ouvrante, on doit l'empiler ; {ep.l8-11}une fermante, on doit vérifier qu'une ouvrante l'attend, puis on dépile.",
        "{ep.l0}{pa_ep}À toi. Mets sur pause, et cherche les cinq questions. Si tu as un ordinateur, tape le programme et teste-le. {pa_ep.stop}",
        ("P", 1.0),
        "{-pa_ep}{-ep}{epc}{epc.q1}{e1}Correction. Question un. {e1.r1}Ligne sept : on empile l'ouvrante, p point append de c. "
        "{e1.r2}Ligne neuf : la condition, c'est longueur de p égale zéro. Une fermante arrive alors qu'aucune ouvrante n'attend : on renvoie False.",
        "{epc.q2}{e1.x12}Question deux. Avec deux ouvrantes, a, une fermante, la fonction renvoie True ! "
        "Une parenthèse reste ouverte, mais la dernière ligne ne le vérifie pas.",
        "{-e1}{e1c}{e1c.l10}Il faut vérifier que la pile est vide à la fin : on renvoie longueur de p égale zéro.",
        "{-e1c}{epc.q3}{e3}Question trois : plusieurs sortes de parenthèses. {e3.l2}Un dictionnaire associe à chaque fermante son ouvrante. "
        "{e3.l5-6}Les ouvrantes sont empilées. {e3.l7-9}À chaque fermante, on dépile, et on vérifie que l'ouvrante dépilée est la bonne.",
        "{e3.l8}Un détail : grâce au or, pop n'est exécuté que si la pile n'est pas vide. Si la longueur vaut zéro, Python ne regarde même pas la suite.",
        "{-e3}{epc.q4}{e4}Question quatre : les tests. {e4.l2}Une expression correcte, {e4.l3}la chaîne vide, un cas limite. "
        "{e4.l4}Le bug de la version fournie, {e4.l5}une fermante avant l'ouvrante. "
        "{e4.l6-9}Puis la version à plusieurs sortes : correcte, mal fermée, croisée, et un crochet resté ouvert. "
        "{e4.l11-12}{e4.s}Tous les tests passent.",
        "{-e4}{epc.q5}{oc}Question cinq, à l'oral. Pour une seule sorte de parenthèses, un simple compteur suffirait. "
        "Mais avec plusieurs sortes, prends : parenthèse ouvrante, crochet ouvrant, parenthèse fermante, crochet fermant. "
        "Un compteur par sorte trouverait autant d'ouvrantes que de fermantes de chaque sorte. Et pourtant, elles se croisent !",
        "{oc.1}La pile, elle, mémorise l'ordre. {oc.2}On empile la parenthèse, {oc.3}puis le crochet. "
        "{oc.4}Arrive une parenthèse fermante : on dépile… un crochet. Ce n'est pas la bonne ouvrante : False. "
        "La dernière ouverte doit être la première fermée : c'est exactement le principe LIFO.",
        "{-oc}{-epc}",
    ], vis={
        "epq": dict(type="exo", niveau="difficile", etiquette="Exercice 2 · épreuve pratique", titre="Expression bien parenthésée",
                    enonce=["Chaque fermante correspond à une ouvrante qui la précède, et il n'en reste aucune ouverte à la fin. Une liste Python sert de pile."],
                    questions=["Compléter les lignes 7 et 9.", "Tester avec `\"((a)\"`, puis corriger la dernière ligne.",
                               "Écrire `bien_parenthesee_multi` : (), [] et {}.", "Écrire un jeu de tests.",
                               "À l'oral : pourquoi une pile, et pas un compteur ?"]),
        "ep": dict(type="code", fichier="parentheses.py", instant=True, x=24, y=100, w=820, taille=21, lignes=EP1),
        "pa_ep": dict(type="pause", t="Compléter, tester, corriger.", sous="Mets la vidéo sur pause, puis reprends pour la correction.",
                      x=866, y=130, w=394),
        "epc": dict(type="exo", mode="coin", niveau="difficile", etiquette="Exercice 2 · épreuve pratique", titre="Les parenthèses",
                    donnees=["`p` : la pile des ouvrantes"], questions=["les trous", "`\"((a)\"`", "(), [], {}", "les tests", "à l'oral"]),
        "e1": dict(type="code", fichier="parentheses.py", instant=True, x=530, y=100, w=726, taille=18, lignes=EP1,
                   rep=["p.append(c)", "len(p) == 0"]),
        "e1c": dict(type="code", fichier="parentheses.py", instant=True, x=530, y=100, w=726, taille=18, lignes=EP1_C),
        "e3": dict(type="code", fichier="parentheses.py", instant=True, x=530, y=130, w=726, taille=17, lignes=EP1_M),
        "e4": dict(type="code", fichier="tests.py", instant=True, x=530, y=84, w=726, taille=15, lignes=EP1_T, sortie="tous les tests passent"),
        "oc": dict(type="illu", nom="boites", x=530, y=120, w=726, h=520, bw=100, structs=[
            dict(id="p", k="pile", x=140, y=110, cap=3, titre="p"), dict(id="c", k="case", x=460, y=170, bw=100, titre="caractère lu")],
            etats=[dict(), dict(note="([)]"), dict(c=dict(p=["("], c=["("])), dict(c=dict(p=["(", "["], c=["["])),
                   dict(c=dict(p=["("], c=[")"]), note="on dépile [ : ce n'est pas ( → False")]),
    }),

    # ================================================================ XIII. exercice 3 : type bac
    dict(id="exo3", chap="Exercice 3 · type bac : l'historique d'un navigateur", humeur="tension", beats=[
        "{ex3}Troisième exercice, au format de l'épreuve écrite. Un navigateur web mémorise la page courante, et deux piles : "
        "précédentes, les pages visitées avant, et suivantes, les pages quittées avec le bouton Retour.",
        "Visiter une adresse empile la page courante dans précédentes, change de page, et vide suivantes. "
        "Retour fait l'inverse, s'il y a une page précédente. Et avancer est l'inverse de retour.",
        "Six questions. {ex3.1}Un : pourquoi une pile, et pas une file ? {ex3.2}Deux : suivre une série d'instructions. "
        "{ex3.3}Trois : écrire visiter et retour. {ex3.4}Quatre : écrire avancer. {ex3.5}Cinq : pourquoi visiter vide-t-elle suivantes ? "
        "{ex3.6}Six : quel est le coût de chaque méthode ?",
        "{pa3}C'est un exercice au format du bac. Prends le temps : mets sur pause, et rédige tout sur une feuille. {pa3.stop}",
        ("P", 1.0),
        "{-pa3}{-ex3}{ex3c}{ex3c.q1}{r1}Correction. Question un. {r1.1}Le bouton Retour ramène à la page visitée le plus récemment. "
        "La dernière empilée doit sortir la première : c'est LIFO, donc une pile.",
        "{-r1}{ex3c.q2}{nav}Question deux. Au départ, la page courante est accueil, et les deux piles sont vides. "
        "{nav.1}On visite a : accueil passe dans précédentes. {nav.2}On visite b, {nav.3}puis c.",
        "{nav.4}Retour : c passe dans suivantes, et on revient sur b. {nav.5}Encore retour : b passe dans suivantes, et on revient sur a.",
        "{nav.6}On visite d : la page a passe dans précédentes, d devient la page courante, et suivantes est vidée. "
        "{nav.7}Et un dernier retour : d passe dans suivantes, on revient sur a.",
        "{-nav}{ex3c.q3}{nv}Question trois. {nv.l7-10}Visiter : on empile la page courante dans précédentes, la nouvelle adresse devient la page courante, "
        "{nv.l10}et pour vider suivantes, le plus simple est de créer une pile neuve.",
        "{nv.l12-15}Retour : s'il y a une page précédente, on empile la page courante dans suivantes, et on dépile précédentes. "
        "On n'utilise que l'interface de la classe Pile.",
        "{-nv}{ex3c.q4}{na}{na.l1-4}Question quatre : avancer, c'est exactement l'inverse. S'il y a une page suivante, "
        "la courante va dans précédentes, et on dépile suivantes.",
        "{-na}{nu}{nu.l1-7}On rejoue la série de la question deux. {nu.l8}{nu.s1}On est sur a, précédentes contient accueil, suivantes contient d. "
        "{nu.l9-10}Deux fois avancer : le premier ramène à d, le second ne fait rien, il n'y a plus de page suivante. {nu.s2}On est sur d.",
        "{-nu}{ex3c.q5}{r5}Question cinq. {r5.1}Après une nouvelle visite, les anciennes pages suivantes appartiennent à un autre chemin de navigation. "
        "Les proposer avec Avancer n'aurait aucun sens. C'est d'ailleurs le comportement des vrais navigateurs.",
        "{-r5}{ex3c.q6}{r6}Question six. {r6.1}Chaque méthode fait, au maximum, un empilement et un dépilement. "
        "Avec une liste Python, ils se font à la fin de la liste : append et pop. Le coût est constant.",
        "{-r6}{-ex3c}{meth}Pour finir, la méthode pour ce genre d'exercice. {meth.1}Dessine l'état des structures après chaque instruction, "
        "en repérant bien le sommet. {meth.2}Respecte l'interface donnée. {meth.3}Et justifie le choix d'une pile ou d'une file par l'ordre de sortie.",
        "{-meth}",
    ], vis={
        "ex3": dict(type="exo", niveau="bac", x=24, y=90, w=820, etiquette="Exercice 3 · type bac", titre="L'historique d'un navigateur",
                    enonce=["Page **courante**, piles `precedentes` et `suivantes` (interface : `Pile()`, `est_vide()`, `empiler(x)`, `depiler()`). `visiter(url)` empile la courante dans `precedentes` et vide `suivantes` ; `retour()` et `avancer()` sont inverses."],
                    questions=["Pourquoi une pile, et non une file ?",
                               "Départ « accueil » : a, b, c visitées, 2 retours, d visitée, 1 retour. État après chaque instruction ?",
                               "Écrire `visiter` et `retour`.", "Écrire `avancer`.", "Pourquoi `visiter` doit-elle vider `suivantes` ?",
                               "Coût de chaque méthode avec une liste Python ?"]),
        "pa3": dict(type="pause", t="Les six questions, rédigées comme sur une copie.",
                    sous="Mets la vidéo sur pause, puis reprends pour la correction.", x=866, y=130, w=394),
        "ex3c": dict(type="exo", mode="coin", niveau="bac", etiquette="Exercice 3 · type bac", titre="Le navigateur",
                     donnees=["`courante`, `precedentes`, `suivantes`"],
                     questions=["pile ou file ?", "l'état", "`visiter`, `retour`", "`avancer`", "vider `suivantes`", "les coûts"]),
        "r1": dict(type="def", terme="Une pile", x=540, y=180, w=700,
                   t="Retour ramène à la page visitée **le plus récemment** : la dernière empilée sort la première. C'est **LIFO**."),
        "nav": dict(type="illu", nom="boites", x=520, y=96, w=740, h=590, bw=120, bh=44, structs=[
            dict(id="cour", k="case", x=310, y=60, bw=120, titre="courante"),
            dict(id="pr", k="pile", x=110, y=210, cap=4, titre="precedentes", coul="#9A8CFF", sommet=False),
            dict(id="su", k="pile", x=510, y=210, cap=4, titre="suivantes", coul="#6FE3A8", sommet=False)],
            etats=[dict(c=dict(cour=["accueil"], pr=[], su=[])),
                   dict(c=dict(cour=["a"], pr=["accueil"]), note="visiter(\"a\")"),
                   dict(c=dict(cour=["b"], pr=["accueil", "a"]), note="visiter(\"b\")"),
                   dict(c=dict(cour=["c"], pr=["accueil", "a", "b"]), note="visiter(\"c\")"),
                   dict(c=dict(cour=["b"], pr=["accueil", "a"], su=["c"]), note="retour()"),
                   dict(c=dict(cour=["a"], pr=["accueil"], su=["c", "b"]), note="retour()"),
                   dict(c=dict(cour=["d"], pr=["accueil", "a"], su=[]), note="visiter(\"d\") : suivantes vidée"),
                   dict(c=dict(cour=["a"], pr=["accueil"], su=["d"]), note="retour()")]),
        "nv": dict(type="code", fichier="navigateur.py", instant=True, x=520, y=100, w=740, taille=16, lignes=NAV_V),
        "na": dict(type="code", fichier="navigateur.py", instant=True, x=520, y=150, w=740, taille=19, lignes=NAV_A),
        "nu": dict(type="code", fichier="essai.py", instant=True, x=520, y=96, w=740, taille=17, lignes=NAV_U,
                   sortie="a ['accueil'] ['d']\nd"),
        "r5": dict(type="def", terme="Vider suivantes", x=540, y=180, w=700,
                   t="Après une nouvelle visite, les anciennes pages « suivantes » sont sur **un autre chemin** de navigation : les proposer n'aurait pas de sens."),
        "r6": dict(type="def", terme="Coût constant", x=540, y=180, w=700,
                   t="Au plus un empilement et un dépilement par méthode, en **fin** de liste (`append`, `pop()`) : coût **constant**."),
        "meth": dict(type="liste", titre="À l'écrit", items=[
            "Dessiner l'état des structures après **chaque** instruction (sommet bien repéré)",
            "Respecter l'**interface** donnée", "Justifier pile ou file par l'**ordre de sortie**"],
            marques=["✓"] * 3, x=150, y=170, w=980),
    }),

    # ================================================================ XIV. récapitulatif
    dict(id="recap", chap="Ce qu'il faut savoir pour le bac", humeur="lumiere", beats=[
        "{carte}Récapitulons. {carte.1}Interface et implémentation : l'interface dit ce qu'on peut faire, l'implémentation comment c'est fait. "
        "{carte.2}La liste : vide, ou une tête suivie d'une queue ; la liste chaînée, des maillons reliés, avec ajout en tête en temps constant. "
        "{carte.3}La pile : dernier entré, premier sorti. "
        "{carte.4}Et la file : premier entré, premier sorti, avec trois implémentations.",
        "{-carte}{ret}Et les deux réflexes de la liste Python. {ret.l1-3}En pile : append pour empiler, pop pour dépiler. Coût constant. "
        "{ret.l5-7}En file : append pour enfiler, mais pop de zéro pour défiler, qui décale tout. Coût linéaire.",
        "{-ret}{bac}Voici ce que le bac peut te demander, à cocher. {bac.1}Spécifier une structure par son interface, et distinguer interface et implémentation. "
        "{bac.2}Écrire plusieurs implémentations d'une même structure : une file avec un tableau, ou avec deux piles. "
        "{bac.3}Distinguer les modes LIFO et FIFO. {bac.4}Choisir une structure adaptée à la situation. "
        "{bac.5}Et utiliser la programmation objet pour les écrire, et la récursivité pour les parcourir.",
        "Si tu sais faire ces cinq choses, ce chapitre est à toi. Les fiches, le QCM et les exercices du chapitre sont sur le site : "
        "le lien est dans la description. Et pour vérifier tout de suite, un quiz sur cette vidéo t'y attend aussi.",
        "{-bac}",
    ], vis={
        "carte": dict(type="carte", centre="STRUCTURES LINÉAIRES", branches=[
            dict(t="Interface", items=["quoi : l'interface", "comment : l'implémentation", "n'utiliser que l'interface"]),
            dict(t="Liste", items=["vide, ou tête + queue", "maillons reliés", "ajout en tête : constant"]),
            dict(t="Pile · LIFO", items=["empiler, dépiler", "`append`, `pop()`", "Ctrl+Z, parenthèses, NPI"]),
            dict(t="File · FIFO", items=["enfiler, défiler", "tête + queue, deux piles", "file d'attente"])]),
        "ret": dict(type="code", titre="Les deux réflexes", fichier="a_retenir.py", instant=True, x=120, y=130, w=1040, taille=23, lignes=RETENIR),
        "bac": dict(type="liste", titre="Pour le bac · à cocher", items=[
            "Spécifier une structure par son **interface**", "Écrire plusieurs **implémentations** (file : tableau, deux piles)",
            "Distinguer **LIFO** et **FIFO**", "Choisir une structure **adaptée** à la situation",
            "Programmation objet pour écrire, récursivité pour parcourir"],
            marques=["✓"] * 5, x=140, y=110, w=1000),
    }),
]

QUIZ = [
    dict(q="Que signifie LIFO ?", r=["Le premier entré est le premier sorti", "Le dernier entré est le premier sorti", "Les éléments sortent dans l'ordre croissant"],
         ok=1, ex="Last In, First Out : c'est le mode de la pile.", voir="dp"),
    dict(q="On enfile 1, 2, 3 dans une file, puis on défile deux fois. Que contient la file ?", r=["[1]", "[3]", "[2, 3]"],
         ok=1, ex="On défile 1, puis 2 ; il reste 3.", voir="fdemo"),
    dict(q="Qu'est-ce qui distingue une interface d'une implémentation ?", r=["Rien, ce sont des synonymes", "L'interface dit ce qu'on peut faire, l'implémentation comment c'est fait", "L'implémentation est toujours plus rapide"],
         ok=1, ex="Une même interface peut avoir plusieurs implémentations.", voir="tad"),
    dict(q="Dans une liste chaînée, quel est le coût de l'ajout en tête ?", r=["Constant", "Linéaire", "Quadratique"],
         ok=0, ex="On crée un maillon qui pointe vers l'ancienne tête : aucun parcours.", voir="lch"),
    dict(q="Pourquoi pop(0) sur une liste Python est-il coûteux ?", r=["Il trie la liste", "Il décale tous les éléments restants d'une case", "Il copie la liste"],
         ok=1, ex="La list de Python est un tableau : retirer la première case oblige à décaler les autres.", voir="dec"),
    dict(q="Pour implémenter une pile avec une liste Python p, on utilise…", r=["p.append(x) et p.pop(0)", "p.append(x) et p.pop()", "p.insert(0, x) et p.pop()"],
         ok=1, ex="Le sommet est la fin de la liste : ajout et retrait en temps constant.", voir="pl"),
    dict(q="Quelle est la valeur de l'expression NPI 2 3 4 * + ?", r=["20", "14", "24"],
         ok=1, ex="On empile 2, 3, 4 ; * dépile 4 et 3 et empile 12 ; + dépile 12 et 2 et empile 14.", voir="tp"),
    dict(q="Dans une file réalisée avec deux piles, quand transfère-t-on les éléments de entree vers sortie ?", r=["À chaque enfiler", "Quand on défile et que sortie est vide", "Jamais"],
         ok=1, ex="Le transfert inverse l'ordre et remet le plus ancien au sommet de sortie ; chaque élément n'est transféré qu'une fois.", voir="f2p"),
    dict(q="Une fonction parcourt une ListeChainee en écrivant lst.tete = lst.tete.suivant. Après l'appel…", r=["la liste est intacte", "la liste est vide", "la liste est inversée"],
         ok=1, ex="En déplaçant la tête, on perd la chaîne : il faut une variable de parcours m.", voir="pg3c"),
    dict(q="Quelle structure choisir pour la fonction « annuler » (Ctrl+Z) d'un éditeur ?", r=["Une file", "Une pile", "Un dictionnaire"],
         ok=1, ex="On annule d'abord la dernière action : LIFO.", voir="gr"),
]

CREDITS = [
    "Animations, schémas et programmes : faits pour le site (programmes exécutés avec Python 3). "
    "Polices : Space Grotesk, JetBrains Mono, Carnet Math (sous-ensemble de STIX Two Math), sous licence SIL OFL.",
]
