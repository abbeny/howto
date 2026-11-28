// Rendu SVG -> PNG avec Chromium (Playwright)
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const m = JSON.parse(fs.readFileSync(__dirname + '/manifest.json'));
  const b = await chromium.launch();
  for (const it of m) {
    const pg = await b.newPage({ viewport: { width: it.w, height: it.h } });
    await pg.setContent(`<html><body style="margin:0;background:transparent">${fs.readFileSync(it.svg, 'utf8')}</body></html>`);
    await pg.waitForTimeout(200);
    await pg.screenshot({ path: it.png, omitBackground: true });
    await pg.close();
    console.log('ok', it.png);
  }
  await b.close();
})();
