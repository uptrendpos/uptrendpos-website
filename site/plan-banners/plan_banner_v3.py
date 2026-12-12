"""UpTrendPos plan feature-list banners v3 (12 Dec 2026): Abdul's new light design (mint top, yellow count card,
white category cards with coloured top bars, navy footer). Abdul supplied the English banners himself
(Basic / Pro / Enterprise PNG 4320x5400); this script makes the matching URDU banners, right-to-left
(logo right, plan pill + count card left, cards start top-right, ticks on the right, WhatsApp QR right).
English can be rendered too, only to compare the layout with Abdul's originals.
Feature data is read from plan_banner.py (same 57 / 66 / 78 lists and Urdu words).
python3 plan_banner_v3.py <en|ur> <basic|pro|enterprise>  -> /home/claude/banner/plan3_<plan>_<lang>.html
Render: node shot_plan3.js plan3_basic_ur ...  (PNG 4320x5400 + PDF)"""
import sys, re, os
from bs4 import BeautifulSoup, NavigableString
import segno

L, PLAN = sys.argv[1], sys.argv[2]
UR = L == 'ur'
OUT = '/home/claude/banner/'
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plan_banner.py'), encoding='utf-8').read()
exec(src[src.index('# ---------- data'):src.index('# ---------- QR codes')])  # CATS, F, LEVEL, ITEMS, N, PLANS, PL, ADDED

TAG = {'basic': ('Starter', 'شروعات کے لیے'), 'pro': ('Business', 'بڑھتے کاروبار کے لیے'),
       'enterprise': ('All modules on', 'تمام ماڈیول آن')}[PLAN]
# category colour as in Abdul's design
COL = {'sell': 'blue', 'wt': 'green', 'cust': 'orange', 'stock': 'purple', 'price': 'yellow', 'money': 'green',
       'bills': 'blue', 'staff': 'purple', 'rep': 'orange', 'safe': 'yellow', 'setup': 'blue'}
C = {'blue': ('#1f5fd6', '#e3ecfc', '#1f5fd6'), 'green': ('#1fa34a', '#e2f5e8', '#1b8f40'),
     'orange': ('#f07f1d', '#fdeedf', '#e0731a'), 'purple': ('#7a4fd8', '#eee8fc', '#6c43c9'),
     'yellow': ('#f9c400', '#fff5d2', '#c98f00')}  # bar, tint, icon/number

wa_txt = 'Hi, I want to know about the UpTrendPos %s plan' % PL['name']
segno.make('https://wa.me/923192223292?text=' + wa_txt.replace(' ', '%20').replace(',', '%2C'), error='m').save(
    OUT + 'qr_plan_wa_%s.png' % PLAN, scale=10, border=1, dark='#121a3d')
segno.make('https://uptrendpos.com/%spos-software-pricing/' % ('ur/' if UR else ''), error='m').save(
    OUT + 'qr_plan_price_%s.png' % L, scale=10, border=1, dark='#121a3d')


def t(en, ur):
    return f'<span class="u">{ur}</span>' if UR else en


def sv(paths, c='#fff', w=2):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'


def P(*d):
    return ''.join(f'<path d="{x}"/>' for x in d)


