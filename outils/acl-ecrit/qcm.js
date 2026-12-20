/* QCM d'œuvre des sites d'ACL écrit (Lughnasa, Brick Lane) : faits seulement (intrigue, qui dit quoi, personnages,
   lieux, dates, contexte), jamais d'interprétation. Posé par outils/acl-ecrit/installer.py.
   Données : <script type="application/json" id="qcm-data"> [{id, q, ok, ko:[3], x}], chaque texte {fr, en}.
   Monté dans chaque <div class="qcm" data-qcm="<site>">. Reprise : localStorage « <site>-qcm »
   = {o: ordre des id, g: graine du mélange des propositions, r: {id: proposition choisie (0 = la bonne)},
   sous: 1 quand la partie ne reprend que les erreurs}. */
(function () {
  var hote = document.querySelector(".qcm[data-qcm]");
  var src = document.getElementById("qcm-data");
  if (!hote || !src) return;
  var Q = [];
  try { Q = JSON.parse(src.textContent); } catch (e) { return; }
  if (!Q.length) return;
  var PAR = {};
  Q.forEach(function (q) { PAR[q.id] = q; });
  var CLE = hote.getAttribute("data-qcm") + "-qcm";

  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function bi(o) { return '<span data-lang="fr">' + esc(o.fr) + '</span><span data-lang="en">' + esc(o.en) + "</span>"; }
  function bi2(fr, en) { return '<span data-lang="fr">' + fr + '</span><span data-lang="en">' + en + "</span>"; }
  function hasard(n) { return Math.floor(Math.random() * n); }
  function melange(t) { t = t.slice(); for (var i = t.length - 1; i > 0; i--) { var j = hasard(i + 1), x = t[i]; t[i] = t[j]; t[j] = x; } return t; }
  /* ordre des quatre propositions d'une question, fixe pour une partie (même ordre après rechargement) */
  function ordre(id, g) {
    var h = g >>> 0;
    for (var i = 0; i < id.length; i++) h = (Math.imul(h ^ id.charCodeAt(i), 2654435761) + 7) >>> 0;
    var t = [0, 1, 2, 3];
    for (var k = 3; k > 0; k--) { h = (Math.imul(h, 1103515245) + 12345) >>> 0; var j = h % (k + 1), x = t[k]; t[k] = t[j]; t[j] = x; }
    return t;
  }

  function neuf() { return { o: melange(Q.map(function (q) { return q.id; })), g: hasard(1e9), r: {} }; }
  function lire() {
    try {
      var e = JSON.parse(localStorage.getItem(CLE) || "null");
      if (e && e.o && e.r) {
        e.o = e.o.filter(function (id) { return PAR[id]; });
        if (!e.sous) Q.forEach(function (q) { if (e.o.indexOf(q.id) < 0) e.o.push(q.id); });
        if (!e.o.length) return neuf();
        Object.keys(e.r).forEach(function (id) { if (!PAR[id]) delete e.r[id]; });
        return e;
      }
    } catch (x) {}
    return neuf();
  }
  var S = lire();
  function garder() { try { localStorage.setItem(CLE, JSON.stringify(S)); } catch (x) {} }

  function faites() { return S.o.filter(function (id) { return id in S.r; }); }
  function justes() { return faites().filter(function (id) { return S.r[id] === 0; }).length; }
  /* question affichée : la dernière répondue si on vient d'y répondre (vu), sinon la première non faite */
  var vue = null;
  function courante() {
    if (vue && vue in S.r) return vue;
    for (var i = 0; i < S.o.length; i++) if (!(S.o[i] in S.r)) return S.o[i];
    return null;
  }

  function entete(n) {
    var f = faites().length, b = justes();
    return '<div class="qcm-tete"><span class="qcm-n">' +
      bi2("Question " + n + " / " + S.o.length, "Question " + n + " / " + S.o.length) + '</span><span class="qcm-score">' +
      (f ? bi2(b + " juste" + (b > 1 ? "s" : "") + " sur " + f, b + " right out of " + f) : "") +
      '</span></div><div class="qcm-barre"><i style="width:' + Math.round(100 * f / S.o.length) + '%"></i></div>';
  }

  function rendre() {
    var id = courante();
    if (!id) return bilan();
    var q = PAR[id], n = S.o.indexOf(id) + 1, rep = S.r[id], fait = rep !== undefined;
    var props = [q.ok].concat(q.ko);
    var h = entete(n) + '<p class="qcm-q">' + bi(q.q) + '</p><div class="qcm-props">';
    ordre(id, S.g).forEach(function (k) {
      var cls = "";
      if (fait) cls = k === 0 ? " juste" : (k === rep ? " faux" : " eteint");
      h += '<button type="button" class="qcm-p' + cls + '" data-k="' + k + '"' + (fait ? " disabled" : "") + ">" + bi(props[k]) + "</button>";
    });
    h += "</div>";
    if (fait) {
      h += '<div class="qcm-expl ' + (rep === 0 ? "ok" : "ko") + '"><b>' + (rep === 0 ? bi2("Juste", "Right") : bi2("Faux", "Wrong")) + "</b> " + bi(q.x) + "</div>";
      var reste = S.o.length - faites().length;
      h += '<div class="qcm-actions"><button type="button" class="qcm-suite" data-act="suite">' +
        (reste ? bi2("Question suivante", "Next question") : bi2("Voir le bilan", "See the results")) + "</button></div>";
    }
    h += '<div class="qcm-pied"><button type="button" class="qcm-lien" data-act="zero">' + bi2("Recommencer", "Start again") + "</button></div>";
    hote.innerHTML = h;
  }

  function bilan() {
    var b = justes(), n = S.o.length;
    var h = entete(n) + '<p class="qcm-fin">' + bi2(b + " / " + n, b + " / " + n) + "</p>";
    var rates = S.o.filter(function (id) { return S.r[id] !== 0; });
    if (rates.length) {
      h += '<h4 class="qcm-h">' + bi2("À revoir", "To go over again") + '</h4><ul class="qcm-rates">';
      rates.forEach(function (id) {
        var q = PAR[id];
        h += "<li><span class=\"qcm-rq\">" + bi(q.q) + "</span><span class=\"qcm-rr\">" + bi(q.ok) + "</span></li>";
      });
      h += "</ul>";
    }
    h += '<div class="qcm-actions">' +
      (rates.length ? '<button type="button" class="qcm-suite" data-act="rates">' + bi2("Refaire les erreurs", "Retry the mistakes") + "</button>" : "") +
      '<button type="button" class="qcm-suite' + (rates.length ? " qcm-second" : "") + '" data-act="zero">' + bi2("Recommencer", "Start again") + "</button></div>";
    hote.innerHTML = h;
  }

  /* question suivante, nouvelle partie, bilan : le contenu arrive de la droite (sous html.mo, posé par motion.js ;
     jamais en mouvement réduit ni en mode léger). L'en-tête et la barre restent en place. */
  function entre() {
    var R = document.documentElement;
    if (!R.classList.contains("mo") || R.classList.contains("leger") || !hote.animate) return;
    [].forEach.call(hote.children, function (el, k) {
      if (k < 2 || !el.animate) return;
      el.animate([{ opacity: 0, transform: "translateX(14px)" }, { opacity: 1, transform: "none" }],
        { duration: 300, delay: Math.min(k - 2, 4) * 45, easing: "cubic-bezier(.2,.8,.2,1)", fill: "backwards" });
    });
  }

  hote.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("button") : null;
    if (!b || !hote.contains(b)) return;
    if (b.hasAttribute("data-k")) {
      var id = courante();
      if (!id || id in S.r) return;
      S.r[id] = +b.getAttribute("data-k");
      vue = id;
      garder();
      rendre();
      var ex = hote.querySelector(".qcm-expl");
      if (ex && ex.scrollIntoView) { try { ex.scrollIntoView({ block: "nearest" }); } catch (x) {} }
      return;
    }
    var act = b.getAttribute("data-act");
    if (act === "suite") { vue = null; rendre(); entre(); hote.scrollIntoView && hote.scrollIntoView({ block: "nearest" }); }
    else if (act === "zero") { S = neuf(); vue = null; garder(); rendre(); entre(); }
    else if (act === "rates") {
      var rates = S.o.filter(function (id) { return S.r[id] !== 0; });
      S = { o: melange(rates), g: hasard(1e9), r: {}, sous: 1 };
      vue = null; garder(); rendre(); entre();
    }
  });

  rendre();
})();
