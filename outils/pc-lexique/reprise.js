/* QCM EXPRESS — reprise sur l'appareil, comme le QCM de la DNL.
   Chaque question est repérée par son chapitre et une empreinte de son énoncé ; on garde l'ordre (tiré au hasard)
   de ses propositions et la proposition choisie. Clé localStorage « pc-quiz » : {v:1, q:{"ch1:1a2b3c4d": {o:[2,0,3,1], c:0}}}.
   « Recommencer la série » efface la série et tire un nouvel ordre. Sans stockage, tout marche, sans reprise. */
(function(){
  var CLE = "pc-quiz", etat = {v:1, q:{}};
  try { var lu = JSON.parse(localStorage.getItem(CLE) || "null"); if(lu && lu.q) etat = lu; } catch(e){}
  function ecrire(){ try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch(e){} }
  function empreinte(s){
    var h = 0x811c9dc5;
    for(var i = 0; i < s.length; i++){ h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
    return ("0000000" + h.toString(16)).slice(-8);
  }
  function cle(exo){
    var page = exo.closest(".page"), q = exo.querySelector(".q");
    var t = (q ? q.textContent : "").replace(/^\s*\d+\s*[.)]\s*/, "").replace(/[\s\u00a0\u202f]+/g, " ").trim();
    return (page ? page.id.replace("page-", "") : "") + ":" + empreinte(t);
  }
  function melange(n){
    var o = [], i, j, x;
    for(i = 0; i < n; i++) o.push(i);
    for(i = n - 1; i > 0; i--){ j = Math.floor(Math.random() * (i + 1)); x = o[i]; o[i] = o[j]; o[j] = x; }
    return o;
  }
  function valide(o, n){
    if(!o || o.length !== n) return false;
    var vu = {};
    for(var i = 0; i < n; i++){ if(typeof o[i] !== "number" || o[i] < 0 || o[i] >= n || vu[o[i]]) return false; vu[o[i]] = 1; }
    return true;
  }
  function boutons(exo){ return [].slice.call(exo.querySelectorAll(".qcm-opt")); }
  function ranger(exo, o){
    var b = boutons(exo).sort(function(x, y){ return x.dataset.i - y.dataset.i; });
    var exp = exo.querySelector(".qcm-exp");
    o.forEach(function(k){ exo.insertBefore(b[k], exp); });
  }
  function afficher(exo, c){
    var b = boutons(exo), choisi = null;
    b.forEach(function(x){ if(+x.dataset.i === c) choisi = x; });
    if(!choisi) return false;
    exo.dataset.fait = "1"; exo.dataset.mo = "1"; exo.dataset.pcq = "1";
    choisi.classList.add("choisi");
    b.forEach(function(x){
      if(x.getAttribute("data-r") === "1") x.classList.add("bon");
      else if(x === choisi) x.classList.add("faux");
      x.disabled = true;
    });
    var e = exo.querySelector(".qcm-exp"); if(e) e.classList.add("vu");
    return true;
  }
  function preparer(exo, neuf){
    var k = cle(exo), b = boutons(exo), s = neuf ? null : etat.q[k];
    b.forEach(function(x, i){ if(x.dataset.i === undefined) x.dataset.i = i; });
    if(!s || !valide(s.o, b.length)){ s = {o: melange(b.length)}; etat.q[k] = s; }
    ranger(exo, s.o);
    if(typeof s.c === "number" && !afficher(exo, s.c)) delete s.c;
  }

  var series = [].slice.call(document.querySelectorAll(".qcm-serie"));
  series.forEach(function(serie){
    var exos = [].filter.call(serie.querySelectorAll(".exo"), function(e){ return e.querySelector(".qcm-opt"); });
    exos.forEach(function(exo){ preparer(exo, false); });
    if(typeof majScore === "function") majScore(serie);
    /* couche de mouvement : les raies des questions déjà faites */
    var m = serie._mo;
    if(m && m.exos) m.exos.forEach(function(e, i){
      if(!e.dataset.pcq || !m.raies.children[i]) return;
      m.raies.children[i].classList.add(e.querySelector(".qcm-opt.faux") ? "ab" : "em");
    });
  });
  ecrire();

  /* une réponse donnée est gardée (le gestionnaire du bouton a déjà marqué la question) */
  document.addEventListener("click", function(ev){
    var opt = ev.target.closest ? ev.target.closest(".qcm-opt") : null;
    if(!opt) return;
    var exo = opt.closest(".exo");
    if(!exo || !exo.dataset.fait || exo.dataset.pcq || opt.dataset.i === undefined) return;
    exo.dataset.pcq = "1";
    var k = cle(exo);
    etat.q[k] = etat.q[k] || {o: boutons(exo).map(function(x){ return +x.dataset.i; })};
    etat.q[k].c = +opt.dataset.i;
    ecrire();
  });

  /* « Recommencer la série » : la série repart d'un nouvel ordre */
  var reset0 = window.qcmReset;
  if(typeof reset0 === "function"){
    window.qcmReset = function(btn){
      var serie = btn && btn.closest ? btn.closest(".qcm-serie") : null;
      var r = reset0.apply(this, arguments);
      if(serie){
        [].forEach.call(serie.querySelectorAll(".exo"), function(exo){
          if(!exo.querySelector(".qcm-opt")) return;
          delete exo.dataset.pcq;
          preparer(exo, true);
        });
        ecrire();
      }
      return r;
    };
  }
})();