I = {
    'cart': P('M3 4h2l2.3 10.6a2 2 0 0 0 2 1.6h7.6a2 2 0 0 0 1.9-1.5L20.5 8H6.1') + '<circle cx="10" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/>',
    'scale': P('M12 3v17', 'M7.5 20h9', 'M5 7h14', 'M5 7l-3 6.5a3.2 3.2 0 0 0 6 0z', 'M19 7l-3 6.5a3.2 3.2 0 0 0 6 0z'),
    'users': '<circle cx="9" cy="8" r="3.3"/>' + P('M2.8 20a6.2 6.2 0 0 1 12.4 0', 'M16 4.6a3.3 3.3 0 0 1 0 6.6', 'M21.2 20a6.2 6.2 0 0 0-3.8-5.7'),
    'box': P('M21 8 12 3 3 8v8l9 5 9-5z', 'M3 8l9 5 9-5', 'M12 13v8'),
    'tag': P('M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z', 'M9.5 15.5l5-5') + '<circle cx="7.6" cy="7.6" r="1.4"/>',
    'wallet': '<rect x="2.5" y="5.5" width="19" height="14" rx="2.5"/>' + P('M2.5 10h19', 'M16 15h2.5'),
    'file': P('M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z', 'M14 2.5V8h5.5', 'M8.5 13h7', 'M8.5 17h5'),
    'staff': '<circle cx="9" cy="8" r="3.3"/>' + P('M2.8 20a6.2 6.2 0 0 1 12.4 0', 'M16 4.6a3.3 3.3 0 0 1 0 6.6', 'M21.2 20a6.2 6.2 0 0 0-3.8-5.7'),
    'chart': P('M5 20V13', 'M10 20V9', 'M15 20V11', 'M20 20V5'),
    'shield': P('M12 21.5s7.8-3.8 7.8-9.8V5.3L12 2.5 4.2 5.3v6.4c0 6 7.8 9.8 7.8 9.8z', 'M8.8 12l2.2 2.2 4.3-4.4'),
    'gear': '<circle cx="12" cy="12" r="3"/>' + P('M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z'),
    'home': P('M3 11.5 12 4l9 7.5', 'M5.5 10v10h13V10'),
    'up': P('M12 19V5', 'M5.5 11.5 12 5l6.5 6.5'),
    'phone': P('M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.96.4 1.9.7 2.8a2 2 0 0 1-.45 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.9.6 2.8.7a2 2 0 0 1 1.7 2z'),
}
SOLID = {  # small solid icons for the pills
    'home': '<svg viewBox="0 0 24 24"><path fill="#1fa34a" d="M12 3.5 2.5 11.6h2.8V20h5v-5.2h3.4V20h5v-8.4h2.8z"/></svg>',
    'users': '<svg viewBox="0 0 24 24"><g fill="#1f5fd6"><circle cx="8.5" cy="8.5" r="3.2"/><circle cx="16" cy="9" r="2.6"/><path d="M2.5 18.5c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5z"/><path d="M15.2 13.2c3.4-.4 6.3 1.6 6.3 5.3h-5.4c0-2-.3-3.7-.9-5.3z"/></g></svg>',
    'inf': '<svg viewBox="0 0 24 24" fill="none" stroke="#1b8f40" stroke-width="2.2"><path d="M7.2 8.6a3.4 3.4 0 1 0 0 6.8c2.3 0 3.5-2.2 4.8-3.4 1.3-1.2 2.5-3.4 4.8-3.4a3.4 3.4 0 1 1 0 6.8c-2.3 0-3.5-2.2-4.8-3.4-1.3-1.2-2.5-3.4-4.8-3.4z"/></svg>',
}
STAR = '<svg viewBox="0 0 24 24"><path fill="#13296b" d="M12 3.2l2.6 5.5 6 .8-4.4 4.2 1.1 6-5.3-2.9-5.3 2.9 1.1-6L3.4 9.5l6-.8z"/></svg>'
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 12.5l3.7 3.6 7.3-7.6"/></svg>'
WA = ('<svg viewBox="0 0 32 32"><path fill="#fff" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3Zm0 23.4c-2.1 0-4.1-.6-5.8-1.7l-.4-.2-3.8 1.2 1.2-3.7-.3-.4a10.5 10.5 0 0 1-1.7-5.7C5.2 10 10 5.3 16 5.3S26.8 10 26.8 15.8 22 26.4 16 26.4Zm5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.2-1.2 2.9s1.2 3.3 1.4 3.6c.2.2 2.4 3.6 5.8 5 .8.4 1.4.6 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4Z"/></svg>')

