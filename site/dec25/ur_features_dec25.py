"""25 Dec 2026: syncs the Urdu twin ur/pos-software-features.html with the rebuilt English page (15 new cards, 16 changed cards,
new "By trade" group, 3 new business chips, outdated lines fixed). Card order, icons, data-biz, plan tags and links come from the English page."""
import re, html, subprocess
A = '/home/claude/assets/'
EN, UR = A + 'pages/pos-software-features.html', A + 'pages/ur/pos-software-features.html'
en = open(EN, encoding='utf-8').read()
ur = subprocess.run(['git', '-C', A, 'show', 'b0:pages/ur/pos-software-features.html'], capture_output=True, text=True).stdout or open(UR, encoding='utf-8').read()
old_en = open('/tmp/feat_old.html', encoding='utf-8').read()
CARD = re.compile(r'<article class="utp-fcard utp-fx-card".*?</article>', re.S)
title = lambda c: html.unescape(re.sub(r'\s*<em.*?</em>', '', re.search(r'<h3>(.*?)</h3>', c, re.S).group(1)).strip())
body = lambda c: re.search(r'</h3><p>(.*?)</p>', c, re.S).group(1)
E0, U0 = CARD.findall(old_en), CARD.findall(ur)
assert len(E0) == len(U0) == 73
OLD = {title(e): (title(u), body(u)) for e, u in zip(E0, U0)}

