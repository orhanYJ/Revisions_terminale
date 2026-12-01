"""Cartes « Par cœur » de l'histoire-géographie DNL, tirées de dnl/index.html.

Les données du site sont des objets JSON écrits en constantes JavaScript (const H1 = {…};, ORAL, STRUCTURE…) :
on les lit directement, sans navigateur. Seuls les chapitres rédigés donnent des cartes (pas de « pending »,
au moins une partie) ; à l'oral, seuls les thèmes publiés dans ORAL.

Par chapitre (cartes en anglais, langue de l'épreuve ; le français du site dans « fr ») :
- dates de la frise (timeline) : événement -> date, et à l'envers ; date triable pour « remettre dans l'ordre »
  seulement quand elle ne chevauche aucune autre date de la frise (pas de « 1933 » face au « 30 Jan. 1933 ») ;
- idée -> exemple précis (en géographie, l'exemple situé ; la phrase « This shows… » et la ligne « Also: » vont
  dans le détail), et à l'envers : « What does this example show? » ;
- définitions du vocabulaire (terme -> définition, et à l'envers) ;
- chiffres clés (ce qu'ils mesurent -> le chiffre, et à l'envers) et personnages clés.
Les paquets de chaque sorte sont entrelacés (idées, dates, vocabulaire, chiffres…) pour varier les séances.

Oral (unité par thème) : pour chaque key issue, le jugement et le plan, puis le bilan de chaque partie
(points clés) ; pour chaque key term, la définition à savoir par cœur et les caractéristiques (points clés) ;
les questions du jury avec leurs réponses courtes.

Corrections et exclusions (erreurs du site, renvois internes) : voir CORRIGER et EXCLURE ci-dessous.
"""
import html as H
import json
import re
from commun import paquets, decouper

NOM = "Histoire-géo (DNL)"
SOURCE = "dnl/index.html"

CONFIG = {
    # le site n'a pas de mode sombre : palette « atlas » (parchemin, bleu de Prusse, or, rouge sceau)
    "couleurs": {
        "fond": "#FBF8F0", "fond2": "var(--paper, #F2ECDE)",
        "encre": "var(--ink, #1F2433)", "encre2": "#5A5241", "trait": "var(--line-2, #B9AB89)",
        "acc": "var(--slate, #17233F)", "acc-fonce": "var(--hist, #8E2F2A)", "sur-acc": "#F6F1E4",
        "vert": "var(--geo, #2C5F5B)", "rouge": "#9E2B25",
    },
    "polices": {"texte": "'Inter', system-ui, sans-serif", "titre": "'Cormorant Garamond', Georgia, 'Times New Roman', serif"},
    # en-tête du téléphone (barre bleu de Prusse) ; sur ordinateur, la barre est cachée : le lien de la barre latérale prend le relais
    "bouton": {"avant": ".mobile-bar .lang-mob", "classe": "pq-atlas", "libelle": "Par cœur"},
    "css_hote": (
        ".mobile-bar .pq-ouvrir{flex:none;display:inline-flex;align-items:center;gap:5px;height:28px;padding:0 9px;margin-left:auto;"
        "border:1px solid rgba(184,146,79,.7);border-radius:14px;background:rgba(184,146,79,.14);color:#F2ECDE;"
        "font:600 12px/1 'Inter',system-ui,sans-serif;letter-spacing:.01em;cursor:pointer;white-space:nowrap}"
        ".mobile-bar .pq-ouvrir svg{width:15px;height:15px;color:#D9B56E}"
        ".mobile-bar .pq-ouvrir .pq-pastille{background:#B8924F;color:#17233F;box-shadow:0 0 0 2px #17233F}"
        ".mobile-bar .pq-ouvrir+.lang-mob{margin-left:8px}"
        # téléphone : dans un chapitre, l'icône seule laisse la place au titre ; le libellé reste sur l'accueil (boussole)
        "@media (max-width:560px){.mobile-bar .pq-ouvrir{width:34px;padding:0;justify-content:center}"
        ".mobile-bar .pq-ouvrir span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}"
        ".mobile-bar:has(.mb-code .compass) .pq-ouvrir{width:auto;padding:0 9px}"
        ".mobile-bar:has(.mb-code .compass) .pq-ouvrir span{position:static;width:auto;height:auto;overflow:visible;clip:auto}}"
        "@media (max-width:374px){.mobile-bar{gap:8px}.mobile-bar:has(.mb-code .compass) .pq-ouvrir{width:34px;padding:0}"
        ".mobile-bar:has(.mb-code .compass) .pq-ouvrir span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}"
        # liens dans la page : fiche d'atlas (filet or, coin plié), pas d'ombre pleine
        ".pq-lien{border:1px solid #B9AB89;border-left:4px solid #8E2F2A;border-radius:4px;background:#FBF8F0;color:#1F2433;"
        "box-shadow:0 1px 0 rgba(23,35,63,.06),0 6px 14px -10px rgba(23,35,63,.5);font-family:'Inter',system-ui,sans-serif}"
        ".pq-lien:active{transform:translateY(1px);box-shadow:0 1px 0 rgba(23,35,63,.06)}"
        ".pq-lien .pq-i{border-radius:50%;background:#17233F;color:#D9B56E;box-shadow:inset 0 0 0 2px #17233F,inset 0 0 0 3px #B8924F}"
        ".hero-title .pq-lien{margin:12px 0 2px;font-size:14px;line-height:1.3;font-weight:600;letter-spacing:0;text-transform:none}"
        ".hero-title .pq-lien small{font-size:12px}"
        ".oral-page .chap-hero>.pq-lien{max-width:560px}"
        # barre latérale (ordinateur, et tiroir du téléphone) : comme le bouton « Practice »
        ".sidebar .pq-lien{width:calc(100% - 4px);margin:4px 2px 4px;padding:9px 11px;gap:9px;border:1px solid #B8924F;border-radius:6px;"
        "background:rgba(184,146,79,.10);color:#F2ECDE;box-shadow:none;font-size:13px}"
        ".sidebar .pq-lien:hover{background:rgba(184,146,79,.24)}"
        ".sidebar .pq-lien .pq-i{width:26px;height:26px;background:none;box-shadow:none;color:#D9B56E}"
        ".sidebar .pq-lien .pq-i svg{width:18px;height:18px}"
        ".sidebar .pq-lien small{font-size:11px;opacity:.7}"
    ),
    "skin": "dnl",
}

