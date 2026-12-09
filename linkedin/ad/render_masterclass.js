const { chromium } = require('playwright');
const J = [['masterclass-portrait', 'ad-masterclass-portrait.html', 1080, 1350]];
(async () => {
  const b = await chromium.launch();
  for (const [id, f, w, h] of J) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + process.cwd() + '/' + f, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `whatsapp/designs/${id}.jpg`, type: 'jpeg', quality: 90 });
    console.log(id);
    await p.close();
  }
  await b.close();
})();
