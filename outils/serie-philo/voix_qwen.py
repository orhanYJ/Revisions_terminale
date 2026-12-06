"""Voix de la série par clonage local (Qwen3-TTS, modèle Base, licence Apache 2.0, gratuit et sans limite).

Chaque voix part d'un court enregistrement de référence (voix_ref/*.wav, voix de synthèse créées pour la série,
choisies par le père le 30/10/2026) : le timbre reste exactement le même d'un passage et d'un épisode à l'autre.
Le modèle ne donne pas l'instant des mots : la reconnaissance vocale (faster-whisper) les retrouve, puis on les
recale sur le texte lu. Un passage mal dit (transcription trop éloignée du texte) est refait avec une autre graine.

Écrit, pour chaque passage, <chemin>.mp3 et <chemin>.json : [[début, durée, mot du texte], …], le même format que
les voix edge-tts, pour que generer.py n'ait rien d'autre à changer.
Lent sur processeur (environ 10 s de calcul par seconde de voix) : prévoir 2 h pour un épisode de 12 min.
"""
import difflib, json, os, re, subprocess

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
REF = {
    "narrateur": (os.path.join(ICI, "voix_ref", "narrateur.wav"),
                  "Imagine une pierre qu'on lance en l'air. Si elle pouvait penser, elle croirait voler parce qu'elle "
                  "l'a décidé ! Et nous… sommes-nous vraiment différents de cette pierre ?"),
    "citations": (os.path.join(ICI, "voix_ref", "citations.wav"),
                  "Imagine une pierre qu'on lance en l'air. Si elle pouvait penser, elle croirait voler parce qu'elle "
                  "l'a décidé ! Et nous… sommes-nous vraiment différents de cette pierre ?"),
    # voix anglaises (04/11/2026), créées par description (Qwen3-TTS VoiceDesign) pour Dancing at Lughnasa
    "narrateur_en": (os.path.join(ICI, "voix_ref", "narrateur_en.wav"),
                     "Picture a kitchen in Donegal, in the summer of nineteen thirty-six. Five sisters, a wireless that "
                     "crackles, and a memory that refuses to stay still. Let's look closely at how it all begins."),
    "cit_en_m": (os.path.join(ICI, "voix_ref", "cit_en_m.wav"),
                 "When I cast my mind back to that summer, different kinds of memories offer themselves to me."),
    "cit_en_f": (os.path.join(ICI, "voix_ref", "cit_en_f.wav"),
                 "Do you want the whole countryside to be laughing at us? Women of our years, mature women, dancing?"),
}
# mots que la reconnaissance juge souvent incertains dans un texte de sciences, alors que la voix est juste
JARGON = {"prime", "primes", "égal", "égale", "égalent", "sur", "moins", "plus", "fois", "barre", "alpha", "gamma", "delta", "lambda", "sigma", "puissance"}
LANGUES = {"fr": "French", "en": "English"}
_modele, _prompts, _whisper = None, {}, None
SANS_CHIFFRES = []
# règles de liaison contrôlées sur chaque prise (liaisons.py) : None (pas de contrôle), "fr" (liaisons obligatoires),
# "maths" (en plus : jamais de liaison devant une lettre ou un nombre d'une formule) ; réglé par generer.py (LIAISONS)
LIAISONS = "fr"


