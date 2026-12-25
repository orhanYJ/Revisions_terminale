/* Couche de mouvement : générée par outils/mouvement/installer.py, ne pas modifier ici (sources : outils/mouvement/sites/maths.js et outils/mouvement/moteur.js). */
/* =====================================================================
   CQFD (maths) : configuration et signature de la couche de mouvement
   (moteur : outils/mouvement/moteur.js ; transition de vue : sites/maths.css)

   Le carnet est relié en haut par une spirale :
   - changer de page = la feuille se soulève vers la spirale et découvre la
     suivante ; revenir en arrière (chapitre ou onglet précédent, bouton
     retour) = la feuille redescend ; changer d'onglet = l'encre gagne la
     feuille de haut en bas ;
   - le titre du chapitre et son grand numéro s'écrivent à la main ;
   - en descendant : chaque titre de partie est entouré au compas puis
     souligné au stylo rouge, les formules centrées s'écrivent de gauche à
     droite, les étiquettes « Propriété » et « Théorème » sont passées au
     surligneur, les notes de marge s'écrivent ;
   - QCM : la coche verte se trace, la barre de progression avance depuis
     la question précédente, le compteur de bonnes réponses saute, la
     question suivante arrive quand l'ancienne se soulève, le score défile ;
   - flashcards : « Je savais » range la carte à droite, « À revoir » la
     remet sous le paquet ;
   - accueil : le surligneur passe sur « CQFD », la devise s'écrit ;
   - thème : le tableau noir (ou la feuille) s'étend en cercle depuis le
     bouton ; le voile du menu et la recherche se referment en fondu.
   Tout passe par MOUV.anim (rien sous « réduire les animations » ni en
   mode léger) ; rien n'est caché hors d'une animation en cours.
   ===================================================================== */
