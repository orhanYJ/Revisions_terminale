/* Mon analyse : une zone d'écriture sous chaque citation et à la fin de chaque chapitre, partie ou poème
   dont l'analyse rédigée est réservée (sites d'ACL écrit et oral).
   Source : outils/analyse/analyse.js ; copié dans commun/analyse/analyse.js par outils/analyse/installer.py,
   qui pose aussi dans chaque site le bloc <!-- analyse:debut --> … <!-- analyse:fin --> (attribut data-site).

   - Visible seulement sans l'espace réservé (window.RESERVE faux) : avec le mot de passe, rien ne change.
   - Enregistré sur l'appareil (localStorage « mes-analyses ») et, avec un compte, en ligne
     (Compte.brancher("analyses"), fusion par zone : la version modifiée en dernier gagne).
   - Clé d'une zone : site + identifiant de l'élément, ou empreinte de son titre (citation, scène…). */
(function () {
  "use strict";
  if (window.MonAnalyse) return;
  var moi = document.currentScript;
  var SITE = moi && moi.getAttribute("data-site");
  var CLE_LS = "mes-analyses";

  /* t : sélecteur des blocs ; titre : où lire le texte qui sert d'empreinte ;
     avant : la zone se pose juste avant ce premier élément du bloc (navigation…), sinon à la fin du bloc ;
     nom : complément du titre de la zone [fr, en] ;
     tous : une zone sous chaque bloc, même sans partie réservée (sujets d'entraînement de Brick Lane) */
  var CIBLES = {
    "acl-lughnasa": [
      { t: ".cit-entry", titre: ".cit-head", cit: ".bq" },
      { t: "#texte-scenes .card", titre: ".tag" },
      { t: "#entrainement-sujets .card", titre: "h3, h4, .tag, b" },
      { t: "#texte-structure, #texte-personnages, #enjeux-motifs, #texte-contexte, #texte-deroule" }
    ],
    "acl-bricklane": [
      { t: ".cit-entry", titre: ".cit-head", cit: ".bq" },
      { t: "div[id^='chapitres-ch'].pane", nom: ["du chapitre", "of the chapter"] },
      { t: "#roman-contexte" },
      { t: "#entrainement-sujets .card", titre: ".tag", tous: true }
    ],
    "acl-oral": [
      { t: ".qcard", titre: ".qtext, blockquote", cit: ".qtext, blockquote" },
      { t: "section#darkness, section#eve, section#morning", avant: ".foot", nom: ["du poème", "of the poem"] }
    ],
    "acl-oral-1984": [
      { t: ".qcard", titre: ".qtext, blockquote", cit: ".qtext, blockquote" },
      { t: "section[id^='p']", avant: ".partnav, .reviewed", nom: ["de la partie", "of the part"] }
    ],
    "acl-oral-butler": [
      { t: ".qcard", titre: ".qtext, blockquote", cit: ".qtext, blockquote" },
      { t: "section[id^='ch']", avant: ".chapnav, .reviewed", nom: ["du chapitre", "of the chapter"] }
    ]
  };

  var OEUVRE = {
    "acl-lughnasa": "Brian Friel's play Dancing at Lughnasa",
    "acl-bricklane": "Monica Ali's novel Brick Lane",
    "acl-oral": "a poem of my oral programme",
    "acl-oral-1984": "George Orwell's novel Nineteen Eighty-Four",
    "acl-oral-butler": "Octavia E. Butler's novel Parable of the Sower"
  };
  /* consigne de « Faire relire » : une critique, jamais une analyse à la place de l'élève */
  function consigneRelire(ctx) {
    return "I am a French Terminale student in the British section of the Baccalauréat français international, " +
      "preparing the English literature exam (ACL). Below is my own analysis of " + ctx + ", from " + (OEUVRE[SITE] || "a work I study") + ". " +
      "My teachers want the analysis to come from me. Review it as a demanding teacher would: tell me what is accurate, " +
      "what is inaccurate or not supported by the text, what is vague or unclear, and point out mistakes of language. " +
      "Do not rewrite it, do not give a corrected or model version, and do not add any analysis, interpretation, idea, theme " +
      "or quotation of your own. Never invent a quotation. Answer in the language of my analysis.";
  }

  function lire() {
    try { var e = JSON.parse(localStorage.getItem(CLE_LS) || "null"); if (e && e.items) return e; } catch (x) {}
    return { items: {} };
  }
  var etat = lire();
  function enregistrer() {
    try { localStorage.setItem(CLE_LS, JSON.stringify(etat)); } catch (x) {}
    if (window.Compte && Compte.modifie) Compte.modifie("analyses");
  }

  function empreinte(s) {
    var h = 5381;
    for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0;
    return (h >>> 0).toString(36);
  }
  function texteTitre(el) {
    var c = el.cloneNode(true);
    c.querySelectorAll(".reserve-seul, [data-lang='en']").forEach(function (x) { x.remove(); });
    return c.textContent.replace(/\s+/g, " ").trim().slice(0, 160);
  }
  /* texte envoyé à l'IA pour situer l'analyse (l'empreinte, elle, ne doit jamais changer : texteTitre) */
  function texteCtx(el) {
    var c = el.cloneNode(true);
    c.querySelectorAll(".reserve-seul, [data-lang='en'], .src, .ma, button").forEach(function (x) { x.remove(); });
    return c.textContent.replace(/\s+/g, " ").trim().replace(/^["“]+|["”]+$/g, "").slice(0, 400);
  }
  function francais() {
    var h = document.documentElement;
    return h.classList.contains("lang-fr") || h.getAttribute("data-currentlang") === "fr";
  }

  var STYLE = [
    ".ma{margin:14px 0 4px;border:1px dashed color-mix(in srgb,currentColor 35%,transparent);border-radius:10px;padding:0;font-size:.95em;clear:both}",
    ".ma>summary{cursor:pointer;list-style:none;padding:8px 12px;font-weight:600;display:flex;align-items:center;gap:8px;opacity:.85}",
    ".ma>summary::-webkit-details-marker{display:none}",
    ".ma>summary:hover{opacity:1}",
    ".ma[open]>summary{border-bottom:1px dashed color-mix(in srgb,currentColor 25%,transparent)}",
    ".ma .ma-ecrite{font-weight:400;font-size:.85em;opacity:.7}",
    ".ma textarea{display:block;box-sizing:border-box;width:calc(100% - 20px);margin:10px;min-height:7em;resize:vertical;",
    "font:inherit;line-height:1.5;color:inherit;background:color-mix(in srgb,currentColor 4%,transparent);",
    "border:1px solid color-mix(in srgb,currentColor 22%,transparent);border-radius:8px;padding:10px 12px}",
    ".ma textarea:focus{outline:2px solid color-mix(in srgb,currentColor 45%,transparent);outline-offset:1px}",
    ".ma .ma-pied{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin:-4px 12px 10px}",
    ".ma .ma-etat{font-size:.8em;opacity:.65;min-height:1.2em}",
    ".ma .ma-relire{font:inherit;font-size:.85em;cursor:pointer;color:inherit;background:none;border:1px solid color-mix(in srgb,currentColor 35%,transparent);border-radius:999px;padding:4px 12px}",
    ".ma .ma-relire:hover{background:color-mix(in srgb,currentColor 8%,transparent)}",
    ".ma .ma-en{display:none}",
    "html.lang-en .ma .ma-en,html[data-currentlang='en'] .ma .ma-en{display:inline}",
    "html.lang-en .ma .ma-fr,html[data-currentlang='en'] .ma .ma-fr{display:none}",
    "html:not(.lang-fr):not([data-currentlang]) .ma .ma-en{display:inline}",
    "html:not(.lang-fr):not([data-currentlang]) .ma .ma-fr{display:none}",
    "@media print{.ma:not([open]){display:none}.ma textarea{border:0;background:none}}"
  ].join("");

  function bi(fr, en) { return '<span class="ma-fr">' + fr + '</span><span class="ma-en">' + en + "</span>"; }

  var zones = [];
  var IA = !!document.querySelector("script[src*='assistant.js']");
  function majTitre(z) {
    var v = (etat.items[z.cle] || {}).v || "";
    z.marque.hidden = !v.trim();
    z.relire.hidden = !v.trim() || !IA;
  }
  function majPlaceholder() {
    var fr = francais();
    zones.forEach(function (z) { z.ta.placeholder = fr ? "Ton analyse…" : "Your analysis…"; });
  }

  function creer(bloc, cle, cible, ctx) {
    var d = document.createElement("details");
    d.className = "ma";
    d.setAttribute("data-cle", cle);
    var nom = cible.nom || ["", ""];
    d.innerHTML = "<summary>✎ " + bi(("Mon analyse " + nom[0]).trim(), ("My analysis " + nom[1]).trim()) +
      ' <span class="ma-ecrite">· ' + bi("écrite", "written") + "</span></summary>" +
      '<textarea rows="5" spellcheck="true"></textarea><div class="ma-pied"><span class="ma-etat" aria-live="polite"></span>' +
      '<button type="button" class="ma-relire" hidden>' + bi("Faire relire", "Have it reviewed") + "</button></div>";
    var z = { cle: cle, ta: d.querySelector("textarea"), marque: d.querySelector(".ma-ecrite"), etat: d.querySelector(".ma-etat"), relire: d.querySelector(".ma-relire") };
    z.relire.addEventListener("click", function () {
      var v = z.ta.value.trim();
      if (v && window.AssistantIA) window.AssistantIA.relire(v, consigneRelire(ctx));
    });
    z.ta.value = (etat.items[cle] || {}).v || "";
    majTitre(z);
    var minuteur = null;
    function ajuster() { z.ta.style.height = "auto"; z.ta.style.height = Math.max(z.ta.scrollHeight + 2, 110) + "px"; }
    function sauver() {
      minuteur = null;
      etat.items[cle] = { v: z.ta.value, t: Date.now() };
      enregistrer();
      majTitre(z);
      z.etat.innerHTML = bi("Enregistré sur cet appareil", "Saved on this device") +
        (window.Compte && Compte.etat && Compte.etat().statut === "connecte" ? bi(" et sur ton compte", " and to your account") : "");
    }
    z.ta.addEventListener("input", function () {
      ajuster();
      z.relire.hidden = !z.ta.value.trim() || !IA;
      z.etat.textContent = "";
      clearTimeout(minuteur);
      minuteur = setTimeout(sauver, 700);
    });
    z.ta.addEventListener("blur", function () { if (minuteur) { clearTimeout(minuteur); sauver(); } });
    d.addEventListener("toggle", function () { if (d.open) ajuster(); });
    /* un clic dans la zone ne doit pas déclencher les gestes du bloc (révéler, déplier…) */
    ["click", "keydown"].forEach(function (ev) { d.addEventListener(ev, function (e) { e.stopPropagation(); }); });
    var ref = cible.avant ? bloc.querySelector(cible.avant) : null;
    if (ref) ref.parentNode.insertBefore(d, ref); else bloc.appendChild(d);
    zones.push(z);
  }

  function poser() {
    var liste = CIBLES[SITE];
    if (!liste || window.RESERVE) return;
    var st = document.createElement("style");
    st.id = "mon-analyse-css";
    st.textContent = STYLE;
    document.head.appendChild(st);
    var vus = {};
    liste.forEach(function (c) {
      document.querySelectorAll(c.t).forEach(function (bloc) {
        if ((!c.tous && !bloc.querySelector(".reserve-seul")) || bloc.closest(".reserve-seul") || bloc.hasAttribute("data-ma")) return;
        bloc.setAttribute("data-ma", "");
        var id = bloc.id;
        var t = c.titre ? bloc.querySelector(c.titre) : null;
        if (!id) id = "h" + empreinte(texteTitre(t || bloc));
        var tete = c.cit ? bloc.querySelector(c.cit) : (t || bloc.querySelector("h1, h2, h3, h4"));
        var ctx = tete ? texteCtx(tete) : "";
        ctx = c.cit ? 'this quotation: "' + ctx + '"' : 'this part of the work: "' + ctx + '"';
        var cle = SITE + ":" + id;
        if (vus[cle]) cle += ":" + (vus[cle]++); else vus[cle] = 1;
        creer(bloc, cle, c, ctx);
      });
    });
    majPlaceholder();
    new MutationObserver(majPlaceholder).observe(document.documentElement, { attributes: true, attributeFilter: ["class", "data-currentlang"] });

    if (window.Compte && Compte.brancher) {
      Compte.brancher("analyses", {
        lire: function () { return etat; },
        appliquer: function (e) {
          etat = e && e.items ? e : { items: {} };
          try { localStorage.setItem(CLE_LS, JSON.stringify(etat)); } catch (x) {}
          zones.forEach(function (z) {
            if (document.activeElement === z.ta) return;
            z.ta.value = (etat.items[z.cle] || {}).v || "";
            majTitre(z);
          });
        },
        regles: { items: ["items"] }
      });
    }
  }

  window.MonAnalyse = { cle: CLE_LS };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poser); else poser();
})();
