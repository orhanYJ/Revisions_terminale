/* Couche de mouvement : générée par outils/mouvement/installer.py, ne pas modifier ici (sources : outils/mouvement/sites/hggsp.js et outils/mouvement/moteur.js). */
/* Ligne rouge (HGGSP) : configuration de la couche de mouvement (voir outils/mouvement/moteur.js)
   et signature « salle de crise ». Le site anime déjà beaucoup (dossier qui s'ouvre, titre caviardé,
   tampons, télétype, radar, cartes et animations explicatives) : on ne refait rien de tout cela.
   Ce fichier ajoute :
   - changement de page : un bandeau de caviardage (barre noire à bord rouge) balaie l'écran ;
     onglet (adresse ou boutons d'onglets) : une ligne rouge balaie la zone qui change ;
     thème clair / sombre : balayage de radar depuis le bouton ;
   - fiche « À retenir » : les barres de caviardage se posent et se lèvent ;
   - QCM : verdict tamponné (CSS), score qui défile ; cartes mémoire : la carte part au classement ;
   - tampons plus bas dans la page : ils frappent quand on les atteint ;
   - frise : filtres qui resserrent la frise, dates masquées sous des barres ;
   - schéma interactif, vidéo du chapitre : la lecture glisse, le panneau s'ouvre en douceur. */
