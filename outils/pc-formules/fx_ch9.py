"""Fiches de formules du chapitre 9, « Force des acides et des bases »."""
from fx_lib import F, P, CH

molL = 'mol·L<sup>−1</sup>'
SU = 'sans unité'
H3O = CH('[H<sub>3</sub>O<sup>+</sup>]')
HO = CH('[HO<sup>−</sup>]')
AH = CH('[AH]'); A = CH('[A<sup>−</sup>]')

CH9 = [
 ("Rappels", [
  dict(nom="Le pH", st='rappel',
       eq='pH = −log' + P(F(H3O, 'c°')),
       d="Le pH compte, signe changé, l'exposant de la concentration en ions oxonium.",
       g=[(H3O, 'concentration en ions oxonium', molL), ('c°', 'concentration standard, 1 mol·L<sup>−1</sup>', molL)],
       v=[("Dans l'autre sens :", H3O + ' = c° × 10<sup>−pH</sup>')]),
  dict(nom="Taux d'avancement final", st='rappel',
       eq='τ = ' + F('x<sub>f</sub>', 'x<sub>max</sub>'),
       d="τ = 1 : transformation totale (acide ou base fort) ; τ &lt; 1 : transformation non totale, qui aboutit à un équilibre (acide ou base faible).",
       g=[('τ', "taux d'avancement final", 'sans unité, souvent en %'), ('x<sub>f</sub>', 'avancement final', 'mol'), ('x<sub>max</sub>', 'avancement maximal', 'mol')]),
 ]),
 ("Acides et bases dans l'eau", [
  dict(nom="Acide fort de concentration c", st='savoir',
       eq=H3O + ' = c<br>pH = −log' + P(F('c', 'c°')),
       d="La réaction de l'acide avec l'eau est totale : chaque molécule apportée a donné un ion oxonium. Acide chlorhydrique à 1,0 × 10<sup>−2</sup> mol·L<sup>−1</sup> : pH = 2,0.",
       g=[('c', "concentration apportée en acide", molL)],
       p="Pour un acide faible, pH &gt; −log c : c'est le critère pour savoir si un acide est fort."),
  dict(nom="Base forte de concentration c", st='savoir',
       eq=HO + ' = c<br>pH = 14 + log' + P(F('c', 'c°')),
       d="La réaction de la base avec l'eau est totale ; avec K<sub>e</sub>, [H<sub>3</sub>O<sup>+</sup>] = K<sub>e</sub>/c. Soude à 1,0 × 10<sup>−2</sup> mol·L<sup>−1</sup> : pH = 12,0.",
       g=[('c', "concentration apportée en base", molL)],
       o="À 25 °C."),
  dict(nom="Acide faible : avancement final", st='methode',
       eq='K<sub>A</sub> = ' + F('x<sup>2</sup>', 'c − x') + '<br>x<sup>2</sup> + K<sub>A</sub>·x − K<sub>A</sub>·c = 0',
       d="Pour 1 L d'acide faible de concentration c, x = [H<sub>3</sub>O<sup>+</sup>] = [A<sup>−</sup>] à l'équilibre ; on garde la racine positive, puis τ = x / c. Acide éthanoïque à 1,0 × 10<sup>−2</sup> mol·L<sup>−1</sup> : τ = 4,1 %.",
       g=[('x', 'avancement final volumique', molL), ('c', 'concentration apportée', molL), ('K<sub>A</sub>', "constante d'acidité", SU)],
       p="Autoprotolyse de l'eau négligée : valable tant que le pH reste loin de 7."),
 ]),
 ("Constantes d'équilibre", [
  dict(nom="Constante d'acidité", st='savoir',
       eq='K<sub>A</sub> = ' + F(H3O + '<sub>éq</sub> × ' + A + '<sub>éq</sub>', AH + '<sub>éq</sub> × c°'),
       d="Constante de la réaction de l'acide du couple AH/A<sup>−</sup> avec l'eau, AH + H<sub>2</sub>O ⇄ A<sup>−</sup> + H<sub>3</sub>O<sup>+</sup>. Elle ne dépend que de la température. L'eau, solvant, n'y figure pas.",
       g=[('K<sub>A</sub>', "constante d'acidité", SU), (H3O + '<sub>éq</sub>', 'concentration en ions oxonium à l\'équilibre', molL), (A + '<sub>éq</sub>', 'concentration de la forme basique', molL), (AH + '<sub>éq</sub>', 'concentration de la forme acide', molL), ('c°', 'concentration standard, 1 mol·L<sup>−1</sup>', molL)]),
  dict(nom="pK<sub>A</sub>", st='savoir',
       eq='pK<sub>A</sub> = −log K<sub>A</sub><br>K<sub>A</sub> = 10<sup>−pK<sub>A</sub></sup>',
       d="Plus le pK<sub>A</sub> est petit, plus l'acide du couple est fort ; plus il est grand, plus la base est forte. Dans l'eau : entre 0 et 14.",
       g=[('pK<sub>A</sub>', 'opposé du logarithme de K<sub>A</sub>', SU)],
       o="Acide éthanoïque 4,76 ; acide méthanoïque 3,75 ; ion ammonium 9,25."),
  dict(nom="Produit ionique de l'eau", st='savoir',
       eq='K<sub>e</sub> = ' + F(H3O + '<sub>éq</sub> × ' + HO + '<sub>éq</sub>', '(c°)<sup>2</sup>') + ' = 1,0 × 10<sup>−14</sup>',
       d="Constante de l'autoprotolyse de l'eau, 2 H<sub>2</sub>O ⇄ H<sub>3</sub>O<sup>+</sup> + HO<sup>−</sup>, à 25 °C, valable dans toute solution aqueuse. pK<sub>e</sub> = 14,0.",
       g=[('K<sub>e</sub>', "produit ionique de l'eau", SU), (HO + '<sub>éq</sub>', 'concentration en ions hydroxyde', molL)],
       v=[("Couples de l'eau :", CH('H<sub>3</sub>O<sup>+</sup>/H<sub>2</sub>O') + ' pK<sub>A</sub> = 0 ; ' + CH('H<sub>2</sub>O/HO<sup>−</sup>') + ' pK<sub>A</sub> = 14')]),
 ]),
 ("pH, pK<sub>A</sub> et prédominance", [
  dict(nom="Relation entre pH et pK<sub>A</sub>", st='demo',
       eq='pH = pK<sub>A</sub> + log' + P(F(A + '<sub>éq</sub>', AH + '<sub>éq</sub>')),
       d="Se démontre en prenant le logarithme de K<sub>A</sub>. pH = pK<sub>A</sub> : les deux formes ont la même concentration ; pH &lt; pK<sub>A</sub> : AH prédomine ; pH &gt; pK<sub>A</sub> : A<sup>−</sup> prédomine.",
       g=[('pH', 'pH de la solution', SU), ('pK<sub>A</sub>', 'du couple AH/A<sup>−</sup>', SU)],
       v=[("Forme majoritaire :", 'AH si pH &lt; pK<sub>A</sub> − 1 ; A<sup>−</sup> si pH &gt; pK<sub>A</sub> + 1')]),
  dict(nom="Diagramme de distribution", st='savoir',
       eq='%A<sup>−</sup> = ' + F('100', '1 + 10<sup>pK<sub>A</sub> − pH</sup>') + '<br>%AH = 100 − %A<sup>−</sup>',
       d="Les deux courbes se croisent à 50 % pour pH = pK<sub>A</sub> : c'est ainsi qu'on lit un pK<sub>A</sub>.",
       g=[('%A<sup>−</sup>, %AH', 'pourcentages des deux formes', '%')],
       o="Programme Python du tracé : fiche 7."),
  dict(nom="Zone de virage d'un indicateur coloré", st='savoir',
       eq='pK<sub>A</sub> − 1 &nbsp;≤&nbsp; pH &nbsp;≤&nbsp; pK<sub>A</sub> + 1',
       d="Entre ces deux valeurs, on voit la teinte sensible (mélange des deux couleurs). Pour un titrage, on choisit l'indicateur dont la zone de virage est dans le saut de pH.",
       g=[('pK<sub>A</sub>', "du couple HInd/Ind<sup>−</sup> de l'indicateur", SU)],
       o="Bleu de bromothymol : pK<sub>A</sub> ≈ 7,1, jaune puis vert puis bleu."),
  dict(nom="Solution tampon, demi-équivalence", st='savoir',
       eq='pH ≈ pK<sub>A</sub><br>V = ' + F('V<sub>E</sub>', '2') + ' : pH = pK<sub>A</sub>',
       d="Un mélange d'acide faible et de sa base conjuguée en concentrations voisines a un pH proche du pK<sub>A</sub>, qui varie peu par ajout modéré d'acide, de base ou par dilution. À la demi-équivalence d'un titrage d'acide faible par une base forte, [A<sup>−</sup>] = [AH].",
       g=[('V<sub>E</sub>', "volume versé à l'équivalence", 'mL')]),
 ]),
]
