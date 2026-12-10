# Instagram section items (Site Kit 1.9.5+). (slug, source, lang, row, caption)
# Sources are Abdul's marketing zips (10 Dec 2026), unpacked under SRC. Reels are cropped to 4:5 around the safe box.
SRC = '/tmp/claude-0/s/489064656644/scratchpad/z/'
B = SRC + 'b/Social Media Ads & Posts/'
R = SRC + 'c/UpTrendPos-Marketing-Kit-19Oct2026/01-Reels-9x16-4K/'
CAR = B + '19-10-2026 Ads Design Eng/UpTrendPos-Carousel-Ad-EN-4K/carousel/English/'
A30E = B + '30-10-2026/Ads-4x5 Eng/Ads-EN/'
A30U = B + '30-10-2026/Ads-4x5-Urdu/Ads-UR/'
P30 = B + '30-10-2026/Social Posts/Posts-EN/'
AGK = B + '23-11-2026/4K_Master_3840_PNG/'
OLD = B + '29-10-2026/'

EN_ROW1 = [
 ('quick-bill', CAR + 'UpTrendPos-Ad-02-Quick-Bill-EN.png', 'Bill in seconds: quick bill, loose or pack sale and a built-in calculator'),
 ('works-offline', P30 + 'UpTrendPos-Post-01-Works-Offline-EN.png', 'Internet gone? Keep billing. Bills save on your device and sync when you are back online'),
 ('solar-electronics', A30E + 'UpTrendPos-Ad-03-Solar-Electronics-CCTV-EN.png', 'Solar, electronics and CCTV shops: serial, warranty and qist in one place'),
 ('udhaar-khata', P30 + 'UpTrendPos-Post-05-Udhaar-Khata-EN.png', 'Digital udhaar khata with partial payments and WhatsApp receipts'),
 ('tailoring', A30E + 'UpTrendPos-Ad-04-Tailoring-Boutique-EN.png', 'Tailors and boutiques: measurements, orders and payments'),
 ('qist-installments', P30 + 'UpTrendPos-Post-06-Qist-Installments-EN.png', 'Sell more on easy qist: installment plans, guarantor and reminders'),
 ('cosmetics', A30E + 'UpTrendPos-Ad-07-Cosmetics-Beauty-EN.png', 'Cosmetics and beauty stores: every shade and every batch, 5,000+ beauty products pre-loaded'),
 ('stock-value', P30 + 'UpTrendPos-Post-07-Stock-Value-EN.png', 'Know your stock value: cost value, retail value and profit any time'),
 ('agri-inputs', A30E + 'UpTrendPos-Ad-10-Agri-Inputs-EN.png', 'Seed, fertilizer and pesticide dealers: crop-season udhaar with clear accounts'),
 ('staff-payroll', P30 + 'UpTrendPos-Post-08-Staff-Payroll-EN.png', 'Every staff member gets an own login: attendance, salaries and commission'),
 ('fbr-invoice', P30 + 'UpTrendPos-Post-09-FBR-Invoice-QR-EN.png', 'FBR invoice and QR code on every bill'),
 ('contact', CAR + 'UpTrendPos-Ad-10-Contact-Free-Demo-EN.png', 'Book your free demo: call or WhatsApp +92 319 2223292'),
]
UR_ROW1 = [
 ('ur-cover', AGK + 'UpTrendPos_UR_01_Cover.png', 'ہر دکان کا اپنا POS سافٹ ویئر، بلنگ سے منافع تک مکمل حساب'),
 ('ur-grocery', OLD + 'UpTrendPOS-03-Grocery-Urdu-Green.jpg', 'کریانہ اسٹور اور مارٹ: سیکنڈوں میں بل، ہر ادھار کا پکا حساب'),
 ('ur-pharmacy-beauty', AGK + 'UpTrendPos_UR_02_Pharmacy_Beauty.png', 'فارمیسی اور بیوٹی اسٹورز کے لیے POS سافٹ ویئر'),
 ('ur-fbr', OLD + 'UpTrendPOS-16-FBR-Urdu.jpg', 'FBR کے مطابق POS: ہر بل پر انوائس نمبر اور QR کوڈ'),
 ('ur-grocery-daily', AGK + 'UpTrendPos_UR_03_Grocery_Daily.png', 'کریانہ اسٹور اور مارٹ کے لیے POS سافٹ ویئر'),
 ('ur-every-device', OLD + 'UpTrendPos-Build-Your-POS-UR.png', 'آپ کی دکان، ہر ڈیوائس پر: اپنا POS خود بنائیں'),
 ('ur-solar-electronics', AGK + 'UpTrendPos_UR_04_Solar_Electronics.png', 'سولر اور الیکٹرونکس شاپس کے لیے POS سافٹ ویئر'),
 ('ur-solar-qist', A30U + 'UpTrendPos-Ad-03-Solar-Electronics-CCTV-UR.png', 'سیریل، وارنٹی اور قسطیں ایک جگہ'),
 ('ur-vehicle', AGK + 'UpTrendPos_UR_05_Vehicle_EV_Auto.png', 'بائیک، کار اور EV شوروم کے لیے POS سافٹ ویئر'),
 ('ur-tailoring', A30U + 'UpTrendPos-Ad-04-Tailoring-Boutique-UR.png', 'ٹیلرز اور بوتیک: ناپ، آرڈر اور ادائیگی'),
 ('ur-clothing-shoes', AGK + 'UpTrendPos_UR_06_Clothing_Fashion.png', 'کپڑوں اور جوتوں کی دکانوں کے لیے POS سافٹ ویئر'),
 ('ur-clothing', A30U + 'UpTrendPos-Ad-06-Clothing-Garments-UR.png', 'ہر سائز، ہر رنگ: ورائٹی اور بارکوڈ ٹیگ'),
 ('ur-jewellery', AGK + 'UpTrendPos_UR_07_Jewellery_Accessories.png', 'جیولری، گھڑیوں اور بیگز کی دکانوں کے لیے POS سافٹ ویئر'),
 ('ur-cosmetics', A30U + 'UpTrendPos-Ad-07-Cosmetics-Beauty-UR.png', 'ہر شیڈ کا ریکارڈ، ہر ایکسپائری پر نظر'),
 ('ur-hardware-building', AGK + 'UpTrendPos_UR_08_Hardware_Building.png', 'ہارڈویئر اور تعمیراتی سامان کے لیے POS سافٹ ویئر'),
 ('ur-hardware', A30U + 'UpTrendPos-Ad-08-Hardware-Sanitary-UR.png', 'بوری، فٹ یا پیس میں بیچیں'),
 ('ur-gifts-sports-agri', AGK + 'UpTrendPos_UR_09_Gifts_Sports_Agri.png', 'گفٹ، اسپورٹس اور زرعی دکانوں کے لیے POS سافٹ ویئر'),
 ('ur-agri', A30U + 'UpTrendPos-Ad-10-Agri-Inputs-UR.png', 'فصل کا ادھار، صاف حساب'),
 ('ur-contact', AGK + 'UpTrendPos_UR_10_Contact_Us.png', 'آج ہی رابطہ کریں، فری لائیو ڈیمو حاصل کریں'),
]
# Business reels (row 2): number, slug, EN caption, UR caption
REELS = [
 ('02','meat','Poultry, meat and seafood shops','پولٹری، گوشت اور سی فوڈ'),
 ('03','crockery','Crockery and household shops','کراکری اور گھریلو سامان'),
 ('05','pharmacy','Pharmacy and medical stores','فارمیسی اور میڈیکل اسٹور'),
 ('06','cosmetics','Cosmetics and beauty stores','کاسمیٹکس اور بیوٹی اسٹور'),
 ('07','baby','Baby and diaper stores','بے بی اور ڈائپر اسٹور'),
 ('08','perfume','Perfume and attar shops','پرفیوم اور عطر شاپ'),
 ('09','clothing','Clothing and garments','کلاتھنگ اور گارمنٹس'),
 ('10','shoes','Shoes and footwear','جوتے اور فٹ ویئر'),
 ('11','tailoring','Tailoring and boutique','ٹیلرنگ اور بوتیک'),
 ('12','undergarments','Undergarments and hosiery','انڈر گارمنٹس اور ہوزری'),
 ('13','bags','Bags and luggage','بیگز اور لگیج'),
 ('14','watch','Watch shops','واچ شاپ'),
 ('15','jewellery','Jewellery and gold shops','جیولری اور گولڈ شاپ'),
 ('16','artificial-jewellery','Artificial jewellery shops','آرٹیفیشل جیولری شاپ'),
 ('18','electrical','Electrical and LED lighting','الیکٹریکل اور LED لائٹنگ'),
 ('19','mobile','Mobile and computer shops','موبائل اور کمپیوٹر شاپ'),
 ('20','battery','Battery shops','بیٹری شاپ'),
 ('21','hardware','Hardware, sanitary and building material','ہارڈویئر، سینیٹری اور بلڈنگ میٹریل'),
 ('22','paint','Paint stores','پینٹ اسٹور'),
 ('23','glass','Glass and aluminium shops','گلاس اور ایلومینیم شاپ'),
 ('24','furniture','Furniture shops','فرنیچر شاپ'),
 ('25','auto-parts','Auto spare parts','آٹو اسپیئر پارٹس'),
 ('26','tyre','Tyre shops','ٹائر شاپ'),
 ('27','vehicle','Vehicle showrooms: bikes, cars and EVs','گاڑیوں اور موٹر سائیکل کے شوروم'),
 ('28','toys','Toys and gift shops','کھلونے اور گفٹ شاپ'),
 ('29','sports','Sports goods','اسپورٹس گڈز'),
 ('30','stationery','Stationery and book shops','اسٹیشنری اور بک شاپ'),
 ('31','agri','Seed, fertilizer and pesticides','بیج، کھاد اور زرعی ادویات'),
 ('32','veterinary','Veterinary stores','ویٹرنری اسٹور'),
]
# Existing media kept (ids), with language and row
KEEP = [
 (3591,'en',1,'https://www.instagram.com/uptrendpos/p/DfH1sIoN48-/','17,000+ medicines pre-loaded for pharmacies',False),
 (3593,'en',1,'https://www.instagram.com/uptrendpos/p/DfRlRi5I8Re/','7,000+ grocery products, carton to piece',False),
 (3594,'en',1,'https://www.instagram.com/uptrendpos/reel/DfPnyB1tcia/','12 clothing items in one go with sizes and colours',True),
 (3596,'en',1,'https://www.instagram.com/uptrendpos/','Quote to sale in one tap for hardware shops',False),
 (3993,'en',1,'https://www.instagram.com/uptrendpos/p/DfH2PgxtTxy/','Vehicle showroom POS: chassis number, installments and model fields',False),
 (3997,'en',1,'https://www.instagram.com/uptrendpos/p/DeZ5MWottXx/','Your mobile is your POS with a Type-C thermal printer',False),
 (3996,'en',1,'https://www.instagram.com/uptrendpos/p/DehvWQqINsP/','Your shop on every device: Windows, Android and web',False),
 (3994,'en',1,'https://www.instagram.com/uptrendpos/p/DekMFTKtruJ/','Send bills on WhatsApp as image or PDF',False),
 (3995,'en',1,'https://www.instagram.com/uptrendpos/p/DekLtkjNGAK/','Design your own invoice with live preview',False),
 (3998,'en',1,'https://www.instagram.com/uptrendpos/p/DeE6ENytI2s/','Pharmacy POS with 17,000+ medicines pre-loaded',False),
 (3590,'ur',1,'https://www.instagram.com/uptrendpos/','نئے کاروبار: ریسٹورنٹ، کول یارڈ، قالین اور پرنٹنگ',False),
 (3999,'ur',1,'https://www.instagram.com/uptrendpos/p/Dee6zUKPEpY/','آپ کا موبائل ہی آپ کا POS',False),
 (4000,'ur',1,'https://www.instagram.com/uptrendpos/p/DeCvSVatzok/','فارمیسی اور میڈیکل اسٹور کے لیے POS',False),
]
