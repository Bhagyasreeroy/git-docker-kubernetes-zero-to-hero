// Renders assets/course-map.html to assets/course-map.png (2x, for sharp text).
// Usage, from the course folder:  node assets/render-course-map.js
// Needs Playwright with Chromium: npm i -D playwright && npx playwright install chromium
// Then shrink it (about 2 MB -> 450 KB, no visible change):
//   python3 -c "from PIL import Image; Image.open('assets/course-map.png').convert('RGB').quantize(256).save('assets/course-map.png', optimize=True)"
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 2 });
  await page.goto('file://' + path.join(__dirname, 'course-map.html'));
  await page.waitForTimeout(300);
  await page.screenshot({ path: path.join(__dirname, 'course-map.png'), fullPage: true });
  await browser.close();
  console.log('wrote assets/course-map.png');
})();