# ---------------------------------------------------------------- lecture des constantes du site

def _const(html, nom):
    m = re.search(r"(?m)^\s*const " + nom + r"\s*=\s*", html)
    assert m, "constante absente : " + nom
    return json.JSONDecoder().raw_decode(html, m.end())[0]


def e(s):
    return H.escape(str(s), quote=False)


# ---------------------------------------------------------------- corrections (erreurs du site) et exclusions

# (chapitre, texte fautif, texte juste) : appliqué aux textes anglais et français avant de faire les cartes
CORRIGER = [
    # vote nazi de juillet 1932 : 37,3 % (H1 et les résultats officiels : 37,27 %) ; H2 écrit 37,4 %
    ("H2", "37.4%", "37.3%"), ("H2", "37,4 %", "37,3 %"),
    # la ligne de démarcation n'est pas abolie en novembre 1942 (invasion de la zone libre) mais le 1er mars 1943
    ("H3", "The line separating the occupied zone from the “free zone” until November 1942.",
           "The line separating the occupied zone from the “free zone” (1940–1942)."),
    ("H3", "La ligne séparant la zone occupée de la « zone libre » jusqu'en novembre 1942.",
           "La ligne séparant la zone occupée de la « zone libre » (1940-1942)."),
]

# cartes écartées (clé k, ou début de clé) : erreurs du site ou contenu qui n'est pas à savoir par cœur
EXCLURE = {
    "H3|def|government in exile",                     # la France libre n'est pas un gouvernement en exil
    "H3|date|Hitler defines the New Order before the Reichstag",   # citation du 11/12/1941 sans source vérifiable
    "H3|ex|Intro|The New European Order (key term)",  # même citation
    "H2|ex|III.2|Discredited today, appeasement",     # phrase bancale dans l'exemple (Canada / India)
    "H2|ex|Intro|1929 opened two crises at once",     # l'exemple décrit l'ouverture du chapitre, pas un fait
    "H1|pers|Melita Maschmann",                       # connue seulement comme source d'une étude de documents
    "H1|chiffre|The stock market tripled",            # la question donne la réponse (×3)
    "G1|chiffre|Arctic routes",                       # la question énumère les trois routes
    "G1|chiffre|Nuclear-powered aircraft carrier",    # la question donne la réponse (« only … have one »)
}
# exemples qui parlent d'un document ou d'un exercice plutôt que d'un fait : écartés
EXEMPLE_META = re.compile(r"^(The sources of the document study|The Willenberg map as a DBQ|The three questions)", re.I)


