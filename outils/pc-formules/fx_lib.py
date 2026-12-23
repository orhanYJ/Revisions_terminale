"""Fiches de formules de physique-chimie (onglets « Toutes les formules » de pc/index.html).

Chaque relation devient une carte `article.fx` : nom, statut, relation écrite comme au tableau (vraies fractions,
variables en italique, espèces chimiques et points géométriques droits), ce qu'elle dit, grandeurs et unités.
Le style (`<style id="formules-css">`) est déjà dans la page ; ce module ne produit que le HTML.
Usage : from fx_lib import F, P, CH, bloc ; bloc(groupes) rend le contenu à placer entre <!--fx:debut--> et <!--fx:fin-->.
"""
import re

def F(n, d):
    return '<span class="frac"><span>%s</span><span>%s</span></span>' % (n, d)

def P(x, c='('):
    o, f = {'(': ('(', ')'), '|': ('|', '|'), '[': ('[', ']')}[c]
    return '<span class="pg">%s</span>%s<span class="pg">%s</span>' % (o, x, f)

def R(x):
    return '<span class="rad"><span class="rad-s">√</span><span class="rad-c">%s</span></span>' % x

def AL(x):
    return '<span class="al">%s</span>' % x

def SUM(i='i'):
    return '<span class="sum">Σ<sub>%s</sub></span>' % i

def CH(x):
    return '<span class="ch">%s</span>' % x

H3O = CH('[H<sub>3</sub>O<sup>+</sup>]')
HO = CH('[HO<sup>−</sup>]')
P10 = lambda e: '10<sup>%s</sup>' % e

DROIT = {'log', 'ln', 'tan', 'pH', 'pOH', 'pK', 'max', 'eau', 'mol', 'eV', 'mS', 'cm', 'dpH', 'dV', 'avec', 'ou', 'et', 'si', 'pour', 'mm', 'rad'}
GREC_MIN = 'αβγδεζηθικλμνξπρστυφχψωℓ'

def italique(html, droit=False):
    """Met en italique les lettres isolées (variables) hors indices, exposants et espèces chimiques."""
    if droit:
        return html
    out, prof, pile = [], 0, []
    for tok in re.split(r'(<[^>]+>)', html):
        if tok.startswith('<'):
            t = tok.lower()
            if re.match(r'<(sub|sup)\b', t): prof += 1
            elif re.match(r'</(sub|sup)>', t): prof -= 1
            elif t.startswith('<span'): pile.append('class="ch"' in t)
            elif t.startswith('</span'): pile.pop()
            out.append(tok); continue
        if prof > 0 or any(pile) or not tok:
            out.append(tok); continue
        def rep(m):
            w = m.group(0); base = w.replace('′', '')
            if w in DROIT: return w
            if len(base) == 1 and (base.isascii() and base.isalpha() or base in GREC_MIN):
                return '<i>%s</i>' % w
            return w
        out.append(re.sub(r"[A-Za-zα-ωℓ][A-Za-zα-ωℓ]*′?", rep, tok))
    return ''.join(out)

ST = {
    'savoir': 'À connaître', 'demo': 'À savoir établir', 'rappel': 'Rappel', 'donnee': "Donnée par l'énoncé",
    'mesure': 'Mesure et incertitude', 'conv': 'Conversion', 'outil': 'Outil de maths', 'exo': 'Vu en exercice',
    'methode': 'Méthode', 'hp': 'Hors programme',
}

def carte(c):
    h = ['<article class="fx">']
    h.append('<div class="fx-h"><h4 class="fx-nom">%s</h4><span class="fx-st fx-st-%s">%s</span></div>' % (c['nom'], c['st'], ST[c['st']]))
    h.append('<div class="fx-eq">%s</div>' % italique(c['eq'], c.get('droit', False)))
    if c.get('d'): h.append('<p class="fx-d">%s</p>' % c['d'])
    if c.get('g'):
        h.append('<ul class="fx-g">')
        for s, n, u in c['g']:
            h.append('<li><span class="fx-s">%s</span><span class="fx-n">%s</span><span class="fx-u">%s</span></li>' % (italique(s), n, u))
        h.append('</ul>')
    for lab, e in c.get('v', []):
        h.append('<p class="fx-v"><span class="fx-vl">%s</span> <span class="fx-in">%s</span></p>' % (lab, italique(e)))
    if c.get('p'): h.append('<p class="fx-p">%s</p>' % c['p'])
    if c.get('o'): h.append('<p class="fx-o">%s</p>' % c['o'])
    h.append('</article>')
    return ''.join(h)

def bloc(groupes):
    h = ['<p class="fx-intro">« À connaître » : à savoir par cœur ; « À savoir établir » : la démonstration peut être demandée</p>']
    for titre, cartes in groupes:
        h.append('<h3 class="fx-gr">%s</h3>' % titre)
        h.append('<div class="fx-grille">')
        h.extend(carte(c) for c in cartes)
        h.append('</div>')
    return '\n'.join(h) + '\n'
