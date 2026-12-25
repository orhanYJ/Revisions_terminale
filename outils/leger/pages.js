/* Passage d'une page à l'autre (page d'accueil → matière, matière → page d'accueil, pages À propos…) :
   transition de vue entre documents (@view-transition). Elle n'a lieu que si la page de départ et la page
   d'arrivée l'acceptent toutes les deux, et seulement dans les navigateurs qui la connaissent : ailleurs, rien ne change.
   En mode léger (choix du menu ⋯, appris, ?anim=leger, appareil modeste) ou sous « réduire les animations » : un simple
   fondu de 0,2 s (window.VT_PAGES_FONDU) ; si le mode léger se déclenche plus tard, la règle passe au fondu
   (L.passer de leger.js, passerLeger de la page d'accueil).
   La nouvelle page monte en fondu par-dessus l'ancienne, qui reste opaque dessous : pas d'écran blanc entre les deux.
   Le type « entre-pages » limite ces règles aux changements de page : les transitions de vue d'une même page
   (spécialités, Wordsmith) gardent les leurs. Posé par outils/leger/installer.py. */
(function () {
  /* en mode léger ou sous « réduire les animations » : un fondu simple de 0,2 s, jamais de coupure */
  var FONDU = "@view-transition{navigation:auto;types:entre-pages}" +
    "html:active-view-transition-type(entre-pages)::view-transition-old(root){animation:none}" +
    "html:active-view-transition-type(entre-pages)::view-transition-new(root){animation:vt-pages-f .2s ease-out both;mix-blend-mode:normal}" +
    "@keyframes vt-pages-f{from{opacity:0}}";
  window.VT_PAGES_FONDU = FONDU;
  var ls = null;
  try { ls = window.localStorage; } catch (e) {}
  function lire(k) { try { return ls ? ls.getItem(k) : null; } catch (e) { return null; } }
  var choix = (location.search.match(/[?&]anim=(leger|plein)/) || [])[1] || lire("animations");
  var faible = (navigator.deviceMemory && navigator.deviceMemory <= 2) || (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 2);
  var calme = choix === "leger" || (choix !== "plein" && (lire("animations-auto") === "leger" || faible)) ||
    document.documentElement.classList.contains("leger") ||
    (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  var s = document.createElement("style");
  s.id = "vt-pages";
  s.textContent = calme ? FONDU : "@view-transition{navigation:auto;types:entre-pages}" +
    "html:active-view-transition-type(entre-pages)::view-transition-old(root){animation:none}" +
    "html:active-view-transition-type(entre-pages)::view-transition-new(root){animation:vt-pages .34s cubic-bezier(.2,.8,.2,1) both;mix-blend-mode:normal}" +
    "@keyframes vt-pages{from{opacity:0;transform:translateY(14px)}}";
  document.head.appendChild(s);
})();
