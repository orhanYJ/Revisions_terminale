"""Outils communs aux extracteurs « Par cœur » des trois sites d'ACL écrit
(acl-ecrit, acl-lughnasa, acl-bricklane) : réglages d'affichage communs et
petites fonctions de texte. Le fichier commence par « _ » : build.py ne le prend
pas pour un site."""
import re
from bs4 import BeautifulSoup
from commun import html_de, texte_de

# Les trois sites ont exactement les mêmes variables (reliure bleu marine, dorure,
# page crème, signet bordeaux) et aucun mode sombre : une seule configuration.
CONFIG_ACL = {
    "couleurs": {
        "fond": "var(--page, #FBF9F3)", "fond2": "var(--page-2, #F2EEE3)",
        "encre": "var(--ink, #1E2330)", "encre2": "var(--ink-2, #5B6272)", "trait": "var(--cloth, #16233F)",
        "acc": "var(--cloth, #16233F)", "acc-fonce": "#7A5B1C", "sur-acc": "var(--gilt-2, #E6CB8B)",
        "vert": "#2F6A4F", "rouge": "var(--ribbon, #8E2436)",
    },
    "polices": {"texte": "var(--body, 'Spectral', Georgia, serif)",
                "titre": "var(--display, 'EB Garamond', Georgia, serif)"},
    # dans la barre d'outils (Rechercher · FR · EN), avant la loupe ; il prend le style des boutons d'outils
    "bouton": {"avant": "#btn-search", "classe": "", "libelle": "Par cœur"},
    "skin": "acl-ecrit",
}

# Le bouton de l'en-tête suit les boutons d'outils de la reliure ; sur téléphone, l'icône seule.
# Les liens posés dans les pages perdent le style « autocollant » du moteur : un ruban de signet
# sur une fiche de papier, filet doré.
CSS_HOTE = (
    ".tools .pq-ouvrir{display:inline-flex;align-items:center;gap:6px}"
    ".tools .pq-ouvrir svg{width:1.2em;height:1.2em}"
    ".tools .pq-ouvrir .pq-pastille{top:-3px;right:-5px;background:var(--gilt,#C4A052);color:var(--cloth-2,#0E1729);box-shadow:0 0 0 2px var(--cloth-2,#0E1729)}"
    "@media(max-width:699px){.tools .pq-ouvrir>span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}"
    ".tools .pq-ouvrir{padding:6px 6px}.tools .pq-ouvrir svg{width:1.25rem;height:1.25rem}}"
    ".pq-lien{position:relative;max-width:var(--measure,40rem);margin:14px 0 20px;padding:12px 16px 12px 52px;"
    "border:1px solid var(--rule,#DCD5C4);border-left:2px solid var(--cloth,#16233F);border-radius:2px;background:#fff;"
    "box-shadow:0 1px 2px rgba(22,35,63,.06);color:var(--ink,#1E2330);font-family:var(--display,Georgia,serif);"
    "font-size:1.08rem;font-weight:500;line-height:1.3}"
    ".pq-lien:active{transform:none;box-shadow:0 1px 2px rgba(22,35,63,.06)}"
    ".pq-lien:hover{border-color:var(--gilt,#C4A052);border-left-color:var(--cloth,#16233F)}"
    ".pq-lien .pq-i{position:absolute;left:14px;top:-1px;width:24px;height:calc(100% + 1px);border-radius:0;background:none;color:var(--ribbon,#8E2436)}"
    ".pq-lien .pq-i::before{content:\"\";position:absolute;left:3px;right:3px;top:0;bottom:8px;background:var(--ribbon,#8E2436)}"
    ".pq-lien .pq-i::after{content:\"\";position:absolute;left:3px;right:3px;bottom:0;height:9px;"
    "background:linear-gradient(135deg,var(--ribbon,#8E2436) 50%,transparent 50%) left/50% 100% no-repeat,"
    "linear-gradient(225deg,var(--ribbon,#8E2436) 50%,transparent 50%) right/50% 100% no-repeat}"
    ".pq-lien .pq-i svg{display:none}"
    ".pq-lien small{font-family:var(--body,Georgia,serif);font-size:.86rem;font-style:italic;color:var(--ink-2,#5B6272);opacity:1;margin-top:2px}"
)


def config(**extra):
    c = dict(CONFIG_ACL)
    c["css_hote"] = CSS_HOTE
    c.update(extra)
    return c


def soupe(html):
    return BeautifulSoup(html, "html.parser")


def sans_reserve(el):
    """Copie d'un élément sans ses parties « reserve-seul » (analyse visible seulement avec le mot de
    passe de l'espace réservé) : ce qui reste est ce que la page montre à tout le monde."""
    import copy
    c = copy.copy(el)
    for r in c.select(".reserve-seul"):
        r.decompose()
    return c


def a_reserve(el):
    """L'élément contient-il une partie « reserve-seul » ?"""
    return bool(el.select(".reserve-seul"))


def txt(el):
    """Texte d'un élément, espaces normalisées (sans espace ajoutée autour des balises : « <em>x</em>. » -> « x. »)."""
    return net(el.get_text())


def net(t):
    """Espaces normalisées, guillemets droits ou courbes en tête et en queue retirés."""
    t = re.sub(r"\s+", " ", t).strip()
    return t


def sans_guillemets(t):
    t = net(t)
    if len(t) >= 2 and t[0] in "\"“'‘" and t[-1] in "\"”'’":
        t = t[1:-1].strip()
    elif t and t[0] in "\"“":
        t = t[1:].strip()
    return t


def phrases(t, n):
    """Les n premières phrases d'un texte (coupure après . ! ? suivis d'une espace et d'une majuscule)."""
    morceaux = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Ý«“\"(])", net(t))
    return " ".join(morceaux[:n])


def sans_prefixe(t, *prefixes):
    t = net(t)
    for p in prefixes:
        if t.startswith(p):
            return t[len(p):].strip()
    return t


def lang(el, l):
    """Enfant direct (ou descendant) marqué data-lang=l."""
    return el.find(attrs={"data-lang": l})


def court(t, n=105):
    """Version courte (≤ n caractères) d'un texte, coupée à un mot, avec points de suspension."""
    t = net(t)
    if len(t) <= n:
        return t
    t = t[:n - 1].rsplit(" ", 1)[0].rstrip(" ,;:–—-")
    return t + "…"


def verifier_cit(cit, source):
    """La citation retenue doit être prise mot pour mot dans la citation du site : chaque
    segment entre « […] » doit s'y trouver."""
    src = net(source)
    for seg in cit.split("[…]"):
        seg = seg.strip()
        assert seg and seg in src, "citation introuvable dans le site : %r" % seg
