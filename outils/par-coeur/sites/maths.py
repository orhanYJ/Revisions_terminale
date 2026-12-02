"""Cartes « Par cœur » des maths (« CQFD »), tirées de maths/index.html.

maths/index.html est généré par outils/specialites/maths/build.py : le contenu des chapitres y est dans
les objets CH1…CH15 (texte en HTML enrichi, formules entre $…$ écrites en LaTeX réduit, rendues en MathML
par l'objet TeX de la page). Node évalue la partie « données » du script de la page (avant l'application),
puis les formules des cartes sont rendues en MathML par le même TeX.fmt : les cartes s'affichent comme le site.

Une unité = un chapitre rédigé, dans l'ordre du menu du site. Trois sortes de cartes :
- les encadrés du cours [def|…], [thm|…], [prop|…] : le nom → l'énoncé exact (définitions et théorèmes
  qui portent un vrai nom posés aussi à l'envers ; énoncé → nom tapé au clavier pour un nom court) ;
  le renvoi entre parenthèses (« Démonstration exigible », « chapitre 4 »…) passe dans le détail ;
  un encadré dont le nom est déjà une flashcard du chapitre n'est pas repris ;
- les flashcards du site (onglet « Flashcards »), telles quelles (sauf ce qui est marqué « hors programme ») ;
- les méthodes en étapes (onglet « Méthodes » et encadrés [meth|…] du cours dont le corps est une liste
  de 2 à 6 étapes) : réponse à points clés.
Rien n'est rédigé ici : tout vient de la page. Les versions courtes (qc / rc) de l'exercice « relier »
sont les mêmes textes écrits en ligne (fractions a/b, exposants, indices… : lin()), le moteur n'affichant là
que du texte ; un énoncé trop long pour « relier » n'en a pas (il reste dans le QCM).
Groupes (g) : def (définitions, nom tapé à l'envers), enonce (théorèmes, propriétés), formule (flashcard dont
la réponse n'est qu'une formule), fait (autre flashcard courte) ; un énoncé très long n'a pas de groupe
(ni QCM ni « relier » : seulement de tête).
"""
import json, re, subprocess, unicodedata
from commun import paquets

NOM = "Maths"
SOURCE = "maths/index.html"

