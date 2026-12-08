# -*- coding: utf-8 -*-
"""8 Dec 2026 (Abdul): pricing page EN + UR say that every plan can be bought on easy installments
(monthly plans: setup fee in 2 equal installments; one-time license: price in 4 equal installments).
Installment AMOUNTS never go on the website: WhatsApp "Ask about installments" only.
Edits the live asset pages in place (pages/pos-software-pricing.html, pages/ur/pos-software-pricing.html). Idempotent."""
import re

A = '/home/claude/assets/pages/'
WA_EN = 'https://wa.me/923192223292?text=Hi%2C%20I%20want%20to%20buy%20UpTrendPos%20on%20installments.%20Please%20share%20the%20installment%20plan.'
WA_UR = 'https://wa.me/923192223292?text=Assalam%20o%20Alaikum%2C%20mujhe%20UpTrendPos%20qiston%20par%20lena%20hai.%20Qiston%20ka%20plan%20batayein.'
I_CAL = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M8 14h3M8 17h6"/></svg>'
I_KEY = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="7.5" cy="15.5" r="4.5"/><path d="M10.7 12.3 20 3M17 6l3 3M14.5 8.5l2 2"/></svg>'
I_DOC = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/></svg>'


def section(en):
    if en:
        eb, h2, p = 'Easy installments', 'Buy POS software on easy installments', 'Cannot pay the full amount at once? Every UpTrendPos plan can be bought on installments, so you start billing now and pay step by step.'
        cards = [(I_CAL, 'b', 'Monthly plans', 'Pay the one-time setup and training fee in 2 equal installments. Your monthly or yearly plan fee stays the same.'),
                 (I_KEY, 'y', 'One-time license', 'Pay the one-time license price in 4 equal installments and own UpTrendPos with no monthly fee.'),
                 (I_DOC, 'g', 'Clear written plan', 'The amount and date of every installment are written in a short agreement before setup, so you always know what is due.')]
        b1, b2, foot = 'Ask about installments', 'See the plans', 'Installment amounts are shared on WhatsApp or a call, for your plan and your business.'
        wa = WA_EN
    else:
        eb, h2, p = 'آسان قسطیں', 'POS سافٹ ویئر آسان قسطوں پر خریدیں', 'پوری رقم ایک ساتھ نہیں دے سکتے؟ UpTrendPos کا ہر پلان قسطوں پر مل سکتا ہے، تاکہ آپ آج ہی بلنگ شروع کریں اور رقم آہستہ آہستہ ادا کریں۔'
        cards = [(I_CAL, 'b', 'ماہانہ پلان', 'ایک بار کی سیٹ اپ اور ٹریننگ فیس <bdi>2</bdi> برابر قسطوں میں ادا کریں۔ آپ کی ماہانہ یا سالانہ پلان فیس وہی رہتی ہے۔'),
                 (I_KEY, 'y', 'ون ٹائم لائسنس', 'ون ٹائم لائسنس کی قیمت <bdi>4</bdi> برابر قسطوں میں ادا کریں اور بغیر ماہانہ فیس کے UpTrendPos کے مالک بنیں۔'),
                 (I_DOC, 'g', 'واضح تحریری پلان', 'ہر قسط کی رقم اور تاریخ سیٹ اپ سے پہلے ایک مختصر معاہدے میں لکھ دی جاتی ہے، تاکہ آپ کو ہمیشہ پتا ہو کہ کب کتنا دینا ہے۔')]
        b1, b2, foot = 'قسطوں کے بارے میں پوچھیں', 'پلان دیکھیں', 'قسطوں کی رقم واٹس ایپ یا کال پر آپ کے پلان اور کاروبار کے حساب سے بتائی جاتی ہے۔'
        wa = WA_UR
    cg = ''.join('\n        <div class="utp-fcard">\n          <div class="utp-ico sm %s">%s</div>\n          <h3>%s</h3>\n          <p>%s</p>\n        </div>' % (c, ic, t, d) for ic, c, t, d in cards)
    return ('<section class="utp-sec utp-alt" id="utp-installments" aria-labelledby="utp-qist-title">\n    <div class="utp-wrap">\n      <div class="utp-head">\n'
            '        <span class="utp-eyebrow">%s</span>\n        <h2 id="utp-qist-title">%s</h2>\n        <p>%s</p>\n      </div>\n      <div class="utp-fgrid c3">%s\n      </div>\n'
            '      <div class="utp-cta utp-cta-center">\n        <a class="utp-btn utp-btn-primary" href="%s" target="_blank" rel="noopener" data-track="pricing_installments_whatsapp">%s</a>\n'
            '        <a class="utp-btn utp-btn-ghost" href="#utp-plans" data-track="pricing_installments_plans">%s</a>\n      </div>\n'
            '      <p class="utp-plans-foot">%s</p>\n    </div>\n  </section>\n\n  ') % (eb, h2, p, cg, wa, b1, b2, foot)


