"""Cartes « Par cœur » de la SVT, tirées de svt/index.html (« Le Vif du sujet »).

Une unité de l'appli = une page publiée du site (t1u1, t1u2, t1u2b, t1u3, t2, t2b, t3, t3b, t4 :
le thème 1, partie A ; une page sans cours, comme la géologie t5-t6, ne donne aucune carte).
Trois sortes de cartes par page :
- les définitions, lues dans les constantes du site : VOCAB (mots de la page, champ « u ») et quelques
  termes du GLOSSAIRE qui servent dans la page (GLOSSAIRE_PAGE) ; terme -> définition, et l'envers ;
  le détail vient de la rubrique « Où ça intervient » du glossaire quand elle concerne bien la page ;
- les questions détaillées à points clés (CARTES ci-dessous, champ « pts ») : exemples et mécanismes,
  rédigés d'après le texte de la page et ses corrections, sans rien y ajouter ;
- des cartes « exemple -> ce qu'il montre » (groupe « exemple », pour le QCM et l'exercice « relier »),
  des cartes « à savoir » (formules, conventions) et les phrases « à retenir » (citation à trous).
Les cartes rédigées à la main ne suivent pas le site toutes seules : si une page change, les relire ici.
Une page nouvellement publiée reçoit d'office ses définitions (VOCAB) ; ses questions détaillées sont à écrire.
"""
import json, re, subprocess
from commun import paquets

NOM = "SVT"
SOURCE = "svt/index.html"

CONFIG = {
    "couleurs": {
        "fond": "var(--panel, #FFFDF8)", "fond2": "var(--paper, #F7F4EC)",
        "encre": "var(--ink, #17281E)", "encre2": "var(--ink-2, #5E7263)", "trait": "var(--ink-3, #8A9B8C)",
        "acc": "var(--leaf, #2F7D52)", "acc-fonce": "var(--leaf-2, #1F5C3B)", "sur-acc": "var(--panel, #FFFDF8)",
        "vert": "var(--leaf-2, #1F5C3B)", "rouge": "var(--pq-rouge, #A8452B)",
    },
    "polices": {"texte": "var(--sans, system-ui, sans-serif)", "titre": "var(--serif, Georgia, serif)"},
    # le bouton se pose dans l'en-tête, juste après le champ de recherche ; icône seule sur téléphone
    "bouton": {"apres": "header.top .searchwrap", "classe": "iconbtn pq-svt", "libelle": "Par cœur",
               "flottant": "right:16px;bottom:96px"},
    "css_hote": (
        # écriture manuscrite des étiquettes de l'appli (police de la vidéo, chargée seulement à l'ouverture)
        '@font-face{font-family:"PQ Caveat";src:url("serie/fonts/caveat-700-latin.woff2") format("woff2");font-weight:700;font-display:swap}'
        '@font-face{font-family:"PQ Caveat";src:url("serie/fonts/caveat-500-latin.woff2") format("woff2");font-weight:500;font-display:swap}'
        ':root{--pq-rouge:#A8452B;--pq-epingle:#B8452E;--pq-scotch:rgba(212,222,150,.62);--pq-ombre:rgba(40,52,30,.16)}'
        'html[data-theme="dark"]{--pq-rouge:#EFA086;--pq-epingle:#E0745A;--pq-scotch:rgba(150,170,70,.42);--pq-ombre:rgba(0,0,0,.42)}'
        # bouton de l'en-tête : un iconbtn du site ; le libellé n'apparaît qu'en grand écran
        "header.top .pq-ouvrir{position:relative;color:var(--leaf-2)}"
        "header.top .pq-ouvrir svg{width:18px;height:18px}"
        "header.top .pq-ouvrir>span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}"
        "html[data-theme=\"dark\"] header.top .pq-ouvrir{color:var(--leaf)}"
        "header.top .pq-ouvrir .pq-pastille{top:-5px;right:-6px;background:var(--leaf);color:var(--panel);box-shadow:0 0 0 2px var(--paper)}"
        "@media (min-width:1001px){header.top .pq-ouvrir{width:auto;display:inline-flex;align-items:center;gap:7px;padding:0 14px 0 12px;font:600 14px/1 var(--sans)}"
        "header.top .pq-ouvrir>span{position:static;width:auto;height:auto;clip:auto;overflow:visible}}"
        # téléphone : le champ de recherche devient une loupe (≤ 440 px), puis disparaît (≤ 400 px) :
        # la recherche reste dans la barre du bas (« Recherche »), Ctrl+K et « / »
        "@media (max-width:440px){header.top .searchwrap{flex:0 0 38px;max-width:38px}"
        "header.top #q{padding:0;color:transparent;height:38px;border-radius:13px}"
        "header.top .searchwrap svg{left:50%;transform:translate(-50%,-50%)}}"
        "@media (max-width:400px){header.top .searchwrap{display:none}header.top .pq-ouvrir{margin-left:auto}}"
        # liens « Apprendre ce chapitre par cœur » : une étiquette de spécimen épinglée sur la page
        ".pq-lien.pq-lien{position:relative;margin:16px 0 18px;padding:13px 16px 13px 14px;border:1px solid color-mix(in srgb,var(--ink) 14%,transparent);"
        "border-radius:6px;background:var(--panel);color:var(--ink);font-family:var(--sans);font-weight:600;"
        "box-shadow:0 1px 2px var(--pq-ombre),0 10px 22px -14px var(--pq-ombre);transform:rotate(-.4deg);transition:transform .2s,box-shadow .2s}"
        ".pq-lien.pq-lien:hover{transform:rotate(0) translateY(-1px);box-shadow:0 2px 4px var(--pq-ombre),0 14px 26px -14px var(--pq-ombre)}"
        ".pq-lien.pq-lien:active{transform:scale(.99)}"
        ".pq-lien.pq-lien::before{content:\"\";position:absolute;left:50%;top:-6px;width:10px;height:10px;border-radius:50%;"
        "background:radial-gradient(circle at 35% 35%,#fff8 0 18%,var(--pq-epingle) 24%);box-shadow:0 2px 3px var(--pq-ombre)}"
        ".pq-lien.pq-lien .pq-i{border-radius:50% 8% 50% 8%;background:var(--leaf);color:var(--panel)}"
        ".pq-lien.pq-lien small{font-weight:400;color:var(--ink-2);opacity:1}"
        "section.revbloc .pq-lien.pq-lien{margin-top:12px}"
        "@media (prefers-reduced-motion:reduce){.pq-lien.pq-lien{transition:none}}"
    ),
    "skin": "svt",
}

# --------------------------------------------------------------------------------------------
# Lecture des constantes JS du site (TERMINALE, VOCAB, GLOSSAIRE) par Node
# --------------------------------------------------------------------------------------------
_NODE = r"""
const vm = require('vm');
let html = ''; process.stdin.on('data', d => html += d); process.stdin.on('end', () => {
  const out = {};
  for (const name of JSON.parse(process.argv[1])) {
    const i = html.indexOf('const ' + name + ' =');
    if (i < 0) throw new Error('constante absente : ' + name);
    const re = /;\s*\n/g; re.lastIndex = i; let m, ok = false;
    while ((m = re.exec(html))) {
      try { const ctx = {}; vm.createContext(ctx);
        vm.runInContext(html.slice(i, m.index + 1).replace('const ' + name, 'this.' + name), ctx);
        out[name] = ctx[name]; ok = true; break;
      } catch (e) { if (!(e instanceof SyntaxError)) throw e; }
    }
    if (!ok) throw new Error('constante illisible : ' + name);
  }
  process.stdout.write(JSON.stringify(out));
});
"""


