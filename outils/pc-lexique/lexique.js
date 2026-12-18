/* LEXIQUE — repérage des termes dans le texte et bulle de définition, sur le modèle du glossaire de la SVT.
   Données : LEXIQUE_PC (id → {m: mot, f: formes, d: définition, p: où ça intervient, a: attention, v: voir aussi,
   c: chapitre de la définition, s: chapitres où le terme est repéré, k: parties où il est repéré, x: motif du texte qui suit qui exclut le repérage}).
   Deux premières occurrences de chaque terme par chapitre, dans les rappels, le cours et le TP ;
   jamais dans un titre, une formule, un schéma, un schéma interactif ni un bouton. */
(function(){
  if(typeof LEXIQUE_PC !== "object") return;
  var L = LEXIQUE_PC, RE = null, MAP = {};
  var PARTIES = /(?:^|-)(rappels|cours|tp)$/;
  var SAUTER = "h1,h2,h3,h4,h5,h6,summary,figure,figcaption,button,a,label,svg,math,code,pre,script,style,input,select,textarea,iframe,sub,sup," +
    ".gl,.glpop,.pills,.tabnav,.som,.isch,.sim,[data-anim],[data-schema],.fx,.fx-eq,.grand-eq,.formule,.eq,.ch,.al,.frac,.video-c,.qcm-serie,.t,.lvl,.cap";
  function norm(s){ return s.toLowerCase().replace(/[\u2019]/g, "'").replace(/[\s\u00a0\u202f]+/g, " ").trim(); }
  function motif(){
    var formes = [];
    for(var id in L) L[id].f.forEach(function(f){ formes.push([f, id]); });
    formes.sort(function(a, b){ return b[0].length - a[0].length; });
    var alts = formes.map(function(x){
      MAP[norm(x[0])] = x[1];
      return x[0].replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/'/g, "['\u2019]").replace(/ /g, "[\\s\\u00a0\\u202f]+");
    });
    var src = "(" + alts.join("|") + ")";
    try { return new RegExp("(^|[^\\p{L}\\p{N}\\-])" + src + "(?![\\p{L}\\p{N}\\-])", "giu"); }
    catch(e){ return new RegExp("(^|[^A-Za-z\u00C0-\u024F0-9\\-])" + src + "(?![A-Za-z\u00C0-\u024F0-9\\-])", "gi"); }
  }
  function marquer(page){
    if(!page || page.dataset.lexique) return;
    page.dataset.lexique = "1";
    var ch = page.id.replace("page-", "");
    if(!/^ch\d+$/.test(ch)) return;
    if(!RE) RE = motif();
    var compte = {};
    [].forEach.call(page.querySelectorAll("section.part"), function(part){
      var m = PARTIES.exec(part.id);
      if(!m) return;
      var genre = m[1];
      var w = document.createTreeWalker(part, NodeFilter.SHOW_TEXT, {
        acceptNode: function(n){
          if(!n.nodeValue || n.nodeValue.length < 3 || !/\S/.test(n.nodeValue)) return NodeFilter.FILTER_REJECT;
          return n.parentElement && n.parentElement.closest(SAUTER) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT;
        }
      });
      var noeuds = [];
      while(w.nextNode()) noeuds.push(w.currentNode);
      noeuds.forEach(function(node){
        var txt = node.nodeValue, frag = null, dernier = 0, r;
        RE.lastIndex = 0;
        while((r = RE.exec(txt)) !== null){
          var mot = r[2], debut = r.index + r[1].length, id = MAP[norm(mot)], e = id && L[id];
          if(!e) continue;
          if(e.s && e.s.indexOf(ch) < 0) continue;
          if(e.k && e.k.indexOf(genre) < 0) continue;
          if(e.x && new RegExp(e.x).test(txt.slice(debut + mot.length))) continue;
          compte[id] = (compte[id] || 0) + 1;
          if(compte[id] > 2) continue;
          frag = frag || document.createDocumentFragment();
          if(debut > dernier) frag.appendChild(document.createTextNode(txt.slice(dernier, debut)));
          var sp = document.createElement("span");
          sp.className = "gl"; sp.dataset.g = id; sp.textContent = mot;
          frag.appendChild(sp);
          dernier = debut + mot.length;
        }
        if(frag){
          if(dernier < txt.length) frag.appendChild(document.createTextNode(txt.slice(dernier)));
          node.parentNode.replaceChild(frag, node);
        }
      });
    });
  }

  /* bulle */
  var pop = document.createElement("div");
  pop.className = "glpop"; pop.id = "glpop";
  pop.setAttribute("role", "dialog"); pop.setAttribute("aria-label", "Définition");
  document.body.appendChild(pop);
  var ancre = null, fixe = false, tmr = null;
  function symbole(ch){
    var a = document.querySelector('#page-accueil a.chap-link[onclick*="\'' + ch + '\'"] .sym');
    return a ? a.textContent.trim() : "";
  }
  function contenu(id){
    var e = L[id], n = e.c.replace("ch", ""), sym = symbole(e.c);
    var h = '<button class="glclose" type="button" aria-label="Fermer">&times;</button>';
    h += '<div class="gltete">' + (sym ? '<span class="gl-at" aria-hidden="true">' + sym + "</span>" : "") +
      '<span class="gl-ch">Chapitre ' + n + "</span></div>";
    h += '<div class="glmot">' + e.m + "</div>";
    h += '<div class="gldef"><span class="lbl">Définition</span>' + e.d + "</div>";
    if(e.p) h += '<div class="glplace"><span class="lbl">Où ça intervient</span>' + e.p + "</div>";
    if(e.a) h += '<div class="glpiege"><span class="lbl">Attention</span>' + e.a + "</div>";
    var v = (e.v || []).filter(function(x){ return L[x]; });
    if(v.length) h += '<div class="glsec"><span class="lbl">Voir aussi</span><div class="glvoir">' +
      v.map(function(x){ return '<button type="button" data-v="' + x + '">' + L[x].m + "</button>"; }).join("") + "</div></div>";
    return h;
  }
  function placer(){
    if(!ancre || !pop.classList.contains("on")) return;
    var h = document.querySelector("header"), nav = document.querySelector(".page.on .pills");
    var haut = Math.max(h ? h.getBoundingClientRect().bottom : 0, nav ? nav.getBoundingClientRect().bottom : 0) + 10;
    var r = ancre.getBoundingClientRect(), vw = innerWidth, vh = innerHeight;
    var dessous = (vh - r.bottom - 22) >= (r.top - haut - 12);
    pop.style.maxHeight = Math.min(430, Math.max(160, dessous ? vh - r.bottom - 22 : r.top - haut - 12)) + "px";
    var w = pop.offsetWidth, hp = pop.offsetHeight;
    var left = Math.min(Math.max(12, r.left + r.width / 2 - w / 2), Math.max(12, vw - w - 12));
    var top = dessous ? r.bottom + 10 : Math.max(haut, r.top - 10 - hp);
    pop.style.left = left + "px"; pop.style.top = top + "px";
    pop.style.setProperty("--cx", Math.min(Math.max(16, r.left + r.width / 2 - left), w - 16) + "px");
  }
  function ouvrir(id, el, fx){
    if(!L[id]) return;
    clearTimeout(tmr);
    pop.innerHTML = contenu(id);
    pop.scrollTop = 0;
    if(el) ancre = el;
    fixe = !!fx || fixe;
    [].forEach.call(document.querySelectorAll(".gl.act"), function(x){ x.classList.remove("act"); });
    if(ancre) ancre.classList.add("act");
    pop.classList.add("on");
    placer();
    pop.querySelector(".glclose").onclick = fermer;
    [].forEach.call(pop.querySelectorAll(".glvoir button"), function(b){
      b.onclick = function(ev){ ev.stopPropagation(); ouvrir(b.dataset.v, ancre, true); };
    });
  }
  function fermer(){
    clearTimeout(tmr); fixe = false; ancre = null;
    pop.classList.remove("on");
    [].forEach.call(document.querySelectorAll(".gl.act"), function(x){ x.classList.remove("act"); });
  }
  var FIN = matchMedia("(hover:hover) and (pointer:fine)").matches;
  document.addEventListener("mouseover", function(ev){
    if(!FIN || !ev.target.closest) return;
    var t = ev.target.closest(".gl");
    if(t){ clearTimeout(tmr); tmr = setTimeout(function(){ ouvrir(t.dataset.g, t, false); }, 180); return; }
    if(ev.target.closest("#glpop")) clearTimeout(tmr);
  });
  document.addEventListener("mouseout", function(ev){
    if(!FIN || !ev.target.closest) return;
    if(ev.target.closest(".gl") || ev.target.closest("#glpop")){
      clearTimeout(tmr); tmr = setTimeout(function(){ if(!fixe) fermer(); }, 220);
    }
  });
  document.addEventListener("click", function(ev){
    if(!ev.target.closest) return;
    var t = ev.target.closest(".gl");
    if(t){ ev.stopPropagation(); ouvrir(t.dataset.g, t, true); return; }
    if(!ev.target.closest("#glpop")) fermer();
  });
  document.addEventListener("keydown", function(e){ if(e.key === "Escape") fermer(); });
  addEventListener("scroll", function(){ if(fixe) placer(); else fermer(); }, {passive:true});
  addEventListener("resize", placer);

  /* repérage à la première ouverture d'un chapitre */
  var go0 = window.go;
  if(typeof go0 === "function"){
    window.go = function(id){
      fermer();
      try { marquer(document.getElementById("page-" + id)); } catch(e){}
      return go0.apply(this, arguments);
    };
  }
  try { marquer(document.querySelector(".page.on")); } catch(e){}
})();
