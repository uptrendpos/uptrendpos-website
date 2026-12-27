# -*- coding: utf-8 -*-
"""Builds the UpTrendPos Help Center (Abdul, 8 Dec 2026), EN + UR:
  hub   /pos-software-guide/            -> assets pages/pos-software-guide.html, pages/ur/pos-software-guide.html
  topic /pos-software-guide/<slug>/     -> assets pages/guide/<slug>.html, pages/ur/guide/<slug>.html
Content: help_content.py (+ FAQ from content.py). Step pictures: tools/helpshots.py -> docs_work/help (sizes.json).
Interactions (search, step contents, zoom, phone side list) live in Site Kit 1.9.1 utp.js (#utp-help); styles .utp-hc.
Page code rules: root <div class="utp ...">, data-seo-title, no script/style/comments/forms/on* attributes.
Usage: python3 build_help.py [slug ...]   (no args = hub + every written topic)"""
import html as H
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'tools'))
from help_content import CATS, INDEX, START, START_TXT, POPULAR, ARTS  # noqa: E402
from content import FAQ  # noqa: E402
from used_by import used_by  # noqa: E402  (A3-help 27 Dec 2026)

U = 'https://uptrendpos.com'
HUB = 'pos-software-guide'
IMG = U + '/wp-content/uploads/uptrendpos-help-%s-%d.webp'
SIZES = json.load(open('/home/claude/docs_work/help/sizes.json'))
ASSETS = '/home/claude/assets/pages'
UPDATED = ('8 December 2026', '8 دسمبر 2026')
WA = {'en': 'https://wa.me/923192223292?text=Hi%2C%20I%20need%20help%20with%20UpTrendPos.%20My%20question%3A%20',
      'ur': 'https://wa.me/923192223292?text=Assalam%20o%20Alaikum%2C%20mujhe%20UpTrendPos%20mein%20madad%20chahiye.%20Sawal%3A%20'}
SEARCH = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'
ZOOM = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>'
I_CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
I_PLAN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5 9-5zM3 13l9 5 9-5"/></svg>'
I_DEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="15" height="11" rx="2"/><path d="M6 19h7M19 8h2a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-3a1 1 0 0 1-1-1v-2"/></svg>'
I_BULB = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>'