NEW = {
 'Keyboard shortcuts': (None, 'سیل اسکرین اور مینیو کے لیے F بٹن۔ کمپیوٹر پر کیشئر پورا بل کی بورڈ سے مکمل کرتا ہے: تعداد، قیمت، وصول رقم اور انٹر۔ ماؤس کی ضرورت نہیں، جو شام کے رش میں بہت کام آتا ہے۔'),
 'Works without internet': (None, 'انٹرنیٹ یا بجلی جانے پر کیش، ادھار اور قسط کے بل آپ کے کمپیوٹر یا فون پر محفوظ ہو جاتے ہیں، اور واپس آنے پر خود سنک ہو جاتے ہیں۔'),
 'Stock share for each login': ('ہر لاگ اِن کا اپنا اسٹاک', 'ہر کیشئر کے لاگ اِن کے پاس اسٹاک کا اپنا حصہ ہوتا ہے، اس لیے دو کاؤنٹر ایک ہی آخری پیس نہیں بیچتے، آف لائن بھی نہیں۔ حصہ آپ طے کرتے ہیں، زیادہ دیتے ہیں یا واپس لیتے ہیں، اور کیشئر اپنی اسکرین سے مزید مانگ سکتا ہے۔'),
 'Owner PIN for returns': ('واپسی کے لیے مالک کا پن', 'کیشئر اپنے بنائے ہوئے بل واپس یا تبدیل کرتا ہے۔ کسی اور کے بنائے ہوئے بل کے لیے مالک کا پن لگتا ہے، تاکہ کوئی پرانے بلوں سے گڑبڑ نہ کر سکے۔'),
 'Quotations that turn into bills': ('کوٹیشن جو بل بن جائے', 'اپنے لوگو کے ساتھ A4 کوٹیشن واٹس ایپ پر بھیجیں۔ گاہک ہاں کرے تو ایک ٹیپ میں اسے سیل میں بدلیں، آئٹمز دوبارہ لکھنے کی ضرورت نہیں۔'),
 'Packing units': (None, 'کارٹن میں خریدیں اور پیس میں بیچیں، یا بوری میں خریدیں اور کلو میں بیچیں۔ خریداری پر لکھ دیں کہ 1 کارٹن میں 24 پیس ہیں۔ ڈبہ، پتہ، پیس، کلو اور آپ کے اپنے یونٹس، سب ایک ہی پروڈکٹ پر۔'),
 'Sell by the square foot or the sheet': ('مربع فٹ یا پوری شیٹ میں بیچیں', 'ایک شیشے یا آئینے کو ایک ہی پروڈکٹ رکھیں، اس کے ہر سائز کی شیٹ کے ساتھ، جیسے 42 یا 80 مربع فٹ۔ پوری شیٹ بیچیں یا 17.5 مربع فٹ کا کٹا ہوا ٹکڑا، قیمت فی مربع فٹ رکھیں یا فی شیٹ، اور بچا ہوا اسٹاک بالکل صحیح مربع فٹ میں دیکھیں۔'),
 'Maund and ton display': (None, 'اسٹاک کلو میں رکھیں اور جہاں آپ کا کاروبار من یا ٹن (1,000 کلو) میں بات کرتا ہے وہاں انہی میں دکھائیں۔ اپنی منڈی کے من کا وزن ایک بار سیٹ کریں، 30 سے 50 کلو تک (40 کلو پہلے سے سیٹ ہے)۔ تین اعشاریہ تک، یعنی 1.250 کلو بالکل ٹھیک بل ہوتا ہے۔'),
 'Ledger book like a khata copy': ('کھاتہ بک، پرانے کھاتے جیسی', 'ہر گاہک اور سپلائر کا حساب کھاتے کے صفحے کی طرح کھلتا ہے: تاریخ، تفصیل، ادا شدہ، جمع اور بقایا۔ اسے پرنٹ کریں یا واٹس ایپ پر بھیجیں۔'),
 'Udhaar limit': ('ادھار کی حد', 'طے کریں کہ ایک گاہک کتنا ادھار لے سکتا ہے، یا پوری دکان کے لیے ایک ہی حد رکھیں۔ بل بناتے وقت ایپ دکھاتی ہے کہ کتنی حد باقی ہے، اور جو بل حد سے اوپر جائے اسے روک دیتی ہے۔'),
 'Ready product catalog': ('تیار پروڈکٹ کیٹلاگ', 'ہر پروڈکٹ خود لکھنے کی ضرورت نہیں۔ UpTrendPos کے <bdi>38,000+</bdi> پروڈکٹس کے کیٹلاگ میں تلاش کریں، جو آپ بیچتے ہیں ان پر ٹک لگائیں اور اپنا اسٹاک اور قیمت ڈالیں۔ یا بارکوڈ اسکین کریں: پروڈکٹ معلوم ہو تو اس کا نام خود آ جاتا ہے۔'),
 'Direct purchase': ('فوری خریداری', 'بازار سے بغیر آرڈر کے مال لے آئے؟ ایک ہی اسکرین پر درج کریں۔ اسٹاک آ جاتا ہے، اوسط لاگت اپڈیٹ ہوتی ہے اور سپلائر کا حساب درست رہتا ہے۔'),
 'Size and colour products': (None, 'ایک پروڈکٹ کے ہر سائز اور رنگ ایک ساتھ بنائیں، ہر ایک کا اپنا بارکوڈ اور اسٹاک۔ شیشے اور ٹائل کی دکانیں اسے موٹائی اور شیڈ کے لیے استعمال کرتی ہیں۔'),
 'Serial, IMEI and warranty': ('سیریل نمبر، IMEI اور وارنٹی', 'اسٹاک آتے وقت اور سیل پر IMEI یا سیریل نمبر محفوظ کریں۔ بعد میں وہی نمبر تلاش کریں اور فروخت، بل اور وارنٹی دیکھیں۔'),
 'Medicine search by salt': ('سالٹ سے دوا تلاش کریں', 'سالٹ یا برانڈ کا نام لکھیں اور ملتی جلتی ادویات قسم اور طاقت کے ساتھ دیکھیں۔ نسخے والی اور کنٹرولڈ ادویات پر فروخت سے پہلے تصدیق مانگی جاتی ہے۔'),
 'Table number and kitchen slip': ('ٹیبل نمبر اور کچن سلپ', 'آرڈر پر ٹیبل نمبر لکھیں اور باورچی کے لیے کچن سلپ (KOT) پرنٹ کریں، جس پر سائز، پسند اور نوٹ ہوتا ہے۔ کھانا ختم ہو تو اسی ٹیبل کا بل پرنٹ ہوتا ہے۔'),
 'Stitching orders and sizes': ('سلائی کے آرڈر اور ناپ', 'ہر گاہک کا ناپ اس کی آئی ڈی پر محفوظ کریں، ڈیلیوری کی تاریخ کے ساتھ سلائی کا آرڈر بک کریں، کٹائی اور سلائی پر نظر رکھیں، اور ڈیلیوری پر بقایا وصول کریں۔'),
 'Gold rate, tola and gram': ('سونے کا ریٹ، تولہ اور گرام', 'سونے کا ریٹ فی تولہ اور فی گرام رکھیں۔ بل پر کیرٹ، گرام اور تولے میں وزن، ریٹ اور میکنگ چارج آتا ہے۔'),
 'Promotions': (None, 'چنی ہوئی پروڈکٹس یا کیٹیگریز پر سیل اور آفرز چلائیں۔ بل پر پرانی قیمت اور گاہک کی بچت نظر آتی ہے، اور آفر آپ کی لاگت سے نیچے نہیں جاتی۔'),
 'Deals and bundles': (None, 'کئی پروڈکٹس کا سیٹ ایک قیمت پر بیچیں: فیملی ڈیل، گفٹ پیک یا اسٹارٹر کٹ۔ ایک ٹیپ میں پورا سیٹ بل پر آ جاتا ہے۔'),
 'Discount limits': (None, 'طے کریں کہ ہر لاگ اِن ایک بل پر زیادہ سے زیادہ کتنا ڈسکاؤنٹ دے سکتا ہے، % یا روپوں (Rs) میں۔ بل آپ کی خرید قیمت سے نیچے نہیں جاتا۔'),
 'Printer settings for each bill': (None, 'ہر قسم کے بل کے لیے پرنٹر اور کاغذ کا سائز چنیں: <bdi>80mm</bdi>، <bdi>58mm</bdi> یا <bdi>A4</bdi>۔ ریسٹورنٹس کو کچن پرنٹنگ بھی ملتی ہے، اور سستے بلوٹوتھ پرنٹرز کے لیے سادہ پرنٹ موڈ ہے تاکہ لائنیں صاف آئیں۔'),
 'Bill design': (None, 'ہر بل پر آپ کا لوگو، ہیڈر اور فوٹر، تیار بل اسٹائلز کے ساتھ۔ لوگو کو ایپ ہی میں صحیح سائز میں کاٹیں اور چھوٹا، درمیانہ یا بڑا پرنٹ کریں۔'),
 'Cash counter shifts': (None, 'ہر شفٹ کے لیے کیش دراز کھولیں اور بند کریں اور کیش گنیں۔ کمی یا زیادتی فوراً سامنے آ جاتی ہے۔ مالک اکیلا بیچتا ہو تو شفٹ خود کھل جاتی ہے۔'),
 'Day End report': ('دن کے اختتام کی رپورٹ', 'دراز بند کریں اور ایک ہی رپورٹ میں شفٹ کی فروخت، وصول ہونے والا کیش اور بینک کی رقم دیکھیں، اور یہ بھی کہ دراز میں کتنا کیش ہونا چاہیے۔'),
 'Commission Book': ('کمیشن بک', 'سارا کمیشن ایک جگہ: کتنا کمایا، کتنا دیا اور خالص کتنا بچا، آج، اس مہینے یا شروع سے اب تک۔ سپلائر جو کمیشن ہر پروڈکٹ پر دیتا ہے وہ پروڈکٹ بکتے ہی گنا جاتا ہے، روپے یا فیصد میں۔'),
 'Users and access': (None, 'عملے کے لاگ اِن اور یہ کہ ہر شخص کیا کھول سکتا ہے۔ کیشئر صرف اپنے بل اور اپنی کل فروخت دیکھتا ہے؛ لاگت اور منافع صرف آپ دیکھتے ہیں۔'),
 'Devices': (None, 'دیکھیں کہ ہر لاگ اِن کہاں کھلا ہے، دور بیٹھے کسی فون کو لاگ آؤٹ کریں اور گم شدہ ڈیوائس ہٹا دیں۔'),
 'Import from Excel and product photos': (None, 'اپنی پروڈکٹس اور ڈیٹا Excel سے لائیں، یا چھپی ہوئی فہرست کی تصویر لیں اور ایپ کے پڑھے ہوئے نام چیک کریں۔ پروڈکٹس پر تصویریں بھی لگائیں۔'),
 'Urdu app and Urdu bills': (None, 'پوری ایپ اردو یا انگریزی میں، اسکرینیں وہی: سائیڈ مینیو، زبان، ایپ کی زبان۔ بل اور رسیدیں اردو میں، انگریزی میں یا دونوں میں چھپ سکتی ہیں۔ بارکوڈ لیبل، ایکسپورٹ اور جو آپ خود لکھتے ہیں وہ ویسے ہی رہتے ہیں۔'),
 'New fields and units for your trade': ('آپ کے کام کی نئی فیلڈ اور یونٹ', 'آپ کے کاروبار کو کوئی فیلڈ یا یونٹ چاہیے، جیسے پینٹ پر شیڈ نمبر یا مربع گز؟ ہمیں واٹس ایپ پر لکھیں، ہماری ٹیم اسے آپ کے کاروبار کی قسم میں شامل کر دے گی۔'),
}
BIZ = dict(re.findall(r'data-page="([a-z-]+)" href="https://uptrendpos\.com/industries/[a-z-]+/">([^<]+)</a>', ur))
BIZ.update({'glass-shop-pos-software': 'گلاس اور ایلومینیم', 'jewellery-shop-pos-software': 'جیولری اور گولڈ', 'tailor-shop-pos-software': 'ٹیلر اور بوتیک'})


