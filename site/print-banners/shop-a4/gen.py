#!/usr/bin/env python3
"""A4 shop banner: UpTrendPos for 37 business types. python3 gen.py [bleed] -> shop_a4.html / shop_a4_bleed.html"""
import re, sys, pathlib
D = pathlib.Path(__file__).parent
ICON = D / "node_modules/lucide-static/icons"

def ic(name, color, size=22, sw=2.1):
    s = (ICON / f"{name}.svg").read_text()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r'width="\d+"', f'width="{size}"', s, count=1)
    s = re.sub(r'height="\d+"', f'height="{size}"', s, 1)
    s = s.replace('stroke="currentColor"', f'stroke="{color}"').replace('stroke-width="2"', f'stroke-width="{sw}"')
    s = re.sub(r'class="[^"]*"', "", s)
    return s.strip()

GROUPS = [
    ("Daily needs", "#15803d", "#e9f8ee", [
        ("shopping-cart", "Grocery &amp; Kiryana Store"),
        ("drumstick", "Poultry, Meat &amp; Seafood"),
        ("utensils", "Crockery &amp; Household Shop"),
        ("cloud", "Vape &amp; Pan Shop"),
        ("chef-hat", "Restaurant, Fast Food &amp; Bakery"),
    ], None),
    ("Health &amp; beauty", "#0e7490", "#e6f6f9", [
        ("pill", "Pharmacy &amp; Medical Store"),
        ("sparkles", "Cosmetics &amp; Beauty Store"),
        ("baby", "Baby &amp; Diaper Store"),
        ("spray-can", "Perfume &amp; Attar Shop"),
    ], None),
    ("Gifts, stationery &amp; sports", "#b45309", "#fdf3e3", [
        ("gift", "Toys &amp; Gift Shop"),
        ("trophy", "Sports Goods"),
        ("book-open", "Stationery &amp; Book Shop"),
        ("printer", "Printing &amp; Photo Studio"),
    ], None),
    ("Fashion &amp; accessories", "#be123c", "#fdecef", [
        ("shirt", "Clothing &amp; Garments"),
        ("footprints", "Shoes &amp; Footwear"),
        ("scissors", "Tailoring &amp; Boutique"),
        ("layers", "Undergarments &amp; Hosiery"),
        ("luggage", "Bags &amp; Luggage"),
        ("watch", "Watch Shop"),
        ("gem", "Jewellery &amp; Gold Shop"),
        ("diamond", "Artificial Jewellery Shop"),
    ], None),
    ("Agri &amp; veterinary", "#4d7c0f", "#f0f7e4", [
        ("sprout", "Agri Inputs (Seed, Fertilizer &amp; Pesticides)"),
        ("paw-print", "Veterinary Store"),
    ], ("wheat", "Aarhat: crop buying and farmer ledger book")),
    ("Electronics &amp; electrical", "#1d4ed8", "#eaf1fe", [
        ("tv", "Electronics, Appliances &amp; CCTV"),
        ("sun", "Solar Shop"),
        ("lightbulb", "Electrical &amp; LED Lighting"),
        ("smartphone", "Mobile, Computer &amp; Printer Shop"),
        ("battery-charging", "Battery Shop"),
    ], None),
    ("Hardware, auto &amp; home", "#c2410c", "#fdf0e8", [
        ("hammer", "Hardware, Sanitary &amp; Building Material"),
        ("paint-roller", "Paint Store"),
        ("app-window", "Glass &amp; Aluminium Shop"),
        ("sofa", "Furniture Shop"),
        ("wrench", "Auto Spare Parts"),
        ("life-buoy", "Tyre Shop"),
        ("car", "Vehicle Showroom (Bikes, Cars &amp; EVs)"),
        ("flame", "Coal Yard"),
        ("layout-grid", "Carpet, Rug &amp; Flooring"),
    ], None),
]
COLS = [[0, 1, 4], [3, 2], [5, 6]]
n_types = sum(len(g[3]) for g in GROUPS)
assert n_types == 37, n_types

# Ready catalogs: figures as shown on uptrendpos.com (Catalog Counts), 21 Dec 2026
CATALOG = [
    ("17,000+", "medicines"),
    ("7,000+", "grocery products"),
    ("5,500+", "beauty products"),
    ("1,100+", "electronics &amp; CCTV"),
    ("1,100+", "solar products"),
    ("1,100+", "auto spare parts"),
]


