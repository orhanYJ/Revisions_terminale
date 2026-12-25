/* Vidéo du chapitre B1 de SVT (« Le temps et les roches ») : illustrations propres au chapitre.
   Chargé par svt/serie/svt-chB1.html (generer.py l'ajoute s'il existe). Chaque illustration : SERIE_ILLU.nom = function (svg, v)
   { … return function (t, st) { … }; } ; rendu fonction pure du temps (t : temps de la vidéo, st.tl : temps depuis l'apparition).
   Étapes calées sur la voix par les repères {id.k} (O.et(v, "k", repli)) ; v.tout = true : tout est affiché d'emblée
   (énoncé d'un exercice). Coupes et colonnes schématiques, faites pour la vidéo. */
(function () {
  "use strict";
  var O, C, sv, P, E, EIO, EB, op, trace, et, alea;
  function prep() {
    if (O) return;
    O = window.SERIE_OUTILS; C = O.C; sv = O.sv; P = O.P; E = O.E; EIO = O.EIO; EB = O.EB; op = O.op; trace = O.trace; et = O.et; alea = O.alea;
  }
  window.SERIE_ILLU = window.SERIE_ILLU || {};
  var SERIE_ILLU = window.SERIE_ILLU;
  var NID = 0;
  // couleurs des roches (lisibles sur la plaque sombre)
  var R = { calc: "#d9c58f", marne: "#8fa4a6", gres: "#c99a5c", schiste: "#6e7c8d", argile: "#a68c72", basalte: "#4b4f5a",
    cendre: "#b9b4ab", molasse: "#9c8466", rudiste: "#c7b27e", fluvio: "#9db07a", carbo: "#8d6f9c", jura: "#e0cf98", olivine: "#a6cf4e",
    sed: "#c8a874" };

  function txt(g, x, y, s, o) { o = o || {}; return O.etiquette(g, x, y, s, { fs: o.fs || 24, c: o.c || C.iv, fw: o.fw || 600, ancre: o.ancre, cls: o.cls || "" }); }
  function apparait(e, t, t0, d) { var p = E(P(t, t0, d || .6)); op(e, p); return p; }
  function decale(e, p, dy) { e.setAttribute("transform", "translate(0," + ((1 - p) * (dy || 14)).toFixed(1) + ")"); }
  function etape(v, k, repli) { return v.tout ? v.t0 - 20 : et(v, k, repli); }
  function clip(s, d) {
    var id = "b1c" + (++NID), cp = sv("clipPath", { id: id }, s);
    sv("path", { d: d }, cp);
    return "url(#" + id + ")";
  }
  // flèche droite (chemin + pointe)
  function fleche(g, x1, y1, x2, y2, col, ep) {
    var d = "M" + x1 + " " + y1 + " L" + x2 + " " + y2, ux = x2 - x1, uy = y2 - y1, n = Math.hypot(ux, uy) || 1;
    ux /= n; uy /= n;
    var p = sv("path", { d: d, fill: "none", stroke: col, "stroke-width": ep || 3, "stroke-linecap": "round" }, g);
    var k = 15, l = 8, px = -uy, py = ux;
    var tri = sv("path", { d: "M" + (x2 + ux * 3) + " " + (y2 + uy * 3) + " L" + (x2 - ux * k + px * l) + " " + (y2 - uy * k + py * l) + " L" + (x2 - ux * k - px * l) + " " + (y2 - uy * k - py * l) + " Z", fill: col }, g);
    return function (q) { trace(p, q); op(tri, q > .97 ? 1 : 0); };
  }
  // petite ammonite (spirale côtelée)
  function ammonite(g, x, y, r, col) {
    var a = sv("g", { transform: "translate(" + x + "," + y + ")" }, g), d = "";
    for (var i = 0; i <= 60; i++) { var th = i * .3, rr = r * Math.exp(-0.085 * (60 - i)) ; d += (i ? " L" : "M") + (rr * Math.cos(th)).toFixed(1) + " " + (rr * Math.sin(th)).toFixed(1); }
    sv("circle", { cx: 0, cy: 0, r: r, fill: "rgba(0,0,0,.25)", stroke: col, "stroke-width": 2.4 }, a);
    sv("path", { d: d, fill: "none", stroke: col, "stroke-width": 1.8 }, a);
    return a;
  }
  // un foraminifère schématique (forme selon le type)
  function foram(g, x, y, r, type, col) {
    var f = sv("g", { transform: "translate(" + x + "," + y + ")" }, g);
    if (type === 0) { // test en chapelet de loges (type Crétacé)
      [[0, 0, 1], [r * .9, -r * .3, .8], [r * 1.6, -r * .9, .62], [r * 1.9, -r * 1.7, .48]].forEach(function (c) { sv("circle", { cx: c[0], cy: c[1], r: r * c[2], fill: "rgba(0,0,0,.2)", stroke: col, "stroke-width": 2 }, f); });
    } else { // petites loges en trèfle (type Paléocène)
      [[0, 0], [r * .7, r * .2], [r * .25, -r * .65]].forEach(function (c) { sv("circle", { cx: c[0], cy: c[1], r: r * .5, fill: "rgba(0,0,0,.2)", stroke: col, "stroke-width": 2 }, f); });
    }
    return f;
  }

  /* 1 · Le basalte à olivine (principe d'inclusion) : {id.1} l'olivine cristallise vers 1 200 °C,
     {id.2} la matrice de microlithes vers 800 °C, {id.3} conclusion */
  SERIE_ILLU.b1_olivine = function (s, v) {
    prep();
    var W = v.w, H = v.h, cx = 290, cy = H / 2, r = 200, g = sv("g", {}, s);
    var cp = clip(s, "M" + (cx - r) + " " + cy + " a" + r + " " + r + " 0 1 0 " + (2 * r) + " 0 a" + r + " " + r + " 0 1 0 " + (-2 * r) + " 0");
    var lame = sv("g", { "clip-path": cp }, g);
    var magma = sv("rect", { x: cx - r, y: cy - r, width: 2 * r, height: 2 * r, fill: "#b4452b" }, lame);
    var mat = sv("rect", { x: cx - r, y: cy - r, width: 2 * r, height: 2 * r, fill: "#3b3f47" }, lame);
    var micro = sv("g", {}, lame);
    for (var i = 0; i < 230; i++) {
      var mx = cx - r + alea(i) * 2 * r, my = cy - r + alea(i + 300) * 2 * r, an = alea(i + 600) * 180;
      sv("rect", { x: mx, y: my, width: 13, height: 3, fill: "#c9cdd2", opacity: .75, transform: "rotate(" + an.toFixed(0) + " " + mx.toFixed(1) + " " + my.toFixed(1) + ")" }, micro);
    }
    var oli = sv("g", {}, lame);
    [[-90, -80, 34], [60, -110, 26], [100, 40, 38], [-40, 90, 30], [-120, 30, 22], [20, -20, 24], [140, -40, 18]].forEach(function (c, k) {
      var x = cx + c[0], y = cy + c[1], a = c[2], d = "";
      for (var j = 0; j < 6; j++) { var th = j * Math.PI / 3 + k * .4, rr = a * (j % 2 ? .82 : 1); d += (j ? " L" : "M") + (x + rr * Math.cos(th) * 1.25).toFixed(1) + " " + (y + rr * Math.sin(th)).toFixed(1); }
      sv("path", { d: d + " Z", fill: R.olivine, stroke: "#5d7f22", "stroke-width": 2 }, oli);
    });
    sv("circle", { cx: cx, cy: cy, r: r, fill: "none", stroke: C.iv2, "stroke-width": 3 }, g);
    var tit = txt(g, cx, cy + r + 34, "un basalte à olivine (vu au microscope)", { fs: 22, c: C.iv2 });
    var lMag = txt(g, cx, cy + 8, "magma liquide", { fs: 30, c: "#ffe3c8", fw: 700 });
    var ax = 640, l1 = sv("g", {}, g), l2 = sv("g", {}, g), l3 = sv("g", {}, g);
    var th = sv("g", {}, g);
    sv("rect", { x: ax - 12, y: 70, width: 24, height: 330, rx: 12, fill: "none", stroke: C.iv2, "stroke-width": 2.5 }, th);
    var merc = sv("rect", { x: ax - 6, y: 76, width: 12, height: 318, rx: 6, fill: C.ca }, th);
    txt(th, ax, 50, "refroidissement", { fs: 21, c: C.iv2 });
    sv("line", { x1: ax + 16, x2: ax + 40, y1: 110, y2: 110, stroke: R.olivine, "stroke-width": 3 }, l1);
    txt(l1, ax + 52, 104, "≈ 1 200 °C", { fs: 30, c: R.olivine, ancre: "start", fw: 700 });
    txt(l1, ax + 52, 140, "l'olivine cristallise d'abord", { fs: 25, ancre: "start" });
    sv("line", { x1: ax + 16, x2: ax + 40, y1: 300, y2: 300, stroke: "#c9cdd2", "stroke-width": 3 }, l2);
    txt(l2, ax + 52, 294, "≈ 800 °C", { fs: 30, c: "#dfe3e6", ancre: "start", fw: 700 });
    txt(l2, ax + 52, 330, "puis les microlithes de la matrice", { fs: 25, ancre: "start" });
    txt(l3, 640 + 180, 430, "Le contenu est plus ancien que le contenant", { fs: 26, c: C.sa, fw: 700 });
    return function (t, st) {
      var t1 = etape(v, "1", 1), t2 = etape(v, "2", 4), t3 = etape(v, "3", 7);
      op(magma, E(P(st.tl, 0, .6))); apparait(tit, st.tl, .3);
      op(lMag, E(P(st.tl, .2, .6)) * (1 - E(P(t, t1 - .6, .6))));
      var po = E(P(t, t1, 1.2)); op(oli, po); oli.setAttribute("transform", "translate(" + cx + "," + cy + ") scale(" + (0.4 + 0.6 * po).toFixed(3) + ") translate(" + (-cx) + "," + (-cy) + ")");
      var pm = E(P(t, t2, 1.4)); op(mat, pm); op(micro, pm);
      var fr = P(t, t1 - .5, 1) * .2 + P(t, t2, 1.4) * .5; merc.setAttribute("y", 76 + 318 * fr); merc.setAttribute("height", 318 * (1 - fr));
      merc.setAttribute("fill", pm > .5 ? C.te : C.ca);
      apparait(th, st.tl, .2); apparait(l1, t, t1 + .3); apparait(l2, t, t2 + .3); decale(l3, apparait(l3, t, t3), 12);
    };
  };

  /* 2 · Une discordance (carrière des Moines) : {id.1} dépôt de la série inférieure, {id.2} déformation,
     {id.3} érosion, {id.4} dépôt de la série supérieure, {id.5} la lacune */
  SERIE_ILLU.b1_moines = function (s, v) {
    prep();
    var W = v.w, H = v.h, x0 = 60, x1 = 760, yS = 250, yB = 460, g = sv("g", {}, s);
    var cpBas = sv("clipPath", { id: "b1c" + (++NID) }, s), rBas = sv("rect", { x: x0, y: 60, width: x1 - x0, height: yB - 60 }, cpBas);
    var bas = sv("g", { "clip-path": "url(#b1c" + NID + ")" }, g), pli = sv("g", {}, bas);
    var cols = [R.carbo, "#a487b0", "#7a5f88", "#b39cc0", "#6d557a", "#9c82aa", "#83698f"];
    for (var i = 0; i < 26; i++) sv("rect", { x: x0 - 300, y: -40 + i * 30, width: x1 - x0 + 600, height: 30, fill: cols[i % cols.length], stroke: "rgba(0,0,0,.35)", "stroke-width": 1 }, pli);
    var haut = sv("g", {}, g), hcols = [R.jura, "#cdbb85", "#e8dbad", "#d2c08b"];
    for (var j = 0; j < 4; j++) sv("rect", { x: x0, y: yS - 46 * (j + 1), width: x1 - x0, height: 46, fill: hcols[j], stroke: "rgba(0,0,0,.3)", "stroke-width": 1 }, haut);
    var surf = sv("path", { d: "M" + x0 + " " + yS + " C" + (x0 + 200) + " " + (yS - 6) + " " + (x0 + 450) + " " + (yS + 7) + " " + x1 + " " + yS, fill: "none", stroke: C.or, "stroke-width": 4, "stroke-dasharray": "10 7" }, g);
    var cadre = sv("rect", { x: x0, y: 60, width: x1 - x0, height: yB - 60, fill: "none", stroke: C.iv2, "stroke-width": 2 }, g);
    var lJ = txt(g, x1 + 24, yS - 90, "Jurassique", { fs: 27, ancre: "start", c: R.jura, fw: 700 });
    var lJ2 = txt(g, x1 + 24, yS - 60, "couches horizontales", { fs: 22, ancre: "start", c: C.iv2 });
    var lC = txt(g, x1 + 24, yS + 90, "Carbonifère inférieur", { fs: 27, ancre: "start", c: "#c3a6d1", fw: 700 });
    var lC2 = txt(g, x1 + 24, yS + 120, "couches inclinées", { fs: 22, ancre: "start", c: C.iv2 });
    var lS = txt(g, x1 + 24, yS + 8, "surface d'érosion", { fs: 22, ancre: "start", c: C.or });
    var lac = sv("g", {}, g);
    sv("rect", { x: x1 + 14, y: 382, width: 310, height: 78, rx: 12, fill: "rgba(255,107,91,.14)", stroke: C.ca, "stroke-width": 2 }, lac);
    txt(lac, x1 + 169, 414, "LACUNE", { fs: 25, c: C.ca, fw: 800 });
    txt(lac, x1 + 169, 444, "plus de 100 Ma manquent", { fs: 22, c: C.iv });
    return function (t, st) {
      var t1 = etape(v, "1", .3), t2 = etape(v, "2", 3), t3 = etape(v, "3", 6), t4 = etape(v, "4", 9), t5 = etape(v, "5", 12);
      var pd = E(P(t, t1, 1.2)); op(pli, pd);
      var ang = -22 * EIO(P(t, t2, 2));
      pli.setAttribute("transform", "rotate(" + ang.toFixed(2) + " " + ((x0 + x1) / 2) + " 330)");
      var pe = EIO(P(t, t3, 1.8)); rBas.setAttribute("y", 60 + (yS - 60) * pe); rBas.setAttribute("height", yB - 60 - (yS - 60) * pe);
      op(surf, E(P(t, t3 + 1.2, .6))); apparait(lS, t, t3 + 1.4);
      op(haut, E(P(t, t4, 1))); haut.setAttribute("transform", "translate(0," + (-20 * (1 - E(P(t, t4, 1)))).toFixed(1) + ")");
      apparait(cadre, st.tl, 0); apparait(lC, t, t1 + .4); apparait(lC2, t, t2 + 1); apparait(lJ, t, t4 + .4); apparait(lJ2, t, t4 + .7);
      apparait(lac, t, t5);
    };
  };

  /* 3 · Corrélation par les ammonites (Lyme Regis et Robin Hood's Bay) : {id.1} deux colonnes, deux roches,
     {id.2} les mêmes ammonites, {id.3} les niveaux de même âge reliés, {id.4} les plésiosaures */
  SERIE_ILLU.b1_correl = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), XA = 260, XB = 840, lw = 150, top = 80, h = 360;
    var colA = sv("g", {}, g), colB = sv("g", {}, g);
    for (var i = 0; i < 12; i++) {
      sv("rect", { x: XA - lw / 2, y: top + i * h / 12, width: lw, height: h / 12, fill: i % 2 ? R.marne : R.calc, stroke: "rgba(0,0,0,.3)" }, colA);
      sv("rect", { x: XB - lw / 2, y: top + i * h / 12, width: lw, height: h / 12, fill: i % 3 === 1 ? R.gres : R.schiste, stroke: "rgba(0,0,0,.3)" }, colB);
    }
    txt(colA, XA, 50, "Lyme Regis (sud)", { fs: 27, fw: 700 }); txt(colA, XA, top + h + 36, "marnes et calcaires", { fs: 22, c: C.iv2 });
    txt(colB, XB, 50, "Robin Hood's Bay (nord-est)", { fs: 27, fw: 700 }); txt(colB, XB, top + h + 36, "schistes et grès", { fs: 22, c: C.iv2 });
    var dist = txt(g, (XA + XB) / 2, 50, "plus de 400 km", { fs: 22, c: C.or });
    var niv = [[110, C.sa, "espèce 3"], [230, C.te, "espèce 2"], [350, C.ca, "espèce 1"]], ams = [], lignes = [], noms = [];
    niv.forEach(function (n, k) {
      var a = sv("g", {}, g);
      ammonite(a, XA, top + n[0] - 30, 17, n[1]); ammonite(a, XB, top + n[0] - 30, 17, n[1]);
      ams.push(a);
      lignes.push(sv("path", { d: "M" + (XA + lw / 2 + 6) + " " + (top + n[0] - 30) + " L" + (XB - lw / 2 - 6) + " " + (top + n[0] - 30), stroke: n[1], "stroke-width": 3, "stroke-dasharray": "10 8", fill: "none" }, g));
      noms.push(txt(g, (XA + XB) / 2, top + n[0] - 40, "même ammonite = même âge", { fs: 21, c: n[1] }));
    });
    var ples = sv("g", {}, g);
    txt(ples, (XA + XB) / 2, top + h + 82, "Les plésiosaures : trop rares, trop localisés pour dater", { fs: 24, c: C.ca, fw: 700 });
    return function (t, st) {
      var t1 = etape(v, "1", .2), t2 = etape(v, "2", 3), t3 = etape(v, "3", 6), t4 = etape(v, "4", 9);
      decale(colA, apparait(colA, t, t1), 20); decale(colB, apparait(colB, t, t1 + .3), 20); apparait(dist, t, t1 + .8);
      ams.forEach(function (a, k) { var q = EB(P(t, t2 + k * .35, .6)); op(a, E(P(t, t2 + k * .35, .4))); });
      lignes.forEach(function (l, k) { trace(l, EIO(P(t, t3 + k * .4, .9))); apparait(noms[k], t, t3 + k * .4 + .6); });
      apparait(ples, t, t4);
    };
  };

  /* 4 · Une coupe de Provence : {id.1} calcaires à rudistes déposés puis plissés, {id.2} surface d'érosion (discordance),
     {id.3} dépôts fluvio-lacustres, {id.4} calcaires et grès, {id.5} calcaires et molasse, {id.6} faille inverse.
     v.tout : coupe finie, sans légende des étapes (énoncé). */
  SERIE_ILLU.b1_provence = function (s, v) {
    prep();
    var W = v.w, H = v.h, x0 = 40, x1 = 720, yE = 250, base = 470, g = sv("g", {}, s);
    var cadreClip = clip(s, "M" + x0 + " 30 H" + x1 + " V" + base + " H" + x0 + " Z");
    var monde = sv("g", { "clip-path": cadreClip }, g);
    // faille inverse : plan qui plonge vers la gauche, de (fx0, 30) à (fx1, base) ; compartiment de gauche (au-dessus du plan) remonté
    var fx0 = 520, fx1 = 410, rej = 34;
    var cpG = clip(s, "M-200 -200 L" + (fx0 + (fx0 - fx1) * 2) + " -200 L" + fx0 + " 30 L" + fx1 + " " + base + " L" + (fx1 - (fx0 - fx1) * 3) + " 900 L-200 900 Z");
    var cpD = clip(s, "M2000 -200 L" + (fx0 + (fx0 - fx1) * 2) + " -200 L" + fx0 + " 30 L" + fx1 + " " + base + " L" + (fx1 - (fx0 - fx1) * 3) + " 900 L2000 900 Z");
    var gG = sv("g", { "clip-path": cpG }, monde), gD = sv("g", { "clip-path": cpD }, monde);
    var depl = sv("g", {}, gG);
    var couches = [];
    function pile(par) {
      var o = {};
      // série plissée (calcaires à rudistes), tronquée par la surface d'érosion
      var cpE = clip(s, "M-300 " + yE + " H1300 V1200 H-300 Z");
      var avant = sv("g", {}, par), plis = sv("g", {}, avant), tronc = sv("g", { "clip-path": cpE }, par);
      function bande(gg, k) {
        var d = "", d2 = "";
        for (var x = -100; x <= 900; x += 10) {
          var y = 180 + k * 46 - 120 * Math.cos((x - 300) / 210) * .9;
          d += (x === -100 ? "M" : " L") + x + " " + y.toFixed(1);
        }
        for (var x2 = 900; x2 >= -100; x2 -= 10) {
          var y2 = 180 + (k + 1) * 46 - 120 * Math.cos((x2 - 300) / 210) * .9;
          d += " L" + x2 + " " + y2.toFixed(1);
        }
        return sv("path", { d: d + " Z", fill: k % 2 ? R.rudiste : "#a89463", stroke: "rgba(0,0,0,.35)", "stroke-width": 1 }, gg);
      }
      for (var k = -2; k < 8; k++) { bande(plis, k); bande(tronc, k); }
      o.plis = plis; o.tronc = tronc; o.avant = avant;
      o.surf = sv("path", { d: "M-300 " + yE + " H1300", stroke: C.or, "stroke-width": 4, "stroke-dasharray": "10 7", fill: "none" }, par);
      var dep = [[R.fluvio, 50], [R.gres, 60], [R.molasse, 70]];
      o.dep = dep.map(function (d, i) {
        var y = yE - dep.slice(0, i + 1).reduce(function (a, b) { return a + b[1]; }, 0);
        var r = sv("rect", { x: -300, y: y, width: 1600, height: d[1], fill: d[0], stroke: "rgba(0,0,0,.3)", "stroke-width": 1 }, par);
        if (i === 2) for (var q = 0; q < 40; q++) sv("circle", { cx: x0 + alea(q) * (x1 - x0), cy: y + 8 + alea(q + 50) * (d[1] - 16), r: 2.2, fill: "rgba(0,0,0,.25)" }, par);
        return r;
      });
      return o;
    }
    var PG = pile(depl), PD = pile(gD);
    var faille = sv("path", { d: "M" + fx0 + " 30 L" + fx1 + " " + base, stroke: C.ca, "stroke-width": 5, fill: "none" }, monde);
    var demi = sv("g", {}, monde);
    sv("path", { d: "M" + (fx0 - 105) + " 330 l0 -46 m-10 14 l10 -14 l10 14", stroke: C.ca, "stroke-width": 3.5, fill: "none", "stroke-linecap": "round" }, demi);
    sv("path", { d: "M" + (fx0 - 30) + " 300 l0 46 m-10 -14 l10 14 l10 -14", stroke: C.ca, "stroke-width": 3.5, fill: "none", "stroke-linecap": "round" }, demi);
    sv("rect", { x: x0, y: 30, width: x1 - x0, height: base - 30, fill: "none", stroke: C.iv2, "stroke-width": 2 }, g);
    // légende (noms des couches) à droite
    var L = [["calcaires à rudistes", "#c7b27e"], ["surface d'érosion", C.or], ["dépôts fluvio-lacustres", R.fluvio], ["calcaires et grès", R.gres], ["calcaires et molasse", R.molasse], ["faille inverse", C.ca]];
    var leg = L.map(function (l, k) {
      var e = sv("g", {}, g);
      var yy = [400, 330, 270, 210, 150, 80][k];
      sv("rect", { x: x1 + 30, y: yy - 18, width: 26, height: 26, rx: 4, fill: l[1] }, e);
      txt(e, x1 + 68, yy + 3, l[0], { fs: 23, ancre: "start" });
      var n = txt(e, x1 + 330, yy + 3, String(k + 1), { fs: 24, c: C.sa, fw: 800 });
      return { e: e, n: n };
    });
    return function (t, st) {
      var T = [1, 2, 3, 4, 5, 6].map(function (k) { return etape(v, String(k), k * 2.5); });
      [PG, PD].forEach(function (p) {
        op(p.avant, (1 - E(P(t, T[1], 1))) * E(P(t, T[0], .7))); op(p.tronc, E(P(t, T[1], 1)));
        op(p.surf, E(P(t, T[1] + .4, .6)));
        p.dep.forEach(function (d, i) { op(d, E(P(t, T[2 + i], .8))); });
      });
      var pf = EIO(P(t, T[5], 1.4)); op(faille, E(P(t, T[5], .5))); op(demi, E(P(t, T[5] + .9, .5)));
      depl.setAttribute("transform", "translate(" + (rej * .25 * pf).toFixed(1) + "," + (-rej * pf).toFixed(1) + ")");
      leg.forEach(function (l, k) { apparait(l.e, t, T[k]); op(l.n, v.tout ? 0 : 1); });
    };
  };

  /* 5 · Le calcaire de Paris : durées d'existence de trois groupes de foraminifères (schématiques) ;
     {id.1} milioles, {id.2} nummulites, {id.3} alvéolines, {id.4} l'intervalle commun */
  SERIE_ILLU.b1_paris = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), xa = 80, xb = W - 60;
    var axe = fleche(g, xa, 420, xb, 420, C.iv2, 3);
    var l1 = txt(g, xa, 455, "plus ancien", { fs: 21, c: C.iv2, ancre: "start" }), l2 = txt(g, xb, 455, "plus récent", { fs: 21, c: C.iv2, ancre: "end" });
    var B = [["milioles", 100, 1000, C.te, 110], ["nummulites", 470, 800, C.or, 200], ["alvéolines", 520, 760, C.sa, 290]];
    var band = sv("g", {}, g);
    sv("rect", { x: 520, y: 70, width: 240, height: 335, fill: "rgba(183,217,76,.13)", stroke: C.sa, "stroke-width": 2, "stroke-dasharray": "8 6" }, band);
    txt(band, 640, 58, "intervalle commun : le Paléogène", { fs: 24, c: C.sa, fw: 700 });
    var bars = B.map(function (b) {
      var e = sv("g", {}, g);
      var r = sv("rect", { x: b[1], y: b[4] + 20, width: 0, height: 30, rx: 15, fill: b[3] }, e);
      var lb = txt(e, b[1] - 14, b[4] + 43, b[0], { fs: 26, ancre: "end", fw: 700, c: b[3] });
      if (b[0] === "milioles") lb.setAttribute("x", b[1] + 10), lb.setAttribute("y", b[4 ] + 8), lb.setAttribute("text-anchor", "start");
      return { e: e, r: r, b: b };
    });
    var sch = txt(g, W - 70, 40, "durées schématiques", { fs: 18, c: C.iv2, ancre: "end" });
    return function (t, st) {
      axe(E(P(st.tl, 0, .8))); apparait(l1, st.tl, .5); apparait(l2, st.tl, .5); apparait(sch, st.tl, .6);
      bars.forEach(function (x, k) {
        var tk = etape(v, String(k + 1), 1 + k * 1.2), q = EIO(P(t, tk, 1.1));
        op(x.e, E(P(t, tk, .3))); x.r.setAttribute("width", ((x.b[2] - x.b[1]) * q).toFixed(1));
      });
      apparait(band, t, etape(v, "4", 5));
    };
  };

  /* 6 · La limite Crétacé–Paléocène à Bidart, et au Mexique : {id.1} la falaise, {id.2} les foraminifères du Crétacé,
     {id.3} la limite, {id.4} ceux du Paléocène, {id.5} le Mexique */
  SERIE_ILLU.b1_bidart = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), x = 175, lw = 200, top = 60, yL = 250, bot = 460;
    var col = sv("g", {}, g);
    for (var i = 0; i < 5; i++) sv("rect", { x: x, y: top + i * (yL - top) / 5, width: lw, height: (yL - top) / 5, fill: i % 2 ? "#d7c89c" : R.calc, stroke: "rgba(0,0,0,.3)" }, col);
    for (var j = 0; j < 6; j++) sv("rect", { x: x, y: yL + j * (bot - yL) / 6, width: lw, height: (bot - yL) / 6, fill: j % 2 ? "#7f9597" : R.marne, stroke: "rgba(0,0,0,.3)" }, col);
    txt(col, x + lw / 2, 40, "Bidart", { fs: 28, fw: 700 });
    var ePal = txt(g, x - 14, 150, "Danien", { fs: 22, ancre: "end", c: C.iv2 }), eCre = txt(g, x - 14, 360, "Maastrichtien", { fs: 22, ancre: "end", c: C.iv2 });
    var lPal = txt(g, x + lw + 22, 120, "calcaires du Danien", { fs: 23, ancre: "start", fw: 700, c: R.calc });
    var lPal2 = txt(g, x + lw + 22, 148, "premier étage du Paléocène", { fs: 20, ancre: "start", c: C.iv2 });
    var lCre = txt(g, x + lw + 22, 330, "marnes du Maastrichtien", { fs: 23, ancre: "start", fw: 700, c: R.marne });
    var lCre2 = txt(g, x + lw + 22, 358, "dernier étage du Crétacé", { fs: 20, ancre: "start", c: C.iv2 });
    var fC = sv("g", {}, g), fP = sv("g", {}, g);
    for (var a = 0; a < 7; a++) foram(fC, x + 30 + alea(a) * 150, yL + 30 + alea(a + 9) * 170, 9, 0, "#ffe6a8");
    for (var b = 0; b < 8; b++) foram(fP, x + 30 + alea(b + 40) * 160, top + 25 + alea(b + 60) * 150, 9, 1, "#2b3a2e");
    var nC = txt(g, x + lw + 22, 400, "Globotruncana, Rugoglobigerina, Heterohelix…", { fs: 20, ancre: "start", c: "#ffe6a8" });
    var nP = txt(g, x + lw + 22, 190, "P. eugubina, G. daubjergensis, Subbotina", { fs: 20, ancre: "start", c: C.sa });
    var lim = sv("path", { d: "M" + (x - 30) + " " + yL + " H" + (x + lw + 12), stroke: C.ca, "stroke-width": 5 }, g);
    var limT = txt(g, x + lw + 22, yL + 8, "limite Crétacé–Paléocène", { fs: 23, ancre: "start", c: C.ca, fw: 800 });
    var mex = sv("g", {}, g), mx = 880;
    sv("rect", { x: mx, y: 110, width: 140, height: 100, fill: R.calc, stroke: "rgba(0,0,0,.3)" }, mex);
    sv("rect", { x: mx, y: 210, width: 140, height: 46, fill: R.argile, stroke: C.ca, "stroke-width": 2 }, mex);
    sv("rect", { x: mx, y: 256, width: 140, height: 120, fill: R.marne, stroke: "rgba(0,0,0,.3)" }, mex);
    for (var c = 0; c < 4; c++) { foram(mex, mx + 25 + c * 30, 150 + (c % 2) * 25, 7, 1, "#2b3a2e"); foram(mex, mx + 20 + c * 30, 300 + (c % 2) * 30, 7, 0, "#ffe6a8"); }
    txt(mex, mx + 70, 80, "Mexique", { fs: 28, fw: 700 });
    txt(mex, mx + 70, 410, "≈ 50 cm d'argile", { fs: 21, c: R.argile, fw: 700 });
    txt(mex, mx + 70, 436, "sans aucun foraminifère", { fs: 21, c: C.iv2 });
    return function (t, st) {
      var T = [1, 2, 3, 4, 5].map(function (k) { return etape(v, String(k), k * 2.4); });
      decale(col, apparait(col, t, T[0]), 16); apparait(ePal, t, T[0] + .5); apparait(eCre, t, T[0] + .5);
      apparait(lCre, t, T[1]); apparait(lCre2, t, T[1] + .2); apparait(nC, t, T[1] + .5);
      op(fC, E(P(t, T[1], .7)) * (1 - .55 * E(P(t, T[2] + .6, .8))));
      trace(lim, EIO(P(t, T[2], .8))); apparait(limT, t, T[2] + .4);
      apparait(fP, t, T[3]); apparait(lPal, t, T[3]); apparait(lPal2, t, T[3] + .2); apparait(nP, t, T[3] + .5);
      decale(mex, apparait(mex, t, T[4]), 16);
    };
  };

  /* 7 · L'échelle des temps géologiques (durées non proportionnelles) : {id.1} à {id.4} les ères, de la plus ancienne
     à la plus récente, {id.5} le Quaternaire, {id.6} les deux grandes crises */
  SERIE_ILLU.b1_echelle = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), y = 170, hh = 90;
    var E_ = [
      ["Précambrien", "Hadéen · Archéen · Protérozoïque", 40, 380, "#6d6a8a", "4,55 Ga"],
      ["Primaire", "du Cambrien au Permien", 380, 700, "#5c8f6a", "539 Ma"],
      ["Secondaire", "Trias · Jurassique · Crétacé", 700, 930, "#3f8db0", "252 Ma"],
      ["Tertiaire", "Paléogène · Néogène", 930, 1080, "#c9944a", "66 Ma"]];
    var eres = E_.map(function (e) {
      var gg = sv("g", {}, g);
      sv("rect", { x: e[2], y: y, width: e[3] - e[2], height: hh, fill: e[4], stroke: "#0d1a13", "stroke-width": 3 }, gg);
      txt(gg, (e[2] + e[3]) / 2, y + 40, e[0], { fs: 27, fw: 800, c: "#fff" });
      var sous = txt(gg, (e[2] + e[3]) / 2, y + 72, e[1], { fs: 15, c: "rgba(255,255,255,.88)" });
      sv("line", { x1: e[2], x2: e[2], y1: y - 34, y2: y + hh + 8, stroke: C.iv, "stroke-width": 2 }, gg);
      txt(gg, e[2] + (e[2] < 60 ? 10 : 0), y - 44, e[5], { fs: 24, fw: 700, c: C.or, ancre: e[2] < 60 ? "start" : "middle" });
      return gg;
    });
    var q = sv("g", {}, g);
    sv("rect", { x: 1080, y: y, width: 40, height: hh, fill: "#d9d06a", stroke: "#0d1a13", "stroke-width": 3 }, q);
    sv("line", { x1: 1080, x2: 1080, y1: y - 34, y2: y + hh + 8, stroke: C.iv, "stroke-width": 2 }, q);
    txt(q, 1080, y - 44, "2,6 Ma", { fs: 22, fw: 700, c: C.or });
    txt(q, 1100, y + hh + 34, "Quaternaire", { fs: 19, c: "#d9d06a", ancre: "end" });
    var cr = sv("g", {}, g);
    [[700, "crise de la fin du Permien", "la plus grande extinction connue"], [930, "crise Crétacé–Paléogène", "ammonites, dinosaures non aviens"]].forEach(function (c, k) {
      var x = c[0], yy = y + hh + 70 + k * 92;
      sv("path", { d: "M" + x + " " + (y + hh + 6) + " V" + (yy - 22), stroke: C.ca, "stroke-width": 3, "stroke-dasharray": "6 5" }, cr);
      sv("circle", { cx: x, cy: y + hh / 2, r: 12, fill: C.ca, stroke: "#0d1a13", "stroke-width": 2 }, cr);
      txt(cr, x, yy, c[1], { fs: 23, c: C.ca, fw: 800 });
      txt(cr, x, yy + 28, c[2], { fs: 20, c: C.iv2 });
    });
    var nb = txt(g, W / 2, H - 18, "durées non proportionnelles", { fs: 18, c: C.iv2 });
    return function (t, st) {
      eres.forEach(function (e, k) { decale(e, apparait(e, t, etape(v, String(k + 1), .5 + k * 1.2)), 18); });
      decale(q, apparait(q, t, etape(v, "5", 5.5)), 18);
      apparait(cr, t, etape(v, "6", 7)); apparait(nb, st.tl, 1);
    };
  };

  /* 8 · Le granite de Carion : chaque minéral se ferme à sa température, donc à son heure ; {id.1} à {id.4} zircon,
     hornblende, biotite, feldspath potassique ; {id.5} 65 millions d'années de refroidissement (courbe schématique) */
  SERIE_ILLU.b1_carion = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", {}, s), xa = 110, xb = W - 70, ya = 372, yt = 50;
    function X(ma) { return xa + (545 - ma) / (545 - 455) * (xb - xa); }
    var axe = fleche(g, xa, ya, xb, ya, C.iv2, 3), axeY = fleche(g, xa, ya, xa, yt, C.iv2, 3);
    var lx = txt(g, xb, ya + 66, "âge (millions d'années)", { fs: 20, c: C.iv2, ancre: "end" });
    var ly = txt(g, xa + 14, yt + 4, "température (schématique)", { fs: 20, c: C.iv2, ancre: "start" });
    var gr = sv("g", {}, g);
    [540, 520, 500, 480, 460].forEach(function (m) { sv("line", { x1: X(m), x2: X(m), y1: ya, y2: ya + 8, stroke: C.iv2, "stroke-width": 2 }, gr); txt(gr, X(m), ya + 34, String(m), { fs: 20, c: C.iv2 }); });
    function T(ma) { return yt + 40 + (ya - yt - 70) * (1 - Math.exp(-(540 - ma) / 30)) / (1 - Math.exp(-85 / 30)); }
    var d = ""; for (var m = 540; m >= 455; m -= 1) d += (m === 540 ? "M" : " L") + X(m).toFixed(1) + " " + T(m).toFixed(1);
    var courbe = sv("path", { d: d, fill: "none", stroke: C.ca, "stroke-width": 4 }, g);
    var M = [["zircon", 532.1, "U/Pb", C.or], ["hornblende", 513.2, "Ar/Ar", C.te], ["biotite", 481.9, "Ar/Ar", C.sa], ["feldspath K", 466.0, "Ar/Ar", "#e7a0ff"]];
    var pts = M.map(function (mm, k) {
      var e = sv("g", {}, g), x = X(mm[1]), y = T(mm[1]);
      sv("line", { x1: x, x2: x, y1: y, y2: ya, stroke: mm[3], "stroke-width": 1.8, "stroke-dasharray": "5 5" }, e);
      sv("circle", { cx: x, cy: y, r: 9, fill: mm[3], stroke: "#0d1a13", "stroke-width": 2 }, e);
      var dx = k === 2 ? 0 : 14, an = k === 2 ? "middle" : "start", dy = k === 2 ? -30 : 0;
      txt(e, x + dx, y - 34 + dy, mm[0], { fs: 23, c: mm[3], fw: 800, ancre: an });
      txt(e, x + dx, y - 10 + dy, String(mm[1]).replace(".", ",") + " Ma · " + mm[2], { fs: 19, c: C.iv, ancre: an });
      return e;
    });
    var acc = sv("g", {}, g);
    sv("path", { d: "M" + X(532.1) + " " + (ya + 100) + " H" + X(466), stroke: C.or, "stroke-width": 3 }, acc);
    sv("path", { d: "M" + X(532.1) + " " + (ya + 90) + " v20 M" + X(466) + " " + (ya + 90) + " v20", stroke: C.or, "stroke-width": 3 }, acc);
    txt(acc, (X(532.1) + X(466)) / 2, ya + 134, "≈ 65 millions d'années de refroidissement", { fs: 22, c: C.or, fw: 700 });
    return function (t, st) {
      axe(E(P(st.tl, 0, .7))); axeY(E(P(st.tl, 0, .7))); apparait(gr, st.tl, .4); apparait(lx, st.tl, .5); apparait(ly, st.tl, .5);
      trace(courbe, EIO(P(st.tl, .6, 1.6)));
      pts.forEach(function (p, k) { decale(p, apparait(p, t, etape(v, String(k + 1), 2 + k * 1.4)), 10); });
      apparait(acc, t, etape(v, "5", 8));
    };
  };

  /* 9 · L'âge de Lucy : {id.1} la colonne, {id.2} le basalte daté, {id.3} les cendres datées, {id.4} l'encadrement */
  SERIE_ILLU.b1_lucy = function (s, v) {
    prep();
    var W = v.w, H = v.h, g = sv("g", { transform: "translate(130,0)" }, s), x = 160, lw = 260;
    var col = sv("g", {}, g);
    var cen = sv("rect", { x: x, y: 70, width: lw, height: 80, fill: R.cendre, stroke: "rgba(0,0,0,.3)" }, col);
    for (var i = 0; i < 30; i++) sv("circle", { cx: x + 8 + alea(i) * (lw - 16), cy: 78 + alea(i + 30) * 64, r: 2, fill: "rgba(0,0,0,.25)" }, col);
    sv("rect", { x: x, y: 150, width: lw, height: 160, fill: R.sed, stroke: "rgba(0,0,0,.3)" }, col);
    sv("rect", { x: x, y: 230, width: lw, height: 2, fill: "rgba(0,0,0,.2)" }, col);
    // os (Lucy)
    var os = sv("g", { transform: "translate(" + (x + lw / 2) + ",230)" }, col);
    sv("path", { d: "M-40 0 H40", stroke: "#f3ead2", "stroke-width": 9, "stroke-linecap": "round" }, os);
    [[-42, -5], [-42, 5], [42, -5], [42, 5]].forEach(function (c) { sv("circle", { cx: c[0], cy: c[1], r: 7, fill: "#f3ead2" }, os); });
    sv("rect", { x: x, y: 310, width: lw, height: 110, fill: R.basalte, stroke: "rgba(0,0,0,.3)" }, col);
    var lc = txt(g, x - 16, 118, "cendres", { fs: 22, ancre: "end", c: C.iv2 }), ls = txt(g, x - 16, 236, "sédiments", { fs: 22, ancre: "end", c: C.iv2 }), lb = txt(g, x - 16, 372, "basalte", { fs: 22, ancre: "end", c: C.iv2 });
    var lL = txt(g, x + lw / 2, 270, "Lucy", { fs: 24, c: "#2b2115", fw: 800 });
    var dB = sv("g", {}, g), dC = sv("g", {}, g);
    txt(dB, x + lw + 30, 360, "⁴⁰Ar / ⁴⁰K = 2,1 × 10⁻⁴", { fs: 24, ancre: "start" });
    txt(dB, x + lw + 30, 394, "≈ 3,6 millions d'années", { fs: 26, ancre: "start", c: C.or, fw: 800 });
    txt(dC, x + lw + 30, 104, "⁴⁰Ar / ⁴⁰K = 1,7 × 10⁻⁴", { fs: 24, ancre: "start" });
    txt(dC, x + lw + 30, 138, "≈ 2,9 millions d'années", { fs: 26, ancre: "start", c: C.or, fw: 800 });
    var enc = sv("g", {}, g);
    sv("path", { d: "M" + (x + lw + 30) + " 160 h24 V300 h-24", stroke: C.sa, "stroke-width": 4, fill: "none" }, enc);
    txt(enc, x + lw + 70, 222, "Lucy : entre 2,9 et 3,6", { fs: 28, ancre: "start", c: C.sa, fw: 800 });
    txt(enc, x + lw + 70, 256, "millions d'années", { fs: 28, ancre: "start", c: C.sa, fw: 800 });
    return function (t, st) {
      var T = [1, 2, 3, 4].map(function (k) { return etape(v, String(k), k * 2.4); });
      decale(col, apparait(col, t, T[0]), 18); apparait(lc, t, T[0] + .4); apparait(ls, t, T[0] + .4); apparait(lb, t, T[0] + .4); apparait(lL, t, T[0] + .8);
      apparait(dB, t, T[1]); apparait(dC, t, T[2]); decale(enc, apparait(enc, t, T[3]), 10);
    };
  };
})();
