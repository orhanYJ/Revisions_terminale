/* Ligne rouge (HGGSP) : configuration de la couche de mouvement (voir outils/mouvement/moteur.js)
   et signature « salle de crise ». Le site anime déjà beaucoup (dossier qui s'ouvre, titre caviardé,
   tampons, télétype, radar, cartes et animations explicatives) : on ne refait rien de tout cela.
   Ce fichier ajoute :
   - changement de page : un bandeau de caviardage (barre noire à bord rouge) balaie l'écran ;
     onglet (adresse ou boutons d'onglets) : une ligne rouge balaie la zone qui change ;
     thème clair / sombre : balayage de radar depuis le bouton ;
   - fiche « À retenir » : les barres de caviardage se posent et se lèvent ;
   - QCM : verdict tamponné (CSS), score qui défile ; cartes mémoire : la carte part au classement ;
   - tampons plus bas dans la page : ils frappent quand on les atteint ;
   - frise : filtres qui resserrent la frise, dates masquées sous des barres ;
   - schéma interactif, vidéo du chapitre : la lecture glisse, le panneau s'ouvre en douceur. */
(function () {
  "use strict";
  var R = document.documentElement, D = document;
  var VT = !!D.startViewTransition;
  function calme() { return !window.MOUV || window.MOUV.calme(); }
  function anim(el, kf, o) { return window.MOUV ? window.MOUV.anim(el, kf, o) : null; }
  var DOUX = "cubic-bezier(.2,.8,.2,1)";
  function sansAncre(h) { return String(h || "").split("@")[0] || "accueil"; }

  window.MOUV_SITE = {
    main: "#app",
    /* mode léger : menu, voile et recherche qui s'ouvrent ou se ferment dans un fondu (moteur, section F) */
    calques: [["#nav", "ouvert"], ["#voile-nav", "on"], ["#srch", "on"]],
    /* blocs révélés en défilant ; la cascade d'arrivée d'une page est celle du site (.page > *) */
    blocs: ".carte-p, h2.sec, .fiche-r, .structure .bloc, figure.anim, figure.carto, figure.schema, .frise-bloc, .seg, .alerte, .suite, .tab-cadre, .video-b, details.pli",
    cascade: ".mv-aucun",
    /* clics qui remplacent un contenu sur place : question suivante, score, carte mémoire */
    zones: ".qcm:has(.expl), .qcm:has(.fin), .fc",
    /* encarts que le site fait déjà glisser lui-même (rejouer) ou qui changent à chaque étape */
    exclure: ".carto-info, .frise-info, .lecture, .a-legende, .a-cadre, .carto-cadre, .frise-cadre, .conf",
    duree: 500,
    /* un dossier qui glisse sur le bureau */
    /* le nouveau dossier attend que l'ancien ait presque quitté la table */
    apparait: [{ opacity: 0, transform: "translateX(16px)" }, { opacity: 0, transform: "translateX(16px)", offset: .28 }, { opacity: 1, transform: "none" }],
    disparait: [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateX(-12px)" }],
    revele: [{ opacity: 0, transform: "translateY(16px) rotate(-.6deg)" }, { opacity: 1, transform: "none" }],
    typePage: function (avant, apres, type) {
      /* après la première navigation, le site ne rejoue plus l'ouverture du dossier entier : le balayage s'en charge */
      if (VT) R.classList.add("mv-nav");
      /* lien vers un paragraphe de la page ouverte : le site défile seulement */
      if (apres.indexOf("@") > 0 && sansAncre(apres) === sansAncre(avant)) return "ancre";
      return type;
    },
    apres: function () { tampons(); },
    depart: function () { tampons(); }
  };

  /* ---------- transitions de vue lancées par la signature (onglets, thème) ---------- */
  var passe = false, jeton = 0;
  function transition(type, sens, faire) {
    var j = ++jeton;
    R.setAttribute("data-mv", type);
    R.setAttribute("data-mv-sens", sens);
    var vt;
    try { vt = D.startViewTransition(function () { passe = true; try { faire(); } finally { passe = false; } }); }
    catch (e) { passe = true; try { faire(); } finally { passe = false; } fin(); return; }
    vt.ready.catch(function () {}); /* transition interrompue (écran redimensionné) : pas une erreur */
    vt.finished.then(fin, fin);
    function fin() {
      if (j !== jeton || R.getAttribute("data-mv") !== type) return;
      R.removeAttribute("data-mv");
      R.style.removeProperty("--mv-zt");
      R.style.removeProperty("--mv-x");
      R.style.removeProperty("--mv-y");
    }
  }
  function libre() { return VT && !passe && !calme() && !R.hasAttribute("data-mv"); }

  /* onglets d'un chapitre, d'un dossier de thème, de l'entraînement : la zone change sous une ligne rouge */
  D.addEventListener("click", function (e) {
    if (!libre()) return;
    var b = e.target.closest ? e.target.closest(".onglets button, #portee button") : null;
    if (!b || b.disabled || b.getAttribute("aria-selected") === "true" || b.getAttribute("aria-pressed") === "true") return;
    var freres = [].slice.call(b.parentElement.children), actif = -1;
    freres.forEach(function (x, i) { if (x.getAttribute("aria-selected") === "true" || x.getAttribute("aria-pressed") === "true") actif = i; });
    var sens = freres.indexOf(b) < actif ? "arriere" : "avant";
    /* la ligne ne parcourt que ce qui change : du haut de la zone (ou des onglets) au bas de l'écran */
    var page = b.closest(".page"), zone = page && page.querySelector("#zone-ex, #zone-t, #zone-e");
    var haut = Math.max(0, Math.min(innerHeight, (b.closest("#portee") ? b.getBoundingClientRect().top : zone ? zone.getBoundingClientRect().top : 0) - 12));
    R.style.setProperty("--mv-zt", Math.round(haut) + "px");
    e.stopPropagation();
    transition("onglet", sens, function () { b.click(); });
  }, true);

  /* thème clair / sombre : le nouveau thème passe sous le balai d'un radar centré sur le bouton */
  D.addEventListener("click", function (e) {
    if (!libre()) return;
    var b = e.target.closest ? e.target.closest("#theme-btn") : null;
    if (!b) return;
    var r = b.getBoundingClientRect();
    R.style.setProperty("--mv-x", Math.round(r.left + r.width / 2) + "px");
    R.style.setProperty("--mv-y", Math.round(r.top + r.height / 2) + "px");
    e.stopPropagation();
    transition("theme", "avant", function () { b.click(); });
  }, true);

  /* ---------- fiche « À retenir » : barres de caviardage ---------- */
  var dejaVus = null;
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("#caviarder") : null;
    dejaVus = null;
    if (!b || calme()) return;
    var tab = D.querySelector(".retenir table");
    if (tab && tab.classList.contains("caviarde")) dejaVus = [].filter.call(tab.querySelectorAll("td"), function (td) { return td.classList.contains("vu"); });
  }, true);
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("#caviarder") : null;
    if (!b || calme()) return;
    var tab = D.querySelector(".retenir table");
    if (!tab || tab.classList.contains("caviarde")) return;
    /* on vient de tout dévoiler : les barres encore posées se lèvent */
    (dejaVus || []).forEach(function (td) { td.classList.add("mv-sans"); });
    tab.classList.add("mv-decav");
    clearTimeout(tab._mv);
    tab._mv = setTimeout(function () {
      tab.classList.remove("mv-decav");
      [].forEach.call(tab.querySelectorAll(".mv-sans"), function (td) { td.classList.remove("mv-sans"); });
    }, 900);
  });

  /* ---------- QCM et cartes mémoire ---------- */
  var sensCarte = 0, tCarte = 0;
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("#fc-oui, #fc-non") : null;
    if (b) { sensCarte = b.id === "fc-oui" ? 1 : -1; tCarte = Date.now(); }
  }, true);
  /* le score final défile jusqu'à sa valeur */
  function compter(el) {
    var m = /^(\d+)(\s*\/\s*\d+)$/.exec(el.textContent.trim());
    if (!m || +m[1] === 0) return;
    var n = +m[1], fin = m[2], t0 = 0, duree = Math.min(900, 300 + n * 50);
    function pas(t) {
      if (!t0) t0 = t;
      var x = Math.min(1, (t - t0) / duree), v = Math.round(n * (1 - Math.pow(1 - x, 3)));
      el.textContent = v + fin;
      if (x < 1 && el.isConnected) requestAnimationFrame(pas); else el.textContent = n + fin;
    }
    el.textContent = "0" + fin;
    requestAnimationFrame(pas);
  }
  function nouveaux(n) {
    if (n.nodeType !== 1) return;
    /* la copie fantôme d'une carte mémoire : la carte part au classement (à droite) ou à revoir (à gauche) */
    if (n.classList.contains("mv-fantome")) {
      var sc = n.querySelector(".scene");
      if (sc && Date.now() - tCarte < 900) anim(sc, [{ transform: "none" }, { transform: "translateX(" + (sensCarte * 70) + "px) rotate(" + (sensCarte * 5) + "deg)" }], { duration: 240, easing: "cubic-bezier(.5,0,.8,.6)", fill: "forwards" });
      return;
    }
    var sc2 = n.matches(".score") ? [n] : n.querySelectorAll ? n.querySelectorAll(".fin .score") : [];
    [].forEach.call(sc2, compter);
  }
  function observer() {
    new MutationObserver(function (muts) {
      if (calme()) return;
      muts.forEach(function (m) { [].forEach.call(m.addedNodes, nouveaux); });
    }).observe(D.body, { childList: true, subtree: true });
  }

  /* ---------- tampons : ceux qu'on découvre en défilant frappent à leur arrivée ---------- */
  var FRAPPE = [
    { transform: "rotate(-14deg) scale(2.1)", opacity: 0 },
    { transform: "rotate(-5deg) scale(.94)", opacity: 1, offset: .6 },
    { transform: "rotate(-5deg) scale(1)", opacity: .9 }
  ];
  var FRAPPE_CLASSE = [
    { transform: "rotate(-12deg) scale(1.9)", opacity: 0 },
    { transform: "rotate(-4deg) scale(.95)", opacity: 1, offset: .6 },
    { transform: "rotate(-4deg) scale(1)", opacity: 1 }
  ];
  var vus = new WeakSet(), attente = new Map();
  var io = ("IntersectionObserver" in window) ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      var a = attente.get(e.target); attente.delete(e.target); io.unobserve(e.target);
      if (a) a.play();
    });
  }, { rootMargin: "0px 0px -10% 0px" }) : null;
  function tampons() {
    if (!io || calme()) return;
    var app = D.getElementById("app");
    if (!app) return;
    [].forEach.call(app.querySelectorAll(".tampon, .fiche-r .classe"), function (el) {
      if (vus.has(el)) return;
      vus.add(el);
      if (el.closest(".mv-fantome")) return;
      var r = el.getBoundingClientRect();
      if (!r.width || r.top < innerHeight * .9) return;
      var a = anim(el, el.classList.contains("classe") ? FRAPPE_CLASSE : FRAPPE, { duration: 480, delay: 260, easing: "cubic-bezier(.3,1.5,.5,1)", fill: "backwards" });
      if (!a) return;
      a.pause(); attente.set(el, a); io.observe(el);
    });
  }
  addEventListener("beforeprint", function () { attente.forEach(function (a) { try { a.finish(); } catch (e) {} }); attente.clear(); });
  var tTampons = 0;
  D.addEventListener("click", function () {
    /* un onglet ou un pli ajoute des fiches : on les arme aussi */
    clearTimeout(tTampons);
    tTampons = setTimeout(tampons, 120);
  });

  /* ---------- frise : filtres et dates masquées ---------- */
  var avantFrise = null;
  D.addEventListener("click", function (e) {
    avantFrise = null;
    var b = e.target.closest ? e.target.closest(".frise-filtres button[data-c]") : null;
    if (!b || calme()) return;
    var bloc = b.closest(".frise-bloc"), cadre = bloc && bloc.querySelector(".frise-cadre");
    if (!cadre) return;
    var evs = [].slice.call(bloc.querySelectorAll(".ev"));
    avantFrise = { cadre: cadre.getBoundingClientRect(), evs: evs, r: evs.map(function (x) { return x.style.display === "none" ? null : x.getBoundingClientRect(); }) };
  }, true);
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".frise-filtres button") : null;
    if (!b || calme()) return;
    if (b.getAttribute("data-mode") === "cache") {
      var f = b.closest(".frise-bloc").querySelector(".frise");
      if (f && !f.classList.contains("cache")) {
        f.classList.add("mv-devoile");
        clearTimeout(f._mv); f._mv = setTimeout(function () { f.classList.remove("mv-devoile"); }, 900);
      }
      return;
    }
    var A = avantFrise; avantFrise = null;
    if (!A || !b.hasAttribute("data-c")) return;
    var c = A.cadre, k = 0;
    A.evs.forEach(function (ev, i) {
      var r0 = A.r[i], cache = ev.style.display === "none";
      if (cache) {
        /* l'événement retiré s'efface sur place, rogné au cadre de la frise */
        if (!r0 || r0.right < c.left || r0.left > c.right) return;
        var g = ev.cloneNode(true);
        g.removeAttribute("data-i"); g.classList.add("mv-fantome"); g.setAttribute("aria-hidden", "true"); g.inert = true;
        g.style.cssText += ";position:fixed;margin:0;box-sizing:border-box;left:" + r0.left + "px;top:" + r0.top + "px;width:" + r0.width + "px;height:" + r0.height + "px;pointer-events:none;z-index:20;clip-path:inset(0 " + Math.max(0, r0.right - c.right) + "px 0 " + Math.max(0, c.left - r0.left) + "px)";
        ev.parentElement.appendChild(g);
        var a = anim(g, [{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateY(10px) scale(.92)" }], { duration: 240, easing: "ease-in", fill: "forwards" });
        setTimeout(function () { g.remove(); }, a ? 280 : 0);
        return;
      }
      var r1 = ev.getBoundingClientRect();
      if (!r0) {
        if (r1.right < c.left || r1.left > c.right) return;
        anim(ev, [{ opacity: 0, transform: "translateY(-12px) scale(.9)" }, { opacity: 1, transform: "none" }], { duration: 360, delay: 60 + Math.min(k++, 8) * 35, easing: "cubic-bezier(.3,1.4,.5,1)", fill: "backwards" });
        return;
      }
      var dx = r0.left - r1.left;
      if (Math.abs(dx) > 1 && r1.right > c.left - 400 && r1.left < c.right + 400) anim(ev, [{ transform: "translateX(" + dx + "px)" }, { transform: "none" }], { duration: 340, easing: DOUX });
    });
  });

  /* ---------- schéma interactif : la lecture change en glissant ---------- */
  D.addEventListener("click", function (e) {
    var s = e.target.closest ? e.target.closest("figure.schema") : null;
    if (!s || calme() || !e.target.closest(".choix button, .sch-zone")) return;
    var l = s.querySelector(".lecture");
    if (l) anim(l, [{ opacity: 0, transform: "translateX(14px)" }, { opacity: 1, transform: "none" }], { duration: 320, easing: DOUX });
  });

  /* ---------- vidéo du chapitre : le panneau s'ouvre et se referme en douceur ---------- */
  var hVideo = 0;
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".video-btn") : null;
    if (b && !calme()) hVideo = b.parentElement.offsetHeight;
  }, true);
  D.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".video-btn") : null;
    if (!b || calme() || !hVideo) return;
    var bloc = b.parentElement, c = bloc.querySelector(".video-c"), ouvre = b.getAttribute("aria-expanded") === "true";
    if (!c || !bloc.animate) return;
    if (bloc._mv) bloc._mv.cancel();
    if (!ouvre) c.hidden = false;
    var h0 = hVideo, h1 = ouvre ? bloc.offsetHeight : b.offsetHeight;
    hVideo = 0;
    if (Math.abs(h1 - h0) < 4) { if (!ouvre) c.hidden = true; return; }
    var ov = bloc.style.overflow; bloc.style.overflow = "clip";
    var a = bloc.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(560, 260 + Math.abs(h1 - h0) * .3), easing: DOUX });
    bloc._mv = a;
    if (ouvre) anim(c, [{ opacity: 0, transform: "translateY(-8px)" }, { opacity: 1, transform: "none" }], { duration: 380, delay: 80, easing: DOUX, fill: "backwards" });
    function fin() { bloc._mv = null; bloc.style.overflow = ov; if (b.getAttribute("aria-expanded") !== "true") c.hidden = true; }
    a.onfinish = a.oncancel = fin;
  });

  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", observer); else observer();
})();