def _charger():
    global _modele, _whisper
    if _modele is None:
        import torch
        from qwen_tts import Qwen3TTSModel
        from faster_whisper import WhisperModel
        torch.set_num_threads(os.cpu_count() or 4)
        # Hugging Face répond parfois 429 (trop de requêtes) au chargement : on patiente et on réessaie
        # (le mode hors ligne ne marche pas : qwen_tts interroge l'API même quand le modèle est en cache)
        import time
        for essai in range(8):
            try:
                _modele = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
                break
            except Exception as err:
                if essai == 7 or "429" not in str(err):
                    raise
                print(f"Hugging Face 429, nouvel essai dans {60 * (essai + 1)} s", flush=True)
                time.sleep(60 * (essai + 1))
        local = os.path.isdir(os.path.expanduser("~/.cache/huggingface/hub/models--Systran--faster-whisper-small"))
        _whisper = WhisperModel("small", device="cpu", compute_type="int8", local_files_only=local)
        # nombres écrits en lettres par la transcription (11/11/2026) : sans cela « quarante et un » devient « 41 »,
        # le mot du texte n'est pas retrouvé et son instant est deviné (sous-titres, contrôle des liaisons)
        tk = _whisper.hf_tokenizer
        SANS_CHIFFRES[:] = [-1] + [i for i in range(tk.get_vocab_size()) if any(c.isdigit() for c in (tk.id_to_token(i) or ""))]
    return _modele


_registres = {}


def registre(voix):
    """Hauteur médiane (Hz) de la voix de référence : sert à repérer une prise partie dans l'aigu."""
    if voix not in _registres:
        import librosa, prosodie
        y, sr = librosa.load(REF[voix][0], sr=16000, mono=True)
        _registres[voix] = prosodie.profil(y, sr)[1]
    return _registres[voix]


def _prompt(voix):
    if voix not in _prompts:
        wav, txt = REF[voix]
        _prompts[voix] = _charger().create_voice_clone_prompt(ref_audio=wav, ref_text=txt)
    return _prompts[voix]


def _norm(m):
    return re.sub(r"[^0-9a-zàâäçéèêëîïôöûùüœæ]", "", m.lower())


def _mots_du_texte(lu):
    return [(mm.start(), mm.group(0)) for mm in re.finditer(r"[\wÀ-ÿœæ'’-]+", lu)]


def _caler(lu, mots_w, duree):
    """Associe à chaque mot du texte un instant, d'après les mots reconnus (appariement, puis interpolation)."""
    mt = _mots_du_texte(lu)
    a = [_norm(w) for _, w in mt]
    b = [_norm(w[2]) for w in mots_w]
    t = [None] * len(mt)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            t[blk.a + k] = (mots_w[blk.b + k][0], mots_w[blk.b + k][1])
    # interpolation des mots non reconnus entre leurs voisins
    connus = [i for i, x in enumerate(t) if x]
    for i in range(len(t)):
        if t[i]:
            continue
        av = max([j for j in connus if j < i], default=None)
        ap = min([j for j in connus if j > i], default=None)
        d0 = t[av][0] + t[av][1] if av is not None else 0.0
        d1 = t[ap][0] if ap is not None else duree
        n = (ap if ap is not None else len(t)) - (av if av is not None else -1)
        k = i - (av if av is not None else -1)
        t[i] = (d0 + (d1 - d0) * (k - 1) / n, (d1 - d0) / n)
    return [[round(x[0], 3), round(max(0.05, x[1]), 3), w] for x, (_, w) in zip(t, mt)]


def _en_lettres(texte):
    """Les nombres écrits en chiffres par la reconnaissance (« 633 », « 6,63 ») passent en lettres, comme le texte lu :
    sans cela, un passage chiffré paraît mal dit alors que la voix est juste."""
    try:
        from num2words import num2words
    except ImportError:
        return texte
    def un(m):
        x = m.group(0).replace("\u202f", "").replace(" ", "")
        try:
            if "," in x or "." in x:
                e, d = re.split(r"[,.]", x, 1)
                return num2words(int(e), lang="fr") + " virgule " + " ".join([num2words(int(d), lang="fr")] if not d.startswith("0") else [num2words(int(c), lang="fr") for c in d])
            return num2words(int(x), lang="fr")
        except Exception:
            return m.group(0)
    return re.sub(r"\d[\d\u202f ]*(?:[,.]\d+)?", un, texte)


def _score(lu, texte_reconnu):
    """Ressemblance lettre à lettre (la découpe en mots de la reconnaissance diffère parfois : « l' » + « intelligence »)."""
    return difflib.SequenceMatcher(None, _norm(lu), _norm(_en_lettres(texte_reconnu)), autojunk=False).ratio()


