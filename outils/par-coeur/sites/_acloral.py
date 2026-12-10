"""Outils communs aux extracteurs « Par cœur » des trois sites d'ACL oral
(acl-oral, acl-oral-1984, acl-oral-butler) : réglages (CONFIG), lecture du texte
anglais / français des blocs bilingues, fiches-citations (.qcard).

Les sites sont sombres (charbon et braise), sans en-tête : le bouton « Par cœur »
se pose juste après le bouton ☰ du menu (.mtoggle) et se place en haut à droite
de la page, dans la zone du titre.
"""
import html as _html
import re

# ---------------------------------------------------------------- réglages communs
CSS_HOTE = (
    # le bouton : une pastille de scène en haut à droite, dans la zone du titre de la page
    ".pq-ouvrir.pq-acl{position:absolute;top:14px;right:14px;z-index:65;display:inline-flex;align-items:center;gap:8px;"
    "height:46px;padding:0 17px 0 14px;border-radius:23px;border:1px solid var(--ember,#d5642a);"
    "background:rgba(18,16,14,.82);color:var(--ember-glow,#f0b877);font:italic 500 15.5px/1 'Spectral',Georgia,serif;"
    "letter-spacing:.01em;cursor:pointer;box-shadow:0 8px 26px -12px rgba(213,100,42,.85);"
    "transition:background .2s,color .2s,box-shadow .2s;-webkit-tap-highlight-color:transparent}"
    ".pq-ouvrir.pq-acl:hover{background:rgba(213,100,42,.16);color:#ffe2b8}"
    ".pq-ouvrir.pq-acl:focus-visible{outline:2px solid var(--ember-soft,#e89a5c);outline-offset:3px}"
    ".pq-ouvrir.pq-acl svg{color:var(--ember,#d5642a)}"
    ".pq-ouvrir.pq-acl .pq-pastille{box-shadow:0 0 0 2px var(--char,#12100e)}"
    "@media (min-width:881px){.pq-ouvrir.pq-acl{top:20px;right:24px}}"
    # le lien dans les pages : un repère de scène, filet de braise à gauche
    ".pq-lien{border:1px solid var(--line,#332c25);border-left:3px solid var(--ember,#d5642a);border-radius:6px;"
    "background:linear-gradient(90deg,rgba(213,100,42,.12),rgba(213,100,42,0) 72%),var(--char-2,#1b1815);"
    "color:var(--ash,#ded3c9);box-shadow:none;font-family:'Spectral',Georgia,serif;font-weight:600;font-size:15.5px;"
    "margin:4px 0 26px;padding:12px 16px;transition:border-color .2s,background .2s}"
    ".pq-lien:hover{border-color:var(--ember,#d5642a)}"
    ".pq-lien:active{transform:none;box-shadow:none}"
    ".pq-lien .pq-i{border-radius:50%;background:transparent;border:1px solid var(--ember,#d5642a);color:var(--ember-glow,#f0b877)}"
    ".pq-lien small{font-style:italic;font-weight:400;color:var(--ash-dim,#9a8f84);opacity:1}"
)

CONFIG = {
    "couleurs": {
        "fond": "var(--char-2, #1b1815)", "fond2": "var(--char, #12100e)",
        "encre": "var(--ash, #ded3c9)", "encre2": "var(--ash-dim, #9a8f84)", "trait": "var(--line, #332c25)",
        "acc": "var(--ember, #d5642a)", "acc-fonce": "var(--ember-soft, #e89a5c)", "sur-acc": "var(--char, #12100e)",
        "vert": "#9ccc83", "rouge": "#f07f86",
    },
    "polices": {"texte": "'Spectral', Georgia, serif", "titre": "'Cormorant Garamond', Georgia, serif"},
    "bouton": {"apres": ".mtoggle", "classe": "pq-acl", "libelle": "Par cœur", "flottant": "right:16px;top:16px"},
    "css_hote": CSS_HOTE,
    "skin": "acl-oral",
}

# règles du site utiles dans les cartes (le texte des cartes garde ces classes)
CSS_CARTES = ".cite{font-style:italic}.term{font-style:italic;color:var(--acc-fonce)}"

# ---------------------------------------------------------------- lecture
ESPACES = re.compile(r"\s+")


def txt(el):
    """Texte d'un élément (BeautifulSoup), espaces normalisés."""
    if el is None:
        return ""
    return ESPACES.sub(" ", el.get_text("")).strip()


def sans_variantes(soup):
    """Retire les variantes « .sans-reserve » (textes de remplacement montrés sans l'espace réservé) :
    les cartes se construisent sur le texte complet du site, et les clés ne bougent pas."""
    for x in soup.select(".sans-reserve"):
        av = x.find_previous_sibling()
        if av is not None and "reserve-seul" in (av.get("class") or []):
            av["data-variante"] = txt(x)   # gardée pour visible()
        x.decompose()
    return soup


def visible(el):
    """Texte d'un élément tel qu'on le voit sans l'espace réservé (sans les « .reserve-seul »)."""
    if el is None:
        return ""
    from bs4 import BeautifulSoup
    c = BeautifulSoup(str(el), "html.parser")
    for x in c.select(".reserve-seul"):
        if x.get("data-variante"):
            x.replace_with(x["data-variante"])
        else:
            x.decompose()
    for x in c.select(".rs-titre"):   # intitulé masqué sans changer le texte de l'élément (empreinte de « Mon analyse »)
        x.decompose()
    return txt(c)


