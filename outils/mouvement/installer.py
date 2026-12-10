"""Couche de mouvement des cinq spécialités publiques (maths, SES, HGGSP, HLP, NSI).

Usage : python3 outils/mouvement/installer.py [site …]   (sans argument : les cinq)

Pour chaque site, assemble :
  <site>/mouvement.js  = outils/mouvement/sites/<site>.js (configuration, window.MOUV_SITE, signature du site)
                         + outils/mouvement/moteur.js (moteur commun)
  <site>/mouvement.css = outils/mouvement/moteur.css + outils/mouvement/sites/<site>.css
puis pose (ou met à jour) le bloc <!-- mouvement:debut --> … <!-- mouvement:fin --> avant </head>,
dans outils/specialites/<site>/src/shell.html (pour les prochains build.py) et dans <site>/index.html
(pour ne pas avoir à reconstruire), ajoute les deux fichiers au précache du sw.js et monte son cache
quand quelque chose a changé. Rejouable : n'écrit que ce qui change.
"""
import hashlib, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ICI = os.path.join(RACINE, "outils", "mouvement")
SITES = ["maths", "ses", "hggsp", "hlp", "nsi"]


def lire(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ecrire(p, t):
    if os.path.exists(p) and lire(p) == t:
        return False
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    return True


def empreinte(t):
    return hashlib.md5(t.encode("utf-8")).hexdigest()[:8]


def bloc(vc, vj):
    return ('<!-- mouvement:debut --><link rel="stylesheet" href="mouvement.css?v=%s">'
            '<script src="mouvement.js?v=%s"></script><!-- mouvement:fin -->' % (vc, vj))


def poser(html, b):
    if "<!-- mouvement:debut -->" in html:
        return re.sub(r"<!-- mouvement:debut -->.*?<!-- mouvement:fin -->", lambda m: b, html, count=1, flags=re.S)
    assert html.count("</head>") == 1
    return html.replace("</head>", b + "\n</head>", 1)


def installer(site):
    cfg = os.path.join(ICI, "sites", site + ".js")
    feuille = os.path.join(ICI, "sites", site + ".css")
    js = ("/* Couche de mouvement : générée par outils/mouvement/installer.py, ne pas modifier ici "
          "(sources : outils/mouvement/sites/%s.js et outils/mouvement/moteur.js). */\n" % site)
    js += (lire(cfg) if os.path.exists(cfg) else "window.MOUV_SITE = {};\n") + "\n" + lire(os.path.join(ICI, "moteur.js"))
    css = ("/* Couche de mouvement : générée par outils/mouvement/installer.py (sources : outils/mouvement/moteur.css "
           "et outils/mouvement/sites/%s.css). */\n" % site) + lire(os.path.join(ICI, "moteur.css"))
    if os.path.exists(feuille):
        css += "\n" + lire(feuille)
    d = os.path.join(RACINE, site)
    change = ecrire(os.path.join(d, "mouvement.js"), js)
    change = ecrire(os.path.join(d, "mouvement.css"), css) or change
    vc, vj = empreinte(css), empreinte(js)
    b = bloc(vc, vj)
    for p in (os.path.join(RACINE, "outils", "specialites", site, "src", "shell.html"), os.path.join(d, "index.html")):
        change = ecrire(p, poser(lire(p), b)) or change
    sw = os.path.join(d, "sw.js")
    t = lire(sw)
    ajout = "/* mouvement */ 'mouvement.css?v=%s', 'mouvement.js?v=%s' /* fin mouvement */" % (vc, vj)
    if "/* mouvement */" in t:
        t2 = re.sub(r"/\* mouvement \*/.*?/\* fin mouvement \*/", lambda m: ajout, t, count=1)
    else:
        m = re.search(r"var ASSETS = \[(.*?)\];", t, re.S)
        assert m, sw
        t2 = t[:m.end(1)] + ", " + ajout + t[m.end(1):]
    if t2 != t:
        t2 = re.sub(r"var CACHE = '([a-z-]+)-v(\d+)'", lambda m: "var CACHE = '%s-v%d'" % (m.group(1), int(m.group(2)) + 1), t2, count=1)
        ecrire(sw, t2)
        change = True
    print(site, ": mouvement.css", vc, "· mouvement.js", vj, "(mis à jour)" if change else "(inchangé)")


if __name__ == "__main__":
    for s in (sys.argv[1:] or SITES):
        assert s in SITES, s
        installer(s)
