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
