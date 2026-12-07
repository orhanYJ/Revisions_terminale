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
   À côté, le lien « Profil » ouvre un panneau : la carte Compte (connexion Google, commun/compte/compte.js) et
   l'installation du site en application (bouton de Chrome quand il le permet, sinon le geste du téléphone).
   Les applis qui ont déjà un onglet Profil (Wordsmith, Pouls : STYLES[site].install) reçoivent seulement la carte
   d'installation, sous le lien ; l'appli « Par cœur » l'affiche elle-même par window.RTInstall.carte(élément).
   Le lien « Ressources » (sites qui ont un fichier commun/ressources/<site>.json, table RES posée par l'installateur)
   ouvre le même panneau, élargi : liens externes vérifiés, par groupes, filtrables (outils/ressources/CAHIER.md).
   L'événement beforeinstallprompt est capté tôt par un petit script du bloc retour (window.__installer).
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
  var P = '<svg class="g" viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="3.5" r="2.5" fill="currentColor"/><path fill="currentColor" d="M1.2 11.4C1.5 8.6 3.5 6.9 6 6.9s4.5 1.7 4.8 4.5z"/></svg>';
  var LP = "<span class='l'>Profil</span>";
  var R = '<svg class="g" viewBox="0 0 12 12" aria-hidden="true"><path fill="currentColor" d="M1 2.2C2.6 1.6 4.3 1.7 5.5 2.6v8.2C4.3 10 2.6 9.9 1 10.5zM11 2.2C9.4 1.6 7.7 1.7 6.5 2.6v8.2c1.2-.8 2.9-.9 4.5-.3z"/></svg>';
  var LR = "<span class='l'>Ressources</span>";
  /* versions des fichiers de ressources (empreintes), posées par outils/retour/installer.py */
  var RES = {"acl-bricklane": "6dc5c5f6", "acl-ecrit": "cffa6f39", "acl-lughnasa": "61ba77f3", "acl-oral": "2417fa19", "acl-oral-1984": "e7f1495f", "acl-oral-butler": "9e9b4c3c", "dnl": "2418b1a5", "italien": "2b4aaf79", "medecine": "41e98ddd", "pc": "d7f93d18", "philo": "3a59687d", "redpen": "2b335fab", "svt": "b3f78a82", "vocab": "c3f2426b"};
  /* lien en ligne de menu (pleine largeur) ; lien en bouton d'une barre (dans une rangée flex) */
  var LIGNE = "display:block;margin:0", BOUTON = "display:block;margin:0;flex:none";

  /* html : contenu du lien ; css : son habillage ; hote : style de l'élément posé dans la page */
  var STYLES = {
    /* menu latéral (tiroir sur téléphone), comme un thème du menu */
    svt: { html: G + L, hote: "display:block;margin:0 0 6px", acc: "var(--leaf,#2F7D52)",
      css: "a{display:flex;gap:9px;padding:9px 11px;border-radius:14px;font-size:14px;font-weight:600;color:var(--ink,#17281E)}" +
        ".g{width:12px;height:12px;color:var(--leaf,#2F7D52)}a:hover,a:focus-visible{background:var(--panel,#fff)}" },
    /* ordinateur : barre latérale graphite, sous le logo ; sans elle : pied de page */
    pc: { html: '<i class="at">' + G + "</i>" + L, hote: "display:block;margin:10px 0 0", acc: "var(--orange-deep,#C2410C)",
      css: "a{display:flex;gap:10px;padding:6px 9px;border-radius:999px;font-size:.84rem;line-height:1.25;color:#D8D4DE}" +
        ".at{width:13px;height:13px;flex:none;display:grid;place-items:center;color:var(--orange,#EA580C)}.g{width:12px;height:12px}" +
        "a:hover,a:focus-visible{background:var(--graphite-2,#2A2730);color:#fff}",
      /* sans la barre latérale (téléphone, tablette) : en pied de page */
      deux: { html: G + L, hote: "display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px",
        css: "a{font-size:.9rem;font-weight:700;padding:7px 14px 7px 11px;border:1.5px solid var(--orange,#EA580C);border-radius:999px;background:var(--surface,#fff);color:var(--orange-deep,#C2410C)}" +
          ".g{width:12px;height:12px;color:var(--orange,#EA580C)}a:hover,a:focus-visible{background:var(--halo,#FFEDDF)}" } },
    /* menu latéral sombre (tiroir sur téléphone), au-dessus de « Accueil » */
    philo: { html: '<i class="n" aria-hidden="true">‹</i>' + L, hote: LIGNE + " 0 0 2px", acc: "var(--saffron,#C8811F)",
      p: '<i class="n">' + P + "</i>" + LP,
      css: "a{display:flex;gap:10px;padding:6px 12px;border-radius:5px;font-size:13.5px;color:rgba(var(--ivory-rgb,242,236,222),.82)}" +
        ".n{font-family:'JetBrains Mono',monospace;font-size:12px;width:20px;flex:none;color:var(--saffron,rgb(200,129,31))}.n .g{width:11px;height:11px}" +
        "a:hover,a:focus-visible{background:rgba(var(--ivory-rgb,242,236,222),.07);color:var(--ivory,#F2ECDE)}" },
    /* menu latéral bleu de Prusse (tiroir sur téléphone), sous le titre, comme les outils */
    dnl: { html: G + L, hote: "display:block;margin:12px 2px 0", acc: "var(--mo-ink,#17233F)",
      css: "a{display:flex;gap:8px;padding:8px 10px;border-radius:6px;border:1px solid rgba(184,146,79,.35);background:rgba(242,236,222,.06);font-size:12.5px;font-weight:600;color:var(--paper,#F2ECDE)}" +
        ".g{width:12px;height:12px;color:var(--gold,#B8924F)}a+a{margin-top:6px}a:hover,a:focus-visible{background:rgba(184,146,79,.16);border-color:var(--gold,#B8924F)}" },
    /* menu latéral (tiroir sur téléphone), au-dessus de « Accueil » */
    maths: { html: '<i class="ic">' + G + "</i>" + L, hote: LIGNE, acc: "var(--encre,#1B2A5E)",
      css: "a{display:flex;gap:10px;min-height:44px;padding:6px 10px;border-radius:10px;font-size:.94rem;line-height:1.25;color:var(--encre,#1B2A5E)}" +
        ".ic{width:20px;height:20px;display:grid;place-items:center;flex:none;color:var(--rouge,#C2372B)}.g{width:13px;height:13px}" +
        "a:hover,a:focus-visible{background:var(--bleu-p,#E8EDFA)}" },
    ses: { html: '<i class="ic">' + G + "</i>" + L, hote: LIGNE, acc: "var(--corail,#E5533F)",
      css: "a{display:flex;gap:10px;min-height:44px;padding:6px 10px;border-radius:10px;font-size:15px;line-height:1.25;color:var(--encre,#14232B)}" +
        ".ic{width:30px;height:30px;border-radius:8px;display:grid;place-items:center;flex:none;background:var(--carte2,#EFE9DC);color:var(--corail,#E5533F)}.g{width:12px;height:12px}" +
        "a:hover,a:focus-visible{background:var(--carte2,#EFE9DC)}" },
    hggsp: { html: '<i class="ic">' + G + "</i>" + L, hote: LIGNE + " 0 0 4px", acc: "var(--rouge,#B3241B)",
      css: "a{display:flex;gap:10px;min-height:44px;padding:6px 18px 6px 15px;border-left:3px solid transparent;font:500 15px/1.25 var(--sans,system-ui,sans-serif);color:var(--encre,#1E1B18)}" +
        ".ic{width:20px;height:20px;display:grid;place-items:center;flex:none;color:var(--rouge,#B3241B)}.g{width:13px;height:13px}" +
        "a:hover,a:focus-visible{background:var(--papier2,#EFE5D3);border-left-color:var(--rouge,#B3241B)}" },
    hlp: { html: '<i class="m" aria-hidden="true">☜</i>' + L, hote: LIGNE + " 0 0 2px", acc: "var(--cuivre,#9c2a1b)",
      p: '<i class="m">' + P + "</i>" + LP,
      css: "a{display:flex;gap:11px;min-height:44px;padding:7px 10px;border-radius:10px;font-size:1.02rem;line-height:1.25;color:var(--encre,#2b1c11)}" +
        ".m{width:20px;text-align:center;flex:none;color:var(--cuivre,#9c2a1b);font-size:19px;line-height:1}.m .g{width:13px;height:13px;margin:auto}" +
        "a:hover,a:focus-visible{background:var(--surface2,#efe4cc)}" },
    /* l'explorateur de fichiers : le dossier parent */
    nsi: { html: '<svg class="d" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M3 6.5A1.5 1.5 0 0 1 4.5 5h4l2 2.2h9A1.5 1.5 0 0 1 21 8.7v9.8a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M12 17v-5.5M9.5 14l2.5-2.5 2.5 2.5"/></svg>' +
        "<span>../</span><i class='c'># toutes les matières</i>", hote: LIGNE, acc: "var(--ambre,#B26B00)",
      p: '<svg class="d" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8.5" r="3.6" fill="none" stroke="currentColor" stroke-width="1.8"/><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" d="M5 20c.6-3.8 3.4-6 7-6s6.4 2.2 7 6"/></svg>' +
        "<span>whoami</span><i class='c'># profil</i>",
      css: "a{display:flex;gap:8px;min-height:44px;padding:0 10px;border-radius:8px;color:var(--encre,#1D2346)}" +
        ".d{width:18px;height:18px;flex:none;color:var(--ambre,#B26B00)}.c{color:var(--encre3,#63677B);overflow:hidden;text-overflow:ellipsis}" +
        "a:hover,a:focus-visible{background:var(--bg3,#F1EEE2)}" },
    /* l'index des chapitres (replié sous « Indice dei capitoli » sur téléphone) */
    italien: { html: '<span class="tri" aria-hidden="true"><b></b><b></b><b></b></span><span class="l">Tutte le materie</span>', hote: "display:block;margin:4px 0 0", acc: "var(--verde,#1B7A43)",
      p: P + '<span class="l">Il mio profilo</span>', r: R + '<span class="l">Risorse</span>',
      css: "a{display:flex;gap:8px;padding:6px 8px;border-radius:6px;font-size:.88rem;font-weight:600;color:var(--verde-s,#0E5A30);background:var(--verde-c,#E4F0E5);border:1px solid rgba(27,122,67,.22)}" +
        ".tri{display:inline-flex;border-radius:2px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.1)}.tri b{width:5px;height:12px;background:#fff}.tri b:first-child{background:var(--verde,#1B7A43)}.tri b:last-child{background:var(--rosso,#C0182E)}" +
        ".g{width:12px;height:12px}a+a{margin-top:4px}a:hover,a:focus-visible{border-color:var(--verde,#1B7A43)}" },
    /* la barre d'outils, à côté de la bascule nuit / jour */
    redpen: { html: G, hote: "display:flex;gap:8px;margin:0 0 0 auto;flex:none", acc: "var(--accent,#c9a45c)", p: P,
      css: "a{width:38px;height:38px;justify-content:center;border-radius:50%;border:1px solid var(--accent,#c9a45c);background:var(--input-bg,transparent);color:var(--accent-vif,#e3c37f)}" +
        ".g{width:13px;height:13px}a:hover,a:focus-visible{box-shadow:0 0 14px var(--accent-soft,rgba(201,164,92,.35))}" +
        "@media (max-width:359px){a{width:32px;height:32px}}" },
    /* onglet Profil, sous la carte du niveau (la barre du haut est trop étroite sur téléphone) */
    vocab: { html: '<i class="ic">' + G + "</i>" + L + '<i class="ch" aria-hidden="true">›</i>', hote: "display:block;margin:14px 0 0", install: true,
      css: "a{display:flex;gap:12px;padding:12px 16px 12px 12px;background:var(--surface,#fff);border:var(--b,2.5px) solid var(--ligne,#EADBC3);border-radius:var(--r,18px);box-shadow:0 4px 0 var(--ligne,#EADBC3);" +
        "font:400 1.08rem/1.2 var(--titre,'Lilita',system-ui,sans-serif);letter-spacing:.01em;color:var(--texte,#2B1F3D)}" +
        ".ic{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;flex:none;background:var(--pri,#7B4FD6);color:#fff}.g{width:14px;height:14px}" +
        ".ch{margin-left:auto;font-size:1.5rem;line-height:1;color:var(--texte2,#6B5F7A)}a:active{transform:translateY(3px);box-shadow:0 1px 0 var(--ligne,#EADBC3)}a:hover,a:focus-visible{border-color:var(--pri,#7B4FD6)}" +
        ".in{margin-top:14px;color:var(--texte,#2B1F3D)}.in-btn{width:100%;justify-content:center}" +
        ".in p{color:var(--texte2,#6B5F7A)}" +
        ".in-btn{font:400 1.02rem/1 var(--titre,'Lilita',system-ui,sans-serif);letter-spacing:.02em;background:var(--pri,#7B4FD6);color:#fff;border:var(--b,2.5px) solid var(--trait,#2B1F3D);border-radius:14px;padding:11px 16px;box-shadow:0 4px 0 var(--trait,#2B1F3D)}" +
        ".in-btn:active{transform:translateY(3px);box-shadow:0 1px 0 var(--trait,#2B1F3D)}" },
    "par-coeur": { html: G, hote: BOUTON, sansProfil: true,
      css: "a{width:34px;height:34px;justify-content:center;border-radius:99px;border:1px solid var(--ligne,#E2DEEA);background:var(--fond,#fff);color:var(--encre,#1C1A2E)}" +
        ".g{width:13px;height:13px}a:hover,a:focus-visible{border-color:var(--acc,#C2255C);color:var(--acc,#C2255C)}" },
    _defaut: { html: G + L, hote: "display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px",
      css: "a{font-size:13px;font-weight:600;border:1px solid color-mix(in srgb,currentColor 26%,transparent);background:color-mix(in srgb,currentColor 7%,transparent);border-radius:999px;padding:6px 13px 6px 10px}" +
        ".g{width:12px;height:12px}a:hover,a:focus-visible{background:color-mix(in srgb,currentColor 15%,transparent)}" }
  };
  /* ACL écrit : barre d'onglets, avec « Par cœur » et « Rechercher » (icône seule sous 700 px) */
  STYLES._acle = { html: G + L, hote: "display:flex;gap:2px;margin:0;flex:none;align-self:center", acc: "var(--gilt,#B08A3E)",
    css: "a{gap:6px;padding:6px 5px;border:1px solid transparent;border-radius:2px;font-size:.78rem;line-height:1;color:rgba(251,249,243,.6)}" +
      ".g{width:1rem;height:1rem}.l{display:none}@media(min-width:700px){a{font-size:.84rem;padding:6px 10px}.g{width:.8rem;height:.8rem}.l{display:inline}}" +
      "a:hover,a:focus-visible{color:var(--gilt-2,#E6CB8B);border-color:var(--cloth-line,rgba(196,160,82,.25))}" };
  /* ACL oral : menu latéral sombre (tiroir sur téléphone), sous le titre */
  STYLES._aclo = { html: '<i class="n">' + G + "</i>" + L, hote: "display:block;margin:-6px 0 2px", acc: "var(--ember,#D5642A)",
    css: "a{display:flex;gap:11px;padding:8px 26px;border-left:2px solid transparent;font-size:14.5px;color:var(--ash-dim,#9B9189)}" +
      ".n{min-width:16px;display:grid;place-items:center;color:var(--ember,#D5642A)}.g{width:11px;height:11px}" +
      "a:hover,a:focus-visible{color:var(--ash,#E8E0D6);background:var(--char-3,#211C18);border-left-color:var(--ember,#D5642A)}" };
  STYLES["acl-ecrit"] = STYLES["acl-lughnasa"] = STYLES["acl-bricklane"] = STYLES._acle;
  STYLES["acl-oral"] = STYLES["acl-oral-1984"] = STYLES["acl-oral-butler"] = STYLES._aclo;
  STYLES.medecine = { html: STYLES.vocab.html, hote: STYLES.vocab.hote, install: true,
    css: "a{display:flex;gap:12px;padding:12px 16px 12px 12px;background:var(--surface,#fff);border:1px solid var(--ligne,#DCE4EA);border-radius:var(--r,14px);box-shadow:var(--ombre,none);" +
      "font:800 .84rem/1.2 var(--titre,system-ui,sans-serif);letter-spacing:.06em;text-transform:uppercase;color:var(--texte,#0B2A3C)}" +
      ".ic{width:34px;height:34px;border-radius:10px;display:grid;place-items:center;flex:none;background:var(--pri,#0067B1);color:#fff}.g{width:14px;height:14px}" +
      ".ch{margin-left:auto;font-size:1.5rem;line-height:1;font-weight:400;color:var(--texte2,#566E7D)}a:hover,a:focus-visible{border-color:var(--pri,#0067B1)}" +
      ".in{margin-top:14px;color:var(--texte,#0B2A3C)}.in-btn{width:100%;justify-content:center}" +
      ".in p{color:var(--texte2,#566E7D)}" +
      ".in-btn{font:800 .84rem/1 var(--titre,system-ui,sans-serif);letter-spacing:.06em;text-transform:uppercase;background:var(--pri,#0067B1);color:#fff;border:0;border-radius:10px;padding:12px 16px}" };
  /* Wordsmith, Pouls : le lien Ressources sous « Toutes les matières », en carte comme lui */
  STYLES.vocab.css += "a+a{margin-top:10px}";
  STYLES.medecine.css += "a+a{margin-top:10px}";
  var ST = STYLES[site] || STYLES._defaut;

  function fabriquer(st) {
    var h = document.createElement("span");
    h.className = "rt-retour";
    h.style.cssText = (s.getAttribute("data-marge") ? "display:block;margin:" + s.getAttribute("data-marge") : (st.hote || STYLES._defaut.hote)) + ";position:relative";
    var r = h.attachShadow({ mode: "open" });
    var profil = !st.install && !ST.sansProfil, res = !!RES[site];
    var lienR = st.r || (st.p ? st.p.split(P).join(R).split(LP).join(LR) : st.html.split(G).join(R).split(L).join(LR));
    r.innerHTML = "<style>a{display:inline-flex;align-items:center;gap:7px;box-sizing:border-box;text-decoration:none;white-space:nowrap;cursor:pointer;color:inherit;" +
      "-webkit-tap-highlight-color:transparent;transition:background .2s,border-color .2s,color .2s,box-shadow .2s,transform .2s}" +
      "a:focus-visible{outline:2px solid currentColor;outline-offset:2px}.g{display:block;flex:none}i,b{font-style:normal}.l{overflow:hidden;text-overflow:ellipsis}" +
      (st.install ? INST.css : "") + st.css + "</style><a href='" + base + "' title='" + T + "' aria-label='Revenir à Révisions Terminale : toutes les matières'>" + st.html + "</a>" +
      (profil ? "<a href='#profil' class='pf' role='button' aria-haspopup='dialog' title='Profil : compte et installation' aria-label='Profil : compte et installation de l&#39;appli'>" +
        (st.p || st.html.split(G).join(P).split(L).join(LP)) + "</a>" : "") +
      (res ? "<a href='#ressources' class='rs' role='button' aria-haspopup='dialog' title='Ressources : programme, sujets, vidéos, sources' aria-label='Ressources : programme, sujets, vidéos, sources'>" + lienR + "</a>" : "") +
      (st.install ? "<div class='in'></div>" : "");
    if (profil) r.querySelector(".pf").addEventListener("click", function (e) { e.preventDefault(); FEUILLE.ouvrir(this); });
    if (res) r.querySelector(".rs").addEventListener("click", function (e) { e.preventDefault(); FEUILLE.ouvrir(this, "rs"); });
    if (st.install) INST.carte(r.querySelector(".in"));
    return h;
  }

  /* ---------- installation du site en application ---------- */
  var INST = (function () {
    var ev = window.__installer || null, faite = false, cartes = [];
    function signaler() { cartes = cartes.filter(function (c) { return c.el.isConnected; }); cartes.forEach(function (c) { rendre(c.el, c.o); }); }
    window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); ev = e; signaler(); });
    window.addEventListener("installer-pret", function () { ev = window.__installer || ev; signaler(); });
    window.addEventListener("appinstalled", function () { ev = null; faite = true; signaler(); });
    function dedans() {
      try { return matchMedia("(display-mode: standalone)").matches || matchMedia("(display-mode: fullscreen)").matches || navigator.standalone === true; } catch (e) { return false; }
    }
    function os() {
      var u = navigator.userAgent || "";
      if (/iPhone|iPad|iPod/.test(u) || (/Macintosh/.test(u) && navigator.maxTouchPoints > 1)) return "ios";
      return /Android/.test(u) ? "android" : "ordi";
    }
    var GESTES = {
      ios: "Dans Safari : bouton Partager, puis « Sur l'écran d'accueil »",
      android: "Dans Chrome : menu ⋮, puis « Installer l'application »",
      ordi: "Dans Chrome ou Edge : icône d'installation à droite de la barre d'adresse"
    };
    function dansHub() {
      try { return sessionStorage.getItem("rt-lance") === "hub"; } catch (e) { return false; }
    }
    var NAV = { ios: "Safari", android: "Chrome", ordi: "Chrome ou Edge" };
    var APRES = { ios: "bouton Partager, puis « Sur l'écran d'accueil »", android: "menu ⋮, puis « Installer l'application »", ordi: "icône d'installation à droite de la barre d'adresse" };
    function rendre(el, o) {
      var fini = dedans() || faite, bloc = el.closest && el.closest(".bloc");
      if (dansHub() && !faite && !ev) {
        /* ouvert depuis l'appli Révisions Terminale : l'installer à part demande le navigateur */
        if (bloc) bloc.hidden = false;
        var adr = location.host + location.pathname.replace(/index\.html$/, "");
        el.hidden = false;
        el.innerHTML = "<p class='in-ici'>Ouvert depuis l'appli Révisions Terminale. Pour installer ce site à part : ouvre " +
          "<b>" + adr + "</b> dans " + NAV[os()] + ", puis " + APRES[os()] + ".</p>" +
          "<button type='button' class='in-btn' data-in='copier'>Copier l'adresse</button>";
        return;
      }
      if (bloc) bloc.hidden = dedans();
      if (dedans()) { el.innerHTML = ""; el.hidden = true; return; }
      el.hidden = false;
      el.innerHTML = fini ? "<p class='in-ok'>Application installée</p>" :
        "<button type='button' class='in-btn' data-in='installer'>Installer l'application</button>" +
        "<p class='in-ici'" + (o.geste ? "" : " hidden") + ">" + GESTES[os()] + "</p>";
    }
    function carte(el, o) {
      if (!el) return;
      o = o || {};
      if (!cartes.some(function (c) { return c.el === el; })) {
        cartes.push({ el: el, o: o });
        el.addEventListener("click", function (e) {
          var cp = e.target.closest && e.target.closest("[data-in=copier]");
          if (cp) {
            var url = location.origin + location.pathname.replace(/index\.html$/, "");
            var ok = function () { cp.textContent = "Adresse copiée"; };
            try { navigator.clipboard.writeText(url).then(ok, function () { cp.textContent = url; }); } catch (err) { cp.textContent = url; }
            return;
          }
          var b = e.target.closest && e.target.closest("[data-in=installer]");
          if (!b) return;
          if (!ev) { o.geste = true; rendre(el, o); return; }
          var x = ev; ev = null;
          try {
            x.prompt();
            x.userChoice.then(function (c) { if (c && c.outcome === "accepted") faite = true; signaler(); }, signaler);
          } catch (err) { o.geste = true; signaler(); }
        });
      }
      el.classList.add("in");
      rendre(el, o);
    }
    var css = ".in{font-size:.92rem;line-height:1.5}.in[hidden],.in-ici[hidden]{display:none}.in p{margin:8px 0 0}.in-ok{font-weight:700}" +
      ".in-btn{display:inline-flex;align-items:center;font:inherit;font-weight:700;cursor:pointer;-webkit-tap-highlight-color:transparent}";
    return { carte: carte, dedans: dedans, css: css };
  })();
  window.RTInstall = { carte: INST.carte, dedans: INST.dedans };

  /* ---------- panneau « Profil » : compte et installation ---------- */
  var FEUILLE = (function () {
    var hote = null, r = null, retourFocus = null, ouverte = false, mode = "pf", donnees = null, filtre = "", groupe = -1;
    function couleur(v) {
      var e = document.createElement("i");
      e.style.cssText = "position:absolute;visibility:hidden;color:" + v;
      document.body.appendChild(e);
      var c = getComputedStyle(e).color;
      e.remove();
      var m = c.match(/[\d.]+/g) || [0, 0, 0, 1];
      return { r: +m[0], g: +m[1], b: +m[2], a: m.length > 3 ? +m[3] : 1, css: c };
    }
    function lum(c) {
      return [c.r, c.g, c.b].map(function (x) { x /= 255; return x <= .03928 ? x / 12.92 : Math.pow((x + .055) / 1.055, 2.4); })
        .reduce(function (s, x, i) { return s + x * [.2126, .7152, .0722][i]; }, 0);
    }
    function contraste(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
    function fond() {
      var els = [document.body, document.documentElement];
      for (var i = 0; i < els.length; i++) {
        var c = couleur(getComputedStyle(els[i]).backgroundColor);
        if (c.a > .5) return c;
      }
      return couleur(matchMedia("(prefers-color-scheme: dark)").matches ? "#1b1b1f" : "#ffffff");
    }
    function teintes() {
      var f = fond(), en = couleur(getComputedStyle(document.body).color), ac = couleur(ST.acc || "currentColor");
      if (contraste(en, f) < 4.5) en = couleur(lum(f) > .4 ? "#1a1a1a" : "#f2f2f2");
      if (ac.a < .5 || contraste(ac, f) < 3) ac = en;
      var sur = contraste(couleur("#fff"), ac) >= contraste(couleur("#111"), ac) ? "#fff" : "#111";
      return "--pf-fond:" + f.css + ";--pf-encre:" + en.css + ";--pf-acc:" + ac.css + ";--pf-sur:" + sur + ";color-scheme:" + (lum(f) > .4 ? "light" : "dark");
    }
    var CSS = ":host{all:initial;position:fixed;inset:0;z-index:2147483000;display:none;font-family:inherit;color:var(--pf-encre);-webkit-text-size-adjust:100%}" +
      ":host(.ouverte){display:block}*{box-sizing:border-box}" +
      ".voile{position:absolute;inset:0;background:rgba(10,12,18,.45);opacity:0;transition:opacity .22s}" +
      ".feuille{position:absolute;left:0;right:0;bottom:0;max-height:min(88vh,760px);display:flex;flex-direction:column;background:var(--pf-fond);color:var(--pf-encre);" +
      "border-radius:20px 20px 0 0;box-shadow:0 -10px 40px rgba(0,0,0,.25);transform:translateY(24px);opacity:0;transition:transform .26s cubic-bezier(.2,.8,.2,1),opacity .2s;font-size:15px;line-height:1.5}" +
      ":host(.vue) .voile{opacity:1}:host(.vue) .feuille{transform:none;opacity:1}" +
      ":host(.sans-anim) .voile,:host(.sans-anim) .feuille{transition:none}" +
      "@media (min-width:640px){.feuille{left:50%;right:auto;bottom:auto;top:50%;width:min(460px,calc(100vw - 32px));border-radius:18px;transform:translate(-50%,-46%)}:host(.vue) .feuille{transform:translate(-50%,-50%)}}" +
      "header{display:flex;align-items:center;gap:12px;padding:16px 16px 10px 20px;border-bottom:1px solid color-mix(in srgb,var(--pf-encre) 12%,transparent)}" +
      "h2{margin:0;flex:1;font:inherit;font-size:1.15rem;font-weight:800;letter-spacing:.01em}" +
      ".x{width:40px;height:40px;flex:none;display:grid;place-items:center;border:0;border-radius:50%;background:color-mix(in srgb,var(--pf-encre) 8%,transparent);color:inherit;font:inherit;font-size:1.1rem;cursor:pointer}" +
      ".x:focus-visible,button:focus-visible,a:focus-visible,summary:focus-visible,input:focus-visible{outline:2px solid var(--pf-acc);outline-offset:2px}" +
      ".corps{overflow:auto;padding:6px 20px calc(18px + env(safe-area-inset-bottom));overscroll-behavior:contain}" +
      ".bloc{padding:14px 0;border-bottom:1px solid color-mix(in srgb,var(--pf-encre) 10%,transparent)}.bloc:last-child{border-bottom:0}" +
      ".sec{display:block;margin:0 0 8px;font-size:.74rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;opacity:.7}" +
      "p,li{color:color-mix(in srgb,var(--pf-encre) 80%,transparent)}" +
      "button,.cpt-btn{font:inherit}" +
      ".cpt-tete{display:flex;gap:12px;align-items:flex-start}.cpt-g{width:20px;height:20px;flex:none}.cpt-tete .cpt-g{width:28px;height:28px;margin-top:2px}" +
      ".cpt-titre{display:block;font-weight:800}.cpt-txt{margin:3px 0 0;font-size:.88rem}.cpt-liste{margin:8px 0;padding-left:1.2em;font-size:.88rem}.cpt-liste li{margin:4px 0}" +
      ".cpt-lien,.liens a{color:inherit;font-weight:700;text-decoration:underline;text-decoration-color:var(--pf-acc);text-underline-offset:3px}" +
      ".cpt-avatar{flex:none;width:40px;height:40px;border-radius:50%;overflow:hidden;background:var(--pf-acc);color:var(--pf-sur);display:grid;place-items:center;font-weight:800}" +
      ".cpt-avatar img{width:100%;height:100%;object-fit:cover;display:block}.cpt-edit{display:flex;gap:14px;align-items:center;margin-top:10px}.cpt-edit .cpt-act{margin-top:0;flex:1}.cpt-grand{width:72px;height:72px;font-size:1.6rem}" +
      ".cpt-champ{display:flex;flex-direction:column;gap:4px;margin-top:12px;font-weight:700;font-size:.88rem}" +
      ".cpt-champ input{font:inherit;font-size:1rem;padding:10px 12px;border:1.5px solid color-mix(in srgb,var(--pf-encre) 30%,transparent);border-radius:10px;background:transparent;color:inherit}" +
      ".cpt-etat{margin:10px 0 0;font-size:.85rem;font-weight:700}.cpt-hl,.cpt-err,.cpt-danger{color:#c62828}" +
      ".cpt-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}" +
      ".cpt-btn,.in-btn{display:inline-flex;align-items:center;gap:8px;min-height:42px;padding:8px 14px;border:1.5px solid color-mix(in srgb,var(--pf-encre) 25%,transparent);border-radius:12px;background:transparent;color:inherit;font-weight:700;font-size:.9rem;cursor:pointer}" +
      ".cpt-btn:disabled{opacity:.5;cursor:default}.cpt-prim,.in-btn{background:var(--pf-acc);border-color:var(--pf-acc);color:var(--pf-sur)}" +
      ".cpt-prim .cpt-g{background:#fff;border-radius:50%;padding:2px}.cpt-danger{margin-top:8px}" +
      ".cpt-plus{margin-top:10px}.cpt-plus summary{font-size:.86rem;font-weight:700;cursor:pointer}.cpt-err{margin:10px 0 0;font-weight:700;font-size:.88rem}" +
      ".in-ici{font-weight:600}.bloc[hidden]{display:none}" +
      ".liens{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:.9rem}" +
      /* ressources */
      ".v-rs,:host(.rs) .v-pf{display:none}:host(.rs) .v-rs{display:block}" +
      ":host(.rs) .feuille{max-height:min(92vh,900px)}@media (min-width:640px){:host(.rs) .feuille{width:min(760px,calc(100vw - 48px))}}" +
      ".rs-outils{position:sticky;top:0;z-index:1;margin:0 -20px;padding:10px 20px 8px;background:var(--pf-fond)}" +
      ".rs-q{width:100%;font:inherit;font-size:1rem;padding:9px 12px;border:1.5px solid color-mix(in srgb,var(--pf-encre) 25%,transparent);border-radius:10px;background:transparent;color:inherit}" +
      /* groupes sur plusieurs lignes : tous visibles, aucun coupé au bord ; sur téléphone, l'en-tête n'est plus collant (trop haut) */
      ".rs-puces{display:flex;flex-wrap:wrap;gap:6px;padding:8px 0 2px}" +
      "@media (max-width:639px){.rs-outils{position:static}}" +
      ".rs-puce{flex:none;font:inherit;font-size:.8rem;font-weight:700;line-height:1.25;padding:5px 11px;border-radius:999px;border:1.5px solid color-mix(in srgb,var(--pf-encre) 22%,transparent);background:transparent;color:inherit;cursor:pointer}" +
      ".rs-puce[aria-pressed=true]{background:var(--pf-acc);border-color:var(--pf-acc);color:var(--pf-sur)}" +
      ".rs-g{padding:12px 0 4px}.rs-g h3{margin:0 0 4px;font:inherit;font-size:.74rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;opacity:.75}" +
      ".rs-g ul{list-style:none;margin:0;padding:0}.rs-g li{padding:9px 0;border-bottom:1px solid color-mix(in srgb,var(--pf-encre) 9%,transparent)}.rs-g li:last-child{border-bottom:0}" +
      ".rs-g a{color:inherit;font-weight:700;text-decoration:underline;text-decoration-color:color-mix(in srgb,var(--pf-acc) 70%,transparent);text-underline-offset:3px;overflow-wrap:anywhere}" +
      ".rs-d{margin:3px 0 0;font-size:.88rem}.rs-m{display:flex;flex-wrap:wrap;gap:4px 10px;margin-top:4px;font-size:.74rem;opacity:.7}" +
      ".rs-k{font-weight:800;letter-spacing:.06em;text-transform:uppercase}.rs-s{font-weight:800;color:var(--pf-acc)}" +
      ".rs-vide{padding:18px 0;opacity:.75}";
    function construire() {
      hote = document.createElement("rt-profil");
      r = hote.attachShadow({ mode: "open" });
      r.innerHTML = "<style>" + CSS + INST.css + "</style><div class='voile'></div>" +
        "<section class='feuille' role='dialog' aria-modal='true' aria-labelledby='pf-t'>" +
        "<header><h2 id='pf-t'>Profil</h2><button type='button' class='x' aria-label='Fermer'>✕</button></header>" +
        "<div class='corps'><div class='v-rs'></div><div class='v-pf'><div class='bloc cpt-zone'></div>" +
        "<div class='bloc'><div class='inst'></div></div>" +
        "<div class='bloc liens'><a href='" + base + "commentaire.html?site=" + encodeURIComponent(site) + "'>Envoyer un commentaire</a>" +
        "<a href='" + base + "apropos.html'>À propos</a></div></div></div></section>";
      r.querySelector(".x").addEventListener("click", fermer);
      r.querySelector(".voile").addEventListener("click", fermer);
      r.addEventListener("keydown", function (e) {
        if (e.key === "Escape") { e.stopPropagation(); fermer(); }
        else if (e.key === "Tab") {
          var f = [].slice.call(r.querySelectorAll("button:not([disabled]),a[href],summary,input,label.cpt-btn")).filter(function (x) { return x.getClientRects().length; });
          if (!f.length) return;
          var a = r.activeElement;
          if (e.shiftKey && a === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
          else if (!e.shiftKey && a === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
        }
      });
      document.body.appendChild(hote);
      INST.carte(r.querySelector(".inst"));
      window.addEventListener("popstate", function () { if (ouverte) cacher(); });
    }
    function compte() {
      var z = r.querySelector(".cpt-zone");
      if (window.Compte) { Compte.carte(z); return; }
      z.innerHTML = "<p class='cpt-txt'>Chargement du compte…</p>";
      var sc = document.createElement("script");
      sc.src = base + "commun/compte/compte.js";
      sc.onload = function () { if (window.Compte) Compte.carte(z); };
      sc.onerror = function () { z.innerHTML = "<p class='cpt-txt'>Le compte n'a pas pu être chargé (hors connexion ?).</p>"; };
      document.head.appendChild(sc);
    }
    var NATURE = { site: "Site", pdf: "PDF", video: "Vidéo", chaine: "Chaîne", article: "Article", livre: "Livre",
      outil: "Outil", donnees: "Données", images: "Images", annales: "Annales" };
    function esc(x) { return String(x == null ? "" : x).replace(/[&<>"']/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }
    function sansAccent(x) { return String(x || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
    function hoteDe(u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch (e) { return ""; } }
    function listeRs() {
      var z = r.querySelector(".rs-liste"), mots = sansAccent(filtre).split(/\s+/).filter(Boolean), n = 0, h = "";
      donnees.groupes.forEach(function (g, i) {
        if (groupe >= 0 && groupe !== i) return;
        var l = g.l.filter(function (e) {
          var x = sansAccent(e.t + " " + (e.d || "") + " " + hoteDe(e.u) + " " + (NATURE[e.k] || ""));
          return mots.every(function (m) { return x.indexOf(m) >= 0; });
        });
        if (!l.length) return;
        n += l.length;
        h += "<section class='rs-g'><h3>" + esc(g.t) + "</h3><ul>" + l.map(function (e) {
          return "<li><a href='" + esc(e.u) + "' target='_blank' rel='noopener'>" + esc(e.t) + "</a>" +
            (e.d ? "<p class='rs-d'>" + esc(e.d) + "</p>" : "") +
            "<div class='rs-m'>" + (NATURE[e.k] ? "<span class='rs-k'>" + NATURE[e.k] + "</span>" : "") + "<span>" + esc(hoteDe(e.u)) + "</span>" +
            (e.s ? "<span class='rs-s'>Source du site</span>" : "") + "</div></li>";
        }).join("") + "</ul></section>";
      });
      z.innerHTML = n ? h : "<p class='rs-vide'>Aucune ressource ne correspond.</p>";
    }
    function ressources() {
      var v = r.querySelector(".v-rs");
      if (donnees) return;
      v.innerHTML = "<p class='rs-vide'>Chargement…</p>";
      fetch(base + "commun/ressources/" + site + ".json?v=" + RES[site]).then(function (x) {
        if (!x.ok) throw new Error(x.status);
        return x.json();
      }).then(function (d) {
        donnees = d;
        var total = d.groupes.reduce(function (s, g) { return s + g.l.length; }, 0);
        v.innerHTML = "<div class='rs-outils'><input class='rs-q' type='search' placeholder='Chercher parmi " + total + " ressources' aria-label='Chercher une ressource'>" +
          "<div class='rs-puces' role='group' aria-label='Groupes'><button type='button' class='rs-puce' data-g='-1' aria-pressed='true'>Tout</button>" +
          d.groupes.map(function (g, i) { return "<button type='button' class='rs-puce' data-g='" + i + "' aria-pressed='false'>" + esc(g.t) + "</button>"; }).join("") +
          "</div></div><div class='rs-liste'></div>";
        v.querySelector(".rs-q").addEventListener("input", function () { filtre = this.value; listeRs(); });
        v.querySelector(".rs-puces").addEventListener("click", function (e) {
          var b = e.target.closest(".rs-puce");
          if (!b) return;
          groupe = +b.getAttribute("data-g");
          [].forEach.call(this.children, function (c) { c.setAttribute("aria-pressed", c === b ? "true" : "false"); });
          listeRs();
          r.querySelector(".corps").scrollTop = 0;
        });
        listeRs();
      }).catch(function () {
        v.innerHTML = "<p class='rs-vide'>Les ressources n'ont pas pu être chargées (hors connexion ?).</p>";
      });
    }
    function ouvrir(depuis, m) {
      if (!hote || !hote.isConnected) construire();
      if (ouverte) return;
      ouverte = true;
      mode = m === "rs" ? "rs" : "pf";
      hote.classList.toggle("rs", mode === "rs");
      r.querySelector("#pf-t").textContent = mode === "rs" ? "Ressources" : "Profil";
      retourFocus = depuis || null;
      hote.style.cssText = teintes();
      var calme = document.documentElement.classList.contains("leger") || matchMedia("(prefers-reduced-motion: reduce)").matches;
      hote.classList.toggle("sans-anim", calme);
      hote.classList.add("ouverte");
      if (mode === "rs") ressources();
      else { compte(); INST.carte(r.querySelector(".inst")); }
      try { history.pushState({ rtProfil: 1 }, ""); } catch (e) {}
      requestAnimationFrame(function () { requestAnimationFrame(function () { hote.classList.add("vue"); }); });
      setTimeout(function () { r.querySelector(".x").focus(); }, 30);
    }
    function cacher() {
      if (!ouverte) return;
      ouverte = false;
      hote.classList.remove("vue");
      var d = hote.classList.contains("sans-anim") ? 0 : 240;
      setTimeout(function () { if (!ouverte) hote.classList.remove("ouverte"); }, d);
      if (retourFocus && retourFocus.isConnected) try { retourFocus.focus({ preventScroll: true }); } catch (e) {}
    }
    function fermer() {
      if (history.state && history.state.rtProfil) history.back();
      else cacher();
    }
    return { ouvrir: ouvrir, fermer: fermer };
  })();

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
