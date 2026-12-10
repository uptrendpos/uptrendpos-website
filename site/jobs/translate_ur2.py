# Urdu twin of /field-marketing-jobs/ keyed by English text (robust to new sections). Usage:
#   python3 translate_ur2.py units.json old_ur.json out.json   (old_ur.json = previous ur.json with en/ur pairs)
import json, sys
units, old, out = sys.argv[1], sys.argv[2], sys.argv[3]
u = json.load(open(units)); o = json.load(open(old))
M = {x['en']: x['ur'] for x in o['units']}
A = {x['en']: x['ur'] for x in o['attrs']}
M.update({
 'Job banners': 'جاب بینرز',
 'Download and share the job banners': 'جاب بینرز ڈاؤن لوڈ کریں اور شیئر کریں',
 'Save the banners to read them later, share them on WhatsApp or print them. The front shows the job and the commission. The back shows the rules.':
   'بینرز محفوظ کر لیں تاکہ بعد میں پڑھ سکیں، واٹس ایپ پر شیئر کریں یا پرنٹ کر لیں۔ سامنے والے بینر پر جاب اور کمیشن ہے، پچھلے بینر پر اصول ہیں۔',
 'Front: the job and your commission': 'سامنے والا: جاب اور آپ کا کمیشن',
 'What you do, the commission for every plan, the monthly bonus and how to apply.': 'آپ کا کام، ہر پلان کا کمیشن، ماہانہ بونس اور اپلائی کرنے کا طریقہ۔',
 '[[a1]]Download front banner[[/a1]]': '[[a1]]سامنے والا بینر ڈاؤن لوڈ کریں[[/a1]]',
 'Back: the partner rules': 'پچھلا: پارٹنر کے اصول',
 'How you start in four steps and the 10 rules every partner follows.': 'چار قدموں میں کام کا آغاز اور 10 اصول جو ہر پارٹنر مانتا ہے۔',
 '[[a1]]Download rules banner[[/a1]]': '[[a1]]اصولوں والا بینر ڈاؤن لوڈ کریں[[/a1]]',
})
A.update({
 'UpTrendPos field marketing job banner: what you do, commission on every new customer and monthly bonus': 'UpTrendPos فیلڈ مارکیٹنگ جاب بینر: آپ کا کام، ہر نئے گاہک پر کمیشن اور ماہانہ بونس',
 'UpTrendPos field marketing partner rules banner: how you start and 10 simple rules': 'UpTrendPos فیلڈ مارکیٹنگ پارٹنر کے اصولوں کا بینر: کام کا آغاز اور 10 آسان اصول',
})
miss = [x['en'] for x in u['units'] if x['en'] not in M] + [x['en'] for x in u['attrs'] if x['en'] not in A]
assert not miss, miss
for x in u['units']: x['ur'] = M[x['en']]
for x in u['attrs']: x['ur'] = A[x['en']]
json.dump(u, open(out, 'w'), ensure_ascii=False, indent=1)
print('ok', len(u['units']), len(u['attrs']))
