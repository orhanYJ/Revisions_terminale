/* Mascottes autonomes pour l'appli à part « Par cœur » (par-coeur/).

   Chaque mascotte (skins/<skin>/mascotte.svg) est dessinée avec des classes que seule la feuille de son site
   colore (variables du site, mode clair). Pour la montrer hors de son site, ce script ouvre le site dans
   Chromium, ouvre « Par cœur », lit le style calculé de chaque élément de la mascotte de l'accueil et
   l'inscrit dans le SVG (attribut style). Les classes d'humeur b-* restent, pour que les humeurs marchent
   encore (la feuille de base de l'appli les montre ou les cache) ; les classes m-* propres au site partent.

   Écrit outils/par-coeur/appli/mascottes/<skin>.svg et couleurs.json (accent de chaque matière).
   À relancer quand une mascotte ou l'identité d'une matière change, puis python3 outils/par-coeur/appli.py.
   Usage : node outils/par-coeur/mascottes.js   (serveur local sur le port 8765 : outils/serie-philo/serveur.py) */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ICI = __dirname, SORTIE = path.join(ICI, 'appli', 'mascottes');
const BASE = process.env.PQ_BASE || 'http://localhost:8765/';
/* skin -> site où le lire */
const SKINS = { pc: 'pc', dnl: 'dnl', svt: 'svt', philo: 'philo', 'acl-ecrit': 'acl-ecrit', 'acl-oral': 'acl-oral', maths: 'maths', ses: 'ses', hggsp: 'hggsp', hlp: 'hlp', nsi: 'nsi' };
const REACT = ['/tmp/claude-0/fb/node_modules', path.join(ICI, '..', '..', 'node_modules'), '/opt/node-tools/node_modules']
  .map(d => [path.join(d, 'react/umd/react.production.min.js'), path.join(d, 'react-dom/umd/react-dom.production.min.js')])
  .find(([a, b]) => fs.existsSync(a) && fs.existsSync(b));