CONFIG = {
    "couleurs": {
        "fond": "var(--papier2, #FFFDF7)", "fond2": "var(--papier, #FBF8EF)",
        "encre": "var(--pq-encre, #1B2A5E)", "encre2": "var(--pq-encre2, #4D5779)", "trait": "var(--ligne2, #D2C9AF)",
        "acc": "var(--bleu, #2343A8)", "acc-fonce": "var(--pq-bleu-fonce, #1A3285)", "sur-acc": "var(--sur-c, #FFFFFF)",
        "vert": "var(--pq-vert, #23774F)", "rouge": "var(--pq-rouge, #C2372B)",
    },
    "polices": {"texte": "var(--sans, system-ui, sans-serif)", "titre": "var(--serif, Georgia, serif)"},
    # le bouton se pose dans l'en-tête, juste avant le bouton du thème ; icône seule sur téléphone
    "bouton": {"avant": "header.tete #bTheme", "classe": "ic-btn pq-maths", "libelle": "Par cœur",
               "flottant": "right:16px;bottom:90px"},
    "css_hote": (
        # alias des couleurs du site : le calque nomme --encre, --rouge… ses propres couleurs (var(--encre) y bouclerait)
        ":root{--pq-encre:var(--encre);--pq-encre2:var(--encre2);--pq-vert:var(--vert);--pq-rouge:var(--rouge);--pq-bleu-fonce:#1A3285}"
        ':root[data-theme="sombre"]{--pq-bleu-fonce:#C3DBF7}'
        '@media (prefers-color-scheme:dark){:root:not([data-theme="clair"]){--pq-bleu-fonce:#C3DBF7}}'
        # bouton de l'en-tête : un ic-btn du site (carré 44 px), libellé visible seulement en grand écran
        "header.tete .pq-ouvrir{color:var(--bleu)}"
        "header.tete .pq-ouvrir svg{width:21px;height:21px}"
        "header.tete .pq-ouvrir>span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}"
        "header.tete .pq-ouvrir .pq-pastille{top:-5px;right:-6px;background:var(--rouge);color:var(--sur-c);box-shadow:0 0 0 2px var(--papier)}"
        "@media (min-width:900px){header.tete .pq-ouvrir{width:auto;gap:8px;padding:0 14px 0 12px;font:600 .95rem/1 var(--sans)}"
        "header.tete .pq-ouvrir>span{position:static;width:auto;height:auto;clip:auto;overflow:visible}}"
        # téléphone étroit : un peu moins d'écart entre les éléments de l'en-tête
        "@media (max-width:380px){header.tete{gap:6px;padding-left:10px;padding-right:10px}header.tete .marque{gap:6px}}"
        # liens « Apprendre ce chapitre par cœur » : une fiche bristol posée dans le carnet
        ".pq-lien.pq-lien{position:relative;margin:16px 0 18px;padding:13px 16px 13px 14px;border:1px solid var(--ligne2);border-radius:4px;"
        "background:var(--papier2) linear-gradient(transparent 0 calc(100% - 1px),color-mix(in srgb,var(--bleu) 14%,transparent) 0) 0 30px/100% 22px;"
        "border-top:3px solid color-mix(in srgb,var(--rouge) 70%,transparent);color:var(--encre);font-family:var(--sans);font-weight:600;"
        "box-shadow:var(--ombre);transform:rotate(-.35deg);transition:transform .2s}"
        ".pq-lien.pq-lien:hover{transform:rotate(0) translateY(-1px)}"
        ".pq-lien.pq-lien:active{transform:scale(.99)}"
        ".pq-lien.pq-lien .pq-i{border-radius:8px;background:var(--bleu);color:var(--sur-c)}"
        ".pq-lien.pq-lien small{font-weight:400;color:var(--encre2);opacity:1}"
        "@media (prefers-reduced-motion:reduce){.pq-lien.pq-lien{transition:none;transform:none}}"
    ),
    "skin": "maths",
}

# rendu des formules dans le calque (Shadow DOM) : la police « Carnet Math » est déclarée par la page
CSS = (
    "math{font-family:var(--math,\"Carnet Math\",\"STIX Two Math\",\"Cambria Math\",math);font-size:1.08em}"
    "math[display=\"block\"]{margin:.4em 0;overflow-x:auto;overflow-y:hidden;max-width:100%}"
    ".mb{display:block;text-align:center;margin:.5em 0;padding:.1em 0;overflow-x:auto;overflow-y:hidden;line-height:2.2}"
    ".mb>math{line-height:normal;vertical-align:middle}"
    ".nw{white-space:nowrap}"
    ".m-red{color:var(--rouge)}.m-blue{color:var(--acc)}.m-hl{background:var(--pq-surligne,rgba(255,226,74,.55))}"
    ".q math,.o-r math,.r math,.x math,.pts math{font-size:1.06em}"
    ".r ul,.x ul,.r ol,.x ol{margin:.4em 0;padding-left:1.25em}.r li,.x li{margin:.2em 0}"
    ".pq-ex{margin-top:8px;padding:8px 10px;border-left:3px solid var(--acc);background:color-mix(in srgb,var(--acc) 6%,var(--fond))}"
    ".pq-piege{margin-top:8px;padding:8px 10px;border-left:3px solid var(--rouge);background:color-mix(in srgb,var(--rouge) 6%,var(--fond))}"
    ".pq-ex b:first-child,.pq-piege b:first-child{display:block;font-size:.85em;letter-spacing:.03em}"
    ".q small{font-family:var(--f-texte);font-weight:600;font-size:.62em;color:var(--encre2);display:block;margin-top:2px}"
)

