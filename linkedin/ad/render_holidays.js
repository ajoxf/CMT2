const { chromium } = require('playwright');
// usage: node render_holidays.js name:hash:query ...   e.g. happy-holidays-2026:tree:rg&top=star
const J = process.argv.slice(2).length ? process.argv.slice(2) : ['happy-holidays-2026:tree:rg&top=gifts'];
(async () => {
  const b = await chromium.launch();
  for (const j of J) {
    const [name, hash, q] = j.split(':');
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    p.on('pageerror', e => console.log('ERR', name, e.message));
    await p.goto('file://' + __dirname + '/ad-holidays-portrait.html' + (q ? '?' + q : '') + '#' + hash, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: __dirname + '/whatsapp/designs/' + name + '.jpg', type: 'jpeg', quality: 90 });
    await p.close();
  }
  await b.close();
})();
