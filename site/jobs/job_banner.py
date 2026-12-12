"""UpTrendPos field marketing job banners (10 Dec 2026): front (job + commission) and back (rules), English + Urdu.
A4 portrait 1131x1600 CSS px, rendered at 3x = 3393x4800. Urdu keeps the English layout, except the logo sits right.
SOCIAL SAFE ZONE (Abdul, 10 Dec 2026): Facebook/Instagram crop a portrait post to 4:5 (1131x1414), cutting ~93 px
from the top and bottom. Everything that matters (logo, text, CTA, QR, phones) stays inside y 108..1492 (SAFE = 108);
the bands outside hold background only. Logo sits in the header row: left on English, right on Urdu. shot_job.js fails
the render if anything important leaves the safe zone.
python3 job_banner.py <en|ur> <front|back>  -> /home/claude/banner/job_<kind>_<lang>.html
Commission figures as approved by Abdul. No setup fee or license price on the banner."""
import sys, re
from bs4 import BeautifulSoup, NavigableString
import segno

L, KIND = sys.argv[1], sys.argv[2]
UR = L == 'ur'
OUT = '/home/claude/banner/'
PAGE = 'uptrendpos.com/ur/field-marketing-jobs' if UR else 'uptrendpos.com/field-marketing-jobs'
WA_TEXT = 'Assalam o Alaikum, mujhe UpTrendPos field marketing job ke liye apply karna hai. Naam: Shehar: '
segno.make('https://wa.me/923192223292?text=' + WA_TEXT.replace(' ', '%20').replace(',', '%2C').replace(':', '%3A'), error='m').save(OUT + 'qr_job_wa.png', scale=10, border=1, dark='#13296b')
segno.make('https://' + PAGE + '/', error='m').save(OUT + 'qr_job_page_%s.png' % L, scale=10, border=1, dark='#13296b')


def t(en, ur, cls=''):
    if UR:
        return f'<span class="u {cls}">{ur}</span>'
    return f'<span class="{cls}">{en}</span>' if cls else en


