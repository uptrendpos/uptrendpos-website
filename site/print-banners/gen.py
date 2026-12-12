"""UpTrendPos print banners (2 Dec 2026): monthly + one-time pricing and one-time terms, English + Urdu.
English and Urdu share one layout; Urdu text runs right-to-left inside each block.
python3 gen.py <en|ur> <monthly|onetime|terms|setupqist|licqist>  -> out_<kind>_<lang>.html
Urdu (12 Dec 2026): same positions as English, but all Urdu text starts from the RIGHT (rtl inside every card/box)."""
import sys, re
from bs4 import BeautifulSoup, NavigableString

L, KIND = sys.argv[1], sys.argv[2]
UR = L == 'ur'


def t(en, ur, cls=''):
    if UR:
        return f'<span class="u {cls}">{ur}</span>'
    return f'<span class="{cls}">{en}</span>' if cls else en


def sv(paths, c, w=2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'


def P(*d):
    return ''.join(f'<path d="{x}"/>' for x in d)


STORE = P("M3 9l1.6-5h14.8L21 9", "M3 9h18v1.5a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z", "M5 12.5V20h14v-7.5", "M10 20v-4h4v4")
USERS = P("M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2", "M22 21v-2a4 4 0 0 0-3-3.87", "M16 3.13a4 4 0 0 1 0 7.75") + '<circle cx="9" cy="7" r="4"/>'
CROWN = P("M2 19h20", "M3 7l5 5 4-7 4 7 5-5-2 10H5z")
BUILD = '<rect x="4" y="2" width="16" height="20" rx="2"/>' + P("M9 22v-4h6v4", "M8 6h.01", "M12 6h.01", "M16 6h.01", "M8 10h.01", "M12 10h.01", "M16 10h.01", "M8 14h.01", "M12 14h.01", "M16 14h.01")
PEN = P("M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z")
CHECK = P("M20 6 9 17l-5-5")
LOCK = '<rect x="3" y="11" width="18" height="11" rx="2"/>' + P("M7 11V7a5 5 0 0 1 9.9-1")
CAL_X = '<rect x="3" y="4" width="18" height="18" rx="2"/>' + P("M16 2v4", "M8 2v4", "M3 10h18", "m14 14-4 4", "m10 14 4 4")
CAL = '<rect x="3" y="4" width="18" height="18" rx="2"/>' + P("M16 2v4", "M8 2v4", "M3 10h18", "m9 16 2 2 4-4")
PCT = '<circle cx="12" cy="12" r="10"/>' + P("m15 9-6 6") + '<circle cx="9" cy="9" r=".7"/><circle cx="15" cy="15" r=".7"/>'
SHIELD = P("M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z", "m9 12 2 2 4-4")
CASH = '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2"/>' + P("M6 12h.01", "M18 12h.01")
CLOUD = P("M4 14.9A7 7 0 1 1 15.7 8h1.8a4.5 4.5 0 0 1 2.5 8.2", "M12 12v9", "m16 16-4-4-4 4")
DB = '<ellipse cx="12" cy="5" rx="9" ry="3"/>' + P("M3 5v14a9 3 0 0 0 18 0V5", "M3 12a9 3 0 0 0 18 0")
HEAD = P("M3 14h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-7a9 9 0 0 1 18 0v7a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3")
RECEIPT = P("M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z", "M16 8h-6a2 2 0 1 0 0 4h4a2 2 0 1 1 0 4H8", "M12 17.5v-11")
PHONE = P("M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z")
WA = ('<svg viewBox="0 0 32 32"><path fill="#fff" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3Zm0 23.4c-2.1 0-4.1-.6-5.8-1.7l-.4-.2-3.8 1.2 1.2-3.7-.3-.4a10.4 10.4 0 0 1-1.7-5.8C5.2 10 10 5.3 16 5.3S26.8 10 26.8 15.8 22 26.4 16 26.4Zm5.9-7.8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.8.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.1 1.1-1.1 2.7 1.2 3.1 1.3 3.3 2.3 3.6 5.7 5c2.1.9 2.9 1 4 .8.6-.1 1.9-.8 2.2-1.5s.3-1.4.2-1.5-.3-.2-.6-.4Z"/></svg>')
GRID_ICONS = [
    (P("M12 12c-2-2.67-4-4-6-4a4 4 0 1 0 0 8c2 0 4-1.33 6-4Zm0 0c2 2.67 4 4 6 4a4 4 0 0 0 0-8c-2 0-4 1.33-6 4Z"), '#1f63e0', '#eaf1ff'),
    (P("M12 20h.01", "M2 8.82a15 15 0 0 1 20 0", "M5 12.86a10 10 0 0 1 14 0", "M8.5 16.43a5 5 0 0 1 7 0", "M3 3l18 18"), '#1ba548', '#e5f6ea'),
    ('<rect x="2" y="4" width="14" height="10" rx="1.5"/><rect x="14" y="9" width="8" height="11" rx="1.5"/>' + P("M6 18h6"), '#d99a00', '#fff3cf'),
    (P("M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z", "M14 2v4a2 2 0 0 0 2 2h4", "M8 13h8", "M8 17h8"), '#1f63e0', '#eaf1ff'),
    (P("M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8", "M21 3v5h-5", "M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16", "M8 16H3v5"), '#1f63e0', '#eaf1ff'),
    (P("M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z", "M14 6l4 4"), '#1ba548', '#e5f6ea'),
    (P("m5 8 6 6", "m4 14 6-6 2-3", "M2 5h12", "M7 2h1", "m22 22-5-10-5 10", "M14 18h6"), '#d99a00', '#fff3cf'),
    (HEAD, '#1f63e0', '#eaf1ff'),
]
GRID_TEXT = [('Unlimited invoices', 'لامحدود انوائسز'), ('Offline + auto sync', 'آف لائن اور آٹو سنک'), ('Android, PC &amp; Web', 'اینڈرائیڈ، پی سی اور ویب'),
             ('Udhaar ledger', 'اُدھار کھاتہ'), ('Free updates', 'مفت اپ ڈیٹس'), ('Shop-type tools', 'دکان کے مطابق ٹولز'),
             ('Urdu &amp; English', 'اردو اور انگلش'), ('WhatsApp support', 'واٹس ایپ سپورٹ')]

LISTS = {
    'basic': (('Everything to run your shop:', 'دکان چلانے کے لیے سب کچھ:'), [
        ('Fast billing, returns &amp; udhaar', 'تیز بلنگ، ریٹرن اور اُدھار'), ('Stock, purchase orders &amp; GRN', 'اسٹاک، پرچیز آرڈرز اور GRN'),
        ('Double-entry accounts &amp; reports', 'ڈبل انٹری اکاؤنٹس اور رپورٹس'), ('Bill design with your logo', 'آپ کے لوگو کے ساتھ بل ڈیزائن'),
        ('Backup &amp; restore', 'بیک اپ اور ری اسٹور')]),
    'pro': (('Everything in Basic, plus:', 'بیسک کی ہر چیز، اور:'), [
        ('FBR invoices with QR code', 'QR کوڈ کے ساتھ FBR انوائس'), ('Barcode &amp; label printing', 'بارکوڈ اور لیبل پرنٹنگ'),
        ('Customer installments (qist)', 'کسٹمر کی قسطیں'), ('Profit &amp; loss dashboard', 'منافع و نقصان ڈیش بورڈ'),
        ('Staff commission &amp; report', 'اسٹاف کمیشن اور رپورٹ'), ('Audit trail &amp; security alerts', 'آڈٹ ٹریل اور سیکیورٹی الرٹس'),
        ('Bills without UpTrendPos badge', 'بل پر UpTrendPos کا بیج نہیں')]),
    'ent': (('Everything in Pro, plus:', 'پرو کی ہر چیز، اور:'), [
        ('Staff attendance', 'اسٹاف حاضری'), ('Salaries &amp; payroll', 'تنخواہیں اور پے رول'), ('All tools switched on', 'تمام ٹولز آن'),
        ('More branches? Contact us for a custom plan', 'مزید برانچز؟ کسٹم پلان کے لیے<br>رابطہ کریں')]),
}
PLANS = [
    dict(k='basic', cls='c1', col='#1f63e0', icon=STORE, ic='#fff', name=('Basic', 'بیسک'), sub=('For a single shop', 'ایک دکان کے لیے'),
         m='1,000', y='12,000', fy='10,800', setup='15,000', ot='70,000', sup='2,000', sq='7,500', oq='17,500', br=('1 Branch', '1', 'برانچ'), us=('3 Users', '3', 'یوزرز')),
    dict(k='pro', cls='c2', col='#FFD21F', icon=CROWN, ic='#13296b', name=('Pro', 'پرو'), sub=('Most shops choose this', 'زیادہ تر دکانیں یہی لیتی ہیں'),
         m='2,000', y='24,000', fy='21,600', setup='25,000', ot='1,00,000', sup='4,000', sq='12,500', oq='25,000', br=('1 Branch', '1', 'برانچ'), us=('6 Users', '6', 'یوزرز')),
    dict(k='ent', cls='c3', col='#1ba548', icon=BUILD, ic='#fff', name=('Enterprise', 'انٹرپرائز'), sub=('For growing businesses', 'بڑھتے کاروبار کے لیے'),
         m='5,000', y='60,000', fy='54,000', setup='60,000', ot='1,40,000', sup='6,000', sq='30,000', oq='35,000', br=('2 Branches', '2', 'برانچز'), us=('9 Users', '9', 'یوزرز')),
]


def chip(icon, en, num, ur, white):
    c = '#fff' if white else '#121a3d'
    lab = f'{num} <span class="u">{ur}</span>' if UR else en
    return f'<span class="chip">{sv(icon, c)} {lab}</span>'


def card(p):
    white = p['k'] == 'pro'
    h = f'<div class="card {p["cls"]}">'
    if white:
        h += f'<div class="tab">{t("RECOMMENDED", "تجویز کردہ")}</div>'
    h += (f'<div class="hd"><div class="ico" style="background:{p["col"]}">{sv(p["icon"], p["ic"], 2.2)}</div>'
          f'<div class="hdt"><div class="nm">{t(*p["name"])}</div><div class="sub">{t(*p["sub"])}</div></div></div>')
    QK = KIND in ('setupqist', 'licqist')
    if QK:
        n = 2 if KIND == 'setupqist' else 4
        amt = p['sq'] if KIND == 'setupqist' else p['oq']
        ords = [('1st installment', 'پہلی قسط'), ('2nd installment', 'دوسری قسط'), ('3rd installment', 'تیسری قسط'), ('4th installment', 'چوتھی قسط')]
        h += (f'<div class="otl">{t("One-time setup fee", "ایک بار سیٹ اپ فیس") if KIND == "setupqist" else t("One-time installation", "ایک بار انسٹالیشن")}</div>'
              f'<div class="price ot"><span class="rs">Rs</span><span class="big">{p["setup"] if KIND == "setupqist" else p["ot"]}</span></div>'
              f'<div class="qb"><span class="qbi">{sv(CAL, "currentColor", 2.2)}{t(f"In <b>{n} equal installments</b>", f"<b>{n}</b> برابر اقساط میں")}</span></div>'
              f'<div class="qrows">' + ''.join(f'<div class="qrow"><span class="qn">{i + 1}</span><span class="qt"><span class="qlab">{t(*ords[i])}</span>'
                                               f'<b class="qa">Rs {amt}</b></span></div>' for i in range(n)) + '</div>')
        if KIND == 'setupqist':
            h += f'<div class="qthen">{t("Then <b>Rs " + p["m"] + "</b> / month", "پھر <b>Rs " + p["m"] + "</b> ماہانہ")}</div>'
        else:
            h += f'<div class="qthen">{t("Yearly support <b>Rs " + p["sup"] + "</b> from year 2", "سالانہ سپورٹ <b>Rs " + p["sup"] + "</b> دوسرے سال سے")}</div>'
        h += f'<div class="chips">{chip(STORE, p["br"][0], p["br"][1], p["br"][2], white)}{chip(USERS, p["us"][0], p["us"][1], p["us"][2], white)}</div></div>'
        return h
    if KIND == 'monthly':
        h += (f'<div class="price"><span class="rs">Rs</span><span class="big">{p["m"]}</span><span class="per">{t("/month", "ماہانہ")}</span></div>'
              f'<div class="yr">{t("or <b>Rs " + p["y"] + "</b> per year", "یا <b>Rs " + p["y"] + "</b> سالانہ")}</div>'
              f'<div class="fy"><span class="fyl">{t("First year", "پہلا سال")}</span><span class="amt">Rs {p["fy"]}</span>'
              f'<span class="badge">10% {t("OFF", "رعایت")}</span></div>'
              f'<div class="fee"><span class="pi">{sv(PEN, "#fff")}</span><span class="l2"><span class="fl">{t("One-time setup fee", "ایک بار سیٹ اپ فیس")}</span>'
              f'<b>Rs {p["setup"]}</b></span></div>')
    else:
        h += (f'<div class="otl">{t("One-time installation", "ایک بار انسٹالیشن")}</div>'
              f'<div class="price ot"><span class="rs">Rs</span><span class="big">{p["ot"]}</span></div>'
              f'<div class="sup"><div class="sl">{t("Yearly support &amp; cloud backup", "سالانہ سپورٹ اور کلاؤڈ بیک اپ")}</div>'
              f'<div class="sa">{t("<b>Rs " + p["sup"] + "</b> per year", "<b>Rs " + p["sup"] + "</b> سالانہ")}</div>'
              f'<div class="sf">{t("from year 2", "دوسرے سال سے")}</div></div>'
              f'<div class="fee lock"><span class="pi">{sv(LOCK, "#fff")}</span><span class="l2"><b class="lb">{t("Never locked", "کبھی لاک نہیں ہوگا")}</b>'
              f'<span class="fl">{t("Works even without renewal", "تجدید نہ ہو تب بھی چلتا رہے گا")}</span></span></div>')
    h += f'<div class="chips">{chip(STORE, p["br"][0], p["br"][1], p["br"][2], white)}{chip(USERS, p["us"][0], p["us"][1], p["us"][2], white)}</div><div class="dash"></div>'
    head, items = LISTS[p['k']]
    ck = sv(CHECK, '#13296b' if white else '#fff', 3.2)
    h += f'<div class="lh">{t(*head)}</div><ul>' + ''.join(f'<li><span class="dot">{ck}</span>{t(*i)}</li>' for i in items) + '</ul></div>'
    return h


def cta(title_en, title_ur):
    url = 'uptrendpos.com/ur/pos-software-pricing' if UR else 'uptrendpos.com/pos-software-pricing'
    return (f'<div class="cta"><div class="qr ql"><img src="qr_wa.png">{t("WhatsApp us", "واٹس ایپ کریں", "ql2")}</div>'
            f'<div class="qr qrr"><img src="{"qr_price.png" if UR else "qr_price_en.png"}">{t("Full price list", "مکمل پرائس لسٹ", "ql2")}</div>'
            f'<div class="ctc"><div class="ready">{t(title_en, title_ur)}</div>'
            f'<div class="phs"><span class="wa">{WA}</span><span>+92 319 2223292</span><span class="sep"></span>'
            f'<span class="wa ph">{sv(PHONE, "#fff", 2.2)}</span><span>+92 315 1777384</span></div>'
            f'<div class="url">{url} &nbsp;·&nbsp; live.uptrendpos.com</div></div></div>')


def logo():
    return ('<div class="logo"><span class="g">UpTrend</span><span class="p">POS<i style="left:2px;background:#1f63e0"></i>'
            '<i style="left:28px;background:#FFD21F"></i><i style="left:54px;background:#1ba548"></i></span></div>')


def steps():
    st = [(('Pick your plan', 'اپنا پلان چنیں'), STORE), (('Sign the installment agreement', 'قسطوں کا معاہدہ کریں'), PEN), (('Pay in equal installments', 'برابر قسطوں میں ادائیگی'), CASH)]
    arrow = '<i class="sa2"></i>'
    return '<div class="steps">' + arrow.join(f'<div class="stp"><span class="sn">{i + 1}</span>{sv(ic, "#1f63e0", 2.2)}{t(*lb)}</div>' for i, (lb, ic) in enumerate(st)) + '</div>'


def support_strip():
    dot = '<i class="sd"></i>'
    return (f'<div class="strip">{sv(SHIELD, "#1f63e0", 2.2)}<span class="stt">{t("Included in yearly support:", "سالانہ سپورٹ میں شامل:")}</span>'
            + dot.join(t(*x) for x in [('Daily cloud backup', 'روزانہ کلاؤڈ بیک اپ'), ('Updates &amp; FBR changes', 'اپ ڈیٹس اور FBR تبدیلیاں'),
                                       ('Online sync', 'آن لائن سنک'), ('WhatsApp support', 'واٹس ایپ سپورٹ')]) + '</div>')


def pricing():
    if KIND == 'monthly':
        h1 = t('Simple Plans. <b>Clear Prices.</b>', 'آسان پلانز۔ <b>واضح قیمتیں۔</b>')
        pill = sv(PCT, '#FFD21F') + t('<span>Pay yearly: <b>10% OFF</b> your first year</span>', 'سالانہ ادائیگی پر: <b>10%</b> رعایت پہلے سال')
        note = t('Prices in PKR. Setup fee is paid once; then pay monthly or yearly. Yearly plans get 10% off the first year. <b>Need more branches? Contact us for a custom plan.</b>',
                 'قیمتیں پاکستانی روپے میں۔ سیٹ اپ فیس صرف ایک بار، پھر ماہانہ یا سالانہ ادائیگی۔ سالانہ پلان پر پہلے سال 10% رعایت۔ <b>مزید برانچز؟ کسٹم پلان کے لیے ہم سے رابطہ کریں۔</b>')
        strip = ''
    elif KIND == 'setupqist':
        h1 = t('Monthly Plans. <b>Easy Installments.</b>', 'ماہانہ پلانز۔ <b>آسان اقساط۔</b>')
        pill = sv(CAL, '#FFD21F') + t('<span>Pay the one-time setup fee in <b>2 equal installments</b></span>',
                                      'ایک بار سیٹ اپ فیس <b>2 برابر اقساط میں</b> ادا کریں')
        note = t('Prices in PKR. The one-time setup fee is paid in 2 equal installments. The monthly or yearly plan fee is paid separately. <b>Need more branches? Contact us for a custom plan.</b>',
                 'قیمتیں پاکستانی روپے میں۔ ایک بار سیٹ اپ فیس 2 برابر اقساط میں۔ ماہانہ یا سالانہ پلان فیس الگ سے ادا ہوگی۔ <b>مزید برانچز؟ کسٹم پلان کے لیے ہم سے رابطہ کریں۔</b>')
        strip = ''
    elif KIND == 'licqist':
        h1 = t('One-Time License. <b>Easy Installments.</b>', 'ون ٹائم لائسنس۔ <b>آسان اقساط۔</b>')
        pill = sv(CAL, '#FFD21F') + t('<span>One-time installation in <b>4 equal installments</b>, no monthly fee</span>',
                                      'ون ٹائم انسٹالیشن <b>4 برابر اقساط میں</b>، کوئی ماہانہ فیس نہیں')
        note = t('Prices in PKR. Installation is paid in 4 equal installments (by written agreement). First year of support included. The software is never locked. <b>Terms apply.</b>',
                 'قیمتیں پاکستانی روپے میں۔ انسٹالیشن 4 برابر اقساط میں (تحریری معاہدے پر)۔ پہلے سال کی سپورٹ شامل ہے۔ سافٹ ویئر کبھی لاک نہیں ہوگا۔ <b>شرائط و ضوابط لاگو ہیں۔</b>')
        strip = support_strip()
    else:
        h1 = t('Pay Once. <b>Your POS Forever.</b>', 'ایک بار ادائیگی۔ <b>POS ہمیشہ آپ کا۔</b>')
        pill = sv(CAL_X, '#FFD21F') + t('<span>One-time payment: <b>no monthly fee</b>, only a small yearly support charge</span>',
                                        'ایک بار ادائیگی: <b>کوئی ماہانہ فیس نہیں</b>، صرف معمولی سالانہ سپورٹ چارج')
        note = t('Prices in PKR. First year of support included. If you do not renew, the software keeps working; only backup, updates and support stop. <b>Terms apply.</b>',
                 'قیمتیں پاکستانی روپے میں۔ پہلے سال کی سپورٹ شامل ہے۔ تجدید نہ کرائیں تو سافٹ ویئر چلتا رہے گا؛ صرف بیک اپ، اپ ڈیٹس اور سپورٹ رک جائیں گے۔ <b>شرائط و ضوابط لاگو ہیں۔</b>')
        strip = support_strip()
    grid = ''.join(f'<div class="gi"><span class="s" style="background:{bg}">{sv(ic, c)}</span>{t(*GRID_TEXT[i])}</div>'
                   for i, (ic, c, bg) in enumerate(GRID_ICONS))
    return (f'<div class="top"></div>{logo()}<h1>{h1}</h1><div class="pill">{pill}</div>'
            + ''.join(card(p) for p in PLANS)
            + f'<div class="inc"><div class="t">{t("Included in every plan", "ہر پلان میں شامل", "it")}<span class="all">{t("ALL PLANS", "تمام پلانز")}</span></div>'
              f'<div class="grid">{grid}</div></div>{strip}<div class="note">{note}</div>'
            + cta('Ready to start? <b>Talk to us</b>', 'شروع کرنا چاہتے ہیں؟ <b>ہم سے بات کریں</b>')
            + '<div class="bar"><i style="background:#1f63e0"></i><i style="background:#FFD21F"></i><i style="background:#1ba548"></i></div>')


# ---------------- terms (back side of the one-time flyer) ----------------
def bl(items):
    return '<ul class="tb">' + ''.join(f'<li><i class="gd"></i>{t(*x) if UR else "<span>" + x[0] + "</span>"}</li>' for x in items) + '</ul>'


def tcard(n, col, icon, title, body, badge=None):
    b = f'<span class="tbadge">{t(*badge)}</span>' if badge else ''
    return (f'<div class="tc" style="border-color:{col}"><div class="th"><span class="num">{n}</span><span class="tt">{t(*title)}</span>{b}'
            f'<span class="tic">{sv(icon, "#1f63e0", 2)}</span></div>{body}</div>')


def terms():
    c1 = tcard(1, '#1f63e0', PEN, ('What one-time installation includes', 'ون ٹائم انسٹالیشن میں شامل'), bl([
        ('Permanent license for your plan’s branches and users', 'آپ کے پلان کی برانچز اور یوزرز کے لیے مستقل لائسنس'),
        ('Setup with your products, logo and bill design', 'آپ کی پراڈکٹس، لوگو اور بل ڈیزائن کے ساتھ سیٹ اپ'),
        ('Basic training for you and your staff', 'آپ اور آپ کے اسٹاف کے لیے بنیادی ٹریننگ'),
        ('<em>First year</em> of cloud backup, updates and support', '<em>پہلے سال</em> کا کلاؤڈ بیک اپ، اپ ڈیٹس اور سپورٹ')]))
    c2 = tcard(2, '#1ba548', CASH, ('Payment', 'ادائیگی'), bl([
        ('Full payment before the license is activated', 'لائسنس ایکٹیو ہونے سے پہلے مکمل ادائیگی'),
        ('Advance or installments only by written agreement', 'ایڈوانس یا اقساط صرف تحریری معاہدے پر'),
        ('License issued in your business name', 'لائسنس آپ کے کاروبار کے نام پر جاری ہوگا'),
        ('Computer, printer and scanner not included', 'کمپیوٹر، پرنٹر اور اسکینر شامل نہیں')]))
    c3 = tcard(3, '#1f63e0', CLOUD, ('Yearly support &amp; backup', 'سالانہ سپورٹ اور بیک اپ'), bl([
        ('Daily cloud backup and data restore', 'روزانہ کلاؤڈ بیک اپ اور ڈیٹا ری اسٹور'),
        ('Updates, bug fixes and new FBR rules', 'اپ ڈیٹس، بگ فکسز اور FBR کے نئے قوانین'),
        ('Online sync: mobile, computer and web', 'آن لائن سنک: موبائل، کمپیوٹر اور ویب'),
        ('WhatsApp, phone and AnyDesk support', 'واٹس ایپ، فون اور AnyDesk سپورٹ'),
        ('Reminder 15 days before the date; 30 days to pay', 'تاریخ سے 15 دن پہلے یاد دہانی؛ ادائیگی کے لیے 30 دن')]), badge=('from year 2', 'دوسرے سال سے'))
    keep = ''.join(f'<div>{t(*x)}</div>' for x in [('Billing, returns &amp; udhaar', 'بلنگ، ریٹرن اور اُدھار'), ('Stock, purchase &amp; reports', 'اسٹاک، خریداری اور رپورٹس'),
                                                  ('Data on your device', 'آپ کی ڈیوائس پر ڈیٹا'), ('Export to Excel', 'ایکسل میں ایکسپورٹ')])
    stop = ''.join(f'<div>{t(*x)}</div>' for x in [('Cloud backup', 'کلاؤڈ بیک اپ'), ('Updates &amp; FBR changes', 'اپ ڈیٹس اور FBR تبدیلیاں'),
                                                  ('Online sync', 'آن لائن سنک'), ('Free support', 'مفت سپورٹ')])
    c4 = tcard(4, '#1ba548', LOCK, ('If the yearly charge is not renewed', 'اگر سالانہ چارج کی تجدید نہ ہو'),
               f'<div class="ks"><div class="kb"><div class="kh">{t("Keeps working", "چلتا رہے گا")}</div>{keep}</div>'
               f'<div class="kb st"><div class="kh">{t("Stops", "رک جائے گا")}</div>{stop}</div></div>' + bl([
                   ('Restart anytime: pay the current year’s charge', 'دوبارہ شروع کریں کسی بھی وقت: موجودہ سال کا چارج ادا کریں'),
                   ('While backup is paused, keeping a copy of your data is your responsibility', 'بیک اپ رکنے کے دوران اپنے ڈیٹا کی کاپی رکھنا آپ کی ذمہ داری ہے')]))
    c5 = tcard(5, '#1f63e0', DB, ('Your data', 'آپ کا ڈیٹا'), bl([
        ('<em>Your data belongs to you.</em> Export it to Excel anytime', '<em>آپ کا ڈیٹا آپ کی ملکیت ہے۔</em> کسی بھی وقت ایکسل میں ایکسپورٹ کریں'),
        ('We never sell or share your business data', 'ہم آپ کا کاروباری ڈیٹا کبھی فروخت یا شیئر نہیں کرتے'),
        ('Full data export if you leave UpTrendPos', 'UpTrendPos چھوڑنے پر مکمل ڈیٹا ایکسپورٹ'),
        ('Keep devices, passwords and admin PIN safe', 'ڈیوائسز، پاس ورڈز اور ایڈمن PIN محفوظ رکھیں')]))
    c6 = tcard(6, '#1ba548', STORE, ('Branches, users &amp; upgrades', 'برانچز، یوزرز اور اپ گریڈ'), bl([
        ('Extra branches or users on quotation', 'اضافی برانچز یا یوزرز کوٹیشن پر'),
        ('Upgrade by paying the installation difference', 'انسٹالیشن کا فرق ادا کر کے اپ گریڈ کریں'),
        ('License cannot be sold or copied to another business', 'لائسنس کسی دوسرے کاروبار کو فروخت یا کاپی نہیں ہو سکتا'),
        ('Free move to a new device while support is active', 'سپورٹ فعال ہو تو نئی ڈیوائس پر مفت منتقلی'),
        ('Custom features or reports are priced separately', 'کسٹم فیچرز یا رپورٹس کی قیمت الگ ہوگی')]))
    tbl = (f'<table class="vt"><tr><th>{t("Service", "سروس")}</th><th>{t("With support", "سپورٹ کے ساتھ")}</th><th>{t("Without support", "سپورٹ کے بغیر")}</th></tr>'
           f'<tr><td>{t("Remote support", "ریموٹ سپورٹ")}<small>{t("WhatsApp / AnyDesk", "واٹس ایپ / AnyDesk")}</small></td><td class="fr">{t("Free", "مفت")}</td>'
           f'<td><b>Rs 500</b><small>{t("per issue", "فی مسئلہ")}</small></td></tr>'
           f'<tr><td>{t("Shop visit", "دکان پر وزٹ")}<small>{t("within the city", "شہر کے اندر")}</small></td><td><b>Rs 1,000</b></td><td><b>Rs 1,000</b></td></tr>'
           f'<tr><td>{t("Out-of-city visit", "شہر سے باہر وزٹ")}</td><td colspan="2">{t("<b>Rs 2,000</b> + travel cost", "<b>Rs 2,000</b> + سفری خرچ")}</td></tr></table>')
    c7 = tcard(7, '#1f63e0', HEAD, ('Support &amp; visit charges', 'سپورٹ اور وزٹ چارجز'), tbl + bl([
        ('All charges are paid in advance', 'تمام چارجز کی ادائیگی پیشگی ہوگی'),
        ('One visit covers up to 2 hours of work; extra hour Rs 1,000', 'ایک وزٹ میں 2 گھنٹے تک کام؛ اضافی گھنٹہ Rs 1,000')]))
    c8 = tcard(8, '#1ba548', RECEIPT, ('Refund &amp; other terms', 'ریفنڈ اور دیگر شرائط'), bl([
        ('Not working as demoed? Cancel within <em>30 days</em>: refund minus 20% for setup and training',
         'ڈیمو کے مطابق کام نہیں کر رہا؟ <em>30 دن</em> کے اندر منسوخ کریں: سیٹ اپ اور ٹریننگ کے 20% کاٹ کر ریفنڈ'),
        ('No refund after 30 days; the yearly charge is non-refundable', '30 دن کے بعد کوئی ریفنڈ نہیں؛ سالانہ چارج ناقابلِ واپسی ہے'),
        ('Copying, cracking or reselling ends support, with no refund', 'کاپی، کریکنگ یا دوبارہ فروخت پر سپورٹ ختم، کوئی ریفنڈ نہیں'),
        ('Changes are announced 30 days ahead and never affect a paid year', 'تبدیلیوں کی اطلاع 30 دن پہلے، اور ادا شدہ سال پر کوئی اثر نہیں'),
        ('We are not responsible for hardware, internet, power or FBR system faults', 'ہارڈویئر، انٹرنیٹ، بجلی یا FBR سسٹم کی خرابی کی ذمہ داری ہماری نہیں')]))
    return (f'<div class="top tt-top"></div>{logo()}<h1 class="th1">{t("Terms &amp; <b>Conditions</b>", "شرائط <b>و ضوابط</b>")}</h1>'
            f'<div class="tsub">{t("One-time license plans · Basic · Pro · Enterprise", "ون ٹائم لائسنس پلانز · بیسک · پرو · انٹرپرائز")}</div>'
            f'<div class="promise">{sv(SHIELD, "#13296b", 2.2)}{t("<b>Our promise:</b> your software will never be locked. Your data is always yours.", "<b>ہمارا وعدہ:</b> آپ کا سافٹ ویئر کبھی لاک نہیں ہوگا۔ آپ کا ڈیٹا ہمیشہ آپ کا رہے گا۔")}</div>'
            f'<div class="cols"><div class="col">{c1}{c3}{c4}{c6}</div><div class="col">{c2}{c5}{c7}{c8}</div></div>'
            f'<div class="note tnote">{t("By paying the installation charge you agree to these terms. Effective: <b>27 November 2026</b> · Prices in PKR", "انسٹالیشن چارج ادا کر کے آپ ان شرائط سے متفق ہوتے ہیں۔ مؤثر تاریخ: <b>27 نومبر 2026</b> · قیمتیں پاکستانی روپے میں")}</div>'
            + cta('Questions? <b>Talk to us</b>', 'سوالات؟ <b>ہم سے بات کریں</b>')
            + '<div class="bar"><i style="background:#1f63e0"></i><i style="background:#FFD21F"></i><i style="background:#1ba548"></i></div>')


body = terms() if KIND == 'terms' else pricing()
html = f'''<!doctype html><html lang="{'ur' if UR else 'en'}"><head><meta charset="utf-8"><link rel="stylesheet" href="banner.css"></head>
<body class="{L} {KIND}">{body}</body></html>'''
if UR:
    soup = BeautifulSoup(html, 'html.parser')
    pat = re.compile(r'((?:Rs\s)?[A-Za-z0-9][A-Za-z0-9%+,./]*(?:\s[A-Za-z0-9][A-Za-z0-9%+,./]*)*)')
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
open(f'out_{KIND}_{L}.html', 'w', encoding='utf-8').write(html)
print('ok', KIND, L)
