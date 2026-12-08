# -*- coding: utf-8 -*-
"""Builds the UpTrendPos user guide (Abdul, 8 Dec 2026): /pos-software-guide/ (EN) and its Urdu twin /ur/pos-software-guide/.
ElOERP-style documentation: sticky side contents with search, one section per module with key steps, key points and
cleaned app screenshots (brand / customer names replaced, see docs_work/tools/shots.py). Interactions (search, active
section, mobile contents, image zoom) live in Site Kit 1.8.9 utp.js (#utp-guide). Content: content.py.
Output: assets repo pages/pos-software-guide.html and pages/ur/pos-software-guide.html."""
import html as H
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import PARTS, S, FAQ, QUICK  # noqa: E402
from PIL import Image  # noqa: E402
SHOTS = '/home/claude/docs_work/shots/uptrendpos-guide-%s.webp'

U = 'https://uptrendpos.com'
IMG = U + '/wp-content/uploads/uptrendpos-guide-%s.webp'
OUT_EN = '/home/claude/assets/pages/pos-software-guide.html'
OUT_UR = '/home/claude/assets/pages/ur/pos-software-guide.html'
UPDATED = ('8 December 2026', '2026-12-08', '8 دسمبر 2026')
WA_EN = 'https://wa.me/923192223292?text=Hi%2C%20I%20need%20help%20with%20UpTrendPos.%20My%20question%3A%20'
WA_UR = 'https://wa.me/923192223292?text=Assalam%20o%20Alaikum%2C%20mujhe%20UpTrendPos%20mein%20madad%20chahiye.%20Sawal%3A%20'
SEARCH_ICO = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'
ZOOM_ICO = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/></svg>'


def bdi(s):
    """Urdu pages: wrap Latin numbers in <bdi> outside of tags (same rule as ur_tool.py)."""
    parts = re.split(r'(<[^>]+>)', s)
    for i, p in enumerate(parts):
        if not p.startswith('<'):
            parts[i] = re.sub(r'(?<![\w.<])(\d[\d,.:/+%-]*\d|\d)(?![\w])', r'<bdi>\1</bdi>', p)
    return ''.join(parts)


