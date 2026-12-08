"""Adds the 19 new feature cards (8 Dec 2026) to the Urdu twin ur/pos-software-features.html.
Card markup (icon, data-biz, plan tag) is copied from the rebuilt English page; only words change."""
import re, html

EN = '/home/claude/assets/pages/pos-software-features.html'
UR = '/home/claude/assets/pages/ur/pos-software-features.html'
en = open(EN, encoding='utf-8').read()
ur = open(UR, encoding='utf-8').read()

# EN title -> (Urdu anchor h3 to insert after, Urdu title, Urdu text)
NEW = [
 ('Hold, recall and exchange', 'کی بورڈ شارٹ کٹس', 'بل روکیں، واپس لائیں اور تبادلہ',
  'گاہک ایک اور چیز لینے جائے تو بل روک کر اگلے گاہک کو فارغ کریں، پھر وہی بل واپس کھولیں۔ تبادلے میں پرانا بل کھلتا ہے، جو رقم پہلے ادا ہو چکی وہ دکھتی ہے اور صرف فرق کا حساب ہوتا ہے، بل نمبر وہی رہتا ہے۔'),
 ('Shared counter for many cashiers', 'بل روکیں، واپس لائیں اور تبادلہ', 'کئی کیشئرز کے لیے ایک کاؤنٹر',
  'ایک کاؤنٹر پر ایک ہی کیش سیشن میں کئی کیشئر بیچ سکتے ہیں، اور ہر بل پر لکھا رہتا ہے کہ کس نے بنایا۔ جن لاگ اِنز کا اپنا دراز ہے ان کا کیش الگ رہتا ہے۔'),
 ('Container weight (tare)', 'پیکنگ یونٹس', 'برتن کا وزن (ٹیئر)',
  'ٹوکری یا کریٹ میں تولتے ہیں؟ وزن والے خانے میں برتن چنیں، اس کا وزن خود کٹ جاتا ہے اور گاہک صرف سامان کی قیمت دیتا ہے۔'),
 ('Maund and ton display', 'برتن کا وزن (ٹیئر)', 'من اور ٹن میں اسٹاک',
  'اسٹاک کلو میں رکھیں اور جہاں آپ کا کاروبار من (40 کلو) یا ٹن (1,000 کلو) میں بات کرتا ہے وہاں انہی میں دکھائیں۔ تین اعشاریہ تک، یعنی 1.250 کلو بالکل ٹھیک بل ہوتا ہے۔'),
 ('Party set-off', 'گاہکوں کا ریکارڈ', 'پارٹی سیٹ آف',
  'جو گاہک آپ کا سپلائر بھی ہے، اس کا ادھار اُس رقم سے ایک ہی اندراج میں برابر کریں جو آپ نے اسے دینی ہے۔ دونوں کھاتے خود ٹھیک ہو جاتے ہیں۔'),
 ('Areas and routes', 'پارٹی سیٹ آف', 'علاقے اور روٹس',
  'وصولی کے دوروں، فلٹرز اور علاقہ وار سیل رپورٹ کے لیے گاہکوں کو علاقے اور روٹ کے حساب سے گروپ کریں۔'),
 ('Batch and expiry alerts', 'دوبارہ منگوانے کی فہرست', 'بیچ اور ایکسپائری الرٹس',
  'ہر اسٹاک اِن کا بیچ اور ایکسپائری محفوظ رہتی ہے۔ نقصان بننے سے پہلے ایکسپائر، 30 دن اور 90 دن والا اسٹاک اس کی مالیت کے ساتھ دیکھیں۔'),
 ('Stock dashboard and ABC analysis', 'بیچ اور ایکسپائری الرٹس', 'اسٹاک ڈیش بورڈ اور ABC تجزیہ',
  'لاگت اور ریٹیل پر اسٹاک کی مالیت، ٹرن اوور، کتنے دن کا اسٹاک پڑا ہے، ڈیڈ اسٹاک، اور ABC فہرست کہ کون سی پروڈکٹس آپ کی 80 فیصد سیل لاتی ہیں۔'),
 ('One barcode for many products', 'بارکوڈ اور قیمت کے لیبل', 'کئی پروڈکٹس کے لیے ایک بارکوڈ',
  'ایک ہی قیمت کے چپس کے دس ذائقے؟ سب پر ایک بارکوڈ لگائیں۔ ہر ایک کا اسٹاک الگ رہتا ہے اور سیل اسکرین ایک ٹیپ میں پوچھ لیتی ہے کہ کون سا۔'),
 ('Print on your own letterhead', 'دستخط اور بل اسٹائلز', 'اپنے لیٹر ہیڈ پر پرنٹ',
  'آپ کے پاس چھپا ہوا لیٹر ہیڈ ہے؟ یہ آپشن آن کریں، ایپ اپنا ہیڈر اور فوٹر نہیں چھاپتی اور اوپر نیچے اتنی جگہ چھوڑ دیتی ہے جتنی آپ بتائیں، یوں A4 اور A5 بل آپ کے کاغذ پر صاف آتے ہیں۔'),
 ('Product picture on the bill', 'اپنے لیٹر ہیڈ پر پرنٹ', 'بل پر پروڈکٹ کی تصویر',
  'کیمرے یا فائل سے ایک بل پر تصویر لگائیں، مثلاً وہی صوفہ، فون یا سوٹ جو گاہک نے خریدا۔ اسے دکان کے نام کے نیچے، فوٹر کے اوپر یا آئٹمز کے ساتھ رکھیں۔ یہ صرف اسی بل پر چھپتی ہے اور آپ کی اسٹوریج نہیں بھرتی۔'),
 ('Bill barcode, balance and amount in words', 'بل پر پروڈکٹ کی تصویر', 'بل کا بارکوڈ، بیلنس اور رقم الفاظ میں',
  'ہر رسید پر اس کا اپنا بارکوڈ ہو سکتا ہے: سیلز ہسٹری میں اسکین کر کے دوبارہ پرنٹ یا واپسی کریں۔ ادھار والے بل پر پچھلا بیلنس اور کل واجب رقم، رقم الفاظ میں، اور آپ کا NTN اور STRN آ سکتا ہے۔ دوبارہ پرنٹ پر DUPLICATE COPY لکھا آ سکتا ہے۔'),
 ('Day-end bank sweep', 'ڈبل انٹری حسابات', 'دن کے آخر میں بینک سویپ',
  'کارڈ اور بینک والی سیل ایک کلیئرنگ اکاؤنٹ میں رکتی ہے، جب تک آپ اسے اسی بینک میں نہ بھیجیں جہاں رقم آئی۔ یوں آپ کا بینک بیلنس اسٹیٹمنٹ سے ملتا ہے۔'),
 ('Budgets, recurring entries and year-end close', 'دن کے آخر میں بینک سویپ', 'بجٹ، بار بار والے اندراج اور سال کی کلوزنگ',
  'ہر اکاؤنٹ کا ماہانہ بجٹ رکھیں، کرایہ یا تنخواہ کا اندراج ہر مہینے ایک ٹیپ میں کریں، بینک اسٹیٹمنٹ سے ملان کریں، چیک رجسٹر رکھیں اور مالی سال قدم بہ قدم بند کریں۔'),
 ('2-step login and auto-lock', 'سیکیورٹی لاگ اور الرٹس', 'دو مرحلوں والا لاگ اِن اور آٹو لاک',
  'لاگ اِن پر آتھنٹیکیٹر ایپ سے 6 ہندسوں کا کوڈ مانگیں، صرف مالک اور مینیجرز سے یا سب سے۔ کوئی استعمال نہ کرے تو ایپ خود لاک ہو جاتی ہے اور پاس ورڈ یا کاؤنٹر پن سے کھلتی ہے۔'),
 ('Urdu app and Urdu bills', 'شکل و صورت اور سائیڈ مینیو', 'اردو ایپ اور اردو بل',
  'پوری ایپ اردو یا انگریزی میں، اسکرینیں وہی: سائیڈ مینیو، زبان، ایپ کی زبان۔ بل اور رسیدیں اردو میں چھپ سکتی ہیں۔ بارکوڈ لیبل، ایکسپورٹ اور جو آپ خود لکھتے ہیں وہ ویسے ہی رہتے ہیں۔'),
 ('Ask for a new field', 'اردو ایپ اور اردو بل', 'نئی فیلڈ کی درخواست',
  'آپ کے کاروبار کو کوئی فیلڈ چاہیے، جیسے پینٹ پر شیڈ نمبر؟ پروڈکٹ شامل کرنے والی اسکرین سے درخواست بھیجیں، ہم اسے آپ کے کاروبار کی قسم میں شامل کر دیں گے۔'),
]

