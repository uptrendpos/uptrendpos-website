"""Jewellery page: "gold shop invoice on your letterhead" section right under the hero (Abdul, 16 Dec 2026).
Shows Abdul's colour letterhead print of a gold ring sale bill (A4) + his YouTube video
"Letter Heading Printing With Image" (https://youtu.be/eYeOgRIlZQw), English + Urdu (right-to-left).
Idempotent: replaces an existing #utp-letterhead section, otherwise inserts it after the hero.
python3 add_letterhead.py <assets pages dir>   (edits jewellery-shop-pos-software.html and ur/jewellery-shop-pos-software.html)
CSS: Site Kit 1.9.11 block "1.9.11 Letterhead invoice preview" (.utp-lh)."""
import re
import sys
import os

PAGES = sys.argv[1]
IMG = 'https://uptrendpos.com/wp-content/uploads/uptrendpos-jewellery-letterhead-invoice.webp'
YT = 'https://youtu.be/eYeOgRIlZQw'
WA_EN = 'https://wa.me/923192223292?text=Hi%2C%20I%20want%20a%20free%20demo%20of%20UpTrendPos%20for%20my%20jewellery%20shop'
WA_UR = 'https://wa.me/923192223292?text=Assalam%20o%20Alaikum%2C%20mujhe%20apni%20jewellery%20shop%20ke%20liye%20UpTrendPos%20ka%20free%20demo%20chahiye'

ICON = {  # small line icons, stroke = currentColor
    'karat': '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20"/><path d="M10 3 8 9l4 12 4-12-2-6"/>',
    'weight': '<path d="M6.5 8h11l3 12h-17z"/><circle cx="12" cy="5.5" r="2.5"/>',
    'rate': '<path d="M4 19V5"/><path d="M4 19h16"/><path d="m7 15 4-4 3 3 5-6"/>',
    'photo': '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-8 9"/>',
    'barcode': '<path d="M4 5v14"/><path d="M8 5v14"/><path d="M11 5v14"/><path d="M15 5v14"/><path d="M18 5v14"/><path d="M20.5 5v14"/>',
    'sign': '<path d="M3 20h18"/><path d="M5 16c3-7 5-9 6-7s-2 7 0 7 3-5 5-5 1 4 3 4"/>',
}
YT_SVG = ('<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" d="M8 5.5v13l11-6.5z"/></svg>')

T = {
    'en': dict(
        kicker='See it printed',
        h2='Gold shop invoice on your own letterhead, <span class="utp-hl">in full colour.</span>',
        lead='This is a gold ring sale bill from UpTrendPos, printed in colour on A4 with the letterhead header and footer. '
             'Karat, weight in grams and tola, rate per gram, the ring\'s picture and the amount in words all sit on one page your customer can keep.',
        alt='Gold shop sale invoice printed in colour on A4 letterhead: 21K gold ring, 2 g (0.171 tola), rate per gram, ring picture, barcode and amount in words',
        play='Watch: letterhead printing',
        cap='Sample bill on our demo letterhead. Your shop prints on its own letterhead, with its own logo and numbers.',
        points=[('karat', 'Karat and purity', '21K (875) on every line'),
                ('weight', 'Weight in grams and tola', '2 g (0.171 tola) on the bill'),
                ('rate', 'Rate per gram', 'Rate and GST % side by side'),
                ('photo', 'Picture of the piece', 'The ring\'s photo on the bill'),
                ('barcode', 'Barcode and amount in words', '"Rupees Seventy Thousand Only"'),
                ('sign', 'Signature lines', 'For the customer and the owner')],
        yt='Watch the video on YouTube', wa='Ask for a free demo', wa_url=WA_EN,
        aria='Gold shop invoice on letterhead'),
    'ur': dict(
        kicker='پرنٹ ہو کر دیکھیں',
        h2='گولڈ شاپ کا بل آپ کے اپنے لیٹر ہیڈ پر، <span class="utp-hl">مکمل رنگین پرنٹ میں۔</span>',
        lead='یہ UpTrendPos سے بنا سونے کی انگوٹھی کا سیل بل ہے، جو لیٹر ہیڈ کے اوپر اور نیچے والے حصے کے ساتھ A4 پر رنگین پرنٹ ہوا۔ '
             'قیراط، گرام اور تولہ میں وزن، فی گرام ریٹ، انگوٹھی کی تصویر اور رقم الفاظ میں، سب ایک ہی صفحے پر جو گاہک اپنے پاس رکھ سکتا ہے۔',
        alt='گولڈ شاپ کا سیل بل A4 لیٹر ہیڈ پر رنگین پرنٹ: 21K سونے کی انگوٹھی، 2 گرام (0.171 تولہ)، فی گرام ریٹ، انگوٹھی کی تصویر، بارکوڈ اور رقم الفاظ میں',
        play='ویڈیو: لیٹر ہیڈ پر پرنٹنگ',
        cap='یہ ہمارے ڈیمو لیٹر ہیڈ پر نمونے کا بل ہے۔ آپ کی دکان کا بل آپ کے اپنے لیٹر ہیڈ، لوگو اور نمبروں کے ساتھ پرنٹ ہوگا۔',
        points=[('karat', 'قیراط اور خالصیت', 'ہر لائن پر 21K (875)'),
                ('weight', 'گرام اور تولہ میں وزن', 'بل پر 2 گرام (0.171 تولہ)'),
                ('rate', 'فی گرام ریٹ', 'ریٹ اور GST % ساتھ ساتھ'),
                ('photo', 'زیور کی تصویر', 'بل پر ہی انگوٹھی کی تصویر'),
                ('barcode', 'بارکوڈ اور رقم الفاظ میں', 'ہر بل پر رقم الفاظ میں بھی'),
                ('sign', 'دستخط کی جگہ', 'گاہک اور مالک دونوں کے لیے')],
        yt='YouTube پر ویڈیو دیکھیں', wa='مفت ڈیمو لیں', wa_url=WA_UR,
        aria='لیٹر ہیڈ پر گولڈ شاپ کا بل'),
}