CSS = '''
@font-face{font-family:P;font-weight:400;src:url(poppins-latin-400-normal.woff2)}
@font-face{font-family:P;font-weight:500;src:url(poppins-latin-500-normal.woff2)}
@font-face{font-family:P;font-weight:600;src:url(poppins-latin-600-normal.woff2)}
@font-face{font-family:P;font-weight:700;src:url(poppins-latin-700-normal.woff2)}
@font-face{font-family:P;font-weight:800;src:url(poppins-latin-800-normal.woff2)}
@font-face{font-family:J;src:url(jnn.woff2)}
@page{size:1080px 1350px;margin:0}
:root{--ink:#132a6b;--txt:#1f2d55;--grn:#1fa34a;--yel:#FFD21F;--blue:#1f5fd6}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:P,sans-serif;color:var(--ink);position:relative;background:#f4f6f1}
svg{flex:none;display:block}
/* background: mint top-left, warm light right, big soft circle + thin green arc, dot grid */
.bg{position:absolute;inset:0;overflow:hidden;z-index:0;background:linear-gradient(100deg,#e9f9ee 0%,#f3f8f2 45%,#f1efe3 80%,#ece8d2 100%)}
.bg .c1{position:absolute;width:1500px;height:1500px;border-radius:50%;left:-760px;top:-1150px;background:#e4f7ea}
.bg .c2{position:absolute;width:1700px;height:1700px;border-radius:50%;left:-610px;top:-1340px;border:1.6px solid #9fd9b0}
.bg .c3{position:absolute;width:640px;height:640px;border-radius:50%;right:-190px;top:-240px;background:radial-gradient(circle,rgba(255,255,255,.75),rgba(255,255,255,0) 70%)}
.bg .dots{position:absolute;left:24px;top:40px;width:620px;height:300px;background-image:radial-gradient(#b9dcc4 1.1px,transparent 1.3px);background-size:22px 22px;opacity:.55;-webkit-mask-image:linear-gradient(90deg,#000 40%,transparent)}
.ur .bg{transform:scaleX(-1)}
.wrap{position:absolute;inset:0;z-index:1;padding:70px 56px 0;display:flex;flex-direction:column}
.top{position:relative;height:225px;flex:none}
.logo{position:absolute;left:0;top:0;width:180px;height:50px;background:#fff;border-radius:14px;display:flex;align-items:center;justify-content:center;gap:4px;box-shadow:0 10px 24px rgba(19,42,107,.10)}
.logo .g{background:#1b9a47;color:#fff;font:600 21px/1 P;padding:5px 7px 6px;border-radius:5px;letter-spacing:-.4px}
.logo .p{position:relative;color:#1f5fd6;font:700 24px/1 P;padding-bottom:4px;letter-spacing:-.3px}
.logo .p i{position:absolute;bottom:-3px;height:3px;width:13px;border-radius:2px}
.pill{position:absolute;right:0;top:0;height:50px;background:#fff;border-radius:30px;display:flex;align-items:center;gap:12px;padding:0 24px 0 18px;box-shadow:0 10px 24px rgba(19,42,107,.08)}
.pill .dot{width:19px;height:19px;border-radius:50%;background:#1fa34a;box-shadow:0 0 0 3.5px #d5f0dd}
.pill b{font:700 15.5px/1 P;letter-spacing:2.2px;color:var(--ink)}
.pill .vs{width:1.5px;height:26px;background:#dde2ea}
.pill em{font:600 15.5px/1 P;color:var(--grn);font-style:normal}
.count{position:absolute;right:0;top:68px;width:232px;height:170px;border-radius:24px;background:linear-gradient(140deg,#ffd93a 0%,#ffcf1c 55%,#ffc20f 100%);overflow:hidden;box-shadow:0 16px 34px rgba(247,180,0,.28);padding:10px 20px 0 26px}
.count:before{content:"";position:absolute;width:260px;height:260px;border-radius:50%;right:-120px;top:-110px;background:rgba(255,255,255,.22)}
.count .n{position:relative;font:800 94px/.98 P;letter-spacing:-3px;color:var(--ink)}
.count .bar{position:relative;width:38px;height:5px;border-radius:3px;background:var(--grn);margin-top:2px}
.count .fr{position:relative;font:700 22px/1.1 P;color:var(--ink);margin-top:5px;letter-spacing:-.3px}
.count .sm{position:relative;font:400 13px/1.3 P;color:#5a4a10;margin-top:6px;white-space:nowrap}
.count .ck{position:absolute;right:20px;top:20px;width:37px;height:37px;border-radius:50%;background:var(--grn);display:flex;align-items:center;justify-content:center}
.count .ck svg{width:22px;height:22px}
.kick{position:absolute;left:0;top:80px;display:flex;align-items:center;gap:12px;font:600 13.6px/1 P;letter-spacing:.3px;color:#18823c;white-space:nowrap}
.kick:before{content:"";width:31px;height:2.5px;border-radius:2px;background:#1fa34a}
h1{position:absolute;left:0;top:104px;font:800 var(--h1)/1.1 P;letter-spacing:-1.2px;color:var(--ink);white-space:nowrap}
h1 b{color:var(--grn);font-weight:800;background:linear-gradient(var(--yel),var(--yel)) no-repeat 0 92%/100% 6px;padding-bottom:6px;border-radius:2px}
.chips{position:absolute;left:0;top:189px;display:flex;gap:10px}
.chip{height:36px;display:flex;align-items:center;gap:10px;background:#fff;border-radius:22px;padding:0 18px 0 4px;font:600 15.5px/1 P;color:var(--ink);box-shadow:0 6px 16px rgba(19,42,107,.06)}
.chip .ci{width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.chip .ci svg{width:16px;height:16px}
.chip.ad{background:#fff3b6}
.chip.ad .ci{background:var(--yel)}
.grid{flex:1;min-height:0;margin-top:27px;display:flex;gap:14px;align-items:flex-start}
.col{flex:1;min-width:0;display:flex;flex-direction:column;gap:14px}
.pool{position:absolute;left:-9999px;top:0;width:313.33px}
.cat{background:#fff;border-radius:18px;padding:16px 16px 10px;box-shadow:0 10px 26px rgba(19,42,107,.08);position:relative;overflow:hidden}
.cat:before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:var(--cc)}
.ch{display:flex;align-items:center;gap:10px;padding:0 0 9px;margin-bottom:6px;border-bottom:1.3px dashed #d8dde6}
.ic{width:28px;height:28px;border-radius:8px;display:flex;align-items:center;justify-content:center;flex:none;background:var(--ct)}
.ic svg{width:16px;height:16px}
.ch h3{font:700 16.5px/1.15 P;color:var(--ink);flex:1;letter-spacing:-.2px}
.cnt{font:600 12.5px/1 P;color:var(--cn);background:var(--ct);border-radius:20px;min-width:26px;height:20px;display:flex;align-items:center;justify-content:center;padding:0 7px}
ul{list-style:none}
li{display:flex;align-items:flex-start;gap:9px;font:400 var(--fs)/1.3 P;color:var(--txt);padding:var(--lp) 0}
li .k{width:15px;height:15px;border-radius:50%;background:#1b9a47;flex:none;display:flex;align-items:center;justify-content:center;margin-top:calc((var(--fs) * 1.3 - 15px) / 2)}
li .k svg{width:10px;height:10px}
li.add{color:var(--ink);font-weight:700}
li.add .k{background:var(--yel)}
.up{flex:none;margin-top:14px;display:flex;align-items:center;gap:14px;background:#fff;border:1.5px solid #bfe6cb;border-radius:26px;height:49px;padding:0 20px 0 7px}
.up .ui{width:36px;height:36px;border-radius:50%;background:var(--yel);display:flex;align-items:center;justify-content:center;flex:none}
.up .ui svg{width:20px;height:20px}
.up p{font:400 17px/1.2 P;color:#1b2340;white-space:nowrap}
.up p b{color:#18823c;font-weight:700}
.ft{flex:none;margin:16px -56px 0;height:204px;border-radius:30px 30px 0 0;background:linear-gradient(110deg,#1d43a0 0%,#1a3b92 50%,#16307d 100%);position:relative;overflow:hidden;display:flex;align-items:flex-start;gap:16px;padding:22px 56px 0}
.ft:before{content:"";position:absolute;width:260px;height:260px;border-radius:50%;left:-150px;top:60px;border:26px solid rgba(255,255,255,.05)}
.ft:after{content:"";position:absolute;width:240px;height:240px;border-radius:50%;right:-140px;top:-80px;border:26px solid rgba(255,255,255,.05)}
.ft .stripe{position:absolute;left:0;right:0;bottom:0;height:8px;background:linear-gradient(90deg,#1f63e0 0 33.33%,#FFD21F 33.33% 66.66%,#1ba548 66.66%)}
.qr{position:relative;z-index:1;background:#fff;border-radius:12px;padding:8px 8px 6px;text-align:center;font:600 11.5px/1.2 P;color:var(--ink);flex:none;width:102px}
.qr img{width:86px;height:86px;display:block}
.qr span{display:block;margin-top:5px}
.fc{position:relative;z-index:1;flex:1;text-align:center;color:#fff;padding-top:8px}
.ready{font:700 25.5px/1.15 P;letter-spacing:-.3px}
.ready b{color:var(--yel);font-weight:700}
.nums{display:flex;justify-content:center;gap:16px;margin-top:13px}
.num{display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.07);border:1.3px solid rgba(255,255,255,.22);border-radius:40px;height:40px;padding:0 18px 0 5px;font:600 17.5px/1 P;letter-spacing:.2px}
.num .ni{width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.num .ni svg{width:17px;height:17px}
.web{font:400 14px/1 P;color:rgba(255,255,255,.75);margin-top:14px;display:flex;justify-content:center;gap:8px}
.web i{font-style:normal;opacity:.6}
/* ===== Urdu: everything starts from the right (Abdul, 12 Dec 2026) ===== */
.ur .logo{left:auto;right:0}
.ur .pill{right:auto;left:0;flex-direction:row-reverse;padding:0 18px 0 24px}
.ur .count{right:auto;left:0;text-align:right;padding:10px 26px 0 20px}
.ur .count .bar{margin-left:auto}
.ur .count .ck{right:auto;left:20px}
.ur .count:before{right:auto;left:-120px}
.ur .kick{left:auto;right:0;flex-direction:row-reverse}
.ur h1{left:auto;right:0;direction:rtl;top:98px}
.ur .chips{left:auto;right:0;direction:rtl}
.ur .chip{padding:0 4px 0 18px}
.ur .grid{direction:rtl}
.ur .cat{text-align:right}
.ur .up{direction:rtl;padding:0 7px 0 20px}
.ur .ft{flex-direction:row-reverse}
.ur .nums,.ur .web{flex-direction:row-reverse}
.ur .u{font-family:J;direction:rtl;unicode-bidi:isolate;display:inline-block;word-spacing:.1em;font-weight:400;letter-spacing:0}
.ur .l{font-family:P;direction:ltr;unicode-bidi:isolate;display:inline-block;line-height:1;margin:0 .18em;word-spacing:0;letter-spacing:0}
.ur .pill em .u{font-size:21px;line-height:1.3;color:var(--grn)}
.ur .pill b .u{font-size:22px;line-height:1.3;-webkit-text-stroke:.03em currentColor}.ur .pill b .l{font-size:15.5px;font-weight:700;letter-spacing:1.2px}
.ur .count .n{font-size:84px}.ur .count .fr{margin-top:3px}.ur .count .fr .u{font-size:27px;line-height:1.15;-webkit-text-stroke:.03em currentColor}
.ur .count .sm{margin-top:3px}.ur .count .sm .u{font-size:17px;line-height:1.25}
.ur .kick .u{font-size:20px;line-height:1.3;-webkit-text-stroke:.02em currentColor}.ur .kick .l{font-size:13.6px;font-weight:600}
.ur h1{letter-spacing:0}.ur h1 .u{font-size:calc(var(--h1) * 1.16);line-height:1.1;-webkit-text-stroke:.03em currentColor}.ur h1 .l{font-size:var(--h1);font-weight:800;letter-spacing:-1px}
.ur h1 b .u,.ur h1 b{color:var(--grn)}
.ur .chip .u{font-size:21px;line-height:1.3}.ur .chip .l{font-size:15px;font-weight:600}
.ur .ch{padding-bottom:6px}.ur .ch h3 .u{font-size:21px;line-height:1.15;-webkit-text-stroke:.025em currentColor}.ur .ch h3 .l{font-size:16px;font-weight:700}
.ur li{line-height:1}.ur li .u{font-size:calc(var(--fs) * 1.36);line-height:1.02}.ur li .l{font-size:calc(var(--fs) * .92);font-weight:400}
.ur li .k{margin-top:calc((var(--fs) * 1.39 - 15px) / 2)}
.ur li.add .u{-webkit-text-stroke:.045em currentColor}.ur li.add .l{font-weight:700}
.ur .up p .u{font-size:23px;line-height:1.35}.ur .up p .l{font-size:16px}.ur .up p b{font-weight:400}.ur .up p b .u{-webkit-text-stroke:.04em currentColor}
.ur .ready .u{font-size:34px;line-height:1.3}.ur .ready b{font-weight:400}
.ur .qr .u{font-size:17px;line-height:1.25}
.ur .web .u{font-size:18px;line-height:1.1}
'''
FS0 = 15.2
CSS = ':root{--fs:%spx;--lp:2px;--h1:54px}' % FS0 + CSS


