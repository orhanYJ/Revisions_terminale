/* Lien « Toutes les matières » vers la page d'accueil commune (Révisions Terminale).
   Chaque site le charge :
     <script src="../commun/retour.js?v=N" data-site="svt" data-dans="SÉLECTEUR" data-ou="debut|avant|apres|fin"
             data-dans2="SÉLECTEUR" data-ou2="…" defer></script>
   Le lien est rangé dans la navigation du site (menu latéral, tiroir, barre d'outils, barre du haut), pas en tête de
   l'accueil. SÉLECTEUR désigne un élément de la page ; « A >>> B » cherche B dans le Shadow DOM de A.
   data-dans2 / data-ou2 (facultatifs) : second emplacement, pris quand le premier est absent ou masqué
   (display:none, par exemple un menu latéral qui n'existe que sur ordinateur) ; le choix est revu au redimensionnement.
   Le lien vit dans son propre Shadow DOM (le style du site ne le dérange pas) mais il est habillé comme les éléments
   voisins : STYLES[site] (premier emplacement) et STYLES[site].deux (second) reprennent police, couleurs (variables
   CSS du site, donc thème et mode sombre suivis), coins et bordures. Police et couleur sont héritées de l'emplacement
   quand le style ne les fixe pas. Il est reposé s'il disparaît (sites qui redessinent leur menu).
   Source : outils/retour/retour.js, installé par outils/retour/installer.py. */
