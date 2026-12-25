"""25 Dec 2026: glass & aluminium page EN + UR, S99 facts (Abdul: sq ft and sheet both done). Run on the repo files of asset commit b0."""
import re, subprocess
A = '/home/claude/assets/'
show = lambda p: subprocess.run(['git', '-C', A, 'show', 'b0:' + p], capture_output=True, text=True, check=True).stdout
IMG = 'https://uptrendpos.com/wp-content/uploads/uptrendpos-glass-shop-sheet-sizes.webp'

# ------------------------------------------------------------------ English
P = 'pages/glass-shop-pos-software.html'
t = show(P)


def R(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:90])
    t = t.replace(a, b)


R('Glass sells by the square foot, aluminium sections by the foot and fittings by the piece, all on one bill.', 'Sell a full sheet or a cut piece by the square foot, aluminium sections by the foot and fittings by the piece, all on one bill.')
t = t.replace('>Glass by the sq ft<', '>Glass by the sheet or sq ft<')
R('Units: sell glass by the sq ft, aluminium by the foot and fittings by the piece. Stock drops in the unit you sell.', 'Buy by the sheet, sell a full sheet or a cut piece. After every sale the screen shows the exact square feet left, points like 17.5 and 1.75 included.')
R('and sells the same stock in square feet, feet and pieces. UpTrendPos handles all of it.', 'and sells the same glass as a full sheet or by the square foot. UpTrendPos handles all of it.')
row = '''      <div class="utp-usp-row rev">
        <figure class="utp-figure utp-figure-img">
          <img src="%s" width="1200" height="900" loading="lazy" decoding="async" alt="One mirror in glass shop POS software with 42, 77.25 and 84 sq ft sheets, the price per sq ft or per sheet and the total square feet in stock">
        </figure>
        <div class="utp-usp-copy">
          <span class="utp-num">2</span>
          <h3>One glass, every sheet size</h3>
          <p>Glass sheets do not come in one size. Buy 10 sheets of 42 sq ft, 4 of 77.25 and 5 of 84 under one product, each size on its own line of the purchase, and the stock shows 1,149 sq ft. At the counter every sheet size has its own button next to Sq Ft. Tap a size to sell the full sheet, or type the cut size, like 17.5 sq ft. Set the price per sq ft or per sheet, the way your market talks: at Rs 200 per sq ft, a 42 sq ft sheet comes to Rs 8,400. When a customer returns a sheet, the same square feet go back into stock.</p>
          <ul class="utp-feat"><li>All sheet sizes in one product</li><li>Full sheet or cut piece</li><li>Price per sq ft or per sheet</li><li>Stock in exact square feet</li></ul>
        </div>
      </div>

''' % IMG
i = t.index('      <div class="utp-usp-row rev">')
t = t[:i] + row + t[i:].replace('<div class="utp-usp-row rev">', '<div class="utp-usp-row">', 1).replace('<span class="utp-num">2</span>', '<span class="utp-num">3</span>', 1)
R('<li>Thickness x shade</li><li>Breakage as damage</li><li>Supplier returns</li>', '<li>Every sheet size</li><li>Thickness x shade</li><li>Breakage as damage</li>')
R('<li>Units: sq ft, foot, piece, box</li>', '<li>Units: sq ft, sheet, foot, piece, box</li><li>Many sheet sizes in one product, each with its own price</li>')
R('<li>Purchase order, goods received (GRN) and purchase invoice</li>', '<li>Purchase order, goods received (GRN) and purchase invoice</li><li>Several sheet sizes of one glass on one purchase</li>')
R('Enter the purchase from your supplier. Sheets go in as square feet', 'Enter the purchase from your supplier, one line for each sheet size. Sheets go in as square feet')
R('Glass in square feet, aluminium in feet and fittings in pieces.', 'Glass in exact square feet for every sheet size, aluminium in feet and fittings in pieces.')
R('Every plan includes A4 quotations, square feet and foot units,', 'Every plan includes A4 quotations, sheet, square feet and foot units,')
R('Yes. Set the unit to square feet for glass, feet for aluminium sections and pieces for fittings. All three can be on one bill, and stock drops in the unit you sell.', 'Yes. Sell a full sheet or any cut piece in square feet, points like 17.5 or 1.75 included. Aluminium sections sell by the foot and fittings by the piece, all on one bill, and stock drops in the unit you sell.')
R('No. You enter the square feet on the bill yourself. UpTrendPos does not calculate sizes or plan cutting from a sheet.', 'Not yet. Today you type the square feet on the bill yourself. A width x height calculator is coming soon. UpTrendPos does not plan the cutting of a sheet.')
m = re.search(r'\n( *)<details>\s*<summary>Does it work out square feet from width and height\?</summary>', t)
q = lambda s, a: '\n        <details>\n          <summary>%s</summary>\n          <p>%s</p>\n        </details>' % (s, a)
t = t[:m.start()] + q('My sheets come in different sizes. Do I need a product for each size?', 'No. Keep one product and enter each size on its own line when you buy, for example 42, 77.25 and 84 sq ft. Every size gets its own button and price at the counter, and the stock is the total of all sheets in square feet.') \
    + q('Can I set the price per square foot or per sheet?', 'Both. Choose whether the rate is per sq ft or per sheet. With a rate per sq ft, the price of a full sheet comes from its size. You can still change the rate on one bill, a little less for a big cash customer for example.') + t[m.start():]
