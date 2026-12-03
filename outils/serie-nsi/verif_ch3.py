"""Vérifie les programmes de la vidéo NSI du chapitre 3 (outils/serie-nsi/nsi_ch3.py) : chaque visuel de type code est
exécuté avec Python 3 (avec, avant lui, les classes dont il a besoin) et sa sortie est comparée, caractère pour caractère, à
la sortie affichée dans la vidéo (champ sortie) ; un programme qui finit par une erreur doit afficher exactement la ligne
d'erreur annoncée (champ erreur). Les extraits qui ne s'exécutent pas seuls (méthodes isolées, trous « @k ») sont
compilés, et les morceaux de classes sont remis ensemble pour rejouer les tests du site.

Usage : python3 outils/serie-nsi/verif_ch3.py
"""
import os, subprocess, sys, tempfile, textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nsi_ch3 as E  # noqa: E402

J = "\n".join
MAILLON_CL = E.MAILLON[:4]                       # la classe seule, sans « lst = … »
LC = E.LC_A + [""] + E.LC_B + [""] + E.LC_STR    # la classe ListeChainee complète du site
PILE = E.PILE_L
AVANT = {
    "lg": [E.TAD[:16]], "fo": [E.MAILLON], "lcu": [MAILLON_CL, LC], "pu": [PILE], "pc": [MAILLON_CL], "pv": [PILE],
    "npi": [PILE], "fcu": [MAILLON_CL, E.FILE_C], "f2u": [E.FILE_2P], "pg3": [MAILLON_CL, LC], "pg4": [PILE],
    "e4": [E.EP1_C, [""], E.EP1_M], "nu": [PILE, E.NAV_V + [""] + E.NAV_A],
}
SEUL_COMPILE = {"lca", "lcb", "fcc", "f2", "nv", "na", "e1", "e1c", "e3", "ret", "ex1b", "ep"}
SANS_SORTIE = {"ex1", "mai", "pl"}          # pas de sortie affichée : le programme doit seulement tourner


def executer(src):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(src)
    r = subprocess.run([sys.executable, f.name], capture_output=True, text=True)
    os.unlink(f.name)
    return r


def main():
    err, n = [], 0
    for sc in E.SCENES:
        for ident, v in sc["vis"].items():
            if v.get("type") != "code":
                continue
            n += 1
            src = J(v["lignes"])
            for k, r in enumerate(v.get("rep", [])):
                src = src.replace("@%d" % (k + 1), r)
            if "@" in src and ident == "ep":
                src = src.replace("@1", "pass").replace("@2", "False")
            if ident in SEUL_COMPILE:
                try:
                    compile(textwrap.dedent(src), ident, "exec")
                except SyntaxError as e:
                    err.append(f"{ident} : ne compile pas ({e})")
                continue
            r = executer(J(J(x) for x in AVANT.get(ident, [])) + "\n" + src)
            attendu = v.get("sortie")
            if attendu is not None and r.stdout.rstrip() != attendu:
                err.append(f"{ident} : sortie {r.stdout!r}, la vidéo affiche {attendu!r}")
            if attendu is None and not v.get("erreur") and ident not in SANS_SORTIE:
                err.append(f"{ident} : aucune sortie affichée (à ajouter à SANS_SORTIE si c'est voulu)")
            if v.get("erreur"):
                derniere = r.stderr.strip().split("\n")[-1] if r.stderr.strip() else ""
                if derniere != v["erreur"]:
                    err.append(f"{ident} : erreur {derniere!r}, la vidéo affiche {v['erreur']!r}")
            elif r.returncode:
                err.append(f"{ident} : le programme échoue\n{r.stderr}")
    # sorties des exercices « prédis la sortie » (affichées dans la correction)
    for ident, att in (("ex1", "9 7 [4]"), ("ex1b", "0 1 2 4")):
        lig = next(v["lignes"] for sc in E.SCENES for i, v in sc["vis"].items() if i == ident)
        r = executer(J(lig))
        if r.stdout.rstrip() != att:
            err.append(f"{ident} : {r.stdout!r} au lieu de {att!r}")
    # la version fournie des parenthèses renvoie True pour "((a)" (le bug de la question 2)
    fourni = J(E.EP1).replace("@1", "p.append(c)").replace("@2", "len(p) == 0")
    r = executer(fourni + '\nprint(bien_parenthesee("((a)"), bien_parenthesee("(a)"), bien_parenthesee(")("))')
    if r.stdout != "True True False\n":
        err.append(f"parenthèses fournies : {r.stdout!r} {r.stderr}")
    # les corrections des parenthèses passent les tests du site
    r = executer(J(E.EP1_C) + "\n\n" + J(E.EP1_M) + "\n\n" + J(E.EP1_T))
    if r.stdout != "tous les tests passent\n":
        err.append(f"parenthèses corrigées : {r.stdout!r} {r.stderr}")
    # l'état du navigateur après chaque instruction (question 2), comparé à l'illustration
    nav = next(v for sc in E.SCENES for i, v in sc["vis"].items() if i == "nav")
    prog = J(PILE) + "\n" + J(E.NAV_V + [""] + E.NAV_A) + textwrap.dedent('''
        n = Navigateur("accueil")
        def etat():
            print(n.courante, n.precedentes.contenu, n.suivantes.contenu)
        etat()
        for ins in ['n.visiter("a")', 'n.visiter("b")', 'n.visiter("c")', 'n.retour()', 'n.retour()', 'n.visiter("d")', 'n.retour()']:
            exec(ins)
            etat()
    ''')
    r = executer(prog)
    cur = {}
    attendu = []
    for e in nav["etats"]:
        cur.update(e.get("c", {}))
        attendu.append(f"{cur['cour'][0]} {cur['pr']!r} {cur['su']!r}")
    if r.stdout.strip().split("\n") != attendu:
        err.append(f"navigateur : {r.stdout!r} au lieu de {attendu!r} {r.stderr}")
    # la file à deux piles : l'illustration suit le programme
    r = executer(J(E.FILE_2P) + textwrap.dedent('''
        f = File2P()
        for x in [1, 2, 3]:
            f.enfiler(x)
        print(f.entree, f.sortie)
        print(f.defiler(), f.entree, f.sortie)
        f.enfiler(4)
        print(f.defiler(), f.entree, f.sortie)
        print(f.defiler(), f.entree, f.sortie)
        print(f.defiler(), f.entree, f.sortie)
    '''))
    if r.stdout != "[1, 2, 3] []\n1 [] [3, 2]\n2 [4] [3]\n3 [4] []\n4 [] []\n":
        err.append(f"file à deux piles (pas à pas) : {r.stdout!r}")
    # notation polonaise inverse : l'exemple du quiz
    r = executer(J(PILE) + "\n" + J(E.NPI[:17]) + '\nprint(evaluer_npi("2 3 4 * +"), evaluer_npi("10 3 -"))')
    if r.stdout != "14 7\n":
        err.append(f"NPI (quiz) : {r.stdout!r}")
    print(f"{n} programmes de la vidéo vérifiés, plus les parenthèses, le navigateur, la file à deux piles et la NPI")
    for e in err:
        print("  ERREUR", e)
    return not err


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