def _decouper(texte, maxi=170):
    """Phrases du passage ; une phrase trop longue est coupée à un point-virgule ou à deux-points."""
    res = []
    for ph in re.split(r"(?<=[.?!…])\s+", texte.strip()):
        ph = ph.strip()
        if not ph:
            continue
        if len(ph) > maxi:
            bouts = [b.strip() for b in re.split(r"(?<=[;:])\s+", ph) if b.strip()]
            acc = ""
            for b in bouts:
                if acc and len(acc) + len(b) > maxi:
                    res.append(acc); acc = b
                else:
                    acc = (acc + " " + b).strip()
            if acc:
                res.append(acc)
        else:
            res.append(ph)
    return res


SILENCE_FIN = {"?": 0.5, "!": 0.45, "…": 0.5, ":": 0.26, ";": 0.26}   # après une phrase, dans un passage (sinon 0,38 s)


def _rogner(a, sr, seuil=0.006, marge=0.04):
    idx = np.where(np.abs(a) > seuil)[0]
    if not len(idx):
        return a
    d = max(0, idx[0] - int(marge * sr)); f = min(len(a), idx[-1] + int(marge * 1.5 * sr))
    return a[d:f]


def prise_phrase(ph, voix, langue, i=0, series=None, graine=None):
    """Meilleure prise d'une phrase : trois prises par série (un seul appel en lot), au plus `series` séries ; parmi
    les prises sans dérapage, la plus expressive. Renvoie (audio, sr, mots [(début, durée, mot)], score, défauts,
    gravité) ; gravité = hauteur du mot le plus aigu rapportée au registre (2 pour une vrille, 0 sans défaut de hauteur)."""
    import torch, prosodie
    m = _charger(); p = _prompt(voix); reg = registre(voix)
    series = int(os.environ.get("SERIE_SERIES", "2")) if series is None else series
    graine = int(os.environ.get("SERIE_GRAINE", "0")) if graine is None else graine
    meilleur = None
    for serie in range(series):
        torch.manual_seed(4321 + 31 * serie + 7 * i + len(ph) + graine)
        ws, sr = m.generate_voice_clone(text=[ph] * 3, language=[LANGUES[langue]] * 3, voice_clone_prompt=p)
        for w in ws:
            a = _rogner(w.astype(np.float32), sr)
            y = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
            segs, _ = _whisper.transcribe(y, language=langue, word_timestamps=True)
            mw = [x for s in segs for x in (s.words or [])]
            sc = _score(ph, " ".join(x.word for x in mw))
            an, grav = [], 0.0
            try:
                v = prosodie.anomalies(y, 16000, reg, seuil=1.35, duree=0.5)
                if v:
                    grav = 2.0
                ag = prosodie.mots_aigus(y, 16000, [(x.start, x.end, x.word.strip()) for x in mw], reg)
                grav = max([grav] + [r / 100 for _, r in ag])
                an += v + ["mot aigu %s %d %%" % x for x in ag]
                pm = prosodie.mesure(y, 16000)
            except Exception:
                pm = {"relief": 2.5, "elan": 2.0}
            flous = [x.word.strip() for x in mw if x.probability < 0.6 and len(re.sub(r"[^\w]", "", x.word)) > 2
                     and not re.search(r"\d", x.word) and _norm(x.word) not in JARGON]
            if len(flous) >= 2:
                an.append("mots flous (%s)" % ", ".join(flous[:3]))
            if sc < 0.85:
                an.append("score %.2f" % sc)
            # rang : sans défaut d'abord, puis le moins aigu, la justesse, et enfin l'intonation la plus vivante
            rang = (0 if an else 1, -grav, min(sc, 0.9), pm["relief"] + pm["elan"])
            if meilleur is None or rang > meilleur[0]:
                meilleur = (rang, a, sr, [(x.start, x.end - x.start, x.word.strip()) for x in mw], sc, an, grav)
        if not meilleur[5]:
            break
    return meilleur[1:]