def nettoyer(t):
    """Retire les renvois internes au site (études de documents, sources numérotées, panneaux « ci-dessous »)."""
    t = str(t)
    M = "\x00"   # marque : la lettre qui suit un renvoi retiré en tête de phrase passe en capitale
    t = re.sub(r"\s*\((?:DBQ \d+ (?:below|ci-dessous))\)", "", t)
    t = re.sub(r",? (?:such as|comme la) [Ss]ource \d+ (?:of the document study on|de l'étude de documents sur) [^,)]+,?", "", t)
    t = re.sub(r",? (?:whose testimony is in the document study on|dont le témoignage figure dans l'étude de documents sur) \w+,", ",", t)
    t = re.sub(r",? (?:studied in the document study on|étudié dans l'étude de documents sur la) \w+,", "", t)
    t = re.sub(r"\s*\((?:[^()]*?(?:document study|étude de documents|[Ss]ource \d)[^()]*)\)", "", t)
    t = re.sub(r"(^|(?<=[.;:] ))(?:Document study|Étude de documents)(?: (?:on|sur) (?:la |le |les |l')?[\w\-éè]+)?(?:, (?:[Ss]ource|[Dd]ocument) [\w\d]+)?\s*:\s*", r"\1" + M, t)
    t = re.sub(r"(^|(?<=[.;] ))(?:[Ss]ource \d+|[Dd]ocument [A-Z])\s*:\s*", r"\1" + M, t)
    t = re.sub(r":? see “Points to watch”| : voir « Points de vigilance »", "", t)
    t = re.sub(r" — (?:the animation below follows those steps to 1939|l'animation ci-dessous suit ces marches jusqu'en 1939)", "", t)
    t = re.sub(r"\s*(?:The three questions and the site's answers are in the panel below\.|Les trois questions et les réponses du site sont dans le panneau ci-dessous\.)", "", t)
    # renvois à la structure du site (« key term », « case study », « le chapitre »)
    t = re.sub(r"\s*\((?:key term|case study #?\d+)\)", "", t)
    t = re.sub(r"\s*—\s*(?:the chapter's Key Term|le Key Term du chapitre)(?=[.,])", "", t)
    t = re.sub(r"\s*(?:Key Term of the chapter|Key Term du chapitre)\.", "", t)
    t = re.sub(r"^(?:Case study|Étude de cas) #?\d+\s*(?:—|:)\s*", M, t)
    t = re.sub(r"^The chapter opens with a photograph of ", "A photograph shows ", t)
    t = re.sub(r"(?<=[.] )The chapter opens with a photograph of ", "A photograph shows ", t)
    t = re.sub(r"(?<=[.] )Le chapitre s'ouvre sur une photographie de ", "Une photographie montre des ", t)
    t = re.sub(r"^The photograph that opens this section: ", "A photograph: ", t)
    t = re.sub(r"^La photographie qui ouvre cette partie : ", "Une photographie : ", t)
    t = re.sub(M + r"(\W*)(\w)", lambda m: m.group(1) + m.group(2).upper(), t).replace(M, "")
    t = re.sub(r"\s+([,.])(?=\s|$)", r"\1", t)
    t = re.sub(r"\s{2,}", " ", t).strip()
    return t[:1].upper() + t[1:] if t else t


def corriger(code, obj):
    s = json.dumps(obj, ensure_ascii=False)
    for c, a, b in CORRIGER:
        if c == code:
            s = s.replace(json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
    return json.loads(s)


def exclu(k):
    return any(k == x or k.startswith(x) for x in EXCLURE)


# ---------------------------------------------------------------- dates

MOIS = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}


