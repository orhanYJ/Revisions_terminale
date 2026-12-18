/* ===== Conteneurs communs : chaque fichier data-*.js y ajoute ses chapitres, dossiers et animations ===== */
var CHAPS = {};      /* CHAPS["t3-a1"] = { … } : un chapitre (voir RENFORTS.md) */
var DOSSIERS = {};   /* DOSSIERS.t3 = { … } : frise, notions, acteurs, cartes, débats, sujets corrigés d'un thème */
var ANIMS = {};      /* ANIMS.nom = { … } : animation explicative pas à pas (voir RENFORTS.md) */
/* Déclare un thème rédigé : rediger("t3", { pb: "problématique", chs: ["t3-intro", "t3-a1", "t3-a2", "t3-otc"] }) */
function rediger(id, o) {
  var t = THEMES.filter(function (x) { return x.id === id; })[0];
  t.statut = "redige";
  if (o.pb) t.pb = o.pb;
  if (o.ecrit) t.ecrit = o.ecrit;
  [t.intro].concat(t.axes, [t.otc]).forEach(function (b, i) { b.ch = o.chs[i]; });
}

/* ===== Programme officiel (arrêté du 19 juillet 2019, BO spécial n° 8 du 25 juillet 2019) ===== */
var THEMES = [
  { id: "t1", n: 1, titre: "De nouveaux espaces de conquête", h: "26-28 h", statut: "redige",
    obj: "Identifier, au-delà des territoires terrestres, les possibilités d'affirmation et de développement des États liées à la conquête de l'espace et de l'océan ; comprendre les défis et rivalités qui en découlent avec l'entrée en jeu de nouveaux acteurs, notamment les entreprises privées.",
    pb: "Le droit international peut-il réguler les rivalités nées de l'affirmation de la puissance dans les espaces océaniques et extra-atmosphériques ?",
    ecrit: "Pas à l'écrit en 2027 (années impaires) : évaluable à l'écrit en 2028. Toujours utile pour le Grand oral et pour comprendre le thème 2.",
    ecrit27: false,
    intro: { t: "Océan et espace : quelles spécificités ?", j: ["Une connaissance et une maîtrise en constante évolution.", "Les dernières frontières ?"], ch: "t1-intro" },
    axes: [
      { t: "Conquêtes, affirmations de puissance et rivalités.", j: ["Les enjeux géopolitiques d'une conquête : la course à l'espace des années 1950 à l'arrivée de nouveaux acteurs (Chine, Inde, entreprises privées…).", "Affirmer sa puissance à partir des mers et des océans : la dissuasion nucléaire et les forces de projection maritimes."], ch: "t1-a1" },
      { t: "Enjeux diplomatiques et coopérations.", j: ["Coopérer pour développer la recherche : la station spatiale internationale.", "Rivalités et coopérations dans le partage, l'exploitation et la préservation des ressources des mers et des océans : de la création des zones économiques exclusives (Convention de Montego Bay) à la gestion commune de la biodiversité (conférence intergouvernementale sur la biodiversité marine, BBNJ : Biological diversity beyond national juridiction)."], ch: "t1-a2" }
    ],
    otc: { t: "La Chine : à la conquête de l'espace, des mers et des océans.", j: ["Une volonté politique d'affirmation (discours, investissements, appropriations…).", "Des enjeux économiques et géopolitiques considérables pour la Chine et le reste du monde."], ch: "t1-otc" }
  },
  { id: "t2", n: 2, titre: "Faire la guerre, faire la paix : formes de conflits et modes de résolution", h: "26-28 h", statut: "redige",
    obj: "Comprendre les logiques des affrontements armés ; étudier les modalités de construction de la paix. Le premier axe part de la définition classique de la guerre par Clausewitz pour aborder, par le terrorisme, des conflits qui sortent du schéma des guerres entre États ; le second montre, avec les traités de Westphalie et l'ONU, la complexité de la construction de la paix.",
    pb: "La guerre reste-t-elle un instrument de la politique, et comment construire une paix durable quand les conflits changent de forme ?",
    ecrit: "Évaluable à l'écrit chaque année, donc en 2027 : c'est le thème prioritaire.",
    ecrit27: true,
    intro: { t: "Formes de conflits et tentatives de paix dans le monde actuel.", j: ["Panorama des conflits armés actuels.", "Essai d'une typologie : nature des conflits, acteurs et modes de résolution."], ch: "t2-intro" },
    axes: [
      { t: "La dimension politique de la guerre : des conflits interétatiques aux enjeux transnationaux.", j: ["La guerre, « continuation de la politique par d'autres moyens » (Clausewitz) : de la guerre de 7 ans aux guerres napoléoniennes.", "Le modèle de Clausewitz à l'épreuve des « guerres irrégulières » : d'Al Qaïda à Daech."], ch: "t2-a1" },
      { t: "Le défi de la construction de la paix.", j: ["Faire la paix par les traités : les traités de Westphalie (1648).", "Faire la paix par la sécurité collective : les actions de l'ONU sous les mandats de Kofi Annan (1997-2006)."], ch: "t2-a2" }
    ],
    otc: { t: "Le Moyen-Orient : conflits régionaux et tentatives de paix impliquant des acteurs internationaux (étatiques et non étatiques).", j: ["Du conflit israélo-arabe au conflit israélo-palestinien : les tentatives de résolution, de la création de l'État d'Israël à nos jours.", "Les deux guerres du Golfe (1991 et 2003) et leurs prolongements : d'une guerre interétatique à un conflit asymétrique."], ch: "t2-otc" }
  },
  { id: "t3", n: 3, titre: "Histoire et mémoires", h: "26-28 h", statut: "bientot",
    obj: "Montrer comment les conflits et leur histoire s'inscrivent dans les mémoires des populations ; étudier le rôle de la connaissance historique et de la justice dans la reconstruction des sociétés et des États après des conflits majeurs.",
    ecrit: "Pas à l'écrit en 2027 (années impaires) : évaluable à l'écrit en 2028.", ecrit27: false,
    intro: { t: "Histoire et mémoire, histoire et justice.", j: ["La différence entre histoire et mémoire.", "Les notions de crime contre l'humanité et de génocide, et le contexte de leur élaboration."] },
    axes: [
      { t: "Histoire et mémoires des conflits.", j: ["Un débat historique et ses implications politiques : les causes de la Première Guerre mondiale.", "Mémoires et histoire d'un conflit : la guerre d'Algérie."] },
      { t: "Histoire, mémoire et justice.", j: ["La justice à l'échelle locale : les tribunaux gacaca face au génocide des Tutsis.", "La construction d'une justice pénale internationale face aux crimes de masse : le tribunal pénal international pour l'ex-Yougoslavie (TPIY)."] }
    ],
    otc: { t: "L'histoire et les mémoires du génocide des Juifs et des Tsiganes.", j: ["Lieux de mémoire du génocide des Juifs et des Tsiganes.", "Juger les crimes nazis après Nuremberg.", "Le génocide dans la littérature et le cinéma."] },
    notions: ["histoire", "mémoire(s)", "devoir de mémoire", "lois mémorielles", "crime contre l'humanité", "génocide", "crime de guerre", "justice transitionnelle", "justice pénale internationale"]
  },
  { id: "t4", n: 4, titre: "Identifier, protéger et valoriser le patrimoine : enjeux géopolitiques", h: "26-28 h", statut: "bientot",
    obj: "Connaître ce que recouvre aujourd'hui la notion de patrimoine, matériel et immatériel, dans ses dimensions historiques et géographiques, et comprendre les enjeux géopolitiques qui lui sont associés.",
    ecrit: "Évaluable à l'écrit en 2027 (années impaires).", ecrit27: true,
    intro: { t: "Introduction", j: ["La construction et l'élargissement de la notion de patrimoine : de la transmission entre individus à l'héritage au profit de l'humanité.", "Le « patrimoine mondial » de l'Unesco : une construction des États et de la communauté internationale, de plus en plus diversifiée mais spatialement concentrée."] },
    axes: [
      { t: "Usages sociaux et politiques du patrimoine", j: ["Réaménager la mémoire. Les usages de Versailles de l'empire à nos jours.", "Conflits de patrimoine. Les frises du Parthénon depuis le XIXe siècle."] },
      { t: "Patrimoine, la préservation entre tensions et concurrences", j: ["Urbanisation, développement économique et préservation du patrimoine. Paris entre protection et nouvel urbanisme…", "La destruction, la protection et la restauration du patrimoine, enjeu géopolitique. La question patrimoniale au Mali.", "Le tourisme culturel, entre valorisation et protection. Venise, entre valorisation touristique et protection du patrimoine."] }
    ],
    otc: { t: "La France et le patrimoine, des actions majeures de valorisation et de protection.", j: ["La gestion du patrimoine français : évolutions d'une politique publique.", "La patrimonialisation, entre héritage culturel et reconversion. Le bassin minier du Nord-Pas-de-Calais.", "Le patrimoine, facteur de rayonnement culturel de la France dans le monde et objet d'action diplomatique (un exemple du patrimoine immatériel : le repas gastronomique des Français)."] },
    notions: ["patrimoine matériel / immatériel", "patrimonialisation", "patrimoine mondial (Unesco, 1972)", "soft power", "mise en tourisme", "restitution"]
  },
  { id: "t5", n: 5, titre: "L'environnement, entre exploitation et protection : un enjeu planétaire", h: "26-28 h", statut: "bientot",
    obj: "Analyser l'évolution des rapports entre les sociétés et leurs milieux, et notamment les changements environnementaux non désirés qu'ils induisent ; en comprendre les enjeux géopolitiques.",
    ecrit: "Évaluable à l'écrit chaque année, donc en 2027.", ecrit27: true,
    intro: { t: "Qu'est-ce que l'environnement ?", j: ["Définitions, représentations, évolutions de la notion d'environnement : une construction historique, sociale et politique.", "Un regard sur l'histoire de l'environnement."] },
    axes: [
      { t: "Exploiter, préserver et protéger.", j: ["Exploiter et protéger une ressource « naturelle » : la forêt française depuis Colbert.", "Le rôle des individus et des sociétés dans l'évolution des milieux : « révolution néolithique » et « révolution industrielle », deux ruptures ?"] },
      { t: "Le changement climatique : approches historique et géopolitique.", j: ["Les fluctuations climatiques et leurs effets : l'évolution du climat en Europe du Moyen Âge au XIXe siècle.", "Le climat, enjeu des relations internationales : les accords internationaux (Sommets de la Terre, COP…)"] }
    ],
    otc: { t: "Les États-Unis et la question environnementale : tensions et contrastes.", j: ["L'environnement aux États-Unis : entre protection de la nature, exploitation des ressources et transformation des milieux depuis le XIXe siècle ; les rôles respectifs de l'État fédéral et des États fédérés.", "Les États-Unis et l'environnement à l'échelle internationale (État, firmes transnationales, ONG…)."] },
    notions: ["environnement", "milieu", "ressource", "anthropocène", "développement durable", "changement climatique", "transition", "gouvernance mondiale"]
  },
  { id: "t6", n: 6, titre: "L'enjeu de la connaissance", h: "26-28 h", statut: "bientot",
    obj: "Mettre en avant les conditions nationales et internationales de la construction de la connaissance, en particulier scientifique, et expliquer comment les États favorisent ou contrôlent, entre coopérations et conflits, sa production ou sa diffusion.",
    ecrit: "Évaluable à l'écrit en 2027 (années impaires).", ecrit27: true,
    intro: { t: "Introduction", j: ["La notion de « société de la connaissance » (Peter Drucker, 1969), portée et débats.", "La notion de communauté savante, communauté scientifique en histoire des sciences.", "Les acteurs et les modalités de la circulation de la connaissance."] },
    axes: [
      { t: "Produire et diffuser des connaissances", j: ["Donner accès à la connaissance : grandes étapes de l'alphabétisation des femmes du XVIe siècle à nos jours dans le monde.", "Produire de la connaissance scientifique : recherche et échanges des hommes et des femmes de science sur la question de la radioactivité de 1896 aux années 1950."] },
      { t: "La connaissance, enjeu politique et géopolitique", j: ["Le renseignement au service des États : les services secrets soviétiques et américains durant la guerre froide.", "Circulation et formation des étudiants, transferts de technologie et puissance économique : l'exemple de l'Inde."] }
    ],
    otc: { t: "Le cyberespace : conflictualité et coopération entre les acteurs.", j: ["Le cyberespace, entre réseaux et territoires (infrastructures, acteurs, liberté ou contrôle des données…)", "Cyberdéfense, entre coopération européenne et souveraineté nationale : le cas français."] },
    notions: ["société de la connaissance", "communauté savante", "alphabétisation", "renseignement", "fuite et circulation des cerveaux", "cyberespace", "souveraineté numérique"]
  }
];

