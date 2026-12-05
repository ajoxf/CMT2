const { chromium } = require('playwright');
const J = [
  ['launch-higher-high', 'ad-higher-high.html'], ['launch-buy-the-dip', 'ad-buy-the-dip.html'],
  ['launch-breakout', 'ad-breakout.html'], ['launch-signal', 'ad-signal.html'],
  ['community-free-sample', 'ad-community.html'], ['announcement-new-listing', 'ad-ppp3-portrait.html'],
];
(async () => {
  const b = await chromium.launch();
  for (const [id, f] of J) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    await p.goto('file://' + process.cwd() + '/' + f, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `whatsapp/designs/${id}.jpg`, type: 'jpeg', quality: 90 });
    console.log(id);
    await p.close();
  }
  await b.close();
})();
