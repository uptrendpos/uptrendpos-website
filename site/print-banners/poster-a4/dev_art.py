"""Laptop screen + thermal receipt artwork for the small device scene (same sample bill on both)."""
import re,pathlib
from barcode.codex import Code128
logo=pathlib.Path('logo.svg').read_text()
L=lambda w:re.sub(r'width="1200" height="240"',f'width="{w}" height="{w//5}"',logo,count=1)
F="".join(f"@font-face{{font-family:P;font-weight:{w};src:url(poppins-latin-{w}-normal.woff2)}}" for w in (400,500,600,700,800))+"*{box-sizing:border-box;margin:0;padding:0}body{font-family:P;color:#0b1f44;background:#fff}"
items=[("Cooking Oil 1 L",2,590),("Sugar 1 kg",5,160),("Tea Pack 900 g",1,1050),("Basmati Rice 5 kg",1,1750)]
n=lambda v:f"{v:,}";tot=sum(q*p for _,q,p in items);print(tot);assert tot==4780
rows="".join(f'<div class=r><b>{a}</b><i>{q}</i><em>{n(q*p)}</em></div>' for a,q,p in items)
pathlib.Path('dev_screen.html').write_text(f"""<meta charset=utf-8><style>{F}i,em{{font-style:normal}}
body{{width:1600px;height:1000px;background:#eef3fb;overflow:hidden}}
.t{{height:190px;background:#fff;border-bottom:5px solid #dbe5f5;display:flex;align-items:center;justify-content:space-between;padding:0 52px}}
.t span{{background:#0b4fb3;color:#fff;font-weight:700;font-size:52px;padding:18px 46px;border-radius:24px}}
.m{{padding:40px 52px;display:flex;gap:40px;height:810px}}.b{{width:900px;background:#fff;border-radius:34px;padding:20px 44px;box-shadow:0 8px 24px rgba(11,31,68,.08)}}
.r{{display:grid;grid-template-columns:1fr 90px 190px;align-items:center;font-size:54px;border-bottom:4px solid #e6edf8;height:128px}}.r b{{font-weight:600;white-space:nowrap}}.r i{{color:#5b6b88;text-align:center}}.r em{{text-align:right;font-weight:700}}
.z{{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:66px;height:170px}}.z em{{font-size:92px;color:#15803d}}
.p{{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:28px}}.p div{{border-radius:30px;display:flex;align-items:center;justify-content:center}}</style>
<div class=t>{L(700)}<span>New Sale</span></div><div class=m><div class=b>{rows}<div class=z>Total<em>Rs {n(tot)}</em></div></div>
<div class=p>{"".join(f'<div style="background:{b}">{ic}</div>' for b,ic in [(b,re.sub(r'width="24"\s+height="24"','width="110" height="110"',re.sub(r"<!--.*?-->","",pathlib.Path(f"node_modules/lucide-static/icons/{i}.svg").read_text(),flags=re.S),count=1).replace("currentColor",c)) for i,b,c in [("droplet","#fff3c4","#b98900"),("cuboid","#dfeafc","#0b4fb3"),("coffee","#dcf5e5","#15803d"),("wheat","#fde6d8","#c2410c"),("milk","#e2f4fb","#0e7490"),("cookie","#f0e4fd","#7e22ce")]])}</div></div>""")
code=Code128('INV-000128').build()[0]
bars="".join(f'<rect x="{m.start()}" width="{len(m.group())}" height="60"/>' for m in re.finditer('1+',code))
rr="".join(f'<div class=f><span>{a}</span><span>{n(q*p)}</span></div>' for a,q,p in items)
pathlib.Path('dev_receipt.html').write_text(f"""<meta charset=utf-8><style>{F}body{{width:576px;height:800px;padding:44px 34px 0;color:#111;text-align:center}}
.l svg{{display:block;margin:0 auto 14px}}.q{{font-size:30px;font-weight:600}}hr{{border:0;border-top:4px dashed #777;margin:16px 0}}.f{{display:flex;justify-content:space-between;font-size:34px;font-weight:600;line-height:1.6;white-space:nowrap}}
.g{{background:#0b1f44;color:#fff;border-radius:12px;font-size:44px;font-weight:800;padding:4px 20px;margin:4px 0 24px}}</style><div class=l>{L(508)}</div><div class=q>Invoice INV-000128</div><hr>{rr}<hr><div class="f g"><span>TOTAL</span><span>Rs {n(tot)}</span></div><svg viewBox="0 0 {len(code)} 60" width="440" height="92" preserveAspectRatio="none">{bars}</svg>""")
