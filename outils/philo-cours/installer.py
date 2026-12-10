"""Pose le cours public de philo (vitrine.js, vitrine.css) dans philo/index.html. Rejouable.

Sans l'espace réservé (window.RESERVE), la page de philo n'affiche que ce qui a été vu en classe :
accueil, chapitres, index des notions, textes étudiés (vues v-home, v-cours, v-notions, v-textes).
Le contenu vient de outils/philo-cours/ch1-liberte-transcription.md.

    python3 outils/philo-cours/installer.py
"""
import os, re

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGE = os.path.join(RACINE, "philo", "index.html")
ICI = os.path.dirname(os.path.abspath(__file__))

js = open(os.path.join(ICI, "vitrine.js"), encoding="utf-8").read().strip()
css = open(os.path.join(ICI, "vitrine.css"), encoding="utf-8").read().strip()
h = open(PAGE, encoding="utf-8").read()

def bloc(h, debut, fin, contenu, ancre):
    if debut in h:
        i, j = h.index(debut), h.index(fin) + len(fin)
        return h[:i] + debut + "\n" + contenu + "\n" + fin + h[j:]
    assert h.count(ancre) == 1, ancre
    return h.replace(ancre, debut + "\n" + contenu + "\n" + fin + "\n" + ancre)

h = bloc(h, "/*cours-public:debut*/", "/*cours-public:fin*/", js, "/* Vitrine (09/12/2026)")
h = bloc(h, '<style id="cours-public">', "</style><!--cours-public-->", css, "<!-- retour:debut")

# Branchement dans App (une seule fois)
REMPL = [
    ('useState(VITRINE?"m-expl":"home");', 'useState(VITRINE?"v-home":"home");const[cible,setCible]=useState(null);'),
    ('const go=v=>{if(VITRINE)v="m-expl";setView(v);', 'const go=(v,c)=>{if(VITRINE&&!/^v-/.test(v))v="v-home";setCible(c||null);setView(v);'),
    ("const NavList=()=>VITRINE?null:", "const NavList=()=>VITRINE?React.createElement(VitrineNav,{view:view,go:go}):"),
    ('view==="home"&&/*#__PURE__*/React.createElement(Home,{go:go})', '!VITRINE&&view==="home"&&/*#__PURE__*/React.createElement(Home,{go:go})'),
    ('VITRINE&&React.createElement("div",{className:"inner"},React.createElement("div",{className:"eyebrow"},"Philosophie"),React.createElement("h1",{className:"h-notion"},"En travaux"))',
     "VITRINE&&React.createElement(Vitrine,{view:view,go:go,cible:cible})"),
    ("/* Vitrine (09/12/2026) : sans l'espace réservé (window.RESERVE), tout le site est masqué : une page « En travaux » (09/12/2026). Pour tout rouvrir : PHILO_VITRINE=false. */",
     "/* Vitrine (09/12/2026, puis 10/12/2026) : sans l'espace réservé (window.RESERVE), seul le cours public (COURS_PUBLIC, ce qui a été vu en classe) s'affiche. Pour tout rouvrir : PHILO_VITRINE=false. */"),
]
for a, b in REMPL:
    if b in h:
        continue
    assert h.count(a) == 1, a[:80]
    h = h.replace(a, b)

open(PAGE, "w", encoding="utf-8").write(h)
print("cours public posé dans philo/index.html")
