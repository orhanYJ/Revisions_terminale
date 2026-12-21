"""Sort la partie « Bac » du cours de G1 (21/12/2026, Cengiz : « supprime les trucs de type bac dans G1 et H4 :
ça n'a rien à faire dans le cours ») et la range dans l'onglet Réviser, sous-onglet « Sujets corrigés » :
champs examIdeas (idées de méthode) et examSchemas (études de documents) du chapitre. Pose aussi, une fois,
la prise en charge de ces deux champs dans l'onglet. Rejouable.
"""
import json, os, re

PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "dnl", "index.html")
html = open(PAGE, encoding="utf-8").read()

# 1. l'onglet « Sujets corrigés » accepte examIdeas et examSchemas
a = "  const hasExam = data.exam && data.exam.length;"
b = "  const hasExam = (data.exam && data.exam.length) || (data.examIdeas && data.examIdeas.length) || (data.examSchemas && data.examSchemas.length);"
if b not in html:
    assert html.count(a) == 1
    html = html.replace(a, b)
a = '  const exam = () => data.exam && React.createElement(Exam, { key: "e", items: FR && data.fr && data.fr.exam ? data.fr.exam : data.exam, lang: lang });'
b = ('  /* méthode d\'épreuve hors du cours (21/12/2026) : examIdeas (idées de méthode) puis examSchemas (études de documents), puis les sujets rédigés */\n'
     '  const exam = () => React.createElement("div", { key: "e", className: "exam-tab" },\n'
     '    (data.examIdeas || []).map((id, j) => React.createElement(Idea, { key: "ei" + j, idea: id, accent: accent, lang: lang, anchor: data.code + "-exam-" + j })),\n'
     '    (data.examSchemas || []).map((sid, j) => React.createElement(SchemaFor, { key: "es" + j, id: sid, lang: lang })),\n'
     '    data.exam && data.exam.length ? React.createElement(Exam, { items: FR && data.fr && data.fr.exam ? data.fr.exam : data.exam, lang: lang }) : null);')
if b not in html:
    assert html.count(a) == 1
    html = html.replace(a, b)
a = 'hasExam && React.createElement("button", { onClick: () => go("exam") }, FR ? "Sujets corrigés →" : "Model essays →")'
b = 'hasExam && React.createElement("button", { onClick: () => go("exam") }, FR ? "Sujets corrigés →" : (data.exam && data.exam.length ? "Model essays →" : "Exam practice →"))'
if b not in html:
    assert html.count(a) == 1
    html = html.replace(a, b)
a = '.concat(hasExam ? [["exam", FR ? "Sujets corrigés" : "Model essays", "✍️"]] : []);'
b = '.concat(hasExam ? [["exam", FR ? "Sujets corrigés" : (data.exam && data.exam.length ? "Model essays" : "Exam practice"), "✍️"]] : []);'
if b not in html:
    assert html.count(a) == 1
    html = html.replace(a, b)

# 2. G1 : la partie « Bac » quitte le cours
m = re.search(r"(?m)^const G1\s*=\s*", html)
C, fin = json.JSONDecoder().raw_decode(html, m.end())
bac = [s for s in C["sections"] if s["num"] == "Bac"]
if bac:
    i = C["sections"].index(bac[0])
    assert C["sections"][i + 1]["num"] == "✓" and i == len(C["sections"]) - 2
    C["sections"].pop(i)
    C["examIdeas"] = bac[0]["ideas"]
    C["examSchemas"] = bac[0]["schemas"]
    html = html[:m.end()] + json.dumps(C, ensure_ascii=False) + html[fin:]
    # renvois du QCM vers l'idée retirée : supprimés (la question reste, sans lien)
    m = re.search(r"(?m)^const QCM_REFS = (\{.*?\});", html)
    R = json.loads(m.group(1))
    R = {k: v for k, v in R.items() if not v.startswith("G1|%d|" % i)}
    html = html[:m.start(1)] + json.dumps(R, separators=(",", ":")) + html[m.end(1):]
    print("G1 : partie Bac déplacée (%d idée, schémas %s)" % (len(C["examIdeas"]), C["examSchemas"]))
open(PAGE, "w", encoding="utf-8").write(html)
