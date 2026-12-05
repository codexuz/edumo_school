// Render dist/*.html to PDF (papers get a "Page N" footer, as on the official papers).
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const DIST = path.join(__dirname, '..', 'dist');
const JOBS = [
  ['1_listening', true], ['2_reading', true], ['3_writing', true],
  ['4_answer_sheet', false], ['5_writing_sheet', false], ['answer_key', false],
];
const footer = '<div style="width:100%;font:9px Carlito,Calibri,sans-serif;text-align:right;padding:0 20mm 0 0">Page <span class="pageNumber"></span></div>';

(async () => {
  const exe = fs.existsSync('/opt/pw-browsers/chromium') ? '/opt/pw-browsers/chromium' : undefined;
  const browser = await chromium.launch(exe ? { executablePath: exe } : {});
  const page = await browser.newPage();
  for (const [name, numbered] of JOBS) {
    await page.goto('file://' + path.join(DIST, name + '.html'), { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({
      path: path.join(DIST, name + '.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true,
      displayHeaderFooter: numbered, headerTemplate: '<div></div>', footerTemplate: numbered ? footer : '<div></div>',
    });
    console.log('pdf', name);
  }
  await browser.close();
})();