# Urdu business names from the existing Urdu "used most by" links
bizname = dict(re.findall(r'<a data-page="([a-z-]+)" href="https://uptrendpos\.com/industries/[a-z-]+/">([^<]+)</a>', ur))
cards_en = re.findall(r'<article class="utp-fcard utp-fx-card".*?</article>', en, re.S)


def en_card(title):
    for c in cards_en:
        if re.search(r'<h3>' + re.escape(html.escape(title)) + r'( <em|</h3>)', c):
            return c
    raise SystemExit('missing EN card ' + title)


def ur_card(en_html, t, p):
    m = re.match(r'(<article[^>]*>)(<div class="utp-ico.*?</div>)<h3>[^<]*(?:<em class="utp-ptag">([^<]*)</em>)?</h3><p>.*?</p>(<p class="utp-fx-used">.*?</p>)</article>', en_html, re.S)
    art, icon, tag, used = m.groups()
    tag = ' <em class="utp-ptag">%s</em>' % tag if tag else ''
    slugs = re.findall(r'data-page="([a-z-]+)"', used)
    if slugs:
        used_ur = '<p class="utp-fx-used"><span>سب سے زیادہ استعمال:</span> ' + '، '.join(
            '<a data-page="%s" href="https://uptrendpos.com/industries/%s/">%s</a>' % (s, s, bizname[s]) for s in slugs) + '</p>'
    else:
        used_ur = '<p class="utp-fx-used"><span>استعمال:</span> ہر کاروبار</p>'
    p = re.sub(r'(?<![\w.])(\d[\d,.]*)', r'<bdi>\1</bdi>', p)
    return '%s%s<h3>%s%s</h3><p>%s</p>%s</article>' % (art, icon, t, tag, p, used_ur)


added = 0
for en_title, anchor, t, p in NEW:
    if '<h3>%s' % t in ur:
        continue
    new = ur_card(en_card(en_title), t, p)
    m = re.search(r'<article class="utp-fcard utp-fx-card"[^>]*><div class="utp-ico[^"]*">.*?</div><h3>' + re.escape(anchor) + r'(?: <em|</h3>).*?</article>', ur, re.S)
    if not m:
        raise SystemExit('anchor not found: ' + anchor)
    ur = ur[:m.end()] + new + ur[m.end():]
    added += 1
ur = ur.replace('<bdi>55+</bdi> فیچرز', '<bdi>72+</bdi> فیچرز')
open(UR, 'w', encoding='utf-8').write(ur)
print('added', added, 'cards now', len(re.findall(r'utp-fcard utp-fx-card', ur)))
