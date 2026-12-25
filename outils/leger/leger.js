/* Mode léger commun aux sites (appareils modestes : tablette du lycée, vieux téléphone).
   Posé tout en haut du <head> de chaque site par outils/leger/installer.py, avant tout autre script.
   Choix gardé sur l'appareil (préférence d'affichage, même origine pour tous les sites) :
     localStorage "animations"      = "leger" | "plein"   (choisi dans le menu ⋯ de la page d'accueil)
     localStorage "animations-auto" = "leger"             (appris : appareil trop lent, ici ou sur la page d'accueil)
     ?anim=leger | ?anim=plein                            (pour la page seulement)
   En mode léger :
   - toute demande « prefers-reduced-motion » répond « réduire » : les couches de mouvement des sites ne se lancent pas
     (html.mo n'est pas posée, les canevas décoratifs s'arrêtent) ;
   - html.leger : animations et transitions CSS ramenées à leur état final, flous d'arrière-plan retirés.
   En mode automatique, deux mesures des images par seconde après le chargement ; si l'appareil est trop lent,
   le mode léger s'applique tout de suite et reste pour les visites suivantes. */
(function () {
  var R = document.documentElement, ls = null;
  try { ls = window.localStorage; } catch (e) {}
  function lire(k) { try { return ls ? ls.getItem(k) : null; } catch (e) { return null; } }
  function ecrire(k, v) { try { if (ls) ls.setItem(k, v); } catch (e) {} }
  var url = (location.search.match(/[?&]anim=(leger|plein)/) || [])[1];
  var choix = url || lire("animations");
  var L = { actif: false, mode: choix === "leger" || choix === "plein" ? choix : "auto" };
  window.LEGER = L;

  /* matchMedia : les requêtes sur le mouvement réduit suivent le mode léger, en direct */
  var mm = window.matchMedia ? window.matchMedia.bind(window) : null, suivis = [];
  if (mm) {
    window.matchMedia = function (q) {
      var reel = mm(q);
      if (!/prefers-reduced-motion/.test(q)) return reel;
      var reduire = !/no-preference/.test(q), o = {
        media: reel.media, onchange: null,
        addEventListener: function (t, f) { if (t === "change") suivis.push([o, f]); if (reel.addEventListener) reel.addEventListener(t, f); },
        removeEventListener: function (t, f) { suivis = suivis.filter(function (s) { return s[1] !== f; }); if (reel.removeEventListener) reel.removeEventListener(t, f); },
        addListener: function (f) { o.addEventListener("change", f); },
        removeListener: function (f) { o.removeEventListener("change", f); },
        dispatchEvent: function () { return false; }
      };
      Object.defineProperty(o, "matches", { get: function () { return L.actif ? reduire : reel.matches; } });
      return o;
    };
  }

  /* Fondu de secours : en mode léger ou sous « réduire les animations », un changement d'écran n'est jamais
     une coupure nette. LEGER.fondu(fn, {el}) fait le changement fn() dans une transition de vue réduite à
     un fondu (la nouvelle vue monte en 0,2 s par-dessus l'ancienne, opacité seule) ; sans transition de vue,
     l'élément el (ou le corps de la page) remonte de 0,25 à 1 d'opacité. Les couches de mouvement des sites
     l'appellent à la place de fn() quand leur propre transition est refusée. */
  var calmeReel = mm ? mm("(prefers-reduced-motion: reduce)") : null;
  L.calme = function () { return L.actif || !!(calmeReel && calmeReel.matches); };
  L.fondu = function (fn, o) {
    o = o || {};
    if (document.hidden || !document.body) { fn(); return null; }
    if (document.startViewTransition && !o.sansVT) {
      R.setAttribute("data-fondu", "");
      var t;
      try { t = document.startViewTransition(function () { fn(); }); }
      catch (e) { R.removeAttribute("data-fondu"); fn(); return null; }
      var fin = function () { if (!L._vt || L._vt === t) R.removeAttribute("data-fondu"); };
      L._vt = t;
      t.finished.then(fin, fin);
      return t;
    }
    fn();
    var el = o.el;
    if (typeof el === "string") el = document.querySelector(el);
    el = el || document.body;
    if (el && el.animate) try { el.animate([{ opacity: 0.25 }, { opacity: 1 }], { duration: 220, easing: "ease-out" }); } catch (e) {}
    return null;
  };

  L.passer = function (garder) {
    if (L.actif) return;
    L.actif = true;
    R.classList.add("leger");
    R.classList.remove("mo");
    var vt = document.getElementById("vt-pages");   /* entre deux pages : fondu simple (outils/leger/pages.js) */
    if (vt && window.VT_PAGES_FONDU) vt.textContent = window.VT_PAGES_FONDU;
    if (garder) ecrire("animations-auto", "leger");
    suivis.forEach(function (s) {
      try {
        var ev = { matches: s[0].matches, media: s[0].media };
        if (typeof s[1] === "function") s[1](ev); else if (s[1] && s[1].handleEvent) s[1].handleEvent(ev);
      } catch (e) {}
    });
  };

  var faible = (navigator.deviceMemory && navigator.deviceMemory <= 2) || (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 2);
  if (L.mode === "leger" || (L.mode === "auto" && (lire("animations-auto") === "leger" || faible))) { L.passer(L.mode === "auto"); return; }
  if (L.mode !== "auto" || !window.requestAnimationFrame) return;

  /* mesure : moins de 25 images par seconde, ou deux fois moins de 45 → léger */
  var moyens = 0;
  function sonder(attente, duree) {
    setTimeout(function () {
      if (L.actif || document.hidden) return;
      if (mm && mm("(prefers-reduced-motion: reduce)").matches) return;
      var n = 0, lents = 0, t0 = 0, avant = 0;
      function image(t) {
        var dt = t - avant; avant = t; n++; if (dt > 34) lents++;
        if (t - t0 < duree) { requestAnimationFrame(image); return; }
        var moy = (t - t0) / Math.max(1, n);
        if (n > 3 && (moy > 40 || lents / n > 0.4)) L.passer(true);
        else if (n > 3 && (moy > 22 || lents / n > 0.2)) { if (++moyens >= 2) L.passer(true); }
      }
      requestAnimationFrame(function (t) { t0 = avant = t; requestAnimationFrame(image); });
    }, attente);
  }
  function lancer() { sonder(1500, 1800); sonder(6000, 1800); }
  if (document.readyState === "complete") lancer(); else window.addEventListener("load", lancer);
})();