def _constantes(html, noms):
    r = subprocess.run(["node", "-e", _NODE, json.dumps(noms)], input=html, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError("lecture des constantes de svt/index.html : " + r.stderr[-600:])
    return json.loads(r.stdout)


def _sans(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


def _norm(s):
    import unicodedata
    s = unicodedata.normalize("NFD", _sans(s).lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def _phrase1(d):
    """Première phrase d'une définition, si elle est assez courte pour l'exercice « relier »."""
    m = re.match(r"(.+?[.!?])(\s|$)", _sans(d))
    p = m.group(1) if m else _sans(d)
    return p if len(p) <= 110 else None


# --------------------------------------------------------------------------------------------
# Les pages, leurs titres courts
# --------------------------------------------------------------------------------------------
COURT = {
    "t1u1": "Ch. 1 · Clones et mitose",
    "t1u2": "Ch. 1 · Méiose et brassages",
    "t1u2b": "Ch. 1 · Accidents de la méiose",
    "t1u3": "Ch. 1 · Séquençage de l'ADN",
    "t2": "Ch. 2 · Transferts horizontaux",
    "t2b": "Ch. 2 · Endosymbioses",
    "t3": "Ch. 3 · Hardy-Weinberg",
    "t3b": "Ch. 3 · Forces évolutives et espèce",
    "t4": "Ch. 4 · Diversité non génétique",
}

# Rubrique « Où ça intervient » du glossaire reprise en détail d'une définition de VOCAB :
# seulement quand elle parle bien du contenu de ces pages (pas des fiches de Première).
PLACE_OK = {
    "sous-clone", "somatique", "germinale", "meiose", "brassage-interchromosomique", "brassage-intrachromosomique",
    "fecondation", "crossing-over", "test-cross", "recombine", "genes-lies", "famille-multigenique", "trisomie",
    "monosomie", "non-disjonction", "translocation", "crossing-over-inegal", "duplication", "transposition",
    "homologie", "avantage-selectif", "remaniement", "speciation", "transformation", "conjugaison", "plasmide",
    "transgenese", "facteur-transformant", "adn-t", "vecteur", "plasmide-recombinant", "ogm", "retrovirus",
    "transcription-inverse", "syncytine", "endosymbiose", "autotrophe", "heterotrophe", "chloroplaste",
    "mitochondrie", "cyanobacterie", "frequence-allelique", "hardy-weinberg", "panmixie", "derive-genetique",
    "effet-fondateur", "valeur-selective", "pression-selection", "parasitisme", "phenotype-etendu",
}
# Termes du glossaire absents de VOCAB mais qui servent dans la page (une carte chacun)
GLOSSAIRE_PAGE = {
    "t1u1": ["evolution-clonale", "heterogeneite-tumorale", "p53", "tert", "sequence-codante", "apoptose",
             "point-de-controle", "mutagene", "reparation"],
    "t1u2": ["homologues", "lignee-pure", "hybridation", "bivalent", "chiasma", "genes-independants", "parental",
             "codominance"],
    "t1u2b": ["deletion", "amniocentese"],
    "t2": ["resistance"],
    "t2b": ["rubisco", "arn-16s"],
    "t3b": ["denisova"],
}

# --------------------------------------------------------------------------------------------
# Cartes rédigées d'après le texte de chaque page
#   P = question détaillée à points clés ; E = exemple -> ce qu'il montre ;
#   S = à savoir (carte de tête) ; C = phrase à retenir (citation à trous)
# --------------------------------------------------------------------------------------------
def P(partie, cle, q, r, pts, x=None):
    return partie, {"k": cle, "t": "Explique", "q": q, "qq": "Explique, avec les points clés.", "r": r, "pts": pts, **({"x": x} if x else {})}


def E(partie, cle, q, r, x=None):
    c = {"k": cle, "t": "Exemple", "q": q, "qq": "Que montre cet exemple ?", "r": r, "g": "exemple", **({"x": x} if x else {})}
    if cle in RELIER:   # versions courtes pour l'exercice « relier » : l'exemple <-> ce qu'il montre
        c["qc"], c["rc"] = RELIER[cle]
    return partie, c


RELIER = {
    "autogreffe": ("Autogreffe de peau cultivée", "Un clone porte les mêmes marqueurs du « soi »"),
    "pando": ("Pando, les peupliers de l'Utah", "Un seul individu cloné, qui partage par ses racines"),
    "levure-ade2": ("Secteur blanc d'une colonie de levures ade2", "Un sous-clone né d'une mutation"),
    "souris-tache": ("Tache sur la souris seule, ou chez ses descendants", "Mutation somatique ou germinale"),
    "drosophiles-liees": ("Test-cross : 82,5 % parentaux, 17,5 % recombinés", "Gènes partiellement liés"),
    "drosophiles-independantes": ("Test-cross : quatre classes proches de 25 %", "Gènes indépendants"),
    "ex-griffith": ("Pneumocoques R vivants + S tués : la souris meurt", "Transformation : un facteur transformant"),
    "ex-syncytine": ("Syncytine 1 et protéine du virus MSRV : 87 %", "Gène viral acquis par transfert horizontal"),
    "ex-agrobacterium": ("La galle d'une plante infectée par Agrobacterium", "Transgenèse naturelle"),
    "ex-amibe": ("Une amibe qui phagocyte une bactérie", "Une bactérie phagocytée n'est pas toujours digérée"),
    "ex-buri": ("Les 107 populations de drosophiles de Buri", "Dérive génétique"),
    "ex-amish": ("Le syndrome d'Ellis-van Creveld chez les Amish", "Effet fondateur"),
    "ex-culex": ("L'allèle AceR de Culex pipiens", "Sélection naturelle par l'insecticide"),
    "ex-phalene": ("La phalène du bouleau noire", "Sélection naturelle par les prédateurs"),
    "ex-papillons": ("Mâle et femelle de papillon d'aspect très différent", "Limite du critère phénotypique"),
    "ex-fourmis": ("Formica lugubris et Formica paralugubris", "Critère moléculaire de l'espèce"),
    "ex-roscoff": ("Le ver de Roscoff et ses micro-algues", "Mutualisme"),
    "ex-gammare": ("Le gammare attiré par la lumière", "Parasitisme"),
    "ex-phrygane": ("Le fourreau de la larve de phrygane", "Phénotype étendu"),
    "ex-oisillon": ("L'oisillon isolé de ses congénères", "Un chant qui n'est pas inné"),
    "ex-baleines": ("Le chant des baleines à bosse", "Transmission culturelle entre populations"),
}


def S(partie, cle, q, r, x=None, qq="La réponse ?", t="À savoir", g=None):
    return partie, {"k": cle, "t": t, "q": q, "qq": qq, "r": r, **({"x": x} if x else {}), **({"g": g} if g else {})}


def C(partie, cle, q, r, cit):
    return partie, {"k": cle, "t": "À retenir", "q": q, "qq": "Complète la phrase à retenir.", "r": r, "cit": cit}


CARTES = {
    # ---------------------------------------------------------------- chapitre 1, unité 1
    "t1u1": [
        P("Le clone et ses fonctions", "fonctions-clones",
          "À quoi servent les clones cellulaires ? Cite les cinq fonctions du vivant qu'ils assurent.",
          "Une seule mécanique, la mitose, rend possibles cinq fonctions :",
          ["la <b>croissance</b> des tissus : l'organisme grandit parce que ses cellules se copient",
           "la <b>régénération</b> des tissus lésés : cicatrisation, renouvellement des cellules intestinales",
           "la <b>reproduction asexuée</b> des végétaux et des bactéries (plants issus d'un même tubercule de pomme de terre)",
           "la <b>défense immunitaire</b> : le lymphocyte qui reconnaît l'antigène se multiplie à l'identique",
           "le <b>partage et la collaboration</b> entre cellules d'un même organisme (Pando : racines communes)"],
          "Les cellules d'un clone peuvent rester jointives (un tissu : épiderme, épithélium intestinal) ou se séparer (lymphocytes B issus d'un même lymphocyte activé) : la différence est spatiale, pas génétique."),
        E("Le clone et ses fonctions", "autogreffe",
          "Une autogreffe de peau cultivée à partir des cellules du patient",
          "Elle n'est pas rejetée : les cellules du clone sont génétiquement et phénotypiquement identiques, avec les mêmes marqueurs de surface ; le système immunitaire ne voit que du « soi ».",
          "C'est ce que l'on ne peut pas faire avec la peau d'un donneur, qui serait rejetée."),
        E("Le clone et ses fonctions", "pando",
          "Pando, une « forêt » de peupliers faux-trembles de l'Utah",
          "Un seul individu cloné : tous les troncs, génétiquement identiques et reliés par un même système racinaire, sont issus de mitoses (drageonnage).",
          "Les racines partagent eau et nutriments : un tronc à l'ombre est nourri par ses voisins au soleil, la fonction de collaboration."),
        P("La mitose, une copie conforme", "conformite-mitose",
          "Pourquoi les cellules filles d'une mitose sont-elles identiques ?",
          "La conformité de la mitose est héritée de la réplication, qui a eu lieu avant, en phase S :",
          ["en phase S, chaque molécule d'ADN est copiée de façon <b>semi-conservative</b> : chaque copie garde un brin parental comme référence",
           "les deux <b>chromatides sœurs</b> sont donc, sauf accident, strictement identiques",
           "la mitose ne copie rien et ne vérifie rien : elle <b>distribue</b> une chromatide à chaque cellule fille",
           "si la copie était fausse, les deux cellules filles héritent de l'erreur"]),
        S("La mitose, une copie conforme", "tableau-cycle",
          "Au cours du cycle cellulaire, qu'est-ce qui varie et qu'est-ce qui ne varie jamais ?",
          "Le <b>nombre de chromosomes</b> (2n) ne change jamais. La phase S double le nombre de chromatides, donc la quantité d'ADN (Q → 2Q) ; l'anaphase sépare les chromatides : chaque pôle reçoit 2n chromosomes à une chromatide (Q).",
          "G1 : 2n, 1 chromatide, Q · après la phase S et en métaphase : 2n, 2 chromatides, 2Q · après l'anaphase, par futur noyau : 2n, 1 chromatide, Q."),
        P("Des erreurs inévitables", "erreurs-replication",
          "Pourquoi la copie de l'ADN n'est-elle jamais parfaite ?",
          "L'erreur est statistique, pas exceptionnelle :",
          ["deux filtres : la <b>complémentarité des bases</b> et la <b>relecture</b> par l'ADN polymérase, soit environ une erreur pour dix millions de nucléotides",
           "les <b>systèmes de réparation</b> corrigent la plupart des erreurs restantes et des lésions (environ une erreur pour un milliard au total) : une mutation ne s'installe que si la réparation échoue avant la réplication suivante",
           "les <b>agents mutagènes</b> (UV, rayonnements ionisants, substances du tabac, certains virus) augmentent le taux d'erreurs, au hasard",
           "la mutation est aléatoire : une cellule ne « mute » jamais « pour s'adapter », c'est ensuite que la sélection trie"]),
        E("Des erreurs inévitables", "levure-ade2",
          "Une colonie rouge de levures <i>ade2</i> qui porte un secteur blanc",
          "Un sous-clone : une cellule a muté pendant la multiplication et perdu le pigment rouge ; toutes ses descendantes sont blanches.",
          "Mutation d'une séquence codante : la protéine change, donc le phénotype de la cellule et de tout son sous-clone."),
        E("Des erreurs inévitables", "souris-tache",
          "Deux embryons de souris : même mutation, même moment ; la tache apparaît sur l'animal seul, ou chez tous ses descendants",
          "Les conséquences dépendent de la lignée touchée : mutation somatique (l'individu seul) ou germinale (transmise à la descendance)."),
        P("Mutations, cancer et transmission", "ou-tombe-la-mutation",
          "Les conséquences d'une mutation dépendent de l'endroit où elle tombe : donne les trois cas, avec un exemple chacun.",
          "Trois cas, par gravité croissante :",
          ["<b>séquence codante</b> : la protéine elle-même change, donc le phénotype de la cellule et de son sous-clone (levure <i>ade2</i>)",
           "<b>séquence régulatrice</b> : pas la protéine, mais sa quantité, par surexpression ou inactivation (TERT surexprimé)",
           "<b>gène du contrôle du cycle</b> : la cellule endommagée n'est plus ni réparée ni éliminée, elle prolifère et accumule d'autres mutations (p53)"]),
        P("Mutations, cancer et transmission", "p53",
          "Comment agit la protéine p53, et que se passe-t-il quand elle ne fonctionne plus ?",
          "p53, le « gardien du génome », est un facteur de transcription :",
          ["en temps normal, elle est maintenue très bas par <b>mdm2</b>, qui l'envoie à la destruction",
           "quand l'ADN est lésé, elle échappe à mdm2 et s'accumule",
           "elle déclenche soit l'<b>arrêt de la division</b> le temps de la réparation, soit l'<b>apoptose</b> si les dégâts sont irréparables",
           "sans p53 fonctionnelle, les cellules à l'ADN endommagé survivent et accumulent les mutations : c'est le gène le plus souvent altéré dans les tumeurs"]),
        P("Mutations, cancer et transmission", "tumeur",
          "Comment passe-t-on d'un sous-clone à une tumeur ?",
          "Un cancer est un processus, étalé souvent sur des années, pas un événement :",
          ["un <b>accélérateur bloqué</b> : deux substitutions dans la séquence régulatrice de TERT le font surexprimer, la cellule se divise sans fin",
           "un <b>frein cassé</b> : sans p53, ni réparation ni apoptose",
           "le sous-clone se multiplie indéfiniment, accumule de nouvelles mutations et engendre de nouveaux sous-clones : c'est la tumeur",
           "une mutation isolée ne suffit jamais : il faut une <b>accumulation</b> de mutations successives",
           "<b>hétérogénéité tumorale</b> : un sous-clone insensible au médicament peut repeupler la tumeur à lui seul"]),
        P("Mutations, cancer et transmission", "trois-criteres",
          "Selon quels critères les conséquences d'une mutation varient-elles ?",
          "Trois critères, qui font un plan de paragraphe argumenté :",
          ["sa <b>nature</b> : silencieuse ou non",
           "la <b>portion du chromosome</b> touchée : séquence codante, séquence régulatrice, gène du contrôle du cycle",
           "la <b>lignée cellulaire</b> : somatique (non transmise) ou germinale (transmise à la descendance)"]),
    ],
    # ---------------------------------------------------------------- chapitre 1, unité 2
    "t1u2": [
        P("Méiose et fécondation", "meiose-fecondation",
          "Comment méiose et fécondation maintiennent-elles le caryotype tout en produisant des individus uniques ?",
          "Deux mécanismes qui se compensent exactement :",
          ["la <b>méiose</b>, dans les gonades, divise le nombre de chromosomes par deux (2n → n) et brasse les allèles",
           "la <b>fécondation</b> réunit au hasard deux gamètes, deux génomes d'origine indépendante, et rétablit la diploïdie (n + n → 2n) dans le zygote",
           "cet aller-retour maintient 2n = 46 : sans méiose, le nombre de chromosomes doublerait à chaque génération",
           "la reproduction sexuée ne produit pas de clones : la méiose ne transmet que la moitié de l'information génétique"]),
        S("Méiose et fécondation", "ecriture",
          "Comment écrit-on un génotype et un phénotype ?",
          "Génotype entre parenthèses, les deux allèles séparés par une double barre : (A//O). Phénotype entre crochets : [A].",
          "Deux gènes sur la même paire de chromosomes s'écrivent du même côté de la double barre : (vg⁺ b⁺ // vg b)."),
        P("Mendel", "experience-mendel",
          "L'expérience de Mendel sur le pois : qu'observe-t-il en F1 et en F2, et qu'en déduit-il ?",
          "Deux lignées pures croisées, violette (V//V) × blanche (v//v) :",
          ["F1 : 100 % de plants violets, pas roses : la théorie de l'hérédité par mélange tombe",
           "F2 par autofécondation des F1 : le blanc <b>réapparaît</b>, dans un rapport 3/4 – 1/4 (705 violets, 224 blancs)",
           "un caractère qui disparaît puis revient intact a été transmis sans s'exprimer",
           "il existe donc dans l'hybride deux éléments distincts qui ne se mélangent pas : les <b>allèles</b>"]),
        P("Mendel", "lois-mendel",
          "Énonce les trois lois de Mendel.",
          "Les trois lois, dans l'ordre :",
          ["<b>pureté des gamètes</b> (ségrégation) : les deux allèles d'un gène se séparent, chaque gamète n'en reçoit qu'un",
           "<b>dominance</b> : chez l'hétérozygote, l'allèle dominant masque le récessif, d'où l'uniformité de la F1",
           "<b>ségrégation indépendante</b> : les allèles de gènes différents sont distribués dans les gamètes indépendamment les uns des autres"]),
        S("Mendel", "groupes-sanguins",
          "Groupes sanguins : quelle relation entre les allèles A, B et O ?",
          "A et B sont dominants sur O et <b>codominants</b> entre eux ; O est récessif.",
          "Un homme (A//O) et une femme (B//O) peuvent avoir des enfants [AB], [A], [B] et [O], en proportions égales."),
        P("Les deux brassages", "brassage-inter",
          "Explique le brassage interchromosomique : où, quand, avec quel résultat ?",
          "Il concerne les gènes portés par des paires de chromosomes différentes :",
          ["<b>préparé en métaphase I</b> : les paires d'homologues se placent de part et d'autre du plan équatorial, au hasard",
           "<b>effectué en anaphase I</b> : les homologues se séparent et migrent vers les pôles, donc leurs allèles aussi",
           "l'orientation de chaque paire est <b>indépendante</b> des autres : les gamètes sont équiprobables",
           "avec n paires, 2<sup>n</sup> gamètes possibles : 2<sup>23</sup>, environ 8 millions chez l'humain",
           "un gène homozygote ne contribue pas à la diversité : il donne toujours le même allèle"]),
        P("Les deux brassages", "crossing-over",
          "Explique le brassage intrachromosomique (crossing-over).",
          "Il casse la solidarité des allèles portés par une même paire de chromosomes :",
          ["en <b>prophase I</b>, les homologues s'apparient sur toute leur longueur : un bivalent de quatre chromatides",
           "deux chromatides <b>non sœurs</b> se croisent (chiasma), se cassent au même niveau et échangent leurs segments",
           "deux chromatides restent parentales, deux deviennent <b>recombinées</b>",
           "il ne se produit ni dans toutes les cellules ni au même endroit : les gamètes recombinés restent minoritaires",
           "un échange entre chromatides sœurs, identiques, ne produirait rien"]),
        P("Les deux brassages", "deux-brassages",
          "Brassage interchromosomique et intrachromosomique : quelles différences, et que se passe-t-il ensuite ?",
          "Deux brassages à ne pas confondre :",
          ["interchromosomique : des paires différentes, métaphase I puis anaphase I, gamètes <b>équiprobables</b>",
           "intrachromosomique : une seule paire, prophase I, gamètes <b>non équiprobables</b>",
           "ils ne s'excluent pas : ils se <b>cumulent</b> à chaque méiose",
           "la fécondation multiplie encore la diversité : environ 70 000 milliards de zygotes possibles pour un couple, avec le seul brassage interchromosomique"]),
        P("Le test-cross", "lire-test-cross",
          "Comment lire un test-cross ?",
          "Test-cross : F1 double hétérozygote × double homozygote récessif, qui ne masque rien ; les phénotypes obtenus donnent directement les gamètes de la F1 :",
          ["<b>compter</b> les phénotypes : quatre apparaissent",
           "<b>proportions</b> : 4 × 25 % → gamètes équiprobables, gènes indépendants (brassage interchromosomique seul)",
           "deux classes majoritaires et deux minoritaires → gènes <b>partiellement liés</b> ; les minoritaires viennent d'un crossing-over",
           "les majoritaires sont les phénotypes <b>parentaux</b>, les minoritaires les <b>recombinés</b> : vérifier avec les phénotypes des parents de lignée pure"]),
        E("Le test-cross", "drosophiles-liees",
          "Test-cross de drosophiles [corps gris ; ailes normales] : 82,5 % de phénotypes parentaux, 17,5 % de recombinés",
          "Les deux gènes sont partiellement liés (même paire de chromosomes) : les recombinés, minoritaires, viennent de crossing-over.",
          "Loin des 25 % attendus pour des gènes indépendants."),
        E("Le test-cross", "drosophiles-independantes",
          "Test-cross de drosophiles (corps clair ou sombre, ailes longues ou courtes) : quatre phénotypes proches de 25 % chacun",
          "Les deux gènes sont indépendants (paires de chromosomes différentes) : brassage interchromosomique seul, gamètes équiprobables.",
          "Les écarts à 25 % sont des fluctuations d'échantillonnage sur un petit effectif."),
    ],
    # ---------------------------------------------------------------- chapitre 1, unité 2 (suite)
    "t1u2b": [
        P("Le nombre de chromosomes", "non-disjonction",
          "Mauvaise disjonction en anaphase I ou en anaphase II : quels gamètes, et quelles conséquences après la fécondation ?",
          "Deux éléments migrent vers le même pôle :",
          ["<b>anaphase I</b> : les deux homologues d'une paire partent ensemble ; les 4 gamètes sont anormaux (2 à n + 1, 2 à n − 1)",
           "<b>anaphase II</b> : les deux chromatides d'un chromosome partent ensemble, dans une seule cellule ; 2 gamètes anormaux et 2 normaux",
           "gamète n + 1 fécondé par un gamète normal : <b>trisomie</b>, 2n + 1 = 47",
           "gamète n − 1 fécondé : <b>monosomie</b>, 2n − 1 = 45"]),
        P("Le nombre de chromosomes", "viabilite",
          "Pourquoi la plupart des anomalies du nombre de chromosomes sont-elles non viables ?",
          "Elles ne changent aucun gène, mais la quantité de gènes :",
          ["les protéines sont produites en proportions équilibrées : un chromosome en trop, avec ses centaines de gènes, dérègle cet équilibre",
           "la gravité dépend de la taille du chromosome et du nombre de gènes qu'il porte",
           "la plupart sont non viables : fausse couche (trisomie 14, toutes les monosomies d'autosomes)",
           "quelques-unes sont viables, avec des symptômes : trisomie 21, XXY (Klinefelter), X0 (Turner)"]),
        P("Le nombre de chromosomes", "trisomie-21",
          "La trisomie 21 : caryotype, origine, phénotype, diagnostic.",
          "Une anomalie du nombre viable :",
          ["caryotype à 47 chromosomes : trois chromosomes 21",
           "le plus souvent, une erreur de méiose d'un parent (anaphase I ou II) : un gamète n + 1 a été fécondé",
           "phénotype : visage caractéristique, déficience intellectuelle d'intensité variable, souvent une malformation cardiaque",
           "diagnostic avant la naissance : <b>amniocentèse</b>, puis caryotype des cellules du fœtus",
           "quelques pour cent des cas sont dus à une <b>translocation</b> 14-21 chez un parent"]),
        P("Le nombre de chromosomes", "turner",
          "Le syndrome de Turner : caryotype, origine, phénotype.",
          "Une monosomie viable, qui ne touche que les filles :",
          ["caryotype 45, X0 : un seul chromosome X, sans second chromosome sexuel",
           "mauvaise migration des chromosomes sexuels lors de la méiose d'un parent : le gamète fécondant n'en contenait aucun",
           "rare, car l'embryon X0 meurt le plus souvent (fausse couche)",
           "petite taille (environ 1,45 m), pas de puberté spontanée, infertilité définitive, <b>hypothyroïdie</b>",
           "pas de guérison : un traitement hormonal déclenche la puberté"]),
        P("Les échanges de portions de chromosomes", "translocation-14-21",
          "Comment un parent porteur d'une translocation 14-21 peut-il avoir un enfant trisomique 21 ?",
          "Une translocation robertsonienne a fixé un chromosome 21 sur un chromosome 14 :",
          ["le porteur a 45 chromosomes (un 14, un 21 et un « 14-21 ») mais tous ses gènes en double : il est en bonne santé",
           "à sa méiose, ces trois chromosomes se répartissent entre les gamètes, qui peuvent être déséquilibrés",
           "gamète « 14-21 » + 21 normal, fécondé par un gamète normal : trois exemplaires des gènes du 21, une <b>trisomie 21 par translocation</b>",
           "autres issues : enfant normal, porteur sain, ou monosomies et trisomie 14 non viables"]),
        S("Les échanges de portions de chromosomes", "translocation-ou-crossing",
          "Translocation ou crossing-over : quelle différence ?",
          "Le crossing-over se fait entre chromatides de chromosomes <b>homologues</b> (même paire) : il est normal. La translocation se fait entre chromosomes de <b>paires différentes</b> : c'est un accident."),
        P("Les échanges de portions de chromosomes", "crossing-over-inegal",
          "Explique le crossing-over inégal et ses conséquences.",
          "Un crossing-over entre homologues mal appariés :",
          ["en <b>prophase I</b>, deux homologues se sont appariés de façon décalée",
           "les chromatides non sœurs ne se cassent pas au même niveau : les portions échangées n'ont pas la même longueur",
           "après la méiose : 2 gamètes normaux, 1 gamète avec une <b>duplication</b> du gène, 1 avec une <b>délétion</b>",
           "la délétion fait perdre un gène, souvent néfaste ; la duplication est souvent sans effet, une copie assurant la fonction : une matière première de l'évolution"]),
        P("Accidents génétiques et évolution", "famille-multigenique",
          "Comment se forme une famille multigénique ?",
          "À partir d'un gène ancestral :",
          ["une <b>duplication</b> par crossing-over inégal crée deux copies identiques",
           "chaque copie accumule des <b>mutations différentes</b>, indépendamment : les séquences divergent",
           "parfois, une copie est déplacée sur un autre chromosome : <b>transposition</b>",
           "résultat : des gènes à plus de 20 % de similitudes, codant des protéines de structure proche et de fonctions voisines ou complémentaires (opsines, globines)"]),
        S("Accidents génétiques et évolution", "seuil-20",
          "Pourquoi le seuil de 20 % de similitudes pour parler d'homologie ?",
          "Il existe 20 acides aminés : entre deux protéines sans lien, le hasard seul fait coïncider environ 5 % des positions (1 chance sur 20). Au-delà de 20 %, seule une origine commune explique la ressemblance."),
        P("Accidents génétiques et évolution", "opsines",
          "Les opsines : en quoi un accident génétique est-il à l'origine de la vision des couleurs ?",
          "Trois opsines, protéines de la rétine qui captent la lumière :",
          ["opsine <b>S</b> (bleu), gène sur le chromosome 7 ; opsines <b>M</b> et <b>L</b> (vert et rouge), gènes côte à côte sur le X",
           "plus de 40 % de similitudes : des protéines homologues, une famille multigénique",
           "un gène ancestral dupliqué, une copie transposée sur un autre chromosome (gène S)",
           "plus tard, un crossing-over inégal a dédoublé le gène du X, d'où M et L, qui ont divergé : vision <b>trichromatique</b>"]),
        P("Accidents génétiques et évolution", "globines",
          "Montrer que les globines forment une famille multigénique : quels sont les quatre arguments ?",
          "La conclusion rassemble quatre types d'arguments :",
          ["<b>séquences</b> : plus de 20 % de similitudes (environ 41 % au minimum en nucléotides, 22 % en acides aminés), donc une origine commune",
           "<b>structure 3D</b> : les chaînes de globines ont des structures tridimensionnelles presque superposables",
           "<b>fonction</b> : toutes transportent le dioxygène, mais à des moments différents de la vie (embryon, fœtus, adulte)",
           "<b>localisation</b> : gènes regroupés sur le chromosome 16 (groupe alpha) et le chromosome 11 (groupe bêta)"],
          "Il faut comparer les séquences nucléotidiques <b>et</b> les séquences d'acides aminés, pas l'une ou l'autre."),
        S("Accidents génétiques et évolution", "noeud-arbre",
          "Dans l'arbre des globines, que représente chaque nœud ?",
          "Une <b>duplication</b> génique, accompagnée ou non d'un changement de chromosome (transposition) ; après le nœud, les deux copies accumulent des mutations différentes.",
          "Un nœud ne porte jamais « transposition » seule."),
        P("Accidents génétiques et évolution", "amylase",
          "L'amylase salivaire (gène AMY1) : en quoi une duplication peut-elle donner un avantage sélectif ?",
          "Le raisonnement est celui de la sélection naturelle :",
          ["le gène AMY1 existe en plusieurs copies identiques, issues de <b>duplications</b> survenues au hasard ; leur nombre varie entre individus",
           "plus un individu a de copies, plus il produit d'amylase",
           "dans les populations à alimentation riche en amidon, les individus à nombreuses copies digèrent mieux : un <b>avantage sélectif</b>",
           "ils survivent et se reproduisent davantage : le nombre moyen de copies augmente dans ces populations",
           "c'est le régime alimentaire qui a créé la pression de sélection, pas l'inverse ; et jamais « pour » digérer l'amidon"]),
        P("Accidents génétiques et évolution", "humain-chimpanze",
          "Que montre la comparaison des caryotypes de l'humain et du chimpanzé ?",
          "Des chromosomes très semblables, bande par bande, mais plusieurs remaniements :",
          ["humain 2n = 46, chimpanzé 2n = 48",
           "une <b>fusion</b> : deux chromosomes du chimpanzé correspondent au chromosome 2 humain",
           "des <b>inversions</b> (ordre des gènes inversé sur un segment) et des additions de portions d'ADN",
           "l'humain ne descend pas du chimpanzé : tous deux descendent d'un <b>ancêtre commun</b>, il y a environ 6 à 7 millions d'années"]),
        P("Accidents génétiques et évolution", "remaniements-speciation",
          "Comment des remaniements chromosomiques peuvent-ils conduire à une spéciation ?",
          "Ils peuvent isoler génétiquement des populations :",
          ["une population accumule des remaniements : ses chromosomes diffèrent de ceux des populations voisines",
           "chez un hybride, les chromosomes hérités des deux parents s'apparient mal en prophase I : gamètes déséquilibrés, hybride peu fertile ou stérile",
           "les échanges génétiques cessent : une <b>barrière génétique</b> s'installe",
           "avec l'éloignement géographique et le temps, les populations divergent jusqu'à former des espèces distinctes : la <b>spéciation</b>"]),
    ],
    # ---------------------------------------------------------------- chapitre 1, unité 3
    "t1u3": [
        P("Le séquençage de l'ADN", "mucoviscidose",
          "La mucoviscidose : comment le séquençage permet-il de prédire le risque pour un enfant à venir ?",
          "La maladie génétique la plus fréquente en Europe (voies respiratoires, mucus épais) :",
          ["elle est due à des mutations du gène de la protéine <b>CFTR</b> ; la plus fréquente, ΔF508, représente 66 % des allèles mutés",
           "l'allèle est <b>récessif</b> : deux parents sains, hétérozygotes, peuvent avoir un enfant malade",
           "séquencer le gène CFTR de chaque parent montre quel allèle chacun porte",
           "on peut annoncer au couple un risque de <b>1 sur 4</b> pour chaque nouvel enfant"]),
        P("Le séquençage de l'ADN", "arguments-pour",
          "Les progrès permis par le séquençage de l'ADN : donne les arguments « pour », avec un exemple chacun.",
          "Une technique devenue rapide et bon marché (moins de 1 000 dollars et quelques heures en 2019) :",
          ["<b>trouver les gènes des maladies</b> grâce aux bases de données mondiales de séquences",
           "<b>prédire</b> le risque pour un enfant à venir (mucoviscidose)",
           "<b>dépister et prévenir</b> : test du gène BRCA1, qui augmente fortement le risque de cancer du sein",
           "<b>diagnostic avant la naissance</b> : DPI lors d'une fécondation in vitro, DPN sur le fœtus",
           "<b>justice</b> : le FNAEG établit ou exclut un rapprochement entre une trace et un suspect"]),
        P("Le séquençage de l'ADN", "arguments-contre",
          "Les risques liés au séquençage de l'ADN : donne les arguments « contre », avec un exemple chacun.",
          "Des enjeux éthiques :",
          ["le <b>génotype ne dit pas tout</b> : il ignore l'environnement et le microbiote",
           "l'ADN n'est pas la « reine des preuves » : <b>erreurs</b> de laboratoire (une plaque de 96 échantillons retournée en 2010) et au moins 11 erreurs judiciaires aux États-Unis",
           "des <b>données</b> difficiles à protéger, risque de marchandisation",
           "un risque de <b>dérive eugénique</b> : recherche de « l'enfant parfait », choix du sexe",
           "le <b>fichage</b> de plus de 1,5 million de personnes en France, avec des segments plus parlants que prévu",
           "les <b>brevets</b> sur les gènes (BRCA1 et BRCA2), tranchés aux États-Unis en 2013 : l'ADN en tant que tel n'est pas brevetable"]),
        P("Le séquençage de l'ADN", "loi-francaise",
          "Comment la loi française encadre-t-elle l'examen génétique ?",
          "Un cadre strict :",
          ["un particulier n'a pas le droit de demander son propre séquençage",
           "l'examen n'est permis qu'à des fins médicales, de recherche scientifique, de recherche de paternité ou dans une enquête criminelle",
           "il est fait par des praticiens agréés par l'Agence de la biomédecine, qui annoncent les résultats avec un accompagnement psychologique",
           "la CNIL contrôle la confidentialité des données génétiques"]),
        S("Le séquençage de l'ADN", "eugenisme",
          "Eugénisme",
          "Sélection artificielle d'êtres humains pour tendre vers un idéal subjectif.",
          qq="Quelle est la définition ?", t="Définition", g="def1"),
        S("Le séquençage de l'ADN", "dpi-dpn",
          "Diagnostic préimplantatoire (DPI) et diagnostic prénatal (DPN) : quelle différence ?",
          "DPI : lors d'une fécondation in vitro, on choisit un embryon qui ne développera pas la maladie recherchée. DPN : diagnostic sur le fœtus, le plus souvent par amniocentèse."),
    ],
    # ---------------------------------------------------------------- chapitre 2, parties I et II
    "t2": [
        C("Transferts horizontaux", "def-mot-pour-mot",
          "La définition du transfert horizontal de gènes",
          "À retenir (chapitre 2)",
          "Le transfert horizontal de gènes, aussi appelé transfert latéral, est un processus au cours duquel un organisme incorpore le matériel génétique d'un autre organisme non apparenté."),
        P("Transferts horizontaux", "vertical-horizontal",
          "Transfert vertical et transfert horizontal de gènes : quelles différences ?",
          "Deux façons de transmettre des gènes :",
          ["<b>vertical</b> : des parents à leurs descendants, par la reproduction (méiose et fécondation, ou mitose)",
           "<b>horizontal</b> : entre organismes contemporains, sans lien de descendance, parfois d'espèces très éloignées",
           "moyens du transfert horizontal : transformation, conjugaison, transgenèse, virus",
           "il est possible grâce à l'<b>universalité</b> de l'ADN et du code génétique : un gène transféré continue de s'exprimer"]),
        P("Transferts horizontaux", "griffith",
          "L'expérience de Griffith (1928) : résultats et conclusion.",
          "Pneumocoques S (capsule, virulents) et R (sans capsule, non virulents) injectés à des souris :",
          ["S vivants : la souris meurt ; R vivants : elle survit ; S tués par la chaleur : elle survit",
           "S tués + R vivants : la souris <b>meurt</b>, et on trouve dans son sang des S vivants",
           "aucun ingrédient n'est mortel seul : des R ont acquis la capacité de fabriquer une capsule et la transmettent",
           "quelque chose est passé des S morts aux R vivants : le <b>facteur transformant</b>, l'ADN (transformation)"]),
        P("Les transferts chez les bactéries", "resistances",
          "Comment les résistances aux antibiotiques se diffusent-elles si vite ?",
          "Grâce au transfert horizontal :",
          ["la résistance est codée par des gènes : enzyme qui dégrade l'antibiotique, pompes qui l'expulsent, ou mutation de sa cible",
           "par <b>mutation</b> du chromosome : rare (environ 1 bactérie sur 1 milliard), transmise verticalement",
           "par acquisition d'un <b>plasmide</b> (conjugaison) : fréquente (environ 1 sur 100), environ 80 % des résistances acquises, même entre espèces",
           "l'usage massif d'antibiotiques (médecine, élevage) <b>sélectionne</b> les bactéries résistantes : bactéries multirésistantes",
           "l'antibiotique ne crée pas la résistance : la bactérie ne « s'adapte » pas, elle la possédait déjà"]),
        P("Les transferts chez les bactéries", "agrobacterium",
          "<i>Agrobacterium tumefaciens</i> : en quoi est-ce une transgenèse naturelle ?",
          "Une bactérie du sol qui insère ses gènes dans une plante :",
          ["elle injecte dans une cellule végétale l'<b>ADN-T</b>, un fragment de son plasmide pTi",
           "l'ADN-T s'insère dans le génome de la plante, et ses gènes s'y expriment",
           "ils font produire des facteurs de croissance (une tumeur, la <b>galle</b>) et des opines, nourriture de la bactérie",
           "l'humain s'en sert pour créer des OGM : il remplace les gènes de la tumeur par le gène à introduire"]),
        P("Les transferts chez les bactéries", "insuline",
          "Comment fait-on produire de l'insuline humaine par des bactéries ?",
          "Une transgenèse dirigée, avec un plasmide comme vecteur :",
          ["identifier le gène d'intérêt : le gène de l'insuline humaine",
           "ouvrir le plasmide et y insérer le gène humain : un <b>plasmide recombinant</b>",
           "transférer le plasmide recombinant dans une bactérie, qui produit la protéine humaine",
           "en se divisant (division binaire, pas mitose), les bactéries transformées deviennent très nombreuses et fabriquent beaucoup d'insuline"]),
        P("Les transferts viraux", "retrovirus",
          "Le cycle d'un rétrovirus, en quatre temps.",
          "Un rétrovirus intègre ses gènes dans l'ADN de son hôte :",
          ["il pénètre dans la cellule hôte et libère son génome, une molécule d'<b>ARN</b> simple brin",
           "l'ARN est copié en ADN double brin par une enzyme du virus : la <b>transcription inverse</b>",
           "l'ADN viral s'<b>intègre</b> au génome de la cellule hôte, dans le noyau : un transfert horizontal",
           "la cellule transcrit cet ADN comme ses propres gènes et fabrique de nouveaux virus (exemple : le VIH)"],
          "Environ 8 à 10 % de la séquence du génome humain est d'origine virale."),
        P("Les transferts viraux", "syncytine",
          "Syncytine 1 : quels arguments montrent que son gène vient d'un transfert horizontal viral ?",
          "Les syncytines font fusionner entre elles les cellules du trophoblaste, la couche externe de l'embryon, lors de la formation du placenta :",
          ["argument <b>moléculaire</b> : syncytine 1 humaine et protéine ENV du rétrovirus MSRV sont similaires à <b>87 %</b> ; au-delà de 80 %, c'est l'indice d'un transfert horizontal récent",
           "argument <b>fonctionnel</b> : toutes deux font fusionner des membranes (analogie de fonction, qui ne suffirait pas seule)",
           "arbre des primates : la séquence MSRV se range près des syncytines des grands singes et de l'humain, le gène s'est intégré chez leur ancêtre commun",
           "syncytine 2 / MSRV : 20 % ; elle ne vient pas de ce virus-là (elle vient d'un autre rétrovirus)"]),
        P("Les transferts viraux", "horizontal-puis-vertical",
          "Comment un gène de virus est-il devenu un gène transmis à tous les descendants d'un ancêtre des primates ?",
          "Un transfert horizontal suivi d'une transmission verticale :",
          ["les cellules infectées par un virus sont en général somatiques : rien n'est transmis à la descendance",
           "si le rétrovirus infecte une cellule de la <b>lignée germinale</b>, l'ADN viral intégré se transmet comme n'importe quel gène",
           "c'est ce qui s'est produit chez un ancêtre des primates",
           "le gène de la syncytine, devenu indispensable au placenta, a été conservé : une <b>innovation évolutive</b> des mammifères"]),
        P("Les transferts viraux", "etendue",
          "Les transferts horizontaux sont-ils rares dans le vivant ?",
          "Non : ils concernent tous les grands groupes du vivant, comme donneurs ou comme receveurs :",
          ["des virus vers l'humain (syncytines), des bactéries vers les nématodes, des champignons ou des protistes vers les insectes",
           "des gènes d'origine étrangère s'expriment : 40 chez les drosophiles, 173 chez les nématodes, 109 chez les primates (sans compter les gènes viraux)",
           "les végétaux ont reçu au cours de leur histoire des gènes qui ont apporté la genèse des chloroplastes, le métabolisme de l'amidon, la résistance au stress…",
           "les gènes reçus s'expriment et apportent de nouvelles fonctions : ils participent à l'évolution des espèces"]),
        E("Transferts horizontaux", "ex-griffith",
          "Des pneumocoques R vivants, injectés avec des pneumocoques S tués, tuent la souris",
          "Un transfert horizontal : un « facteur transformant » (l'ADN) est passé des bactéries S mortes aux bactéries R, qui sont devenues virulentes."),
        E("Les transferts viraux", "ex-syncytine",
          "La syncytine 1 humaine et la protéine ENV du virus MSRV : 87 % de similitude",
          "Le gène de la syncytine 1 vient d'un transfert horizontal à partir d'un rétrovirus, intégré chez un ancêtre des primates."),
        E("Les transferts chez les bactéries", "ex-agrobacterium",
          "La galle d'une plante infectée par <i>Agrobacterium tumefaciens</i>",
          "Une transgenèse naturelle : l'ADN-T du plasmide de la bactérie s'est inséré dans le génome de la cellule végétale et s'y exprime."),
    ],
    # ---------------------------------------------------------------- chapitre 2, partie III
    "t2b": [
        S("Autotrophes, hétérotrophes", "vegetal-mitochondries",
          "Une cellule végétale chlorophyllienne possède-t-elle des mitochondries ?",
          "Oui : des chloroplastes et des mitochondries, car elle respire, la nuit comme le jour, pour utiliser sa matière organique. Une cellule animale n'a que des mitochondries."),
        P("La théorie endosymbiotique", "margulis",
          "Quelle théorie Lynn Margulis propose-t-elle sur l'origine des organites ?",
          "Une origine bactérienne, par endosymbiose (années 1960) :",
          ["mitochondries et chloroplastes seraient des « descendants » de bactéries",
           "ces bactéries ont été <b>phagocytées</b> par des cellules eucaryotes primitives, mais pas digérées (phagocytose incomplète)",
           "elles sont devenues des composants <b>permanents</b> des cellules eucaryotes",
           "chloroplaste ← <b>cyanobactérie</b> (photosynthèse) ; mitochondrie ← <b>α-protéobactérie</b> (respiration) : deux endosymbioses distinctes"]),
        P("La théorie endosymbiotique", "arguments",
          "Quels arguments montrent l'origine bactérienne des mitochondries et des chloroplastes ?",
          "Des organites qui ressemblent à des bactéries :",
          ["la <b>double membrane</b>, argument principal : membrane interne = celle de la bactérie, membrane externe = celle de la vésicule de phagocytose",
           "une membrane interne de composition bactérienne (cardiolipine) et des porines dans la membrane externe",
           "un <b>ADN circulaire</b> propre, de 30 à 100 gènes",
           "des <b>ribosomes à ARN 16S</b>, comme les bactéries (la cellule eucaryote a des ribosomes à ARN 18S)",
           "une taille de l'ordre du micromètre et une division par <b>étranglement</b>, indépendante de la cellule",
           "les arbres construits avec les ARN ribosomiques les rangent parmi les bactéries"]),
        P("La théorie endosymbiotique", "cyanobacterie",
          "Pourquoi le chloroplaste provient-il d'une cyanobactérie ?",
          "Quatre ressemblances :",
          ["comme le chloroplaste, la cyanobactérie réalise la <b>photosynthèse</b>",
           "elle possède la même enzyme de la photosynthèse, la <b>RubisCo</b>",
           "son <b>ARN ribosomique 16S</b> est le plus proche de celui du chloroplaste",
           "elle a la même taille et se divise de la même façon"]),
        P("Les objections", "objections",
          "Quels sont les deux arguments « contre » l'endosymbiose, et comment se retournent-ils ?",
          "Les deux objections deviennent des arguments en faveur :",
          ["deux membranes chez l'organite, une seule chez la bactérie : cette double membrane est justement la <b>preuve</b> de l'ingestion d'une bactérie par une cellule hôte",
           "beaucoup moins de gènes dans l'organite que dans la bactérie (mitochondrie : 67 contre 1 600 ; chloroplaste : 87 contre 1 500 à 10 000)",
           "réponse : il y a eu <b>perte de gènes</b>, transférés vers le noyau au cours de l'évolution"]),
        P("Les objections", "petit-genome",
          "Pourquoi le génome des organites est-il si petit ?",
          "Par l'histoire de l'endosymbiose :",
          ["<b>transfert de gènes</b> du symbiote vers le noyau de la cellule hôte (environ 1 400 gènes pour le chloroplaste, 87 conservés)",
           "les gènes du noyau codent désormais la plupart des protéines de l'organite",
           "ces protéines, fabriquées dans le cytoplasme, sont <b>importées</b> dans l'organite (environ 2 300 pour le chloroplaste)",
           "exemple : la petite sous-unité de la RubisCo est codée par le noyau ; la grande, par le génome du chloroplaste",
           "c'est un transfert horizontal : le génome de l'hôte s'enrichit de gènes bactériens, une <b>complexification</b>"]),
        P("Les objections", "benefices",
          "Endosymbiose : qu'y gagne chacun des partenaires ?",
          "Des bénéfices réciproques :",
          ["la cellule eucaryote devient capable de <b>photosynthèse</b> (chloroplaste) ou d'une <b>respiration</b> efficace (mitochondrie)",
           "l'organite gagne un <b>environnement stable</b>",
           "il dépense moins d'énergie pour maintenir et exprimer un génome autonome immense"]),
        E("La théorie endosymbiotique", "ex-amibe",
          "Une amibe photographiée en train de phagocyter une bactérie, enfermée dans une vésicule",
          "Ce type d'événement s'observe encore aujourd'hui : une bactérie phagocytée n'est pas toujours digérée."),
    ],
    # ---------------------------------------------------------------- chapitre 3, partie I
    "t3": [
        P("Le problème", "melange-faux",
          "Pourquoi la théorie de l'hérédité par mélange est-elle fausse ?",
          "L'énigme de la persistance des variants génétiques :",
          ["elle prévoyait un phénotype intermédiaire (souris noire × souris blanche → souris grise)",
           "chaque variant serait alors dilué à chaque génération, jusqu'à disparaître : tous les individus se ressembleraient",
           "on observe l'inverse : les variants persistent, la diversité des phénotypes reste grande",
           "les allèles se transmettent <b>intacts</b> par la méiose et la fécondation ; Hardy et Weinberg (1908) montrent que la reproduction sexuée seule ne fait disparaître aucun allèle"]),
        S("Fréquences et loi de Hardy-Weinberg", "frequence",
          "Comment calcule-t-on la fréquence de l'allèle A, pour un gène à deux allèles A et m, dans une population de N individus ?",
          "f(A) = (2 × nombre de A//A + nombre de A//m) / 2N, et f(m) = 1 − f(A).",
          "Chaque individu diploïde porte deux exemplaires du gène : la population en porte 2N."),
        S("Fréquences et loi de Hardy-Weinberg", "loi-hw",
          "Loi de Hardy-Weinberg : quelles sont les fréquences des génotypes, si f(A) = p et f(m) = q ?",
          "f(A//A) = p<sup>2</sup> ; f(A//m) = 2pq ; f(m//m) = q<sup>2</sup> ; et p<sup>2</sup> + 2pq + q<sup>2</sup> = 1.",
          "Toujours écrire le « = 1 ». L'hétérozygote compte deux fois (2pq) : A venant du père et m de la mère, ou l'inverse."),
        S("Fréquences et loi de Hardy-Weinberg", "equilibre",
          "Pourquoi, dans le modèle de Hardy-Weinberg, les fréquences ne changent-elles pas ?",
          "À la génération suivante, f(A) = p<sup>2</sup> + pq = p(p + q) = p : la fréquence n'a pas bougé. Il n'y a donc pas d'évolution dans ce cadre."),
        C("Fréquences et loi de Hardy-Weinberg", "pas-evolution",
          "Ce que prédit la loi de Hardy-Weinberg",
          "À retenir (chapitre 3)",
          "Il n'y a donc pas d'évolution dans ce cadre de modélisation théorique."),
        P("Fréquences et loi de Hardy-Weinberg", "verifier-equilibre",
          "Comment vérifier si une population est à l'équilibre de Hardy-Weinberg ?",
          "Trois étapes :",
          ["calculer p et q à partir des <b>effectifs observés</b>",
           "calculer les <b>effectifs attendus</b> à l'équilibre : p<sup>2</sup> × N, 2pq × N et q<sup>2</sup> × N",
           "<b>comparer</b> les effectifs observés aux effectifs attendus",
           "une fréquence allélique ne suffit pas : c'est la comparaison des fréquences génotypiques qui révèle l'écart (trop d'homozygotes : accouplements non aléatoires, par exemple)"]),
        P("Conditions et écarts", "conditions",
          "Quelles sont les conditions du modèle de Hardy-Weinberg ?",
          "La stabilité des fréquences n'est valable que si :",
          ["la population est de taille <b>infinie</b> (en pratique, très grande)",
           "l'espèce est <b>diploïde</b>, à reproduction sexuée",
           "il y a <b>panmixie</b> : gamètes équiprobables (pangamie), accouplements au hasard, ségrégation aléatoire des allèles",
           "la population est <b>isolée</b> : aucune migration",
           "il n'y a ni <b>sélection naturelle</b> ni <b>mutation</b>",
           "les générations ne se chevauchent pas"],
          "Il est presque impossible qu'une population réelle soit à l'équilibre : le modèle sert de référence ; un écart signale une force évolutive."),
        P("Conditions et écarts", "ecarts",
          "Pourquoi les populations réelles s'écartent-elles de l'équilibre ? Donne les forces évolutives.",
          "Chaque condition non respectée donne une cause d'écart :",
          ["des <b>mutations</b> créent de nouveaux allèles",
           "des <b>migrations</b> (flux de gènes) apportent ou emportent des allèles",
           "la <b>sélection naturelle</b> agit quand le climat ou l'environnement change, ou face à une espèce concurrente",
           "des préférences sexuelles : la reproduction n'est <b>pas aléatoire</b>",
           "une <b>petite population</b> : le hasard de la reproduction pèse beaucoup (dérive génétique)"]),
    ],
    # ---------------------------------------------------------------- chapitre 3, partie II
    "t3b": [
        P("La dérive génétique", "derive",
          "Pourquoi la dérive génétique est-elle d'autant plus forte que la population est petite ?",
          "La dérive est due au hasard de la reproduction :",
          ["pour transmettre à coup sûr tous ses allèles, un individu devrait avoir un nombre infini de descendants",
           "il est donc inévitable que certains allèles ne soient transmis à <b>aucun</b> descendant : ils sont sur- ou sous-représentés",
           "dans une petite population, ces fluctuations pèsent beaucoup plus",
           "elle peut aller jusqu'à la <b>fixation</b> d'un allèle (fréquence 1) et la disparition de l'autre",
           "son résultat est <b>imprévisible</b> : deux populations identiques évoluent différemment"]),
        P("La dérive génétique", "buri",
          "Les drosophiles de Buri (1956) : protocole, résultats, explication.",
          "107 populations traitées exactement de la même façon :",
          ["au départ, 16 drosophiles hétérozygotes (bw75//bw) : la fréquence de bw75 vaut 0,5 partout",
           "à chaque génération, 8 mâles et 8 femelles sont pris <b>au hasard</b> parmi les descendants ; 19 générations",
           "les fréquences s'étalent entre 0 et 1 : beaucoup de populations fixent l'allèle, beaucoup d'autres le perdent, autant dans un sens que dans l'autre",
           "pas de sélection (la couleur des yeux ne change pas la survie en élevage) : seul le hasard dans de très petites populations, c'est la <b>dérive génétique</b>"]),
        P("L'effet fondateur", "amish",
          "Les Amish et le syndrome d'Ellis-van Creveld : quelle explication ?",
          "Un effet fondateur :",
          ["une forme de nanisme avec doigts surnuméraires, relativement fréquente chez les Amish de Pennsylvanie (q = 0,07), exceptionnelle ailleurs",
           "la même mutation dans toutes les familles, qui descendent d'un même couple d'immigrants",
           "une communauté fondée par peu d'immigrants n'emporte qu'un <b>échantillon non représentatif</b> des allèles de la population d'origine",
           "isolement et mariages au sein de la communauté (reproduction non aléatoire), et petite taille qui renforce la <b>dérive</b>"],
          "Les fréquences des Amish et des Huttérites s'écartent de celles des Européens et diffèrent entre elles : groupe sanguin A : 66 % chez les Amish, 25 à 32 % en Europe et aux États-Unis ; allèle HLA A11 absent chez les Huttérites."),
        P("L'effet fondateur", "groupe-o",
          "Pourquoi presque tous les Amérindiens sont-ils de groupe sanguin O ?",
          "Une explication possible : un effet fondateur à l'échelle d'un continent :",
          ["groupe O chez 90 à 100 % des populations amérindiennes, contre 50 à 70 % le plus souvent ailleurs",
           "l'Amérique a été peuplée par un <b>petit nombre</b> d'individus venus d'Asie",
           "ce groupe fondateur portait, par hasard, une proportion très élevée de l'allèle O",
           "la <b>dérive</b> a pu faire disparaître les allèles A et B dans plusieurs populations"],
          "C'est une explication proposée, pas une certitude."),
        P("La sélection naturelle", "culex",
          "Les moustiques <i>Culex pipiens</i> du Languedoc-Roussillon : que montre l'évolution de l'allèle Ace<sup>R</sup> ?",
          "Un cas de sélection naturelle :",
          ["depuis 1968, des insecticides (organophosphorés) sont épandus contre les larves",
           "l'allèle Ace<sup>R</sup> donne une résistance mais ralentit le développement ; Ace<sup>S</sup> ne protège pas",
           "fréquence de Ace<sup>R</sup> : proche de 0 jusqu'au début des années 1980, environ 0,6 au milieu des années 1990, puis stable",
           "l'insecticide est une <b>pression de sélection</b> : les larves porteuses de Ace<sup>R</sup> survivent et laissent plus de descendants",
           "sans insecticide, le coût de l'allèle désavantage ses porteurs : quand l'usage diminue, sa progression s'arrête"],
          "Jamais de finalisme : l'allèle existait par mutation, l'insecticide a trié les porteurs."),
        P("La sélection naturelle", "derive-ou-selection",
          "Dérive génétique ou sélection naturelle : comment les distinguer ?",
          "Quatre différences :",
          ["<b>cause</b> : le hasard de la reproduction / un avantage de survie ou de reproduction dans un milieu donné",
           "<b>direction</b> : aléatoire, imprévisible / orientée vers l'allèle favorable, reproductible",
           "<b>taille de la population</b> : forte dans les petites populations / agit quelle que soit la taille",
           "<b>exemples</b> : drosophiles de Buri, Amish, groupe O des Amérindiens / <i>Culex pipiens</i>, phalène du bouleau"]),
        P("La notion d'espèce", "criteres-espece",
          "Les critères pour délimiter une espèce, et leurs limites.",
          "Aucun critère ne suffit seul :",
          ["<b>phénotypique</b> (ressemblance) : le plus simple, mais trompé par le dimorphisme sexuel",
           "<b>biologique</b> (interfécondité) : ne s'applique ni aux fossiles ni aux organismes sans reproduction sexuée, et des espèces distinctes s'hybrident",
           "<b>moléculaire</b> : on compare les séquences d'ADN (deux fourmis des bois distinguées ainsi)"],
          "Linné (XVIIIᵉ siècle) voyait l'espèce comme fixe ; Darwin (XIXᵉ siècle) introduit une parenté entre espèces qui se transforment et dérivent d'ancêtres communs."),
        P("La notion d'espèce", "reseau",
          "Arbre des espèces, arbre des molécules, réseau du vivant : quelles différences ?",
          "Deux arbres qui ne coïncident pas toujours :",
          ["un <b>arbre des espèces</b> représente l'histoire évolutive d'un groupe d'espèces",
           "un <b>arbre des molécules</b> représente l'histoire d'une famille de gènes ou de protéines",
           "ils diffèrent à cause des duplications, des pertes de gènes et des <b>transferts horizontaux</b>",
           "Doolittle propose un <b>réseau du vivant</b>, où les espèces sont reliées en plusieurs points, à chaque transfert"]),
        P("La notion d'espèce", "denisova",
          "Comment l'ADN a-t-il révélé l'existence des Dénisoviens ?",
          "Identifier une espèce par son ADN :",
          ["on place la séquence d'un gène indicateur dans un arbre construit avec les séquences des espèces connues",
           "de l'ADN a été extrait d'une phalange et d'une molaire de la grotte de Denisova, en Sibérie",
           "cet ADN est distinct de celui des sapiens et des Néandertaliens : une autre forme humaine, dont on ne connaît presque rien de la morphologie",
           "l'arbre place Denisova près des Néandertaliens, à l'écart des sapiens actuels"]),
        P("La notion d'espèce", "espece-devenir",
          "Comment une population peut-elle devenir une espèce en devenir ?",
          "L'environnement est par définition instable :",
          ["la <b>sélection</b> et la <b>dérive</b> différencient génétiquement les populations au cours du temps",
           "des populations deviennent trop différentes génétiquement : elles ne se reproduisent plus entre elles",
           "une population suffisamment <b>isolée génétiquement</b> des autres est une espèce en devenir",
           "les espèces sont des ensembles hétérogènes de populations, évoluant distinctement dans le temps"]),
        E("La dérive génétique", "ex-buri",
          "107 petites populations de drosophiles, toutes à 0,5 au départ : après 19 générations, l'allèle est fixé dans certaines, perdu dans d'autres",
          "La dérive génétique : une évolution aléatoire due au hasard de la reproduction, forte dans les petites populations."),
        E("L'effet fondateur", "ex-amish",
          "Le syndrome d'Ellis-van Creveld, fréquent chez les Amish de Pennsylvanie et exceptionnel ailleurs",
          "L'effet fondateur : la communauté descend de peu d'immigrants, qui n'emportaient qu'un échantillon non représentatif des allèles."),
        E("La sélection naturelle", "ex-culex",
          "L'allèle Ace<sup>R</sup> de <i>Culex pipiens</i>, devenu fréquent là où l'on épand des insecticides",
          "La sélection naturelle : l'insecticide favorise les porteurs de l'allèle de résistance, dont la fréquence augmente."),
        E("La sélection naturelle", "ex-phalene",
          "La phalène du bouleau noire, moins visible sur les troncs noircis",
          "La sélection naturelle : moins chassée par ses prédateurs, elle laisse plus de descendants dans ce milieu."),
        E("La notion d'espèce", "ex-papillons",
          "Deux papillons d'aspect très différent, qui sont le mâle et la femelle d'une même espèce",
          "La limite du critère phénotypique : le dimorphisme sexuel trompe la ressemblance."),
        E("La notion d'espèce", "ex-fourmis",
          "<i>Formica lugubris</i> et <i>Formica paralugubris</i>, considérées comme une seule espèce jusqu'en 1996",
          "Le critère moléculaire : la comparaison de l'ADN a montré que ce sont deux espèces distinctes."),
    ],
    # ---------------------------------------------------------------- chapitre 4
    "t4": [
        C("Mutualisme et parasitisme", "mutualiste-mot-pour-mot",
          "Le ver de Roscoff et ses micro-algues : la phrase à savoir",
          "À retenir (chapitre 4)",
          "On assiste à une association dont les deux partenaires tirent des bénéfices réciproques : on l'appelle une association mutualiste."),
        P("Mutualisme et parasitisme", "roscoff",
          "Le ver de Roscoff et ses micro-algues : décris l'association et ce qu'y gagne chaque partenaire.",
          "Un ver plat marin de 1 à 5 mm, vert à cause des milliers de micro-algues logées sous son épiderme :",
          ["jeune, il est translucide et ingère <b>une seule fois</b> des micro-algues",
           "son tube digestif régresse puis <b>disparaît</b> chez l'adulte : il devient autotrophe",
           "les algues font la photosynthèse et partagent les nutriments : le ver devient autonome pour fabriquer sa matière carbonée",
           "les micro-algues gagnent un <b>habitat</b> et un environnement stable",
           "bénéfices réciproques : une association <b>mutualiste</b> ; les partenaires, devenus interdépendants, forment une symbiose"]),
        P("Mutualisme et parasitisme", "microbiote",
          "Le microbiote intestinal et l'être humain : qu'y gagne chaque partenaire ?",
          "Notre intestin abrite un très grand nombre de bactéries :",
          ["les bactéries gagnent un <b>habitat</b> et une <b>protection</b>",
           "l'être humain peut <b>digérer</b> des aliments qui seraient sinon indigestes",
           "il gagne aussi une protection : son <b>système immunitaire</b> est stimulé",
           "bénéfices réciproques : une association <b>mutualiste</b>"],
          "Le microbiote est aussi relié à l'obésité."),
        P("Mutualisme et parasitisme", "gammare",
          "Le gammare et son parasite : décris l'association et explique en quoi c'est du parasitisme.",
          "Les gammares sont de petits crustacés d'eau douce, proies des oiseaux ; certains sont infestés par des parasites enkystés dans leur corps :",
          ["le gammare parasité change de <b>comportement</b> : attiré par la lumière, il remonte à la surface et tournoie frénétiquement",
           "il devient une proie facile pour les oiseaux",
           "cycle du parasite : multiplication asexuée chez un premier hôte intermédiaire, <b>larves</b> chez le gammare (second hôte intermédiaire), <b>adulte</b> et reproduction sexuée dans l'intestin de l'oiseau (hôte définitif)",
           "un seul partenaire profite, au détriment de l'autre : habitat, nourriture et moyen de dispersion pour le parasite, c'est du <b>parasitisme</b>",
           "le phénotype de l'hôte change sans que son génome change"],
          "La prise de contrôle du gammare élargit aussi le phénotype du parasite : c'est un phénotype étendu."),
        P("Mutualisme et parasitisme", "deux-sens-symbiose",
          "Le mot « symbiose » a deux sens : lesquels ?",
          "Les deux usages existent chez les scientifiques :",
          ["sens <b>restreint</b> (endosymbioses, ver de Roscoff) : association durable à bénéfices réciproques, partenaires devenus interdépendants",
           "sens <b>large</b> : toute association étroite, intime et durable entre organismes d'espèces différentes, parasitisme compris",
           "en devoir : dire dans quel sens on l'emploie, ou parler de <b>mutualisme</b> et de <b>parasitisme</b>"]),
        P("Mutualisme et parasitisme", "symbiose-phenotype",
          "En quoi les symbioses diversifient-elles le phénotype des individus ?",
          "Mutualisme comme parasitisme :",
          ["elles modifient le <b>métabolisme</b> de l'hôte (le ver de Roscoff devient autotrophe)",
           "elles modifient son <b>comportement</b> (le gammare parasité remonte à la surface)",
           "elles modifient sa <b>survie</b>",
           "les caractéristiques de l'hôte changent <b>sans que son génome change</b>"]),
        P("Le phénotype étendu", "phenotype-etendu",
          "Qu'est-ce que le phénotype étendu ? Donne des exemples.",
          "Tous les caractères d'un organisme situés hors de son corps, surtout son comportement et l'environnement qu'il construit :",
          ["le <b>fourreau</b> de soie de la larve de phrygane, recouvert de graviers et de débris",
           "la tonnelle construite et décorée par le mâle du <b>jardinier satiné</b> pour attirer les femelles",
           "la <b>toile</b> et le cocon de l'araignée",
           "le <b>port de Marseille</b>, construit par l'espèce humaine",
           "la prise de contrôle d'autres organismes (le parasite du gammare)"],
          "Cet élargissement peut servir l'habitat, la survie ou l'attrait du partenaire sexuel : un moteur évolutif non génétique."),
        P("Le phénotype étendu", "mesanges",
          "Les mésanges bleues et les plantes aromatiques : décris l'exemple et ce qu'il montre.",
          "Un phénotype étendu qui protège les oisillons :",
          ["la femelle ajoute <b>chaque jour</b> des fragments frais de plantes aromatiques au nid, de la fin de sa construction à l'envol des jeunes",
           "cinq espèces se retrouvent dans plus d'un quart des nids (achillée, lavande, immortelle, menthe, pulicaire)",
           "elles sont riches en <b>terpènes</b>, insecticides, bactéricides et fongicides (le bêta-pinène de la lavande repousse les insectes)",
           "au Portugal, des aiguilles de pin parasol, riches en limonène, contre les puces et les poux",
           "le nid protège les oisillons des <b>parasites</b>"]),
        P("Les comportements appris", "chimpanze",
          "Le chimpanzé et la casse des noix : en quoi est-ce un comportement transmis sans les gènes ?",
          "Une culture :",
          ["le chimpanzé pose la noix sur une <b>enclume</b> (bois ou pierre) et la frappe avec un <b>percuteur</b>",
           "le savoir-faire se transmet depuis plus de deux cents générations : une culture de plus de 4 300 ans",
           "la casse des noix de <i>Coula</i> s'acquiert bien plus tard (vers 45 à 60 mois) que manger des fruits tendres : un long <b>apprentissage</b>",
           "un jeune élevé sans congénères n'atteint pas le niveau de ceux du groupe : le comportement n'est <b>pas inné</b>, il s'acquiert par observation et imitation"]),
        P("Les comportements appris", "oiseaux-baleines",
          "Le chant des oiseaux et celui des baleines à bosse : que montrent-ils ?",
          "Des comportements transmis par apprentissage, sans les gènes :",
          ["un oisillon <b>isolé</b> de ses congénères a un chant très éloigné de celui de son espèce : le chant n'est pas inné",
           "il le maîtrise par entraînement et apprentissage",
           "chez les baleines à bosse, seuls les mâles chantent ; le chant diffère selon la population et le moment, et des variations s'accumulent",
           "un nouveau chant apparaît d'abord chez les baleines d'Australie, puis un ou deux ans plus tard chez les populations plus à l'est : il se transmet d'une population à l'autre"]),
        P("Les comportements appris", "moteur-evolutif",
          "Pourquoi la transmission culturelle et comportementale est-elle un moteur évolutif ?",
          "Ce qu'il faut retenir :",
          ["des comportements se transmettent entre congénères par <b>observation</b> et <b>apprentissage</b>, sans les gènes",
           "un individu isolé ne les acquiert pas, ou incomplètement : ils ne sont pas innés",
           "les sources d'apprentissage varient (notamment dans les sociétés humaines) : les individus se <b>diversifient</b>",
           "selon leurs conséquences, ces comportements se maintiennent ou non : ils contribuent à l'évolution technique et culturelle des espèces"]),
        E("Mutualisme et parasitisme", "ex-roscoff",
          "Le ver de Roscoff, dont le tube digestif disparaît chez l'adulte",
          "Le mutualisme : nourri par la photosynthèse des micro-algues logées sous son épiderme, il leur offre un habitat."),
        E("Mutualisme et parasitisme", "ex-gammare",
          "Un gammare qui remonte à la surface, attiré par la lumière, et se fait manger par un oiseau",
          "Le parasitisme : le parasite modifie le comportement de son hôte, à son détriment, pour passer dans l'oiseau, son hôte suivant."),
        E("Le phénotype étendu", "ex-phrygane",
          "Le fourreau de soie et de graviers de la larve de phrygane",
          "Le phénotype étendu : un caractère situé hors du corps de l'organisme, construit avec des éléments du milieu."),
        E("Les comportements appris", "ex-oisillon",
          "Un oisillon isolé de tous ses congénères, dont le chant reste très éloigné de celui de son espèce",
          "Le chant n'est pas inné : il s'acquiert par apprentissage, une transmission non génétique."),
        E("Les comportements appris", "ex-baleines",
          "Un nouveau chant de baleines à bosse, apparu en Australie, puis retrouvé chez les populations plus à l'est, jusqu'en Polynésie",
          "Une transmission culturelle : le chant passe d'une population à l'autre par apprentissage, pas par les gènes."),
    ],
}


def extraire(html):
    k = _constantes(html, ["TERMINALE", "VOCAB", "GLOSSAIRE"])
    T, V, G = k["TERMINALE"], k["VOCAB"], k["GLOSSAIRE"]
    gloss = {}
    for gid, g in G.items():
        gloss[_norm(re.sub(r"\s*\(.*\)", "", g["mot"]))] = gid
        for m in g.get("mots") or []:
            gloss.setdefault(_norm(m), gid)

    def definition(cle, chap, terme, d, place=None, piege=None):
        c = {"k": cle, "t": "Définition", "q": terme, "qq": "Quelle est la définition ?", "r": d, "g": "def" + chap}
        x = []
        if place:
            x.append('<p class="pq-ctx">' + place + "</p>")
        if piege:
            x.append('<p class="pq-ctx">⚠ ' + piege + "</p>")
        if x:
            c["x"] = "".join(x)
        tn = _norm(re.sub(r"\s*\(.*\)", "", terme))
        if not any(len(w) > 3 and w in _norm(d) for w in re.split(r"[ /'-]+", tn)):
            c["inv"], c["qqi"] = True, "Quel est le terme ?"
        rc = _phrase1(d)
        if rc and rc != _sans(d):
            c["rc"] = rc
        return c

    unites = []
    for th in T:
        for pa in th["parts"]:
            for ch in pa["chapters"]:
                u = ch["id"]
                if not ch.get("html") or not ch.get("chap"):
                    continue   # page en attente : aucune carte (content gate)
                if ch.get("reserve"):
                    continue   # page encore réservée (reserve:true) : pas de cartes avant sa publication
                num = ch["chap"]["num"]
                defs = []
                voc = sorted((w for w in (V.get(num) or {}).get("mots", []) if w.get("u") == u), key=lambda w: not w.get("prof"))
                for w in voc:
                    gid = gloss.get(_norm(re.sub(r"\s*\(.*\)", "", w["m"])))
                    g = G.get(gid) if gid in PLACE_OK else None
                    defs.append(definition(u + "|def|" + w["m"], num, w["m"], w["d"], g and g.get("place"), g and g.get("piege")))
                for gid in GLOSSAIRE_PAGE.get(u, []):
                    g = G[gid]
                    defs.append(definition(u + "|glo|" + gid, num, g["mot"], g["definition"], g.get("place"), g.get("piege")))
                groupes, ordre = {}, []
                for partie, carte in CARTES.get(u, []):
                    carte = dict(carte, k=u + "|" + carte["k"])
                    if partie not in groupes:
                        groupes[partie] = []
                        ordre.append(partie)
                    groupes[partie].append(carte)
                if not CARTES.get(u):
                    print("svt : page publiée sans cartes rédigées, définitions seulement :", u)
                liste = [("Les mots à savoir", defs)] + [(p, groupes[p]) for p in ordre]
                if not any(c for _, c in liste):
                    continue
                titre = "Chapitre " + num + " : " + ch["title"]
                unites.append({
                    "id": u,
                    "titre": titre,
                    "court": COURT.get(u, "Ch. " + num + " · " + ch["title"]),
                    "paquets": paquets(liste),
                })
    ids = [x["id"] for x in unites]
    for u in CARTES:
        assert u in ids, "svt : cartes rédigées pour une page non publiée : " + u
    liens = []
    for u in ids:
        # dans « Réviser cette unité », après le bouton du QCM (sélecteur simple d'abord)
        liens.append({"ancre": "section.revbloc button[onclick=\"go('qcm-%s')\"]" % u, "unite": u,
                      "texte": "Apprendre ce chapitre par cœur", "place": "apres"})
    for u in ids:
        # en haut de la page, sous la carte mentale (:has, pris en charge par les navigateurs actuels)
        liens.append({"ancre": 'details.cmini:has(.cm[data-page="%s"])' % u, "unite": u,
                      "texte": "Apprendre ce chapitre par cœur", "place": "apres"})
    return {"nom": NOM, "liens": liens, "unites": unites}
