"""Fiches de formules du chapitre 8, « Sens d'évolution spontanée d'un système chimique »."""
from fx_lib import F, P, CH

molL = 'mol·L<sup>−1</sup>'
SU = 'sans unité'
E = CH('e<sup>−</sup>')
A = CH('[A]'); B = CH('[B]'); Cc = CH('[C]'); Dd = CH('[D]')

CH8 = [
 ("Avancement", [
  dict(nom="Taux d'avancement final", st='savoir',
       eq='τ = ' + F('x<sub>f</sub>', 'x<sub>max</sub>'),
       d="τ = 1 : transformation totale, un réactif est épuisé ; τ &lt; 1 : transformation non totale, tous les réactifs et produits coexistent à l'état final.",
       g=[('τ', "taux d'avancement final", 'sans unité, souvent en %'), ('x<sub>f</sub>', 'avancement final, tiré d\'une mesure', 'mol'), ('x<sub>max</sub>', 'avancement maximal, si la transformation était totale', 'mol')],
       p="x<sub>max</sub> se calcule toujours comme si la transformation était totale, même quand elle ne l'est pas."),
  dict(nom="Concentration dans un mélange", st='rappel',
       eq='[X]<sub>i</sub> = ' + F('n(X)', 'V<sub>1</sub> + V<sub>2</sub>'),
       d="Après le mélange de deux solutions, chaque espèce occupe le volume total. À faire avant tout calcul de quotient initial.",
       g=[('n(X)', "quantité de l'espèce X apportée", 'mol'), ('V<sub>1</sub> + V<sub>2</sub>', 'volume total du mélange', 'L')]),
 ]),
 ("Équilibre et sens d'évolution", [
  dict(nom="Quotient de réaction", st='savoir',
       eq='Q<sub>r</sub> = ' + F(P(F(Cc, 'c°')) + '<sup>c</sup> × ' + P(F(Dd, 'c°')) + '<sup>d</sup>', P(F(A, 'c°')) + '<sup>a</sup> × ' + P(F(B, 'c°')) + '<sup>b</sup>'),
       d="Pour a A + b B ⇄ c C + d D en solution : produits au numérateur, réactifs au dénominateur, chacun à la puissance de son coefficient. Solides et solvant n'y figurent pas.",
       g=[('Q<sub>r</sub>', 'quotient de réaction', SU), ('[A], [B], [C], [D]', "concentrations à l'instant considéré", molL), ('a, b, c, d', 'coefficients stœchiométriques', SU), ('c°', 'concentration standard, 1 mol·L<sup>−1</sup>', molL)],
       p="Q<sub>r</sub> se rapporte à une équation écrite : dans l'autre sens, il devient son inverse."),
  dict(nom="Constante d'équilibre", st='savoir',
       eq='Q<sub>r,éq</sub> = K(T)',
       d="À l'équilibre, le quotient de réaction prend une valeur qui ne dépend que de la réaction et de la température, pas de la composition initiale.",
       g=[('Q<sub>r,éq</sub>', "quotient de réaction à l'équilibre", SU), ('K(T)', "constante d'équilibre à la température T", SU)],
       v=[("Transformation considérée comme totale :", 'K &gt; 10<sup>4</sup>'), ("Réaction écrite dans l'autre sens :", "constante 1/K")]),
  dict(nom="Critère d'évolution spontanée", st='savoir',
       eq='Q<sub>r</sub> &lt; K : sens direct<br>Q<sub>r</sub> &gt; K : sens indirect<br>Q<sub>r</sub> = K : équilibre',
       d="Un système évolue spontanément de façon que Q<sub>r</sub> se rapproche de K. On compare Q<sub>r,i</sub> à K pour prévoir le sens.",
       g=[('Q<sub>r,i</sub>', "quotient de réaction dans l'état initial", SU)],
       p="Le critère dit dans quel sens le système peut évoluer, pas à quelle vitesse.",
       o="Ajouter un réactif à l'équilibre fait passer Q<sub>r</sub> sous K : le système repart dans le sens direct."),
 ]),
]