(function () {
  "use strict";
  var R = document.documentElement, D = document;
  var VT = !!D.startViewTransition;
  function calme() { return !window.MOUV || window.MOUV.calme(); }
  function anim(el, kf, o) { return window.MOUV ? window.MOUV.anim(el, kf, o) : null; }
  var DOUX = "cubic-bezier(.2,.8,.2,1)";
  function sansAncre(h) { return String(h || "").split("@")[0] || "accueil"; }

  window.MOUV_SITE = {
    main: "#app",
    /* mode léger : menu, voile et recherche qui s'ouvrent ou se ferment dans un fondu (moteur, section F) */
    calques: [["#nav", "ouvert"], ["#voile-nav", "on"], ["#srch", "on"]],
    /* blocs révélés en défilant ; la cascade d'arrivée d'une page est celle du site (.page > *) */
    blocs: ".carte-p, h2.sec, .fiche-r, .structure .bloc, figure.anim, figure.carto, figure.schema, .frise-bloc, .seg, .alerte, .suite, .tab-cadre, .video-b, details.pli",
    cascade: ".mv-aucun",
    /* clics qui remplacent un contenu sur place : question suivante, score, carte mémoire */
    zones: ".qcm:has(.expl), .qcm:has(.fin), .fc",
    /* encarts que le site fait déjà glisser lui-même (rejouer) ou qui changent à chaque étape */
    exclure: ".carto-info, .frise-info, .lecture, .a-legende, .a-cadre, .carto-cadre, .frise-cadre, .conf",
    duree: 500,
    /* un dossier qui glisse sur le bureau */
    /* le nouveau dossier attend que l'ancien ait presque quitté la table */
    apparait: [{ opacity: 0, transform: "translateX(16px)" }, { opacity: 0, transform: "translateX(16px)", offset: .28 }, { opacity: 1, transform: "none" }],
    disparait: [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateX(-12px)" }],
    revele: [{ opacity: 0, transform: "translateY(16px) rotate(-.6deg)" }, { opacity: 1, transform: "none" }],
    typePage: function (avant, apres, type) {
      /* après la première navigation, le site ne rejoue plus l'ouverture du dossier entier : le balayage s'en charge */
      if (VT) R.classList.add("mv-nav");
      /* lien vers un paragraphe de la page ouverte : le site défile seulement */
      if (apres.indexOf("@") > 0 && sansAncre(apres) === sansAncre(avant)) return "ancre";
      return type;
    },
    apres: function () { tampons(); },
    depart: function () { tampons(); }
  };

  /* ---------- transitions de vue lancées par la signature (onglets, thème) ---------- */
  var passe = false, jeton = 0;
  function transition(type, sens, faire) {
    var j = ++jeton;
    R.setAttribute("data-mv", type);
    R.setAttribute("data-mv-sens", sens);
    var vt;
    try { vt = D.startViewTransition(function () { passe = true; try { faire(); } finally { passe = false; } }); }
    catch (e) { passe = true; try { faire(); } finally { passe = false; } fin(); return; }
    vt.ready.catch(function () {}); /* transition interrompue (écran redimensionné) : pas une erreur */
    vt.finished.then(fin, fin);
    function fin() {
      if (j !== jeton || R.getAttribute("data-mv") !== type) return;
      R.removeAttribute("data-mv");
      R.style.removeProperty("--mv-zt");
      R.style.removeProperty("--mv-x");
      R.style.removeProperty("--mv-y");
    }
  }
  function libre() { return VT && !passe && !calme() && !R.hasAttribute("data-mv"); }

  /* onglets d'un chapitre, d'un dossier de thème, de l'entraînement : la zone change sous une ligne rouge */
  D.addEventListener("click", function (e) {
    if (!libre()) return;
    var b = e.target.closest ? e.target.closest(".onglets button, #portee button") : null;
    if (!b || b.disabled || b.getAttribute("aria-selected") === "true" || b.getAttribute("aria-pressed") === "true") return;
    var freres = [].slice.call(b.parentElement.children), actif = -1;
    freres.forEach(function (x, i) { if (x.getAttribute("aria-selected") === "true" || x.getAttribute("aria-pressed") === "true") actif = i; });
    var sens = freres.indexOf(b) < actif ? "arriere" : "avant";
    /* la ligne ne parcourt que ce qui change : du haut de la zone (ou des onglets) au bas de l'écran */
    var page = b.closest(".page"), zone = page && page.querySelector("#zone-ex, #zone-t, #zone-e");
    var haut = Math.max(0, Math.min(innerHeight, (b.closest("#portee") ? b.getBoundingClientRect().top : zone ? zone.getBoundingClientRect().top : 0) - 12));
    R.style.setProperty("--mv-zt", Math.round(haut) + "px");
    e.stopPropagation();
    transition("onglet", sens, function () { b.click(); });
  }, true);

  /* thème clair / sombre : le nouveau thème passe sous le balai d'un radar centré sur le bouton */
  D.addEventListener("click", function (e) {
    if (!libre()) return;
    var b = e.target.closest ? e.target.closest("#theme-btn") : null;
    if (!b) return;
    var r = b.getBoundingClientRect();
    R.style.setProperty("--mv-x", Math.round(r.left + r.width / 2) + "px");
    R.style.setProperty("--mv-y", Math.round(r.top + r.height / 2) + "px");
    e.stopPropagation();
    transition("theme", "avant", function () { b.click(); });
  }, true);

  /* ---------- fiche « À retenir » : barres de caviardage ---------- */
  var dejaVus = null;
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("#caviarder") : null;
    dejaVus = null;
    if (!b || calme()) return;
    var tab = D.querySelector(".retenir table");
    if (tab && tab.classList.contains("caviarde")) dejaVus = [].filter.call(tab.querySelectorAll("td"), function (td) { return td.classList.contains("vu"); });
  }, true);
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("#caviarder") : null;
    if (!b || calme()) return;
    var tab = D.querySelector(".retenir table");
    if (!tab || tab.classList.contains("caviarde")) return;
    /* on vient de tout dévoiler : les barres encore posées se lèvent */
    (dejaVus || []).forEach(function (td) { td.classList.add("mv-sans"); });
    tab.classList.add("mv-decav");
    clearTimeout(tab._mv);
    tab._mv = setTimeout(function () {
      tab.classList.remove("mv-decav");
      [].forEach.call(tab.querySelectorAll(".mv-sans"), function (td) { td.classList.remove("mv-sans"); });
    }, 900);
  });

  /* ---------- QCM et cartes mémoire ---------- */
  var sensCarte = 0, tCarte = 0;
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("#fc-oui, #fc-non") : null;
    if (b) { sensCarte = b.id === "fc-oui" ? 1 : -1; tCarte = Date.now(); }
  }, true);
  /* le score final défile jusqu'à sa valeur */
  function compter(el) {
    var m = /^(\d+)(\s*\/\s*\d+)$/.exec(el.textContent.trim());
    if (!m || +m[1] === 0) return;
    var n = +m[1], fin = m[2], t0 = 0, duree = Math.min(900, 300 + n * 50);
    function pas(t) {
      if (!t0) t0 = t;
      var x = Math.min(1, (t - t0) / duree), v = Math.round(n * (1 - Math.pow(1 - x, 3)));
      el.textContent = v + fin;
      if (x < 1 && el.isConnected) requestAnimationFrame(pas); else el.textContent = n + fin;
    }
    el.textContent = "0" + fin;
    requestAnimationFrame(pas);
  }
  function nouveaux(n) {
    if (n.nodeType !== 1) return;
    /* la copie fantôme d'une carte mémoire : la carte part au classement (à droite) ou à revoir (à gauche) */
    if (n.classList.contains("mv-fantome")) {
      var sc = n.querySelector(".scene");
      if (sc && Date.now() - tCarte < 900) anim(sc, [{ transform: "none" }, { transform: "translateX(" + (sensCarte * 70) + "px) rotate(" + (sensCarte * 5) + "deg)" }], { duration: 240, easing: "cubic-bezier(.5,0,.8,.6)", fill: "forwards" });
      return;
    }
    var sc2 = n.matches(".score") ? [n] : n.querySelectorAll ? n.querySelectorAll(".fin .score") : [];
    [].forEach.call(sc2, compter);
  }
  function observer() {
    new MutationObserver(function (muts) {
      if (calme()) return;
      muts.forEach(function (m) { [].forEach.call(m.addedNodes, nouveaux); });
    }).observe(D.body, { childList: true, subtree: true });
  }

  /* ---------- tampons : ceux qu'on découvre en défilant frappent à leur arrivée ---------- */
  var FRAPPE = [
    { transform: "rotate(-14deg) scale(2.1)", opacity: 0 },
    { transform: "rotate(-5deg) scale(.94)", opacity: 1, offset: .6 },
    { transform: "rotate(-5deg) scale(1)", opacity: .9 }
  ];
  var FRAPPE_CLASSE = [
    { transform: "rotate(-12deg) scale(1.9)", opacity: 0 },
    { transform: "rotate(-4deg) scale(.95)", opacity: 1, offset: .6 },
    { transform: "rotate(-4deg) scale(1)", opacity: 1 }
  ];
  var vus = new WeakSet(), attente = new Map();
  var io = ("IntersectionObserver" in window) ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      var a = attente.get(e.target); attente.delete(e.target); io.unobserve(e.target);
      if (a) a.play();
    });
  }, { rootMargin: "0px 0px -10% 0px" }) : null;
  function tampons() {
    if (!io || calme()) return;
    var app = D.getElementById("app");
    if (!app) return;
    [].forEach.call(app.querySelectorAll(".tampon, .fiche-r .classe"), function (el) {
      if (vus.has(el)) return;
      vus.add(el);
      if (el.closest(".mv-fantome")) return;
      var r = el.getBoundingClientRect();
      if (!r.width || r.top < innerHeight * .9) return;
      var a = anim(el, el.classList.contains("classe") ? FRAPPE_CLASSE : FRAPPE, { duration: 480, delay: 260, easing: "cubic-bezier(.3,1.5,.5,1)", fill: "backwards" });
      if (!a) return;
      a.pause(); attente.set(el, a); io.observe(el);
    });
  }
  addEventListener("beforeprint", function () { attente.forEach(function (a) { try { a.finish(); } catch (e) {} }); attente.clear(); });
  var tTampons = 0;
  D.addEventListener("click", function () {
    /* un onglet ou un pli ajoute des fiches : on les arme aussi */
    clearTimeout(tTampons);
    tTampons = setTimeout(tampons, 120);
  });

  /* ---------- frise : filtres et dates masquées ---------- */
  var avantFrise = null;
  D.addEventListener("click", function (e) {
    avantFrise = null;
    var b = e.target.closest ? e.target.closest(".frise-filtres button[data-c]") : null;
    if (!b || calme()) return;
    var bloc = b.closest(".frise-bloc"), cadre = bloc && bloc.querySelector(".frise-cadre");
    if (!cadre) return;
    var evs = [].slice.call(bloc.querySelectorAll(".ev"));
    avantFrise = { cadre: cadre.getBoundingClientRect(), evs: evs, r: evs.map(function (x) { return x.style.display === "none" ? null : x.getBoundingClientRect(); }) };
  }, true);
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".frise-filtres button") : null;
    if (!b || calme()) return;
    if (b.getAttribute("data-mode") === "cache") {
      var f = b.closest(".frise-bloc").querySelector(".frise");
      if (f && !f.classList.contains("cache")) {
        f.classList.add("mv-devoile");
        clearTimeout(f._mv); f._mv = setTimeout(function () { f.classList.remove("mv-devoile"); }, 900);
      }
      return;
    }
    var A = avantFrise; avantFrise = null;
    if (!A || !b.hasAttribute("data-c")) return;
    var c = A.cadre, k = 0;
    A.evs.forEach(function (ev, i) {
      var r0 = A.r[i], cache = ev.style.display === "none";
      if (cache) {
        /* l'événement retiré s'efface sur place, rogné au cadre de la frise */
        if (!r0 || r0.right < c.left || r0.left > c.right) return;
        var g = ev.cloneNode(true);
        g.removeAttribute("data-i"); g.classList.add("mv-fantome"); g.setAttribute("aria-hidden", "true"); g.inert = true;
        g.style.cssText += ";position:fixed;margin:0;box-sizing:border-box;left:" + r0.left + "px;top:" + r0.top + "px;width:" + r0.width + "px;height:" + r0.height + "px;pointer-events:none;z-index:20;clip-path:inset(0 " + Math.max(0, r0.right - c.right) + "px 0 " + Math.max(0, c.left - r0.left) + "px)";
        ev.parentElement.appendChild(g);
        var a = anim(g, [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateY(10px) scale(.92)" }], { duration: 240, easing: "ease-in", fill: "forwards" });
        setTimeout(function () { g.remove(); }, a ? 280 : 0);
        return;
      }
      var r1 = ev.getBoundingClientRect();
      if (!r0) {
        if (r1.right < c.left || r1.left > c.right) return;
        anim(ev, [{ opacity: 0, transform: "translateY(-12px) scale(.9)" }, { opacity: 1, transform: "none" }], { duration: 360, delay: 60 + Math.min(k++, 8) * 35, easing: "cubic-bezier(.3,1.4,.5,1)", fill: "backwards" });
        return;
      }
      var dx = r0.left - r1.left;
      if (Math.abs(dx) > 1 && r1.right > c.left - 400 && r1.left < c.right + 400) anim(ev, [{ transform: "translateX(" + dx + "px)" }, { transform: "none" }], { duration: 340, easing: DOUX });
    });
  });

  /* ---------- schéma interactif : la lecture change en glissant ---------- */
  D.addEventListener("click", function (e) {
    var s = e.target.closest ? e.target.closest("figure.schema") : null;
    if (!s || calme() || !e.target.closest(".choix button, .sch-zone")) return;
    var l = s.querySelector(".lecture");
    if (l) anim(l, [{ opacity: 0, transform: "translateX(14px)" }, { opacity: 1, transform: "none" }], { duration: 320, easing: DOUX });
  });

  /* ---------- vidéo du chapitre : le panneau s'ouvre et se referme en douceur ---------- */
  var hVideo = 0;
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".video-btn") : null;
    if (b && !calme()) hVideo = b.parentElement.offsetHeight;
  }, true);
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".video-btn") : null;
    if (!b || calme() || !hVideo) return;
    var bloc = b.parentElement, c = bloc.querySelector(".video-c"), ouvre = b.getAttribute("aria-expanded") === "true";
    if (!c || !bloc.animate) return;
    if (bloc._mv) bloc._mv.cancel();
    if (!ouvre) c.hidden = false;
    var h0 = hVideo, h1 = ouvre ? bloc.offsetHeight : b.offsetHeight;
    hVideo = 0;
    if (Math.abs(h1 - h0) < 4) { if (!ouvre) c.hidden = true; return; }
    var ov = bloc.style.overflow; bloc.style.overflow = "clip";
    var a = bloc.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(560, 260 + Math.abs(h1 - h0) * .3), easing: DOUX });
    bloc._mv = a;
    if (ouvre) anim(c, [{ opacity: 0, transform: "translateY(-8px)" }, { opacity: 1, transform: "none" }], { duration: 380, delay: 80, easing: DOUX, fill: "backwards" });
    function fin() { bloc._mv = null; bloc.style.overflow = ov; if (b.getAttribute("aria-expanded") !== "true") c.hidden = true; }
    a.onfinish = a.oncancel = fin;
  });

  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", observer); else observer();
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