# ---------------------------------------------------------------------------------------------
# Lecture de la page par Node : données des chapitres, puis rendu des formules
# ---------------------------------------------------------------------------------------------
_NODE = r"""
const vm = require('vm');
let entree = ''; process.stdin.on('data', d => entree += d); process.stdin.on('end', () => {
  const E = JSON.parse(entree);
  const m = E.html.match(/<script>\n([\s\S]*?)<\/script>\s*<\/body>/);
  if (!m) throw new Error('script principal introuvable');
  const i = m[1].indexOf('/* ---------- CQFD — application');
  if (i < 0) throw new Error('repère « CQFD — application » introuvable');
  const ctx = {}; ctx.window = ctx; vm.createContext(ctx);
  vm.runInContext(m[1].slice(0, i), ctx);
  let out;
  if (E.mode === 'lire') {
    out = ctx.CHAPITRES.filter(c => c.statut === 'ok').map(c => ({ id: c.id, num: c.num, titre: c.titre, court: c.court,
      cours: c.cours.map(s => ({ id: s.id, titre: s.titre, html: s.html })), cartes: c.cartes,
      methodes: (c.methodes || []).map(x => ({ t: x.t, h: x.h })) }));
  } else out = E.textes.map(t => ctx.TeX.fmt(t));
  process.stdout.write(JSON.stringify(out));
});
"""