def T(lang):
    en = lang == 'en'
    return dict(
        crumb_home='Home' if en else 'ہوم',
        crumb='User Guide' if en else 'یوزر گائیڈ',
        kicker='Help centre' if en else 'مدد کا مرکز',
        h1=('UpTrendPos <span class="utp-hl">user guide</span>' if en else 'UpTrendPos <span class="utp-hl">یوزر گائیڈ</span>'),
        lead=('How to use UpTrendPos POS software, screen by screen, in plain words. The same steps work for every business, on Windows, Android and the web. Each section shows where to find the screen, the key steps and what it can do.'
              if en else 'UpTrendPos POS سافٹ ویئر استعمال کرنے کا طریقہ، اسکرین بہ اسکرین، آسان الفاظ میں۔ یہی طریقہ ہر کاروبار کے لیے ونڈوز، اینڈرائیڈ اور ویب پر چلتا ہے۔ ہر حصہ بتاتا ہے کہ اسکرین کہاں ملے گی، اہم قدم کیا ہیں اور یہ کیا کر سکتی ہے۔'),
        meta=[('Updated', UPDATED[0]), ('App', 'UpTrendPos 1.3'), ('Works on', 'Windows, Android, Web')] if en else
             [('اپڈیٹ', UPDATED[2]), ('ایپ', 'UpTrendPos 1.3'), ('چلتا ہے', 'ونڈوز، اینڈرائیڈ، ویب')],
        search='Search the guide, e.g. udhaar, barcode, letterhead' if en else 'گائیڈ میں تلاش کریں، جیسے ادھار، بارکوڈ، لیٹر ہیڈ',
        toc_h='Guide contents' if en else 'گائیڈ کے حصے',
        none='Nothing found. Try another word, or ask us on WhatsApp.' if en else 'کچھ نہیں ملا۔ کوئی اور لفظ آزمائیں، یا واٹس ایپ پر پوچھیں۔',
        help_h='Need help?' if en else 'مدد چاہیے؟',
        help_p='Our team answers in Urdu or English.' if en else 'ہماری ٹیم اردو یا انگریزی میں جواب دیتی ہے۔',
        wa='WhatsApp 0319 2223292' if en else 'واٹس ایپ 0319 2223292',
        call='Call 0315 1777384' if en else 'کال 0315 1777384',
        quick_h='Start here: your first day in 6 steps' if en else 'یہاں سے شروع کریں: پہلا دن 6 قدم میں',
        where='Where' if en else 'کہاں',
        how='How to' if en else 'طریقہ',
        can='What you can do' if en else 'آپ کیا کر سکتے ہیں',
        zoom='Open the full-size screenshot' if en else 'پوری تصویر کھولیں',
        plan_note='Needs the Pro or Enterprise plan' if en else 'Pro یا Enterprise پلان میں',
        ent_note='Needs the Enterprise plan' if en else 'Enterprise پلان میں',
        faq_h='Questions about using UpTrendPos' if en else 'UpTrendPos استعمال کرنے کے بارے میں سوال',
        end_h='Still stuck on a screen?' if en else 'کسی اسکرین پر اٹک گئے؟',
        end_p=('Send us a screenshot on WhatsApp and we will tell you the next step. You can also start a 7-day free trial and try every screen yourself.'
               if en else 'واٹس ایپ پر اسکرین شاٹ بھیجیں، ہم آپ کو اگلا قدم بتائیں گے۔ آپ 7 دن کی مفت آزمائش شروع کر کے ہر اسکرین خود بھی آزما سکتے ہیں۔'),
        btn_wa='Ask on WhatsApp' if en else 'واٹس ایپ پر پوچھیں',
        btn_trial='Start 7-day free trial' if en else '7 دن مفت آزمائیں',
        read='Read also' if en else 'یہ بھی پڑھیں',
        chips=[('pos-software-features', 'All features'), ('pos-software-pricing', 'Plans and pricing'), ('download-pos-software', 'Download the app'), ('support', 'Support')] if en else
              [('pos-software-features', 'تمام فیچرز'), ('pos-software-pricing', 'پلان اور قیمتیں'), ('download-pos-software', 'ایپ ڈاؤن لوڈ'), ('support', 'سپورٹ')],
        reviewed=('Written from the live app screens and reviewed by the <strong>UpTrendPos team</strong> in Sahiwal, Pakistan. Last updated <time datetime="%s">%s</time>. Screens can change a little with updates. Something not clear? <a href="%s/contact-us/" data-track="reviewed_contact">Ask us</a>.' % (UPDATED[1], UPDATED[0], U)
                  if en else 'یہ گائیڈ ایپ کی اصل اسکرینوں سے لکھی گئی اور ساہیوال، پاکستان میں <strong>UpTrendPos ٹیم</strong> نے دیکھی ہے۔ آخری اپڈیٹ <time datetime="%s">%s</time>۔ اپڈیٹس کے ساتھ اسکرینیں تھوڑی بدل سکتی ہیں۔ کچھ واضح نہیں؟ <a href="%s/contact-us/" data-track="reviewed_contact">ہم سے پوچھیں</a>۔' % (UPDATED[1], UPDATED[2], U)),
        rv_list=['Real app screens', 'Plain words', 'Help on WhatsApp'] if en else ['ایپ کی اصل اسکرینیں', 'آسان الفاظ', 'واٹس ایپ پر مدد'],
        seo_title='POS Software User Guide: How to Use UpTrendPos | UpTrendPos' if en else 'POS سافٹ ویئر یوزر گائیڈ: UpTrendPos کیسے استعمال کریں | UpTrendPos',
        seo_desc=('Step-by-step UpTrendPos POS software guide with app screenshots: sales, udhaar, stock, purchases, barcodes, accounts, staff, FBR, bill design and settings.'
                  if en else 'تصویروں کے ساتھ UpTrendPos POS سافٹ ویئر کی گائیڈ: سیل، ادھار، اسٹاک، خریداری، بارکوڈ، حسابات، عملہ، FBR، بل کا ڈیزائن اور سیٹنگز۔'),
        seo_kw=('POS software user guide, how to use POS software, UpTrendPos guide, POS software tutorial'
                if en else 'POS سافٹ ویئر گائیڈ, POS سافٹ ویئر کیسے استعمال کریں, UpTrendPos گائیڈ, اردو POS گائیڈ'),
    )


