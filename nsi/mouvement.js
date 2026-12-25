/* Couche de mouvement : générée par outils/mouvement/installer.py, ne pas modifier ici (sources : outils/mouvement/sites/nsi.js et outils/mouvement/moteur.js). */
/* import bac (NSI) : configuration de la couche de mouvement (voir outils/mouvement/moteur.js).
   Le site anime déjà l'arrivée de la page (.page.entree : blocs qui montent, commande tapée dans
   l'invite, trait sous le titre), l'onglet actif (.ind-onglet), le QCM (pouls / secousse, explication),
   la carte retournée, les widgets (.w) et la recherche : la couche ne les refait pas.
   Elle ajoute :
   - la transition de page « l'éditeur ouvre un fichier » : barre du haut, explorateur, barre d'état et
     bouton d'aide restent en place, le contenu se « compile » de haut en bas (de bas en haut au retour) ;
     entre deux onglets d'un chapitre, titre et onglets restent, le contenu glisse du côté de l'onglet ;
   - l'onglet de fichier de la barre du haut qui se tape, le nom de fichier de la barre d'état qui défile,
     le point « fichier ouvert » de l'explorateur qui apparaît ;
   - le lanceur de tests : compteurs « passed / failed » qui défilent, barre d'état qui réagit ;
   - les cartes mémoire qui partent du côté où l'on va ;
   - le changement de thème clair / sombre comme un écran qui se rafraîchit ;
   - le voile du menu qui s'efface au lieu de disparaître. */
window.MOUV_SITE = {
  main: "#page",
  /* mode léger : menu, voile et recherche qui s'ouvrent ou se ferment dans un fondu (moteur, section F) */
  calques: [[".lat", "ouvert"], [".voile", "on"], ["#srch", "on"]],
  /* blocs révélés au défilement (les widgets .w ont leurs propres animations : on révèle leur conteneur) */
  blocs: ".page>h2, .page>section.idee, .page>.boite, .page>.attendus, .page>.rangee, .page>p, .page>ul, .page>ol, .page>.code, .nav-ch, .exo, .q, [data-w], .rubrique, .carte-ch, .dossier-acc, .fiche>*, .bandeau-video",
  /* widgets, cartes mémoire et score du QCM : animés par le site ou par la signature ci-dessous */
  exclure: ".w, [data-fc], .qcm-score, .video-c",
  /* l'arrivée des blocs est déjà faite par le site (html.mo .page.entree>*) */
  cascade: ".mv-sans-cascade",
  duree: 520,
  /* un bloc se déplie depuis sa première ligne (pas de clip-path ici : Chrome en tient compte dans
     l'IntersectionObserver, et un bloc déjà dépassé par un saut de défilement ne serait jamais révélé) */
  revele: [
    { opacity: .25, transform: "translateY(10px) scaleY(.97)", transformOrigin: "50% 0" },
    { opacity: 1, transform: "none", transformOrigin: "50% 0" }
  ],
  /* ce qu'un clic ajoute « se compile » de haut en bas */
  apparait: [
    { clipPath: "inset(-8px -40px 100% -40px)", opacity: .3 },
    { clipPath: "inset(-8px -40px -40px -40px)", opacity: 1 }
  ]
};

