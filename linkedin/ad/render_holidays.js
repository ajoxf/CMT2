const { chromium } = require('playwright');
const V = process.argv.slice(2).length ? process.argv.slice(2) : ['tree'];
(async () => {
  const b = await chromium.launch();
  for (const v of V) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    p.on('pageerror', e => console.log('ERR', v, e.message));
    await p.goto('file://' + __dirname + '/ad-holidays-portrait.html' + (v.includes('lime') ? '?lime' : v.includes('rg') ? '?rg' : '') + '#' + v.replace('-lime','').replace('-rg',''), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const out = v === 'tree' ? 'happy-holidays-2026' : 'happy-holidays-2026-' + v;
    await p.screenshot({ path: __dirname + '/whatsapp/designs/' + out + '.jpg', type: 'jpeg', quality: 90 });
    await p.close();
  }
  await b.close();
})();