def _point(txt, annee_fin=None):
    """Une date (« 24 Oct. 1929 », « July 2018 », « 1936 », « Summer 1940 », « Mid-1990s »…) -> (début, fin) en AAAAMMJJ."""
    t = txt.strip().lower().replace(".", "")
    m = re.search(r"(\d{4})s\b", t)
    if m:   # décennie
        y = int(m.group(1))
        return ((y + 3) * 10000 + 101, (y + 7) * 10000 + 1231) if "mid" in t else (y * 10000 + 101, (y + 9) * 10000 + 1231)
    m = re.search(r"(\d{4})", t)
    y = int(m.group(1)) if m else annee_fin
    if y is None:
        return None
    mo = next((v for k, v in MOIS.items() if re.search(r"\b" + k, t)), None)
    d = re.match(r"(?:from\s+)?(\d{1,2})\b(?!\d)", t)
    if "summer" in t:
        return (y * 10000 + 601, y * 10000 + 931)
    if "late" in t:
        return (y * 10000 + 901, y * 10000 + 1231)
    if mo and d:
        v = y * 10000 + mo * 100 + int(d.group(1))
        return (v, v)
    if mo:
        return (y * 10000 + mo * 100 + 1, y * 10000 + mo * 100 + 31)
    return (y * 10000 + 101, y * 10000 + 1231)