/* ===== L'épreuve (note de service du 11-9-2026, NOR MENE2622655N, BO spécial n° 4 du 17 septembre 2026) ===== */
var EPREUVE = {
  format: [
    ["Durée", "4 heures."],
    ["Coefficient", "16 (épreuve terminale de spécialité). En 2027, l'écrit d'HGGSP a lieu à la mi-juin (calendrier officiel : BO spécial n° 2 du 25 août 2026)."],
    ["Structure", "Deux exercices obligatoires : une <b>dissertation</b> (au choix entre deux sujets, chacun sur un thème différent) et une <b>étude critique d'un ou deux documents</b>, sur un troisième thème, différent des deux sujets de dissertation."],
    ["Notation", "Note sur 20, appréciée avec deux échelles descriptives (une par exercice). Si tu ne traites qu'un exercice, ta copie ne peut pas dépasser 10/20. La maîtrise de la langue compte : une copie défaillante sur ce point ne peut pas avoir la moyenne."],
    ["Croquis", "Un croquis ou un schéma qui appuie la dissertation est valorisé (un fond de carte peut être fourni) ; il n'est jamais obligatoire et son absence ne pénalise pas."],
    ["Programme", "Rotation annuelle des thèmes. Session paire (2028…) : thèmes 1, 2, 3 et 5. Session impaire (2027…) : thèmes 2, 4, 5 et 6. Les notions de Première peuvent être mobilisées."],
    ["Oral de rattrapage", "20 min de préparation, 20 min d'épreuve : tu tires un sujet de deux questions problématisées, portant sur deux parties différentes du programme, et tu en choisis une ; tu réponds pendant 10 min, puis 10 min d'échange. Même programme que l'écrit."]
  ],
  dissert: [
    ["Analyser le sujet (15 min)", "Souligne chaque mot. Définis les notions (« puissance », « paix », « espace »…). Repère le cadre : dates, espaces, acteurs. Note le type de sujet : sujet-question (« … ? »), sujet à deux termes (« A et B ») ou sujet-affirmation."],
    ["Problématiser", "La problématique est une vraie question qui fait débat, pas la reformulation du sujet. Cherche une tension : coopération ou rivalité ? efficacité ou limites ? continuité ou rupture ?"],
    ["Mobiliser des exemples", "Au brouillon, liste tes exemples datés et chiffrés, puis classe-les. Le correcteur valorise la précision (une date, un nom, un chiffre) et l'articulation entre notions et exemples."],
    ["Construire un plan", "Deux ou trois parties, chacune avec deux ou trois sous-parties. Plans utiles : thématique (dimensions), dialectique (oui / mais / dépassement), chronologique pour une évolution. Chaque partie répond à une étape de la problématique."],
    ["Rédiger l'introduction", "Accroche datée → définition des termes → cadre → problématique → annonce du plan. Environ 15 lignes."],
    ["Rédiger le développement", "Un paragraphe = une idée : phrase-idée, explication, exemple précis, phrase de liaison. Saute une ligne entre les parties."],
    ["Conclure", "Réponds clairement à la problématique, puis ouvre sur une question voisine (sans poser une question vide)."],
    ["Gérer le temps", "Environ 2 h pour la dissertation, 1 h 45 pour l'étude critique, 15 min de relecture (accords, noms propres, dates)."]
  ],
  etude: [
    ["Lire le titre et la consigne", "Le titre donne le sujet ; la consigne oriente ton plan. Souvent, elle annonce deux ou trois axes : suis-les."],
    ["Présenter le document", "Nature (discours, traité, carte, article…), auteur et sa fonction, date et contexte, destinataire, intention."],
    ["Problématiser", "Une question qui relie le document à l'enjeu du thème."],
    ["Analyser en paragraphes", "Pour chaque idée : cite brièvement le document (entre guillemets, avec la ligne), explique, puis apporte une connaissance extérieure qui éclaire ou contredit le passage."],
    ["Porter un regard critique", "Qui parle, pour qui, pour quoi faire ? Ce que le document montre, ce qu'il tait, ce qui a changé depuis. Il ne s'agit pas de « critiquer » l'auteur mais de mesurer la portée et les limites du document."],
    ["Conclure", "Réponds à la problématique et dis ce que le document apporte à la compréhension du sujet."]
  ],
  grandOral: "Grand oral (nouvelle note de service applicable dès la session 2027) : coefficient 8, 20 minutes de préparation puis 20 minutes d'épreuve. Tu présentes au jury deux questions adossées à tes deux spécialités ; il en choisit une. Premier temps (10 min, debout) : tu expliques pourquoi tu as choisi la question, puis tu la développes et tu y réponds. Second temps (10 min) : échange avec le jury, qui peut t'interroger sur tout le programme du cycle terminal de tes spécialités en lien avec ta question. Chaque thème, axe, objet de travail conclusif et jalon du programme peut servir de support, y compris le thème 1, absent de l'écrit en 2027.",
  idees: ["Le droit international peut-il protéger la haute mer ? (traité BBNJ)", "L'espace va-t-il devenir un champ de bataille ?", "SpaceX : une entreprise peut-elle devenir une puissance ?", "La guerre est-elle encore la continuation de la politique par d'autres moyens ?", "L'ONU peut-elle encore faire la paix ?", "Pourquoi la paix israélo-palestinienne a-t-elle échoué depuis Oslo ?"]
};

