  /* ============================================================
     APPLI À PART (par-coeur/) : la dose du jour, toutes matières réunies.
     Ce bloc est inséré dans le moteur par outils/par-coeur/appli.py (absent des sites).
     Il réutilise tout le moteur (progression, exercices, bilan) et remplace l'accueil.
     APPLI = { sources, matieres: [{ id, nom, court, sites, url, total }], epreuve: "AAAA-MM-JJ" }
     ============================================================ */
  var MATS = APPLI.matieres, MATI = {}, MAT_DE = {};
  MATS.forEach(function (m) { MATI[m.id] = m; m.sites.forEach(function (s) { MAT_DE[s] = m; }); });
  var DOSES = [10, 15, 20, 25, 30];
  /* durée estimée de chaque exercice (secondes), remplacée par la moyenne mesurée (etat.durees, voir chrono) */
  var DUREE = { decouvre: 14, qcm: 11, rappel: 12, trous: 26, points: 35, ordre: 30, relier: 35 };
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
    var L = MATS.map(priorite).sort(function (a, b) { return b.score - a.score; });
    L.forEach(function (x, i) { x.conseil = (x.score >= SEUIL && i < MAX_CONSEIL) || (i === 0 && x.score > 0) || x.st.dues >= DUES_CONSEIL; });
    return L;
  }
  /* matières cochées : le choix fait aujourd'hui s'il y en a un, sinon les conseillées */
  function choisies(L) {
    var c = etat.choix, d = aujourdhui();
    if (c && c.j === d && c.ids) return c.ids.filter(function (id) { return MATI[id]; });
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
      var e = etapeRevue(f.c[0], "revision"), c = duree(e.k);
      if (total + c > budget) break;
      (revues[f.m.id] = revues[f.m.id] || []).push(f.c.shift());
      et.push(e); total += c; dernier = f.m;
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
    if (!ids.length) ids = MATS.filter(function (m) { return stats(m).vues; }).map(function (m) { return m.id; });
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
    return '<div class="menagerie" aria-hidden="true">' + MATS.map(function (m, i) {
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
    return (h < 12 ? "Bonjour" : h < 18 ? "Salut" : "Bonsoir") + (pr ? " " + pr : "") + " !";
  }
  function anneau(fait, but) {
    var k = Math.min(1, fait / but), R = 34, L = 2 * Math.PI * R;
    return '<svg class="anneau" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="' + R + '" class="an-fond"/>' +
      '<circle cx="42" cy="42" r="' + R + '" class="an-plein" style="stroke-dasharray:' + L.toFixed(1) + ';stroke-dashoffset:' + (L * (1 - k)).toFixed(1) + '"/></svg>' +
      '<div class="an-t"><b>' + minutes(fait) + '</b><span>/ ' + minutes(but) + ' min</span></div>';
  }
  var gardeScroll = false;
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
    if (!nv) bulle = salut() + " Ici, tes six matières dans une seule séance. Choisis ta dose, coche tes matières, et c'est parti. On t'a déjà coché les plus utiles.";
    else if (restant <= 60) bulle = salut() + " Ta dose du jour est faite : " + minutes(fait) + " min. Tu peux t'arrêter là, ou faire encore cinq minutes.";
    else if (premier && premier.score > 0) bulle = salut() + " " + nomMasc(premier.m) + " te conseille " + premier.m.court + " en premier : " + premier.raison + ".";
    else bulle = salut() + " Tout est à jour. Un entraînement libre pour garder la main ?";
    var h = '<div class="ap-tete">' + menagerie(L.filter(function (x) { return x.conseil; }).map(function (x) { return x.m.id; }), "") +
      '<div class="ap-bulle"><span class="ap-qui" data-s="' + esc(premier ? premier.m.sites[0] : "") + '">' + (premier ? bristol("joie", 34, "mini", premier.m.sites[0]) : "") + '</span><p>' + esc(bulle) + '</p></div></div>';
    /* la dose */
    h += '<section class="dose" aria-label="Dose du jour"><div class="dose-l"><div class="an">' + anneau(fait, d) + '</div><div class="dose-t"><b>Ta dose du jour</b>' +
      '<span>' + (restant <= 60 ? "Faite ! " + minutes(fait) + " min aujourd'hui" : minutes(fait) ? minutes(fait) + " min faites, encore " + minutes(restant) + " min" : "Pas encore commencée aujourd'hui") + '</span></div></div>' +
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
    h += '<div class="ap-go">' +
      '<button class="btn grand acc go" data-a="commencer"' + (peut ? '' : ' disabled') + '>' + IC.eclair + '<span>' +
      (restant <= 60 ? 'Encore 5 minutes' : 'Commencer') + ' <small>' + (peut ? '≈ ' + Math.max(1, minutes(Math.min(restant <= 60 ? 300 : budget, estime))) + ' min · ' + pluriel(ids.length, "matière") : ids.length ? "rien à revoir ni à découvrir" : "coche au moins une matière") + '</small></span></button></div>';
    /* profil */
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1), th = etat.theme || "auto";
    h += '<h2 class="sec">Profil</h2><div class="profil">' +
      '<div class="p-niv">' + masc(premier ? premier.m : MATS[0], "joie", 60) + '<div><b>Niveau ' + n + ' · ' + esc(titre(n)) + '</b><div class="jauge"><i style="width:' + Math.round((etat.xp - bas) / (haut - bas) * 100) + '%"></i></div><small>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP · série de ' + pluriel(serie(), "semaine") + '</small></div></div>' +
      '<p class="p-commun">Niveau, série et cartes sont les mêmes que dans « Par cœur » de chaque site.</p>' +
      '<label class="champ">Date des épreuves<input type="date" data-a="epreuve" value="' + esc(dateEpreuve()) + '"><small>Fin juin par défaut : toutes les épreuves tombent fin juin ou début juillet. Elle sert à répartir les cartes nouvelles jusque-là.</small></label>' +
      '<div class="champ">Affichage<div class="seg" role="radiogroup" aria-label="Affichage">' + [["auto", "Auto"], ["clair", "Clair"], ["sombre", "Sombre"]].map(function (t) {
        return '<button role="radio" aria-checked="' + (th === t[0]) + '" class="' + (th === t[0] ? 'on' : '') + '" data-a="theme" data-v="' + t[0] + '">' + t[1] + '</button>';
      }).join("") + '</div></div>' +
      '<label class="ligne"><input type="checkbox" data-a="son"' + (etat.son !== false ? ' checked' : '') + '> Sons et vibrations</label>' +
      (window.Compte ? '<div class="compte-pq"></div>' : '') +
      '<details><summary>Comment ça marche</summary><p>Chaque jour, une dose de 10 à 30 minutes. La séance commence par les cartes à revoir des matières cochées, les plus en retard d\'abord, en passant d\'une matière à l\'autre ; s\'il reste du temps, elle ajoute des cartes nouvelles. Une carte sue revient à 1, 3, 7, 14, 30 puis 60 jours ; une carte ratée revient le lendemain.</p>' +
      '<p><b>Les conseils</b> viennent de ta progression : les cartes à revoir (et leur retard), le temps depuis la dernière révision de la matière, ta réussite quand elle passe sous 80 %, et les cartes qu\'il reste à découvrir, rapportées aux jours avant les épreuves. La raison la plus forte est écrite sous la matière. Sont conseillées les trois matières les plus urgentes, et toute matière où 5 cartes ou plus attendent d\'être revues. Tu peux toujours cocher ou décocher.</p>' +
      '<p>Les cartes viennent des sites de chaque matière ; chacun garde aussi son bouton « Par cœur ». Pour retrouver ta progression sur un autre appareil, connecte-toi avec Google (carte « Compte ») ; sans compte, enregistre-la dans un fichier.</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="exporter">Enregistrer ma progression</button><label class="btn petit">Reprendre une progression<input type="file" accept=".json,application/json" data-a="importer" hidden></label></div></details>' +
      (stockageOk ? '' : '<p class="alerte">Ce navigateur refuse l\'enregistrement : ta progression sera perdue en fermant la page.</p>') + '</div>';
    var y = ecran.scrollTop;
    ecran.innerHTML = h;
    ecran.scrollTop = gardeScroll ? y : 0;
    gardeScroll = false;
    if (window.Compte) Compte.carte(ecran.querySelector(".compte-pq"));
    var cb = ecran.querySelector("[data-a=son]"); if (cb) cb.onchange = function () { etat.son = cb.checked; enregistrer(); };
    var fi = ecran.querySelector("[data-a=importer]"); if (fi) fi.onchange = function () { importer(fi.files[0]); };
    var ep = ecran.querySelector("[data-a=epreuve]"); if (ep) ep.onchange = function () { if (/^\d{4}-\d{2}-\d{2}$/.test(ep.value)) { etat.epreuve = ep.value; enregistrer(); rafraichir(); } };
    ecran.querySelectorAll("[data-a=mat]").forEach(function (c) {
      c.onchange = function () {
        var cur = choisies(classement()), id = c.getAttribute("data-m"), i = cur.indexOf(id);
        if (c.checked && i < 0) cur.push(id); if (!c.checked && i >= 0) cur.splice(i, 1);
        etat.choix = { j: aujourdhui(), ids: cur }; enregistrer(); rafraichir();
      };
    });
  };
  function rafraichir() { gardeScroll = true; accueil(); }
  function appliquerTheme() {
    var t = etat.theme || "auto";
    if (t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t);
  }
  function clicAppli(e) {
    var b = e.target.closest("[data-a]");
    if (!b || S) return;
    var a = b.getAttribute("data-a");
    if (a === "dose") { etat.dose = +b.getAttribute("data-v"); enregistrer(); rafraichir(); }
    else if (a === "theme") { etat.theme = b.getAttribute("data-v"); enregistrer(); appliquerTheme(); rafraichir(); }
    else if (a === "commencer") { var r = dose() * 60 - faitSec(); commencer(r > 60 ? Math.max(r, 240) : 300); }
    else if (a === "libre-ap") libre();
  }

  /* ---------- bilan : temps et détail par matière ---------- */
  var APPLI_TITRE = function (S) {
    var reste = dose() * 60 - faitSec(), neuves = 0;
    Object.keys(S.parSite).forEach(function (s) { neuves += S.parSite[s].neuves; });
    return [reste <= 60 ? "Dose du jour faite !" : "Séance terminée !",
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
    appliquerTheme();
    accueil();
  };
  IC.sortie = svg('<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"/>');
