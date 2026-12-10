const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
  for (const [lv, out] of [['1','thumb-masterclass-l1.jpg'],['2','thumb-masterclass-l2.jpg']]) {
    const p = await b.newPage({ viewport: { width: 1376, height: 768 } });
    await p.goto('file://' + process.cwd() + '/thumb-masterclass.html?level=' + lv, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: 'whatsapp/designs/' + out, type: 'jpeg', quality: 90 });
  } await b.close(); console.log('ok'); })();
