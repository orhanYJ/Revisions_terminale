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
