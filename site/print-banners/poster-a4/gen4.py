#!/usr/bin/env python3
"""A4 wall poster v2 (3 equal parts: header / businesses / contact). python3 gen2.py en|ur [bleed]"""
import re, sys, pathlib
from urllib.parse import quote
import segno

D = pathlib.Path(__file__).parent
ICON = D / "node_modules/lucide-static/icons"
LANG = sys.argv[1] if len(sys.argv) > 1 else "en"
BLEED = len(sys.argv) > 2 and sys.argv[2] == "bleed"
SOCIAL = len(sys.argv) > 2 and sys.argv[2] == "social"  # native 4:5 (1280 x 1600) for Facebook / Instagram
UR = LANG == "ur"

def ic(name, color, size=26, sw=2.2):
    s = (ICON / f"{name}.svg").read_text()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r'width="\d+"', f'width="{size}"', s, count=1)
    s = re.sub(r'height="\d+"', f'height="{size}"', s, count=1)
    s = s.replace('stroke="currentColor"', f'stroke="{color}"').replace('stroke-width="2"', f'stroke-width="{sw}"')
    return re.sub(r'class="[^"]*"', "", s).strip()

WA_URL = "https://wa.me/923192223292?text=" + quote("UpTrendPos free demo")
def qr_svg(size):
    q = segno.make(WA_URL, error="h", boost_error=False)
    m = [list(r) for r in q.matrix]; n = len(m)
    fz = lambda r, c: (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)
    a, b = n // 2 - 4, n // 2 + 4
    dots = "".join(f'<rect x="{c+.08}" y="{r+.08}" width=".84" height=".84" rx=".32"/>'
                   for r in range(n) for c in range(n) if m[r][c] and not fz(r, c) and not (a <= r <= b and a <= c <= b))
    fd = lambda x, y: (f'<rect x="{x+.5}" y="{y+.5}" width="6" height="6" rx="1.8" fill="none" stroke="#0a2a6b" stroke-width="1"/>'
                       f'<rect x="{x+2}" y="{y+2}" width="3" height="3" rx="1" fill="#16a34a"/>')
    icon = ic("message-circle", "#ffffff", 24, 2.4)
    icon = re.sub(r'\swidth="24" height="24"', "", icon, count=1).replace("<svg", f'<svg x="{a+1.6}" y="{a+1.6}" width="{b-a-2.2}" height="{b-a-2.2}"', 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 {n+2} {n+2}" width="{size}" height="{size}"><g fill="#0a2a6b">{dots}</g>'
            f'{fd(0,0)}{fd(n-7,0)}{fd(0,n-7)}<rect x="{a+.6}" y="{a+.6}" width="{b-a-.2}" height="{b-a-.2}" rx="2" fill="#16a34a"/>{icon}</svg>')

BLUE, GREEN, ORANGE = ("#0b4fb3", "#e8f0fd"), ("#15803d", "#e7f6ec"), ("#c2410c", "#fdeee4")
BIZ = [  # icon, English, Urdu, colour
    ("pill", "Pharmacy", "فارمیسی", GREEN),
    ("shopping-cart", "Grocery &amp; Mart", "کریانہ اور مارٹ", BLUE),
    ("sun", "Solar Shop", "سولر شاپ", ORANGE),
    ("tv", "Electronics", "الیکٹرونکس", BLUE),
    ("sprout", "Seeds &amp; Fertilizer", "بیج اور کھاد", GREEN),
    ("shirt", "Clothing", "گارمنٹس شاپ", ORANGE),
    ("smartphone", "Mobile Shop", "موبائل شاپ", BLUE),
    ("hammer", "Hardware &amp; Sanitary", "ہارڈویئر، سینیٹری", GREEN),
]
T = {
 "en": dict(
   trial="7-day free trial",
   h1a="Point of Sale", h1b="Software",
   sub="Billing, stock, udhaar khata and FBR invoices in one app",
   f1="Works offline", f2="FBR invoices", f3="Android, PC &amp; Web",
   mid="Made for your business",
   more1="And many more. Contact us", cap="Works on mobile &amp; laptop",
   ftop="Free demo: WhatsApp or call",
   scan="Scan for WhatsApp",
   setup="Full shop setup: products, staff &amp; printer",
   addr="House No 193/A, Umer Block, Shadab Town, Sahiwal",
 ),
 "ur": dict(
   trial="7 دن فری ٹرائل",
   h1a="پوائنٹ آف سیل", h1b="سافٹ ویئر",
   sub="بلنگ، سٹاک، ادھار کھاتہ اور FBR انوائس، سب ایک ایپ میں",
   f1="انٹرنیٹ کے بغیر بھی چلتا ہے", f2="FBR انوائس", f3="اینڈرائیڈ، ونڈوز اور ویب",
   mid="آپ کے کاروبار کے لیے",
   more1="اور بھی بہت سے کاروبار، رابطہ کریں", cap="موبائل اور لیپ ٹاپ، دونوں پر",
   ftop="مفت ڈیمو کے لیے واٹس ایپ یا کال کریں",
   scan="واٹس ایپ کے لیے سکین کریں",
   setup="دکان کا مکمل سیٹ اپ ہم کرتے ہیں: آئٹمز، سٹاف اور پرنٹر",
   addr="مکان نمبر 193/A، عمر بلاک، شاداب ٹاؤن، ساہیوال",
 ),
}[LANG]

