const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const dir = __dirname;
  for (const [h, s, name] of [[1200,1,'KAINAP_banner_1920x1200.png'],[1080,1,'KAINAP_banner_1920x1080.png'],[1200,2,'KAINAP_banner_3840x2400.png'],[1080,2,'KAINAP_banner_3840x2160.png'],[112,2,'KAINAP_banner_strip_3840x224.png']]) {
    const p = await b.newPage({ viewport: { width: 1920, height: h }, deviceScaleFactor: s });
    await p.goto('file://' + path.join(dir, 'banner.html') + '?h=' + h); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(dir, name), omitBackground: true }); await p.close(); console.log(name);
  }
  await b.close();
})();