T = {
 'en': dict(home='Home', hc='Help Center', kick='Help Center', search='Search help, e.g. udhaar, barcode, printer', none='No topic found. Try another word, or ask us on WhatsApp:',
            pop='Popular:', start_h='New here? Start with these 3 steps', start_p='Most shops are selling within their first hour.',
            topics_h='Browse help by topic', topics_p='Short guides with a picture for every important step. The same steps work for every business.',
            arts='%d guides', band_h='Still need help?', band_p='Our team in Sahiwal answers in Urdu or English on WhatsApp and phone, and inside the app with support tickets.',
            wa='Ask on WhatsApp', call='Call 0315 1777384', faq_h='Common questions', where='Where to find it:', mins='%d min read', plan='Plan:',
            all_plans='All plans', pro='Pro and Enterprise', ent='Enterprise', dev='Windows, Android and web', steps_h='Steps', in_topic='In this topic',
            all_t='All help topics', tips_h='Good to know', can_h='What else you can do', prev='Previous', next='Next', help_h='Did not find your answer?',
            help_p='Send us a WhatsApp message. We reply in Urdu or English.', zoom='Open the bigger picture',
            rv='Written from the live UpTrendPos app (version 1.3) and checked by the UpTrendPos team. Updated %s.' % UPDATED[0],
            seo_t='UpTrendPos Help Center: POS Software User Guide | UpTrendPos',
            seo_d='UpTrendPos help center: short step-by-step guides with screenshots for sales, udhaar, stock, purchases, barcodes, accounts, staff, FBR, printing and settings.',
            seo_k='POS software user guide, how to use POS software, UpTrendPos help, POS software tutorial',
            h1='UpTrendPos <em>help center</em>', sub='Step-by-step guides with screenshots for every screen of UpTrendPos POS software, on Windows, Android and the web.'),
 'ur': dict(home='ہوم', hc='مدد کا مرکز', kick='مدد کا مرکز', search='مدد تلاش کریں، جیسے ادھار، بارکوڈ، پرنٹر', none='کوئی موضوع نہیں ملا۔ کوئی اور لفظ لکھیں، یا واٹس ایپ پر پوچھیں:',
            pop='زیادہ دیکھے گئے:', start_h='نئے ہیں؟ ان 3 قدموں سے شروع کریں', start_p='زیادہ تر دکانیں پہلے ہی گھنٹے میں سیل شروع کر دیتی ہیں۔',
            topics_h='موضوع کے حساب سے مدد', topics_p='مختصر گائیڈز، ہر اہم قدم کی تصویر کے ساتھ۔ ہر کاروبار کے لیے یہی طریقہ ہے۔',
            arts='%d گائیڈز', band_h='ابھی بھی مدد چاہیے؟', band_p='ساہیوال میں ہماری ٹیم واٹس ایپ اور فون پر اردو یا انگریزی میں جواب دیتی ہے، اور ایپ کے اندر سپورٹ ٹکٹ سے بھی۔',
            wa='واٹس ایپ پر پوچھیں', call='کال 0315 1777384', faq_h='عام سوالات', where='کہاں ملے گا:', mins='%d منٹ', plan='پلان:',
            all_plans='ہر پلان', pro='Pro اور Enterprise', ent='Enterprise', dev='ونڈوز، اینڈرائیڈ اور ویب', steps_h='قدم', in_topic='اس موضوع میں',
            all_t='مدد کے سب موضوع', tips_h='یہ بھی جان لیں', can_h='آپ اور کیا کر سکتے ہیں', prev='پچھلا', next='اگلا', help_h='جواب نہیں ملا؟',
            help_p='ہمیں واٹس ایپ پر پیغام بھیجیں۔ ہم اردو یا انگریزی میں جواب دیتے ہیں۔', zoom='بڑی تصویر کھولیں',
            rv='یہ گائیڈ UpTrendPos ایپ (ورژن 1.3) دیکھ کر لکھی گئی اور UpTrendPos ٹیم نے چیک کی۔ اپ ڈیٹ: %s۔' % UPDATED[1],
            seo_t='UpTrendPos مدد کا مرکز: POS سافٹ ویئر یوزر گائیڈ | UpTrendPos',
            seo_d='UpTrendPos مدد کا مرکز: سیل، ادھار، اسٹاک، خریداری، بارکوڈ، حسابات، عملہ، FBR، پرنٹنگ اور سیٹنگز کی مرحلہ وار گائیڈز، تصویروں کے ساتھ۔',
            seo_k='POS سافٹ ویئر یوزر گائیڈ, POS سافٹ ویئر کیسے چلائیں, UpTrendPos مدد, POS سافٹ ویئر سیکھیں',
            h1='UpTrendPos <em>مدد کا مرکز</em>', sub='UpTrendPos POS سافٹ ویئر کی ہر اسکرین کی مرحلہ وار گائیڈز، تصویروں کے ساتھ، ونڈوز، اینڈرائیڈ اور ویب پر۔'),
}


def bdi(s):
    """Urdu: wrap Latin runs (numbers, English words) outside tags in <bdi> so they read left to right."""
    parts = re.split(r'(<[^>]+>)', s)
    inside = 0
    for i, p in enumerate(parts):
        if p.startswith('<'):
            if re.match(r'<(bdi|kbd)\b', p):
                inside += 1
            elif re.match(r'</(bdi|kbd)>', p):
                inside -= 1
            continue
        if not inside:
            parts[i] = re.sub(r'(?<![\w.<])([A-Za-z0-9][A-Za-z0-9 ,.:;/+%&\'’–-]*[A-Za-z0-9+%)]|[A-Za-z0-9])(?![\w])', r'<bdi>\1</bdi>', p)
    return ''.join(parts)


def mk(s, lang):
    s = re.sub(r'\[\[(.+?)\]\]', (lambda m: '<strong>%s</strong>' % m.group(1)) if lang == 'en' else (lambda m: '<strong><bdi>%s</bdi></strong>' % m.group(1)), s)
    return s if lang == 'en' else bdi(s)


def url(lang, slug=None):
    base = U + ('/' if lang == 'en' else '/ur/') + HUB + '/'
    return base + (slug + '/' if slug else '')


def cat(cid):
    return next(c for c in CATS if c['id'] == cid)


def icon(c, size=22):
    return '<svg width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % (size, size, c['ic'])


def tag(plan, lang):
    if not plan:
        return ''
    return '<span class="hc-tag%s">%s</span>' % (' ent' if plan == 'Enterprise' else '', plan)


