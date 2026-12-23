"""Laptop screen + thermal receipt artwork for the small device scene (same sample bill on both)."""
import re,pathlib
from barcode.codex import Code128
logo=pathlib.Path('logo.svg').read_text()
L=lambda w:re.sub(r'width="1200" height="240"',f'width="{w}" height="{w//5}"',logo,count=1)
F="".join(f"@font-face{{font-family:P;font-weight:{w};src:url(poppins-latin-{w}-normal.woff2)}}" for w in (400,500,600,700,800))+"*{box-sizing:border-box;margin:0;padding:0}body{font-family:P;color:#0b1f44;background:#fff}"
items=[("Cooking Oil 1 L",2,590),("Sugar 1 kg",5,160),("Tea Pack 900 g",1,1050),("Basmati Rice 5 kg",1,1750)]
n=lambda v:f"{v:,}";tot=sum(q*p for _,q,p in items);print(tot);assert tot==4780
def ic(i,c,z): return re.sub(r'width="24"\s+height="24"',f'width="{z}" height="{z}"',re.sub(r"<!--.*?-->","",pathlib.Path(f"node_modules/lucide-static/icons/{i}.svg").read_text(),flags=re.S),count=1).replace("currentColor",c)
look=[("droplet","#fff3c4","#b98900"),("cuboid","#dfeafc","#0b4fb3"),("coffee","#dcf5e5","#15803d"),("wheat","#fde6d8","#c2410c")]
short=["Cooking Oil","Sugar","Tea Pack","Rice"]
cards="".join(f'<div class=k><span style="background:{b}">{ic(i,c,104)}</span><b>{s}</b><em>Rs {n(q*p)}</em></div>' for (i,b,c),s,(_,q,p) in zip(look[:2],short,items))
pathlib.Path('dev_screen.html').write_text(f"""<meta charset=utf-8><style>{F}em{{font-style:normal}}
body{{width:1600px;height:1000px;background:#eef3fb;overflow:hidden}}
.t{{height:150px;background:linear-gradient(100deg,#0a3f94,#0b5fd0);color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 56px;font-size:66px;font-weight:700}}
.t div{{width:760px;height:88px;border-radius:44px;background:rgba(255,255,255,.18);display:flex;align-items:center;gap:22px;padding:0 34px;font-size:42px;font-weight:500}}
.g{{display:grid;grid-template-columns:repeat(2,450px);gap:30px;padding:34px 40px 0}}.k{{background:#fff;border-radius:30px;padding:22px 26px;height:316px;box-shadow:0 8px 22px rgba(11,31,68,.08)}}
.k span{{height:142px;border-radius:22px;display:flex;align-items:center;justify-content:center}}.k b{{display:block;font-size:48px;font-weight:600;margin-top:10px;white-space:nowrap;line-height:1.2}}.k em{{font-size:46px;font-weight:800;color:#0b4fb3;line-height:1.2}}
.z{{position:absolute;left:336px;width:570px;top:528px;height:390px;background:#fff;border-radius:34px;text-align:center;padding:26px 36px;box-shadow:0 8px 24px rgba(11,31,68,.10)}}.z p{{font-size:52px;font-weight:600;color:#42547a;line-height:1.1}}.z em{{display:block;font-size:106px;font-weight:800;color:#15803d;line-height:1.2;letter-spacing:-2px}}.z b{{display:block;background:#15983f;color:#fff;border-radius:24px;font-size:58px;font-weight:700;padding:14px 0;margin-top:8px}}
.s{{position:absolute;top:528px;height:390px;background:#fff;border-radius:34px;width:290px}}.q{{display:flex;justify-content:space-between;font-size:46px;border-top:3px solid #e6edf8;padding:8px 0;margin-top:4px}}.q span{{font-weight:500}}</style>
<div class=t>New Sale<div>{ic("search","#fff",50)}Search or scan item</div></div><div class=g>{cards}</div>
<div class=s style="left:40px"></div><div class=s style="left:1000px;width:560px;top:184px;height:734px;padding:18px 34px;font-size:52px;font-weight:700">Cart (4)<div class=q><span>Cooking Oil</span>1,180</div><div class=q><span>Sugar</span>800</div></div><div class=z><p>Total Bill</p><em>Rs {n(tot)}</em><b>Print Bill</b></div>""")
pr="".join(f'<div class=r><span style="background:{b}">{ic(i,c,52)}</span><b>{s}</b><em>{n(q*p)}</em></div>' for (i,b,c),s,(_,q,p) in zip(look,short,items))
pathlib.Path('dev_phone.html').write_text(f"""<meta charset=utf-8><style>{F}em{{font-style:normal}}
body{{width:520px;height:1080px;background:#eef3fb;overflow:hidden}}.h{{height:226px;background:linear-gradient(120deg,#0a3f94,#0b5fd0);color:#fff;padding:104px 36px 0;font-size:62px;font-weight:700;line-height:1.2}}
.l{{padding:22px 22px 0}}.r{{background:#fff;border-radius:24px;height:122px;margin-bottom:16px;display:flex;align-items:center;padding:0 20px;box-shadow:0 5px 14px rgba(11,31,68,.07)}}.r span{{width:82px;height:82px;border-radius:20px;display:flex;align-items:center;justify-content:center;flex:none}}.r b{{font-size:39px;font-weight:600;margin-left:16px;white-space:nowrap}}.r em{{margin-left:auto;font-size:41px;font-weight:700}}
.z{{margin:4px 22px 0;display:flex;justify-content:space-between;align-items:center;font-size:44px;font-weight:700;height:92px}}.z em{{font-size:62px;font-weight:800;color:#15803d;letter-spacing:-1px}}.b{{margin:4px 22px;background:#15983f;color:#fff;border-radius:26px;text-align:center;font-size:52px;font-weight:700;padding:14px}}</style>
<div class=h>New Sale</div><div class=l>{pr}</div><div class=z>Total<em>Rs {n(tot)}</em></div><div class=b>Print Bill</div>""")
code=Code128('INV-000128').build()[0]
bars="".join(f'<rect x="{m.start()}" width="{len(m.group())}" height="60"/>' for m in re.finditer('1+',code))
rr="".join(f'<div class=f><span>{a}</span><span>{n(q*p)}</span></div>' for a,q,p in items)
pathlib.Path('dev_receipt.html').write_text(f"""<meta charset=utf-8><style>{F}body{{width:576px;height:800px;padding:44px 34px 0;color:#111;text-align:center}}
.l svg{{display:block;margin:0 auto 14px}}.q{{font-size:30px;font-weight:600}}hr{{border:0;border-top:4px dashed #777;margin:16px 0}}.f{{display:flex;justify-content:space-between;font-size:34px;font-weight:600;line-height:1.6;white-space:nowrap}}
.g{{background:#0b1f44;color:#fff;border-radius:12px;font-size:44px;font-weight:800;padding:4px 20px;margin:4px 0 24px}}</style><div class=l>{L(508)}</div><div class=q>Invoice INV-000128</div><hr>{rr}<hr><div class="f g"><span>TOTAL</span><span>Rs {n(tot)}</span></div><svg viewBox="0 0 {len(code)} 60" width="440" height="92" preserveAspectRatio="none">{bars}</svg>""")
