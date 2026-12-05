// Images d'aperçu (1200 × 630) : la carte de chaque matière, prise sur la page d'accueil commune.
// Il faut un serveur local à la racine du dépôt :  python3 -m http.server 8811
//     node outils/apercu/images.js [port]
// Écrit apercu.jpg à la racine et dans chaque dossier de SITES (outils/apercu/installer.py).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const { execFileSync } = require('child_process');

const RACINE = path.resolve(__dirname, '..', '..');
const PORT = process.argv[2] || '8811';
const SITES = JSON.parse(execFileSync('python3', ['-c',
  'import json,sys; sys.path.insert(0,"outils/apercu"); import installer; print(json.dumps({d: v[0] for d, v in installer.SITES.items()}))'],
  { cwd: RACINE, encoding: 'utf-8' }));

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [dossier, carte] of Object.entries(SITES)) {
    await p.goto(`http://localhost:${PORT}/?anim=plein#${carte || 'svt'}`);
    await p.waitForTimeout(3000);
    if (carte) {
      // la carte seule : barre, flèches, dock, indice et cartes voisines masqués (sans changer la mise en page)
      await p.addStyleTag({ content: '.barre,.fl,.dock,#dock,.indice,.carte:not(.on){visibility:hidden!important}' });
      await p.evaluate(() => { for (const e of document.querySelectorAll('.carte.on a')) if (/Ouvrir/.test(e.textContent)) e.style.visibility = 'hidden'; });
    } else {
      await p.addStyleTag({ content: '.menu-b,.indice{visibility:hidden!important}' });
    }
    await p.waitForTimeout(900);
    const sortie = path.join(RACINE, dossier, 'apercu.jpg');
    await p.screenshot({ path: sortie, type: 'jpeg', quality: 84 });
    console.log(dossier || '(accueil)', Math.round(fs.statSync(sortie).size / 1024) + ' Ko');
  }
  await b.close();
})();