def page(lang):
    en = lang == 'en'
    t = T(lang)
    L = (lambda s: s) if en else bdi
    pi = 1 if en else 2
    toc, body = '', ''
    n = 0
    for pid, pen, pur in PARTS:
        secs = [s for s in S if s['part'] == pid]
        items = ''
        for s in secs:
            n += 1
            s['_n'] = n
            items += '<li><a href="#%s"><span class="gd-n">%d</span>%s</a></li>' % (s['id'], n, H.escape(s[lang]['t']))
        toc += '<li class="gd-part"><p>%s</p><ol>%s</ol></li>' % (H.escape(pen if en else pur), items)
    for pid, pen, pur in PARTS:
        body += '\n        <h2 class="gd-part-h" id="gd-part-%s">%s</h2>' % (pid, H.escape(pen if en else pur))
        for s in [x for x in S if x['part'] == pid]:
            c = s[lang]
            tag = ''
            if s['plan']:
                tag = ' <em class="utp-ptag" title="%s">%s</em>' % (t['plan_note'] if s['plan'] == 'Pro+' else t['ent_note'], s['plan'] if en else '<bdi>%s</bdi>' % s['plan'])
            shots = ''
            for (name, w, h, cen, cur) in s['shots']:
                cap = cen if en else cur
                if os.path.exists(SHOTS % name):
                    w, h = Image.open(SHOTS % name).size
                src = IMG % name
                shots += ('<figure class="gd-shot"><a href="%s" class="gd-zoom" data-gd-zoom aria-label="%s" target="_blank" rel="noopener">'
                          '<span class="gd-bar" aria-hidden="true"><i></i><i></i><i></i></span>'
                          '<img src="%s" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"><span class="gd-zi" aria-hidden="true">%s</span></a>'
                          '<figcaption>%s</figcaption></figure>' % (src, t['zoom'], src, w, h, H.escape(cap if en else re.sub('<[^>]+>', '', cap), quote=True), ZOOM_ICO, L(H.escape(cap))))
            steps = ''.join('<li>%s</li>' % L(x) for x in c['steps'])
            pts = ''.join('<li>%s</li>' % L(H.escape(x)) for x in c['points'])
            body += ('\n        <section class="utp-doc-sec gd-sec" id="%s" aria-labelledby="%s-h">'
                     '\n          <h3 class="gd-h" id="%s-h"><span class="utp-doc-n">%d</span><span>%s%s</span></h3>'
                     '\n          <p class="gd-lead">%s</p>'
                     '\n          <p class="gd-where"><b>%s:</b> %s</p>'
                     '\n          <div class="gd-shots%s">%s</div>'
                     '\n          <div class="gd-cols"><div><h4>%s</h4><ol class="utp-doc-steps">%s</ol></div><div><h4>%s</h4><ul class="gd-points">%s</ul></div></div>'
                     '\n        </section>'
                     % (s['id'], s['id'], s['id'], s['_n'], H.escape(c['t']), tag, L(c['lead']), t['where'], L(H.escape(c['where'])),
                        ' is-many' if len(s['shots']) > 1 else '', shots, t['how'], steps, t['can'], pts))
    quick = ''.join('<li><a href="#%s">%s</a></li>' % (sid, L(H.escape(qe if en else qu))) for qe, qu, sid in QUICK)
    faq = ''.join('\n          <details%s>\n            <summary>%s</summary>\n            <p>%s</p>\n          </details>'
                  % (' open' if i == 0 else '', H.escape(q[0] if en else q[1]), q[2] if en else bdi(q[3])) for i, q in enumerate(FAQ))
    meta = ''.join('<li>%s: <strong>%s</strong></li>' % (H.escape(a), L(H.escape(b))) for a, b in t['meta'])
    chips = ''.join('<a href="%s/%s%s/" data-page="%s">%s</a>' % (U, '' if en else 'ur/', p, p, H.escape(lbl)) for p, lbl in t['chips'])
    rv = ''.join('<li>%s</li>' % x for x in t['rv_list'])
    wa = WA_EN if en else WA_UR
    root_attr = ('class="utp utp-legal utp-gd" id="utp-guide"' if en else 'class="utp utp-legal utp-gd utp-urdu" dir="rtl" id="utp-guide" lang="ur"')
    home = U + '/' if en else U + '/ur/'
    trial = U + '/download-pos-software/' if en else U + '/ur/download-pos-software/'
    html = '''<div %(root)s data-seo-title="%(st)s" data-seo-desc="%(sd)s" data-seo-kw="%(sk)s" data-seo-robots="index">

  <style>@media (max-width:1024px){.utp.utp-gd .gd-sec,.utp.utp-gd .gd-part-h{scroll-margin-top:150px}}</style>
  <section class="utp-hero utp-hero-sm" aria-labelledby="utp-h1">
    <div class="utp-wrap">
      <nav class="utp-crumb" aria-label="Breadcrumb"><ol><li><a href="%(home)s">%(ch)s</a></li><li><span aria-current="page">%(cr)s</span></li></ol></nav>
      <p class="utp-kicker">%(kick)s</p>
      <h1 id="utp-h1">%(h1)s</h1>
      <p class="utp-lead">%(lead)s</p>
      <ul class="utp-doc-meta">%(meta)s</ul>
      <label class="gd-search"><span class="gd-si">%(sico)s</span><input type="search" placeholder="%(sp)s" aria-label="%(sp)s" data-gd-search autocomplete="off"></label>
    </div>
  </section>

  <section class="utp-sec utp-doc-wrap" aria-label="%(cr)s">
    <div class="utp-wrap utp-doc">
      <aside class="utp-toc gd-toc" aria-label="%(tocH)s">
        <button type="button" class="gd-toc-btn" data-gd-toc aria-expanded="false">%(tocH)s</button>
        <div class="gd-toc-in">
          <p class="utp-toc-h">%(tocH)s</p>
          <ol class="gd-toc-list">%(toc)s</ol>
          <p class="gd-none" hidden>%(none)s</p>
          <div class="utp-toc-help">
            <p><strong>%(hh)s</strong> %(hp)s</p>
            <a href="%(wa)s" target="_blank" rel="noopener" data-track="guide_toc_whatsapp">%(wat)s</a>
            <a href="tel:+923151777384">%(call)s</a>
          </div>
        </div>
      </aside>
      <div class="utp-doc-body gd-body">
        <div class="utp-short gd-quick">
          <p class="utp-short-h">%(qh)s</p>
          <ol class="utp-steps-sm">%(quick)s</ol>
        </div>%(body)s
        <section class="gd-faq" aria-labelledby="gd-faq-h">
          <h2 id="gd-faq-h">%(fh)s</h2>
          <div class="utp-faq-list">%(faq)s
          </div>
        </section>
        <div class="gd-end">
          <h2>%(eh)s</h2>
          <p>%(ep)s</p>
          <div class="utp-cta"><a class="utp-btn utp-btn-primary" href="%(wa)s" target="_blank" rel="noopener" data-track="guide_end_whatsapp">%(bwa)s</a><a class="utp-btn utp-btn-ghost" href="%(trial)s" data-page="download-pos-software" data-track="guide_end_trial">%(btr)s</a></div>
        </div>
        <div class="utp-doc-end">
          <p>%(rd)s:</p>
          <div class="utp-chips">%(chips)s</div>
        </div>
      </div>
    </div>
  </section>
  <div class="gd-lb" data-gd-lb hidden><button type="button" class="gd-lb-x" aria-label="Close">&times;</button><img alt=""></div>
  <section class="utp-rv-sec" aria-label="About this page">
    <div class="utp-wrap">
      <div class="utp-reviewed">
        <span class="rv-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7.5 3v5.5c0 4.5-3.2 8.2-7.5 9.5-4.3-1.3-7.5-5-7.5-9.5V6z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/></svg></span>
        <p class="rv-tx">%(rvt)s</p>
        <ul>%(rv)s</ul>
      </div>
    </div>
  </section>
</div>
''' % dict(root=root_attr, st=H.escape(t['seo_title'], quote=True), sd=H.escape(t['seo_desc'], quote=True), sk=H.escape(t['seo_kw'], quote=True),
           home=home, ch=t['crumb_home'], cr=t['crumb'], kick=t['kicker'], h1=t['h1'], lead=L(t['lead']), meta=meta, sico=SEARCH_ICO,
           sp=H.escape(t['search'], quote=True), tocH=t['toc_h'], toc=toc, none=t['none'], hh=t['help_h'], hp=t['help_p'], wa=wa,
           wat=L(t['wa']), call=L(t['call']), qh=L(t['quick_h']), quick=quick, body=body, fh=t['faq_h'], faq=faq, eh=t['end_h'],
           ep=L(t['end_p']), bwa=t['btn_wa'], trial=trial, btr=L(t['btn_trial']), rd=t['read'], chips=chips, rvt=t['reviewed'] if en else bdi(t['reviewed']), rv=rv)
    return html


if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT_UR), exist_ok=True)
    for lang, out in (('en', OUT_EN), ('ur', OUT_UR)):
        h = page(lang)
        open(out, 'w', encoding='utf-8').write(h)
        txt = re.sub(r'<[^>]+>', ' ', h)
        print(lang, out, len(h), 'bytes', len(txt.split()), 'words', h.count('<img'), 'images')
