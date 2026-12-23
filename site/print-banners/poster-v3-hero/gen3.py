#!/usr/bin/env python3
"""A4 wall poster v2 (3 equal parts: header / businesses / contact). python3 gen2.py en|ur [bleed]"""
import re, sys, pathlib
from urllib.parse import quote
import segno

D = pathlib.Path(__file__).parent
ICON = D / "node_modules/lucide-static/icons"
LANG = sys.argv[1] if len(sys.argv) > 1 else "en"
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

BIZ=[("pill","Pharmacy","فارمیسی",GREEN),("shopping-cart","Grocery Mart","کریانہ اور مارٹ",BLUE),("sun","Solar Shop","سولر شاپ",ORANGE),("tv","Electronics","الیکٹرونکس",BLUE),
("shirt","Clothing","گارمنٹس شاپ",ORANGE),("smartphone","Mobile Shop","موبائل شاپ",GREEN),("hammer","Hardware","ہارڈویئر سٹور",BLUE)]
T={"en":dict(trial="7-day free trial",h1a="Point of Sale",h1b="Software",sub="Billing, stock, udhaar khata and FBR invoices in one app",
 c1="Make the bill",c2="Print it",c3="in seconds",f=("Works offline","FBR invoices","Android, PC &amp; Web"),more="And many more",
 t1="Free demo: WhatsApp or call",scan="Scan for WhatsApp",su="Full shop setup: products, staff &amp; printer"),
"ur":dict(trial="7 دن فری ٹرائل",h1a="پوائنٹ آف سیل",h1b="سافٹ ویئر",sub="بلنگ، سٹاک، ادھار کھاتہ اور FBR انوائس، سب ایک ایپ میں",
 c1="بل بنائیں",c2="فوراً پرنٹ",c3="نکالیں",f=("انٹرنیٹ کے بغیر بھی چلتا ہے","FBR انوائس","اینڈرائیڈ، ونڈوز اور ویب"),more="اور بھی بہت سے کاروبار",
 t1="مفت ڈیمو کے لیے واٹس ایپ یا کال کریں",scan="واٹس ایپ کے لیے سکین کریں",su="دکان کا مکمل سیٹ اپ ہم کرتے ہیں: آئٹمز، سٹاف اور پرنٹر")}[LANG]
