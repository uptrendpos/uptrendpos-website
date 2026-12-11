"""UpTrendPos plan feature-list banners v2 (11 Dec 2026): Basic 57, Pro 66, Enterprise 78 features, English + Urdu.
Design 1080x1350 CSS (4:5, native Facebook/Instagram feed size), rendered at 2x = 2160x2700 PNG for social,
Meta upload copy 1640x2048, and a vector PDF for the website download (the host CDN shrinks images to 1600 px).
Social safe zone: 4:5 is never cropped in the feed; content keeps 56 px from the sides (Instagram grid crops ~34 px).
Logo left on English, right on Urdu. Feature lists follow the app plan lists (Abdul's 3 plan banners, Dec 2026).
No prices on the banner.
python3 plan_banner.py <en|ur> <basic|pro|enterprise>  -> /home/claude/banner/plan_<plan>_<lang>.html"""
import sys, re
from bs4 import BeautifulSoup, NavigableString
import segno

L, PLAN = sys.argv[1], sys.argv[2]
UR = L == 'ur'
OUT = '/home/claude/banner/'

# ---------- data ----------
# (key, EN title, UR title, icon, colour)
CATS = [
    ('sell', 'Selling at the Counter', 'کاؤنٹر پر فروخت', 'cart', 'blue'),
    ('wt', 'Weight & Measure', 'وزن اور پیمائش', 'scale', 'orange'),
    ('cust', 'Customers & Udhaar', 'گاہک اور ادھار', 'users', 'green'),
    ('stock', 'Stock & Purchases', 'اسٹاک اور خریداری', 'box', 'green'),
    ('price', 'Prices & Offers', 'قیمتیں اور آفرز', 'tag', 'orange'),
    ('money', 'Money & Accounts', 'رقم اور حسابات', 'wallet', 'yellow'),
    ('bills', 'Bills & Printing', 'بل اور پرنٹنگ', 'file', 'blue'),
    ('staff', 'Staff & Payroll', 'عملہ اور پے رول', 'staff', 'purple'),
    ('rep', 'Reports', 'رپورٹس', 'chart', 'blue'),
    ('safe', 'Data Safety', 'ڈیٹا کی حفاظت', 'shield', 'purple'),
    ('setup', 'Setup & Language', 'سیٹ اپ اور زبان', 'gear', 'green'),
]
# (category, EN, UR, first plan that has it: 1 Basic, 2 Pro, 3 Enterprise)
F = [
    ('sell', 'Fast billing, returns & udhaar', 'تیز بلنگ، واپسی اور ادھار', 1),
    ('sell', '20 quick product buttons', '20 فوری پروڈکٹ بٹن', 1),
    ('sell', 'Keyboard shortcuts (F-keys)', 'کی بورڈ شارٹ کٹس (F-keys)', 1),
    ('sell', 'Hold, recall & exchange', 'بل روکیں، واپس لائیں اور تبادلہ', 1),
    ('sell', 'Shared counter, many cashiers', 'ایک کاؤنٹر، کئی کیشئرز', 1),
    ('sell', 'Offline billing, auto sync', 'آف لائن بلنگ، خودکار سنک', 1),
    ('sell', 'Sales orders', 'سیلز آرڈرز', 3),
    ('sell', 'Salesman on each sale', 'ہر سیل پر سیلز مین', 3),
    ('wt', 'Daily Weight Book', 'روزانہ وزن کھاتہ', 1),
    ('wt', 'Weighing-scale barcodes', 'کانٹے (ترازو) کے بارکوڈ', 1),
    ('wt', 'Packing units (carton / piece)', 'پیکنگ یونٹس (کارٹن / پیس)', 1),
    ('wt', 'Container weight (tare)', 'برتن کا وزن (ٹیئر)', 1),
    ('wt', 'Maund & ton display', 'من اور ٹن میں اسٹاک', 1),
    ('cust', 'Customer ledger (udhaar khata)', 'گاہک کا کھاتہ (ادھار کھاتہ)', 1),
    ('cust', 'WhatsApp payment reminders', 'واٹس ایپ پر ادائیگی کی یاد دہانی', 1),
    ('cust', 'Customer CRM & offers', 'گاہکوں کا ریکارڈ اور آفرز', 1),
    ('cust', 'Party set-off', 'پارٹی سیٹ آف', 1),
    ('cust', 'Areas & routes', 'علاقے اور روٹس', 1),
    ('cust', 'Installments (qist)', 'قسطیں', 2),
    ('stock', 'Stock list with alerts', 'الرٹس کے ساتھ اسٹاک لسٹ', 1),
    ('stock', 'Damage & stock count', 'نقصان اور اسٹاک گنتی', 1),
    ('stock', 'Branch stock transfers', 'برانچوں کے درمیان اسٹاک ٹرانسفر', 1),
    ('stock', 'Purchase orders & GRN', 'پرچیز آرڈر اور مال کی وصولی', 1),
    ('stock', 'Reorder list', 'دوبارہ منگوانے کی فہرست', 1),
    ('stock', 'Batch & expiry alerts', 'بیچ نمبر اور ایکسپائری الرٹس', 1),
    ('stock', 'Stock dashboard & ABC', 'اسٹاک ڈیش بورڈ اور ABC تجزیہ', 1),
    ('stock', 'Size & colour variants', 'سائز اور رنگ والی پروڈکٹس', 1),
    ('stock', 'Barcode & price labels', 'بارکوڈ اور قیمت کے لیبل', 2),
    ('stock', 'One barcode, many products', 'کئی پروڈکٹس کے لیے ایک بارکوڈ', 2),
    ('price', 'Price lists & dated offers', 'قیمتوں کی فہرستیں اور تاریخوں والی آفرز', 1),
    ('price', 'Discount limits', 'ڈسکاؤنٹ کی حد', 1),
    ('price', 'Promotions', 'پروموشنز', 3),
    ('price', 'Deals & bundles', 'ڈیلز اور بنڈل', 3),
    ('money', 'Cash counter shifts', 'کیش کاؤنٹر شفٹس', 1),
    ('money', 'Cash, bank & cheques', 'کیش، بینک اور چیک', 1),
    ('money', 'Expenses & income', 'اخراجات اور آمدنی', 1),
    ('money', 'Double-entry accounts', 'ڈبل انٹری حسابات', 1),
    ('money', 'Day-end bank sweep', 'دن کے آخر میں بینک سویپ', 1),
    ('money', 'Budgets, recurring & year-end', 'بجٹ، بار بار والے اندراج اور سال کی کلوزنگ', 1),
    ('money', 'Owner approvals', 'مالک کی منظوری', 1),
    ('money', 'Fixed assets', 'فکسڈ اثاثے', 3),
    ('bills', 'Printer settings (80/58mm, A4)', 'پرنٹر کی سیٹنگ (80/58mm, A4)', 1),
    ('bills', 'Bill design & customization', 'بل کا ڈیزائن اور کسٹمائزیشن', 1),
    ('bills', 'Bills on WhatsApp', 'واٹس ایپ پر بل', 1),
    ('bills', 'Signatures & premium styles', 'دستخط اور پریمیم اسٹائلز', 1),
    ('bills', 'Print on your letterhead', 'اپنے لیٹر ہیڈ پر پرنٹ', 1),
    ('bills', 'Product picture on the bill', 'بل پر پروڈکٹ کی تصویر', 1),
    ('bills', 'Bill barcode & amount in words', 'بل کا بارکوڈ اور رقم الفاظ میں', 1),
    ('bills', 'FBR invoices with QR code', 'QR کوڈ کے ساتھ FBR انوائس', 2),
    ('bills', 'White-label bills (no badge)', 'وائٹ لیبل بل (ہمارے نشان کے بغیر)', 2),
    ('bills', 'Online bill share links', 'بل شیئر کرنے کے آن لائن لنکس', 2),
    ('bills', 'Tax engine (multi-rate)', 'ٹیکس انجن (کئی ریٹ)', 3),
    ('staff', 'Users & access control', 'یوزرز اور رسائی کا کنٹرول', 1),
    ('staff', 'Staff commission', 'عملے کا کمیشن', 1),
    ('staff', 'Attendance with PIN', 'پن کوڈ سے حاضری', 3),
    ('staff', 'Salaries & payroll', 'تنخواہیں اور پے رول', 3),
    ('staff', 'Advanced payroll & leave', 'ایڈوانس پے رول اور چھٹیاں', 3),
    ('rep', '16 ready reports (Excel / PDF)', '16 تیار رپورٹس (Excel / PDF)', 1),
    ('rep', 'Peak hours', 'رش کے اوقات', 1),
    ('rep', 'Dead stock report', 'ڈیڈ اسٹاک رپورٹ', 1),
    ('rep', 'Monthly closing & overview', 'ماہانہ کلوزنگ اور جائزہ', 1),
    ('rep', 'Profit dashboard (P&L)', 'منافع کا ڈیش بورڈ (P&L)', 2),
    ('rep', 'Premium reports', 'پریمیم رپورٹس', 3),
    ('safe', '2-step login & auto-lock', 'دو مرحلوں والا لاگ اِن اور آٹو لاک', 1),
    ('safe', 'Alerts & morning briefing', 'الرٹس اور صبح کی بریفنگ', 1),
    ('safe', 'Sync, backup & restore', 'سنک، بیک اپ اور ریسٹور', 1),
    ('safe', 'Device management', 'ڈیوائسز کا انتظام', 1),
    ('safe', 'Audit trail', 'آڈٹ ٹریل', 2),
    ('safe', 'Security log & alerts', 'سیکیورٹی لاگ اور الرٹس', 2),
    ('setup', 'Ready for your business type', 'آپ کے کاروبار کی قسم کے لیے تیار', 1),
    ('setup', 'Custom product fields', 'اپنی مرضی کی پروڈکٹ فیلڈز', 1),
    ('setup', 'Ask for a new field', 'نئی فیلڈ کی درخواست', 1),
    ('setup', 'Appearance & dark mode', 'شکل و صورت اور ڈارک موڈ', 1),
    ('setup', 'Urdu app & Urdu bills', 'اردو ایپ اور اردو بل', 1),
    ('setup', 'Help inside the app', 'ایپ کے اندر مدد', 1),
    ('setup', 'Notes', 'نوٹس', 1),
    ('setup', 'Import from Excel', 'Excel سے امپورٹ', 3),
    ('setup', 'Product photos', 'پروڈکٹ کی تصویریں', 3),
]
LEVEL = {'basic': 1, 'pro': 2, 'enterprise': 3}[PLAN]
ITEMS = [f for f in F if f[3] <= LEVEL]
N = len(ITEMS)
assert N == {'basic': 57, 'pro': 66, 'enterprise': 78}[PLAN], N

