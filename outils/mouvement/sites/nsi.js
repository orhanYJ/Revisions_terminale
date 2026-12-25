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