def _node(entree):
    r = subprocess.run(["node", "-e", _NODE], input=json.dumps(entree), capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError("lecture de maths/index.html : " + r.stderr[-800:])
    return json.loads(r.stdout)


# ---------------------------------------------------------------------------------------------
# Texte en ligne (exercice « relier », qui n'affiche que du texte) : LaTeX réduit → Unicode
# ---------------------------------------------------------------------------------------------
GREC = dict(alpha="α", beta="β", gamma="γ", delta="δ", epsilon="ϵ", varepsilon="ε", theta="θ", lambda_="λ", mu="μ", pi="π",
            sigma="σ", phi="φ", varphi="φ", omega="ω", Delta="Δ", Omega="Ω", Sigma="Σ", ell="ℓ")
GREC["lambda"] = GREC.pop("lambda_")
OPS = dict(leq="⩽", le="⩽", geq="⩾", ge="⩾", neq="≠", ne="≠", times="×", cdot="·", pm="±", mp="∓", to="→", rightarrow="→",
           Rightarrow="⇒", Leftarrow="⇐", iff="⇔", Leftrightarrow="⇔", notin="∉", subset="⊂", cup="∪", cap="∩", forall="∀",
           exists="∃", approx="≈", circ="∘", ldots="…", dots="…", cdots="⋯", mapsto="↦", lt="<", gt=">", colon=":",
           setminus="∖", prime="′", sim="∼", equiv="≡", leftarrow="←", perp="⊥", parallel="∥", emptyset="∅", ast="∗", mid="∣")
OPS["in"] = "∈"
OPS["|"] = "‖"
ENS = dict(R="ℝ", N="ℕ", Z="ℤ", Q="ℚ", C="ℂ")
CAL = dict(P="𝒫", C="𝒞", B="ℬ", D="𝒟", E="ℰ", F="ℱ")
FONCS = {"ln", "exp", "cos", "sin", "tan", "max", "min", "log"}
REL = set("=<>⩽⩾≠≈⇔⇒⇐→∈≡∼")
SUP = dict(zip("0123456789+-−=()nikpaxbcdeftmjruvsyzhlowg", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁿⁱᵏᵖᵃˣᵇᶜᵈᵉᶠᵗᵐʲʳᵘᵛˢʸᶻʰˡᵒʷᵍ"))
SUB = dict(zip("0123456789+-−=()aeoxhklmnpstijruv", "₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥ"))


class _Lin:
    def __init__(self, s):
        self.s, self.i = s.replace("{,}", ","), 0

    def fin(self):
        return self.i >= len(self.s)

    def blanc(self):
        while not self.fin() and self.s[self.i] in " \n\t":
            self.i += 1

    def groupe(self):
        self.blanc()
        if self.fin():
            return ""
        if self.s[self.i] == "{":
            self.i += 1
            r = self.liste("}")
            self.i += 1
            return r
        return self.atome()

    def brut(self):
        self.blanc()
        if self.s[self.i] != "{":
            self.i += 1
            return self.s[self.i - 1]
        d, j = 0, self.i
        while j < len(self.s):
            d += {"{": 1, "}": -1}.get(self.s[j], 0)
            if d == 0:
                break
            j += 1
        t = self.s[self.i + 1:j]
        self.i = j + 1
        return t

    def liste(self, fin=None):
        out = ""
        while not self.fin():
            c = self.s[self.i]
            if fin and c == fin:
                break
            if c == "}" and not fin:
                self.i += 1
                continue
            a = self.atome()
            out += self.scripts(a)
        return out

    def scripts(self, base):
        while True:
            self.blanc()
            if self.fin():
                return base
            c = self.s[self.i]
            if c == "^":
                self.i += 1
                base += _exposant(self.groupe(), SUP, "^")
            elif c == "_":
                self.i += 1
                base += _exposant(self.groupe(), SUB, "_")
            elif c == "'":
                self.i += 1
                base += "′"
            else:
                return base

    def atome(self):
        self.blanc()
        if self.fin():
            return ""
        c = self.s[self.i]
        if c == "{":
            return self.groupe()
        if c == "\\":
            return self.commande()
        self.i += 1
        if c == "-":
            return "−"
        if c == "*":
            return "×"
        if c == "~":
            return " "
        if c == "&":
            return " "
        if c in "=<>":
            return " " + c + " "
        return c

    def commande(self):
        m = re.match(r"\\([A-Za-z]+|.)", self.s[self.i:])
        self.i += len(m.group(0))
        n = m.group(1)
        if n in ("frac", "dfrac", "tfrac"):
            a, b = self.groupe(), self.groupe()
            return "\x01" + _par(a, True) + "/" + _par(b, False) + "\x02"
        if n == "sqrt":
            a = self.groupe()
            return "√" + (a if re.fullmatch(r"[\w′]+", a) else "(" + a + ")")
        if n == "binom":
            a, b = self.groupe(), self.groupe()
            return "(" + b + " parmi " + a + ")"
        if n in ("text", "mathrm", "operatorname"):
            return self.brut()
        if n == "mathbb":
            l = self.brut()
            return ENS.get(l, l)
        if n == "mathcal":
            l = self.brut()
            return CAL.get(l, l)
        if n in ENS:
            return ENS[n]
        if n in ("e", "i"):
            return n
        if n in GREC:
            return GREC[n]
        if n in FONCS:
            self.blanc()
            suite = self.s[self.i:self.i + 1]
            colle = suite in ("(", "'", "^", "_", "") or self.s.startswith("\\left", self.i)
            return "\x03" + n + ("" if colle else " ")
        if n == "lim":
            r = "lim"
            self.blanc()
            if self.s[self.i:self.i + 1] == "_":
                self.i += 1
                r += "(" + self.groupe().strip() + ")"
            return r + " "
        if n in ("sum", "prod", "int"):
            r = {"sum": "Σ", "prod": "Π", "int": "∫"}[n]
            bas = haut = None
            for _ in range(2):
                self.blanc()
                if self.s[self.i:self.i + 1] == "_":
                    self.i += 1
                    bas = self.groupe().strip()
                elif self.s[self.i:self.i + 1] == "^":
                    self.i += 1
                    haut = self.groupe().strip()
            if bas is not None or haut is not None:
                r += "[" + (bas or "") + (" → " + haut if haut else "") + "]"
            return r + " "
        if n == "infty":
            return "∞"
        if n in OPS:
            o = OPS[n]
            return " " + o + " " if o in REL else o
        if n in ("quad", "qquad"):
            return "   "
        if n in (",", ";", ":", "displaystyle", "!", "left", "right") or re.fullmatch(r"(big|Big|bigg|Bigg)[lr]?", n):
            if n in ("left", "right"):
                self.blanc()
                if self.s[self.i:self.i + 1] == ".":
                    self.i += 1
            return " " if n in (",", ";", ":") else ""
        if n in ("{", "}", "%", "$", "#", "&"):
            return n
        if n == "\\":
            return " ; "
        if n == "abs":
            return "|" + self.groupe() + "|"
        if n == "overline":
            return _combine(self.groupe(), "̅")
        if n in ("vec", "overrightarrow"):
            return _combine(self.groupe(), "⃗")
        if n in ("widehat", "hat"):
            return _combine(self.groupe(), "̂")
        if n in ("red", "hl", "blue"):
            return self.groupe()
        if n in ("begin", "end"):
            self.brut()
            return " "
        return n


def _combine(t, accent):
    return "".join(ch + accent for ch in t) if len(t) <= 1 else t + accent


def _exposant(t, table, signe):
    t = t.strip()
    if t and all(ch in table for ch in t):
        return "".join(table[ch] for ch in t)
    return signe + (t if len(t) == 1 else "(" + t + ")")


FACTEUR = re.compile(r"\d+(?:[.,]\d+)?[⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ]*|√?[A-Za-zα-ωΔΩΣℓ∞ℬ𝒫][′\u20d7\u0305]*[⁰¹²³⁴⁵⁶⁷⁸⁹ⁿᵏᵖ₀₁₂₃₄₅₆₇₈₉ₙₖᵢ]*"
                     r"(?:\((?:[^()]|\([^()]*\))*\))?!?|√?\((?:[^()]|\([^()]*\))*\)!?")


def _par(t, haut):
    """Parenthèses autour d'un numérateur (s'il contient une opération) ou d'un dénominateur
    (s'il n'est pas un seul facteur : n, 2ⁿ, f′(x), (n−k)!, √n…)."""
    t = t.strip()
    if not haut:
        return t if FACTEUR.fullmatch(t) else "(" + t + ")"
    d, barre = 0, False
    for k, ch in enumerate(t):
        if ch == "|":
            barre = not barre
        d += {"(": 1, ")": -1, "[": 1, "]": -1}.get(ch, 0)
        if d == 0 and not barre and k > 0 and (ch in "+−-=×·/ ,;" or ch in REL):
            return "(" + t + ")"
    return t


def lin(h):
    """HTML enrichi du site (texte + $…$) → une ligne de texte brut lisible."""
    morceaux = re.split(r"(\$\$[\s\S]+?\$\$|\$[^$]+?\$)", h)
    out = ""
    for k, m in enumerate(morceaux):
        if k % 2:
            out += _Lin(m.strip("$")).liste()
        else:
            m = re.sub(r"<br\s*/?>|</li>|</p>", " ; ", m)
            m = re.sub(r"<[^>]+>", "", m)
            out += m.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&").replace("&nbsp;", " ")
    # nom de fonction collé à ce qui précède (n ln a) : une espace
    out = re.sub(r"(?<=[\w)′∞])\x03", " ", out).replace("\x03", "")
    # fraction collée à un facteur (1/a e^x, ln 1/a) : entre parenthèses ; des plus intérieures aux plus larges
    while "\x01" in out:
        def par(m):
            av, f, ap = m.group(1), m.group(2), m.group(3)
            colle = (av and re.match(r"[\w)′√∞]", av)) or (ap and re.match(r"[\w(√∞]", ap))
            return av + ("(" + f + ")" if colle else f) + ap
        out = re.sub(r"(.?)\x01([^\x01\x02]*)\x02(.?)", par, out, count=1, flags=re.S)
    out = re.sub(r"\s+", " ", out)
    out = re.sub(r"\s+([,.)])", r"\1", out).replace("( ", "(")
    out = re.sub(r"(;\s*)+", "; ", out)
    return out.strip(" ;")


# ---------------------------------------------------------------------------------------------
# Cartes
# ---------------------------------------------------------------------------------------------
LABS = {"def": "Définition", "prop": "Propriété", "thm": "Théorème", "meth": "Méthode"}
QQ = {"def": "Quelle est la définition ?", "prop": "Que dit cette propriété ?", "thm": "Énonce le théorème."}
QQI = {"def": "Quel est ce terme ?", "prop": "De quelle propriété s'agit-il ?", "thm": "Quel est ce théorème ?"}
# noms d'encadrés trop généraux pour être posés seuls : on ajoute le titre de la partie du cours,
# et la carte n'est pas posée à l'envers
GENERIQUES = {"rappel", "comparaison", "composition", "composee", "derivee", "derivees", "consequences", "proprietes", "comparer",
              "principe", "formules", "les deux sens", "d'autres methodes", "cas general", "le modele", "critere pratique",
              "les calculs usuels", "un taux d'accroissement", "un taux d'accroissement celebre", "composees", "allure des courbes",
              "regles de calcul", "somme des termes", "unicite et references", "limites de reference", "limites aux bornes",
              "existence (admise ici)", "caracterisations (admises)", "mots et chemins", "fonctions continues",
              "toutes les primitives", "calculs en coordonnees", "lire une representation parametrique"}
# encadrés dont le nom est un vrai nom à retenir (posés à l'envers même pour une propriété)
NOMMES_PROP = {"relation de chasles", "principe additif", "principe multiplicatif", "formules de polarisation", "symetrie et relation de pascal"}
# noms posés à l'envers mais pas à taper au clavier (plusieurs notions dans un même nom)
PAS_TAPE = {"cosinus et sinus d'un reel", "base, repere", "base et repere orthonormes", "vecteur, translation"}
# encadrés qui ne font que rappeler un énoncé déjà en carte (ils fausseraient le QCM)
EXCLUS = {"rappel"}
RENVOI = re.compile(r"\s*\(((?:[^()]|\([^()]*\))*?(?:[Dd]émonstration|chapitre \d|onglet)(?:[^()]|\([^()]*\))*?)\)\s*\.?")
BOITE = re.compile(r"\[(def|prop|thm|ex|meth|piege|hist)(?:\|([^\]]*))?\]([\s\S]*?)\[/\]")


def _sans_formules(h):
    return re.sub(r"\$[^$]*\$", "", re.sub(r"\$\$[\s\S]*?\$\$", "", h))


def _norm(s):
    s = unicodedata.normalize("NFD", lin(s).lower())
    return re.sub(r"\s+", " ", "".join(c for c in s if unicodedata.category(c) != "Mn")).strip()


def _sous_boites(h):
    """[ex|…] et [piege|…] → encadrés simples (dans le détail d'une carte)."""
    def rep(m):
        t, titre, corps = m.groups()
        cls = "pq-piege" if t == "piege" else "pq-ex"
        lab = {"ex": "Exemple", "piege": "Piège", "hist": "Histoire"}.get(t, LABS.get(t, t))
        return '<div class="%s"><b>%s</b>%s</div>' % (cls, lab + (" · " + titre if titre else ""), corps.strip())
    return BOITE.sub(rep, h)


def _encadre(cid, sec, t, titre, corps, noms_flash):
    """Une carte par encadré de définition, de théorème ou de propriété."""
    assert "[" not in _sans_formules(corps), "maths, %s : encadré imbriqué dans « %s »" % (cid, titre)
    titre = titre.strip()
    n = _norm(titre)
    if n in noms_flash or n in EXCLUS:
        return None
    renvois = [m.group(1).strip() for m in RENVOI.finditer(corps)]
    enonce = RENVOI.sub(" ", corps).strip()
    enonce = re.sub(r"\s+(<br>|</li>)", r"\1", enonce)
    generique = re.sub(r"\s*\([^)]*\)$", "", n) in GENERIQUES or n in GENERIQUES
    q = titre + ("<small> — " + sec + "</small>" if generique else "")
    if n in PAS_TAPE:
        q = '<span class="pq-t">' + q + "</span>"
    x = ['<p class="pq-ctx">Cours · ' + sec + "</p>"]
    for r in renvois:
        x.append('<p class="pq-ctx">' + r[0].upper() + r[1:].rstrip(".") + ".</p>")
    k = {"k": cid + "|" + t + "|" + titre, "t": LABS[t], "q": q, "qq": QQ[t], "r": enonce, "x": "".join(x)}
    nom_vrai = not generique and (t != "prop" or n in NOMMES_PROP)
    # le terme ne doit pas se lire dans l'énoncé (sinon la carte à l'envers ne demande rien)
    mots = [m for m in re.findall(r"[a-z]{4,}", re.sub(r"\s*\([^)]*\)", "", n)) if m not in ("dans", "avec", "pour", "sous")]
    corps_n = set(re.findall(r"[a-z]+", _norm(enonce)))
    if nom_vrai and mots and not all(m in corps_n for m in mots):
        k["inv"] = 1
        k["qqi"] = QQI[t]
    longueur = len(lin(enonce))
    if t == "def" and longueur <= 220:
        k["g"] = "def"
    elif t != "def" and longueur <= 180:
        k["g"] = "enonce"
    if "g" in k:
        k["qc"], k["rc"] = lin(q.split("<small>")[0]), lin(enonce)
    return k


def _flash(cid, q, r):
    k = {"k": cid + "|flash|" + q, "t": "Flashcard", "q": q, "qq": "La réponse ?", "r": r}
    reste = _sans_formules(r)
    formule = not re.search(r"[A-Za-zÀ-ÿ]{3,}", re.sub(r"<[^>]+>", "", reste))
    longueur = len(lin(r))
    if formule:
        k["g"] = "formule"
    elif longueur <= 150:
        k["g"] = "fait"
    if "g" in k:
        k["qc"], k["rc"] = lin(q), lin(r)
    return k


def _regrouper(groupes):
    """Parties du cours voisines réunies jusqu'à 4 cartes au moins (7 au plus) ; le titre nomme les deux premières."""
    out = []
    for titre, cartes in groupes:
        if not cartes:
            continue
        if out and len(out[-1][1]) < 4 and len(out[-1][1]) + len(cartes) <= 7:
            out[-1][0].append(titre)
            out[-1][1].extend(cartes)
        else:
            out.append(([titre], list(cartes)))
    return [(" · ".join(t[:2]) + (" · …" if len(t) > 2 else ""), c) for t, c in out]


def _methode(cid, titre, h, ou):
    """Méthode dont le corps est une liste de 2 à 6 étapes → carte à points clés."""
    sans = BOITE.sub("", h).strip()
    m = re.fullmatch(r"(?:<p>([\s\S]*?)</p>\s*)?<(ol|ul)>([\s\S]*?)</\2>(?:\s*<p>([\s\S]*?)</p>)?", sans)
    if not m:
        return None
    pts = [li.strip() for li in re.findall(r"<li>([\s\S]*?)</li>", m.group(3))]
    if not 2 <= len(pts) <= 6:
        return None
    amorce = m.group(1) or ("Les étapes :" if m.group(2) == "ol" else "Les points clés :")
    x = ""
    if m.group(4):
        x += "<p>" + m.group(4) + "</p>"
    for b in BOITE.finditer(h):
        x += _sous_boites(b.group(0))
    k = {"k": cid + "|meth|" + titre, "t": "Méthode", "q": titre, "qq": "Les étapes ou points clés ?", "r": amorce, "pts": pts}
    k["x"] = '<p class="pq-ctx">' + ou + "</p>" + x
    return k


def _texte_rendu(h):
    """Ce que le moteur lit d'un HTML rendu (textContent) : balises ôtées, MathML compris."""
    t = re.sub(r"<[^>]+>", "", h)
    t = re.sub(r"&#x2061;|&#160;", " ", t).replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    return re.sub(r"\s+", " ", t).strip()


LIEN_CH = '#main:has(.onglets a[href="#%s/cours"])'


def extraire(html):
    chapitres = _node({"mode": "lire", "html": html})
    unites, textes = [], []
    for c in chapitres:
        cid = c["id"]
        noms_flash = {_norm(q) for q, _ in c["cartes"]}
        groupes, titres_meth = [], set()
        for s in c["cours"]:
            cartes = []
            for m in BOITE.finditer(s["html"]):
                t, titre, corps = m.groups()
                if t in ("def", "thm", "prop"):
                    k = _encadre(cid, s["titre"], t, titre or "", corps, noms_flash)
                    if k:
                        cartes.append(k)
                elif t == "meth" and titre:
                    k = _methode(cid, titre, corps.strip(), "Cours · " + s["titre"])
                    if k:
                        cartes.append(k)
                        titres_meth.add(_norm(titre))
            groupes.append((s["titre"], cartes))
        groupes = _regrouper(groupes)
        # ce que le site marque « hors programme » n'est pas à apprendre par cœur pour le bac
        groupes.append(("Flashcards", [_flash(cid, q, r) for q, r in c["cartes"] if not re.search(r"hors[ -]programme", q + r, re.I)]))
        meth = []
        for x in c["methodes"]:
            if _norm(x["t"]) in titres_meth:
                continue
            k = _methode(cid, x["t"], x["h"].strip(), "Méthodes du chapitre")
            if k:
                meth.append(k)
        groupes.append(("Méthodes", meth))
        groupes = [(lin(t), cartes) for t, cartes in groupes]   # titres de paquets en texte (formules écrites en ligne)
        unites.append({"id": cid, "titre": "Chapitre %d — %s" % (c["num"], lin(c["titre"])), "court": lin(c["court"]), "paquets": paquets(groupes)})

    # rendu des formules (MathML) en une seule fois
    champs = ("q", "r", "x")
    for u in unites:
        for p in u["paquets"]:
            for k in p["cartes"]:
                for ch in champs:
                    if ch in k:
                        textes.append(k[ch])
                textes.extend(k.get("pts", []))
    rendus = iter(_node({"mode": "rendre", "html": html, "textes": textes}))
    for u in unites:
        for p in u["paquets"]:
            for k in p["cartes"]:
                for ch in champs:
                    if ch in k:
                        k[ch] = next(rendus)
                # exercice « relier » : texte en ligne s'il est court ; un énoncé long en est écarté
                # (le moteur n'y prend une carte sans version courte que si son texte fait 110 caractères au plus)
                for ch, src in (("qc", "q"), ("rc", "r")):
                    if ch in k and len(k[ch]) > 110 and len(_texte_rendu(k[src])) > 110:
                        del k[ch]
                if "pts" in k:
                    k["pts"] = [next(rendus) for _ in k["pts"]]

    liens = []
    for u in unites:
        cid = u["id"]
        liens.append({"ancre": (LIEN_CH % cid) + " .cinq", "unite": cid, "place": "apres",
                      "texte": "Apprendre ce chapitre par cœur", "sous": "Définitions, théorèmes, formules et méthodes, en cartes qui reviennent"})
        liens.append({"ancre": '[data-cartes="%s"]' % cid, "unite": cid, "place": "avant",
                      "texte": "Apprendre ces cartes par cœur", "sous": "Avec les énoncés du cours, et des révisions espacées"})
        liens.append({"ancre": (LIEN_CH % cid) + " .fiche", "unite": cid, "place": "avant",
                      "texte": "Apprendre ce chapitre par cœur", "sous": "Les énoncés à savoir, en cartes qui reviennent"})
    liens.append({"ancre": '#main:has(.onglets a.on[href="#entrainement/cartes"]) .filtres', "place": "avant",
                  "texte": "Tout le programme par cœur", "sous": "Les quinze chapitres, en révisions espacées"})
    return {"nom": NOM, "css": CSS, "liens": liens, "unites": unites}