def logo():
    return ('<div class="logo"><span class="g">UpTrend</span><span class="p">POS<i style="left:2px;background:#1f63e0"></i>'
            '<i style="left:18px;background:#FFD21F"></i><i style="left:34px;background:#1ba548"></i></span></div>')


def cat(key, en, ur, icon, _col):
    items = [f for f in ITEMS if f[0] == key]
    bar, tint, ink = C[COL[key]]
    lis = ''.join(
        f'<li class="{"add" if lvl == LEVEL and LEVEL > 1 else ""}"><span class="k">{STAR if lvl == LEVEL and LEVEL > 1 else TICK}</span>{t(e, u)}</li>'
        for _, e, u, lvl in items)
    return (f'<div class="cat" style="--cc:{bar};--ct:{tint};--cn:{ink}"><div class="ch"><span class="ic">{sv(I[icon], ink, 2.1)}</span>'
            f'<h3>{t(en, ur)}</h3><span class="cnt">{len(items)}</span></div><ul>{lis}</ul></div>')


name = PL['name']
h1 = t(f'{name} Plan: <b>{N} Features</b>', f'{name} پلان: <b>{N} فیچرز</b>')
chips = (f'<span class="chip"><span class="ci" style="background:#e2f5e8">{SOLID["home"]}</span>{t(*PL["branches"])}</span>'
         f'<span class="chip"><span class="ci" style="background:#e3ecfc">{SOLID["users"]}</span>{t(*PL["users"])}</span>'
         f'<span class="chip"><span class="ci" style="background:#e2f1e6">{SOLID["inf"]}</span>{t("Unlimited invoices", "لامحدود انوائس")}</span>'
         + (f'<span class="chip ad"><span class="ci">{STAR}</span>{t(*ADDED)}</span>' if ADDED else ''))