(function () {
  "use strict";
  var D = document, R = D.documentElement;
  var DOUX = "cubic-bezier(.2,.8,.2,1)";
  var A_HAS = false;
  try { A_HAS = !!(window.CSS && CSS.supports && CSS.supports("selector(:has(a))")); } catch (e) {}
  function M() { return window.MOUV; }
  function calme() { var m = M(); return !m || m.calme(); }
  function anim(el, kf, o) { var m = M(); return m ? m.anim(el, kf, o) : null; }
  function $(s, r) { return (r || D).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || D).querySelectorAll(s)); }
  function main() { return D.getElementById("page"); }

  /* écriture à la main : le trait découvre l'élément de gauche à droite */
  function ecrire(el, duree, delai, marge) {
    var m = marge || "-.2em";
    return anim(el, [{ clipPath: "inset(" + m + " 100% " + m + " " + m + ")" }, { clipPath: "inset(" + m + " " + m + " " + m + " " + m + ")" }],
      { duration: duree, delay: delai || 0, easing: "cubic-bezier(.45,.05,.4,1)", fill: "backwards" });
  }
  function ecrirePseudo(el, pseudo, duree, delai) {
    if (!el || !el.animate || calme()) return null;
    try {
      return el.animate([{ clipPath: "inset(-20% 100% -20% -2px)" }, { clipPath: "inset(-20% -2px -20% -2px)" }],
        { duration: duree, delay: delai || 0, easing: "cubic-bezier(.45,.05,.4,1)", fill: "backwards", pseudoElement: pseudo });
    } catch (e) { return null; }
  }

  /* ---------- ce qui s'écrit quand on l'atteint ---------- */
  var io = ("IntersectionObserver" in window) ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      var f = attente.get(e.target); attente.delete(e.target);
      if (f && !calme()) f(120);
    });
  }, { rootMargin: "0px 0px -6% 0px" }) : null;
  var attente = new Map();
  /* à l'arrivée : tout de suite si visible, sinon quand on le rejoint */
  function quand(el, f, delai) {
    var r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) { if (io) { attente.set(el, f); io.observe(el); } return; }
    if (r.bottom > 0 && r.top < innerHeight * .94) { f(delai); return; }
    if (io) { attente.set(el, f); io.observe(el); }
  }
  var HORS = ".qcm, .flash, .anim, .wid, svg, table, .srch, .fil, .titre-ch, .hero";
  function signature(m, delai) {
    if (!m || calme()) return;
    attente.forEach(function (f, el) { if (io) io.unobserve(el); });
    attente.clear();
    var k = 0;
    /* titres de partie : le compas entoure le numéro, le stylo rouge souligne */
    $$("section.bloc > h2", m).forEach(function (h) {
      var c = $(".no circle", h), vu = h.getBoundingClientRect().top < innerHeight * .94;
      quand(h, function (d) {
        if (c && !vu) anim(c, [{ strokeDashoffset: 120 }, { strokeDashoffset: 0 }], { duration: 800, delay: d, easing: "ease-out", fill: "backwards" });
        ecrirePseudo(h, "::after", 520, d + (vu ? 300 : 260));
      }, delai);
    });
    /* formules centrées : elles s'écrivent */
    $$("math[display=block]", m).forEach(function (f) {
      if (f.closest(HORS) || k > 80) return;
      k++;
      quand(f, function (d) { ecrire(f, 620, d + 80, "-.35em"); }, delai + 60);
    });
    /* étiquettes au surligneur, notes de marge au stylo */
    $$(".boite.prop > .lab, .boite.thm > .lab", m).forEach(function (l) {
      if (l.closest(HORS)) return;
      quand(l, function (d) { ecrire(l, 420, d + 40, "-3px"); }, delai);
    });
    $$(".marge", m).forEach(function (n) {
      if (n.closest(HORS)) return;
      quand(n, function (d) { ecrire(n, 700, d + 200, "-.3em"); }, delai);
    });
  }

  /* titre de la page : grand numéro puis titre, à la main */
  function titre(m, delai) {
    if (!m || calme()) return;
    var t = $(".titre-ch", m);
    if (t) {
      var g = $(".gros", t), h = $("h1", t);
      if (g) ecrire(g, 360, delai, "-.25em");
      if (h) ecrire(h, 560, delai + 140, "-.25em");
    } else {
      var h1 = $(":scope > h1", m);
      if (h1) ecrire(h1, 560, delai, "-.25em");
    }
    var hero = $(".hero", m);
    if (hero) {
      var s = $("h1 span", hero), dv = $(".devise", hero);
      if (s) anim(s, [{ backgroundSize: "0% 100%" }, { backgroundSize: "100% 100%" }], { duration: 560, delay: delai + 180, easing: "cubic-bezier(.5,0,.3,1)", fill: "backwards" });
      if (dv) ecrire(dv, 760, delai + 520, "-.3em");
    }
  }

  /* ---------- sens de lecture : chapitre et onglet précédents ---------- */
  function ordreMenu() { return $$("#menu a").map(function (a) { return (a.getAttribute("href") || "").replace(/^#/, ""); }); }
  function racine(h) { return (h || "accueil").split("/")[0] || "accueil"; }
  /* data-mv-dir="retour" : chapitre ou onglet précédent (la feuille redescend), lu par maths.css */
  function typePage(avant, apres, type) {
    R.setAttribute("data-mv-dir", sens(avant, apres, type));
    return type;
  }
  function sens(avant, apres, type) {
    try {
      if (type === "page") {
        var o = ordreMenu(), i = o.indexOf(racine(avant)), j = o.indexOf(racine(apres));
        return i >= 0 && j >= 0 && j < i ? "retour" : "avant";
      }
      var t = $$("#page .onglets a").map(function (a) { return (a.getAttribute("href") || "").replace(/^#/, ""); });
      function rang(h) {
        var p = h.split("/"), x = t.indexOf(p.slice(0, 2).join("/"));
        if (x < 0 && p.length === 1) x = t.indexOf(p[0] + "/cours");
        if (x < 0 && p.length === 1) x = t.indexOf(p[0]);
        return x;
      }
      var a = rang(avant), b = rang(apres);
      return a >= 0 && b >= 0 && b < a ? "retour" : "avant";
    } catch (e) { return "avant"; }
  }
  /* hauteur de la spirale à l'écran (bord de la feuille qui se soulève) */
  addEventListener("hashchange", function () {
    var m = main(), tete = $(".tete");
    if (!m) return;
    var hb = tete ? Math.max(0, tete.getBoundingClientRect().bottom) : 0;
    var top = m.getBoundingClientRect().top, doc = top + (window.scrollY || 0);
    R.style.setProperty("--mv-haut", Math.round(Math.max(hb, top)) + "px");
    R.style.setProperty("--mv-haut-n", Math.round(Math.max(hb, doc)) + "px");
  }, true);

  /* ---------- gestes : QCM, flashcards ---------- */
  var geste = null, gesteT = 0;
  function lireBarre(c) { var i = $(".qcm .barre i", c); return i ? parseFloat(i.style.width) || 0 : -1; }
  function lireBons(c) { var s = $$(".qcm .haut > span", c)[2]; return s ? parseInt(s.textContent, 10) || 0 : -1; }
  function defiler(el) {
    var tn = el.firstChild, m = tn && tn.nodeType === 3 ? /^(\d+)( \/ \d+)$/.exec(tn.nodeValue) : null;
    if (!m || calme()) return;
    var fin = +m[1], suite = m[2], t0 = 0, duree = 260 + Math.min(fin, 20) * 30;
    if (!fin) return;
    function pas(t) {
      if (!tn.isConnected) return;
      if (!t0) t0 = t;
      var x = Math.min(1, (t - t0) / duree), e = 1 - Math.pow(1 - x, 3);
      tn.nodeValue = Math.round(fin * e) + suite;
      if (x < 1) requestAnimationFrame(pas);
    }
    tn.nodeValue = "0" + suite;
    setTimeout(function () { requestAnimationFrame(pas); }, 160);
  }
  function lancer(carte, su) {
    var r = carte.getBoundingClientRect(), hote = carte.closest("[data-cartes]");
    hote = hote && hote.parentElement;
    if (!hote || !r.width) return;
    var w = D.createElement("div"), c = carte.cloneNode(true);
    w.className = "flash mv-fantome"; w.setAttribute("aria-hidden", "true"); w.inert = true;
    w.style.cssText = "position:fixed;margin:0;left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px;pointer-events:none;z-index:40";
    c.removeAttribute("id"); c.style.animation = "none"; c.tabIndex = -1;
    w.appendChild(c); hote.appendChild(w);
    var r2 = w.getBoundingClientRect();
    if (Math.abs(r2.left - r.left) > 1 || Math.abs(r2.top - r.top) > 1) { w.style.left = (2 * r.left - r2.left) + "px"; w.style.top = (2 * r.top - r2.top) + "px"; }
    var dx = Math.min(90, r.width * .22);
    var a = anim(w, su
      ? [{ transform: "none", opacity: 1 }, { transform: "translate(" + dx + "px,-8px) rotate(6deg)", opacity: 0 }]
      : [{ transform: "none", opacity: 1 }, { transform: "translate(" + (-dx * .6) + "px,16px) rotate(-5deg) scale(.96)", opacity: 0 }],
      { duration: 380, easing: "cubic-bezier(.4,0,.6,1)", fill: "forwards" });
    setTimeout(function () { w.remove(); }, a ? 420 : 0);
  }
  D.addEventListener("click", function (e) {
    var t = e.target && e.target.closest ? e.target : null;
    if (!t || calme()) return;
    var cont = t.closest("[data-qcm], [data-cartes]");
    if (!cont) return;
    var avantBarre = lireBarre(cont), avantBons = lireBons(cont), score = !!$(".score", cont);
    var opt = t.closest(".qcm .opt"), suite = t.closest("[data-next], [data-re]");
    var su = t.closest("[data-su]"), rev = t.closest("[data-rev]");
    if (suite) { geste = "suivant"; gesteT = Date.now(); }
    if ((su || rev) && !(su || rev).disabled) { var k = $(".flash .carte", cont); if (k) lancer(k, !!su); }
    if (opt && opt.disabled) opt = null;
    setTimeout(function () {
      if (calme()) return;
      /* la coche se trace sur la bonne réponse */
      if (opt) $$(".opt.ok", cont).forEach(function (o) {
        try { o.animate([{ clipPath: "inset(-30% 100% -30% -10%)" }, { clipPath: "inset(-30% -10% -30% -10%)" }], { duration: 340, delay: 90, easing: "cubic-bezier(.5,0,.3,1)", fill: "backwards", pseudoElement: "::after" }); } catch (x) {}
      });
      /* la barre repart de la question précédente, le compteur saute */
      var i = $(".qcm .barre i", cont), w = lireBarre(cont);
      if (i && suite && avantBarre >= 0 && w > avantBarre) anim(i, [{ transform: "scaleX(" + (avantBarre / w).toFixed(3) + ")", transformOrigin: "0 50%" }, { transform: "none", transformOrigin: "0 50%" }], { duration: 560, delay: 140, easing: DOUX, fill: "backwards" });
      var b = $$(".qcm .haut > span", cont)[2];
      if (b && suite && avantBons >= 0 && lireBons(cont) > avantBons) anim(b, [{ transform: "scale(1)" }, { transform: "scale(1.35)", color: "var(--vert)" }, { transform: "scale(1)" }], { duration: 420, delay: 260, easing: "ease-out" });
      /* le score défile */
      var s = $(".score", cont);
      if (s && !score) defiler(s);
    }, 0);
  }, true);

  /* ---------- thème : le tableau noir s'étend depuis le bouton ---------- */
  D.addEventListener("click", function (e) {
    var b = e.target && e.target.closest ? e.target.closest("#bTheme") : null;
    if (!b || calme() || !D.startViewTransition || typeof b.onclick !== "function" || R.hasAttribute("data-mv")) return;
    e.stopPropagation(); e.preventDefault();
    var r = b.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    var rr = Math.ceil(Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)));
    R.style.setProperty("--mv-x", Math.round(x) + "px");
    R.style.setProperty("--mv-y", Math.round(y) + "px");
    R.style.setProperty("--mv-r", rr + "px");
    R.setAttribute("data-mv", "theme");
    var vt;
    try { vt = D.startViewTransition(function () { b.onclick.call(b, e); }); }
    catch (x2) { R.removeAttribute("data-mv"); b.onclick.call(b, e); return; }
    function fin() { if (R.getAttribute("data-mv") === "theme") R.removeAttribute("data-mv"); }
    vt.ready.catch(function () {}); /* transition interrompue (écran redimensionné) : pas une erreur */
    vt.finished.then(fin, fin);
  }, true);

  /* ---------- voile du menu et recherche : fermeture en fondu ---------- */
  function fondu(el, classe, duree) {
    if (calme() || !el.isConnected || getComputedStyle(el).display !== "none") return;
    var c = el.cloneNode(true);
    c.removeAttribute("id");
    $$("[id]", c).forEach(function (n) { n.removeAttribute("id"); });
    c.classList.add(classe, "mv-fantome"); c.setAttribute("aria-hidden", "true"); c.inert = true;
    c.style.pointerEvents = "none";
    el.parentNode.insertBefore(c, el.nextSibling);
    if (getComputedStyle(c).display === "none") { c.remove(); return; }
    var a = anim(c, [{ opacity: 1 }, { opacity: 0 }], { duration: duree, easing: "ease-out", fill: "forwards" });
    setTimeout(function () { c.remove(); }, a ? duree + 40 : 0);
  }
  function surveiller(id, classe, duree) {
    var el = D.getElementById(id);
    if (!el || !("MutationObserver" in window)) return;
    var etait = el.classList.contains(classe);
    new MutationObserver(function () {
      var est = el.classList.contains(classe);
      if (etait && !est) fondu(el, classe, duree);
      etait = est;
    }).observe(el, { attributes: true, attributeFilter: ["class"] });
  }

  /* ---------- interactifs : la légende change en douceur ---------- */
  D.addEventListener("click", function (e) {
    var w = e.target && e.target.closest ? e.target.closest(".wid") : null;
    if (!w || calme() || e.target.closest(".scene")) return;
    var n = $(".note", w), avant = n ? n.innerHTML : null;
    setTimeout(function () {
      if (n && n.isConnected && n.innerHTML !== avant) anim(n, [{ opacity: .2, transform: "translateY(3px)" }, { opacity: 1, transform: "none" }], { duration: 300, easing: DOUX });
    }, 0);
  }, true);

  window.MOUV_SITE = {
    main: "#page",
    /* mode léger : menu, voile et recherche qui s'ouvrent ou se ferment dans un fondu (moteur, section F) */
    calques: [["#menu", "ouvert"], ["#voile", "ouvert"], ["#srch", "on"]],
    blocs: ".boite:not(.exo .boite):not(.demo .boite):not(.fiche .boite), .demo, .exo, .annale, .fiche > h2, .ch-carte, .carte-prog > h3, .code, .wid, .cinq, .video-c, section.bloc > h2, #page > h2, #page > h3, .bandeau-video",
    /* contenus remplacés sur place : question suivante, score (les cartes ont leur propre geste) */
    zones: A_HAS ? ".qcm:has(.bas), .qcm:has([data-re])" : ".qcm",
    exclure: ".anim, .wid > *, .flash .carte",
    duree: 460,
    entree: [{ opacity: 0, transform: "translateY(12px)" }, { opacity: 1, transform: "none" }],
    /* changement d'onglet : l'en-tête du chapitre ne bouge pas ; le titre s'écrit (voir titre()) */
    get cascade() {
      var t = R.getAttribute("data-mv") || "";
      return t.indexOf("onglet") === 0 ? "#page > :not(.fil):not(.titre-ch):not(.onglets):not(h1)" : "#page > :not(.titre-ch):not(h1)";
    },
    /* la question qu'on quitte se soulève comme la feuille */
    get disparait() {
      if (geste === "suivant" && Date.now() - gesteT < 900) return [{ clipPath: "inset(0 0 0 0)" }, { clipPath: "inset(0 0 100% 0)", transform: "translateY(-6px)" }];
      return [{ opacity: 1 }, { opacity: 0, transform: "translateY(-4px)" }];
    },
    typePage: typePage,
    apres: function (m, type) {
      if (calme()) return;
      var retour = R.getAttribute("data-mv-dir") === "retour" || R.getAttribute("data-mv-sens") === "arriere";
      var d = type === "depart" ? 120 : type === "onglet" ? 120 : retour ? 90 : 220;
      if (type !== "onglet") titre(m, d);
      signature(m, d);
    },
    depart: function () {
      surveiller("voile", "ouvert", 240);
      surveiller("srch", "on", 160);
    }
  };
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