def num(p):
    if '<bdi>' in p:
        return p
    return re.sub(r'(?<![\w.])(\d(?:[\d,.]*\d)?)', r'<bdi>\1</bdi>', p)


def card(c):
    t = title(c)
    if t in NEW:
        ut, p = NEW[t]
        ut, p = ut or OLD[t][0], num(p)
    else:
        ut, p = OLD[t]
    m = re.match(r'(<article[^>]*>)(<div class="utp-ico.*?</div>)<h3>[^<]*(?:<em class="utp-ptag">([^<]*)</em>)?</h3><p>.*?</p>(<p class="utp-fx-used">.*?</p>)</article>', c, re.S)
    art, icon, tag, used = m.groups()
    tag = ' <em class="utp-ptag">%s</em>' % tag if tag else ''
    slugs = re.findall(r'data-page="([a-z-]+)"', used)
    uu = ('<p class="utp-fx-used"><span>سب سے زیادہ استعمال:</span> ' + '، '.join('<a data-page="%s" href="https://uptrendpos.com/industries/%s/">%s</a>' % (s, s, BIZ[s]) for s in slugs) + '</p>'
          if slugs else '<p class="utp-fx-used"><span>استعمال:</span> ہر کاروبار</p>')
    return '%s%s<h3>%s%s</h3><p>%s</p>%s</article>' % (art, icon, ut, tag, p, uu)


