#!/usr/bin/env python3
"""Remplace les tirets cadratins d'incise (« — ») des textes des sites par la ponctuation ordinaire.

Demande de l'élève (03/12/2026) : les tirets cadratins font « texte d'IA ». Règles :
- seuls les tirets entourés d'espaces (« mot — mot ») sont touchés ; « O—H », « —CHO », une case « — » restent ;
- jamais dans une citation (entre « », “ ”, ou dans un élément de classe cite / quote), ni dans une réplique de
  dialogue (entre » et «), ni en tête de segment (attribution « — Auteur »), ni après une ponctuation (« chemins. —
  Leur voyage », « le ténébreux, — le veuf » : tirets d'auteur dans les textes cités) ;
- intervalle de dates (« 1919 — 1939 », « VIe s. — Ve s. ») : tiret demi-cadratin ;
- deux tirets dans la même phrase (incise) : « , X, », ou « (X) » si l'incise contient déjà une virgule ;
- « — e.g. … » / « — ex. … » : parenthèse jusqu'à la fin de la proposition ;
- un tiret seul : « : » (« : » insécable en français) quand ce qui suit explique ou énumère, sinon « , ».

Le texte d'un fichier est découpé en segments (entre guillemets droits non échappés, accents graves, retours à la
ligne), qui correspondent à peu près aux chaînes JavaScript et aux paragraphes HTML ; les balises de bloc (p, li, td,
br…) bornent les phrases.

Usage : python3 outils/style/tirets.py FICHIER… [--essai]   (--essai : affiche des exemples sans écrire)
         adoucir(texte) est aussi importable (cartes « Par cœur » : correspondance des anciennes clés).
"""
import re
import sys

ESP = "[   ]"
TIRET = re.compile(ESP + "—" + ESP)
SEG = re.compile(r'(?:[^"`\n\\]|\\.)+')
BLOC = re.compile(r"<(?:/?(?:p|li|td|th|div|h[1-6]|blockquote|ul|ol|tr|dd|dt|section|summary|figcaption)\b[^>]*|br\s*/?)>|\\n", re.I)
BALISE = re.compile(r"<[^>]*>")
FIN_PHRASE = re.compile(r"[.!?;](?=[\s\"<)\]]|$)")
OUVRANTS = "«“‘"
FERMANTS = "»”’"

FR_MOTS = set("le la les des du un une est et en dans pour qui que pas sur au aux ce cette son sa ses il elle ils elles on ne plus par avec".split())
EN_MOTS = set("the a an of to and is are in on for that which it its they this was were with by not as from be".split())

# après un tiret seul, ces débuts annoncent une explication ou une liste : « : »
EXPLIQUE_FR = re.compile(r"(elle|il|ils|elles|on|je|j['’]|tu|nous|vous|cette|cet|ces|ceux|celle|celui|c['’]|cela|ce|ça|ceci|tout|toute|tous|toutes|la|le|les|l['’]|un|une|des|son|sa|ses|leur|leurs|chaque|aucun|aucune|personne|rien|voilà|soit|autrement|d['’]où|preuve|signe)\b", re.I)
EXPLIQUE_EN = re.compile(r"(it|this|that|these|those|they|she|he|we|you|the|a|an|its|their|there|each|every|no|nothing|everything|hence|proof|namely)\b", re.I)
LIBELLE = re.compile(r"^(Chapitre|Chap\.|Partie|Fiche|Doc|Document|Exercice|Thème|Theme|Chapter|Part|Unit|Unité|Séquence|Épisode|Episode|Leçon|Lesson|Section|TP|Activité|Option|Case study|Étude|Worksheet|Step|Étape|Question|Sujet|Annexe|Méthode|Method|Volet|Niveau|Level|Bloc|Bilan|Key issue|Key term|Lecture|Reading|Type|Paire|Pair|Piste|Axe|Point|Temps|Acte|Act|Scène|Scene|Poème|Poem)\b.{0,14}$", re.I)
RELANCE = re.compile(r"(c['’]est-à-dire|that is|autrement dit|in other words|soit\b)", re.I)
EXPLIQUE_VERBE = re.compile(r"\b(est|sont|ont|était|sera|is|are|was|were|has|have|had|does|did|will)\b|\w(ed|ent)\b")
CONJ = re.compile(r"(et|mais|ou|donc|puis|ni|and|but|or|so|then|yet|nor)\b", re.I)
EXEMPLE = re.compile(r"(e\.g\.|i\.e\.|ex\.|par ex|for example|for instance|par exemple)", re.I)


