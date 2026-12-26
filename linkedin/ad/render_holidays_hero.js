const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 4 / 3 });
  await p.goto('file://' + __dirname + '/ad-holidays-portrait.html?rg&top=gifts#tree', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const h = await p.evaluate(() => Math.ceil(document.querySelector('h1').getBoundingClientRect().bottom + 27));
  await p.screenshot({ path: __dirname + '/email/hero-holidays.jpg', type: 'jpeg', quality: 88, clip: { x: 0, y: 0, width: 1080, height: h } });
  console.log('hero height', h);
  await b.close();
})();
