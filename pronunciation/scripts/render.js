// Print dist/say-it-right.html to dist/Say_It_Right.pdf (A4), fill in contents page numbers, warn about overflowing pages.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const dist = path.join(__dirname, '..', 'dist');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  await page.goto('file://' + path.join(dist, 'say-it-right.html'), { waitUntil: 'load', timeout: 120000 });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(800);
  const r = await page.evaluate(() => {
    const pages = [...document.querySelectorAll('.page')];
    const num = (el) => pages.indexOf(el.closest('.page')) + 1;
    document.querySelectorAll('[data-unit]').forEach((s) => { const t = document.getElementById('u' + s.dataset.unit); if (t) s.textContent = num(t); });
    document.querySelectorAll('[data-ref]').forEach((s) => { const t = document.getElementById(s.dataset.ref); if (t) s.textContent = num(t); });
    const over = [];
    pages.forEach((p, i) => { const c = p.querySelector('.content'); if (c && c.scrollHeight > c.clientHeight + 1) over.push(`page ${i + 1}: +${c.scrollHeight - c.clientHeight}px`); });
    return { n: pages.length, over };
  });
  console.log('pages:', r.n);
  if (r.over.length) console.log('OVERFLOW\n' + r.over.join('\n'));
  await page.pdf({ path: path.join(dist, 'Say_It_Right.pdf'), width: '210mm', height: '297mm', printBackground: true });
  await browser.close();
  console.log('Done: dist/Say_It_Right.pdf');
})();
