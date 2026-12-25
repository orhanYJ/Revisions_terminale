/* Faits & Courbes (SES) : configuration de la couche de mouvement (voir outils/mouvement/moteur.js)
   et signature du site, dans l'esprit d'un magazine :
   - changement de page : la nouvelle page se tourne par-dessus l'ancienne (bord oblique, ses.css) ;
     changement d'onglet : l'encre descend la colonne ; retour : sens inverse ;
   - l'onglet actif et l'entrée active du sommaire glissent d'une place à l'autre (view-transition-name) ;
   - thème clair / sombre : la nouvelle encre s'étale en cercle depuis le bouton ;
   - titres qui se composent, filet corail qui se trace sous les rubriques quand on les atteint ;
   - QCM, cartes, relier, calculatrice : l'ancien contenu s'efface pendant que le nouveau arrive,
     la barre de progression avance, le score défile ; la carte suivante est distribuée ;
   - chaîne causale : la hauteur suit les étapes ; résultats de recherche nouveaux qui montent.
   Les chiffres clés défilent déjà (compteurs() de la page) : rien n'est refait ici. */
window.MOUV_SITE = {
  main: "#app",
  /* mode léger : menu, voile et recherche qui s'ouvrent ou se ferment dans un fondu (moteur, section F) */
  calques: [["#lat", "ouv"], ["#voile", "on"], ["#srch", "on"]],
  /* la page fait déjà arriver ses premiers blocs en cascade (.vue.cascade > *) : le moteur ne le refait pas */
  cascade: ".mv-ses-aucun",
  blocs: ".vue > :not(.idee):not(h2):not(header):not(.onglets):not(.une):not(.champ):not(.pied):not(.objs):not(.fiche):not(.auts):not(.res-l), .idee > :not(h2), .champ > h3, .qs > .qc, .objs > li, .fiche > :not(h2), .auts > .aut, .res-l > li",
  exclure: ".anim, .graph, .ticker, #srch, .lat",
  detailsExclus: ".an-txt",
  duree: 520,
  entree: [{ opacity: 0, transform: "translateY(16px)" }, { opacity: 1, transform: "none" }],
  revele: [{ opacity: 0, transform: "translateY(18px)" }, { opacity: 1, transform: "none" }],
  apparait: [{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }],
  disparait: [{ opacity: 1 }, { opacity: 0, transform: "translateY(-6px)" }],
  typePage: function (avant, apres, type) {
    /* on vient du menu (téléphone) ou de la recherche : la couche se referme, simple fondu */
    if (Date.now() - window.__mvSesCouche < 1500) return "couche";
    return type;
  },
  apres: function (main, type) { if (window.__mvSesApres) window.__mvSesApres(main, type); }
};

