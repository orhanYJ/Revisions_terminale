/* =====================================================================
   COUCHE DE MOUVEMENT — « le stylo rouge corrige sous tes yeux »
   A. ouvrir une fiche : chaque faute se fait barrer à la main, puis la
      correction s'écrit, paire après paire
   B. le quiz : une coche se trace sur la bonne réponse, la mauvaise est
      entourée à l'encre rouge ; en fin de série, la note est entourée
   C. la lecture : un trait d'encre s'écrit sous la barre d'onglets
   D. changer d'onglet fait arriver les fiches ; le filet du titre se trace
   Script maintenu à part de index.html. Il ne réécrit aucune fonction du
   site : il écoute les gestes et observe le DOM. Il ne cache jamais rien.
   Aucune persistance.
   ===================================================================== */
(function(){
"use strict";
var R = document.documentElement;
var mq = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
function calme(){ return !!(mq && mq.matches); }
if(!calme()) R.classList.add("mo");
if(mq && mq.addEventListener){ mq.addEventListener("change", function(){ R.classList.toggle("mo", !calme()); }); }
var NS = "http://www.w3.org/2000/svg";

function rejouer(el, classe, ms){
  el.classList.remove(classe); void el.offsetWidth; el.classList.add(classe);
  clearTimeout(el["_mo" + classe]);
  el["_mo" + classe] = setTimeout(function(){ el.classList.remove(classe); }, ms);
}

/* ---------- A. une fiche s'ouvre ---------- */
function corriger(card){
  if(calme()) return;
  var n = 0;
  [].forEach.call(card.querySelectorAll(".pairs"), function(ul){
    [].forEach.call(ul.children, function(li, i){ li.style.setProperty("--k", n + Math.floor(i / 2)); });
    n += Math.ceil(ul.children.length / 2);
  });
  rejouer(card, "mo-ouvre", 900);
  if(n) rejouer(card, "mo-corrige", 600 + Math.min(n, 14) * 320 + 700);
}
/* l'ouverture passe par la classe collapsed retirée : on l'observe plutôt que de réécrire le geste */
var cartes = document.querySelectorAll("section.card");
var oc = new MutationObserver(function(ms){
  var ouvertes = [];
  ms.forEach(function(m){
    var c = m.target;
    var avant = (m.oldValue || "").indexOf("collapsed") >= 0, apres = c.classList.contains("collapsed");
    if(avant && !apres && !c.classList.contains("hidden-by-search") && !recherche) ouvertes.push(c);
  });
  /* « tout déplier » ouvre tout d'un coup : on ne rejoue la correction que sur les fiches à l'écran */
  if(ouvertes.length > 1) ouvertes = ouvertes.filter(function(c){ var r = c.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; });
  ouvertes.forEach(corriger);
});
[].forEach.call(cartes, function(c){ oc.observe(c, {attributes:true, attributeFilter:["class"], attributeOldValue:true}); });
/* une recherche déplie les fiches trouvées : ce n'est pas un geste d'ouverture */
var recherche = false;
var si = document.getElementById("searchInput");
if(si) si.addEventListener("input", function(){ recherche = si.value.trim().length >= 2; });

/* ---------- B. le quiz ---------- */
function marque(btn, type){
  var s = document.createElementNS(NS, "svg");
  s.setAttribute("class", "mo-marque " + type);
  s.setAttribute("aria-hidden", "true");
  var forme;
  if(type === "mo-coche"){
    s.setAttribute("viewBox", "0 0 26 22");
    forme = document.createElementNS(NS, "path");
    forme.setAttribute("d", "M3 12.5 C5.5 14 7.5 16.5 9.5 19.5 C12.5 12 17.5 6 23.5 2.5");
  } else {
    /* l'ellipse est construite aux dimensions réelles, en pixels : sa longueur mesurée
       est bien celle qui se trace */
    var W = btn.offsetWidth + (type === "mo-note" ? 32 : 24), H = btn.offsetHeight + (type === "mo-note" ? 22 : 14);
    s.setAttribute("viewBox", "0 0 " + W + " " + H);
    /* une boucle de stylo : bords arrondis qui épousent tout le bouton, et un trait qui
       dépasse son point de départ, comme quand on entoure à la main */
    var r = Math.max(4, H / 2 - 2.5), g = 2.5, d = W - 2.5;
    forme = document.createElementNS(NS, "path");
    forme.setAttribute("d", "M" + (g + r + 8) + "," + (g + 1.2) + " L" + (d - r) + "," + g
      + " A" + r + "," + r + " 0 0 1 " + d + "," + (H / 2) + " A" + r + "," + r + " 0 0 1 " + (d - r) + "," + (H - g)
      + " L" + (g + r) + "," + (H - g - .8) + " A" + r + "," + r + " 0 0 1 " + g + "," + (H / 2 + .6) + " A" + r + "," + r + " 0 0 1 " + (g + r + 2) + "," + (g + .4)
      + " L" + (g + r + Math.min(60, W * .18)) + "," + (g + 2.6));
    forme.setAttribute("transform", "rotate(-.5 " + W / 2 + " " + H / 2 + ")");
  }
  s.appendChild(forme);
  btn.appendChild(s);
  try{ forme.style.setProperty("--l", Math.ceil(forme.getTotalLength()) + 2); }catch(e){}
  return s;
}
document.addEventListener("click", function(ev){
  var b = ev.target.closest ? ev.target.closest(".opts button") : null;
  if(!b) return;
  /* le site a déjà corrigé dans son propre écouteur : on lit le verdict qu'il a posé */
  requestAnimationFrame(function(){
    var opts = b.closest(".opts");
    if(!opts || opts._mo) return;
    opts._mo = true;
    var juste = opts.querySelector("button.good");
    if(juste && !juste.querySelector(".mo-coche")) marque(juste, "mo-coche");
    if(b.classList.contains("bad")){
      marque(b, "mo-cercle");
      if(!calme()) rejouer(b, "mo-secoue", 450);
    }
    note();
  });
});
var score = document.getElementById("quizScore");
function note(){
  if(!score) return;
  var vieille = score.querySelector(".mo-note");
  if(/terminée/.test(score.textContent)){
    if(!vieille) marque(score, "mo-note");
  } else if(vieille) vieille.remove();
}
/* une nouvelle série recrée les questions et réécrit le score : l'ellipse partirait avec */
if(score) new MutationObserver(function(){
  if(score.querySelector(".mo-note") || !/terminée/.test(score.textContent)) return;
  marque(score, "mo-note");
}).observe(score, {childList:true, characterData:true, subtree:true});

/* ---------- C. le trait d'encre de la lecture ---------- */
var encre = document.createElement("div");
encre.id = "mo-encre"; encre.setAttribute("aria-hidden", "true");
encre.innerHTML = '<i class="e-trait"></i><span class="e-plume"><svg viewBox="0 0 16 16" fill="currentColor"><path d="M1.5 14.5 L3 10 L11.5 1.5 L14.5 4.5 L6 13 Z" opacity=".9"/><path d="M1.5 14.5 L3 10 L6 13 Z" fill="#fff" opacity=".55"/></svg></span>';
document.body.appendChild(encre);
var barre = document.querySelector(".bar"), tick = false, arret = 0;
function lecture(){
  tick = false;
  var h = R.scrollHeight - innerHeight;
  if(h < 400){ encre.classList.remove("on"); return; }
  var hb = barre ? Math.max(0, Math.round(barre.getBoundingClientRect().bottom)) : 0;
  encre.style.setProperty("--haut", (hb - 1) + "px");
  encre.style.setProperty("--p", Math.max(0, Math.min(1, scrollY / h)).toFixed(4));
  encre.classList.add("on");
  /* la plume s'agite tant qu'on défile, puis se pose */
  encre.classList.add("ecrit");
  clearTimeout(arret); arret = setTimeout(function(){ encre.classList.remove("ecrit"); }, 260);
}
addEventListener("scroll", function(){ if(!tick){ tick = true; requestAnimationFrame(lecture); } }, {passive:true});
addEventListener("resize", lecture);

/* ---------- D. onglets et titre ---------- */
var tabbar = document.getElementById("tabbar");
if(tabbar) tabbar.addEventListener("click", function(ev){
  var t = ev.target.closest ? ev.target.closest("button[data-tab]") : null;
  if(!t || calme()) return;
  requestAnimationFrame(function(){
    var p = document.getElementById(t.dataset.tab);
    if(p) rejouer(p, "mo-arrive", 900);
    lecture();
  });
});
var filet = document.querySelector(".filet-titre");
if(filet && !calme()) rejouer(filet, "mo-trace", 1600);

/* ---------- E. changer d'écran sans coupure (20/12/2026) ----------
   Les gestes qui changent tout l'écran (onglet, thème, nouvelle série du quiz, tout
   déplier / replier) sont rejoués dans une transition de vue : l'ancienne page glisse et
   s'efface, la nouvelle arrive du côté de l'onglet choisi ; le thème nuit / jour s'étend
   en cercle depuis son bouton. Le retour en haut se fait pendant la saisie, d'un coup. */
var passe = false, enVT = false;
/* petit fondu d'opacité, permis en mode calme (l'API Web Animations n'est pas touchée par html.leger) */
function fondre(el, sortie, ms){
  if(!el || !el.animate) return null;
  try{ return el.animate(sortie ? [{opacity:1}, {opacity:0}] : [{opacity:0}, {opacity:1}], {duration:ms || 180, easing:sortie ? "ease-in" : "ease-out", fill:sortie ? "forwards" : "none"}); }catch(e){ return null; }
}
function sous(fn){ passe = true; try{ fn(); } finally { passe = false; } }
function vt(fn, type, ms){
  if(enVT){ sous(fn); return; }
  /* mode léger, « réduire les animations » ou navigateur sans transition de vue :
     jamais de coupure, un fondu court (LEGER.fondu, outils/leger) */
  if(calme() || !document.startViewTransition){
    if(document.hidden || !window.LEGER || !LEGER.fondu){ sous(fn); return; }
    var f = LEGER.fondu(function(){ R.style.scrollBehavior = "auto"; sous(fn); }, {el:document.querySelector("main") || document.body});
    var fin0 = function(){ enVT = false; R.style.scrollBehavior = ""; };
    if(f){ enVT = true; f.finished.then(fin0, fin0); } else fin0();
    return;
  }
  enVT = true;
  R.setAttribute("data-mo-vt", type);
  /* la nouvelle page est saisie telle qu'elle sera : sans les transitions de couleur du thème */
  R.classList.add("mo-vt-net");
  var t;
  try{
    t = document.startViewTransition(function(){
      R.style.scrollBehavior = "auto";
      passe = true;
      try{ fn(); } finally { passe = false; }
      if(ms) return new Promise(function(ok){ setTimeout(ok, ms); });
    });
  }catch(e){ enVT = false; R.removeAttribute("data-mo-vt"); R.classList.remove("mo-vt-net"); fn(); return; }
  var net = function(){ R.style.scrollBehavior = ""; R.classList.remove("mo-vt-net"); }, fin = function(){ enVT = false; R.removeAttribute("data-mo-vt"); };
  t.ready.then(net, net);
  t.finished.then(fin, fin);
}
document.addEventListener("click", function(ev){
  if(passe || enVT || !ev.target.closest) return;
  var b = ev.target.closest("#tabbar button[data-tab], #themeToggle, #quizRestart, .panel-tools button");
  if(!b || b.classList.contains("active")) return;
  ev.preventDefault(); ev.stopImmediatePropagation();
  var type = "fondu";
  if(b.closest("#tabbar")){
    var l = [].slice.call(tabbar.querySelectorAll("button[data-tab]")), avant = l.indexOf(tabbar.querySelector("button.active"));
    R.style.setProperty("--mo-vs", l.indexOf(b) < avant ? "-1" : "1");
    type = "onglet";
  } else if(b.id === "themeToggle"){
    var r = b.getBoundingClientRect();
    R.style.setProperty("--mo-vx", (r.left + r.width / 2) + "px");
    R.style.setProperty("--mo-vy", (r.top + r.height / 2) + "px");
    type = "theme";
  }
  vt(function(){ b.click(); }, type, b.closest("#tabbar") ? 16 : 0);
}, true);
var qs = document.getElementById("quizSelect");
if(qs) document.addEventListener("change", function(ev){
  if(passe || enVT || ev.target !== qs) return;
  ev.stopImmediatePropagation();
  vt(function(){ qs.dispatchEvent(new Event("change")); }, "fondu", 0);
}, true);

/* lien direct vers une fiche (#id) : l'onglet change dans la même transition ;
   écouté en capture, donc avant le site */
addEventListener("hashchange", function(e){
  if(passe || enVT) return;
  e.stopImmediatePropagation();
  vt(function(){ dispatchEvent(new HashChangeEvent("hashchange", {oldURL:e.oldURL, newURL:e.newURL})); }, "fondu", 70);
}, true);
/* la recherche commence ou s'efface : les fiches affichées se fondent (tous les modes, opacité seule) */
var etat = document.getElementById("searchStatus");
if(etat){
  var cherche = etat.classList.contains("show");
  new MutationObserver(function(){
    var c = etat.classList.contains("show");
    if(c === cherche) return;
    cherche = c;
    var k = 0;
    [].forEach.call(document.querySelectorAll(".panel.active > .card:not(.hidden-by-search)"), function(x){
      if(k > 14) return;
      var r = x.getBoundingClientRect();
      if(r.bottom < 0 || r.top > innerHeight) return;
      k++;
      if(calme()) fondre(x, false, 200);
      else if(x.animate) x.animate([{opacity:0, transform:"translateY(14px)"}, {opacity:1, transform:"none"}], {duration:380, delay:k * 30, easing:"cubic-bezier(.2,.8,.2,1)", fill:"backwards"});
    });
  }).observe(etat, {attributes:true, attributeFilter:["class"]});
}

/* ---------- F. une fiche se déplie et se replie en glissant ----------
   La hauteur suit : le texte d'en dessous descend ou remonte au lieu de sauter.
   À la fermeture, la fiche se replie d'abord, puis le geste du site est rejoué. */
var replie = false;
function hauteurFermee(c){
  c.classList.add("collapsed"); var h = c.offsetHeight; c.classList.remove("collapsed"); return h;
}
function glisse(c, de, a, ms, apres){
  c.style.overflow = "hidden";
  var an = c.animate([{height:de + "px"}, {height:a + "px"}], {duration:ms, easing:"cubic-bezier(.3,.7,.2,1)"});
  an.onfinish = an.oncancel = function(){ c.style.overflow = ""; if(apres) apres(); };
}
/* mode calme : la fiche se fond en s'ouvrant, son contenu s'efface avant qu'elle se replie */
function gesteCalme(ev){
  if(replie || !calme() || !ev.target.closest) return;
  if(ev.type === "keydown" && ev.key !== "Enter" && ev.key !== " ") return;
  var h2 = ev.target.closest("section.card > h2[role=button]");
  if(!h2) return;
  var c = h2.parentNode, kids = [].filter.call(c.children, function(k){ return k !== h2; });
  if(c.classList.contains("collapsed")){
    requestAnimationFrame(function(){ if(!c.classList.contains("collapsed")) kids.forEach(function(k){ fondre(k, false, 200); }); });
    return;
  }
  ev.preventDefault(); ev.stopImmediatePropagation();
  if(c._moReplie) return;
  c._moReplie = true;
  var an = kids.map(function(k){ return fondre(k, true, 150); }), a = an.filter(Boolean)[0];
  var apres = function(){
    c._moReplie = false;
    replie = true;
    try{ if(ev.type === "keydown") h2.dispatchEvent(new KeyboardEvent("keydown", {key:ev.key, bubbles:true})); else h2.click(); }
    finally { replie = false; }
    an.forEach(function(x){ if(x) x.cancel(); });
  };
  if(a) a.onfinish = apres; else apres();
}
document.addEventListener("click", gesteCalme, true);
document.addEventListener("keydown", gesteCalme, true);
function geste(ev){
  if(replie || calme() || !ev.target.closest) return;
  if(ev.type === "keydown" && ev.key !== "Enter" && ev.key !== " ") return;
  var h2 = ev.target.closest("section.card > h2[role=button]");
  if(!h2) return;
  var c = h2.parentNode;
  if(c.classList.contains("collapsed")){
    /* ouverture : le site déplie, la hauteur part de celle de la fiche fermée */
    var de = c.offsetHeight;
    requestAnimationFrame(function(){ if(!c.classList.contains("collapsed")) glisse(c, de, c.offsetHeight, Math.min(460, 260 + c.offsetHeight * .06)); });
    return;
  }
  ev.preventDefault(); ev.stopImmediatePropagation();
  if(c._moReplie) return;
  c._moReplie = true;
  var h = c.offsetHeight, f = hauteurFermee(c);
  [].forEach.call(c.children, function(k){ if(k !== h2) k.animate([{opacity:1}, {opacity:0}], {duration:160, fill:"forwards"}); });
  glisse(c, h, f, Math.min(380, 220 + h * .04), function(){
    c._moReplie = false;
    [].forEach.call(c.children, function(k){ k.getAnimations().forEach(function(a){ if(a.effect && a.effect.getComputedTiming().fill === "forwards") a.cancel(); }); });
    replie = true;
    try{ if(ev.type === "keydown") h2.dispatchEvent(new KeyboardEvent("keydown", {key:ev.key, bubbles:true})); else h2.click(); }
    finally { replie = false; }
  });
}
document.addEventListener("click", geste, true);
document.addEventListener("keydown", geste, true);

lecture();
window.MO = {estCalme:calme};
})();
