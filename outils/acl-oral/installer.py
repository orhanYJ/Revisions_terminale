#!/usr/bin/env python3
"""Pose dans les trois sites d'ACL oral (acl-oral, acl-oral-1984, acl-oral-butler) :
le mode clair / sombre, la recherche et le quiz de l'œuvre.

Sources : plus.css, plus.js et qcm/<site>.json (même dossier). Rejouable : chaque bloc est repéré
par ses marqueurs et remplacé. Contrôle les questions (quatre propositions, parité FR / EN,
longueur et forme de la bonne réponse, parties visibles sans l'espace réservé) avant d'écrire,
puis monte le cache du sw.js d'un site dont la page a changé.

    python3 outils/acl-oral/installer.py [site…]
"""
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent.parent

SITES = {
    # site : (ancre du lien « Quiz » dans le menu, titre de la page du quiz)
    "acl-oral": ('data-s="issues"', None),
    "acl-oral-1984": ('data-s="p8"', None),
    "acl-oral-butler": ('data-s="ch25"', None),
}

LOUPE = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true">'
         '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8" stroke-linecap="round"/></svg>')
SOLEIL = ('<svg class="soleil" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true">'
          '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>')
LUNE = ('<svg class="lune" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true">'
        '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>')

MODE = ('<!-- acl-mode:debut --><script>(function(){var m=null;try{m=localStorage.getItem("acl-oral-mode")}catch(e){}'
        'var c=m==="clair"||(m!=="sombre"&&window.matchMedia&&matchMedia("(prefers-color-scheme: light)").matches);'
        'if(c)document.documentElement.classList.add("clair")})()</script><!-- acl-mode:fin -->')


def bloc(html, debut, fin, contenu, ancre, apres=False):
    """Remplace le bloc debut…fin, ou le pose juste avant (ou après) l'ancre, unique."""
    motif = re.compile(re.escape(debut) + r".*?" + re.escape(fin), re.S)
    neuf = debut + contenu + fin
    if motif.search(html):
        return motif.sub(lambda m: neuf, html, count=1)
    assert html.count(ancre) == 1, (ancre, html.count(ancre))
    return html.replace(ancre, ancre + neuf if apres else neuf + ancre)


def fin_de_ligne(html, ancre):
    """Position juste après l'élément qui porte l'ancre (fin de la balise </div> ou </button> de sa ligne)."""
    assert html.count(ancre) == 1, (ancre, html.count(ancre))
    i = html.index(ancre)
    return html.index("\n", i)


def bi(fr, en):
    return f'<span data-lang="fr">{fr}</span><span data-lang="en">{en}</span>'


# ------------------------------------------------------------------ contrôle des questions
CHIFFRE = re.compile(r"\d")
PAREN = re.compile(r"[()]")


def controler(site, data, html):
    err = []
    ids = set()
    groupes = {g["id"] for g in data["groupes"]}
    for q in data["questions"]:
        qid = q["id"]
        if qid in ids:
            err.append(f"{qid} : identifiant en double")
        ids.add(qid)
        if q["g"] not in groupes:
            err.append(f"{qid} : groupe inconnu {q['g']}")
        sec = q["p"]
        if not re.search(r'<section[^>]*\bid="' + re.escape(sec) + '"', html):
            err.append(f"{qid} : partie {sec} absente")
        m = re.search(r'<div class="navlink([^"]*)" data-s="' + re.escape(sec) + '"', html)
        if not m or "reserve-seul" in m.group(1):
            err.append(f"{qid} : la partie {sec} n'est pas visible sans l'espace réservé")
        for lang in ("fr", "en"):
            t = q[lang]
            if len(t) != 6 or not all(isinstance(x, str) and x.strip() for x in t):
                err.append(f"{qid} {lang} : il faut question, quatre propositions, explication")
                continue
            opts = t[1:5]
            if len(set(opts)) != 4:
                err.append(f"{qid} {lang} : propositions en double")
            autres = sum(len(o) for o in opts[1:]) / 3
            if len(opts[0]) > 1.2 * autres:
                err.append(f"{qid} {lang} : bonne réponse trop longue ({len(opts[0])} pour {autres:.0f})")
            for nom, motif in (("chiffre", CHIFFRE), ("parenthèse", PAREN)):
                n = sum(1 for o in opts if motif.search(o))
                if n not in (0, 4):
                    err.append(f"{qid} {lang} : {nom} dans {n} propositions sur 4")
            for x in t:
                if "\u2014" in x:
                    err.append(f"{qid} {lang} : tiret cadratin")
                if "!" in x.replace("Julia!", ""):
                    err.append(f"{qid} {lang} : point d'exclamation")
    if len(data["questions"]) < 20:
        err.append(f"{site} : {len(data['questions'])} questions, il en faut au moins vingt")
    return err