def root(lang, extra, seo):
    cls = 'utp utp-hc %s' % extra + ('' if lang == 'en' else ' utp-urdu')
    attrs = '' if lang == 'en' else ' dir="rtl" lang="ur"'
    return '<div class="%s" id="utp-help"%s data-seo-title="%s" data-seo-desc="%s" data-seo-kw="%s" data-seo-robots="index">' % (
        cls, attrs, H.escape(seo[0], quote=True), H.escape(seo[1], quote=True), H.escape(seo[2], quote=True))


LB = '\n  <div class="hc-lb" data-hc-lb hidden><span aria-hidden="true">&times;</span><img alt=""></div>'


def hub(lang):
    t = T[lang]
    by = {c['id']: [r for r in INDEX if r[1] == c['id']] for c in CATS}
    title = {r[0]: (r[3] if lang == 'en' else r[4]) for r in INDEX}
    pop = ''.join('<li><a href="%s">%s</a></li>' % (url(lang, s), H.escape(title[s])) for s in POPULAR)
    start = ''.join('<li><a href="%s"><strong>%s</strong><span>%s</span></a></li>' % (url(lang, s), H.escape(a), mk(H.escape(b), lang))
                    for s, (a, b) in zip(START, START_TXT[lang]))
    cats = ''
    for c in CATS:
        nm, ds = c[lang]
        items = ''.join('<li><a href="%s" data-k="%s">%s%s</a></li>' % (url(lang, r[0]), H.escape(r[5] + ' ' + r[3], quote=True), H.escape(r[3] if lang == 'en' else r[4]), tag(r[2], lang))
                        for r in by[c['id']])
        cats += ('\n        <section class="hc-cat" id="hc-%s" style="--hc-c:%s" aria-labelledby="hc-%s-h">'
                 '<div class="hc-cat-h"><span class="hc-ic">%s</span><div><h2 id="hc-%s-h">%s</h2><small>%s</small></div></div>'
                 '<p>%s</p><ul class="hc-list">%s</ul></section>') % (c['id'], c['c'], c['id'], icon(c), c['id'], H.escape(nm), mk(t['arts'] % len(by[c['id']]), lang), mk(H.escape(ds), lang), items)
    faq = ''.join('\n          <details%s>\n            <summary>%s</summary>\n            <p>%s</p>\n          </details>'
                  % (' open' if i == 0 else '', mk(H.escape(q[0] if lang == 'en' else q[1]), lang), q[2] if lang == 'en' else bdi(q[3])) for i, q in enumerate(FAQ))
    home = U + ('/' if lang == 'en' else '/ur/')
    return root(lang, 'utp-hc-hub', (t['seo_t'], t['seo_d'], t['seo_k'])) + '''

  <section class="hc-hero" aria-labelledby="utp-h1">
    <div class="utp-wrap">
      <nav class="utp-crumb" aria-label="Breadcrumb"><ol><li><a href="%(home)s">%(h)s</a></li><li><span aria-current="page">%(hc)s</span></li></ol></nav>
      <p class="hc-kick">%(kick)s</p>
      <h1 id="utp-h1">%(h1)s</h1>
      <p class="hc-sub">%(sub)s</p>
      <label class="hc-search">%(sico)s<input type="search" placeholder="%(sp)s" aria-label="%(sp)s" data-hc-search autocomplete="off"><kbd>/</kbd></label>
      <div class="hc-results" data-hc-results data-none="%(none)s" hidden></div>
      <ul class="hc-pop"><li><span>%(popl)s</span></li>%(pop)s</ul>
    </div>
  </section>

  <section class="hc-sec" aria-labelledby="hc-start-h">
    <div class="utp-wrap">
      <div class="hc-h"><h2 id="hc-start-h">%(sh)s</h2><p>%(spp)s</p></div>
      <ol class="hc-start">%(start)s</ol>
    </div>
  </section>

  <section class="hc-sec hc-alt" aria-labelledby="hc-topics-h">
    <div class="utp-wrap">
      <div class="hc-h"><h2 id="hc-topics-h">%(th)s</h2><p>%(tp)s</p></div>
      <div class="hc-cats">%(cats)s
      </div>
    </div>
  </section>

  <section class="hc-sec" aria-labelledby="hc-faq-h">
    <div class="utp-wrap">
      <div class="hc-band">
        <div><h2>%(bh)s</h2><p>%(bp)s</p></div>
        <div class="hc-acts"><a class="utp-btn utp-btn-primary" href="%(wa)s" target="_blank" rel="noopener" data-hc-wa data-track="help_hub_whatsapp">%(wat)s</a><a class="utp-btn utp-btn-ghost" href="tel:+923151777384">%(call)s</a></div>
      </div>
      <div class="hc-h hc-mt"><h2 id="hc-faq-h">%(fh)s</h2></div>
      <div class="hc-faq utp-faq-list">%(faq)s
      </div>
      <p class="hc-rv">%(rv)s</p>
    </div>
  </section>
</div>
''' % dict(home=home, h=t['home'], hc=t['hc'], kick=t['kick'], h1=t['h1'], sub=mk(t['sub'], lang), sico=SEARCH, sp=H.escape(t['search'], quote=True),
           none=H.escape(t['none'], quote=True), popl=t['pop'], pop=pop, sh=mk(t['start_h'], lang), spp=mk(t['start_p'], lang), start=start,
           th=t['topics_h'], tp=t['topics_p'], cats=cats, bh=t['band_h'], bp=t['band_p'], wa=WA[lang], wat=t['wa'], call=mk(t['call'], lang),
           fh=t['faq_h'], faq=faq, rv=mk(t['rv'], lang))


