/* Couche de mouvement : générée par outils/mouvement/installer.py, ne pas modifier ici (sources : outils/mouvement/sites/ses.js et outils/mouvement/moteur.js). */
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

/* =====================================================================
   MOUVEMENT DES SPÉCIALITÉS — moteur commun (maths, SES, HGGSP, HLP, NSI)
   Copié par outils/mouvement/installer.py dans <site>/mouvement.js, après
   la configuration du site (outils/mouvement/sites/<site>.js, qui pose
   window.MOUV_SITE). Chargé dans le <head>, avant le script de la page :
   il doit écouter « hashchange » avant elle.

   Rien ne passe d'un écran à l'autre sans transition :
   A. changement de page (adresse #…) dans une transition de vue : l'ancien
      contenu s'efface pendant que le nouveau arrive, à la manière du site ;
   B. puis les premiers blocs de la page arrivent l'un après l'autre ;
   C. les blocs plus bas arrivent quand on les atteint en défilant ;
   D. un clic qui remplace un contenu sur place (question suivante, carte,
      onglet, filtre) : l'ancien contenu se fond dans le nouveau, la hauteur
      glisse au lieu de sauter ;
   E. les fiches <details> s'ouvrent et se referment en douceur.
   Rien n'est caché en attendant une animation : les animations partent de
   l'état final et ne sont posées que si l'appareil accepte le mouvement
   (pas de « réduire les animations », pas de mode léger).
   Attention : les images clés « revele » ne doivent pas contenir de
   clip-path ni de mask (l'IntersectionObserver de Chrome en tient compte :
   un bloc réduit à une bande de pixels ne serait jamais révélé).
   ===================================================================== */
