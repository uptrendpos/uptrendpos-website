"""25 Dec 2026: Help Center lines that no longer match the app (CF-28, 48, 58, S99) + home "all features" count. EN + UR, from asset commit b0."""
import subprocess
A = '/home/claude/assets/'
show = lambda p: subprocess.run(['git', '-C', A, 'show', 'b0:' + p], capture_output=True, text=True, check=True).stdout
B = lambda s: '<strong><bdi>%s</bdi></strong>' % s
E = {
 'pages/guide/how-to-add-products.html': [
  ('or length (meter). Pick how stock shows: kg, maund (40 kg) or ton. Sales take up to 3 decimals.', 'or length (meter). Glass shops also get square feet. Pick how stock shows: kg, maund or ton. Your maund size, from 30 to 50 kg, is set once in Product Settings (40 kg is already set). Sales take up to 3 decimals.'),
  ("to switch on more fields, or <strong>Request a field</strong> to ask us.", 'to switch on more fields, or message us on WhatsApp and we add it.'),
  ('<li>Sell by kg, maund, ton, litre or meter</li>', '<li>Sell by kg, maund, ton, litre, meter or square foot</li>'),
  ('Updated 8 December 2026.', 'Updated 25 December 2026.')],
 'pages/guide/how-to-buy-stock-from-suppliers.html': [
  ('print it or send it to the supplier, and track it until it arrives.', 'print it or send it to the supplier, and track it until it arrives. Buying one glass in several sheet sizes? Add the same product again, one line for each size.'),
  ('Updated 8 December 2026.', 'Updated 25 December 2026.')],
 'pages/guide/how-to-set-prices-offers-and-discounts.html': [
  ('A rule never sells below cost unless you tick <strong>Allow below cost</strong>.', 'A rule does not sell below your cost, and the bill shows the old price and what the customer saved.'),
  ('Updated 8 December 2026.', 'Updated 25 December 2026.')],
 'pages/home.html': [('See all 55+ features', 'See all 85+ features')],
 'pages/ur/guide/how-to-add-products.html': [
  ('یا لمبائی (میٹر) چنیں۔ اسٹاک کیسے دکھے: کلو، من (<bdi>40</bdi> کلو) یا ٹن۔', 'یا لمبائی (میٹر) چنیں۔ شیشے کی دکانوں کو مربع فٹ بھی ملتا ہے۔ اسٹاک کیسے دکھے: کلو، من یا ٹن۔ من کا وزن، <bdi>30</bdi> سے <bdi>50</bdi> کلو تک، ' + B('Product Settings') + ' میں ایک بار سیٹ ہوتا ہے (<bdi>40</bdi> کلو پہلے سے سیٹ ہے)۔'),
  ('دبائیں، یا ہم سے مانگنے کے لیے ' + B('Request a field') + '۔', 'دبائیں، یا ہمیں واٹس ایپ پر لکھیں، ہم اسے شامل کر دیں گے۔')],
 'pages/ur/guide/how-to-buy-stock-from-suppliers.html': [
  ('پرنٹ کریں یا سپلائر کو بھیجیں، اور مال آنے تک اس پر نظر رکھیں۔', 'پرنٹ کریں یا سپلائر کو بھیجیں، اور مال آنے تک اس پر نظر رکھیں۔ ایک ہی شیشہ کئی سائز کی شیٹوں میں خرید رہے ہیں؟ وہی پروڈکٹ دوبارہ ڈالیں، ہر سائز کے لیے ایک لائن۔')],
 'pages/ur/guide/how-to-set-prices-offers-and-discounts.html': [
  ('اصول لاگت سے نیچے نہیں بیچتا جب تک ' + B('Allow below cost') + ' ٹک نہ کریں۔', 'اصول آپ کی لاگت سے نیچے نہیں بیچتا، اور بل پر پرانی قیمت اور گاہک کی بچت نظر آتی ہے۔'),
  ('(<bdi>Enterprise)</bdi>', '<bdi>(Enterprise)</bdi>')],
 'pages/ur.html': [('<bdi>55+</bdi> فیچرز', '<bdi>85+</bdi> فیچرز')],
}
import re
for p, pairs in E.items():
    t = show(p)
    for a, b in pairs:
        assert t.count(a) >= 1, (p, a)
        t = t.replace(a, b)
    if p.startswith('pages/ur/guide/'):
        a, b = 'اپ ڈیٹ: <bdi>8</bdi> دسمبر', 'اپ ڈیٹ: <bdi>25</bdi> دسمبر'
        assert t.count(a) == 1, p
        t = t.replace(a, b)
        t = t.replace('<li>کلو، من، ٹن، لیٹر یا میٹر میں سیل</li>', '<li>کلو، من، ٹن، لیٹر، میٹر یا مربع فٹ میں سیل</li>')
    open(A + p, 'w', encoding='utf-8').write(t)
    if '/ur' in p:
        print(p, re.findall(r'[^>]{0,60}(?:دسمبر|کلو، من)[^<]{0,60}', t)[:6], 'litre-line', re.findall(r'<li>[^<]*میٹر[^<]*</li>', t)[:2])
