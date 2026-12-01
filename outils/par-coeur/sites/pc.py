"""Cartes « Par cœur » de la physique-chimie, tirées de pc/index.html.

Deux sortes de cartes par chapitre ouvert :
- une carte par relation des onglets « Toutes les formules » (article.fx) :
  le nom de la relation -> la relation écrite comme au tableau ;
  hors programme et données de l'énoncé exclues ;
- une carte par unité (liste .fx-g) : la première grandeur qui la porte -> son unité,
  dans le premier chapitre où elle apparaît (unités qui dépendent du contexte exclues).
Les paquets suivent les groupes de l'onglet (h3.fx-gr).
"""
import re
from bs4 import BeautifulSoup
from commun import html_de, texte_de, paquets

NOM = "Physique-chimie"
SOURCE = "pc/index.html"
EXCLUS = {"fx-st-hp", "fx-st-donnee"}


def extraire(html):
    soup = BeautifulSoup(html, "html.parser")
    css = soup.find("style", id="formules-css").string
    css = re.sub(r"@font-face\{[^}]*\}\s*", "", css)   # les polices déclarées par la page servent aussi dans l'appli
    base = re.findall(r"(?m)^\s*(\.frac[^{]*\{[^}]*\})", html)   # fractions : règles générales de la page
    css = "\n".join(base) + "\n" + css
    unites, vues = [], set()
    for page in soup.select("div.page[id^=page-ch]"):
        cid = page["id"][5:]
        h1 = page.find("h1")
        bloc = page.find(id=("s-formules" if cid == "ch1" else "c" + cid[2:] + "-formules"))
        if not h1 or not bloc:
            continue
        titre = texte_de(h1)
        groupes, un = [], []
        for gr in bloc.select("h3.fx-gr"):
            grille = gr.find_next_sibling("div", class_="fx-grille")
            fx = []
            for art in grille.select("article.fx"):
                st = art.select_one(".fx-st")
                if st and EXCLUS & set(st.get("class", [])):
                    continue
                nom = texte_de(art.select_one(".fx-nom"))
                statut = texte_de(st) if st else ""
                extra = "".join(str(art.select_one(s)) for s in (".fx-d", ".fx-g", ".fx-v", ".fx-p") if art.select_one(s))
                fx.append({
                    "k": cid + "|f|" + nom,
                    "t": "Formule" + (" · " + statut if statut else ""),
                    "q": nom,
                    "qq": "Quelle est la relation ?",
                    "r": '<div class="fx-eq">' + html_de(art.select_one(".fx-eq")) + "</div>",
                    "x": '<div class="fx pq-fx">' + extra + "</div>",
                    "g": "formule",
                })
                for li in art.select(".fx-g li"):
                    u, n, s = li.select_one(".fx-u"), li.select_one(".fx-n"), li.select_one(".fx-s")
                    if not (u and n and s):
                        continue
                    ut = texte_de(u)
                    if ut in ("—", "-") or re.search(r"sans unité|même unité|unité de|\bou\b|convertir", ut, re.I):
                        continue   # unités qui dépendent du contexte
                    cle = re.sub(r"\s*\(.*\)", "", ut)   # une carte par unité : la première grandeur qui la porte
                    if cle in vues:
                        continue
                    vues.add(cle)
                    nh = html_de(n)
                    if cle in texte_de(n) and ", " in nh:
                        nh = nh.split(", ")[0]   # « masse de l'électron, 9,11 × 10⁻³¹ kg » : la valeur donnerait l'unité
                    un.append({
                        "k": cid + "|u|" + cle,
                        "t": "Unité",
                        "q": nh + ' <span class="fx-s">' + html_de(s) + "</span>",
                        "qq": "Quelle est son unité ?",
                        "r": '<span class="fx-u">' + html_de(u) + "</span>",
                        "x": '<p class="pq-ctx">Dans : ' + nom + "</p>",
                        "g": "unite",
                    })
            groupes.append((texte_de(gr), fx))
        groupes.append(("Les unités", un))
        unites.append({
            "id": cid,
            "titre": titre,
            "court": re.sub(r"^Chapitre \d+ — ", "", titre),
            "ancre": "#" + bloc["id"] + " .fx-intro",
            "lien": "Apprendre ces formules par cœur",
            "paquets": paquets(groupes),
        })
    return {"nom": NOM, "css": css, "unites": unites}