def bdi(s):  # Latin runs inside Urdu stay left-to-right
    return re.sub(r"([A-Za-z0-9][A-Za-z0-9/.\-]*)", r'<bdi class="lat">\1</bdi>', s) if UR else s

B = 17 if BLEED else 0
W, H = (1280, 1600) if SOCIAL else (1131 + 2 * B, 1600 + 2 * B)
M = 64 if SOCIAL else 56  # side margin
P = 533  # each of the three parts
logo = re.sub(r'width="1200" height="240"', 'width="360" height="72"', (D / "logo.svg").read_text(), count=1)
tiles = "".join(
    f'<div class="tile"><span class="ti" style="background:{c[1]}">{ic(i, c[0], 30, 2.3)}</span><span class="tn">{bdi(ur if UR else en)}</span></div>'
    for i, en, ur, c in BIZ)
more = f'<div class="tile more"><span class="tn"><b>{T["more1"]}</b></span></div>'
scene = f'''<div class="scene"><div class="cap">{T["cap"]}</div>
<div class="dv"><div class="lid"><img src="dev_screen.png"></div><div class="base"><i></i></div><div class="foot"></div>
<div class="phs"></div><div class="ph"><img src="dev_phone.png"><i></i></div><div class="prs"></div><div class="pr"><div class="top"></div><div class="slot"></div><div class="rc"><img src="dev_receipt.png"></div><div class="lip"></div><div class="body"><u></u><b></b><s></s></div></div></div></div>'''
feat = "".join(f'<div class="ft"><span>{ic(i, "#fff", 28, 2.6)}</span>{bdi(t)}</div>'
               for i, t in (("wifi-off", T["f1"]), ("file-check", T["f2"]), ("smartphone", T["f3"])))
fonts = "".join(f"@font-face{{font-family:P;font-weight:{w};src:url(poppins-latin-{w}-normal.woff2)}}" for w in (400, 500, 600, 700, 800))
fonts += "@font-face{font-family:JNN;src:url(jnn.woff2)}"
# JNN copy where only the small tah mark of ٹ is moved clear of the ک stroke (used for کاسمیٹکس only)
fonts += "@font-face{font-family:JNNC;src:url(jnn_cosm.woff2)}"
base_font = "JNN,P,sans-serif" if UR else "P,sans-serif"


