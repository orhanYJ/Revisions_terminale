/* Ex libris (HLP) : configuration et signature de la couche de mouvement (voir outils/mouvement/moteur.js).
   Identité : livre ancien. Une page qui change se tourne comme celle d'un livre (outils/mouvement/sites/hlp.css :
   le bord de la page balaie l'écran, l'ombre de la feuille soulevée court devant lui) ; un onglet change comme
   une encre qui se dépose ; le thème clair / sombre s'allume ou s'éteint comme une chandelle, depuis le bouton.
   Signature : le titre s'écrit à la plume, le signet rouge glisse d'un onglet à l'autre, les fleurons se
   déploient depuis leur centre, le cul-de-lampe coule comme une goutte d'encre, la bonne réponse reçoit un
   sceau et la mauvaise est biffée (hlp.css), le score se compte, la table des matières s'encre ligne à ligne.
   Le site anime déjà beaucoup (outils/specialites/hlp/src/theme-ancien.css, style.css) : la page qui se tourne
   de app.js (main.tourne) n'est retirée que lorsqu'une transition de vue la remplace. */
(function () {
  "use strict";
  var R = document.documentElement, D = document;
  var AS = false;
  try { AS = !!(window.CSS && CSS.supports && CSS.supports("selector(:has(a))")); } catch (e) {}
  function mv() { return window.MOUV; }
  function calme() { var M = mv(); return !M || M.calme(); }
  function anim(el, kf, o) { var M = mv(); return M ? M.anim(el, kf, o) : null; }
  var DOUX = "cubic-bezier(.2,.8,.2,1)";
  /* une transition de vue est-elle en cours ? */
  function vtActive() {
    if (!D.getAnimations) return false;
    try { return D.getAnimations().some(function (a) { return a.effect && a.effect.pseudoElement && a.effect.pseudoElement.indexOf("view-transition") >= 0; }); } catch (e) { return false; }
  }
  function visible(el) { var r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && r.bottom > 0 && r.top < innerHeight; }

  var vtVient = 0;
  var CASCADE = "#main > :not(.entre):not(.folio):not(.pied):not([aria-hidden])";
  window.MOUV_SITE = {
    main: "#main",
    /* mode léger : menu, voile et recherche qui s'ouvrent ou se ferment dans un fondu (moteur, section F) */
    calques: [["#menu", "ouvert"], ["#voile-menu", "on"], ["#srch", "on"]],
    /* les blocs qui arrivent au défilement (ceux qui ont déjà leur mouvement sont dans « exclure ») */
    blocs: ".idee, .texte, .attention, .essentiel, .cadre-prog, .defs, .defile, .sujet, .redige, .plan-l, details.pli, .notion, .carte, .entree-c, .acces > a, .plus, .cle, .ex, h2",
    /* contenus remplacés d'un clic : la question suivante (une fois la réponse donnée), la citation suivante, la carte suivante */
    zones: AS ? ".qcm:not(:has(.choix button:not([disabled]))), .qui-c:not(:has(.choix button:not([disabled]))), #fc-zone" : "#fc-zone",
    /* déjà animés par le site (animations explicatives, frise, schémas, note de l'atelier, vidéo) ou par la signature */
    exclure: ".anim, [data-anim], .video-c, .note-a, .evt, [data-schema], .orn, .cul, .score, .mv-filet, .paraphe",
    /* premiers blocs d'une page : tout sauf « .entre », dont les enfants s'encrent déjà (theme-ancien.css) */
    cascade: CASCADE,
    duree: 520,
    entree: [{ opacity: 0, transform: "translateY(10px)" }, { opacity: 1, transform: "none" }],
    apparait: [{ opacity: 0, transform: "translateY(5px)" }, { opacity: 1, transform: "none" }],
    revele: [{ opacity: 0, transform: "translateY(12px)" }, { opacity: 1, transform: "none" }],
    /* la feuille d'avant glisse un peu vers la gauche en s'effaçant, comme une page qu'on tourne */
    disparait: [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateX(-10px)" }],
    typePage: function (avant, apres, type) {
      /* la transition de vue va-t-elle avoir lieu ? (le moteur n'en lance pas une seconde pendant la première) */
      vtVient = (!calme() && D.startViewTransition && !vtActive()) ? Date.now() : 0;
      /* d'un onglet à l'autre, l'en-tête de l'entrée ne change pas : rien n'y arrive en cascade (les blocs de « .entre » s'encrent déjà) */
      window.MOUV_SITE.cascade = type === "onglet" ? ".mv-rien" : CASCADE;
      return type;
    },
    apres: function (main, type) { arrivee(main, type); },
    depart: function () { brancher(); }
  };

  /* ---------- le titre s'écrit, les fleurons se déploient, le cul-de-lampe coule ---------- */
  /* jamais de découpe à surface nulle au départ : l'IntersectionObserver de Chrome tient compte du clip-path, un bloc invisible ne serait jamais révélé */
  var io = null, attente = new Map();
  function auDefilement(el, kf, o) {
    if (!io) {
      if (!("IntersectionObserver" in window)) return;
      io = new IntersectionObserver(function (es) {
        es.forEach(function (e) {
          if (!e.isIntersecting) return;
          var a = attente.get(e.target); attente.delete(e.target); io.unobserve(e.target);
          if (a) a.play();
        });
      }, { rootMargin: "0px 0px -8% 0px" });
    }
    var a = anim(el, kf, o); if (!a) return;
    a.pause(); attente.set(el, a); io.observe(el);
  }
  var FLEURON = [{ clipPath: "inset(-20% 45% -20% 45%)", opacity: .2 }, { clipPath: "inset(-20% 0 -20% 0)", opacity: 1 }];
  var GOUTTE = [{ clipPath: "inset(0 0 86% 0)" }, { clipPath: "inset(0 0 -10% 0)" }];
  function arrivee(main, type) {
    if (!main || calme()) return;
    attente.forEach(function (a, el) { if (!el.isConnected) { try { a.cancel(); } catch (e) {} attente.delete(el); if (io) io.unobserve(el); } });
    var h1 = main.querySelector(".page-entete h1");
    if (h1 && type !== "onglet" && visible(h1))
      anim(h1, [{ clipPath: "inset(-25% 100% -25% 0)" }, { clipPath: "inset(-25% -4% -25% 0)" }], { duration: 680, delay: type === "depart" ? 60 : 200, easing: "cubic-bezier(.45,.05,.3,1)", fill: "backwards" });
    [].forEach.call(main.querySelectorAll(".orn"), function (o) {
      if (o.getBoundingClientRect().top < innerHeight * .92) anim(o, FLEURON, { duration: 700, delay: 260, easing: DOUX, fill: "backwards" });
      else auDefilement(o, FLEURON, { duration: 760, easing: DOUX, fill: "backwards" });
    });
    [].forEach.call(main.querySelectorAll("svg.cul"), function (c) {
      if (c.getBoundingClientRect().top < innerHeight * .92) anim(c, GOUTTE, { duration: 900, delay: 300, easing: "cubic-bezier(.5,0,.3,1)", fill: "backwards" });
      else auDefilement(c, GOUTTE, { duration: 1000, easing: "cubic-bezier(.5,0,.3,1)", fill: "backwards" });
    });
  }

  /* ---------- le signet rouge sous l'onglet actif : il glisse d'un onglet à l'autre ---------- */
  function filet(main) {
    var a = main && main.querySelector(".onglets a.actif");
    if (!a || a.querySelector(".mv-filet")) return;
    var i = D.createElement("i"); i.className = "mv-filet"; i.setAttribute("aria-hidden", "true");
    a.classList.add("mv-f"); a.appendChild(i);
  }

  /* ---------- le score se compte ---------- */
  function compter(s) {
    var m = /^(\s*)(\d+)(\s*\/\s*\d+\s*)$/.exec(s.textContent);
    if (!m || +m[2] < 1 || calme() || !visible(s)) return;
    var fin = +m[2], t0 = performance.now(), duree = Math.min(900, 250 + fin * 60);
    s.textContent = m[1] + "0" + m[3];
    function pas(t) {
      if (!s.isConnected) return;
      var k = Math.min(1, (t - t0) / duree), v = Math.round(fin * (1 - Math.pow(1 - k, 3)));
      s.textContent = m[1] + v + m[3];
      if (k < 1) requestAnimationFrame(pas);
    }
    requestAnimationFrame(pas);
  }

  /* ---------- contenus remplacés hors d'une « zone » du moteur : l'ancien s'efface pendant que le nouveau s'encre ---------- */
  function fantome(z) {
    var r = z.getBoundingClientRect(), haut = Math.max(r.top, 0), bas = Math.min(r.bottom, innerHeight);
    if (bas - haut < 8 || r.width < 8) return null;
    var cadre = D.createElement("div"), copie = z.cloneNode(true);
    [].forEach.call(copie.querySelectorAll("[id]"), function (n) { n.removeAttribute("id"); });
    copie.removeAttribute("id");
    copie.style.cssText = "margin:0;position:absolute;left:0;top:" + (r.top - haut) + "px;width:" + r.width + "px";
    cadre.className = "mv-fantome"; cadre.setAttribute("aria-hidden", "true"); cadre.inert = true;
    cadre.style.cssText = "position:fixed;margin:0;left:" + r.left + "px;top:" + haut + "px;width:" + r.width + "px;height:" + (bas - haut) + "px;overflow:hidden;pointer-events:none;z-index:40";
    cadre.appendChild(copie);
    (z.parentElement || D.body).appendChild(cadre);
    return cadre;
  }
  function effacer(f) {
    if (!f) return;
    var a = anim(f, [{ opacity: 1 }, { opacity: 0, transform: "translateX(-8px)" }], { duration: 200, easing: "ease-out", fill: "forwards" });
    setTimeout(function () { f.remove(); }, a ? 240 : 0);
  }
  function encrer(els, max, pas) {
    var k = 0;
    els.forEach(function (el) {
      if (k >= max || !visible(el)) return;
      anim(el, [{ opacity: 0, transform: "translateY(6px)" }, { opacity: 1, transform: "none" }], { duration: 360, delay: 60 + k++ * pas, easing: DOUX, fill: "backwards" });
    });
  }
  /* boutons qui réécrivent une zone située à côté d'eux : [sélecteur du bouton, zone, blocs à encrer ensuite] */
  var VOISINES = [["[data-at]", "#atelier-zone", "#atelier-zone > *"], ["[data-fn]", "#liste-n", "#liste-n > .notion"], ["[data-fct]", "#fc-zone", "#fc-zone > *"], ["[data-ff]", "#frise", "#frise > .periode, #frise > .evt"]];

  var themePasse = false;
  function brancher() {
    var main = D.querySelector("#main");
    /* la page qui se tourne d'app.js (main.tourne) est remplacée par la transition de vue, quand elle a lieu */
    if (main && window.MutationObserver) {
      new MutationObserver(function () {
        if (vtVient && Date.now() - vtVient < 500 && main.classList.contains("tourne")) main.classList.remove("tourne");
      }).observe(main, { attributes: true, attributeFilter: ["class"] });
      /* chaque rendu de page : signet sous l'onglet actif, score à compter */
      new MutationObserver(function (muts) {
        filet(main);
        muts.forEach(function (m) {
          [].forEach.call(m.addedNodes, function (n) {
            if (n.nodeType !== 1) return;
            var s = n.matches(".score") ? n : n.querySelector(".score");
            if (s) compter(s);
          });
        });
      }).observe(main, { childList: true, subtree: true });
      filet(main);
    }

    D.addEventListener("click", function (e) {
      var t = e.target && e.target.closest ? e.target : null;
      if (!t) return;
      /* thème : la chandelle */
      var th = t.closest("#btn-theme");
      if (th && !themePasse) { theme(e, th); return; }
      if (calme()) return;
      /* menu du téléphone : la table des matières s'encre ligne à ligne */
      if (t.closest("#btn-menu")) {
        setTimeout(function () {
          var m = D.querySelector("#menu");
          if (m && m.classList.contains("ouvert")) encrer([].slice.call(m.querySelectorAll(".m-tete, h6, a")), 18, 22);
        }, 0);
        return;
      }
      for (var i = 0; i < VOISINES.length; i++) {
        var v = VOISINES[i];
        if (!t.closest(v[0]) || !D.querySelector(v[1])) continue;
        var z = D.querySelector(v[1]), f = fantome(z);
        /* le moteur n'anime pas ce qui arrive dans la zone : on s'en charge */
        z.classList.add("mv-non");
        setTimeout(function () {
          var zz = D.querySelector(v[1]);
          if (zz) zz.classList.remove("mv-non");
          effacer(f);
          encrer([].slice.call(D.querySelectorAll(v[2])), 14, 30);
        }, 0);
        return;
      }
    }, true);

    /* filtre des notions au clavier : la liste se réencre sans attendre */
    D.addEventListener("input", function (e) {
      if (calme() || !e.target || e.target.id !== "filtre-n") return;
      [].forEach.call(D.querySelectorAll("#liste-n > .notion"), function (el, k) {
        if (k < 12 && visible(el)) anim(el, [{ opacity: .35 }, { opacity: 1 }], { duration: 220, easing: "ease-out" });
      });
    });
  }

  /* ---------- thème : la lumière part du bouton (vers le clair) ou s'y retire (vers le sombre) ---------- */
  function theme(e, b) {
    if (calme() || !D.startViewTransition || vtActive()) return;
    e.stopImmediatePropagation(); e.preventDefault();
    var sombre = R.getAttribute("data-theme") ? R.getAttribute("data-theme") === "dark" : !!(window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches);
    var r = b.getBoundingClientRect();
    R.style.setProperty("--mv-x", Math.round(r.left + r.width / 2) + "px");
    R.style.setProperty("--mv-y", Math.round(r.top + r.height / 2) + "px");
    R.setAttribute("data-mv", "theme");
    R.setAttribute("data-mv-sens", sombre ? "clair" : "sombre");
    var vt;
    try {
      vt = D.startViewTransition(function () { themePasse = true; try { b.click(); } finally { themePasse = false; } });
    } catch (x) { fin(); themePasse = true; try { b.click(); } finally { themePasse = false; } return; }
    vt.ready.catch(function () {}); /* transition interrompue (écran redimensionné) : pas une erreur */
    vt.finished.then(fin, fin);
    function fin() {
      if (R.getAttribute("data-mv") === "theme") { R.removeAttribute("data-mv"); R.removeAttribute("data-mv-sens"); }
      R.style.removeProperty("--mv-x"); R.style.removeProperty("--mv-y");
    }
  }
})();
