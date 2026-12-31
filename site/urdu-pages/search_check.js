// Business search on Home (1.9.18): run real queries on the EN and UR page code and take pictures.
// KIT=... node search_check.js OUTDIR
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), { execSync } = require('child_process');
const KIT = process.env.KIT || path.resolve(__dirname, '../../kit/uptrendpos-site-kit'), ASSETS = process.env.ASSETS || '/home/claude/assets', OUT = process.argv[2] || '/tmp/search';
fs.mkdirSync(OUT, { recursive: true });
const f = p => 'file://' + p;
const faces = [400, 500, 600, 700, 800].map(w => `@font-face{font-family:'Poppins';font-weight:${w};src:url(${f(KIT + '/assets/fonts/poppins-latin-' + w + '-normal.woff2')})}`).join('') + `@font-face{font-family:'Jameel Noori Nastaleeq';unicode-range:U+0600-06FF,U+0750-077F,U+200C-200F,U+2066-2069,U+FB50-FDFF,U+FE70-FEFF;src:url(${f(ASSETS + '/fonts/jameel-noori-nastaleeq-ur.woff2')})}`;
const types = {}; JSON.parse(fs.readFileSync(KIT + '/data/industries.json', 'utf8')).types.forEach(t => types[t.slug] = [t.name, t.line, t.find || '', t.icon]);
const sprite = execSync(`php -r 'define("ABSPATH","/");define("UTPK_DIR","${KIT}/");define("UTPK_URL","/");function add_action(){}function add_filter(){}function add_shortcode(){}include "${KIT}/inc/front.php";echo utpk_sprite();'`).toString();
if (!/utk-spool/.test(sprite)) throw new Error('icons');
const models = [...fs.readFileSync(KIT + '/inc/front.php', 'utf8').matchAll(/array\( '(?:retail|wholesale|warehouse|distribution|manufacturing)', '[^']+', (?:true|false), '([^']+)' \)/g)].map(m => m[1]);
if (models.length !== 5) throw new Error('models words: ' + models.length);
// query -> slug that must come first ('' = nothing must be found, 'soon' = a "Coming soon" row first, 'retail' = retail row)
const T = { 'grocery': 'grocery-store', 'kiryana': 'grocery-store', 'kiriyana store': 'grocery-store', 'karyana dukan': 'grocery-store', 'general store': 'grocery-store', 'super mart': 'grocery-store', 'کریانہ': 'grocery-store', 'كريانه': 'grocery-store', 'جنرل سٹور': 'grocery-store', 'جنرل اسٹور': 'grocery-store', 'dairy': 'grocery-store', 'pharmacy': 'pharmacy', 'farmacy': 'pharmacy', 'medical store': 'pharmacy', 'dawai': 'pharmacy', 'dawaee ki dukan': 'pharmacy', 'medicine': 'pharmacy', 'میڈیکل اسٹور': 'pharmacy', 'فارمیسی': 'pharmacy', 'دوائی': 'pharmacy', 'kapra': 'clothing', 'kapray ki dukan': 'clothing', 'کپڑے کی دکان': 'clothing', 'garments': 'clothing', 'boutique': '*clothing', 'joote': 'shoe', 'shoes': 'shoe', 'جوتے': 'shoe', 'darzi': 'tailor', 'tailor': 'tailor', 'درزی': 'tailor', 'lace': 'lace', 'gota kinari': 'lace', 'button': 'lace', 'لیس': 'lace', 'بٹن': 'lace', 'mobile': 'mobile', 'mobile repairing shop': 'mobile', 'موبائل': 'mobile', 'laptop': 'mobile', 'imei': 'mobile', 'solar': 'solar', 'battery': 'battery', 'jewelry': 'jewellery-shop', 'jewellery': 'jewellery-shop', 'sunar': 'jewellery-shop', 'سونا': 'jewellery-shop', 'artificial jewellery': 'artificial', 'chicken': 'meat', 'gosht': 'meat', 'مرغی': 'meat', 'bakery': 'restaurant', 'fast food': 'restaurant', 'resturant': 'restaurant', 'ہوٹل': 'restaurant', 'hardware': 'hardware', 'sanitary': 'hardware', 'cement': 'hardware', 'bijli': 'electrical', 'electric store': 'electrical', 'fridge': 'electronics', 'cctv': 'electronics', 'bike showroom': 'vehicle', 'motorcycle': '*vehicle', 'spare parts': 'auto-parts', 'tyre': 'tyre', 'tire': 'tyre', 'koyla': 'coal', 'carpet': 'carpet', 'qaleen': 'carpet', 'toys': 'toy', 'khilone': 'toy', 'cricket': 'sports', 'books': 'stationery', 'stationary': 'stationery', 'کتابیں': 'stationery', 'printing press': 'printing', 'khad': 'fertilizer', 'zarai': 'fertilizer', 'کھاد': 'fertilizer', 'veterinary': 'veterinary', 'janwar': 'veterinary', 'furniture': 'furniture', 'glass': 'glass', 'aluminium': 'glass', 'paint': 'paint', 'rang': 'paint', 'ghari': 'watch', 'گھڑی': 'watch', 'bag': 'bag', 'perfume': 'perfume', 'itar': 'perfume', 'cosmetics': 'cosmetics', 'makeup': 'cosmetics', 'baby': 'baby', 'hosiery': 'undergarments', 'crockery': 'crockery', 'bartan': 'crockery', 'vape': 'vape', 'paan': 'vape', 'wholesale': 'soon', 'hol sale': 'soon', 'گودام': 'soon', 'distribution': 'soon', 'factory': 'soon', 'wholesale grocery': 'grocery-store', 'hol sale kapra': 'clothing', 'tyre battery': '*tyre', 'retail': 'retail', 'shop': 'retail', 'dukan': 'retail', 'zzzqqq': '', 'school management': 'part', 'travel agency': 'part', 'hospital': '', 'petrol pump': '', 'ہسپتال': '', '123': '', '؟': 'closed' };
(async () => {
  const b = await chromium.launch(); let bad = 0; const show = {};
  for (const lang of ['en', 'ur']) {
    const page = ASSETS + '/pages/' + (lang === 'en' ? 'home' : 'ur') + '.html', tmp = `${OUT}/${lang}.html`;
    fs.writeFileSync(tmp, `<!doctype html><html lang="${lang}"${lang === 'ur' ? ' dir="rtl"' : ''}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>${faces} body{margin:0;background:#fff}</style><link rel="stylesheet" href="${f(KIT + '/assets/css/utp.css')}"><script>window.UTPK=${JSON.stringify({ live: [], links: {}, stage: {} })};</script></head><body class="utp-site elementor-kit-5${lang === 'ur' ? ' utp-ur-mode' : ''}"><style>.elementor-kit-5 input:not([type="button"]):not([type="submit"]){font-family:'Inter Tight',sans-serif;font-weight:400;font-size:16px;border-radius:20px;color:#161C52}</style>${sprite}<script type="application/json" id="utpk-find">${JSON.stringify({ types, models })}</script>${fs.readFileSync(page, 'utf8')}<script src="${f(KIT + '/assets/js/utp.js')}"></script></body></html>`);
    for (const [name, vp, mob] of [['desktop', { width: 1440, height: 900 }, false], ['mobile', { width: 390, height: 844 }, true]]) {
      const ctx = await b.newContext({ viewport: vp, isMobile: mob, hasTouch: mob, deviceScaleFactor: mob ? 2 : 1, reducedMotion: 'reduce' }), p = await ctx.newPage(), err = [];
      p.on('pageerror', e => err.push(e.message)); await p.goto(f(tmp)); await p.waitForTimeout(500);
      await p.evaluate(() => document.querySelector('.utp-bf').scrollIntoView({ block: 'center' })); await p.waitForTimeout(400);
      const pad = async (n) => { const r = await p.evaluate(() => { const r = document.querySelector('.utp-bf').getBoundingClientRect(), o = document.querySelector('.bf-pop').getBoundingClientRect(); return { y: r.top, h: Math.max(r.bottom, o.bottom) - r.top }; }); await p.screenshot({ path: `${OUT}/${lang}-${name}-${n}.png`, clip: { x: 0, y: Math.max(0, r.y - 90), width: vp.width, height: Math.min(vp.height - Math.max(0, r.y - 90), r.h + 180) } }); };
      await pad('0-empty');
      const q = p.locator('#utp-bf-q');
      const read = () => p.evaluate(() => ({ open: !document.querySelector('.bf-pop').hidden, none: !document.querySelector('.bf-none').hidden, wa: document.querySelector('.bf-wa').href, r: [...document.querySelectorAll('.bf-res li')].map(l => ({ n: l.querySelector('strong').textContent, h: (l.querySelector('a') || {}).href || '', soon: !!l.querySelector('.utp-mtag') })), over: document.documentElement.scrollWidth - document.documentElement.clientWidth }));
      if (name === 'desktop') for (const [k, want] of Object.entries(T)) {
        await q.fill(k); const s = await read(), first = s.r[0]; let ok;
        const slug = first && (first.h.match(/industries\/([^/]*)\//) || [])[1];
        if (want === '*') ok = true; else if (want === 'closed') ok = !s.open; else if (want === '') ok = s.open && s.none && !s.r.length && s.wa.includes('text=');
        else if (want === 'part') ok = s.r.length && s.none && s.wa.includes('text='); else if (want === 'soon') ok = first && first.soon && !first.h; else if (want === 'retail') ok = first && /\/industries\/$/.test(first.h);
        else if (want[0] === '*') ok = s.r.some(r => r.h.includes('/' + want.slice(1))); else ok = !!slug && slug.startsWith(want) && !s.none;
        if (!ok) { bad++; console.log('BAD', lang, k, '->', s.r.map(r => r.n).join(' | ') || (s.none ? '(none)' : '(closed)')); }
        show[k] = s.r.map(r => r.n).join(' | ') || '-';
      }
      // keyboard, close, chips
      await q.fill(lang === 'en' ? 'jewellery' : 'جیولری'); await q.press('ArrowDown'); await q.press('ArrowDown');
      const act = await q.getAttribute('aria-activedescendant'); if (act !== 'utp-bf-o1') { bad++; console.log('BAD keyboard', lang, name, act); }
      await pad('1-results'); await q.press('Escape'); if ((await read()).open) { bad++; console.log('BAD escape'); }
      await p.locator('.bf-chips button').nth(4).click(); await p.waitForTimeout(400); const c = await read(); if (!c.r.length || !c.r[0].h.includes('lace-shop')) { bad++; console.log('BAD chip', lang, JSON.stringify(c.r)); } await pad('2-chip');
      await q.fill(lang === 'en' ? 'wholesale grocery' : 'ہول سیل'); await pad('3-soon'); await q.fill(lang === 'en' ? 'hospital' : 'ہسپتال'); await p.waitForTimeout(300); await pad('4-none');
      const w = (await read()).wa; if (!decodeURIComponent(w).includes(lang === 'en' ? 'hospital' : 'ہسپتال')) { bad++; console.log('BAD wa', w); }
      await p.locator('.bf-x').click(); if ((await read()).open || await q.inputValue()) { bad++; console.log('BAD clear'); }
      if (err.length || (await read()).over > 0) { bad++; console.log('BAD', lang, name, err, (await read()).over); }
      const ff = await p.evaluate(() => getComputedStyle(document.querySelector('#utp-bf-q')).fontFamily); if (/Inter/.test(ff)) { bad++; console.log('BAD theme font on the box', ff); }
      // typed before utp.js is ready
      const p2 = await ctx.newPage(); await p2.route('**/utp.js', async t => { await new Promise(z => setTimeout(z, 900)); await t.continue(); }); await p2.goto(f(tmp), { waitUntil: 'commit' }); await p2.waitForSelector('#utp-bf-q'); await p2.fill('#utp-bf-q', 'kiryana'); await p2.waitForTimeout(1600);
      if (!(await p2.locator('.bf-res li').count())) { bad++; console.log('BAD early typing', lang, name); } await p2.close();
      // Enter opens the page
      await p.route('**/industries/**', r => r.fulfill({ body: 'ok' })); await q.fill(lang === 'en' ? 'pharmacy' : 'فارمیسی'); await Promise.all([p.waitForURL('**/pharmacy-pos-software/', { timeout: 4000 }).catch(() => { bad++; console.log('BAD enter', lang, name); }), q.press('Enter')]);
      await ctx.close();
    }
  }
  await b.close(); if (process.env.SHOW) Object.entries(show).forEach(([k, v]) => console.log(k.padEnd(22), v)); console.log('queries:', Object.keys(T).length, 'bad:', bad); process.exit(bad ? 1 : 0);
})();
