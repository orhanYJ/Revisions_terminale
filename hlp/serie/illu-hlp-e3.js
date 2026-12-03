/* Vidéo HLP, entrée III (« Les métamorphoses du moi ») : illustrations propres à l'entrée, gravées à l'encre.
   Chargé par hlp/serie/hlp-e3.html après moteur.js (generer.py l'ajoute s'il existe). Chaque illustration :
   SERIE_ILLU.nom = function (svg, v) { … return function (t, st) { … }; } ; rendu fonction pure du temps
   (t : temps de la vidéo, st.tl : temps depuis l'apparition) ; étapes calées sur la voix par les repères {id.k}.
   Les étiquettes (lbl) s'écrivent d'elles-mêmes quand leur opacité monte (voir TYPES.illu du moteur). */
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

  /* cire : Descartes, deuxième Méditation (1641). {id.1} le morceau de cire froid et dur, ses qualités ;
     {id.2} près du feu, il fond : la forme, l'odeur, la couleur changent ; {id.3} les sens : tout a changé ;
     {id.4} l'esprit : c'est la même cire (l'esprit se connaît plus facilement que le corps). */
  SERIE_ILLU.cire = function (s, v) {
    prep();
    var g = sv("g", {}, s), cx = 300, sol = 400;
    var table = encre(g, "M60 " + sol + " H560", { ep: 1.8, o: .7 });
    var bloc0 = [[220, 400], [220, 300], [380, 300], [380, 400]], flaque = [[140, 400], [190, 384], [410, 384], [460, 400]];
    var cire = sv("path", { d: "", fill: "rgba(184,137,46,.35)", stroke: C.ca, "stroke-width": 2.6, "stroke-linejoin": "round" }, g);
    var flamme = encre(g, "M300 520 C276 494 286 470 300 448 C314 470 324 494 300 520 Z", { c: C.sa, ep: 2.6, f: "rgba(156,42,27,.18)" });
    var meche = encre(g, "M300 522 V548", { ep: 2.2 });
    var q1 = [lbl(s, 300, 40, "froide, dure", "it"), lbl(s, 300, 80, "une odeur de fleurs", "it"), lbl(s, 300, 120, "une couleur, une forme", "it")];
    var q2 = [lbl(s, 300, 40, "chaude, liquide", "it r"), lbl(s, 300, 80, "plus d'odeur", "it r"), lbl(s, 300, 120, "une autre forme", "it r")];
    var sens = lbl(s, 760, 150, "les sens :", "sc g"), sens2 = lbl(s, 760, 196, "tout a changé", "it r");
    var esp = lbl(s, 760, 300, "l'esprit :", "sc g"), esp2 = lbl(s, 760, 346, "c'est la même cire", "it");
    esp.style.color = esp2.style.color = C.bleu;
    var acc = encre(g, "M600 160 Q640 160 640 200", { c: C.sa, ep: 2.4 }), acc2 = encre(g, "M600 340 Q640 340 640 310", { c: C.bleu, ep: 2.4 });
    function forme(u) {
      var p = bloc0.map(function (a, i) { var b = flaque[i]; return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]; });
      return "M" + p[0][0] + " " + p[0][1] + " C" + p[0][0] + " " + (p[1][1] - 6 * (1 - u)) + " " + p[1][0] + " " + p[1][1] + " " + (p[1][0] + 20) + " " + p[1][1] +
        " H" + (p[2][0] - 20) + " C" + p[2][0] + " " + p[2][1] + " " + p[3][0] + " " + (p[2][1] - 6 * (1 - u)) + " " + p[3][0] + " " + p[3][1] + " Z";
    }
    return function (t, st) {
      var t1 = et(v, "1", .4), t2 = et(v, "2", 3), t3 = et(v, "3", 5.5), t4 = et(v, "4", 8);
      trace(table, EIO(P(st.tl, 0, .6)));
      var u = EIO(P(t, t2 + .4, 2.4));
      cire.setAttribute("d", forme(u)); op(cire, E(P(t, t1, .5)));
      q1.forEach(function (x, i) { op(x, E(P(t, t1 + .3 + i * .3, .4)) * (1 - E(P(t, t2 + .2, .4)))); });
      q2.forEach(function (x, i) { op(x, E(P(t, t2 + 1 + i * .4, .4))); });
      var fl = E(P(t, t2, .4));
      op(flamme, fl); op(meche, fl); trace(flamme, fl); trace(meche, fl);
      flamme.setAttribute("transform", "translate(0 " + (-150 * fl).toFixed(1) + ") scale(1 " + (1 + .06 * Math.sin(t * 9)).toFixed(3) + ")");
      flamme.style.transformOrigin = "300px 520px"; meche.setAttribute("transform", "translate(0 " + (-150 * fl).toFixed(1) + ")");
      montre(sens, t, t3); montre(sens2, t, t3 + .3); trace(acc, P(t, t3 + .2, .4));
      montre(esp, t, t4); montre(esp2, t, t4 + .3); trace(acc2, P(t, t4 + .2, .4));
    };
  };

  /* topique : Freud, Le Moi et le Ça (1923). {id.1} le ça (les pulsions) ; {id.2} le surmoi (les interdits intériorisés) ;
     {id.3} le moi, entre les deux ; {id.4} la réalité ; {id.5} « pas maître dans sa propre maison » (1917). */
  SERIE_ILLU.topique = function (s, v) {
    prep();
    var g = sv("g", {}, s), cx = 420;
    var sur = encre(g, "M250 40 H590 V150 H250 Z", { c: C.bleu, ep: 2.6, f: "rgba(47,74,107,.07)" });
    var moi = encre(g, "M250 190 H590 V300 H250 Z", { c: C.iv, ep: 3.2, f: "rgba(255,250,236,.6)" });
    var ca = encre(g, "M190 340 C220 320 620 320 650 340 C690 380 660 470 420 480 C180 470 150 380 190 340 Z", { c: C.sa, ep: 2.6, f: "rgba(156,42,27,.07)" });
    var ls = [lbl(s, cx, 60, "le surmoi", "sc g"), lbl(s, cx, 100, "les interdits intériorisés", "it p")];
    var lm = [lbl(s, cx, 212, "le moi", "sc g"), lbl(s, cx, 252, "il négocie", "it p")];
    var lc = [lbl(s, cx, 360, "le ça", "sc g r"), lbl(s, cx, 404, "les pulsions", "it p")];
    ls[0].style.color = C.bleu;
    var re = encre(g, "M690 190 H930 V300 H690 Z", { c: C.vert, ep: 2.4 });
    var lr = lbl(s, 810, 225, "la réalité", "sc g"); lr.style.color = C.vert;
    var f1 = encre(g, "M420 154 V184", { c: C.bleu, ep: 3 }), f1p = encre(g, "M410 172 L420 186 L430 172", { c: C.bleu, ep: 3 });
    var f2 = encre(g, "M420 334 V306", { c: C.sa, ep: 3 }), f2p = encre(g, "M410 318 L420 304 L430 318", { c: C.sa, ep: 3 });
    var f3 = encre(g, "M686 245 H596", { c: C.vert, ep: 3 }), f3p = encre(g, "M610 235 L594 245 L610 255", { c: C.vert, ep: 3 });
    var ban = lbl(s, cx, 500, "« pas maître dans sa propre maison »", "it r");
    return function (t, st) {
      var t1 = et(v, "1", .4), t2 = et(v, "2", 2.4), t3 = et(v, "3", 4.4), t4 = et(v, "4", 6.4), t5 = et(v, "5", 8.4);
      trace(ca, EIO(P(t, t1, .8))); op(ca, E(P(t, t1, .3))); op(sur, E(P(t, t2, .3))); op(moi, E(P(t, t3, .3))); op(re, E(P(t, t4, .3))); lc.forEach(function (x, i) { montre(x, t, t1 + .3 + i * .3); });
      trace(sur, EIO(P(t, t2, .8))); ls.forEach(function (x, i) { montre(x, t, t2 + .3 + i * .3); });
      trace(moi, EIO(P(t, t3, .8))); lm.forEach(function (x, i) { montre(x, t, t3 + .3 + i * .3); });
      trace(f1, P(t, t3 + .6, .3)); trace(f1p, P(t, t3 + .85, .2)); trace(f2, P(t, t3 + .6, .3)); trace(f2p, P(t, t3 + .85, .2));
      trace(re, EIO(P(t, t4, .7))); montre(lr, t, t4 + .3); trace(f3, P(t, t4 + .6, .3)); trace(f3p, P(t, t4 + .85, .2));
      var sec = t > t4 + 1 ? Math.sin((t - t4) * 7) * 2.2 * Math.exp(-(t - t4 - 1) * .8) : 0;
      moi.setAttribute("transform", "translate(" + sec.toFixed(2) + " 0)");
      montre(ban, t, t5);
    };
  };

  /* pronoms : Hugo, préface des Contemplations. Le glissement des pronoms : {id.1} « je » ; {id.2} « nous » ;
     {id.3} « vous » ; {id.4} « toi » ; {id.5} le miroir : le lecteur s'y regarde. */
  SERIE_ILLU.pronoms = function (s, v) {
    prep();
    var g = sv("g", {}, s), X = [90, 330, 570, 810], Y = 170;
    var mots = ["je", "nous", "vous", "toi"], cits = ["« les Mémoires d'une âme »", "« Nul de nous »", "« je vous parle de vous »", "« je ne suis pas toi ! »"];
    var M = mots.map(function (m, i) {
      var l = lbl(s, X[i], Y, m, "ban"), q = lbl(s, X[i], Y + 100, cits[i], "it p");
      var f = i ? encre(g, "M" + (X[i - 1] + 62) + " " + (Y + 40) + " Q" + ((X[i - 1] + X[i]) / 2) + " " + (Y - 10) + " " + (X[i] - 62) + " " + (Y + 40), { c: C.sa, ep: 2.4 }) : null;
      var fp = i ? encre(g, "M" + (X[i] - 76) + " " + (Y + 30) + " L" + (X[i] - 60) + " " + (Y + 42) + " L" + (X[i] - 74) + " " + (Y + 52), { c: C.sa, ep: 2.4 }) : null;
      return { l: l, q: q, f: f, fp: fp };
    });
    var mir = encre(g, "M450 330 a70 92 0 1 0 0.1 0", { c: C.or, ep: 3.4, f: "rgba(184,137,46,.10)" });
    var pied = encre(g, "M450 514 V548 M410 548 H490", { c: C.or, ep: 3 });
    var lm = lbl(s, 450, 560, "« Prenez donc ce miroir, et regardez-vous-y »", "it r");
    return function (t, st) {
      M.forEach(function (x, i) {
        var tk = et(v, String(i + 1), .5 + i * 1.4);
        op(x.l, E(P(t, tk, .4))); tr(x.l, "translate(-50%,0) scale(" + (1.3 - .3 * EB(P(t, tk, .5))).toFixed(3) + ")");
        montre(x.q, t, tk + .3);
        if (x.f) { trace(x.f, EIO(P(t, tk - .2, .4))); trace(x.fp, P(t, tk + .15, .2)); }
      });
      var t5 = et(v, "5", 7);
      trace(mir, EIO(P(t, t5, .9))); trace(pied, P(t, t5 + .6, .4)); montre(lm, t, t5 + .8);
    };
  };

  /* instrument : Rimbaud, lettres du voyant (mai 1871). {id.1} « Je pense », barré ; {id.2} « On me pense » ;
     {id.3} le cuivre s'éveille clairon ; {id.4} le bois se trouve violon ; {id.5} « Je est un autre ». */
  SERIE_ILLU.instrument = function (s, v) {
    prep();
    var g = sv("g", {}, s);
    var jp = lbl(s, 250, 40, "Je pense", "ban"), om = lbl(s, 690, 40, "On me pense", "ban");
    om.style.color = C.sa;
    var barre = encre(g, "M150 92 L350 70", { c: C.sa, ep: 4 });
    var fl = encre(g, "M380 82 H560", { c: C.iv, ep: 2.4 }), flp = encre(g, "M546 72 L562 82 L546 92", { c: C.iv, ep: 2.4 });
    var cu = lbl(s, 200, 210, "le cuivre", "sc g"), cl_ = lbl(s, 200, 300, "s'éveille clairon", "it r");
    var bo = lbl(s, 680, 210, "le bois", "sc g"), vi = lbl(s, 680, 300, "se trouve violon", "it r");
    var cla = encre(g, "M90 380 H250 C280 380 300 360 330 340 V440 C300 420 280 400 250 400 H90 Z M120 380 V400 M160 380 V400", { c: C.or, ep: 2.6, f: "rgba(184,137,46,.15)" });
    var vio = encre(g, "M680 350 C640 350 640 390 660 400 C640 410 640 460 680 460 C720 460 720 410 700 400 C720 390 720 350 680 350 Z M680 340 V470 M620 360 L740 450", { c: "#7a4a24", ep: 2.6, f: "rgba(122,74,36,.12)" });
    var je = lbl(s, 450, 500, "JE est un autre", "ban");
    return function (t, st) {
      var t1 = et(v, "1", .3), t2 = et(v, "2", 1.6), t3 = et(v, "3", 3.2), t4 = et(v, "4", 4.8), t5 = et(v, "5", 6.4);
      montre(jp, t, t1); trace(barre, EIO(P(t, t2 - .1, .4)));
      trace(fl, P(t, t2, .3)); trace(flp, P(t, t2 + .25, .2)); montre(om, t, t2 + .2);
      montre(cu, t, t3); trace(cla, EIO(P(t, t3 + .2, .8))); montre(cl_, t, t3 + .6);
      montre(bo, t, t4); trace(vio, EIO(P(t, t4 + .2, .8))); montre(vi, t, t4 + .6);
      op(je, E(P(t, t5, .4))); tr(je, "translate(-50%,0) scale(" + (1.3 - .3 * EB(P(t, t5, .5))).toFixed(3) + ")");
    };
  };

  /* jalons : une frise de dates à l'encre. v.de, v.a : bornes (années) ; v.items = [[année, titre, précision], …] ;
     l'item k au repère {id.k} ; au-dessus et au-dessous de l'axe en alternance (v.haut = indices forcés au-dessus). */
  SERIE_ILLU.jalons = function (s, v) {
    prep();
    var g = sv("g", {}, s), W_ = v.w, y0 = Math.round(v.h / 2), x0 = 40, x1 = W_ - 40;
    function X(a) {
      if (v.regulier) { var k = v.items.map(function (it) { return it[0]; }).indexOf(a); return x0 + 90 + k * (x1 - x0 - 180) / Math.max(1, v.items.length - 1); }
      return x0 + (a - v.de) / (v.a - v.de) * (x1 - x0);
    }
    var axe = encre(g, "M" + x0 + " " + y0 + " H" + x1, { c: C.sa, ep: 2.6 }), axe2 = encre(g, "M" + x0 + " " + (y0 + 5) + " H" + x1, { c: C.sa, ep: 1 });
    var its = v.items.map(function (it, i) {
      var x = X(it[0]), haut = v.cote ? v.cote[i] > 0 : i % 2 === 0, dy = haut ? -1 : 1;
      var tige = encre(g, "M" + x + " " + y0 + " V" + (y0 + dy * 46), { ep: 1.6 });
      var pt = sv("circle", { cx: x, cy: y0 + 2, r: 6, fill: C.sa }, g);
      var an = lbl(s, x, haut ? y0 - 92 : y0 + 52, String(it[3] || it[0]), "r g");
      var ti = lbl(s, x, haut ? y0 - 146 : y0 + 96, it[1], "");
      var pr = it[2] ? lbl(s, x, haut ? y0 - 186 : y0 + 136, it[2], "it p") : null;
      if (!haut && pr) pr.style.top = (y0 + 136) + "px";
      if (haut && pr) { ti.style.top = (y0 - 186) + "px"; pr.style.top = (y0 - 146) + "px"; }
      return { tige: tige, pt: pt, an: an, ti: ti, pr: pr };
    });
    return function (t, st) {
      trace(axe, EIO(P(st.tl, 0, .9))); trace(axe2, EIO(P(st.tl, .1, .9)));
      its.forEach(function (x, i) {
        var tk = et(v, String(i + 1), .8 + i * .6);
        trace(x.tige, P(t, tk, .25)); op(x.pt, E(P(t, tk, .3)));
        montre(x.an, t, tk + .1); montre(x.ti, t, tk + .25); if (x.pr) montre(x.pr, t, tk + .45);
      });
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
