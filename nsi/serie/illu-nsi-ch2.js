/* Vidéo du chapitre 2 de NSI (« Récursivité ») : illustrations propres au chapitre, dans l'identité « flux de données »
   du moteur (nsi/serie/moteur.js). Chargé par nsi/serie/nsi-ch2.html après moteur.js (generer.py l'ajoute s'il existe).
   Chaque illustration : SERIE_ILLU.nom = function (svg, v) { … return function (t, st) { … }; } ; rendu fonction pure du
   temps (t : temps de la vidéo, st.tl : temps depuis l'apparition). Étapes calées sur la voix par les repères {id.k}.
   - pile : la pile d'exécution, un cadre par appel en cours, qui s'empile puis se dépile ;
   - arbre : l'arbre des appels d'une fonction à deux appels récursifs (Fibonacci) ;
   - hanoi : les tours de Hanoï, coup par coup ;
   - dicho : la recherche dichotomique, zone [g, d] et milieu m ;
   - sierpinski : le triangle de Sierpinski, ordre par ordre. */
(function () {
  "use strict";
  var O, C, sv, P, E, EIO, op, et, lbl, cl;
  function prep() {
    if (O) return;
    O = window.SERIE_OUTILS; C = O.C; sv = O.sv; P = O.P; E = O.E; EIO = O.EIO; op = O.op; et = O.et; lbl = O.lbl; cl = O.cl;
  }
  window.SERIE_ILLU = window.SERIE_ILLU || {};
  var SERIE_ILLU = window.SERIE_ILLU;
  var MONO = "'JetBrains Mono',monospace";
  var DX = 14, DY = -10;   // profondeur des blocs (3D légère)

  function texte(g, x, y, txt, o) {
    o = o || {};
    var e = sv("text", { x: x, y: y, fill: o.c || C.iv, "font-size": o.fs || 20, "font-family": MONO, "font-weight": o.fw || 400,
      "text-anchor": o.ancre || "start", "letter-spacing": o.ls || 0 }, g, txt);
    e.style.whiteSpace = "pre";
    return e;
  }
  function mix(a, b, u) { return a + (b - a) * u; }
  // bloc en 3D légère : face avant (verre sombre), dessus et côté
  function bloc(g, coul) {
    var b = { g: sv("g", {}, g) };
    b.dessus = sv("path", { fill: "rgba(40,56,120,.85)", stroke: coul, "stroke-width": 1.2 }, b.g);
    b.cote = sv("path", { fill: "rgba(14,20,52,.92)", stroke: coul, "stroke-width": 1.2 }, b.g);
    b.avant = sv("rect", { fill: "rgba(18,28,74,.94)", stroke: coul, "stroke-width": 1.4, rx: 3 }, b.g);
    b.lis = sv("rect", { fill: coul, width: 4 }, b.g);
    b.pose = function (x, y, w, h, lumi) {
      b.dessus.setAttribute("d", "M" + x + " " + y + " l" + DX + " " + DY + " h" + w + " l" + (-DX) + " " + (-DY) + " Z");
      b.cote.setAttribute("d", "M" + (x + w) + " " + y + " l" + DX + " " + DY + " v" + h + " l" + (-DX) + " " + (-DY) + " Z");
      b.avant.setAttribute("x", x); b.avant.setAttribute("y", y); b.avant.setAttribute("width", w); b.avant.setAttribute("height", h);
      b.lis.setAttribute("x", x); b.lis.setAttribute("y", y); b.lis.setAttribute("height", h);
      b.avant.style.filter = lumi > 0 ? "drop-shadow(0 0 " + (4 + 14 * lumi).toFixed(1) + "px " + b.coul + ")" : "";
    };
    b.couleur = function (c) { b.coul = c; [b.dessus, b.cote, b.avant].forEach(function (e) { e.setAttribute("stroke", c); }); b.lis.setAttribute("fill", c); };
    b.couleur(coul);
    return b;
  }
  // indice de l'état courant : l'état 0 à l'apparition, l'état k au repère {id.k}
  function etat(v, t, n) {
    var T = []; for (var k = 0; k < n; k++) T.push(k ? et(v, String(k), 1e9) : v.t0);
    var i = 0; T.forEach(function (x, k) { if (t >= x) i = k; });
    return { i: i, ti: T[i] };
  }

  /* pile : v.etats = [état 0, état 1, …], chaque état COMPLET : { c: [cadre du bas, …, cadre du sommet], r: "renvoie 6"
     (valeur renvoyée par le cadre qui vient d'être dépilé, qui descend vers le cadre du dessous), note: légende }.
     Un cadre : { f: "factorielle(3)", v: "n = 3", a: "attend 3 × factorielle(2)" } (a en vert s'il commence par « renvoie »).
     Mise en page : fw (largeur d'un cadre, 520), fh (hauteur, 74), cx (centre des cadres), base (cadre fixe tout en bas,
     « programme principal »), partage (texte d'un objet partagé par tous les cadres, dessiné à droite et relié à chacun). */
  SERIE_ILLU.pile = function (s, v) {
    prep();
    var W_ = v.w, H_ = v.h, FW = v.fw || 520, FH = v.fh || 74, GAP = 14, CX = v.cx || W_ / 2, X0 = CX - FW / 2;
    var BAS = H_ - 70 - (v.base ? FH + GAP : 0);
    var S = v.etats || [{ c: [] }];
    function yk(k) { return BAS - (k + 1) * FH - k * GAP; }
    var fond = sv("g", {}, s);
    var sol = sv("path", { d: "M" + (X0 - 40) + " " + (H_ - 62) + " H" + (X0 + FW + 56), stroke: C.sa, "stroke-width": 2.4, "stroke-linecap": "round" }, fond);
    sol.style.filter = "drop-shadow(0 0 6px " + C.sa + ")";
    var titre = lbl(s, CX, -8, v.titre || "la pile d'exécution", "titre");
    titre.classList.add("fixe");
    var gPart = sv("g", {}, s), gCad = sv("g", {}, s);
    var base = null;
    if (v.base) {
      base = sv("g", {}, gCad);
      var bb = bloc(base, C.dim); bb.pose(X0, BAS + GAP, FW, FH, 0);
      texte(base, X0 + 22, BAS + GAP + FH / 2 + 7, v.base, { c: C.iv2, fs: 20 });
    }
    // un objet partagé (une liste) relié à tous les cadres
    var part = null;
    if (v.partage) {
      var px = X0 + FW + 90, py = v.py != null ? v.py : H_ / 2 - 40, pw = v.pw || 230;
      part = { g: sv("g", {}, gPart), x: px, y: py, liens: [] };
      var pb = bloc(part.g, C.vert); pb.pose(px, py, pw, 64, .4);
      texte(part.g, px + pw / 2, py + 40, v.partage, { c: C.vert, fs: 22, fw: 600, ancre: "middle" });
      texte(part.g, px + pw / 2, py + 96, v.partage_leg || "un seul objet", { c: C.iv2, fs: 17, ancre: "middle" });
      for (var q = 0; q < 8; q++) part.liens.push(sv("path", { fill: "none", stroke: C.vert, "stroke-width": 1.6, "stroke-dasharray": "5 6", opacity: 0 }, gPart));
    }
    // un « emplacement » graphique par (niveau, fonction) : les cadres sont repérés par leur niveau et leur appel
    var cad = {};
    function cle(k, c) { return k + "|" + c.f; }
    S.forEach(function (e) {
      (e.c || []).forEach(function (c, k) {
        var id = cle(k, c);
        if (cad[id]) return;
        var g = sv("g", {}, gCad), b = bloc(g, k ? C.sa : C.sa);
        var tf = texte(g, 0, 0, c.f, { c: "#9FE9FF", fs: 22, fw: 600 });
        var tv = texte(g, 0, 0, "", { c: C.ambre, fs: 21, fw: 600, ancre: "end" });
        var ta = texte(g, 0, 0, "", { c: C.iv2, fs: 18 }), ta2 = texte(g, 0, 0, "", { c: C.iv2, fs: 18 });
        cad[id] = { g: g, b: b, tf: tf, tv: tv, ta: ta, ta2: ta2 };
      });
    });
    var ret = sv("g", {}, s);
    var retR = sv("rect", { height: 40, rx: 12, fill: "rgba(16,40,40,.94)", stroke: C.vert, "stroke-width": 1.6 }, ret);
    retR.style.filter = "drop-shadow(0 0 10px rgba(111,227,168,.55))";
    var retT = texte(ret, 0, 0, "", { c: C.vert, fs: 20, fw: 600, ancre: "middle" });
    var flech = sv("path", { fill: "none", stroke: C.vert, "stroke-width": 2.2, "stroke-dasharray": "4 6" }, s);
    var noteT = texte(s, CX, H_ - 18, "", { c: C.iv, fs: 20, ancre: "middle" }), noteT2 = texte(s, CX, H_ - 18, "", { c: C.iv, fs: 20, ancre: "middle" });
    var sommet = texte(s, 0, 0, "◀ sommet", { c: C.sa, fs: 17, fw: 600 });
    function couleurA(a) { return /^renvoie/.test(a || "") ? C.vert : C.iv2; }
    return function (t, st) {
      var tl = st.tl;
      op(sol, E(P(tl, 0, .5)));
      if (base) op(base, E(P(tl, .1, .5)));
      if (part) op(part.g, E(P(tl, .3, .5)));
      var q = etat(v, t, S.length), A = q.i ? S[q.i - 1] : { c: [] }, B = S[q.i], u = EIO(P(t, q.ti, .7)), uo = E(P(t, q.ti, .4));
      var ca = A.c || [], cb = B.c || [];
      var vus = {};
      // cadres de l'état courant
      cb.forEach(function (c, k) {
        var id = cle(k, c), x = cad[id], av = ca[k] && cle(k, ca[k]) === id ? ca[k] : null;
        vus[id] = 1;
        var y = yk(k), al = av ? 1 : u, dy = av ? 0 : -60 * (1 - u);
        x.g.style.display = ""; op(x.g, al);
        var lumi = k === cb.length - 1 ? .5 + .5 * (1 - P(t, q.ti, 1.2)) : 0;
        x.b.couleur(k === cb.length - 1 ? C.sa : "#3B5BA8");
        x.b.pose(X0, y + dy, FW, FH, lumi);
        x.tf.setAttribute("x", X0 + 22); x.tf.setAttribute("y", y + dy + 30);
        x.tv.textContent = c.v || ""; x.tv.setAttribute("x", X0 + FW - 20); x.tv.setAttribute("y", y + dy + 30);
        var aa = av ? av.a || "" : "", ab = c.a || "", chg = av && aa !== ab;
        x.ta.textContent = ab; x.ta.setAttribute("fill", couleurA(ab)); x.ta.setAttribute("x", X0 + 22); x.ta.setAttribute("y", y + dy + 58);
        op(x.ta, chg ? u : 1);
        x.ta2.textContent = chg ? aa : ""; x.ta2.setAttribute("fill", couleurA(aa)); x.ta2.setAttribute("x", X0 + 22); x.ta2.setAttribute("y", y + dy + 58);
        op(x.ta2, chg ? 1 - uo : 0);
      });
      // cadres qui viennent d'être dépilés
      var depile = null;
      ca.forEach(function (c, k) {
        var id = cle(k, c);
        if (vus[id]) return;
        var x = cad[id];
        vus[id] = 1;
        var al = 1 - uo;
        x.g.style.display = al > 0 ? "" : "none"; op(x.g, al);
        var y = yk(k) - 40 * uo;
        x.b.couleur(C.vert); x.b.pose(X0, y, FW, FH, .6 * al);
        x.tf.setAttribute("x", X0 + 22); x.tf.setAttribute("y", y + 30);
        x.tv.textContent = c.v || ""; x.tv.setAttribute("x", X0 + FW - 20); x.tv.setAttribute("y", y + 30);
        x.ta.textContent = c.a || ""; x.ta.setAttribute("fill", couleurA(c.a)); x.ta.setAttribute("x", X0 + 22); x.ta.setAttribute("y", y + 58); op(x.ta, 1);
        op(x.ta2, 0);
        if (depile === null || k > depile) depile = k;
      });
      Object.keys(cad).forEach(function (id) { if (!vus[id]) cad[id].g.style.display = "none"; });
      // la valeur renvoyée descend vers le cadre du dessous
      var rv = B.r && depile !== null ? B.r : null;
      if (rv) {
        var y1 = yk(depile) + FH / 2, y2 = depile > 0 ? yk(depile - 1) + FH / 2 : BAS + GAP + FH / 2;
        var w = 30 + rv.length * 12.5, xr = X0 + FW + 44, yr = mix(y1, y2, EIO(P(t, q.ti + .15, 1.1))) - 20;
        ret.style.display = ""; op(ret, E(P(t, q.ti, .3)) * (1 - E(P(t, q.ti + 2.6, .6))));
        retR.setAttribute("x", xr); retR.setAttribute("y", yr); retR.setAttribute("width", w);
        retT.textContent = rv; retT.setAttribute("x", xr + w / 2); retT.setAttribute("y", yr + 27);
        flech.setAttribute("d", "M" + (X0 + FW + 22) + " " + y1 + " C" + (X0 + FW + 40) + " " + y1 + " " + (X0 + FW + 40) + " " + y2 + " " + (X0 + FW + 22) + " " + y2);
        op(flech, .8 * E(P(t, q.ti, .4)) * (1 - E(P(t, q.ti + 2.6, .6))));
      } else { ret.style.display = "none"; op(flech, 0); }
      // le sommet de la pile
      if (cb.length) {
        var ys = yk(cb.length - 1) + FH / 2 + 6;
        var droite = v.sommet === "droite";
        sommet.setAttribute("x", droite ? X0 + FW + DX + 12 : X0 - 115); sommet.setAttribute("y", ys); op(sommet, .9 * E(P(tl, .4, .5)));
        sommet.textContent = droite ? "◀ sommet" : "sommet ▶";
      } else op(sommet, 0);
      // liens vers l'objet partagé
      if (part) part.liens.forEach(function (l, k) {
        if (k >= cb.length) { op(l, 0); return; }
        var y = yk(k) + FH / 2, x1 = X0 + FW + DX, x2 = part.x, y2 = part.y + 32;
        l.setAttribute("d", "M" + x1 + " " + y + " C" + (x1 + 40) + " " + y + " " + (x2 - 40) + " " + y2 + " " + x2 + " " + y2);
        op(l, .75 * (ca[k] && cle(k, ca[k]) === cle(k, cb[k]) ? 1 : u));
      });
      // légende
      var na = A.note || "", nb = B.note || "";
      noteT.textContent = nb; noteT2.textContent = na !== nb ? na : "";
      op(noteT, nb ? (na === nb ? 1 : u) : 0); op(noteT2, na && na !== nb ? 1 - uo : 0);
    };
  };

  /* arbre : l'arbre des appels. v.noeuds = [[étiquette, parent (indice, -1 pour la racine), valeur renvoyée], …] dans
     l'ordre des appels (parcours préfixe). Au repère {id.1}, les appels apparaissent un à un (v.pas secondes entre deux,
     0,8 par défaut) ; au repère {id.2}, les valeurs renvoyées remontent, des feuilles vers la racine ; au repère {id.3},
     les appels répétés (étiquettes de v.doublons) s'allument en rose. */
  SERIE_ILLU.arbre = function (s, v) {
    prep();
    var W_ = v.w, H_ = v.h, N = v.noeuds, PAS = v.pas || .8;
    var enf = N.map(function () { return []; }), prof = N.map(function () { return 0; });
    N.forEach(function (n, k) { if (n[1] >= 0) { enf[n[1]].push(k); prof[k] = prof[n[1]] + 1; } });
    var feuilles = 0, X = [];
    (function place(k) {
      if (!enf[k].length) { X[k] = feuilles++; return; }
      enf[k].forEach(place);
      X[k] = (X[enf[k][0]] + X[enf[k][enf[k].length - 1]]) / 2;
    })(0);
    var maxP = Math.max.apply(null, prof), NW = v.nw || 150, NH = 52;
    var dx = (W_ - NW - 40) / Math.max(1, feuilles - 1), dy = (H_ - 150) / Math.max(1, maxP);
    function px(k) { return 20 + NW / 2 + X[k] * dx; }
    function py(k) { return 40 + prof[k] * dy; }
    var gL = sv("g", {}, s), gN = sv("g", {}, s);
    var L = N.map(function (n, k) {
      if (n[1] < 0) return null;
      var p = n[1];
      var l = sv("path", { d: "M" + px(p) + " " + (py(p) + NH / 2) + " L" + px(k) + " " + (py(k) - NH / 2), stroke: C.sa, "stroke-width": 2, fill: "none" }, gL);
      l.style.filter = "drop-shadow(0 0 4px " + C.sa + ")";
      return l;
    });
    var ND = N.map(function (n, k) {
      var g = sv("g", {}, gN);
      var r = sv("rect", { x: px(k) - NW / 2, y: py(k) - NH / 2, width: NW, height: NH, rx: 12, fill: "rgba(18,28,74,.95)", stroke: C.sa, "stroke-width": 1.6 }, g);
      var tx = texte(g, px(k), py(k) + 8, n[0], { c: "#9FE9FF", fs: v.fs || 21, fw: 600, ancre: "middle" });
      var pv = sv("g", {}, g);
      var pr = sv("rect", { x: px(k) + NW / 2 - 18, y: py(k) - NH / 2 - 18, width: 36, height: 30, rx: 9, fill: "rgba(16,40,40,.95)", stroke: C.vert, "stroke-width": 1.4 }, pv);
      var pt = texte(pv, px(k) + NW / 2, py(k) - NH / 2 + 4, String(n[2]), { c: C.vert, fs: 18, fw: 600, ancre: "middle" });
      return { g: g, r: r, tx: tx, pv: pv, dbl: (v.doublons || []).indexOf(n[0]) >= 0 };
    });
    var cpt = texte(s, W_ - 20, H_ - 16, "", { c: C.iv2, fs: 20, ancre: "end" });
    // ordre de remontée : les plus profonds d'abord (post-ordre)
    var post = [];
    (function pos(k) { enf[k].forEach(pos); post.push(k); })(0);
    return function (t, st) {
      var t1 = et(v, "1", 1e9), t2 = et(v, "2", 1e9), t3 = et(v, "3", 1e9);   // {id.nk} : apparition du nœud k (sinon t1 + k × pas)
      var vus = 0;
      ND.forEach(function (x, k) {
        var ta = et(v, "n" + k, t1 + k * PAS - v.t0), a = E(P(t, ta, .4));
        if (t >= ta) vus++;
        x.g.style.display = a > 0 ? "" : "none"; op(x.g, a);
        x.g.setAttribute("transform", "translate(0," + (-14 * (1 - a)).toFixed(1) + ")");
        if (L[k]) { O.trace(L[k], EIO(P(t, ta - .2, .4))); op(L[k], a > 0 ? .8 : 0); }
        var tr_ = t2 + post.indexOf(k) * .22;
        op(x.pv, E(P(t, tr_, .35)));
        var rose = x.dbl ? E(P(t, t3, .5)) : 0;
        x.r.setAttribute("stroke", rose > .5 ? C.ca : C.sa);
        x.r.setAttribute("fill", rose > .5 ? "rgba(70,20,50,.95)" : "rgba(18,28,74,.95)");
        x.r.style.filter = rose > 0 ? "drop-shadow(0 0 " + (12 * rose).toFixed(1) + "px " + C.ca + ")" : (t >= ta && t < ta + PAS ? "drop-shadow(0 0 10px " + C.sa + ")" : "");
        x.tx.setAttribute("fill", rose > .5 ? C.self : "#9FE9FF");
      });
      cpt.textContent = vus ? "appels : " + vus : "";
      op(cpt, vus ? 1 : 0);
    };
  };

  /* hanoi : les tours de Hanoï. v.n disques sur le piquet A ; le coup k (k = 1 … 2^n − 1, calculé par l'algorithme
     récursif : n disques de A vers C en passant par B) se joue au repère {id.k}. v.noms : noms des piquets. */
  SERIE_ILLU.hanoi = function (s, v) {
    prep();
    var W_ = v.w, H_ = v.h, n = v.n || 3, noms = v.noms || ["A", "B", "C"];
    var coups = [];
    (function h(k, a, b, c) { if (!k) return; h(k - 1, a, c, b); coups.push([k, a, b]); h(k - 1, c, b, a); })(n, 0, 2, 1);
    var PX = [W_ * .18, W_ * .5, W_ * .82], SOL = H_ - 90, DH = Math.min(40, (H_ - 220) / (n + 1)), DWmax = W_ * .27, DWmin = DWmax * .35;
    var g = sv("g", {}, s);
    var sol = sv("rect", { x: 20, y: SOL, width: W_ - 40, height: 14, rx: 7, fill: "rgba(40,56,120,.9)", stroke: C.sa, "stroke-width": 1.4 }, g);
    sol.style.filter = "drop-shadow(0 0 8px rgba(79,216,235,.5))";
    PX.forEach(function (x, i) {
      sv("rect", { x: x - 5, y: SOL - (n + 1.6) * DH, width: 10, height: (n + 1.6) * DH, rx: 5, fill: "rgba(169,179,218,.55)" }, g);
      texte(g, x, SOL + 50, noms[i], { c: C.iv, fs: 28, fw: 600, ancre: "middle" });
    });
    var COUL = [C.sa, C.violet, C.ambre, C.vert, C.ca, C.self];
    var D = [];
    for (var k = 1; k <= n; k++) {
      var w = DWmin + (DWmax - DWmin) * (k - 1) / Math.max(1, n - 1), dg = sv("g", {}, s);
      var r = sv("rect", { width: w, height: DH - 4, rx: (DH - 4) / 2, fill: COUL[(k - 1) % COUL.length], "fill-opacity": .28, stroke: COUL[(k - 1) % COUL.length], "stroke-width": 2 }, dg);
      r.style.filter = "drop-shadow(0 0 6px " + COUL[(k - 1) % COUL.length] + ")";
      var tx = texte(dg, 0, 0, String(k), { c: C.iv, fs: Math.min(22, DH - 12), fw: 600, ancre: "middle" });
      D[k] = { g: dg, r: r, tx: tx, w: w };
    }
    var info = texte(s, W_ / 2, 34, "", { c: C.iv, fs: 24, fw: 600, ancre: "middle" });
    var cpt = texte(s, W_ - 24, 34, "", { c: C.iv2, fs: 20, ancre: "end" });
    function poseDisque(k, x, yb) {
      var d = D[k];
      d.r.setAttribute("x", x - d.w / 2); d.r.setAttribute("y", yb - DH + 2);
      d.tx.setAttribute("x", x); d.tx.setAttribute("y", yb - DH / 2 + 8);
    }
    return function (t, st) {
      op(g, E(P(st.tl, 0, .5)));
      var tk = coups.map(function (_, i) { return et(v, String(i + 1), 1e9); });
      var j = 0; tk.forEach(function (x) { if (t >= x) j++; });   // j coups commencés
      var tours = [[], [], []];
      for (var k = n; k >= 1; k--) tours[0].push(k);
      for (var i = 0; i < j - 1; i++) { var c = coups[i]; tours[c[2]].push(tours[c[1]].pop()); }
      var mv = j ? coups[j - 1] : null, u = j ? P(t, tk[j - 1], 1.0) : 1;
      if (mv && u >= 1) { tours[mv[2]].push(tours[mv[1]].pop()); mv = null; }
      tours.forEach(function (tp, p) { tp.forEach(function (k, h) { op(D[k].g, E(P(st.tl, .3 + (n - k) * .15, .4))); poseDisque(k, PX[p], SOL - h * DH); }); });
      if (mv) {
        var k = tours[mv[1]][tours[mv[1]].length - 1], hA = tours[mv[1]].length - 1, hB = tours[mv[2]].length;
        var yA = SOL - hA * DH, yB = SOL - hB * DH, yH = SOL - (n + 2.4) * DH;
        var x, y;
        if (u < .3) { x = PX[mv[1]]; y = mix(yA, yH, EIO(u / .3)); }
        else if (u < .7) { x = mix(PX[mv[1]], PX[mv[2]], EIO((u - .3) / .4)); y = yH; }
        else { x = PX[mv[2]]; y = mix(yH, yB, EIO((u - .7) / .3)); }
        op(D[k].g, 1); poseDisque(k, x, y);
      }
      if (j) {
        var c2 = coups[j - 1];
        info.textContent = "coup " + j + " · disque " + c2[0] + " : " + noms[c2[1]] + " → " + noms[c2[2]];
        op(info, E(P(t, tk[j - 1], .3)));
        cpt.textContent = j + " / " + coups.length; op(cpt, 1);
      } else { op(info, 0); op(cpt, 0); }
    };
  };

  /* dicho : la recherche dichotomique. v.t : le tableau trié ; v.x : la valeur cherchée ; v.etats = [{ g, d, m, note,
     ok }] (états complets ; l'état k au repère {id.k}) : les cases hors de [g, d] s'éteignent, m est marqué au-dessus,
     g et d dessous ; ok = true : la case m s'allume en vert (trouvé) ; g > d : zone vide. */
  SERIE_ILLU.dicho = function (s, v) {
    prep();
    var W_ = v.w, H_ = v.h, T = v.t, n = T.length, CW = Math.min(110, (W_ - 40) / n), X0 = (W_ - n * CW) / 2, Y = H_ / 2 - 40, CH = 70;
    var g = sv("g", {}, s);
    var cases = T.map(function (x, i) {
      var cg = sv("g", {}, g);
      var r = sv("rect", { x: X0 + i * CW + 3, y: Y, width: CW - 6, height: CH, rx: 8, fill: "rgba(18,28,74,.95)", stroke: C.sa, "stroke-width": 1.5 }, cg);
      var tv = texte(cg, X0 + i * CW + CW / 2, Y + CH / 2 + 10, String(x), { c: C.iv, fs: 28, fw: 600, ancre: "middle" });
      var ti = texte(cg, X0 + i * CW + CW / 2, Y - 14, String(i), { c: C.dim, fs: 17, ancre: "middle" });
      return { g: cg, r: r, tv: tv };
    });
    var cible = texte(s, 20, 34, "on cherche x = " + v.cherche, { c: C.ambre, fs: 24, fw: 600 });
    function marque(lab, coul, haut) {
      var m = sv("g", {}, s);
      var p = sv("path", { d: haut ? "M0 0 l-11 -16 h22 Z" : "M0 0 l-11 16 h22 Z", fill: coul }, m);
      p.style.filter = "drop-shadow(0 0 6px " + coul + ")";
      texte(m, 0, haut ? -24 : 42, lab, { c: coul, fs: 22, fw: 600, ancre: "middle" });
      return m;
    }
    var mg = marque("g", C.sa, false), md = marque("d", C.violet, false), mm = marque("m", C.ambre, true);
    var noteT = texte(s, W_ / 2, H_ - 24, "", { c: C.iv, fs: 21, ancre: "middle" }), noteT2 = texte(s, W_ / 2, H_ - 24, "", { c: C.iv, fs: 21, ancre: "middle" });
    function cx(i) { return X0 + i * CW + CW / 2; }
    return function (t, st) {
      op(g, E(P(st.tl, 0, .5))); op(cible, E(P(st.tl, .3, .5)));
      var q = etat(v, t, v.etats.length), A = q.i ? v.etats[q.i - 1] : v.etats[0], B = v.etats[q.i], u = EIO(P(t, q.ti, .6)), uo = E(P(t, q.ti, .35));
      cases.forEach(function (c, i) {
        var inA = i >= A.g && i <= A.d, inB = i >= B.g && i <= B.d, a = mix(inA ? 1 : .25, inB ? 1 : .25, u);
        op(c.g, a);
        var vert = B.ok && i === B.m, amb = B.m === i && !B.ok && B.m != null;
        c.r.setAttribute("stroke", vert ? C.vert : amb ? C.ambre : C.sa);
        c.r.setAttribute("fill", vert ? "rgba(16,60,44,.95)" : "rgba(18,28,74,.95)");
        c.r.style.filter = vert ? "drop-shadow(0 0 14px " + C.vert + ")" : amb ? "drop-shadow(0 0 8px " + C.ambre + ")" : "";
      });
      var vide = B.g > B.d;
      var yb = Y + CH + 8;
      mg.setAttribute("transform", "translate(" + mix(cx(A.g), cx(B.g), u) + "," + yb + ")");
      md.setAttribute("transform", "translate(" + mix(cx(A.d), cx(B.d), u) + "," + (yb + (vide ? 52 : 0)) + ")");
      op(mg, E(P(st.tl, .5, .4))); op(md, E(P(st.tl, .5, .4)));
      if (B.m != null) { mm.setAttribute("transform", "translate(" + (A.m != null ? mix(cx(A.m), cx(B.m), u) : cx(B.m)) + "," + (Y - 36) + ")"); op(mm, A.m != null ? 1 : u); }
      else op(mm, A.m != null ? 1 - uo : 0);
      var na = A.note || "", nb = B.note || "";
      noteT.textContent = nb; noteT2.textContent = na !== nb ? na : "";
      op(noteT, nb ? (na === nb && q.i ? 1 : u) : 0); op(noteT2, na && na !== nb && q.i ? 1 - uo : 0);
    };
  };

  /* sierpinski : le triangle de Sierpinski ; l'ordre 0 à l'apparition, l'ordre k au repère {id.k} (k = 1 … v.ordre).
     Chaque ordre remplace un triangle par trois triangles deux fois plus petits. */
  SERIE_ILLU.sierpinski = function (s, v) {
    prep();
    var W_ = v.w, H_ = v.h, N = v.ordre || 4, S0 = Math.min(W_ - 40, (H_ - 80) * 2 / Math.sqrt(3)), HT = S0 * Math.sqrt(3) / 2;
    var X0 = (W_ - S0) / 2, Y0 = 20 + HT;   // coin bas gauche
    var G = [];
    for (var k = 0; k <= N; k++) {
      var g = sv("g", {}, s), tris = [[X0, Y0, S0]];
      for (var j = 0; j < k; j++) {
        var nv = [];
        tris.forEach(function (tr_) { var x = tr_[0], y = tr_[1], c = tr_[2] / 2, h = c * Math.sqrt(3) / 2; nv.push([x, y, c], [x + c, y, c], [x + c / 2, y - h, c]); });
        tris = nv;
      }
      var d = tris.map(function (tr_) { var x = tr_[0], y = tr_[1], c = tr_[2]; return "M" + x.toFixed(1) + " " + y.toFixed(1) + " h" + c.toFixed(1) + " l" + (-c / 2).toFixed(1) + " " + (-c * Math.sqrt(3) / 2).toFixed(1) + " Z"; }).join(" ");
      var p = sv("path", { d: d, fill: C.sa, "fill-opacity": .22, stroke: C.sa, "stroke-width": k > 3 ? 1 : 1.8 }, g);
      p.style.filter = "drop-shadow(0 0 5px rgba(79,216,235,.6))";
      G.push({ g: g, n: tris.length });
    }
    var info = texte(s, W_ - 10, 40, "", { c: C.iv, fs: 22, fw: 600, ancre: "end" });
    var info2 = texte(s, W_ - 10, 72, "", { c: C.iv2, fs: 18, ancre: "end" });
    return function (t, st) {
      var q = etat(v, t, N + 1), u = E(P(t, q.ti, .7));
      G.forEach(function (x, k) {
        var a = k === q.i ? (q.i ? u : E(P(st.tl, 0, .6))) : k === q.i - 1 ? 1 - u : 0;
        x.g.style.display = a > 0 ? "" : "none"; op(x.g, a);
      });
      info.textContent = "ordre " + q.i; info2.textContent = G[q.i].n + (G[q.i].n > 1 ? " triangles" : " triangle");
      op(info, E(P(st.tl, .3, .5))); op(info2, E(P(st.tl, .3, .5)));
    };
  };
})();
