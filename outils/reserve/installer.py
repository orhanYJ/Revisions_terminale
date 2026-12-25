"""Espace réservé dans les sites : pose en tête de page un petit bloc qui lit le drapeau `hub-reserve`
(posé par la page d'accueil quand le mot de passe de l'espace réservé a été donné, effacé par « Fermer l'espace réservé »).

Avec le drapeau : `window.RESERVE = true` et la classe `reserve` sur <html>.
Sans lui : tout élément marqué `class="reserve-seul"` est masqué (display:none), et les composants React
testent `window.RESERVE` avant d'afficher une partie réservée.

C'est un masquage, pas un chiffrement : le texte reste dans le code de la page et dans le dépôt.
Usage : python3 outils/reserve/installer.py   (rejouable ; nouveau site : l'ajouter à SITES)
"""
import os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITES = ["philo", "dnl", "svt", "pc", "acl-ecrit", "acl-lughnasa", "acl-bricklane", "acl-oral", "acl-oral-1984", "acl-oral-butler"]

BLOC = ('<!-- reserve:debut --><style>html:not(.reserve) .reserve-seul{display:none!important}</style>'
        '<script>(function(){var r=false;try{r=localStorage.getItem("hub-reserve")==="1"}catch(e){}'
        'window.RESERVE=r;if(r)document.documentElement.classList.add("reserve")})()</script><!-- reserve:fin -->')
MOTIF = re.compile(r"<!-- reserve:debut -->.*?<!-- reserve:fin -->", re.S)

def poser(chemin):
    t = open(chemin, encoding="utf-8").read()
    if MOTIF.search(t):
        n = MOTIF.sub(lambda m: BLOC, t)
    else:
        a = "<!-- leger:fin -->"
        if t.count(a) == 1:
            n = t.replace(a, a + BLOC)
        else:
            m = re.search(r"<head(\s[^>]*)?>", t)
            assert m, chemin
            n = t[:m.end()] + BLOC + t[m.end():]
    if n != t:
        open(chemin, "w", encoding="utf-8").write(n)
        return True
    return False

if __name__ == "__main__":
    for s in sys.argv[1:] or SITES:
        p = os.path.join(RACINE, s, "index.html")
        print(s, "posé" if poser(p) else "inchangé")
