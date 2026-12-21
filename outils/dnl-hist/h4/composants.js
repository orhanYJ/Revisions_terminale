/* ---- H4 : études de documents, lectures, points de vigilance, les deux blocs, plan d'essay (outils/dnl-hist/h4) ---- */
const H4WS = ({ lang, id }) => {
  const FR = lang === "fr", w = H4_WS[id], k = FR ? 1 : 0;
  const [open, setOpen] = React.useState(null);
  return React.createElement("div", { className: "schema" },
    H2_CAP(lang, " " + w.title[1], " " + w.title[0]),
    React.createElement("div", { className: "schema-body" },
      React.createElement("div", { style: { display: "grid", gap: 6, marginBottom: 12 } },
        w.docs.map((s, i) => React.createElement("div", { key: i, style: { fontSize: 13, lineHeight: 1.5, background: H2C.parch, borderLeft: "3px solid " + H2C.gold, padding: "5px 10px" } },
          React.createElement("b", { style: { color: H2C.navy, marginRight: 6 } }, FR ? s[3] : s[0]),
          s[1 + k]))),
      w.qs.map((q, i) => React.createElement("div", { key: i, style: { borderTop: "1px solid #e3dccb", padding: "8px 0" } },
        React.createElement("button", { onClick: () => setOpen(o => o === i ? null : i), style: { display: "block", width: "100%", textAlign: "left", background: "none", border: 0, padding: 0, fontSize: 13.5, fontWeight: 600, color: H2C.navy, lineHeight: 1.45, cursor: "pointer" } },
          (i + 1) + ". " + q[FR ? 2 : 0] + "  " + (open === i ? "\u25B2" : "\u25BC")),
        open === i && React.createElement("div", { style: { marginTop: 6, fontSize: 13, lineHeight: 1.55, background: "#fff", border: "1px solid #e3dccb", borderRadius: 4, padding: "7px 10px" } }, q[FR ? 3 : 1]))),
      React.createElement("div", { style: { fontSize: 12, color: H2C.mute, marginTop: 8, lineHeight: 1.5, fontStyle: "italic" } }, w.note[k])));
};

const H4Reads = ({ lang }) => {
  const k = lang === "fr" ? 1 : 0, T = H4_TXT;
  return React.createElement("div", { className: "schema" },
    H2_CAP(lang, " Pour aller plus loin : lectures et film", " Going further: books and a film"),
    React.createElement("div", { className: "schema-body" },
      React.createElement("div", { style: { display: "flex", flexWrap: "wrap", gap: 10 } },
        T.reads.map((g, i) => c3card(g[0][k], [H2C.navy, H2C.wine][i],
          React.createElement("ul", { style: { margin: 0, paddingLeft: 16 } }, g[1].map((x, j) => React.createElement("li", { key: j, style: { marginBottom: 2 } }, x))), "r" + i))),
      c3p(T.readsNote[k])));
};

const H4Check = ({ lang }) => {
  const k = lang === "fr" ? 1 : 0;
  return React.createElement("div", { className: "schema" },
    H2_CAP(lang, " Points de vigilance", " Points to watch"),
    React.createElement("div", { className: "schema-body" },
      React.createElement("ol", { style: { margin: 0, paddingLeft: 18, fontSize: 13, lineHeight: 1.55 } }, H4_TXT.check.map((p, i) => React.createElement("li", { key: i, style: { marginBottom: 6 } }, p[k])))));
};

const H4Blocs = ({ lang }) => {
  const k = lang === "fr" ? 1 : 0, B = H4_TXT.blocs;
  const camp = (t, g, c) => React.createElement("div", { style: { flex: "1 1 220px", border: "2px solid " + c, borderRadius: 6, background: "#fff", overflow: "hidden" } },
    React.createElement("div", { style: { background: c, color: "#F2ECDE", padding: "7px 11px", fontSize: 13.5, fontWeight: 700 } }, t[k]),
    React.createElement("div", { style: { padding: "8px 11px", fontSize: 13, lineHeight: 1.5 } }, g[k]));
  return React.createElement("div", { className: "schema" },
    H2_CAP(lang, " Deux blocs face à face", " Two blocs face to face"),
    React.createElement("div", { className: "schema-body" },
      React.createElement("div", { style: { display: "flex", flexWrap: "wrap", gap: 10, alignItems: "stretch" } },
        camp(B.west, B.wgoal, H2C.navy),
        React.createElement("div", { style: { alignSelf: "center", fontSize: 22, color: H2C.gold, fontWeight: 700, padding: "0 4px" } }, "\u21C4"),
        camp(B.east, B.egoal, H2C.sta)),
      React.createElement("div", { style: { marginTop: 12, fontSize: 13, fontWeight: 700, color: H2C.navy } }, B.methods_t[k]),
      React.createElement("ul", { style: { margin: "6px 0 0", paddingLeft: 18, fontSize: 13, lineHeight: 1.55 } },
        B.methods.map((m, i) => React.createElement("li", { key: i, style: { marginBottom: 4 } }, m[k])))));
};