/* ===== Ressources vérifiées (10 décembre 2026) : t titre, u adresse, d description, k nature, r référence,
   s source dont le site s'est servi (étiquette « Source du site ») ===== */
var RESSOURCES = [
  { t: "Programme et épreuve", l: [
    {"t": "Programme de terminale HGGSP (annexe de l'arrêté du 19 juillet 2019)", "u": "https://eduscol.education.fr/document/23650/download", "d": "Les six thèmes, leurs axes, objets de travail conclusifs et jalons, dans la formulation exacte du programme.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Bulletin officiel spécial n° 8, 25 juillet 2019", "s": true},
    {"t": "Bulletin officiel spécial n° 4 du 17 septembre 2026", "u": "https://www.education.gouv.fr/sites/default/files/document/20260917boenjsspe4pdf-520753.pdf", "d": "Notes de service de l'épreuve d'HGGSP à partir de la session 2027 (format, notation, rotation des thèmes) et du Grand oral.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Bulletin officiel spécial n° 4, 17 septembre 2026", "s": true},
    {"t": "Calendrier des épreuves écrites du baccalauréat général, session 2027", "u": "https://www.education.gouv.fr/sites/default/files/document/annexe-iii-session-2027-calendrier-des-epreuves-ecrites-du-baccalaureat-general-519826.pdf", "d": "Annexe III de la note sur le calendrier 2027 : dates des écrits de spécialité, dont celui d'HGGSP.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Bulletin officiel spécial n° 2, 25 août 2026", "s": true}
  ] },
  { t: "Ressources d'accompagnement (Eduscol)", l: [
    {"t": "Histoire et mémoires : ressource d'accompagnement du thème 3", "u": "https://eduscol.education.fr/document/38909/download", "d": "Document de 47 pages : sens du thème, notions, points de connaissance et pistes pour chaque axe et l'objet conclusif.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Eduscol"},
    {"t": "Bibliographie et ressources du thème 1", "u": "https://eduscol.education.fr/document/44395/download", "d": "Treize pages de l'enseignement de défense : espace, océans, ambitions russes, rivalités en Afrique, OTAN.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Eduscol"},
    {"t": "Bibliographie et ressources du thème 2", "u": "https://eduscol.education.fr/document/44389/download", "d": "Quatorze pages : Clausewitz, guerre de Sept Ans, campagnes napoléoniennes, guerres irrégulières, Westphalie, ONU.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Eduscol"},
    {"t": "Bibliographie et ressources du thème 3", "u": "https://eduscol.education.fr/document/44383/download", "d": "Trois pages : mémoires de la Première Guerre mondiale à la guerre d'Algérie, mémoire de la Shoah, lieux de mémoire.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Eduscol"},
    {"t": "Bibliographie et ressources du thème 4", "u": "https://eduscol.education.fr/document/44377/download", "d": "Trois pages : les Invalides, un drapeau rendu au Sénégal, des militaires au service du patrimoine.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Eduscol"},
    {"t": "Bibliographie et ressources du thème 5", "u": "https://eduscol.education.fr/document/44371/download", "d": "Trois pages : exploiter et protéger les milieux, le changement climatique sous l'angle historique et géopolitique.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Eduscol"},
    {"t": "Bibliographie et ressources du thème 6", "u": "https://eduscol.education.fr/document/44365/download", "d": "Six pages : renseignement soviétique et américain, Chine et technologie, stratégies cyber, cyberdéfense des armées.", "k": "pdf", "r": "Ministère de l'Éducation nationale, Eduscol"}
  ] },
  { t: "Sujets et annales", l: [
    {"t": "Sujet de métropole 2026, jour 1", "u": "https://www.education.gouv.fr/sites/default/files/document/baccalaureat-general-2026-histoire-geographie-geopolitique-et-sciences-politiques-517592.pdf", "d": "Sujet officiel : dissertations sur les acteurs des mémoires et les formes de la guerre, étude critique sur les États-Unis et l'environnement.", "k": "annales", "r": "Ministère de l'Éducation nationale, baccalauréat général, juin 2026", "s": true},
    {"t": "Sujet de métropole 2026, jour 2", "u": "https://www.education.gouv.fr/sites/default/files/document/baccalaureat-general-2026-histoire-geographie-geopolitique-et-sciences-politiques-517778.pdf", "d": "Sujet officiel du 17 juin 2026 : dissertations sur l'État et l'environnement, la résolution des conflits ; étude critique sur l'espace et les océans.", "k": "annales", "r": "Ministère de l'Éducation nationale, baccalauréat général, 17 juin 2026", "s": true},
    {"t": "Annales des épreuves du baccalauréat des voies générale et technologique", "u": "https://eduscol.education.gouv.fr/5199/annales-des-epreuves-du-baccalaureat-des-voies-generale-et-technologique", "d": "Page Eduscol qui rassemble les sujets officiels des épreuves écrites de spécialité depuis la session 2021.", "k": "annales", "r": "Ministère de l'Éducation nationale, Eduscol"},
    {"t": "Sujets du bac HGGSP Terminale 2025", "u": "https://ent2d.ac-bordeaux.fr/disciplines/histoire-geographie/2025/06/18/sujets-du-bac-hggsp-terminale-2025/", "d": "Site disciplinaire d'histoire-géographie de l'académie de Bordeaux : les deux sujets de métropole de juin 2025 en PDF.", "k": "annales", "r": "Académie de Bordeaux, juin 2025"},
    {"t": "Baccalauréat : annales des sujets de spécialité HGGSP", "u": "https://ent2d.ac-bordeaux.fr/disciplines/histoire-geographie/2025/03/15/baccalaureat-annales-des-sujets-de-specialite-hggsp", "d": "Académie de Bordeaux : les sujets des sessions précédentes classés selon les thèmes du programme.", "k": "annales", "r": "Académie de Bordeaux, mars 2025"}
  ] },
  { t: "Associations de professeurs", l: [
    {"t": "Les Clionautes", "u": "https://www.clionautes.org/", "d": "Association de professeurs d'histoire-géographie : comptes rendus de livres, dossiers et actualité des programmes et des examens.", "k": "site"},
    {"t": "APHG (Association des professeurs d'histoire et de géographie)", "u": "https://www.aphg.fr/", "d": "Association fondée en 1910 : actualité de l'enseignement, des programmes et des épreuves, revue Historiens et Géographes.", "k": "site"}
  ] },
  { t: "Vidéos", l: [
    {"t": "Le Dessous des cartes (Arte)", "u": "https://www.arte.tv/fr/videos/RC-014036/le-dessous-des-cartes/", "d": "Magazine de géopolitique d'Arte : épisodes d'une douzaine de minutes construits sur des cartes animées.", "k": "chaine"},
    {"t": "La course à l'espace des années 1950 à aujourd'hui", "u": "https://www.youtube.com/watch?v=XmO7SkV0wI8", "d": "Lumni, série Géopoliticus (3 min) : de Spoutnik au New Space, le premier jalon de l'axe 1 du thème 1.", "k": "video"},
    {"t": "Chine : la mer, la puissance et le (non) droit", "u": "https://www.youtube.com/watch?v=KMkQkOKPCJ0", "d": "Le Dessous des cartes, Arte (12 min) : la stratégie maritime chinoise, objet de travail conclusif du thème 1.", "k": "video"},
    {"t": "Le modèle de Clausewitz et la théorie de la guerre", "u": "https://www.youtube.com/watch?v=NtF7NufSalM", "d": "Lumni, série Géopoliticus (4 min) : la guerre comme continuation de la politique, thème 2, axe 1.", "k": "video"},
    {"t": "ONU : un système à revoir ?", "u": "https://www.youtube.com/watch?v=TEjAtdHGGNM", "d": "Le Dessous des cartes, Arte (12 min) : le système des Nations unies et ses limites, thème 2, axe 2.", "k": "video"},
    {"t": "Spécial Israël-Palestine : combien de guerres ?", "u": "https://www.youtube.com/watch?v=Dife2nFTUes", "d": "Le Dessous des cartes, Arte (12 min) : les guerres successives du conflit israélo-palestinien, objet conclusif du thème 2.", "k": "video"},
    {"t": "L'autorité sans État : les Palestiniens depuis l'entre-deux-guerres", "u": "https://www.youtube.com/watch?v=ncTe5Xt58RA", "d": "Collège de France (41 min) : conférence d'Henry Laurens, titulaire de la chaire d'histoire contemporaine du monde arabe.", "k": "video"},
    {"t": "Guerre d'Algérie, vers l'apaisement des mémoires", "u": "https://www.youtube.com/watch?v=MddkHQycSjk", "d": "Lumni, série Décod'Actu (3 min) : les mémoires de la guerre d'Algérie, thème 3, axe 1.", "k": "video"},
    {"t": "Le génocide des Tutsis du Rwanda", "u": "https://www.youtube.com/watch?v=8FZca35-weA", "d": "Nota Bene avec l'EHESS (20 min) : le génocide de 1994, contexte du jalon sur les tribunaux gacaca du thème 3.", "k": "video"},
    {"t": "Restitution des œuvres à l'Afrique : où en est-on ?", "u": "https://www.youtube.com/watch?v=9FnHy0YuqGs", "d": "Lumni, série Géopoliticus (4 min) : le patrimoine comme objet diplomatique, thème 4.", "k": "video"},
    {"t": "Climat : où en serons-nous en 2055 ?", "u": "https://www.youtube.com/watch?v=vcyIfoOcotI", "d": "Le Dessous des cartes, Arte, une leçon de géopolitique (16 min) : le climat, enjeu des relations internationales, thème 5.", "k": "video"},
    {"t": "Les services secrets pendant la guerre froide", "u": "https://www.youtube.com/watch?v=FQbe5adnC3M", "d": "Lumni, série Géopoliticus (4 min) : renseignement soviétique et américain, thème 6, axe 2.", "k": "video"},
    {"t": "Cyberdéfense, nouvelle arme géopolitique", "u": "https://www.youtube.com/watch?v=zulYEkSPDAg", "d": "Lumni, série Géopoliticus (4 min) : la cyberdéfense, objet de travail conclusif du thème 6.", "k": "video"},
    {"t": "Géopolitique des câbles sous-marins", "u": "https://www.youtube.com/watch?v=Yx5GvSX_GUw", "d": "Lumni, série Géopoliticus (3 min 30) : le cyberespace entre réseaux et territoires, thème 6.", "k": "video"},
    {"t": "Soft power : la guerre des universités", "u": "https://www.youtube.com/watch?v=EOg5GvMELts", "d": "Le Dessous des cartes, Arte (12 min) : universités, étudiants internationaux et puissance, jalon du thème 6 sur l'Inde.", "k": "video"}
  ] },
  { t: "Rapports et études de référence", l: [
    {"t": "The State of World Fisheries and Aquaculture 2024", "u": "https://openknowledge.fao.org/handle/20.500.14283/cd0683en", "d": "Rapport biennal de la FAO : production, commerce et état des stocks de poissons, dont la part des stocks surexploités.", "k": "donnees", "r": "FAO, Rome, 2024", "s": true},
    {"t": "Review of Maritime Transport 2024", "u": "https://unctad.org/publication/review-maritime-transport-2024", "d": "Rapport annuel de la CNUCED sur le commerce maritime mondial, les flottes, les ports et les routes.", "k": "donnees", "r": "CNUCED (UNCTAD), Nations unies, 2024", "s": true},
    {"t": "Seabed 2030", "u": "https://seabed2030.org/", "d": "Projet international de cartographie complète des fonds océaniques d'ici 2030, avec la part déjà cartographiée chaque année.", "k": "donnees", "r": "Nippon Foundation et GEBCO (Carte générale bathymétrique des océans)", "s": true},
    {"t": "The Space Report 2025 Q2", "u": "https://www.spacefoundation.org/2025/07/22/the-space-report-2025-q2/", "d": "Communiqué de la Space Foundation : l'économie spatiale mondiale évaluée à 613 milliards de dollars en 2024.", "k": "donnees", "r": "Space Foundation, 22 juillet 2025", "s": true},
    {"t": "Jonathan's Space Pages : statistiques", "u": "https://planet4589.org/space/stats/", "d": "Décompte des satellites lancés et en orbite tenu par l'astronome Jonathan McDowell, dont la constellation Starlink.", "k": "donnees", "r": "Jonathan McDowell, Center for Astrophysics, Harvard et Smithsonian", "s": true},
    {"t": "Military and Security Developments Involving the People's Republic of China 2024", "u": "https://media.defense.gov/2024/Dec/18/2003615520/-1/-1/0/MILITARY-AND-SECURITY-DEVELOPMENTS-INVOLVING-THE-PEOPLES-REPUBLIC-OF-CHINA-2024.PDF", "d": "Rapport annuel au Congrès : la marine chinoise compte plus de 370 navires et sous-marins, première du monde en nombre.", "k": "pdf", "r": "Département de la Défense des États-Unis, 18 décembre 2024", "s": true},
    {"t": "ESA Space Environment Report 2025", "u": "https://www.esa.int/Space_Safety/Space_Debris/ESA_Space_Environment_Report_2025", "d": "Rapport annuel de l'Agence spatiale européenne sur les débris en orbite, les collisions et l'encombrement de l'orbite basse.", "k": "donnees", "r": "Agence spatiale européenne, 2025"},
    {"t": "Les grands fonds marins : ces inconnus menacés", "u": "https://lejournal.cnrs.fr/articles/les-grands-fonds-marins-ces-inconnus-menaces", "d": "CNRS Le Journal : ce que la recherche sait des abysses, de leur biodiversité et des risques de l'exploitation minière.", "k": "article", "r": "CNRS Le Journal, 2023"}
  ] },
  { t: "Sources savantes et encyclopédies", l: [
    {"t": "Diploweb", "u": "https://www.diploweb.com/", "d": "Revue de géopolitique en accès libre fondée par Pierre Verluise : articles de chercheurs, cartes commentées, entretiens.", "k": "site"},
    {"t": "IRSEM, Institut de recherche stratégique de l'École militaire", "u": "https://www.irsem.fr/", "d": "Organisme de recherche du ministère des Armées : études, notes et rapports sur la défense, l'espace et les mers.", "k": "site"},
    {"t": "Les clés du Moyen-Orient", "u": "https://www.lesclesdumoyenorient.com/", "d": "Encyclopédie en ligne sur le Moyen-Orient : chronologies, portraits et analyses signées, utiles pour l'objet conclusif du thème 2.", "k": "site"},
    {"t": "EHNE, Encyclopédie d'histoire numérique de l'Europe", "u": "https://ehne.fr/fr", "d": "Notices d'historiens en accès libre : guerres, traces et mémoires, paix, patrimoine, environnement en Europe.", "k": "site", "r": "Sorbonne Université, LabEx EHNE"},
    {"t": "Encyclopédie multimédia de la Shoah", "u": "https://encyclopedia.ushmm.org/fr", "d": "Musée commémoratif américain de l'Holocauste, en français : articles, cartes, photos et témoignages, objet conclusif du thème 3.", "k": "site", "r": "United States Holocaust Memorial Museum, Washington"},
    {"t": "Mémorial de la Shoah", "u": "https://www.memorialdelashoah.org/", "d": "Musée et centre de documentation à Paris : expositions, archives et ressources sur le génocide des Juifs et des Tsiganes.", "k": "site"},
    {"t": "Justice compromise : l'héritage des tribunaux communautaires gacaca du Rwanda", "u": "https://www.hrw.org/fr/report/2011/05/31/justice-compromise/lheritage-des-tribunaux-communautaires-gacaca-du-rwanda", "d": "Rapport sur le fonctionnement et le bilan des tribunaux gacaca, jalon du thème 3.", "k": "article", "r": "Human Rights Watch, 31 mai 2011", "s": true},
    {"t": "Décision n° 2012-647 DC du 28 février 2012", "u": "https://www.conseil-constitutionnel.fr/decision/2012/2012647DC.htm", "d": "Le Conseil constitutionnel censure la loi réprimant la contestation des génocides reconnus par la loi (thème 3).", "k": "site", "r": "Conseil constitutionnel, 28 février 2012", "s": true}
  ] },
  { t: "Institutions et textes de référence", l: [
    {"t": "Convention des Nations unies sur le droit de la mer", "u": "https://www.un.org/depts/los/convention_agreements/texts/unclos/unclos_f.pdf", "d": "Texte de la convention signée à Montego Bay : mer territoriale, zone économique exclusive, plateau continental, haute mer, la Zone.", "k": "pdf", "r": "Nations unies, Montego Bay, 10 décembre 1982", "s": true},
    {"t": "Accord sur la biodiversité marine des zones ne relevant pas de la juridiction nationale (BBNJ)", "u": "https://www.un.org/bbnj/fr", "d": "Page des Nations unies sur le traité sur la haute mer adopté en 2023 : texte, signatures, ratifications, conférence des parties.", "k": "site", "r": "Nations unies, adopté le 19 juin 2023", "s": true},
    {"t": "Traité sur l'espace extra-atmosphérique (1967)", "u": "https://www.unoosa.org/oosa/fr/ourwork/spacelaw/treaties/outerspacetreaty.html", "d": "Bureau des affaires spatiales de l'ONU : le traité qui interdit l'appropriation nationale de l'espace et de la Lune.", "k": "site", "r": "Nations unies, 27 janvier 1967", "s": true},
    {"t": "Sentence arbitrale sur la mer de Chine méridionale (Philippines c. Chine)", "u": "https://docs.pca-cpa.org/2016/07/PH-CN-20160712-Award.pdf", "d": "Texte de la sentence qui juge sans base légale les « droits historiques » revendiqués par la Chine, en anglais.", "k": "pdf", "r": "Cour permanente d'arbitrage, affaire n° 2013-19, 12 juillet 2016", "s": true},
    {"t": "Address at Rice University on the Nation's Space Effort", "u": "https://er.jsc.nasa.gov/seh/ricetalk.htm", "d": "Texte du discours « We choose to go to the Moon », prononcé à Houston, en anglais, sur un site de la NASA.", "k": "site", "r": "John F. Kennedy, Rice University, 12 septembre 1962", "s": true},
    {"t": "The Artemis Accords", "u": "https://www.nasa.gov/artemis-accords/", "d": "Page de la NASA sur les principes de l'exploration lunaire signés depuis 2020, avec la liste des pays signataires.", "k": "site", "r": "NASA, accords signés à partir du 13 octobre 2020", "s": true},
    {"t": "Unleashing America's Offshore Critical Minerals and Resources", "u": "https://www.whitehouse.gov/presidential-actions/2025/04/unleashing-americas-offshore-critical-minerals-and-resources/", "d": "Décret présidentiel qui ordonne d'accélérer les permis d'exploitation minière des grands fonds, en anglais.", "k": "site", "r": "Maison-Blanche, décret présidentiel du 24 avril 2025", "s": true},
    {"t": "Autorité internationale des fonds marins : contrats d'exploration", "u": "https://www.isa.org.jm/exploration-contracts/", "d": "Les contrats d'exploration accordés par l'AIFM pour les nodules, les sulfures et les encroûtements, par État et par zone.", "k": "site", "r": "Autorité internationale des fonds marins, Kingston", "s": true},
    {"t": "Station spatiale internationale (ESA)", "u": "https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/International_Space_Station", "d": "Agence spatiale européenne : modules, partenaires et missions de l'ISS, base d'un schéma du site (thème 1, axe 2).", "k": "site", "r": "Agence spatiale européenne", "s": true},
    {"t": "SHOM, Service hydrographique et océanographique de la Marine", "u": "https://www.shom.fr/", "d": "Établissement public : cartographie marine, délimitation des espaces maritimes français et données océanographiques.", "k": "site"},
    {"t": "Charte des Nations unies (version intégrale)", "u": "https://www.un.org/fr/about-us/un-charter/full-text", "d": "Texte de la Charte de 1945 : buts de l'ONU, Conseil de sécurité, chapitre VII sur l'usage de la force.", "k": "site", "r": "Nations unies, San Francisco, 26 juin 1945"},
    {"t": "Affaire Al Mahdi (Cour pénale internationale)", "u": "https://www.icc-cpi.int/fr/mali/al-mahdi", "d": "Fiche de l'affaire jugée en 2016 pour la destruction des mausolées de Tombouctou (thème 4).", "k": "site", "r": "Cour pénale internationale, jugement du 27 septembre 2016", "s": true},
    {"t": "Patrimoine mondial (Unesco)", "u": "https://www.unesco.org/fr/world-heritage", "d": "Page de l'Unesco sur la convention de 1972 et la Liste du patrimoine mondial, avec les dates d'inscription des biens.", "k": "site", "r": "Unesco, convention du 16 novembre 1972", "s": true},
    {"t": "Mission Bassin Minier", "u": "https://www.missionbassinminier.org/", "d": "Structure qui accompagne le Bassin minier du Nord-Pas-de-Calais, inscrit au patrimoine mondial en 2012 (thème 4).", "k": "site", "s": true},
    {"t": "CCNUCC, convention-cadre des Nations unies sur les changements climatiques", "u": "https://unfccc.int/", "d": "Textes des accords, calendrier et décisions des conférences des parties (COP), thème 5.", "k": "site", "r": "Nations unies, convention du 9 mai 1992", "s": true},
    {"t": "ANSSI (cyber.gouv.fr)", "u": "https://cyber.gouv.fr/", "d": "Agence nationale de la sécurité des systèmes d'information : menaces, publications, organisation de la cyberdéfense française (thème 6).", "k": "site", "s": true}
  ] },
  { t: "Cartes, images et données", l: [
    {"t": "Natural Earth", "u": "https://www.naturalearthdata.com/", "d": "Données cartographiques du domaine public aux échelles 1:10m, 1:50m et 1:110m, fond de toutes les cartes du site et des vidéos.", "k": "donnees", "r": "Natural Earth (domaine public), fond 1:50m des pays", "s": true},
    {"t": "Wikimedia Commons", "u": "https://commons.wikimedia.org/", "d": "Médiathèque libre d'où viennent les photographies des vidéos : Spoutnik, Apollo 11, le Trieste, l'ISS, Falcon 9, le Fujian.", "k": "images", "r": "Fondation Wikimedia, images du domaine public ou sous licence libre", "s": true},
    {"t": "CNES : dossiers Géoimage par programme scolaire", "u": "https://cnes.fr/geoimage/dossiers-programmes-scolaires", "d": "Images satellites commentées par des géographes, classées selon les programmes, dont un dossier océans et espace.", "k": "images", "r": "Centre national d'études spatiales"},
    {"t": "Submarine Cable Map (TeleGeography)", "u": "https://www.submarinecablemap.com/", "d": "Carte interactive des câbles sous-marins et de leurs points d'atterrissement, chiffres du site sur les câbles (thème 6).", "k": "outil", "r": "TeleGeography, mise à jour régulière", "s": true},
    {"t": "Inventaire forestier (IGN)", "u": "https://inventaire-forestier.ign.fr/", "d": "Les chiffres officiels de la forêt française (surface, essences, mortalité), base d'un graphique du site (thème 5).", "k": "donnees", "r": "Institut national de l'information géographique et forestière", "s": true},
    {"t": "Copernicus, service changement climatique", "u": "https://climate.copernicus.eu/", "d": "Températures mondiales et européennes et bilans climatiques annuels publiés par le programme européen Copernicus (thème 5).", "k": "donnees", "r": "Union européenne, Centre européen pour les prévisions météorologiques à moyen terme"},
    {"t": "Trends in Atmospheric Carbon Dioxide (courbe de Keeling)", "u": "https://gml.noaa.gov/ccgg/trends/", "d": "La concentration de CO₂ mesurée à Mauna Loa, mise à jour chaque mois, base d'un graphique du site (thème 5).", "k": "donnees", "r": "NOAA, Global Monitoring Laboratory", "s": true},
    {"t": "Literacy rates among adults (Our World in Data)", "u": "https://ourworldindata.org/grapher/literacy-rate", "d": "Taux d'alphabétisation des adultes par pays d'après l'Unesco, base de la carte du site sur l'alphabétisation (thème 6).", "k": "donnees", "r": "Our World in Data, université d'Oxford, d'après l'Unesco", "s": true},
    {"t": "IIE Open Doors", "u": "https://www.opendoorsdata.org/", "d": "Données annuelles sur les étudiants étrangers aux États-Unis, chiffres du site sur les étudiants indiens (thème 6).", "k": "donnees", "r": "Institute of International Education et Département d'État des États-Unis", "s": true},
    {"t": "SIPRI Military Expenditure Database", "u": "https://www.sipri.org/databases/milex", "d": "Dépenses militaires de chaque pays depuis 1949, mises à jour chaque année par l'institut de Stockholm.", "k": "donnees", "r": "Stockholm International Peace Research Institute"},
    {"t": "UCDP, Uppsala Conflict Data Program", "u": "https://ucdp.uu.se/", "d": "Base de données des conflits armés depuis 1946 : cartes, fiches par pays, nombre de morts (thème 2).", "k": "donnees", "r": "Université d'Uppsala, département de recherche sur la paix et les conflits"}
  ] }
];
var MANUELS = "Manuels de spécialité HGGSP de Terminale (programme 2020) : Hachette, Hatier, Nathan, Magnard, Belin, entre autres. Ils sont payants et réservés aux établissements.";

