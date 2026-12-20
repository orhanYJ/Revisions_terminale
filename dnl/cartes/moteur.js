/* Cartes animées DNL — moteur commun (globe d3-geo sur canvas, lecteur type vidéo).
   Données : window.CARTE, produites par outils/cartes-animees/generer.py.
   Le rendu est une fonction pure du temps t : on peut lire, mettre en pause, revenir, glisser sans à-coup. */
(function () {
  "use strict";
  var C = window.CARTE, d3 = window.d3;
  var Q = new URLSearchParams(location.search);
  var EMBED = Q.get("embed") === "1";
  // ?pilote=1 : image seule (sans commandes ni texte de légende), pour la vidéo du chapitre (dnl/serie/), qui fixe l'instant par CARTE_API.rendre(t)
  var PILOTE = Q.get("pilote") === "1";
  if (PILOTE) document.documentElement.classList.add("pilote");
  var LANG = Q.get("lang") === "en" ? "en" : "fr";
  var UI = {
    fr: { lancer: "Lancer la carte animée", lire: "Lecture", pause: "Pause", prec: "Date précédente", suiv: "Date suivante",
          arret: "Pause à chaque date", voix: "Voix", plein: "Plein écran", quitter: "Quitter le plein écran", partie: "Partie",
          sansVoix: "La voix n'est pas disponible sur cet appareil.", hors: "complément", ouvrir: "Ouvrir en grand" },
    en: { lancer: "Play the animated map", lire: "Play", pause: "Pause", prec: "Previous date", suiv: "Next date",
          arret: "Pause at each date", voix: "Voice", plein: "Full screen", quitter: "Exit full screen", partie: "Part",
          sansVoix: "Voice is not available on this device.", hors: "extra", ouvrir: "Open full size" }
  };
  // libellés propres à une carte (G1 : « étape » plutôt que « date »)
  if (C.ui) Object.keys(C.ui).forEach(function (l) { if (UI[l]) Object.keys(C.ui[l]).forEach(function (k) { UI[l][k] = C.ui[l][k]; }); });
  var SEA = "#D9E5EB", LAND = "#EFE8D8", EDGE = "#B9AB89", INK = "#17233F", PAPER = "#F7F3EA";

  /* ---------- couleurs ---------- */
  function hex(h) {
    if (!h) return null;
    var n = parseInt(h.slice(1), 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  // style = [r, g, b, a, hr, hg, hb, ha] : remplissage puis hachures
  function style(spec, defaut) {
    if (!spec) return defaut.slice();
    var f = hex(spec[0]), h = hex(spec[1]);
    return [f ? f[0] : 0, f ? f[1] : 0, f ? f[2] : 0, f ? 1 : 0, h ? h[0] : 0, h ? h[1] : 0, h ? h[2] : 0, h ? 1 : 0];
  }
  function mix(a, b, t, o) {
    for (var k = 0; k < 8; k += 4) {
      var a0 = a[k + 3], a1 = b[k + 3];
      for (var j = 0; j < 3; j++) {
        var x = a0 === 0 ? b[k + j] : a[k + j], y = a1 === 0 ? a[k + j] : b[k + j];
        o[k + j] = x + (y - x) * t;
      }
      o[k + 3] = a0 + (a1 - a0) * t;
    }
    return o;
  }
  function rgba(s, k, al) { return "rgba(" + (s[k] | 0) + "," + (s[k + 1] | 0) + "," + (s[k + 2] | 0) + "," + (s[k + 3] * (al == null ? 1 : al)).toFixed(3) + ")"; }
  function same(a, b) { for (var k = 0; k < 8; k++) if (Math.abs(a[k] - b[k]) > 0.01) return false; return true; }

  /* ---------- données ---------- */
  function feat(mp) {
    return { type: "Feature", geometry: { type: "MultiPolygon", coordinates: mp.map(function (poly) { return poly.map(function (r) { return r.map(function (p) { return [p[0] / 100, p[1] / 100]; }); }); }) } };
  }
  var OV = {}; (C.overlay || []).forEach(function (id) { OV[id] = 1; });
  var PIECES = C.pieces.map(function (p, i) {
    var g = feat(p.g), m = feat(p.m), f = p.f ? feat(p.f) : m;
    var c = d3.geoCentroid(g), r = 0;
    g.geometry.coordinates.forEach(function (poly) { poly[0].forEach(function (q) { r = Math.max(r, d3.geoDistance(c, q)); }); });
    return { id: p.id, i: i, g: g, m: m, f: f, c: c, r: r, ov: !!OV[p.id], clip: p.id === "sov41" };
  });
  var IDX = {}; PIECES.forEach(function (p) { IDX[p.id] = p.i; });
  var DEF_BASE = style([LAND, null], null), DEF_OV = [0, 0, 0, 0, 0, 0, 0, 0];
  var SC = C.scenes, N = SC.length;
  var STY = [], cur = PIECES.map(function (p) { return p.ov ? DEF_OV.slice() : DEF_BASE.slice(); });
  SC.forEach(function (s) {
    Object.keys(s.st || {}).forEach(function (id) {
      if (IDX[id] == null) throw new Error("pièce inconnue : " + id);
      cur[IDX[id]] = style(s.st[id], PIECES[IDX[id]].ov ? DEF_OV : DEF_BASE);
    });
    STY.push(cur.map(function (x) { return x.slice(); }));
  });
  var FR = {}; Object.keys(C.fronts || {}).forEach(function (k) { FR[k] = { pts: C.fronts[k].pts.map(function (p) { return [p[0] / 100, p[1] / 100]; }), occ: C.fronts[k].occ }; });
  var LB = C.labels || {};
  SC.forEach(function (s) {
    (s.arrows || []).forEach(function (a) { a.P = a.pts.map(function (p) { return [p[0] / 100, p[1] / 100]; }); });
    s.labels = s.labels || []; s.pins = s.pins || []; s.arrows = s.arrows || []; s.marques = s.marques || [];
  });
  // route d'un navire (G1) : polyligne [lon, lat] et abscisse curviligne relative ; nav = [s0, s1] dans chaque scène
  var RT = null;
  if (C.route) {
    RT = { P: C.route.map(function (p) { return [p[0] / 100, p[1] / 100]; }), L: [0] };
    for (var r = 1; r < RT.P.length; r++) RT.L.push(RT.L[r - 1] + d3.geoDistance(RT.P[r - 1], RT.P[r]));
    var tot = RT.L[RT.L.length - 1];
    RT.L = RT.L.map(function (x) { return x / tot; });
  }
  function routeAt(s) {
    s = Math.max(0, Math.min(1, s));
    var L = RT.L, j = 0;
    while (j < L.length - 2 && L[j + 1] < s) j++;
    var f = L[j + 1] > L[j] ? (s - L[j]) / (L[j + 1] - L[j]) : 0;
    return { p: d3.geoInterpolate(RT.P[j], RT.P[j + 1])(Math.max(0, Math.min(1, f))), j: j };
  }
  // morceau de route entre deux abscisses, en LineString
  function routeEntre(a, b) {
    var A = routeAt(a), B = routeAt(b), c = [A.p];
    for (var j = A.j + 1; j <= B.j; j++) c.push(RT.P[j]);
    c.push(B.p);
    return { type: "LineString", coordinates: c };
  }

  /* ---------- temps ---------- */
  var RHO = 1.42, RHO2 = RHO * RHO, RHO4 = RHO2 * RHO2;
  function zoomPath(c0, k0, c1, k1) {
    var w0 = 2 / k0, w1 = 2 / k1, d1 = d3.geoDistance(c0, c1), S, f;
    var gi = d3.geoInterpolate(c0, c1);
    if (d1 < 1e-5) {
      S = Math.log(w1 / w0) / RHO;
      f = function (s) { return { c: c1, k: 2 / (w0 * Math.exp(RHO * s * S)) }; };
    } else {
      var d2 = d1 * d1, b0 = (w1 * w1 - w0 * w0 + RHO4 * d2) / (2 * w0 * RHO2 * d1), b1 = (w1 * w1 - w0 * w0 - RHO4 * d2) / (2 * w1 * RHO2 * d1);
      var r0 = Math.log(Math.sqrt(b0 * b0 + 1) - b0), r1 = Math.log(Math.sqrt(b1 * b1 + 1) - b1);
      S = (r1 - r0) / RHO;
      f = function (s) {
        s *= S;
        var ch = Math.cosh(r0), u = w0 / (RHO2 * d1) * (ch * Math.tanh(RHO * s + r0) - Math.sinh(r0));
        return { c: gi(Math.max(0, Math.min(1, u))), k: 2 / (w0 * ch / Math.cosh(RHO * s + r0)) };
      };
    }
    return { S: Math.abs(S) || 0, f: f };
  }
  var START = [], TOT = 0, ZP = [], TC = [];
  SC.forEach(function (s, i) {
    START.push(TOT); TOT += s.d;
    if (i === 0) { ZP.push(null); TC.push(0); return; }
    var a = SC[i - 1].cam, b = s.cam;
    var z = zoomPath([a[0], a[1]], a[2], [b[0], b[1]], b[2]);
    ZP.push(z);
    TC.push(z.S < 0.02 ? 0 : Math.max(1.3, Math.min(5.2, z.S * 0.8 + 0.7)) * (s.lent || 1));
  });
  START.push(TOT);
  // la caméra suit le navire quand une scène le fait avancer d'une escale à l'autre (caméra centrée sur lui avant et après)
  var SUIT = SC.map(function (s, i) {
    if (!RT || !s.nav || s.nav[0] === s.nav[1] || i === 0 || !TC[i]) return false;
    var a = SC[i - 1].cam, b = s.cam;
    return d3.geoDistance([a[0], a[1]], routeAt(s.nav[0]).p) < 0.02 && d3.geoDistance([b[0], b[1]], routeAt(s.nav[1]).p) < 0.02;
  });
  function navS(i, u) {
    var n = SC[i].nav;
    if (!n) return null;
    if (n[0] === n[1]) return n[0];
    return n[0] + (n[1] - n[0]) * ease(u / (TC[i] || 3));
  }
  function sceneAt(t) { var i = 0; while (i < N - 1 && t >= START[i + 1]) i++; return i; }
  var ease = function (x) { x = Math.max(0, Math.min(1, x)); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  var clamp01 = function (x) { return Math.max(0, Math.min(1, x)); };
  function cdelay(i) { return Math.min(TC[i] * 0.55, 2.4); }

  /* ---------- page ---------- */
  var root = document.getElementById("carte");
  root.className = "carte" + (EMBED ? " embed" : "") + (PILOTE ? " pilote" : "");
  root.innerHTML =
    '<div class="vue"><canvas></canvas>' +
      '<div class="chip"><span class="chip-p"></span><span class="chip-d"></span></div>' +
      '<button class="go" type="button"><span class="go-i">▶</span><span class="go-t"></span></button>' +
      '<div class="leg"><div class="leg-d"></div><div class="leg-t"></div><div class="leg-x"></div><div class="leg-k"></div></div>' +
    '</div>' +
    '<div class="ctl">' +
      '<div class="barre"><div class="rail"><div class="plein"></div></div><div class="ticks"></div><input type="range" min="0" step="0.01" aria-label="timeline"></div>' +
      '<div class="btns">' +
        '<button class="b-prec" type="button">⏮</button><button class="b-lire" type="button">▶</button><button class="b-suiv" type="button">⏭</button>' +
        '<span class="tps"></span><span class="sp"></span>' +
        '<label class="opt"><input type="checkbox" class="o-arret"> <span class="o-arret-t"></span></label>' +
        '<label class="opt"><input type="checkbox" class="o-voix"> <span class="o-voix-t"></span></label>' +
        '<button class="b-plein" type="button">⛶</button>' +
      '</div>' +
    '</div>';
  var $ = function (s) { return root.querySelector(s); };
  var vue = $(".vue"), cv = $("canvas"), ctx = cv.getContext("2d");
  var range = $(".barre input"), plein = $(".plein"), ticks = $(".ticks");
  var legD = $(".leg-d"), legT = $(".leg-t"), legX = $(".leg-x"), legK = $(".leg-k"), leg = $(".leg");
  var chipP = $(".chip-p"), chipD = $(".chip-d");
  range.max = TOT;
  SC.forEach(function (s, i) {
    var m = document.createElement("button");
    m.type = "button"; m.className = "tick" + (s.part !== (SC[i - 1] || {}).part ? " tick-p" : "");
    m.style.left = (START[i] / TOT * 100) + "%";
    m.addEventListener("click", function () { aller(START[i] + 0.001); });
    ticks.appendChild(m);
  });

  var proj = d3.geoOrthographic().clipAngle(90).precision(0.8);
  var path = d3.geoPath(proj, ctx), chaine = d3.geoPath(proj);
  // cache des tracés : tant que la caméra ne bouge pas, chaque pièce est projetée une seule fois (Path2D)
  var cache = null, cacheKey = null, prevKey = null, useCache = false;
  function trace(id, geom) {
    if (!useCache) { ctx.beginPath(); path(geom); return true; }
    var p = cache[id];
    if (p === undefined) { var st = chaine(geom); p = cache[id] = st ? new Path2D(st) : null; }
    return p;
  }
  function remplir(p) { if (p === true) ctx.fill(); else if (p) ctx.fill(p); }
  function contour(p) { if (p === true) ctx.stroke(); else if (p) ctx.stroke(p); }
  function decouper(p) { if (p === true) ctx.clip(); else if (p) ctx.clip(p); else { ctx.beginPath(); ctx.rect(0, 0, 0, 0); ctx.clip(); } }   // pièce hors champ : rien à découper
  var W = 0, H = 0, DPR = 1, R0 = 1, DPRMAX = 2, lent = 0;
  var grat = d3.geoGraticule().step([15, 15])();
  var pats = {};
  function motif(rgb) {
    var k = rgb.join(",");
    if (pats[k]) return pats[k];
    var c = document.createElement("canvas"), s = Math.round(8 * DPR);
    c.width = c.height = s;
    var x = c.getContext("2d");
    x.strokeStyle = "rgb(" + k + ")"; x.lineWidth = 2.2 * DPR;
    x.beginPath(); x.moveTo(-1, s + 1); x.lineTo(s + 1, -1); x.moveTo(-1 - s, s + 1); x.lineTo(1, -1); x.moveTo(s - 1, 2 * s + 1); x.lineTo(2 * s + 1, s - 1); x.stroke();
    return (pats[k] = ctx.createPattern(c, "repeat"));
  }
  function taille() {
    var w = PILOTE ? (+Q.get("w") || window.innerWidth) : vue.clientWidth;
    var narrow = !PILOTE && w < 640;
    var full = document.fullscreenElement === root;
    var h = PILOTE ? (+Q.get("h") || window.innerHeight) : full ? Math.max(240, window.innerHeight - $(".ctl").offsetHeight - (narrow ? leg.offsetHeight : 0)) : (narrow ? Math.round(Math.min(w * 1.05, window.innerHeight * 0.62)) : Math.round(w * 9 / 16));
    root.classList.toggle("etroit", narrow);
    DPR = PILOTE ? (+Q.get("dpr") || 3) : Math.min(DPRMAX, window.devicePixelRatio || 1);
    W = w; H = h;
    cv.style.width = w + "px"; cv.style.height = h + "px";
    cv.width = Math.round(w * DPR); cv.height = Math.round(h * DPR);
    R0 = Math.min(w, h) * 0.46;
    pats = {};
    proj.clipExtent([[-20, -20], [w + 20, h + 20]]);
    hauteurLeg();
    rendre(T);
    hauteur();
  }

  /* ---------- rendu ---------- */
  var T = 0, playing = false, last = 0, lastScene = -1, tmp = [0, 0, 0, 0, 0, 0, 0, 0];
  function camAt(t) {
    var i = sceneAt(t), u = t - START[i], b = SC[i].cam;
    if (i > 0 && TC[i] > 0 && u < TC[i]) {
      var z = ZP[i].f(ease(u / TC[i]));
      if (SUIT[i]) return { c: routeAt(navS(i, u)).p, k: z.k, i: i, u: u };
      return { c: z.c, k: z.k, i: i, u: u };
    }
    return { c: [b[0], b[1]], k: b[2], i: i, u: u };
  }
  function vis(p, cam, marge) { return d3.geoDistance(p, cam.c) < Math.PI / 2 - (marge || 0.02); }
  function frontAt(i, u) {
    var a = i > 0 ? SC[i - 1].front : null, b = SC[i].front;
    var t0 = cdelay(i) + (SC[i].fdelay || 0), dur = SC[i].fdur || 1.6;
    var x = i === 0 ? 1 : ease((u - t0) / dur);
    if (!a && !b) return null;
    if (a && b && a !== b) {
      var A = FR[a].pts, B = FR[b].pts, P = new Array(A.length);
      for (var j = 0; j < A.length; j++) P[j] = [A[j][0] + (B[j][0] - A[j][0]) * x, A[j][1] + (B[j][1] - A[j][1]) * x];
      var occ = FR[a].occ + (FR[b].occ - FR[a].occ) * clamp01(x * 6);
      return { P: P, al: 1, occ: occ };
    }
    var k = b || a, al = b ? (a ? 1 : x) : 1 - x;
    return { P: FR[k].pts, al: al, occ: FR[k].occ };
  }
  function ligneEcran(P, n) {
    var out = [];
    for (var j = 0; j < n; j++) out.push(proj(P[j]));
    return out;
  }
  function fleche(a, cam, p, al) {
    if (p <= 0 || al <= 0) return;
    var P = a.P, n = P.length, vu = 0;
    for (var j = 0; j < n; j++) if (vis(P[j], cam, 0.05)) vu++;
    if (vu < n * 0.6) return;
    var S = ligneEcran(P, n), L = [0];
    for (j = 1; j < n; j++) L.push(L[j - 1] + Math.hypot(S[j][0] - S[j - 1][0], S[j][1] - S[j - 1][1]));
    var lim = L[n - 1] * p, w = (a.w || 3) * Math.min(1.25, Math.max(0.8, Math.sqrt(cam.k / 3)));
    var pts = [S[0]];
    for (j = 1; j < n; j++) {
      if (L[j] <= lim) { pts.push(S[j]); continue; }
      var f = (lim - L[j - 1]) / (L[j] - L[j - 1] || 1);
      pts.push([S[j - 1][0] + (S[j][0] - S[j - 1][0]) * f, S[j - 1][1] + (S[j][1] - S[j - 1][1]) * f]);
      break;
    }
    if (pts.length < 2) return;
    var e = pts[pts.length - 1], q = pts[pts.length - 2];
    var ang = Math.atan2(e[1] - q[1], e[0] - q[0]), hl = a.nohead ? 0 : w * 3.2;
    var base = [e[0] - Math.cos(ang) * hl * 0.6, e[1] - Math.sin(ang) * hl * 0.6];
    ctx.save();
    ctx.globalAlpha = al;
    ctx.lineCap = "round"; ctx.lineJoin = "round";
    if (a.dash) ctx.setLineDash([w * 2.4, w * 1.8]);
    for (var pass = 0; pass < 2; pass++) {
      ctx.strokeStyle = pass ? a.col : "rgba(247,243,234,.9)";
      ctx.lineWidth = pass ? w : w + 3.2;
      ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
      for (j = 1; j < pts.length - 1; j++) ctx.lineTo(pts[j][0], pts[j][1]);
      ctx.lineTo(base[0], base[1]);
      ctx.stroke();
    }
    ctx.setLineDash([]);
    if (a.nohead) { ctx.restore(); return; }
    ctx.fillStyle = a.col; ctx.strokeStyle = "rgba(247,243,234,.9)"; ctx.lineWidth = 1.6;
    ctx.beginPath();
    ctx.moveTo(e[0], e[1]);
    ctx.lineTo(e[0] - Math.cos(ang - 0.45) * hl, e[1] - Math.sin(ang - 0.45) * hl);
    ctx.lineTo(e[0] - Math.cos(ang + 0.45) * hl, e[1] - Math.sin(ang + 0.45) * hl);
    ctx.closePath(); ctx.stroke(); ctx.fill();
    ctx.restore();
  }
  // symboles des lieux de géographie : port (carré), détroit (losange), base navale (triangle)
  var SYM = { port: "#17233F", detroit: "#8E2F2A", base: "#3E5A7A" };
  function symbole(t, xy, al, r) {
    ctx.save(); ctx.globalAlpha = al;
    ctx.beginPath();
    if (t === "port") ctx.rect(xy[0] - r, xy[1] - r, 2 * r, 2 * r);
    else if (t === "detroit") { ctx.moveTo(xy[0], xy[1] - r * 1.35); ctx.lineTo(xy[0] + r * 1.35, xy[1]); ctx.lineTo(xy[0], xy[1] + r * 1.35); ctx.lineTo(xy[0] - r * 1.35, xy[1]); ctx.closePath(); }
    else { ctx.moveTo(xy[0], xy[1] - r * 1.4); ctx.lineTo(xy[0] + r * 1.3, xy[1] + r); ctx.lineTo(xy[0] - r * 1.3, xy[1] + r); ctx.closePath(); }
    ctx.fillStyle = SYM[t]; ctx.fill(); ctx.lineWidth = 1.5; ctx.strokeStyle = "#fff"; ctx.stroke();
    ctx.restore();
  }
  // porte-conteneurs vu de dessus, orienté selon la route (ang en radians, à l'écran)
  function navire(xy, ang, l, sillage) {
    ctx.save();
    ctx.translate(xy[0], xy[1]); ctx.rotate(ang);
    var w = l * 0.3, h = l / 2;
    if (sillage > 0) {
      ctx.globalAlpha = 0.55 * sillage; ctx.strokeStyle = "#fff"; ctx.lineWidth = 2; ctx.lineCap = "round";
      ctx.beginPath(); ctx.moveTo(-h, -w * 0.35); ctx.lineTo(-h - l * 0.9, -w * 1.2); ctx.moveTo(-h, w * 0.35); ctx.lineTo(-h - l * 0.9, w * 1.2); ctx.stroke();
      ctx.globalAlpha = 1;
    }
    ctx.beginPath();
    ctx.moveTo(h, 0); ctx.lineTo(h - w * 0.9, -w / 2); ctx.lineTo(-h, -w / 2); ctx.lineTo(-h, w / 2); ctx.lineTo(h - w * 0.9, w / 2); ctx.closePath();
    ctx.lineWidth = 3; ctx.strokeStyle = "rgba(247,243,234,.95)"; ctx.stroke();
    ctx.fillStyle = "#17233F"; ctx.fill();
    var cols = ["#B8564C", "#B8924F", "#4F7CA6", "#3E6259", "#C98E3F"], x0 = -h + l * 0.2, x1 = h - w * 1.05, n = 5, pas = (x1 - x0) / n;
    for (var k = 0; k < n; k++) {
      ctx.fillStyle = cols[k % cols.length]; ctx.fillRect(x0 + k * pas + 0.6, -w / 2 + 1.4, pas - 1.2, w / 2 - 1.8);
      ctx.fillStyle = cols[(k + 2) % cols.length]; ctx.fillRect(x0 + k * pas + 0.6, 0.4, pas - 1.2, w / 2 - 1.8);
    }
    ctx.fillStyle = "#fff"; ctx.fillRect(-h + l * 0.05, -w / 2 + 1, l * 0.1, w - 2);
    ctx.restore();
  }
  function texte(t, x, y, opt) {
    ctx.font = opt.font;
    ctx.textAlign = opt.align || "center"; ctx.textBaseline = "middle";
    var lignes = String(t).split("\n"), lh = opt.lh || 14;
    lignes.forEach(function (l, j) {
      var yy = y + (j - (lignes.length - 1) / 2) * lh;
      if (opt.halo) { ctx.lineWidth = 3.4; ctx.strokeStyle = opt.halo; ctx.lineJoin = "round"; ctx.strokeText(l, x, yy); }
      ctx.fillStyle = opt.col; ctx.fillText(l, x, yy);
    });
  }
  function alphaMembre(i, u, id, cle) {
    var ici = SC[i][cle].indexOf(id) >= 0, avant = i > 0 && SC[i - 1][cle].indexOf(id) >= 0;
    if (ici) return avant ? 1 : clamp01((u - cdelay(i) * 0.6) / 0.8);
    return avant ? 1 - clamp01(u / 0.7) : 0;
  }
  // fond sous un nom de mer ou de région, à la fin de la scène i (calculé une fois par scène)
  var FOND = {};
  function fondSombre(i, id, p) {
    var k = i + "|" + id;
    if (FOND[k] != null) return FOND[k];
    var c = null;
    for (var j = 0; j < PIECES.length; j++) {
      var s = STY[i][j];
      if (PIECES[j].clip || s[3] < 0.5) continue;
      if (d3.geoContains(PIECES[j].g, p)) c = s;
    }
    var lum = c ? (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255 : 1;
    return (FOND[k] = lum < 0.55);
  }
  // pose des noms : pastilles d'abord, puis villes, pays, mers ; un nom ne recouvre ni un autre nom, ni un point,
  // ni le cartouche ou la légende posés sur la carte, et reste dans le cadre ; un nom de pays ou de mer qui ne trouve
  // pas de place n'est pas écrit
  function boite(e, dx, dy) {
    ctx.font = e.opt.font;
    var l = String(e.txt).split("\n"), w = 0;
    l.forEach(function (x) { w = Math.max(w, ctx.measureText(x).width); });
    var h = l.length * e.opt.lh, al = dx < 0 ? "right" : (dx === 0 ? "center" : "left");
    var x = e.xy[0] + dx, y = e.xy[1] + dy;
    var x0 = al === "center" ? x - w / 2 : (al === "right" ? x - w : x);
    return { x: x0 - 1, y: y - h / 2 - 1, w: w + 2, h: h + 2, tx: x, ty: y, al: al };
  }
  function heurte(b, L) {
    for (var k = 0; k < L.length; k++) {
      var o = L[k];
      if (Math.min(b.x + b.w, o.x + o.w) - Math.max(b.x, o.x) > 2 && Math.min(b.y + b.h, o.y + o.h) - Math.max(b.y, o.y) > 2) return true;
    }
    return false;
  }
  function dedans(b) { return b.x >= 2 && b.y >= 2 && b.x + b.w <= W - 2 && b.y + b.h <= H - 2; }
  function caler(b) {
    var x = Math.max(2, Math.min(W - 2 - b.w, b.x)), y = Math.max(2, Math.min(H - 2 - b.h, b.y));
    return { x: x, y: y, w: b.w, h: b.h, tx: b.tx + (x - b.x), ty: b.ty + (y - b.y), al: b.al };
  }
  function couvertures() {
    var r = [], vr = vue.getBoundingClientRect();
    [leg].concat([].slice.call(root.querySelectorAll(".chip span"))).forEach(function (el) {
      if (!el.textContent) return;
      var b = el.getBoundingClientRect();
      if (b.width && b.top < vr.bottom && b.bottom > vr.top) r.push({ x: b.left - vr.left, y: b.top - vr.top, w: b.width, h: b.height });
    });
    return r;
  }
  function poser(E, obst) {
    var pris = couvertures().concat(obst), places = [];
    E.forEach(function (e, n) { e.n = n; });
    E.sort(function (a, b) { return a.rang - b.rang || a.n - b.n; });
    E.forEach(function (e) {
      if (e.xy[0] < 0 || e.xy[0] > W || e.xy[1] < 0 || e.xy[1] > H) return;   // point hors du cadre : rien à écrire
      var c = [], h0 = boite(e, 0, 0).h;
      if (e.rang <= 1) {
        c.push([e.dx, e.dy]);
        if (e.dx !== 0) c.push([-e.dx, e.dy]);
        c.push([0, -(h0 / 2 + 9)], [0, h0 / 2 + 9]);
        if (e.dx === 0) c.push([11, 0], [-11, 0]);
      } else c.push([0, 0], [0, -(h0 + 3)], [0, h0 + 3]);
      var choix = null;
      for (var k = 0; k < c.length && !choix; k++) {
        var b = boite(e, c[k][0], c[k][1]);
        if (dedans(b) && !heurte(b, pris)) choix = b;
      }
      if (!choix) {
        var b0 = caler(boite(e, c[0][0], c[0][1]));
        if (e.rang <= 1 || !heurte(b0, pris)) choix = b0;
      }
      if (!choix) return;
      pris.push(choix);
      ctx.save(); ctx.globalAlpha = e.al;
      texte(e.txt, choix.tx, choix.ty, { font: e.opt.font, col: e.opt.col, halo: e.opt.halo, lh: e.opt.lh, align: choix.al });
      ctx.restore();
    });
  }
  function rendre(t) {
    if (PILOTE) T = t;   // la vidéo fixe l'instant : un redimensionnement redessine ce même instant
    if (!W) return;
    var cam = camAt(t), i = cam.i, u = cam.u;
    var OFF = PILOTE ? 0 : (W >= 640 ? Math.min(W * 0.13, 170) : 0);
    proj.rotate([-cam.c[0], -cam.c[1]]).scale(R0 * cam.k).translate([W / 2 + OFF, H / 2]);
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    ctx.fillStyle = PAPER; ctx.fillRect(0, 0, W, H);
    var dpx = R0 * cam.k * Math.PI / 180, fin = dpx < 6 ? "g" : (dpx < 26 ? "m" : "f");
    var key = cam.c[0].toFixed(5) + "," + cam.c[1].toFixed(5) + "," + cam.k.toFixed(5) + "," + W + "," + H + "," + fin;
    useCache = key === prevKey;
    if (useCache && cacheKey !== key) { cache = {}; cacheKey = key; }
    prevKey = key;
    // mer et graticule
    var SPH = trace("_sph", { type: "Sphere" });
    var R = R0 * cam.k, gr = ctx.createRadialGradient(W / 2 + OFF - R * 0.3, H / 2 - R * 0.35, R * 0.1, W / 2 + OFF, H / 2, R * 1.02);
    gr.addColorStop(0, "#E6EEF2"); gr.addColorStop(1, "#C9D9E1");
    ctx.fillStyle = cam.k > 3 ? SEA : gr; remplir(SPH);
    var GR = trace("_grat", grat); ctx.strokeStyle = "rgba(23,35,63,.07)"; ctx.lineWidth = 0.7; contour(GR);
    // pièces
    var vueAng = Math.asin(Math.min(1, Math.hypot(W, H) / 2 / R));
    var t0 = cdelay(i), cx = i === 0 ? 1 : ease((u - t0) / 1.6);
    var A = i > 0 ? STY[i - 1] : STY[0], B = STY[i];
    var bord = cam.k > 6 ? 0.8 : 0.55;
    for (var j = 0; j < PIECES.length; j++) {
      var p = PIECES[j];
      if (p.clip) continue;
      var s = same(A[j], B[j]) ? B[j] : mix(A[j], B[j], cx, tmp);
      if (s[3] < 0.003 && s[7] < 0.003) continue;
      if (d3.geoDistance(p.c, cam.c) - p.r > Math.min(Math.PI / 2, vueAng) + 0.05) continue;
      var tr = trace(p.id, p[fin]);
      if (!tr) continue;
      if (s[3] > 0.003) { ctx.fillStyle = rgba(s, 0); remplir(tr); }
      if (s[7] > 0.003) { ctx.save(); ctx.globalAlpha = s[7]; ctx.fillStyle = motif([s[4] | 0, s[5] | 0, s[6] | 0]); remplir(tr); ctx.restore(); }
      ctx.lineWidth = bord; ctx.strokeStyle = p.ov ? "rgba(255,255,255," + (0.75 * Math.max(s[3], s[7])).toFixed(2) + ")" : EDGE; contour(tr);
    }
    // front de l'Est et territoire occupé
    var fr = frontAt(i, u);
    if (fr && fr.al > 0.003) {
      var P = fr.P, n = P.length, sov = PIECES[IDX.sov41];
      if (fr.occ > 0.003 && sov) {
        var poly = P.slice();
        var nord = P[0], sud = P[n - 1];
        poly.push([sud[0], 42.5], [18.5, 42.5], [18.5, 62.5], [nord[0], 62.5], nord);
        ctx.save();
        var tc = trace("sov41", sov[fin]);
        if (tc) decouper(tc); else { ctx.beginPath(); ctx.rect(0, 0, 0, 0); ctx.clip(); }
        ctx.beginPath(); path({ type: "Polygon", coordinates: [poly] });
        ctx.globalAlpha = fr.al * fr.occ; ctx.fillStyle = C.occ || "#B8564C"; ctx.fill();
        ctx.restore();
      }
      var S = [];
      for (var q = 0; q < n; q++) if (vis(P[q], cam)) S.push(proj(P[q])); else S.push(null);
      ctx.save(); ctx.globalAlpha = fr.al; ctx.lineJoin = "round"; ctx.lineCap = "round";
      for (var pass = 0; pass < 2; pass++) {
        ctx.strokeStyle = pass ? "#2B0E0C" : "rgba(247,243,234,.95)"; ctx.lineWidth = pass ? 2.6 : 5.6;
        ctx.beginPath(); var on = false;
        S.forEach(function (pt) { if (!pt) { on = false; return; } if (on) ctx.lineTo(pt[0], pt[1]); else { ctx.moveTo(pt[0], pt[1]); on = true; } });
        ctx.stroke();
      }
      ctx.restore();
    }
    // flèches : celles de la scène précédente s'effacent, les nouvelles se tracent
    if (i > 0) SC[i - 1].arrows.forEach(function (a) {
      if (SC[i].arrows.some(function (b) { return b.id === a.id; })) return;
      fleche(a, cam, 1, 1 - clamp01(u / 0.8));
    });
    SC[i].arrows.forEach(function (a, k) {
      var deja = i > 0 && SC[i - 1].arrows.some(function (b) { return b.id === a.id; });
      var d0 = cdelay(i) + 0.35 + k * (a.dt != null ? a.dt : 0.45);
      fleche(a, cam, deja ? 1 : ease((u - d0) / (a.dur || 1.9)), 1);
    });
    // route du navire : ce qui reste à parcourir en pointillé léger, le chemin parcouru en trait plein, puis le navire
    var obstNav = [];
    if (RT) {
      var sN = navS(i, u);
      if (sN != null) {
        ctx.save(); ctx.lineJoin = "round"; ctx.lineCap = "round";
        if (sN < 0.999) {
          ctx.setLineDash([5, 6]); ctx.strokeStyle = "rgba(28,79,124,.42)"; ctx.lineWidth = 1.6;
          ctx.beginPath(); path(routeEntre(sN, 1)); ctx.stroke(); ctx.setLineDash([]);
        }
        if (sN > 0.0005) {
          var fait = routeEntre(0, sN);
          ctx.strokeStyle = "rgba(247,243,234,.9)"; ctx.lineWidth = 5; ctx.beginPath(); path(fait); ctx.stroke();
          ctx.strokeStyle = "#1C4F7C"; ctx.lineWidth = 2.6; ctx.beginPath(); path(fait); ctx.stroke();
        }
        ctx.restore();
        var pos = routeAt(sN).p;
        if (vis(pos, cam)) {
          var e = 0.0012, pa = proj(routeAt(Math.max(0, sN - e)).p), pb = proj(routeAt(Math.min(1, sN + e)).p);
          var xyN = proj(pos), lN = Math.max(22, Math.min(34, 20 + cam.k * 0.7));
          var bouge = SC[i].nav[0] !== SC[i].nav[1] && u < (TC[i] || 3) ? 1 : 0;
          navire(xyN, Math.atan2(pb[1] - pa[1], pb[0] - pa[0]), lN, bouge);
          obstNav.push({ x: xyN[0] - lN * 0.6, y: xyN[1] - lN * 0.6, w: lN * 1.2, h: lN * 1.2 });
        }
      }
    }
    if (i !== lastScene) majLegende(i);   // avant les noms : la légende posée sur la carte est un obstacle
    // repères d'événements (pastilles qui pulsent) ; leur nom est posé plus bas avec les autres étiquettes
    var poses = [], obst = obstNav || [];
    // marques : ports, détroits et bases déjà rencontrés, gardés sur la carte sans leur nom
    var mids = SC[i].marques.concat(i > 0 ? SC[i - 1].marques : []);
    mids.forEach(function (id, k) {
      if (mids.indexOf(id) !== k || SC[i].labels.indexOf(id) >= 0 || SC[i].pins.indexOf(id) >= 0) return;
      var L = LB[id], al = alphaMembre(i, u, id, "marques");
      if (!L || al <= 0 || !vis(L.p, cam, 0.05)) return;
      var xy = proj(L.p);
      if (SYM[L.t]) symbole(L.t, xy, al * 0.85, 3.2); else { ctx.save(); ctx.globalAlpha = al * 0.85; ctx.beginPath(); ctx.arc(xy[0], xy[1], 2.6, 0, 2 * Math.PI); ctx.fillStyle = "#8E2F2A"; ctx.fill(); ctx.lineWidth = 1.2; ctx.strokeStyle = "#fff"; ctx.stroke(); ctx.restore(); }
    });
    var ids = SC[i].pins.concat(i > 0 ? SC[i - 1].pins : []);
    ids.forEach(function (id, k) {
      if (ids.indexOf(id) !== k) return;
      var L = LB[id], al = alphaMembre(i, u, id, "pins");
      if (!L || al <= 0 || !vis(L.p, cam)) return;
      var xy = proj(L.p), ph = ((t * 0.8) % 1);
      ctx.save(); ctx.globalAlpha = al;
      ctx.beginPath(); ctx.arc(xy[0], xy[1], 6 + ph * 16, 0, 2 * Math.PI);
      ctx.strokeStyle = "rgba(142,47,42," + (0.55 * (1 - ph)).toFixed(2) + ")"; ctx.lineWidth = 2.2; ctx.stroke();
      ctx.beginPath(); ctx.arc(xy[0], xy[1], 5.5, 0, 2 * Math.PI);
      ctx.fillStyle = "#8E2F2A"; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = "#fff"; ctx.stroke();
      ctx.restore();
      obst.push({ x: xy[0] - 6, y: xy[1] - 6, w: 12, h: 12 });
      var dx = L.dx != null ? (L.dx < 0 ? -11 : (L.dx === 0 ? 0 : 11)) : 11, dy = L.dx === 0 ? (L.dy || -16) : 0;
      poses.push({ txt: L[LANG] || L.fr, xy: xy, al: al, rang: 0, dx: dx, dy: dy,
        opt: { font: "700 " + Math.round((W < 640 ? 13 : 14)) + "px Inter, system-ui, sans-serif", col: "#8E2F2A", halo: "rgba(247,243,234,.96)", lh: 15 } });
    });
    // étiquettes
    var lids = SC[i].labels.concat(i > 0 ? SC[i - 1].labels : []);
    var petit = W < 640;
    lids.forEach(function (id, k) {
      if (lids.indexOf(id) !== k || SC[i].pins.indexOf(id) >= 0) return;
      var L = LB[id], al = alphaMembre(i, u, id, "labels");
      if (!L || al <= 0 || !vis(L.p, cam, 0.12)) return;
      var xy = proj(L.p), nom = L[LANG] || L.fr, z = petit ? 0.88 : 1;
      if (L.t === "ville" || L.t === "evt" || SYM[L.t]) {
        if (SYM[L.t]) symbole(L.t, xy, al, 4.2);
        else {
          ctx.save(); ctx.globalAlpha = al;
          ctx.beginPath(); ctx.arc(xy[0], xy[1], 3.2, 0, 2 * Math.PI); ctx.fillStyle = INK; ctx.fill();
          ctx.lineWidth = 1.4; ctx.strokeStyle = "#fff"; ctx.stroke();
          ctx.restore();
        }
        obst.push({ x: xy[0] - 4, y: xy[1] - 4, w: 8, h: 8 });
        poses.push({ txt: nom, xy: xy, al: al, rang: 1, dx: L.dx != null ? L.dx : (SYM[L.t] ? 9 : 7), dy: L.dy || 0,
          opt: { font: (L.t === "evt" || L.t === "detroit" ? "700 " : "600 ") + Math.round(12.5 * z) + "px Inter, system-ui, sans-serif",
            col: L.t === "evt" || L.t === "detroit" ? "#8E2F2A" : INK, halo: "rgba(247,243,234,.95)", lh: 14 * z } });
      } else if (L.t === "mer") {
        // nom de mer ou de région : sur un aplat sombre (l'URSS), il passe en clair pour rester lisible
        var sombre = fondSombre(i, id, L.p);
        poses.push({ txt: nom, xy: xy, al: al, rang: 3, dx: 0, dy: 0,
          opt: { font: "italic 500 " + Math.round(12 * z) + "px Georgia, serif", col: sombre ? "#EEF2F6" : "#4F6F84", halo: sombre ? "rgba(23,35,63,.35)" : null, lh: 14 * z } });
      } else {
        var blanc = L.c === "w" && fondSombre(i, id, L.p);   // nom blanc prévu pour un aplat sombre : à l'encre si le pays n'est pas colorié à cette date
        poses.push({ txt: nom.toUpperCase(), xy: xy, al: al, rang: 2, dx: 0, dy: 0,
          opt: { font: "700 " + Math.round((L.s || 12) * z) + "px Inter, system-ui, sans-serif", col: blanc ? "#fff" : INK,
            halo: blanc ? "rgba(23,35,63,.35)" : "rgba(247,243,234,.92)", lh: 14 * z } });
      }
    });
    poser(poses, obst);
    // anneau de lumière autour du globe en vue lointaine
    if (cam.k < 1.6) {
      var SP2 = trace("_sph", { type: "Sphere" }); ctx.lineWidth = 1.2; ctx.strokeStyle = "rgba(23,35,63,.25)"; contour(SP2);
    }
    var pct = t / TOT * 100;
    plein.style.width = pct + "%";
    if (document.activeElement !== range) range.value = t;
    $(".tps").textContent = mmss(t) + " / " + mmss(TOT);
  }
  function mmss(s) { s = Math.max(0, Math.round(s)); return Math.floor(s / 60) + ":" + ("0" + s % 60).slice(-2); }
  function ecrireLeg(s) {
      legD.textContent = s.date[LANG];
      legT.textContent = s.titre[LANG];
      legX.innerHTML = (s.texte[LANG] || "").replace(/\[hors\]/g, '<span class="hors">' + UI[LANG].hors + "</span>").replace(/\n/g, "<br>");
      legK.innerHTML = (s.cles || []).map(function (k) {
        var c = (C.cles || {})[k];
        if (!c) return "";
        var f = c.c[0], h = c.c[1], st;
        if (SYM[f] || f === "ship") return '<span class="k">' + cleSvg(f) + c[LANG] + "</span>";
        if (f === "line" || f === "dash") st = "background:none;border:0;border-top:3px " + (f === "dash" ? "dashed " : "solid ") + h + ";height:0;margin-top:5px";
        else if (h) st = "background:repeating-linear-gradient(45deg," + h + " 0 2px," + (f || "#F7F3EA") + " 2px 5px)";
        else st = "background:" + f;
        return '<span class="k"><i style="' + st + '"></i>' + c[LANG] + "</span>";
      }).join("");
      chipP.textContent = s.part ? (s.part + " · ") : "";
      chipD.textContent = (C.parties && C.parties[s.part]) ? C.parties[s.part][LANG] : "";
  }
  function cleSvg(f) {
    var d = f === "port" ? '<rect x="3" y="2" width="8" height="8"' : f === "detroit" ? '<path d="M7 0L13 6L7 12L1 6Z"' : f === "base" ? '<path d="M7 1L13 11L1 11Z"' :
      '<path d="M13 6L10 2.5H1V9.5H10Z"';
    return '<svg class="ks" viewBox="0 0 14 12" width="14" height="12" aria-hidden="true">' + d + ' fill="' + (SYM[f] || "#17233F") + '" stroke="#fff" stroke-width="1"/></svg>';
  }
  // sur téléphone, la légende est sous la carte : on lui donne la hauteur de la plus longue,
  // pour que rien ne saute d'une date à l'autre
  function hauteurLeg() {
    leg.style.minHeight = "";
    if (!root.classList.contains("etroit")) return;
    var m = 0;
    SC.forEach(function (s) { ecrireLeg(s); m = Math.max(m, leg.offsetHeight); });
    leg.style.minHeight = m + "px";
    ecrireLeg(SC[Math.max(0, lastScene)]);
  }
  function majLegende(i) {
    var s = SC[i], fade = lastScene !== -1 && !PILOTE;   // piloté par la vidéo : légende écrite tout de suite, l'image capturée doit être juste
    lastScene = i;
    var ecrire = function () { ecrireLeg(s); leg.classList.remove("out"); hauteur(); };
    if (fade) { leg.classList.add("out"); clearTimeout(majLegende.t); majLegende.t = setTimeout(ecrire, 160); } else ecrire();
    var ts = ticks.children;
    for (var k = 0; k < ts.length; k++) ts[k].classList.toggle("on", k <= i);
    if (playing && voix.on) parler(i);
  }

  /* ---------- lecture ---------- */
  var arret = { on: false }, voix = { on: false, parle: false };
  function boucle(now) {
    if (!playing) return;
    var dt = Math.min(0.1, (now - last) / 1000); last = now;
    var i = sceneAt(T), fin = START[i + 1];
    var nt = T + dt;
    if (voix.on && voix.parle && nt >= fin - 0.05) nt = Math.max(T, fin - 0.05);
    if (arret.on && T < fin - 0.02 && nt >= fin - 0.02 && i < N - 1) { T = fin - 0.02; rendre(T); pause(); return; }
    T = Math.min(TOT, nt);
    var a0 = performance.now();
    rendre(T);
    // appareil lent : on baisse la définition plutôt que la fluidité
    lent = lent * 0.92 + (performance.now() - a0) * 0.08;
    if (!PILOTE && lent > 30 && DPRMAX > 1.25) { DPRMAX = 1.25; lent = 0; taille(); }
    if (T >= TOT) { pause(); return; }
    requestAnimationFrame(boucle);
  }
  function lire() {
    if (T >= TOT - 0.05) T = 0;
    if (arret.on) { var i = sceneAt(T); if (T >= START[i + 1] - 0.05 && i < N - 1) T = START[i + 1]; }
    playing = true; last = performance.now();
    $(".go").classList.add("cache");
    $(".b-lire").textContent = "⏸"; $(".b-lire").setAttribute("aria-label", UI[LANG].pause);
    if (voix.on) parler(sceneAt(T), true);
    requestAnimationFrame(boucle);
  }
  function pause() {
    playing = false;
    if (lecteur && !lecteur.paused) lecteur.pause();
    if (window.speechSynthesis && speechSynthesis.speaking) { speechSynthesis.cancel(); voix.parle = false; }
    $(".b-lire").textContent = "▶"; $(".b-lire").setAttribute("aria-label", UI[LANG].lire);
  }
  function aller(t) {
    T = Math.max(0, Math.min(TOT, t));
    taire();
    $(".go").classList.add("cache");
    rendre(T);
  }
  // voix enregistrée (Henri en français, Ryan en anglais) ; à défaut, la voix du téléphone.
  // Un seul élément audio, réutilisé : débloqué par le premier geste, il peut ensuite enchaîner les scènes.
  var lecteur = window.Audio ? new Audio() : null, lecteurScene = -1, lecteurLang = null;
  if (lecteur) lecteur.preload = "auto";
  function taire() {
    if (lecteur) { lecteur.pause(); lecteurScene = -1; }
    if (window.speechSynthesis) speechSynthesis.cancel();
    voix.parle = false;
  }
  function parler(i, reprendre) {
    var s = SC[i], src = s.voix && s.voix[LANG];
    if (reprendre && lecteur && lecteurScene === i && lecteurLang === LANG && lecteur.src && !lecteur.ended) {
      voix.parle = true;
      lecteur.play().catch(function () { voix.parle = false; });
      return;
    }
    taire();
    if (src && lecteur) {
      lecteurScene = i; lecteurLang = LANG; voix.parle = true;
      lecteur.onended = function () { if (lecteurScene === i) voix.parle = false; };
      lecteur.onerror = function () { if (lecteurScene === i) { lecteurScene = -1; synthese(i); } };
      lecteur.src = src;
      lecteur.play().catch(function () { if (lecteurScene === i) { lecteurScene = -1; synthese(i); } });
      return;
    }
    synthese(i);
  }
  function synthese(i) {
    if (!window.speechSynthesis) { voix.parle = false; return; }
    speechSynthesis.cancel();
    var s = SC[i], txt = s.date[LANG] + ". " + s.titre[LANG] + ". " + ((s.evt && s.evt[LANG]) || s.texte[LANG] || "").replace(/\[hors\]/g, "");
    var ut = new SpeechSynthesisUtterance(txt);
    ut.lang = LANG === "fr" ? "fr-FR" : "en-GB";
    var vs = speechSynthesis.getVoices().filter(function (v) { return v.lang && v.lang.toLowerCase().indexOf(LANG) === 0; });
    if (vs.length) ut.voice = vs.filter(function (v) { return /google|natural|premium|enhanced/i.test(v.name); })[0] || vs[0];
    ut.rate = 1.02;
    voix.parle = true;
    ut.onend = ut.onerror = function () { voix.parle = false; };
    speechSynthesis.speak(ut);
  }
  $(".b-lire").addEventListener("click", function () { playing ? pause() : lire(); });
  $(".go").addEventListener("click", lire);
  $(".b-prec").addEventListener("click", function () {
    var i = sceneAt(T);
    var cible = (T - START[i] > 1.2 || i === 0) ? START[i] : START[i - 1];
    aller(cible + 0.001);
  });
  $(".b-suiv").addEventListener("click", function () { var i = sceneAt(T); aller(i < N - 1 ? START[i + 1] + 0.001 : TOT); });
  range.addEventListener("input", function () { aller(+range.value); });
  $(".o-arret").addEventListener("change", function (e) { arret.on = e.target.checked; });
  $(".o-voix").addEventListener("change", function (e) {
    if (!window.speechSynthesis && !lecteur) { e.target.checked = false; alert(UI[LANG].sansVoix); return; }
    voix.on = e.target.checked;
    if (!voix.on) taire(); else if (playing) parler(sceneAt(T));
  });
  $(".b-plein").addEventListener("click", function () {
    if (document.fullscreenElement) { document.exitFullscreen(); return; }
    if (root.requestFullscreen) root.requestFullscreen().catch(function () { window.open(location.pathname + "?lang=" + LANG, "_blank"); });
    else window.open(location.pathname + "?lang=" + LANG, "_blank");
  });
  document.addEventListener("fullscreenchange", function () { setTimeout(taille, 60); });
  document.addEventListener("keydown", function (e) {
    if (e.target.tagName === "INPUT" && e.target.type !== "range") return;
    if (e.key === " ") { e.preventDefault(); playing ? pause() : lire(); }
    else if (e.key === "ArrowRight") $(".b-suiv").click();
    else if (e.key === "ArrowLeft") $(".b-prec").click();
  });

  /* ---------- langue, intégration ---------- */
  function textes() {
    var u = UI[LANG];
    $(".go-t").textContent = u.lancer;
    $(".b-prec").setAttribute("aria-label", u.prec); $(".b-prec").title = u.prec;
    $(".b-suiv").setAttribute("aria-label", u.suiv); $(".b-suiv").title = u.suiv;
    $(".b-lire").setAttribute("aria-label", playing ? u.pause : u.lire);
    $(".b-plein").setAttribute("aria-label", u.plein); $(".b-plein").title = u.plein;
    $(".o-arret-t").textContent = u.arret; $(".o-voix-t").textContent = u.voix;
    document.documentElement.lang = LANG;
    document.title = C.titre[LANG];
    lastScene = -1; hauteurLeg(); rendre(T);
  }
  function hauteur() {
    if (!EMBED || window.parent === window) return;
    window.parent.postMessage({ type: "carte-h", code: C.code, h: Math.ceil(root.getBoundingClientRect().height) + 2 }, "*");
  }
  window.addEventListener("message", function (e) {
    var d = e.data || {};
    if (d.type === "carte-lang" && (d.lang === "fr" || d.lang === "en") && d.lang !== LANG) {
      LANG = d.lang;
      taire();
      textes();
    }
  });
  window.addEventListener("resize", function () { clearTimeout(taille.t); taille.t = setTimeout(taille, 80); });
  textes();
  taille();
  if (Q.get("t")) aller(+Q.get("t"));
  window.CARTE_API = { aller: aller, rendre: rendre, total: TOT, starts: START, transitions: TC, lire: lire, pause: pause, t: function () { return T; },
    voix: function () { return { src: lecteur && lecteur.src, enPause: lecteur && lecteur.paused, parle: voix.parle }; } };
})();