# Urdu: make the demo line as wide as the phone number, and the setup line fill its bar
FIT = """<script>document.fonts.ready.then(function(){
 var n=document.querySelector('.num'),t=document.querySelector('.t1');
 t.style.whiteSpace='nowrap';t.style.display='inline-block';
 var rg=document.createRange();rg.selectNodeContents(n);var nw=getComputedStyle(document.body).direction==='rtl'?n.getBoundingClientRect().width:rg.getBoundingClientRect().width;
 var fs=parseFloat(getComputedStyle(t).fontSize)*nw/t.getBoundingClientRect().width;
 t.style.fontSize=Math.min(fs,78)+'px';t.style.display='block';t.style.textAlign=getComputedStyle(document.body).direction==='rtl'?'right':'left';
 var fb=document.querySelector('.fb'),su=document.querySelector('.su'),w=document.querySelector('.web');
 su.style.flex='none';su.style.width='max-content';var cs=getComputedStyle(fb),room=fb.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)-w.getBoundingClientRect().width-34;
 var f2=parseFloat(getComputedStyle(su).fontSize)*room/su.getBoundingClientRect().width;
 su.style.fontSize=Math.min(f2,46)+'px';
 var h=document.querySelector('h1');if(getComputedStyle(document.body).direction!=='rtl'){var sp=h.querySelectorAll('span'),k=(h.clientWidth-19)/(sp[1].getBoundingClientRect().right-sp[0].getBoundingClientRect().left);h.querySelectorAll('span').forEach(function(e){e.style.fontSize=Math.min(parseFloat(getComputedStyle(e).fontSize)*k,112)+'px'});}
 if(getComputedStyle(document.body).direction==='rtl'){var tw=function(e){var r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width};document.querySelectorAll('.tile .tn').forEach(function(e){if(e.closest('.more'))return;var f=parseFloat(getComputedStyle(e).fontSize);while(tw(e)>e.clientWidth-4&&f>30){f-=1;e.style.fontSize=f+'px';}e.setAttribute('data-fs',f);});var mn=Math.min.apply(null,[...document.querySelectorAll('.tile:not(.more) .tn')].map(function(e){return +e.dataset.fs}));document.querySelectorAll('.tile:not(.more) .tn').forEach(function(e){e.style.fontSize=mn+'px'});document.body.setAttribute('data-tfs',mn);document.querySelectorAll('.more .tn b,.more .tn small').forEach(function(e){var f=parseFloat(getComputedStyle(e).fontSize);e.style.whiteSpace='nowrap';while(e.scrollWidth>e.clientWidth+1&&f>24){f-=1;e.style.fontSize=f+'px';}e.setAttribute('data-fs',f);});}
 document.body.setAttribute('data-fit','1');});</script>"""

