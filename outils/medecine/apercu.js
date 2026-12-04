/* Aperçu des leçons d'un chapitre : une capture pleine page par leçon, thèmes clair et sombre, 390 px.
   Usage : python3 outils/medecine/build.py && POULS_MDP='…' node outils/medecine/apercu.js <id> [dossier]
   (Pouls est verrouillé : le mot de passe est lu dans POULS_MDP, jamais écrit dans un fichier)
   (sert medecine/ lui-même sur un port libre ; Playwright préinstallé). */
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const RAC = path.join(__dirname, '..', '..', 'medecine');
const id = process.argv[2], out = process.argv[3] || path.join(require('os').tmpdir(), 'apercu-' + id);
if (!id) { console.error('usage : node apercu.js <id> [dossier]'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => {
  let f = path.join(RAC, decodeURIComponent(q.url.split('?')[0]));
  if (f.endsWith('/')) f += 'index.html';
  if (!f.startsWith(RAC) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(0, async () => {
  const port = srv.address().port, b = await chromium.launch(), errs = [];
  for (const theme of ['clinique', 'garde']) {
    const p = await b.newPage({ viewport: { width: 390, height: 800 }, reducedMotion: 'reduce' });
    p.on('pageerror', e => errs.push(e.message));
    await p.goto(`http://localhost:${port}/`);
    await p.evaluate(t => localStorage.setItem('pouls', JSON.stringify({ app: 'pouls', cartes: {}, theme: t })), theme);
    await p.reload();
    await p.waitForSelector('#verrou'); await p.fill('#vr-mdp', process.env.POULS_MDP || '');
    await p.click('#verrou button[type=submit]'); await p.waitForFunction(() => window.CHAP, null, { timeout: 20000 });
    const n = await p.evaluate(id => CHAP[id].lecons.length, id);
    for (let i = 0; i < n; i++) {
      await p.evaluate(([id, i]) => ouvrirLecture(CHAP[id].lecons[i]), [id, i]);
      await p.waitForTimeout(250);
      const h = await p.evaluate(() => document.getElementById('s-corps').scrollHeight + 80);
      const larg = await p.evaluate(() => document.getElementById('seance').scrollWidth);
      if (larg > 390) errs.push(`leçon ${i + 1} : déborde (${larg} px)`);
      await p.setViewportSize({ width: 390, height: Math.min(h, 16000) });
      await p.screenshot({ path: path.join(out, `${id}-${i + 1}-${theme}.png`) });
      await p.setViewportSize({ width: 390, height: 800 });
      await p.evaluate(() => quitter(true));
    }
    await p.close();
  }
  await b.close(); srv.close();
  console.log('captures dans', out); if (errs.length) console.log('PROBLÈMES', errs);
});