const H4Essay = ({ lang }) => {
  const k = lang === "fr" ? 1 : 0, E = H4_TXT.essay;
  const coul = [H2C.mute, H2C.navy, H2C.wine, H2C.naz, H2C.mute];
  return React.createElement("div", { className: "schema" },
    H2_CAP(lang, " Essay : " + E.q[1], " Essay: " + E.q[0]),
    React.createElement("div", { className: "schema-body" },
      React.createElement("div", { style: { display: "grid", gap: 8 } },
        E.parts.map((p, i) => React.createElement("div", { key: i, style: { borderLeft: "4px solid " + coul[i], background: i === 0 || i === 4 ? H2C.parch : "#fff", padding: "7px 11px", border: "1px solid #e3dccb", borderLeftWidth: 4, borderLeftColor: coul[i] } },
          React.createElement("div", { style: { fontSize: 13.5, fontWeight: 700, color: coul[i], marginBottom: 3 } }, p[0][k]),
          React.createElement("div", { style: { fontSize: 13, lineHeight: 1.55 } }, p[1][k]))))));
};

/* cartes dessinées par outils/fiches-dnl/h4.py : géométrie commune, textes par langue, légende de H4_TXT.cartes */
const H4_TRAITS = { "line-rideau": "3.5px solid #1E1E1E", "line-zones": "2.5px dashed #1E1E1E", "line-bleu": "3.5px solid #2F5E8E", "line-bleu-t": "3px dashed #2F5E8E",
  "line-rouge": "3.5px solid #8E2F2A", "line-ardoise": "3.5px solid #17233F", "line-or": "3.5px solid #B8924F" };
const H4Carte = ({ lang, id }) => {
  const k = lang === "fr" ? 1 : 0, M = H4_CARTES[id], T = H4_TXT.cartes[id];
  const svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + M.w + " " + M.h + '" width="100%" role="img">' + M.defs + '<rect width="' + M.w + '" height="' + M.h + '" fill="#DCE7EC"/>'
    + M.base + M[lang === "fr" ? "fr" : "en"] + '<rect width="' + M.w + '" height="' + M.h + '" fill="none" stroke="#B9AB89" stroke-width="1.5"/></svg>';
  const sw = c => H4_TRAITS[c]
    ? React.createElement("i", { style: { display: "inline-block", width: 22, height: 0, borderTop: H4_TRAITS[c], marginTop: 7, flexShrink: 0 } })
    : React.createElement("i", { style: { display: "inline-block", width: 16, height: 12, background: c, border: "1px solid #b9ab89", borderRadius: 2, marginTop: 2, flexShrink: 0 } });
  return React.createElement("div", { className: "schema" },
    H2_CAP(lang, " " + T.titre[1], " " + T.titre[0]),
    React.createElement("div", { className: "schema-body" },
      React.createElement("div", { style: { overflowX: "auto", margin: "0 -4px" } },
        React.createElement("div", { style: { minWidth: M.w > M.h ? 620 : 420 }, dangerouslySetInnerHTML: { __html: svg } })),
      React.createElement("ul", { style: { listStyle: "none", margin: "10px 0 0", padding: 0, display: "grid", gridTemplateColumns: "repeat(auto-fill,minmax(230px,1fr))", gap: "4px 14px", fontSize: 12.5, lineHeight: 1.4 } },
        T.cles.map((c, i) => React.createElement("li", { key: i, style: { display: "flex", gap: 7, alignItems: "flex-start" } }, sw(c[0]), React.createElement("span", null, c[1 + k])))),
      React.createElement("ol", { style: { margin: "10px 0 0", paddingLeft: 20, fontSize: 12.5, lineHeight: 1.5 } },
        T.reperes.map((r, i) => React.createElement("li", { key: i, style: { marginBottom: 2 } }, r[k]))),
      React.createElement("p", { style: { margin: "8px 0 0", fontSize: 12, color: H2C.mute, fontStyle: "italic" } }, T.note[k])));
};

