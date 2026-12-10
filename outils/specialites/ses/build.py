"""Assemble ses/index.html à partir des sources de src/ (CSS, données, application)."""
import json, os, re, subprocess, sys, tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "src")
SORTIE = os.path.join(ICI, "..", "..", "..", "ses", "index.html")
DONNEES = ["data-commun.js", "data-pages.js", "data-e1.js", "data-e2.js", "data-s1.js", "data-s2.js"]

# Chapitres « En travaux » (identifiants de PROG : e1…e5, s1…s5, r1, r2). Leur contenu reste dans src/ mais n'est pas
# publié : ni cours, quiz, cartes, animations, graphiques, chaînes, auteurs, vidéo, ni objectifs ; leur entrée du
# sommaire et de l'accueil reste à sa place avec l'étiquette « En travaux », sans lien. Vider la liste pour tout publier.
EN_TRAVAUX = ["e4", "e5", "s4", "s5", "r1", "r2"]


def lire(nom):
    with open(os.path.join(SRC, nom), encoding="utf-8") as f:
        return f.read()


def verifier(js, nom):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(js)
    r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
    os.unlink(f.name)
    if r.returncode:
        print("ERREUR", nom, r.stderr[:600])
        sys.exit(1)


# ---------- chapitres en travaux ----------
# Une instruction de premier niveau commence en colonne 0 (pas par une fermeture } ] ) ni une ligne vide).
DEBUT = re.compile(r"^(?![\s}\])])", re.M)
CLE = re.compile(r'^(?:ANIMS|CHAINES|GRAPHES)\["([a-z]\d)-|^CH\.([a-z]\d)\b|^var (\w+)', re.M)


def instructions(js):
    """Découpe un fichier de données en instructions de premier niveau : [(début, fin)]."""
    pos = [m.start() for m in DEBUT.finditer(js)] + [len(js)]
    return [(pos[i], pos[i + 1]) for i in range(len(pos) - 1)]


def sans_travaux(nom, js):
    """Retire d'un fichier mêlant plusieurs chapitres les animations, graphiques et chaînes des chapitres en travaux."""
    out, retires = [], []
    for a, b in instructions(js):
        m = CLE.match(js, a)
        ch = m and (m.group(1) or m.group(2))
        if ch in EN_TRAVAUX:
            retires.append(js[a:js.index("=", a)].strip())
        else:
            out.append(js[a:b])
    if retires:
        print("  en travaux, retiré de", nom, ":", ", ".join(retires))
    return "".join(out)


NODE_COMMUN = r"""
const vm = require('vm'), fs = require('fs');
const T = JSON.parse(process.argv[2]), ctx = {};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[1], 'utf8') + '\n;this.__ = {PROG, AUTEURS, VIDEOS};', ctx);
const d = ctx.__, vus = [];
d.PROG.forEach(c => { c.qs = c.qs.map(q => {
  if (!T.includes(q.id)) return q;
  vus.push(q.id);
  return { id: q.id, code: q.code, court: q.court, statut: 'travaux', ecrit: q.ecrit, titre: q.titre, objectifs: [], notions: [] };
}); });
d.AUTEURS = d.AUTEURS.filter(a => !T.includes(a.ch)).map(a => {
  if (a.aussi) { a.aussi = a.aussi.filter(c => !T.includes(c)); if (!a.aussi.length) delete a.aussi; }
  return a;
});
T.forEach(id => { delete d.VIDEOS[id]; });
d.vus = vus;
process.stdout.write(JSON.stringify(d));
"""


def commun_sans_travaux(js):
    """data-commun.js : les questions en travaux ne gardent dans PROG que leur code, leur titre et leur statut."""
    r = subprocess.run(["node", "-e", NODE_COMMUN, os.path.join(SRC, "data-commun.js"), json.dumps(EN_TRAVAUX)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit("ERREUR data-commun.js\n" + r.stderr[-600:])
    d = json.loads(r.stdout)
    inconnus = sorted(set(EN_TRAVAUX) - set(d["vus"]))
    assert not inconnus, "EN_TRAVAUX : identifiants inconnus de PROG : %s" % inconnus
    out, faits = [], set()
    for a, b in instructions(js):
        m = CLE.match(js, a)
        v = m and m.group(3)
        if v in ("PROG", "AUTEURS", "VIDEOS"):
            out.append("var %s = %s;\n\n" % (v, json.dumps(d[v], ensure_ascii=False, indent=1)))
            faits.add(v)
        else:
            out.append(js[a:b])
    assert faits == {"PROG", "AUTEURS", "VIDEOS"}, faits
    return "".join(out)


def donnee(nom):
    js = lire(nom)
    if not EN_TRAVAUX:
        return js
    if nom == "data-commun.js":
        return commun_sans_travaux(js)
    return sans_travaux(nom, js)


SANS = sys.argv[sys.argv.index("--sans") + 1].split(",") if "--sans" in sys.argv else []
TRAVAUX = ["data-%s.js" % i for i in EN_TRAVAUX]
AUTRES = sorted(f for f in os.listdir(SRC) if f.startswith("data-") and f.endswith(".js") and f not in DONNEES and f not in SANS)
donnees = "\n".join((lire if n == "anim-moteur.js" else donnee)(n) for n in ["anim-moteur.js"] + DONNEES + AUTRES
                    if os.path.exists(os.path.join(SRC, n)) and n not in TRAVAUX)
app = lire("app.js")
verifier(donnees, "données")
verifier(donnees + "\n" + app, "application")
for a in ("</script", "<!--"):
    assert a not in donnees and a not in app, a
html = lire("shell.html").replace("/*STYLE*/", lire("style.css")).replace("/*DATA*/", donnees).replace("/*APP*/", app)
with open(SORTIE, "w", encoding="utf-8") as f:
    f.write(html)
print("ses/index.html :", round(len(html.encode("utf-8")) / 1024), "Ko" + (" ; en travaux : " + ", ".join(EN_TRAVAUX) if EN_TRAVAUX else ""))

# « Par cœur » et le compte : blocs posés dans la page par leurs propres outils (voir ../reposer.py)
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import reposer  # noqa: E402
reposer.reposer("ses")