GRP = re.compile(r'<section[^>]*utp-fx-group[^>]*>.*?</section>', re.S)
ge = GRP.findall(en)
gu = {re.search(r' id="(fx-[a-z]+)"', x).group(1): x for x in GRP.findall(ur)}
out = []
for i, g in enumerate(ge):
    gid = re.search(r' id="(fx-[a-z]+)"', g).group(1)
    grid = ''.join(card(c) for c in CARD.findall(g))
    if gid in gu:
        s = gu[gid]
        s = re.sub(r'(<div class="utp-fgrid c3 utp-fx-grid">).*?</article></div>', lambda m: m.group(1) + grid + '</div>', s, flags=re.S)
    else:
        s = ('<section aria-labelledby="%s-h" class="utp-sec utp-fx-group" id="%s">\n<div class="utp-wrap">\n<div class="utp-head"><span class="utp-eyebrow">کاروبار کے حساب سے</span><h2 id="%s-h">آپ کے کام کے لیے بنے ٹولز</h2>'
             '<p>کچھ دکانوں کو عام سیل اسکرین سے زیادہ چاہیے ہوتا ہے۔ یہ ٹولز انہی کاروباروں کے لیے کھلتے ہیں جو انہیں استعمال کرتے ہیں۔</p></div>\n<div class="utp-fgrid c3 utp-fx-grid">%s</div>\n</div>\n</section>' % (gid, gid, gid, grid))
    s = s.replace('class="utp-sec utp-alt utp-fx-group"', 'class="utp-sec utp-fx-group"', 1)
    if i % 2:
        s = s.replace('class="utp-sec utp-fx-group"', 'class="utp-sec utp-alt utp-fx-group"', 1)
    out.append(s)
a = ur.index(GRP.findall(ur)[0]); last = GRP.findall(ur)[-1]; b = ur.index(last) + len(last)
ur = ur[:a] + '\n'.join(out) + ur[b:]


def R(x, y, n=1):
    global ur
    assert ur.count(x) == n, (ur.count(x), x[:80])
    ur = ur.replace(x, y)


R('وہ کلو، من یا ٹن کے حساب سے خریدتے اور بیچتے ہیں۔ UpTrendPos وزن کا حساب آخری گرام تک درست رکھتا ہے۔', 'وہ کلو، من، ٹن یا مربع فٹ کے حساب سے خریدتے اور بیچتے ہیں۔ UpTrendPos یہ حساب آخری گرام تک درست رکھتا ہے۔')
R('<li><a href="#fx-prices">', '<li><a href="#fx-trade">کاروبار کے حساب سے</a></li><li><a href="#fx-prices">')
R('data-fx="showroom" type="button">فرنیچر اور شوروم</button>', 'data-fx="showroom" type="button">فرنیچر اور شوروم</button>' + ''.join(
    '<button aria-pressed="false" class="utp-fx-chip" data-fx="%s" type="button">%s</button>' % x for x in [('glass', 'گلاس اور ایلومینیم'), ('jewellery', 'جیولری اور گولڈ'), ('tailor', 'ٹیلر اور بوتیک')]))
