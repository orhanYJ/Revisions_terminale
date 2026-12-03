/* Vidéo du chapitre 3 de NSI (« Listes, piles, files ») : illustrations propres au chapitre, dans l'identité
   « flux de données » du moteur (nsi/serie/moteur.js). Chargé par nsi/serie/nsi-ch3.html après moteur.js (generer.py
   l'ajoute s'il existe). Chaque illustration : SERIE_ILLU.nom = function (svg, v) { … return function (t, st) { … }; } ;
   rendu fonction pure du temps (t : temps de la vidéo, st.tl : temps depuis l'apparition). Étapes calées sur la voix
   par les repères {id.k}.
   - chaine : une liste chaînée, maillons (valeur | suivant) reliés par leurs références, et les variables qui les désignent ;
   - boites : piles (verticales), files et tableaux (horizontaux), cases simples ; les éléments entrent, sortent et
     passent d'une structure à l'autre ;
   - grille : un tableau à double entrée (coûts, choix d'une structure), lignes révélées une à une. */
(function () {
  "use strict";
  var O, C, sv, P, E, EIO, op, et, lbl, cl;
  function prep() {
    if (O) return;
    O = window.SERIE_OUTILS; C = O.C; sv = O.sv; P = O.P; E = O.E; EIO = O.EIO; op = O.op; et = O.et; lbl = O.lbl; cl = O.cl;
  }
  window.SERIE_ILLU = window.SERIE_ILLU || {};
  var SERIE_ILLU = window.SERIE_ILLU;
  var MONO = "'JetBrains Mono',monospace", SANS = "'Space Grotesk',sans-serif";
  var DX = 14, DY = -10;   // profondeur des blocs (3D légère)
  function mix(a, b, u) { return a + (b - a) * u; }

  function texte(g, x, y, txt, o) {
    o = o || {};
    var e = sv("text", { x: x, y: y, fill: o.c || C.iv, "font-size": o.fs || 20, "font-family": o.ff || MONO, "font-weight": o.fw || 400,
      "text-anchor": o.ancre || "start", "letter-spacing": o.ls || 0 }, g, txt);
    e.style.whiteSpace = "pre";
    return e;
  }
  function couleurValeur(s) {
    s = String(s);
    if (s === "None" || s === "True" || s === "False") return C.violet;
    if (/^-?\d/.test(s)) return C.ambre;
    if (/^["']/.test(s)) return C.vert;
    return C.iv;
  }
  // bloc en 3D légère : face avant (verre sombre), dessus et côté
  function bloc(g, coul) {
    var b = { g: sv("g", {}, g) };
    b.dessus = sv("path", { fill: "rgba(40,56,120,.85)", "stroke-width": 1.2 }, b.g);
    b.cote = sv("path", { fill: "rgba(14,20,52,.92)", "stroke-width": 1.2 }, b.g);
    b.avant = sv("rect", { fill: "rgba(18,28,74,.94)", "stroke-width": 1.4, rx: 3 }, b.g);
    b.pose = function (x, y, w, h, lumi) {
      b.dessus.setAttribute("d", "M" + x + " " + y + " l" + DX + " " + DY + " h" + w + " l" + (-DX) + " " + (-DY) + " Z");
      b.cote.setAttribute("d", "M" + (x + w) + " " + y + " l" + DX + " " + DY + " v" + h + " l" + (-DX) + " " + (-DY) + " Z");
      b.avant.setAttribute("x", x); b.avant.setAttribute("y", y); b.avant.setAttribute("width", w); b.avant.setAttribute("height", h);
      b.avant.style.filter = lumi > 0 ? "drop-shadow(0 0 " + (4 + 14 * lumi).toFixed(1) + "px " + b.coul + ")" : "";
    };
    b.couleur = function (c) {
      if (b.coul === c) return;
      b.coul = c; [b.dessus, b.cote, b.avant].forEach(function (e) { e.setAttribute("stroke", c); });
    };
    b.couleur(coul);
    return b;
  }
  // flèche (référence) : courbe de Bézier qui part et arrive à plat (vers la droite), ou verticale (vert=true : vers le bas)
  function fleche(g, coul, vert) {
    var f = { p: sv("path", { fill: "none", stroke: coul, "stroke-width": 2.4, "stroke-linecap": "round" }, g),
      tete: sv("path", { fill: coul }, g), parts: [] };
    f.p.style.filter = "drop-shadow(0 0 5px " + coul + ")";
    for (var i = 0; i < 2; i++) { var c0 = sv("circle", { r: 3, fill: "#E8F8FF" }, g); c0.style.visibility = "hidden"; f.parts.push(c0); }
    f.p.style.visibility = "hidden"; op(f.tete, 0);
    f.cache = function () { f.p.style.visibility = "hidden"; op(f.tete, 0); f.parts.forEach(function (c) { c.style.visibility = "hidden"; }); };
    f.pose = function (x1, y1, x2, y2, u, a, t) {
      if (a <= 0 || u <= 0) { f.cache(); return; }
      var d;
      if (vert) {
        var my = Math.max(20, Math.abs(y2 - y1) * .5);
        d = "M" + x1.toFixed(1) + " " + y1.toFixed(1) + " C" + x1.toFixed(1) + " " + (y1 + my).toFixed(1) + " " + x2.toFixed(1) + " " + (y2 - my).toFixed(1) + " " + x2.toFixed(1) + " " + y2.toFixed(1);
      } else {
        var mx = Math.max(30, Math.abs(x2 - x1) * .45);
        d = "M" + x1.toFixed(1) + " " + y1.toFixed(1) + " C" + (x1 + mx).toFixed(1) + " " + y1.toFixed(1) + " " + (x2 - mx).toFixed(1) + " " + y2.toFixed(1) + " " + x2.toFixed(1) + " " + y2.toFixed(1);
      }
      if (f.d !== d) { f.p.setAttribute("d", d); f.d = d; f.L = f.p.getTotalLength() || 1; f.p.style.strokeDasharray = f.L + " " + (f.L + 2); }
      f.p.style.strokeDashoffset = f.L * (1 - cl(u, 0, 1));
      op(f.p, a); op(f.tete, a * (u >= .98 ? 1 : 0)); f.p.style.visibility = "";
      f.tete.setAttribute("d", vert ? "M" + x2 + " " + y2 + " l-7 -13 l7 3 l7 -3 Z" : "M" + x2 + " " + y2 + " l-13 -7 l3 7 l-3 7 Z");
      f.parts.forEach(function (c, i) {
        if (u < 1) { c.style.visibility = "hidden"; return; }
        var q = ((t * .55 + i / 2) % 1), pt = f.p.getPointAtLength(q * f.L);
        c.style.visibility = ""; c.setAttribute("cx", pt.x.toFixed(1)); c.setAttribute("cy", pt.y.toFixed(1));
        op(c, a * .85 * Math.sin(Math.PI * q));
      });
    };
    return f;
  }
  // instants des états : l'état 0 à l'apparition, l'état k au repère {id.k}
  function instants(v, n) {
    var T = [];
    for (var k = 0; k < n; k++) T.push(k ? et(v, String(k), 1e9) : v.t0);
    return T;
  }
  function etatCourant(T, t) { var i = 0; T.forEach(function (x, k) { if (t >= x) i = k; }); return i; }
  function legende(s, x, y) {
    var a = lbl(s, x, y, "", "bulle note"), b = lbl(s, x, y, "", "bulle note");
    return function (na, nb, u, uo) {
      a.innerHTML = O.esc(nb || ""); b.innerHTML = O.esc(na || "");
      op(a, nb ? (na === nb ? 1 : u) : 0); op(b, na && na !== nb ? 1 - uo : 0);
    };
  }

  /* chaine : une liste chaînée.
     v.etats = [état 0, état 1, …] ; chaque état ne donne que ce qui change :
       n : { id: { v: valeur, s: id du suivant ou "None", p: [colonne, rangée], o: true (maillon perdu, grisé) } ou "-" } ;
       r : { nom: id du maillon désigné, "None", ou "-" (la variable disparaît) } — les variables (tete, m, queue…) sont
           dessinées au-dessus du maillon qu'elles désignent ;
       hl : id du maillon mis en valeur ; note : légende de l'étape.
     Mise en page : x0, y0 (coin du maillon en colonne 0, rangée 0), pas (écart entre colonnes, 230), rh (écart entre
     rangées, 170), nw (largeur d'un maillon, 150), titre (au-dessus). */
  SERIE_ILLU.chaine = function (s, v) {
    prep();
    var NW = v.nw || 150, NH = 62, VWc = Math.round(NW * .58), PAS = v.pas || 230, RH = v.rh || 170, X0 = v.x0 || 40, Y0 = v.y0 || 150;
    var S = [], cur = { n: {}, r: {} };
    (v.etats || [{}]).forEach(function (e) {
      var n = { n: {}, r: Object.assign({}, cur.r), note: e.note || "", hl: e.hl || null };
      Object.keys(cur.n).forEach(function (k) { n.n[k] = cur.n[k]; });
      Object.keys(e.n || {}).forEach(function (k) {
        if (e.n[k] === "-") { delete n.n[k]; return; }
        n.n[k] = Object.assign({ v: "", s: "None", p: [0, 0], o: false }, cur.n[k] || {}, e.n[k]);
      });
      Object.keys(e.r || {}).forEach(function (k) { if (e.r[k] === "-") delete n.r[k]; else n.r[k] = e.r[k]; });
      S.push(n); cur = n;
    });
    var ids = [], noms = [];
    S.forEach(function (e) {
      Object.keys(e.n).forEach(function (k) { if (ids.indexOf(k) < 0) ids.push(k); });
      Object.keys(e.r).forEach(function (k) { if (noms.indexOf(k) < 0) noms.push(k); });
    });
    var ti = null;
    if (v.titre) { ti = lbl(s, 12, 0, v.titre, "titre"); ti.style.transform = "none"; ti.classList.add("fixe"); }
    var gFl = sv("g", {}, s), gN = sv("g", {}, s), gR = sv("g", {}, s);
    var N = {};
    ids.forEach(function (id) {
      var g = sv("g", {}, gN), b = bloc(g, C.sa);
      var sep = sv("line", { stroke: "rgba(79,216,235,.45)", "stroke-width": 1.4 }, g);
      var va = texte(g, 0, 0, "", { fs: 26, fw: 600, ancre: "middle" });
      var no = texte(g, 0, 0, "None", { fs: 15, fw: 600, ancre: "middle", c: C.violet });
      var pt = sv("circle", { r: 6.5, fill: C.sa }, g);
      var tv = texte(g, 0, 0, "valeur", { fs: 12, ancre: "middle", c: C.dim, ls: 1 }), ts = texte(g, 0, 0, "suivant", { fs: 12, ancre: "middle", c: C.dim, ls: 1 });
      N[id] = { g: g, b: b, sep: sep, va: va, no: no, pt: pt, tv: tv, ts: ts, f: fleche(gFl, C.violet), f2: fleche(gFl, C.violet) };
    });
    var R = {};
    noms.forEach(function (n) {
      var g = sv("g", {}, gR), coul = n === "m" || n === "c" ? C.ambre : n === "queue" ? C.vert : C.self;
      var r = sv("rect", { height: 38, rx: 9, fill: "rgba(16,24,62,.92)", stroke: coul, "stroke-width": 1.5 }, g);
      r.style.filter = "drop-shadow(0 0 6px " + coul + "88)";
      var tn = texte(g, 0, 0, n, { c: coul, fs: 19, fw: 600, ancre: "middle" });
      var tnone = texte(g, 0, 0, "None", { c: C.violet, fs: 15, fw: 600, ancre: "middle" });
      R[n] = { g: g, r: r, tn: tn, tnone: tnone, w: 22 + 12 * n.length, f: fleche(gFl, coul, true), coul: coul };
    });
    var leg = legende(s, v.w / 2, v.h - 48);
    function pos(e, id) { var q = e.n[id]; return q ? { x: X0 + q.p[0] * PAS, y: Y0 + q.p[1] * RH, q: q } : null; }
    var VIDE = { n: {}, r: {}, note: "" };
    return function (t, st) {
      var T = instants(v, S.length), i = etatCourant(T, t), ti_ = T[i];
      if (ti) op(ti, E(P(st.tl, .1, .5)));
      var A = i ? S[i - 1] : VIDE, B = S[i], u = E(P(t, ti_, .7)), uo = E(P(t, ti_, .35));
      var POS = {};
      ids.forEach(function (id) {
        var pa = pos(A, id), pb = pos(B, id), n = N[id];
        var al = pb ? (pa ? 1 : u) : (pa ? 1 - uo : 0);
        if (al <= 0) { n.g.style.display = "none"; n.f.cache(); n.f2.cache(); return; }
        n.g.style.display = "";
        var p0 = pa || pb, p1 = pb || pa, x = mix(p0.x, p1.x, u), y = mix(p0.y, p1.y, u) + (pa ? 0 : -26 * (1 - u)) + (pb ? 0 : 26 * uo);
        var q = (pb || pa).q, perdu = q.o && (!pa || !pa.q.o ? u : 1);
        var lum = (B.hl === id ? 1 - .6 * P(t, ti_ + .6, 1.4) : 0) + (pa ? 0 : 1 - P(t, ti_, 1.2));
        n.b.couleur(q.o ? C.dim : B.hl === id ? C.ambre : C.sa);
        n.b.pose(x, y, NW, NH, Math.max(.12, lum));
        op(n.g, al * (perdu ? 1 - .55 * perdu : 1));
        n.sep.setAttribute("x1", x + VWc); n.sep.setAttribute("x2", x + VWc); n.sep.setAttribute("y1", y + 6); n.sep.setAttribute("y2", y + NH - 6);
        n.va.textContent = q.v; n.va.setAttribute("font-size", q.v.length > 3 ? 20 : 26); n.va.setAttribute("fill", couleurValeur(q.v)); n.va.setAttribute("x", x + VWc / 2); n.va.setAttribute("y", y + 40);
        var none = q.s === "None";
        n.no.style.display = none ? "" : "none"; n.no.setAttribute("x", x + VWc + (NW - VWc) / 2); n.no.setAttribute("y", y + 37);
        n.pt.style.display = none ? "none" : ""; n.pt.setAttribute("cx", x + VWc + (NW - VWc) / 2); n.pt.setAttribute("cy", y + NH / 2);
        n.tv.setAttribute("x", x + VWc / 2); n.tv.setAttribute("y", y + NH + 18); n.ts.setAttribute("x", x + VWc + (NW - VWc) / 2); n.ts.setAttribute("y", y + NH + 18);
        op(n.tv, v.etiquettes ? 1 : 0); op(n.ts, v.etiquettes ? 1 : 0);
        POS[id] = { x: x, y: y, a: al };
      });
      // liens entre maillons
      ids.forEach(function (id) {
        var n = N[id];
        if (!POS[id]) return;
        var sa = A.n[id] ? A.n[id].s : null, sb = B.n[id] ? B.n[id].s : null;
        var x1 = POS[id].x + VWc + (NW - VWc) / 2, y1 = POS[id].y + NH / 2, meme = sa === sb;
        if (sb && sb !== "None" && POS[sb]) n.f.pose(x1 + 6, y1, POS[sb].x - 3, POS[sb].y + NH / 2, meme ? 1 : u, POS[id].a * POS[sb].a, t); else n.f.cache();
        if (sa && sa !== "None" && !meme && POS[sa]) n.f2.pose(x1 + 6, y1, POS[sa].x - 3, POS[sa].y + NH / 2, 1, (1 - uo) * POS[sa].a, t); else n.f2.cache();
      });
      // variables au-dessus des maillons
      var par = {};
      noms.forEach(function (nm) {
        var r = R[nm], ca = A.r[nm], cb = B.r[nm];
        var al = cb !== undefined ? (ca !== undefined ? 1 : u) : (ca !== undefined ? 1 - uo : 0);
        if (al <= 0) { r.g.style.display = "none"; r.f.cache(); return; }
        r.g.style.display = ""; op(r.g, al);
        var c = cb !== undefined ? cb : ca;
        function ancre(cible) {
          if (cible && cible !== "None" && POS[cible]) return { x: POS[cible].x + VWc / 2, y: POS[cible].y };
          return null;
        }
        var a0 = ancre(ca) || ancre(cb), a1 = ancre(cb) || a0, none = c === "None";
        var bx, by;
        if (a1) {
          var k = Math.round(a1.x) + ":" + Math.round(a1.y);
          var rang = par[k] = (par[k] || 0) + 1;
          var ax = mix(a0.x, a1.x, u), ay = mix(a0.y, a1.y, u);
          bx = ax + (rang - 1) * (r.w + 10) - (rang > 1 ? 0 : 0); by = ay - 92;
          r.f.pose(bx, by + 38, ax + (rang - 1) * 14, ay - 14, none ? 0 : 1, al, t);
        } else {
          bx = X0 + VWc / 2 + (par._nx || 0); by = Y0 - 92; r.f.cache();
          par._nx = (par._nx || 0) + r.w + 100;
        }
        r.r.setAttribute("x", bx - r.w / 2); r.r.setAttribute("y", by); r.r.setAttribute("width", none ? r.w + 70 : r.w);
        r.tn.setAttribute("x", bx); r.tn.setAttribute("y", by + 26);
        r.tnone.style.display = none ? "" : "none"; r.tnone.setAttribute("x", bx + r.w / 2 + 30); r.tnone.setAttribute("y", by + 25);
        if (none) { r.tn.setAttribute("x", bx); }
      });
      leg(A.note, B.note, u, uo);
    };
  };

  /* boites : des structures linéaires et leurs éléments.
     v.structs = [{ id, k: "pile" | "file" | "tableau" | "case", x, y, titre, coul, cap (nombre de places dessinées) }] :
       pile : verticale, le sommet en haut ; (x, y) = coin haut gauche de la place la plus haute (cap places) ;
       file : horizontale, la tête à gauche (on défile) et la queue à droite (on enfile) ;
       tableau : horizontal, indices sous les cases ; case : une seule valeur.
     v.etats = [état 0, état 1, …] : c = { id: [éléments, du fond au sommet / de la tête à la queue] } (structures
       modifiées seulement), note : légende. Un élément est reconnu par son texte : deux éléments de même texte se
       distinguent par un suffixe « ~1 », « ~2 » (non affiché). Un élément qui apparaît entre par le haut (pile,
       tableau) ou par la droite (file) ; qui disparaît sort par le haut ou par la gauche ; qui change de structure vole
       de l'une à l'autre (les uns après les autres). Le dernier élément arrivé brille. Repères : état k au repère {id.k}. */
  SERIE_ILLU.boites = function (s, v) {
    prep();
    var BW = v.bw || 110, BH = v.bh || 48, GAP = 8;
    var ST = {}, TIT = [];
    var gCad = sv("g", {}, s), gEl = sv("g", {}, s);
    (v.structs || []).forEach(function (q) {
      var coul = q.coul || C.sa, cap = q.cap || 4, g = sv("g", {}, gCad), x = q.x, y = q.y, d;
      var bw = q.bw || BW;
      if (q.k === "pile") {
        var hb = cap * (BH + GAP) + 6;
        d = "M" + (x - 10) + " " + (y - 6) + " V" + (y + hb) + " H" + (x + bw + 10) + " V" + (y - 6);
        sv("path", { d: d, fill: "none", stroke: coul, "stroke-width": 3, "stroke-linecap": "round", "stroke-linejoin": "round" }, g).style.filter = "drop-shadow(0 0 6px " + coul + ")";
        if (q.titre) { var l1 = lbl(s, x + bw / 2, y + hb + 10, q.titre, "titre"); l1.classList.add("fixe"); TIT.push(l1); }
      } else if (q.k === "file" || q.k === "tableau") {
        var wb = cap * (bw + GAP) + 6;
        if (q.k === "file") {
          sv("line", { x1: x - 8, y1: y - 10, x2: x + wb, y2: y - 10, stroke: coul, "stroke-width": 3, "stroke-linecap": "round" }, g).style.filter = "drop-shadow(0 0 6px " + coul + ")";
          sv("line", { x1: x - 8, y1: y + BH + 10, x2: x + wb, y2: y + BH + 10, stroke: coul, "stroke-width": 3, "stroke-linecap": "round" }, g).style.filter = "drop-shadow(0 0 6px " + coul + ")";
          texte(g, x - 10, y + BH + 40, "◀ tête (défiler)", { c: C.iv2, fs: 15, ff: SANS });
          texte(g, x + wb, y + BH + 40, "queue (enfiler) ◀", { c: C.iv2, fs: 15, ff: SANS, ancre: "end" });
        } else {
          for (var c = 0; c < cap; c++) {
            sv("rect", { x: x + c * (bw + GAP), y: y, width: bw, height: BH, rx: 4, fill: "rgba(14,20,52,.55)", stroke: "rgba(79,216,235,.35)", "stroke-width": 1.2, "stroke-dasharray": "4 5" }, g);
            texte(g, x + c * (bw + GAP) + bw / 2, y + BH + 26, String(c), { c: C.dim, fs: 16, ancre: "middle" });
          }
        }
        if (q.titre) { var l2 = lbl(s, x + wb / 2, y - (q.k === "file" ? 58 : 50), q.titre, "titre"); l2.classList.add("fixe"); TIT.push(l2); }
      } else {
        sv("rect", { x: x - 8, y: y - 8, width: bw + 16, height: BH + 16, rx: 10, fill: "none", stroke: coul, "stroke-width": 2, "stroke-dasharray": "6 6" }, g);
        if (q.titre) { var l3 = lbl(s, x + bw / 2, y - 48, q.titre, "titre"); l3.classList.add("fixe"); TIT.push(l3); }
      }
      ST[q.id] = { q: q, coul: coul, cap: cap, bw: bw };
    });
    // états complets
    var S = [], cur = { c: {} };
    (v.etats || [{}]).forEach(function (e) {
      var n = { c: Object.assign({}, cur.c, e.c || {}), note: e.note || "" };
      S.push(n); cur = n;
    });
    // position d'un élément dans un état
    function place(e) {
      var m = {};
      Object.keys(e.c).forEach(function (sid) {
        var q = ST[sid].q, L = e.c[sid], bw = ST[sid].bw, cap = ST[sid].cap;
        L.forEach(function (el, j) {
          var x, y;
          if (q.k === "pile") { x = q.x; y = q.y + (cap - 1 - j) * (BH + GAP) + 6; }
          else if (q.k === "case") { x = q.x; y = q.y; }
          else { x = q.x + 4 + j * (bw + GAP); y = q.y; }
          m[el] = { x: x, y: y, sid: sid, j: j, bw: bw };
        });
      });
      return m;
    }
    var PL = S.map(place);
    var tous = [];
    S.forEach(function (e) { Object.keys(e.c).forEach(function (sid) { e.c[sid].forEach(function (el) { if (tous.indexOf(el) < 0) tous.push(el); }); }); });
    var EL = {};
    tous.forEach(function (el) {
      var g = sv("g", {}, gEl), b = bloc(g, C.sa), txt = el.replace(/~\d+$/, "");
      var tx = texte(g, 0, 0, txt, { fs: txt.length > 6 ? 18 : 24, fw: 600, ancre: "middle", c: couleurValeur(txt) });
      EL[el] = { g: g, b: b, tx: tx };
    });
    // sommet de chaque pile
    var SOM = {};
    Object.keys(ST).forEach(function (sid) {
      if (!ST[sid].q || ST[sid].q.k !== "pile" || ST[sid].q.sommet === false) return;
      SOM[sid] = texte(gCad, 0, 0, "◀ sommet", { c: C.ambre, fs: 16, ff: SANS, fw: 600 });
    });
    var leg = legende(s, v.w / 2, v.h - 46);
    var VIDE = { c: {}, note: "" };
    return function (t, st) {
      var T = instants(v, S.length), i = etatCourant(T, t), ti_ = T[i];
      var A = i ? PL[i - 1] : {}, B = PL[i], SA = i ? S[i - 1] : VIDE, SB = S[i];
      var uo = E(P(t, ti_, .35));
      TIT.forEach(function (e, k) { op(e, E(P(st.tl, .1 + .15 * k, .5))); });
      // les éléments qui volent d'une structure à l'autre partent les uns après les autres
      var vols = tous.filter(function (el) { return A[el] && B[el] && A[el].sid !== B[el].sid; });
      tous.forEach(function (el) {
        var a = A[el], b = B[el], x_ = EL[el];
        if (!a && !b) { x_.g.style.display = "none"; return; }
        x_.g.style.display = "";
        var x, y, al = 1, lum = .12, bw = (b || a).bw;
        if (a && b) {
          var k = vols.indexOf(el), d0 = k >= 0 ? k * .28 : 0, uu = EIO(P(t, ti_ + d0, k >= 0 ? .7 : .55));
          x = mix(a.x, b.x, uu); y = mix(a.y, b.y, uu) - (k >= 0 ? 70 * Math.sin(Math.PI * uu) : 0);
          if (a.x !== b.x || a.y !== b.y) lum = .12 + .8 * (1 - P(t, ti_ + d0 + .6, 1));
        } else if (b) {
          var ue = E(P(t, ti_, .65)), q = ST[b.sid].q;
          x = b.x + (q.k === "file" ? 120 * (1 - ue) : 0); y = b.y - (q.k === "file" ? 0 : 90 * (1 - ue)); al = ue;
          lum = 1 - .7 * P(t, ti_ + .6, 1.4);
        } else {
          var us = E(P(t, ti_, .55)), q2 = ST[a.sid].q;
          x = a.x - (q2.k === "file" ? 120 * us : 0); y = a.y - (q2.k === "file" ? 0 : 90 * us); al = 1 - us;
          lum = .6;
        }
        op(x_.g, al);
        x_.b.couleur(b ? ST[b.sid].coul : ST[a.sid].coul);
        x_.b.pose(x, y, bw, BH, lum);
        x_.tx.setAttribute("x", x + bw / 2); x_.tx.setAttribute("y", y + BH / 2 + 8);
      });
      Object.keys(SOM).forEach(function (sid) {
        var L = SB.c[sid] || [], e = SOM[sid], q = ST[sid].q;
        if (!L.length) { op(e, 0); return; }
        var p = B[L[L.length - 1]];
        e.setAttribute("x", q.x + ST[sid].bw + 26); e.setAttribute("y", p.y + BH / 2 + 6); op(e, E(P(t, ti_ + .3, .4)));
      });
      leg(SA.note, SB.note, E(P(t, ti_, .6)), uo);
    };
  };

  /* grille : un tableau. v.entetes = [en-têtes], v.lignes = [[cellules], …], v.l = [largeurs des colonnes] ;
     la ligne k s'écrit au repère {id.k} (sinon les unes après les autres) ; `code` entre accents graves en police
     de code ; les mots « constant » (vert) et « linéaire » (rose) sont colorés ; v.hl = { k: colonne à surligner } */
  SERIE_ILLU.grille = function (s, v) {
    prep();
    var L = v.l, X = [0], RH = v.rh || 62, HH = 50, fs = v.fs || 20;
    L.forEach(function (w, i) { X.push(X[i] + w); });
    var W_ = X[X.length - 1];
    var g = sv("g", {}, s);
    function cellule(gc, x, y, w, txt, o) {
      var e = sv("text", { x: x + 16, y: y, "font-size": o.fs || fs, "font-family": SANS, fill: o.c || C.iv, "font-weight": o.fw || 400 }, gc);
      String(txt).split(/(`[^`]*`)/).forEach(function (p) {
        if (!p) return;
        var code = p[0] === "`", tx = code ? p.slice(1, -1) : p;
        var ts = sv("tspan", { "font-family": code ? MONO : SANS }, e, tx);
        if (code) ts.setAttribute("fill", C.sa);
        else if (/linéaire/.test(tx)) ts.setAttribute("fill", C.rouge);
        else if (/constant/.test(tx)) ts.setAttribute("fill", C.vert);
        if (code) ts.setAttribute("font-size", (o.fs || fs) - 2);
      });
      e.style.whiteSpace = "pre";
      return e;
    }
    var ent = sv("g", {}, g);
    sv("rect", { x: 0, y: 0, width: W_, height: HH, rx: 8, fill: "rgba(79,216,235,.16)", stroke: "rgba(79,216,235,.6)", "stroke-width": 1.2 }, ent);
    v.entetes.forEach(function (h_, i) { cellule(ent, X[i], 33, L[i], h_, { c: C.sa, fw: 600, fs: fs - 1 }); });
    var rows = v.lignes.map(function (r, k) {
      var gr = sv("g", {}, g), y = HH + 8 + k * RH;
      sv("rect", { x: 0, y: y, width: W_, height: RH - 6, rx: 8, fill: k % 2 ? "rgba(16,24,62,.72)" : "rgba(24,34,84,.78)", stroke: "rgba(169,179,218,.18)", "stroke-width": 1 }, gr);
      r.forEach(function (c, i) {
        var lignes = String(c).split("\n");
        lignes.forEach(function (lg, j) {
          cellule(gr, X[i], y + (RH - 6) / 2 + 7 + (j - (lignes.length - 1) / 2) * (fs + 4), L[i], lg, { fw: i === 0 ? 600 : 400 });
        });
      });
      return gr;
    });
    var cad = sv("rect", { fill: "none", stroke: C.ambre, "stroke-width": 2.5, rx: 8 }, g);
    cad.style.filter = "drop-shadow(0 0 8px " + C.ambre + ")";
    return function (t, st) {
      op(ent, E(P(st.tl, .1, .5)));
      var vu = -1;
      rows.forEach(function (r, k) {
        var tk = et(v, String(k + 1), .6 + k * .6), a = E(P(t, tk, .5));
        op(r, a); r.style.transform = "translateX(" + (-24 * (1 - a)).toFixed(1) + "px)";
        if (t >= tk) vu = k;
      });
      // surlignage d'une ligne : repère {id.hk}
      var hk = -1;
      rows.forEach(function (r, k) { var x = v.et && v.et["h" + (k + 1)]; if (x != null && t >= x) hk = k; });
      if (v.et && v.et.h0 != null && t >= v.et.h0 && hk >= 0 && v.et.h0 > v.et["h" + (hk + 1)]) hk = -1;
      if (hk >= 0) {
        cad.style.display = "";
        cad.setAttribute("x", -4); cad.setAttribute("y", HH + 4 + hk * RH); cad.setAttribute("width", W_ + 8); cad.setAttribute("height", RH + 2);
        op(cad, 1);
      } else cad.style.display = "none";
    };
  };
})();