def intervalle(txt):
    """Intervalle couvert par une date de frise, en AAAAMMJJ (début, fin)."""
    t = txt.replace("–", "-").replace("—", "-").strip()
    if re.fullmatch(r"\d{4}-\d{2}", t):   # 1918-19
        a = int(t[:4]); b = int(t[:2] + t[5:])
        return (a * 10000 + 101, b * 10000 + 1231)
    parts = [p for p in re.split(r"\s*-\s*(?=\S)", t) if p]
    if len(parts) == 2 and not re.match(r"^\d{4}s", parts[1]):
        fin = _point(parts[1])
        an = fin[1] // 10000 if fin else None
        deb = _point(parts[0], an)
        # « 28-29 Oct 1929 », « 26 May-4 June 1940 » : le mois ou l'année manquent dans la première moitié
        if deb and fin and re.fullmatch(r"\d{1,2}", parts[0].strip()):
            deb = (fin[0] // 100 * 100 + int(parts[0]), fin[0] // 100 * 100 + int(parts[0]))
        if deb and fin:
            return (deb[0], fin[1])
    return _point(t)


def num(v):
    """AAAAMMJJ -> nombre triable AAAA.MMJJ"""
    return round(v // 10000 + (v % 10000) / 10000, 4)


# ---------------------------------------------------------------- cartes d'un chapitre

def cartes_dates(code, C):
    tl, tf = C["timeline"], C["fr"].get("timeline", [])
    ivs = [intervalle(d) for d, _ in tl]
    out = []
    compte = {}
    for d, _ in tl:
        compte[d] = compte.get(d, 0) + 1
    for i, (d, ev) in enumerate(tl):
        k = code + "|date|" + ev
        if exclu(k):
            continue
        df, evf = tf[i] if i < len(tf) else (None, None)
        c = {"k": k, "t": "Date", "q": e(nettoyer(ev)), "qq": "When?", "r": '<span class="pq-date">' + e(d) + "</span>", "g": "date", "dl": d, "ev": nettoyer(ev)}
        if compte[d] == 1:
            c["inv"] = True
            c["qqi"] = "What happened?"
        a = ivs[i]
        if a:
            c["_iv"] = a   # intervalle couvert ; la date triable est posée par dates_triables()
        if evf:
            c["fr"] = "<b>" + e(df) + "</b> — " + e(nettoyer(evf))
        out.append((a[0] if a else 0, i, c))
    out.sort(key=lambda x: (x[0], x[1]))
    return [c for _, _, c in out]


def dates_triables(cartes):
    """« Remettre dans l'ordre » ne doit jamais être ambigu, y compris entre chapitres (révisions mêlées) :
    on garde d'abord les dates les plus précises (jour, puis mois, puis année), et une date n'est retenue que si
    elle ne chevauche aucune date déjà retenue (« 1933 » écarté face au « 30 Jan. 1933 », les périodes écartées).
    Deux dates identiques restent permises : le moteur n'en prend qu'une par exercice."""
    pris = []
    for c in sorted(cartes, key=lambda c: (c["_iv"][1] - c["_iv"][0], c["_iv"][0])):
        a = c.pop("_iv")
        if a[1] - a[0] > 1231:   # plus d'un an : une période, pas une date à ordonner
            continue
        if any(b != a and not (b[1] < a[0] or b[0] > a[1]) for b in pris):
            continue
        pris.append(a)
        c["date"] = num(a[0])


def couper_exemple(ex):
    """Exemple du site -> (exemple situé, détail : phrase « This shows… » et ligne « Also: »)."""
    lignes = [l.strip() for l in nettoyer_lignes(ex) if l.strip()]
    if not lignes:
        return "", ""
    m = re.match(r"^([\s\S]*?)\s*((?:This shows|This is why|Cela montre)[\s\S]*)$", lignes[0])
    tete, lien = (m.group(1), m.group(2)) if m and m.group(1) else (lignes[0], "")
    det = []
    if lien:
        det.append("<p><i>" + e(lien) + "</i></p>")
    for l in lignes[1:]:
        det.append("<p>" + e(l) + "</p>")
    return tete, "".join(det)


def nettoyer_lignes(ex):
    return [nettoyer(l) for l in str(ex or "").split("\n")]


def cartes_idees(code, C):
    groupes = []
    for s in C["sections"]:
        if s["num"] in ("✓", "Bac") or not s.get("ideas"):
            continue
        cs = []
        for idea in s["ideas"]:
            if not idea.get("example"):
                continue
            k = code + "|ex|" + s["num"] + "|" + idea["title"]
            if exclu(k) or EXEMPLE_META.match(idea["example"]):
                continue
            ex, det = couper_exemple(idea["example"])
            if not ex:
                continue
            c = {"k": k, "t": "Example", "q": e(nettoyer(idea["title"])), "qq": "Give a precise example (place, date, figure).",
                 "r": e(ex), "g": "exemple", "inv": True, "qqi": "Which idea does this example show?"}
            if det:
                c["x"] = det
            fr = idea.get("fr") or {}
            if fr.get("title") and fr.get("ex"):
                exf, detf = couper_exemple(fr["ex"])
                c["fr"] = "<b>" + e(nettoyer(fr["title"])) + "</b><br>Ex. — " + e(exf) + (detf.replace("<p>", " ").replace("</p>", "") if detf else "")
            cs.append(c)
        titre = s["num"] + " · " + nettoyer(s["title"])
        groupes.append((titre, cs))
    return groupes


def cartes_vocab(code, C):
    groupes = []
    for g in C["vocab"]:
        cs = []
        for terme, terme_fr, df, df_fr in g["items"]:
            k = code + "|def|" + terme
            if exclu(k):
                continue
            c = {"k": k, "t": "Definition", "q": e(terme), "qq": "Define it.", "r": e(nettoyer(df)), "g": "def",
                 "inv": True, "qqi": "Which term is defined here?"}
            if terme_fr and df_fr:
                c["fr"] = "<b>" + e(terme_fr) + "</b> : " + e(nettoyer(df_fr))
            cs.append(c)
        groupes.append(("Vocabulary · " + g["group"], cs))
    return groupes


def cartes_chiffres(code, C):
    kf, kff = C["keyFigures"], C["fr"].get("keyFigures", {})
    nums, pers = [], []
    for i, (n, m) in enumerate(kf.get("numbers", [])):
        mq = nettoyer(m)
        k = code + "|chiffre|" + m
        if exclu(k):
            continue
        c = {"k": k, "t": "Key figure", "q": e(mq), "qq": "What is the figure?", "r": '<span class="pq-chiffre">' + e(n) + "</span>", "g": "chiffre",
             "inv": True, "qqi": "What does this figure measure?"}
        f = kff.get("numbers", [])
        if i < len(f):
            c["fr"] = "<b>" + e(f[i][0]) + "</b> — " + e(nettoyer(f[i][1]))
        nums.append(c)
    for i, (n, m) in enumerate(kf.get("people", [])):
        k = code + "|pers|" + n
        if exclu(k):
            continue
        d = re.sub(r";[^;]*\b(?:[Ss]ource \d|document study)[^;]*$", "", m)
        d = nettoyer(d)
        c = {"k": k, "t": "Key person", "q": e(n), "qq": "Who was this, and what did they do?", "r": e(d), "g": "personne",
             "inv": True, "qqi": "Who is it?"}
        f = kff.get("people", [])
        if i < len(f):
            c["fr"] = "<b>" + e(f[i][0]) + "</b> — " + e(nettoyer(re.sub(r";[^;]*\b(?:source \d|étude de documents)[^;]*$", "", f[i][1])))
        pers.append(c)
    return nums, pers


def entrelacer(flux):
    """Prend un paquet de chaque flux à tour de rôle (idées, dates, vocabulaire, chiffres…)."""
    out, i = [], 0
    flux = [list(f) for f in flux if f]
    while any(flux):
        f = flux[i % len(flux)]
        if f:
            out.append(f.pop(0))
        i += 1
    return out


def chapitre(code, C, court):
    C = corriger(code, C)
    dates = cartes_dates(code, C)
    p_dates = decouper(dates, "Timeline")
    for p in p_dates:   # « Timeline · 1918–19 → 1931 »
        p["titre"] = "Timeline · " + p["cartes"][0]["dl"] + " → " + p["cartes"][-1]["dl"]
    p_idees = paquets(cartes_idees(code, C))
    p_vocab = paquets(cartes_vocab(code, C))
    nums, pers = cartes_chiffres(code, C)
    p_chiffres = paquets([("Key figures", nums)]) + paquets([("Key people", pers)])
    return {
        "id": code.lower(),
        "titre": code + " — " + C["title"],
        "court": code + " · " + court,
        "paquets": entrelacer([p_idees, p_dates, p_vocab, p_chiffres]),
    }


# ---------------------------------------------------------------- oral

def _sans(t, prefixe):
    t = re.sub(r"^\s*" + prefixe + r"\s*:\s*", "", t)
    return t[:1].upper() + t[1:]


def _lst(pts):
    return "<ul>" + "".join("<li>" + e(p) + "</li>" for p in pts) + "</ul>"


def oral(th, D):
    sujet = "History" if th["subject"] == "hist" else "Geography"
    n = th["id"].split("-t")[1]
    paq = []
    for idx, it in enumerate(D["issues"], 1):
        en, fr = it["en"], it["fr"]
        intro, parties, concl = en["sections"][0], en["sections"][1:-1], en["sections"][-1]
        intro_f, parties_f = fr["sections"][0], fr["sections"][1:-1]
        jug = next((p for p in intro["pts"] if p.startswith("Judgement")), None)
        jug_f = next((p for p in intro_f["pts"] if p.startswith("Jugement")), None)
        bil = [next((p for p in s["pts"] if p.startswith("Assessment")), s["pts"][-1]) for s in parties]
        bil_f = [next((p for p in s["pts"] if p.startswith("Bilan")), s["pts"][-1]) for s in parties_f]
        base = "oral|" + it["id"]
        cs = [{
            "k": base + "|plan", "t": "Key issue · judgement and plan", "q": e(it["q"]),
            "qq": "Your judgement, then your three parts?", "r": "Judgement and plan:",
            "pts": [e(jug or "")] + [e(s["t"]) for s in parties],
            "fr": "<b>" + e(it["q_fr"]) + "</b>" + _lst([jug_f or ""] + [s["t"] for s in parties_f]),
        }, {
            "k": base + "|bilans", "t": "Key issue · assessments", "q": e(it["q"]),
            "qq": "What does each part conclude, and what is your final answer?", "r": "The assessment at the end of each part, then the conclusion:",
            "pts": [e(s["t"].split(".")[0] + ". " + _sans(b, "Assessment")) for s, b in zip(parties, bil)] + [e(concl["pts"][0])],
            "fr": "<b>" + e(it["q_fr"]) + "</b>" + _lst([s["t"].split(".")[0] + ". " + _sans(b, "Bilan") for s, b in zip(parties_f, bil_f)] + [fr["sections"][-1]["pts"][0]]),
        }]
        cs += jury(base, en, fr, "Jury · key issue %d" % idx)
        court = it["q"] if len(it["q"]) <= 48 else it["q"][:46].rsplit(" ", 1)[0] + "…"
        paq.append(("Key issue %d · %s" % (idx, court), cs))
    for it in D["terms"]:
        en, fr = it["en"], it["fr"]
        sec = {s["t"]: s for s in en["sections"]}
        sec_f = fr["sections"]
        defi, traits = en["sections"][0], next((s for s in en["sections"] if s["t"].startswith("Key features")), en["sections"][2])
        defi_f, traits_f = sec_f[0], sec_f[[s["t"] for s in en["sections"]].index(traits["t"])]
        base = "oral|" + it["id"]
        c1 = {"k": base + "|def", "t": "Key term · definition", "q": e(it["q"]), "qq": "Your definition, word for word?",
              "r": e(defi["pts"][0]), "g": "oral-def", "inv": True, "qqi": "Which key term is this?",
              "fr": "<b>" + e(it["q_fr"]) + "</b> : " + e(defi_f["pts"][0])}
        if len(defi["pts"]) > 1:
            c1["x"] = _lst(defi["pts"][1:])
        cs = [c1, {
            "k": base + "|traits", "t": "Key term · key features", "q": e(it["q"]),
            "qq": "Its key features, each with an example?", "r": "Key features:",
            "pts": [e(p) for p in traits["pts"]],
            "fr": "<b>" + e(it["q_fr"]) + "</b>" + _lst(traits_f["pts"]),
        }]
        cs += jury(base, en, fr, "Jury · " + it["q"])
        paq.append(("Key term · " + it["q"], cs))
    titre = "Oral — " + sujet + ", " + th["theme"][0].replace("Theme " + n + ": ", "Theme " + n + " · ")
    return {"id": "oral-" + th["id"], "titre": titre, "court": "Oral · " + sujet + " T" + n, "paquets": paquets(paq)}


def jury(base, en, fr, t):
    out = []
    for i, (q, rep) in enumerate(en.get("jury", [])):
        court = (en.get("jury_court") or [])[i] if i < len(en.get("jury_court") or []) else rep
        c = {"k": base + "|jury|" + q, "t": t, "q": e(q), "qq": "Short answer for the jury?", "r": e(court)}
        if court != rep:
            c["x"] = "<p>" + e(rep) + "</p>"
        jf, jcf = fr.get("jury", []), fr.get("jury_court", [])
        if i < len(jf):
            c["fr"] = "<b>" + e(jf[i][0]) + "</b> " + e(jcf[i] if i < len(jcf) else jf[i][1])
        out.append(c)
    return out


# ---------------------------------------------------------------- extraction

COURT = {"H1": "The Crash of 1929", "H2": "Totalitarian regimes", "H3": "World War Two", "G1": "Maritime areas"}


def extraire(html):
    struct = _const(html, "STRUCTURE")
    syl = _const(html, "ORAL_SYLLABUS")
    ORAL = _const(html, "ORAL")
    unites, liens = [], []
    for subj in ("hist", "geo"):
        for theme in struct[subj]["themes"]:
            for code, nom in theme["chapters"]:
                try:
                    C = _const(html, code)
                except AssertionError:
                    continue
                if C.get("pending") or not any(s.get("ideas") for s in C.get("sections", [])):
                    continue   # chapitre en attente : aucune carte
                u = chapitre(code, C, COURT.get(code, nom))
                unites.append(u)
                liens.append({"ancre": ".chap-root:has(#ess-" + code + ") h1.hero-title", "unite": u["id"], "place": "dans",
                              "texte": "Apprendre ce chapitre par cœur",
                              "sous": "Dates, définitions, chiffres, exemples : des cartes qui reviennent"})
            # l'oral du thème, après ses chapitres
            th = next((t for t in syl if t.get("fait") and t["subject"] == subj and t["theme"][0].split(":")[0] == theme["name"].split(" —")[0]), None)
            D = th and ORAL.get(th["id"])
            if D and (D.get("issues") or D.get("terms")):
                u = oral(th, D)
                unites.append(u)
                liens.append({"ancre": ".oral-page:has([id^=\"oral-" + th["id"] + "-\"]) .chap-hero > .hero-cartouche", "unite": u["id"],
                              "place": "apres", "texte": "Apprendre l'oral par cœur",
                              "sous": "Jugements, plans, définitions, questions du jury"})
    vues, doublons = set(), []
    for u in unites:   # un terme défini deux fois (deux groupes de vocabulaire) : on garde la première carte
        for p in u["paquets"]:
            garde = []
            for k in p["cartes"]:
                if k["k"] in vues:
                    doublons.append(k["k"])
                else:
                    vues.add(k["k"]); garde.append(k)
            p["cartes"] = garde
        u["paquets"] = [p for p in u["paquets"] if p["cartes"]]
    dates_triables([k for u in unites for p in u["paquets"] for k in p["cartes"] if "_iv" in k])
    # accès général : barre latérale (ordinateur, tiroir du téléphone), sous le bouton « Practice »
    liens.append({"ancre": ".sidebar .train-btn", "place": "apres", "texte": "Par cœur", "sous": "Dates, définitions, exemples, oral"})
    return {"nom": NOM, "liens": liens, "unites": unites}
