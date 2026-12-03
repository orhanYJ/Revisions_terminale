  /* ============================================================
     APPLI À PART (par-coeur/) : la dose du jour, toutes matières réunies.
     Ce bloc est inséré dans le moteur par outils/par-coeur/appli.py (absent des sites).
     Il réutilise tout le moteur (progression, exercices, bilan) et remplace l'accueil.
     APPLI = { sources, matieres: [{ id, nom, court, etiquette, g, sites, url, total }], epreuve: "AAAA-MM-JJ" }
     ============================================================ */
  var MATS = APPLI.matieres, MATI = {}, MAT_DE = {};
  MATS.forEach(function (m) { MATI[m.id] = m; m.sites.forEach(function (s) { MAT_DE[s] = m; }); });
  var DOSES = [10, 15, 20, 25, 30];

  /* ---------- « Mon parcours » : les deux spécialités et la section (etat.parcours, synchronisé comme un réglage) ----------
     Matières : g = "spe" (spécialité, montrée si elle est choisie), "commun" (tout le monde), "gb" (section internationale
     britannique : DNL et ACL en anglais). Section espagnole : spécialités et philo seulement (pas d'ACL anglais). Sans parcours, tout est montré. */
  var SECTIONS = [
    ["gb", "Section internationale britannique", "DNL histoire-géo en anglais et ACL"],
    ["es", "Section internationale espagnole", "tes spécialités et la philo"],
    ["aucune", "Pas de section internationale", "tes spécialités et la philo"]
  ];
  function parcours() { var p = etat.parcours; return p && p.section && Array.isArray(p.specs) ? p : null; }
  function visible(m) {
    var p = parcours();
    if (!p) return true;
    if (m.g === "spe") return p.specs.indexOf(m.id) >= 0;
    if (m.g === "gb") return p.section === "gb";
    return true;
  }
  function VIS() { return MATS.filter(visible); }
  var brouillon = null;   /* choix en cours dans l'éditeur du parcours, avant « Enregistrer » */
  function parcoursDevine() {   /* première fois : les spécialités et la section déjà travaillées */
    var sp = MATS.filter(function (m) { return m.g === "spe" && stats(m).vues; }).sort(function (a, b) { return stats(b).vues - stats(a).vues; }).slice(0, 2).map(function (m) { return m.id; });
    var gb = MATS.some(function (m) { return m.g === "gb" && stats(m).vues; });
    return { specs: sp, section: gb ? "gb" : "" };
  }
  function parcoursHTML(premiere) {
    var b = brouillon || (brouillon = parcours() ? { specs: parcours().specs.slice(), section: parcours().section } : parcoursDevine());
    var ok = b.section && b.specs.length <= 2;
    return '<div class="parcours' + (premiere ? ' premiere' : '') + '">' +
      (premiere ? '<p>Choisis tes deux spécialités et ta section : l\'appli ne te proposera que tes matières. Tu pourras changer quand tu veux.</p>' : '') +
      '<div class="champ">Mes spécialités<small>Deux au plus. La tienne n\'est pas dans la liste ? Coche seulement celle qui y est.</small><div class="pc-specs">' +
      MATS.filter(function (m) { return m.g === "spe"; }).map(function (m) {
        var on = b.specs.indexOf(m.id) >= 0;
        return '<button class="pc-spe' + (on ? ' on' : '') + '" data-a="pc-spe" data-m="' + esc(m.id) + '" aria-pressed="' + on + '" data-s="' + esc(m.sites[0]) + '">' +
          '<span class="medaille" data-s="' + esc(m.sites[0]) + '">' + masc(m, on ? "joie" : "dort", 30) + '</span>' + esc(m.nom) + '</button>';
      }).join("") + '</div></div>' +
      '<div class="champ">Ma section<div class="pc-sections" role="radiogroup" aria-label="Section">' + SECTIONS.map(function (s) {
        var on = b.section === s[0];
        return '<button role="radio" aria-checked="' + on + '" class="pc-sec' + (on ? ' on' : '') + '" data-a="pc-sec" data-v="' + s[0] + '"><b>' + esc(s[1]) + '</b><small>' + esc(s[2]) + '</small></button>';
      }).join("") + '</div></div>' +
      '<div class="ligne-btn"><button class="btn acc petit" data-a="pc-ok"' + (ok ? '' : ' disabled') + '>Enregistrer mon parcours</button></div></div>';
  }
  /* durée estimée de chaque exercice (secondes), remplacée par la moyenne mesurée (etat.durees, voir chrono) */
  var DUREE = { decouvre: 14, qcm: 11, rappel: 12, tape: 18, trous: 26, points: 35, ordre: 30, relier: 35 };
  function duree(t) { var d = etat.durees && etat.durees[t]; return Math.max(5, Math.min(120, typeof d === "number" ? d : (DUREE[t] || 15))); }
  function dose() { var d = +etat.dose; return DOSES.indexOf(d) >= 0 ? d : 15; }
  function faitSec() { return (etat.temps && etat.temps[aujourdhui()]) || 0; }
  function minutes(s) { return Math.round(s / 60); }
  function dateEpreuve() { return /^\d{4}-\d{2}-\d{2}$/.test(etat.epreuve || "") ? etat.epreuve : APPLI.epreuve; }
  function joursAvant() { var p = dateEpreuve().split("-"); return Math.floor(Date.UTC(+p[0], +p[1] - 1, +p[2]) / 864e5) - aujourdhui(); }

  /* ---------- ce que dit la progression enregistrée, matière par matière (sans charger les cartes) ---------- */
  function stats(m) {
    var d = aujourdhui(), st = { dues: 0, retard: 0, retardJ: 0, vues: 0, ok: 0, ko: 0, tmax: 0, dernier: null };
    for (var id in etat.cartes) {
      if (m.sites.indexOf(siteDe(id)) < 0) continue;
      var s = etat.cartes[id];
      st.vues++; st.ok += s.ok || 0; st.ko += s.ko || 0;
      if (s.t > st.tmax) st.tmax = s.t;
      if (s.b > 0 && s.due <= d) { st.dues++; if (s.due < d) { st.retard++; st.retardJ += Math.min(d - s.due, 30); } }
    }
    m.sites.forEach(function (s) { var x = etat.derniers && etat.derniers[s]; if (typeof x === "number" && (st.dernier === null || x > st.dernier)) st.dernier = x; });
    if (st.dernier === null && st.tmax) st.dernier = jourNum(new Date(st.tmax)) + DECALAGE;   /* progression d'avant la date d'activité */
    st.depuis = st.dernier === null ? null : d - st.dernier;
    st.rep = st.ok + st.ko; st.taux = st.rep ? st.ok / st.rep : null;
    st.nouvelles = Math.max(0, m.total - st.vues);
    return st;
  }
  /* priorité : des points par motif, la matière conseillée est celle qui en a le plus ; le motif le plus fort est la raison affichée.
     - cartes dues : 1 point par carte, plus 0,15 par jour de retard (au plus 30 jours par carte) ;
     - temps depuis la dernière révision : 2,2 points par jour à partir de 3 jours (au plus 30 jours) ;
     - réussite : sous 80 % (dès 12 réponses), 1,2 point par point de pourcentage manquant ;
     - cartes nouvelles : le rythme qu'il faudrait pour toutes les voir avant l'épreuve, 5 points par carte et par jour (au plus 20). */
  function priorite(m) {
    var st = stats(m), J = Math.max(7, joursAvant()), P = [];
    if (st.dues) P.push({ p: st.dues + st.retardJ * .15, t: st.retard ? pluriel(st.retard, "carte en retard", "cartes en retard") : pluriel(st.dues, "carte à revoir", "cartes à revoir") + " aujourd'hui" });
    if (st.vues && st.depuis !== null && st.depuis >= 3) P.push({ p: Math.min(st.depuis, 30) * 2.2, t: "pas révisée depuis " + pluriel(st.depuis, "jour") });
    if (st.rep >= 12 && st.taux < .8) P.push({ p: (.8 - st.taux) * 120, t: Math.round(st.taux * 100) + " % de réussite" });
    if (st.nouvelles) P.push({ p: Math.min(20, st.nouvelles / J * 5), t: pluriel(st.nouvelles, "carte", "cartes") + " à découvrir avant l'épreuve" });
    P.sort(function (a, b) { return b.p - a.p; });
    var score = P.reduce(function (a, x) { return a + x.p; }, 0);
    return { m: m, st: st, score: score, raison: P.length ? P[0].t : "à jour : rien à revoir", motifs: P };
  }
  /* conseillées : les trois premières qui ont au moins 8 points (au moins la première), et toute matière qui a
     5 cartes à revoir ou plus (des cartes dues qu'on laisse attendre s'oublient) */
  var SEUIL = 8, MAX_CONSEIL = 3, DUES_CONSEIL = 5;
  function classement() {
    var L = VIS().map(priorite).sort(function (a, b) { return b.score - a.score; });
    L.forEach(function (x, i) { x.conseil = (x.score >= SEUIL && i < MAX_CONSEIL) || (i === 0 && x.score > 0) || x.st.dues >= DUES_CONSEIL; });
    return L;
  }
  /* matières cochées : le choix fait aujourd'hui s'il y en a un, sinon les conseillées */
  function choisies(L) {
    var c = etat.choix, d = aujourdhui();
    if (c && c.j === d && c.ids) return c.ids.filter(function (id) { return MATI[id] && visible(MATI[id]); });
    return L.filter(function (x) { return x.conseil; }).map(function (x) { return x.m.id; });
  }
  /* temps qu'occuperait la matière (avant chargement) : cartes dues puis cartes nouvelles */
  function dispo(x) { return x.st.dues * (duree("qcm") + duree("rappel")) / 2 + x.st.nouvelles * (duree("decouvre") + duree("qcm") + duree("rappel")); }

  /* ---------- la dose : révisions dues d'abord (les plus en retard, en alternant les matières), puis cartes nouvelles ---------- */
  function cartesDe(m) { return CARTES.filter(function (k) { return m.sites.indexOf(k.site) >= 0; }); }
  function prochainDe(m, pris) {
    for (var i = 0; i < UNITES.length; i++) {
      var u = UNITES[i];
      if (m.sites.indexOf(u.site) < 0) continue;
      for (var j = 0; j < u.paquets.length; j++) { var p = u.paquets[j]; if (!pris[u.site + ":" + u.id + ":" + j] && !paquetFait(p)) return { p: p, cle: u.site + ":" + u.id + ":" + j }; }
    }
    return null;
  }
  function planifier(ids, budget) {
    var d = aujourdhui(), et = [], total = 0, mats = ids.map(function (id) { return MATI[id]; });
    var files = mats.map(function (m) {
      return { m: m, c: cartesDe(m).filter(function (k) { var s = etat.cartes[k.id]; return s && s.b > 0 && s.due <= d; })
        .sort(function (a, b) { return etat.cartes[a.id].due - etat.cartes[b.id].due; }) };
    });
    var dernier = null, revues = {};
    for (;;) {
      var cand = files.filter(function (f) { return f.c.length; });
      if (!cand.length) break;
      cand.sort(function (a, b) { return etat.cartes[a.c[0].id].due - etat.cartes[b.c[0].id].due; });
      var f = cand.filter(function (x) { return x.m !== dernier; })[0] || cand[0];
      var es = etapesRevue(f.c[0], "revision"), c = es.reduce(function (a, y) { return a + duree(y.k); }, 0);   /* carte difficile : QCM d'aide, puis l'étape */
      if (total + c > budget) break;
      (revues[f.m.id] = revues[f.m.id] || []).push(f.c.shift());
      et = et.concat(es); total += c; dernier = f.m;
    }
    var extra = [];
    Object.keys(revues).forEach(function (id) {
      if (revues[id].length < 6) return;
      exosGroupe(revues[id], vues(cartesDe(MATI[id]))).forEach(function (e) { var c = duree(e.k); if (total + c <= budget) { extra.push(e); total += c; } });
    });
    inserer(et, extra);
    /* cartes nouvelles : le prochain paquet de chaque matière, à tour de rôle, dans l'ordre des conseils */
    var pris = {}, ajout = 0, actives = mats.slice();
    while (actives.length && total < budget * .92) {
      var suite = [];
      actives.forEach(function (m) {
        if (total >= budget * .92) return;
        var x = prochainDe(m, pris);
        if (!x) return;
        var e = etapesApprendre(x.p), c = e.reduce(function (a, y) { return a + duree(y.k); }, 0);
        if (total + c <= budget * 1.1 || (!ajout && total + c <= budget * 1.5)) { pris[x.cle] = 1; et = et.concat(e); total += c; ajout++; suite.push(m); }
      });
      actives = suite;
    }
    return { et: et, total: total };
  }
  function commencer(budget) {
    var ids = choisies(classement());
    if (!ids.length) return;
    var sites = [];
    ids.forEach(function (id) { sites = sites.concat(MATI[id].sites); });
    patienter("Je prépare ta séance…", ids);
    chargerSites(sites, function () {
      var pl = planifier(ids, budget);
      if (!pl.et.length) { accueil(); annonce("Rien à revoir ni à découvrir dans ces matières pour l'instant."); return; }
      lancer("dose", pl.et, { budget: budget, prevu: pl.total, mats: ids });
    }, erreurAppli);
  }
  function libre() {
    var L = classement(), ids = choisies(L).filter(function (id) { return stats(MATI[id]).vues; });
    if (!ids.length) ids = VIS().filter(function (m) { return stats(m).vues; }).map(function (m) { return m.id; });
    var sites = [];
    ids.forEach(function (id) { sites = sites.concat(MATI[id].sites); });
    patienter("Je mélange tes cartes…", ids);
    chargerSites(sites, function () {
      var garde = CARTES; CARTES = CARTES.filter(function (k) { return sites.indexOf(k.site) >= 0; });
      demarrer("libre");
      CARTES = garde;
      if (!S) accueil();
    }, erreurAppli);
  }
  /* ---------- cartes difficiles des matières cochées (toutes les matières s'il y en a moins de 3) ---------- */
  function sitesDe(ids) { var s = []; ids.forEach(function (id) { s = s.concat(MATI[id].sites); }); return s; }
  function nbDifficiles(sites) { var n = 0; for (var id in etat.cartes) if (sites.indexOf(siteDe(id)) >= 0 && difficile(etat.cartes[id])) n++; return n; }
  function choixDifficiles() {
    var ids = choisies(classement()), sites = sitesDe(ids), n = nbDifficiles(sites);
    if (n < 3) { sites = sitesDe(VIS().map(function (m) { return m.id; })); n = nbDifficiles(sites); }
    return { sites: sites, n: n };
  }
  /* séance sur des cartes chargées pour l'occasion : CARTES limité aux sites voulus le temps de la préparer */
  function seanceSur(sites, texte, prep) {
    patienter(texte, MATS.filter(function (m) { return m.sites.some(function (s) { return sites.indexOf(s) >= 0; }); }).map(function (m) { return m.id; }));
    chargerSites(sites, function () {
      var garde = CARTES; CARTES = CARTES.filter(function (k) { return sites.indexOf(k.site) >= 0; });
      prep();
      CARTES = garde;
      if (!S) { accueil(); annonce("Aucune carte à revoir ici pour l'instant."); }
    }, erreurAppli);
  }
  /* ---------- un chapitre précis : une matière, puis un chapitre et ce qu'on y fait (réviser, apprendre,
     s'entraîner, un paquet). Écran à part avec une entrée d'historique : le retour du téléphone y ramène. ---------- */
  var vueChap = null;
  function ouvrirChap(id) {
    var m = MATI[id]; if (!m) return;
    if (!(history.state && history.state.apChap)) history.pushState({ apChap: 1 }, "");
    vueChap = id;
    patienter("J'ouvre les chapitres…", [id]);
    chargerSites(m.sites, function () { if (vueChap === id && !S) accueil(); }, erreurAppli);
  }
  window.addEventListener("popstate", function () {
    if (!S && vueChap && !(history.state && history.state.apChap)) { vueChap = null; accueil(); }
  });
  function chapHTML() {
    var m = MATI[vueChap], D = dues(), L = VIS();
    if (L.indexOf(m) < 0) L = [m].concat(L);
    var h = '<div class="ch-tete"><button class="rond" data-a="chap-retour" aria-label="Revenir">' + IC.retour + '</button><h2>Un chapitre précis</h2></div>' +
      '<div class="ch-mats" role="radiogroup" aria-label="Matière">' + L.map(function (x) {
        var on = x === m;
        return '<button role="radio" aria-checked="' + on + '" class="ch-m' + (on ? ' on' : '') + '" data-a="chap" data-m="' + esc(x.id) + '" data-s="' + esc(x.sites[0]) + '">' + esc(x.etiquette || x.court) + '</button>';
      }).join("") + '</div>';
    var n = 0;
    m.sites.forEach(function (s) {
      var us = UNITES.filter(function (u) { return u.site === s; });
      if (!us.length) return;
      if (m.sites.length > 1) h += '<h2 class="sec">' + esc((SOURCES.filter(function (x) { return x.site === s; })[0] || {}).nom || s) + '</h2>';
      us.forEach(function (u) { h += uniteHTML(u, D, null); n++; });
    });
    if (!n) h += '<p class="muted">Pas encore de cartes dans cette matière.</p>';
    return h;
  }
  function difficilesAppli() { var c = choixDifficiles(); seanceSur(c.sites, "Je sors tes cartes difficiles…", function () { demarrer("difficiles"); }); }

  function erreurAppli() {
    ecran.innerHTML = '<div class="vide">' + menagerie([], "dort") + '<p>Les cartes n\'ont pas pu être chargées. Vérifie la connexion, puis réessaie.</p><button class="btn acc" data-a="fermer">Revenir</button></div>';
  }
  function patienter(t, ids) {
    ecran.innerHTML = '<div class="vide attente">' + menagerie(ids, "") + '<p>' + esc(t) + '</p></div>';
  }
  /* bouton « Encore 5 minutes » du bilan */
  var APPLI_ENCORE = function () {
    var ids = (S && S.mats) || choisies(classement());
    patienter("Encore un peu…", ids);
    chargerSites([].concat.apply([], ids.map(function (id) { return MATI[id].sites; })), function () {
      var pl = planifier(ids, 300);
      if (!pl.et.length) return accueil();
      lancer("dose", pl.et, { budget: 300, prevu: pl.total, mats: ids });
    }, erreurAppli);
  };

  /* ---------- les six mascotes ---------- */
  function masc(m, humeur, taille, extra) { return bristol(humeur, taille, extra, m.sites[0]); }
  function nomMasc(m) { var x = MASC[m.sites[0]]; return x ? x.nom : m.court; }
  function menagerie(ids, humeur) {
    var L = VIS();
    if (L.length > 7) {   /* sans parcours : les matières en jeu, sinon les premières */
      var j = L.filter(function (m) { return ids.indexOf(m.id) >= 0 || stats(m).vues; });
      L = (j.length >= 3 ? j : L).slice(0, 7);
    }
    return '<div class="menagerie" aria-hidden="true">' + L.map(function (m, i) {
      var on = !ids.length || ids.indexOf(m.id) >= 0;
      return '<span class="mg' + (on ? ' on' : '') + '" style="--i:' + i + '">' + masc(m, on ? humeur : "dort", 54, "flotte") + '</span>';
    }).join("") + '</div>';
  }

  /* ---------- accueil de l'appli ---------- */
  var majBarreSite = majBarre;
  majBarre = function (enSeance) {
    if (enSeance) return majBarreSite(true);
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1);
    barre.innerHTML = '<div class="logo" aria-hidden="true">' + LOGO + '</div>' +
      '<div class="b-titre"><b>Par cœur</b><span>Toutes les matières</span></div>' +
      '<div class="pastilles"><span class="pastille" title="Série de semaines">' + IC.feu + serie() + '</span>' +
      '<span class="pastille niv" title="' + esc(titre(n)) + ' · ' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP">Niv. ' + n + '</span></div>';
  };
  var LOGO = '<svg viewBox="0 0 48 48"><rect x="9" y="11" width="26" height="31" rx="6" transform="rotate(-10 22 26)" class="lg-a"/><rect x="14" y="7" width="26" height="31" rx="6" transform="rotate(6 27 22)" class="lg-b"/>' +
    '<path class="lg-c" d="M27 31c-5-3.4-8-6.2-8-9.4 0-2.3 1.8-4 3.9-4 1.6 0 3.1.9 4.1 2.4 1-1.5 2.5-2.4 4.1-2.4 2.1 0 3.9 1.7 3.9 4 0 3.2-3 6-8 9.4z" transform="rotate(6 27 22)"/></svg>';
  ctx = function (k) {
    var m = MAT_DE[k.site];
    return '<div class="ctx"><span class="ctx-m" data-s="' + esc(k.site) + '">' + bristol("", 26, "mini", k.site) + '</span><span>' + esc(m ? m.etiquette : "") + ' · ' + esc(k.u.court) + (k.t ? ' · ' + esc(k.t) : '') + '</span></div>';
  };
  function salut() {
    var h = new Date().getHours(), pr = window.Compte && Compte.profil() ? Compte.profil().nom : "";
    return (h >= 5 && h < 18 ? "Bonjour" : "Bonsoir") + (pr ? " " + pr : "") + ".";
  }
  function anneau(fait, but) {
    var k = Math.min(1, fait / but), R = 34, L = 2 * Math.PI * R;
    return '<svg class="anneau" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="' + R + '" class="an-fond"/>' +
      '<circle cx="42" cy="42" r="' + R + '" class="an-plein" style="stroke-dasharray:' + L.toFixed(1) + ';stroke-dashoffset:' + (L * (1 - k)).toFixed(1) + '"/></svg>' +
      '<div class="an-t"><b>' + minutes(fait) + '</b><span>/ ' + minutes(but) + ' min</span></div>';
  }
  var gardeScroll = false;
  /* trois onglets en bas : « Aujourd'hui » (la dose et les matières), « Semaine » (le bilan), « Profil » (parcours, compte, réglages).
     Un onglet autre qu'« Aujourd'hui » pose une entrée d'historique : le bouton retour du téléphone y ramène. */
  var onglet = "jour", ONGLETS = [["jour", "Aujourd'hui"], ["semaine", "Semaine"], ["profil", "Profil"]];
  function changerOnglet(o) {
    if (o === onglet) { ecran.scrollTop = 0; return; }
    var dansHist = history.state && history.state.apOnglet;
    if (o === "jour") { if (dansHist) { history.back(); return; } }
    else if (dansHist) history.replaceState({ apOnglet: 1 }, "");
    else history.pushState({ apOnglet: 1 }, "");
    onglet = o; brouillon = null; accueil();
  }
  window.addEventListener("popstate", function () {
    if (!S && onglet !== "jour" && !(history.state && history.state.apOnglet)) { onglet = "jour"; accueil(); }
  });
  function navHTML() {
    return '<nav class="ap-nav" aria-label="Sections de l\'appli">' + ONGLETS.map(function (o) {
      var on = o[0] === onglet;
      return '<button class="ap-on' + (on ? ' on' : '') + '" data-a="onglet" data-v="' + o[0] + '"' + (on ? ' aria-current="page"' : '') + '>' + IC["o-" + o[0]] + '<span>' + o[1] + '</span></button>';
    }).join("") + '</nav>';
  }
  accueil = function () {
    S = null;
    voile.classList.remove("seance");
    majBarre(false);
    var L = classement(), ids = choisies(L), d = dose() * 60, fait = faitSec(), restant = d - fait, J = joursAvant();
    var premier = L.filter(function (x) { return ids.indexOf(x.m.id) >= 0; })[0] || L[0];
    var nv = 0; for (var id in etat.cartes) if (MAT_DE[siteDe(id)]) nv++;
    var budget = restant > 60 ? Math.max(restant, 240) : 300;
    var dispoS = L.filter(function (x) { return ids.indexOf(x.m.id) >= 0; }).reduce(function (a, x) { return a + dispo(x); }, 0);
    var estime = Math.min(budget, dispoS);
    /* bulle : la mascotte de la matière la plus conseillée parle */
    var bulle;
    if (!nv) bulle = salut() + " Choisis ta dose et coche tes matières ; les plus utiles sont déjà cochées.";
    else if (restant <= 60) bulle = salut() + " Dose du jour faite : " + minutes(fait) + " min.";
    else if (premier && premier.score > 0) bulle = salut() + " " + nomMasc(premier.m) + " te conseille " + premier.m.court + " en premier : " + premier.raison + ".";
    else bulle = salut() + " Tout est à jour.";
    var h = '';
    if (vueChap) h = chapHTML();
    else if (onglet === "semaine") h = semaineHTML(true);
    else if (onglet === "profil") h = profilHTML(premier);
    else {
    h += '<div class="ap-tete">' + menagerie(L.filter(function (x) { return x.conseil; }).map(function (x) { return x.m.id; }), "") +
      '<div class="ap-bulle"><span class="ap-qui" data-s="' + esc(premier ? premier.m.sites[0] : "") + '">' + (premier ? bristol("joie", 34, "mini", premier.m.sites[0]) : "") + '</span><p>' + esc(bulle) + '</p></div></div>';
    if (!parcours()) h += '<button class="ap-pc" data-a="onglet" data-v="profil"><span class="pc-t">Choisis ton parcours</span><small>Tes deux spécialités et ta section : l\'appli ne te proposera que tes matières.</small>' + IC.fleche + '</button>';
    /* la dose */
    h += '<section class="dose" aria-label="Dose du jour"><div class="dose-l"><div class="an">' + anneau(fait, d) + '</div><div class="dose-t"><b>Ta dose du jour</b>' +
      '<span>' + (restant <= 60 ? "Faite : " + minutes(fait) + " min aujourd'hui" : minutes(fait) ? minutes(fait) + " min faites, encore " + minutes(restant) + " min" : "Pas encore commencée aujourd'hui") + '</span></div></div>' +
      '<div class="doses" role="radiogroup" aria-label="Minutes par jour">' + DOSES.map(function (x) {
        return '<button role="radio" aria-checked="' + (x === dose()) + '" class="ds' + (x === dose() ? ' on' : '') + '" data-a="dose" data-v="' + x + '">' + x + '<small>min</small></button>';
      }).join("") + '</div></section>';
    /* les matières */
    h += '<h2 class="sec">Les matières <small>' + (J > 0 ? "épreuves dans " + pluriel(J, "jour") : "épreuves passées") + '</small></h2><ul class="mats">';
    L.forEach(function (x) {
      var m = x.m, st = x.st, on = ids.indexOf(m.id) >= 0;
      var ligne = [];
      if (st.dues) ligne.push(pluriel(st.dues, "à revoir", "à revoir"));
      ligne.push(st.vues ? st.vues + " / " + m.total + " vues" : "pas encore commencée · " + m.total + " cartes");
      if (st.rep >= 12 && x.raison.indexOf("% de réussite") < 0) ligne.push(Math.round(st.taux * 100) + " % de réussite");
      h += '<li class="mat' + (on ? ' on' : '') + (x.conseil ? ' conseil' : '') + '" data-s="' + esc(m.sites[0]) + '">' +
        '<label class="mat-l"><input type="checkbox" data-a="mat" data-m="' + esc(m.id) + '"' + (on ? ' checked' : '') + '>' +
        '<span class="medaille" data-s="' + esc(m.sites[0]) + '">' + masc(m, x.score > 0 ? "" : "dort", 46) + '</span>' +
        '<span class="mat-t"><b>' + esc(m.nom) + '</b><small>' + esc(ligne.join(" · ")) + '</small>' +
        '<span class="raison">' + (x.conseil ? '<i>Conseillé</i>' : '') + esc(x.raison) + '</span></span>' +
        '<span class="mcoche" aria-hidden="true">' + IC.coche + '</span></label>' +
        '<a class="mat-site" href="' + esc(m.url) + '" title="Ouvrir le site : ' + esc(m.nom) + '" aria-label="Ouvrir le site : ' + esc(m.nom) + '">' + IC.sortie + '</a></li>';
    });
    h += '</ul>';
    /* commencer */
    var peut = ids.length && estime >= 10;
    if (nv >= 4) h += '<button class="btn grand ap-libre" data-a="libre-ap">' + IC.de + '<span>Entraînement libre <small>12 cartes déjà vues, sans toucher aux boîtes</small></span></button>';
    var dif = choixDifficiles();
    if (dif.n >= 3) h += '<button class="btn grand ap-libre" data-a="difficiles-ap">' + IC.cible + '<span>Mes cartes difficiles <small>' + pluriel(dif.n, "carte ratée plusieurs fois", "cartes ratées plusieurs fois") + ' · ' + Math.min(dif.n, LIBRE_N) + ' par séance</small></span></button>';
    var mc = (ids.length ? MATI[ids[0]] : premier && premier.m) || VIS()[0];
    if (mc) h += '<button class="btn grand ap-libre" data-a="chap" data-m="' + esc(mc.id) + '">' + IC.chap + '<span>Un chapitre précis <small>réviser ou apprendre un seul chapitre</small></span></button>';
    h += '<div class="ap-go">' +
      '<button class="btn grand acc go" data-a="commencer"' + (peut ? '' : ' disabled') + '>' + IC.eclair + '<span>' +
      (restant <= 60 ? 'Encore 5 minutes' : 'Commencer') + ' <small>' + (peut ? '≈ ' + Math.max(1, minutes(Math.min(restant <= 60 ? 300 : budget, estime))) + ' min · ' + pluriel(ids.length, "matière") : ids.length ? "rien à revoir ni à découvrir" : "coche au moins une matière") + '</small></span></button></div>';
    }
    if (!vueChap) h += '<div class="ap-cale"></div>' + navHTML();
    var y = ecran.scrollTop;
    ecran.innerHTML = h;
    ecran.scrollTop = gardeScroll ? y : 0;
    gardeScroll = false;
    if (window.Compte) Compte.carte(ecran.querySelector(".compte-pq"));
    var cb = ecran.querySelector("[data-a=son]"); if (cb) cb.onchange = function () { etat.son = cb.checked; enregistrer(); };
    var fi = ecran.querySelector("[data-a=importer]"); if (fi) fi.onchange = function () { importer(fi.files[0]); };
    brancherRappel(); brancherSemaine(); synchroRappel();
    var ep = ecran.querySelector("[data-a=epreuve]"); if (ep) ep.onchange = function () { if (/^\d{4}-\d{2}-\d{2}$/.test(ep.value)) { etat.epreuve = ep.value; enregistrer(); rafraichir(); } };
    ecran.querySelectorAll("[data-a=mat]").forEach(function (c) {
      c.onchange = function () {
        var cur = choisies(classement()), id = c.getAttribute("data-m"), i = cur.indexOf(id);
        if (c.checked && i < 0) cur.push(id); if (!c.checked && i >= 0) cur.splice(i, 1);
        etat.choix = { j: aujourdhui(), ids: cur }; enregistrer(); rafraichir();
      };
    });
  };
  function profilHTML(premier) {
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1), th = etat.theme || "auto";
    return '<h2 class="sec">Profil</h2><div class="profil">' +
      '<div class="p-niv">' + masc(premier ? premier.m : MATS[0], "joie", 60) + '<div><b>Niveau ' + n + ' · ' + esc(titre(n)) + '</b><div class="jauge"><i style="width:' + Math.round((etat.xp - bas) / (haut - bas) * 100) + '%"></i></div><small>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP · série de ' + pluriel(serie(), "semaine") + '</small></div></div>' +
      '<p class="p-commun">Niveau, série et cartes sont les mêmes que dans « Par cœur » de chaque site.</p></div>' +
      '<h2 class="sec">Mon parcours' + (parcours() ? ' <small>' + esc(resumeParcours()) + '</small>' : '') + '</h2><div class="profil">' + parcoursHTML(!parcours()) + '</div>' +
      (window.Compte ? '<h2 class="sec">Compte</h2><div class="profil compte-pq"></div>' : '') +
      '<h2 class="sec">Réglages</h2><div class="profil">' +
      '<label class="champ">Date des épreuves<input type="date" data-a="epreuve" value="' + esc(dateEpreuve()) + '"><small>Fin juin par défaut : toutes les épreuves tombent fin juin ou début juillet. Elle sert à répartir les cartes nouvelles jusque-là.</small></label>' +
      '<div class="champ">Affichage<div class="seg" role="radiogroup" aria-label="Affichage">' + [["auto", "Auto"], ["clair", "Clair"], ["sombre", "Sombre"]].map(function (t) {
        return '<button role="radio" aria-checked="' + (th === t[0]) + '" class="' + (th === t[0] ? 'on' : '') + '" data-a="theme" data-v="' + t[0] + '">' + t[1] + '</button>';
      }).join("") + '</div></div>' +
      '<label class="ligne"><input type="checkbox" data-a="son"' + (etat.son !== false ? ' checked' : '') + '> Sons et vibrations</label>' +
      rappelHTML() +
      '<details><summary>Comment ça marche</summary><p>Chaque jour, une dose de 10 à 30 minutes. La séance commence par les cartes à revoir des matières cochées, les plus en retard d\'abord, en passant d\'une matière à l\'autre ; s\'il reste du temps, elle ajoute des cartes nouvelles. Une carte sue revient à 1, 3, 7, 14, 30 puis 60 jours ; une carte ratée revient le lendemain.</p>' +
      '<p><b>Les conseils</b> viennent de ta progression : les cartes à revoir (et leur retard), le temps depuis la dernière révision de la matière, ta réussite quand elle passe sous 80 %, et les cartes qu\'il reste à découvrir, rapportées aux jours avant les épreuves. La raison la plus forte est écrite sous la matière. Sont conseillées les trois matières les plus urgentes, et toute matière où 5 cartes ou plus attendent d\'être revues. Tu peux toujours cocher ou décocher.</p>' +
      '<p>Les cartes viennent des sites de chaque matière ; chacun garde aussi son bouton « Par cœur ». Pour retrouver ta progression sur un autre appareil, connecte-toi avec Google (carte « Compte ») ; sans compte, enregistre-la dans un fichier.</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="exporter">Enregistrer ma progression</button><label class="btn petit">Reprendre une progression<input type="file" accept=".json,application/json" data-a="importer" hidden></label></div></details>' +
      (stockageOk ? '' : '<p class="alerte">Ce navigateur refuse l\'enregistrement : ta progression sera perdue en fermant la page.</p>') + '</div>';
  }
  function resumeParcours() {
    var p = parcours(); if (!p) return "";
    var s = p.specs.map(function (id) { return MATI[id] ? MATI[id].nom : id; });
    return (s.length ? s.join(" et ") : "aucune spécialité") + " · " + (p.section === "gb" ? "section britannique" : p.section === "es" ? "section espagnole" : "sans section internationale");
  }
  function rafraichir() { gardeScroll = true; accueil(); }
  function appliquerTheme() {
    var t = etat.theme || "auto";
    if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t);
  }
  function clicAppli(e) {
    var b = e.target.closest("[data-a]");
    if (!b || S) return;
    var a = b.getAttribute("data-a");
    if (a === "onglet") changerOnglet(b.getAttribute("data-v"));
    else if (a === "dose") { etat.dose = +b.getAttribute("data-v"); enregistrer(); rafraichir(); }
    else if (a === "theme") { etat.theme = b.getAttribute("data-v"); enregistrer(); appliquerTheme(); rafraichir(); }
    else if (a === "commencer") { var r = dose() * 60 - faitSec(); commencer(r > 60 ? Math.max(r, 240) : 300); }
    else if (a === "libre-ap") libre();
    else if (a === "chap") { if (vueChap !== b.getAttribute("data-m")) ouvrirChap(b.getAttribute("data-m")); }
    else if (a === "chap-retour") history.back();
    else if (a === "difficiles-ap") difficilesAppli();
    else if (a === "fragiles") fragilesAppli();
    else if (a === "copier-semaine") copierSemaine(b);
    else if (a === "r-google") agendaGoogle();
    else if (a === "r-ics") agendaIcs();
    else if (a === "pc-spe") {
      var id = b.getAttribute("data-m"), sp = brouillon.specs, i = sp.indexOf(id);
      if (i >= 0) sp.splice(i, 1); else { sp.push(id); if (sp.length > 2) sp.shift(); }
      rafraichir();
    }
    else if (a === "pc-sec") { brouillon.section = b.getAttribute("data-v"); rafraichir(); }
    else if (a === "pc-ok" && brouillon && brouillon.section) {
      var avant = parcours();
      etat.parcours = { specs: brouillon.specs.slice(0, 2), section: brouillon.section };
      brouillon = null; enregistrer(); annonce("Parcours enregistré : " + resumeParcours() + ".");
      if (avant) rafraichir(); else changerOnglet("jour");   /* premier choix : retour à la séance, qui ne montre plus que ses matières */
    }
  }

  /* ---------- bilan : temps et détail par matière ---------- */
  var APPLI_TITRE = function (S) {
    var reste = dose() * 60 - faitSec(), neuves = 0;
    Object.keys(S.parSite).forEach(function (s) { neuves += S.parSite[s].neuves; });
    return [reste <= 60 ? "Dose du jour faite" : "Séance terminée",
      (neuves ? pluriel(neuves, "carte nouvelle reviendra", "cartes nouvelles reviendront") + " demain ; les autres, de plus en plus espacées." : "Tes cartes reviendront de plus en plus espacées.") +
      (reste > 60 ? " Encore " + minutes(reste) + " min pour ta dose du jour." : "")];
  };
  var APPLI_BILAN = function (S) {
    var d = dose() * 60, fait = faitSec(), sec = Math.round(S.duree / 1000);
    var h = '<div class="ap-temps"><div><span>Temps de la séance</span><b>' + (sec < 60 ? sec + " s" : minutes(sec) + " min") + '</b></div>' +
      '<div><span>Aujourd\'hui</span><b>' + minutes(fait) + ' / ' + minutes(d) + ' min</b></div></div>';
    var parM = {};
    Object.keys(S.parSite).forEach(function (s) {
      var m = MAT_DE[s]; if (!m) return;
      var p = parM[m.id] = parM[m.id] || { m: m, bons: 0, total: 0, neuves: 0 }, x = S.parSite[s];
      p.bons += x.bons; p.total += x.total; p.neuves += x.neuves;
    });
    var L = Object.keys(parM).map(function (k) { return parM[k]; });
    if (S.premiere && !rappelRegle()) h += '<div class="carte revient ap-r-propose"><b>Pour ne pas oublier demain</b><p>Un rappel chaque jour à l\'heure de ton choix : dans ton agenda, ou par une notification de l\'appli.</p><button class="btn petit" id="b-rappel">Régler un rappel quotidien</button></div>';
    if (L.length) h += '<ul class="ap-detail">' + L.map(function (p) {
      var t = [];
      if (p.neuves) t.push(pluriel(p.neuves, "nouvelle", "nouvelles"));
      if (p.total) t.push(pluriel(p.total, "réponse") + " · " + Math.round(p.bons / p.total * 100) + " % justes");
      return '<li><span class="medaille" data-s="' + esc(p.m.sites[0]) + '">' + masc(p.m, p.total && p.bons / p.total < .6 ? "triste" : "joie", 40) + '</span><span><b>' + esc(p.m.nom) + '</b><small>' + esc(t.join(" · ")) + '</small></span></li>';
    }).join("") + '</ul>';
    return h;
  };

  var APPLI_DEBUT = function () {
    voile.addEventListener("click", clicAppli);
    apresEnregistrer = synchroRappel;
    appliquerTheme();
    accueil();
  };
  IC["o-jour"] = svg('<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>');
  IC["o-semaine"] = svg('<path d="M4 20V10"/><path d="M10 20V4"/><path d="M16 20v-7"/><path d="M22 20H2"/>');
  IC["o-profil"] = svg('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>');
  IC.retour = svg('<path d="M15 6l-6 6 6 6"/>');
  IC.chap = svg('<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h10"/>');
  IC.fleche = svg('<path d="M9 6l6 6-6 6"/>', ' class="chev"');
  IC.sortie = svg('<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"/>');

  /* ---------- « Ta semaine » : temps, réponses, cartes nouvelles et acquises, révisions à venir, cartes fragiles ----------
     Lu dans etat.temps (secondes par jour), etat.stats (journal par jour et par site, voir journal() du moteur) et
     etat.cartes (échéances). Repliable ; ouvert, il charge les cartes des 5 plus fragiles pour en montrer la question. */
  var semaineOuverte = false, JOURS_C = ["dim.", "lun.", "mar.", "mer.", "jeu.", "ven.", "sam."], JOURS_L = ["D", "L", "M", "M", "J", "V", "S"];
  function jourSem(d) { return ((d + 4) % 7 + 7) % 7; }   /* jour 0 = jeudi 1er janvier 1970 */
  function dateC(d) { try { return new Date(d * 864e5).toLocaleDateString("fr-FR", { day: "numeric", month: "short", timeZone: "UTC" }); } catch (x) { return ""; } }
  function hm(s) { var m = Math.round(s / 60); return m < 60 ? m + " min" : Math.floor(m / 60) + " h " + String(m % 60).padStart(2, "0"); }
  function pct(b, n) { return n ? Math.round(b / n * 100) : 0; }
  function semaine() {
    var d = aujourdhui(), st = etat.stats || {}, tps = etat.temps || {}, w = { jours: [], sec: 0, tot: { n: 0, b: 0, v: 0, a: 0 }, mats: [], prev: [] }, parM = {};
    for (var i = 6; i >= 0; i--) {
      var j = d - i, s = Math.round(+tps[j] || 0), x = st[j] || {};
      w.sec += s; w.jours.push({ j: j, s: s });
      Object.keys(x).forEach(function (site) {
        var m = MAT_DE[site]; if (!m) return;
        var p = parM[m.id] = parM[m.id] || { m: m, n: 0, b: 0, v: 0, a: 0 };
        ["n", "b", "v", "a"].forEach(function (c) { var v = +x[site][c] || 0; p[c] += v; w.tot[c] += v; });
      });
    }
    w.mats = Object.keys(parM).map(function (k) { return parM[k]; }).sort(function (a, b) { return b.n - a.n; });
    for (var k = 0; k < 7; k++) w.prev.push({ j: d + k, n: 0 });
    for (var id in etat.cartes) {
      var c = etat.cartes[id];
      if (MAT_DE[siteDe(id)] && c.b > 0) { var r = Math.max(0, c.due - d); if (r < 7) w.prev[r].n++; }   /* aujourd'hui : cartes en retard comprises */
    }
    w.aRevoir = w.prev.reduce(function (a, x) { return a + x.n; }, 0);
    return w;
  }
  /* les cartes les plus fragiles : déjà ratées, les plus difficiles d'abord */
  function fragiles(n) {
    return Object.keys(etat.cartes).filter(function (id) { var s = etat.cartes[id]; return MAT_DE[siteDe(id)] && s.b > 0 && (s.ko || 0) > 0; })
      .sort(function (a, b) { return fragilite(etat.cartes[b]) - fragilite(etat.cartes[a]); }).slice(0, n);
  }
  function barres(t, cls, label) {
    var max = Math.max.apply(null, t.map(function (x) { return x.v; }).concat([1]));
    return '<div class="sem-barres ' + cls + '" role="img" aria-label="' + esc(label) + '">' + t.map(function (x) {
      return '<div class="sem-j' + (x.auj ? ' auj' : '') + '"><span class="sem-v">' + esc(x.txt) + '</span><span class="sem-col"><i style="height:' + (x.v ? Math.max(8, Math.round(x.v / max * 100)) : 0) + '%"></i></span><small>' + esc(x.l) + '</small></div>';
    }).join("") + '</div>';
  }
  function semaineHTML(plein) {
    var w = semaine(), taux = w.tot.n ? pct(w.tot.b, w.tot.n) : null;
    var resume = [hm(w.sec), pluriel(w.tot.n, "réponse")].concat(taux === null ? [] : [taux + " % justes"]).join(" · ");
    var h = plein ? '<section class="semaine plein"><div class="sem-tete"><span class="sem-t"><b>Ta semaine</b><small>' + esc(resume) + '</small></span></div><div class="sem-corps">'
      : '<details class="semaine"' + (semaineOuverte ? ' open' : '') + '><summary><span class="sem-t"><b>Ta semaine</b><small>' + esc(resume) + '</small></span>' + IC.chevron + '</summary><div class="sem-corps">';
    h += '<div class="sem-bloc"><div class="sem-tt"><b>Temps</b><span>' + hm(w.sec) + ' sur 7 jours</span></div>' +
      barres(w.jours.map(function (j, i) { var m = Math.round(j.s / 60); return { v: j.s, txt: j.s ? (m ? m : "<1") : "", l: JOURS_L[jourSem(j.j)], auj: i === 6 }; }), "temps",
        "Minutes par jour : " + w.jours.map(function (j) { return JOURS_C[jourSem(j.j)] + " " + Math.round(j.s / 60) + " min"; }).join(", ")) + '</div>';
    h += '<div class="sem-chiffres"><div><b>' + w.tot.n + '</b><span>réponses</span></div><div><b>' + (taux === null ? "—" : taux + " %") + '</b><span>justes</span></div>' +
      '<div><b>' + w.tot.v + '</b><span>nouvelles</span></div><div><b>' + w.tot.a + '</b><span>acquises</span></div></div>';
    if (w.mats.length) h += '<ul class="sem-mats">' + w.mats.map(function (p) {
      var t = [pluriel(p.n, "réponse")]; if (p.n) t.push(pct(p.b, p.n) + " % justes"); if (p.v) t.push(pluriel(p.v, "nouvelle")); if (p.a) t.push(pluriel(p.a, "acquise"));
      return '<li data-s="' + esc(p.m.sites[0]) + '"><span class="medaille" data-s="' + esc(p.m.sites[0]) + '">' + masc(p.m, p.n && p.b / p.n < .6 ? "triste" : "joie", 30) + '</span>' +
        '<span class="sem-mn"><b>' + esc(p.m.nom) + '</b><small>' + esc(t.join(" · ")) + '</small></span><span class="sem-jauge" aria-hidden="true"><i style="width:' + pct(p.b, p.n) + '%"></i></span></li>';
    }).join("") + '</ul>';
    h += '<div class="sem-bloc"><div class="sem-tt"><b>À revoir</b><span>' + pluriel(w.aRevoir, "carte") + ' dans les 7 prochains jours</span></div>' +
      barres(w.prev.map(function (x, i) { return { v: x.n, txt: x.n ? String(x.n) : "", l: i ? JOURS_L[jourSem(x.j)] : "auj.", auj: !i }; }), "prev",
        "Cartes à revoir : " + w.prev.map(function (x, i) { return (i ? JOURS_C[jourSem(x.j)] : "aujourd'hui") + " " + x.n; }).join(", ")) + '</div>';
    var fr = fragiles(5);
    if (fr.length) h += '<div class="sem-bloc"><div class="sem-tt"><b>Les plus fragiles</b><span>les cartes que tu rates le plus</span></div><ol class="sem-frag" id="sem-frag">' + fr.map(function (id) {
      var s = etat.cartes[id];
      return '<li data-id="' + esc(id) + '"><span class="ctx-m" data-s="' + esc(siteDe(id)) + '">' + bristol("", 24, "mini", siteDe(id)) + '</span><span class="sem-fq"><span class="sem-q">…</span><small>' +
        pluriel(s.ko || 0, "échec") + ' · ' + pluriel(s.ok || 0, "réussite") + '</small></span></li>';
    }).join("") + '</ol><button class="btn petit" data-a="fragiles">' + IC.cible + '<span>Revoir ' + (fr.length > 1 ? 'ces ' + fr.length + ' cartes' : 'cette carte') + '</span></button></div>';
    h += '<div class="sem-act"><button class="btn petit" data-a="copier-semaine">Copier le bilan</button><span class="sem-copie" aria-live="polite"></span></div>';
    return h + (plein ? '</div></section>' : '</div></details>');
  }
  function brancherSemaine() {
    if (ecran.querySelector(".semaine.plein")) return remplirFragiles();
    var d = ecran.querySelector("details.semaine");
    if (!d) return;
    d.addEventListener("toggle", function () { semaineOuverte = d.open; if (d.open) remplirFragiles(); });
    if (d.open) remplirFragiles();
  }
  function remplirFragiles() {
    var ol = ecran.querySelector("#sem-frag");
    if (!ol || ol.__rempli) return;
    var ids = [].map.call(ol.querySelectorAll("li"), function (li) { return li.getAttribute("data-id"); }), sites = [];
    ids.forEach(function (id) { if (sites.indexOf(siteDe(id)) < 0) sites.push(siteDe(id)); });
    chargerSites(sites, function () {
      var o = ecran.querySelector("#sem-frag"); if (!o) return;
      o.__rempli = true;
      o.querySelectorAll("li").forEach(function (li) {
        var k = CARTE[li.getAttribute("data-id")], q = li.querySelector(".sem-q"), t = k ? (k.qc || sansBalises(k.q)) : "Carte retirée du site";
        q.textContent = t.length > 110 ? t.slice(0, 107) + "…" : t;
      });
    }, function () {});
  }
  function fragilesAppli() {
    var ids = fragiles(5), sites = [];
    ids.forEach(function (id) { if (sites.indexOf(siteDe(id)) < 0) sites.push(siteDe(id)); });
    seanceSur(sites, "Je sors tes cartes fragiles…", function () { demarrer("difficiles", null, ids.map(function (id) { return CARTE[id]; }).filter(Boolean)); });
  }
  /* le bilan en texte court, à envoyer à un parent */
  function texteSemaine() {
    var w = semaine(), d = aujourdhui(), L = ["Par cœur, ma semaine (du " + dateC(d - 6) + " au " + dateC(d) + ")"];
    L.push("Temps : " + hm(w.sec) + " (" + w.jours.map(function (j) { return JOURS_C[jourSem(j.j)] + " " + Math.round(j.s / 60); }).join(", ") + " min)");
    L.push("Réponses : " + w.tot.n + (w.tot.n ? ", dont " + pct(w.tot.b, w.tot.n) + " % justes" : ""));
    w.mats.forEach(function (p) { L.push("- " + p.m.nom + " : " + pluriel(p.n, "réponse") + (p.n ? ", " + pct(p.b, p.n) + " % justes" : "")); });
    L.push("Cartes nouvelles : " + w.tot.v + " ; devenues acquises : " + w.tot.a);
    L.push("À revoir dans les 7 prochains jours : " + pluriel(w.aRevoir, "carte"));
    L.push("Niveau " + niveau(etat.xp) + ", série de " + pluriel(serie(), "semaine"));
    return L.join("\n");
  }
  function copierSemaine() {
    var t = texteSemaine(), msg = ecran.querySelector(".sem-copie");
    function ok() { if (msg) msg.textContent = "Copié : tu peux le coller dans un message."; }
    function secours() {
      var a = document.createElement("textarea"), r = false;
      a.value = t; a.setAttribute("readonly", ""); a.style.cssText = "position:fixed;top:0;left:0;opacity:0";
      document.body.appendChild(a); a.select();
      try { r = document.execCommand("copy"); } catch (x) {}
      a.remove();
      if (r) ok(); else if (msg) msg.textContent = "Ce navigateur bloque la copie.";
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok, secours); else secours();
  }

  /* ---------- rappel quotidien (même principe que Wordsmith) ----------
     (a) agenda : un événement quotidien de 15 minutes avec alarme, Google Agenda ou fichier .ics : le moyen fiable ;
     (b) notifications de l'appli (Chrome Android, appli installée) : la page écrit dans IndexedDB (par-coeur-rappel /
         kv / etat) l'état utile au service worker (actif, heure, dernier jour où la dose a été faite, cartes dues) ;
         sw.js (periodicsync) notifie au plus une fois par jour, après l'heure choisie, si la dose n'est pas faite ;
         appli ouverte, un minuteur de la page fait de même ;
     (c) pastille sur l'icône : le nombre de cartes à revoir.
     Le réglage est dans l'état synchronisé (etat.rappel = { heure, notif, agenda }). */
  var RAPPEL_TAG = "par-coeur-rappel", TITRE_RAPPEL = "Par cœur : ta dose du jour";
  function lireRappel() { return etat.rappel || { heure: "18:30", notif: false }; }
  function ecrireRappel(champs) { var r = etat.rappel = etat.rappel || { heure: "18:30", notif: false }; for (var c in champs) r[c] = champs[c]; enregistrer(); return r; }
  function rappelRegle() { var r = etat.rappel; return !!(r && (r.agenda || r.notif)); }
  var RappelDB = {
    ouvrir: function () {
      return new Promise(function (ok, ko) {
        if (!("indexedDB" in window)) return ko(new Error("pas d'IndexedDB"));
        var r = indexedDB.open("par-coeur-rappel", 1);
        r.onupgradeneeded = function () { r.result.createObjectStore("kv"); };
        r.onsuccess = function () { ok(r.result); };
        r.onerror = function () { ko(r.error); };
      });
    },
    ecrire: function (v) {
      return RappelDB.ouvrir().then(function (db) {
        return new Promise(function (ok) {
          var tx = db.transaction("kv", "readwrite");
          tx.objectStore("kv").get("etat").onsuccess = function (e) {
            v.notifie = (e.target.result || {}).notifie || 0;   /* jour de la dernière notification, tenu par le service worker */
            tx.objectStore("kv").put(v, "etat");
          };
          tx.oncomplete = function () { db.close(); ok(); };
          tx.onerror = function () { db.close(); ok(); };
        });
      }).catch(function () {});
    }
  };
  /* dernier jour où la dose du jour a été faite (à une minute près), dans la numérotation de la page */
  function doseFaiteLe() {
    var t = etat.temps || {}, but = dose() * 60 - 60, f = null;
    for (var d in t) if (+t[d] >= but && (f === null || +d > f)) f = +d;
    return f;
  }
  function doseFaite() { return doseFaiteLe() === aujourdhui(); }
  function duesToutes() { var d = aujourdhui(), n = 0; for (var id in etat.cartes) { var s = etat.cartes[id]; if (MAT_DE[siteDe(id)] && s.b > 0 && s.due <= d) n++; } return n; }
  function texteRappel(n) { return n > 0 ? "Ta dose du jour t'attend : " + pluriel(n, "carte à revoir", "cartes à revoir") + "." : "Ta dose du jour t'attend : quelques minutes de cartes."; }
  var tSynchro = 0, tLocal = 0;
  function synchroRappel() {
    clearTimeout(tSynchro);
    tSynchro = setTimeout(function () {
      var r = lireRappel(), f = doseFaiteLe(), n = duesToutes();
      /* jours réels pour le service worker (sans le décalage des tests) */
      RappelDB.ecrire({ actif: !!r.notif, heure: r.heure || "18:30", fait: f === null ? -1 : f - DECALAGE, dues: n, dose: dose() });
      pastille(n);
      planifierLocal(n);
    }, 250);
  }
  function pastille(n) {
    try {
      if (n > 0 && navigator.setAppBadge) navigator.setAppBadge(n).catch(function () {});
      else if (navigator.clearAppBadge) navigator.clearAppBadge().catch(function () {});
    } catch (x) {}
  }
  function minutesDe(h) { var p = (h || "18:30").split(":"); return (+p[0] || 0) * 60 + (+p[1] || 0); }
  /* appli ouverte (ou en arrière-plan) : un minuteur jusqu'à l'heure choisie */
  function planifierLocal(n) {
    clearTimeout(tLocal);
    var r = lireRappel();
    if (!r.notif || !("Notification" in window) || Notification.permission !== "granted" || !navigator.serviceWorker || doseFaite()) return;
    var now = new Date(), ms = (minutesDe(r.heure) - (now.getHours() * 60 + now.getMinutes())) * 6e4 - now.getSeconds() * 1000;
    if (ms < 0 || ms > 864e5) return;
    tLocal = setTimeout(function () {
      if (doseFaite()) return;
      navigator.serviceWorker.ready.then(function (reg) {
        reg.showNotification("Par cœur", { body: texteRappel(duesToutes()), icon: "icon-192.png", badge: "icon-192.png", tag: RAPPEL_TAG });
      }).catch(function () {});
    }, ms);
  }
  function debutRappel(heure) {
    var m = minutesDe(heure), d = new Date(), now = d.getHours() * 60 + d.getMinutes();
    if (m <= now) d.setDate(d.getDate() + 1);
    d.setHours(Math.floor(m / 60), m % 60, 0, 0);
    return d;
  }
  function horo(d) { function z(n) { return (n < 10 ? "0" : "") + n; } return d.getFullYear() + z(d.getMonth() + 1) + z(d.getDate()) + "T" + z(d.getHours()) + z(d.getMinutes()) + "00"; }
  function adresseAppli() { return new URL("./", location.href).href; }
  function detailRappel() { return "Quelques minutes de cartes : celles à revoir d'abord, puis des nouvelles. " + adresseAppli(); }
  function msgRappel(s) { var e = ecran.querySelector("#r-msg"); if (e) e.textContent = s; }
  function agendaGoogle() {
    var r = lireRappel(), a = debutRappel(r.heure), b = new Date(a.getTime() + 15 * 6e4), tz = "";
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (x) {}
    var u = "https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + encodeURIComponent(TITRE_RAPPEL) +
      "&details=" + encodeURIComponent(detailRappel()) + "&dates=" + horo(a) + "/" + horo(b) +
      (tz ? "&ctz=" + encodeURIComponent(tz) : "") + "&recur=" + encodeURIComponent("RRULE:FREQ=DAILY");
    ecrireRappel({ agenda: true });
    msgRappel("Google Agenda s'ouvre : enregistre l'événement, il reviendra chaque jour à " + (r.heure || "18:30") + ".");
    var w = window.open(u, "_blank");
    if (w) { try { w.opener = null; } catch (x) {} } else location.href = u;
  }
  function agendaIcs() {
    var r = lireRappel(), a = debutRappel(r.heure);
    function ech(s) { return s.replace(/\\/g, "\\\\").replace(/;/g, "\;").replace(/,/g, "\\,"); }
    var maintenant = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
    var l = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Par coeur//Rappel//FR", "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
      "BEGIN:VEVENT", "UID:par-coeur-rappel-" + Date.now() + "@par-coeur", "DTSTAMP:" + maintenant, "DTSTART:" + horo(a), "DURATION:PT15M",
      "RRULE:FREQ=DAILY", "SUMMARY:" + ech(TITRE_RAPPEL), "DESCRIPTION:" + ech(detailRappel()), "URL:" + adresseAppli(),
      "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + ech(TITRE_RAPPEL), "TRIGGER:-PT0M", "END:VALARM",
      "END:VEVENT", "END:VCALENDAR"];
    var url = URL.createObjectURL(new Blob([l.join("\r\n") + "\r\n"], { type: "text/calendar" })), lien = document.createElement("a");
    lien.href = url; lien.download = "par-coeur-rappel.ics";
    document.body.appendChild(lien); lien.click(); lien.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
    ecrireRappel({ agenda: true });
    msgRappel("Fichier enregistré : ouvre-le pour ajouter le rappel à ton agenda.");
  }
  function activerNotif(box) {
    if (!box.checked) {
      ecrireRappel({ notif: false });
      if (navigator.serviceWorker) navigator.serviceWorker.ready.then(function (reg) { if (reg.periodicSync) reg.periodicSync.unregister(RAPPEL_TAG).catch(function () {}); }).catch(function () {});
      msgRappel("Notifications coupées.");
      return;
    }
    if (!("Notification" in window) || !navigator.serviceWorker) {
      box.checked = false;
      msgRappel("Ce navigateur ne gère pas les notifications : ajoute plutôt le rappel à ton agenda.");
      return;
    }
    Promise.resolve(Notification.requestPermission()).then(function (p) {
      if (p !== "granted") {
        box.checked = false;
        msgRappel("Notifications refusées. Tu peux les autoriser dans les réglages du navigateur, ou passer par l'agenda.");
        return;
      }
      var r = ecrireRappel({ notif: true });
      msgRappel("Notifications autorisées.");
      navigator.serviceWorker.ready.then(function (reg) {
        reg.showNotification("Par cœur", { body: "Rappel activé : un signe vers " + (r.heure || "18:30") + " si ta dose du jour n'est pas faite.", icon: "icon-192.png", badge: "icon-192.png", tag: RAPPEL_TAG }).catch(function () {});
        if (!reg.periodicSync) {
          msgRappel("Notifications autorisées. Ce navigateur ne réveille pas l'appli quand elle est fermée : pour un rappel sûr, ajoute-le aussi à ton agenda.");
          return;
        }
        (navigator.permissions ? navigator.permissions.query({ name: "periodic-background-sync" }) : Promise.resolve({ state: "granted" }))
          .then(function (st) {
            if (st.state !== "granted") throw new Error("refus");
            return reg.periodicSync.register(RAPPEL_TAG, { minInterval: 6 * 3600 * 1000 }).then(function () {
              msgRappel("C'est réglé. Le téléphone vérifie de temps en temps, appli fermée ; c'est lui qui choisit le moment exact, donc l'agenda reste le plus précis.");
            });
          })
          .catch(function () {
            msgRappel("Notifications autorisées, mais pour qu'elles arrivent appli fermée, installe Par cœur sur l'écran d'accueil (Chrome, Android). En attendant, l'agenda fait le travail.");
          });
      }).catch(function () {});
    });
  }
  function rappelHTML() {
    var r = lireRappel(), notifOk = "Notification" in window;
    return '<div class="ap-rappel" id="rappel"><b class="ap-r-t">Rappel quotidien</b>' +
      '<label class="champ">Heure du rappel<input type="time" data-a="r-heure" value="' + esc(r.heure || "18:30") + '"></label>' +
      '<p class="ap-r-n">Le plus sûr : un rappel dans ton agenda, chaque jour à cette heure.</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="r-google">Ajouter à Google Agenda</button><button class="btn petit" data-a="r-ics">Autre agenda (iPhone…)</button></div>' +
      (notifOk ? '<label class="ligne"><input type="checkbox" data-a="r-notif"' + (r.notif && Notification.permission === "granted" ? ' checked' : '') + '> Notifications de l\'appli</label>' : '') +
      '<p class="ap-r-n" id="r-msg" aria-live="polite">' + (notifOk ? "Sur Android, l'appli installée peut aussi te prévenir si ta dose du jour n'est pas faite." : "") + '</p></div>';
  }
  function brancherRappel() {
    var h = ecran.querySelector("[data-a=r-heure]"), n = ecran.querySelector("[data-a=r-notif]");
    if (h) h.onchange = function () { if (/^\d\d:\d\d$/.test(h.value)) { ecrireRappel({ heure: h.value }); msgRappel("Heure enregistrée : " + h.value + ". Si le rappel est déjà dans ton agenda, change l'heure là-bas aussi."); } };
    if (n) n.onchange = function () { activerNotif(n); };
  }
  /* bouton du bilan « Régler un rappel quotidien » : retour à l'accueil, sur le réglage */
  var APPLI_RAPPEL = function () {
    accueil();
    setTimeout(function () { var e = ecran.querySelector("#rappel"); if (e) e.scrollIntoView({ behavior: reduit ? "auto" : "smooth", block: "center" }); }, 80);
  };
