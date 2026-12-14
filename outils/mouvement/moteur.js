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