# ------------------------------------------------------------------ pose
def poser(site):
    ancre_nav, _ = SITES[site]
    page = RACINE / site / "index.html"
    html = avant = page.read_text(encoding="utf-8")
    data = json.loads((ICI / "qcm" / f"{site}.json").read_text(encoding="utf-8"))
    err = controler(site, data, html)
    if err:
        print("\n".join(err))
        sys.exit(f"{site} : questions refusées")

    css = (ICI / "plus.css").read_text(encoding="utf-8")
    js = (ICI / "plus.js").read_text(encoding="utf-8")

    # 1. mode choisi avant le premier affichage (pas d'éclair sombre en mode clair)
    html = bloc(html, "<!-- acl-mode:debut -->", "<!-- acl-mode:fin -->",
                MODE[len("<!-- acl-mode:debut -->"):-len("<!-- acl-mode:fin -->")],
                '<meta name="viewport"')
    # 2. styles, après la feuille du site
    html = bloc(html, "<!-- acl-plus:debut -->", "<!-- acl-plus:fin -->",
                '<style id="acl-plus">' + css + "</style>", "<!-- mouvement:debut")
    # 3. boutons du menu : thème à côté de la langue, recherche dessous
    outils = ('<button type="button" class="aco-theme" aria-label="Mode clair / sombre">' + SOLEIL + LUNE + "</button>"
              '<button type="button" class="aco-cherche">' + LOUPE + bi("Rechercher…", "Search…") + "<kbd>Ctrl K</kbd></button>")
    if "<!--aco-outils:debut-->" in html:
        html = bloc(html, "<!--aco-outils:debut-->", "<!--aco-outils:fin-->", outils, "")
    else:
        i = html.index('<div class="langtoggle" id="langtoggle">')
        j = html.index("</div>", i) + len("</div>")
        html = html[:j] + "<!--aco-outils:debut-->" + outils + "<!--aco-outils:fin-->" + html[j:]
    # bouton de recherche sur téléphone, à côté du menu ☰
    mbtn = '<button type="button" class="aco-msearch" aria-label="Rechercher">' + LOUPE + "</button>"
    html = bloc(html, "<!--aco-msearch:debut-->", "<!--aco-msearch:fin-->", mbtn, '<div class="shell">')
    # 4. lien « Quiz » dans le menu
    nav = '<div class="navlink" data-s="aco-quiz"><span class="n">?</span> ' + bi("Quiz", "Quiz") + "</div>"
    if "<!--aco-nav:debut-->" in html:
        html = bloc(html, "<!--aco-nav:debut-->", "<!--aco-nav:fin-->", nav, "")
    else:
        k = fin_de_ligne(html, ancre_nav)
        html = html[:k] + "\n    <!--aco-nav:debut-->" + nav + "<!--aco-nav:fin-->" + html[k:]
    # 5. la page du quiz et la fenêtre de recherche
    n = len(data["questions"])
    t = data["titre"]
    section = (
        '\n    <section id="aco-quiz" class="aco-quiz">\n'
        '      <div class="hero"><div class="eyebrow">Quiz</div>'
        f'<h2>{bi(t["fr"], t["en"]) if t["fr"] != t["en"] else t["en"]}</h2>'
        f'<div class="byl">{n} questions</div></div>\n'
        '      <div class="body"><div id="aco-qzone"></div></div>\n'
        '    </section>\n  ')
    html = bloc(html, "<!--aco-quiz:debut-->", "<!--aco-quiz:fin-->", section, "</main>")
    fenetre = (
        '<div class="aco-srch" id="aco-srch" hidden><div class="aco-panel" role="dialog" aria-modal="true" aria-label="Recherche">'
        '<div class="aco-barre">' + LOUPE +
        '<input class="aco-sq" id="aco-sq" type="search" autocomplete="off" enterkeyhint="search" aria-label="Rechercher">'
        '<button class="aco-x" id="aco-x" type="button">Fermer</button></div>'
        '<div class="aco-res" id="aco-res" aria-live="polite"></div></div></div>')
    donnees = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    script = (fenetre + "<script>window.ACO_SITE=" + json.dumps(site) + ";window.ACO_QCM=" + donnees + ";</script>"
              "<script>" + js + "</script>")
    html = bloc(html, "<!-- acl-plus-js:debut -->", "<!-- acl-plus-js:fin -->", script, "</body>")

    if html == avant:
        print(f"{site} : inchangé")
        return
    page.write_text(html, encoding="utf-8")
    sw = RACINE / site / "sw.js"
    s = sw.read_text(encoding="utf-8")
    m = re.search(r"const CACHE = '([a-z0-9-]+)-v(\d+)';", s)
    assert m, "nom de cache introuvable"
    s = s.replace(m.group(0), f"const CACHE = '{m.group(1)}-v{int(m.group(2)) + 1}';")
    sw.write_text(s, encoding="utf-8")
    print(f"{site} : {n} questions, cache {m.group(1)}-v{int(m.group(2)) + 1}")


if __name__ == "__main__":
    for s in sys.argv[1:] or SITES:
        poser(s)
