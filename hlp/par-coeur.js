/* Par cœur — apprendre par cœur dans le site lui-même (formules, dates, définitions, citations…).
   Même mécanique que les applis Wordsmith et Pouls : paquets de cartes nouvelles, cartes qui
   reviennent à intervalles croissants (boîtes de Leitner 1, 3, 7, 14, 30, 60 jours), QCM puis
   rappel, XP, niveaux, série comptée en semaines, mascotte « Bristol » (une fiche bristol).
   Pas de séance du jour : les cartes dues attendent, rien n'est perdu à ne pas venir.

   Le même fichier est copié dans chaque site par outils/par-coeur/build.py ; seul le bloc
   CONFIG change. Les cartes du site sont dans par-coeur-data.js, chargé à la première ouverture.
   L'appli s'ouvre en calque plein écran dans un Shadow DOM : le style du site ne la touche pas
   et elle ne touche pas au site (elle lit seulement ses variables de couleur).

   Progression : localStorage, clé « par-coeur », COMMUNE à tous les sites (même origine) :
   un seul niveau, une seule série, et chaque site voit les cartes dues des autres.
   Exception à la règle « pas de localStorage » du projet, comme Pouls.
   Mouvement : coupé si l'appareil demande moins d'animations.

   Deux modes, un seul moteur :
   - dans un site (APPLI = null) : bouton d'en-tête, calque, cartes du seul site SITE ;
   - dans l'appli à part par-coeur/ (APPLI = { sources: [{site, url, nom}], … }) : page pleine, cartes de
     plusieurs sites chargées à la demande (une source par site), identifiants préfixés par le site de chaque
     carte, mascotte de la matière de chaque carte (MASCOTTES). Le code propre à l'appli (accueil, dose du jour)
     est inséré à la place du repère APPLI-CODE par outils/par-coeur/appli.py ; les sites ne l'ont pas. */
