"""Aperçus de partage et indexation.

Pose dans chaque page publique un bloc <!-- apercu:debut --> … <!-- apercu:fin --> juste après <title> :
description (si la page n'en a pas), balises Open Graph et Twitter, adresse canonique. Les sites réservés
(Pouls, CDM, FenuaReo) et les pages techniques reçoivent seulement <meta name="robots" content="noindex">.
Écrit aussi robots.txt et sitemap.xml. Rejouable. Les images (<site>/apercu.jpg) sont faites par images.js.

    python3 outils/apercu/installer.py
"""
import datetime, html, pathlib, re

RACINE = pathlib.Path(__file__).resolve().parents[2]
DOMAINE = "https://revisions-terminale.com/"

# dossier → (carte de la page d'accueil qui sert d'image, description si la page n'en a pas, gabarit éventuel)
SITES = {
    "": ("", None, None),
    "svt": ("svt", "SVT, spécialité Terminale : cours, animations, vocabulaire, QCM et rédactions corrigées.", None),
    "pc": ("pc", "Physique-chimie, spécialité Terminale : cours, formules, animations, exercices corrigés, QCM et vidéos.", None),
    "dnl": ("dnl", "Histoire-géographie DNL, Terminale BFI, en anglais et en français : cours, cartes, frises, QCM et préparation de l'oral.", None),
    "philo": ("philo", "Philosophie, Terminale : les notions, les auteurs, les citations, les repères, la méthode de la dissertation et de l'explication de texte, des séries vidéo.", None),
    "acl-ecrit": ("acl-ecrit", "ACL écrit, section internationale BFI : l'épreuve, la méthode du commentaire et de l'essay, la boîte à outils critique, Dancing at Lughnasa et Brick Lane.", None),
    "acl-lughnasa": ("acl-ecrit", "Dancing at Lughnasa (Brian Friel) pour l'ACL écrit : la pièce séquence par séquence, les personnages, les enjeux, les citations.", None),
    "acl-bricklane": ("acl-ecrit", "Brick Lane (Monica Ali) pour l'ACL écrit : les chapitres scène par scène, les citations, le vocabulaire de l'analyse.", None),
    "acl-oral": ("acl-oral", "ACL oral, section internationale BFI : l'épreuve, les poèmes, 1984 et Parable of the Sower.", None),
    "acl-oral-1984": ("acl-oral", "1984 (George Orwell) pour l'ACL oral : le roman partie par partie et ses citations.", None),
    "acl-oral-butler": ("acl-oral", "Parable of the Sower (Octavia E. Butler) pour l'ACL oral : le roman scène par scène et ses citations.", None),
    "italien": ("italien", "Grammaire italienne, LVB, de A2 à B2 : grammaire, conjugaison, lexique et fonctions.", None),
    "redpen": ("redpen", "Grammaire anglaise de B1 à C1 et méthode de l'essay.", None),
    "vocab": ("vocab", None, None),
    "maths": ("maths", None, "outils/specialites/maths/src/shell.html"),
    "ses": ("ses", None, "outils/specialites/ses/src/shell.html"),
    "hggsp": ("hggsp", None, "outils/specialites/hggsp/src/shell.html"),
    "hlp": ("hlp", None, "outils/specialites/hlp/src/shell.html"),
    "nsi": ("nsi", None, "outils/specialites/nsi/src/shell.html"),
    "par-coeur": ("par-coeur", None, "outils/par-coeur/appli/page.html"),
}
# pages à part, publiques (dans le plan du site, sans image propre : celle de l'accueil)
PAGES = ["apropos.html", "confidentialite.html", "mentions-legales.html"]
# jamais dans les moteurs de recherche
CACHES = {
    "medecine/index.html": "outils/medecine/modele/tete.html",
    "cdm/index.html": None,
    "fenuareo/index.html": None,
    "commentaire.html": None,
    "commentaires-recus.html": None,
    "transfert.html": None,
    "404.html": None,
}

BLOC = re.compile(r"<!-- apercu:debut -->.*?<!-- apercu:fin -->\n?", re.S)
TITRE = re.compile(r"<title>(.*?)</title>\n?", re.S)


def a(s):
    return html.escape(html.unescape(s), quote=False).replace('"', "&quot;")


def poser(texte, bloc):
    texte = BLOC.sub("", texte)
    m = TITRE.search(texte)
    assert m, "pas de <title>"
    return texte[:m.end()] + bloc + texte[m.end():]


def bloc_public(texte, dossier, image, desc):
    sans = BLOC.sub("", texte)
    titre = TITRE.search(sans).group(1).strip()
    m = re.search(r'<meta name="description" content="([^"]*)"', sans)
    lignes = []
    if m:
        desc = html.unescape(m.group(1))
    else:
        assert desc, dossier + " : description manquante"
        lignes.append(f'<meta name="description" content="{a(desc)}">')
    url = DOMAINE + (dossier + "/" if dossier else "")
    img = url + "apercu.jpg"
    lignes += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Révisions Terminale">',
        '<meta property="og:locale" content="fr_FR">',
        f'<meta property="og:title" content="{a(titre)}">',
        f'<meta property="og:description" content="{a(desc)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{a(titre)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<link rel="canonical" href="{url}">',
    ]
    return "<!-- apercu:debut -->\n" + "\n".join(lignes) + "\n<!-- apercu:fin -->\n"


CACHE_BLOC = '<!-- apercu:debut -->\n<meta name="robots" content="noindex, nofollow">\n<!-- apercu:fin -->\n'


def ecrire(chemin, fn):
    p = RACINE / chemin
    t = p.read_text(encoding="utf-8")
    n = fn(t)
    if n != t:
        p.write_text(n, encoding="utf-8")
        print("  posé :", chemin)


def main():
    for dossier, (image, desc, gabarit) in SITES.items():
        page = (dossier + "/" if dossier else "") + "index.html"
        for chemin in [page] + ([gabarit] if gabarit else []):
            ecrire(chemin, lambda t: poser(t, bloc_public(t, dossier, image, desc)))
    for page in PAGES:
        if (RACINE / page).exists():
            ecrire(page, lambda t, p=page: poser(t, bloc_page(t, p)))
    for page, gabarit in CACHES.items():
        for chemin in [page] + ([gabarit] if gabarit else []):
            if (RACINE / chemin).exists():
                ecrire(chemin, lambda t: poser(t, CACHE_BLOC))
    jour = datetime.date.today().isoformat()
    urls = [DOMAINE + (d + "/" if d else "") for d in SITES] + [DOMAINE + p for p in PAGES]
    (RACINE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc><lastmod>{jour}</lastmod></url>\n" for u in urls)
        + "</urlset>\n", encoding="utf-8")
    (RACINE / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {DOMAINE}sitemap.xml\n", encoding="utf-8")
    print("sitemap.xml :", len(urls), "adresses ; robots.txt écrit")


def bloc_page(texte, page):
    sans = BLOC.sub("", texte)
    titre = TITRE.search(sans).group(1).strip()
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', sans).group(1))
    url = DOMAINE + page
    return ("<!-- apercu:debut -->\n"
            '<meta property="og:type" content="website">\n'
            '<meta property="og:site_name" content="Révisions Terminale">\n'
            f'<meta property="og:title" content="{a(titre)}">\n'
            f'<meta property="og:description" content="{a(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{DOMAINE}apercu.jpg">\n'
            '<meta name="twitter:card" content="summary_large_image">\n'
            f'<link rel="canonical" href="{url}">\n'
            "<!-- apercu:fin -->\n")


if __name__ == "__main__":
    main()
