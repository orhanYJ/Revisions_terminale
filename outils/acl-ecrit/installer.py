"""Outils communs aux trois sites d'ACL écrit (acl-ecrit, acl-lughnasa, acl-bricklane), posés dans les pages :

- mode sombre (les trois) : bloc <!-- acl-sombre:debut --> … <!-- acl-sombre:fin --> dans le <head>, après la feuille
  principale (sombre.css + sombre.js en ligne ; qcm.css en plus dans les deux œuvres), et bouton #btn-mode
  dans la barre d'outils, après #btn-search ; réglage gardé sur l'appareil (localStorage « acl-ecrit-mode ») ;
- QCM d'œuvre (Lughnasa, Brick Lane) : bloc <!-- acl-qcm:debut --> … <!-- acl-qcm:fin --> avant </body>
  (données de qcm_<œuvre>.py en JSON, moteur qcm.js) ; le volet qui l'accueille (<div class="qcm" data-qcm=…>)
  est posé une fois dans la page (Lughnasa : S'entraîner › QCM ; Brick Lane : pages/bricklane-entrainement.html) ;
- Brick Lane : volet « Personnages » (pages/bricklane-personnages.html) et onglet « S'entraîner »
  (pages/bricklane-entrainement.html), posés une fois ; ensuite on les modifie dans la page elle-même.

Rejouable : python3 outils/acl-ecrit/installer.py (contrôle la forme des QCM, puis monte le cache du sw.js
de chaque site modifié)."""
import importlib.util, json, os, re, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
SITES = ["acl-ecrit", "acl-lughnasa", "acl-bricklane"]
OEUVRES = {"acl-lughnasa": "qcm_lughnasa", "acl-bricklane": "qcm_bricklane"}

BOUTON = ('<button id="btn-mode" type="button" title="Mode sombre" aria-label="Mode sombre"><span class="ico">'
          '<svg class="i-lune" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14.5 2.5a9.5 9.5 0 1 0 7 15.9 8 8 0 0 1-7-15.9z"/></svg>'
          '<svg class="i-soleil" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="currentColor"/>'
          '<path stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M12 2.5v2.6M12 18.9v2.6M2.5 12h2.6M18.9 12h2.6M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/></svg>'
          '</span><span class="lbl">Sombre</span></button>')

VOLET_QCM_LUGHNASA = (
    '<div class="pane" id="entrainement-qcm" data-route="entrainement/qcm" data-fr="QCM sur la pièce" data-en="Quiz on the play">\n'
    '<h2 data-lang="fr">QCM sur la pièce</h2><h2 data-lang="en">Quiz on the play</h2>\n'
    '  <div class="qcm" data-qcm="acl-lughnasa"></div>\n'
    '</div>\n')


def lire(p):
    return open(p, encoding="utf-8").read()


def ecrire(p, t):
    open(p, "w", encoding="utf-8").write(t)


def module(nom):
    spec = importlib.util.spec_from_file_location(nom, os.path.join(ICI, nom + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def donnees(nom):
    out = []
    for i, qen, qfr, en, fr, xen, xfr in module(nom).Q:
        out.append({"id": i, "q": {"fr": qfr, "en": qen}, "ok": {"fr": fr[0], "en": en[0]},
                    "ko": [{"fr": f, "en": e} for e, f in zip(en[1:], fr[1:])], "x": {"fr": xfr, "en": xen}})
    return json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def remplacer_bloc(t, nom, bloc, avant):
    motif = re.compile(r"<!-- %s:debut -->.*?<!-- %s:fin -->\n?" % (nom, nom), re.S)
    if motif.search(t):
        return motif.sub(lambda m: bloc, t, count=1)
    assert t.count(avant) == 1, (nom, avant)
    i = t.index(avant)
    return t[:i] + bloc + t[i:]


def une_fois(t, ancre, ajout, deja, apres=True):
    """Insère « ajout » avant ou après « ancre » (unique), sauf si « deja » est déjà dans la page."""
    if deja in t:
        return t
    assert t.count(ancre) == 1, ancre
    i = t.index(ancre) + (len(ancre) if apres else 0)
    return t[:i] + ajout + t[i:]


def main():
    if subprocess.call([sys.executable, os.path.join(ICI, "verifier_qcm.py")]) != 0:
        sys.exit("QCM refusé : corriger qcm_*.py")
    css_sombre = lire(os.path.join(ICI, "sombre.css")).strip()
    js_sombre = lire(os.path.join(ICI, "sombre.js")).strip()
    css_qcm = lire(os.path.join(ICI, "qcm.css")).strip()
    js_qcm = lire(os.path.join(ICI, "qcm.js")).strip()
    for site in SITES:
        ip = os.path.join(RACINE, site, "index.html")
        t = lire(ip)
        avant = t
        css = css_sombre + ("\n" + css_qcm if site in OEUVRES else "")
        tete = ("<!-- acl-sombre:debut -->\n<style id=\"acl-sombre\">\n" + css + "\n</style>\n<script>\n" + js_sombre +
                "\n</script>\n<!-- acl-sombre:fin -->\n")
        t = remplacer_bloc(t, "acl-sombre", tete, "<noscript>")
        t = une_fois(t, '<span class="lbl">Rechercher</span></button>', BOUTON, 'id="btn-mode"')
        if site == "acl-lughnasa":
            t = une_fois(t, '<div class="pane reserve-seul" id="entrainement-paires"', VOLET_QCM_LUGHNASA,
                         'id="entrainement-qcm"', apres=False)
        if site == "acl-bricklane":
            # le volet Personnages se range à la fin de la section « Le roman »
            t = une_fois(t, '</section>\n<section class="area" data-route="chapitres"',
                         lire(os.path.join(ICI, "pages", "bricklane-personnages.html")), 'id="roman-personnages"', apres=False)
            t = une_fois(t, '<section class="area reserve-seul" data-route="enjeux"',
                         lire(os.path.join(ICI, "pages", "bricklane-entrainement.html")), 'id="entrainement-sujets"', apres=False)
            t = une_fois(t, '<button data-route="citations" data-fr="Citations" data-en="Quotations">Citations</button>',
                         '\n      <button data-route="entrainement" data-fr="S\'entraîner" data-en="Practice">S\'entraîner</button>',
                         '<button data-route="entrainement"')
        if site in OEUVRES:
            corps = ("<!-- acl-qcm:debut -->\n<script type=\"application/json\" id=\"qcm-data\">" + donnees(OEUVRES[site]) +
                     "</script>\n<script>\n" + js_qcm + "\n</script>\n<!-- acl-qcm:fin -->\n")
            t = remplacer_bloc(t, "acl-qcm", corps, "</body>")
        if t != avant:
            ecrire(ip, t)
            sp = os.path.join(RACINE, site, "sw.js")
            sw = lire(sp)
            sw2 = re.sub(r"(CACHE = ['\"][a-z0-9-]+?-v)(\d+)", lambda x: x.group(1) + str(int(x.group(2)) + 1), sw, count=1)
            assert sw2 != sw, sp
            ecrire(sp, sw2)
        print("%s : %s" % (site, "mis à jour" if t != avant else "inchangé"))


if __name__ == "__main__":
    main()