(function () {
  "use strict";
  if (window.__parCoeur) return;
  window.__parCoeur = true;

  /* ---------- CONFIG (propre à chaque site, écrit par outils/par-coeur/build.py) ---------- */
  var SITE = "hlp";
  var NOM = "HLP";
  var DONNEES = "par-coeur-data.js?v=a9f6be46";
  var COULEURS = {"fond": "var(--surface, #f7efdd)", "fond2": "var(--pq-hlp-fond, #f1e7d0)", "encre": "var(--pq-hlp-encre, #2b1c11)", "encre2": "var(--pq-hlp-encre2, #6a5440)", "trait": "var(--filet2, #b99e6c)", "acc": "var(--cuivre, #9c2a1b)", "acc-fonce": "var(--cuivre, #9c2a1b)", "sur-acc": "var(--surface, #f7efdd)", "vert": "var(--pq-vert, #4a6a25)", "rouge": "var(--cuivre2, #b8432e)"};
  var POLICES = {"texte": "var(--serif, 'Exlibris Texte', Georgia, serif)", "titre": "var(--titre, 'Exlibris Titrage', Georgia, serif)"};
  var BOUTON = {"avant": "#btn-cherche", "classe": "pq-hlp", "libelle": "Par cœur"};
  var LIENS = [{"ancre": ".onglets:has(> a.actif[href=\"#e1/cartes\"]) + .entre > #fc-zone", "unite": "e1", "place": "avant", "texte": "Apprendre cette entrée par cœur"}, {"ancre": ".onglets:has(> a.actif[href=\"#e2/cartes\"]) + .entre > #fc-zone", "unite": "e2", "place": "avant", "texte": "Apprendre cette entrée par cœur"}, {"ancre": ".onglets:has(> a.actif[href=\"#e3/cartes\"]) + .entre > #fc-zone", "unite": "e3", "place": "avant", "texte": "Apprendre cette entrée par cœur"}, {"ancre": ".onglets:has(> a.actif[href=\"#frise/cartes\"]) + .entre > #fc-zone", "unite": "frise", "place": "avant", "texte": "Apprendre cette entrée par cœur"}, {"ancre": ".entre:has(#e1-1) section.essentiel", "unite": "e1", "texte": "Apprendre cette entrée par cœur"}, {"ancre": ".entre:has(#e2-1) section.essentiel", "unite": "e2", "texte": "Apprendre cette entrée par cœur"}, {"ancre": ".entre:has(#e3-1) section.essentiel", "unite": "e3", "texte": "Apprendre cette entrée par cœur"}, {"ancre": "#frise", "unite": "frise", "texte": "Apprendre la frise par cœur"}];
  var CSS_HOTE = ":root{--pq-hlp-fond:var(--fond);--pq-hlp-encre:var(--encre);--pq-hlp-encre2:var(--encre2);--pq-vert:#4a6a25}@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){--pq-vert:#a9c47f}}:root[data-theme=\"dark\"]{--pq-vert:#a9c47f}.pq-ouvrir.pq-hlp{display:inline-flex;align-items:center;gap:6px;flex:none;height:38px;padding:0 11px 0 9px;margin:0 2px;border:1px solid var(--filet2);border-radius:2px;background:var(--surface);color:var(--encre);cursor:pointer;box-shadow:inset 0 0 0 2px var(--surface),inset 0 0 0 3px color-mix(in srgb,var(--cuivre) 35%,transparent);font-family:var(--serif);font-variant:small-caps;text-transform:lowercase;letter-spacing:.08em;font-size:1rem;font-weight:500;line-height:1}.pq-ouvrir.pq-hlp svg{color:var(--cuivre)}.pq-ouvrir.pq-hlp:hover{border-color:var(--cuivre)}.pq-ouvrir.pq-hlp .pq-pastille{background:var(--cuivre);color:var(--surface);box-shadow:0 0 0 2px var(--fond);font-family:var(--serif);font-variant:normal;letter-spacing:0}@media (max-width:430px){.tete{gap:3px}.tete .ico{width:40px}.tete .marque small{display:none}.pq-ouvrir.pq-hlp{padding:0 8px;gap:5px;letter-spacing:.02em;font-size:.98rem}}@media (max-width:380px){.tete{padding-left:4px;padding-right:4px}.tete .ico{width:36px}.tete .marque{gap:6px}.tete .marque b{font-size:1.25rem}}@media (max-width:355px){.pq-ouvrir.pq-hlp{font-variant:normal;text-transform:none;letter-spacing:0;font-size:1.02rem;padding:0 7px}}@media (max-width:339px){.pq-ouvrir.pq-hlp span{display:none}.pq-ouvrir.pq-hlp{width:38px;padding:0;justify-content:center}}.pq-lien{margin:18px 0 20px;padding:12px 16px;border:1px solid var(--filet2);border-radius:2px;background:var(--surface);color:var(--encre);box-shadow:inset 0 0 0 3px var(--surface),inset 0 0 0 4px var(--filet);font-family:var(--titre);font-size:1.18rem;font-weight:400}.pq-lien:active{transform:none;box-shadow:inset 0 0 0 3px var(--surface),inset 0 0 0 4px var(--cuivre)}.pq-lien:hover{border-color:var(--cuivre)}.pq-lien .pq-i{width:40px;height:40px;border-radius:50%;background:transparent;color:var(--cuivre);border:1px solid var(--cuivre);box-shadow:inset 0 0 0 3px var(--surface),inset 0 0 0 4px color-mix(in srgb,var(--cuivre) 40%,transparent)}.pq-lien small{font-family:var(--serif);font-style:italic;font-size:.82em;color:var(--encre2);opacity:1;margin-top:2px}";
  var MASCOTTE = {"nom": "Lumignon", "svg": "<svg viewBox=\"0 0 120 132\" aria-hidden=\"true\"><ellipse class=\"m-ombre\" cx=\"60\" cy=\"127\" rx=\"40\" ry=\"3.6\"/><g class=\"b-fete m-gloire\"><path class=\"m-rayon\" d=\"M38.3 33.4 L33.3 34.2 M39.5 25.3 L30.8 23.3 M42.0 17.4 L37.9 14.5 M48.6 12.4 L43.7 4.8 M55.8 8.4 L54.8 3.5 M64.0 9.4 L65.7 0.6 M72.0 11.5 L74.7 7.4 M77.2 18.0 L84.6 12.8 M81.4 25.1 L86.3 23.9 M80.7 33.3 L89.6 34.7\"/><path class=\"m-etoile\" d=\"M24 22 l1.6 4 l4 1.6 l-4 1.6 l-1.6 4 l-1.6 -4 l-4 -1.6 l4 -1.6z M96 18 l1.3 3.2 l3.2 1.3 l-3.2 1.3 l-1.3 3.2 l-1.3 -3.2 l-3.2 -1.3 l3.2 -1.3z\"/><\/g><g class=\"m-bougeoir\"><path class=\"m-anse\" d=\"M100 115 c11 -2 14 10 3 12\"/><path class=\"m-plateau2\" d=\"M17 115 v3.5 a43 7.5 0 0 0 86 0 v-3.5z\"/><ellipse class=\"m-plateau\" cx=\"60\" cy=\"115\" rx=\"43\" ry=\"7.5\"/><path class=\"m-bobeche\" d=\"M35 108 h50 l-3 9 q-22 4 -44 0z\"/><path class=\"m-reflet-or\" d=\"M30 114 q8 3 18 3.4\"/><\/g><g class=\"m-chandelle\"><path class=\"m-cire\" d=\"M38 108 V58 q0 -8 9 -8 h26 q9 0 9 8 V108 z\"/><path class=\"m-cire-ombre\" d=\"M74 56 q4 1 4 6 V106 h4 V58 q0 -6 -8 -8z\"/><ellipse class=\"m-dessus\" cx=\"60\" cy=\"53\" rx=\"20\" ry=\"4\"/><path class=\"m-coulure\" d=\"M41 55 q-2 12 3 16 q4 2 4 -4 q0 -6 2 -11z M72 56 q2 8 -1 11 q-3 2 -3 -3 v-7z\"/><path class=\"m-meche\" d=\"M60 50 q-1 -4 0 -7\"/><ellipse class=\"m-joue\" cx=\"45.5\" cy=\"88\" rx=\"4.4\" ry=\"2.6\"/><ellipse class=\"m-joue\" cx=\"74.5\" cy=\"88\" rx=\"4.4\" ry=\"2.6\"/><g class=\"b-yeux\"><ellipse class=\"m-oeil\" cx=\"51\" cy=\"79\" rx=\"3.3\" ry=\"4.4\"/><ellipse class=\"m-oeil\" cx=\"69\" cy=\"79\" rx=\"3.3\" ry=\"4.4\"/><circle class=\"m-reflet\" cx=\"52.2\" cy=\"77.4\" r=\"1.2\"/><circle class=\"m-reflet\" cx=\"70.2\" cy=\"77.4\" r=\"1.2\"/><\/g><path class=\"b-yeux-joie\" d=\"M46.5 80.5 q4.5 -6 9 0 M64.5 80.5 q4.5 -6 9 0\"/><path class=\"b-yeux-dort\" d=\"M46.5 78.5 q4.5 4.5 9 0 M64.5 78.5 q4.5 4.5 9 0\"/><path class=\"m-sourcil b-moue\" d=\"M46 71 q5 -3 9 1 M74 71 q-5 -3 -9 1\"/><path class=\"b-sourire m-bouche\" d=\"M55 88 q5 5 10 0\"/><path class=\"b-ouverte\" d=\"M54 87 q6 10 12 0z\"/><path class=\"b-moue m-bouche\" d=\"M55 92 q5 -4.5 10 0\"/><path class=\"m-bras\" d=\"M38 93 q-8 1 -10 -6 M82 93 q8 1 10 -6\"/><\/g><g class=\"m-feu\"><circle class=\"m-halo\" cx=\"60\" cy=\"31\" r=\"17\"/><g class=\"m-flamme\"><path class=\"m-flamme-ext\" d=\"M60 9 C67 20 72 28 70.5 35.5 C69 42 65 45.5 60 45.5 C55 45.5 51 42 49.5 35.5 C48 28 53.5 20 60 9z\"/><path class=\"m-flamme-int\" d=\"M60 23 C63.5 29 65 34 63.6 38.5 C62.6 41.6 61.4 43 60 43 C58.6 43 57.4 41.6 56.4 38.5 C55 34 56.5 29 60 23z\"/><\/g><\/g><g class=\"b-zzz\"><text x=\"84\" y=\"40\">z<\/text><text x=\"93\" y=\"29\">z<\/text><text x=\"101\" y=\"18\">z<\/text><\/g><\/svg>"};
  var REGLAGES = null;
  /* ---------- fin CONFIG ---------- */
  if (typeof APPLI === "undefined") var APPLI = null;   /* ancien bloc CONFIG sans APPLI : mode site */
  if (typeof MASCOTTES === "undefined") var MASCOTTES = null;
  /* sources des cartes : le site lui-même, ou (appli) chaque site, chargé seulement quand il sert */
  var SOURCES = APPLI ? APPLI.sources : [{ site: SITE, url: DONNEES, nom: NOM }];
  var MASC = MASCOTTES || {};
  if (!APPLI) MASC[SITE] = MASCOTTE;

  /* ============================================================
     PROGRESSION
     ============================================================ */
  var CLE = "par-coeur";
  var INTERVALLES = [0, 1, 3, 7, 14, 30, 60];
  var MAITRISE = 4;   /* boîte à partir de laquelle une carte compte comme acquise */
  var PAQUET_REV = 20, LIBRE_N = 12;

  function etatNeuf() { return { app: "par-coeur", v: 1, cartes: {}, xp: 0, jours: {}, seances: 0, son: true, sites: {} }; }
  function lire() {
    try {
      var t = localStorage.getItem(CLE), e = t && JSON.parse(t);
      if (e && e.app === "par-coeur" && typeof e.cartes === "object") {
        e.jours = e.jours || {}; e.sites = e.sites || {}; e.xp = e.xp || 0;
        return e;
      }
    } catch (x) {}
    return etatNeuf();
  }
  var etat = lire(), stockageOk = true;
  var apresEnregistrer = null;   /* appli à part : rappel quotidien (IndexedDB, pastille de l'icône) */
  function enregistrer() {
    elaguer();
    try { localStorage.setItem(CLE, JSON.stringify(etat)); stockageOk = true; } catch (x) { stockageOk = false; }
    if (window.Compte) Compte.modifie(CLE);   /* synchronisation en ligne si un compte est connecté (commun/compte) */
    if (apresEnregistrer) try { apresEnregistrer(); } catch (x) {}
  }
  var DECALAGE = parseInt(new URLSearchParams(location.search).get("decalage") || "0", 10) || 0;   /* tests : ?decalage=3 */
  function jourNum(d) { return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }
  function aujourdhui() { return jourNum(new Date()) + DECALAGE; }
  function semaine(d) { return Math.floor((d + 3) / 7); }
  function serie() {
    var s = {}, n = 0, w = semaine(aujourdhui());
    Object.keys(etat.jours).forEach(function (d) { s[semaine(+d)] = 1; });
    if (!s[w]) w--;   /* la semaine en cours ne casse pas la série tant qu'elle n'est pas finie */
    while (s[w]) { n++; w--; }
    return n;
  }
  function suivi(id) { return etat.cartes[id] || null; }
  function dueIci() { var d = aujourdhui(), n = 0; for (var id in etat.cartes) { var s = etat.cartes[id]; if (id.indexOf(SITE + ":") === 0 && s.b > 0 && s.due <= d) n++; } return n; }
  function duesAilleurs() {
    var d = aujourdhui(), out = {};
    for (var id in etat.cartes) {
      var s = etat.cartes[id], site = id.split(":")[0];
      if (site !== SITE && s.b > 0 && s.due <= d) out[site] = (out[site] || 0) + 1;
    }
    return out;
  }
  if (navigator.storage && navigator.storage.persist) { try { navigator.storage.persist(); } catch (x) {} }

  /* ============================================================
     CARTES DU SITE
     ============================================================ */
  var DATA = {}, UNITES = [], CARTES = [], CARTE = {};
  function h36(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); }
  /* toutes les cartes chargées, dans l'ordre des sources ; identifiant = site de la carte + empreinte de sa clé */
  function preparer() {
    UNITES = []; CARTES = []; CARTE = {};
    SOURCES.forEach(function (src) {
      var D = DATA[src.site];
      if (!D) return;
      D.unites.forEach(function (u) {
        u.n = UNITES.length; u.site = src.site; UNITES.push(u);
        u.paquets.forEach(function (p, pi) {
          p.u = u; p.n = pi;
          p.cartes.forEach(function (k) {
            k.id = src.site + ":" + h36(k.k);
            k.p = p; k.u = u; k.site = src.site;
            if (!CARTE[k.id]) { CARTE[k.id] = k; CARTES.push(k); }
          });
        });
      });
    });
  }
  /* charge les cartes des sites demandés (tous ceux de SOURCES par défaut), puis fin() ; ko() si l'un échoue */
  function chargerSites(sites, fin, ko) {
    var manque = SOURCES.filter(function (s) { return sites.indexOf(s.site) >= 0 && !DATA[s.site]; }), reste = manque.length, rate = false;
    if (!reste) return fin();
    manque.forEach(function (src) {
      var s = document.createElement("script");
      s.src = src.url;
      s.onload = function () {
        var D = window.PAR_COEUR_DATA && window.PAR_COEUR_DATA[src.site];
        if (!D) return erreur();
        DATA[src.site] = filtrerReserve(D); styleSite(D);
        if (--reste === 0 && !rate) { preparer(); fin(); }
      };
      s.onerror = erreur;
      document.head.appendChild(s);
    });
    function erreur() { if (rate) return; rate = true; (ko || erreurChargement)(); }
  }
  /* sans l'espace réservé : les cartes « rs » (analyse rédigée) disparaissent, le détail des cartes « xrs » aussi */
  function reserveOuverte() { try { return !!window.RESERVE || localStorage.getItem("hub-reserve") === "1"; } catch (e) { return !!window.RESERVE; } }
  function filtrerReserve(D) {
    if (reserveOuverte() || D.filtre) return D;
    D.unites = D.unites.filter(function (u) {
      u.paquets = u.paquets.filter(function (p) {
        p.cartes = p.cartes.filter(function (k) { if (k.xrs) { delete k.x; delete k.xfr; } return !k.rs; });
        return p.cartes.length > 0;
      });
      return u.paquets.length > 0;
    });
    D.filtre = true;
    return D;
  }
  function erreurChargement() { ecran.innerHTML = '<div class="vide"><p>Les cartes n\'ont pas pu être chargées. Vérifie la connexion</p><button class="btn" data-a="fermer">' + (APPLI ? "Revenir" : "Fermer") + '</button></div>'; }
  function charger(fin) { chargerSites(SOURCES.map(function (s) { return s.site; }), fin); }
  function siteDe(id) { return String(id).split(":")[0]; }
  function vues(liste) { return liste.filter(function (k) { return etat.cartes[k.id]; }); }
  function acquises(liste) { return liste.filter(function (k) { var s = etat.cartes[k.id]; return s && s.b >= MAITRISE; }); }
  function cartesU(u) { var t = []; u.paquets.forEach(function (p) { t = t.concat(p.cartes); }); return t; }
  function paquetFait(p) { return p.cartes.every(function (k) { return etat.cartes[k.id]; }); }
  var uniteChoisie = null;   /* chapitre d'où l'appli a été ouverte : « Apprendre » commence par lui */
  function prochainPaquet() {
    if (uniteChoisie) for (var k = 0; k < uniteChoisie.paquets.length; k++) if (!paquetFait(uniteChoisie.paquets[k])) return uniteChoisie.paquets[k];
    for (var i = 0; i < UNITES.length; i++) for (var j = 0; j < UNITES[i].paquets.length; j++) if (!paquetFait(UNITES[i].paquets[j])) return UNITES[i].paquets[j];
    return null;
  }
  function dues() { var d = aujourdhui(); return CARTES.filter(function (k) { var s = etat.cartes[k.id]; return s && s.b > 0 && s.due <= d; }); }

  /* Carte « difficile » : déjà ratée au moins 2 fois et pas encore surmontée, c'est-à-dire avec plus d'échecs que
     de réussites, ou encore dans les petites boîtes (1 ou 2). Elle cesse de l'être quand elle remonte en boîte 3
     avec au moins autant de réussites que d'échecs. Se lit sur l'état seul (s = etat.cartes[id]), sans les cartes. */
  function difficile(s) { return !!s && (s.ko || 0) >= 2 && ((s.ko || 0) > (s.ok || 0) || (s.b || 0) <= 2); }
  /* fragilité : plus elle est haute, plus la carte passe tôt (échecs, petite boîte) */
  function fragilite(s) { return !s ? 0 : (s.ko || 0) * 2 - (s.ok || 0) + (7 - Math.max(1, s.b || 1)) * 1.2 + (difficile(s) ? 20 : 0); }
  function cartesDifficiles(liste) {
    return (liste || CARTES).filter(function (k) { return difficile(etat.cartes[k.id]); })
      .sort(function (a, b) { return fragilite(etat.cartes[b.id]) - fragilite(etat.cartes[a.id]); });
  }
  /* Journal du jour, pour le bilan de la semaine de l'appli : etat.stats[jour][site] = { n: réponses, b: bonnes
     réponses, v: cartes nouvelles, a: cartes devenues acquises (passées en boîte 4) }. Des objets à champs
     numériques : la synchronisation les fusionne en maximum par champ, comme temps et derniers. 60 jours gardés. */
  var JOURNAL_JOURS = 60;
  function journal(site, champ) {
    var d = aujourdhui(), st = etat.stats = etat.stats || {}, j = st[d] = st[d] || {}, x = j[site] = j[site] || {};
    x[champ] = (x[champ] || 0) + 1;
  }
  function elaguer() {
    var st = etat.stats, lim = aujourdhui() - JOURNAL_JOURS;
    if (st) for (var d in st) if (+d < lim) delete st[d];
  }

  /* ============================================================
     OUTILS
     ============================================================ */
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function sansBalises(h) { var d = document.createElement("div"); d.innerHTML = h; return d.textContent.replace(/\s+/g, " ").trim(); }
  function melange(t) { t = t.slice(); for (var i = t.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = t[i]; t[i] = t[j]; t[j] = x; } return t; }
  function pick(t) { return t[Math.floor(Math.random() * t.length)]; }
  function pluriel(n, s, p) { return n + " " + (n > 1 ? (p || s + "s") : s); }
  var reduit = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* niveaux */
  var TITRES = ["Page blanche", "Curieux", "Apprenti", "Fiche bristol", "Surligneur", "Tête bien faite", "Habitué du CDI", "Machine à cartes", "Mémoire vive",
    "Archiviste", "Encyclopédie de poche", "Bachelier en herbe", "Mémoire d'éléphant", "Érudit", "Grand oral", "Mention bien", "Mention très bien",
    "Félicitations du jury", "Major de promo", "Légende du bac"];
  function seuil(n) { return 50 * n * (n - 1); }
  function niveau(xp) { var n = 1; while (xp >= seuil(n + 1)) n++; return n; }
  function titre(n) { return n <= TITRES.length ? TITRES[n - 1] : "Légende du bac ★" + (n - TITRES.length); }

  /* La mascotte : celle du site (CONFIG MASCOTTE = { nom, svg }), sinon Bristol, une fiche bristol à anneau.
     Contrat du SVG (viewBox 0 0 120 132) : classes b-yeux, b-yeux-joie, b-yeux-dort, b-sourire, b-ouverte, b-moue,
     b-zzz, b-fete (accessoire montré à l'accueil et au bilan) ; les humeurs joie / triste / dort les montrent ou les cachent. */
  var SVG_BRISTOL = '<svg viewBox="0 0 120 132" aria-hidden="true">' +
      '<ellipse class="b-ombre" cx="60" cy="127" rx="34" ry="4"/>' +
      '<g class="b-corps">' +
      '<path class="b-bras" d="M20 84 q-12 2 -15 -11"/><path class="b-bras" d="M100 84 q12 2 15 -11"/>' +
      '<path class="b-pied" d="M38 117 h16 v6 h-16z"/><path class="b-pied" d="M66 117 h16 v6 h-16z"/>' +
      '<rect class="b-fiche" x="16" y="30" width="88" height="88" rx="9"/>' +
      '<path class="b-bandeau" d="M25 30 h70 a9 9 0 0 1 9 9 v9 h-88 v-9 a9 9 0 0 1 9 -9z"/>' +
      '<path class="b-ligne" d="M28 100 h64M28 109 h44"/>' +
      '<circle class="b-trou" cx="60" cy="39" r="3.2"/>' +
      '<g class="b-yeux"><ellipse cx="46" cy="70" rx="7" ry="8.5" fill="#fff" stroke="var(--trait)" stroke-width="2.4"/><ellipse cx="74" cy="70" rx="7" ry="8.5" fill="#fff" stroke="var(--trait)" stroke-width="2.4"/>' +
      '<circle class="b-pup" cx="47.5" cy="72" r="3.8"/><circle class="b-pup" cx="75.5" cy="72" r="3.8"/><circle cx="49" cy="70" r="1.3" fill="#fff"/><circle cx="77" cy="70" r="1.3" fill="#fff"/></g>' +
      '<path class="b-yeux-joie" d="M39 73 q7 -9 14 0M67 73 q7 -9 14 0"/>' +
      '<path class="b-yeux-dort" d="M39 71 q7 6 14 0M67 71 q7 6 14 0"/>' +
      '<ellipse class="b-joue" cx="34" cy="84" rx="5" ry="3"/><ellipse class="b-joue" cx="86" cy="84" rx="5" ry="3"/>' +
      '<path class="b-bouche b-sourire" d="M53 85 q7 7 14 0"/>' +
      '<path class="b-bouche b-ouverte" d="M51 83 q9 13 18 0z"/>' +
      '<path class="b-bouche b-moue" d="M53 89 q7 -5 14 0"/>' +
      '<g class="b-fete b-crayon"><path d="M98 22 l14 -14 l6 6 l-14 14z" fill="#f2c14e" stroke="var(--trait)" stroke-width="2" stroke-linejoin="round"/><path d="M98 22 l-3 9 l9 -3z" fill="#f6e3c0" stroke="var(--trait)" stroke-width="2" stroke-linejoin="round"/></g>' +
      '</g><g class="b-zzz"><text x="96" y="30">z</text><text x="104" y="19">z</text><text x="111" y="10">z</text></g></svg>';
  var NOM_MASCOTTE = (MASCOTTE && MASCOTTE.nom) || "Bristol";
  /* site : mascotte de la matière de ce site (appli : celle de la carte en cours) ; sinon celle du site, ou Bristol */
  function bristol(humeur, taille, extra, site) {
    var m = (site && MASC[site]) || MASCOTTE;
    return '<div class="bristol ' + (humeur || "") + ' ' + (extra || "") + '"' + (site && APPLI ? ' data-s="' + esc(site) + '"' : '') + ' style="width:' + (taille || 96) + 'px">' + ((m && m.svg) || SVG_BRISTOL) + '</div>';
  }
  function animer(el, c) { if (!el) return; el.classList.remove("saute", "secoue", "fete"); void el.offsetWidth; el.classList.add(c); }

  /* sons (petits, synthétisés, coupables) */
  var audio = null;
  function son(type) {
    if (etat.son === false) return;
    try {
      audio = audio || new (window.AudioContext || window.webkitAudioContext)();
      if (audio.state === "suspended") audio.resume();
      var N = { ok: [[660, 0], [990, .09]], ko: [[247, 0], [196, .12]], niveau: [[523, 0], [659, .1], [784, .2], [1047, .32]],
        fin: [[523, 0], [659, .12], [784, .24], [1047, .4], [784, .55], [1047, .7]], tourne: [[440, 0]] }[type];
      var t0 = audio.currentTime + .02;
      N.forEach(function (n) {
        var o = audio.createOscillator(), g = audio.createGain();
        o.type = type === "ko" ? "sine" : "triangle"; o.frequency.value = n[0];
        g.gain.setValueAtTime(0, t0 + n[1]);
        g.gain.linearRampToValueAtTime(type === "ko" ? .09 : type === "tourne" ? .05 : .12, t0 + n[1] + .015);
        g.gain.exponentialRampToValueAtTime(.0008, t0 + n[1] + (type === "ko" ? .32 : .28));
        o.connect(g); g.connect(audio.destination); o.start(t0 + n[1]); o.stop(t0 + n[1] + .35);
      });
    } catch (x) {}
  }
  function vibre(ms) { try { if (etat.son !== false && navigator.vibrate) navigator.vibrate(ms); } catch (x) {} }
  function confettis(n) {
    if (reduit) return;
    var box = document.createElement("div"); box.className = "confettis"; box.setAttribute("aria-hidden", "true");
    var c = ["var(--acc)", "#E8473F", "#0E8F87", "#7656E0", "#2FA968", "#F0C24A"];
    for (var i = 0; i < (n || 60); i++) {
      var s = document.createElement("i");
      s.style.cssText = "--x:" + Math.random() * 100 + "vw;--dx:" + (Math.random() * 30 - 15) + "vw;--r:" + (Math.random() * 900 - 450) + "deg;--d:" + (1.6 + Math.random() * 1.6) + "s;--t:" + Math.random() * .4 + "s;background:" + c[i % c.length] + (i % 3 ? "" : ";border-radius:50%");
      box.appendChild(s);
    }
    voile.appendChild(box);
    setTimeout(function () { box.remove(); }, 3800);
  }
  function plusXP(n, ancre) {
    if (reduit || !ancre || !n) return;
    var r = ancre.getBoundingClientRect(), s = document.createElement("div");
    s.className = "xp-vol"; s.textContent = "+" + n + " XP";
    s.style.left = (r.left + r.width / 2) + "px"; s.style.top = (r.top - 6) + "px";
    voile.appendChild(s); setTimeout(function () { s.remove(); }, 1300);
  }
  function compter(el, de, a, ms) {
    if (!el) return;
    if (reduit) { el.textContent = a; return; }
    var t0 = performance.now();
    (function pas(t) { var k = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(de + (a - de) * e); if (k < 1) requestAnimationFrame(pas); })(t0);
  }

  /* ============================================================
     CALQUE (Shadow DOM)
     ============================================================ */
  var hote, racine, voile, barre, ecran, dernierFocus = null, ouvert = false, S = null;
  function construire() {
    if (hote) return;
    hote = document.createElement("div");
    hote.id = "par-coeur";
    document.body.appendChild(hote);
    racine = hote.attachShadow({ mode: "open" });
    var st = document.createElement("style");
    /* noms internes (fond, encre, acc, vert, rouge…) distincts de ceux du site : --ok: var(--ok) serait une boucle */
    st.textContent = ":host{" + Object.keys(COULEURS).map(function (k) { return "--" + k + ":" + COULEURS[k] + ";"; }).join("") +
      "--f-texte:" + POLICES.texte + ";--f-titre:" + POLICES.titre + "}" + CSS;
    racine.appendChild(st);
    voile = document.createElement("div");
    voile.className = "voile";
    voile.setAttribute("role", "dialog");
    voile.setAttribute("aria-modal", "true");
    voile.setAttribute("aria-label", "Par cœur · " + NOM);
    voile.innerHTML = '<div class="barre"></div><div class="ecran" tabindex="-1"></div><div class="annonce" aria-live="polite"></div>';
    racine.appendChild(voile);
    barre = voile.querySelector(".barre"); ecran = voile.querySelector(".ecran");
    voile.addEventListener("click", clic);
    voile.addEventListener("click", volets, true);
    voile.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); retour(); } });
  }
  function styleSite(D) {   /* règles CSS du site utiles au rendu de ses cartes (fractions de PC…), une fois par site */
    if (D.css && !D.__style) {
      var s = document.createElement("style"); s.className = "site"; s.textContent = D.css; racine.insertBefore(s, voile); D.__style = true;
    }
  }
  function annonce(t) { var a = voile.querySelector(".annonce"); a.textContent = ""; setTimeout(function () { a.textContent = t; }, 30); }

  /* ---------- passage d'un écran à l'autre ----------
     sortie(sens) : juste avant que l'écran soit remplacé, une copie de l'écran qui s'en va est posée par-dessus et
     s'efface en glissant (« avant » vers la gauche, « retour » vers la droite, « fondu » sur place) ; l'écran suivant
     arrive en cascade (classe « arrive »). Sous mouvement réduit ou en mode léger, jamais de coupure : la copie
     s'efface sur place (opacité seule) par-dessus l'écran suivant, sans cascade. */
  function calmeMv() { return reduit || document.documentElement.classList.contains("leger"); }
  function mouvementOk() { return !calmeMv() && !document.hidden && !!voile && voile.classList.contains("on"); }
  /* mode calme : un fondu d'opacité (WAAPI, que la règle du mode léger ne touche pas) */
  function fonduCalme(el, de, a, ms, fin) {
    var x = null;
    if (el && el.animate && calmeMv() && !document.hidden) try { x = el.animate([{ opacity: de }, { opacity: a }], { duration: ms || 180, easing: "ease-out", fill: fin ? "forwards" : "none" }); } catch (e) { x = null; }
    if (fin) { if (!x) fin(); else { var f = false, g = function () { if (f) return; f = true; fin(); try { x.cancel(); } catch (e) {} }; x.onfinish = x.oncancel = g; setTimeout(g, (ms || 180) + 300); } }
    return x;
  }
  var derniereSortie = 0;
  function sortie(sens) {
    var doux = calmeMv();
    if (document.hidden || !voile || !voile.classList.contains("on")) return;
    if (!ecran.firstElementChild || !ecran.animate || Date.now() - derniereSortie < 120) return;
    var r = ecran.getBoundingClientRect();
    if (!r.width || !r.height) return;
    derniereSortie = Date.now();
    var c = ecran.cloneNode(true), y = ecran.scrollTop, nav = ecran.querySelector(".ap-nav"), bas = nav ? Math.max(0, r.bottom - nav.getBoundingClientRect().top) : 0;
    [].forEach.call(c.querySelectorAll(".ap-nav"), function (n) { n.remove(); });   /* la barre d'onglets de l'appli reste en place */
    [].forEach.call(c.querySelectorAll("[id]"), function (n) { n.removeAttribute("id"); });
    c.className = "ecran pc-fantome"; c.removeAttribute("tabindex"); c.setAttribute("aria-hidden", "true"); c.inert = true;
    c.style.cssText = "position:absolute;margin:0;box-sizing:border-box;left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px;overflow:hidden;pointer-events:none;z-index:1";
    if (bas) c.style.clipPath = "inset(0 0 " + bas + "px 0)";   /* la barre d'onglets du bas reste nette */
    voile.appendChild(c);
    c.scrollTop = y;
    var dx = doux || sens === "fondu" ? 0 : sens === "retour" ? 26 : -26;
    var a = c.animate([{ opacity: 1, transform: "none" }, { opacity: 0, transform: "translateX(" + dx + "px)" }], { duration: doux ? 220 : 200, easing: doux ? "ease-out" : "cubic-bezier(.4,0,1,1)", fill: "forwards" });
    function ote() { c.remove(); }
    a.onfinish = a.oncancel = ote;
    setTimeout(ote, 800);
    if (doux) return;   /* mode calme : pas de cascade, l'écran suivant est déjà là sous la copie qui s'efface */
    ecran.classList.remove("arrive", "arrive-r"); void ecran.offsetWidth;
    ecran.classList.add(sens === "retour" ? "arrive-r" : "arrive");
    clearTimeout(sortie.t);
    sortie.t = setTimeout(function () {   /* fin de l'arrivée : les blocs arrivés ne rejouent pas leur propre animation */
      [].forEach.call(ecran.children, function (n) { if (!/\b(pied|ap-nav|ap-go|ap-cale)\b/.test(n.className)) n.style.animation = "none"; });
      ecran.classList.remove("arrive", "arrive-r");
    }, 700);
  }
  /* un chapitre du parcours se déplie ou se replie en glissant */
  function plier(sec, o) {
    if (!mouvementOk() || !sec.animate) { sec.classList.toggle("ouverte", o); fonduCalme(sec, .3, 1, 180); return; }
    if (sec._pl) sec._pl.cancel();
    var h0 = sec.offsetHeight, h1, cs = getComputedStyle(sec), t = sec.firstElementChild;
    if (o) { sec.classList.add("ouverte"); h1 = sec.offsetHeight; }
    else h1 = t.offsetHeight + (parseFloat(cs.borderTopWidth) || 0) + (parseFloat(cs.borderBottomWidth) || 0) + (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.paddingBottom) || 0);   /* repliée seulement à la fin du glissé */
    var a = sec.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(420, 180 + Math.abs(h1 - h0) * .3), easing: "cubic-bezier(.2,.8,.2,1)" });
    sec._pl = a;
    a.onfinish = function () { sec._pl = null; if (!o) sec.classList.remove("ouverte"); };
    a.oncancel = function () { sec._pl = null; };
  }
  /* les volets (En français, Le détail, Comment ça marche) s'ouvrent et se referment en douceur */
  function volets(e) {
    if (document.hidden) return;
    var s = e.target.closest ? e.target.closest("summary") : null;
    if (!s || e.target.closest("a, button, input")) return;
    var d = s.parentElement;
    if (!d || d.tagName !== "DETAILS" || !d.animate) return;
    if (!mouvementOk()) {   /* mode calme : le volet s'ouvre ou se ferme en fondu */
      if (!calmeMv()) return;
      e.preventDefault();
      d.open = !d.open;
      fonduCalme(d, .3, 1, 180);
      return;
    }
    e.preventDefault();
    if (d._mv) d._mv.cancel();
    var ouvrir = !d.open, h0 = d.offsetHeight;
    if (ouvrir) d.open = true;
    var cs = getComputedStyle(d), hs = s.offsetHeight + (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.paddingBottom) || 0) + (parseFloat(cs.borderTopWidth) || 0) + (parseFloat(cs.borderBottomWidth) || 0);
    var h1 = ouvrir ? d.offsetHeight : hs, ov = d.style.overflow;
    d.style.overflow = "clip";
    var a = d.animate([{ height: h0 + "px" }, { height: h1 + "px" }], { duration: Math.min(400, 180 + Math.abs(h1 - h0) * .3), easing: "cubic-bezier(.2,.8,.2,1)" });
    d._mv = a;
    a.onfinish = function () { d._mv = null; d.style.overflow = ov; if (!ouvrir) d.open = false; };
    a.oncancel = function () { d._mv = null; d.style.overflow = ov; };
  }

  function ouvrir(uniteId) {
    construire();
    etat = lire();
    if (!APPLI) etat.sites[SITE] = { nom: NOM, url: location.pathname };
    if (ouvert) return;
    ouvert = true;
    dernierFocus = document.activeElement;
    document.documentElement.style.overflow = "hidden";
    voile.classList.remove("sort");
    voile.classList.add("on");
    if (APPLI) { voile.classList.add("page"); return APPLI_DEBUT(); }   /* appli : page pleine, jamais fermée */
    if (!calmeMv()) { voile.classList.remove("entre"); void voile.offsetWidth; voile.classList.add("entre"); }
    else fonduCalme(voile, 0, 1, 200);
    history.pushState({ parCoeur: 1 }, "");
    ecran.innerHTML = '<div class="vide">' + bristol("", 90, "flotte") + '<p>Chargement des cartes…</p></div>';
    charger(function () {
      uniteChoisie = null;
      UNITES.forEach(function (u) { if (u.id === uniteId) uniteChoisie = u; });
      if (uniteId) deplies[uniteId] = true;
      sortie("fondu");
      accueil();
    });
  }
  function fermer(parHistorique) {
    if (!ouvert || APPLI) return;
    if (S) S = null;
    ouvert = false;
    if (mouvementOk() && voile.animate) {   /* le calque s'efface avant de disparaître */
      voile.classList.add("sort");
      setTimeout(function () { if (!ouvert) voile.classList.remove("on", "seance", "sort"); }, 220);
    } else if (calmeMv() && voile.animate && !document.hidden) {   /* mode calme : en fondu */
      voile.style.pointerEvents = "none";
      fonduCalme(voile, 1, 0, 180, function () { voile.style.pointerEvents = ""; if (!ouvert) voile.classList.remove("on", "seance"); });
    } else voile.classList.remove("on", "seance");
    document.documentElement.style.overflow = "";
    majBouton();
    if (!parHistorique) history.back();
    if (dernierFocus && dernierFocus.focus) try { dernierFocus.focus({ preventScroll: true }); } catch (x) {}
  }
  function retour() { if (S) quitterSeance(); else if (!APPLI) fermer(); }
  var attente = null;   /* action à lancer une fois revenu à l'accueil de l'appli (bouton « Paquet suivant »…) */
  function puis(f) { attente = f; history.back(); }
  window.addEventListener("popstate", function () {
    if (!ouvert) return;
    if (S) {
      S = null; voile.classList.remove("seance");
      sortie("retour");
      var f = attente; attente = null;
      if (f) f(); else accueil();
    } else if (!APPLI) fermer(true);
  });

  /* ============================================================
     ACCUEIL DE L'APPLI
     ============================================================ */
  var deplies = {};
  function majBarre(enSeance) {
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1);
    barre.innerHTML = enSeance
      ? '<button class="rond" data-a="quitter" aria-label="Quitter la séance">' + IC.x + '</button><div class="prog" aria-hidden="true"><i style="width:0"></i></div><div class="combo" aria-live="polite"></div>'
      : '<button class="rond" data-a="fermer" aria-label="Revenir au site">' + IC.x + '</button>' +
        '<div class="b-titre"><b>Par cœur</b><span>' + esc(NOM) + '</span></div>' +
        '<div class="pastilles"><span class="pastille" title="Série de semaines">' + IC.feu + serie() + '</span>' +
        '<span class="pastille niv" title="' + esc(titre(n)) + ' · ' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP">Niv. ' + n + '</span></div>';
  }
  function message(nd, pro) {
    var h = new Date().getHours(), pr = window.Compte && Compte.profil() ? Compte.profil().nom : "";
    var salut = (h >= 5 && h < 18 ? "Bonjour" : "Bonsoir") + (pr ? " " + pr : "") + ".";
    if (!vues(CARTES).length) return salut + " " + pluriel(CARTES.length, "carte") + " à découvrir";
    if (nd) return salut + " " + pluriel(nd, "carte à revoir", "cartes à revoir") + " aujourd'hui";
    if (pro) return salut + " Rien à revoir pour l'instant";
    return "Toutes les cartes de ce site sont vues";
  }
  function accueil() {
    S = null;
    voile.classList.remove("seance");
    ecran.style.paddingBottom = ""; if (obsPied) obsPied.disconnect();
    majBarre(false);
    var nd = dues().length, pro = prochainPaquet(), nv = vues(CARTES).length, na = acquises(CARTES).length;
    var ail = duesAilleurs(), ailH = Object.keys(ail).filter(function (s) { return etat.sites[s]; }).map(function (s) {
      return '<a href="' + esc(etat.sites[s].url) + '">' + esc(etat.sites[s].nom) + ' : ' + ail[s] + '</a>';
    }).join("");
    var n = niveau(etat.xp), bas = seuil(n), haut = seuil(n + 1);
    var h = '<div class="tete">' + bristol(nd ? "" : (pro ? "" : "dort"), 92, "flotte") + '<div class="bulle">' + esc(message(nd, pro)) + '</div></div>';
    h += '<div class="actions">';
    if (nd) h += '<button class="btn grand acc" data-a="reviser">' + IC.boucle + '<span>Réviser <small>' + pluriel(Math.min(nd, PAQUET_REV), "carte") + (nd > PAQUET_REV ? ' sur ' + nd : '') + '</small></span></button>';
    if (pro) h += '<button class="btn grand ' + (nd ? '' : 'acc') + '" data-a="apprendre" data-u="' + pro.u.n + '" data-p="' + pro.n + '">' + IC.plus + '<span>Apprendre <small>' + esc(pro.u.court) + ' · ' + esc(pro.titre) + '</small></span></button>';
    if (nv >= 4) h += '<button class="btn grand" data-a="libre">' + IC.de + '<span>Entraînement libre <small>boîtes inchangées</small></span></button>';
    var ndif = cartesDifficiles().length;
    if (ndif >= 3) h += '<button class="btn grand" data-a="difficiles">' + IC.cible + '<span>Mes cartes difficiles <small>' + pluriel(ndif, "carte ratée plusieurs fois", "cartes ratées plusieurs fois") + (ndif > LIBRE_N ? ' · ' + LIBRE_N + ' par séance' : '') + '</small></span></button>';
    h += '</div>';
    if (ailH) h += '<div class="ailleurs"><b>À revoir dans tes autres matières</b>' + ailH + '</div>';
    h += '<div class="stats"><div><b>' + nv + '</b><span>vues sur ' + CARTES.length + '</span></div><div><b>' + na + '</b><span>acquises</span></div><div><b>' + nd + '</b><span>à revoir</span></div></div>';
    h += '<h2 class="sec">Le parcours</h2>';
    var D = dues();
    UNITES.forEach(function (u) { h += uniteHTML(u, D, pro); });
    h += '<h2 class="sec">Profil</h2><div class="profil">' +
      '<div class="p-niv">' + bristol("joie", 64) + '<div><b>Niveau ' + n + ' · ' + esc(titre(n)) + '</b><div class="jauge"><i style="width:' + Math.round((etat.xp - bas) / (haut - bas) * 100) + '%"></i></div><small>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP · série de ' + pluriel(serie(), "semaine") + '</small></div></div>' +
      '<label class="ligne"><input type="checkbox" data-a="son"' + (etat.son !== false ? ' checked' : '') + '> Sons et vibrations</label>' +
      (window.Compte ? '<div class="compte-pq"></div>' : '') +
      '<details><summary>Comment ça marche</summary><p>Un paquet = quelques cartes nouvelles : tu les découvres, tu les reconnais parmi d\'autres, puis tu les retrouves de tête. Ensuite chaque carte revient le lendemain, puis à 3, 7, 14, 30 et 60 jours si tu la sais ; une carte ratée revient le lendemain. Elle est acquise à partir de la boîte 4. Pas de séance obligatoire</p>' +
      '<p>Progression commune à tous les sites de révision : un seul niveau, une seule série. Sur un autre appareil : connexion Google (carte « Compte »), ou fichier enregistré ici puis rouvert là-bas</p>' +
      '<div class="ligne-btn"><button class="btn petit" data-a="exporter">Enregistrer ma progression</button><label class="btn petit">Reprendre une progression<input type="file" accept=".json,application/json" data-a="importer" hidden></label></div></details>' +
      (stockageOk ? '' : '<p class="alerte">Ce navigateur refuse l\'enregistrement : ta progression sera perdue en fermant la page</p>') + '</div>';
    ecran.innerHTML = h;
    ecran.scrollTop = 0;
    if (window.Compte) Compte.carte(ecran.querySelector(".compte-pq"));
    var f = ecran.querySelector(".actions .btn"); if (f) f.focus({ preventScroll: true });
    var cb = ecran.querySelector("[data-a=son]"); if (cb) cb.onchange = function () { etat.son = cb.checked; enregistrer(); };
    var fi = ecran.querySelector("[data-a=importer]"); if (fi) fi.onchange = function () { importer(fi.files[0]); };
  }
  /* un chapitre (une unité) du parcours : en-tête qui se déplie, boutons du chapitre, paquets */
  function uniteHTML(u, D, pro) {
    var t = cartesU(u), v = vues(t).length, a = acquises(t).length, ouv = deplies[u.id] !== undefined ? deplies[u.id] : (pro && pro.u === u);
    return '<section class="unite' + (ouv ? ' ouverte' : '') + '" id="u-' + esc(u.id) + '"><button class="u-tete" data-a="deplier" data-u="' + u.n + '" aria-expanded="' + !!ouv + '">' +
      '<span class="u-t"><b>' + esc(u.court) + '</b><small>' + v + ' / ' + t.length + ' vues · ' + a + ' acquises</small></span>' +
      '<span class="u-jauge" aria-hidden="true"><i style="width:' + Math.round(v / t.length * 100) + '%"></i><i class="a" style="width:' + Math.round(a / t.length * 100) + '%"></i></span>' + IC.chevron + '</button>' +
      actionsU(u, t, D) +
      '<ol class="noeuds">' + u.paquets.map(function (p, i) {
        var fait = paquetFait(p), acq = fait && acquises(p.cartes).length === p.cartes.length, prochain = p === pro;
        return '<li style="--dx:' + [0, 44, 66, 44, 0, -44, -66, -44][i % 8] + 'px"><button class="noeud' + (fait ? ' fait' : '') + (acq ? ' acq' : '') + (prochain ? ' prochain' : '') + '" data-a="paquet" data-u="' + u.n + '" data-p="' + i + '" aria-label="' + esc(p.titre) + (fait ? ' (vu)' : '') + '">' +
          (acq ? IC.etoile : fait ? IC.coche : '<span>' + (i + 1) + '</span>') + '</button><span class="n-t">' + esc(p.titre) + ' <small>' + pluriel(p.cartes.length, "carte") + '</small></span></li>';
      }).join("") + '</ol></section>';
  }
  /* boutons d'un chapitre déplié : réviser ses cartes dues, s'entraîner sur ses cartes vues, ses cartes difficiles */
  function actionsU(u, t, D) {
    var nd = D.filter(function (k) { return k.u === u; }).length, nv = vues(t).length, ndif = cartesDifficiles(t).length, h = "";
    if (APPLI && premierNonFait(u)) h += '<button class="btn petit' + (nd ? '' : ' acc') + '" data-a="u-apprendre" data-u="' + u.n + '">' + IC.plus + '<span>Apprendre</span></button>';
    if (nd) h += '<button class="btn petit acc" data-a="u-reviser" data-u="' + u.n + '">' + IC.boucle + '<span>Réviser · ' + Math.min(nd, PAQUET_REV) + '</span></button>';
    if (nv >= 4) h += '<button class="btn petit" data-a="u-libre" data-u="' + u.n + '">' + IC.de + '<span>S\'entraîner</span></button>';
    if (ndif >= 3) h += '<button class="btn petit" data-a="u-difficiles" data-u="' + u.n + '">' + IC.cible + '<span>Difficiles · ' + Math.min(ndif, LIBRE_N) + '</span></button>';
    return h ? '<div class="u-act" role="group" aria-label="' + esc(u.court) + '">' + h + '</div>' : '';
  }
  function importer(f) {
    if (!f) return;
    var r = new FileReader();
    r.onload = function () {
      try {
        var e = JSON.parse(r.result);
        if (!e || e.app !== "par-coeur" || typeof e.cartes !== "object") throw 0;
        if (!confirm("Remplacer la progression de ce téléphone par celle du fichier ?")) return;
        etat = e; etat.jours = etat.jours || {}; etat.sites = etat.sites || {}; enregistrer(); accueil();
      } catch (x) { alert("Ce fichier n'est pas une progression « Par cœur »"); }
    };
    r.readAsText(f);
  }
  function exporter() {
    var a = document.createElement("a"), d = new Date();
    a.href = URL.createObjectURL(new Blob([JSON.stringify(etat)], { type: "application/json" }));
    a.download = "par-coeur-" + d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0") + ".json";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  }

  function clic(e) {
    var b = e.target.closest("[data-a]");
    if (!b || b.tagName === "INPUT") return;
    var a = b.getAttribute("data-a");
    if (b.tagName === "A") return;
    if (a === "fermer") return APPLI ? accueil() : fermer();
    if (a === "quitter") return quitterSeance();
    if (a === "reviser") return demarrer("revision");
    if (a === "libre") return demarrer("libre");
    if (a === "difficiles") return demarrer("difficiles");
    if (a === "exporter") return exporter();
    if (a === "u-reviser" || a === "u-libre" || a === "u-difficiles")
      return demarrer({ "u-reviser": "revision", "u-libre": "libre", "u-difficiles": "difficiles" }[a], null, null, UNITES[+b.getAttribute("data-u")]);
    if (a === "u-apprendre") { var uu = UNITES[+b.getAttribute("data-u")], pp = premierNonFait(uu); return pp && demarrer("apprendre", pp, null, uu); }
    if (a === "apprendre" || a === "paquet") {
      var p = UNITES[+b.getAttribute("data-u")].paquets[+b.getAttribute("data-p")];
      return demarrer(paquetFait(p) ? "repasse" : "apprendre", p, null, APPLI ? p.u : null);
    }
    if (a === "deplier") {
      var u = UNITES[+b.getAttribute("data-u")], sec = b.parentNode, o = !sec.classList.contains("ouverte");
      deplies[u.id] = o; plier(sec, o); b.setAttribute("aria-expanded", o);
    }
  }

  /* ============================================================
     SÉANCES
     type : apprendre (cartes nouvelles d'un paquet), revision (cartes dues),
            libre (cartes vues, boîtes inchangées), repasse (un paquet déjà vu, boîtes inchangées)
     étapes : decouvre, qcm, rappel
     ============================================================ */
  function nouvelleS(type, etapes, extra) {
    var s = { type: type, etapes: etapes, j: 0, reprises: {}, bons: 0, total: 0, rates: [], xp: 0, combo: 0, comboMax: 0, xpAvant: etat.xp,
              tm: Date.now(), duree: 0, parSite: {} };
    for (var k in (extra || {})) s[k] = extra[k];
    return s;
  }
  /* temps réellement passé : chaque réponse ajoute le temps écoulé depuis la précédente (plafonné à 2 min 30,
     page cachée exclue) au total de la séance et à celui du jour ; il affine aussi la durée moyenne de chaque
     type d'exercice (etat.durees, en secondes), qui sert à remplir la dose du jour de l'appli */
  function chrono(type) {
    if (!S) return;
    var t = Date.now(), dt = Math.min(t - S.tm, 150000), d = aujourdhui();
    S.tm = t;
    if (dt <= 0) return;
    S.duree += dt;
    etat.temps = etat.temps || {};
    etat.temps[d] = Math.round((etat.temps[d] || 0) + dt / 1000);
    if (type && dt >= 2000 && dt < 150000) {   /* une réponse en moins de 2 s ne dit rien de la durée d'un exercice */
      etat.durees = etat.durees || {};
      var m = etat.durees[type];
      etat.durees[type] = Math.round(typeof m === "number" ? m * .8 + dt / 1000 * .2 : dt / 1000);
    }
  }
  document.addEventListener("visibilitychange", function () {
    if (!S) return;
    if (document.hidden) { chrono(); S.cache = true; } else if (S.cache) { S.tm = Date.now(); S.cache = false; }
  });
  /* activité par matière (site) : dernier jour, et bilan de la séance */
  function activite(site, bon, neuve) {
    var d = aujourdhui();
    etat.derniers = etat.derniers || {};
    etat.derniers[site] = d;
    var p = S.parSite[site] = S.parSite[site] || { bons: 0, total: 0, neuves: 0 };
    if (neuve) p.neuves++; else { p.total++; if (bon) p.bons++; }
  }
  function distracteurs(k, n) {
    var rt = sansBalises(k.r), vus = {}; vus[rt] = 1;
    var memeU = [], autres = [];
    melange(CARTES).forEach(function (c) {
      if (c === k || c.g !== k.g || c.site !== k.site) return;
      var t = sansBalises(c.r); if (vus[t]) return; vus[t] = 1;
      (c.u === k.u ? memeU : autres).push(c);
    });
    return memeU.concat(autres).slice(0, n);
  }
  function peutQCM(k) { return k.g && distracteurs(k, 3).length === 3; }
  /* exercice principal d'une carte : citation à trous, réponse à points clés, ou carte de tête */
  function principal(k) { return k.cit ? "trous" : k.pts ? "points" : "rappel"; }
  function court(h, n) { var t = sansBalises(h); return t.length <= (n || 110) ? t : ""; }
  /* ============================================================
     RÉPONSE TAPÉE : pour les cartes dont la réponse est courte et précise (une date, un nom, un terme).
     Règle, tirée des groupes g que posent les extracteurs (outils/par-coeur/sites/*.py) :
     - sens direct (q → r) : g date (DNL : la date d'un événement), auteur (philo : l'auteur d'une idée, d'un
       concept), qui (ACL : qui le dit ?), poeme (ACL oral : quel poème ?), oeuvre (ACL oral : l'auteur d'une
       œuvre), issue (ACL oral : la key issue) ;
     - sens inverse (r → q, cartes inv seulement) : définition → terme (g def, def1 à def4, definition, oral-def,
       terme, concept), portrait → personne (personne, perso), auteur et date → titre (oeuvre) ;
     - et la réponse attendue est du texte brut (au plus i, b, em, strong, q et les span pq-date / pq-nom) qui fait
       30 caractères au plus, une fois ôtés les compléments entre parenthèses et ce qui suit « · ».
     Jamais pour une carte à citation (cit) ou à points clés (pts), ni pour une formule ou une unité (HTML de PC).
     Tolérance : casse, accents, ponctuation et article de tête ignorés ; une faute de frappe (une lettre en trop,
     en moins, changée ou deux lettres inversées) dans un mot de plus de 4 lettres = « Presque », compté juste ;
     un nom de personne : le nom de famille seul suffit (avec sa particule ou sans) ; plusieurs personnes : toutes,
     dans n'importe quel ordre ; un personnage : un de ses noms ; une date : l'année suffit, mais un jour ou un mois
     tapé en plus doit être juste (mois en anglais ou en français, ou 24/10/1929).
     ============================================================ */
  var TAPE_DIRECT = { date: "date", auteur: "nom", qui: "perso", poeme: "titre", oeuvre: "nom", issue: "terme" };
  var TAPE_INVERSE = { def: "terme", def1: "terme", def2: "terme", def3: "terme", def4: "terme", definition: "terme", "oral-def": "terme",
    terme: "terme", concept: "terme", personne: "nom", perso: "perso", oeuvre: "titre" };
  var TAPE_PART = 2 / 3;   /* part des cartes concernées posées en réponse tapée plutôt que de tête */
  function brut(h) {
    var t = String(h).replace(/<\/?(?:i|b|em|strong|q)>/g, "").replace(/<span class="pq-(?:date|nom)">|<\/span>/g, "");
    return /</.test(t) ? null : sansBalises(t);
  }
  function sansParentheses(t) { return t.replace(/\s*\([^)]*\)/g, "").trim(); }
  function principale(t) { return sansParentheses(t.split(" · ")[0]); }
  /* ce qu'il faut taper pour la carte k, posée à l'endroit ou à l'envers ; null si elle ne s'y prête pas */
  function tapeInfo(k, inv) {
    var memo = k.__tape || (k.__tape = {}), c = inv ? "i" : "d";
    if (c in memo) return memo[c];
    var info = null, genre = k.cit || k.pts || !k.g ? null : inv ? (k.inv && TAPE_INVERSE[k.g]) : TAPE_DIRECT[k.g];
    var t = genre ? brut(inv ? k.q : k.r) : null;
    if (t && genre === "date") { var d = lireDate(t); if (d.annees.length) info = { genre: genre, d: d }; }
    else if (t) { var p = principale(t); if (p && p.length <= 30 && normT(p).length >= 2) info = { genre: genre, t: t, p: p }; }
    return (memo[c] = info);
  }
  function sensTape(k) { var s = []; if (tapeInfo(k, false)) s.push(false); if (tapeInfo(k, true)) s.push(true); return s; }
  /* texte comparable : minuscules, sans accents ni ponctuation, sans article de tête */
  function normT(s) {
    var t = " " + String(s).toLowerCase().replace(/œ/g, "oe").replace(/æ/g, "ae").replace(/ß/g, "ss").normalize("NFD").replace(/[\u0300-\u036f]/g, "")
      .replace(/&/g, " and ").replace(/[^\p{L}\p{N}]+/gu, " ") + " ";
    return t.replace(/^ (?:the|a|an|le|la|les|l|un|une|des) (?=\S)/, " ").trim();
  }
  /* une seule faute de frappe : une lettre changée, en trop, en moins, ou deux lettres voisines inversées */
  function unPres(a, b) {
    if (a === b) return true;
    var la = a.length, lb = b.length, i = 0;
    if (Math.abs(la - lb) > 1) return false;
    while (i < la && i < lb && a[i] === b[i]) i++;
    if (la === lb) return a.slice(i + 1) === b.slice(i + 1) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
    return la > lb ? a.slice(i + 1) === b.slice(i) : a.slice(i) === b.slice(i + 1);
  }
  function comparer(x, f) {   /* x tapé, f forme attendue, tous deux normalisés */
    if (!x || !f) return null;
    if (x === f) return "exact";
    if (x.replace(/ /g, "") === f.replace(/ /g, "")) return "presque";
    var a = x.split(" "), b = f.split(" "), diff = -1;
    if (a.length !== b.length) return null;
    for (var i = 0; i < b.length; i++) if (a[i] !== b[i]) { if (diff >= 0) return null; diff = i; }
    return b[diff].length > 4 && unPres(a[diff], b[diff]) ? "presque" : null;
  }
  function meilleur(x, formes) {
    var r = null;
    formes.forEach(function (f) { var c = comparer(x, f); if (c === "exact" || (c && !r)) r = c; });
    return r;
  }
  var PARTICULES = { von: 1, van: 1, de: 1, d: 1, du: 1, der: 1, den: 1, da: 1, di: 1, del: 1, della: 1, la: 1, le: 1, ten: 1, ter: 1, al: 1, el: 1, bin: 1, ibn: 1 };
  function formesPersonne(n) {
    var w = normT(sansParentheses(n)).split(" ").filter(Boolean), out = [w.join(" ")], j = w.length - 1;
    if (w.length < 2) return out;
    if (/^(?:i|ii|iii|iv|v|vi|vii|viii|ix|x|xi|xii|xiv|xv|xvi|jr|sr)$/.test(w[j])) { out.push(w.slice(0, j).join(" ")); return out; }   /* Nicholas II, Victor Emmanuel III */
    out.push(w[j]);
    while (j > 0 && PARTICULES[w[j - 1]]) { j--; out.push(w.slice(j).join(" ")); }   /* de Gaulle, von Hindenburg */
    return out;
  }
  var TITRES_PERSO = { mr: 1, mrs: 1, miss: 1, ms: 1, dr: 1, sir: 1, lady: 1, lord: 1, father: 1, mother: 1, uncle: 1, aunt: 1, sister: 1, brother: 1, the: 1 };
  function formesPerso(t) {
    var main = t.split(" · ")[0], sans = sansParentheses(main), out = [normT(sans)];
    (main.match(/\(([^)]*)\)/g) || []).forEach(function (x) { out.push(normT(x.slice(1, -1))); });
    sans.split(/\s*,\s*/).forEach(function (x) { out.push(normT(x)); });
    sans.split(/\s+/).forEach(function (w) {
      if (/^\p{Lu}/u.test(w) && !/['’]s$/.test(w) && !TITRES_PERSO[normT(w)] && normT(w).length >= 3) out.push(normT(w));
    });
    return out.filter(Boolean);
  }
  function formesTerme(t, p) {
    var out = [normT(p), normT(t.split(" · ")[0])];
    p.split(/\s+\/\s+/).forEach(function (x) { out.push(normT(x)); });   /* « stock market / stock exchange » : l'un ou l'autre */
    return out.filter(Boolean);
  }
  /* dates : années, mois, jours d'un texte (« 24 Oct. 1929 », « 1918–19 », « 28–29 Oct. 1929 », « 1980s », « 24/10/1929 ») */
  var MOIS = { jan: 1, january: 1, janv: 1, janvier: 1, feb: 2, february: 2, fev: 2, fevr: 2, fevrier: 2, mar: 3, march: 3, mars: 3, apr: 4, april: 4, avr: 4, avril: 4,
    may: 5, mai: 5, jun: 6, june: 6, juin: 6, jul: 7, july: 7, juil: 7, juillet: 7, aug: 8, august: 8, aou: 8, aout: 8, sep: 9, sept: 9, september: 9, septembre: 9,
    oct: 10, october: 10, octobre: 10, nov: 11, november: 11, novembre: 11, dec: 12, december: 12, decembre: 12 };
  function lireDate(t) {
    var s = " " + String(t).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[–—‑]/g, "-") + " ", A = {}, M = {}, J = {};
    function plage(o, a, b) { if (b >= a && b - a <= 40) for (var x = a; x <= b; x++) o[x] = 1; else { o[a] = 1; o[b] = 1; } }
    s = s.replace(/\b(\d{1,2})[\/.](\d{1,2})[\/.](\d{4})\b/g, function (_, d, m, y) { J[+d] = 1; M[+m] = 1; A[+y] = 1; return " "; })
      .replace(/\b(\d{4})-(\d{1,2})-(\d{1,2})\b/g, function (_, y, m, d) { J[+d] = 1; M[+m] = 1; A[+y] = 1; return " "; })
      .replace(/\b(\d{3})0s\b/g, function (_, x) { plage(A, +x * 10, +x * 10 + 9); return " "; })
      .replace(/\b(\d{4})\s*-\s*(\d{4}|\d{2})\b/g, function (_, a, b) { a = +a; b = b.length === 2 ? Math.floor(a / 100) * 100 + +b : +b; plage(A, a, b); return " "; })
      .replace(/\b(\d{4})\b/g, function (_, y) { A[+y] = 1; return " "; })
      .replace(/\b(\d{1,2})\s*-\s*(\d{1,2})\b/g, function (_, a, b) { plage(J, +a, +b); return " "; });
    s.replace(/\b(\d{1,2})(?:st|nd|rd|th|er|e)?\b/g, function (_, d) { if (+d >= 1 && +d <= 31) J[+d] = 1; return _; });
    s.replace(/[a-z]+/g, function (w) { if (MOIS[w]) M[MOIS[w]] = 1; return w; });
    function cles(o) { return Object.keys(o).map(Number); }
    return { annees: cles(A), mois: cles(M), jours: cles(J) };
  }
  function dans(t, e) { return t.every(function (x) { return e.indexOf(x) >= 0; }); }
  /* « exact », « presque » (une petite faute, compté juste) ou « faux » */
  function verifierTape(info, saisie) {
    var x = normT(saisie);
    if (!x) return "faux";
    if (info.genre === "date") {
      var e = info.d, u = lireDate(saisie);
      if (!u.annees.length || !dans(u.annees, e.annees)) return "faux";
      if (u.mois.length && e.mois.length && !dans(u.mois, e.mois)) return "faux";
      if (u.jours.length && e.jours.length && !dans(u.jours, e.jours)) return "faux";
      return "exact";
    }
    if (info.genre === "nom") {
      var pers = info.p.split(/\s+(?:and|et)\s+|\s*&\s*|\s*,\s*/).filter(Boolean).map(formesPersonne);
      var parts = saisie.split(/\s+(?:and|et)\s+|\s*[&,\/+]\s*/i).map(normT).filter(Boolean);
      if (pers.length === 1) return meilleur(x, pers[0]) || "faux";
      if (parts.length !== pers.length) return "faux";
      var res = "exact", pris = {};
      for (var i = 0; i < pers.length; i++) {
        var trouve = null;
        for (var j = 0; j < parts.length; j++) { if (pris[j]) continue; var c = meilleur(parts[j], pers[i]); if (c) { trouve = c; pris[j] = 1; break; } }
        if (!trouve) return "faux";
        if (trouve === "presque") res = "presque";
      }
      return res;
    }
    var formes = info.genre === "perso" ? formesPerso(info.t) : info.genre === "titre" ? formesTerme(info.t, info.p).concat([normT(principale(info.t))]) : formesTerme(info.t, info.p);
    return meilleur(x, formes) || "faux";
  }

  /* exercices sur plusieurs cartes : remettre des dates dans l'ordre, relier deux colonnes */
  function exosGroupe(liste, reserve) {
    /* les cartes d'un exercice viennent toutes du même site (l'appli mêle plusieurs matières) */
    var et = [], vusD = {}, datees = liste.filter(function (k) { return typeof k.date === "number"; });
    var sd = datees.length ? pick(datees).site : null;
    var dat = melange(liste.concat(melange(reserve || []))).filter(function (k) {
      if (typeof k.date !== "number" || k.site !== sd || vusD[k.date]) return false; vusD[k.date] = 1; return true;
    });
    if (dat.length >= 4 && datees.length) et.push({ k: "ordre", ids: dat.slice(0, Math.min(5, dat.length)).map(function (k) { return k.id; }) });
    var parG = {};
    function cg(k) { return k.site + "|" + k.g; }
    liste.concat(reserve || []).forEach(function (k) {
      if (!k.g || !(k.qc || court(k.q)) || !(k.rc || court(k.r))) return;
      var t = k.rc || court(k.r), g = cg(k); (parG[g] = parG[g] || {})[t] = parG[g][t] || k;
    });
    var gs = Object.keys(parG).filter(function (g) { return Object.keys(parG[g]).length >= 4 && liste.some(function (k) { return cg(k) === g; }); });
    if (gs.length) {
      var g = pick(gs), cand = Object.keys(parG[g]).map(function (t) { return parG[g][t]; });
      var dans = melange(cand.filter(function (k) { return liste.indexOf(k) >= 0; })), hors = melange(cand.filter(function (k) { return liste.indexOf(k) < 0; }));
      et.push({ k: "relier", ids: dans.concat(hors).slice(0, 4).map(function (k) { return k.id; }) });
    }
    return et;
  }
  function inserer(et, extra) { extra.forEach(function (e) { et.splice(Math.floor(et.length / 2 + Math.random() * (et.length / 2 + 1)), 0, e); }); return et; }
  /* étapes d'un paquet de cartes nouvelles : découverte, QCM, relier, de tête, ordre (mode « apprendre ») */
  function etapesApprendre(p) {
    var et = [], neuves = p.cartes.filter(function (k) { return !etat.cartes[k.id]; });
    neuves.forEach(function (k) { et.push({ k: "decouvre", id: k.id }); });
    melange(neuves.filter(peutQCM)).forEach(function (k) { et.push({ k: "qcm", id: k.id, mode: "apprendre" }); });
    var gr = exosGroupe(neuves, vues(cartesU(p.u)));
    gr.filter(function (e) { return e.k === "relier"; }).forEach(function (e) { et.push(e); });
    melange(neuves).forEach(function (k) {   /* de tête, ou tapée pour une carte à réponse courte et précise */
      var sens = sensTape(k);
      et.push(sens.length && Math.random() < TAPE_PART ? { k: "tape", id: k.id, inv: sens[0], neuve: true, mode: "apprendre" } : { k: principal(k), id: k.id, neuve: true, mode: "apprendre" });
    });
    gr.filter(function (e) { return e.k === "ordre"; }).forEach(function (e) { et.push(e); });
    return et;
  }
  /* une étape par carte déjà vue (QCM en boîte 1, de tête ou tapée ensuite) ; mode = revision, libre, repasse ou difficiles */
  function etapeRevue(k, mode) {
    var s = etat.cartes[k.id], b = s ? s.b : 1;
    if ((b <= 1 || (mode !== "revision" && Math.random() < .4)) && peutQCM(k)) return { k: "qcm", id: k.id, mode: mode };
    var sens = sensTape(k);
    if (sens.length && Math.random() < TAPE_PART) return { k: "tape", id: k.id, inv: pick(sens), mode: mode };
    if (k.inv && b >= 2 && !k.cit && !k.pts && Math.random() < .35) return { k: "rappel", id: k.id, inv: true, mode: mode };
    return { k: principal(k), id: k.id, mode: mode };
  }
  /* carte difficile à retrouver de tête (ou à taper) : un QCM sur la même carte d'abord, s'il est possible ;
     ce QCM d'aide ne fait pas bouger la boîte (c'est l'étape suivante qui compte) */
  function etapesRevue(k, mode) {
    var e = etapeRevue(k, mode);
    if ((e.k === "rappel" || e.k === "tape") && difficile(etat.cartes[k.id]) && peutQCM(k)) return [{ k: "qcm", id: k.id, mode: mode, aide: true }, e];
    return [e];
  }
  /* imposee : liste de cartes choisie ailleurs (cartes fragiles du bilan de la semaine de l'appli) ;
     u : un chapitre (une unité) choisi par l'élève, la séance ne prend que ses cartes */
  function premierNonFait(u) { for (var i = 0; i < u.paquets.length; i++) if (!paquetFait(u.paquets[i])) return u.paquets[i]; return null; }
  function duesDe(u) { return u ? dues().filter(function (k) { return k.u === u; }) : dues(); }
  function demarrer(type, p, imposee, u) {
    var et = [], pool = u ? cartesU(u) : CARTES;
    if (type === "apprendre") et = etapesApprendre(p);
    else {
      var liste;
      if (type === "revision") liste = duesDe(u).sort(function (a, b) { return etat.cartes[a.id].due - etat.cartes[b.id].due; }).slice(0, PAQUET_REV);
      else if (type === "repasse") liste = p.cartes.slice();
      else if (type === "difficiles") liste = (imposee || cartesDifficiles(u ? pool : null)).slice(0, LIBRE_N);   /* les plus fragiles d'abord */
      else liste = vues(pool).map(function (k) { var s = etat.cartes[k.id]; return { k: k, p: (7 - s.b) * 1.2 + Math.max(0, s.ko * 2 - s.ok) + Math.random() * 4 }; })
        .sort(function (a, b) { return b.p - a.p; }).slice(0, LIBRE_N).map(function (x) { return x.k; });
      if (!liste.length) return;
      (type === "difficiles" ? liste : melange(liste)).forEach(function (k) { et = et.concat(etapesRevue(k, type)); });
      if (type !== "difficiles") inserer(et, exosGroupe(liste, vues(pool)));
    }
    lancer(type, et, { p: p, imposee: !!imposee, u: u || null });
  }
  function lancer(type, et, extra) {
    var premiere = !((etat.temps || {})[aujourdhui()] > 0);
    S = nouvelleS(type, et, extra);
    S.premiere = premiere;   /* première séance du jour (le bilan de l'appli propose alors un rappel) */
    voile.classList.add("seance");
    history.pushState({ parCoeur: 2 }, "");
    majBarre(true);
    etape();
  }
  function quitterSeance() {
    if (!S) return;
    if (S.j > 0 && S.j < S.etapes.length && !confirm("Quitter la séance ? Ce qui est fait reste enregistré")) return;
    history.back();   /* popstate revient à l'accueil */
  }
  function progres() { var i = barre.querySelector(".prog i"); if (i) i.style.width = Math.min(100, Math.round(S.j / Math.max(1, S.etapes.length) * 100)) + "%"; }
  function etape() {
    sortie("avant");
    progres();
    ecran.scrollTop = 0;
    ecran.style.paddingBottom = ""; if (obsPied) obsPied.disconnect();
    if (S.j >= S.etapes.length) return bilan();
    var it = S.etapes[S.j];
    S.site = siteDe(it.id || it.ids[0]);
    ({ decouvre: etDecouvre, qcm: etQCM, rappel: etRappel, tape: etTape, trous: etTrous, points: etPoints, ordre: etOrdre, relier: etRelier })[it.k](it);
  }
  function suivant() { S.j++; etape(); }
  function nomS() { return { apprendre: "Nouvelles cartes", revision: "Révisions", libre: "Entraînement libre", repasse: "Revoir le paquet", dose: "Dose du jour", difficiles: S.imposee ? "Cartes fragiles" : "Cartes difficiles" }[S.type]; }
  function compte(k) {
    var n = 0, i = 0;
    S.etapes.forEach(function (e, j) { if (e.k === k) { n++; if (j <= S.j) i++; } });
    return i + "\u00a0/\u00a0" + n;
  }
  function entete(it, label) { return '<div class="etape">' + (it.reprise ? "Encore une fois" : nomS()) + ' · ' + label + (it.aide ? ' · un indice d\'abord' : '') + '</div>'; }
  function frHTML(k, ouvert) { return k.fr ? '<details class="fr-pli"' + (ouvert ? ' open' : '') + '><summary>En français</summary><div class="fr">' + k.fr + '</div></details>' : ''; }
  function xHTML(k, ouvert) { return k.x ? '<details class="x-pli"' + (ouvert ? ' open' : '') + '><summary>Le détail</summary><div class="x">' + k.x + '</div></details>' : ''; }
  function ctx(k) { return '<div class="ctx">' + esc(k.u.court) + ' · ' + esc(k.t || "") + '</div>'; }
  function pied(btns) { return '<div class="pied" id="pied"><div id="retour"></div><div class="ligne-btn" id="btns">' + btns + '</div></div>'; }
  function bouton(id, txt, cls) { return '<button class="btn ' + (cls || "large acc") + '" id="' + id + '">' + txt + '</button>'; }
  function $(id) { return racine.getElementById(id); }
  function surClic(id, f) { var b = $(id); if (b) { b.onclick = f; b.focus({ preventScroll: true }); } }

  function etDecouvre(it) {
    var k = CARTE[it.id];
    ecran.innerHTML = entete(it, "découverte " + compte("decouvre")) +
      '<div class="carte decouvre">' + ctx(k) + '<div class="q">' + k.q + '</div>' + (k.cit ? '<blockquote class="cit">' + esc(k.cit) + '</blockquote>' : '') +
      '<div class="r">' + k.r + '</div>' + (k.pts ? '<ul class="pts">' + k.pts.map(function (x) { return '<li>' + x + '</li>'; }).join("") + '</ul>' : '') +
      (k.x ? '<div class="x">' + k.x + '</div>' : '') + frHTML(k) + '</div>' +
      pied(bouton("cont", "J'ai lu"));
    surClic("cont", function () { S.xp += 1; etat.xp += 1; chrono("decouvre"); activite(k.site, true, true); suivant(); });
  }

  function etQCM(it) {
    var k = CARTE[it.id];
    if (!it.opts) it.opts = melange([k].concat(distracteurs(k, 3)));
    ecran.innerHTML = entete(it, "reconnaître " + compte("qcm")) +
      '<div class="carte">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Quelle est la bonne réponse ?") + '</p></div>' +
      '<div class="opts" role="group" aria-label="Réponses possibles">' + it.opts.map(function (o, i) {
        return '<button class="opt" data-i="' + i + '"><span class="lettre">' + "ABCD"[i] + '</span><span class="o-r">' + o.r + '</span></button>';
      }).join("") + '</div>' + pied("");
    var opts = ecran.querySelectorAll(".opt");
    opts.forEach(function (b) {
      b.onclick = function () {
        var o = it.opts[+b.getAttribute("data-i")], bon = o === k;
        opts.forEach(function (x) { x.disabled = true; if (it.opts[+x.getAttribute("data-i")] === k) x.classList.add("bien"); });
        if (!bon) b.classList.add("faux");
        var g = noter(it, bon, 4);
        $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", bon ? pick(BRAVO) : "Ce n'était pas celle-là", bon ? "" : '<p class="pq-ctx">La bonne réponse :</p><div class="r">' + k.r + '</div>' + frHTML(k));
        colorer(); reagir(bon);
        $("btns").innerHTML = bouton("cont", "Continuer");
        surClic("cont", suivant);
        if (g) plusXP(g, $("cont"));
      };
    });
    if (opts[0]) opts[0].focus({ preventScroll: true });
  }

  function etRappel(it) {
    var k = CARTE[it.id], q = it.inv ? k.r : k.q, r = it.inv ? k.q : k.r, qq = it.inv ? (k.qqi || "À quoi cela correspond-il ?") : (k.qq || "La réponse ?");
    ecran.innerHTML = entete(it, "de tête " + compte("rappel")) +
      '<div class="carte flash' + (it.inv ? ' inv' : '') + '" id="flash">' + ctx(k) + '<div class="q">' + q + '</div><p class="qq">' + esc(qq) + '</p><div id="rep"></div></div>' +
      pied(bouton("voir", "Voir la réponse"));
    surClic("voir", function () {
      son("tourne");
      var f = $("flash"); f.classList.remove("tourne"); void f.offsetWidth; f.classList.add("tourne");
      $("rep").innerHTML = '<div class="r">' + r + '</div>' + xHTML(k) + frHTML(k);
      $("btns").innerHTML = '<button class="btn large ko" id="non">Pas su</button><button class="btn large ok" id="oui">Je savais</button>';
      $("oui").onclick = function () { var g = noter(it, true, 6); son("ok"); vibre(12); plusXP(g, this); suivant(); };
      $("non").onclick = function () {
        noter(it, false, 6); son("ko"); vibre([30, 40, 30]);
        if (difficile(etat.cartes[it.id])) aideDifficile(k); else suivant();
      };
      $("oui").focus({ preventScroll: true });
    });
  }

  /* après « Pas su » (ou une réponse tapée fausse) sur une carte difficile : on ne passe pas aussitôt à la suite ;
     la réponse, son détail et le français restent ouverts, avec un bouton « Continuer » */
  function aideDifficile(k) {
    ecran.querySelectorAll(".carte details").forEach(function (d) { d.open = true; });
    $("retour").innerHTML = retourHTML("ko", "Carte difficile", '<p class="pq-ctx">Relis la réponse' + (k.x || k.fr ? ' et le détail' : '') + ' : elle reviendra demain</p>');
    colorer(); animer(ecran.querySelector(".retour .bristol"), "secoue");
    var a = ecran.querySelector(".astuce"); if (a) a.textContent = "";
    $("btns").innerHTML = bouton("cont", "Continuer");
    surClic("cont", suivant);
  }
  /* la carte deviendrait-elle difficile si cette réponse était comptée fausse ? (même calcul que noter) */
  function difficileSiRate(it) {
    var s = etat.cartes[it.id];
    if (!s || it.reprise || it.aide) return difficile(s);
    var mode = it.mode || S.type, libre = mode === "libre" || mode === "repasse" || mode === "difficiles";
    return difficile({ b: libre || mode === "apprendre" ? s.b : 1, ok: s.ok, ko: (s.ko || 0) + 1 });
  }

  /* ---- réponse tapée : champ de saisie, puis correction (exact, presque, pas tout à fait) ---- */
  function etTape(it) {
    var k = CARTE[it.id], info = tapeInfo(k, !!it.inv);
    if (!info) { it.k = principal(k); return etape(); }
    var q = it.inv ? k.r : k.q, r = it.inv ? k.q : k.r, qq = it.inv ? (k.qqi || "Quel est le mot ?") : (k.qq || "La réponse ?");
    var aide = { date: "Tape l'année ; le jour et le mois si tu les sais", nom: "Tape le nom : le nom de famille suffit", perso: "Tape le nom du personnage",
      terme: "Tape le mot exact", titre: "Tape le titre" }[info.genre];
    ecran.innerHTML = entete(it, "écrire " + compte("tape")) +
      '<div class="carte flash' + (it.inv ? ' inv' : '') + '" id="flash">' + ctx(k) + '<div class="q">' + q + '</div><p class="qq">' + esc(qq) + '</p>' +
      '<form class="tape" id="tape" autocomplete="off" novalidate><input class="saisie" id="saisie" type="text" autocomplete="off" autocorrect="off" autocapitalize="none" spellcheck="false" enterkeyhint="done" placeholder="Ta réponse" aria-label="Ta réponse"></form>' +
      '<div id="rep"></div></div>' +
      '<p class="astuce">' + esc(aide) + '</p>' + pied('<button class="btn" id="passe">Je ne sais pas</button>' + bouton("valider", "Valider"));
    var champ = $("saisie");
    function valider(passe) {
      if (it.fait) return;
      var x = passe ? "" : champ.value.trim();
      if (!x && !passe) { champ.focus(); return; }
      it.fait = true;
      var res = passe ? "faux" : verifierTape(info, x), bon = res !== "faux", ouvrir = !bon && difficileSiRate(it);
      champ.readOnly = true; champ.classList.add(res === "exact" ? "juste" : res);
      if (passe) champ.placeholder = "—";
      son("tourne");
      $("rep").innerHTML = (res === "exact" ? '' : '<p class="pq-ctx">' + (bon ? "La réponse exacte :" : "La bonne réponse :") + '</p>') + '<div class="r">' + r + '</div>' + xHTML(k, ouvrir) + frHTML(k, ouvrir);
      $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", res === "exact" ? "Exact" : res === "presque" ? "Presque (petite faute)" : passe ? "À retenir" : "Pas tout à fait",
        res === "presque" ? '<p class="pq-ctx">Compté juste. Regarde l\'orthographe exacte sur la carte</p>' :
        ouvrir ? '<p class="pq-ctx">Carte difficile, elle reviendra demain</p>' : '');
      colorer(); reagir(bon);
      var a = ecran.querySelector(".astuce"); if (a) a.textContent = bon || passe ? "" : "Même sens ? Touche « J'avais bon »";
      if (bon) {
        var g = noter(it, true, 8);
        $("btns").innerHTML = bouton("cont", "Continuer");
        surClic("cont", suivant);
        if (g) plusXP(g, $("cont"));
      } else {   /* compté seulement en continuant : « J'avais bon » corrige un refus injuste */
        $("btns").innerHTML = (passe ? '' : '<button class="btn" id="javais">J\'avais bon</button>') + bouton("cont", "Continuer");
        surClic("cont", function () { noter(it, false, 8); suivant(); });
        var jb = $("javais");
        if (jb) jb.onclick = function () { var g = noter(it, true, 8); son("ok"); plusXP(g, jb); suivant(); };
      }
    }
    $("tape").onsubmit = function (e) { e.preventDefault(); valider(false); };
    $("valider").onclick = function () { valider(false); };
    $("passe").onclick = function () { valider(true); };
    try { champ.focus({ preventScroll: true }); } catch (x) {}
  }

  /* ---- citation à trous : un mot au début et quelques mots à la fin, ou un mot fort au milieu ---- */
  function decouper(t) {
    return t.split(/\s+/).filter(Boolean).map(function (w) {
      var m = w.match(/^([^\p{L}\p{N}]*)(.*?)([^\p{L}\p{N}]*)$/u);
      return { avant: m[1], mot: m[2], apres: m[3] };
    });
  }
  function normMot(w) { return String(w).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’‘]/g, "'"); }
  function choisirTrous(toks) {
    var idx = toks.map(function (t, i) { return t.mot ? i : -1; }).filter(function (i) { return i >= 0; });
    var long = idx.slice().sort(function (a, b) { return toks[b].mot.length - toks[a].mot.length; });
    if (idx.length <= 5) return [long[0]];
    var fin = idx.slice(-Math.min(3, Math.max(2, Math.floor(idx.length / 4))));
    if (Math.random() < .55) {
      var debut = idx.slice(0, 2).filter(function (i) { return fin.indexOf(i) < 0 && toks[i].mot.length > 2; })[0];
      return (debut !== undefined ? [debut] : []).concat(fin);
    }
    var milieu = long.filter(function (i) { return fin.indexOf(i) < 0; })[0];
    return [milieu].concat(fin.slice(-2)).sort(function (a, b) { return a - b; });
  }
  function etTrous(it) {
    var k = CARTE[it.id];
    if (!it.toks) {
      it.toks = decouper(k.cit);
      it.trous = choisirTrous(it.toks);
      var rep = it.trous.map(function (i) { return it.toks[i].mot; }), deja = {};
      rep.forEach(function (w) { deja[normMot(w)] = 1; });
      var autres = [];
      melange(CARTES).some(function (c) {
        if (!c.cit || c === k || c.site !== k.site) return false;
        decouper(c.cit).forEach(function (t) { if (t.mot.length >= 4 && !deja[normMot(t.mot)] && autres.length < 3) { deja[normMot(t.mot)] = 1; autres.push(t.mot); } });
        return autres.length >= 3;
      });
      it.tuiles = melange(rep.concat(autres));
      it.mis = it.trous.map(function () { return -1; });
    }
    var fini = it.fait;
    function texte() {
      return it.toks.map(function (t, i) {
        var n = it.trous.indexOf(i);
        if (n < 0) return esc(t.avant + t.mot + t.apres);
        var w = it.mis[n] >= 0 ? it.tuiles[it.mis[n]] : "", etat2 = fini ? (normMot(w) === normMot(t.mot) ? " juste" : " faux") : "";
        return esc(t.avant) + '<button class="trou' + (w ? " plein" : "") + etat2 + '" data-n="' + n + '"' + (fini ? " disabled" : "") + '>' + (w ? esc(w) : "&nbsp;") + '</button>' +
          (fini && etat2 === " faux" ? '<span class="corr">' + esc(t.mot) + '</span>' : '') + esc(t.apres);
      }).join(" ");
    }
    ecran.innerHTML = entete(it, "compléter " + compte("trous")) +
      '<div class="carte">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Complète la citation") + '</p>' +
      '<blockquote class="cit trous" id="cit">' + texte() + '</blockquote></div>' +
      '<div class="tuiles" id="tuiles">' + it.tuiles.map(function (w, i) { return '<button class="tuile" data-t="' + i + '"' + (it.mis.indexOf(i) >= 0 || fini ? " disabled" : "") + '>' + esc(w) + '</button>'; }).join("") + '</div>' +
      pied(fini ? "" : bouton("valider", "Valider", "large acc"));
    function maj() { ecran.querySelector("#cit").innerHTML = texte(); ecran.querySelectorAll(".tuile").forEach(function (b) { b.disabled = it.mis.indexOf(+b.getAttribute("data-t")) >= 0; }); var v = $("valider"); if (v) v.disabled = it.mis.indexOf(-1) >= 0; brancher(); }
    function brancher() {
      ecran.querySelectorAll(".trou").forEach(function (b) { b.onclick = function () { it.mis[+b.getAttribute("data-n")] = -1; son("tourne"); maj(); }; });
    }
    ecran.querySelectorAll(".tuile").forEach(function (b) {
      b.onclick = function () { var n = it.mis.indexOf(-1); if (n < 0) return; it.mis[n] = +b.getAttribute("data-t"); son("tourne"); maj(); };
    });
    brancher();
    var v = $("valider");
    if (v) { v.disabled = true; v.onclick = function () {
      it.fait = true; fini = true;
      var bon = it.trous.every(function (i, n) { return normMot(it.tuiles[it.mis[n]]) === normMot(it.toks[i].mot); });
      ecran.querySelector("#cit").innerHTML = texte();
      ecran.querySelectorAll(".tuile").forEach(function (b) { b.disabled = true; });
      var g = noter(it, bon, 8);
      $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", bon ? pick(BRAVO) : "Presque : relis la citation", (k.r && !bon ? '<div class="r">' + k.r + '</div>' : '') + (k.x ? '<div class="x">' + k.x + '</div>' : '') + frHTML(k));
      colorer(); reagir(bon);
      $("btns").innerHTML = bouton("cont", "Continuer");
      surClic("cont", suivant);
      if (g) plusXP(g, $("cont"));
    }; }
  }

  /* ---- réponse détaillée : on coche les points clés qu'on avait trouvés ---- */
  function etPoints(it) {
    var k = CARTE[it.id];
    ecran.innerHTML = entete(it, "expliquer " + compte("points")) +
      '<div class="carte flash" id="flash">' + ctx(k) + '<div class="q">' + k.q + '</div><p class="qq">' + esc(k.qq || "Explique, avec les points clés") + '</p><div id="rep"></div></div>' +
      '<p class="astuce" hidden></p>' + pied(bouton("voir", "Voir les points clés"));
    surClic("voir", function () {
      son("tourne");
      $("rep").innerHTML = '<div class="r">' + k.r + '</div><ul class="pts coche">' + k.pts.map(function (x, i) {
        return '<li><label><input type="checkbox" data-p="' + i + '"><span>' + x + '</span></label></li>';
      }).join("") + '</ul>' + (k.x ? '<details class="x-pli"><summary>Le détail</summary><div class="x">' + k.x + '</div></details>' : '') + frHTML(k);
      var as = ecran.querySelector(".astuce"); as.textContent = "Coche les points que tu avais dits, il en faut au moins " + Math.ceil(k.pts.length * .7) + " sur " + k.pts.length; as.hidden = false;
      $("btns").innerHTML = bouton("valider", "Valider");
      surClic("valider", function () {
        var n = ecran.querySelectorAll(".pts input:checked").length, bon = n >= Math.ceil(k.pts.length * .7);
        ecran.querySelectorAll(".pts input").forEach(function (c) { c.disabled = true; });
        var g = noter(it, bon, 8);
        $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", n + " point" + (n > 1 ? "s" : "") + " sur " + k.pts.length, bon ? "" : '<p class="petit">Elle reviendra vite</p>');
        colorer(); reagir(bon);
        $("btns").innerHTML = bouton("cont", "Continuer");
        surClic("cont", suivant);
        if (g) plusXP(g, $("cont"));
      });
    });
  }

  /* exercices sur plusieurs cartes : les boîtes ne bougent pas, ils rapportent de l'XP */
  function noterGroupe(bon, base, type) {
    var d = aujourdhui();
    S.total++; etat.jours[d] = (etat.jours[d] || 0) + 1;
    chrono(type); activite(S.site, bon);
    journal(S.site, "n"); if (bon) journal(S.site, "b");
    var g = 0;
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); g = S.type === "libre" || S.type === "repasse" || S.type === "difficiles" ? Math.ceil(base / 3) : base; }
    else S.combo = 0;
    majCombo();
    S.xp += g; etat.xp += g;
    enregistrer();
    return g;
  }
  function finGroupe(bon, titreOk, titreKo, corps) {
    var g = noterGroupe(bon, 8, S.etapes[S.j].k);
    $("retour").innerHTML = retourHTML(bon ? "ok" : "ko", bon ? titreOk : titreKo, corps || "");
    colorer(); reagir(bon);
    $("btns").innerHTML = bouton("cont", "Continuer");
    surClic("cont", suivant);
    if (g) plusXP(g, $("cont"));
  }
  function libelle(k) { return k.ev || k.qc || sansBalises(k.q); }
  function etOrdre(it) {
    var ks = it.ids.map(function (id) { return CARTE[id]; });
    if (!it.mel) { it.mel = melange(ks); it.rang = []; }
    function rendre(fini) {
      return it.mel.map(function (k, i) {
        var n = it.rang.indexOf(i);
        return '<button class="ordre-el' + (n >= 0 ? " choisi" : "") + '" data-i="' + i + '"' + (fini ? " disabled" : "") + '><span class="rang">' + (n >= 0 ? n + 1 : "") + '</span><span class="o-r">' + esc(libelle(k)) + '</span></button>';
      }).join("");
    }
    ecran.innerHTML = '<div class="etape">' + nomS() + ' · dans l\'ordre</div>' +
      '<div class="carte"><div class="q">Remets dans l\'ordre chronologique</div><p class="qq">Touche du plus ancien au plus récent</p></div>' +
      '<div class="opts ordre" id="ordre">' + rendre(false) + '</div>' + pied(bouton("valider", "Valider"));
    function brancher() {
      ecran.querySelectorAll(".ordre-el").forEach(function (b) {
        b.onclick = function () {
          var i = +b.getAttribute("data-i"), n = it.rang.indexOf(i);
          if (n >= 0) it.rang = it.rang.slice(0, n); else it.rang.push(i);
          son("tourne"); $("ordre").innerHTML = rendre(false); brancher(); $("valider").disabled = it.rang.length < it.mel.length;
        };
      });
    }
    brancher();
    $("valider").disabled = true;
    $("valider").onclick = function () {
      var juste = ks.slice().sort(function (a, b) { return a.date - b.date; });
      var bon = it.rang.every(function (i, n) { return it.mel[i] === juste[n]; });
      $("ordre").innerHTML = rendre(true);
      finGroupe(bon, pick(BRAVO), "Pas tout à fait", '<ol class="ordre-corr">' + juste.map(function (k) { return '<li><b>' + esc(k.dl || sansBalises(k.r)) + '</b> · ' + esc(libelle(k)) + '</li>'; }).join("") + '</ol>');
    };
  }
  function etRelier(it) {
    var ks = it.ids.map(function (id) { return CARTE[id]; });
    if (!it.d) { it.g = melange(ks); it.d = melange(ks); it.ok = []; it.err = 0; it.sel = -1; }
    ecran.innerHTML = '<div class="etape">' + nomS() + ' · relier</div>' +
      '<div class="carte"><div class="q">Relie chaque élément à sa réponse</div></div>' +
      '<div class="relier"><div class="col" id="col-g">' + it.g.map(function (k, i) { return '<button class="rel g" data-i="' + i + '">' + esc(k.qc || sansBalises(k.q)) + '</button>'; }).join("") + '</div>' +
      '<div class="col" id="col-d">' + it.d.map(function (k, i) { return '<button class="rel d" data-i="' + i + '">' + esc(k.rc || sansBalises(k.r)) + '</button>'; }).join("") + '</div></div>' + pied("");
    var G = ecran.querySelectorAll(".rel.g"), Dd = ecran.querySelectorAll(".rel.d");
    G.forEach(function (b) { b.onclick = function () { G.forEach(function (x) { x.classList.remove("sel"); }); b.classList.add("sel"); it.sel = +b.getAttribute("data-i"); son("tourne"); }; });
    Dd.forEach(function (b) {
      b.onclick = function () {
        if (it.sel < 0) return;
        var kg = it.g[it.sel], kd = it.d[+b.getAttribute("data-i")], bg = G[it.sel];
        if (kg === kd) {
          bg.classList.remove("sel"); bg.classList.add("paire"); b.classList.add("paire"); bg.disabled = b.disabled = true;
          bg.style.setProperty("--n", it.ok.length); b.style.setProperty("--n", it.ok.length);
          it.ok.push(kg); it.sel = -1; son("ok"); vibre(8);
          if (it.ok.length === ks.length) finGroupe(it.err === 0, pick(BRAVO), it.err + " erreur" + (it.err > 1 ? "s" : ""), "");
        } else {
          it.err++; son("ko"); vibre([20, 30, 20]);
          [bg, b].forEach(function (x) { x.classList.remove("non"); void x.offsetWidth; x.classList.add("non"); });
        }
      };
    });
  }

  function noter(it, bon, base) {
    var d = aujourdhui(), s = etat.cartes[it.id] || { b: 0, due: 0, ok: 0, ko: 0 }, site = siteDe(it.id), avant = s.b || 0;
    S.total++; etat.jours[d] = (etat.jours[d] || 0) + 1;
    /* mode de la carte : celui de la séance, ou (dose du jour de l'appli) celui de l'étape : apprendre / revision */
    var mode = it.mode || S.type, g = 0, libre = mode === "libre" || mode === "repasse" || mode === "difficiles";
    chrono(it.k); activite(site, bon);
    journal(site, "n"); if (bon) journal(site, "b");
    if (bon) { S.bons++; S.combo++; S.comboMax = Math.max(S.comboMax, S.combo); g = libre || it.reprise || it.aide ? Math.ceil(base / 3) : base; }
    else S.combo = 0;
    majCombo();
    if (!it.reprise && !it.aide) {   /* une reprise ou un QCM d'aide ne fait pas bouger la boîte */
      if (libre) { if (!bon && s.b) s.due = Math.min(s.due, d + 1); }
      else if (mode === "apprendre") { if (!s.b) { s.b = 1; s.due = d + 1; } }
      else if (bon) { s.b = Math.min(6, s.b + 1); s.due = d + INTERVALLES[s.b]; }
      else { s.b = 1; s.due = d + 1; }
      if (bon) s.ok++; else s.ko++;
      if (!avant && s.b) journal(site, "v");
      if (avant < MAITRISE && s.b >= MAITRISE) journal(site, "a");
    }
    if (!bon) {
      var k = CARTE[it.id];
      if (S.rates.indexOf(k) < 0) S.rates.push(k);
      if (!S.reprises[it.id] && !it.aide) { S.reprises[it.id] = 1; S.etapes.push({ k: principal(k), id: it.id, reprise: true }); }
    }
    s.t = Date.now();   /* date de la dernière révision : la plus récente gagne quand deux appareils se synchronisent */
    etat.cartes[it.id] = s;
    S.xp += g; etat.xp += g;
    enregistrer();
    return g;
  }
  var BRAVO = ["Exact", "Juste", "Bonne réponse"];
  function retourHTML(c, t, corps) {
    return '<div class="retour ' + c + '" role="status"><div class="r-tete">' + bristol(c === "ok" ? "joie" : "triste", 44, "mini", S && S.site) + '<b>' + t + '</b></div>' + (corps || "") + '</div>';
  }
  function reagir(bon) { animer(ecran.querySelector(".retour .bristol"), bon ? "saute" : "secoue"); son(bon ? "ok" : "ko"); vibre(bon ? 12 : [30, 40, 30]); }
  function colorer() {
    var p = $("pied"), r = ecran.querySelector(".retour"); if (p && r) p.className = "pied " + (r.classList.contains("ok") ? "ok" : "ko");
    calerPied();
    if (p && window.ResizeObserver) { obsPied = obsPied || new ResizeObserver(calerPied); obsPied.disconnect(); obsPied.observe(p); }
  }
  /* le pied grandit avec la correction : l'écran garde assez de marge en bas pour qu'on puisse faire défiler
     jusqu'à la dernière réponse au-dessus de lui */
  var obsPied = null;
  function calerPied() {
    var p = $("pied"); ecran.style.paddingBottom = "";
    if (!p) return;
    var base = parseFloat(getComputedStyle(ecran).paddingBottom) || 0, h = p.offsetHeight + 24;
    if (h > base) ecran.style.paddingBottom = h + "px";
  }
  function majCombo() {
    var c = barre.querySelector(".combo");
    if (!c) return;
    if (S && S.combo >= 3) { c.innerHTML = IC.feu + S.combo; c.classList.add("on"); c.classList.remove("pop"); void c.offsetWidth; c.classList.add("pop"); }
    else c.classList.remove("on");
  }

  function bilan() {
    var bonus = { apprendre: 20, revision: 10, libre: 0, repasse: 0, dose: 20, difficiles: 0 }[S.type], titreB = "Séance terminée", sous = "", suite = "";
    chrono();
    if (S.type === "dose") {   /* appli : titre selon la dose du jour */
      var tt = APPLI_TITRE(S); titreB = tt[0]; sous = tt[1];
      suite = '<button class="btn large" id="b-dose">Encore 5 minutes</button>';
    } else if (S.type === "apprendre") {
      titreB = "Paquet appris";
      sous = "Cartes à revoir demain";
      var nx = S.u ? premierNonFait(S.u) : prochainPaquet();
      if (nx) { S.suite = nx; suite = '<button class="btn large" id="b-suite">Paquet suivant</button>'; }
    } else if (S.type === "revision") {
      var reste = duesDe(S.u).length;
      sous = reste ? "Encore " + pluriel(reste, "carte à revoir", "cartes à revoir") + (S.u ? " dans ce chapitre" : "") : S.u ? "Les cartes de ce chapitre sont à jour" : "Toutes tes cartes" + (APPLI ? " de toutes les matières" : "") + " sont à jour";
      if (reste) suite = '<button class="btn large" id="b-encore">Encore ' + Math.min(PAQUET_REV, reste) + '</button>';
    } else if (S.type === "difficiles") {
      titreB = S.imposee ? "Cartes fragiles revues" : "Cartes difficiles revues";
      sous = "Boîtes inchangées, une carte ratée revient demain";
      if (!S.imposee && cartesDifficiles(S.u ? cartesU(S.u) : null).length >= 3) suite = '<button class="btn large" id="b-diff">Encore un tour</button>';
    } else {
      titreB = "Entraînement terminé";
      sous = "Boîtes inchangées, cartes ratées à revoir demain";
      if (S.type === "libre") suite = '<button class="btn large" id="b-libre">Encore un tour</button>';
    }
    etat.seances = (etat.seances || 0) + 1;
    S.xp += bonus; etat.xp += bonus;
    var nAv = niveau(S.xpAvant), nAp = niveau(etat.xp), bas = seuil(nAp), haut = seuil(nAp + 1);
    enregistrer();
    var pr = barre.querySelector(".prog i"); if (pr) pr.style.width = "100%";
    var taux = S.total ? Math.round(S.bons / S.total * 100) : 100;
    var depart = nAp > nAv ? 0 : Math.max(0, Math.round((S.xpAvant - bas) / (haut - bas) * 100));
    if (APPLI) { var plus = -1; Object.keys(S.parSite).forEach(function (s) { var x = S.parSite[s].total + S.parSite[s].neuves; if (x > plus) { plus = x; S.site = s; } }); }
    ecran.innerHTML = '<div class="bilan">' + bristol("joie", 130, "fete", S.site) + '<h1>' + titreB + '</h1>' + (sous ? '<p class="muted">' + esc(sous) + '</p>' : '') +
      '<div class="gains"><div class="gain g1"><span>XP GAGNÉS</span><b>' + IC.eclair + '<span id="g-xp">0</span></b></div>' +
      '<div class="gain g2"><span>RÉUSSITE</span><b>' + taux + ' %</b></div>' +
      '<div class="gain g3"><span>MEILLEURE SÉRIE</span><b>' + IC.feu + S.comboMax + '</b></div></div>' +
      '<div class="niv-l"><b>Niveau ' + nAp + ' · ' + esc(titre(nAp)) + '</b><span>' + (etat.xp - bas) + ' / ' + (haut - bas) + ' XP</span></div>' +
      '<div class="jauge"><i id="g-jauge" style="width:' + depart + '%"></i></div>' + (APPLI ? APPLI_BILAN(S) : '') +
      (S.rates.length ? '<div class="carte revient"><b>À revoir bientôt :</b><ul>' + S.rates.slice(0, 8).map(function (k) { return '<li>' + k.q + '</li>'; }).join("") + '</ul></div>' : '') +
      '</div>' + pied(suite + '<button class="btn large acc" id="b-fin">Terminer</button>');
    compter($("g-xp"), 0, S.xp, 1100);
    setTimeout(function () { var g = $("g-jauge"); if (g) g.style.width = Math.round((etat.xp - bas) / (haut - bas) * 100) + "%"; }, 350);
    son("fin"); if (taux >= 70 || S.type === "apprendre") confettis(S.type === "apprendre" ? 70 : 40);
    surClic("b-fin", function () { history.back(); });
    var b;
    var su = S.u;   /* une séance lancée sur un chapitre continue sur ce chapitre */
    if ((b = $("b-suite"))) b.onclick = function () { var x = S.suite; puis(function () { demarrer("apprendre", x, null, su); }); };
    if ((b = $("b-encore"))) b.onclick = function () { puis(function () { demarrer("revision", null, null, su); }); };
    if ((b = $("b-libre"))) b.onclick = function () { puis(function () { demarrer("libre", null, null, su); }); };
    if ((b = $("b-diff"))) b.onclick = function () { puis(function () { demarrer("difficiles", null, null, su); }); };
    if ((b = $("b-rappel"))) b.onclick = function () { puis(function () { APPLI_RAPPEL(); }); };
    if ((b = $("b-dose"))) b.onclick = function () { puis(function () { APPLI_ENCORE(); }); };
    if (nAp > nAv) setTimeout(function () { montrerNiveau(nAp); }, 1400);
  }
  function montrerNiveau(n) {
    var o = document.createElement("div");
    o.className = "niveau-up"; o.setAttribute("role", "dialog"); o.setAttribute("aria-label", "Niveau supérieur");
    o.innerHTML = '<div class="nu-carte">' + bristol("joie", 130, "fete", S && S.site) + '<div class="etape">Niveau supérieur</div><div class="nu-n">' + n + '</div><p class="nu-t">' + esc(titre(n)) + '</p><button class="btn large acc">Continuer</button></div>';
    voile.appendChild(o);
    fonduCalme(o, 0, 1, 200);
    son("niveau"); confettis(110); vibre([20, 60, 20]);
    var b = o.querySelector("button"); b.focus();
    b.onclick = function () {   /* l'écran s'efface au lieu de disparaître d'un coup */
      if (o._part) return;
      o._part = true;
      if (calmeMv()) { fonduCalme(o, 1, 0, 180, function () { o.remove(); }); return; }
      var a = null, c = o.querySelector(".nu-carte");
      try {
        if (o.animate && !document.hidden) {
          a = o.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 240, easing: "ease-in", fill: "forwards" });
          if (c && c.animate) c.animate([{ transform: "none" }, { transform: "translateY(14px) scale(.94)" }], { duration: 240, easing: "cubic-bezier(.4,0,1,1)", fill: "forwards" });
        }
      } catch (e) { a = null; }
      if (!a) { o.remove(); return; }
      a.onfinish = a.oncancel = function () { o.remove(); };
      setTimeout(function () { o.remove(); }, 700);
    };
  }

  /* ============================================================
     DANS LA PAGE DU SITE : bouton d'en-tête et liens dans les chapitres
     ============================================================ */
  var bouton1 = null;
  function majBouton() {
    if (!bouton1) return;
    etat = lire();
    var n = dueIci(), p = bouton1.querySelector(".pq-pastille");
    p.textContent = n > 99 ? "99+" : n;
    p.hidden = !n;
    bouton1.setAttribute("aria-label", "Par cœur" + (n ? " : " + pluriel(n, "carte à revoir", "cartes à revoir") : ""));
  }
  function poser() {
    if (window.Compte) Compte.brancher(CLE, {
      lire: lire,
      appliquer: function (e) {   /* progression fusionnée avec la copie en ligne */
        etat = e;
        try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (x) {}
        majBouton();
        if (ouvert && !S) accueil();
      },
      regles: { items: ["cartes"], jours: ["jours", "temps", "derniers", "stats"], compteurs: ["xp", "seances"], union: ["sites"] }
    });
    if (APPLI) {   /* appli à part : pas de bouton ni de liens, la page est l'appli */
      window.addEventListener("storage", function (e) { if (e.key === CLE && ouvert && !S) { etat = lire(); accueil(); } });
      document.addEventListener("visibilitychange", function () { if (!document.hidden && ouvert && !S) { etat = lire(); accueil(); } });
      return ouvrir();
    }
    var css = document.createElement("style");
    css.id = "par-coeur-hote";
    css.textContent = ".pq-ouvrir{position:relative}.pq-ouvrir svg{width:1.15em;height:1.15em;flex:none}" +
      ".pq-pastille{position:absolute;top:-6px;right:-6px;min-width:18px;height:18px;padding:0 5px;border-radius:9px;background:" + COULEURS.acc + ";color:" + COULEURS["sur-acc"] + ";font:700 11px/18px system-ui,sans-serif;text-align:center;box-shadow:0 0 0 2px " + COULEURS.fond + "}" +
      ".pq-pastille[hidden]{display:none}" +
      ".pq-lien{display:flex;align-items:center;gap:12px;width:100%;margin:12px 0 16px;padding:12px 14px;border:2px solid " + COULEURS.trait + ";border-radius:14px;background:" + COULEURS.fond + ";color:" + COULEURS.encre + ";box-shadow:0 3px 0 " + COULEURS.trait + ";font:inherit;font-weight:700;text-align:left;cursor:pointer}" +
      ".pq-lien:active{transform:translateY(2px);box-shadow:0 1px 0 " + COULEURS.trait + "}" +
      ".pq-lien .pq-i{flex:none;width:38px;height:38px;border-radius:10px;display:grid;place-items:center;background:" + COULEURS.acc + ";color:" + COULEURS["sur-acc"] + "}" +
      ".pq-lien .pq-i svg{width:22px;height:22px}.pq-lien small{display:block;font-weight:500;opacity:.75;font-size:.85em}" +
      ".pq-flottant{position:fixed;" + (BOUTON.flottant || "right:16px;bottom:16px") + ";z-index:60;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;border:2px solid " + COULEURS.trait + ";background:" + COULEURS.acc + ";color:" + COULEURS["sur-acc"] + ";box-shadow:0 3px 0 " + COULEURS.trait + ";cursor:pointer;padding:0}" +
      ".pq-flottant span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.pq-flottant svg{width:24px;height:24px}" +
      "@media print{.pq-ouvrir,.pq-lien{display:none!important}}" + (CSS_HOTE || "");
    document.head.appendChild(css);
    bouton1 = document.createElement("button");
    bouton1.type = "button";
    bouton1.title = "Apprendre par cœur";
    bouton1.innerHTML = IC.cartes + '<span>' + esc(BOUTON.libelle || "Par cœur") + '</span><b class="pq-pastille" hidden></b>';
    bouton1.onclick = function () { ouvrir(); };
    majBouton();
    /* le bouton se pose dans l'en-tête du site (avant / après / dans un élément) ; les sites construits
       en React affichent leur en-tête plus tard ou le redessinent : on le repose tant qu'il le faut.
       Sans en-tête trouvé, bouton rond flottant. */
    function placer() {
      var sel = BOUTON.avant || BOUTON.apres || BOUTON.dans, a = null;
      try { a = sel && document.querySelector(sel); } catch (x) {}
      if (a) {
        if (bouton1.isConnected && !bouton1.classList.contains("pq-flottant") && (BOUTON.dans ? bouton1.parentNode === a : bouton1.parentNode === a.parentNode)) return;
        bouton1.className = "pq-ouvrir " + (BOUTON.classe || "");
        if (BOUTON.dans) a.appendChild(bouton1);
        else a.parentNode.insertBefore(bouton1, BOUTON.avant ? a : a.nextSibling);
      } else if (!bouton1.isConnected) {
        bouton1.className = "pq-ouvrir pq-flottant";
        document.body.appendChild(bouton1);
      }
    }
    var poses = [];
    function placerLiens() {
      /* un site React peut réutiliser un élément pour un autre chapitre : un lien dont l'ancre ne répond plus
         à son sélecteur est retiré, puis reposé là où il faut */
      poses = poses.filter(function (b) {
        var ok = false;
        try { ok = b.isConnected && b.__ancre.isConnected && b.__ancre.matches(b.__sel); } catch (x) {}
        if (!ok) { b.remove(); if (b.__ancre && b.__ancre.__pqLien === b) b.__ancre.__pqLien = null; }
        return ok;
      });
      (LIENS || []).forEach(function (l) {
        var els = [];
        try { els = document.querySelectorAll(l.ancre); } catch (x) {}   /* sélecteur que le navigateur ne connaît pas (ex. :has) : lien ignoré */
        els.forEach(function (el) {
          if (el.__pqLien && el.__pqLien.isConnected) return;
          var b = document.createElement("button");
          b.type = "button"; b.className = "pq-lien";
          b.innerHTML = '<span class="pq-i">' + IC.cartes + '</span><span>' + esc(l.texte) + '</span>';
          b.onclick = function () { ouvrir(l.unite); };
          if (l.place === "avant") el.parentNode.insertBefore(b, el);
          else if (l.place === "dans") el.appendChild(b);
          else el.parentNode.insertBefore(b, el.nextSibling);
          el.__pqLien = b; b.__ancre = el; b.__sel = l.ancre; poses.push(b);
        });
      });
    }
    placer(); placerLiens();
    var attenteMaj = 0;
    new MutationObserver(function () {
      /* les liens sont posés dans le même rendu que le contenu (sans quoi ils surgissent après coup et la page saute) */
      placerLiens();
      if (attenteMaj) return;
      attenteMaj = setTimeout(function () { attenteMaj = 0; placer(); placerLiens(); }, 250);
    }).observe(document.body, { childList: true, subtree: true });
    if (window.Compte && REGLAGES && Compte.reglages) Compte.reglages(REGLAGES.cles, REGLAGES.appliquer);
    window.addEventListener("storage", function (e) { if (e.key === CLE) majBouton(); });
    document.addEventListener("visibilitychange", function () { if (!document.hidden) majBouton(); });
  }

  /* icônes */
  function svg(d, extra) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"' + (extra || "") + '>' + d + '</svg>'; }
  var IC = {
    x: svg('<path d="M6 6l12 12M18 6L6 18"/>'),
    cartes: svg('<rect x="3" y="7" width="14" height="13" rx="2.5"/><path d="M7 4h11.5A2.5 2.5 0 0 1 21 6.5V16"/><path d="M7 12h6M7 15.5h4"/>'),
    feu: svg('<path d="M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3-1-5 1-8.5z" fill="currentColor" stroke="none"/>'),
    boucle: svg('<path d="M4 12a8 8 0 0 1 14-5.3L20 9"/><path d="M20 4v5h-5"/><path d="M20 12a8 8 0 0 1-14 5.3L4 15"/><path d="M4 20v-5h5"/>'),
    plus: svg('<path d="M12 5v14M5 12h14"/>'),
    de: svg('<rect x="4" y="4" width="16" height="16" rx="3.5"/><circle cx="9" cy="9" r="1.2" fill="currentColor"/><circle cx="15" cy="15" r="1.2" fill="currentColor"/><circle cx="15" cy="9" r="1.2" fill="currentColor"/><circle cx="9" cy="15" r="1.2" fill="currentColor"/>'),
    chevron: svg('<path d="M6 9l6 6 6-6"/>', ' class="chev"'),
    coche: svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),
    etoile: svg('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 17l-5.2 2.6 1-5.8-4.3-4.1 5.9-.9z" fill="currentColor"/>'),
    eclair: svg('<path d="M13 2L4 14h7l-1 8 9-12h-7z" fill="currentColor" stroke="none"/>'),
    cible: svg('<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.6"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>')
  };

  /* tests (?pqtest) : accès aux règles de la réponse tapée et des cartes difficiles */
  if (/[?&]pqtest\b/.test(location.search)) window.__parCoeurTest = { tapeInfo: tapeInfo, sensTape: sensTape, verifierTape: verifierTape, lireDate: lireDate,
    difficile: difficile, cartes: function () { return CARTES; }, lancer: function (type, et) { lancer(type, et); }, charger: function (f) { construire(); chargerSites(SOURCES.map(function (s) { return s.site; }), f); } };

  /* (code de l'appli à part par-coeur/ : absent des sites) */

  var CSS = ":host{all:initial}\n*,*::before,*::after{box-sizing:border-box}\n.voile{position:fixed;inset:0;z-index:2147483000;display:none;flex-direction:column;background:var(--fond2);color:var(--encre);\nfont-family:var(--f-texte);font-size:16px;line-height:1.45;-webkit-text-size-adjust:100%;\nbackground-image:radial-gradient(color-mix(in srgb,var(--encre) 9%,transparent) 1.2px,transparent 1.3px);background-size:22px 22px}\n.voile.on{display:flex}\nbutton,input,summary{font:inherit;color:inherit}\nbutton{cursor:pointer}\n:focus-visible{outline:3px solid var(--acc);outline-offset:2px}\nsmall{font-size:.82em}\n.annonce{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}\n.barre{flex:none;display:flex;align-items:center;gap:12px;padding:10px 14px;padding-top:max(10px,env(safe-area-inset-top));background:var(--fond);border-bottom:2.5px solid var(--trait)}\n.rond{flex:none;width:40px;height:40px;border-radius:50%;border:2.5px solid var(--trait);background:var(--fond);display:grid;place-items:center;box-shadow:0 3px 0 var(--trait);padding:0}\n.rond:active{transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.rond svg{width:20px;height:20px}\n.b-titre{display:flex;flex-direction:column;line-height:1.15;min-width:0}\n.b-titre b{font-family:var(--f-titre);font-size:1.15rem}\n.b-titre span{font-size:.8rem;color:var(--encre2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.pastilles{margin-left:auto;display:flex;gap:8px;flex:none}\n.pastille{display:inline-flex;align-items:center;gap:4px;padding:4px 10px;border:2px solid var(--trait);border-radius:999px;background:var(--fond);font-weight:800;font-size:.85rem}\n.pastille svg{width:16px;height:16px;color:#F06A2A}\n.pastille.niv{background:var(--acc);color:var(--sur-acc)}\n.prog{flex:1;height:14px;border:2.5px solid var(--trait);border-radius:999px;background:var(--fond);overflow:hidden}\n.prog i{display:block;height:100%;background:var(--acc);border-radius:999px;transition:width .35s ease}\n.combo{flex:none;display:none;align-items:center;gap:3px;font-weight:900;color:#F06A2A}\n.combo.on{display:inline-flex}\n.combo svg{width:18px;height:18px}\n.ecran{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:18px 16px 150px;-webkit-overflow-scrolling:touch}\n.ecran>*{max-width:640px;margin-left:auto;margin-right:auto}\n.vide{text-align:center;padding:60px 10px;color:var(--encre2)}\n.vide .bristol{margin:0 auto 14px}\n.muted{color:var(--encre2)}\n.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:10px 18px;border:2.5px solid var(--trait);border-radius:16px;\nbackground:var(--fond);color:var(--encre);font-weight:800;font-size:1rem;box-shadow:0 4px 0 var(--trait);text-align:left;transition:transform .08s,box-shadow .08s}\n.btn:active:not(:disabled){transform:translateY(3px);box-shadow:0 1px 0 var(--trait)}\n.btn:disabled{opacity:.55;cursor:default}\n.btn.acc{background:var(--acc);color:var(--sur-acc)}\n.btn.ok{background:var(--vert);color:var(--fond)}\n.btn.ko{background:var(--fond);color:var(--rouge)}\n.btn.large{flex:1}\n.btn.petit{min-height:40px;font-size:.88rem;padding:6px 12px;box-shadow:0 3px 0 var(--trait)}\n.btn.grand{width:100%;justify-content:flex-start;min-height:64px;font-size:1.08rem}\n.btn.grand svg{width:26px;height:26px;flex:none}\n.btn.grand small{display:block;font-weight:600;font-size:.8rem;opacity:.85;margin-top:1px}\n.ligne-btn{display:flex;gap:10px;flex-wrap:wrap}\n.tete{display:flex;align-items:flex-end;gap:12px;margin:4px auto 18px}\n.tete .bristol{flex:none}\n.bulle{position:relative;flex:1;background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;padding:12px 14px;box-shadow:0 4px 0 var(--trait);font-weight:600;font-size:.95rem;margin-bottom:26px}\n.bulle::before{content:\"\";position:absolute;left:-11px;bottom:16px;width:18px;height:18px;background:var(--fond);border-left:2.5px solid var(--trait);border-bottom:2.5px solid var(--trait);transform:rotate(45deg)}\n.actions{display:flex;flex-direction:column;gap:12px}\n.ailleurs{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:.85rem}\n.ailleurs b{width:100%;color:var(--encre2);font-weight:700}\n.ailleurs a{color:var(--encre);font-weight:800;text-decoration:none;border:2px solid var(--trait);border-radius:999px;padding:4px 11px;background:var(--fond)}\n.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:18px}\n.stats div{background:var(--fond);border:2.5px solid var(--trait);border-radius:14px;padding:8px 6px;text-align:center;box-shadow:0 3px 0 var(--trait)}\n.stats b{display:block;font-family:var(--f-titre);font-size:1.5rem;line-height:1.1}\n.stats span{font-size:.75rem;color:var(--encre2);font-weight:600}\n.sec{font-family:var(--f-titre);font-size:1.3rem;margin:30px auto 12px}\n.unite{background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;margin-bottom:12px;box-shadow:0 4px 0 var(--trait);overflow:hidden}\n.u-tete{display:flex;align-items:center;gap:12px;width:100%;padding:12px 14px;background:none;border:0;text-align:left}\n.u-t{flex:1;min-width:0;display:flex;flex-direction:column}\n.u-t b{font-size:1rem;line-height:1.25}\n.u-t small{color:var(--encre2);font-weight:600}\n.u-jauge{flex:none;position:relative;width:54px;height:10px;border:2px solid var(--trait);border-radius:999px;overflow:hidden;background:var(--fond2)}\n.u-jauge i{position:absolute;left:0;top:0;bottom:0;background:color-mix(in srgb,var(--acc) 40%,var(--fond))}\n.u-jauge i.a{background:var(--acc)}\n.chev{width:20px;height:20px;flex:none;transition:transform .2s}\n.ouverte .chev{transform:rotate(180deg)}\n.noeuds{display:none;list-style:none;margin:0;padding:6px 14px 18px}\n.ouverte .noeuds{display:block}\n.u-act{display:none;flex-wrap:wrap;gap:8px;padding:2px 14px 4px}\n.ouverte .u-act{display:flex}\n.u-act .btn{gap:6px}\n.u-act .btn svg{width:18px;height:18px;flex:none}\n.noeuds li{display:flex;align-items:center;gap:12px;margin:10px 0 10px calc(var(--dx) + 66px);max-width:100%}\n.noeud{flex:none;width:58px;height:58px;border-radius:50%;border:3px solid var(--trait);background:var(--fond2);box-shadow:0 5px 0 var(--trait);font-family:var(--f-titre);font-weight:800;font-size:1.25rem;display:grid;place-items:center;padding:0}\n.noeud:active{transform:translateY(3px);box-shadow:0 2px 0 var(--trait)}\n.noeud svg{width:28px;height:28px}\n.noeud.fait{background:color-mix(in srgb,var(--acc) 35%,var(--fond))}\n.noeud.acq{background:#F2C14E;color:#3b2a00}\n.noeud.prochain{background:var(--acc);color:var(--sur-acc)}\n.n-t{font-size:.88rem;font-weight:700;line-height:1.25;min-width:0}\n.n-t small{display:block;font-weight:600;color:var(--encre2)}\n@media (max-width:420px){.noeuds li{margin-left:calc((var(--dx) + 66px) * .45)}}\n.profil{background:var(--fond);border:2.5px solid var(--trait);border-radius:18px;padding:14px;box-shadow:0 4px 0 var(--trait);display:flex;flex-direction:column;gap:12px}\n.p-niv{display:flex;align-items:center;gap:12px}\n.p-niv>div:last-child{flex:1;min-width:0}\n.p-niv small{color:var(--encre2);font-weight:600}\n.jauge{height:14px;border:2.5px solid var(--trait);border-radius:999px;background:var(--fond2);overflow:hidden;margin:6px 0 4px}\n.jauge i{display:block;height:100%;background:var(--acc);transition:width 1s cubic-bezier(.2,.8,.2,1)}\n.ligne{display:flex;align-items:center;gap:10px;font-weight:700}\n.ligne input{width:20px;height:20px;accent-color:var(--acc)}\ndetails summary{cursor:pointer;font-weight:800}\ndetails p{font-size:.9rem;color:var(--encre2)}\n.alerte{color:var(--rouge);font-weight:700;font-size:.9rem}\n.compte-pq{border-top:2px dashed color-mix(in srgb,var(--encre) 20%,transparent);padding-top:12px}\n.cpt-tete{display:flex;gap:12px;align-items:flex-start}\n.cpt-g{width:22px;height:22px;flex:none}\n.cpt-tete .cpt-g{width:30px;height:30px;margin-top:2px}\n.cpt-titre{display:block;font-weight:800}\n.cpt-txt{margin:3px 0 0;font-size:.88rem;color:var(--encre2)}\n.cpt-liste{margin:8px 0;padding-left:1.2em;font-size:.88rem;color:var(--encre2)}\n.cpt-liste li{margin:4px 0}\n.cpt-lien{color:var(--acc-fonce);font-weight:700}\n.cpt-avatar{flex:none;width:38px;height:38px;border-radius:50%;border:2.5px solid var(--trait);background:var(--acc);color:var(--sur-acc);display:grid;place-items:center;font-weight:900}\n.cpt-avatar{overflow:hidden}\n.cpt-avatar img{width:100%;height:100%;object-fit:cover;display:block}\n.cpt-edit{display:flex;gap:14px;align-items:center;margin-top:10px}\n.cpt-edit .cpt-act{margin-top:0;flex:1}\n.cpt-grand{width:72px;height:72px;font-size:1.6rem}\n.cpt-champ{display:flex;flex-direction:column;gap:4px;margin-top:12px;font-weight:800;font-size:.88rem}\n.cpt-champ input{font:inherit;font-weight:600;font-size:1rem;padding:10px 12px;border:2.5px solid var(--trait);border-radius:12px;background:var(--fond2);color:var(--encre)}\n.cpt-etat{margin:10px 0 0;font-size:.85rem;font-weight:700}\n.cpt-hl{color:var(--rouge)}\n.cpt-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}\n.cpt-btn{display:inline-flex;align-items:center;gap:8px;min-height:42px;padding:6px 14px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond);color:var(--encre);font-weight:800;font-size:.9rem;box-shadow:0 3px 0 var(--trait)}\n.cpt-btn:active:not(:disabled){transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.cpt-btn:disabled{opacity:.55}\n.cpt-prim{background:var(--fond);border-color:var(--trait)}\n.cpt-danger{color:var(--rouge);margin-top:8px}\n.cpt-plus{margin-top:10px}\n.cpt-plus summary{font-size:.85rem;color:var(--encre2);font-weight:700}\n.cpt-err{margin:10px 0 0;color:var(--rouge);font-weight:700;font-size:.88rem}\n.etape{font-size:.78rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--encre2);margin-bottom:10px}\n.carte{background:var(--fond);border:2.5px solid var(--trait);border-radius:20px;padding:16px;box-shadow:0 5px 0 var(--trait)}\n.ctx{font-size:.75rem;font-weight:800;color:var(--acc-fonce);text-transform:uppercase;letter-spacing:.04em;margin-bottom:8px}\n.q{font-family:var(--f-titre);font-size:1.3rem;line-height:1.3;font-weight:700}\n.qq{margin:8px 0 0;color:var(--encre2);font-weight:600}\n.r{margin-top:14px}\n.decouvre .r{margin-top:12px}\n.x{margin-top:12px;font-size:.93rem}\n.x-pli{margin-top:12px}\n.x-pli summary{font-size:.9rem;color:var(--encre2)}\n.astuce{font-size:.85rem;color:var(--encre2);text-align:center;margin:14px auto}\n.opts{display:flex;flex-direction:column;gap:10px;margin-top:16px}\n.opt{display:flex;align-items:center;gap:12px;width:100%;padding:10px 12px;border:2.5px solid var(--trait);border-radius:16px;background:var(--fond);box-shadow:0 4px 0 var(--trait);text-align:left;min-height:56px}\n.opt:active:not(:disabled){transform:translateY(3px);box-shadow:0 1px 0 var(--trait)}\n.opt:disabled{cursor:default}\n.opt .lettre{flex:none;width:30px;height:30px;border-radius:9px;border:2px solid var(--trait);display:grid;place-items:center;font-weight:900;font-size:.85rem}\n.o-r{flex:1;min-width:0;overflow-x:auto}\n.opt.bien{background:color-mix(in srgb,var(--vert) 18%,var(--fond));border-color:var(--vert)}\n.opt.bien .lettre{background:var(--vert);color:var(--fond);border-color:var(--vert)}\n.opt.faux{background:color-mix(in srgb,var(--rouge) 14%,var(--fond));border-color:var(--rouge)}\n.opt.faux .lettre{background:var(--rouge);color:var(--fond);border-color:var(--rouge)}\n.pied{position:fixed;left:0;right:0;bottom:0;z-index:2;padding:12px 16px;padding-bottom:max(14px,env(safe-area-inset-bottom));background:var(--fond);border-top:2.5px solid var(--trait)}\n.pied>*{max-width:640px;margin-left:auto;margin-right:auto}\n.pied.ok{background:color-mix(in srgb,var(--vert) 16%,var(--fond))}\n.pied.ko{background:color-mix(in srgb,var(--rouge) 12%,var(--fond))}\n.retour{margin-bottom:10px;max-height:42vh;overflow-y:auto}\n.retour .pq-ctx{margin-top:8px}\n.retour .r{margin-top:6px}\n.r-tete{display:flex;align-items:center;gap:10px}\n.r-tete b{font-family:var(--f-titre);font-size:1.2rem}\n.retour.ok b{color:var(--vert)}\n.retour.ko b{color:var(--rouge)}\n.retour .x{font-size:.88rem}\n.pq-ctx{margin:0;color:var(--encre2);font-size:.88rem}\n.revient{margin-top:16px;text-align:left}\n.revient ul{margin:6px 0 0;padding-left:1.2em;font-size:.92rem}\n.cit{margin:12px 0 0;padding:12px 14px;border-left:4px solid var(--acc);background:color-mix(in srgb,var(--acc) 7%,var(--fond));border-radius:0 12px 12px 0;font-size:1.02rem;line-height:1.9;font-style:italic}\n.cit.trous{font-style:normal}\n.trou{display:inline-block;min-width:4.2em;min-height:1.7em;padding:0 8px;margin:0 2px;vertical-align:baseline;border:0;border-bottom:3px solid var(--acc);border-radius:6px 6px 0 0;background:color-mix(in srgb,var(--acc) 12%,var(--fond));font:inherit;font-weight:800;color:var(--encre);line-height:1.5}\n.trou.plein{background:color-mix(in srgb,var(--acc) 22%,var(--fond))}\n.trou.juste{border-color:var(--vert);background:color-mix(in srgb,var(--vert) 18%,var(--fond))}\n.trou.faux{border-color:var(--rouge);background:color-mix(in srgb,var(--rouge) 14%,var(--fond));text-decoration:line-through}\n.corr{font-weight:800;color:var(--vert);margin-left:4px}\n.tuiles{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;justify-content:center}\n.tuile{padding:8px 13px;border:2.5px solid var(--trait);border-radius:12px;background:var(--fond);box-shadow:0 3px 0 var(--trait);font-weight:800;font-size:.98rem}\n.tuile:active:not(:disabled){transform:translateY(2px);box-shadow:0 1px 0 var(--trait)}\n.tuile:disabled{opacity:.25;box-shadow:none}\n.pts{margin:10px 0 0;padding-left:1.2em}\n.pts li{margin:5px 0}\n.pts.coche{list-style:none;padding:0}\n.pts.coche label{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;border:2px solid color-mix(in srgb,var(--encre) 18%,transparent);border-radius:12px;margin:6px 0;cursor:pointer}\n.pts.coche input{width:20px;height:20px;flex:none;margin-top:2px;accent-color:var(--vert)}\n.pts.coche label:has(input:checked){border-color:var(--vert);background:color-mix(in srgb,var(--vert) 10%,var(--fond))}\n.ordre-el{display:flex;align-items:center;gap:12px;width:100%;padding:10px 12px;border:2.5px solid var(--trait);border-radius:16px;background:var(--fond);box-shadow:0 4px 0 var(--trait);text-align:left;min-height:54px;font-weight:700}\n.ordre-el .rang{flex:none;width:30px;height:30px;border-radius:50%;border:2px dashed var(--trait);display:grid;place-items:center;font-weight:900}\n.ordre-el.choisi .rang{border-style:solid;background:var(--acc);color:var(--sur-acc)}\n.ordre-corr{margin:8px 0 0;padding-left:1.3em;font-size:.92rem}\n.ordre-corr li{margin:4px 0}\n.relier{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}\n.relier .col{display:flex;flex-direction:column;gap:10px}\n.rel{flex:1 0 auto;padding:10px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond);box-shadow:0 3px 0 var(--trait);font-weight:700;font-size:.88rem;line-height:1.3;text-align:left;min-height:56px}\n.rel.sel{background:color-mix(in srgb,var(--acc) 20%,var(--fond));border-color:var(--acc)}\n.rel.paire{--c:hsl(calc(140 + var(--n,0) * 55) 55% 45%);border-color:var(--c);background:color-mix(in srgb,var(--c) 16%,var(--fond));box-shadow:none;opacity:.85}\n.rel.non{border-color:var(--rouge)}\n.fr-pli{margin-top:10px;font-size:.92rem}\n.fr-pli summary{cursor:pointer;font-weight:800;color:var(--encre2)}\n.fr-pli .fr{margin-top:6px;color:var(--encre2)}\n.flash.inv .q{font-weight:600}\n.tape{margin:14px 0 0}\n.saisie{display:block;width:100%;min-height:52px;padding:10px 14px;border:2.5px solid var(--trait);border-radius:14px;background:var(--fond2);color:var(--encre);\nfont:inherit;font-size:1.12rem;font-weight:700;-webkit-appearance:none;appearance:none;box-shadow:inset 0 3px 0 color-mix(in srgb,var(--encre) 7%,transparent)}\n.saisie::placeholder{color:var(--encre2);opacity:.8;font-weight:600}\n.saisie:focus{outline:3px solid var(--acc);outline-offset:2px}\n.saisie[readonly]{outline:0}\n.saisie.juste{border-color:var(--vert);background:color-mix(in srgb,var(--vert) 14%,var(--fond))}\n.saisie.presque{border-color:var(--vert);border-style:dashed;background:color-mix(in srgb,var(--vert) 8%,var(--fond))}\n.saisie.faux{border-color:var(--rouge);background:color-mix(in srgb,var(--rouge) 9%,var(--fond));text-decoration:line-through;text-decoration-color:var(--rouge);text-decoration-thickness:2px}\n#rep>.pq-ctx{margin:12px 0 0}\n#rep>.pq-ctx+.r{margin-top:4px}\n@media (prefers-reduced-motion:no-preference){\n.rel.non{animation:secoueBtn .35s}\n@keyframes secoueBtn{25%,75%{transform:translateX(-4px)}50%{transform:translateX(4px)}}\n.rel.paire,.trou.plein{animation:pop .3s}\n.saisie.faux{animation:secoueBtn .35s}\n.saisie.juste,.saisie.presque{animation:pop .3s}\n}\n.bilan{text-align:center}\n.bilan .bristol{margin:0 auto}\n.bilan h1{font-family:var(--f-titre);font-size:1.8rem;margin:8px 0 4px}\n.gains{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:18px 0}\n.gain{border:2.5px solid var(--trait);border-radius:14px;overflow:hidden;box-shadow:0 3px 0 var(--trait);background:var(--fond)}\n.gain>span{display:block;font-size:.66rem;font-weight:900;letter-spacing:.05em;padding:4px 2px;color:#fff}\n.gain b{display:flex;align-items:center;justify-content:center;gap:4px;font-size:1.35rem;padding:8px 2px;font-family:var(--f-titre)}\n.gain b svg{width:20px;height:20px}\n.g1>span{background:#E0A800}.g1 b svg{color:#E0A800}\n.g2>span{background:var(--vert);color:var(--fond)}\n.g3>span{background:#F06A2A}.g3 b svg{color:#F06A2A}\n.niv-l{display:flex;justify-content:space-between;gap:10px;font-size:.9rem}\n.niv-l span{color:var(--encre2);font-weight:700}\n.niveau-up{position:fixed;inset:0;z-index:5;display:grid;place-items:center;background:color-mix(in srgb,var(--encre) 55%,transparent);padding:20px}\n.nu-carte{background:var(--fond);border:3px solid var(--trait);border-radius:24px;padding:22px;text-align:center;box-shadow:0 6px 0 var(--trait);max-width:340px;width:100%}\n.nu-carte .bristol{margin:0 auto}\n.nu-n{font-family:var(--f-titre);font-size:3.4rem;line-height:1;color:var(--acc)}\n.nu-t{font-weight:800}\n.r .fx-eq,.x .fx-eq{margin:0}\n.o-r .fx-eq{font-size:1.15rem;padding:10px 8px;border-radius:9px}\n.r .fx-u,.o-r .fx-u{font-size:1.05rem;padding:4px 10px}\n.pq-fx{background:none!important;border:0!important;box-shadow:none!important;padding:0!important}\n.bristol{display:block;line-height:0}\n.bristol svg{width:100%;height:auto;overflow:visible}\n.b-ombre{fill:color-mix(in srgb,var(--encre) 18%,transparent)}\n.b-fiche{fill:#FFFDF6;stroke:var(--trait);stroke-width:3}\n.b-bandeau{fill:var(--acc);stroke:var(--trait);stroke-width:3;stroke-linejoin:round}\n.b-ligne{stroke:color-mix(in srgb,var(--acc) 55%,#9fb6d6);stroke-width:2;fill:none;stroke-linecap:round}\n.b-trou{fill:var(--fond2);stroke:var(--trait);stroke-width:2}\n.b-bras{fill:none;stroke:var(--trait);stroke-width:5;stroke-linecap:round}\n.b-pied{fill:var(--trait)}\n.b-pup{fill:var(--trait)}\n.b-joue{fill:#FF8FA3;opacity:.55}\n.b-bouche{fill:none;stroke:var(--trait);stroke-width:2.6;stroke-linecap:round}\n.b-ouverte{fill:#7a2230;stroke:var(--trait);stroke-width:2.2}\n.b-yeux-joie,.b-yeux-dort{fill:none;stroke:var(--trait);stroke-width:2.8;stroke-linecap:round;display:none}\n.b-ouverte,.b-moue,.b-zzz,.b-crayon,.b-fete{display:none}\n.b-zzz text{font:900 13px/1 system-ui,sans-serif;fill:var(--encre2)}\n.bristol.joie .b-yeux{display:none}.bristol.joie .b-yeux-joie{display:inline}\n.bristol.joie .b-sourire{display:none}.bristol.joie .b-ouverte{display:inline}\n.bristol.triste .b-sourire{display:none}.bristol.triste .b-moue{display:inline}\n.bristol.dort .b-yeux{display:none}.bristol.dort .b-yeux-dort,.bristol.dort .b-zzz{display:inline}\n.bristol.fete .b-crayon,.tete .bristol .b-crayon,.bristol.fete .b-fete,.tete .bristol .b-fete{display:inline}\n.bristol.mini{flex:none}\n.confettis{position:fixed;inset:0;pointer-events:none;z-index:6;overflow:hidden}\n.confettis i{position:absolute;top:-20px;left:var(--x);width:9px;height:14px;border-radius:2px;animation:tombe var(--d) var(--t) cubic-bezier(.25,.6,.45,1) forwards}\n@keyframes tombe{to{transform:translate(var(--dx),110vh) rotate(var(--r))}}\n.xp-vol{position:fixed;z-index:6;transform:translate(-50%,0);font-weight:900;color:#E0A800;pointer-events:none;animation:vole 1.2s ease-out forwards;text-shadow:0 2px 0 var(--fond)}\n@keyframes vole{to{transform:translate(-50%,-60px);opacity:0}}\n@media (prefers-reduced-motion:no-preference){\n.voile.entre{animation:entre .32s cubic-bezier(.2,.9,.3,1.1)}\n@keyframes entre{from{opacity:0;transform:translateY(24px) scale(.98)}}\n.flotte svg{animation:flotte 3.2s ease-in-out infinite}\n@keyframes flotte{50%{transform:translateY(-5px) rotate(-2deg)}}\n.b-yeux{animation:cligne 4.5s infinite;transform-origin:60px 70px}\n@keyframes cligne{0%,94%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}\n.saute svg{animation:saute .55s cubic-bezier(.3,1.6,.5,1)}\n@keyframes saute{40%{transform:translateY(-12px) scale(1.06)}}\n.secoue svg{animation:secoue .45s}\n@keyframes secoue{20%,60%{transform:translateX(-5px) rotate(-4deg)}40%,80%{transform:translateX(5px) rotate(4deg)}}\n.fete svg{animation:fete 1s cubic-bezier(.3,1.5,.5,1) 2}\n@keyframes fete{30%{transform:translateY(-16px) rotate(-6deg)}60%{transform:translateY(0) rotate(5deg)}}\n.noeud.prochain{animation:pulse 1.8s ease-in-out infinite}\n@keyframes pulse{50%{box-shadow:0 5px 0 var(--trait),0 0 0 9px color-mix(in srgb,var(--acc) 25%,transparent)}}\n.flash.tourne{animation:tourne .38s ease-out}\n@keyframes tourne{0%{transform:perspective(700px) rotateY(0)}50%{transform:perspective(700px) rotateY(80deg)}100%{transform:perspective(700px) rotateY(0)}}\n.combo.pop{animation:pop .35s cubic-bezier(.3,1.7,.5,1)}\n@keyframes pop{50%{transform:scale(1.35)}}\n.ouverte .noeuds li{animation:monte .35s both}\n.ouverte .noeuds li:nth-child(2){animation-delay:.04s}.ouverte .noeuds li:nth-child(3){animation-delay:.08s}.ouverte .noeuds li:nth-child(4){animation-delay:.12s}\n.ouverte .noeuds li:nth-child(5){animation-delay:.16s}.ouverte .noeuds li:nth-child(n+6){animation-delay:.2s}\n@keyframes monte{from{opacity:0;translate:0 10px}}\n.carte,.opts .opt,.retour{animation:monte .3s both}\n.opts .opt:nth-child(2){animation-delay:.05s}.opts .opt:nth-child(3){animation-delay:.1s}.opts .opt:nth-child(4){animation-delay:.15s}\n.nu-carte{animation:entre .4s cubic-bezier(.3,1.5,.5,1)}\n.jauge i,.prog i{transition-duration:1s}\n.pc-fantome,.pc-fantome *{animation:none!important;transition:none!important}\n.ecran.arrive>:not(.pied):not(.ap-nav):not(.ap-go):not(.ap-cale){animation:arrive .34s cubic-bezier(.2,.8,.2,1) both}\n.ecran.arrive-r>:not(.pied):not(.ap-nav):not(.ap-go):not(.ap-cale){animation:arrive-r .34s cubic-bezier(.2,.8,.2,1) both}\n.ecran.arrive>:nth-child(2),.ecran.arrive-r>:nth-child(2){animation-delay:.04s}\n.ecran.arrive>:nth-child(3),.ecran.arrive-r>:nth-child(3){animation-delay:.08s}\n.ecran.arrive>:nth-child(4),.ecran.arrive-r>:nth-child(4){animation-delay:.12s}\n.ecran.arrive>:nth-child(n+5),.ecran.arrive-r>:nth-child(n+5){animation-delay:.16s}\n@keyframes arrive{from{opacity:0;transform:translateX(24px)}}\n@keyframes arrive-r{from{opacity:0;transform:translateX(-24px)}}\n.voile.sort{animation:sort .22s cubic-bezier(.4,0,1,1) both;pointer-events:none}\n@keyframes sort{to{opacity:0;transform:translateY(20px) scale(.985)}}\n}\n.voile{background-color:var(--fond2);background-image:var(--lueur,none),var(--papier,none);background-size:auto;font-size:17px;line-height:1.5;\nfont-feature-settings:\"kern\",\"liga\",\"onum\"}\n:focus-visible{outline:2px solid var(--acc);outline-offset:3px}\n.muted{font-style:italic}\n.barre{gap:12px;background:var(--fond);border-bottom:0;box-shadow:0 1px 0 var(--trait),0 4px 0 -1px var(--fond),0 4px 0 0 var(--trait)}\n.rond{width:38px;height:38px;border:1px solid var(--trait);background:var(--fond);color:var(--encre);box-shadow:inset 0 0 0 2px var(--fond),inset 0 0 0 3px var(--filet,transparent);border-radius:50%}\n.rond:hover{border-color:var(--acc);color:var(--acc)}\n.rond:active{transform:scale(.95);box-shadow:none}\n.b-titre b{font-family:var(--f-titre);font-weight:400;font-size:1.3rem;letter-spacing:.01em}\n.b-titre span{font-variant:small-caps;text-transform:lowercase;letter-spacing:.1em;font-size:.86rem;color:var(--acc-fonce)}\n.pastille{border:1px solid var(--trait);border-radius:2px;background:var(--fond);font-weight:600;font-size:.92rem;padding:3px 8px;font-variant-numeric:oldstyle-nums}\n.pastille svg{color:var(--or,var(--acc))}\n.pastille.niv{background:var(--fond);color:var(--acc-fonce);border-color:var(--acc);box-shadow:inset 0 0 0 2px var(--fond),inset 0 0 0 3px color-mix(in srgb,var(--acc) 40%,transparent);font-variant:small-caps}\n.prog{height:7px;border:1px solid var(--trait);border-radius:0;background:var(--fond)}\n.prog i{border-radius:0;background:repeating-linear-gradient(90deg,var(--acc) 0 10px,color-mix(in srgb,var(--acc) 80%,var(--fond)) 10px 11px)}\n.combo{color:var(--acc-fonce);font-style:italic;font-weight:600}\n.combo svg{color:var(--or,var(--acc))}\n.btn{min-height:48px;border:1px solid var(--trait);border-radius:2px;background:var(--fond);color:var(--encre);font-weight:500;font-size:1.06rem;\nfont-variant:small-caps;letter-spacing:.06em;box-shadow:inset 0 0 0 3px var(--fond),inset 0 0 0 4px var(--filet,transparent);transition:border-color .15s,background .15s,transform .1s}\n.btn:hover:not(:disabled){border-color:var(--acc)}\n.btn:active:not(:disabled){transform:translateY(1px);box-shadow:inset 0 0 0 3px var(--fond),inset 0 0 0 4px var(--acc)}\n.btn.acc{background:var(--acc);color:var(--sur-acc);border-color:var(--acc);box-shadow:inset 0 0 0 3px var(--acc),inset 0 0 0 4px color-mix(in srgb,var(--sur-acc) 45%,transparent)}\n.btn.acc:active:not(:disabled){box-shadow:inset 0 0 0 3px var(--acc),inset 0 0 0 4px var(--sur-acc)}\n.btn.ok{background:var(--vert);color:var(--fond);border-color:var(--vert);box-shadow:inset 0 0 0 3px var(--vert),inset 0 0 0 4px color-mix(in srgb,var(--fond) 40%,transparent)}\n.btn.ko{background:var(--fond);color:var(--rouge);border-color:color-mix(in srgb,var(--rouge) 60%,var(--trait))}\n.btn.petit{min-height:40px;font-size:.96rem}\n.btn.grand{min-height:68px;padding:10px 16px;gap:14px;font-variant:normal;letter-spacing:0;font-family:var(--f-titre);font-weight:400;font-size:1.28rem}\n.btn.grand svg{width:40px;height:40px;padding:9px;border-radius:50%;border:1px solid var(--acc);color:var(--acc-fonce);box-shadow:inset 0 0 0 2px var(--fond),inset 0 0 0 3px color-mix(in srgb,var(--acc) 35%,transparent)}\n.btn.grand.acc svg{color:var(--sur-acc);border-color:var(--sur-acc);box-shadow:inset 0 0 0 2px var(--acc),inset 0 0 0 3px color-mix(in srgb,var(--sur-acc) 45%,transparent)}\n.btn.grand small{font-family:var(--f-texte);font-style:italic;font-size:.82rem;font-weight:400;opacity:.9;margin-top:2px}\n.tete{align-items:center;gap:12px;margin:6px auto 22px}\n.tete .bristol{position:relative}\n.tete .bristol::before{content:\"\";position:absolute;left:8%;right:8%;top:2%;bottom:30%;border-radius:50%;background:radial-gradient(closest-side,color-mix(in srgb,var(--or,#c9973a) 26%,transparent),transparent);pointer-events:none}\n.tete .bristol svg{position:relative}\n.bulle{margin-bottom:0;border:0;border-left:1px solid var(--trait);border-radius:0;background:transparent;box-shadow:none;\nfont-style:italic;font-weight:400;font-size:1.08rem;line-height:1.45;padding:6px 4px 6px 34px}\n.bulle::before{content:\"☞\";left:4px;top:4px;bottom:auto;width:auto;height:auto;background:none;border:0;transform:none;color:var(--acc);font-style:normal;font-size:1.35rem;line-height:1}\n.actions{gap:10px}\n.ailleurs b{font-variant:small-caps;text-transform:lowercase;letter-spacing:.1em;font-weight:500;color:var(--acc-fonce)}\n.ailleurs a{border:1px solid var(--trait);border-radius:2px;font-weight:500;background:var(--fond);font-style:italic}\n.stats{gap:8px}\n.stats div{position:relative;border:1px solid var(--trait);border-radius:0;box-shadow:inset 0 0 0 3px var(--fond),inset 0 0 0 4px var(--filet,transparent);background:var(--fond);padding:10px 6px 9px}\n.stats b{font-family:var(--f-titre);font-weight:400;font-size:1.8rem;font-variant-numeric:oldstyle-nums;color:var(--acc-fonce)}\n.stats span{font-variant:small-caps;text-transform:lowercase;letter-spacing:.08em;font-size:.86rem;font-weight:500}\n.sec{display:flex;align-items:center;justify-content:center;gap:12px;font-family:var(--f-titre);font-weight:400;font-size:1.45rem;margin:34px auto 14px;text-align:center}\n.sec::before,.sec::after{content:\"\";flex:1;max-width:90px;height:4px;border-top:1px solid var(--trait);border-bottom:1px solid var(--trait)}\n.unite{border:1px solid var(--trait);border-radius:0;background:var(--fond);background-image:var(--papier,none);box-shadow:inset 0 0 0 4px var(--fond),inset 0 0 0 5px var(--filet,transparent),0 8px 18px -16px color-mix(in srgb,var(--encre) 70%,transparent);margin-bottom:12px;counter-reset:feuillet}\n.u-tete{padding:14px 16px;gap:12px}\n.u-t b{font-family:var(--f-titre);font-weight:400;font-size:1.22rem;line-height:1.2}\n.u-t b::first-letter{color:var(--acc);font-size:1.3em}\n.u-t small{font-style:italic;font-weight:400;font-size:.86rem}\n.u-jauge{width:48px;height:5px;border:1px solid var(--trait);border-radius:0;background:var(--fond)}\n.u-jauge i{background:color-mix(in srgb,var(--acc) 45%,var(--fond))}\n.u-jauge i.a{background:var(--acc)}\n.chev{color:var(--acc-fonce)}\n.noeuds{position:relative;padding:4px 16px 18px}\n.noeuds::before{content:\"\";position:absolute;left:41px;top:16px;bottom:30px;border-left:1px dotted var(--acc)}\n.noeuds li{transform:none!important;margin:10px 0;gap:16px;counter-increment:feuillet}\n.noeud{position:relative;width:52px;height:52px;border:0;border-radius:0;background:none;box-shadow:none;font-family:var(--f-titre);font-weight:400;font-size:1.15rem;color:var(--encre2)}\n.noeud::before{content:\"\";position:absolute;inset:8px;transform:rotate(45deg);border:1px solid var(--trait);background:var(--fond);box-shadow:inset 0 0 0 2px var(--fond),inset 0 0 0 3px var(--filet,transparent)}\n.noeud.fait,.noeud.acq,.noeud.prochain{background:none;box-shadow:none;border:0}\n.noeud>*{position:relative}\n.noeud span{font-size:0}\n.noeud span::after{content:counter(feuillet);font-size:1.12rem;font-variant-numeric:oldstyle-nums}\n.noeud svg{width:20px;height:20px}\n.noeud:active{transform:scale(.95);box-shadow:none}\n.noeud.fait{color:var(--acc-fonce)}\n.noeud.fait::before{background:color-mix(in srgb,var(--acc) 12%,var(--fond));border-color:color-mix(in srgb,var(--acc) 60%,var(--trait))}\n.noeud.acq{color:var(--sur-acc)}\n.noeud.acq::before{background:var(--or,var(--acc));border-color:var(--or,var(--acc));box-shadow:inset 0 0 0 2px var(--or,var(--acc)),inset 0 0 0 3px color-mix(in srgb,var(--sur-acc) 50%,transparent)}\n.noeud.prochain{color:var(--sur-acc)}\n.noeud.prochain::before{background:var(--acc);border-color:var(--acc);box-shadow:inset 0 0 0 2px var(--acc),inset 0 0 0 3px color-mix(in srgb,var(--sur-acc) 50%,transparent)}\n.n-t{font-size:1.02rem;font-weight:500}\n.n-t small{font-style:italic;font-weight:400;font-size:.86rem}\n.profil{border:1px solid var(--trait);border-radius:0;box-shadow:inset 0 0 0 4px var(--fond),inset 0 0 0 5px var(--filet,transparent)}\n.p-niv b{font-family:var(--f-titre);font-weight:400;font-size:1.2rem}\n.p-niv small{font-style:italic;font-weight:400}\n.jauge{height:6px;border:1px solid var(--trait);border-radius:0;background:var(--fond)}\n.jauge i{background:var(--acc)}\n.ligne{font-weight:500}\ndetails summary{font-weight:500;font-variant:small-caps;letter-spacing:.06em;font-size:1.05rem}\n.compte-pq{border-top:1px dotted var(--trait)}\n.cpt-titre{font-family:var(--f-titre);font-weight:400;font-size:1.12rem}\n.cpt-avatar{border:1px solid var(--acc);background:var(--acc);color:var(--sur-acc);font-family:var(--f-titre);font-weight:400}\n.cpt-champ{font-weight:500}\n.cpt-champ input{border:0;border-bottom:1px solid var(--trait);border-radius:0;background:transparent}\n.cpt-btn{border:1px solid var(--trait);border-radius:2px;box-shadow:none;font-weight:500;font-variant:small-caps;letter-spacing:.05em;font-size:1rem}\n.cpt-btn:active:not(:disabled){transform:translateY(1px);box-shadow:none}\n.cpt-prim{background:var(--acc);color:var(--sur-acc);border-color:var(--acc)}\n.etape{font-variant:small-caps;text-transform:lowercase;font-size:.95rem;font-weight:500;letter-spacing:.12em;color:var(--acc-fonce);text-align:center}\n.etape::before,.etape::after{content:\"\";display:inline-block;width:18px;height:1px;vertical-align:middle;margin:0 .55em;background:var(--trait)}\n@media (max-width:400px){.etape::before,.etape::after{display:none}}\n.carte{position:relative;border:1px solid var(--trait);border-radius:0;background:var(--fond);background-image:var(--papier,none);padding:20px 20px 36px;\nbox-shadow:inset 0 0 0 5px var(--fond),inset 0 0 0 6px var(--filet,transparent),0 14px 26px -22px color-mix(in srgb,var(--encre) 80%,transparent)}\n.carte::after{content:\"❧\";position:absolute;left:0;right:0;bottom:8px;text-align:center;color:var(--acc);font-size:1.05rem;line-height:1;opacity:.85}\n.ctx{font-variant:small-caps;text-transform:lowercase;font-size:.9rem;font-weight:500;letter-spacing:.08em;color:var(--acc-fonce);text-align:center;\npadding-bottom:8px;margin-bottom:14px;border-bottom:1px solid var(--trait);box-shadow:0 3px 0 -2px var(--trait)}\n.q{font-family:var(--f-titre);font-weight:400;font-size:1.48rem;line-height:1.25}\n.q::first-letter{color:var(--acc);font-size:1.32em;line-height:.9}\n.qq{font-style:italic;font-weight:400;font-size:1.04rem}\n.flash.inv .q{font-family:var(--f-texte);font-weight:400;font-size:1.2rem;line-height:1.45}\n.r{font-size:1.08rem;line-height:1.55}\n.decouvre .r{border-top:1px dotted var(--trait);padding-top:12px}\n.x{font-size:.98rem;color:var(--encre2);line-height:1.5}\n.x p{margin:.45em 0}\n.x-pli summary,.fr-pli summary{font-variant:small-caps;letter-spacing:.08em;font-weight:500;color:var(--acc-fonce)}\n.astuce{font-style:italic;font-size:1rem}\n.astuce::before{content:\"☞ \";color:var(--acc);font-style:normal}\n.pq-nom{display:block;font-size:1.55rem}\n.pq-date{display:block;margin-top:4px;font-family:var(--f-texte);font-size:1rem;font-variant-numeric:oldstyle-nums;color:var(--encre2)}\n.pq-date::before{content:\"(\";}.pq-date::after{content:\")\"}\n.pq-idee{display:block;font-family:var(--f-texte);font-style:italic;font-size:1.12rem;line-height:1.35;color:var(--encre2);margin-bottom:6px}\n.pq-oeuvre{display:block}\n.pq-ref{display:block;margin-top:6px;font-family:var(--f-texte);font-size:.95rem;font-style:italic;color:var(--encre2)}\n.pq-citq{display:block;font-family:var(--f-texte);font-style:italic;font-size:1.3rem;line-height:1.4}\n.pq-src{font-variant:small-caps;letter-spacing:.04em;color:var(--acc-fonce)}\n.decouvre .cit + .r{font-family:var(--f-titre);font-size:1.2rem;text-align:right;margin-top:8px;border-top:0;padding-top:0}\n.decouvre .cit + .r::before{content:\"— \"}\n.retour .r{font-family:var(--f-titre);font-size:1.15rem}\n.cit{position:relative;margin:16px 0 0;padding:4px 8px 4px 30px;border:0;border-radius:0;background:none;font-family:var(--f-texte);font-style:italic;font-size:1.2rem;line-height:1.75;color:var(--encre)}\n.cit::before{content:\"«\";position:absolute;left:2px;top:-2px;font-size:2.2rem;line-height:1;color:var(--acc);font-style:normal}\n.cit.trous{font-style:italic}\n.trou{min-width:3.8em;border:0;border-bottom:1px solid var(--acc);border-radius:0;background:color-mix(in srgb,var(--acc) 7%,transparent);font-family:var(--f-texte);font-style:normal;font-weight:600}\n.trou.plein{background:color-mix(in srgb,var(--acc) 14%,transparent)}\n.trou.juste{border-color:var(--vert);background:color-mix(in srgb,var(--vert) 14%,transparent)}\n.trou.faux{border-color:var(--rouge);background:color-mix(in srgb,var(--rouge) 12%,transparent)}\n.corr{font-style:normal}\n.tuiles{gap:8px}\n.tuile{border:1px solid var(--trait);border-radius:2px;background:var(--fond);box-shadow:inset 0 0 0 2px var(--fond),inset 0 0 0 3px var(--filet,transparent);font-style:italic;font-weight:500;font-size:1.08rem;padding:7px 12px}\n.tuile:active:not(:disabled){transform:translateY(1px);box-shadow:none}\n.tuile:disabled{opacity:.25}\n.pts li{margin:7px 0}\n.pts li::marker{color:var(--acc)}\n.pts.coche label{border:1px solid var(--trait);border-radius:0;background:var(--fond)}\n.pts.coche input{accent-color:var(--vert)}\n.opts{gap:9px}\n.opt{min-height:56px;border:1px solid var(--trait);border-radius:0;background:var(--fond);box-shadow:inset 0 0 0 3px var(--fond),inset 0 0 0 4px var(--filet,transparent);font-size:1.08rem}\n.opt:hover:not(:disabled){border-color:var(--acc)}\n.opt:active:not(:disabled){transform:translateY(1px)}\n.opt .lettre{width:30px;height:30px;border:0;border-right:1px solid var(--trait);border-radius:0;font-family:var(--f-titre);font-weight:400;font-size:1.35rem;color:var(--acc)}\n.opt.bien{background:color-mix(in srgb,var(--vert) 11%,var(--fond));border-color:var(--vert);box-shadow:inset 4px 0 0 var(--vert)}\n.opt.bien .lettre{background:none;color:var(--vert);border-color:var(--vert)}\n.opt.faux{background:color-mix(in srgb,var(--rouge) 9%,var(--fond));border-color:var(--rouge);box-shadow:inset 4px 0 0 var(--rouge);text-decoration:line-through;text-decoration-color:color-mix(in srgb,var(--rouge) 70%,transparent)}\n.opt.faux .lettre{background:none;color:var(--rouge);border-color:var(--rouge)}\n.ordre-el{border:1px solid var(--trait);border-radius:0;box-shadow:inset 0 0 0 3px var(--fond),inset 0 0 0 4px var(--filet,transparent);font-weight:500;font-size:1.04rem}\n.ordre-el .rang{border:1px dotted var(--acc);font-family:var(--f-titre);font-weight:400;color:var(--acc-fonce)}\n.ordre-el.choisi .rang{border-style:solid;background:var(--acc);color:var(--sur-acc)}\n.rel{border:1px solid var(--trait);border-radius:0;box-shadow:none;font-weight:500;font-size:.98rem;background:var(--fond)}\n.relier .col:first-child .rel{font-style:italic}\n.relier .col:last-child .rel{font-family:var(--f-titre);font-weight:400;font-size:1.05rem}\n.rel.sel{background:color-mix(in srgb,var(--acc) 12%,var(--fond));border-color:var(--acc);box-shadow:inset 3px 0 0 var(--acc)}\n.rel.paire{--c:hsl(calc(25 + var(--n,0) * 70) 45% 40%);box-shadow:inset 3px 0 0 var(--c);border-color:var(--c);background:color-mix(in srgb,var(--c) 9%,var(--fond));opacity:.92}\n.pied{background:var(--fond);border-top:0;box-shadow:0 -1px 0 var(--trait),0 -4px 0 -1px var(--fond),0 -4px 0 0 var(--trait),0 -14px 24px -18px color-mix(in srgb,var(--encre) 60%,transparent)}\n.pied.ok{background:color-mix(in srgb,var(--vert) 10%,var(--fond))}\n.pied.ko{background:color-mix(in srgb,var(--rouge) 8%,var(--fond))}\n.r-tete b{font-family:var(--f-titre);font-weight:400;font-size:1.35rem}\n.bilan h1{font-family:var(--f-titre);font-weight:400;font-size:2.1rem}\n.bilan h1::after{content:\"❦\";display:block;margin-top:2px;font-size:1.1rem;color:var(--acc)}\n.gains{gap:8px}\n.gain{border:1px solid var(--trait);border-radius:0;box-shadow:inset 0 0 0 3px var(--fond),inset 0 0 0 4px var(--filet,transparent)}\n.gain>span{font-variant:small-caps;text-transform:lowercase;font-weight:500;letter-spacing:.1em;font-size:.86rem;background:transparent!important;color:var(--acc-fonce)!important;border-bottom:1px solid var(--trait)}\n.gain b{font-family:var(--f-titre);font-weight:400;font-size:1.55rem;font-variant-numeric:oldstyle-nums}\n.gain b svg{color:var(--or,var(--acc))!important}\n.niv-l span{font-style:italic;font-weight:400}\n.niveau-up{background:color-mix(in srgb,#120c06 60%,transparent)}\n.nu-carte{border:1px solid var(--trait);border-radius:0;background:var(--fond);background-image:var(--papier,none);box-shadow:inset 0 0 0 6px var(--fond),inset 0 0 0 7px var(--acc),0 24px 50px -20px rgba(0,0,0,.6);padding:28px 22px}\n.nu-carte::before{content:\"Ex libris\";display:block;font-variant:small-caps;text-transform:lowercase;letter-spacing:.24em;font-size:.95rem;color:var(--acc-fonce);margin-bottom:2px}\n.nu-n{font-family:var(--f-titre);font-weight:400;color:var(--acc);font-variant-numeric:oldstyle-nums}\n.nu-t{font-style:italic;font-weight:400;font-size:1.2rem}\n.confettis i{width:8px;height:8px;border-radius:0!important;background:var(--or,#c9973a)!important;box-shadow:inset 0 0 0 1px color-mix(in srgb,#fff 35%,transparent)}\n.confettis i:nth-child(3n+1){background:var(--acc)!important;width:6px;height:10px}\n.confettis i:nth-child(3n+2){background:color-mix(in srgb,var(--or,#c9973a) 60%,#fff8d8)!important;transform:rotate(45deg)}\n.xp-vol{color:var(--acc-fonce);font-style:italic;font-size:1.2rem;text-shadow:0 1px 0 var(--fond)}\n.saisie{min-height:50px;border:0;border-bottom:1px solid var(--trait);border-radius:0;background:transparent;box-shadow:0 3px 0 -2px var(--trait);\nfont-family:var(--f-texte);font-style:italic;font-size:1.3rem;font-weight:500;color:var(--encre);padding:8px 6px}\n.saisie::placeholder{font-weight:400}\n.saisie:focus{outline:0;border-color:var(--acc);box-shadow:0 3px 0 -2px var(--acc)}\n.saisie.juste{border-color:var(--vert);background:color-mix(in srgb,var(--vert) 9%,transparent);box-shadow:0 3px 0 -2px var(--vert)}\n.saisie.presque{border-color:var(--vert);border-bottom-style:dashed;background:color-mix(in srgb,var(--vert) 6%,transparent)}\n.saisie.faux{border-color:var(--rouge);background:color-mix(in srgb,var(--rouge) 8%,transparent);box-shadow:0 3px 0 -2px var(--rouge)}\n.bristol .m-ombre{fill:color-mix(in srgb,var(--encre) 16%,transparent)}\n.bristol .m-anse{fill:none;stroke:#8a6420;stroke-width:4;stroke-linecap:round}\n.bristol .m-plateau2{fill:#a77a26;stroke:#5b3f10;stroke-width:1.6;stroke-linejoin:round}\n.bristol .m-plateau{fill:#d6a943;stroke:#5b3f10;stroke-width:1.6}\n.bristol .m-bobeche{fill:#c99636;stroke:#5b3f10;stroke-width:1.6;stroke-linejoin:round}\n.bristol .m-reflet-or{fill:none;stroke:#f4dc95;stroke-width:1.8;stroke-linecap:round}\n.bristol .m-cire{fill:#f5e8c8;stroke:#3a2616;stroke-width:2;stroke-linejoin:round}\n.bristol .m-cire-ombre{fill:#e4cf9f}\n.bristol .m-dessus{fill:#fbf2da;stroke:#3a2616;stroke-width:1.4}\n.bristol .m-coulure{fill:#fbf2da;stroke:#3a2616;stroke-width:1.4;stroke-linejoin:round}\n.bristol .m-meche{fill:none;stroke:#2a1a0e;stroke-width:2.2;stroke-linecap:round}\n.bristol .m-joue{fill:#c8553f;opacity:.32}\n.bristol .m-oeil{fill:#2a1a0e}\n.bristol .m-reflet{fill:#fff}\n.bristol .b-yeux-joie,.bristol .b-yeux-dort{fill:none;stroke:#2a1a0e;stroke-width:2.4;stroke-linecap:round}\n.bristol .m-bouche{fill:none;stroke:#2a1a0e;stroke-width:2.2;stroke-linecap:round}\n.bristol .b-ouverte{fill:#8c2a1c;stroke:#2a1a0e;stroke-width:1.6;stroke-linejoin:round}\n.bristol .m-sourcil{fill:none;stroke:#2a1a0e;stroke-width:1.8;stroke-linecap:round}\n.bristol .m-bras{fill:none;stroke:#3a2616;stroke-width:2.6;stroke-linecap:round}\n.bristol .m-halo{fill:#ffc561;opacity:.22}\n.bristol .m-flamme-ext{fill:#f0a22e;stroke:#a3520f;stroke-width:1.2;stroke-linejoin:round}\n.bristol .m-flamme-int{fill:#fff0b8}\n.bristol .m-rayon{fill:none;stroke:var(--or,#c9973a);stroke-width:2.2;stroke-linecap:round}\n.bristol .m-etoile{fill:var(--acc)}\n.bristol .b-zzz text{font:italic 600 15px/1 var(--f-texte);fill:var(--encre2)}\n.b-fete{display:none}\n.bristol.fete .b-fete,.tete .bristol .b-fete{display:inline}\n.bristol.dort .m-flamme{transform-box:view-box;transform-origin:60px 46px;transform:scale(.55,.5)}\n.bristol.dort .m-halo{opacity:.08}\n.bristol.triste .m-flamme{transform-box:view-box;transform-origin:60px 46px;transform:rotate(-14deg) scale(.85)}\n.vide .bristol{margin:0 auto 14px}\n@media (prefers-reduced-motion:no-preference){\n.voile.entre{animation:pq-feuillette .42s cubic-bezier(.2,.8,.2,1)}\n@keyframes pq-feuillette{from{opacity:0;transform:perspective(900px) rotateY(-6deg) translateX(18px)}}\n.flotte svg{animation:none}\n.m-flamme{transform-box:view-box;transform-origin:60px 46px;animation:pq-vacille 2.6s ease-in-out infinite}\n@keyframes pq-vacille{0%,100%{transform:rotate(0) scale(1,1)}22%{transform:rotate(-3deg) scale(.97,1.04)}48%{transform:rotate(2.5deg) scale(1.02,.96)}74%{transform:rotate(-1.5deg) scale(.99,1.03)}}\n.m-halo{transform-box:fill-box;transform-origin:center;animation:pq-halo 2.6s ease-in-out infinite}\n@keyframes pq-halo{50%{transform:scale(1.14);opacity:.3}}\n.bristol.dort .m-flamme{animation:none}\n.bristol.triste .m-flamme{animation:none}\n.b-yeux{animation:pq-cligne 5.2s infinite;transform-box:fill-box;transform-origin:center}\n@keyframes pq-cligne{0%,93%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}\n.bristol.fete .m-gloire,.tete .bristol .m-gloire{transform-box:view-box;transform-origin:60px 30px;animation:pq-gloire 9s linear infinite}\n@keyframes pq-gloire{to{transform:rotate(360deg)}}\n.bristol.fete .m-bras,.bristol.saute .m-bras{animation:pq-bras .32s ease-in-out 4 alternate}\n@keyframes pq-bras{to{transform:translateY(-4px)}}\n.noeud.prochain{animation:none}\n.noeud.prochain::before{animation:pq-sceau 2.4s ease-in-out infinite}\n@keyframes pq-sceau{50%{box-shadow:inset 0 0 0 2px var(--acc),inset 0 0 0 3px color-mix(in srgb,var(--sur-acc) 50%,transparent),0 0 0 6px color-mix(in srgb,var(--acc) 18%,transparent)}}\n.carte{animation:pq-page .42s cubic-bezier(.2,.8,.25,1) both;transform-origin:0 50%}\n@keyframes pq-page{from{opacity:0;transform:perspective(900px) rotateY(-9deg)}}\n.carte.flash.tourne{animation:pq-tourne .5s cubic-bezier(.2,.8,.25,1)}\n@keyframes pq-tourne{0%{transform:perspective(900px) rotateY(0)}45%{transform:perspective(900px) rotateY(-14deg);opacity:.75}100%{transform:none}}\n.opts .opt,.retour,.ordre-el{animation:pq-encre .34s both}\n@keyframes pq-encre{from{opacity:0;filter:blur(1.5px)}}\n.ouverte .noeuds li{animation:pq-encre .3s both}\n.sec::before,.sec::after{animation:pq-filet .7s ease-out both}\n@keyframes pq-filet{from{transform:scaleX(0)}}\n.bilan h1::after{animation:pq-fleuron 1s .15s ease-out both}\n@keyframes pq-fleuron{from{opacity:0;transform:rotate(-90deg) scale(.4)}}\n.confettis i{animation-timing-function:cubic-bezier(.3,.5,.5,1)}\n}";

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poser); else poser();
})();
