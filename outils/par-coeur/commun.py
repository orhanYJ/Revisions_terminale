"""Outils partagés par les extracteurs de cartes « Par cœur » (outils/par-coeur/sites/*.py)."""
import re

TAILLE = 6   # cartes au plus par paquet (une « leçon » de l'appli)
MINI = 3     # un groupe plus petit est fusionné avec son voisin


def html_de(el):
    """HTML intérieur d'un élément BeautifulSoup."""
    return "".join(str(c) for c in el.contents).strip()


def texte_de(el):
    return re.sub(r"\s+", " ", el.get_text(" ")).strip()


def decouper(cartes, titre):
    """Paquets de TAILLE cartes au plus, de tailles voisines."""
    if not cartes:
        return []
    n = 1 if len(cartes) <= TAILLE + 1 else -(-len(cartes) // TAILLE)
    out, i = [], 0
    for j in range(n):
        t = len(cartes) // n + (1 if j < len(cartes) % n else 0)
        out.append({"titre": titre + (" (%d/%d)" % (j + 1, n) if n > 1 else ""), "cartes": cartes[i:i + t]})
        i += t
    return out


def paquets(groupes):
    """groupes = [(titre, [cartes])] dans l'ordre du site.
    Fusionne les petits groupes voisins (moins de MINI cartes) tant que le paquet
    ne dépasse pas TAILLE + 1, puis découpe les grands."""
    fus = []
    for titre, cartes in groupes:
        if not cartes:
            continue
        if fus and (len(fus[-1][1]) < MINI or len(cartes) < MINI) and len(fus[-1][1]) + len(cartes) <= TAILLE + 1:
            fus[-1] = (fus[-1][0] + " · " + titre, fus[-1][1] + cartes)
        else:
            fus.append((titre, list(cartes)))
    out = []
    for titre, cartes in fus:
        out += decouper(cartes, titre)
    return out