def sv(paths, c, w=2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'


def P(*d):
    return ''.join(f'<path d="{x}"/>' for x in d)


SHOP = P("M3 9l1.6-5h14.8L21 9", "M3 9h18v1.5a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0z", "M5 12.5V20h14v-7.5", "M10 20v-4h4v4")
PHONE_UI = '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/>' + P("M10.5 18.5h3")
SEND = P("M21 3 10 14", "M21 3l-7 18-4-7-7-4z")
STAR = P("M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z")
CAP = P("M22 10 12 5 2 10l10 5 10-5z", "M6 12v5c3 2 9 2 12 0v-5")
CAL = '<rect x="3" y="5" width="18" height="16" rx="2"/>' + P("M16 3v4", "M8 3v4", "M3 10h18")
NOT = '<circle cx="12" cy="12" r="9"/>' + P("M5.6 5.6l12.8 12.8")
PIN = P("M12 21s-7-6.1-7-11.5a7 7 0 0 1 14 0C19 14.9 12 21 12 21z") + '<circle cx="12" cy="9.5" r="2.5"/>'
PHONE = P("M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z")
WA = ('<svg viewBox="0 0 32 32"><path fill="#fff" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3Zm0 23.4c-2.1 0-4.1-.6-5.8-1.7l-.4-.2-3.8 1.2 1.2-3.7-.3-.4a10.4 10.4 0 0 1-1.7-5.8C5.2 10 10 5.3 16 5.3S26.8 10 26.8 15.8 22 26.4 16 26.4Zm5.9-7.8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.8.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.1 1.1-1.1 2.7 1.2 3.1 1.3 3.3 2.3 3.6 5.7 5c2.1.9 2.9 1 4 .8.6-.1 1.9-.8 2.2-1.5s.3-1.4.2-1.5-.3-.2-.6-.4Z"/></svg>')

CSS = '''
@font-face{font-family:P;font-weight:400;src:url(poppins-latin-400-normal.woff2)}
@font-face{font-family:P;font-weight:500;src:url(poppins-latin-500-normal.woff2)}
@font-face{font-family:P;font-weight:600;src:url(poppins-latin-600-normal.woff2)}
@font-face{font-family:P;font-weight:700;src:url(poppins-latin-700-normal.woff2)}
@font-face{font-family:P;font-weight:800;src:url(poppins-latin-800-normal.woff2)}
@font-face{font-family:J;src:url(jnn.woff2)}
:root{--navy:#13296b;--ink:#121a3d;--blue:#1f63e0;--yel:#FFD21F;--grn:#1ba548;--mut:#4a5170}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1131px;height:1600px;overflow:hidden}
body{font-family:P,sans-serif;color:var(--ink);background:#eef2fa;position:relative;display:flex;flex-direction:column;padding-bottom:108px}
svg{flex:none}
.top{flex:none;position:relative;padding:108px 48px 34px;text-align:center;color:#fff;background:linear-gradient(115deg,#13286a 0%,#183585 45%,#1d4296 46%,#1c3f92 70%,#14306f 100%);overflow:hidden}
.top:after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 52%,rgba(255,255,255,.04) 52%,rgba(255,255,255,.04) 74%,transparent 74%)}
.hrow{position:relative;z-index:1;display:flex;align-items:center;justify-content:space-between;gap:20px}
.ur .hrow{flex-direction:row-reverse}
.logo{position:relative;z-index:1;width:299px;height:80px;background:#fff;border-radius:12px;display:flex;align-items:center;justify-content:center;gap:9px;box-shadow:0 10px 30px rgba(0,0,0,.18)}
.logo .g{background:#1ba548;color:#fff;font:700 34px/1 P;padding:9px 13px 11px;border-radius:9px;letter-spacing:-.3px}
.logo .p{position:relative;color:#1f5fd6;font:700 38px/1 P;padding-bottom:6px}
.logo .p i{position:absolute;bottom:-6px;height:5px;width:22px;border-radius:3px}
.kick{position:relative;z-index:1;display:inline-flex;align-items:center;gap:10px;background:var(--yel);color:var(--navy);border-radius:30px;padding:9px 24px;font:800 20px/1 P;letter-spacing:2px}
.kick svg{width:22px;height:22px}
h1{position:relative;z-index:1;margin-top:18px;font:800 64px/1.12 P;letter-spacing:-1.5px}
h1 b{color:var(--yel)}
.sub{position:relative;z-index:1;margin-top:12px;color:#d6defa;font:500 22px/1.4 P}
.sub b{color:#fff}
.main{flex:1;min-height:0;padding:30px 48px 0;display:flex;flex-direction:column;gap:22px}
.h2{display:flex;align-items:center;gap:14px;font:800 27px/1.2 P;color:var(--navy)}
.h2:before{content:"";width:8px;height:30px;border-radius:4px;background:var(--grn)}
.steps{display:flex;gap:16px}
.step{flex:1;background:#fff;border-radius:18px;padding:20px 20px 18px;box-shadow:0 10px 26px rgba(20,40,100,.08);display:flex;gap:14px;align-items:flex-start}
.ic{width:54px;height:54px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}
.ic svg{width:28px;height:28px}
.st b{display:block;font:700 21px/1.25 P;color:var(--ink)}
.st span{display:block;margin-top:5px;font:400 15.5px/1.45 P;color:var(--mut)}
.earn{display:flex;gap:16px}
.ec{flex:1;background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 12px 30px rgba(20,40,100,.10)}
.ec .eh{padding:14px 22px;color:#fff;font:700 21px/1.3 P}
.ec.m .eh{background:linear-gradient(110deg,#1f63e0,#173f9e)}
.ec.o .eh{background:linear-gradient(110deg,#1ba548,#137a37)}
.ec .row{display:flex;align-items:center;justify-content:space-between;padding:14px 22px;border-top:1px solid #e6ebf6}
.ec .row:first-of-type{border-top:0}
.ec .pl{font:600 21px/1.3 P;color:var(--ink)}
.ec .am{font:800 34px/1 P;color:var(--navy);white-space:nowrap}
.ec .am small{font:700 18px P;margin-right:4px}
.bonus{display:flex;align-items:center;gap:18px;background:var(--yel);border-radius:18px;padding:16px 24px;box-shadow:0 10px 24px rgba(240,190,0,.28);color:var(--navy)}
.bonus .bi{width:56px;height:56px;border-radius:50%;background:var(--navy);display:flex;align-items:center;justify-content:center}
.bonus .bi svg{width:30px;height:30px}
.bonus .bt{font:800 23px/1.3 P}
.bonus .bs{font:500 19px/1.35 P;margin-top:2px}
.perks{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.perk{background:#fff;border-radius:16px;padding:14px 12px;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;box-shadow:0 8px 20px rgba(20,40,100,.07);font:700 16.5px/1.3 P;color:var(--ink)}
.perk .ic{width:46px;height:46px;border-radius:12px}.perk .ic svg{width:24px;height:24px}
.cta{flex:none;margin:auto 48px 0;background:linear-gradient(110deg,#122a6e,#173482);border-radius:22px;padding:18px 24px;display:flex;align-items:center;gap:22px;color:#fff}
.qr{background:#fff;border-radius:14px;padding:8px 8px 6px;text-align:center;color:var(--navy);font:700 13px/1.2 P;flex:none;width:128px}
.qr img{width:112px;height:112px;display:block}
.qr span{display:block;margin-top:4px}
.ctc{flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center}
.ready{font:800 32px/1.2 P}.ready b{color:var(--yel)}
.howto{font:500 17px/1.35 P;color:#d6defa}
.phs{display:flex;align-items:center;gap:14px;font:700 26px/1 P}
.phs .wa{width:42px;height:42px;border-radius:50%;background:#25d366;display:flex;align-items:center;justify-content:center}
.phs .wa svg{width:26px;height:26px}
.phs .ph{background:rgba(255,255,255,.16)}
.phs .sep{width:2px;height:30px;background:rgba(255,255,255,.3)}
.url{font:500 16px P;color:#dfe6fa}
.bar{position:absolute;left:0;right:0;bottom:0;height:12px;display:flex}.bar i{flex:1}
/* back */
.rules{display:flex;flex-direction:column;gap:8px}
.rule{display:flex;gap:16px;align-items:center;background:#fff;border-radius:16px;padding:8px 20px;box-shadow:0 8px 20px rgba(20,40,100,.07)}
.rule .n{width:42px;height:42px;border-radius:12px;background:var(--blue);color:#fff;font:800 20px/42px P;text-align:center;flex:none}
.rule:nth-child(even) .n{background:var(--grn)}
.rule .rt{font:500 18px/1.42 P;color:var(--ink)}
.rule .rt b{color:var(--navy)}
.start{display:flex;gap:12px}
.sp{flex:1;background:#fff;border-radius:16px;padding:14px 14px 12px;box-shadow:0 8px 20px rgba(20,40,100,.07);border-top:6px solid var(--yel)}
.sp .sn{font:800 26px/1 P;color:#c8d3ee}
.sp b{display:block;margin-top:6px;font:700 18px/1.25 P}
.sp span{display:block;margin-top:4px;font:400 14.5px/1.4 P;color:var(--mut)}
.back .top{padding:108px 48px 24px}
.back h1{font-size:50px;margin-top:14px}
.back .main{gap:14px;padding-top:22px}
/* Urdu */
/* Urdu text starts from the right (Abdul, 12 Dec 2026): the content area runs right-to-left, so headings, cards, rows, bonus and rules start on the right with their icons and bars on the right. */
.ur .main{direction:rtl;text-align:right}
.ur .u{font-family:J;direction:rtl;unicode-bidi:isolate;display:inline-block;word-spacing:.14em;font-weight:400}
.ur .l{font-family:P;direction:ltr;unicode-bidi:isolate;display:inline-block;line-height:1;margin:0 .22em;word-spacing:0}
.ur .kick{letter-spacing:0;padding:6px 24px 8px}.ur .kick .u{font-size:30px;line-height:1.2}
.ur h1{font:400 74px/1.45 J;letter-spacing:0;margin-top:8px}.ur h1 b{font-weight:400}
.ur .sub .u{font-size:28px;line-height:1.5}.ur .sub{margin-top:2px}.ur .sub .l{font-size:22px}
.ur .h2 .u{font-size:36px;line-height:1.35}
.ur .st b .u{font-size:30px;line-height:1.3}.ur .st span .u{font-size:21px;line-height:1.55}
.ur .ec .eh .u{font-size:30px;line-height:1.3}.ur .ec .eh{padding:10px 22px}
.ur .ec .pl .u{font-size:28px;line-height:1.3}.ur .ec .pl .l{font-size:21px;font-weight:600}
.ur .ec .row{padding:10px 22px}
.ur .bonus .bt .u{font-size:32px;line-height:1.35}.ur .bonus .bs .u{font-size:25px;line-height:1.5}.ur .bonus .bs .l{font-size:19px;font-weight:700}
.ur .perk .u{font-size:23px;line-height:1.35}.ur .perk .l{font-size:16.5px;font-weight:700}
.ur .ready .u{font-size:44px;line-height:1.35}.ur .ready b{font-weight:400}
.ur .howto .u{font-size:24px;line-height:1.4}
.ur .qr span .u{font-size:19px;line-height:1.2}
.ur .rule{padding:6px 20px}.ur .rule .rt .u{font-size:23.5px;line-height:1.5}.ur .rule .rt .l{font-size:17px;font-weight:600}.ur .rule .rt b{font-weight:400}
.ur .sp b .u{font-size:25px;line-height:1.3}.ur .sp span .u{font-size:19px;line-height:1.5}.ur .sp span .l{font-size:14px}
.ur.back h1{font-size:58px;margin-top:4px}
.en.front .main{gap:33px;padding-top:32px}.en.front .step{padding:24px 20px 22px}.en.front .perk{padding:18px 12px}
'''


def logo():
    return ('<div class="logo"><span class="g">UpTrend</span><span class="p">POS<i style="left:2px;background:#1f63e0"></i>'
            '<i style="left:28px;background:#FFD21F"></i><i style="left:54px;background:#1ba548"></i></span></div>')


def cta():
    return (f'<div class="cta"><div class="qr"><img src="qr_job_wa.png">{t("<span>Apply on WhatsApp</span>", "<span>واٹس ایپ پر اپلائی</span>")}</div>'
            f'<div class="ctc"><div class="ready">{t("Apply now on <b>WhatsApp</b>", "ابھی <b>واٹس ایپ</b> پر اپلائی کریں")}</div>'
            f'<div class="howto">{t("Send your name and city. We call you back with the next training date.", "اپنا نام اور شہر بھیجیں، ہم کال کر کے اگلی ٹریننگ کی تاریخ بتائیں گے۔")}</div>'
            f'<div class="phs"><span class="wa">{WA}</span><span>0319 2223292</span><span class="sep"></span>'
            f'<span class="wa ph">{sv(PHONE, "#fff", 2.2)}</span><span>0315 1777384</span></div>'
            f'<div class="url">{PAGE}</div></div>'
            f'<div class="qr"><img src="qr_job_page_{L}.png">{t("<span>Job details</span>", "<span>جاب کی تفصیل</span>")}</div></div>'
            '<div class="bar"><i style="background:#1f63e0"></i><i style="background:#FFD21F"></i><i style="background:#1ba548"></i></div>')


def step(icon, col, bg, title, text):
    return (f'<div class="step"><span class="ic" style="background:{bg}">{sv(icon, col)}</span><div class="st">'
            f'<b>{t(*title)}</b><span>{t(*text)}</span></div></div>')


def row(plan, amt):
    return f'<div class="row"><span class="pl">{t(*plan)}</span><span class="am"><small>Rs</small>{amt}</span></div>'


def perk(icon, col, bg, txt):
    return f'<div class="perk"><span class="ic" style="background:{bg}">{sv(icon, col)}</span>{t(*txt)}</div>'


def front():
    return (f'<div class="top"><div class="hrow">{logo()}<div class="kick">{sv(STAR, "#13296b", 2.2)}{t("WE ARE HIRING", "ہمیں لوگ چاہئیں")}</div></div>'
            f'<h1>{t("Field Marketing <b>Partners</b> Wanted", "فیلڈ مارکیٹنگ <b>پارٹنرز</b> چاہئیں")}</h1>'
            f'<div class="sub">{t("Earn a commission on <b>every shop you bring</b> · Free training in Sahiwal", "<b>ہر دکان</b> جو آپ لائیں، اس پر کمیشن کمائیں · ساہیوال میں مفت ٹریننگ")}</div></div>'
            '<div class="main">'
            f'<div class="h2">{t("What you will do", "آپ کیا کریں گے")}</div>'
            '<div class="steps">'
            + step(SHOP, '#1f63e0', '#eaf1ff', ('Visit shops', 'دکانوں پر جائیں'), ('Grocery, pharmacy, clothing, mobile, hardware and more in your city', 'اپنے شہر میں کریانہ، فارمیسی، کپڑے، موبائل، ہارڈویئر اور دوسری دکانیں'))
            + step(PHONE_UI, '#1ba548', '#e5f6ea', ('Show UpTrendPos', 'UpTrendPos دکھائیں'), ('Show our demo on your phone: billing, stock and udhaar', 'اپنے فون پر ہمارا ڈیمو دکھائیں: بلنگ، اسٹاک اور ادھار'))
            + step(SEND, '#d99a00', '#fff3cf', ('Send them to us', 'ہمارے پاس بھیجیں'), ('Our team gives the full demo and closes the deal', 'پورا ڈیمو اور ڈیل ہماری ٹیم کرتی ہے'))
            + '</div>'
            f'<div class="h2">{t("Your commission on every new customer", "ہر نئے گاہک پر آپ کا کمیشن")}</div>'
            '<div class="earn">'
            f'<div class="ec m"><div class="eh">{t("Monthly plans", "ماہانہ پلانز")}</div>'
            + row(('Basic plan', 'Basic پلان'), '2,500') + row(('Pro plan', 'Pro پلان'), '4,000') + row(('Enterprise plan', 'Enterprise پلان'), '9,500') + '</div>'
            f'<div class="ec o"><div class="eh">{t("One-time license", "ون ٹائم لائسنس")}</div>'
            + row(('Basic license', 'Basic لائسنس'), '7,000') + row(('Pro license', 'Pro لائسنس'), '10,000') + row(('Enterprise license', 'Enterprise لائسنس'), '14,000') + '</div>'
            '</div>'
            f'<div class="bonus"><span class="bi">{sv(STAR, "#FFD21F", 2.2)}</span><div><div class="bt">{t("Monthly bonus on top", "اس کے علاوہ ماہانہ بونس")}</div>'
            f'<div class="bs">{t("5 to 9 sales in a month = <b>Rs 5,000</b> · 10 or more = <b>Rs 12,000</b> in total", "ایک مہینے میں 5 سے 9 سیلز = Rs 5,000 \u200f·\u200f 10 یا زیادہ = کل Rs 12,000")}</div></div></div>'
            '<div class="perks">'
            + perk(CAP, '#1f63e0', '#eaf1ff', ('Free 2-day training', '2 دن کی مفت ٹریننگ'))
            + perk(CAL, '#1ba548', '#e5f6ea', ('Paid every Saturday', 'ہر ہفتہ کو ادائیگی'))
            + perk(NOT, '#d99a00', '#fff3cf', ('No target, no limit', 'نہ ٹارگٹ، نہ کوئی حد'))
            + perk(PIN, '#1f63e0', '#eaf1ff', ('Work in your own city', 'اپنے شہر میں کام'))
            + '</div></div>' + cta())


RULES = [
    ('<b>Register every lead on WhatsApp</b> before you visit: shop name, owner, phone and city. The partner who registers a shop first keeps it for <b>60 days</b>.',
     'دکان پر جانے سے پہلے <b>ہر لیڈ واٹس ایپ پر درج کروائیں</b>: دکان کا نام، مالک، فون اور شہر۔ جو پہلے درج کروائے، دکان <b>60 دن</b> تک اسی کی۔'),
    ('Commission is paid <b>once per new customer</b>, after the customer\'s payment reaches us. No commission on later monthly or yearly fees.',
     'کمیشن <b>ہر نئے گاہک پر ایک بار</b> ملتا ہے، جب گاہک کی ادائیگی ہمیں مل جائے۔ بعد کی ماہانہ یا سالانہ فیس پر کمیشن نہیں۔'),
    ('If a customer pays in installments, your commission is paid in the same parts.',
     'اگر گاہک قسطوں میں ادائیگی کرے تو آپ کا کمیشن بھی انہی حصوں میں ملے گا۔'),
    ('Commission for a one-time license is paid <b>30 days</b> after the sale.',
     'ون ٹائم لائسنس کا کمیشن سیل کے <b>30 دن</b> بعد ملتا ہے۔'),
    ('Commission is paid <b>every Saturday</b> to your bank account or mobile wallet.',
     'کمیشن <b>ہر ہفتہ</b> کو آپ کے بینک اکاؤنٹ یا موبائل والٹ میں ملتا ہے۔'),
    ('No salary, no travel allowance and no target.',
     'کوئی تنخواہ، سفری الاؤنس یا ٹارگٹ نہیں۔'),
    ('<b>Never take money from a customer.</b> Every payment goes directly to UpTrendPos.',
     '<b>گاہک سے کبھی پیسے نہ لیں۔</b> ہر ادائیگی سیدھی UpTrendPos کو جاتی ہے۔'),
    ('Share only our official prices, features and material. Do not promise discounts or features we do not offer.',
     'صرف ہماری سرکاری قیمتیں، فیچرز اور مواد شیئر کریں۔ ایسی رعایت یا فیچر کا وعدہ نہ کریں جو ہم نہیں دیتے۔'),
    ('A copy of your CNIC and a signed partner agreement are needed before you start.',
     'کام شروع کرنے سے پہلے شناختی کارڈ کی کاپی اور دستخط شدہ پارٹنر معاہدہ ضروری ہے۔'),
    ('UpTrendPos can end the partnership for wrong promises or misconduct. Commission already earned on paid customers is still paid.',
     'غلط وعدوں یا بدتمیزی پر UpTrendPos پارٹنرشپ ختم کر سکتا ہے۔ ادائیگی کرنے والے گاہکوں کا کمایا گیا کمیشن پھر بھی ملے گا۔'),
]
START = [
    (('Message us', 'میسج کریں'), ('Send name and city on WhatsApp', 'واٹس ایپ پر نام اور شہر بھیجیں')),
    (('2-day training', '2 دن کی ٹریننگ'), ('Free, at our office in Sahiwal', 'مفت، ساہیوال میں ہمارے دفتر میں')),
    (('Sign and start', 'دستخط اور آغاز'), ('CNIC copy, agreement, demo account', 'شناختی کارڈ کی کاپی، معاہدہ، ڈیمو اکاؤنٹ')),
    (('Visit and earn', 'وزٹ کریں اور کمائیں'), ('Earn on every shop that buys', 'ہر خریدنے والی دکان پر کمائیں')),
]


def back():
    rules = ''.join(f'<div class="rule"><span class="n">{i + 1}</span><span class="rt">{t(*r)}</span></div>' for i, r in enumerate(RULES))
    st = ''.join(f'<div class="sp"><span class="sn">0{i + 1}</span><b>{t(*a)}</b><span>{t(*b)}</span></div>' for i, (a, b) in enumerate(START))
    return (f'<div class="top"><div class="hrow">{logo()}<div class="kick">{sv(STAR, "#13296b", 2.2)}{t("FIELD MARKETING PARTNERS", "فیلڈ مارکیٹنگ پارٹنرز")}</div></div><h1>{t("Partner <b>Rules</b>", "پارٹنر کے <b>اصول</b>")}</h1>'
            f'<div class="sub">{t("Simple rules that keep the work fair for every partner", "آسان اصول جو ہر پارٹنر کے لیے کام کو منصفانہ رکھتے ہیں")}</div></div>'
            f'<div class="main"><div class="h2">{t("How you start", "کام کیسے شروع کریں")}</div><div class="start">{st}</div>'
            f'<div class="h2">{t("Rules for every partner", "ہر پارٹنر کے لیے اصول")}</div><div class="rules">{rules}</div></div>' + cta())


body = front() if KIND == 'front' else back()
html = f'''<!doctype html><html lang="{'ur' if UR else 'en'}"><head><meta charset="utf-8"><style>{CSS}</style></head>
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
open(f'{OUT}job_{KIND}_{L}.html', 'w', encoding='utf-8').write(html)
print('ok', KIND, L)