def reserve(carte, fr_aussi=True):
    """Carte dont le détail est une analyse rédigée : le détail (x) n'est montré qu'avec l'espace réservé
    (« xrs ») ; le français, quand il traduit cette analyse, passe dans le détail."""
    if fr_aussi and carte.get("fr"):
        carte["x"] = carte.get("x", "") + "<p><i>En français :</i></p>" + carte.pop("fr")
    carte["xrs"] = 1
    return carte


def langue(el, l="en"):
    """Le bloc de langue l dans el (el lui-même s'il porte data-lang=l)."""
    if el is None:
        return None
    if el.get("data-lang") == l:
        return el
    return el.find(attrs={"data-lang": l})


def en(el):
    return txt(langue(el, "en"))


def fr(el):
    return txt(langue(el, "fr"))


def e(t):
    """Échappement HTML d'un texte brut."""
    return _html.escape(t, quote=False)


PHRASE = re.compile(r"(?<=[.!?])[”\"’]?\s+(?=[A-Z“\"«(À-Ý])")


def phrases(t, n=2, maxi=420):
    """Les n premières phrases de t (au plus maxi caractères, coupées à une phrase)."""
    morceaux = PHRASE.split(t.strip())
    out = ""
    for m in morceaux[:n]:
        if out and len(out) + len(m) > maxi:
            break
        out = (out + " " + m).strip()
    return out


def sans_guillemets(t):
    """Citation sans ses guillemets extérieurs ; « " / " » intérieur ramené à « / »."""
    t = t.strip()
    t = re.sub(r'^["“”\']+|["“”\']+$', "", t).strip()
    return re.sub(r'["“”]\s*/\s*["“”]', " / ", t)


def qcard(q):
    """Fiche-citation (.qcard) des sites ACL oral, quelle que soit sa mise en page :
    en-tête .qhead (.qref + .qtext) ou blockquote + .src ; procédé, effet, « à l'oral », key issues."""
    if q.select_one(".qtext"):
        cit = txt(q.select_one(".qtext"))
        ref_el = q.select_one(".qref")
    else:
        bq = q.find("blockquote")
        src = bq.select_one(".src")
        src.extract()
        cit = txt(bq)
        bq.append(src)
        ref_el = src
    ref = en(ref_el) or txt(ref_el)
    ref_fr = fr(ref_el) or ref
    masque = any(c in (ref_el.get("class") or []) for c in ("reserve-seul", "rs-titre"))
    ref_vis = "" if masque else (visible(langue(ref_el, "en")) or visible(ref_el))
    ps_en = [txt(p) for p in q.find_all("p", attrs={"data-lang": "en"}) if not p.find_parent(class_="qoral")]
    ps_fr = [txt(p) for p in q.find_all("p", attrs={"data-lang": "fr"}) if not p.find_parent(class_="qoral")]
    oral = q.select_one(".qoral")
    oral_en = oral_fr = ""
    if oral:
        spans = [s for s in oral.find_all("span", recursive=False) if s.get("data-lang")]
        oral_en = txt(next((s for s in spans if s["data-lang"] == "en"), None))
        oral_fr = txt(next((s for s in spans if s["data-lang"] == "fr"), None))
    issues = [txt(c) for c in q.select(".qissues .chip.on")]
    return {
        "cit": sans_guillemets(cit), "ref": ref, "ref_fr": ref_fr, "ref_vis": ref_vis,
        "procede": ps_en[0] if ps_en else "", "effet": ps_en[1] if len(ps_en) > 1 else "",
        "procede_fr": ps_fr[0] if ps_fr else "", "effet_fr": ps_fr[1] if len(ps_fr) > 1 else "",
        "oral": oral_en, "oral_fr": oral_fr, "issues": issues,
    }


def detail_citation(f):
    """Le détail montré après une citation : procédé, effet (abrégé), à l'oral, key issues."""
    x = ""
    if f["procede"]:
        x += '<p class="pq-l"><b>Device.</b> ' + e(f["procede"]) + "</p>"
    if f["effet"]:
        x += '<p class="pq-l"><b>Effect.</b> ' + e(phrases(f["effet"], 2, 360)) + "</p>"
    if f["oral"]:
        x += '<p class="pq-l pq-oral"><b>In the oral.</b> ' + e(phrases(f["oral"], 2, 330)) + "</p>"
    if f["issues"]:
        x += '<p class="pq-ki">' + " · ".join(e(i) for i in f["issues"]) + "</p>"
    return x


def fr_citation(f):
    t = ""
    if f["procede_fr"]:
        t += "<p><b>Procédé.</b> " + e(f["procede_fr"]) + "</p>"
    if f["effet_fr"]:
        t += "<p><b>Effet.</b> " + e(phrases(f["effet_fr"], 1, 300)) + "</p>"
    return t


def cit_html(t):
    """Une citation dans une question ou une réponse."""
    return "<q>" + e(t) + "</q>"


def court(t, n=110):
    return t if len(t) <= n else ""


# CSS des cartes (ajouté à celui du site) : lignes du détail, key issues
CSS_DETAIL = (CSS_CARTES +
              ".pq-l{margin:0 0 8px}.pq-l b{font-family:var(--f-titre);font-size:1.08em;color:var(--acc-fonce);font-weight:700;margin-right:2px}"
              ".retour .pq-l b{color:var(--acc-fonce)}"
              ".pq-oral{padding:8px 11px;border-radius:4px;background:color-mix(in srgb,var(--acc) 9%,transparent)}"
              ".pq-ki{margin:8px 0 0;font:600 .72rem/1.5 'JetBrains Mono',ui-monospace,monospace;letter-spacing:.04em;color:var(--encre2);text-transform:uppercase}"
              "q{quotes:'“' '”' '‘' '’';font-style:italic}")