html = f"""<!DOCTYPE html><html lang="{LANG}"><head><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:#fff}}
body{{font-family:{base_font};color:#0b1f44;position:relative;overflow:hidden;{'word-spacing:.22em;font-synthesis:none;' if UR else ''}}}
.lat{{font-family:P,sans-serif;direction:ltr;unicode-bidi:isolate}}
.pill .lat{{margin-inline-end:.3em}}
.part{{position:absolute;left:0;width:{W}px;overflow:hidden}}
.in{{position:absolute;left:{B + M}px;right:{B + M}px}}
/* HEADER */
.hd{{top:0;height:{P + B}px;background:
  radial-gradient(circle at 92% 18%,rgba(71,198,131,.22),transparent 34%),
  radial-gradient(circle at 6% 92%,rgba(8,132,246,.16),transparent 38%),
  radial-gradient(rgba(11,79,179,.16) 1.7px,transparent 2px) 0 0/24px 24px,#f7faff}}
.hd .in{{top:{B + 34}px;bottom:28px}}
.row{{display:flex;align-items:center;justify-content:space-between}}
.lg{{background:#fff;border-radius:22px;padding:14px 20px;box-shadow:0 8px 24px rgba(11,31,68,.12)}}
.lg svg{{display:block;width:330px;height:auto}}
.pill{{background:#FAE814;color:#0b1f44;font-weight:800;font-size:{30 if UR else 24}px;border-radius:40px;padding:{'4px 26px 10px' if UR else '12px 26px'};box-shadow:0 6px 16px rgba(180,160,0,.25)}}
h1{{margin-top:{30 if UR else 66}px;font-weight:800;line-height:{1.55 if UR else 1.1};white-space:nowrap;word-spacing:0;letter-spacing:{0 if UR else -1.5}px;text-align:center}}
h1 .a{{display:inline;font-size:{122 if UR else 96}px;color:#0b1f44;}}
h1 .b{{display:inline-block;font-size:{118 if UR else 96}px;line-height:{1.55 if UR else 1.1};color:#15803d;margin-inline-start:{4 if UR else 6}px}}
.sub{{margin-top:{14 if UR else 26}px;font-size:{36 if UR else 31}px;font-weight:600;color:#1e3a6e;line-height:{1.8 if UR else 1.3};word-spacing:{'.25em' if UR else '0'};;text-align:center}}
.feats{{position:absolute;left:0;right:0;bottom:0;display:flex;gap:14px}}
.ft{{flex:1;display:flex;align-items:center;gap:12px;background:#fff;color:#0b1f44;border:2.5px solid #0b4fb3;border-radius:18px;padding:{'2px 10px 6px' if UR else '9px 12px'};font-size:{34 if UR else 22}px;font-weight:800;line-height:{1.7 if UR else 1.15};box-shadow:0 6px 16px rgba(11,31,68,.10)}}
.ft span{{width:50px;height:50px;border-radius:14px;background:#0b4fb3;display:flex;align-items:center;justify-content:center;flex:none}}
.ft:nth-child(2){{border-color:#15803d}}.ft:nth-child(2) span{{background:#15803d}}.ft:nth-child(3){{border-color:#c2410c}}.ft:nth-child(3) span{{background:#c2410c}}
.strip{{position:absolute;left:0;width:{W}px;height:8px;background:linear-gradient(90deg,#0884F6 0 33.3%,#FAE814 33.3% 66.6%,#47C683 66.6%)}}
/* CENTER */
.md{{top:{P + B}px;height:{P}px;background:#fff}}
.md .in{{top:26px;bottom:22px;display:flex;flex-direction:column}}
.mh{{display:flex;align-items:center;gap:16px;font-size:{42 if UR else 32}px;font-weight:800;color:#0b1f44;line-height:{1.35 if UR else 1.2};}}
.mh:before,.mh:after{{content:"";flex:1;height:3px;border-radius:2px;background:linear-gradient(90deg,transparent,#c9d8f0)}}
.mh:after{{background:linear-gradient(90deg,#c9d8f0,transparent)}}
.mid2{{flex:1;min-height:0;margin-top:16px;display:flex;gap:22px}}
.grid{{flex:1;min-width:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(5,minmax(0,1fr));gap:11px}}
.scene{{width:436px;flex:none;position:relative;direction:ltr;border-radius:26px;overflow:hidden;border:2px solid #dbe6f6;background:radial-gradient(circle at 88% 8%,rgba(71,198,131,.30),transparent 46%),radial-gradient(circle at 4% 96%,rgba(8,132,246,.24),transparent 52%),radial-gradient(rgba(11,79,179,.14) 1.5px,transparent 1.8px) 0 0/20px 20px,#f4f9ff}}
.scene *{{box-sizing:border-box}}
.dv{{position:absolute;inset:0;transform:scale({.93 if UR else 1});transform-origin:50% 0}}
.lid{{position:absolute;left:50px;top:14px;width:336px;height:216px;border-radius:13px 13px 4px 4px;background:linear-gradient(160deg,#2b3444,#0c1220 60%);padding:8px 8px 9px;box-shadow:inset 0 0 0 1.5px #4a566b}}
.lid img{{display:block;width:320px;height:200px;border-radius:5px}}
.base{{position:absolute;left:28px;top:230px;width:380px;height:14px;border-radius:3px 3px 16px 16px;background:linear-gradient(180deg,#eef2f7,#b9c3d1 55%,#8a96a8)}}
.base i{{position:absolute;left:50%;top:0;width:62px;height:6px;margin-left:-31px;border-radius:0 0 8px 8px;background:#9aa6b7}}
.foot{{position:absolute;left:40px;top:243px;width:356px;height:13px;border-radius:50%;background:rgba(11,31,68,.26);filter:blur(6px)}}
.ph{{position:absolute;left:16px;top:122px;width:112px;height:226px;border-radius:19px;background:linear-gradient(150deg,#3a4558,#0b1019 55%);padding:4px;box-shadow:inset 0 0 0 1px #66738a,0 6px 16px rgba(11,31,68,.32)}}
.ph img{{display:block;width:104px;height:218px;border-radius:15px}}
.ph i{{position:absolute;left:50%;top:10px;width:7px;height:7px;margin-left:-3.5px;border-radius:50%;background:#05080d}}
.phs{{position:absolute;left:20px;top:340px;width:108px;height:14px;border-radius:50%;background:rgba(11,31,68,.42);filter:blur(6px)}}
.cap{{position:absolute;left:0;right:0;bottom:{8 if UR else 20}px;text-align:center;font-weight:800;color:#0b1f44;font-size:{43 if UR else 28}px;line-height:{1.3 if UR else 1.2};white-space:nowrap;direction:{'rtl' if UR else 'ltr'};word-spacing:{'.12em' if UR else '0'}}}
.pr{{position:absolute;left:222px;top:78px;width:200px;height:272px}}
.prs{{position:absolute;left:226px;top:338px;width:194px;height:16px;border-radius:50%;background:rgba(11,31,68,.42);filter:blur(6px)}}
.top{{position:absolute;left:7px;top:148px;width:186px;height:36px;background:linear-gradient(180deg,#5a6679,#2c3544);clip-path:polygon(8% 0,92% 0,100% 100%,0 100%)}}
.slot{{position:absolute;left:26px;top:163px;width:148px;height:9px;border-radius:5px;background:#05080d}}
.rc{{position:absolute;left:33px;top:0;width:134px;height:168px;overflow:hidden;filter:drop-shadow(0 3px 7px rgba(11,31,68,.35))}}
.rc img{{display:block;width:134px;height:186px;clip-path:polygon({",".join(f"{i*2.5}% {0 if i%2 else 1.1}%" for i in range(41))},100% 100%,0 100%)}}
.rc:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:20px;background:linear-gradient(180deg,transparent,rgba(11,31,68,.32))}}
.lip{{position:absolute;left:26px;top:168px;width:148px;height:5px;border-radius:0 0 5px 5px;background:#1a212d}}
.body{{position:absolute;left:0;top:183px;width:200px;height:87px;border-radius:7px 7px 16px 16px;background:linear-gradient(180deg,#3d4859,#1d2430 22%,#10151e);box-shadow:inset 0 1.5px 0 #77849a}}
.body u{{position:absolute;left:16px;top:18px;width:168px;height:52px;border-radius:9px;background:#0b0f17;box-shadow:inset 0 0 0 1px #333e4f}}
.body b{{position:absolute;right:30px;top:39px;width:11px;height:11px;border-radius:50%;background:#2ee56b;box-shadow:0 0 9px 2px rgba(46,229,107,.65)}}
.body s{{position:absolute;left:30px;top:40px;width:62px;height:8px;border-radius:5px;background:linear-gradient(90deg,#0884F6 0 33%,#FAE814 33% 66%,#47C683 66%)}}
.tile{{display:flex;align-items:center;gap:{10 if UR else 12}px;border:2px solid #e3eaf5;border-radius:18px;padding:0 {10 if UR else 12}px;background:#fff;box-shadow:0 4px 12px rgba(11,31,68,.05)}}
.ti{{width:{46 if UR else 56}px;height:{46 if UR else 56}px;border-radius:{14 if UR else 15}px;display:flex;align-items:center;justify-content:center;flex:none}}
.tn{{font-size:{50 if UR else 27}px;font-weight:700;line-height:{1.45 if UR else 1.15};color:{'#06122e' if UR else '#0b1f44'};{'white-space:nowrap;word-spacing:.1em;flex:1;min-width:0;overflow:visible;padding:0 2px;' if UR else ''}}}
.more{{grid-column:span 2;background:#FAE814;border:0;justify-content:center;text-align:center;padding:0 14px}}
.more .tn{{width:100%}}
.more .tn b{{display:block;color:#0b1f44;{'margin-top:-6px;' if UR else ''}font-size:{42 if UR else 30}px;font-weight:800;line-height:{1.25 if UR else 1.15};}}
.more .tn small{{display:block;color:#0b1f44;font-size:{32 if UR else 23}px;font-weight:{400 if UR else 700};margin-top:{0 if UR else 6}px;line-height:{1.3 if UR else 1.2};color:{'#06122e' if UR else '#0b1f44'};}}
/* FOOTER */
.fo{{top:{2 * P + B}px;height:{P + B}px;background:
  radial-gradient(rgba(255,255,255,.13) 1.7px,transparent 2px) 0 0/24px 24px,
  linear-gradient(125deg,#0c7a37 0%,#15983f 50%,#1fb553 100%);color:#fff}}
.fo .in{{top:30px;bottom:{B + 30}px}}
.fr{{position:absolute;left:0;right:0;top:0;bottom:104px}}
.fr{{display:flex;align-items:center;gap:36px}}
.qr{{background:#fff;border-radius:26px;padding:16px 16px 10px;text-align:center;flex:none;box-shadow:0 12px 30px rgba(0,0,0,.22)}}
.qr svg{{display:block}}
.qr small{{display:block;color:#15803d;font-weight:800;font-size:{21 if UR else 17}px;margin-top:{0 if UR else 6}px;line-height:1.4}}
.ct{{flex:1;min-width:0}}
.ct .t1{{font-size:{50 if UR else 40}px;font-weight:800;line-height:{1.8 if UR else 1.15};}}
.ct .num{{font-family:P,sans-serif;direction:ltr;unicode-bidi:isolate;display:block;white-space:nowrap;font-size:98px;font-weight:800;line-height:1.05;letter-spacing:1px;margin-top:{0 if UR else 8}px;text-align:{'right' if UR else 'left'}}}
.ct .n2{{display:flex;width:648px;justify-content:center;align-items:center;gap:18px;margin-top:{10 if UR else 18}px;background:#fff;color:#15803d;border-radius:50px;padding:4px 0;font-family:P,sans-serif;font-size:75px;line-height:1.35;font-weight:800;direction:ltr;box-shadow:0 8px 20px rgba(0,0,0,.18)}}
.fb{{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.14);border-radius:20px;padding:{'6px 22px 12px' if UR else '16px 22px'};display:flex;align-items:center;justify-content:space-between;gap:20px}}
.fb .su{{display:flex;align-items:center;gap:12px;font-size:{36 if UR else 26}px;font-weight:700;line-height:{1.75 if UR else 1.2};white-space:nowrap}}
.fb .su span{{width:40px;height:40px;border-radius:50%;background:#FAE814;display:flex;align-items:center;justify-content:center;flex:none}}
.fb .web{{font-family:P,sans-serif;font-size:{32 if UR else 40}px;font-weight:800;color:#FAE814;direction:ltr;white-space:nowrap}}
.ad{{position:absolute;left:0;right:0;bottom:-26px;text-align:center;font-size:{17 if UR else 14}px;opacity:.85}}
</style></head><body dir="{'rtl' if UR else 'ltr'}">
<div class="part hd"><div class="in">
 <div class="row"><div class="lg">{logo}</div><div class="pill">{bdi(T['trial'])}</div></div>
 <h1><span class="a">{T['h1a']}</span> <span class="b">{T['h1b']}</span></h1>
 <div class="sub">{bdi(T['sub'])}</div>
 <div class="feats">{feat}</div>
</div></div>
<div class="strip" style="top:{P + B - 4}px"></div>
<div class="part md"><div class="in">
 <div class="mh">{T['mh'] if 'mh' in T else T['mid']}</div>
 <div class="mid2"><div class="grid">{tiles}{more}</div>{scene}</div>
</div></div>
<div class="part fo"><div class="in">
 <div class="fr">
  <div class="qr">{qr_svg(262)}<small>{T['scan']}</small></div>
  <div class="ct"><div class="t1">{T['ftop']}</div><span class="num">0319 2223292</span>
   <span class="n2">{ic("phone", "#15803d", 58, 2.5)}0315 1777384</span></div>
 </div>
 <div class="fb"><div class="su"><span>{ic('check', '#0b1f44', 26, 3.2)}</span>{bdi(T['setup'])}</div><div class="web">uptrendpos.com</div></div>
</div></div>
<div class="strip" style="bottom:0;height:{8 + B}px"></div>
{FIT}</body></html>"""
out = D / f"poster4_{LANG}{'_bleed' if BLEED else ''}{'_social' if SOCIAL else ''}.html"
html = html.replace(">کاسمیٹکس_<", "><span style=\"font-family:JNNC,JNN\">کاسمیٹکس</span><", 1)
out.write_text(html)
print(out, W, H)
