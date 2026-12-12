// Render v3 plan banners: PNG 4320x5400 (4x, same size as Abdul's English files) + PDF, and check layout.
// node shot_plan3.js plan3_basic_ur plan3_pro_ur ...  (files in /home/claude/banner/)
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const p = await b.newPage({viewport: {width: 1080, height: 1350}, deviceScaleFactor: 4});
    await p.goto('file:///home/claude/banner/' + f + '.html');
    await p.waitForSelector('body.fitted', {timeout: 30000}); await p.waitForTimeout(300);
    const r = await p.evaluate(() => {
      const g = document.querySelector('.grid'), gr = g.getBoundingClientRect(), bad = [];
      document.querySelectorAll('.col').forEach((c, i) => { const q = c.getBoundingClientRect(); if (q.bottom > gr.bottom + 1) bad.push('col' + i + ' over ' + Math.round(q.bottom - gr.bottom)); });
      document.querySelectorAll('.cat,.chip,.pill,.count,.up,.ft,.num,.qr,.logo').forEach(c => {
        const cr = c.getBoundingClientRect();
        c.querySelectorAll('*').forEach(e => { const q = e.getBoundingClientRect();
          if (q.width && !e.closest('.stripe') && (q.right > cr.right + 1 || q.left < cr.left - 1 || q.bottom > cr.bottom + 1)) bad.push(c.className + '>' + (e.className || e.tagName) + ' ' + e.textContent.slice(0, 24)); });
      });
      // header pieces must not collide: h1, kicker and chips vs the count card
      const cnt = document.querySelector('.count').getBoundingClientRect();
      document.querySelectorAll('h1,.kick,.chips').forEach(e => { const q = e.getBoundingClientRect();
        const hit = !(q.right <= cnt.left - 8 || q.left >= cnt.right + 8 || q.bottom <= cnt.top || q.top >= cnt.bottom); if (hit) bad.push('hits count: ' + (e.className || e.tagName)); });
      document.querySelectorAll('.logo,.pill,h1,.chips,.cat,.up').forEach(e => { const q = e.getBoundingClientRect();
        if (q.left < 40 || q.right > 1040) bad.push('side ' + (e.className || e.tagName)); });
      let wraps = 0; document.querySelectorAll('li').forEach(li => { if (li.getBoundingClientRect().height > parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--fs')) * 2.4 + 8) wraps++; });
      return {fit: document.body.dataset.fit, slack: [...document.querySelectorAll('.col')].map(c => Math.round(gr.bottom - c.getBoundingClientRect().bottom)), bad: [...new Set(bad)].slice(0, 12), wraps};
    });
    console.log(f, JSON.stringify(r));
    await p.screenshot({path: '/home/claude/banner/' + f + '.png'});
    await p.pdf({path: '/home/claude/banner/' + f + '.pdf', width: '1080px', height: '1350px', printBackground: true, pageRanges: '1'});
    await p.close();
  }
  await b.close();
})();