def bdi(s): return re.sub(r"([A-Za-z0-9][A-Za-z0-9/.\-]*)",r'<bdi class="lat">\1</bdi>',s) if UR else s
E=lambda u,e:u if UR else e
logo=re.sub(r'width="1200" height="240"','width="370" height="74"',(D/"logo.svg").read_text(),count=1)
fonts="".join(f"@font-face{{font-family:P;font-weight:{w};src:url(poppins-latin-{w}-normal.woff2)}}" for w in (400,500,600,700,800))+"@font-face{font-family:JNN;src:url(../shopbanner/jnn.woff2)}"
tiles="".join(f'<div class="tile"><span class="ti" style="background:{c[1]}">{ic(i,c[0],32,2.4)}</span><span class="tn">{u if UR else e}</span></div>' for i,e,u,c in BIZ)+f'<div class="tile more"><span class="tn">{T["more"]}</span></div>'
feat="".join(f'<div class="ft">{ic(i,"#FAE814",32,2.6)}<span>{bdi(t)}</span></div>' for i,t in zip(("wifi-off","file-check","monitor-smartphone"),T["f"]))
html=f"""<!DOCTYPE html><html lang="{LANG}"><head><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:1131px;height:1600px;overflow:hidden}}
body{{font-family:{E("JNN,P","P")},sans-serif;color:#0b1f44;position:relative;overflow:hidden;{E("word-spacing:.2em;font-synthesis:none;","")}
background:radial-gradient(rgba(11,79,179,.15) 1.7px,transparent 2px) 0 0/24px 24px,linear-gradient(180deg,#f8fbff,#eaf2fd 60%)}}
.lat{{font-family:P;direction:ltr;unicode-bidi:isolate}}.a{{position:absolute}}
.row{{left:50px;right:50px;top:30px;display:flex;align-items:center;justify-content:space-between}}
.lg{{background:#fff;border-radius:20px;padding:12px 18px;box-shadow:0 8px 24px rgba(11,31,68,.13)}}.lg svg{{display:block}}
.pill{{background:#FAE814;font-weight:800;font-size:{E(40,30)}px;border-radius:50px;padding:{E("2px 32px 12px","14px 32px")};box-shadow:0 6px 16px rgba(180,160,0,.3)}}.pill .lat{{margin-inline-end:.25em}}
h1{{left:0;right:0;top:{E(88,146)}px;text-align:center;white-space:nowrap;font-weight:800;word-spacing:0;line-height:{E(1.55,1.1)};font-size:{E(150,97)}px;letter-spacing:{E(0,-2)}px}}h1 b{{font-weight:inherit;color:#15803d;margin-inline-start:{E(4,5)}px}}
.sub{{left:0;right:0;top:{E(302,262)}px;text-align:center;font-weight:600;color:#1e3a6e;font-size:{E(44,33)}px;line-height:{E(1.6,1.3)}}}
.blob{{left:0;top:430px;width:1131px;height:640px;border-radius:50%;background:radial-gradient(ellipse,rgba(71,198,131,.38),rgba(8,132,246,.20) 55%,transparent 71%)}}
.lap{{left:6px;top:{E(382,338)}px;width:{E(806,822)}px;filter:drop-shadow(0 18px 18px rgba(11,31,68,.28))}}
.prn{{right:16px;top:{E(406,366)}px;width:{E(418,446)}px;filter:drop-shadow(0 16px 16px rgba(11,31,68,.38))}}
.bar{{left:0;right:0;top:958px;height:76px;background:#0b2f7a;border-top:6px solid #FAE814;display:flex;align-items:center;justify-content:space-around;padding:0 30px;color:#fff}}
.ft{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:{E(42,29)}px;line-height:1.5;white-space:nowrap}}.ft span{{{E("margin-top:-8px","")}}}
.biz{{left:0;right:0;top:1034px;height:196px;background:#fff;padding:16px 40px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:1fr 1fr;gap:12px}}
.tile{{display:flex;align-items:center;gap:12px;border:2px solid #dce6f5;border-radius:16px;padding:0 12px;background:#fff}}
.ti{{width:52px;height:52px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}}
.tn{{font-size:{E(42,24)}px;font-weight:700;line-height:1.4;white-space:nowrap;{E("word-spacing:.1em;margin-top:-6px","")}}}
.more{{background:#FAE814;border-color:#FAE814;justify-content:center}}.more .tn{{font-size:{E(35,27)}px;font-weight:800}}
.fo{{left:0;right:0;top:1230px;bottom:0;color:#fff;background:radial-gradient(rgba(255,255,255,.13) 1.7px,transparent 2px) 0 0/24px 24px,linear-gradient(125deg,#0c7a37,#15983f 50%,#1fb553)}}
.qr{{{E("right","left")}:50px;top:24px;background:#fff;border-radius:22px;padding:12px 12px 8px;text-align:center}}.qr svg{{display:block;margin:auto}}.qr small{{display:block;color:#15803d;font-weight:800;font-size:{E(23,18)}px;line-height:1.4;white-space:nowrap}}
.t1{{{E("right:330px","left:322px")};top:{E(-14,24)}px;font-weight:800;white-space:nowrap;font-size:{E(71,46)}px;line-height:{E(1.7,1.2)}}}
.num{{left:{E(50,322)}px;width:751px;top:{E(98,82)}px;font:800 104px/1.1 P;direction:ltr;white-space:nowrap;text-align:{E("right","left")};word-spacing:0}}
.n2{{{E("right:330px","left:322px")};top:{E(212,200)}px;background:#fff;color:#15803d;border-radius:50px;font:800 48px/1.2 P;padding:6px 28px;display:flex;align-items:center;gap:14px;direction:ltr;word-spacing:0;white-space:nowrap}}
.fb{{left:0;right:0;bottom:0;height:78px;background:#0a5c2a;display:flex;align-items:center;justify-content:space-between;padding:0 50px;white-space:nowrap}}
.su{{font-weight:700;font-size:{E(43,29)}px;line-height:1.5;{E("margin-top:-12px","")}}}.web{{font:800 36px P;color:#FAE814;direction:ltr}}
.co{{left:{E(636,650)}px;top:{E(392,352)}px;width:{E(166,146)}px;background:#FAE814;border-radius:20px;text-align:center;font-weight:800;line-height:{E(1.45,1.15)};font-size:{E(42,21.5)}px;padding:{E("0 6px 12px","13px 6px")};box-shadow:0 8px 18px rgba(11,31,68,.22);white-space:nowrap}}
.co:after{{content:"";position:absolute;right:-15px;top:50%;margin-top:-15px;border:15px solid transparent;border-left:17px solid #FAE814;border-right:0}}</style></head><body dir="{E("rtl","ltr")}">
<div class="a blob"></div>
<div class="a row"><div class="lg">{logo}</div><div class="pill">{bdi(T["trial"])}</div></div>
<h1 class="a">{T["h1a"]} <b>{T["h1b"]}</b></h1><div class="a sub">{bdi(T["sub"])}</div>
<img class="a lap" src="laptop.png"><img class="a prn" src="printer.png"><div class="a co">{E("بل بنائیں<br>پرنٹ نکالیں","Make a bill,<br>print it<br>in seconds")}</div>
<div class="a bar">{feat}</div><div class="a biz">{tiles}</div>
<div class="a fo"><div class="a qr">{qr_svg(212)}<small>{T["scan"]}</small></div><div class="a t1">{T["t1"]}</div><div class="a num">0319 2223292</div>
<div class="a n2">{ic("phone","#15803d",40,2.6)}0315 1777384</div><div class="a fb"><div class="su">{bdi(T["su"])}</div><div class="web">uptrendpos.com</div></div></div>
</body></html>"""
(D/f"hero_{LANG}.html").write_text(html)
