# Urdu text for lace-shop-pos-software (31 Dec 2026). Keyed by the English text; exact matches from earlier drafts come from tm.py.
# gaz = گز, lace = لیس, milky = مِلکی (with zer, else it reads "national"), cut dana = کٹ دانہ, nalki = نلکی, bukram = بکرم, bulk buyer = تھوک گاہک, part payment = کچھ رقم.
# Sums like "10 gaz x 50 = 500" are written as words: signs between numbers turn round in right-to-left text.
import json, sys
sys.path[:0] = ['/home/claude/site/seo', '/home/claude/site/guide']
import add_learn_links as L
s = 'lace-shop-pos-software'
K = 'لیس شاپ POS سافٹ ویئر'
I = '[[s1]][[s2]][[/s1]]'
P = ' [[e1]]Pro+[[/e1]]'
g = [L.TITLES[x][1] for x in L.MAP[s][2]]
T = {
'[[s1]]Lace, Button & Tailoring Material[[/s1]]': '[[s1]]لیس، بٹن اور درزی کا سامان[[/s1]]',
'For lace, button and tailoring material shops': 'لیس، بٹن اور درزی کے سامان کی دکانوں کے لیے',
'Lace shop POS software [[s1]]that sells by gaz[[/s1]]': K + ' [[s1]]جو گز کے حساب سے بیچتا ہے[[/s1]]',
"UpTrendPos is lace shop POS software for lace, button and tailoring material shops in Pakistan. Sell lace by gaz, buttons by piece and nalki by box from one screen. Type 10 gaz or 2.5 gaz and the amount is ready. The bill, the stock and the customer's balance are updated together, also without internet.":
 'UpTrendPos پاکستان میں لیس، بٹن اور درزی کے سامان کی دکانوں کے لیے ' + K + ' ہے۔ ایک ہی اسکرین سے لیس گز میں، بٹن پیس میں اور نلکی ڈبے میں بیچیں۔ 10 گز لکھیں یا 2.5 گز، رقم خود تیار ہو جاتی ہے۔ بل، اسٹاک اور گاہک کا بیلنس ایک ساتھ اپڈیٹ ہوتے ہیں، انٹرنیٹ کے بغیر بھی۔',
'[[a1]]Start 7-day free trial[[/a1]] [[a2]][[s3]] Free lace shop demo[[/a2]]': '[[a1]]7 دن مفت آزمائیں[[/a1]] [[a2]][[s3]] لیس شاپ کا مفت ڈیمو[[/a2]]',
'Lace, buttons, nalki and bukram · Demo in Urdu or English': 'لیس، بٹن، نلکی اور بکرم · ڈیمو اردو یا انگریزی میں',
'Windows, Android and web': 'ونڈوز، اینڈرائیڈ اور ویب',
'Thermal and A4 bills': 'تھرمل اور A4 بل',
I + 'Lace by gaz': I + 'لیس گز کے حساب سے',
I + 'Also 2.5 or 0.25 gaz': I + '2.5 یا 0.25 گز بھی',
I + 'Full roll or cut piece': I + 'پورا رول یا کٹا ہوا ٹکڑا',
I + 'Buttons by piece': I + 'بٹن پیس میں',
I + 'Nalki by box': I + 'نلکی ڈبے میں',
I + 'Rate for bulk buyers': I + 'تھوک گاہک کا الگ ریٹ',
I + 'Balance on the bill': I + 'بل پر باقی رقم',
'[[a1]]Sell by gaz[[/a1]]': '[[a1]]گز میں بیچیں[[/a1]]',
'[[a1]]Units[[/a1]]': '[[a1]]یونٹس[[/a1]]',
'[[a1]]Example bills[[/a1]]': '[[a1]]بل کے نمونے[[/a1]]',
'Common problems lace shop owners face without POS software': 'POS سافٹ ویئر کے بغیر لیس شاپ کے مالکان کے عام مسائل',
'A lace shop sells hundreds of small things, and most of them are cut from a roll. The gaz is measured by hand, the total is worked out on a calculator, and the balance goes into a register. Good lace shop POS software fixes these problems first.':
 'لیس کی دکان سینکڑوں چھوٹی چیزیں بیچتی ہے، اور زیادہ تر رول سے کاٹ کر۔ گز ہاتھ سے ناپا جاتا ہے، رقم کیلکولیٹر پر نکلتی ہے، اور باقی رقم رجسٹر میں لکھی جاتی ہے۔ اچھا ' + K + ' سب سے پہلے یہی مسائل حل کرتا ہے۔',
'Every total is worked out by hand': 'ہر رقم ہاتھ سے نکالنی پڑتی ہے',
'One customer takes 2.5 gaz, the next takes 7 gaz, and each lace has its own rate. In a rush the total goes wrong.': 'ایک گاہک 2.5 گز لیتا ہے، دوسرا 7 گز، اور ہر لیس کا اپنا ریٹ ہے۔ رش میں حساب غلط ہو جاتا ہے۔',
'Type the gaz. The rate is already saved, so the amount is ready at once.': 'بس گز لکھیں۔ ریٹ پہلے سے محفوظ ہے، اس لیے رقم فوراً تیار ہوتی ہے۔',
'Nobody knows what is left on the roll': 'رول پر کتنا باقی ہے، کسی کو پتا نہیں',
'After a few cuts the roll looks full, but it is not. You find out when a customer needs 12 gaz.': 'چند بار کٹنے کے بعد بھی رول بھرا ہوا لگتا ہے، لیکن ہوتا نہیں۔ پتا تب چلتا ہے جب گاہک کو 12 گز چاہیے ہوں۔',
'Stock goes down in gaz with every bill, so the screen shows what is left before you cut.': 'ہر بل کے ساتھ اسٹاک گز میں کم ہوتا ہے، اس لیے کاٹنے سے پہلے ہی اسکرین بتا دیتی ہے کہ کتنا باقی ہے۔',
'Hundreds of laces, hundreds of rates': 'سینکڑوں لیسیں، سینکڑوں ریٹ',
'Shuttle, Milky, Cut Dana, Embroidery: only one person in the shop remembers every rate.': 'شٹل، مِلکی، کٹ دانہ، کڑھائی والی: دکان میں صرف ایک بندے کو سارے ریٹ یاد ہوتے ہیں۔',
'Save the type, size, colour, design number and rate once. After that anyone can search and sell it.': 'قسم، سائز، رنگ، ڈیزائن نمبر اور ریٹ ایک بار محفوظ کریں۔ اس کے بعد کوئی بھی اسے تلاش کر کے بیچ سکتا ہے۔',
'Buttons bought in packets, sold in pieces': 'بٹن پیکٹ میں آتے ہیں، پیس میں بکتے ہیں',
'A packet comes in, and 12 buttons go out. By the evening the count is a guess.': 'ایک پیکٹ آتا ہے اور 12 بٹن نکل جاتے ہیں۔ شام تک گنتی صرف اندازہ رہ جاتی ہے۔',
'Tell the system how many pieces are in your packet. Buy by packet, sell by piece, and the stock stays right.': 'سسٹم کو بتائیں کہ آپ کے پیکٹ میں کتنے پیس ہیں۔ پیکٹ میں خریدیں، پیس میں بیچیں، اور اسٹاک درست رہے گا۔',
'The balance is in a register': 'باقی رقم رجسٹر میں لکھی ہے',
'A customer pays a part now and the rest later. The page is lost or both sides remember a different amount.': 'گاہک کچھ رقم ابھی دیتا ہے اور باقی بعد میں۔ صفحہ گم ہو جاتا ہے یا دونوں کو الگ الگ رقم یاد ہوتی ہے۔',
'Every customer has a khata with bills, payments and balance, and you can send it on WhatsApp.': 'ہر گاہک کا کھاتہ ہے جس میں بل، ادائیگیاں اور باقی رقم ہوتی ہے، اور آپ اسے واٹس ایپ پر بھیج سکتے ہیں۔',
'The internet goes, and customers are standing with lace in their hands.': 'انٹرنیٹ چلا جاتا ہے، اور گاہک ہاتھ میں لیس لیے کھڑے ہوتے ہیں۔',
'Our lace shop POS software keeps billing on the Windows and Android apps and syncs when the internet is back.': 'ہمارا ' + K + ' ونڈوز اور اینڈرائیڈ ایپس پر بلنگ جاری رکھتا ہے اور انٹرنیٹ واپس آنے پر سنک ہو جاتا ہے۔',
'Made for lace, button and tailoring material shops': 'لیس، بٹن اور درزی کے سامان کی دکانوں کے لیے بنا',
'Sell by gaz, by roll or by piece in one lace shop POS software': 'گز میں، رول میں یا پیس میں بیچیں، ایک ہی ' + K + ' سے',
'Most billing apps only know the piece. A lace shop cuts from a roll, opens packets and gives a lower rate to a bulk buyer. UpTrendPos handles all of it.': 'زیادہ تر بلنگ ایپس صرف پیس جانتی ہیں۔ لیس کی دکان رول سے کاٹتی ہے، پیکٹ کھولتی ہے اور تھوک گاہک کو کم ریٹ دیتی ہے۔ UpTrendPos یہ سب سنبھالتا ہے۔',
'Part of a gaz or the whole roll, on one bill': 'گز کا ٹکڑا ہو یا پورا رول، ایک ہی بل پر',
'Set lace and bukram to gaz once. At the counter you type 10 gaz, 2.5 gaz or 0.25 gaz, or you pick the full roll. You tell the system how many gaz are in the roll, for example 1 roll = 20 gaz, and it does the rest: the amount on the bill and the gaz left in stock. A full roll and loose gaz of the same lace can stand on the same bill. Buttons and nalki sell by the piece and come in by the dozen, packet or box. Low stock alerts and the other [[a1]]stock tools[[/a1]] tell you what to reorder.':
 'لیس اور بکرم کا یونٹ ایک بار گز رکھ دیں۔ کاؤنٹر پر آپ 10 گز، 2.5 گز یا 0.25 گز لکھتے ہیں، یا پورا رول چن لیتے ہیں۔ آپ سسٹم کو بتاتے ہیں کہ رول میں کتنے گز ہیں، مثلاً 1 رول میں 20 گز، باقی کام یہ خود کرتا ہے: بل کی رقم بھی اور اسٹاک میں بچے ہوئے گز بھی۔ ایک ہی لیس کا پورا رول اور کھلے گز ایک ہی بل پر آ سکتے ہیں۔ بٹن اور نلکی پیس میں بکتے ہیں اور درجن، پیکٹ یا ڈبے میں آتے ہیں۔ کم اسٹاک کے الرٹس اور باقی [[a1]]اسٹاک ٹولز[[/a1]] بتاتے ہیں کہ کیا دوبارہ منگوانا ہے۔',
'Lace and bukram by gaz': 'لیس اور بکرم گز میں',
'Full roll and cut piece together': 'پورا رول اور کٹا ہوا ٹکڑا ساتھ ساتھ',
'Buttons and nalki by piece': 'بٹن اور نلکی پیس میں',
'Stock always shown in gaz or pieces': 'اسٹاک ہمیشہ گز یا پیس میں نظر آتا ہے',
'Save each lace once, then find it in seconds': 'ہر لیس ایک بار محفوظ کریں، پھر سیکنڈوں میں ڈھونڈیں',
'Each lace has its own fields: lace type, size, made in, colour and design number. Buttons have type, size and colour, nalki has a shade number, and bukram has a width. All fields are optional. Keep the ones you use, hide the rest, and change the lists to your own words. Add the purchase rate and the sale rate, and the item is ready to sell. When a customer pays only a part, the rest goes to his khata, with every bill and payment in one place. See how the [[a1]]udhaar khata app[[/a1]] works.':
 'ہر لیس کے اپنے خانے ہیں: لیس کی قسم، سائز، کہاں کی بنی، رنگ اور ڈیزائن نمبر۔ بٹن کے لیے قسم، سائز اور رنگ، نلکی کے لیے شیڈ نمبر، اور بکرم کے لیے چوڑائی۔ کوئی خانہ لازمی نہیں۔ جو کام کے ہیں وہ رکھیں، باقی چھپا دیں، اور فہرستیں اپنے الفاظ میں بدل لیں۔ خریداری کا ریٹ اور سیل کا ریٹ لکھیں، اور آئٹم بکنے کے لیے تیار ہے۔ جب گاہک صرف کچھ رقم دے تو باقی اس کے کھاتے میں چلی جاتی ہے، جہاں ہر بل اور ہر ادائیگی ایک جگہ ہوتی ہے۔ دیکھیں کہ [[a1]]ادھار کھاتہ ایپ[[/a1]] کیسے کام کرتی ہے۔',
'Lace type, size, colour and design number': 'لیس کی قسم، سائز، رنگ اور ڈیزائن نمبر',
'Purchase rate and sale rate': 'خریداری کا ریٹ اور سیل کا ریٹ',
'Search by name or design number': 'نام یا ڈیزائن نمبر سے تلاش',
'Received and remaining on the bill': 'بل پر وصول شدہ اور باقی رقم',
'Gaz, piece and packet': 'گز، پیس اور پیکٹ',
'How each item is bought and sold': 'کون سی چیز کیسے خریدی اور بیچی جاتی ہے',
'In this lace shop POS software every item has its own way of selling. You type how many gaz are in your roll and how many pieces are in your packet, so the numbers match your own shop.':
 'اس ' + K + ' میں ہر چیز بیچنے کا اپنا طریقہ ہے۔ آپ خود لکھتے ہیں کہ آپ کے رول میں کتنے گز اور پیکٹ میں کتنے پیس ہیں، اس لیے حساب آپ کی اپنی دکان کے مطابق رہتا ہے۔',
'Item': 'آئٹم', 'You sell it by': 'آپ بیچتے ہیں', 'You buy it by': 'آپ خریدتے ہیں',
'Lace: Shuttle, Milky, Embroidery, Cut Dana, Fancy': 'لیس: شٹل، مِلکی، کڑھائی والی، کٹ دانہ، فینسی',
'Gaz, also 2.5 or 0.25 gaz': 'گز میں، 2.5 یا 0.25 گز بھی',
'Gaz or roll': 'گز یا رول میں', 'Bukram': 'بکرم', 'Gaz': 'گز میں',
'Buttons: simple, metal, fancy': 'بٹن: سادہ، میٹل، فینسی',
'Piece, or a full packet': 'پیس میں، یا پورا پیکٹ',
'Piece, dozen, packet or box': 'پیس، درجن، پیکٹ یا ڈبے میں',
'Nalki (thread reel)': 'نلکی (دھاگے کی ریل)',
'Piece, or a full box': 'پیس میں، یا پورا ڈبہ',
'Piece, dozen or box': 'پیس، درجن یا ڈبے میں',
'Example bills': 'بل کے نمونے',
'What a lace shop bill looks like': 'لیس شاپ کا بل کیسا نظر آتا ہے',
'This is how a bill in gaz looks on a thermal printer: gaz, rate, total, received and remaining. The shop name and logo here are samples. On your bill they are yours.':
 'تھرمل پرنٹر پر گز والا بل ایسا نظر آتا ہے: گز، ریٹ، کل رقم، وصول شدہ اور باقی۔ یہاں دکان کا نام اور لوگو صرف نمونہ ہیں۔ آپ کے بل پر آپ کا اپنا نام اور لوگو ہوگا۔',
"[[s1]]Loose gaz and a full roll, one bill[[/s1]][[s2]]10 gaz x 50 = 500 and 1 roll of 40 gaz x 50 = 2,000. The customer pays 2,500 and nothing remains.[[/s2]]":
 '[[s1]]کھلے گز اور پورا رول، ایک ہی بل[[/s1]][[s2]]ریٹ 50 روپے فی گز۔ 10 گز کے 500 روپے، اور 40 گز والے 1 رول کے 2,000 روپے۔ گاہک 2,500 روپے دیتا ہے اور کچھ باقی نہیں رہتا۔[[/s2]]',
"[[s1]]Bulk buyer with a balance[[/s1]][[s2]]8 rolls = 320 gaz x 52 = 16,640. Received 10,000 and the remaining 6,640 goes to the customer's khata.[[/s2]]":
 '[[s1]]تھوک گاہک، کچھ رقم باقی[[/s1]][[s2]]8 رول یعنی 320 گز، ریٹ 52 روپے فی گز، کل 16,640 روپے۔ 10,000 روپے وصول ہوئے، باقی 6,640 روپے گاہک کے کھاتے میں چلے جاتے ہیں۔[[/s2]]',
'Lace, buttons and nalki on one bill': 'لیس، بٹن اور نلکی ایک ہی بل پر',
'Quantity': 'مقدار', 'Rate': 'ریٹ', 'Amount': 'رقم',
'Shuttle Lace Medium White': 'شٹل لیس، میڈیم، سفید', '10 gaz': '10 گز', 'Metal Button Golden': 'میٹل بٹن، گولڈن', '12 pieces': '12 پیس', 'Nalki Thread White': 'نلکی، سفید دھاگہ', '2 pieces': '2 پیس',
'[[s1]]Total[[/s1]]': '[[s1]]کل رقم[[/s1]]', '[[s1]]Received[[/s1]]': '[[s1]]وصول شدہ[[/s1]]', '[[s1]]Remaining[[/s1]]': '[[s1]]باقی[[/s1]]',
'This is an example with made-up items. The bill also carries your shop name, logo, phone and address, and prints on a thermal receipt or an A4 page.':
 'یہ فرضی چیزوں کے ساتھ ایک مثال ہے۔ بل پر آپ کی دکان کا نام، لوگو، فون اور پتہ بھی آتا ہے، اور یہ تھرمل رسید یا A4 صفحے پر پرنٹ ہوتا ہے۔',
'What you can do with our lace shop POS software': 'ہمارے ' + K + ' سے آپ کیا کر سکتے ہیں',
'UpTrendPos is complete lace and button shop software for Pakistan, and it works just as well as tailoring material shop software. Billing, stock, udhaar, suppliers and accounts all work together.':
 'UpTrendPos پاکستان میں لیس اور بٹن کی دکان کا مکمل سافٹ ویئر ہے، اور درزی کے سامان کی دکان کے لیے بھی اتنا ہی اچھا ہے۔ بلنگ، اسٹاک، ادھار، سپلائرز اور حسابات سب مل کر چلتے ہیں۔',
'Sell by gaz': 'گز میں بیچیں', '10 gaz, 2.5 gaz or 0.25 gaz': '10 گز، 2.5 گز یا 0.25 گز', 'Full roll or cut piece': 'پورا رول یا کٹا ہوا ٹکڑا', 'Amount ready at once': 'رقم فوراً تیار',
'Open the packet': 'پیکٹ کھولیں', 'Buy by packet or box': 'پیکٹ یا ڈبے میں خریدیں', 'Sell by piece': 'پیس میں بیچیں', 'You set the packet size': 'پیکٹ کا سائز آپ لکھتے ہیں',
'Find any lace': 'کوئی بھی لیس ڈھونڈیں', 'Type, size and colour': 'قسم، سائز اور رنگ', 'Design number': 'ڈیزائن نمبر',
'Part payment on the bill': 'بل پر کچھ رقم کی ادائیگی', 'Balance on the ledger': 'باقی رقم کھاتے میں',
'Serve bulk buyers': 'تھوک گاہک سنبھالیں', 'Special price list': 'خاص ریٹ لسٹ', 'Lower rate per gaz': 'فی گز کم ریٹ', 'Udhaar with a limit': 'حد کے ساتھ ادھار',
'Lace shop POS software features, in full detail': K + ' کے فیچرز، پوری تفصیل کے ساتھ',
'Here is everything a lace, button and tailoring material shop gets in UpTrendPos. Choose Laces, Buttons & Tailoring Material as your business type, or message us on WhatsApp and our team sets up gaz, roll sizes and your lace list with you.':
 'یہ وہ سب کچھ ہے جو لیس، بٹن اور درزی کے سامان کی دکان کو UpTrendPos میں ملتا ہے۔ اپنے کاروبار کی قسم میں لیس، بٹن اور درزی کا سامان چنیں، یا ہمیں واٹس ایپ پر میسج کریں اور ہماری ٹیم آپ کے ساتھ گز، رول کے سائز اور لیس کی فہرست سیٹ کر دے گی۔',
'Gaz, roll, piece and packet on one bill': 'گز، رول، پیس اور پیکٹ ایک ہی بل پر',
'A clear bill': 'صاف بل', 'Shop logo, phone and address': 'دکان کا لوگو، فون اور پتہ', 'Gaz, rate and amount on every line': 'ہر لائن پر گز، ریٹ اور رقم', 'Total, received and remaining': 'کل، وصول شدہ اور باقی رقم',
'Thermal receipt, A4 invoice or WhatsApp': 'تھرمل رسید، A4 انوائس یا واٹس ایپ', 'Bills in Urdu, English or both': 'بل اردو، انگریزی یا دونوں میں',
'Lace, buttons and stock': 'لیس، بٹن اور اسٹاک',
'Lace fields: type, size, made in, colour, design number': 'لیس کے خانے: قسم، سائز، کہاں کی بنی، رنگ، ڈیزائن نمبر',
'Button fields: type, size, colour': 'بٹن کے خانے: قسم، سائز، رنگ',
'Nalki shade number and bukram width': 'نلکی کا شیڈ نمبر اور بکرم کی چوڑائی',
'Damage entries for torn or stained lace': 'پھٹی یا داغ لگی لیس کے لیے ڈیمیج انٹریز',
'Udhaar khata with every bill and payment': 'ہر بل اور ادائیگی کے ساتھ ادھار کھاتہ',
'Udhaar limit per customer': 'ہر گاہک کے لیے ادھار کی حد',
'Payment reminders on WhatsApp': 'واٹس ایپ پر ادائیگی کی یاد دہانی',
'Special price lists for bulk buyers': 'تھوک گاہکوں کے لیے خاص ریٹ لسٹ',
'Purchase by gaz, roll, dozen, packet or box': 'گز، رول، درجن، پیکٹ یا ڈبے میں خریداری',
'Barcode labels for rolls and packets' + P: 'رولز اور پیکٹس کے لیے بارکوڈ لیبل' + P,
'[[e1]]Pro+[[/e1]] means Pro and Enterprise plans. Everything else is in every plan of our lace shop POS software. [[a2]]See what each plan includes[[/a2]] or [[a3]]see all features[[/a3]].':
 '[[e1]]Pro+[[/e1]] کا مطلب ہے Pro اور Enterprise پلان۔ باقی سب کچھ ہمارے ' + K + ' کے ہر پلان میں ہے۔ [[a2]]دیکھیں ہر پلان میں کیا شامل ہے[[/a2]] یا [[a3]]تمام فیچرز دیکھیں[[/a3]]۔',
'Lace shop POS hardware you need': 'لیس شاپ POS کے لیے ضروری ہارڈویئر',
'You do not need costly machines. Our lace shop POS software works with common devices from any computer market in Pakistan.':
 'آپ کو مہنگی مشینوں کی ضرورت نہیں۔ ہمارا ' + K + ' ان عام ڈیوائسز کے ساتھ چلتا ہے جو پاکستان کی کسی بھی کمپیوٹر مارکیٹ سے مل جاتی ہیں۔',
'For the main counter, purchases and A4 bills for bulk buyers.': 'مین کاؤنٹر، خریداری اور تھوک گاہکوں کے A4 بلوں کے لیے۔',
'For a small shop, or beside the lace racks where you measure and cut.': 'چھوٹی دکان کے لیے، یا لیس کے ریک کے پاس جہاں آپ ناپ کر کاٹتے ہیں۔',
'Useful when your button packets and nalki boxes have a barcode.': 'اس وقت کام آتا ہے جب بٹن کے پیکٹ اور نلکی کے ڈبوں پر بارکوڈ ہو۔',
'Print labels with name, design number and rate for your rolls.' + P: 'اپنے رولز کے لیے نام، ڈیزائن نمبر اور ریٹ والے لیبل پرنٹ کریں۔' + P,
'Our lace shop POS software works on a phone, a phone with a small printer, or a full counter PC. All use the same account.':
 'ہمارا ' + K + ' صرف فون پر، چھوٹے پرنٹر والے فون پر، یا کاؤنٹر کے مکمل کمپیوٹر پر چلتا ہے۔ سب ایک ہی اکاؤنٹ استعمال کرتے ہیں۔',
'For a small lace shop': 'لیس کی چھوٹی دکان کے لیے', 'Paper bill with the balance on it': 'باقی رقم والا کاغذی بل', 'For big lace and button dealers': 'لیس اور بٹن کے بڑے ڈیلرز کے لیے',
'How lace shop POS software works, from roll to profit': K + ' کیسے کام کرتا ہے، رول سے منافع تک',
'This is the full cycle of a lace shop in UpTrendPos lace shop POS software. Each step feeds the next: when you save a bill, the stock, the customer balance and your accounts change on their own.':
 'یہ UpTrendPos ' + K + ' میں لیس کی دکان کا پورا سلسلہ ہے۔ ہر قدم اگلے قدم کو چلاتا ہے: جب آپ بل محفوظ کرتے ہیں تو اسٹاک، گاہک کا بیلنس اور آپ کے حسابات خود بدل جاتے ہیں۔',
'[[s1]]Add your items[[/s1]][[s2]]Add laces, buttons, nalki and bukram with their rates, or send us your list and our team helps you load it.[[/s2]]':
 '[[s1]]اپنی چیزیں شامل کریں[[/s1]][[s2]]لیس، بٹن، نلکی اور بکرم ان کے ریٹ کے ساتھ شامل کریں، یا اپنی فہرست ہمیں بھیجیں اور ہماری ٹیم اسے ڈالنے میں مدد کرے گی۔[[/s2]]',
"[[s1]]Enter your stock[[/s1]][[s2]]Type the gaz and pieces you have today. New rolls and packets come in with the supplier's bill.[[/s2]]":
 '[[s1]]اپنا اسٹاک لکھیں[[/s1]][[s2]]آج آپ کے پاس جتنے گز اور پیس ہیں وہ لکھیں۔ نئے رول اور پیکٹ سپلائر کے بل کے ساتھ درج ہوتے ہیں۔[[/s2]]',
'[[s1]]Type the gaz[[/s1]][[s2]]Search the lace, type 2.5 or 10 gaz, add buttons and nalki, and take the payment.[[/s2]]':
 '[[s1]]گز لکھیں[[/s1]][[s2]]لیس تلاش کریں، 2.5 گز یا 10 گز لکھیں، بٹن اور نلکی شامل کریں، اور رقم وصول کریں۔[[/s2]]',
'[[s1]]Print or send the bill[[/s1]][[s2]]Print a thermal receipt or send it on WhatsApp. It shows received and remaining.[[/s2]]':
 '[[s1]]بل پرنٹ کریں یا بھیجیں[[/s1]][[s2]]تھرمل رسید پرنٹ کریں یا واٹس ایپ پر بھیجیں۔ اس پر وصول شدہ اور باقی رقم نظر آتی ہے۔[[/s2]]',
'[[s1]]See your profit[[/s1]][[s2]]Stock, balances, sales and cost are ready. Check the day report at night.[[/s2]]':
 '[[s1]]اپنا منافع دیکھیں[[/s1]][[s2]]اسٹاک، باقی رقمیں، فروخت اور لاگت سب تیار ہوتے ہیں۔ رات کو دن کی رپورٹ دیکھیں۔[[/s2]]',
'Keep your lace shop billing during load-shedding': 'لوڈشیڈنگ میں بھی اپنی لیس شاپ کی بلنگ جاری رکھیں',
'A customer with a wedding order cannot wait for the internet. Our lace shop POS software is built offline-first: bills save on your PC or phone and sync when the internet is back.':
 'شادی کا سامان لینے آیا گاہک انٹرنیٹ کا انتظار نہیں کر سکتا۔ ہمارا ' + K + ' آف لائن فرسٹ بنایا گیا ہے: بل آپ کے کمپیوٹر یا فون پر محفوظ ہوتے ہیں اور انٹرنیٹ واپس آنے پر سنک ہو جاتے ہیں۔',
'Cash bills, udhaar and qist work offline and sync when the internet is back.': 'نقد بل، ادھار اور قسطیں آف لائن چلتی ہیں اور انٹرنیٹ واپس آنے پر سنک ہو جاتی ہیں۔',
'Top benefits of UpTrendPos for your lace shop': 'آپ کی لیس شاپ کے لیے UpTrendPos کے بڑے فائدے',
'Lace is a business of small cuts, many designs and part payments. This is what owners get from lace shop POS software made for that.':
 'لیس کا کام چھوٹے ٹکڑوں، بہت سے ڈیزائنوں اور تھوڑی تھوڑی ادائیگیوں کا کام ہے۔ اسی کام کے لیے بنے ' + K + ' سے مالکان کو یہ فائدے ملتے ہیں۔',
'[[s1]]No wrong totals[[/s1]][[s2]]The rate is saved and the amount is worked out for you, even for 2.5 gaz.[[/s2]]': '[[s1]]حساب میں غلطی نہیں[[/s1]][[s2]]ریٹ محفوظ ہے اور رقم خود نکلتی ہے، 2.5 گز ہو تب بھی۔[[/s2]]',
'[[s1]]True roll stock[[/s1]][[s2]]You see the gaz left on each lace, so you do not promise what you do not have.[[/s2]]': '[[s1]]رول کا درست اسٹاک[[/s1]][[s2]]ہر لیس کے باقی گز آپ کے سامنے ہوتے ہیں، اس لیے آپ وہ وعدہ نہیں کرتے جو پورا نہ ہو۔[[/s2]]',
'[[s1]]Anyone can sell[[/s1]][[s2]]A new helper searches the lace and sells it at the right rate.[[/s2]]': '[[s1]]کوئی بھی بیچ سکتا ہے[[/s1]][[s2]]نیا ملازم لیس تلاش کرتا ہے اور صحیح ریٹ پر بیچ دیتا ہے۔[[/s2]]',
'[[s1]]Bulk rate without a mistake[[/s1]][[s2]]A bulk buyer gets his own price list, and the counter customer pays the normal rate.[[/s2]]': '[[s1]]تھوک ریٹ بغیر غلطی کے[[/s1]][[s2]]تھوک گاہک کو اپنی ریٹ لسٹ ملتی ہے، اور کاؤنٹر کا گاہک عام ریٹ دیتا ہے۔[[/s2]]',
"[[s1]]Balances never lost[[/s1]][[s2]]Every part payment sits on the customer's khata with date and bill number.[[/s2]]": '[[s1]]باقی رقم کبھی گم نہیں[[/s1]][[s2]]ہر ادائیگی تاریخ اور بل نمبر کے ساتھ گاہک کے کھاتے میں رہتی ہے۔[[/s2]]',
'[[s1]]Real profit[[/s1]][[s2]]Purchase rate, sale rate, discounts and expenses come together, so your lace shop POS software shows what you really earn.[[/s2]]':
 '[[s1]]اصل منافع[[/s1]][[s2]]خریداری کا ریٹ، سیل کا ریٹ، ڈسکاؤنٹ اور اخراجات ایک جگہ آتے ہیں، اس لیے آپ کا ' + K + ' دکھاتا ہے کہ آپ اصل میں کتنا کماتے ہیں۔[[/s2]]',
'Reports a lace shop owner checks every day': 'وہ رپورٹس جو لیس شاپ کا مالک روز دیکھتا ہے',
'Our lace shop POS software keeps these reports ready. Check them from the counter or from home, and send any report on WhatsApp.':
 'ہمارا ' + K + ' یہ رپورٹس تیار رکھتا ہے۔ انہیں کاؤنٹر سے یا گھر سے دیکھیں، اور کوئی بھی رپورٹ واٹس ایپ پر بھیجیں۔',
'[[s1]]Sales and profit today[[/s1]][[s2]]Lace, buttons and material sold, profit and cash in the drawer.[[/s2]]': '[[s1]]آج کی سیل اور منافع[[/s1]][[s2]]بکنے والی لیس، بٹن اور سامان، منافع اور دراز میں کیش۔[[/s2]]',
'[[s1]]Balances to collect[[/s1]][[s2]]What each customer still owes, and how old each amount is.[[/s2]]': '[[s1]]وصول کرنے والی رقم[[/s1]][[s2]]ہر گاہک کے ذمے کتنی رقم باقی ہے، اور ہر رقم کتنی پرانی ہے۔[[/s2]]',
'[[s1]]Stock and demand list[[/s1]][[s2]]Gaz left on each lace, buttons and nalki in pieces, and what to reorder.[[/s2]]': '[[s1]]اسٹاک اور ڈیمانڈ لسٹ[[/s1]][[s2]]ہر لیس کے باقی گز، بٹن اور نلکی کے باقی پیس، اور کیا دوبارہ منگوانا ہے۔[[/s2]]',
'[[s1]]Supplier payables[[/s1]][[s2]]What you owe each lace and button supplier and how old each bill is.[[/s2]]': '[[s1]]سپلائرز کی واجب ادائیگیاں[[/s1]][[s2]]آپ نے لیس اور بٹن کے ہر سپلائر کو کتنا دینا ہے اور ہر بل کتنا پرانا ہے۔[[/s2]]',
'Part payments and udhaar need tight control. Big lace and button dealers may also need FBR invoices. Our lace shop POS software handles both.':
 'تھوڑی تھوڑی ادائیگیوں اور ادھار پر سخت کنٹرول چاہیے۔ لیس اور بٹن کے بڑے ڈیلرز کو FBR انوائس بھی چاہیے ہو سکتی ہے۔ ہمارا ' + K + ' دونوں سنبھالتا ہے۔',
'Lace shop POS software for every kind of lace and button business': 'لیس اور بٹن کے ہر طرح کے کاروبار کے لیے ' + K,
'From one small shop in the bazaar to a big dealer who sells full rolls, UpTrendPos lace shop POS software fits the way you sell.':
 'بازار کی ایک چھوٹی دکان سے پورے رول بیچنے والے بڑے ڈیلر تک، UpTrendPos ' + K + ' آپ کے بیچنے کے طریقے کے مطابق چلتا ہے۔',
'Lace shop': 'لیس شاپ', 'Shuttle, Milky, Embroidery, Cut Dana and Fancy lace by gaz, each with its own rate.': 'شٹل، مِلکی، کڑھائی والی، کٹ دانہ اور فینسی لیس گز میں، ہر ایک کا اپنا ریٹ۔',
'Button shop': 'بٹن کی دکان', 'Simple, metal and fancy buttons by piece, with size and colour saved on each.': 'سادہ، میٹل اور فینسی بٹن پیس میں، ہر ایک پر سائز اور رنگ محفوظ۔',
'Tailoring material shop': 'درزی کے سامان کی دکان', 'Nalki, bukram and buttons for tailors, on cash or udhaar.': 'درزیوں کے لیے نلکی، بکرم اور بٹن، نقد یا ادھار۔',
'Lace wholesaler': 'لیس کے ہول سیلر', 'Full rolls and packets, a special price list and A4 bills.': 'پورے رول اور پیکٹ، خاص ریٹ لسٹ اور A4 بل۔',
'Supplier to tailors': 'درزیوں کو سپلائی کرنے والے', 'Tailors and boutiques who buy every week, each with a clean khata.': 'ہر ہفتے خریدنے والے درزی اور بوتیک، ہر ایک کا اپنا صاف کھاتہ۔',
'Two lace shops': 'لیس کی دو دکانیں',
'Which plan fits your lace shop?': 'آپ کی لیس شاپ کے لیے کون سا پلان صحیح ہے؟',
'Every plan of our lace shop POS software includes selling by gaz and piece, lace and button fields, price lists, udhaar, suppliers and offline billing. Plans change by branches, users and a few advanced tools.':
 'ہمارے ' + K + ' کے ہر پلان میں گز اور پیس میں فروخت، لیس اور بٹن کے خانے، ریٹ لسٹ، ادھار، سپلائرز اور آف لائن بلنگ شامل ہے۔ پلانز میں فرق برانچوں، یوزرز اور چند ایڈوانس ٹولز کا ہے۔',
'One lace shop': 'لیس کی ایک دکان', 'A busy lace and button dealer': 'لیس اور بٹن کا مصروف ڈیلر',
'One branch and up to 6 users. Adds profit dashboard, barcode labels, FBR invoices, qist and audit trail.': 'ایک برانچ اور 6 یوزرز تک۔ ساتھ میں منافع کا ڈیش بورڈ، بارکوڈ لیبل، FBR انوائس، قسطیں اور آڈٹ ٹریل۔',
'Two shops, one owner': 'دو دکانیں، ایک مالک',
'Lace shop POS software questions': K + ' کے بارے میں سوالات',
'Can I sell lace by gaz?': 'کیا میں لیس گز کے حساب سے بیچ سکتا ہوں؟',
'Yes. Type 10 gaz, 2.5 gaz or 0.25 gaz on the bill. The amount and the stock are worked out for you.': 'جی ہاں۔ بل پر 10 گز، 2.5 گز یا 0.25 گز لکھیں۔ رقم اور اسٹاک کا حساب خود ہو جاتا ہے۔',
'Can I sell a full roll and also cut pieces of the same lace?': 'کیا میں ایک ہی لیس کا پورا رول بھی بیچ سکتا ہوں اور کاٹ کر بھی؟',
'Yes. Tell the system how many gaz are in the roll. A full roll and loose gaz can stand on the same bill, and stock drops in gaz.': 'جی ہاں۔ سسٹم کو بتائیں کہ رول میں کتنے گز ہیں۔ پورا رول اور کھلے گز ایک ہی بل پر آ سکتے ہیں، اور اسٹاک گز میں کم ہوتا ہے۔',
'Can I sell buttons by piece and buy them by packet?': 'کیا میں بٹن پیکٹ میں خرید کر پیس میں بیچ سکتا ہوں؟',
'Yes. You set how many pieces are in one packet, dozen or box. You buy by packet and sell by piece.': 'جی ہاں۔ آپ لکھتے ہیں کہ ایک پیکٹ، درجن یا ڈبے میں کتنے پیس ہیں۔ پیکٹ میں خریدیں اور پیس میں بیچیں۔',
'What do I do first to sell by gaz?': 'گز میں بیچنے کے لیے پہلے کیا کروں؟',
'Message us on WhatsApp before you add your laces. Our team turns on gaz for your shop, checks that your app is up to date and shows you how to type a roll size. The demo is free.':
 'لیس شامل کرنے سے پہلے ہمیں واٹس ایپ پر میسج کریں۔ ہماری ٹیم آپ کی دکان کے لیے گز کھول دیتی ہے، دیکھ لیتی ہے کہ آپ کی ایپ اپڈیٹ ہے، اور رول کا سائز لکھنا سکھاتی ہے۔ ڈیمو مفت ہے۔',
'Do I get a ready list of laces?': 'کیا مجھے لیسوں کی تیار فہرست ملتی ہے؟',
'No. Lace names and designs are different in every shop, so you add your own. You can also send us your list, and our team helps you load it with your opening stock.':
 'نہیں۔ ہر دکان میں لیس کے نام اور ڈیزائن الگ ہوتے ہیں، اس لیے آپ اپنی لیسیں خود شامل کرتے ہیں۔ آپ اپنی فہرست ہمیں بھی بھیج سکتے ہیں، اور ہماری ٹیم اسے شروع کے اسٹاک کے ساتھ ڈالنے میں مدد کرتی ہے۔',
'Can a customer pay part now and the rest later?': 'کیا گاہک کچھ رقم ابھی اور باقی بعد میں دے سکتا ہے؟',
"Yes. The bill shows received and remaining, and the balance goes into the customer's khata. Send a reminder or a statement on WhatsApp.":
 'جی ہاں۔ بل پر وصول شدہ اور باقی رقم نظر آتی ہے، اور باقی رقم گاہک کے کھاتے میں چلی جاتی ہے۔ یاد دہانی یا اسٹیٹمنٹ واٹس ایپ پر بھیجیں۔',
'Can I give a lower rate to a bulk buyer?': 'کیا میں تھوک گاہک کو کم ریٹ دے سکتا ہوں؟',
'Yes. Make a special price list for wholesale customers. The counter customer still pays the normal rate.': 'جی ہاں۔ تھوک گاہکوں کے لیے خاص ریٹ لسٹ بنائیں۔ کاؤنٹر کا گاہک عام ریٹ ہی دیتا ہے۔',
'Yes. Billing goes on offline on the Windows and Android apps, and the data is sent when the internet is back.': 'جی ہاں۔ ونڈوز اور اینڈرائیڈ ایپس پر بلنگ آف لائن چلتی رہتی ہے، اور انٹرنیٹ واپس آنے پر ڈیٹا بھیج دیا جاتا ہے۔',
'Which device and printer do I need?': 'مجھے کون سی ڈیوائس اور پرنٹر چاہیے؟',
'A Windows laptop, an Android phone or tablet, or a browser. A thermal receipt printer is enough for the counter.': 'ونڈوز لیپ ٹاپ، اینڈرائیڈ فون یا ٹیبلیٹ، یا براؤزر۔ کاؤنٹر کے لیے تھرمل رسید پرنٹر کافی ہے۔',
'I also do stitching. Can I use it?': 'میں سلائی کا کام بھی کرتا ہوں۔ کیا میں اسے استعمال کر سکتا ہوں؟',
'We have a separate setup for tailor shops, with sizes and delivery dates. See our [[a1]]tailor shop POS software[[/a1]], or contact us and we will show you what fits your shop.':
 'ٹیلر شاپ کے لیے ہمارا الگ سیٹ اپ ہے، جس میں ناپ اور ڈیلیوری کی تاریخ ہوتی ہے۔ ہمارا [[a1]]ٹیلر شاپ POS سافٹ ویئر[[/a1]] دیکھیں، یا ہم سے رابطہ کریں اور ہم بتائیں گے کہ آپ کی دکان کے لیے کیا صحیح ہے۔',
'Yes. The app works in Urdu or English. Change it from the side menu, or on the login screen. Bills can print in Urdu, English or both.': 'جی ہاں۔ ایپ اردو یا انگریزی میں چلتی ہے۔ زبان سائیڈ مینیو سے یا لاگ اِن اسکرین پر بدلیں۔ بل اردو، انگریزی یا دونوں میں پرنٹ ہو سکتے ہیں۔',
'How much does lace shop POS software cost?': K + ' کی قیمت کتنی ہے؟',
'It depends on your plan. There is a 7-day free trial, and after that you pay monthly or yearly. See all prices on our [[a1]]pricing page[[/a1]].': 'یہ آپ کے پلان پر منحصر ہے۔ پہلے 7 دن کی مفت آزمائش ہے، اس کے بعد ماہانہ یا سالانہ ادائیگی کریں۔ تمام قیمتیں ہمارے [[a1]]قیمتوں کے صفحے[[/a1]] پر دیکھیں۔',
'[[a1]]Tailor Shop & Boutique[[/a1]] [[a2]]Clothing & Garments[[/a2]] [[a3]]Undergarments & Hosiery[[/a3]] [[a4]]Artificial Jewellery[[/a4]] [[a5]]All 30+ business types[[/a5]]':
 '[[a1]]ٹیلر شاپ اور بوتیک[[/a1]] [[a2]]کپڑے اور گارمنٹس[[/a2]] [[a3]]انڈر گارمنٹس اور ہوزری[[/a3]] [[a4]]آرٹیفیشل جیولری[[/a4]] [[a5]]تمام 30+ کاروبار[[/a5]]',
'Learn how': 'سیکھیں', 'Learn how to run your lace shop in UpTrendPos': 'اپنی لیس شاپ UpTrendPos میں کیسے چلائیں',
'Step-by-step Help Center guides with pictures of each screen.': 'ہیلپ سینٹر میں ہر کام قدم بہ قدم تصویروں کے ساتھ سمجھایا گیا ہے۔',
'[[a1]]Categories, units and product settings[[/a1]] [[a2]]Add products[[/a2]] [[a3]]Make a sale[[/a3]] [[a4]]Give udhaar and collect payments[[/a4]] [[a5]]All features[[/a5]] [[a6]]Plans and prices[[/a6]]':
 f'[[a1]]{g[0]}[[/a1]] [[a2]]{g[1]}[[/a2]] [[a3]]{g[2]}[[/a3]] [[a4]]{g[3]}[[/a4]] [[a5]]تمام فیچرز[[/a5]] [[a6]]قیمتیں اور پلان[[/a6]]',
'Written and checked against the live app by the [[s1]]UpTrendPos team[[/s1]] in Sahiwal, Pakistan. Last updated [[t2]]31 December 2026[[/t2]]. Something not clear? [[a3]]Ask us[[/a3]].':
 'یہ صفحہ ساہیوال، پاکستان میں [[s1]]UpTrendPos ٹیم[[/s1]] نے لائیو ایپ سے ملا کر لکھا اور چیک کیا۔ آخری اپڈیٹ [[t2]]31 دسمبر 2026[[/t2]]۔ کچھ واضح نہیں؟ [[a3]]ہم سے پوچھیں[[/a3]]۔',
'Try UpTrendPos in your lace shop for 7 days': 'اپنی لیس شاپ میں UpTrendPos کو 7 دن آزمائیں',
'Add your first laces and buttons today and make your first bill in gaz, or message us and we will set it up with you. Simple lace shop POS software for Pakistani lace, button and tailoring material shops.':
 'آج ہی اپنی پہلی لیس اور بٹن شامل کریں اور گز میں پہلا بل بنائیں، یا ہمیں میسج کریں اور ہم آپ کے ساتھ سیٹ اپ کر دیں گے۔ پاکستان میں لیس، بٹن اور درزی کے سامان کی دکانوں کے لیے آسان ' + K + '۔',
# attributes
'Lace Shop POS Software in Pakistan | UpTrendPos': 'لیس اور بٹن شاپ کا POS سافٹ ویئر | UpTrendPos',
'Lace shop POS software for Pakistan. Sell lace and bukram by gaz, buttons by piece or packet, print the bill and keep udhaar. Works offline.':
 'پاکستان کے لیے ' + K + '۔ لیس اور بکرم گز میں، بٹن پیس یا پیکٹ میں بیچیں، بل پرنٹ کریں اور ادھار کھاتہ رکھیں۔ آف لائن بھی چلتا ہے۔',
'lace shop POS software, lace and button shop software, tailoring material shop software, button shop software': K + ', لیس اور بٹن کی دکان کا سافٹ ویئر, درزی کے سامان کی دکان کا سافٹ ویئر, بٹن شاپ سافٹ ویئر',
'Animated diagram: UpTrendPos at the centre with its tools circling it. It shows common shop problems and the fix: 10 gaz x Rs 70 = Rs 700, 1 roll = 20 gaz, Balance Rs 440 on the khata, Search by name or design, Buy by packet, sell by piece, Bills keep running.':
 'متحرک خاکہ: درمیان میں UpTrendPos اور اس کے گرد گھومتے ٹولز۔ یہ دکان کے عام مسائل اور ان کا حل دکھاتا ہے: Rs 70 کے ریٹ پر 10 گز کے Rs 700، 1 رول میں 20 گز، کھاتے میں باقی Rs 440، نام یا ڈیزائن سے تلاش، پیکٹ میں خریدیں اور پیس میں بیچیں، بل چلتے رہتے ہیں۔',
'Lace shop highlights': 'لیس شاپ کی خاص باتیں',
'Lace shop software on a tablet at the counter: Shuttle, Milky and Cut Dana lace in gaz, metal buttons and nalki in pieces, with lace rolls and buttons beside it':
 'کاؤنٹر پر ٹیبلیٹ میں لیس شاپ سافٹ ویئر: شٹل، مِلکی اور کٹ دانہ لیس گز میں، میٹل بٹن اور نلکی پیس میں، ساتھ لیس کے رول اور بٹن',
'Lace details saved on the phone in lace shop POS software: lace type, size, made in, colour and design number, and a customer khata with the remaining balance':
 K + ' میں فون پر محفوظ لیس کی تفصیل: قسم، سائز، کہاں کی بنی، رنگ اور ڈیزائن نمبر، اور باقی رقم کے ساتھ گاہک کا کھاتہ',
'Thermal bill from a lace shop: 10 gaz of lace and 1 full roll of 40 gaz on one bill, net total 2,500 Rs, fully paid': 'لیس کی دکان کا تھرمل بل: ایک ہی بل پر 10 گز لیس اور 40 گز کا 1 پورا رول، کل 2,500 روپے، پوری رقم وصول',
'Thermal bill from a lace shop for a bulk buyer: 8 rolls, 320 gaz, net total 16,640 Rs, received 10,000 and remaining 6,640': 'لیس کی دکان سے تھوک گاہک کا تھرمل بل: 8 رول، 320 گز، کل 16,640 روپے، وصول 10,000 اور باقی 6,640',
'Lace shop POS hardware: Windows PC, barcode scanner, receipt printer, owner phone and small Type-C printer': 'لیس شاپ کے POS آلات: ونڈوز کمپیوٹر، بارکوڈ اسکینر، رسید پرنٹر، مالک کا فون اور چھوٹا Type-C پرنٹر',
'How lace shop software works: add laces, enter stock in gaz, type the gaz on the bill, print or send it, and see stock, balance and profit':
 'لیس شاپ سافٹ ویئر کیسے کام کرتا ہے: لیس شامل کریں، اسٹاک گز میں لکھیں، بل پر گز لکھیں، پرنٹ کریں یا بھیجیں، اور اسٹاک، باقی رقم اور منافع دیکھیں',
}
d = json.load(open(s + '.tm.json')); used = set(); miss = 0
for k in ('units', 'attrs'):
    for u in d[k]:
        e = u['en'].replace('\u00a0', ' ')
        if e in T:
            u['ur'] = T[e]; used.add(e)
        elif not u['ur'] and not any(c.isalpha() for c in e.replace('Rs', '').replace('[[s1]]', '').replace('[[/s1]]', '')):
            u['ur'] = e  # Rs amounts stay as they are
        if not u['ur']:
            miss += 1; print('MISSING', u['id'], repr(u['en']))
