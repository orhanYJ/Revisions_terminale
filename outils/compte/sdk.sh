#!/bin/sh
# Reconstruit commun/compte/firebase-auth.js : le SDK Firebase Authentication, seulement les fonctions utilisées.
# À lancer depuis la racine du dépôt (npm et le réseau vers le registre npm sont nécessaires).
# Après une reconstruction : python3 outils/compte/build.py (nouvelle empreinte, caches des sites).
set -e
VERSION=13.4.0
TMP=$(mktemp -d)
cp outils/compte/sdk-entree.js "$TMP/entree.js"
( cd "$TMP" && npm init -y >/dev/null && npm i firebase@$VERSION esbuild@0.28.2 --silent \
  && npx esbuild entree.js --bundle --minify --format=iife --global-name=FirebaseAuthLib --legal-comments=none --outfile=auth.js )
{ echo "/* Firebase JS SDK $VERSION — Authentication seulement (initializeApp, initializeAuth, signInWithPopup…). Licence Apache-2.0, (c) Google LLC. Construit par outils/compte/sdk.sh. */"; cat "$TMP/auth.js"; } > commun/compte/firebase-auth.js
rm -rf "$TMP"
echo "commun/compte/firebase-auth.js : $(wc -c < commun/compte/firebase-auth.js) octets"