(function () {
  "use strict";
  var R = document.documentElement, D = document;
  function MV() { return window.MOUV; }
  function calme() { var m = MV(); return !m || m.calme(); }
  function anim(el, kf, o) { var m = MV(); return m ? m.anim(el, kf, o) : null; }
  var DOUX = "cubic-bezier(.2,.8,.2,1)", REBOND = "cubic-bezier(.2,.9,.3,1.3)";
  function relancer(el, cls) { if (!el) return; el.classList.remove("mv-ok", "mv-ko"); void el.offsetWidth; el.classList.add(cls); }

  /* ---------- sens de glissement entre deux onglets d'un chapitre ---------- */
  function cle(url) { var h = (url || "").split("#")[1] || ""; try { h = decodeURIComponent(h); } catch (e) {} return h; }
  function partie(h) { var p = h.split("/"), s = p[1] || ""; if (/^i\d+$/.test(s)) s = ""; return { page: p[0] || "accueil", sous: s }; }
  /* écouté avant le moteur (ce script est placé avant lui) : le DOM est encore celui de l'ancienne page */
  addEventListener("hashchange", function (e) {
    var a = partie(cle(e.oldURL)), b = partie(cle(e.newURL));
    if (a.page !== b.page) return;
    var liens = D.querySelectorAll("#page .onglets a"), ia = -1, ib = -1;
    [].forEach.call(liens, function (l, i) {
      var p = partie(cle(l.getAttribute("href")));
      if (p.sous === a.sous) ia = i;
      if (p.sous === b.sous) ib = i;
    });
    R.setAttribute("data-mv-dir", ib < ia ? "gauche" : "droite");
  }, true);

  /* ---------- après un changement de page : onglet de fichier, barre d'état, explorateur ---------- */
  window.MOUV_SITE.apres = function (m, type) {
    if (type === "depart" || calme()) return;
    var fic = D.getElementById("fic");
    if (fic && fic.offsetParent) anim(fic, [{ clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0 0 0)" }], { duration: 420, easing: "steps(14, end)" });
    var st = D.getElementById("st-fic");
    if (st && st.offsetParent) anim(st, [{ transform: "translateY(110%)", opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 300, delay: 60, easing: DOUX, fill: "backwards" });
    if (type === "page") {
      var act = D.querySelector(".lat a.actif");
      /* le point « fichier ouvert » de l'explorateur apparaît */
      if (act && act.offsetParent) anim(act, [{ transform: "scale(0)", opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 420, delay: 80, easing: REBOND, fill: "backwards", pseudoElement: "::after" });
    }
  };

  /* ---------- QCM : le lanceur de tests ---------- */
  function compte(zone) {
    var ok = zone && zone.querySelector(".qcm-score .sc .ok"), ko = zone && zone.querySelector(".qcm-score .sc .ko");
    return { ok: ok ? ok.textContent : "", ko: ko ? ko.textContent : "" };
  }
  var avantQ = null;
  D.addEventListener("click", function (e) {
    avantQ = null;
    var b = e.target.closest ? e.target.closest(".q .choix button") : null;
    if (!b || b.disabled || calme()) return;
    var zone = b.closest("[data-qcm]");
    avantQ = { zone: zone, c: compte(zone), q: b.closest(".q") };
  }, true);
  D.addEventListener("click", function () {
    var a = avantQ; avantQ = null;
    if (!a || !a.q.classList.contains("repondu") || calme()) return;
    var apres = compte(a.zone), sc = a.zone.querySelector(".qcm-score .sc");
    ["ok", "ko"].forEach(function (k) {
      if (apres[k] === a.c[k]) return;
      var el = sc && sc.querySelector("." + k);
      if (el) anim(el, [{ transform: "translateY(.8em)", opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 340, easing: REBOND });
    });
    relancer(D.querySelector(".statut"), a.q.classList.contains("ko") ? "mv-ko" : "mv-ok");
  });

  /* ---------- cartes mémoire : l'ancienne carte part du côté où l'on va ---------- */
  var avantC = null;
  D.addEventListener("click", function (e) {
    avantC = null;
    var b = e.target.closest ? e.target.closest("[data-fc] [data-a]") : null;
    if (!b || calme()) return;
    var zone = b.closest("[data-fc]"), fc = zone.querySelector(".fc");
    if (!fc) return;
    var r = fc.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight) return;
    var copie = fc.cloneNode(true);
    copie.removeAttribute("id");
    avantC = { zone: zone, copie: copie, r: r, a: b.getAttribute("data-a") };
  }, true);
  D.addEventListener("click", function () {
    var c = avantC; avantC = null;
    if (!c || !c.zone.isConnected || calme()) return;
    var neuve = c.zone.querySelector(".fc");
    if (!neuve) return;
    var r = c.r, f = c.copie, recul = c.a === "prec";
    f.classList.add("mv-fantome"); f.setAttribute("aria-hidden", "true"); f.inert = true; f.tabIndex = -1;
    f.style.cssText += ";position:fixed;margin:0;left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px;pointer-events:none;z-index:40";
    c.zone.appendChild(f);
    var r2 = f.getBoundingClientRect();
    if (Math.abs(r2.left - r.left) > 1 || Math.abs(r2.top - r.top) > 1) { f.style.left = (2 * r.left - r2.left) + "px"; f.style.top = (2 * r.top - r2.top) + "px"; }
    var sens = recul ? 1 : -1, marque = c.a === "su" ? "rotate(-3deg)" : c.a === "rv" ? "rotate(3deg)" : "";
    var x = anim(f, [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateX(" + (sens * 70) + "px) " + marque }], { duration: 260, easing: "ease-in", fill: "forwards" });
    setTimeout(function () { f.remove(); }, x ? 300 : 0);
    /* la nouvelle carte arrive du côté opposé (le site la fait venir de droite) */
    if (recul) anim(neuve, [{ opacity: .3, transform: "translateX(-24px)" }, { opacity: 1, transform: "none" }], { duration: 350, easing: DOUX });
    else anim(neuve, [{ opacity: 0, transform: "translateX(28px)" }, { opacity: 1, transform: "none" }], { duration: 360, delay: 60, easing: DOUX, fill: "backwards" });
  });

  /* ---------- bouton « copier » ---------- */
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("[data-copie]") : null;
    if (b && !calme()) anim(b, [{ transform: "scale(.92)" }, { transform: "scale(1.05)" }, { transform: "none" }], { duration: 300, easing: DOUX });
  });

  /* ---------- « recommencer » et « nouvelle série » : la page est redessinée sans changement d'adresse ---------- */
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("[data-raz], [data-nouvelle]") : null;
    if (b) setTimeout(function () { var m = MV(); if (m && m.preparer) m.preparer(); }, 40);
  });

  /* ---------- thème clair / sombre : l'écran se rafraîchit de haut en bas ---------- */
  var passeTheme = false, enTheme = false;
  D.addEventListener("click", function (e) {
    if (passeTheme) return;
    var b = e.target.closest ? e.target.closest("#theme") : null;
    if (!b || !D.startViewTransition || calme() || enTheme) return;
    e.stopImmediatePropagation(); e.preventDefault();
    R.setAttribute("data-mv", "theme");
    enTheme = true;
    var vt;
    function fin() { enTheme = false; if (R.getAttribute("data-mv") === "theme") R.removeAttribute("data-mv"); }
    try {
      vt = D.startViewTransition(function () { passeTheme = true; try { b.click(); } finally { passeTheme = false; } });
    } catch (err) { fin(); passeTheme = true; try { b.click(); } finally { passeTheme = false; } return; }
    vt.ready.catch(function () {}); /* transition interrompue (écran redimensionné) : pas une erreur */
    vt.finished.then(fin, fin);
  }, true);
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
   F. En mode léger et sous « réduire les animations », jamais de coupure non
      plus : changement de page, menu, recherche et thème dans un fondu de
      0,2 s (LEGER.fondu, outils/leger), contenu remplacé ou ajouté par un clic
      et fiches <details> en fondu d'opacité (WAAPI, opacité seule).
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
  var BASE = "svg, canvas, iframe, video, audio, input, textarea, select, [contenteditable], .mv-non";
  var EXCLURE = BASE + (C.exclure ? ", " + C.exclure : "");
  var ENTREE = C.entree || [{ opacity: 0, transform: "translateY(14px)" }, { opacity: 1, transform: "none" }];
  var APPARAIT = C.apparait || [{ opacity: 0, transform: "translateY(6px)" }, { opacity: 1, transform: "none" }];
  function anim(el, kf, o) {
    if (!el || !el.animate || calme()) return null;
    try { return el.animate(kf, o); } catch (e) { return null; }
  }
  function $main() { return C.main ? D.querySelector(C.main) : null; }
  function exclu(el) { return !el || el.nodeType !== 1 || (el.closest && !!el.closest(EXCLURE)); }
  /* mode calme : les sites n'animent plus eux-mêmes ce qu'ils excluent (cartes, widgets) ; seul le fondu du moteur reste */
  function excluBase(el) { return !el || el.nodeType !== 1 || (el.closest && !!el.closest(BASE)); }
  function visible(el) { var r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight; }
  var MV = window.MOUV = { calme: calme, anim: anim, DOUX: DOUX };
  /* mode calme : opacité seule, quel que soit le mode (les règles de html.leger ne touchent pas les animations WAAPI) */
  function opac(el, kf, o) {
    if (!el || !el.animate || D.hidden) return null;
    try { return el.animate(kf, o); } catch (e) { return null; }
  }
  var MONTE = [{ opacity: 0 }, { opacity: 1 }];
  function fonduEnCours() { return R.hasAttribute("data-fondu") || !!file; }
  function fonduPossible() { return calme() && !D.hidden && !!(window.LEGER && LEGER.fondu) && !enTransition && !fonduEnCours(); }
  MV.fondu = function (fn) { if (fonduPossible()) LEGER.fondu(fn, { el: $main() }); else fn(); };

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
    var ev = e;
    function rejouer() {
      passe = true;
      try { dispatchEvent(new HashChangeEvent("hashchange", { oldURL: ev.oldURL, newURL: ev.newURL })); }
      finally { passe = false; }
      apresPage(type);
    }
    var sansFondu = type === "aucune" || type === "ancre";
    /* un menu ou la recherche se referme dans un fondu qui n'a pas encore pris sa capture : la page change avec lui */
    if (!sansFondu && file) { e.stopImmediatePropagation(); file.push(rejouer); setTimeout(nettoyer, 0); return; }
    /* mode léger, « réduire les animations » : un fondu au lieu d'une coupure */
    if (!sansFondu && fonduPossible()) { e.stopImmediatePropagation(); LEGER.fondu(rejouer, { el: $main() }); setTimeout(nettoyer, 0); return; }
    if (type === "aucune" || calme() || !D.startViewTransition || enTransition) { if (type !== "aucune") apresPage(type); setTimeout(nettoyer, 0); return; }
    e.stopImmediatePropagation();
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
    /* mode calme : une carte mémoire qui se retourne (classe « tourne ») passe par un fondu au lieu de changer de face d'un coup */
    var RET = C.retourne || "button.fc, .flash .carte, .fc", fc = null;
    if (calme()) { fc = t.closest(RET); var boite = fc ? null : t.closest("[data-cartes], [data-fc], #fc-zone, .flash"); if (boite) fc = boite.querySelector(RET); }
    if (fc) {
      var avant = fc.classList.contains("tourne");
      setTimeout(function () { if (fc.isConnected && fc.classList.contains("tourne") !== avant) opac(fc, [{ opacity: .3 }, { opacity: 1 }], { duration: 200, easing: "ease-out" }); }, 0);
    }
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
    var a = calme() ? opac(f, [{ opacity: 1 }, { opacity: 0 }], { duration: 180, easing: "ease-out", fill: "forwards" })
      : anim(f, C.disparait || [{ opacity: 1 }, { opacity: 0, transform: "translateY(-4px)" }], { duration: 220, easing: "ease-out", fill: "forwards" });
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
    if (!c || Date.now() - c.t > 900 || D.hidden || enTransition || fonduEnCours() || Date.now() - finTransition < 60 || Date.now() - pageRecente < 150) return;
    var doux = calme();
    var ajouts = [];
    muts.forEach(function (m) {
      [].forEach.call(m.addedNodes, function (n) {
        if (n.nodeType !== 1 || n.classList.contains("mv-fantome") || (doux ? excluBase(n) : exclu(n))) return;
        if (c.main && !c.main.contains(n) && !(C.zonesHors && n.closest && n.closest(C.zonesHors))) return;
        ajouts.push(n);
      });
    });
    if (!ajouts.length) return;
    /* seulement les nœuds de tête : un nœud ajouté dans un autre nœud ajouté suit son parent */
    var tete = ajouts.filter(function (n) { return n.isConnected && !ajouts.some(function (o) { return o !== n && o.contains(n); }); });
    /* gros redessin sans changement d'adresse (« Recommencer », nouvelle série) : le bloc qui les contient remonte en fondu */
    if (!tete.length || tete.length > 40) {
      if (!tete.length) return;
      var hote = tete[0].parentElement;
      while (hote && hote !== c.main && !tete.every(function (n) { return hote.contains(n); })) hote = hote.parentElement;
      /* (pas pendant une transition de vue lancée par le site : elle s'en charge) */
      if (hote && hote !== D.body && !exclu(hote) && !R.hasAttribute("data-mv")) opac(hote, [{ opacity: .3 }, { opacity: 1 }], { duration: 220, easing: "ease-out" });
      preparer(c.main); return;
    }
    /* le contenu d'une zone a été remplacé : fondu enchaîné */
    /* seulement si la zone a été remplacée, pas simplement complétée (explication ajoutée sous la question) */
    if (c.copie && c.z && (!c.z.isConnected || c.premier && !c.premier.isConnected && tete.some(function (n) { return c.z.contains(n); }))) {
      fantome(c); c.copie = null;
    }
    /* mode calme : opacité seule (ni hauteur qui glisse, ni mouvement) */
    if (doux) {
      tete.slice(0, 14).forEach(function (n) { if (visible(n)) opac(n, MONTE, { duration: 180, easing: "ease-out" }); });
      return;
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
    var s = e.target.closest ? e.target.closest("summary") : null;
    if (!s || e.target.closest("a, button, input")) return;
    var d = s.parentElement;
    if (!d || d.tagName !== "DETAILS" || !d.animate) return;
    /* mode calme : toutes les fiches, même celles que le site anime lui-même en mode complet ;
       fiches exclues du dépliage (detailsExclus) : le même fondu d'opacité, sans changement de hauteur animé */
    if (calme() || (C.detailsExclus && d.matches(C.detailsExclus))) { detailsCalme(e, d, s); return; }
    if (exclu(d)) return;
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

  /* mode calme (et fiches exclues du dépliage) : le contenu de la fiche apparaît en fondu, ou s'efface avant qu'elle se referme */
  function detailsCalme(e, d, s) {
    if (D.hidden) return;
    var corps = [].filter.call(d.children, function (el) { return el !== s; });
    if (!d.open) {
      setTimeout(function () { if (d.open) corps.forEach(function (el) { opac(el, MONTE, { duration: 180, easing: "ease-out" }); }); }, 0);
      return;
    }
    if (d._mvf) return;
    e.preventDefault();
    var fini = false, as = corps.map(function (el) { return opac(el, [{ opacity: 1 }, { opacity: 0 }], { duration: 150, easing: "ease-in", fill: "forwards" }); });
    function fermer() {
      if (fini) return; fini = true; d._mvf = 0;
      d.open = false;
      as.forEach(function (a) { if (a) try { a.cancel(); } catch (x) {} });
    }
    d._mvf = 1;
    if (as[0]) as[0].onfinish = fermer;
    setTimeout(fermer, as[0] ? 220 : 0);
  }

  /* ---------- F. mode calme : menu, recherche, thème dans un fondu ----------
     C.calques = [[sélecteur, classe d'état], …] : quand la classe d'état d'un de ces éléments change
     (menu ou recherche qui s'ouvre ou se ferme, quel qu'en soit le déclencheur : bouton, voile, Échap,
     retour du téléphone), ou quand le thème (data-theme de <html>) change, le changement est remis à
     l'état d'avant le temps de la capture, puis refait dans le fondu de LEGER.fondu.
     Un changement de page demandé pendant ce temps (lien du menu) passe dans le même fondu (file). */
  var file = null, moC = null;
  function calquesObserver() {
    if (!("MutationObserver" in window)) return;
    var liste = C.calques || [], suivis = [];
    moC = new MutationObserver(function (muts) {
      var ch = [];
      /* la première mutation de chaque attribut porte sa valeur d'avant */
      muts.forEach(function (m) {
        if (ch.some(function (x) { return x[0] === m.target && x[1] === m.attributeName; })) return;
        ch.push([m.target, m.attributeName, m.oldValue]);
      });
      /* seulement ce qui ouvre, ferme ou change de thème */
      ch = ch.filter(function (x) {
        var el = x[0], nv = el.getAttribute(x[1]);
        if (x[1] === "data-theme") return nv !== x[2];
        var k = null;
        suivis.forEach(function (s) { if (s[0] === el) k = s[1]; });
        if (!k) return false;
        var avant = (" " + (x[2] || "") + " ").indexOf(" " + k + " ") >= 0, apres = el.classList.contains(k);
        return avant !== apres;
      });
      if (!ch.length || !fonduPossible()) return;
      var nouv = ch.map(function (x) { return [x[0], x[1], x[0].getAttribute(x[1])]; });
      function poser(l) { l.forEach(function (x) { if (x[2] == null) x[0].removeAttribute(x[1]); else x[0].setAttribute(x[1], x[2]); }); moC.takeRecords(); }
      /* le temps de la capture, l'élément qui vient de recevoir le focus (champ de recherche) peut être masqué : on le lui rend */
      var foc = D.activeElement;
      poser(ch);
      file = [];
      LEGER.fondu(function () {
        var f = file; file = null;
        poser(nouv);
        if (foc && foc !== D.body && foc.isConnected && D.activeElement !== foc) try { foc.focus({ preventScroll: true }); } catch (x) {}
        (f || []).forEach(function (g) { try { g(); } catch (x) {} });
      }, { el: $main() });
      /* sans transition de vue, LEGER.fondu a déjà tout refait */
    });
    function brancher() {
      liste.forEach(function (c) {
        [].forEach.call(D.querySelectorAll(c[0]), function (el) {
          if (suivis.some(function (s) { return s[0] === el; })) return;
          suivis.push([el, c[1]]);
          moC.observe(el, { attributes: true, attributeFilter: ["class"], attributeOldValue: true });
        });
      });
    }
    brancher();
    moC.observe(R, { attributes: true, attributeFilter: ["data-theme"], attributeOldValue: true });
    MV.brancherCalques = brancher;
  }

  /* ---------- départ ---------- */
  function depart() {
    observer();
    calquesObserver();
    var m = $main();
    pile.push(cle(location.href));
    setTimeout(function () { cascade(m, "page"); preparer(m); if (C.apres) try { C.apres(m, "depart"); } catch (e) {} }, 30);
    if (C.depart) try { C.depart(); } catch (e) {}
  }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", depart); else depart();
})();