R('<li>Special prices for contractors <em class="utp-ptag soon">Coming soon</em></li>', '<li>Special prices for contractors</li>')
R('<em class="utp-ptag soon">Coming soon</em> items are not live yet. ', '')
R('<time datetime="2026-10-29">29 October 2026</time>', '<time datetime="2026-12-25">25 December 2026</time>')
open(A + P, 'w', encoding='utf-8').write(t)
txt = re.sub(r'<[^>]+>', ' ', re.sub(r'<svg.*?</svg>', '', t, flags=re.S))
w = len(txt.split()); k = len(re.findall('glass shop POS software', t[t.index('<section'):], re.I))
print('EN words', w, 'focus', k, '%.2f%%' % (100 * k / w))

# ------------------------------------------------------------------ Urdu
P = 'pages/ur/glass-shop-pos-software.html'
t = show(P)
R('شیشہ مربع فٹ میں، ایلومینیم سیکشن فٹ میں اور فٹنگز پیس میں، سب ایک ہی بل پر بکتے ہیں۔', 'پوری شیٹ بیچیں یا مربع فٹ میں کٹا ہوا ٹکڑا، ایلومینیم سیکشن فٹ میں اور فٹنگز پیس میں، سب ایک ہی بل پر۔')
print('ticker', t.count('>شیشہ مربع فٹ میں<'))
SOON = ' <em class="utp-ptag soon">جلد آ رہا ہے</em>'
PRO = ' <em class="utp-ptag">Pro+</em>'
# ticker + capability card (the bullet under row 1 stays)
i = t.index('id="utp-units"'); j = t.index('id="utp-cap-title"')
t = t[:i].replace('>شیشہ مربع فٹ میں<', '>شیشہ شیٹ یا مربع فٹ میں<') + t[i:j] + t[j:].replace('>شیشہ مربع فٹ میں<', '>شیشہ شیٹ یا مربع فٹ میں<')
R('یونٹس: شیشہ مربع فٹ میں، ایلومینیم فٹ میں اور فٹنگز پیس میں بیچیں۔ اسٹاک اسی یونٹ میں کم ہوتا ہے جس میں آپ بیچتے ہیں۔</p>\n</li>', 'شیٹ میں خریدیں، پوری شیٹ یا کٹا ہوا ٹکڑا بیچیں۔ ہر سیل کے بعد اسکرین پر بالکل صحیح مربع فٹ باقی نظر آتے ہیں، <bdi>17.5</bdi> اور <bdi>1.75</bdi> جیسے اعشاریہ بھی۔</p>\n</li>')
R('اور ایک ہی دکان کا مال مربع فٹ، فٹ اور پیس میں بیچتی ہے۔', 'اور وہی شیشہ پوری شیٹ یا مربع فٹ کے حساب سے بیچتی ہے۔')
row = '''<div class="utp-usp-row rev">
<figure class="utp-figure utp-figure-img">
<img alt="گلاس شاپ POS سافٹ ویئر میں ایک آئینہ، ہر سائز کی شیٹ کے ساتھ: 42، 77.25 اور 84 مربع فٹ، قیمت فی مربع فٹ یا فی شیٹ، اور کل اسٹاک مربع فٹ میں" decoding="async" height="900" loading="lazy" src="%s" width="1200"/>
</figure>
<div class="utp-usp-copy">
<span class="utp-num">2</span>
<h3>ایک شیشہ، ہر سائز کی شیٹ</h3>
<p>شیشے کی شیٹیں ایک سائز میں نہیں آتیں۔ ایک ہی پروڈکٹ میں <bdi>10</bdi> شیٹیں <bdi>42</bdi> مربع فٹ کی، <bdi>4</bdi> شیٹیں <bdi>77.25</bdi> کی اور <bdi>5</bdi> شیٹیں <bdi>84</bdi> کی خریدیں، خریداری میں ہر سائز اپنی الگ لائن پر، اور اسٹاک <bdi>1,149</bdi> مربع فٹ دکھاتا ہے۔ کاؤنٹر پر مربع فٹ کے ساتھ ہر سائز کی شیٹ کا اپنا بٹن ہوتا ہے۔ پوری شیٹ بیچنی ہو تو سائز پر ٹیپ کریں، ورنہ کٹے ہوئے ٹکڑے کا سائز لکھیں، جیسے <bdi>17.5</bdi> مربع فٹ۔ قیمت فی مربع فٹ رکھیں یا فی شیٹ، جیسے آپ کی مارکیٹ میں بات ہوتی ہے: <bdi>Rs 200</bdi> فی مربع فٹ پر <bdi>42</bdi> مربع فٹ کی شیٹ <bdi>Rs 8,400</bdi> کی بنتی ہے۔ گاہک شیٹ واپس کرے تو وہی مربع فٹ اسٹاک میں واپس آ جاتے ہیں۔</p>
<ul class="utp-feat"><li>ہر سائز کی شیٹ ایک ہی پروڈکٹ میں</li><li>پوری شیٹ یا کٹا ہوا ٹکڑا</li><li>قیمت فی مربع فٹ یا فی شیٹ</li><li>اسٹاک صحیح مربع فٹ میں</li></ul>
</div>
</div>
''' % IMG
i = t.index('<div class="utp-usp-row rev">')
t = t[:i] + row + t[i:].replace('<div class="utp-usp-row rev">', '<div class="utp-usp-row">', 1).replace('<span class="utp-num">2</span>', '<span class="utp-num">3</span>', 1)
R('<li>موٹائی اور شیڈ</li><li>ٹوٹ پھوٹ نقصان میں درج</li><li>سپلائر کو واپسی</li>', '<li>ہر سائز کی شیٹ</li><li>موٹائی اور شیڈ</li><li>ٹوٹ پھوٹ نقصان میں درج</li>')
R('<li>یونٹس: مربع فٹ، فٹ، پیس، ڈبہ</li>', '<li>یونٹس: مربع فٹ، شیٹ، فٹ، پیس، ڈبہ</li><li>ایک پروڈکٹ میں کئی سائز کی شیٹیں، ہر ایک اپنی قیمت کے ساتھ</li>')
R('<li>پرچیز آرڈر، وصول شدہ مال (جی آر این) اور پرچیز انوائس</li>', '<li>پرچیز آرڈر، وصول شدہ مال (جی آر این) اور پرچیز انوائس</li><li>ایک ہی خریداری میں ایک شیشے کے کئی سائز</li>')
R('اپنے سپلائر سے خریداری درج کریں۔ شیٹیں مربع فٹ میں', 'اپنے سپلائر سے خریداری درج کریں، ہر سائز کی شیٹ کے لیے ایک لائن۔ شیٹیں مربع فٹ میں')
R('<span>شیشہ مربع فٹ میں، ایلومینیم فٹ میں اور فٹنگز پیس میں۔</span>', '<span>ہر سائز کی شیٹ کا شیشہ صحیح مربع فٹ میں، ایلومینیم فٹ میں اور فٹنگز پیس میں۔</span>')
R('کوٹیشن، مربع فٹ اور فٹ کے یونٹس، کھاتے میں', 'کوٹیشن، شیٹ، مربع فٹ اور فٹ کے یونٹس، کھاتے میں')
R('جی ہاں۔ شیشے کے لیے مربع فٹ، ایلومینیم سیکشن کے لیے فٹ اور فٹنگز کے لیے پیس کا یونٹ سیٹ کریں۔ تینوں ایک ہی بل پر آ سکتے ہیں، اور اسٹاک', 'جی ہاں۔ پوری شیٹ بیچیں یا مربع فٹ میں کوئی بھی کٹا ہوا ٹکڑا، <bdi>17.5</bdi> یا <bdi>1.75</bdi> جیسے اعشاریہ کے ساتھ۔ ایلومینیم سیکشن فٹ میں اور فٹنگز پیس میں، سب ایک ہی بل پر، اور اسٹاک')
R('نہیں۔ بل پر مربع فٹ آپ خود لکھتے ہیں۔ UpTrendPos سائز کا حساب نہیں لگاتا اور نہ ہی شیٹ سے کٹائی کا پلان بناتا ہے۔', 'ابھی نہیں۔ آج بل پر مربع فٹ آپ خود لکھتے ہیں۔ چوڑائی اور اونچائی والا کیلکولیٹر جلد آ رہا ہے۔ UpTrendPos شیٹ کی کٹائی کا پلان نہیں بناتا۔')
q = lambda s, a: '<details>\n<summary>%s</summary>\n<p>%s</p>\n</details>\n' % (s, a)
i = t.index('<details>\n<summary>کیا یہ چوڑائی اور اونچائی سے')
t = t[:i] + q('میری شیٹیں الگ الگ سائز میں آتی ہیں۔ کیا ہر سائز کے لیے الگ پروڈکٹ بنانی ہوگی؟', 'نہیں۔ ایک ہی پروڈکٹ رکھیں اور خریدتے وقت ہر سائز کو اس کی اپنی لائن پر درج کریں، مثلاً <bdi>42, 77.25</bdi> اور <bdi>84</bdi> مربع فٹ۔ کاؤنٹر پر ہر سائز کا اپنا بٹن اور اپنی قیمت ہوتی ہے، اور اسٹاک تمام شیٹوں کا کل مربع فٹ ہوتا ہے۔') \
    + q('کیا میں قیمت فی مربع فٹ یا فی شیٹ رکھ سکتا ہوں؟', 'دونوں طرح۔ چنیں کہ ریٹ فی مربع فٹ ہے یا فی شیٹ۔ ریٹ فی مربع فٹ ہو تو پوری شیٹ کی قیمت اس کے سائز سے بنتی ہے۔ آپ کسی ایک بل پر ریٹ بدل بھی سکتے ہیں، مثلاً زیادہ نقد خریدنے والے گاہک کے لیے کچھ کم۔') + t[i:]
R('ٹھیکیداروں کے لیے خاص قیمتیں' + SOON, 'ٹھیکیداروں کے لیے خاص قیمتیں')
R(SOON.strip() + ' والے فیچرز ابھی لائیو نہیں ہیں۔ ', '')
R('عملے کے کمیشن کے اصول اور رپورٹ' + PRO, 'عملے کے کمیشن کے اصول اور رپورٹ')
R('<time datetime="2026-12-17"><bdi>17</bdi> دسمبر', '<time datetime="2026-12-25"><bdi>25</bdi> دسمبر')
open(A + P, 'w', encoding='utf-8').write(t)
print('UR ok', len(t))
