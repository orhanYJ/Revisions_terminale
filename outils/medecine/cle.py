#!/usr/bin/env python3
"""Clés du chiffrement de « Pouls » (medecine/), accès réservé par mot de passe.

Principe (aucun secret en clair dans le dépôt) :
- cle/publique.json : clé publique RSA-OAEP. build.py s'en sert à chaque construction pour chiffrer
  une clé AES neuve, qui chiffre le code et le contenu de l'appli. Pas besoin du mot de passe pour construire.
- cle/privee.json : la clé privée RSA, chiffrée en AES-GCM par une clé tirée du mot de passe (PBKDF2-SHA256).
  Sans le mot de passe, elle ne sert à rien. La page la déchiffre dans le navigateur.

Le mot de passe n'est écrit nulle part : il est demandé au clavier (ou lu dans la variable POULS_MDP).
Il est normalisé (espaces de bord retirés, minuscules, NFC), comme dans la page.

  python3 outils/medecine/cle.py creer      nouvelle paire de clés (tous les appareils devront redonner le mot de passe)
  python3 outils/medecine/cle.py changer    nouveau mot de passe, mêmes clés (les appareils déjà ouverts restent ouverts)
  python3 outils/medecine/cle.py verifier   contrôle un mot de passe
Après « creer », relancer build.py."""
import base64, getpass, json, os, sys, unicodedata
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ICI, "cle")
PUB, PRIV = os.path.join(D, "publique.json"), os.path.join(D, "privee.json")
ITER = 600000

b64 = lambda b: base64.b64encode(b).decode()
unb64 = base64.b64decode

def norm(m):
    return unicodedata.normalize("NFC", m.strip().lower())

def mdp(question, deux_fois=False):
    m = os.environ.get("POULS_MDP")
    if m is None:
        m = getpass.getpass(question)
        if deux_fois and getpass.getpass("Encore une fois : ") != m: sys.exit("Les deux saisies diffèrent.")
    m = norm(m)
    if len(m) < 4: sys.exit("Mot de passe trop court (4 caractères au moins).")
    if len(m) < 12: print("Attention : un mot de passe court se devine vite à partir de acces.json.")
    return m

def cle_mdp(m, sel, it):
    return PBKDF2HMAC(hashes.SHA256(), 32, sel, it).derive(m.encode("utf-8"))

def emballer(pkcs8, m):
    sel, iv = os.urandom(16), os.urandom(12)
    return {"sel": b64(sel), "iter": ITER, "iv": b64(iv), "chiffre": b64(AESGCM(cle_mdp(m, sel, ITER)).encrypt(iv, pkcs8, None))}

def deballer(m):
    p = json.load(open(PRIV))
    try:
        return AESGCM(cle_mdp(m, unb64(p["sel"]), p["iter"])).decrypt(unb64(p["iv"]), unb64(p["chiffre"]), None)
    except Exception:
        sys.exit("Mot de passe incorrect.")

def main():
    action = sys.argv[1] if len(sys.argv) > 1 else ""
    os.makedirs(D, exist_ok=True)
    if action == "creer":
        m = mdp("Mot de passe de Pouls : ", True)
        k = rsa.generate_private_key(public_exponent=65537, key_size=3072)
        pkcs8 = k.private_bytes(serialization.Encoding.DER, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
        spki = k.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
        json.dump({"spki": b64(spki)}, open(PUB, "w"))
        json.dump(emballer(pkcs8, m), open(PRIV, "w"))
        print("Clés créées dans", D, "; relancer build.py.")
    elif action == "changer":
        pkcs8 = deballer(mdp("Mot de passe actuel : "))
        if "POULS_MDP_NOUVEAU" in os.environ: os.environ["POULS_MDP"] = os.environ["POULS_MDP_NOUVEAU"]
        else: os.environ.pop("POULS_MDP", None)
        json.dump(emballer(pkcs8, mdp("Nouveau mot de passe : ", True)), open(PRIV, "w"))
        print("Mot de passe changé ; relancer build.py.")
    elif action == "verifier":
        deballer(mdp("Mot de passe : "))
        print("Mot de passe juste.")
    else:
        sys.exit(__doc__)

if __name__ == "__main__":
    main()
