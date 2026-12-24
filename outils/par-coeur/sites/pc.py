"""Cartes « Par cœur » de la physique-chimie, tirées de pc/index.html.

Trois sortes de cartes par chapitre ouvert :
- une carte par définition du cours (encadrés de définition des fiches, rappels, fiche mémo) :
  le terme -> sa définition, posée aussi à l'envers ; rangées en tête du chapitre.
  Les définitions sont choisies à la main (DEFS, plus bas) mais leur texte est contrôlé contre
  la page à chaque construction : une définition que le site ne dit plus fait échouer build.py ;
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
    # le bouton en plus ne doit pas faire déborder l'en-tête sur un téléphone de 320 à 400 px
    "css_hote": "@media (max-width:400px){header{gap:6px}header .pq-ouvrir{padding-left:7px;padding-right:7px}header #btnTheme{padding-left:9px;padding-right:9px}}@media (max-width:359px){header{gap:3px;padding-left:10px;padding-right:10px}header .brand{gap:6px}header #btnTheme{padding-left:6px;padding-right:6px;letter-spacing:0}}"
    # liens des chapitres dans l'identité du site (filet fin, ombre douce, icône en atome), pas en « autocollant »
    ".pq-lien{border:1.5px solid var(--line);border-radius:18px;background:var(--surface);color:var(--ink);box-shadow:var(--shadow);font-family:var(--f-sans);transition:border-color .2s}"
    ".pq-lien:hover{border-color:var(--orange)}.pq-lien:active{transform:scale(.99);box-shadow:var(--shadow)}"
    ".pq-lien .pq-i{border-radius:50%;color:#fff;background:radial-gradient(circle at 34% 30%,color-mix(in srgb,var(--orange) 50%,#fff),var(--orange) 55%,color-mix(in srgb,var(--orange) 72%,#000));box-shadow:0 3px 9px -2px color-mix(in srgb,var(--orange) 60%,transparent)}"
    "html[data-theme=sombre] .pq-lien .pq-i{color:#1B1A1E}.pq-lien small{color:var(--ink-2);opacity:1}",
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


# ---------------------------------------------------------------------------
# Définitions du cours, chapitre par chapitre, dans l'ordre du site.
# (chapitre, terme, définition, options)
# - la définition est recopiée du site : « … » remplace un passage omis (souvent le terme lui-même,
#   pour que la carte puisse être posée à l'envers), {…} encadre quelques mots de liaison ajoutés
#   (affichés sans les accolades, ignorés au contrôle) ; tout le reste doit se lire dans la page ;
# - options : rc = version courte pour l'exercice « relier » ; box = montrer l'encadré du site
#   dans le détail ; rappel = notion de Seconde ou de Première.
# Changer un terme change la clé de la carte (progression remise à zéro) : ne le faire qu'exprès.
# ---------------------------------------------------------------------------
DEFS = [
    # Chapitre 1 — Transformations acides-bases
    ("ch1", "Électronégativité", "Mesure la capacité d'un atome à attirer vers lui les électrons d'une liaison.",
     {"rappel": 1, "rc": "Capacité d'un atome à attirer les électrons d'une liaison"}),
    ("ch1", "Acide (au sens de Brønsted)", "Espèce chimique capable de <strong>céder</strong> un ou plusieurs ions hydrogène H<sup>+</sup>.",
     {"rc": "Cède un ou plusieurs ions H⁺"}),
    ("ch1", "Base (au sens de Brønsted)", "Espèce chimique capable de <strong>capter</strong> un ou plusieurs ions hydrogène H<sup>+</sup>.",
     {"rc": "Capte un ou plusieurs ions H⁺"}),
    ("ch1", "Espèce amphotère", "{Elle} possède à la fois un caractère acide et un caractère basique : elle peut céder ou capter un ion hydrogène, selon ce qu'elle rencontre.",
     {"rc": "À la fois acide et basique : cède ou capte un H⁺"}),
    ("ch1", "Couple acide-base", "Deux espèces forment un …, noté AH/A<sup>−</sup>, si l'on peut passer de l'une à l'autre par l'échange d'un seul ion hydrogène.",
     {"rc": "Deux espèces qui passent de l'une à l'autre par l'échange d'un seul H⁺", "box": 1}),
    ("ch1", "Réaction acide-base", "{C'est} un transfert d'ion hydrogène de l'acide d'un couple vers la base d'un autre couple.",
     {"rc": "Transfert d'un H⁺ de l'acide d'un couple vers la base d'un autre"}),
    ("ch1", "Polyacide", "{Espèce qui} peut céder plusieurs protons. On dit diacide pour deux, triacide pour trois.",
     {"rc": "Peut céder plusieurs protons"}),
    ("ch1", "Polybase", "{Espèce qui} peut en capter plusieurs {(des protons)}.",
     {"rc": "Peut capter plusieurs protons"}),
    # Chapitre 2 — Méthodes physiques d'analyse
    ("ch2", "Méthode physique d'analyse", "{Elle} mesure une grandeur physique de la solution (couleur, conductivité, absorption d'un rayonnement) <strong>sans faire réagir</strong> l'échantillon, qui ressort intact.",
     {"rc": "Mesure une grandeur sans faire réagir l'échantillon"}),
    ("ch2", "Méthode chimique d'analyse", "{Elle} fait réagir l'espèce étudiée avec un réactif.",
     {"rc": "Fait réagir l'espèce étudiée avec un réactif"}),
    ("ch2", "Spectre UV-visible", "La courbe A = f(λ) : on balaie les longueurs d'onde et on relève l'absorbance pour chacune.", {}),
    ("ch2", "Conductance G", "Ce que l'appareil mesure : G = I/U = 1/R, en <strong>siemens (S)</strong>. Mais elle dépend de la géométrie de la sonde.",
     {"rc": "Ce que l'appareil mesure (en S) ; dépend de la sonde"}),
    ("ch2", "Conductivité σ", "{Elle} caractérise la solution elle-même, en S·m<sup>−1</sup>, et ne dépend plus de la sonde.",
     {"rc": "Caractérise la solution elle-même (S·m⁻¹)"}),
    ("ch2", "Conductivité molaire ionique λ", "{Elle} mesure la <strong>capacité d'un ion à conduire le courant</strong>. Elle est tabulée et propre à chaque ion.",
     {"rc": "Capacité d'un ion à conduire le courant"}),
    ("ch2", "Dosage par étalonnage", "On prépare plusieurs solutions étalons de concentrations connues, on mesure sur chacune la même grandeur physique, et on trace la courbe d'étalonnage.",
     {"rc": "Solutions étalons → courbe d'étalonnage → concentration inconnue", "box": 1}),
    ("ch2", "Vibration d'élongation (IR)", "Une liaison peut s'allonger et se raccourcir.",
     {"rc": "La liaison s'allonge et se raccourcit"}),
    ("ch2", "Vibration de déformation (IR)", "{Une liaison peut} changer d'angle avec sa voisine.",
     {"rc": "La liaison change d'angle avec sa voisine"}),
    # Chapitre 3 — Méthodes chimiques d'analyse
    ("ch3", "Titrage", "Dosage par une réaction chimique, donc destructif.", {}),
    ("ch3", "Réactif titré", "L'espèce dont on cherche la quantité. Il est placé dans le bécher, avec un volume connu prélevé à la pipette jaugée.",
     {"rc": "L'espèce dont on cherche la quantité (dans le bécher)"}),
    ("ch3", "Réactif titrant", "L'espèce de concentration connue placée dans la burette, qu'on verse progressivement.",
     {"rc": "L'espèce de concentration connue (dans la burette)"}),
    ("ch3", "Équivalence", "L'état du système pour lequel les réactifs ont été introduits dans les <strong>proportions stœchiométriques</strong> de la réaction support.",
     {"rc": "Réactifs introduits dans les proportions stœchiométriques", "box": 1}),
    ("ch3", "Ions spectateurs", "{Ils} ne réagissent pas, mais ils restent dans le bécher.",
     {"rc": "Ne réagissent pas, mais restent dans le bécher", "box": 1}),
    ("ch3", "Titre massique t", "La fraction de la masse de solution due au soluté : t = m<sub>soluté</sub> / m<sub>solution</sub>.",
     {"rc": "Fraction de la masse de solution due au soluté"}),
    ("ch3", "Densité d d'un liquide", "{Elle} compare sa masse volumique à celle de l'eau : d = ρ / ρ<sub>eau</sub>. Elle n'a pas d'unité.",
     {"rc": "Compare sa masse volumique à celle de l'eau"}),
    ("ch3", "Indicateur coloré acido-basique", "Un couple dont l'acide et la base n'ont pas la même couleur. Sa teinte change sur un petit intervalle de pH : sa zone de virage.",
     {"rc": "Couple dont l'acide et la base n'ont pas la même couleur"}),
    # Chapitre 4 — La lumière, un flux de photons
    ("ch4", "Dualité onde-particule", "{La lumière} produit des interférences et de la diffraction : ce sont des comportements d'onde. Mais quand elle échange de l'énergie avec la matière, elle le fait par paquets indivisibles : c'est un comportement de particule.",
     {"rc": "Onde (interférences, diffraction) et particule (échanges d'énergie)"}),
    ("ch4", "Photon", "Particule élémentaire associée à une onde électromagnétique de fréquence ν.",
     {"box": 1}),
    ("ch4", "Effet photoélectrique", "L'émission d'électrons par un matériau, le plus souvent un métal, sous l'effet d'un rayonnement électromagnétique.",
     {"rc": "Émission d'électrons par un matériau éclairé"}),
    ("ch4", "Travail d'extraction Φ (ou W<sub>0</sub>)", "Énergie <strong>minimale</strong> qu'il faut fournir à un électron pour l'arracher à la surface d'un métal.",
     {"rc": "Énergie minimale pour arracher un électron au métal", "box": 1}),
    ("ch4", "Fréquence seuil ν<sub>0</sub>", "{Fréquence} propre au métal : en dessous, aucun électron n'est émis, même avec un éclairage très intense et prolongé.",
     {"rc": "En dessous, aucun électron n'est émis"}),
    ("ch4", "Fluorescence", "{L'espèce} absorbe un UV, réémet un photon de plus grande λ.",
     {"rc": "Absorbe un UV, réémet un photon de plus grande λ"}),
    # Chapitre 5 — La lunette astronomique
    ("ch5", "Foyer image F′ d'une lentille convergente", "Le point de l'axe où convergent les rayons qui arrivent parallèles à l'axe.",
     {"rappel": 1, "rc": "Point où convergent les rayons arrivés parallèles à l'axe"}),
    ("ch5", "Foyer objet F d'une lentille convergente", "Le symétrique de F′ par rapport à O : un rayon qui passe par F ressort parallèle à l'axe.",
     {"rappel": 1, "rc": "Symétrique de F′ par rapport à O"}),
    ("ch5", "Pouvoir séparateur de l'œil", "L'œil ne distingue deux points que s'ils sont vus sous un angle supérieur à environ 3 × 10<sup>−4</sup> rad (environ 1 minute d'angle).",
     {"rappel": 1, "rc": "Angle minimal ≈ 3 × 10⁻⁴ rad pour distinguer deux points"}),
    ("ch5", "Objet à l'infini", "{Un objet est dit à l'infini} quand sa distance est très grande devant la distance focale de la lentille. Les rayons issus d'un même point de l'objet arrivent alors parallèles entre eux.",
     {"rc": "Distance très grande devant la focale : rayons parallèles"}),
    ("ch5", "Objectif L<sub>1</sub> de la lunette", "Côté objet, grande focale.", {}),
    ("ch5", "Oculaire L<sub>2</sub> de la lunette", "Côté œil, petite focale.", {}),
    ("ch5", "Image intermédiaire A<sub>1</sub>B<sub>1</sub>", "L'objectif donne l'… (réelle, renversée, plan focal image de L<sub>1</sub>) ; elle sert d'objet à l'oculaire.",
     {"rc": "Donnée par l'objectif, elle sert d'objet à l'oculaire"}),
    ("ch5", "Système afocal", "{Un système optique qui} donne d'un objet à l'infini une image à l'infini : des rayons parallèles à l'entrée ressortent parallèles.",
     {"rc": "Objet à l'infini → image à l'infini", "box": 1}),
    # Chapitre 6 — Interférences et diffraction
    ("ch6", "Onde progressive", "La propagation d'une perturbation, de proche en proche, sans transport de matière mais avec transport d'énergie.",
     {"rappel": 1, "rc": "Propagation d'une perturbation, sans transport de matière"}),
    ("ch6", "Célérité v d'une onde", "La vitesse de propagation de la perturbation (m·s<sup>−1</sup>). Elle dépend du milieu, pas de l'amplitude.",
     {"rappel": 1, "rc": "Vitesse de propagation de la perturbation"}),
    ("ch6", "Lumière monochromatique", "{Elle} ne contient qu'une seule radiation.",
     {"rappel": 1}),
    ("ch6", "Lumière blanche", "{Elle est} polychromatique : elle contient toutes les radiations visibles.",
     {"rappel": 1}),
    ("ch6", "Signaux synchrones", "{Ils} ont la même fréquence.", {"rappel": 1}),
    ("ch6", "Signaux en phase", "{Ils} atteignent leurs maxima aux mêmes instants.", {"rappel": 1}),
    ("ch6", "Diffraction", "La modification de la direction de propagation d'une onde qui rencontre une <strong>ouverture</strong> ou un <strong>obstacle</strong> : l'onde s'étale au-delà de ce que prévoit une propagation en ligne droite.",
     {"rc": "Une onde qui rencontre une ouverture ou un obstacle s'étale", "box": 1}),
    ("ch6", "Angle caractéristique de diffraction θ", "L'écart angulaire entre la direction de propagation de l'onde incidente (le milieu de la tache centrale) et la direction de la première extinction.",
     {"rc": "Écart angulaire entre le milieu de la tache centrale et la première extinction", "box": 1}),
    ("ch6", "Interférences", "Le phénomène qui se produit quand deux ondes de même nature se superposent : en certains points, elles se renforcent (… constructives) ; en d'autres, elles s'affaiblissent, voire s'annulent (… destructives).",
     {"rc": "Deux ondes qui se superposent se renforcent ou s'affaiblissent"}),
    ("ch6", "Sources cohérentes", "{Deux sources qui} émettent des ondes de <strong>même fréquence</strong> (elles sont synchrones) et présentent un <strong>déphasage constant</strong> au cours du temps.",
     {"rc": "Même fréquence et déphasage constant"}),
    ("ch6", "Différence de marche δ", "{Au point M : }δ = d<sub>2</sub> − d<sub>1</sub>. Pour la lumière, on parle de différence de chemin optique.",
     {"rc": "δ = d₂ − d₁"}),
    ("ch6", "Interfrange i", "{La distance qui sépare} deux franges brillantes voisines{ : }i = λ D / a.",
     {"rc": "Distance entre deux franges brillantes voisines"}),
    # Chapitre 7 — Propagation des ondes et effet Doppler
    ("ch7", "Puissance", "L'énergie transférée par unité de temps.", {"rappel": 1}),
    ("ch7", "Hauteur d'un son", "{Elle est} liée à sa fréquence : un son aigu a une fréquence élevée, un son grave une fréquence basse.",
     {"rappel": 1, "rc": "Liée à la fréquence : aigu = fréquence élevée"}),
    ("ch7", "Intensité sonore I", "La puissance transportée par l'onde sonore <strong>par unité de surface</strong> de réception, cette surface étant perpendiculaire à la direction de propagation.",
     {"rc": "Puissance transportée par unité de surface de réception"}),
    ("ch7", "Atténuation géométrique (dilution sphérique)", "L'intensité décroît comme 1/d<sup>2</sup> : quand la distance double, la surface est multipliée par 4 et l'intensité est divisée par 4. Cette diminution, qui ne vient d'aucune perte d'énergie, …",
     {"rc": "I décroît comme 1/d², sans perte d'énergie"}),
    ("ch7", "Atténuation par absorption", "Le milieu traversé capte une partie de l'énergie.",
     {"rc": "Le milieu traversé capte une partie de l'énergie"}),
    ("ch7", "Effet Doppler", "La différence entre la fréquence <strong>reçue</strong> par un observateur et la fréquence <strong>émise</strong> par une source, quand la source et l'observateur sont en mouvement l'un par rapport à l'autre.",
     {"rc": "f reçue ≠ f émise quand source et observateur bougent l'un par rapport à l'autre", "box": 1}),
]


def _plat(t):
    """Texte comparable : minuscules, sans espaces (les espaces fines et les exposants varient)."""
    return re.sub(r"\s+", "", t).lower().replace("’", "'")


def _segments(r):
    """Passages recopiés du site : sans les ajouts {…}, coupés aux « … »."""
    t = BeautifulSoup(re.sub(r"\{[^}]*\}", "…", r), "html.parser").get_text("")
    return [s.strip(" .;:,") for s in t.split("…") if len(s.strip(" .;:,")) > 2]


def _afficher(r):
    r = re.sub(r"\{([^}]*)\}", r"\1", r).strip()
    return r[0].upper() + r[1:] if r and r[0].islower() else r


def _ou(page, seg):
    """Le plus petit élément de la page (hors exercices) qui contient le passage, et où il se trouve."""
    cible = _plat(seg)
    meilleur = None
    for el in page.find_all(["p", "li", "div", "td"]):
        sec = el.find_parent("section")
        if not sec or re.search(r"(exos|qcm|video|formules|tp)$", sec.get("id", "")):
            continue
        if cible in _plat(el.get_text("")):
            meilleur = el   # find_all va du haut vers le bas : le dernier trouvé est le plus profond
    return meilleur


def _lieu(el):
    sec = el.find_parent("section")
    sid = sec.get("id", "")
    if sid.endswith("fiche"):
        h = el.find_previous("h3")
        return "Fiche mémo" + (" · " + texte_de(h) if h else "")
    det = el.find_parent("details", class_="rap")
    titre = ""
    if det and det.summary:
        s = BeautifulSoup(str(det.summary), "html.parser")
        for x in s.select(".lvl, svg"):
            x.decompose()
        titre = re.sub(r"\s*\b(1ère|2nde|Tle)$", "", texte_de(s))
    if sid.endswith("rappels"):
        return "Rappel" + (" · " + titre if titre else "")
    return ("Fiche " + titre if re.match(r"\d", titre) else titre) or "Cours"


def definitions(page, cid):
    """Cartes « terme → définition » du chapitre, contrôlées contre la page."""
    texte = _plat(page.get_text(""))
    cartes = []
    for ch, terme, r, opt in DEFS:
        if ch != cid:
            continue
        segs = _segments(r)
        assert segs, "définition vide : " + terme
        for s in segs:
            assert _plat(s) in texte, "pc, %s, « %s » : le site ne dit pas « %s »" % (cid, BeautifulSoup(terme, "html.parser").get_text(""), s)
        el = _ou(page, max(segs, key=len))
        x = '<p class="pq-ctx">' + _lieu(el) + "</p>"
        if opt.get("box"):
            box = el if "def" in (el.get("class") or []) else el.find_parent(class_="def")
            if box:
                b = BeautifulSoup(str(box), "html.parser").div
                for t in b.select(".t"):
                    t.decompose()
                x += '<div class="pq-encadre">' + html_de(b) + "</div>"
        nom = BeautifulSoup(terme, "html.parser").get_text("")
        k = {
            "k": cid + "|d|" + nom,
            "t": "Définition" + (" · rappel" if opt.get("rappel") else ""),
            "q": terme,
            "qq": "Quelle est la définition ?",
            "r": '<p class="pq-def">' + _afficher(r) + "</p>",
            "x": x,
            "g": "definition",
            "inv": True,
            "qqi": "Quel est le terme défini ?",
        }
        if opt.get("rc"):
            k["rc"] = opt["rc"]
        cartes.append(k)
    return cartes



def extraire(html):
    soup = BeautifulSoup(html, "html.parser")
    css = soup.find("style", id="formules-css").string
    css = re.sub(r"@font-face\{[^}]*\}\s*", "", css)   # les polices déclarées par la page servent aussi dans l'appli
    base = re.findall(r"(?m)^\s*(\.frac[^{]*\{[^}]*\})", html)   # fractions : règles générales de la page
    css = "\n".join(base) + "\n" + css
    unites, vues, liens = [], set(), []
    # symbole de chaque chapitre (l'atome de l'accueil du site) : il marque l'unité dans l'appli
    for a in soup.select("a.chap-link[onclick]"):
        m, sym = re.search(r"go\('(ch\d+)'\)", a["onclick"]), a.select_one(".sym")
        no = a.select_one(".no")
        if m and sym:
            css += '\n#u-%s .u-tete::before{content:"%s"}#u-%s .u-tete::after{content:"%s"}' % (
                m.group(1), texte_de(sym), m.group(1), texte_de(no) if no else "")
    for page in soup.select("div.page[id^=page-ch]"):
        if "reserve-seul" in (page.get("class") or []):
            continue   # chapitre encore réservé : pas de cartes avant sa publication
        cid = page["id"][5:]
        h1 = page.find("h1")
        bloc = page.find(id=("s-formules" if cid == "ch1" else "c" + cid[2:] + "-formules"))
        if not h1 or not bloc:
            continue
        titre = texte_de(h1)
        groupes, un = [("Définitions", definitions(page, cid))], []
        cours = page.find(id=("s-cours" if cid == "ch1" else "c" + cid[2:] + "-cours"))
        if cours and groupes[0][1]:
            liens.append({"ancre": "#" + cours["id"] + " > h2", "unite": cid, "texte": "Apprendre les définitions par cœur"})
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
            "court": re.sub(r"^Chapitre \d+ (?:—|:) ", "", titre),
            "ancre": "#" + bloc["id"] + " .fx-intro",
            "lien": "Apprendre ces formules par cœur",
            "paquets": paquets(groupes),
        })
    return {"nom": NOM, "css": css, "liens": liens, "unites": unites}
