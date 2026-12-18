/* Mode sombre des sites d'ACL écrit : suit le réglage du téléphone tant que l'élève n'a rien choisi ;
   le bouton de la barre d'outils (#btn-mode) bascule et garde le choix sur l'appareil (localStorage « acl-ecrit-mode »,
   clair | sombre, commun aux trois sites). Script en ligne dans le <head> : le thème est posé avant l'affichage. */
(function () {
  var d = document.documentElement, CLE = "acl-ecrit-mode";
  var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function lire() { try { var v = localStorage.getItem(CLE); return v === "clair" || v === "sombre" ? v : null; } catch (e) { return null; } }
  function systeme() { return mq && mq.matches ? "sombre" : "clair"; }
  function poser(m) { d.setAttribute("data-theme", m); etiquette(); }
  function etiquette() {
    var b = document.getElementById("btn-mode");
    if (!b) return;
    var en = d.getAttribute("data-currentlang") === "en", sombre = d.getAttribute("data-theme") === "sombre";
    var t = sombre ? (en ? "Light mode" : "Mode clair") : (en ? "Dark mode" : "Mode sombre");
    b.setAttribute("title", t);
    b.setAttribute("aria-label", t);
    b.setAttribute("aria-pressed", sombre ? "true" : "false");
    var l = b.querySelector(".lbl");
    if (l) l.textContent = sombre ? (en ? "Light" : "Clair") : (en ? "Dark" : "Sombre");
  }
  poser(lire() || systeme());
  if (mq) {
    var suivre = function () { if (!lire()) poser(systeme()); };
    if (mq.addEventListener) mq.addEventListener("change", suivre); else if (mq.addListener) mq.addListener(suivre);
  }
  function brancher() {
    var b = document.getElementById("btn-mode");
    if (!b) return;
    etiquette();
    b.addEventListener("click", function () {
      var m = d.getAttribute("data-theme") === "sombre" ? "clair" : "sombre";
      try { localStorage.setItem(CLE, m); } catch (e) {}
      poser(m);
    });
    new MutationObserver(etiquette).observe(d, { attributes: true, attributeFilter: ["data-currentlang"] });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", brancher); else brancher();
})();