(function () {
  "use strict";
  var s = document.currentScript;
  if (!s || !s.getAttribute("data-dans")) return;
  var site = s.getAttribute("data-site") || (location.pathname.split("/").filter(Boolean).slice(-1)[0] || ""),
      base = new URL("../", s.src).href, vus = [];
  var PLACES = [{ dans: s.getAttribute("data-dans"), ou: s.getAttribute("data-ou") || "debut", hote: null }];
  if (s.getAttribute("data-dans2")) PLACES.push({ dans: s.getAttribute("data-dans2"), ou: s.getAttribute("data-ou2") || "debut", hote: null });

  /* petite grille de pastilles : « toutes les matières » */
  var G = '<svg class="g" viewBox="0 0 12 12" aria-hidden="true"><path fill="currentColor" d="M1 1h2.4v2.4H1zM4.8 1h2.4v2.4H4.8zM8.6 1H11v2.4H8.6zM1 4.8h2.4v2.4H1zM4.8 4.8h2.4v2.4H4.8zM8.6 4.8H11v2.4H8.6zM1 8.6h2.4V11H1zM4.8 8.6h2.4V11H4.8zM8.6 8.6H11V11H8.6z"/></svg>';
  var T = "Toutes les matières", L = "<span class='l'>" + T + "</span>";
  /* lien en ligne de menu (pleine largeur) ; lien en bouton d'une barre (dans une rangée flex) */
  var LIGNE = "display:block;margin:0", BOUTON = "display:block;margin:0;flex:none";

  /* html : contenu du lien ; css : son habillage ; hote : style de l'élément posé dans la page */
  var STYLES = {
    /* menu latéral (tiroir sur téléphone), comme un thème du menu */
    svt: { html: G + L, hote: "display:block;margin:0 0 6px",
      css: "a{display:flex;gap:9px;padding:9px 11px;border-radius:14px;font-size:14px;font-weight:600;color:var(--ink,#17281E)}" +
        ".g{width:12px;height:12px;color:var(--leaf,#2F7D52)}a:hover,a:focus-visible{background:var(--panel,#fff)}" },
    /* ordinateur : barre latérale graphite, sous le logo ; sans elle : pied de page */
    pc: { html: '<i class="at">' + G + "</i>" + L, hote: "display:block;margin:10px 0 0",
      css: "a{display:flex;gap:10px;padding:6px 9px;border-radius:999px;font-size:.84rem;line-height:1.25;color:#D8D4DE}" +
        ".at{width:13px;height:13px;flex:none;display:grid;place-items:center;color:var(--orange,#EA580C)}.g{width:12px;height:12px}" +
        "a:hover,a:focus-visible{background:var(--graphite-2,#2A2730);color:#fff}",
      /* sans la barre latérale (téléphone, tablette) : en pied de page */
      deux: { html: G + L, hote: "display:block;margin:0 0 14px",
        css: "a{font-size:.9rem;font-weight:700;padding:7px 14px 7px 11px;border:1.5px solid var(--orange,#EA580C);border-radius:999px;background:var(--surface,#fff);color:var(--orange-deep,#C2410C)}" +
          ".g{width:12px;height:12px;color:var(--orange,#EA580C)}a:hover,a:focus-visible{background:var(--halo,#FFEDDF)}" } },
    /* menu latéral sombre (tiroir sur téléphone), au-dessus de « Accueil » */
    philo: { html: '<i class="n" aria-hidden="true">‹</i>' + L, hote: LIGNE + " 0 0 2px",
      css: "a{display:flex;gap:10px;padding:6px 12px;border-radius:5px;font-size:13.5px;color:rgba(var(--ivory-rgb,242,236,222),.82)}" +
        ".n{font-family:'JetBrains Mono',monospace;font-size:12px;width:20px;flex:none;color:var(--saffron,rgb(200,129,31))}" +
        "a:hover,a:focus-visible{background:rgba(var(--ivory-rgb,242,236,222),.07);color:var(--ivory,#F2ECDE)}" },
    /* menu latéral bleu de Prusse (tiroir sur téléphone), sous le titre, comme les outils */
    dnl: { html: G + L, hote: "display:block;margin:12px 2px 0",
      css: "a{display:flex;gap:8px;padding:8px 10px;border-radius:6px;border:1px solid rgba(184,146,79,.35);background:rgba(242,236,222,.06);font-size:12.5px;font-weight:600;color:var(--paper,#F2ECDE)}" +
        ".g{width:12px;height:12px;color:var(--gold,#B8924F)}a:hover,a:focus-visible{background:rgba(184,146,79,.16);border-color:var(--gold,#B8924F)}" },
    /* menu latéral (tiroir sur téléphone), au-dessus de « Accueil » */
    maths: { html: '<i class="ic">' + G + "</i>" + L, hote: LIGNE,
      css: "a{display:flex;gap:10px;min-height:44px;padding:6px 10px;border-radius:10px;font-size:.94rem;line-height:1.25;color:var(--encre,#1B2A5E)}" +
        ".ic{width:20px;height:20px;display:grid;place-items:center;flex:none;color:var(--rouge,#C2372B)}.g{width:13px;height:13px}" +
        "a:hover,a:focus-visible{background:var(--bleu-p,#E8EDFA)}" },
    ses: { html: '<i class="ic">' + G + "</i>" + L, hote: LIGNE,
      css: "a{display:flex;gap:10px;min-height:44px;padding:6px 10px;border-radius:10px;font-size:15px;line-height:1.25;color:var(--encre,#14232B)}" +
        ".ic{width:30px;height:30px;border-radius:8px;display:grid;place-items:center;flex:none;background:var(--carte2,#EFE9DC);color:var(--corail,#E5533F)}.g{width:12px;height:12px}" +
        "a:hover,a:focus-visible{background:var(--carte2,#EFE9DC)}" },
    hggsp: { html: '<i class="ic">' + G + "</i>" + L, hote: LIGNE + " 0 0 4px",
      css: "a{display:flex;gap:10px;min-height:44px;padding:6px 18px 6px 15px;border-left:3px solid transparent;font:500 15px/1.25 var(--sans,system-ui,sans-serif);color:var(--encre,#1E1B18)}" +
        ".ic{width:20px;height:20px;display:grid;place-items:center;flex:none;color:var(--rouge,#B3241B)}.g{width:13px;height:13px}" +
        "a:hover,a:focus-visible{background:var(--papier2,#EFE5D3);border-left-color:var(--rouge,#B3241B)}" },
    hlp: { html: '<i class="m" aria-hidden="true">☜</i>' + L, hote: LIGNE + " 0 0 2px",
      css: "a{display:flex;gap:11px;min-height:44px;padding:7px 10px;border-radius:10px;font-size:1.02rem;line-height:1.25;color:var(--encre,#2b1c11)}" +
        ".m{width:20px;text-align:center;flex:none;color:var(--cuivre,#9c2a1b);font-size:19px;line-height:1}" +
        "a:hover,a:focus-visible{background:var(--surface2,#efe4cc)}" },
    /* l'explorateur de fichiers : le dossier parent */
    nsi: { html: '<svg class="d" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M3 6.5A1.5 1.5 0 0 1 4.5 5h4l2 2.2h9A1.5 1.5 0 0 1 21 8.7v9.8a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M12 17v-5.5M9.5 14l2.5-2.5 2.5 2.5"/></svg>' +
        "<span>../</span><i class='c'># toutes les matières</i>", hote: LIGNE,
      css: "a{display:flex;gap:8px;min-height:44px;padding:0 10px;border-radius:8px;color:var(--encre,#1D2346)}" +
        ".d{width:18px;height:18px;flex:none;color:var(--ambre,#B26B00)}.c{color:var(--encre3,#63677B);overflow:hidden;text-overflow:ellipsis}" +
        "a:hover,a:focus-visible{background:var(--bg3,#F1EEE2)}" },
    /* l'index des chapitres (replié sous « Indice dei capitoli » sur téléphone) */
    italien: { html: '<span class="tri" aria-hidden="true"><b></b><b></b><b></b></span><span class="l">Tutte le materie</span>', hote: "display:block;margin:4px 0 0",
      css: "a{display:flex;gap:8px;padding:6px 8px;border-radius:6px;font-size:.88rem;font-weight:600;color:var(--verde-s,#0E5A30);background:var(--verde-c,#E4F0E5);border:1px solid rgba(27,122,67,.22)}" +
        ".tri{display:inline-flex;border-radius:2px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.1)}.tri b{width:5px;height:12px;background:#fff}.tri b:first-child{background:var(--verde,#1B7A43)}.tri b:last-child{background:var(--rosso,#C0182E)}" +
        "a:hover,a:focus-visible{border-color:var(--verde,#1B7A43)}" },
    /* la barre d'outils, à côté de la bascule nuit / jour */
    redpen: { html: G, hote: BOUTON + ";margin-left:auto",
      css: "a{width:38px;height:38px;justify-content:center;border-radius:50%;border:1px solid var(--accent,#c9a45c);background:var(--input-bg,transparent);color:var(--accent-vif,#e3c37f)}" +
        ".g{width:13px;height:13px}a:hover,a:focus-visible{box-shadow:0 0 14px var(--accent-soft,rgba(201,164,92,.35))}" +
        "@media (max-width:359px){a{width:32px;height:32px}}" },
    /* onglet Profil, sous la carte du niveau (la barre du haut est trop étroite sur téléphone) */
    vocab: { html: '<i class="ic">' + G + "</i>" + L + '<i class="ch" aria-hidden="true">›</i>', hote: "display:block;margin:14px 0 0",
      css: "a{display:flex;gap:12px;padding:12px 16px 12px 12px;background:var(--surface,#fff);border:var(--b,2.5px) solid var(--ligne,#EADBC3);border-radius:var(--r,18px);box-shadow:0 4px 0 var(--ligne,#EADBC3);" +
        "font:400 1.08rem/1.2 var(--titre,'Lilita',system-ui,sans-serif);letter-spacing:.01em;color:var(--texte,#2B1F3D)}" +
        ".ic{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;flex:none;background:var(--pri,#7B4FD6);color:#fff}.g{width:14px;height:14px}" +
        ".ch{margin-left:auto;font-size:1.5rem;line-height:1;color:var(--texte2,#6B5F7A)}a:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ligne,#EADBC3)}a:hover,a:focus-visible{border-color:var(--pri,#7B4FD6)}" },
    "par-coeur": { html: G, hote: BOUTON,
      css: "a{width:34px;height:34px;justify-content:center;border-radius:99px;border:1px solid var(--ligne,#E2DEEA);background:var(--fond,#fff);color:var(--encre,#1C1A2E)}" +
        ".g{width:13px;height:13px}a:hover,a:focus-visible{border-color:var(--acc,#C2255C);color:var(--acc,#C2255C)}" },
    _defaut: { html: G + L, hote: "display:block;margin:0 0 14px",
      css: "a{font-size:13px;font-weight:600;border:1px solid color-mix(in srgb,currentColor 26%,transparent);background:color-mix(in srgb,currentColor 7%,transparent);border-radius:999px;padding:6px 13px 6px 10px}" +
        ".g{width:12px;height:12px}a:hover,a:focus-visible{background:color-mix(in srgb,currentColor 15%,transparent)}" }
  };
  /* ACL écrit : barre d'onglets, avec « Par cœur » et « Rechercher » (icône seule sous 700 px) */
  STYLES._acle = { html: G + L, hote: BOUTON + ";align-self:center",
    css: "a{gap:6px;padding:6px 5px;border:1px solid transparent;border-radius:2px;font-size:.78rem;line-height:1;color:rgba(251,249,243,.6)}" +
      ".g{width:1rem;height:1rem}.l{display:none}@media(min-width:700px){a{font-size:.84rem;padding:6px 10px}.g{width:.8rem;height:.8rem}.l{display:inline}}" +
      "a:hover,a:focus-visible{color:var(--gilt-2,#E6CB8B);border-color:var(--cloth-line,rgba(196,160,82,.25))}" };
  /* ACL oral : menu latéral sombre (tiroir sur téléphone), sous le titre */
  STYLES._aclo = { html: '<i class="n">' + G + "</i>" + L, hote: "display:block;margin:-6px 0 2px",
    css: "a{display:flex;gap:11px;padding:8px 26px;border-left:2px solid transparent;font-size:14.5px;color:var(--ash-dim,#9B9189)}" +
      ".n{min-width:16px;display:grid;place-items:center;color:var(--ember,#D5642A)}.g{width:11px;height:11px}" +
      "a:hover,a:focus-visible{color:var(--ash,#E8E0D6);background:var(--char-3,#211C18);border-left-color:var(--ember,#D5642A)}" };
  STYLES["acl-ecrit"] = STYLES["acl-lughnasa"] = STYLES["acl-bricklane"] = STYLES._acle;
  STYLES["acl-oral"] = STYLES["acl-oral-1984"] = STYLES["acl-oral-butler"] = STYLES._aclo;
  STYLES.medecine = { html: STYLES.vocab.html, hote: STYLES.vocab.hote,
    css: "a{display:flex;gap:12px;padding:12px 16px 12px 12px;background:var(--surface,#fff);border:1px solid var(--ligne,#DCE4EA);border-radius:var(--r,14px);box-shadow:var(--ombre,none);" +
      "font:800 .84rem/1.2 var(--titre,system-ui,sans-serif);letter-spacing:.06em;text-transform:uppercase;color:var(--texte,#0B2A3C)}" +
      ".ic{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;flex:none;background:var(--pri,#0067B1);color:#fff}.g{width:14px;height:14px}" +
      ".ch{margin-left:auto;font-size:1.5rem;line-height:1;font-weight:400;color:var(--texte2,#566E7D)}a:hover,a:focus-visible{border-color:var(--pri,#0067B1)}" };
  var ST = STYLES[site] || STYLES._defaut;

  function fabriquer(st) {
    var h = document.createElement("span");
    h.className = "rt-retour";
    h.style.cssText = (s.getAttribute("data-marge") ? "display:block;margin:" + s.getAttribute("data-marge") : (st.hote || STYLES._defaut.hote)) + ";position:relative";
    var r = h.attachShadow({ mode: "open" });
    r.innerHTML = "<style>a{display:inline-flex;align-items:center;gap:7px;box-sizing:border-box;text-decoration:none;white-space:nowrap;cursor:pointer;color:inherit;" +
      "-webkit-tap-highlight-color:transparent;transition:background .2s,border-color .2s,color .2s,box-shadow .2s,transform .2s}" +
      "a:focus-visible{outline:2px solid currentColor;outline-offset:2px}.g{display:block;flex:none}i,b{font-style:normal}.l{overflow:hidden;text-overflow:ellipsis}" +
      st.css + "</style><a href='" + base + "' title='" + T + "' aria-label='Revenir à Révisions Terminale : toutes les matières'>" + st.html + "</a>";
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
  function trouver(dans) {
    var parts = dans.split(">>>"), racine = document, e = null;
    for (var i = 0; i < parts.length; i++) {
      try { e = racine.querySelector(parts[i].trim()); } catch (err) { return null; }
      if (!e) return null;
      if (i < parts.length - 1) { racine = e.shadowRoot; if (!racine) return null; suivre(racine); }
    }
    return e;
  }
  function enPlace(p, e) {
    var h = p.hote;
    if (!h || !h.isConnected) return false;
    if (p.ou === "debut") return h.parentNode === e && e.firstElementChild === h;
    if (p.ou === "fin") return h.parentNode === e;
    if (p.ou === "avant") return h.nextElementSibling === e;
    return h.previousElementSibling === e;
  }
  /* emplacement retenu : le premier présent et affiché (un élément masqué par display:none n'a pas de boîte) ;
     à défaut, le premier présent (le lien y attend que le menu s'ouvre) */
  function choisir() {
    var present = null;
    for (var i = 0; i < PLACES.length; i++) {
      var e = trouver(PLACES[i].dans);
      if (!e) continue;
      if (e.getClientRects().length) return { p: PLACES[i], e: e, k: i };
      if (!present) present = { p: PLACES[i], e: e, k: i };
    }
    return present;
  }
  function poser() {
    var c = choisir();
    PLACES.forEach(function (p) { if (p.hote && p.hote.parentNode && (!c || p !== c.p)) p.hote.parentNode.removeChild(p.hote); });
    if (!c || enPlace(c.p, c.e)) return;
    var p = c.p, e = c.e;
    p.hote = p.hote || fabriquer(c.k && ST.deux ? ST.deux : ST);
    if (p.ou === "debut") e.insertBefore(p.hote, e.firstChild);
    else if (p.ou === "fin") e.appendChild(p.hote);
    else if (p.ou === "avant") e.parentNode.insertBefore(p.hote, e);
    else e.parentNode.insertBefore(p.hote, e.nextSibling);
  }
  function demarrer() {
    poser(); suivre(document.body); setInterval(poser, 1500);
    var t = null;
    window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(poser, 150); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", demarrer);
  else demarrer();
})();