def faq(en):
    if en:
        return ('<details>\n          <summary>Can I buy UpTrendPos on installments?</summary>\n          <p>Yes. On monthly plans the one-time setup and training fee can be paid in 2 equal installments, '
                'and a one-time license can be paid in 4 equal installments. <a href="%s" target="_blank" rel="noopener" data-track="pricing_faq_installments">Message us on WhatsApp</a> and we will share the installment plan for your shop.</p>\n        </details>\n        ' % WA_EN)
    return ('<details>\n<summary>کیا میں UpTrendPos قسطوں پر خرید سکتا ہوں؟</summary>\n<p>جی ہاں۔ ماہانہ پلانز پر ایک بار کی سیٹ اپ اور ٹریننگ فیس <bdi>2</bdi> برابر قسطوں میں، '
            'اور ون ٹائم لائسنس <bdi>4</bdi> برابر قسطوں میں ادا ہو سکتا ہے۔ <a data-track="pricing_faq_installments" href="%s" rel="noopener" target="_blank">واٹس ایپ پر پیغام بھیجیں</a>، ہم آپ کی دکان کے لیے قسطوں کا پلان بتا دیں گے۔</p>\n</details>\n' % WA_UR)


def edit(path, en):
    s = open(path, encoding='utf-8').read()
    if 'id="utp-installments"' in s:
        print('already', path); return
    n0 = len(s)
    # 1) new section right after the one-time license section
    m = re.search(r'(<section[^>]*id="utp-one-time".*?</section>\s*)', s, re.S)
    assert m, 'one-time section'
    s = s[:m.end()] + section(en) + s[m.end():]
    # 2) FAQ after "pay once"
    key = '<summary>Can I pay once instead of every month?</summary>' if en else '<summary>کیا میں ہر مہینے کے بجائے ایک ہی بار ادائیگی کر سکتا ہوں؟</summary>'
    i = s.index(key); j = s.index('</details>', i) + len('</details>')
    s = s[:j] + ('\n        ' if en else '\n') + faq(en).rstrip() + s[j:]
    # 3) plans foot + one-time foot
    if en:
        s = s.replace('applies to paid plans. <a href="https://wa.me/923192223292?text=Hi%2C%20please%20tell%20me%20the%20setup%20fee%20for%20UpTrendPos" target="_blank" rel="noopener" data-track="pricing_setup_fee">Contact us for the amount</a>.</p>',
                      'applies to paid plans. <a href="https://wa.me/923192223292?text=Hi%2C%20please%20tell%20me%20the%20setup%20fee%20for%20UpTrendPos" target="_blank" rel="noopener" data-track="pricing_setup_fee">Contact us for the amount</a>. Want to pay it in installments? <a href="#utp-installments" data-track="pricing_plans_installments">See easy installments</a>.</p>', 1)
        s = s.replace('One-time license prices are shared on WhatsApp or a call. Computers', 'One-time license prices are shared on WhatsApp or a call. A license can also be paid in 4 equal installments. Computers', 1)
        s = s.replace('or buy a one-time license. 7-day free trial."', 'or a one-time license. Easy installments available. 7-day free trial."', 1)
        s = s.replace('data-seo-kw="POS software pricing, POS software price in Pakistan, POS system cost, UpTrendPos plans"',
                      'data-seo-kw="POS software pricing, POS software price in Pakistan, POS system cost, POS software on installments, UpTrendPos plans"', 1)
    else:
        s = re.sub(r'(<p class="utp-plans-foot">POS سافٹ ویئر کی تمام قیمتیں.*?</a>)(۔?)(</p>)',
                   lambda m: m.group(1) + m.group(2) + ' قسطوں میں ادا کرنا چاہتے ہیں؟ <a data-track="pricing_plans_installments" href="#utp-installments">آسان قسطیں دیکھیں</a>۔' + m.group(3), s, count=1, flags=re.S)
        s = s.replace('ون ٹائم لائسنس کی قیمت واٹس ایپ یا کال پر بتائی جاتی ہے۔ کمپیوٹر', 'ون ٹائم لائسنس کی قیمت واٹس ایپ یا کال پر بتائی جاتی ہے۔ لائسنس <bdi>4</bdi> برابر قسطوں میں بھی ادا ہو سکتا ہے۔ کمپیوٹر', 1)
        s = s.replace('یا ون ٹائم لائسنس خریدیں۔ 7 دن کی مفت آزمائش۔"', 'یا ون ٹائم لائسنس۔ آسان قسطیں دستیاب ہیں۔ 7 دن کی مفت آزمائش۔"', 1)
        s = s.replace('POS سسٹم کا خرچ, UpTrendPos پلان"', 'POS سسٹم کا خرچ, قسطوں پر POS سافٹ ویئر, UpTrendPos پلان"', 1)
    for needle in ('id="utp-installments"', 'utp-qist-title', 'pricing_faq_installments', 'pricing_plans_installments'):
        assert needle in s, (path, needle)
    assert not re.search(r'17,500|7,500|12,500|30,000|35,000|25,000', s), 'installment amount leaked'
    open(path, 'w', encoding='utf-8').write(s)
    print('ok', path, n0, '->', len(s))


edit(A + 'pos-software-pricing.html', True)
edit(A + 'ur/pos-software-pricing.html', False)