(function () {
  "use strict";
  var R = document.documentElement, D = document;
  var C = window.MOUV_SITE || {};
  var mq = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  function calme() { return !!(mq && mq.matches) || R.classList.contains("leger") || D.hidden; }
  var DOUX = "cubic-bezier(.2,.8,.2,1)";
  var EXCLURE = "svg, canvas, iframe, video, audio, input, textarea, select, [contenteditable], .mv-non" + (C.exclure ? ", " + C.exclure : "");
  var ENTREE = C.entree || [{ opacity: 0, transform: "translateY(14px)" }, { opacity: 1, transform: "none" }];
  var APPARAIT = C.apparait || [{ opacity: 0, transform: "translateY(6px)" }, { opacity: 1, transform: "none" }];
  function anim(el, kf, o) {
    if (!el || !el.animate || calme()) return null;
    try { return el.animate(kf, o); } catch (e) { return null; }
  }
  function $main() { return C.main ? D.querySelector(C.main) : null; }
  function exclu(el) { return !el || el.nodeType !== 1 || (el.closest && !!el.closest(EXCLURE)); }
  function visible(el) { var r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight; }
  var MV = window.MOUV = { calme: calme, anim: anim, DOUX: DOUX };

  /* ---------- A. changement de page dans une transition de vue ---------- */
  var passe = false, pile = [], enTransition = false, finTransition = 0, pageRecente = 0;
  function cle(url) { var h = (url || "").split("#")[1] || ""; try { h = decodeURIComponent(h); } catch (e) {} return h; }
  function racine(h) { return h.split(/[\/:]/)[0] || "accueil"; }
  addEventListener("hashchange", function (e) {
    if (passe) return;
    var avant = cle(e.oldURL), apres = cle(e.newURL);
    /* sens : retour si l'on revient à l'adresse précédente */
    var arriere = pile.length > 1 && pile[pile.length - 2] === apres;
    if (arriere) pile.pop(); else { pile.push(apres); if (pile.length > 40) pile.shift(); }
    pageRecente = Date.now();
    var type = racine(avant) === racine(apres) ? "onglet" : "page";
    /* typePage peut renvoyer "aucune" (pas de transition : lien vers un paragraphe de la page ouverte, par exemple) */
    if (C.typePage) type = C.typePage(avant, apres, type) || type;
    R.setAttribute("data-mv", type);
    R.setAttribute("data-mv-sens", arriere ? "arriere" : "avant");
    if (type === "aucune" || calme() || !D.startViewTransition || enTransition) { if (type !== "aucune") apresPage(type); setTimeout(nettoyer, 0); return; }
    e.stopImmediatePropagation();
    var ev = e;
    enTransition = true;
    var vt;
    try {
      vt = D.startViewTransition(function () {
        passe = true;
        try { dispatchEvent(new HashChangeEvent("hashchange", { oldURL: ev.oldURL, newURL: ev.newURL })); }
        finally { passe = false; }
        apresPage(type);
      });
    } catch (err) {
      enTransition = false; passe = true;
      try { dispatchEvent(new HashChangeEvent("hashchange", { oldURL: ev.oldURL, newURL: ev.newURL })); } finally { passe = false; }
      apresPage(type); return;
    }
    vt.ready.catch(function () {}); /* transition interrompue (écran redimensionné) : pas une erreur */
    vt.finished.then(fini, fini);
    function fini() { enTransition = false; finTransition = Date.now(); nettoyer(); }
  }, true);
  function nettoyer() { if (!enTransition) { R.removeAttribute("data-mv"); R.removeAttribute("data-mv-sens"); } }
  /* la page réécrit son conteneur : on relit les blocs une fois le contenu en place */
  function apresPage(type) {
    var m = $main();
    requestAnimationFrame(function () {
      cascade(m, type);
      preparer(m);
      if (C.apres) try { C.apres(m, type); } catch (e) {}
    });
  }

  /* ---------- B. les premiers blocs arrivent l'un après l'autre ---------- */
  function enfantsBlocs(m) {
    var r = [], sel = C.cascade === false ? false : (C.cascade || null);
    if (sel === false) return r;
    var liste = sel ? m.querySelectorAll(sel) : m.children;
    for (var i = 0; i < liste.length && r.length < 10; i++) {
      var el = liste[i];
      if (exclu(el) || !el.offsetParent && el.offsetHeight === 0) continue;
      if (!visible(el)) continue;
      r.push(el);
    }
    return r;
  }
  function cascade(m, type) {
    if (!m || calme()) return;
    var els = enfantsBlocs(m), pas = type === "onglet" ? 35 : 55, base = D.startViewTransition ? 120 : 0;
    els.forEach(function (el, i) {
      vus.add(el);
      anim(el, ENTREE, { duration: C.duree || 480, delay: base + i * pas, easing: DOUX, fill: "backwards" });
    });
  }

  /* ---------- C. ce qui arrive en défilant ---------- */
  var vus = new WeakSet(), attente = new Map();
  var io = ("IntersectionObserver" in window) ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      var a = attente.get(e.target); attente.delete(e.target); io.unobserve(e.target);
      if (a) a.play();
    });
  }, { rootMargin: "0px", threshold: 0 }) : null;
  function preparer(m) {
    if (!m || !io || calme() || !C.blocs) return;
    [].forEach.call(m.querySelectorAll(C.blocs), function (el) {
      if (vus.has(el) || exclu(el)) return;
      vus.add(el);
      if (el.getBoundingClientRect().top < innerHeight * .94) return;
      var a = anim(el, C.revele || ENTREE, { duration: C.duree || 520, easing: DOUX, fill: "backwards" });
      if (!a) return;
      a.pause(); attente.set(el, a); io.observe(el);
    });
  }
  function toutJouer() { attente.forEach(function (a) { try { a.finish(); } catch (e) {} }); attente.clear(); }
  addEventListener("beforeprint", toutJouer);
  MV.preparer = function () { preparer($main()); };

  /* ---------- D. ce qu'un clic remplace sur place ---------- */
  var clic = null;
  D.addEventListener("click", function (e) {
    if (calme()) { clic = null; return; }
    var t = e.target && e.target.closest ? e.target : null;
    if (!t || t.closest("summary")) { clic = null; return; }
    var m = $main();
    /* hauteurs des ancêtres du clic, pour faire glisser celle qui change */
    var h = [], el = t;
    while (el && el !== D.body && h.length < 10) { h.push([el, el.offsetHeight]); el = el.parentElement; }
    var z = C.zones ? t.closest(C.zones) : null, copie = null, rect = null;
    if (z && !exclu(z) && z.offsetHeight < innerHeight * 1.6) {
      rect = z.getBoundingClientRect();
      copie = z.cloneNode(true);
      [].forEach.call(copie.querySelectorAll("[id]"), function (n) { n.removeAttribute("id"); });
      copie.removeAttribute("id");
    }
    clic = { t: Date.now(), h: h, z: z, premier: z && z.firstElementChild, parent: z && z.parentElement, copie: copie, rect: rect, main: m };
  }, true);
  function fantome(c) {
    if (!c.copie || !c.rect || !c.z) return;
    var r = c.rect, f = c.copie;
    /* la copie reste dans le parent d'origine, pour garder les styles qui dépendent des ancêtres */
    var hote = c.parent && c.parent.isConnected ? c.parent : (c.main || D.body);
    f.classList.add("mv-fantome"); f.setAttribute("aria-hidden", "true"); f.inert = true;
    f.style.cssText += ";position:fixed;margin:0;box-sizing:border-box;left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px;pointer-events:none;z-index:3;overflow:hidden";
    hote.appendChild(f);
    /* un ancêtre transformé déplace le repère de position:fixed : on corrige l'écart mesuré */
    var r2 = f.getBoundingClientRect();
    if (Math.abs(r2.left - r.left) > 1 || Math.abs(r2.top - r.top) > 1) { f.style.left = (2 * r.left - r2.left) + "px"; f.style.top = (2 * r.top - r2.top) + "px"; }
    var a = anim(f, C.disparait || [{ opacity: 1 }, { opacity: 0, transform: "translateY(-4px)" }], { duration: 220, easing: "ease-out", fill: "forwards" });
    /* la page peut défiler pendant le fondu (question suivante ramenée en haut) : la copie suit */
    var y0 = scrollY, top0 = parseFloat(f.style.top);
    function suivre() { f.style.top = (top0 - (scrollY - y0)) + "px"; }
    addEventListener("scroll", suivre, { passive: true });
    function ote() { removeEventListener("scroll", suivre); f.remove(); }
    if (a) a.onfinish = a.oncancel = ote;
    setTimeout(ote, a ? 1500 : 0);
  }
  var mo = new MutationObserver(function (muts) {
    var c = clic;
    if (!c || Date.now() - c.t > 900 || calme() || enTransition || Date.now() - finTransition < 60 || Date.now() - pageRecente < 150) return;
    var ajouts = [];
    muts.forEach(function (m) {
      [].forEach.call(m.addedNodes, function (n) {
        if (n.nodeType !== 1 || n.classList.contains("mv-fantome") || exclu(n)) return;
        if (c.main && !c.main.contains(n) && !(C.zonesHors && n.closest && n.closest(C.zonesHors))) return;
        ajouts.push(n);
      });
    });
    if (!ajouts.length) return;
    /* seulement les nœuds de tête : un nœud ajouté dans un autre nœud ajouté suit son parent */
    var tete = ajouts.filter(function (n) { return n.isConnected && !ajouts.some(function (o) { return o !== n && o.contains(n); }); });
    /* gros redessin sans changement d'adresse (« Recommencer », nouvelle série) : on prépare seulement le défilement */
    if (!tete.length || tete.length > 40) { if (tete.length) preparer(c.main); return; }
    /* le contenu d'une zone a été remplacé : fondu enchaîné */
    /* seulement si la zone a été remplacée, pas simplement complétée (explication ajoutée sous la question) */
    if (c.copie && c.z && (!c.z.isConnected || c.premier && !c.premier.isConnected && tete.some(function (n) { return c.z.contains(n); }))) {
      fantome(c); c.copie = null;
    }
    /* la hauteur glisse au lieu de sauter */
    c.h.forEach(function (p) {
      var el = p[0], h0 = p[1];
      if (!el.isConnected || el._mvH) return;
      var h1 = el.offsetHeight;
      if (Math.abs(h1 - h0) < 6 || el === D.body || el === c.main || el.offsetHeight > innerHeight * 2.2) return;
      if (!tete.some(function (n) { return el.contains(n); })) return;
      el._mvH = 1;
      var ov = el.style.overflow;
      el.style.overflow = "clip";
      var a = anim(el, [{ height: h0 + "px" }, { height: h1 + "px" }], { duration: 300, easing: DOUX });
      function fin() { el.style.overflow = ov; el._mvH = 0; }
      if (a) a.onfinish = a.oncancel = fin; else fin();
    });
    /* les nouveaux blocs apparaissent, en cascade quand ils sont plusieurs */
    var k = 0;
    tete.slice(0, 14).forEach(function (n) {
      if (!visible(n)) return;
      vus.add(n);
      anim(n, APPARAIT, { duration: 340, delay: 40 + Math.min(k++, 8) * 40, easing: DOUX, fill: "backwards" });
    });
    preparer(c.main);
  });
  function observer() { mo.observe(D.body, { childList: true, subtree: true }); }

  /* ---------- E. les fiches <details> s'ouvrent en douceur ---------- */
  D.addEventListener("click", function (e) {
    if (calme()) return;
    var s = e.target.closest ? e.target.closest("summary") : null;
    if (!s || e.target.closest("a, button, input")) return;
    var d = s.parentElement;
    if (!d || d.tagName !== "DETAILS" || exclu(d) || (C.detailsExclus && d.matches(C.detailsExclus)) || !d.animate) return;
    e.preventDefault();
    if (d._mv) { d._mv.cancel(); }
    var h0 = d.offsetHeight, ouvrir = !d.open;
    if (ouvrir) d.open = true;
    var hs = s.offsetHeight + (parseFloat(getComputedStyle(d).paddingTop) || 0) + (parseFloat(getComputedStyle(d).paddingBottom) || 0) + (parseFloat(getComputedStyle(d).borderTopWidth) || 0) + (parseFloat(getComputedStyle(d).borderBottomWidth) || 0);
    var h1 = ouvrir ? d.offsetHeight : hs;
    var ov = d.style.overflow; d.style.overflow = "clip";
    var a = d.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(520, 200 + Math.abs(h1 - h0) * .35), easing: DOUX });
    d._mv = a;
    if (ouvrir) {
      var k = 0;
      [].forEach.call(d.children, function (el) { if (el !== s && k < 8) anim(el, APPARAIT, { duration: 320, delay: 60 + 40 * k++, easing: DOUX, fill: "backwards" }); });
    }
    a.onfinish = function () { d._mv = null; d.style.overflow = ov; if (!ouvrir) d.open = false; preparer($main()); };
    a.oncancel = function () { d._mv = null; d.style.overflow = ov; };
  }, true);

  /* ---------- départ ---------- */
  function depart() {
    observer();
    var m = $main();
    pile.push(cle(location.href));
    setTimeout(function () { cascade(m, "page"); preparer(m); if (C.apres) try { C.apres(m, "depart"); } catch (e) {} }, 30);
    if (C.depart) try { C.depart(); } catch (e) {}
  }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", depart); else depart();
})();
