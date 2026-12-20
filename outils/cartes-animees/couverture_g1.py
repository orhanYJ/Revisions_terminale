"""Contrôle de couverture de la carte animée G1 (le voyage du porte-conteneurs).

Pour chacune des 61 idées du thème (CHAPTERS.G1 de dnl/index.html) : la scène où elle est le titre, puis chacun
de ses exemples (exemple principal et lignes « Also » / « Aussi ») avec la scène qui le cite. Un exemple n'est
compté que si son texte se lit réellement dans la légende de la scène, en anglais et en français.

    python3 couverture_g1.py          # tableau, puis bilan
    python3 couverture_g1.py --court  # bilan seul

Échoue (code 1) si une idée manque, si une idée sert de titre à deux scènes ou si un exemple annoncé ne se
lit pas dans sa scène.
"""
import re
import sys

import scenes_g1 as sc


# exemples laissés de côté exprès, avec la raison
ECARTES = {
    ("I.12", 1): "même fait que l'exemple principal de I.15 (Deepwater Horizon), cité dans la scène du golfe du Mexique",
}


def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"^(Also|Aussi) ?: ?", "", t)).strip().lower()


def main():
    court = "--court" in sys.argv
    S = sc.scenes(couverture=True)
    erreurs = []
    titre_de, ex_de = {}, {}
    for n, s in enumerate(S, 1):
        for iid in s["_idees"]:
            titre_de.setdefault(iid, []).append(n)
        for tg in s["_ex"]:
            iid, q = tg.split(":")
            k = 0 if q == "m" else 1 + int(q[1:])
            for lg in ("fr", "en"):
                e = norm(sc.exemples(iid, lg)[k])
                if e not in norm(s["texte"][lg]):
                    erreurs.append(f"scène {n} : l'exemple {tg} ({lg}) ne se lit pas dans la légende")
            ex_de.setdefault((iid, k), []).append(n)

    total = couverts = 0
    absents = []
    lignes = []
    for iid in sc.IDEES:
        sc_t = titre_de.get(iid, [])
        if not sc_t:
            erreurs.append(f"idée {iid} absente")
        elif len(sc_t) > 1:
            erreurs.append(f"idée {iid} titre de plusieurs scènes : {sc_t}")
        exs = sc.exemples(iid, "fr")
        for k, e in enumerate(exs):
            total += 1
            o = ex_de.get((iid, k))
            if o:
                couverts += 1
            else:
                absents.append((iid, k, e))
            if not court:
                nom = "principal" if k == 0 else f"aussi {k}"
                lignes.append(f"  {iid:6} {nom:9} scène {','.join(map(str, o)) if o else '—':6} {e[:90]}")
        if not court:
            print(f"{iid:6} idée → scène {','.join(map(str, sc_t)) or '—'} : {sc.titre_idee(iid)['fr'][:80]}")
            print("\n".join(lignes))
            lignes = []

    print()
    print(f"{len(S)} scènes ; idées couvertes : {sum(1 for i in sc.IDEES if i in titre_de)}/{len(sc.IDEES)} ; "
          f"exemples cités : {couverts}/{total} ({100 * couverts / total:.0f} %)")
    for iid, k, e in absents:
        raison = ECARTES.get((iid, k))
        print(f"  non cité : {iid} {'principal' if k == 0 else 'aussi ' + str(k)} : {e}" + (f" ({raison})" if raison else ""))
        if not raison:
            erreurs.append(f"exemple {iid} {k} non cité sans raison")
    for e in erreurs:
        print("ERREUR", e)
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