PLANS = {
    'basic': dict(name='Basic', tag=('STARTER', 'شروعات کے لیے'), acc='#16a34a', acc2='#0f8a3c', tint='#e6f6ec', blob='#c9efd6',
                  branches=('1 branch', '1 برانچ'), users=('3 users', '3 یوزرز'),
                  sub=('Billing, stock, udhaar and accounts in one app', 'بلنگ، اسٹاک، ادھار اور حسابات، سب ایک ایپ میں'),
                  up=('Need more?', 'مزید چاہیے؟', 'Pro adds FBR invoices, barcode labels, installments, audit trail and more.',
                      'Pro میں FBR انوائس، بارکوڈ لیبل، قسطیں، آڈٹ ٹریل اور بہت کچھ شامل ہے۔')),
    'pro': dict(name='Pro', tag=('BUSINESS', 'بڑھتے کاروبار کے لیے'), acc='#1f63e0', acc2='#1748b8', tint='#e7effd', blob='#cfe0fb',
                branches=('1 branch', '1 برانچ'), users=('6 users', '6 یوزرز'),
                sub=('Everything in Basic, plus FBR, barcodes and qist', 'Basic کی ہر چیز، ساتھ میں FBR، بارکوڈ اور قسطیں'),
                up=('Growing fast?', 'کاروبار تیزی سے بڑھ رہا ہے؟', 'Enterprise adds payroll, promotions, sales orders, tax engine and more.',
                    'Enterprise میں پے رول، پروموشنز، سیلز آرڈرز، ٹیکس انجن اور بہت کچھ شامل ہے۔')),
    'enterprise': dict(name='Enterprise', tag=('ALL MODULES ON', 'تمام ماڈیول آن'), acc='#7c3aed', acc2='#5b21b6', tint='#f1eafe', blob='#e2d4fd',
                       branches=('2 branches', '2 برانچیں'), users=('9 users', '9 یوزرز'),
                       sub=('Everything in Pro, plus payroll, promotions and sales orders', 'Pro کی ہر چیز، ساتھ میں پے رول، پروموشنز اور سیلز آرڈرز'),
                       up=('Need more branches or users?', 'مزید برانچیں یا یوزرز چاہئیں؟', 'Ask us for a quote for your business.',
                           'اپنے کاروبار کے لیے ہم سے قیمت پوچھیں۔')),
}
PL = PLANS[PLAN]
ADDED = {2: ('Added in Pro', 'Pro میں شامل'), 3: ('Enterprise only', 'صرف Enterprise میں')}.get(LEVEL)