R('<bdi>72+</bdi> فیچرز', '<bdi>85+</bdi> فیچرز')
R('لوڈشیڈنگ میں بھی بل بنتے رہتے ہیں، اور آف لائن کاؤنٹرز جو اسٹاک سے زیادہ بیچ دیں، وہ آپ کے سامنے آ جاتے ہیں۔', 'لوڈشیڈنگ میں بھی بل بنتے رہتے ہیں، اور ہر کاؤنٹر اسٹاک کے اپنے حصے سے بیچتا ہے۔')
R('روزانہ وزن کھاتے کے ساتھ وزن سے فروخت، قیمتوں', 'وزن یا مربع فٹ سے فروخت، روزانہ وزن کھاتہ، قیمتوں')
R('جی ہاں۔ کیش بل آپ کے ونڈوز کمپیوٹر یا اینڈرائیڈ فون پر محفوظ ہوتے ہیں اور انٹرنیٹ واپس آنے پر سنک ہو جاتے ہیں۔ اگر دو آف لائن کاؤنٹرز ایک ہی آخری پیس بیچ دیں تو ایپ اسے "اسٹاک میں فرق" میں دکھاتی ہے تاکہ آپ اسے درست کر سکیں۔ ادھار بھی انٹرنیٹ کے بغیر چلتا ہے اور انٹرنیٹ آنے پر ہر ڈیوائس پر سنک ہو جاتا ہے۔',
  'جی ہاں۔ کیش بل، ادھار اور قسطیں آپ کے ونڈوز کمپیوٹر یا اینڈرائیڈ فون پر محفوظ ہوتے ہیں اور انٹرنیٹ واپس آنے پر ہر ڈیوائس پر سنک ہو جاتے ہیں۔ ہر لاگ اِن اسٹاک کے اپنے حصے سے بیچتا ہے، اس لیے دو آف لائن کاؤنٹر ایک ہی آخری پیس نہیں بیچتے۔')
R('<details>\n<summary>کیا میں واٹس ایپ پر بل اور یاد دہانیاں بھیج سکتا ہوں؟</summary>', '<details>\n<summary>کیا میں مربع فٹ یا پوری شیٹ کے حساب سے بیچ سکتا ہوں؟</summary>\n<p>جی ہاں۔ شیشے یا آئینے کی دکان ہر سائز کی شیٹ کے ساتھ ایک ہی پروڈکٹ رکھتی ہے، پوری شیٹ بیچتی ہے یا <bdi>17.5</bdi> مربع فٹ جیسا کٹا ہوا ٹکڑا، اور قیمت فی مربع فٹ یا فی شیٹ رکھتی ہے۔ اسٹاک مربع فٹ میں بالکل درست رہتا ہے۔ <a data-page="glass-shop-pos-software" href="https://uptrendpos.com/industries/glass-shop-pos-software/">گلاس اور ایلومینیم شاپ کا صفحہ</a> دیکھیں۔</p>\n</details>\n<details>\n<summary>کیا میں واٹس ایپ پر بل اور یاد دہانیاں بھیج سکتا ہوں؟</summary>')
R('کیشئر کا زیادہ سے زیادہ ڈسکاؤنٹ طے کریں، تبدیلیوں کو منظوری پر رکھیں،', 'ہر لاگ اِن کا زیادہ سے زیادہ ڈسکاؤنٹ طے کریں، دوسروں کے بل کی واپسی پر اپنا پن رکھیں، تبدیلیوں کو منظوری پر رکھیں،')
R('گوشت اور غلے کے لیے وزن سے فروخت، الیکٹرونکس', 'گوشت اور غلے کے لیے وزن سے فروخت، شیشے کے لیے مربع فٹ اور شیٹ کے سائز، الیکٹرونکس')
R('<time datetime="2026-12-02"><bdi>2</bdi> دسمبر', '<time datetime="2026-12-25"><bdi>25</bdi> دسمبر')
R('class="utp-sec utp-alt" id="utp-plans-fx"', 'class="utp-sec" id="utp-plans-fx"')
R('class="utp-sec" id="utp-faq"', 'class="utp-sec utp-alt" id="utp-faq"')
open(UR, 'w', encoding='utf-8').write(ur)
print('cards', len(CARD.findall(ur)), 'bytes', len(ur))