const H4Morts = ({ lang }) => {
  const k = lang === "fr" ? 1 : 0, M = H4_TXT.morts, e = React.createElement;
  const max = 25, W = 340, X0 = 92, rang = 26;
  const n = v => (lang === "fr" ? String(v).replace(".", ",") : String(v));
  const tot = p => Math.round((p[1] + p[2]) * 10) / 10;
  return e("div", { className: "schema" },
    H2_CAP(lang, " " + M.titre[1], " " + M.titre[0]),
    e("div", { className: "schema-body" },
      e("svg", { viewBox: "0 0 " + (X0 + W + 50) + " " + (M.pays.length * rang + 34), width: "100%", style: { maxWidth: 560, display: "block", fontFamily: "Inter, sans-serif" }, role: "img" },
        [0, 5, 10, 15, 20, 25].map(v => e("g", { key: "g" + v },
          e("line", { x1: X0 + v / max * W, x2: X0 + v / max * W, y1: 4, y2: M.pays.length * rang + 6, stroke: "#e3dccb", strokeWidth: 1 }),
          e("text", { x: X0 + v / max * W, y: M.pays.length * rang + 20, fontSize: 10.5, fill: H2C.mute, textAnchor: "middle" }, v))),
        M.pays.map((p, i) => e("g", { key: i },
          e("text", { x: X0 - 8, y: i * rang + 21, fontSize: 12, fill: H2C.navy, textAnchor: "end", fontWeight: 600 }, p[0][k]),
          e("rect", { x: X0, y: i * rang + 9, width: Math.max(p[1] / max * W, 1), height: 16, fill: H2C.navy }),
          e("rect", { x: X0 + p[1] / max * W, y: i * rang + 9, width: p[2] / max * W, height: 16, fill: H2C.wine }),
          e("text", { x: X0 + (p[1] + p[2]) / max * W + 5, y: i * rang + 21, fontSize: 11, fill: H2C.navy }, n(tot(p)))))),
      e("div", { style: { display: "flex", gap: 16, fontSize: 12.5, marginTop: 6, alignItems: "center", flexWrap: "wrap" } },
        e("span", null, e("i", { style: { display: "inline-block", width: 12, height: 12, background: H2C.navy, marginRight: 5, verticalAlign: -1 } }), M.mil[k]),
        e("span", null, e("i", { style: { display: "inline-block", width: 12, height: 12, background: H2C.wine, marginRight: 5, verticalAlign: -1 } }), M.civ[k]),
        e("span", { style: { color: H2C.mute } }, M.unite[k])),
      c3p(M.note[k])));
};

const H4Conf = ({ lang }) => {
  const k = lang === "fr" ? 1 : 0, C = H4_TXT.conf, e = React.createElement, coul = [H2C.navy, H2C.gold, H2C.wine];
  return e("div", { className: "schema" },
    H2_CAP(lang, " " + C.titre[1], " " + C.titre[0]),
    e("div", { className: "schema-body" },
      e("div", { style: { display: "flex", flexWrap: "wrap", gap: 10 } },
        C.conf.map((c, i) => c3card(c[0][k] + " · " + c[1][k], coul[i],
          e("div", null, C.lignes.map((l, j) => e("div", { key: j, style: { marginBottom: 6 } },
            e("div", { style: { fontSize: 11, fontWeight: 700, letterSpacing: ".06em", textTransform: "uppercase", color: j === 2 ? H2C.wine : H2C.mute } }, l[k]),
            e("div", null, c[2 + j][k])))), "c" + i)))));
};

const H4Miroir = ({ lang }) => {
  const k = lang === "fr" ? 1 : 0, M = H4_TXT.miroir, e = React.createElement;
  const cell = (t, c) => e("div", { style: { flex: "1 1 0", minWidth: 0, background: "#fff", border: "1px solid #e3dccb", borderLeft: "4px solid " + c, borderRadius: 4, padding: "6px 9px", fontSize: 12.5, lineHeight: 1.45 } }, t);
  return e("div", { className: "schema" },
    H2_CAP(lang, " " + M.titre[1], " " + M.titre[0]),
    e("div", { className: "schema-body" },
      e("div", { style: { display: "flex", gap: 8, fontSize: 12, fontWeight: 700, marginBottom: 6 } },
        e("div", { style: { flex: "1 1 0", color: H2C.navy } }, M.ouest[k]), e("div", { style: { width: 26 } }), e("div", { style: { flex: "1 1 0", color: H2C.wine } }, M.est[k])),
      M.lignes.map((l, i) => e("div", { key: i, style: { display: "flex", gap: 8, alignItems: "center", marginBottom: 7 } },
        cell(l[1][k], H2C.navy),
        e("div", { style: { width: 26, textAlign: "center", fontSize: 20, color: H2C.gold, fontWeight: 700 } }, l[0] > 0 ? "\u2192" : "\u2190"),
        cell(l[2][k], H2C.wine)))));
};

