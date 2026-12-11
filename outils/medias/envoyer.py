#!/usr/bin/env python3
"""Envoie les MP3 des vidéos (<site>/serie/voix/*.mp3) dans le stockage Cloudflare R2 « revisions-medias »,
servi à https://medias.revisions-terminale.com/<site>/serie/voix/… (11/12/2026).

Pourquoi : le site publié dépassait 2 Go et GitHub Pages n'arrivait plus à le déployer. Les MP3 restent dans
le dépôt (generer.py, remixer.py, video.js s'en servent), mais _config.yml les exclut de GitHub Pages ;
le lecteur des vidéos (<site>/serie/moteur.js, fonction medias) les lit sur R2 quand la page est servie
par revisions-terminale.com, et en local sinon.

Usage, après la publication d'une vidéo ou d'une voix refaite :
    CF_R2_JETON=… python3 outils/medias/envoyer.py            envoie ce qui manque ou a changé de taille
    CF_R2_JETON=… python3 outils/medias/envoyer.py --verifier  compte seulement, n'envoie rien
La clé (jeton Cloudflare « Object Read & Write » sur le bucket) n'est jamais écrite dans un fichier.
Un nouveau site avec des vidéos : ajouter son dossier voix à _config.yml."""
import concurrent.futures as cf, glob, json, os, subprocess, sys, urllib.parse

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BUCKET = "revisions-medias"
API = "https://api.cloudflare.com/client/v4"


def jeton():
    t = os.environ.get("CF_R2_JETON")
    if not t: sys.exit("Donner la clé dans la variable CF_R2_JETON.")
    return t


def appel(url, *opts):
    r = subprocess.run(["curl", "-s", "-H", "Authorization: Bearer " + jeton(), *opts, url], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {"success": False, "errors": [r.stdout[:200]]}


def compte():
    d = appel(API + "/accounts")
    if not d.get("success") or not d.get("result"): sys.exit("Clé refusée : %s" % d.get("errors"))
    return d["result"][0]["id"]


def distants(a):
    vus, curseur = {}, None
    while True:
        u = "%s/accounts/%s/r2/buckets/%s/objects?per_page=1000" % (API, a, BUCKET)
        if curseur: u += "&cursor=" + urllib.parse.quote(curseur)
        d = appel(u)
        if not d.get("success"): sys.exit("Liste impossible : %s" % d.get("errors"))
        for o in d["result"]: vus[o["key"]] = int(o["size"])
        curseur = (d.get("result_info") or {}).get("cursor")
        if not (d.get("result_info") or {}).get("is_truncated"): return vus


def main():
    a = compte()
    locaux = {os.path.relpath(f, RACINE): os.path.getsize(f) for f in glob.glob(os.path.join(RACINE, "*", "serie", "voix", "*.mp3"))}
    loin = distants(a)
    manque = sorted(k for k, s in locaux.items() if loin.get(k) != s)
    print("%d fichiers locaux, %d dans R2, %d à envoyer" % (len(locaux), len(loin), len(manque)))
    if "--verifier" in sys.argv or not manque: return
    def envoyer(k):
        for _ in range(4):
            d = appel("%s/accounts/%s/r2/buckets/%s/objects/%s" % (API, a, BUCKET, k),
                      "-X", "PUT", "-H", "Content-Type: audio/mpeg", "--data-binary", "@" + os.path.join(RACINE, k))
            if d.get("success"): return None
        return k
    with cf.ThreadPoolExecutor(6) as ex:
        echecs = [k for k in ex.map(envoyer, manque) if k]
    print("envoyés : %d, échecs : %d %s" % (len(manque) - len(echecs), len(echecs), echecs[:5]))
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