import segno
from urllib.parse import quote
WA_URL = "https://wa.me/923192223292?text=" + quote("UpTrendPos free demo")
def qr_svg(size=150):
    q = segno.make(WA_URL, error="h", boost_error=False)
    m = [list(r) for r in q.matrix]
    n = len(m)
    def finder(x, y):
        return (f'<rect x="{x+.5}" y="{y+.5}" width="6" height="6" rx="1.8" fill="none" stroke="#0a2a6b" stroke-width="1"/>'
                f'<rect x="{x+2}" y="{y+2}" width="3" height="3" rx="1" fill="#16a34a"/>')
    fz = lambda r, c: (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)
    cz0, cz1 = n // 2 - 4, n // 2 + 4
    dots = []
    for r in range(n):
        for c in range(n):
            if m[r][c] and not fz(r, c) and not (cz0 <= r <= cz1 and cz0 <= c <= cz1):
                dots.append(f'<rect x="{c+.08}" y="{r+.08}" width=".84" height=".84" rx=".32"/>')
    logo_box = f'<rect x="{cz0+.6}" y="{cz0+.6}" width="{cz1-cz0-.2}" height="{cz1-cz0-.2}" rx="2" fill="#16a34a"/>'
    ic_s = ic("message-circle", "#ffffff", 24, 2.4).replace("<svg", f'<svg x="{cz0+1.6}" y="{cz0+1.6}" width="{cz1-cz0-2.2}" height="{cz1-cz0-2.2}"', 1)
    ic_s = re.sub(r'\swidth="24" height="24"', "", ic_s, count=1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1 -1 {n+2} {n+2}" width="{size}" height="{size}">'
            f'<g fill="#0a2a6b">{"".join(dots)}</g>{finder(0,0)}{finder(n-7,0)}{finder(0,n-7)}{logo_box}{ic_s}</svg>')

def card(g):
    name, col, tint, items, extra = g
    li = "".join(f'<li><span class="i" style="background:{tint}">{ic(i, col)}</span><span>{t}</span></li>' for i, t in items)
    if extra:
        li += f'<li class="extra"><span class="i" style="background:{col}">{ic(extra[0], "#ffffff")}</span><span><b>{extra[1].split(":")[0]}:</b>{extra[1].split(":",1)[1]}</span></li>'
    return f'<div class="card"><div class="ch" style="color:{col}"><i style="background:{col}"></i>{name}</div><ul>{li}</ul></div>'

cols = "".join('<div class="col">' + "".join(card(GROUPS[k]) for k in c) + "</div>" for c in COLS)
cat = "".join(f'<div class="ct"><b>{n}</b><span>{l}</span></div>' for n, l in CATALOG)
logo = (D / "logo.svg").read_text()
logo = re.sub(r'width="1200" height="240"', 'width="300" height="60"', logo, 1)
wa = qr_svg(124)
ph = ic("phone", "#15803d", 26, 2.3)
chk = lambda c: ic("check", c, 20, 3)

