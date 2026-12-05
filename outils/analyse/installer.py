"""Mon analyse : copie outils/analyse/analyse.js dans commun/analyse/analyse.js et pose dans chaque site de SITES
le bloc <!-- analyse:debut --> … <!-- analyse:fin --> (avant le bloc « Par cœur », sinon avant </head>),
puis ajoute le fichier au précache du sw.js et monte son cache quand quelque chose change.

Les blocs à outiller (citations, chapitres, poèmes) sont décrits par site dans CIBLES, en tête d'analyse.js.
Usage : python3 outils/analyse/installer.py   (rejouable ; nouveau site : une ligne dans SITES et dans CIBLES)
"""
import hashlib, os, re

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITES = ["acl-lughnasa", "acl-bricklane", "acl-oral", "acl-oral-1984", "acl-oral-butler"]
MOTIF = re.compile(r"<!-- analyse:debut -->.*?<!-- analyse:fin -->\n?", re.S)


def lire(p):
    return open(p, encoding="utf-8").read()


def ecrire(p, t):
    open(p, "w", encoding="utf-8").write(t)


def main():
    src = lire(os.path.join(RACINE, "outils", "analyse", "analyse.js"))
    v = hashlib.sha1(src.encode("utf-8")).hexdigest()[:8]
    dest = os.path.join(RACINE, "commun", "analyse", "analyse.js")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if not os.path.exists(dest) or lire(dest) != src:
        ecrire(dest, src)
    url = "../commun/analyse/analyse.js?v=" + v
    for site in SITES:
        ip = os.path.join(RACINE, site, "index.html")
        t = lire(ip)
        bloc = ('<!-- analyse:debut --><script src="%s" data-site="%s" defer></script><!-- analyse:fin -->\n' % (url, site))
        if MOTIF.search(t):
            n = MOTIF.sub(lambda m: bloc, t, count=1)
        else:
            a = "<!-- par-coeur:debut"
            i = t.find(a)
            if i < 0:
                i = t.index("</head>")
            n = t[:i] + bloc + t[i:]
        if n != t:
            ecrire(ip, n)
        sp = os.path.join(RACINE, site, "sw.js")
        sw = lire(sp)
        entree = "/* analyse */ '%s' /* fin analyse */, " % url
        if "/* analyse */" in sw:
            sw2 = re.sub(r"/\* analyse \*/ .*? /\* fin analyse \*/, ", lambda m: entree, sw, count=1)
        else:
            m = re.search(r"((?:const|var) (?:ASSETS|CORE) = \[)", sw)
            assert m, sp
            sw2 = sw[:m.end()] + entree + sw[m.end():]
        if sw2 != sw:
            sw2 = re.sub(r"(CACHE = ['\"][a-z0-9-]+?-v)(\d+)", lambda x: x.group(1) + str(int(x.group(2)) + 1), sw2, count=1)
            ecrire(sp, sw2)
        print("%s : %s" % (site, "mis à jour" if (n != t or sw2 != sw) else "inchangé"))


if __name__ == "__main__":
    main()