def _dire_phrases(texte, voix, langue):
    """Voix « vivante » (11/11/2026, le père : « rends-la plus vivante, avec plus d'intonations ») : la voix clonée
    dérape surtout dans les longs passages (un mot isolé part dans l'aigu, à 135-176 % du registre) ; dite phrase par
    phrase, elle reste juste. Trois prises par phrase en un seul appel (lot : environ 1,4 fois le temps d'une prise),
    une deuxième série si aucune n'est propre ; on garde, parmi les prises sans dérapage, la plus expressive
    (relief + élan de prosodie.py). Les phrases restées fautives se refont ensuite avec retoucher.py.
    Renvoie (audio, sr, mots [(début, durée, mot)], score, défauts)."""
    morceaux, mots, t, defauts, sr = [], [], 0.0, [], 24000
    for i, ph in enumerate(_decouper(texte)):
        a, sr, mw, sc, an, _ = prise_phrase(ph, voix, langue, i)
        if an:
            defauts.append(f"« {ph[:40]} » : {', '.join(an)}")
        mots += [(t + o, d, w) for o, d, w in mw]
        pause = SILENCE_FIN.get(ph[-1:], 0.38)
        morceaux += [a, np.zeros(int(pause * sr), dtype=np.float32)]
        t += (len(a) + int(pause * sr)) / sr
    a = np.concatenate(morceaux[:-1]) if len(morceaux) > 1 else morceaux[0]
    sc = _score(texte, " ".join(w for _, _, w in mots))
    return a, sr, mots, sc, defauts


