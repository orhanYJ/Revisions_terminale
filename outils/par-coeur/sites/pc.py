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

# couleurs (variables CSS du site), polices, place du bouton, identité (skins/<skin>/), réglages synchronisés
CONFIG = {
    "couleurs": {
        "fond": "var(--surface, #FFFFFF)", "fond2": "var(--bg, #FBF8F4)",
        "encre": "var(--ink, #24170C)", "encre2": "var(--ink-2, #5C4A39)", "trait": "var(--ink, #24170C)",
        "acc": "var(--orange, #E45C10)", "acc-fonce": "var(--orange-deep, #A33E00)", "sur-acc": "var(--surface, #FFFFFF)",
        "vert": "var(--ok, #2E7D32)", "rouge": "var(--ko, #B3261E)",
    },
    "polices": {"texte": 'var(--f-sans, system-ui, sans-serif)', "titre": 'var(--f-cond, var(--f-sans, system-ui, sans-serif))'},
    "bouton": {"avant": "#btnCherche", "classe": "btn-theme btn-cherche", "libelle": "Par cœur"},
    # le bouton en plus ne doit pas faire déborder l'en-tête sur un téléphone de 360 px
    "css_hote": "@media (max-width:400px){header{gap:6px}header .pq-ouvrir{padding-left:7px;padding-right:7px}header #btnTheme{padding-left:9px;padding-right:9px}}@media (max-width:340px){header{gap:4px;padding-left:10px;padding-right:10px}}",
    "skin": "pc",
    # réglages d'affichage synchronisés avec le compte : clés de localStorage et fonction qui les applique
    "reglages": {"cles": ["pc-identite", "pc-mode"], "js": """function (chg) {
  var d = document.documentElement;
  if (chg["pc-mode"] === "clair" || chg["pc-mode"] === "sombre") d.setAttribute("data-theme", chg["pc-mode"]);
  if ("pc-identite" in chg) {
    var l = document.getElementById("css-lumiere");
    if (chg["pc-identite"] === "lumiere") {
      d.setAttribute("data-identite", "lumiere");
      if (!l) { l = document.createElement("link"); l.rel = "stylesheet"; l.href = "lumiere.css?v=1"; l.id = "css-lumiere"; document.head.appendChild(l); }
    } else { d.removeAttribute("data-identite"); if (l) l.remove(); }
  }
}"""},
}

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