(async () => {
  fs.mkdirSync(SORTIE, { recursive: true });
  const b = await chromium.launch();
  const couleurs = {};
  for (const [skin, site] of Object.entries(SKINS)) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 820 }, serviceWorkers: 'block', reducedMotion: 'reduce', colorScheme: 'light' });
    await ctx.addInitScript(() => { try { localStorage.clear(); } catch (e) {} });
    await ctx.route('https://cdnjs.cloudflare.com/**', r => {   /* React de la DNL : copie locale si elle existe */
      const u = r.request().url();
      if (REACT && /react-dom/.test(u)) return r.fulfill({ contentType: 'application/javascript', body: fs.readFileSync(REACT[1]) });
      if (REACT && /\/react\//.test(u)) return r.fulfill({ contentType: 'application/javascript', body: fs.readFileSync(REACT[0]) });
      return r.continue();
    });
    await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());
    const p = await ctx.newPage();
    await p.goto(BASE + site + '/', { waitUntil: 'networkidle' });
    await p.waitForFunction(() => document.querySelector('.pq-ouvrir'), null, { timeout: 20000 });
    await p.evaluate(() => document.querySelector('.pq-ouvrir').click());
    await p.waitForFunction(() => { const h = document.querySelector('#par-coeur'); return h && h.shadowRoot.querySelector('.tete .bristol svg'); }, null, { timeout: 20000 });
    await p.waitForTimeout(300);
    const res = await p.evaluate(() => {
      const hote = document.querySelector('#par-coeur'), svg = hote.shadowRoot.querySelector('.tete .bristol svg');
      const PROPS = ['fill', 'fill-opacity', 'fill-rule', 'stroke', 'stroke-width', 'stroke-opacity', 'stroke-linecap', 'stroke-linejoin',
        'stroke-dasharray', 'stroke-dashoffset', 'stroke-miterlimit', 'opacity', 'font-family', 'font-size', 'font-weight', 'font-style',
        'letter-spacing', 'text-anchor', 'dominant-baseline', 'paint-order', 'filter', 'mix-blend-mode'];
      const DEFAUT = { 'fill-opacity': '1', 'stroke-opacity': '1', 'opacity': '1', 'stroke-dasharray': 'none', 'stroke-dashoffset': '0px',
        'stroke-miterlimit': '4', 'filter': 'none', 'mix-blend-mode': 'normal', 'paint-order': 'normal', 'letter-spacing': 'normal',
        'fill-rule': 'nonzero', 'dominant-baseline': 'auto', 'font-style': 'normal' };
      const HERITE = new Set(['fill', 'fill-opacity', 'fill-rule', 'stroke', 'stroke-width', 'stroke-opacity', 'stroke-linecap', 'stroke-linejoin',
        'stroke-dasharray', 'stroke-dashoffset', 'stroke-miterlimit', 'font-family', 'font-size', 'font-weight', 'font-style', 'letter-spacing', 'text-anchor', 'paint-order']);
      const INITIAL = { fill: 'rgb(0, 0, 0)', stroke: 'none', 'stroke-width': '1px', 'stroke-linecap': 'butt', 'stroke-linejoin': 'miter' };
      const copie = svg.cloneNode(true), src = [svg, ...svg.querySelectorAll('*')], dst = [copie, ...copie.querySelectorAll('*')];
      const texte = new Set(['text', 'tspan']);
      src.forEach((el, i) => {
        const d = dst[i], cs = getComputedStyle(el), st = [];
        const classes = [...el.classList], bcl = classes.filter(c => /^b-/.test(c));
        if (i > 0 && !['defs', 'linearGradient', 'radialGradient', 'stop', 'clipPath', 'mask', 'title'].includes(el.tagName)) {
          /* une valeur héritée du parent (déjà inscrite chez lui) n'est pas répétée ; sous la racine, on compare aux valeurs initiales */
          const pere = el.parentElement === svg ? null : getComputedStyle(el.parentElement);
          for (const k of PROPS) {
            if (/^font|^letter|^text-anchor|^dominant/.test(k) && !texte.has(el.tagName)) continue;
            const v = cs.getPropertyValue(k);
            if (!v || DEFAUT[k] === v) continue;
            if (HERITE.has(k) && (pere ? pere.getPropertyValue(k) === v : INITIAL[k] === v)) continue;
            st.push(k + ':' + v);
          }
          if (cs.transform && cs.transform !== 'none' && el.getAttribute('transform') === null) {
            st.push('transform:' + cs.transform, 'transform-origin:' + cs.transformOrigin, 'transform-box:' + cs.transformBox);
          }
          if (cs.display === 'none' && !bcl.length) st.push('display:none');
        }
        if (el.tagName === 'stop') ['stop-color', 'stop-opacity'].forEach(k => st.push(k + ':' + cs.getPropertyValue(k)));
        if (st.length) d.setAttribute('style', st.join(';'));
        if (classes.length) { if (bcl.length) d.setAttribute('class', bcl.join(' ')); else d.removeAttribute('class'); }
      });
      copie.removeAttribute('style'); copie.removeAttribute('class');
      const r = getComputedStyle(hote);
      return { svg: copie.outerHTML, acc: r.getPropertyValue('--acc').trim(), accF: r.getPropertyValue('--acc-fonce').trim(), trait: r.getPropertyValue('--trait').trim() };
    });
    /* mascotte d'origine pour comparer, et la copie autonome */
    fs.writeFileSync(path.join(SORTIE, skin + '.svg'), res.svg.replace(/ xmlns="[^"]*"/, '') + '\n');
    couleurs[skin] = { acc: res.acc, acc_fonce: res.accF, trait: res.trait };
    console.log(skin.padEnd(10), (res.svg.length / 1024).toFixed(1) + ' Ko', res.acc);
    await ctx.close();
  }
  fs.writeFileSync(path.join(SORTIE, 'couleurs.json'), JSON.stringify(couleurs, null, 1) + '\n');
  await b.close();
})();