def dire(texte, voix, chemin, tempo=1.0, langue="fr", phrases=False):
    """Enregistre un passage ; renvoie le score de reconnaissance obtenu."""
    if phrases:
        import soundfile as sf
        a, sr, mots, sc, defauts = _dire_phrases(texte, voix, langue)
        for d in defauts:
            print(f"    dérapage restant {d}", flush=True)
        return _ecrire(texte, chemin, tempo, a, sr, mots, sc)
    import torch
    import soundfile as sf
    m = _charger()
    p = _prompt(voix)
    # Chaque prise est jugée sur deux plans : la justesse (reconnaissance vocale) et l'intonation (prosodie.py :
    # une prise monocorde est refaite, demande du père du 06/11/2026 : « une voix naturelle, des intonations,
    # moins de robotisme »). On garde la prise juste la plus vivante ; au plus quatre prises.
    import prosodie
    reg = registre(voix)
    # Défauts de voix (10/11/2026, le père : « souvent elle vrille, elle prononce mal, elle fait des trucs haut et
    # robotique ») : une prise trop haute, qui décroche, qui bafouille après le dernier mot ou au débit anormal passe
    # après toutes les prises propres, et on tente jusqu'à six prises tant qu'aucune n'est propre. Un passage écarté
    # par controle_voix.py --rejeter repart avec d'autres graines (nombre de rejets déjà faits).
    ref = prosodie.ref_hz(REF[voix][0])
    rejets = os.path.join(os.path.dirname(chemin), "rejets")
    # controle_voix range un passage rejeté sous <clé>.mp3.<n> (et .json, .wav, .vu à côté)
    motif = re.compile(re.escape(os.path.basename(chemin)) + r"\.\d+$")
    decal = len([x for x in os.listdir(rejets) if motif.match(x)]) if os.path.isdir(rejets) else 0
    meilleur = None
    for essai in range(6):
        if essai >= 4 and meilleur is not None and meilleur[0][0]:
            break
        torch.manual_seed(1234 + 17 * (essai + 6 * decal) + len(texte))
        w, sr = m.generate_voice_clone(text=texte, language=LANGUES[langue], voice_clone_prompt=p)
        a = w[0].astype(np.float32)
        y = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
        segs, _ = _whisper.transcribe(y, language=langue, word_timestamps=True, suppress_tokens=SANS_CHIFFRES or [-1])
        mots_w = [x for s in segs for x in (s.words or [])]
        mots = [(x.start, x.end - x.start, x.word.strip()) for x in mots_w]
        sc = _score(texte, " ".join(x[2] for x in mots))
        # mots mal articulés (confiance de la reconnaissance sous 0,6, hors nombres) : voir audit_voix.py
        flous = [x.word.strip() for x in mots_w if x.probability < 0.6 and len(re.sub(r"[^\w]", "", x.word)) > 2
                 and not re.search(r"\d", x.word) and _norm(x.word) not in JARGON]
        if len(flous) < 2:
            flous = []          # un seul mot incertain : souvent la reconnaissance, pas la voix
        try:
            pm = prosodie.mesure(y, 16000)
        except Exception:
            pm = {"relief": 3.0, "elan": 2.0}
        vie = pm["relief"] + pm["elan"]
        try:
            an = prosodie.anomalies(y, 16000, reg, seuil=1.35, duree=0.5)     # voix partie dans l'aigu, vrille, glissements (10/11/2026)
        except Exception:
            an = []
        if flous:
            an = an + ["mots flous (%s)" % ", ".join(flous[:3])]
        try:
            aigus = prosodie.mots_aigus(y, 16000, [(x.start, x.end, x.word.strip()) for x in mots_w], reg)
        except Exception:
            aigus = []
        if aigus:
            an = an + ["mot qui saute dans l'aigu (%s)" % ", ".join("%s %d %%" % m for m in aigus[:3])]
        try:
            df = prosodie.suspect(prosodie.defauts(y, 16000, ref, mots, len(texte)))   # défauts mesurés (10/11/2026)
        except Exception:
            df = []
        if LIAISONS and langue == "fr":
            try:
                import liaisons
                lf = liaisons.fautes(texte, _caler(texte, mots, len(a) / sr), y, 16000, maths=LIAISONS == "maths")
                df += ["liaison %s : %s %s" % (k, m1, m2) for m1, m2, k, _ in lf]
            except Exception as err:
                print("    (contrôle des liaisons impossible :", err, ")", flush=True)
        an = an + df
        # rang : d'abord une prise sans dérapage, puis la justesse (au-dessus de 0,88 toutes les prises se valent),
        # puis l'intonation
        rang = (0 if an else 1, min(sc, 0.88), vie)
        if meilleur is None or rang > meilleur[0]:
            meilleur = (rang, sc, a, sr, mots, pm, an)
        if not an and sc >= 0.9 and not prosodie.plat(pm):
            break
        if essai >= 3 and not meilleur[6] and meilleur[1] >= 0.88:
            break
    _, sc, a, sr, mots, pm, an = meilleur
    if an:
        print(f"    dérapage restant ({', '.join(an)}) : {texte[:60]}", flush=True)
    if prosodie.plat(pm):
        print(f"    intonation plate (relief {pm['relief']}, élan {pm['elan']}) : {texte[:60]}", flush=True)
    return _ecrire(texte, chemin, tempo, a, sr, mots, sc)


def _ecrire(texte, chemin, tempo, a, sr, mots, sc):
    import soundfile as sf
    tmp = chemin + ".wav.part"
    sf.write(tmp, a, sr, format="WAV")
    filtre = ["-af", f"atempo={tempo}"] if abs(tempo - 1) > 1e-3 else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp] + filtre + ["-ac", "1", "-b:a", "96k", chemin + ".part.mp3"], check=True)
    os.remove(tmp)
    # la reconnaissance place souvent le premier mot à 0 s : on le ramène au vrai début de la parole
    idx = np.where(np.abs(a) > 0.004)[0]
    debut = idx[0] / sr if len(idx) else 0.0
    mots = [(max(o, debut) / tempo, d / tempo, w) for o, d, w in mots]
    with open(chemin + ".json", "w", encoding="utf-8") as f:
        json.dump(_caler(texte, mots, len(a) / sr / tempo), f, ensure_ascii=False)
    os.replace(chemin + ".part.mp3", chemin)
    open(chemin + ".vu", "w").close()   # intonation déjà jugée à l'enregistrement
    return sc