# ---------- QR codes ----------
wa_txt = 'Hi, I want to know about the UpTrendPos %s plan' % PL['name']
segno.make('https://wa.me/923192223292?text=' + wa_txt.replace(' ', '%20').replace(',', '%2C'), error='m').save(
    OUT + 'qr_plan_wa_%s.png' % PLAN, scale=10, border=1, dark='#121a3d')
segno.make('https://uptrendpos.com/%spos-software-pricing/' % ('ur/' if UR else ''), error='m').save(
    OUT + 'qr_plan_price_%s.png' % L, scale=10, border=1, dark='#121a3d')


def t(en, ur, cls=''):
    if UR:
        return f'<span class="u {cls}">{ur}</span>'
    return f'<span class="{cls}">{en}</span>' if cls else en


def sv(paths, c='#fff', w=2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'


def P(*d):
    return ''.join(f'<path d="{x}"/>' for x in d)


ICONS = {
    'cart': P('M3 4h2l2.3 10.6a2 2 0 0 0 2 1.6h7.6a2 2 0 0 0 1.9-1.5L20.5 8H6.1') + '<circle cx="10" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/>',
    'scale': P('M12 3v17', 'M7.5 20h9', 'M5 7h14', 'M5 7l-3 6.5a3.2 3.2 0 0 0 6 0z', 'M19 7l-3 6.5a3.2 3.2 0 0 0 6 0z') + '<circle cx="12" cy="4.5" r="1.3"/>',
    'users': '<circle cx="9" cy="8" r="3.3"/>' + P('M2.8 20a6.2 6.2 0 0 1 12.4 0', 'M16 4.6a3.3 3.3 0 0 1 0 6.6', 'M21.2 20a6.2 6.2 0 0 0-3.8-5.7'),
    'box': P('M21 8 12 3 3 8v8l9 5 9-5z', 'M3 8l9 5 9-5', 'M12 13v8', 'M7.5 5.5l9 5'),
    'tag': P('M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z') + '<circle cx="7.6" cy="7.6" r="1.6"/>',
    'wallet': '<rect x="2.5" y="5.5" width="19" height="14" rx="2.5"/>' + P('M2.5 10h19', 'M16 15h2.5'),
    'file': P('M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z', 'M14 2.5V8h5.5', 'M8.5 13h7', 'M8.5 17h5'),
    'staff': '<rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="10.5" r="2.4"/>' + P('M5.5 16.5a3.8 3.8 0 0 1 7 0', 'M15 10h3', 'M15 13.5h3'),
    'chart': P('M3.5 3.5v17h17', 'M8 16.5v-5', 'M12.5 16.5V7.5', 'M17 16.5v-8'),
    'shield': P('M12 21.5s7.8-3.8 7.8-9.8V5.3L12 2.5 4.2 5.3v6.4c0 6 7.8 9.8 7.8 9.8z', 'M8.8 12l2.2 2.2 4.3-4.4'),
    'gear': '<circle cx="12" cy="12" r="3"/>' + P('M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z'),
    'branch': P('M3 21h18', 'M5 21V8l7-5 7 5v13', 'M9.5 21v-6h5v6'),
    'invoice': P('M6 2.5h12v19l-3-2-3 2-3-2-3 2z', 'M9 8h6', 'M9 12h6', 'M9 16h3'),
    'up': P('M12 19V5', 'M5.5 11.5 12 5l6.5 6.5'),
    'phone': P('M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.96.4 1.9.7 2.8a2 2 0 0 1-.45 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.9.6 2.8.7a2 2 0 0 1 1.7 2z'),
}
STAR = '<svg viewBox="0 0 24 24"><path fill="#121a3d" d="M12 3.2l2.6 5.5 6 .8-4.4 4.2 1.1 6-5.3-2.9-5.3 2.9 1.1-6L3.4 9.5l6-.8z"/></svg>'
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 12.5l3.7 3.6 7.3-7.6"/></svg>'
WA = ('<svg viewBox="0 0 32 32"><path fill="#fff" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3Zm0 23.4c-2.1 0-4.1-.6-5.8-1.7l-.4-.2-3.8 1.2 1.2-3.7-.3-.4a10.5 10.5 0 0 1-1.7-5.7C5.2 10 10 5.3 16 5.3S26.8 10 26.8 15.8 22 26.4 16 26.4Zm5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.3 1.4 3.6c.2.2 2.4 3.6 5.8 5 .8.4 1.4.6 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4Z"/></svg>')

GRAD = {'blue': ('#3b82f6', '#1d4ed8'), 'green': ('#34c26b', '#15803d'), 'orange': ('#ffa94d', '#f0661d'),
        'yellow': ('#ffd84d', '#f5a700'), 'purple': ('#a78bfa', '#6d28d9')}

CSS = '''
@font-face{font-family:P;font-weight:400;src:url(poppins-latin-400-normal.woff2)}
@font-face{font-family:P;font-weight:500;src:url(poppins-latin-500-normal.woff2)}
@font-face{font-family:P;font-weight:600;src:url(poppins-latin-600-normal.woff2)}
@font-face{font-family:P;font-weight:700;src:url(poppins-latin-700-normal.woff2)}
@font-face{font-family:P;font-weight:800;src:url(poppins-latin-800-normal.woff2)}
@font-face{font-family:J;src:url(jnn.woff2)}
@page{size:1080px 1350px;margin:0}
:root{--ink:#121a3d;--mut:#5a6382;--acc:%(acc)s;--acc2:%(acc2)s;--tint:%(tint)s;--blob:%(blob)s;--yel:#FFD21F}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:P,sans-serif;color:var(--ink);background:#f6f8fc;position:relative;display:flex;flex-direction:column;padding:42px 56px 40px}
svg{flex:none;display:block}
.bg{position:absolute;inset:0;overflow:hidden;z-index:0}
.bg i{position:absolute;border-radius:50%%}
.bg .b1{width:760px;height:760px;right:-300px;top:-340px;background:radial-gradient(circle at 40%% 60%%,var(--blob) 0,var(--blob) 46%%,rgba(255,255,255,0) 70%%)}
.bg .b2{width:620px;height:620px;left:-300px;bottom:-260px;background:radial-gradient(circle,#fff3b8 0,#fff3b8 40%%,rgba(255,255,255,0) 70%%)}
.bg .b3{width:420px;height:420px;left:38%%;top:-260px;background:radial-gradient(circle,#ffffff 0,rgba(255,255,255,0) 70%%)}
.bg .dots{position:absolute;right:56px;top:170px;width:260px;height:120px;border-radius:0;background-image:radial-gradient(rgba(18,26,61,.13) 1.4px,transparent 1.6px);background-size:16px 16px}
.wrap{position:relative;z-index:1;display:flex;flex-direction:column;flex:1;min-height:0}
.hd{display:flex;align-items:center;justify-content:space-between}
.ur .hd{flex-direction:row-reverse}
.logo{width:236px;height:64px;background:#fff;border-radius:16px;display:flex;align-items:center;justify-content:center;gap:7px;box-shadow:0 10px 28px rgba(18,26,61,.12)}
.logo .g{background:#1ba548;color:#fff;font:700 27px/1 P;padding:7px 10px 9px;border-radius:8px;letter-spacing:-.3px}
.logo .p{position:relative;color:#1f5fd6;font:700 30px/1 P;padding-bottom:5px}
.logo .p i{position:absolute;bottom:-5px;height:4px;width:17px;border-radius:3px}
.pill{display:flex;align-items:center;gap:12px;background:#fff;border:1.5px solid rgba(18,26,61,.08);border-radius:40px;padding:13px 24px 13px 18px;box-shadow:0 8px 22px rgba(18,26,61,.08)}
.pill .dot{width:16px;height:16px;border-radius:50%%;background:var(--acc);box-shadow:0 0 0 5px var(--tint)}
.pill b{font:700 17px/1 P;letter-spacing:2.6px;color:var(--ink)}
.pill em{font:600 13px/1 P;letter-spacing:2px;color:var(--acc);font-style:normal}
.pill .sep{width:1px;height:18px;background:rgba(18,26,61,.15)}
.ti{display:flex;align-items:stretch;justify-content:space-between;gap:24px;margin-top:18px}
.ur .ti{flex-direction:row-reverse}
.tl{flex:1;min-width:0}
.kick{font:700 13px/1 P;letter-spacing:2.4px;color:var(--acc);display:flex;align-items:center;gap:10px}
.kick:before{content:"";width:26px;height:3px;border-radius:2px;background:var(--acc)}
h1{font:800 50px/1.06 P;letter-spacing:-1.3px;margin-top:10px;color:var(--ink);white-space:nowrap}
h1 b{color:var(--acc)}
.sub{font:500 17px/1.35 P;color:var(--mut);margin-top:6px}
.chips{display:flex;gap:8px;margin-top:12px;flex-wrap:nowrap}
.chip{display:flex;align-items:center;gap:7px;background:#fff;border-radius:30px;padding:7px 14px 7px 8px;font:600 14px/1 P;color:var(--ink);box-shadow:0 4px 12px rgba(18,26,61,.07);white-space:nowrap}
.chip .ci{width:24px;height:24px;border-radius:50%%;background:var(--tint);display:flex;align-items:center;justify-content:center}
.chip .ci svg{width:14px;height:14px}
.chip.st .ci{background:var(--yel)}
.stat{width:200px;flex:none;border-radius:24px;background:linear-gradient(135deg,#ffe24a 0%%,#ffcf1f 60%%,#ffbf0f 100%%);padding:20px 22px;display:flex;flex-direction:column;justify-content:center;box-shadow:0 14px 30px rgba(245,170,0,.25);position:relative;overflow:hidden}
.stat:after{content:"";position:absolute;width:150px;height:150px;border-radius:50%%;right:-60px;top:-60px;background:rgba(255,255,255,.25)}
.stat .n,.stat .w,.stat .w2{position:relative;z-index:1}
.ur .stat:after{right:auto;left:-60px}
.stat .n{font:800 62px/1 P;letter-spacing:-2px;color:var(--ink)}
.stat .w{font:700 17px/1.25 P;color:var(--ink);margin-top:6px}
.stat .w2{font:500 13px/1.3 P;color:#4d4415;margin-top:4px}
.grid{flex:1;min-height:0;margin-top:16px;display:flex;gap:14px;align-items:flex-start}
.col{flex:1;min-width:0;display:flex;flex-direction:column;gap:10px}
.pool{position:absolute;left:-9999px;top:0;width:313.33px}
.cat{background:#fff;border-radius:16px;padding:11px 13px 7px;box-shadow:0 6px 18px rgba(18,26,61,.07);border:1px solid rgba(18,26,61,.05);position:relative;overflow:hidden}
.cat:before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--cc)}
.ch{display:flex;align-items:center;gap:9px;padding-bottom:7px;margin-bottom:4px;border-bottom:1.5px dashed rgba(18,26,61,.12)}
.ic{width:28px;height:28px;border-radius:9px;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 4px 10px rgba(18,26,61,.12)}
.ic svg{width:16px;height:16px}
.ch h3{font:700 15.5px/1.15 P;color:var(--ink);flex:1;letter-spacing:-.2px}
.cnt{font:700 12px/1 P;color:var(--acc2);background:var(--tint);border-radius:20px;padding:5px 9px}
ul{list-style:none}
li{display:flex;align-items:flex-start;gap:9px;font:500 var(--fs)/1.3 P;color:#273152;padding:var(--lp) 0}
li .k{width:17px;height:17px;border-radius:50%%;background:var(--acc);flex:none;display:flex;align-items:center;justify-content:center;margin-top:calc((var(--fs) * 1.3 - 17px) / 2)}
li .k svg{width:12px;height:12px}
li.add{color:var(--ink);font-weight:700}
li.add .k{background:var(--yel);box-shadow:0 0 0 2px #fff,0 0 0 3.5px #f5b301}
li.add .k svg{width:12px;height:12px}
.up{display:flex;align-items:center;gap:14px;background:#fff;border-radius:16px;padding:9px 18px;box-shadow:0 6px 18px rgba(18,26,61,.07);border-left:5px solid var(--yel);margin-top:2px;flex:none}
.ur .up{border-left:none;border-right:5px solid var(--yel);flex-direction:row-reverse}
.up .ui{width:30px;height:30px;border-radius:10px;background:var(--yel);display:flex;align-items:center;justify-content:center;flex:none}
.up .ui svg{width:20px;height:20px}
.up p{font:500 15.5px/1.3 P;color:var(--ink)}
.up p b{color:var(--acc);font-weight:700}
.ft{flex:none;margin-top:10px;background:linear-gradient(110deg,#121a3d 0%%,#1b2a63 60%%,#16245a 100%%);border-radius:24px;padding:12px 14px;display:flex;align-items:center;gap:16px;position:relative;overflow:hidden;box-shadow:0 14px 30px rgba(18,26,61,.25)}
.ft:before{content:"";position:absolute;width:260px;height:260px;border-radius:50%%;right:160px;top:-170px;background:rgba(255,255,255,.05)}
.qr{background:#fff;border-radius:14px;padding:7px 7px 5px;text-align:center;font:700 11.5px/1.2 P;color:var(--ink);flex:none;width:102px;position:relative}
.qr img{width:88px;height:88px;display:block}
.qr span{display:block;margin-top:4px}
.fc{flex:1;text-align:center;color:#fff;position:relative}
.ready{font:800 26px/1.1 P;letter-spacing:-.5px}
.ready b{color:var(--yel)}
.nums{display:flex;justify-content:center;gap:12px;margin-top:9px}
.num{display:flex;align-items:center;gap:9px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.14);border-radius:40px;padding:5px 15px 5px 5px;font:700 20px/1 P;letter-spacing:.3px}
.num .ni{width:30px;height:30px;border-radius:50%%;display:flex;align-items:center;justify-content:center}
.num .ni svg{width:18px;height:18px}
.web{font:500 13px/1 P;color:rgba(255,255,255,.75);margin-top:9px;display:flex;justify-content:center;gap:8px}
.web i{font-style:normal;opacity:.5}
/* Urdu */
.ur .u{font-family:J;direction:rtl;unicode-bidi:isolate;display:inline-block;word-spacing:.12em;font-weight:400;-webkit-text-stroke:.025em currentColor}
.ur .l{font-family:P;direction:ltr;unicode-bidi:isolate;display:inline-block;line-height:1;margin:0 .2em;word-spacing:0;-webkit-text-stroke:0}
.ur .tl{text-align:right}
.ur .kick{flex-direction:row-reverse;letter-spacing:0}.ur .kick .u{font-size:19px;line-height:1.3}
.ur .kick .l{font-size:13px;font-weight:700}
.ur h1{letter-spacing:0}.ur h1 .u{font-size:62px;line-height:1.3}.ur h1 .l{font-size:52px;font-weight:800;letter-spacing:-1px}
.ur .sub .u{font-size:24px;line-height:1.45}.ur .sub .l{font-size:17px}
.ur .chips{flex-direction:row-reverse}
.ur .chip{flex-direction:row-reverse;padding:5px 8px 5px 14px}.ur .chip .u{font-size:20px;line-height:1.3}.ur .chip .l{font-size:14px;font-weight:700}
.ur .stat{text-align:right}.ur .stat .w .u{font-size:24px;line-height:1.35}.ur .stat .w2 .u{font-size:18px;line-height:1.35}
.ur .ch h3 .u{font-size:22px;line-height:1.3}
.ur li{font-weight:400;line-height:1}.ur li .u{font-size:calc(var(--fs) * 1.34);line-height:1.08}.ur li .l{font-size:calc(var(--fs) * .92);font-weight:500}
.ur li .k{margin-top:calc((var(--fs) * 1.45 - 17px) / 2)}
.ur li.add .u{-webkit-text-stroke:.045em currentColor}.ur li.add .l{font-weight:700}
.ur .up p .u{font-size:22px;line-height:1.4}.ur .up p .l{font-size:15px;font-weight:600}.ur .up p b{font-weight:400}
.ur .ready .u{font-size:36px;line-height:1.3}.ur .ready b{font-weight:400}
.ur .qr span .u{font-size:19px;line-height:1.2}
.ur .pill em .u{font-size:19px;line-height:1.2;letter-spacing:0}
.ur .web .u{font-size:17px;line-height:1.2}
'''
FS0 = {'basic': 15.6, 'pro': 15.5, 'enterprise': 15.4}[PLAN]
CSS = CSS % dict(acc=PL['acc'], acc2=PL['acc2'], tint=PL['tint'], blob=PL['blob'])
CSS = ':root{--fs:%spx;--lp:2px}' % FS0 + CSS


def logo():
    return ('<div class="logo"><span class="g">UpTrend</span><span class="p">POS<i style="left:2px;background:#1f63e0"></i>'
            '<i style="left:22px;background:#FFD21F"></i><i style="left:42px;background:#1ba548"></i></span></div>')


def ic(name, col):
    a, b = GRAD[col]
    stroke = '#121a3d' if col == 'yellow' else '#fff'
    return f'<span class="ic" style="background:linear-gradient(135deg,{a},{b})">{sv(ICONS[name], stroke, 2.1)}</span>'


def cat(key, en, ur, icon, col):
    items = [f for f in ITEMS if f[0] == key]
    lis = ''.join(
        f'<li class="{"add" if lvl == LEVEL and LEVEL > 1 else ""}"><span class="k">{STAR if lvl == LEVEL and LEVEL > 1 else TICK}</span>{t(e, u)}</li>'
        for _, e, u, lvl in items)
    return (f'<div class="cat" style="--cc:linear-gradient(90deg,{GRAD[col][0]},{GRAD[col][1]})"><div class="ch">{ic(icon, col)}'
            f'<h3>{t(en, ur)}</h3><span class="cnt">{len(items)}</span></div><ul>{lis}</ul></div>')


def chip(icon, en, ur, cls=''):
    return f'<span class="chip {cls}"><span class="ci">{sv(ICONS[icon], PL["acc2"], 2.4) if icon else STAR}</span>{t(en, ur)}</span>'


name = PL['name']
h1 = t(f'{name} Plan: <b>{N} Features</b>', f'{name} پلان: <b>{N} فیچرز</b>')
chips = (chip('branch', *PL['branches']) + chip('users', *PL['users']) + chip('invoice', 'Unlimited invoices', 'لامحدود انوائس')
         + (chip(None, *ADDED, cls='st') if ADDED else ''))
stat = (f'<div class="stat"><div class="n">{N}</div><div class="w">{t("features ready", "فیچرز تیار")}</div>'
        f'<div class="w2">{t("in one app, on every device", "ایک ایپ میں، ہر ڈیوائس پر")}</div></div>')
up = PL['up']
body = f'''<div class="bg"><i class="b1"></i><i class="b2"></i><i class="b3"></i><i class="dots"></i></div>
<div class="wrap">
<div class="hd">{logo()}<div class="pill"><span class="dot"></span><b>{name.upper()} PLAN</b><span class="sep"></span><em>{t(PL["tag"][0], PL["tag"][1])}</em></div></div>
<div class="ti"><div class="tl"><div class="kick">{t("RETAIL POS SOFTWARE · MADE FOR PAKISTANI SHOPS", "ریٹیل POS سافٹ ویئر · پاکستانی دکانوں کے لیے")}</div>
<h1>{h1}</h1><div class="sub">{t(*PL["sub"])}</div><div class="chips">{chips}</div></div>{stat}</div>
<div class="grid"><div class="col"></div><div class="col"></div><div class="col"></div></div><div class="pool">{"".join(cat(*c) for c in CATS)}</div>
<div class="up"><span class="ui">{sv(ICONS["up"], "#121a3d", 2.6)}</span><p>{t(f"<b>{up[0]}</b> {up[2]}", f"<b>{up[1]}</b> {up[3]}")}</p></div>
<div class="ft"><div class="qr"><img src="qr_plan_wa_{PLAN}.png">{t("<span>WhatsApp us</span>", "<span>واٹس ایپ کریں</span>")}</div>
<div class="fc"><div class="ready">{t("Ready to start? <b>Talk to us</b>", "شروع کرنا چاہتے ہیں؟ <b>ہم سے بات کریں</b>")}</div>
<div class="nums"><span class="num"><span class="ni" style="background:#25d366">{WA}</span>0319 2223292</span><span class="num"><span class="ni" style="background:#1f63e0">{sv(ICONS["phone"], "#fff", 2)}</span>0315 1777384</span></div>
<div class="web"><span>uptrendpos.com</span><i>·</i><span>live.uptrendpos.com</span><i>·</i>{t("<span>7-day free trial</span>", "<span>7 دن کا مفت ٹرائل</span>")}</div></div>
<div class="qr"><img src="qr_plan_price_{L}.png">{t("<span>Full price list</span>", "<span>مکمل قیمتیں</span>")}</div></div>
</div>'''
# Urdu: the plan pill keeps the English plan name, the tag is Urdu
JS = r'''<script>
(async()=>{await document.fonts.ready;
const R=document.documentElement,g=document.querySelector('.grid'),cols=[...g.querySelectorAll('.col')],pool=document.querySelector('.pool');
const cats=[...document.querySelectorAll('.cat')],GAP=10;
function place(){cats.forEach(c=>pool.appendChild(c));const h=cats.map(c=>c.getBoundingClientRect().height);const n=h.length;
 let best=1e9,bestA=null;const a=new Array(n).fill(0);const tot=[0,0,0],cnt=[0,0,0];
 (function rec(k){if(k===n){const m=Math.max(...tot.map((t,i)=>t+GAP*Math.max(0,cnt[i]-1)));if(m<best){best=m;bestA=a.slice();}return;}
  for(let c=0;c<3;c++){if(k===0&&c>0)break;tot[c]+=h[k];cnt[c]++;a[k]=c;const m=tot[c]+GAP*(cnt[c]-1);if(m<best)rec(k+1);tot[c]-=h[k];cnt[c]--;}})(0);
 cats.forEach((c,k)=>cols[bestA[k]].appendChild(c));return best;}
const H=g.getBoundingClientRect().height-2;const set=(fs,lp)=>{R.style.setProperty('--fs',fs+'px');R.style.setProperty('--lp',lp+'px');return place();};
let lo=9,hi=parseFloat(getComputedStyle(R).getPropertyValue('--fs')),lp=1;
if(set(hi,lp)>H){for(let i=0;i<14;i++){const m=(lo+hi)/2;if(set(m,lp)<=H)lo=m;else hi=m;}hi=Math.floor(lo*10)/10;}
let fs=hi;set(fs,lp);while(lp<9&&set(fs,lp+0.25)<=H)lp+=0.25;set(fs,lp);
document.body.dataset.fit=fs.toFixed(1)+'/'+lp.toFixed(2);document.body.classList.add('fitted');})();
</script>'''
html = f'''<!doctype html><html lang="{'ur' if UR else 'en'}"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{L} {PLAN}">{body}{JS}</body></html>'''
if UR:
    soup = BeautifulSoup(html, 'html.parser')
    pat = re.compile(r'(\(?(?:Rs\s)?[A-Za-z0-9][A-Za-z0-9%+,./&()\-]*(?:\s[A-Za-z0-9/][A-Za-z0-9%+,./&()\-]*)*)')
    for el in soup.select('.u'):
        for tn in list(el.find_all(string=True)):
            if tn.parent.get('class') and 'l' in tn.parent.get('class'):
                continue
            parts = pat.split(str(tn))
            if len(parts) == 1:
                continue
            for i, p in enumerate(parts):
                if not p:
                    continue
                if i % 2:
                    sp = soup.new_tag('span', attrs={'class': 'l'}); sp.string = p; tn.insert_before(sp)
                else:
                    tn.insert_before(NavigableString(p))
            tn.extract()
    html = str(soup)
open(f'{OUT}plan_{PLAN}_{L}.html', 'w', encoding='utf-8').write(html)
print('ok', PLAN, L, N)
