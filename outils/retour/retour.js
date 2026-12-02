/* Lien « Toutes les matières » vers la page d'accueil commune (Révisions Terminale).
   Chaque site le charge sur sa page d'accueil :
     <script src="../commun/retour.js?v=N" data-dans="SÉLECTEUR" data-ou="debut|avant|apres|fin" defer></script>
   SÉLECTEUR désigne un élément de la page d'accueil du site ; « A >>> B » cherche B dans le Shadow DOM de A.
   Le lien vit dans son propre Shadow DOM (le style du site ne le touche pas) et prend la couleur du texte
   de l'endroit où il est posé, donc le thème et le mode sombre du site. Il est reposé s'il disparaît
   (sites qui redessinent leur accueil). Source : outils/retour/retour.js, installé par outils/retour/installer.py. */
(function () {
  "use strict";
  var s = document.currentScript;
  if (!s || !s.getAttribute("data-dans")) return;
  var dans = s.getAttribute("data-dans"), ou = s.getAttribute("data-ou") || "debut",
      marge = s.getAttribute("data-marge") || "0 0 14px",
      base = new URL("../", s.src).href, hote = null, vus = [];

  function fabriquer() {
    var h = document.createElement("span");
    h.className = "rt-retour";
    h.style.cssText = "display:block;margin:" + marge + ";position:relative;z-index:3;text-align:left";
    var r = h.attachShadow({ mode: "open" });
    r.innerHTML = "<style>" +
      "a{display:inline-flex;align-items:center;gap:7px;padding:4px 13px 4px 4px;border-radius:999px;" +
      "border:1px solid color-mix(in srgb,currentColor 26%,transparent);background:color-mix(in srgb,currentColor 7%,transparent);" +
      "color:inherit;text-decoration:none;font:600 13px/1.25 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;" +
      "letter-spacing:0;text-transform:none;font-style:normal;white-space:nowrap;-webkit-tap-highlight-color:transparent;" +
      "transition:background .2s,border-color .2s}" +
      "a:hover,a:focus-visible{background:color-mix(in srgb,currentColor 15%,transparent);border-color:color-mix(in srgb,currentColor 50%,transparent);outline:none}" +
      "img{width:24px;height:24px;border-radius:7px;display:block}" +
      "i{font-style:normal;opacity:.7}" +
      "</style><a href='" + base + "' aria-label='Revenir à Révisions Terminale : toutes les matières'>" +
      "<img src='" + base + "icon-192.png' alt=''><i aria-hidden='true'>‹</i>Toutes les matières</a>";
    return h;
  }
  function suivre(racine) {
    if (vus.indexOf(racine) >= 0 || !("MutationObserver" in window)) return;
    vus.push(racine);
    var attente = false;
    new MutationObserver(function () {
      if (attente) return;
      attente = true;
      requestAnimationFrame(function () { attente = false; poser(); });
    }).observe(racine, { childList: true, subtree: true });
  }
  function trouver() {
    var parts = dans.split(">>>"), racine = document, e = null;
    for (var i = 0; i < parts.length; i++) {
      try { e = racine.querySelector(parts[i].trim()); } catch (err) { return null; }
      if (!e) return null;
      if (i < parts.length - 1) { racine = e.shadowRoot; if (!racine) return null; suivre(racine); }
    }
    return e;
  }
  function enPlace(e) {
    if (!hote || !hote.isConnected) return false;
    if (ou === "debut") return hote.parentNode === e && e.firstElementChild === hote;
    if (ou === "fin") return hote.parentNode === e;
    if (ou === "avant") return hote.nextElementSibling === e;
    return hote.previousElementSibling === e;
  }
  function poser() {
    var e = trouver();
    if (!e || enPlace(e)) return;
    hote = hote || fabriquer();
    if (ou === "debut") e.insertBefore(hote, e.firstChild);
    else if (ou === "fin") e.appendChild(hote);
    else if (ou === "avant") e.parentNode.insertBefore(hote, e);
    else e.parentNode.insertBefore(hote, e.nextSibling);
  }
  function demarrer() { poser(); suivre(document.body); setInterval(poser, 1500); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", demarrer);
  else demarrer();
})();
