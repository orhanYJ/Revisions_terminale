#!/usr/bin/env python3
"""Installe le module « Compte » (connexion Google, synchronisation) dans les sites.

- commun/compte/compte.js       = outils/compte/compte.js, avec l'empreinte du SDK ;
- commun/compte/firebase-auth.js = SDK Firebase Authentication (construit par outils/compte/sdk.sh) ;
- pour chaque site de SITES :
  * index.html : bloc <!-- compte:debut --> … <!-- compte:fin --> dans le <head> (script synchrone, avant
    « Par cœur » et l'assistant) ;
  * sw.js : les requêtes vers les services Google (connexion, base) ne passent jamais par le cache, les deux fichiers
    sont précachés, et le nom du cache monte si quelque chose a changé.
Rejouable. Usage : python3 outils/compte/build.py
"""
import hashlib, os, re

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
# Wordsmith, tous les sites qui ont « Par cœur », italien et Red Pen (panneau Profil), et l'appli à part « Par cœur »
SITES = ["vocab", "pc", "dnl", "svt", "philo", "italien", "redpen", "acl-ecrit", "acl-lughnasa", "acl-bricklane", "acl-oral", "acl-oral-1984", "acl-oral-butler",
         "maths", "ses", "hggsp", "hlp", "nsi",
         "par-coeur"]   # l'appli à part « Par cœur » (outils/par-coeur/appli.py)


def lire(p):
    return open(p, encoding="utf-8").read()


def ecrire(p, t):
    if os.path.exists(p) and lire(p) == t:
        return False
    open(p, "w", encoding="utf-8").write(t)
    return True


def empreinte(t):
    return hashlib.sha1(t.encode("utf-8")).hexdigest()[:8]


def main():
    sdk = lire(os.path.join(RACINE, "commun", "compte", "firebase-auth.js"))
    v_sdk = empreinte(sdk)
    src = lire(os.path.join(ICI, "compte.js"))
    assert src.count("__V_SDK__") == 1
    js = src.replace("__V_SDK__", v_sdk)
    v_js = empreinte(js)
    ecrire(os.path.join(RACINE, "commun", "compte", "compte.js"), js)

    for site in SITES:
        d = os.path.join(RACINE, site)
        ip = os.path.join(d, "index.html")
        html = lire(ip)
        bloc = ("<!-- compte:debut — connexion et synchronisation (../commun/compte/ ; outils/compte/build.py) ; à conserver lors des mises à jour -->\n"
                '<script src="../commun/compte/compte.js?v=' + v_js + '"></script>\n'
                "<!-- compte:fin -->\n")
        m = re.search(r"<!-- compte:debut.*?<!-- compte:fin -->\n", html, re.S)
        if m:
            html2 = html[:m.start()] + bloc + html[m.end():]
        else:
            for ancre in ("<!-- par-coeur:debut", "<!-- assistant:debut", "</head>"):
                if html.count(ancre) == 1:
                    html2 = html.replace(ancre, bloc + ancre, 1)
                    break
            else:
                raise SystemExit("ancre introuvable dans " + ip)
        change = ecrire(ip, html2)

        sp = os.path.join(d, "sw.js")
        sw = lire(sp)
        sw2 = sw
        sw2 = re.sub(r"\n[ \t]*if \(new URL\(e\.request\.url\)\.origin !== location\.origin\) return;   /\* compte : autre origine \*/", "", sw2)
        if "/* compte : services Google" not in sw2:
            f = sw2.index("fetch", sw2.index("addEventListener"))
            m = re.compile(r"\n([ \t]*)if \(([\w.]+)\.method !== ['\"]GET['\"]\) return;[^\n]*\n").search(sw2, f)
            assert m, "gestionnaire fetch introuvable dans " + sp
            ligne = m.group(1) + "if (/(^|\\.)(googleapis|firebaseapp|google)\\.com$/.test(new URL(" + m.group(2) + ".url).hostname)) return;   /* compte : services Google, jamais en cache */\n"
            sw2 = sw2[:m.end()] + ligne + sw2[m.end():]
        fichiers = "/* compte */ '../commun/compte/compte.js?v=" + v_js + "', '../commun/compte/firebase-auth.js?v=" + v_sdk + "' /* fin compte */, "
        if "/* compte */" in sw2:
            sw2 = re.sub(r"/\* compte \*/ .*? /\* fin compte \*/, ", fichiers, sw2, count=1)
        else:
            m = re.search(r"((?:const|var) (?:ASSETS|CORE) = \[)", sw2)
            assert m, "ASSETS introuvable dans " + sp
            sw2 = sw2[:m.end()] + fichiers + sw2[m.end():]
        if sw2 != sw or change:
            sw2 = re.sub(r"(CACHE = ['\"][a-z-]+?-v)(\d+)", lambda x: x.group(1) + str(int(x.group(2)) + 1), sw2, count=1)
            ecrire(sp, sw2)
        print("%s : %s" % (site, "mis à jour" if (sw2 != sw or change) else "inchangé"))
    print("compte.js v=%s (%d Ko), firebase-auth.js v=%s (%d Ko)" % (v_js, len(js.encode()) // 1024, v_sdk, len(sdk.encode()) // 1024))


if __name__ == "__main__":
    main()