def article(slug, lang):
    from help_shotlist import STEPS
    t = T[lang]
    row = next(r for r in INDEX if r[0] == slug)
    a = ARTS[slug][lang]
    c = cat(row[1])
    sibs = [r for r in INDEX if r[1] == row[1]]
    order = [r[0] for r in INDEX]
    i = order.index(slug)
    title = lambda r: r[3] if lang == 'en' else r[4]  # noqa: E731
    shots = {(s['n'] if isinstance(s, dict) else s[0]): s for s in STEPS.get(slug, [])}
    steps, toc = '', ''
    for n, (st, tx, cap) in enumerate(a['steps'], 1):
        sid = 'step-%d' % n
        fig = ''
        if n in shots and cap:
            name = 'uptrendpos-help-%s-%d.webp' % (slug, n)
            w, hh = SIZES[name]
            src = IMG % (slug, n)
            fig = ('<figure class="ga-shot"><a href="%s" data-hc-zoom aria-label="%s" target="_blank" rel="noopener"><img src="%s" width="%d" height="%d" loading="%s" decoding="async" alt="%s"><span class="ga-zi" aria-hidden="true">%s</span></a><figcaption>%s</figcaption></figure>'
                   % (src, H.escape(t['zoom'], quote=True), src, w, hh, 'eager' if n == 1 else 'lazy', H.escape(re.sub(r'<[^>]+>', '', ARTS[slug]['en']['steps'][n - 1][2]), quote=True), ZOOM, mk(H.escape(cap), lang)))
        steps += '\n          <li class="ga-step"><span class="ga-n" aria-hidden="true">%d</span><h2 id="%s">%s</h2><p>%s</p>%s</li>' % (n, sid, mk(H.escape(st), lang), mk(tx, lang), fig)
        toc += '<li><a href="#%s">%s</a></li>' % (sid, mk(H.escape(st), lang))
    side = ''.join('<li><a href="%s"%s>%s</a></li>' % (url(lang, r[0]), ' aria-current="page"' if r[0] == slug else '', H.escape(title(r))) for r in sibs)
    where = ''.join('<span><b>%s</b></span>' % H.escape(w) for w in a['where'])
    plan = {'': t['all_plans'], 'Pro+': t['pro'], 'Enterprise': t['ent']}[row[2]]
    meta = ('<li>%s %s</li><li>%s %s <strong>%s</strong></li><li>%s %s</li>'
            % (I_CLOCK, mk(t['mins'] % a['time'], lang), I_PLAN, t['plan'], mk(plan, lang), I_DEV, t['dev']))
    tips = ''.join('<li>%s</li>' % mk(x, lang) for x in a['tips'])
    can = ''.join('<li>%s</li>' % mk(H.escape(x), lang) for x in a['can'])
    pn = ''
    if i > 0:
        p = INDEX[i - 1]
        pn += '<a class="pv" href="%s"><small>%s</small><strong>%s</strong></a>' % (url(lang, p[0]), t['prev'], H.escape(title(p)))
    if i < len(INDEX) - 1:
        nx = INDEX[i + 1]
        pn += '<a class="nx" href="%s"><small>%s</small><strong>%s</strong></a>' % (url(lang, nx[0]), t['next'], H.escape(title(nx)))
    home = U + ('/' if lang == 'en' else '/ur/')
    cname = c[lang][0]
    return root(lang, 'utp-ga', (a['seo'], a['desc'], a['kw'])) + '''

  <section class="ga-top" style="--hc-c:%(cc)s" aria-labelledby="utp-h1">
    <div class="utp-wrap">
      <nav class="utp-crumb" aria-label="Breadcrumb"><ol><li><a href="%(home)s">%(h)s</a></li><li><a href="%(hub)s">%(hc)s</a></li><li><a href="%(hub)s#hc-%(cid)s">%(cn)s</a></li><li><span aria-current="page">%(st)s</span></li></ol></nav>
      <p class="ga-pill"><i>%(ic)s</i>%(cn)s</p>
      <h1 id="utp-h1">%(h1)s</h1>
      <p class="ga-intro">%(intro)s</p>
      <ul class="ga-meta">%(meta)s</ul>
    </div>
  </section>

  <section class="ga-body">
    <div class="utp-wrap">
      <div class="ga-grid">
        <details class="ga-side" open><summary>%(cn)s · %(it)s</summary><ul>%(side)s</ul><p class="ga-all"><a href="%(hub)s">%(allt)s</a></p></details>
        <article class="ga-art">
          <p class="ga-where"><strong>%(wl)s</strong>%(where)s</p>
          <ol class="ga-steps">%(steps)s
          </ol>
          <aside class="ga-note"><i>%(bulb)s</i><div><h2>%(th)s</h2><ul>%(tips)s</ul></div></aside>
          <section class="ga-can"><h2>%(ch)s</h2><ul class="ga-ticks">%(can)s</ul></section>%(used)s
          <nav class="ga-pn" aria-label="%(pnl)s">%(pn)s</nav>
          <div class="ga-help"><div><strong>%(hh)s</strong><p>%(hp)s</p></div><a class="utp-btn utp-btn-primary" href="%(wa)s" target="_blank" rel="noopener" data-track="help_topic_whatsapp">%(wat)s</a></div>
          <p class="ga-rv">%(rv)s</p>
        </article>
        <nav class="ga-toc" aria-label="%(sh)s"><p>%(sh)s</p><ol>%(toc)s</ol></nav>
      </div>
    </div>
  </section>%(lb)s
</div>
''' % dict(cc=c['c'], home=home, h=t['home'], hub=url(lang), hc=t['hc'], cid=c['id'], cn=H.escape(cname), st=H.escape(title(row)), ic=icon(c, 14),
           h1=mk(H.escape(a['h1']), lang), intro=mk(a['intro'], lang), meta=meta, it=t['in_topic'], side=side, allt=t['all_t'], wl=t['where'],
           where=where, steps=steps, bulb=I_BULB, th=t['tips_h'], tips=tips, ch=t['can_h'], can=can, pnl=t['next'], pn=pn, hh=t['help_h'],
           hp=t['help_p'], wa=WA[lang], wat=t['wa'], rv=mk(t['rv'], lang), sh=t['steps_h'], toc=toc, lb=LB, used=used_by(slug, lang))


def check(html):
    bad = re.findall(r'<script|<style|<!--|<iframe|<form|<object|<embed|javascript:|\son[a-z]+\s*=', html, re.I)
    assert not bad, bad
    assert html.startswith('<div class="utp') and 'data-seo-title="' in html and len(html) < 400000
    assert not re.search(r'(17,500|7,500|12,500|30,000|35,000|25,000)', html)


def write(path, html):
    check(html)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(html)
    words = len(re.sub(r'<[^>]+>', ' ', html).split())
    print('%-60s %6d bytes %5d words %2d img' % (path.replace(ASSETS + '/', ''), len(html), words, html.count('<img')))


if __name__ == '__main__':
    want = sys.argv[1:]
    for lang in ('en', 'ur'):
        if not want:
            write(ASSETS + ('/' if lang == 'en' else '/ur/') + HUB + '.html', hub(lang))
        for slug in ARTS:
            if want and slug not in want:
                continue
            write(ASSETS + ('/guide/' if lang == 'en' else '/ur/guide/') + slug + '.html', article(slug, lang))
