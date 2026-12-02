/* Icônes de l'appli à part « Par cœur » (par-coeur/icon-192.png, icon-512.png) : deux cartes et un cœur,
   les six pastilles des matières en arc au-dessus. Fond plein (icône « maskable » : le dessin tient dans le
   cercle central de 80 %). Usage : node outils/par-coeur/icones.js */
const { chromium } = require('playwright');
const path = require('path');
const SORTIE = path.join(__dirname, '..', '..', 'par-coeur');
const COUL = ['#EA580C', '#2F5DB8', '#2F7D52', '#C8811F', '#A8832C', '#4E4640'];
function svg() {
  const pts = COUL.map((c, i) => {
    const a = (-150 + i * 24) * Math.PI / 180, r = 150;
    return `<circle cx="${(256 + Math.cos(a) * r).toFixed(1)}" cy="${(300 + Math.sin(a) * r).toFixed(1)}" r="15" fill="${c}" stroke="#fff" stroke-width="5"/>`;
  }).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D8336E"/><stop offset="1" stop-color="#8E2A9E"/></linearGradient>
  <radialGradient id="h" cx=".3" cy=".2" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
  <rect width="512" height="512" fill="url(#f)"/><rect width="512" height="512" fill="url(#h)"/>
  ${pts}
  <g transform="translate(256 318)">
    <rect x="-92" y="-104" width="150" height="196" rx="26" fill="#F7C3D6" transform="rotate(-11)"/>
    <rect x="-62" y="-112" width="150" height="196" rx="26" fill="#fff" transform="rotate(7)"/>
    <path transform="rotate(7) translate(13 -14) scale(2.3)" d="M0 22C-13 13-21 6-21-3c0-6 4.6-10.5 10-10.5 4.2 0 8 2.4 11 6.5 3-4.1 6.8-6.5 11-6.5 5.4 0 10 4.5 10 10.5 0 9-8 16-21 25z" fill="#C2255C"/>
  </g></svg>`;
}
(async () => {
  const b = await chromium.launch();
  for (const n of [192, 512]) {
    const p = await b.newPage({ viewport: { width: n, height: n }, deviceScaleFactor: 1 });
    await p.setContent(`<html><body style="margin:0">${svg().replace('width="512" height="512"', `width="${n}" height="${n}"`)}</body></html>`);
    await p.screenshot({ path: path.join(SORTIE, `icon-${n}.png`), omitBackground: false, clip: { x: 0, y: 0, width: n, height: n } });
    await p.close();
  }
  await b.close();
  console.log('icônes écrites dans', SORTIE);
})();
