# Urdu twin of /field-marketing-jobs/ keyed by English text (robust to new sections). Usage:
#   python3 translate_ur2.py units.json old_ur.json out.json   (old_ur.json = previous ur.json with en/ur pairs)
import json, sys
units, old, out = sys.argv[1], sys.argv[2], sys.argv[3]
u = json.load(open(units)); o = json.load(open(old))
M = {x['en']: x['ur'] for x in o['units']}
A = {x['en']: x['ur'] for x in o['attrs']}
M.update({
 'Make 5 to 9 sales in a month and get Rs 5,000 extra. Make 10 or more and get Rs 12,000 extra in total. You get one of the two, not both.':
   'ایک مہینے میں 5 سے 9 سیلز کریں تو Rs 5,000 اضافی، اور 10 یا زیادہ سیلز کریں تو کل Rs 12,000 اضافی۔ ان دونوں میں سے ایک بونس ملتا ہے، دونوں اکٹھے نہیں۔',
 'If I make 10 sales in a month, do I get both bonuses?': 'اگر میں ایک مہینے میں 10 سیلز کروں تو کیا دونوں بونس ملیں گے؟',
 'No. The bonus is one slab. 5 to 9 paid customers in a month gives Rs 5,000. 10 or more gives Rs 12,000 in total, not Rs 5,000 plus Rs 12,000. A customer counts in the month his first payment reaches us, and the count starts again from zero every month. Your commission on every sale is paid as well.':
   'نہیں۔ بونس ایک ہی سلیب ہے۔ ایک مہینے میں 5 سے 9 گاہک ادائیگی کریں تو Rs 5,000 ملتے ہیں۔ 10 یا زیادہ ہوں تو کل Rs 12,000 ملتے ہیں، Rs 5,000 اور Rs 12,000 الگ الگ نہیں۔ گاہک اسی مہینے میں گنا جاتا ہے جس میں اس کی پہلی ادائیگی ہمیں ملے، اور ہر مہینے گنتی صفر سے شروع ہوتی ہے۔ ہر سیل کا کمیشن اس کے علاوہ ملتا ہے۔',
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