DEFAUT = "fr"


def langue(s):
    mots = re.findall(r"[a-zàâçéèêëîïôûùüÿœ']+", s.lower())
    fr = sum(m in FR_MOTS for m in mots) + 2 * len(re.findall(r"[éèàçêù]", s))
    en = sum(m in EN_MOTS for m in mots)
    if fr == en:
        return DEFAUT
    return "fr" if fr > en else "en"


def dans_citation(s, i):
    """Vrai si la position i est entre des guillemets ouverts dans le segment."""
    m = None
    for m in re.finditer(r'class="[^"]*\b(cite|quote|citation|q)\b[^"]*"[^>]*>', s[:i]):
        pass
    if m and "</" not in s[m.end():i]:
        return True
    pile = 0
    for c in s[:i]:
        if c in "«“":
            pile += 1
        elif c in "»”" and pile:
            pile -= 1
    return pile > 0


def visible(s, fin):
    """Texte visible entre le tiret et la balise de bloc la plus proche (avant : fin=True ; après : fin=False)."""
    blocs = list(BLOC.finditer(s))
    if fin:
        s = s[blocs[-1].end():] if blocs else s
        return BALISE.sub("", s).strip()
    s = s[:blocs[0].start()] if blocs else s
    return BALISE.sub("", s).strip()


def colon(fr):
    return " : " if fr else ": "


def fin_proposition(s, j):
    m = re.compile(r"[.;!?](?=\s|$)|$").search(s, j)
    return m.start()


def adoucir(s, contexte=""):
    """Transforme un segment de texte. Rend le segment (inchangé s'il n'y a rien à faire).
    contexte : ce qui précède le segment sur la même ligne (pour savoir si un guillemet est ouvert)."""
    if "—" not in s:
        return s
    if "<title>" in s:
        return s
    # intervalles de dates (« 1919 — 1939 », « VIe s. av. J.-C. — Ve s. ») : tiret demi-cadratin
    s = re.sub(r"(\d|J\.-C\.|s\.|siècle|century|BC|AD)" + ESP + "\u2014" + ESP + r"(?=\d|[IVXL]+(?:e|er)?(?=[\s.,;)]|$))", "\\1 \u2013 ", s)
    fr = langue(s) == "fr"
    occ = [m for m in TIRET.finditer(s)]
    if not occ:
        return s
    expl = EXPLIQUE_FR if fr else EXPLIQUE_EN
    gardes = []
    for m in occ:
        a, b = m.start(), m.end()
        avant = visible(s[:a], fin=True)
        apres = visible(s[b:], fin=False)
        dialogue = avant[-1:] in FERMANTS and apres[:1] in OUVRANTS
        garde = (not avant or not apres or dialogue or dans_citation(contexte + s, len(contexte) + a)
                 or avant[-1] in "—–-:('+.?!…,;" or apres[0] in "—–-)'+")
        gardes.append(garde)
    sortie, pos, k = [], 0, 0
    libres = [m for m, g in zip(occ, gardes) if not g]
    while k < len(libres):
        m = libres[k]
        a, b = m.start(), m.end()
        # incise : un second tiret dans la même phrase
        libelle = LIBELLE.match(re.split(r"[.!?]\s", visible(s[:a], fin=True))[-1])
        if k + 1 < len(libres) and not libelle:
            m2 = libres[k + 1]
            inner = s[b:m2.start()]
            vin = BALISE.sub("", inner).strip()
            if len(vin) <= 160 and not FIN_PHRASE.search(vin) and not BLOC.search(inner):
                sortie.append(s[pos:a])
                if "," in vin or ":" in vin or expl.match(vin):
                    sortie.append(" (" + inner.strip() + ") ")
                else:
                    sortie.append(", " + inner.strip() + ", ")
                pos = m2.end()
                k += 2
                continue
        sortie.append(s[pos:a])
        ap = visible(s[b:], fin=False)
        mx = EXEMPLE.match(s[b:].lstrip())
        mi = re.match(r"\s*<(i|em)>", s[b:])
        fin_i = s.find("</" + mi.group(1) + ">", b) if mi else -1
        if mi and fin_i > 0 and re.match(r"\s*([.;]|$|</)", s[fin_i + len(mi.group(1)) + 3:]) and "<" not in BALISE.sub("", s[b:fin_i]):
            # exemple en italique en fin de proposition : entre parenthèses
            fin_i += len(mi.group(1)) + 3
            sortie.append(" (" + s[b:fin_i].strip() + ")")
            pos = fin_i
        elif mx:
            debut_ex = b + (len(s[b:]) - len(s[b:].lstrip())) + mx.end()
            fin = fin_proposition(s, debut_ex)
            sortie.append(" (" + s[b:fin].strip() + ")")
            pos = fin
        else:
            gauche = visible(s[:a], fin=True)
            gauche = re.split(r"[.!?]\s", gauche)[-1]
            droite = re.split(r"[.!?](?:\s|$)", ap)[0]
            deux_points = ":" in gauche or ":" in droite
            bloc = visible(s[:a], fin=True) + " " + ap
            titre = len(bloc) <= 90 and not re.search(r"[.!?;]", bloc.rstrip(".")) and not EXPLIQUE_VERBE.search(bloc)
            if RELANCE.match(ap) or CONJ.match(ap):
                sep = ", "
            elif titre:
                if not deux_points:
                    sep = colon(fr)
                else:
                    sep = ". " if LIBELLE.match(gauche) and ap[:1].isalpha() else ", "
            elif ap[:1].isupper() or ap[:1].isdigit():
                if not deux_points:
                    sep = colon(fr)
                elif LIBELLE.match(gauche):
                    sep = ". "
                else:
                    sep = ", "
            elif expl.match(ap) or ap[:1] in "«“(":
                sep = (" ; " if fr else "; ") if deux_points else colon(fr)
            else:
                sep = ", "
            sortie.append(sep)
            pos = b
            if sep == ". ":
                mm = re.match(r"\s*(?:<[^>]*>\s*)*", s[b:])
                j = b + mm.end()
                if j < len(s) and s[j].islower():
                    sortie.append(s[b:j] + s[j].upper())
                    pos = j + 1
        k += 1
    sortie.append(s[pos:])
    r = "".join(sortie)
    r = re.sub(r",\s*,", ",", r)
    r = re.sub(r",(\s*[.;!?])", r"\1", r)
    return r