bleed = len(sys.argv) > 1 and sys.argv[1] == "bleed"
B = 17 if bleed else 0  # 3 mm at 1131 px = 210 mm
W, H = 1131 + 2 * B, 1600 + 2 * B
fonts = "".join(f"@font-face{{font-family:P;font-weight:{w};src:url(poppins-latin-{w}-normal.woff2)}}" for w in (400, 500, 600, 700, 800))
html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;background:#fff}}
body{{font-family:P,sans-serif;color:#0f1f3d;position:relative;overflow:hidden}}
.hd{{position:absolute;left:0;top:0;width:{W}px;height:{262 + B}px;background:linear-gradient(120deg,#0a2a6b 0%,#0b3d91 55%,#0c56b8 100%)}}
.hd:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:6px;background:linear-gradient(90deg,#0884F6 0 33.3%,#FAE814 33.3% 66.6%,#47C683 66.6%)}}
.pg{{position:absolute;left:{B}px;top:{B}px;width:1131px;height:1600px;padding:0 54px}}
.top{{position:relative;height:262px;display:flex;align-items:center;justify-content:space-between;gap:24px}}
.kick{{display:inline-flex;align-items:center;gap:12px;font-size:16px;font-weight:600;letter-spacing:4px;color:#7ee2a8;text-transform:uppercase}}
.kick:before{{content:"";width:46px;height:4px;border-radius:2px;background:#47C683}}
h1{{font-size:52px;line-height:1.1;font-weight:800;color:#fff;margin-top:12px;letter-spacing:-.5px}}
h1 span{{color:#FAE814}}
.sub{{margin-top:12px;font-size:19px;font-weight:500;color:#dbe6ff}}
.lg{{background:#fff;border-radius:22px;padding:18px 22px;box-shadow:0 10px 30px rgba(0,0,0,.25);flex:none}}
.lg svg{{display:block;width:250px;height:auto}}
.grid{{display:flex;gap:18px;margin-top:30px}}
.col{{flex:1;display:flex;flex-direction:column;gap:18px}}
.col .card:last-child{{flex:1}}
.card{{border:1.5px solid #e3e9f3;border-radius:18px;padding:16px 16px 14px;background:#fff;box-shadow:0 4px 14px rgba(15,31,61,.05)}}
.ch{{display:flex;align-items:center;gap:10px;font-size:18px;font-weight:700;margin-bottom:10px}}
.ch i{{width:6px;height:22px;border-radius:3px}}
.ch em{{margin-left:auto;font-style:normal;font-size:14px;font-weight:700;border-radius:20px;padding:2px 10px}}
ul{{list-style:none;display:flex;flex-direction:column;gap:10px}}
.col .card:last-child{{display:flex;flex-direction:column}}
.col .card:last-child ul{{flex:1;justify-content:space-evenly}}
li{{display:flex;align-items:center;gap:11px;font-size:17.5px;font-weight:500;line-height:1.2}}
li .i{{width:38px;height:38px;border-radius:10px;display:flex;align-items:center;justify-content:center;flex:none}}
li.extra{{margin-top:4px;padding-top:10px;border-top:1.5px dashed #d6e2c4;font-size:15.5px;color:#3f6212}}
.sec{{display:flex;align-items:center;gap:14px;margin-top:30px;font-size:22px;font-weight:700}}
.sec:after{{content:"";flex:1;height:2px;background:#e8edf5}}
.cats{{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-top:14px}}
.ct{{background:#f2f7ff;border:1.5px solid #d7e6fb;border-radius:16px;padding:14px 8px 12px;text-align:center}}
.ct b{{display:block;font-size:27px;font-weight:800;color:#0b3d91;line-height:1.1}}
.ct span{{display:block;font-size:13.5px;font-weight:500;color:#475569;margin-top:4px;line-height:1.25}}
.why{{display:flex;justify-content:space-between;gap:10px;margin-top:22px}}
.why div{{display:flex;align-items:center;gap:8px;font-size:16px;font-weight:600;color:#0f1f3d}}
.why div span.c{{width:28px;height:28px;border-radius:50%;background:#16a34a;display:flex;align-items:center;justify-content:center;flex:none}}
.cta{{position:absolute;left:54px;right:54px;bottom:48px;border-radius:26px;background:linear-gradient(120deg,#0f8a3e 0%,#16a34a 55%,#22c55e 100%);color:#fff;display:flex;align-items:center;gap:26px;padding:16px 32px 16px 16px;box-shadow:0 14px 34px rgba(22,163,74,.28)}}
.cta .w{{background:#fff;border-radius:20px;padding:10px 10px 6px;flex:none;text-align:center;box-shadow:0 6px 18px rgba(0,0,0,.18)}}
.cta .w svg{{display:block}}
.cta .w small{{display:block;font-size:12.5px;font-weight:700;color:#15803d;letter-spacing:.3px;margin-top:2px}}
.cta .t small{{display:block;font-size:18px;font-weight:600;letter-spacing:.5px;opacity:.95}}
.cta .t strong{{display:block;font-size:64px;font-weight:800;line-height:1.02;letter-spacing:.5px}}
.cta .t .n2{{display:inline-flex;align-items:center;gap:10px;margin-top:8px;background:#fff;color:#15803d;border-radius:30px;padding:5px 16px 5px 12px;font-size:21px;font-weight:700}}
.cta .r{{margin-left:auto;text-align:right;border-left:2px solid rgba(255,255,255,.35);padding-left:24px}}
.cta .r b{{display:block;font-size:22px;font-weight:700}}
.cta .r span{{display:block;font-size:16px;font-weight:500;opacity:.95;margin-top:4px}}
.cta .r .web{{margin-top:10px;font-size:23px;font-weight:700;color:#FAE814}}
.addr{{position:absolute;left:54px;right:54px;bottom:16px;text-align:center;font-size:13.5px;color:#64748b;font-weight:500}}
.strip{{position:absolute;left:0;bottom:0;width:{W}px;height:{8 + B}px;background:linear-gradient(90deg,#0884F6 0 33.3%,#FAE814 33.3% 66.6%,#47C683 66.6%)}}
</style></head><body>
<div class="hd"></div><div class="strip"></div>
<div class="pg">
 <div class="top"><div>
  <div class="kick">Each business, its own setup</div>
  <h1>One smart POS for<br><span>every kind of shop</span></h1>
  <div class="sub">Billing, stock, udhaar khata and FBR invoices. Works offline too.</div>
 </div><div class="lg">{logo}</div></div>
 <div class="grid">{cols}</div>
 <div class="sec">Product catalogs ready to load</div>
 <div class="cats">{cat}</div>
 <div class="why">
  <div><span class="c">{chk('#fff')}</span>Android, Windows &amp; Web</div>
  <div><span class="c">{chk('#fff')}</span>Works without internet</div>
  <div><span class="c">{chk('#fff')}</span>Urdu &amp; English app</div>
  <div><span class="c">{chk('#fff')}</span>7-day free trial</div>
 </div>
 <div class="cta"><div class="w">{wa}<small>Scan for WhatsApp</small></div>
  <div class="t"><small>WhatsApp or call for a free demo</small><strong>0319 2223292</strong><span class="n2">{ph}0315 1777384</span></div>
  <div class="r"><b>We set up your shop</b><span>Business type, products,<br>users and printer</span><div class="web">uptrendpos.com</div></div>
 </div>
 <div class="addr">House No 193/A, Umer Block, Shadab Town, Sahiwal 57000, Punjab, Pakistan</div>
</div></body></html>"""
out = D / ("shop_a4_bleed.html" if bleed else "shop_a4.html")
out.write_text(html)
print(out, W, H, n_types)
