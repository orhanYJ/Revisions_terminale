/* Lien « Toutes les matières » vers la page d'accueil commune (Révisions Terminale).
   Chaque site le charge sur sa page d'accueil :
     <script src="../commun/retour.js?v=N" data-site="svt" data-dans="SÉLECTEUR" data-ou="debut|avant|apres|fin" defer></script>
   SÉLECTEUR désigne un élément de la page d'accueil du site ; « A >>> B » cherche B dans le Shadow DOM de A.
   Le lien vit dans son propre Shadow DOM (le style du site ne le dérange pas) mais il est habillé comme le site :
   STYLES[site] copie un bouton ou une étiquette de sa page d'accueil (police, couleurs par les variables CSS du site,
   donc thème et mode sombre suivis, coins, bordure, ombre). Il est reposé s'il disparaît (sites qui redessinent leur
   accueil). Source : outils/retour/retour.js, installé par outils/retour/installer.py. */
(function () {
  "use strict";
  var s = document.currentScript;
  if (!s || !s.getAttribute("data-dans")) return;
  var dans = s.getAttribute("data-dans"), ou = s.getAttribute("data-ou") || "debut",
      site = s.getAttribute("data-site") || (location.pathname.split("/").filter(Boolean).slice(-1)[0] || ""),
      base = new URL("../", s.src).href, hote = null, vus = [];

  /* petite grille de pastilles : « toutes les matières » */
  var G = '<svg class="g" viewBox="0 0 12 12" aria-hidden="true"><path fill="currentColor" d="M1 1h2.4v2.4H1zM4.8 1h2.4v2.4H4.8zM8.6 1H11v2.4H8.6zM1 4.8h2.4v2.4H1zM4.8 4.8h2.4v2.4H4.8zM8.6 4.8H11v2.4H8.6zM1 8.6h2.4V11H1zM4.8 8.6h2.4V11H4.8zM8.6 8.6H11V11H8.6z"/></svg>';
  var T = "Toutes les matières", F = '<i class="f" aria-hidden="true">‹</i>';

  /* html : contenu du lien ; css : son habillage ; marge : autour du lien dans la page */
  var STYLES = {
    svt: { html: F + G + "<span>" + T + "</span>",
      css: "a{font:600 12.5px/1.2 ui-sans-serif,-apple-system,'Segoe UI',Roboto,sans-serif;color:inherit;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.22);border-radius:999px;padding:6px 14px 6px 10px}" +
        ".g{width:12px;height:12px;color:var(--lime,#B7D94C)}a:hover,a:focus-visible{background:rgba(255,255,255,.27)}" },
    pc: { html: '<span class="at">' + G + "</span><span>" + T + "</span>",
      css: "a{font:600 12.5px/1 var(--f-cond,'Plex Cond','Plex Sans',sans-serif);letter-spacing:.09em;text-transform:uppercase;color:var(--ink,#1B1A1E);background:var(--surface,#fff);border:1.5px solid var(--orange,#EA580C);border-radius:999px;padding:4px 14px 4px 4px;box-shadow:var(--shadow,none)}" +
        ".at{width:24px;height:24px;border-radius:50%;background:var(--orange,#EA580C);color:#fff;display:grid;place-items:center}.g{width:10px;height:10px}a:hover,a:focus-visible{background:var(--halo,#FFEDDF)}" },
    dnl: { html: F + G + "<span>" + T + "</span>",
      css: "a{font:600 13.5px/1.2 Inter,system-ui,sans-serif;color:var(--slate,#17233F);background:#fff;border:1px solid var(--line-2,#B9AB89);border-radius:6px;padding:8px 14px 8px 11px}" +
        ".g{width:12px;height:12px;color:var(--gold,#B8924F)}a:hover,a:focus-visible{border-color:var(--gold,#B8924F)}" },
    philo: { html: '<i class="d" aria-hidden="true">◆</i><span>' + T + "</span>",
      css: "a{font:700 11px/1.2 Archivo,system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-soft,rgb(55,64,90));border:1px solid var(--rule,rgb(201,192,170));border-radius:2px;padding:7px 13px}" +
        ".d{font-style:normal;color:var(--saffron,rgb(200,129,31));font-size:10px}a:hover,a:focus-visible{border-color:var(--saffron,rgb(200,129,31));color:var(--ink,rgb(28,36,56))}" },
    _acle: { html: '<i class="f" aria-hidden="true">←</i><span>' + T + "</span>",
      css: "a{font:500 14px/1.2 var(--body,'Spectral',Georgia,serif);font-variant:small-caps;letter-spacing:.08em;color:var(--gilt-2,#E6CB8B);border:1px solid var(--gilt-dim,rgba(196,160,82,.34));border-radius:2px;padding:5px 13px}" +
        ".f{opacity:1;color:var(--gilt,#C4A052)}a:hover,a:focus-visible{border-color:var(--gilt,#C4A052);background:rgba(196,160,82,.09)}" },
    _aclo: { html: '<i class="f" aria-hidden="true">←</i><span>' + T + "</span>",
      css: "a{font:italic 400 15px/1.2 Spectral,Georgia,serif;color:var(--ember-soft,#e89a5c);border:1px solid rgba(213,100,42,.5);border-radius:999px;padding:5px 15px;background:rgba(213,100,42,.07)}" +
        "a:hover,a:focus-visible{background:rgba(213,100,42,.16);color:var(--ember-glow,#f0b877)}" },
    italien: { html: '<span class="tri" aria-hidden="true"><b></b><b></b><b></b></span><span>Tutte le materie</span>',
      css: "a{font:600 14px/1.2 'Segoe UI',-apple-system,Roboto,sans-serif;color:var(--verde-s,#0E5A30);background:var(--verde-c,#E4F0E5);border:1px solid rgba(27,122,67,.25);border-radius:8px;padding:6px 12px 6px 9px}" +
        ".tri{display:inline-flex;border-radius:2px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.1)}.tri b{width:5px;height:12px;background:#fff}.tri b:first-child{background:var(--verde,#1B7A43)}.tri b:last-child{background:var(--rosso,#C0182E)}" +
        "a:hover,a:focus-visible{border-color:var(--verde,#1B7A43)}" },
    redpen: { html: F + "<span>" + T + "</span>",
      css: "a{font:italic 400 15px/1.2 'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif;color:var(--accent-vif,#e3c37f);border:1px solid var(--accent,#c9a45c);border-radius:999px;padding:5px 15px}" +
        "a:hover,a:focus-visible{background:color-mix(in srgb,var(--accent,#c9a45c) 15%,transparent)}" },
    vocab: { html: G + "<span>" + T + "</span>", marge: "0 0 18px",
      css: "a{font:400 15px/1.1 var(--titre,'Lilita',system-ui,sans-serif);letter-spacing:.02em;color:var(--texte,#2B1F3D);background:var(--surface,#fff);border:var(--b,2.5px) solid var(--trait,#2B1F3D);border-radius:14px;padding:8px 14px 8px 11px;box-shadow:0 4px 0 var(--trait,#2B1F3D);transition:transform .1s,box-shadow .1s}" +
        ".g{width:13px;height:13px;color:var(--pri,#7B4FD6)}a:active{transform:translateY(3px);box-shadow:0 1px 0 var(--trait,#2B1F3D)}" },
    medecine: { html: G + "<span>" + T + "</span>",
      css: "a{font:800 12.5px/1.2 var(--titre,'Archivo P',system-ui,sans-serif);letter-spacing:.08em;text-transform:uppercase;color:var(--pri-d,#0A6A64);background:var(--surface,#fff);border:var(--b,1.5px) solid var(--ligne,#CFE5E0);border-radius:12px;padding:8px 13px 8px 10px;box-shadow:var(--ombre-f,none)}" +
        ".g{width:12px;height:12px;color:var(--pri,#0E8F87)}a:hover,a:focus-visible{border-color:var(--pri,#0E8F87)}" },
    maths: { html: '<i class="f" aria-hidden="true">←</i><span>' + T + "</span>",
      css: "a{font:600 14.5px/1.2 var(--sans,system-ui,sans-serif);color:var(--encre,#1B2A5E);background:var(--papier,#FBF8EF);border:1px solid var(--ligne2,#D2C9AF);border-radius:11px;padding:8px 14px;box-shadow:var(--ombre,none)}" +
        ".f{opacity:1;color:var(--rouge,#C2372B);font-weight:700}a:hover,a:focus-visible{background:var(--surligne,rgba(255,226,74,.55))}" },
    ses: { html: '<i class="f" aria-hidden="true">◂</i><span>' + T + "</span>",
      css: "a{font:800 12px/1.2 var(--titre,'Avenir Next Condensed','Roboto Condensed',sans-serif);letter-spacing:.1em;text-transform:uppercase;color:var(--ess-t,#F6F3EC);background:var(--ess-f,#14232B);padding:6px 11px}" +
        ".f{opacity:1;color:var(--corail,#E5533F)}a:hover,a:focus-visible{background:var(--canard,#0B5563)}" },
    hggsp: { html: '<i class="f" aria-hidden="true">◂</i><span>' + T + "</span>",
      css: "a{font:700 11px/1.2 var(--mono,ui-monospace,monospace);letter-spacing:.2em;text-transform:uppercase;color:var(--sur-rouge,#FFF8F0);background:var(--rouge,#B3241B);border:1px dashed rgba(255,248,240,.55);border-radius:2px;padding:6px 11px;transform:rotate(-1.2deg);box-shadow:0 2px 0 rgba(0,0,0,.25);transition:transform .2s}" +
        ".f{opacity:1}a:hover,a:focus-visible{transform:rotate(0)}" },
    hlp: { html: '<i class="m" aria-hidden="true">☜</i><span>toutes les matières</span>',
      css: "a{font:500 16px/1.2 var(--ui,'Exlibris Texte','EB Garamond',Georgia,serif);letter-spacing:.09em;color:var(--encre,#2b1c11);background:var(--surface,#f7efdd);border:1px solid var(--filet2,#b99e6c);border-radius:2px;padding:6px 14px 6px 11px}" +
        ".m{font-style:normal;color:var(--cuivre,#9c2a1b);font-size:18px;line-height:1}a:hover,a:focus-visible{border-color:var(--cuivre,#9c2a1b)}" },
    nsi: { html: '<b class="p" aria-hidden="true">$</b><span>cd ..</span><i class="c" aria-hidden="true"># toutes les matières</i>',
      css: "a{font:400 13.5px/1.2 var(--mono,ui-monospace,monospace);color:var(--encre,#1D2346);background:var(--bg2,#FFFEF8);border:1px solid var(--ligne2,#C7C2AC);border-radius:9px;padding:7px 12px;gap:8px}" +
        ".p{color:var(--vert,#17733F)}.c{font-style:normal;color:var(--encre3,#63677B)}a:hover,a:focus-visible{border-color:var(--accent,#1F3A9E)}" },
    "par-coeur": { html: G + "<span>" + T + "</span>",
      css: "a{font:700 13.5px/1.2 'PQ Texte',system-ui,sans-serif;color:var(--ap-encre,#1C1A2E);background:var(--ap-carte,#fff);border:1px solid var(--ap-ligne,#E2DEEA);border-radius:999px;padding:7px 14px 7px 11px;box-shadow:var(--ap-ombre,none)}" +
        ".g{width:12px;height:12px;color:var(--ap-acc,#C2255C)}a:hover,a:focus-visible{border-color:var(--ap-acc,#C2255C)}" },
    _defaut: { html: F + G + "<span>" + T + "</span>",
      css: "a{font:600 13px/1.25 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:inherit;border:1px solid color-mix(in srgb,currentColor 26%,transparent);background:color-mix(in srgb,currentColor 7%,transparent);border-radius:999px;padding:6px 13px 6px 10px}" +
        ".g{width:12px;height:12px}a:hover,a:focus-visible{background:color-mix(in srgb,currentColor 15%,transparent)}" }
  };
  STYLES["acl-ecrit"] = STYLES["acl-lughnasa"] = STYLES["acl-bricklane"] = STYLES._acle;
  STYLES["acl-oral"] = STYLES["acl-oral-1984"] = STYLES["acl-oral-butler"] = STYLES._aclo;
  var ST = STYLES[site] || STYLES._defaut;

  function fabriquer() {
    var h = document.createElement("span");
    h.className = "rt-retour";
    h.style.cssText = "display:block;margin:" + (s.getAttribute("data-marge") || ST.marge || "0 0 14px") + ";position:relative;z-index:3;text-align:left";
    var r = h.attachShadow({ mode: "open" });
    r.innerHTML = "<style>a{display:inline-flex;align-items:center;gap:7px;text-decoration:none;white-space:nowrap;cursor:pointer;" +
      "-webkit-tap-highlight-color:transparent;transition:background .2s,border-color .2s,color .2s,transform .2s}" +
      "a:focus-visible{outline:2px solid currentColor;outline-offset:3px}.g{display:block;flex:none}i,b{font-style:normal}.f{opacity:.75}" +
      ST.css + "</style><a href='" + base + "' title='Toutes les matières' aria-label='Revenir à Révisions Terminale : toutes les matières'>" + ST.html + "</a>";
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
