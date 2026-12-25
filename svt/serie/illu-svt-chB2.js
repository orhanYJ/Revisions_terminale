/* Vidéo du chapitre B2 de SVT (« Les traces du passé mouvementé de la Terre ») : illustrations propres au chapitre.
   Chargé par svt/serie/svt-chB2.html (generer.py l'ajoute s'il existe), après moteur.js. Chaque illustration :
   SERIE_ILLU.nom = function (svg, v) { … return function (t, st) { … }; } ; rendu fonction pure du temps.
   Étapes calées sur la voix par les repères {id.k} (O.et(v, "k", repli)). Coupes aux couleurs de la légende
   Tectoglob3D (croûte continentale orangée à croix, manteau lithosphérique vert clair, asthénosphère verte),
   failles inverses à triangles posés sur le compartiment chevauchant. Schémas simplifiés, faits pour la vidéo. */
(function () {
  "use strict";
  var O, C, sv, P, E, EIO, EB, op, trace, et;
  function prep() {
    if (O) return;
    O = window.SERIE_OUTILS; C = O.C; sv = O.sv; P = O.P; E = O.E; EIO = O.EIO; EB = O.EB; op = O.op; trace = O.trace; et = O.et;
  }
  window.SERIE_ILLU = window.SERIE_ILLU || {};
  var SERIE_ILLU = window.SERIE_ILLU;
  var TG = { CC: "#F5A77A", CCm: "#B5683F", ML: "#93D35A", MA: "#2E9A40", BAS: "#C2664A", GAB: "#9A5444", SERP: "#4E9C86",
    SED: "#EFE6C6", CARB: "#8fa3b8", DEV: "#d9a46a", JUR: "#e8d9a8", EAU: "#2266B8" };

  function txt(g, x, y, s, o) { o = o || {}; return O.etiquette(g, x, y, s, { fs: o.fs || 24, c: o.c || C.iv, fw: o.fw || 600, ancre: o.ancre }); }
  function apparait(e, t, t0, d) { var p = E(P(t, t0, d || .6)); op(e, p); return p; }
  function motifs(s, id) {
    var d = sv("defs", {}, s);
    var g = sv("pattern", { id: id + "gr", width: 16, height: 16, patternUnits: "userSpaceOnUse" }, d);
    sv("rect", { width: 16, height: 16, fill: TG.CC }, g);
    sv("path", { d: "M4 8h8M8 4v8", stroke: TG.CCm, "stroke-width": 1.6, "stroke-opacity": .75 }, g);
    var p = sv("pattern", { id: id + "pe", width: 14, height: 14, patternUnits: "userSpaceOnUse" }, d);
    sv("rect", { width: 14, height: 14, fill: TG.ML }, p);
    sv("circle", { cx: 4, cy: 4, r: 1.3, fill: "#5E9A2E" }, p); sv("circle", { cx: 11, cy: 10.5, r: 1.3, fill: "#5E9A2E" }, p);
    return { gr: "url(#" + id + "gr)", pe: "url(#" + id + "pe)" };
  }
  // faille inverse / chevauchement : trait clair et triangles posés du côté du compartiment chevauchant (côté gauche de a→b)
  function chevauchement(g, x1, y1, x2, y2, col) {
    col = col || "#f2f5fa";
    var L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, nx = uy, ny = -ux;
    var d = "";
    for (var s = 16; s < L - 10; s += 30) {
      var x = x1 + ux * s, y = y1 + uy * s;
      d += "M" + (x - ux * 6).toFixed(1) + " " + (y - uy * 6).toFixed(1) + "L" + (x + ux * 6).toFixed(1) + " " + (y + uy * 6).toFixed(1) +
        "L" + (x + nx * 9).toFixed(1) + " " + (y + ny * 9).toFixed(1) + "Z";
    }
    var gg = sv("g", {}, g);
    var l = sv("path", { d: "M" + x1 + " " + y1 + "L" + x2 + " " + y2, stroke: col, "stroke-width": 3.2, "stroke-linecap": "round", fill: "none" }, gg);
    var tri = sv("path", { d: d, fill: col }, gg);
    return { g: gg, l: l, tri: tri };
  }

  /* 1 · Deux croûtes, deux âges : {id.1} la croûte océanique (moins de 190 Ma), {id.2} la continentale (plus de 4 Ga), {id.3} la mémoire */
  SERIE_ILLU.b2_ages = function (s, v) {
    prep();
    var W = v.w, g = sv("g", {}, s), x0 = 110, x1 = W - 80, X = function (ma) { return x1 - (x1 - x0) * ma / 4600; };
    var titre = txt(g, W / 2, 56, "L'âge des roches de la croûte, de la formation de la Terre à aujourd'hui", { fs: 26, c: C.sa });
    var axe = sv("line", { x1: x0, y1: 380, x2: x1, y2: 380, stroke: C.iv2, "stroke-width": 2.5 }, g);
    var gr = sv("g", {}, g);
    [[4550, "4,55 Ga"], [4000, "4 Ga"], [3000, "3 Ga"], [2000, "2 Ga"], [1000, "1 Ga"], [0, "aujourd'hui"]].forEach(function (a) {
      sv("line", { x1: X(a[0]), y1: 372, x2: X(a[0]), y2: 388, stroke: C.iv2, "stroke-width": 2 }, gr);
      txt(gr, X(a[0]), 418, a[1], { fs: 20, c: C.iv2, fw: 500 });
    });
    var naiss = txt(g, X(4550), 450, "formation de la Terre", { fs: 18, c: C.iv2, fw: 500, ancre: "start" });
    // croûte océanique : une toute petite barre à droite
    var oc = sv("g", {}, g);
    var bo = sv("rect", { x: X(190), y: 250, width: 0, height: 56, rx: 6, fill: TG.BAS }, oc);
    var lo1 = txt(oc, X(190) - 18, 272, "croûte océanique", { fs: 24, c: "#f0a58f", ancre: "end" });
    var lo2 = txt(oc, X(190) - 18, 300, "pas plus de 180 à 190 millions d'années", { fs: 20, c: C.iv, fw: 500, ancre: "end" });
    var co = sv("g", {}, g);
    var bc = sv("rect", { x: X(4000), y: 130, width: 0, height: 56, rx: 6, fill: TG.CC }, co);
    var lc = txt(co, X(4000) + 20, 118, "croûte continentale : des roches de tous âges, jusqu'à plus de 4 milliards d'années", { fs: 22, c: "#f7c4a4", ancre: "start" });
    var mem = txt(g, W / 2, 222, "Les continents gardent la mémoire que les océans perdent", { fs: 24, c: C.or });
    return function (t, st) {
      apparait(titre, st.tl, 0); trace(axe, P(st.tl, .2, 1)); apparait(gr, st.tl, .8); apparait(naiss, st.tl, 1.2);
      var t1 = et(v, "1", 2), t2 = et(v, "2", 4), t3 = et(v, "3", 6);
      var p1 = EIO(P(t, t1, 1)); bo.setAttribute("width", ((X(0) - X(190)) * p1).toFixed(1)); apparait(lo1, t, t1 + .3); apparait(lo2, t, t1 + .6);
      var p2 = EIO(P(t, t2, 1.6)); bc.setAttribute("width", ((X(0) - X(4000)) * p2).toFixed(1)); apparait(lc, t, t2 + .4);
      apparait(mem, t, t3);
    };
  };

  /* 2 · Les Ardennes : relief aplani, failles inverses empilées en profondeur ; {id.1} les failles, {id.2} Dévonien sur Carbonifère, {id.3} la chaîne disparue */
  SERIE_ILLU.b2_ecors = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), top = 150;
    var ciel = sv("g", {}, g);
    var relief = sv("path", { d: "M60 " + top + " C200 70 300 40 420 60 C520 20 640 40 720 70 C820 50 940 90 1040 " + top, fill: "none", stroke: C.iv2, "stroke-width": 2.5, "stroke-dasharray": "8 8" }, ciel);
    var lrel = txt(ciel, 560, 36, "la chaîne hercynienne, érodée depuis", { fs: 20, c: C.iv2, fw: 500 });
    // bandes : du nord (droite, Carbonifère) au sud (gauche, Dévonien qui chevauche)
    var sol = sv("g", {}, g);
    sv("rect", { x: 60, y: top, width: W - 120, height: H - top - 40, fill: TG.CARB }, sol);
    var nappes = [];
    [[640, "#d9a46a"], [420, "#e3b47e"], [220, "#d29a5e"]].forEach(function (n, k) {
      var x = n[0], pts = "M60 " + top + " L" + x + " " + top + " L" + (x - 260) + " " + (H - 40) + " L60 " + (H - 40) + " Z";
      nappes.push(sv("path", { d: pts, fill: n[1], stroke: "#0b0f14", "stroke-width": 1.5 }, sol));
    });
    var failles = [640, 420, 220].map(function (x) { return chevauchement(g, x - 260, H - 40, x, top); });
    var sol2 = sv("line", { x1: 60, y1: top, x2: W - 60, y2: top, stroke: C.iv, "stroke-width": 3 }, g);
    var alt = txt(g, W - 70, top - 14, "relief actuel : 460 m d'altitude moyenne", { fs: 20, c: C.iv, ancre: "end", fw: 500 });
    var S = txt(g, 80, H - 12, "S", { fs: 22, c: C.iv2 }), N = txt(g, W - 80, H - 12, "N", { fs: 22, c: C.iv2 });
    var lab = sv("g", {}, g);
    txt(lab, 230, 330, "Dévonien", { fs: 26, c: "#1b1208" });
    txt(lab, 840, 330, "Carbonifère", { fs: 26, c: "#122033" });
    var fm = txt(g, 570, 260, "faille du Midi", { fs: 24, c: C.or, ancre: "start" });
    var fl = sv("path", { d: "M565 252 L515 260", stroke: C.or, "stroke-width": 2 }, g);
    return function (t, st) {
      apparait(sol, st.tl, 0, .8); apparait(sol2, st.tl, 0); apparait(alt, st.tl, .6); op(S, E(P(st.tl, .8, .5))); op(N, E(P(st.tl, .8, .5)));
      var t1 = et(v, "1", 2), t2 = et(v, "2", 4), t3 = et(v, "3", 6);
      failles.forEach(function (f, k) { var q = P(t, t1 + k * .5, .9); trace(f.l, q); op(f.tri, E(P(t, t1 + k * .5 + .6, .4))); });
      apparait(fm, t, t1 + 1.6); apparait(fl, t, t1 + 1.6);
      apparait(lab, t, t2);
      var q3 = P(t, t3, 1.6); trace(relief, q3); apparait(lrel, t, t3 + .8);
    };
  };

  /* 3 · La carrière des Moines : {id.1} Carbonifère déposé à plat, {id.2} plissé, {id.3} érodé, {id.4} Jurassique horizontal par-dessus */
  SERIE_ILLU.b2_moines = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), cx = W / 2, base = H - 40, surf = 250;
    var defs = sv("defs", {}, s);
    var clip = sv("clipPath", { id: "b2mClip" }, defs), clipR = sv("path", { d: "" }, clip);
    // couches du Carbonifère (bandes) dans un groupe que l'on fait pivoter
    var carb = sv("g", { "clip-path": "url(#b2mClip)" }, g), rot = sv("g", {}, carb);
    var cols = ["#7f93ab", "#a2b3c6", "#6c819a", "#93a6bc", "#7889a0", "#a9b8c9", "#6d7f96", "#8ea1b7"];
    for (var i = -16; i < 20; i++) sv("rect", { x: -400, y: base - (i + 1) * 30, width: W + 800, height: 30, fill: cols[(i + 16) % 8] }, rot);
    var jur = sv("g", {}, g), jl = [];
    ["#eadcae", "#d8c690", "#e9d9a4", "#d3c08a"].forEach(function (c, k) {
      jl.push(sv("rect", { x: 60, y: surf - (k + 1) * 34, width: W - 120, height: 34, fill: c, stroke: "#6e6345", "stroke-width": 1 }, jur));
    });
    var erosion = sv("line", { x1: 60, y1: surf, x2: W - 60, y2: surf, stroke: C.or, "stroke-width": 3, "stroke-dasharray": "10 7" }, g);
    var lab = [
      txt(g, 80, 70, "1 · Carbonifère inférieur : des couches déposées à plat", { fs: 23, ancre: "start" }),
      txt(g, 80, 70, "2 · L'orogenèse hercynienne les plisse et les incline", { fs: 23, ancre: "start" }),
      txt(g, 80, 70, "3 · L'érosion rabote le relief", { fs: 23, ancre: "start" }),
      txt(g, 80, 70, "4 · La mer jurassique dépose des couches horizontales", { fs: 23, ancre: "start" })];
    var nC = txt(g, W - 90, base - 24, "Carbonifère inférieur, incliné", { fs: 23, c: "#ffffff", fw: 700, ancre: "end" });
    nC.setAttribute("stroke", "#0b0f14"); nC.setAttribute("stroke-width", 4); nC.setAttribute("paint-order", "stroke");
    var nJ = txt(g, cx, surf - 74, "Jurassique, horizontal", { fs: 22, c: "#3b3118" });
    return function (t, st) {
      var t1 = et(v, "1", .5), t2 = et(v, "2", 3), t3 = et(v, "3", 5.5), t4 = et(v, "4", 8);
      var a = -22 * EIO(P(t, t2, 2)), bomb = EIO(P(t, t2, 2)) * (1 - EIO(P(t, t3, 2)));
      rot.setAttribute("transform", "rotate(" + a.toFixed(2) + " " + cx + " " + (base + 40) + ")");
      // surface : à plat au départ (haut des couches), bombée par le plissement, rabotée par l'érosion jusqu'à surf
      var h0 = base - 12 * 30, yhaut = t < t3 ? h0 - 60 * bomb : h0 + (surf - h0) * EIO(P(t, t3, 2));
      var y = Math.max(h0 - 60, Math.min(surf, yhaut)), bumpy = 60 * bomb;
      clipR.setAttribute("d", "M60 " + base + " L60 " + (y + bumpy * .2) + " Q" + cx + " " + (y - bumpy) + " " + (W - 60) + " " + (y + bumpy * .2) + " L" + (W - 60) + " " + base + " Z");
      op(carb, E(P(st.tl, 0, .8)));
      lab.forEach(function (l, k) { var tk = [t1, t2, t3, t4][k], tn = [t2, t3, t4, 1e9][k]; op(l, E(P(t, tk, .5)) * (1 - E(P(t, tn - .3, .4)))); });
      op(erosion, E(P(t, t3 + 1.6, .5)));
      jl.forEach(function (r, k) { op(r, E(P(t, t4 + k * .4, .5))); });
      apparait(nC, t, t2 + 2); apparait(nJ, t, t4 + 1.6);
    };
  };

  /* 4 · La racine crustale : {id.1} croûte moyenne 30 km, {id.2} sous les Alpes, Moho vers 50 km, {id.3} chaîne aplanie (Massif central) */
  SERIE_ILLU.b2_racine = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), m = motifs(s, "b2r"), y0 = 150, k = 5.4;   // 1 km = 5,4 px
    var cols = [[60, 330, "Croûte continentale moyenne", "Moho vers 30 km", 30, 0], [395, 330, "Sous les Alpes", "relief + racine : Moho vers 50 km", 50, 48],
      [730, 330, "Sous le Massif central", "chaîne aplanie : épaisseur presque normale", 32, 6]];
    var blocs = cols.map(function (c, i) {
      var b = sv("g", {}, g), x = c[0], w = c[1], ep = c[4] * k, rel = c[5];
      var crust = sv("path", { d: "M" + x + " " + y0 + " Q" + (x + w / 2) + " " + (y0 - rel) + " " + (x + w) + " " + y0 + " L" + (x + w) + " " + (y0 + 30 * k) +
        " Q" + (x + w / 2) + " " + (y0 + ep + (ep - 30 * k) * .3) + " " + x + " " + (y0 + 30 * k) + " Z", fill: m.gr, stroke: "#0b0f14", "stroke-width": 1.5 }, b);
      sv("rect", { x: x, y: y0 + 30 * k, width: w, height: H - (y0 + 30 * k) - 30, fill: m.pe }, b);
      b.insertBefore(crust.parentNode.lastChild, crust);   // manteau sous la croûte
      var moho = sv("path", { d: "M" + x + " " + (y0 + 30 * k) + " Q" + (x + w / 2) + " " + (y0 + ep + (ep - 30 * k) * .3) + " " + (x + w) + " " + (y0 + 30 * k), fill: "none", stroke: C.el, "stroke-width": 3, "stroke-dasharray": "8 6" }, b);
      txt(b, x + w / 2, 60, c[2], { fs: 23, c: C.sa });
      txt(b, x + w / 2, 92, c[3], { fs: 19, c: C.iv, fw: 500 });
      var mo = txt(b, x + 8, y0 + 30 * k + 26, "Moho", { fs: 20, c: C.el, fw: 700, ancre: "start" });
      mo.setAttribute("stroke", "#0b0f14"); mo.setAttribute("stroke-width", 5); mo.setAttribute("paint-order", "stroke");
      if (i === 1) txt(b, x + w / 2, y0 + 30 * k + 60, "racine crustale", { fs: 22, c: "#3b1d0e" });
      return b;
    });
    var echelle = txt(g, W - 20, H - 8, "épaisseurs à l'échelle, relief exagéré", { fs: 16, c: C.iv2, fw: 500, ancre: "end" });
    return function (t, st) {
      blocs.forEach(function (b, i) { var t0 = et(v, String(i + 1), .5 + i * 2); if (i === 0) t0 = Math.min(t0, v.t0 + .3); var q = apparait(b, t, t0, .8); b.setAttribute("transform", "translate(0," + ((1 - q) * 20).toFixed(1) + ")"); });
      apparait(echelle, st.tl, 1);
    };
  };

  /* 5 · Une série ophiolitique, de bas en haut : {id.1} péridotites serpentinisées, {id.2} gabbros, {id.3} basaltes en coussins, {id.4} sédiments */
  SERIE_ILLU.b2_serie = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), x = 120, w = 260, bas = H - 40;
    var couches = [[150, TG.SERP, "péridotites serpentinisées", "manteau lithosphérique hydraté"],
      [130, TG.GAB, "gabbros", "traversés de filons de dolérite"],
      [100, TG.BAS, "basaltes en coussins", "refroidis brutalement sous l'eau"],
      [50, TG.SED, "sédiments océaniques", "radiolarites"]];
    var y = bas, el = couches.map(function (c, k) {
      var b = sv("g", {}, g); y -= c[0];
      sv("rect", { x: x, y: y, width: w, height: c[0], fill: c[1], stroke: "#0b0f14", "stroke-width": 1.5 }, b);
      if (k === 2) for (var i = 0; i < 9; i++) for (var j = 0; j < 3; j++) sv("ellipse", { cx: x + 18 + i * 29 + (j % 2) * 14, cy: y + 18 + j * 32, rx: 14, ry: 11, fill: "none", stroke: "#7E3A28", "stroke-width": 2 }, b);
      if (k === 1) for (var f = 0; f < 4; f++) sv("line", { x1: x + 30 + f * 60, y1: y + c[0], x2: x + 40 + f * 60, y2: y, stroke: "#c98a72", "stroke-width": 4 }, b);
      if (k === 0) for (var q = 0; q < 6; q++) sv("path", { d: "M" + x + " " + (y + 20 + q * 22) + " q32 -12 65 0 t65 0 t65 0 t65 0", fill: "none", stroke: "#2D6A58", "stroke-width": 2 }, b);
      if (k === 3) for (var r = 0; r < 3; r++) sv("line", { x1: x, y1: y + 12 + r * 14, x2: x + w, y2: y + 12 + r * 14, stroke: "#A89A6A", "stroke-width": 1.5 }, b);
      txt(b, x + w + 30, y + c[0] / 2 - 4, c[2], { fs: 24, ancre: "start" });
      txt(b, x + w + 30, y + c[0] / 2 + 24, c[3], { fs: 19, c: C.iv2, fw: 500, ancre: "start" });
      return b;
    });
    var acc = sv("g", {}, g);
    sv("path", { d: "M" + (x - 20) + " " + (bas - 150) + " V" + (bas - 380) , stroke: C.or, "stroke-width": 3, fill: "none" }, acc);
    txt(acc, x - 34, bas - 265, "croûte océanique", { fs: 20, c: C.or }).setAttribute("transform", "rotate(-90 " + (x - 34) + " " + (bas - 265) + ")");
    var titre = txt(g, W / 2, 40, "Une série ophiolitique complète, de bas en haut", { fs: 24, c: C.sa });
    return function (t, st) {
      apparait(titre, st.tl, 0);
      el.forEach(function (b, k) { var q = apparait(b, t, et(v, String(k + 1), .6 + k * 1.2), .7); b.setAttribute("transform", "translate(0," + ((1 - q) * -24).toFixed(1) + ")"); });
      apparait(acc, t, et(v, "3", 4) + 1);
    };
  };
})();