(function () {
  "use strict";
  var D = document, R = D.documentElement;
  window.__mvSesCouche = 0;
  function MV() { return window.MOUV; }
  function calme() { var m = MV(); return !m || m.calme(); }
  function anim(el, kf, o) { var m = MV(); return m ? m.anim(el, kf, o) : null; }
  var DOUX = "cubic-bezier(.2,.8,.2,1)";

  /* ---------- copie fantôme d'un bloc remplacé (même principe que le moteur) ---------- */
  function preparerFantome(el, kf, duree) {
    if (!el || calme()) return;
    var r = el.getBoundingClientRect();
    if (!r.width || !r.height || r.bottom < 0 || r.top > innerHeight || r.height > innerHeight * 1.6) return;
    var copie = el.cloneNode(true);
    copie.removeAttribute("id");
    [].forEach.call(copie.querySelectorAll("[id]"), function (n) { n.removeAttribute("id"); });
    /* ancêtres notés tout de suite : le bloc et son parent peuvent sortir de la page avec l'ancien contenu */
    var ancetres = [], p = el.parentElement;
    while (p && p !== D.body && ancetres.length < 6) { ancetres.push(p); p = p.parentElement; }
    /* la page remplace le contenu dans son propre gestionnaire du clic : on pose la copie juste avant l'image suivante */
    requestAnimationFrame(function () {
      if (el.isConnected) return;
      var hote = null;
      for (var i = 0; i < ancetres.length && !hote; i++) if (ancetres[i].isConnected) hote = ancetres[i];
      if (!hote) return;
      var f = copie;
      f.classList.add("mv-fantome"); f.setAttribute("aria-hidden", "true"); f.inert = true;
      f.style.cssText += ";position:fixed;margin:0;box-sizing:border-box;left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px;pointer-events:none;z-index:3;overflow:hidden";
      hote.appendChild(f);
      var r2 = f.getBoundingClientRect();
      if (Math.abs(r2.left - r.left) > 1 || Math.abs(r2.top - r.top) > 1) { f.style.left = (2 * r.left - r2.left) + "px"; f.style.top = (2 * r.top - r2.top) + "px"; }
      var a = anim(f, kf || [{ opacity: 1 }, { opacity: 0, transform: "translateY(-6px)" }], { duration: duree || 170, easing: "ease-out", fill: "forwards" });
      /* la page peut défiler pendant le fondu (question suivante ramenée en haut) : la copie suit */
      var y0 = scrollY, top0 = parseFloat(f.style.top);
      function suivre() { f.style.top = (top0 - (scrollY - y0)) + "px"; }
      addEventListener("scroll", suivre, { passive: true });
      setTimeout(function () { removeEventListener("scroll", suivre); f.remove(); }, a ? (duree || 170) + 40 : 0);
    });
  }

  /* ---------- clics qui remplacent un contenu sur place ---------- */
  D.addEventListener("click", function (e) {
    var t = e.target && e.target.closest ? e.target : null;
    if (!t) return;
    /* menu du téléphone et recherche : la page suivante arrive par un simple fondu */
    if (t.closest("#lat.ouv a, #sres a")) window.__mvSesCouche = Date.now();
    if (calme()) return;
    /* thème : la nouvelle encre s'étale depuis le bouton */
    var th = t.closest("#b-th, #b-th2");
    if (th && th.onclick && D.startViewTransition) {
      e.stopImmediatePropagation(); e.preventDefault();
      var r = th.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
      var rayon = Math.ceil(Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)));
      R.style.setProperty("--mv-x", x + "px"); R.style.setProperty("--mv-y", y + "px"); R.style.setProperty("--mv-r", rayon + "px");
      R.setAttribute("data-mv", "theme");
      var fn = th.onclick, vt;
      try { vt = D.startViewTransition(function () { fn.call(th, e); }); }
      catch (err) { R.removeAttribute("data-mv"); fn.call(th, e); return; }
      vt.ready.catch(function () {}); /* transition interrompue (écran redimensionné) : pas une erreur */
      vt.finished.then(fin, fin);
      function fin() { if (R.getAttribute("data-mv") === "theme") R.removeAttribute("data-mv"); }
      return;
    }
    var b = t.closest("button");
    if (!b) return;
    /* légende d'un graphique : la série s'efface ou se retrace au lieu de disparaître d'un coup */
    var lg = b.closest(".graph .leg") && !b.disabled ? b.closest(".graph") : null;
    if (lg) {
      var gr = lg.querySelector('.sr[data-k="' + b.getAttribute("data-k") + '"]');
      if (!gr) return;
      var cachait = gr.style.display === "none";
      if (!cachait) {
        var cg = gr.cloneNode(true);
        requestAnimationFrame(function () {
          if (gr.style.display !== "none" || !gr.parentNode) return;
          cg.style.pointerEvents = "none"; [].forEach.call(cg.querySelectorAll("*"), function (n) { n.style.animation = "none"; });
          gr.parentNode.insertBefore(cg, gr);
          var ac = anim(cg, [{ opacity: 1 }, { opacity: 0 }], { duration: 260, easing: "ease-out", fill: "forwards" });
          setTimeout(function () { cg.remove(); }, ac ? 300 : 0);
        });
      } else {
        requestAnimationFrame(function () {
          if (gr.style.display === "none") return;
          anim(gr, [{ opacity: 0 }, { opacity: 1 }], { duration: 300, easing: "ease-out" });
          var p = gr.querySelector(".ligne");
          if (p) anim(p, [{ strokeDashoffset: 2000 }, { strokeDashoffset: 0 }], { duration: 900, easing: "ease-out" });
        });
      }
      return;
    }
    var a = b.getAttribute("data-a");
    /* carte suivante : l'ancienne carte part du côté de la réponse */
    if ((a === "oui" || a === "non") && b.closest("#zc, #ze")) {
      var fc = b.closest("#zc, #ze").querySelector(".fc");
      var s = a === "oui" ? 1 : -1;
      preparerFantome(fc, [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateX(" + (s * 46) + "px) rotate(" + (s * 3) + "deg)" }], 300);
      cartePart = s;
      return;
    }
    /* question suivante, score, nouvelle série, recommencer */
    if (a && b.closest("#zq, #ze, #zc") && /^(n|re|rv)$/.test(a)) { preparerFantome(b.closest("#zq, #ze, #zc").firstElementChild); return; }
    if (a === "nv" && b.closest("[data-relier]")) { preparerFantome(b.closest("[data-relier]").querySelector(".rel")); return; }
    /* calculatrice : changement de mode ; entraînement : choix des chapitres */
    if (b.closest(".calc .seg")) { preparerFantome(b.closest(".calc").querySelector(".champs")); return; }
    if (b.closest("#choix")) { var z = D.querySelector("#ze"); if (z) preparerFantome(z.firstElementChild); return; }
    /* chaîne causale : la hauteur suit les étapes qui s'ajoutent ou se retirent */
    var ch = b.closest(".chaine");
    if (ch) {
      var h0 = ch.offsetHeight;
      requestAnimationFrame(function () {
        var h1 = ch.offsetHeight;
        if (Math.abs(h1 - h0) < 4 || ch._mvH) return;
        ch._mvH = 1;
        var ov = ch.style.overflow; ch.style.overflow = "clip";
        var an = anim(ch, [{ height: h0 + "px" }, { height: h1 + "px" }], { duration: 360, easing: DOUX });
        function fin2() { ch.style.overflow = ov; ch._mvH = 0; }
        if (an) an.onfinish = an.oncancel = fin2; else fin2();
      });
    }
  }, true);
  var cartePart = 0;

  /* ---------- ce qui arrive dans la page : barre de progression, score, carte distribuée ---------- */
  function decimal(s) { return parseFloat(String(s).replace(",", ".")); }
  function vu(n) {
    if (n.nodeType !== 1 || n.classList.contains("mv-fantome")) return;
    var liste = n.matches(".q-prog i, .score, .fc, .q-exp > b:first-child") ? [n] : [];
    [].push.apply(liste, n.querySelectorAll(".q-prog i, .score, .fc, .q-exp > b:first-child"));
    liste.forEach(function (el) {
      if (el.matches(".q-prog i")) {
        var hote = el.closest("#zq, #zc, #ze"), cur = decimal(el.style.width) || 0, prec = hote ? hote._mvProg : null;
        if (hote) hote._mvProg = cur;
        if (prec != null && cur > 0 && prec < cur) anim(el, [{ transform: "scaleX(" + (prec / cur).toFixed(4) + ")" }, { transform: "none" }], { duration: 560, delay: 80, easing: DOUX, fill: "backwards" });
      } else if (el.matches(".score")) {
        defiler(el);
      } else if (el.matches(".fc")) {
        /* la carte suivante est posée sur la pile */
        anim(el, [{ opacity: 0, transform: "translateY(16px) rotate(-1.6deg) scale(.97)" }, { opacity: 1, transform: "none" }], { duration: 440, delay: cartePart ? 90 : 0, easing: DOUX, fill: "backwards" });
        cartePart = 0;
      } else {
        /* « Exact. » / « Non. » : le mot se compose */
        anim(el, [{ clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0 0 0)" }], { duration: 380, delay: 120, easing: DOUX, fill: "backwards" });
      }
    });
  }
  /* « 12 / 15 » : le premier nombre défile de 0 à sa valeur */
  function defiler(el) {
    if (calme()) return;
    var fin = el.textContent, m = fin.match(/^(\s*)(\d+)/);
    if (!m) return;
    var v = +m[2]; if (!v) return;
    var reste = fin.slice(m[0].length), t0 = null, duree = Math.min(1100, 350 + v * 45);
    el.style.fontVariantNumeric = "tabular-nums";
    function pas(t) {
      if (!el.isConnected) return;
      if (t0 === null) t0 = t;
      var q = Math.min(1, (t - t0) / duree), e = 1 - Math.pow(1 - q, 3);
      el.textContent = q >= 1 ? fin : m[1] + Math.round(v * e) + reste;
      if (q < 1) requestAnimationFrame(pas);
    }
    requestAnimationFrame(pas);
  }
  var mo = new MutationObserver(function (muts) {
    if (calme()) return;
    muts.forEach(function (m) { [].forEach.call(m.addedNodes, vu); });
  });

  /* ---------- titres qui se composent, filet qui se trace ---------- */
  var COMPOSE = [{ clipPath: "inset(-12% 100% -12% 0)", transform: "translateY(5px)" }, { clipPath: "inset(-12% 0 -12% 0)", transform: "none" }];
  var FILET = [{ transform: "scaleX(0)" }, { transform: "none" }];
  var attente = new Map();
  var io = ("IntersectionObserver" in window) ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      var l = attente.get(e.target); attente.delete(e.target);
      if (l) l.forEach(function (a) { a.play(); });
    });
  }, { rootMargin: "0px 0px -8% 0px" }) : null;
  function rubriques(main) {
    attente.forEach(function (l) { l.forEach(function (a) { try { a.cancel(); } catch (e) {} }); });
    attente.clear();
    if (!io || calme() || !main) return;
    [].forEach.call(main.querySelectorAll("h2.sec"), function (h) {
      if (h.getBoundingClientRect().top < innerHeight * .92) return;
      var l = [
        anim(h, COMPOSE, { duration: 620, easing: DOUX, fill: "backwards" }),
        anim(h, FILET, { duration: 760, delay: 140, easing: DOUX, fill: "backwards", pseudoElement: "::after" })
      ].filter(Boolean);
      if (!l.length) return;
      l.forEach(function (a) { a.pause(); });
      attente.set(h, l); io.observe(h);
    });
  }
  addEventListener("beforeprint", function () { attente.forEach(function (l) { l.forEach(function (a) { try { a.finish(); } catch (e) {} }); }); attente.clear(); });

  window.__mvSesApres = function (main, type) {
    rubriques(main);
    if (calme() || !main || type === "onglet") return;
    /* titre d'une page de la boîte à outils ou d'un chapitre « bientôt » : il se compose */
    [].forEach.call(main.querySelectorAll(".tete:not(.court) h1"), function (h) {
      anim(h, COMPOSE, { duration: 700, delay: 120, easing: DOUX, fill: "backwards" });
    });
  };

  /* ---------- recherche : les résultats nouveaux montent ---------- */
  var cles = {};
  D.addEventListener("input", function (e) {
    if (!e.target || e.target.id !== "sq") return;
    var zone = D.getElementById("sres"), nv = {}, k = 0;
    if (!zone) return;
    [].forEach.call(zone.children, function (a) {
      var c = (a.getAttribute("href") || "") + "|" + a.textContent.slice(0, 60);
      nv[c] = 1;
      if (!cles[c] && !calme() && k < 10) anim(a, [{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }], { duration: 260, delay: 25 * k++, easing: DOUX, fill: "backwards" });
    });
    cles = nv;
  });

  function depart() {
    var app = D.getElementById("app");
    if (app) mo.observe(app, { childList: true, subtree: true });
  }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", depart); else depart();
})();
