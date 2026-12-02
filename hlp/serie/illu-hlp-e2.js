/* Vidéo HLP, entrée II (« Les expressions de la sensibilité ») : illustrations propres à l'entrée, gravées à l'encre.
   Chargé par hlp/serie/hlp-e2.html après moteur.js (generer.py l'ajoute s'il existe). Chaque illustration :
   SERIE_ILLU.nom = function (svg, v) { … return function (t, st) { … }; } ; rendu fonction pure du temps
   (t : temps de la vidéo, st.tl : temps depuis l'apparition) ; étapes calées sur la voix par les repères {id.k}.
   « epreuve » et « brouillon » sont repris de illu-hlp-e1.js. */
(function () {
  "use strict";
  var O, C, sv, P, E, EIO, EB, op, tr, et, lbl, trace, cl;
  function prep() {
    if (O) return;
    O = window.SERIE_OUTILS; C = O.C; sv = O.sv; P = O.P; E = O.E; EIO = O.EIO; EB = O.EB; op = O.op; tr = O.tr; et = O.et;
    lbl = O.lbl; trace = O.trace; cl = O.cl;
  }
  window.SERIE_ILLU = window.SERIE_ILLU || {};
  var SERIE_ILLU = window.SERIE_ILLU;

  // trait d'encre (chemin SVG) ; renvoie l'élément, à tracer avec trace(el, u)
  function encre(g, d, opt) {
    opt = opt || {};
    return sv("path", { d: d, fill: opt.f || "none", stroke: opt.c || C.iv, "stroke-width": opt.ep || 2.6, "stroke-linecap": "round", "stroke-linejoin": "round", opacity: opt.o == null ? 1 : opt.o }, g);
  }
  // étiquette qui apparaît (et s'écrit) à l'instant t0
  function montre(l, t, t0, d) { op(l, E(P(t, t0, d || .5))); }
  // cellule de texte qui revient à la ligne (largeur fixe)
  function bloc(s, x, y, w, html, cls) {
    var d = lbl(s, x, y, html, "lg " + (cls || ""));
    d.style.whiteSpace = "normal"; d.style.width = w + "px"; d.style.lineHeight = "1.2";
    return d;
  }

  /* vague : la phrase de Rousseau qui berce (cinquième promenade). {id.1} une longue phrase presque sans virgules (la ligne
     ondule) ; {id.2} rythmes binaires sur les crêtes ; {id.3} le verbe principal arrive tard, au sommet de la vague ;
     {id.4} la phrase se pose : la ligne s'apaise, « sentir avec plaisir mon existence ». */
  SERIE_ILLU.vague = function (s, v) {
    prep();
    var g = sv("g", {}, s), W_ = v.w, y0 = 300, x0 = 30, x1 = W_ - 30;
    function A(x) { var u = (x - x0) / (x1 - x0); return u < .62 ? 30 + 70 * Math.sin(Math.PI * u / .62) * .9 + 10 : 80 * Math.exp(-(u - .62) * 9); }
    var d = "", n = 240;
    for (var i = 0; i <= n; i++) { var x = x0 + (x1 - x0) * i / n, y = y0 - A(x) * Math.sin((x - x0) / 46); d += (i ? " L" : "M") + x.toFixed(1) + " " + y.toFixed(1); }
    var lg1 = encre(g, d, { c: C.bleu, ep: 3.2 });
    var d2 = "";
    for (i = 0; i <= n; i++) { x = x0 + (x1 - x0) * i / n; y = y0 + 26 - .6 * A(x) * Math.sin((x - x0) / 46 + .9); d2 += (i ? " L" : "M") + x.toFixed(1) + " " + y.toFixed(1); }
    var lg2 = encre(g, d2, { c: C.bleu, ep: 1.6, o: .5 });
    var l1 = lbl(s, W_ / 2, 0, "une longue phrase, presque sans virgules", "it");
    var b1 = lbl(s, 190, 120, "« le flux et reflux »", "it r p"), b2 = lbl(s, 400, 420, "« continu mais renflé »", "it r p");
    var bb = lbl(s, 300, 60, "rythmes binaires", "sc r");
    var crete = encre(g, "M560 160 C600 140 640 132 680 138", { c: C.sa, ep: 2.6 }), cp = encre(g, "M666 128 L682 138 L666 150", { c: C.sa, ep: 2.6 });
    var v1 = lbl(s, 790, 40, "« suppléaient… suffisaient »", "it r"), v1b = lbl(s, 790, 82, "le verbe, au sommet de la vague", "p");
    var fin = lbl(s, 830, y0 + 60, "« sentir avec plaisir", "it"), fin2 = lbl(s, 830, y0 + 100, "mon existence »", "it");
    var calme = lbl(s, 830, y0 + 150, "la phrase se pose", "sc p");
    return function (t, st) {
      var t1 = et(v, "1", .3), t2 = et(v, "2", 2), t3 = et(v, "3", 4), t4 = et(v, "4", 6);
      trace(lg1, EIO(P(t, t1, 2.4))); trace(lg2, EIO(P(t, t1 + .3, 2.6))); montre(l1, t, t1 + .2);
      montre(bb, t, t2); montre(b1, t, t2 + .3); montre(b2, t, t2 + .8);
      trace(crete, EIO(P(t, t3, .5))); trace(cp, P(t, t3 + .45, .2)); montre(v1, t, t3 + .2); montre(v1b, t, t3 + .6);
      montre(fin, t, t4); montre(fin2, t, t4 + .3); montre(calme, t, t4 + .8);
      tr(lg1, "translate(0," + (3 * Math.sin(t * 1.3)).toFixed(2) + "px)");
    };
  };

  /* correspondances : Baudelaire, « Les parfums, les couleurs et les sons se répondent ». {id.1}…{id.4} couleurs, sons,
     parfums, toucher ; {id.5} parfums → toucher (« frais comme des chairs d'enfants ») ; {id.6} parfums → ouïe et vue
     (« doux comme les hautbois, verts comme les prairies ») ; {id.7} toutes les liaisons, « ténébreuse et profonde unité ». */
  SERIE_ILLU.correspondances = function (s, v) {
    prep();
    var g = sv("g", {}, s);
    var N = [[250, 130, "couleurs", C.bleu], [730, 130, "sons", C.sa], [650, 400, "parfums", C.ca], [330, 400, "toucher", C.vert]];
    var nds = N.map(function (n) {
      var c = sv("circle", { cx: n[0], cy: n[1], r: 84, fill: "rgba(239,226,196,.6)", stroke: n[3], "stroke-width": 3 }, g);
      var l = lbl(s, n[0], n[1] - 18, n[2], "sc"); l.style.color = n[3];
      return { c: c, l: l, x: n[0], y: n[1] };
    });
    function lien(a, b, courbe, col) {
      var A_ = N[a], B = N[b], mx = (A_[0] + B[0]) / 2 + courbe[0], my = (A_[1] + B[1]) / 2 + courbe[1];
      return encre(g, "M" + A_[0] + " " + A_[1] + " Q" + mx + " " + my + " " + B[0] + " " + B[1], { c: col || C.iv, ep: 2.4, o: .85 });
    }
    // liens dessinés sous les cercles
    var lPT = lien(2, 3, [0, 60], C.ca), lPS = lien(2, 1, [70, 0], C.ca), lPC = lien(2, 0, [0, 0], C.ca);
    var autres = [lien(0, 1, [0, -60]), lien(1, 3, [0, 0]), lien(0, 3, [-70, 0])];
    [lPT, lPS, lPC].concat(autres).forEach(function (x) { g.insertBefore(x, g.firstChild); });
    var e1 = lbl(s, 490, 486, "« frais comme des chairs d'enfants » : odorat → toucher", "it p");
    var e2 = lbl(s, 900, 260, "« doux comme les hautbois »", "it p"), e2b = lbl(s, 900, 292, "odorat → ouïe", "p");
    var e3 = lbl(s, 0, 248, "« verts comme les prairies »", "lg it p"), e3b = lbl(s, 0, 280, "odorat → vue", "lg p");
    var un = lbl(s, 490, 236, "« ténébreuse et profonde unité »", "it r bulle");
    return function (t, st) {
      nds.forEach(function (n, i) {
        var tk = et(v, String(i + 1), .3 + i * .6), a = EB(P(t, tk, .5));
        op(n.c, E(P(t, tk, .3))); n.c.setAttribute("r", (84 * (.4 + .6 * a)).toFixed(1));
        montre(n.l, t, tk + .1);
      });
      var t5 = et(v, "5", 3), t6 = et(v, "6", 5), t7 = et(v, "7", 7);
      trace(lPT, EIO(P(t, t5, .7))); montre(e1, t, t5 + .4);
      trace(lPS, EIO(P(t, t6, .6))); montre(e2, t, t6 + .3); montre(e2b, t, t6 + .5);
      trace(lPC, EIO(P(t, t6 + .9, .6))); montre(e3, t, t6 + 1.1); montre(e3b, t, t6 + 1.3);
      autres.forEach(function (x, i) { trace(x, EIO(P(t, t7 + i * .2, .6))); });
      montre(un, t, t7 + .5);
      var pul = t > t7 ? .5 + .5 * Math.sin((t - t7) * 2.2) : 0;
      nds.forEach(function (n) { n.c.setAttribute("stroke-width", (3 + 1.6 * pul).toFixed(2)); });
    };
  };

  /* madeleine : la mémoire involontaire. {id.1} une sensation (la tasse, le goût) ; {id.2} une joie inexplicable, les
     gorgées qui donnent « de moins en moins » ; {id.3} le souvenir : la madeleine de la tante Léonie ; {id.4} tout Combray. */
  SERIE_ILLU.madeleine = function (s, v) {
    prep();
    var g = sv("g", {}, s), cx = 200, cy = 330;
    var tasse = encre(g, "M" + (cx - 90) + " " + (cy - 40) + " Q" + (cx - 86) + " " + (cy + 60) + " " + cx + " " + (cy + 66) + " Q" + (cx + 86) + " " + (cy + 60) + " " + (cx + 90) + " " + (cy - 40) + " Z");
    var anse = encre(g, "M" + (cx + 88) + " " + (cy - 18) + " c40 -6 44 40 2 46");
    var sous = encre(g, "M" + (cx - 140) + " " + (cy + 76) + " Q" + cx + " " + (cy + 104) + " " + (cx + 140) + " " + (cy + 76));
    var mad = encre(g, "M" + (cx - 40) + " " + (cy - 46) + " q40 -50 80 0 q-40 14 -80 0 Z M" + (cx - 26) + " " + (cy - 56) + " l8 10 M" + cx + " " + (cy - 64) + " v12 M" + (cx + 26) + " " + (cy - 56) + " l-8 10", { c: C.ca, f: "rgba(184,137,46,.25)" });
    var vap = [0, 1, 2].map(function (i) { return encre(g, "M" + (cx - 30 + i * 30) + " " + (cy - 90) + " q-14 -24 0 -48 q14 -24 0 -48", { ep: 1.8, o: .5 }); });
    var l1 = lbl(s, cx, cy + 120, "une sensation : le goût", "sc r");
    var q = lbl(s, cx + 10, 40, "?", "tt"); q.style.fontSize = "90px"; q.style.color = C.sa;
    var j1 = lbl(s, 470, 80, "une joie inexplicable", "it"), j2 = lbl(s, 470, 122, "2ᵉ gorgée, 3ᵉ… « de moins en moins »", "it p");
    var fl = encre(g, "M320 300 C420 260 500 260 600 290", { c: C.sa, ep: 2.8 }), flp = encre(g, "M584 278 L602 291 L584 304", { c: C.sa, ep: 2.8 });
    var s1 = lbl(s, 460, 316, "« tout d'un coup le souvenir m'est apparu »", "it p");
    var s2 = lbl(s, 460, 352, "la madeleine de la tante Léonie", "p");
    // Combray : un clocher et des maisons
    var vil = [
      "M640 470 H940", "M760 470 V300 L790 230 L820 300 V470", "M790 230 V200 M780 212 H800",
      "M650 470 V400 L690 370 L730 400 V470", "M840 470 V390 L880 360 L920 390 V470", "M680 470 V440 H700 V470", "M870 470 V430 H890 V470"
    ].map(function (d, i) { return encre(g, d, { ep: i === 0 ? 1.6 : 2.4 }); });
    var cb = lbl(s, 790, 486, "tout Combray sort de la tasse", "sc r");
    return function (t, st) {
      var t1 = et(v, "1", .3), t2 = et(v, "2", 2), t3 = et(v, "3", 4), t4 = et(v, "4", 6);
      trace(sous, EIO(P(t, t1, .5))); trace(tasse, EIO(P(t, t1 + .2, .7))); trace(anse, EIO(P(t, t1 + .6, .4))); trace(mad, EIO(P(t, t1 + .8, .6)));
      vap.forEach(function (x, i) { trace(x, EIO(P(t, t1 + 1 + i * .2, .8))); tr(x, "translate(0," + (-6 * Math.sin(t * 1.5 + i)).toFixed(1) + "px)"); });
      montre(l1, t, t1 + .4);
      op(q, E(P(t, t2, .4)) * (1 - E(P(t, t3, .5)))); montre(j1, t, t2 + .2); montre(j2, t, t2 + .7);
      trace(fl, EIO(P(t, t3, .6))); trace(flp, P(t, t3 + .55, .2)); montre(s1, t, t3 + .3); montre(s2, t, t3 + .8);
      vil.forEach(function (x, i) { trace(x, EIO(P(t, t4 + i * .15, .6))); }); montre(cb, t, t4 + 1);
    };
  };

  /* duree : Bergson. {id.1} le temps des horloges : des instants juxtaposés, comme de l'espace ; {id.2} les états de
     conscience se fondent les uns dans les autres ; {id.3} comme les notes d'une mélodie ; {id.4} la durée. */
  SERIE_ILLU.duree = function (s, v) {
    prep();
    var g = sv("g", {}, s);
    var t1l = lbl(s, 30, 10, "le temps des horloges : découpé, comme de l'espace", "lg sc");
    var cases = [];
    for (var i = 0; i < 8; i++) cases.push(encre(g, "M" + (40 + i * 112) + " 70 h92 v70 h-92 Z", { ep: 2.2 }));
    var cad = [];
    for (i = 0; i < 8; i++) cad.push(lbl(s, 86 + i * 112, 86, String(i + 1), "p"));
    var t2l = lbl(s, 30, 190, "nos états intérieurs : ils se fondent", "lg sc r");
    var cols = [C.bleu, C.sa, C.ca, C.vert, C.or];
    var blobs = cols.map(function (c, k) { return sv("ellipse", { cx: 130 + k * 170, cy: 290, rx: 120, ry: 46, fill: c, opacity: 0 }, g); });
    var t3l = lbl(s, 30, 370, "comme les notes d'une mélodie", "lg it");
    var portee = [0, 1, 2, 3, 4].map(function (k) { return encre(g, "M40 " + (420 + k * 14) + " H940", { ep: 1, o: .55 }); });
    var notes = [[120, 462], [240, 448], [360, 434], [480, 448], [600, 420], [720, 434], [840, 448]].map(function (p) {
      return { c: sv("ellipse", { cx: p[0], cy: p[1], rx: 10, ry: 7, fill: C.iv, transform: "rotate(-20 " + p[0] + " " + p[1] + ")" }, g),
        q: encre(g, "M" + (p[0] + 9) + " " + p[1] + " v-46", { ep: 2 }) };
    });
    var liaison = encre(g, "M120 492 Q480 530 840 492", { c: C.sa, ep: 2.6 });
    var dl = lbl(s, 490, 540, "la durée : un temps vécu, continu, qualitatif", "it r");
    return function (t, st) {
      var a = et(v, "1", .3), b = et(v, "2", 2.5), c = et(v, "3", 4.5), d = et(v, "4", 6.5);
      montre(t1l, t, a); cases.forEach(function (x, i) { trace(x, EIO(P(t, a + .2 + i * .12, .3))); montre(cad[i], t, a + .3 + i * .12, .3); });
      montre(t2l, t, b);
      blobs.forEach(function (x, k) {
        var u = E(P(t, b + .2 + k * .25, .7)), dx = 14 * Math.sin(t * .8 + k);
        x.setAttribute("opacity", (.32 * u).toFixed(3)); x.setAttribute("cx", (130 + k * 170 + dx).toFixed(1));
      });
      montre(t3l, t, c); portee.forEach(function (x, k) { trace(x, EIO(P(t, c + .1 + k * .05, .5))); });
      notes.forEach(function (n, k) { var u = E(P(t, c + .5 + k * .18, .25)); op(n.c, u); trace(n.q, u); });
      trace(liaison, EIO(P(t, c + 1.9, .8)));
      montre(dl, t, d);
    };
  };

  /* motbrutal : Bergson, « le mot brutal ». {id.1} le mot : un bloc aux contours arrêtés (stable, commun, impersonnel) ;
     {id.2} les impressions : délicates, fugitives, individuelles ; {id.3} le mot écrase… ou recouvre ; {id.4} solide / fluide. */
  SERIE_ILLU.motbrutal = function (s, v) {
    prep();
    var g = sv("g", {}, s), bx = 90, by = 120;
    var gb = sv("g", {}, g);
    var bloc_ = encre(gb, "M0 0 H300 V170 H0 Z", { ep: 4, f: "rgba(43,28,17,.12)" });
    var lm = lbl(s, bx + 150, by + 40, "LE MOT", "tt");
    var adj = ["bien arrêté", "brutal", "stable", "commun", "impersonnel"].map(function (a, i) { return lbl(s, bx + 150, by + 200 + i * 36, a, "it p"); });
    var fils = [];
    for (var i = 0; i < 6; i++) {
      var x0 = 600 + i * 50, d = "M" + x0 + " 360";
      for (var k = 1; k <= 8; k++) d += " Q" + (x0 + (k % 2 ? 26 : -26)) + " " + (360 - k * 30 + 15) + " " + x0 + " " + (360 - k * 30);
      fils.push(encre(g, d, { c: [C.bleu, C.sa, C.ca, C.vert, C.or, C.bleu][i], ep: 1.8, o: .8 }));
    }
    var li = lbl(s, 730, 390, "les impressions", "sc r"), li2 = lbl(s, 730, 430, "délicates, fugitives, individuelles", "it p");
    var ec = lbl(s, 720, 30, "« écrase ou tout au moins recouvre »", "it r");
    var so = lbl(s, 240, 480, "le solide", "sc"), fl = lbl(s, 730, 480, "le fluide", "sc r");
    return function (t, st) {
      var t1 = et(v, "1", .3), t2 = et(v, "2", 2.5), t3 = et(v, "3", 4.5), t4 = et(v, "4", 6.5);
      trace(bloc_, EIO(P(t, t1, .6))); montre(lm, t, t1 + .3);
      adj.forEach(function (a, i) { montre(a, t, t1 + .6 + i * .35, .35); op(a, a.style.opacity * (1 - .7 * E(P(t, t3, .4)))); });
      fils.forEach(function (f, i) { trace(f, EIO(P(t, t2 + i * .15, 1))); tr(f, "translate(" + (5 * Math.sin(t * 1.4 + i)).toFixed(1) + "px,0)"); });
      montre(li, t, t2 + .3); montre(li2, t, t2 + .6);
      var m = EIO(P(t, t3, 1.2));
      gb.setAttribute("transform", "translate(" + (bx + 500 * m).toFixed(1) + " " + (by + 60 * m).toFixed(1) + ")");
      lm.style.left = (bx + 150 + 500 * m).toFixed(1) + "px"; lm.style.top = (by + 40 + 60 * m).toFixed(1) + "px";
      fils.forEach(function (f) { f.setAttribute("opacity", (.8 - .5 * m).toFixed(2)); });
      montre(ec, t, t3 + .6);
      montre(so, t, t4); montre(fl, t, t4 + .3);
      so.style.left = (240 + 500 * m).toFixed(1) + "px";
    };
  };

  /* épreuve : un texte, deux questions, deux copies. {id.1} le texte ; {id.2} la question 1, l'interprétation ;
     {id.3} la question 2, l'essai ; {id.4} si l'une est littéraire, l'autre est philosophique ; {id.5} 4 heures. */
  SERIE_ILLU.epreuve = function (s, v) {
    prep();
    var g = sv("g", {}, s);
    function feuille(x, y, w, hh, col) {
      var r = encre(g, "M" + x + " " + y + " H" + (x + w) + " V" + (y + hh) + " H" + x + " Z", { c: col || C.iv, ep: 2.4, f: "rgba(255,250,236,.55)" });
      var ls = [];
      for (var yy = y + 26; yy < y + hh - 16; yy += 18) ls.push(encre(g, "M" + (x + 16) + " " + yy + " H" + (x + w - 16 - ((yy * 7) % 40)), { ep: 1.4, o: .45 }));
      return { r: r, ls: ls };
    }
    var tx = feuille(40, 130, 180, 250), ltx = lbl(s, 130, 396, "un texte", "tt");
    var f1 = feuille(330, 20, 150, 190, C.sa), f2 = feuille(330, 290, 150, 190, C.bleu);
    var fl1 = encre(g, "M230 220 C280 190 290 120 322 115"), fl2 = encre(g, "M230 290 C280 320 290 380 322 385");
    var q1 = [lbl(s, 510, 40, "Question 1 · l'interprétation", "lg sc r"), lbl(s, 510, 86, "littéraire *ou* philosophique", "lg it"), lbl(s, 510, 128, "sur 10 points", "lg")];
    var q2 = [lbl(s, 510, 310, "Question 2 · l'essai", "lg sc"), lbl(s, 510, 356, "philosophique *ou* littéraire", "lg it"), lbl(s, 510, 398, "sur 10 points", "lg")];
    q2[0].style.color = C.bleu;
    var croix = encre(g, "M405 222 C385 240 385 262 405 280", { c: C.sa, ep: 2.6 }), cp1 = encre(g, "M398 232 L406 220 L414 232", { c: C.sa, ep: 2.6 }), cp2 = encre(g, "M398 270 L406 282 L414 270", { c: C.sa, ep: 2.6 });
    var lc = lbl(s, 510, 232, "si l'une est littéraire, l'autre est philosophique", "lg it r p");
    var hr = lbl(s, 130, 450, "4 heures · deux copies", "it");
    return function (t, st) {
      var t1 = et(v, "1", .3), t2 = et(v, "2", 1.5), t3 = et(v, "3", 2.8), t4 = et(v, "4", 4.2), t5 = et(v, "5", 5.6);
      trace(tx.r, EIO(P(t, t1, .5))); tx.ls.forEach(function (l, i) { trace(l, P(t, t1 + .3 + i * .05, .25)); }); montre(ltx, t, t1 + .4);
      trace(fl1, EIO(P(t, t2, .5))); trace(f1.r, EIO(P(t, t2 + .3, .5))); f1.ls.forEach(function (l, i) { trace(l, P(t, t2 + .5 + i * .04, .2)); });
      q1.forEach(function (x, i) { montre(x, t, t2 + .5 + i * .35); });
      trace(fl2, EIO(P(t, t3, .5))); trace(f2.r, EIO(P(t, t3 + .3, .5))); f2.ls.forEach(function (l, i) { trace(l, P(t, t3 + .5 + i * .04, .2)); });
      q2.forEach(function (x, i) { montre(x, t, t3 + .5 + i * .35); });
      trace(croix, EIO(P(t, t4, .5))); trace(cp1, P(t, t4 + .45, .2)); trace(cp2, P(t, t4 + .45, .2)); montre(lc, t, t4 + .3);
      montre(hr, t, t5);
    };
  };

  /* brouillon : le tableau du brouillon de l'interprétation (citation · ce que je remarque · ce que ça signifie).
     v.lignes = [[citation, remarque, sens], …] remplies aux repères {id.k} ; {id.g} : on regroupe en idées. */
  SERIE_ILLU.brouillon = function (s, v) {
    prep();
    var g = sv("g", {}, s), CX = [0, Math.round(v.w * .32), Math.round(v.w * .66), v.w], HY = 56, RH = v.rh || 112;
    var nl = v.lignes.length, Hh = HY + nl * RH;
    var cad = encre(g, "M0 0 H" + v.w + " V" + Hh + " H0 Z", { ep: 2.2 }), cols = [encre(g, "M" + CX[1] + " 0 V" + Hh, { ep: 1.4 }), encre(g, "M" + CX[2] + " 0 V" + Hh, { ep: 1.4 })];
    var hl = encre(g, "M0 " + HY + " H" + v.w, { c: C.sa, ep: 2.2 });
    var tetes = ["citation (ligne)", "ce que je remarque", "ce que ça signifie"].map(function (x, i) { return lbl(s, (CX[i] + CX[i + 1]) / 2, 14, x, "sc r p"); });
    var rows = v.lignes.map(function (l, k) {
      var y = HY + k * RH, sep = k ? encre(g, "M0 " + y + " H" + v.w, { ep: 1, o: .5 }) : null;
      var cs = l.map(function (txt, i) { var b = bloc(s, CX[i] + 14, y + 10, CX[i + 1] - CX[i] - 28, txt, i === 0 ? "it p" : "p"); return b; });
      cs[0].style.fontSize = cs[1].style.fontSize = cs[2].style.fontSize = (v.taille || 25) + "px";
      return { sep: sep, cs: cs };
    });
    var acc = encre(g, "M" + (v.w + 14) + " " + (HY + 6) + " q14 0 14 14 V" + (Hh / 2 + 10) + " q0 12 12 12 q-12 0 -12 12 V" + (Hh - 20) + " q0 14 -14 14", { c: C.sa, ep: 2.6 });
    var lg = bloc(s, v.w + 50, Hh / 2 - 26, 150, "deux ou trois idées : tes parties", "it r");
    return function (t, st) {
      trace(cad, EIO(P(st.tl, 0, .8))); cols.forEach(function (c) { trace(c, EIO(P(st.tl, .3, .6))); }); trace(hl, EIO(P(st.tl, .4, .5)));
      tetes.forEach(function (x, i) { montre(x, t, v.t0 + .5 + i * .2); });
      rows.forEach(function (r, k) {
        var tk = et(v, String(k + 1), 1.4 + k * 1.6);
        if (r.sep) trace(r.sep, EIO(P(t, tk - .2, .4)));
        r.cs.forEach(function (c, i) { montre(c, t, tk + i * .7, .5); });
      });
      var tg = et(v, "g", 1e9);
      trace(acc, EIO(P(t, tg, .7))); montre(lg, t, tg + .4);
    };
  };
})();