up = PL['up']
wa_q = f'<div class="qr"><img src="qr_plan_wa_{PLAN}.png">{t("<span>WhatsApp us</span>", "<span>واٹس ایپ کریں</span>")}</div>'
pr_q = f'<div class="qr"><img src="qr_plan_price_{L}.png">{t("<span>Full price list</span>", "<span>مکمل پرائس لسٹ</span>")}</div>'
body = f'''<div class="bg"><div class="c1"></div><div class="c2"></div><div class="c3"></div><div class="dots"></div></div>
<div class="wrap">
<div class="top">{logo()}
<div class="pill"><span class="dot"></span><b>{t(name.upper() + " PLAN", name + " پلان")}</b><span class="vs"></span><em>{t(*TAG)}</em></div>
<div class="count"><span class="ck">{TICK}</span><div class="n">{N}</div><div class="bar"></div><div class="fr">{t("features ready", "فیچرز تیار")}</div><div class="sm">{t("in one app, on every device", "ایک ایپ میں، ہر ڈیوائس پر")}</div></div>
<div class="kick">{t("RETAIL POS SOFTWARE &nbsp;·&nbsp; MADE FOR PAKISTANI SHOPS", "ریٹیل POS سافٹ ویئر · پاکستانی دکانوں کے لیے")}</div>
<h1>{h1}</h1>
<div class="chips">{chips}</div>
</div>
<div class="grid"><div class="col"></div><div class="col"></div><div class="col"></div></div><div class="pool">{"".join(cat(*c) for c in CATS)}</div>
<div class="up"><span class="ui">{sv(I["up"], "#13296b", 2.8)}</span><p>{t(f"<b>{up[0]}</b> {up[2]}", f"<b>{up[1]}</b> {up[3]}")}</p></div>
<div class="ft">{wa_q}
<div class="fc"><div class="ready">{t("Ready to start? <b>Talk to us</b>", "شروع کرنا چاہتے ہیں؟ <b>ہم سے بات کریں</b>")}</div>
<div class="nums"><span class="num"><span class="ni" style="background:#25d366">{WA}</span>0319 2223292</span><span class="num"><span class="ni" style="background:#1f63e0">{sv(I["phone"], "#fff", 2)}</span>0315 1777384</span></div>
<div class="web"><span>uptrendpos.com</span><i>·</i><span>live.uptrendpos.com</span><i>·</i>{t("<span>7-day free trial</span>", "<span>7 دن کا مفت ٹرائل</span>")}</div></div>
{pr_q}<div class="stripe"></div></div>
</div>'''
JS = r'''<script>
(async()=>{await document.fonts.ready;
const R=document.documentElement,g=document.querySelector('.grid'),cols=[...g.querySelectorAll('.col')],pool=document.querySelector('.pool');
// H1 must leave room for the count card (232px + 24px gap)
const h1=document.querySelector('h1');let hs=54;while(h1.scrollWidth>1080-112-232-30&&hs>40){hs-=1;R.style.setProperty('--h1',hs+'px');}
const cats=[...document.querySelectorAll('.cat')],GAP=14;
function place(){cats.forEach(c=>pool.appendChild(c));const h=cats.map(c=>c.getBoundingClientRect().height);const n=h.length;
 let best=1e9,bestA=null;const a=new Array(n).fill(0);const tot=[0,0,0],cnt=[0,0,0];
 (function rec(k){if(k===n){const m=Math.max(...tot.map((t,i)=>t+GAP*Math.max(0,cnt[i]-1)));if(m<best){best=m;bestA=a.slice();}return;}
  for(let c=0;c<3;c++){if(k===0&&c>0)break;tot[c]+=h[k];cnt[c]++;a[k]=c;const m=tot[c]+GAP*(cnt[c]-1);if(m<best)rec(k+1);tot[c]-=h[k];cnt[c]--;}})(0);
 cats.forEach((c,k)=>cols[bestA[k]].appendChild(c));return best;}
const H=g.getBoundingClientRect().height-2;const set=(fs,lp)=>{R.style.setProperty('--fs',fs+'px');R.style.setProperty('--lp',lp+'px');return place();};
let lo=9,hi=parseFloat(getComputedStyle(R).getPropertyValue('--fs')),lp=1;
if(set(hi,lp)>H){for(let i=0;i<14;i++){const m=(lo+hi)/2;if(set(m,lp)<=H)lo=m;else hi=m;}hi=Math.floor(lo*10)/10;}
let fs=hi;set(fs,lp);while(lp<7&&set(fs,lp+0.25)<=H)lp+=0.25;set(fs,lp);
document.body.dataset.fit=fs.toFixed(1)+'/'+lp.toFixed(2)+'/h1 '+hs;document.body.classList.add('fitted');})();
</script>'''
html = f'''<!doctype html><html lang="{'ur' if UR else 'en'}"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body class="{L} {PLAN}">{body}{JS}</body></html>'''
if UR:  # Latin words / numbers inside Urdu get Poppins and keep LTR order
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
open(f'{OUT}plan3_{PLAN}_{L}.html', 'w', encoding='utf-8').write(html)
print('ok', PLAN, L, N)
