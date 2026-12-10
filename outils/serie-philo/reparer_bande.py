"""Remplace, dans la piste voix publiée d'un épisode, les phrases réduites à 16 kHz (passages repris par une ancienne
version de recuperer.py : voix « de radio ») par les mêmes phrases prises dans une version antérieure de la piste,
en pleine bande. Le minutage ne change pas. Ensuite, refaire la piste avec musique : remixer.py.

Depuis la racine du dépôt :
    python3 outils/serie-philo/reparer_bande.py <site> <code> <commit de la version antérieure> [--ecrire]
puis, dans le dossier des scripts :  REMIX_DEBIT=96k python3 ../serie-philo/remixer.py <module>

Une phrase est jugée réduite quand l'énergie entre 8,3 et 11,5 kHz est sous -50 dB du total (voix pleine : -23 à
-46 dB ; voix réduite : -55 à -92 dB). Écrit pour la série G1 de la DNL le 08/12/2026.
"""
import json, re, subprocess, sys, unicodedata, difflib, hashlib, os, tempfile, wave
import numpy as np

SR = 24000
SEUIL = -50.0


def lire_data(txt):
    return json.loads(txt[txt.index("{"):txt.rstrip().rstrip(";").rindex("}") + 1])


def decode(chemin_ou_octets):
    if isinstance(chemin_ou_octets, bytes):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", "-", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                           input=chemin_ou_octets, capture_output=True, check=True)
    else:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", chemin_ou_octets, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                           capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)


def haut(s):
    """énergie 8,3-11,5 kHz rapportée au total, en dB"""
    if len(s) < 256:
        return 0.0
    F = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2
    f = np.fft.rfftfreq(len(s), 1 / SR)
    return 10 * np.log10(F[(f > 8300) & (f < 11500)].sum() / (F.sum() + 1e-20) + 1e-20)


def passe_bas(s, fc=7500):
    F = np.fft.rfft(s)
    F[np.fft.rfftfreq(len(s), 1 / SR) > fc] = 0
    return np.fft.irfft(F, len(s))


def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    return re.sub(r"[^a-z0-9]", "", t)


def main():
    site, code, commit = sys.argv[1], sys.argv[2], sys.argv[3]
    ecrire = "--ecrire" in sys.argv
    D = f"{site}/serie/"
    fjs = D + f"{code}.data.js"
    js = open(fjs, encoding="utf-8").read()
    ep = lire_data(js)
    old = lire_data(subprocess.run(["git", "show", f"{commit}:{fjs}"], capture_output=True, text=True, check=True).stdout)
    cur = decode(D + ep["audio"]["voix"])
    anc = decode(subprocess.run(["git", "show", f"{commit}:{D}{old['audio']['voix']}"], capture_output=True, check=True).stdout)
    anc_bas = passe_bas(anc)
    sous, osous = ep["sous"], old["sous"]
    otxt = [norm(x[2]) for x in osous]
    sortie = cur.copy()
    faits, rates, j0 = 0, [], 0
    deg = [haut(cur[int(a * SR):int(b * SR)]) < SEUIL for a, b, _ in sous]
    for i, (a, b, t) in enumerate(sous):
        if not deg[i]:
            continue
        n = norm(t)
        # phrase correspondante dans l'ancienne piste (même texte, en avançant)
        best, bj = 0, None
        for j in range(len(osous)):
            r = 1.0 if otxt[j] == n else difflib.SequenceMatcher(None, n, otxt[j], autojunk=False).ratio()
            r -= 0.0001 * abs(j - j0)
            if r > best:
                best, bj = r, j
        if best < 0.9:
            rates.append((a, t, "texte introuvable %.2f" % best))
            continue
        j0 = bj
        oa = osous[bj][0]
        # décalage exact par corrélation (bande commune < 7,5 kHz)
        seg = passe_bas(cur[int(a * SR):int(b * SR)])
        lo = max(0, int((oa - 1.5) * SR)); hi = min(len(anc), int((oa + 1.5 + b - a) * SR))
        ref = anc_bas[lo:hi]
        c = np.correlate(ref, seg, "valid") if len(ref) > len(seg) else np.array([0.0])
        k = int(np.argmax(c))
        e = ref[k:k + len(seg)]
        q = float(np.dot(e, seg) / (np.linalg.norm(e) * np.linalg.norm(seg) + 1e-12))
        if q < 0.9:
            rates.append((a, t, "corrélation %.2f" % q))
            continue
        dec = (lo + k) - int(a * SR)  # indice ancien = indice courant + dec
        # bornes : marge dans les silences, sans mordre sur les phrases voisines
        av = sous[i - 1][1] if i > 0 else 0
        ap = sous[i + 1][0] if i + 1 < len(sous) else len(cur) / SR
        ga = max(a - 0.12, (av + a) / 2) if i == 0 or not deg[i - 1] else (av + a) / 2
        gb = min(b + 0.12, (b + ap) / 2) if i + 1 == len(sous) or not deg[i + 1] else (b + ap) / 2
        i0, i1 = int(ga * SR), int(gb * SR)
        nouveau = anc[i0 + dec:i1 + dec]
        if len(nouveau) != i1 - i0:
            rates.append((a, t, "hors piste"))
            continue
        # gain : même niveau que la phrase publiée
        g = np.linalg.norm(seg) / (np.linalg.norm(passe_bas(anc[int(a * SR) + dec:int(b * SR) + dec])) + 1e-12)
        nouveau = nouveau * g
        f = min(int(0.015 * SR), (i1 - i0) // 4)
        w = np.ones(i1 - i0); w[:f] = np.linspace(0, 1, f); w[-f:] = np.linspace(1, 0, f)
        sortie[i0:i1] = sortie[i0:i1] * (1 - w) + nouveau * w
        faits += 1
    print(f"{code} : {sum(deg)} phrases réduites sur {len(sous)}, {faits} remplacées, {len(rates)} non remplacées")
    for a, t, why in rates:
        print(f"   ✗ {int(a // 60)}:{a % 60:05.2f} {why} : {t[:60]}")
    reste = [(a, t) for (a, b, t) in sous if haut(sortie[int(a * SR):int(b * SR)]) < SEUIL]
    print(f"   après : {len(reste)} phrases encore sous {SEUIL} dB")
    for a, t in reste:
        print(f"     {int(a // 60)}:{a % 60:05.2f} {t[:60]}")
    if not ecrire:
        return
    h = hashlib.sha1(sortie.astype(np.float32).tobytes()[::97]).hexdigest()[:8]
    nomf = f"voix/{code}-v-{h}.mp3"
    wav = os.path.join(tempfile.mkdtemp(), "voix.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(sortie, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ar", str(SR), "-codec:a", "libmp3lame", "-b:a", "64k",
                    D + nomf], check=True)
    os.remove(wav)
    ancien = D + ep["audio"]["voix"]
    if os.path.abspath(ancien) != os.path.abspath(D + nomf):
        subprocess.run(["git", "rm", "-q", ancien], check=True)
    assert js.count('"voix":"%s"' % ep["audio"]["voix"]) == 1
    js = js.replace('"voix":"%s"' % ep["audio"]["voix"], '"voix":"%s"' % nomf)
    open(fjs, "w", encoding="utf-8").write(js)
    print("   écrit", nomf)


if __name__ == "__main__":
    main()