def section(lang):
    t = T[lang]
    pts = ''.join(
        f'<li><span class="utp-lh-ic"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[i]}</svg></span>'
        f'<span class="utp-lh-pt"><strong>{a}</strong><span>{b}</span></span></li>'
        for i, a, b in t['points'])
    return f'''<section class="utp-sec utp-lh" id="utp-letterhead" aria-labelledby="utp-lh-title">
    <div class="utp-wrap">
      <div class="utp-lh-grid">
        <div class="utp-lh-head">
          <p class="utp-kicker">{t['kicker']}</p>
          <h2 id="utp-lh-title">{t['h2']}</h2>
          <p class="utp-lh-lead">{t['lead']}</p>
        </div>
        <figure class="utp-lh-media">
          <div class="utp-lh-sheet">
            <a class="utp-lh-paper" href="{IMG}" target="_blank" rel="noopener" data-track="jw_letterhead_image" aria-label="{t['aria']}"><img src="{IMG}" alt="{t['alt']}" width="1130" height="1600" loading="lazy" decoding="async"></a>
            <a class="utp-lh-play" href="{YT}" target="_blank" rel="noopener" data-track="jw_letterhead_video_badge"><span class="utp-lh-yt">{YT_SVG}</span><span>{t['play']}</span></a>
          </div>
          <figcaption>{t['cap']}</figcaption>
        </figure>
        <div class="utp-lh-body">
          <ul class="utp-lh-points">{pts}</ul>
          <div class="utp-lh-cta">
            <a class="utp-btn utp-btn-primary utp-lh-ytbtn" href="{YT}" target="_blank" rel="noopener" data-track="jw_letterhead_video"><span class="utp-lh-yt">{YT_SVG}</span>{t['yt']}</a>
            <a class="utp-btn utp-btn-ghost" href="{t['wa_url']}" target="_blank" rel="noopener" data-track="jw_letterhead_whatsapp">{t['wa']}</a>
          </div>
        </div>
      </div>
    </div>
  </section>
'''


for lang, rel in (('en', 'jewellery-shop-pos-software.html'), ('ur', 'ur/jewellery-shop-pos-software.html')):
    p = os.path.join(PAGES, rel)
    s = open(p, encoding='utf-8').read()
    new = section(lang)
    if 'id="utp-letterhead"' in s:
        s = re.sub(r'<section class="utp-sec utp-lh" id="utp-letterhead".*?</section>\n', lambda m: new, s, count=1, flags=re.S)
    else:
        m = re.search(r'<section[^>]*class="utp-hero"[^>]*>.*?</section>\n', s, flags=re.S)
        assert m, 'hero not found in ' + rel
        s = s[:m.end()] + '  ' + new + s[m.end():]
    assert s.count('id="utp-letterhead"') == 1
    for bad in ('<script', '<style', '<!--', '<iframe', '<form', ' onclick', ' onload'):
        assert bad not in new
    open(p, 'w', encoding='utf-8').write(s)
    print('ok', rel)