print('unused', [x[:60] for x in T if x not in used], 'missing', miss)
json.dump(d, open(s + '.ur.json', 'w'), ensure_ascii=False, indent=1)
st = [["ہر رقم ہاتھ سے نکالنا", "ruler", "b", "10 گز کے Rs 700", "گز لکھیں، رقم تیار", "گز"],
      ["رول کا اسٹاک اندازے پر", "layers", "g", "1 رول میں 20 گز", "جتنا کٹے اتنا اسٹاک کم", "رول"],
      ["باقی رقم رجسٹر میں", "book", "y", "کھاتے میں باقی Rs 440", "واٹس ایپ پر بھیجیں", "ادھار"],
      ["لیس کے سینکڑوں ریٹ", "search", "t", "نام یا ڈیزائن سے تلاش", "ریٹ پہلے سے محفوظ", "تلاش"],
      ["پیکٹ کھلا، گنتی گم", "box", "g", "پیکٹ میں خریدیں، پیس میں بیچیں", "بٹن اور نلکی پیس میں", "بٹن"],
      ["لوڈشیڈنگ سے بلنگ بند", "offline", "b", "بل چلتے رہتے ہیں", "آن لائن ہوتے ہی سنک", "آف لائن"]]
json.dump(st, open(s + '.stage.json', 'w'), ensure_ascii=False)
