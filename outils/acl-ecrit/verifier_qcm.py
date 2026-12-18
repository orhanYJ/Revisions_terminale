"""Contrôle de forme des QCM d'œuvre (CLAUDE.md §2, « QCM ») : 4 propositions distinctes, bonne réponse au plus
1,2 fois la longueur moyenne des fausses, chiffre ou parenthèse dans toutes les propositions ou dans aucune,
identifiants uniques, pas de tiret cadratin d'incise. Usage : python3 outils/acl-ecrit/verifier_qcm.py"""
import importlib.util, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))


def charger(nom):
    spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.Q


def verifier(Q, nom):
    err = []
    ids = set()
    for e in Q:
        assert len(e) == 7, e[0]
        i, qen, qfr, en, fr, xen, xfr = e
        if i in ids:
            err.append("%s : identifiant en double" % i)
        ids.add(i)
        for lang, props in (("en", en), ("fr", fr)):
            if len(props) != 4 or len(set(props)) != 4:
                err.append("%s %s : il faut 4 propositions distinctes" % (i, lang))
                continue
            moy = sum(len(p) for p in props[1:]) / 3
            if len(props[0]) > 1.2 * moy:
                err.append("%s %s : bonne réponse trop longue (%d > 1,2 × %.1f)" % (i, lang, len(props[0]), moy))
            for motif, quoi in ((r"\d", "chiffre"), (r"[()]", "parenthèse")):
                n = sum(1 for p in props if re.search(motif, p))
                if n not in (0, 4):
                    err.append("%s %s : %s dans %d proposition(s) sur 4" % (i, lang, quoi, n))
        for t in (qen, qfr, xen, xfr) + tuple(en) + tuple(fr):
            if " — " in t:
                err.append("%s : tiret cadratin d'incise" % i)
    print("%s : %d questions, %s" % (nom, len(Q), "ok" if not err else "%d erreur(s)" % len(err)))
    for x in err:
        print("  " + x)
    return not err


if __name__ == "__main__":
    ok = all([verifier(charger("qcm_lughnasa"), "Lughnasa"), verifier(charger("qcm_bricklane"), "Brick Lane")])
    sys.exit(0 if ok else 1)
