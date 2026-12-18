#!/usr/bin/env python3
"""Pose le mode sombre de la DNL dans dnl/index.html (rejouable).

- bloc <!-- sombre-tete:debut --> … <!-- sombre-tete:fin --> en tête du <head> : applique le mode avant
  l'affichage (réglage du téléphone, ou choix gardé sur l'appareil dans localStorage « dnl-mode » :
  « clair » | « sombre ») et expose window.dnlMode(v) pour le bouton ;
- bloc <!-- sombre:debut --> … <!-- sombre:fin --> après la dernière feuille du site : manuel.css
  (palette, zones restées claires, bouton) puis les règles générées par generer.py à partir de toutes
  les feuilles de la page (couleurs écrites en dur, variables qui servent de texte).

À relancer après toute modification du CSS de la page :  python3 outils/dnl-sombre/installer.py
"""
import os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
PAGE = os.path.join(RACINE, "dnl", "index.html")
sys.path.insert(0, ICI)
from generer import generate  # noqa: E402

TETE = ('<!-- sombre-tete:debut — mode clair / sombre (outils/dnl-sombre/installer.py) -->'
        '<script>(function(){var d=document.documentElement,m=null,q=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)");'
        'try{m=localStorage.getItem("dnl-mode")}catch(e){}'
        'function f(){var s=m==="sombre"||(m!=="clair"&&!!(q&&q.matches));d.setAttribute("data-theme",s?"dark":"light");'
        'var c=s?"#0B1221":"#F2ECDE";document.querySelectorAll(\'meta[name="theme-color"]\').forEach(function(t){t.setAttribute("content",c)});}'
        'f();document.addEventListener("DOMContentLoaded",f);'
        'if(q&&q.addEventListener)q.addEventListener("change",f);'
        'window.dnlMode=function(v){m=v;try{localStorage.setItem("dnl-mode",v)}catch(e){}'
        'd.classList.add("theme-fondu");f();setTimeout(function(){d.classList.remove("theme-fondu")},450);'
        'dispatchEvent(new CustomEvent("dnl-mode"));};})();</script>'
        '<!-- sombre-tete:fin -->')

A_TETE = re.compile(r'<!-- sombre-tete:debut.*?<!-- sombre-tete:fin -->', re.S)
A_BLOC = re.compile(r'\n?<!-- sombre:debut.*?<!-- sombre:fin -->', re.S)


def main():
    html = open(PAGE, encoding="utf-8").read()
    html = A_TETE.sub("", html)
    html = A_BLOC.sub("", html)
    # feuilles du site (sans le bloc sombre, déjà retiré)
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
    manuel = open(os.path.join(ICI, "manuel.css"), encoding="utf-8").read()
    genere = generate(css)
    bloc = ('\n<!-- sombre:debut — mode sombre (outils/dnl-sombre/ : manuel.css + règles générées) ; '
            'relancer installer.py après une modification du CSS -->\n<style id="sombre-skin">\n'
            + manuel.strip() + "\n/* ---- généré par outils/dnl-sombre/generer.py ---- */\n" + genere
            + "\n</style>\n<!-- sombre:fin -->")
    # en tête du <head>, juste après <meta charset>
    m = re.search(r'<meta charset="[^"]*">', html)
    assert m, "meta charset introuvable"
    html = html[:m.end()] + TETE + html[m.end():]
    ancre = "\n<!-- compte:debut"
    assert html.count(ancre) == 1, "ancre du bloc compte introuvable"
    html = html.replace(ancre, bloc + ancre)
    open(PAGE, "w", encoding="utf-8").write(html)
    print("mode sombre posé :", len(genere.splitlines()), "règles générées")


if __name__ == "__main__":
    main()