ECHAPPES = {"\\u2014": "\u2014", "\\u2013": "\u2013", "\\u201c": "\u201c", "\\u201d": "\u201d", "\\u2018": "\u2018",
            "\\u2019": "\u2019", "\\u00ab": "\u00ab", "\\u00bb": "\u00bb"}


def traiter(texte):
    # dans les chaînes JavaScript, « \u2014 » et les guillemets échappés valent le caractère lui-même
    if "\\u2014" in texte:
        for a, b in ECHAPPES.items():
            texte = re.sub(r"(?<!\\)" + re.escape(a), b, texte)
    # commentaires HTML et /* … */ : invisibles, et certains servent de repères aux outils ; on n'y touche pas
    caches = []

    def cacher(m):
        caches.append(m.group(0))
        return "\u0000%d\u0000" % (len(caches) - 1)
    texte = re.sub(r"<!--.*?-->|/\*.*?\*/", cacher, texte, flags=re.S)
    n = [0]

    def rep(m):
        s = m.group(0)
        if "\u2014" not in s:
            return s
        debut = texte.rfind("\n", 0, m.start()) + 1
        contexte = texte[max(debut, m.start() - 400):m.start()]
        r = adoucir(s, contexte)
        if r != s:
            n[0] += s.count("—") - r.count("—")
        return r
    sortie = SEG.sub(rep, texte)
    return re.sub("\u0000(\\d+)\u0000", lambda m: caches[int(m.group(1))], sortie), n[0]


if __name__ == "__main__":
    essai = "--essai" in sys.argv
    if "--en" in sys.argv:
        DEFAUT = "en"
    for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
        t = open(p, encoding="utf-8").read()
        r, n = traiter(t)
        reste = len(TIRET.findall(r))
        print(f"{p} : {n} tirets remplacés, {reste} gardés (citations, dialogues)")
        if essai:
            import difflib, random
            a, b = t.split("\n"), r.split("\n")
            diffs = [(x, y) for x, y in zip(a, b) if x != y]
            random.seed(1)
            for x, y in random.sample(diffs, min(3, len(diffs))):
                for m in re.finditer(r".{0,70}—.{0,70}", x):
                    seg = m.group(0)
                    print("  -", seg)
                    print("  +", adoucir(seg))
                    break
        elif r != t:
            open(p, "w", encoding="utf-8").write(r)
