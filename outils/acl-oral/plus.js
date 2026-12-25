/* ACL oral (hub, 1984, Butler) : mode clair / sombre, recherche, quiz de l'œuvre.
   Source : outils/acl-oral/plus.js, posée dans les trois pages par outils/acl-oral/installer.py
   (avec les questions du site dans window.ACO_QCM et son identifiant dans window.ACO_SITE).
   Clés gardées sur l'appareil : acl-oral-mode (clair | sombre), acl-oral-quiz (quiz en cours, par site). */
(function () {
  "use strict";
  var R = document.documentElement, SITE = window.ACO_SITE || "acl-oral", QCM = window.ACO_QCM || null;
  var LS = null;
  try { LS = window.localStorage; } catch (e) {}
  function lire(k) { try { return LS ? LS.getItem(k) : null; } catch (e) { return null; } }
  function ecrire(k, v) { try { if (LS) { if (v === null) LS.removeItem(k); else LS.setItem(k, v); } } catch (e) {} }
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function fr() { return R.classList.contains("lang-fr"); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function bi(f, e) { return '<span data-lang="fr">' + f + '</span><span data-lang="en">' + e + "</span>"; }
  function calme() {
    return R.classList.contains("leger") || (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  }
  /* mode léger ou mouvement réduit : jamais de coupure, un fondu d'opacité (LEGER.fondu, ou WAAPI pour un petit élément) */
  function fonduLeger(fn, el) {
    if (window.ACO_FONDU) { window.ACO_FONDU(fn, el); return; }
    if (window.LEGER && window.LEGER.fondu && !window.__acoVT) { window.LEGER.fondu(fn, { el: el }); return; }
    fn();
  }
  function apparait(el, ms) {
    if (el && el.animate && calme()) try { el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: ms || 180, easing: "ease-out" }); } catch (e) {}
  }

  /* ================================================================ mode clair / sombre */
  var MQ = window.matchMedia ? window.matchMedia("(prefers-color-scheme: light)") : null;
  function choix() { var m = lire("acl-oral-mode"); return m === "clair" || m === "sombre" ? m : null; }
  function clairEffectif() { var m = choix(); return m ? m === "clair" : !!(MQ && MQ.matches); }
  function appliquerMode() {
    var c = clairEffectif();
    R.classList.toggle("clair", c);
    $$('meta[name="theme-color"]').forEach(function (m) { m.setAttribute("content", c ? "#f4ede2" : "#12100e"); });
    var b = $(".aco-theme");
    if (b) {
      b.setAttribute("aria-label", c ? "Passer en mode sombre" : "Passer en mode clair");
      b.title = c ? "Mode sombre" : "Mode clair";
    }
  }
  if (MQ) {
    var suivre = function () { if (!choix()) appliquerMode(); };
    if (MQ.addEventListener) MQ.addEventListener("change", suivre); else if (MQ.addListener) MQ.addListener(suivre);
  }
  var tb = $(".aco-theme");
  if (tb) tb.addEventListener("click", function () {
    var c = !clairEffectif();
    ecrire("acl-oral-mode", c ? "clair" : "sombre");
    if (calme()) { fonduLeger(appliquerMode); return; }
    R.classList.add("aco-bascule");
    clearTimeout(appliquerMode.t);
    appliquerMode.t = setTimeout(function () { R.classList.remove("aco-bascule"); }, 450);
    appliquerMode();
  });
  appliquerMode();

  /* ================================================================ texte visible d'un élément */
  var IGNORE = { SCRIPT: 1, STYLE: 1, svg: 1, SVG: 1, BUTTON: 1, NOSCRIPT: 1, TEMPLATE: 1, INPUT: 1, TEXTAREA: 1, SELECT: 1 };
  var COUPE = { BR: 1, TD: 1, TH: 1, LI: 1, P: 1, DIV: 1, H1: 1, H2: 1, H3: 1, H4: 1, H5: 1, H6: 1, BLOCKQUOTE: 1, TR: 1, DT: 1, DD: 1 };
  var HORS = ["ma", "reviewed", "partnav", "sceneidx", "pq-lien", "wm", "aco-quiz", "n"];
  /* caché dans l'état actuel de la page (langue, espace réservé, mode express de Butler) */
  function cache(el, langue) {
    if (el.hidden) return true;
    var c = el.classList, res = R.classList.contains("reserve");
    if (!res && (c.contains("reserve-seul") || c.contains("rs-titre") || c.contains("reserve-titre"))) return true;
    if (res && c.contains("sans-reserve")) return true;
    var l = el.getAttribute("data-lang");
    if (l && l !== langue) return true;
    if (el.tagName === "P") {
      var bref = R.classList.contains("mode-brief");
      if (c.contains("full") && bref) return true;
      if (c.contains("brief") && res && !bref) return true;
    }
    for (var i = 0; i < HORS.length; i++) if (c.contains(HORS[i])) return true;
    if (el.style && el.style.display === "none") return true;
    return false;
  }
  function texte(el, langue) {
    var s = "", rang = /flex|grid/.test(getComputedStyle(el).display);
    for (var n = el.firstChild; n; n = n.nextSibling) {
      if (n.nodeType === 3) s += n.nodeValue;
      else if (n.nodeType === 1 && !IGNORE[n.tagName] && !cache(n, langue)) {
        var t = texte(n, langue);
        var coupe = COUPE[n.tagName] || rang || !/^(inline|contents)$/.test(getComputedStyle(n).display);
        s += coupe ? " " + t + " " : t;
      }
    }
    return s;
  }
  function propre(s) { return s.replace(/\s+/g, " ").replace(/\s+([,.;:!?)\]»])/g, "$1").trim(); }
  function libelle(sec, langue) {
    var l = $('.navlink[data-s="' + sec + '"]');
    return l ? propre(texte(l, langue)) : "";
  }

  /* ================================================================ recherche */
  var SRCH = $("#aco-srch"), SQ = $("#aco-sq"), RES = $("#aco-res"), XB = $("#aco-x");
  var INDEX = null, CLE = "", tmr = null, hist = false, cible = null;
  function norm1(ch) {
    if (ch === "\u2019" || ch === "\u2018") return "'";
    if (ch === "\u201c" || ch === "\u201d" || ch === "\u00ab" || ch === "\u00bb") return '"';
    if (ch === "\u0153") return "o";
    if (ch === "\u00e6") return "a";
    var d = ch.normalize ? ch.normalize("NFD").charAt(0) : ch;
    return d.toLowerCase().charAt(0) || ch;
  }
  /* une lettre normalisée par caractère : les positions restent celles du texte d'origine */
  function norm(s) { var o = ""; for (var i = 0; i < s.length; i++) o += norm1(s.charAt(i)); return o; }
  var SEL = "p,li,tr,blockquote,h2,h3,h4,h5,h6,dt,dd,.vln,.memq .q,.dek,.byl,.lead";
  function construire() {
    var langue = fr() ? "fr" : "en";
    var cle = langue + (R.classList.contains("reserve") ? "r" : "") + (R.classList.contains("mode-brief") ? "b" : "");
    if (INDEX && cle === CLE) return;
    CLE = cle; INDEX = [];
    $$("main section[id]").forEach(function (sec) {
      if (sec.id === "aco-quiz" || cache(sec, langue)) return;
      var lien = $('.navlink[data-s="' + sec.id + '"]');
      if (!lien || lien.classList.contains("soon") || cache(lien, langue)) return;
      var nom = libelle(sec.id, langue), vus = {};
      $$(SEL, sec).forEach(function (el) {
        if (el.querySelector(SEL)) return;
        for (var a = el; a && a !== sec; a = a.parentElement) if (cache(a, langue) || IGNORE[a.tagName]) return;
        var t = propre(texte(el, langue));
        if (t.length < 3 || vus[t]) return;
        vus[t] = 1;
        INDEX.push({ sec: sec.id, nom: nom, el: el, t: t, n: norm(t), titre: /^H[2-6]$/.test(el.tagName) });
      });
    });
  }
  function extrait(r, mots) {
    var i = r.n.indexOf(mots[0]), t = r.t;
    var d = Math.max(0, i - 70), f = Math.min(t.length, i + 170);
    if (t.length <= 240) { d = 0; f = t.length; }
    var bout = t.slice(d, f), nb = r.n.slice(d, f), marques = [];
    mots.forEach(function (m) {
      for (var p = nb.indexOf(m); p > -1; p = nb.indexOf(m, p + m.length)) marques.push([p, p + m.length]);
    });
    marques.sort(function (a, b) { return a[0] - b[0]; });
    var h = "", k = 0;
    marques.forEach(function (m) {
      if (m[0] < k) return;
      h += esc(bout.slice(k, m[0])) + "<mark>" + esc(bout.slice(m[0], m[1])) + "</mark>";
      k = m[1];
    });
    h += esc(bout.slice(k));
    return (d > 0 ? "… " : "") + h + (f < t.length ? " …" : "");
  }
  function resultats() {
    var q = SQ.value.trim(), F = fr();
    if (q.length < 2) {
      RES.innerHTML = q.length ? '<p class="aco-vide">' + (F ? "Au moins deux lettres" : "At least two letters") + "</p>" : "";
      return;
    }
    construire();
    var mots = norm(q).split(/\s+/).filter(Boolean), hits = [];
    INDEX.forEach(function (r, i) {
      var s = 0;
      for (var j = 0; j < mots.length; j++) {
        var c = r.n.split(mots[j]).length - 1;
        if (!c) return;
        s += Math.min(c, 4);
      }
      if (r.titre) s += 3;
      hits.push({ r: r, s: s, i: i });
    });
    if (!hits.length) {
      RES.innerHTML = '<p class="aco-vide">' + (F ? "Aucun résultat pour « " + esc(q) + " »" : "No results for “" + esc(q) + "”") + "</p>";
      return;
    }
    hits.sort(function (a, b) { return b.s - a.s || a.i - b.i; });
    var n = hits.length;
    RES.innerHTML = '<p class="aco-n">' + n + (F ? (n > 1 ? " résultats" : " résultat") : (n > 1 ? " results" : " result")) + "</p>" +
      hits.slice(0, 40).map(function (h) {
        return '<button type="button" class="aco-r" data-i="' + h.i + '"><span class="o">' + esc(h.r.nom) + '</span><span class="x">' + extrait(h.r, mots) + "</span></button>";
      }).join("");
    RES.scrollTop = 0;
  }
  function majVvh() { if (window.visualViewport) R.style.setProperty("--vvh", window.visualViewport.height + "px"); }
  if (window.visualViewport) window.visualViewport.addEventListener("resize", majVvh);
  function ouvrir() {
    if (!SRCH) return;
    if (!SRCH.hidden) { SQ.focus(); return; }
    var F = fr();
    SQ.placeholder = F ? "Chercher dans le site…" : "Search this site…";
    SQ.setAttribute("aria-label", F ? "Rechercher" : "Search");
    XB.textContent = F ? "Fermer" : "Close";
    majVvh();
    var r = $("nav.rail"); if (r) r.classList.remove("open");
    SRCH.hidden = false;
    SRCH.classList.remove("ouvre"); void SRCH.offsetWidth; SRCH.classList.add("ouvre");
    apparait(SRCH, 180);
    R.style.overflow = "hidden";
    SQ.focus(); SQ.select();
    resultats();
    if (!hist) { history.pushState({ acoSrch: 1 }, ""); hist = true; }
  }
  /* la recherche s'efface (transition de vue, motion.css) avant d'ouvrir la page choisie */
  function cacher(apres) {
    SQ.blur();
    function fait() { SRCH.hidden = true; R.style.overflow = ""; }
    if (!calme() && document.startViewTransition && !window.__acoVT && !document.hidden) {
      window.__acoVT = 1;
      SRCH.style.viewTransitionName = "aco-recherche";
      var fin = function () { window.__acoVT = 0; SRCH.style.viewTransitionName = ""; if (apres) apres(); };
      try { document.startViewTransition(fait).finished.then(fin, fin); return; }
      catch (e) { window.__acoVT = 0; SRCH.style.viewTransitionName = ""; }
    }
    if (calme() && SRCH.animate && !document.hidden) {
      /* mode léger : la recherche s'efface en fondu, puis la page choisie s'ouvre */
      var a;
      try { a = SRCH.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 160, easing: "ease-in", fill: "forwards" }); } catch (e) { a = null; }
      if (a) {
        var fini = false, suiteF = function () { if (fini) return; fini = true; fait(); try { a.cancel(); } catch (e) {} if (apres) apres(); };
        a.onfinish = a.oncancel = suiteF;
        setTimeout(suiteF, 400);
        return;
      }
    }
    fait();
    if (apres) apres();
  }
  function fermer() {
    if (!SRCH || SRCH.hidden) return;
    if (hist && history.state && history.state.acoSrch) { history.back(); return; }
    hist = false; cacher(suite);
  }
  function suite() { if (cible) { var c = cible; cible = null; aller(c.sec, c.el); } }
  window.addEventListener("popstate", function () {
    hist = false;
    if (SRCH && !SRCH.hidden) cacher(suite);
  });
  /* ouvre la partie et fait défiler jusqu'au passage, encadré un instant */
  function aller(sec, el) {
    var s = document.getElementById(sec);
    if (s && !s.classList.contains("on") && window.goTab) window.goTab(sec);
    if (!el) return;
    for (var a = el.parentElement; a; a = a.parentElement) if (a.tagName === "DETAILS") a.open = true;
    /* la page change dans une transition de vue (motion.js) : on défile une fois la nouvelle page en place */
    setTimeout(function () {
      el.scrollIntoView({ block: "center", behavior: calme() ? "auto" : "smooth" });
      el.classList.remove("aco-vise"); void el.offsetWidth; el.classList.add("aco-vise");
      clearTimeout(el.acoT);
      el.acoT = setTimeout(function () { el.classList.remove("aco-vise"); }, 2600);
    }, window.__acoVT ? 540 : 90);
  }
  if (window.ACO_TEST) window.ACO_TEST.index = function () { construire(); return INDEX; };
  if (SRCH) {
    $$(".aco-cherche,.aco-msearch").forEach(function (b) { b.addEventListener("click", ouvrir); });
    XB.addEventListener("click", fermer);
    SRCH.addEventListener("click", function (e) { if (e.target === SRCH) fermer(); });
    SQ.addEventListener("input", function () { clearTimeout(tmr); tmr = setTimeout(resultats, 120); });
    SQ.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.preventDefault(); fermer(); }
      else if (e.key === "Enter") { clearTimeout(tmr); resultats(); SQ.blur(); }
    });
    RES.addEventListener("click", function (e) {
      var b = e.target.closest(".aco-r");
      if (!b || !INDEX) return;
      var r = INDEX[+b.getAttribute("data-i")];
      if (!r) return;
      cible = { sec: r.sec, el: r.el };
      fermer();
    });
    document.addEventListener("keydown", function (e) {
      if (!SRCH.hidden) return;
      var t = e.target || {}, saisie = /input|textarea|select/i.test(t.tagName || "") || t.isContentEditable;
      if (((e.ctrlKey || e.metaKey) && (e.key === "k" || e.key === "K")) || (e.key === "/" && !saisie && !e.ctrlKey && !e.metaKey && !e.altKey)) {
        e.preventDefault(); ouvrir();
      }
    });
  }

  /* ================================================================ quiz de l'œuvre */
  var Z = $("#aco-qzone");
  if (!Z || !QCM) return;
  var QS = null, PAR = {}, GR = {};
  QCM.questions.forEach(function (q) { PAR[q.id] = q; });
  QCM.groupes.forEach(function (g) { GR[g.id] = g; });
  function sauver() {
    var tout = {};
    try { tout = JSON.parse(lire("acl-oral-quiz") || "{}") || {}; } catch (e) {}
    if (QS) tout[SITE] = QS; else delete tout[SITE];
    ecrire("acl-oral-quiz", JSON.stringify(tout));
  }
  function charger() {
    try {
      var s = (JSON.parse(lire("acl-oral-quiz") || "{}") || {})[SITE];
      if (!s || !s.l || !s.l.length) return null;
      s.l = s.l.filter(function (id) { return PAR[id]; });
      if (!s.l.length || s.pos >= s.l.length) return null;
      return s;
    } catch (e) { return null; }
  }
  function melange(t) {
    var a = t.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; }
    return a;
  }
  function nomMode(m) {
    if (m === "tout") return ["Toutes les questions", "All questions"];
    if (m === "rapide") return ["Série rapide", "Quick round"];
    if (m === "erreurs") return ["Mes erreurs", "My mistakes"];
    return GR[m] ? [GR[m].fr, GR[m].en] : ["", ""];
  }
  function nq(n) { return bi(n + (n > 1 ? " questions" : " question"), n + (n > 1 ? " questions" : " question")); }
  function entrer(el) {
    if (!el) return;
    if (calme()) { apparait(el, 200); return; }
    el.classList.remove("entre"); void el.offsetWidth; el.classList.add("entre");
  }
  function accueil() {
    QS = charger();
    var h = '<div class="aco-modes">';
    if (QS) {
      var m = nomMode(QS.m);
      h += '<button type="button" class="aco-mode rep" data-rep="1"><b>' + bi("Reprendre", "Resume") + "</b><span>" +
        bi(esc(m[0]) + " · question " + (QS.pos + 1) + " / " + QS.l.length, esc(m[1]) + " · question " + (QS.pos + 1) + " / " + QS.l.length) +
        "</span><i>→</i></button>";
    }
    var n = QCM.questions.length;
    h += '<button type="button" class="aco-mode" data-m="tout"><b>' + bi("Toutes les questions", "All questions") + "</b><span>" + nq(n) + "</span><i>→</i></button>";
    QCM.groupes.forEach(function (g) {
      var k = QCM.questions.filter(function (q) { return q.g === g.id; }).length;
      if (k) h += '<button type="button" class="aco-mode" data-m="' + esc(g.id) + '"><b>' + bi(esc(g.fr), esc(g.en)) + "</b><span>" + nq(k) + "</span><i>→</i></button>";
    });
    if (n > 12) h += '<button type="button" class="aco-mode" data-m="rapide"><b>' + bi("Série rapide", "Quick round") + "</b><span>" +
      bi("10 questions au hasard", "10 random questions") + "</span><i>→</i></button>";
    Z.innerHTML = h + "</div>";
    entrer($(".aco-modes", Z));
  }
  function lancer(m, ids) {
    var base;
    if (ids) base = ids;
    else if (m === "tout") base = QCM.questions.map(function (q) { return q.id; });
    else if (m === "rapide") base = melange(QCM.questions.map(function (q) { return q.id; })).slice(0, 10);
    else base = QCM.questions.filter(function (q) { return q.g === m; }).map(function (q) { return q.id; });
    var o = {};
    base.forEach(function (id) { o[id] = melange([0, 1, 2, 3]); });
    QS = { m: m, l: melange(base), pos: 0, score: 0, faux: [], o: o, rep: null };
    sauver();
    question(true);
  }
  function question(defiler) {
    var id = QS.l[QS.pos], q = PAR[id], E = q.en, F = q.fr, ordre = QS.o[id] || [0, 1, 2, 3];
    var pct = Math.round(QS.pos / QS.l.length * 100), g = GR[q.g];
    var h = '<div class="aco-prog"><span>' + bi("Question ", "Question ") + (QS.pos + 1) + " / " + QS.l.length + '</span><span class="bar"><i style="width:' + pct + '%"></i></span><span>' +
      bi(QS.score + (QS.score > 1 ? " bonnes" : " bonne"), QS.score + " correct") + "</span></div>" +
      '<div class="aco-carte">' + (g ? '<span class="aco-tag">' + bi(esc(g.fr), esc(g.en)) + "</span>" : "") +
      '<p class="aco-qq">' + bi(esc(F[0]), esc(E[0])) + '</p><div class="aco-opts">';
    ordre.forEach(function (oi, rang) {
      h += '<button type="button" class="aco-opt" data-o="' + oi + '"><span class="l">' + String.fromCharCode(65 + rang) + "</span><span>" + bi(esc(F[oi + 1]), esc(E[oi + 1])) + "</span></button>";
    });
    h += '</div><div class="aco-retour"></div></div>';
    Z.innerHTML = h;
    entrer($(".aco-carte", Z));
    if (QS.rep !== null && QS.rep !== undefined) corriger(QS.rep, false);
    if (defiler) {
      var s = document.getElementById("aco-quiz");
      if (s && s.classList.contains("on")) Z.scrollIntoView({ block: "start", behavior: calme() ? "auto" : "smooth" });
    }
  }
  function corriger(oi, nouveau) {
    var id = QS.l[QS.pos], q = PAR[id], juste = oi === 0;
    if (nouveau) {
      QS.rep = oi;
      if (juste) QS.score++; else QS.faux.push(id);
      sauver();
    }
    $$(".aco-opt", Z).forEach(function (b) {
      var v = +b.getAttribute("data-o");
      b.disabled = true;
      if (v === 0) b.classList.add("ok");
      else if (v === oi) b.classList.add("ko");
      else b.classList.add("pale");
    });
    var lf = libelle(q.p, "fr"), le = libelle(q.p, "en");
    var revoir = (lf || le) ? '<br><button type="button" class="aco-revoir" data-p="' + esc(q.p) + '">' + bi("Revoir : " + esc(lf), "Go back to: " + esc(le)) + "</button>" : "";
    var dernier = QS.pos >= QS.l.length - 1;
    $(".aco-retour", Z).innerHTML = '<div class="aco-fb ' + (juste ? "bon" : "mauvais") + '"><b>' + (juste ? bi("Exact", "Correct") : bi("Non", "No")) + "</b>" +
      bi(esc(q.fr[5]), esc(q.en[5])) + revoir + '</div><div class="aco-actions"><button type="button" class="aco-btn" data-suite="1">' +
      (dernier ? bi("Voir le résultat", "See the result") : bi("Question suivante", "Next question")) + " →</button></div>";
    if (nouveau) entrer($(".aco-retour", Z));
  }
  function suivante() {
    if (QS.pos >= QS.l.length - 1) { bilan(); return; }
    QS.pos++; QS.rep = null; sauver();
    question(true);
  }
  function bilan() {
    var n = QS.l.length, s = QS.score, faux = QS.faux.filter(function (id, i, t) { return t.indexOf(id) === i; });
    var pct = Math.round(s / n * 100), mf, me;
    if (pct === 100) { mf = "Sans faute"; me = "No mistakes"; }
    else if (pct >= 80) { mf = "Bien en place"; me = "Well known"; }
    else if (pct >= 50) { mf = "L’essentiel est là, il manque des détails"; me = "The essentials are there, some details are missing"; }
    else { mf = "Pas encore en place : relis les parties concernées"; me = "Not there yet: reread the parts concerned"; }
    QS = null; sauver();
    Z.innerHTML = '<div class="aco-bilan"><div class="aco-score">' + s + " / " + n + "</div><p>" + bi(mf, me) + "</p></div>" +
      '<div class="aco-actions">' + (faux.length ? '<button type="button" class="aco-btn" data-faux="' + esc(faux.join(",")) + '">' +
        bi(faux.length > 1 ? "Refaire mes " + faux.length + " erreurs" : "Refaire mon erreur", faux.length > 1 ? "Redo my " + faux.length + " mistakes" : "Redo my mistake") + "</button>" : "") +
      '<button type="button" class="aco-btn creux" data-accueil="1">' + bi("Choisir une autre série", "Choose another round") + "</button></div>";
    entrer($(".aco-bilan", Z));
    Z.scrollIntoView({ block: "start", behavior: calme() ? "auto" : "smooth" });
  }
  Z.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (!b || !Z.contains(b)) return;
    if (b.hasAttribute("data-rep")) { question(true); return; }
    if (b.hasAttribute("data-m")) { lancer(b.getAttribute("data-m")); return; }
    if (b.classList.contains("aco-opt")) { if (QS && (QS.rep === null || QS.rep === undefined)) corriger(+b.getAttribute("data-o"), true); return; }
    if (b.hasAttribute("data-suite")) { suivante(); return; }
    if (b.hasAttribute("data-faux")) { lancer("erreurs", b.getAttribute("data-faux").split(",")); return; }
    if (b.hasAttribute("data-accueil")) { accueil(); return; }
    if (b.classList.contains("aco-revoir")) { aller(b.getAttribute("data-p")); }
  });
  accueil();
})();
