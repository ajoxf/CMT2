const { chromium } = require('playwright');
const fs = require('fs');
const ADS = [
  { src: 'ad-masterclass-portrait.html', wa: 'masterclass-portrait', out: 'FinCoursa-Masterclass-Chart-Analysis', hero: 'hero-masterclass', email: 'email-masterclass' },
  { src: 'ad-masterclass-l2-portrait.html', wa: 'masterclass-l2-portrait', out: 'FinCoursa-Masterclass-Chart-Analysis-L2', hero: 'hero-masterclass-l2', email: 'email-masterclass-l2', clip: 548 },
];
const S = '/tmp/claude-0/s/240450028880/scratchpad';
(async () => {
  const b = await chromium.launch();
  for (const a of ADS) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    await p.goto('file://' + process.cwd() + '/' + a.src, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `whatsapp/designs/${a.wa}.jpg`, type: 'jpeg', quality: 90 });
    await p.screenshot({ path: `whatsapp/${a.out}.jpg`, type: 'jpeg', quality: 90 });
    // email hero: logo to presenter name, 1440px wide for a 720px slot
    const h = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 4 / 3 });
    await h.goto('file://' + process.cwd() + '/' + a.src, { waitUntil: 'networkidle' });
    await h.evaluate(() => document.fonts.ready);
    await h.screenshot({ path: `email/${a.hero}.jpg`, type: 'jpeg', quality: 88, clip: { x: 0, y: 0, width: 1080, height: a.clip || 540 } });
    if (!fs.existsSync(`email/${a.email}.html`)) continue;
    for (const [w, n] of [[760, 'desktop'], [390, 'phone']]) {
      const e = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
      const html = fs.readFileSync(`email/${a.email}.html`, 'utf8')
        .replace(new RegExp(`https://ifmpyoebramjefhpxqjl[^"]*/email/${a.hero}\\.jpg\\?r=\\d+`), 'file://' + process.cwd() + `/email/${a.hero}.jpg`)
        .replace('{{note}}', '').replace(/https:\/\/ifmpyoebramjefhpxqjl[^"]*\/email\/cnbc-arabia-logo\.png\?r=\d+/, 'file://' + process.cwd() + '/cnbc-arabia-logo.png');
      fs.writeFileSync(`${S}/em.html`, html);
      await e.goto(`file://${S}/em.html`);
      await e.screenshot({ path: `${S}/${a.email}-${n}.png`, fullPage: true });
    }
  }
  await b.close();
  console.log('done');
})();
