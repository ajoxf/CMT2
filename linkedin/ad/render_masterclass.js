const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + process.cwd() + '/ad-masterclass-portrait.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: 'whatsapp/designs/masterclass-portrait.jpg', type: 'jpeg', quality: 90 });
  await p.screenshot({ path: 'whatsapp/FinCoursa-Masterclass-Chart-Analysis.jpg', type: 'jpeg', quality: 90 });
  // email hero: top of the advert (logo to presenter name), 1440px wide for a 720px slot
  const h = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 4 / 3 });
  await h.goto('file://' + process.cwd() + '/ad-masterclass-portrait.html', { waitUntil: 'networkidle' });
  await h.evaluate(() => document.fonts.ready);
  await h.screenshot({ path: 'email/hero-masterclass.jpg', type: 'jpeg', quality: 88, clip: { x: 0, y: 0, width: 1080, height: 664 } });
  // email previews (computer and phone)
  for (const [w, n] of [[760, 'desktop'], [390, 'phone']]) {
    const e = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    let html = require('fs').readFileSync('email/email-masterclass.html', 'utf8')
      .replace(/https:\/\/ifmpyoebramjefhpxqjl[^"]*\/email\/hero-masterclass\.jpg\?r=\d+/, 'file://' + process.cwd() + '/email/hero-masterclass.jpg')
      .replace('{{note}}', '');
    require('fs').writeFileSync('/tmp/claude-0/s/240450028880/scratchpad/em.html', html);
    await e.goto('file:///tmp/claude-0/s/240450028880/scratchpad/em.html');
    await e.screenshot({ path: `/tmp/claude-0/s/240450028880/scratchpad/email-${n}.png`, fullPage: true });
  }
  await b.close();
  console.log('done');
})();