/* Sujets tombés en métropole (sujets officiels publiés par Eduscol, relevés par Géoconfluences) */
var SUJETS_TOMBES = [
  ["Juin 2026, jour 1", "Dissertation", "Les acteurs de la construction des mémoires", "t3"],
  ["Juin 2026, jour 1", "Dissertation", "Les évolutions des formes de la guerre du XVIIIe siècle à nos jours", "t2"],
  ["Juin 2026, jour 1", "Étude critique", "Les États-Unis et la question environnementale", "t5"],
  ["Juin 2026, jour 2", "Dissertation", "L'État, seul acteur de la protection de l'environnement ?", "t5"],
  ["Juin 2026, jour 2", "Dissertation", "Les acteurs et les modes de résolution des conflits depuis 1648", "t2"],
  ["Juin 2026, jour 2", "Étude critique", "Espace et océans, outils de la puissance des États", "t1"],
  ["Juin 2025, jour 1", "Dissertation", "Les usages du patrimoine en France", "t4"],
  ["Juin 2025, jour 1", "Dissertation", "La puissance des États dans les espaces maritimes et extra-atmosphériques", "t1"],
  ["Juin 2025, jour 1", "Étude critique", "Juger les génocides", "t3"],
  ["Juin 2025, jour 2", "Dissertation", "Le changement climatique, un enjeu géopolitique", "t5"],
  ["Juin 2025, jour 2", "Dissertation", "Construire la paix depuis le XVIIe siècle", "t2"],
  ["Juin 2025, jour 2", "Étude critique", "L'affirmation de la puissance chinoise", "t1"]
];
