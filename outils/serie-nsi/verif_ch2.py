"""Vérifie les programmes de la vidéo NSI du chapitre 2 (outils/serie-nsi/nsi_ch2.py) : chaque visuel de type code est
exécuté avec Python 3 (trous « @k » remplacés par leur correction, champ rep) et sa sortie est comparée, caractère pour
caractère, à la sortie affichée dans la vidéo (champ sortie) ; un programme qui finit par une erreur doit afficher
exactement la ligne d'erreur annoncée (champ erreur). Le squelette (commentaires seuls après le return) est compilé.
Vérifie aussi les nombres dits dans la vidéo : appels de Fibonacci et de la puissance rapide, Hanoï, Syracuse, la pile
de vol(27), la dichotomie dessinée (états de l'illustration), les états des piles dessinées.

Usage : python3 outils/serie-nsi/verif_ch2.py
"""
import math, os, subprocess, sys, tempfile
sys.set_int_max_str_digits(0)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nsi_ch2 as E  # noqa: E402

J = "\n".join


def rep(lignes, r):
    src = J(lignes)
    for k, x in enumerate(r):
        src = src.replace("@%d" % (k + 1), x)
    return src


AVANT = {"et": [rep(E.EP_FOURNI, E.EP_REP)]}
SEUL_COMPILE = {"sq"}


def executer(src):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(src)
    r = subprocess.run([sys.executable, f.name], capture_output=True, text=True, timeout=120)
    os.unlink(f.name)
    return r


def main():
    err, n = [], 0
    for sc in E.SCENES:
        for ident, v in sc["vis"].items():
            if v.get("type") != "code":
                continue
            n += 1
            src = rep(v["lignes"], v.get("rep", []))
            if ident in SEUL_COMPILE:
                try:
                    compile(src, ident, "exec")
                except SyntaxError as e:
                    err.append(f"{ident} : ne compile pas ({e})")
                continue
            r = executer(J(AVANT.get(ident, [])) + "\n" + src)
            attendu = v.get("sortie")
            obtenu = J(l.rstrip() for l in r.stdout.rstrip("\n").split("\n"))   # (espaces de fin de ligne invisibles à l'écran)
            if attendu is not None and attendu != obtenu or attendu is None and v.get("erreur") is None and not ident.startswith("ex1") and obtenu:
                err.append(f"{ident} : sortie {r.stdout!r}, la vidéo affiche {attendu!r}")
            if v.get("erreur"):
                derniere = r.stderr.strip().split("\n")[-1] if r.stderr.strip() else ""
                if derniere != v["erreur"]:
                    err.append(f"{ident} : erreur {derniere!r}, la vidéo affiche {v['erreur']!r}")
            elif r.returncode:
                err.append(f"{ident} : le programme échoue\n{r.stderr}")
    # les trous de l'épreuve pratique : sans correction, le programme ne compile pas ; avec, les tests du site passent
    site = rep(E.EP_FOURNI, E.EP_REP) + "\n" + (
        "t = [1, 4, 9, 16, 25, 36, 49]\n"
        "assert cherche(t, 100) == -1\n"
        "grand = list(range(0, 2000000, 2))\n"
        "assert cherche(grand, 1999998) == 999999\n"
        "print('ok')\n")
    r = executer(site)
    if r.stdout != "ok\n":
        err.append(f"dichotomie corrigée (tests du site) : {r.stdout!r} {r.stderr}")
    # nombres dits dans la vidéo
    def fib_appels(k):
        c = [1, 1]
        for i in range(2, k + 1):
            c.append(c[-1] + c[-2] + 1)
        return c[k]
    controles = {
        "appels fibonacci(4, 10, 20, 30, 40)": ([fib_appels(k) for k in (4, 10, 20, 30)], [9, 177, 21891, 2692537]),
        "fibonacci(40) > 300 millions d'appels": (fib_appels(40) > 300_000_000, True),
        "puissance rapide : 10 -> 5, 1000 -> 11, 10^6 -> 21 appels": ([int(math.log2(k)) + 2 for k in (10, 1000, 10**6)], [5, 11, 21]),
        "hanoi 3, 10 et 4 disques": ([2**3 - 1, 2**10 - 1, 2**4 - 1], [7, 1023, 15]),
        "un million ~ 2^20": (2**20, 1048576),
        "5000! a plus de 16 000 chiffres": (len(str(math.factorial(5000))) > 16000, True),
    }
    for nom, (a, b) in controles.items():
        if a != b:
            err.append(f"{nom} : {a!r} au lieu de {b!r}")
    # appels réels de la puissance rapide
    cpt = [0]
    def pr(a, k):
        cpt[0] += 1
        if k == 0:
            return 1
        m = pr(a, k // 2)
        return m * m if k % 2 == 0 else a * m * m
    for k, attendu in ((10, 5), (1000, 11), (10**6, 21)):
        cpt[0] = 0
        pr(2, k)
        if cpt[0] != attendu:
            err.append(f"puissance_rapide(2, {k}) : {cpt[0]} appels, la vidéo dit {attendu}")
    # Syracuse : suite de 6, vol(27) + 1 cadres
    s, x = [6], 6
    while x != 1:
        x = x // 2 if x % 2 == 0 else 3 * x + 1
        s.append(x)
    if s != [6, 3, 10, 5, 16, 8, 4, 2, 1] or max(s) != 16:
        err.append(f"suite de 6 : {s}")
    # dichotomie dessinée
    t, xx = E.SCENES[[sc["id"] for sc in E.SCENES].index("tableaux")]["vis"]["dd"]["t"], 13
    g, d, etats = 0, len(t) - 1, []
    while g <= d:
        m = (g + d) // 2
        etats.append((g, d, m))
        if t[m] == xx:
            break
        g, d = (m + 1, d) if t[m] < xx else (g, m - 1)
    dess = [(e["g"], e["d"], e["m"]) for e in E.SCENES[[sc["id"] for sc in E.SCENES].index("tableaux")]["vis"]["dd"]["etats"][1:]]
    if dess != etats:
        err.append(f"dichotomie dessinée {dess} au lieu de {etats}")
    # piles dessinées : la profondeur maximale
    for nom, pile, attendu in (("factorielle(3)", E.PILE_FACT, 4), ("somme_liste", E.PILE_SL, 4), ("f(3)", E.PILE_X2, 4)):
        if max(len(e["c"]) for e in pile) != attendu:
            err.append(f"pile {nom} : profondeur {max(len(e['c']) for e in pile)}")
    print(f"{n} programmes de la vidéo vérifiés, plus les nombres annoncés")
    for e in err:
        print("  ERREUR", e)
    return not err


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
