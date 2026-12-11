// Render plan banners: PNG 2160x2700 (2x) + vector PDF, and check layout.
// node shot_plan.js plan_basic_en plan_pro_ur ...  (files in /home/claude/banner/)
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({viewport: {width: 1080, height: 1350}, deviceScaleFactor: 2});
    await p.goto('file:///home/claude/banner/' + f + '.html');
    await p.waitForSelector('body.fitted', {timeout: 20000}); await p.waitForTimeout(300);
    const r = await p.evaluate(() => {
      const g = document.querySelector('.grid'), gr = g.getBoundingClientRect();
      const bad = [];
      // grid must not spill into a 4th column
      document.querySelectorAll('.col').forEach((c, i) => { const q = c.getBoundingClientRect(); if (q.bottom > gr.bottom + 1) bad.push('col' + i + ' over ' + Math.round(q.bottom - gr.bottom)); });
      // card content must stay inside its card
      document.querySelectorAll('.cat,.chip,.pill,.stat,.up,.ft,.num,.qr').forEach(c => {
        const cr = c.getBoundingClientRect();
        c.querySelectorAll('*').forEach(e => { const q = e.getBoundingClientRect();
          if (q.width && (q.right > cr.right + 1 || q.left < cr.left - 1 || q.bottom > cr.bottom + 1)) bad.push(c.className + '>' + (e.className || e.tagName) + ' ' + e.textContent.slice(0, 24)); });
      });
      // safe inset: everything important 40px from top/bottom, 48px from sides
      document.querySelectorAll('.logo,.pill,h1,.chips,.stat,.cat,.up,.ft').forEach(e => { const q = e.getBoundingClientRect();
        if (q.left < 48 || q.right > 1032 || q.top < 36 || q.bottom > 1314) bad.push('safe ' + (e.className || e.tagName)); });
      // wrapped items (2 lines) are allowed but reported
      let wraps = 0; document.querySelectorAll('li').forEach(li => { const lh = parseFloat(getComputedStyle(li).lineHeight); if (li.querySelector('span:not(.k)') && li.getBoundingClientRect().height > lh * 1.6 + 12) wraps++; });
      const cats = [...document.querySelectorAll('.cat')].map(c => c.getBoundingClientRect());
      const colBottoms = {}; cats.forEach(c => { const k = Math.round(c.left); colBottoms[k] = Math.max(colBottoms[k] || 0, Math.round(c.bottom)); });
      return {fit: document.body.dataset.fit, slack: [...document.querySelectorAll('.col')].map(c => Math.round(gr.bottom - c.getBoundingClientRect().bottom)), bad: [...new Set(bad)].slice(0, 10), wraps, gridBottom: Math.round(gr.bottom), cols: colBottoms, h1w: Math.round(document.querySelector('h1').scrollWidth), tlw: Math.round(document.querySelector('.tl').clientWidth)};
    });
    console.log(f, JSON.stringify(r));
    await p.screenshot({path: '/home/claude/banner/' + f + '.png'});
    await p.pdf({path: '/home/claude/banner/' + f + '.pdf', width: '1080px', height: '1350px', printBackground: true, pageRanges: '1'});
    await p.close();
  }
  await b.close();
})();
