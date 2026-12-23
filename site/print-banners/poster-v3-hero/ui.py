import re,pathlib
from barcode.codex import Code128
logo=pathlib.Path('logo.svg').read_text()
def L(w): return re.sub(r'width="1200" height="240"',f'width="{w}" height="{w//5}"',logo,count=1)
F="".join(f"@font-face{{font-family:P;font-weight:{w};src:url(poppins-latin-{w}-normal.woff2)}}" for w in (400,500,600,700,800))+"*{box-sizing:border-box;margin:0;padding:0}body{font-family:P;color:#0b1f44;background:#fff}"
items=[("Family Pack Tea 900 g",1,1050),("Cooking Oil 1 L",2,590),("Sugar 1 kg",5,160),("Basmati Rice 5 kg",1,1750),("Bath Soap 115 g",3,130)]
sub=sum(q*p for _,q,p in items);disc=170;net=sub-disc;assert net==5000
n=lambda v:f"{v:,}"
cart="".join(f'<div class=c><b>{a}</b><i>{q} x {n(p)}</i><em>Rs {n(q*p)}</em></div>' for a,q,p in items)
def IC(n_,c):
    t=re.sub(r'<!--.*?-->','',pathlib.Path(f'node_modules/lucide-static/icons/{n_}.svg').read_text(),flags=re.S)
    return re.sub(r'width="24"\s+height="24"','width="104" height="104"',t,count=1).replace('currentColor',c)
ICN={"Family Pack Tea":"coffee","Cooking Oil":"droplet","Sugar":"cuboid","Basmati Rice":"wheat","Bath Soap":"bath","Washing Powder":"washing-machine"}
prods=[("Family Pack Tea","900 g",1050,"#e7f6ec","#15803d"),("Cooking Oil","1 L",590,"#fff6d6","#b98900"),("Sugar","1 kg",160,"#e8f0fd","#0b4fb3"),("Basmati Rice","5 kg",1750,"#fdeee4","#c2410c"),("Bath Soap","115 g",130,"#f3e8fd","#7e22ce"),("Washing Powder","1 kg",650,"#e0f7fa","#0e7490")]
grid="".join(f'<div class=p><div class=t style="background:{bg};color:{c}">{IC(ICN[a],c)}</div><b>{a}</b><i>{s}</i><div class=r><em>Rs {n(p)}</em><u>+ Add</u></div></div>' for a,s,p,bg,c in prods)
pathlib.Path('screen.html').write_text(f"""<meta charset=utf-8><style>{F}i,u,em{{font-style:normal;text-decoration:none}}
body{{width:1600px;height:960px;background:#eef3fb;overflow:hidden}}
.top{{height:120px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 34px;border-bottom:3px solid #dbe5f5}}
.top span{{font-size:34px;font-weight:700;background:#0059b3;color:#fff;padding:10px 32px;border-radius:14px}}
.m{{display:flex;gap:26px;padding:26px 30px;height:840px}}.g{{flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:20px}}
.p{{background:#fff;border-radius:22px;padding:20px;display:flex;flex-direction:column;box-shadow:0 4px 12px rgba(11,31,68,.08)}}
.t{{height:150px;border-radius:16px;font-size:92px;font-weight:800;display:flex;align-items:center;justify-content:center;margin-bottom:14px}}
.p b{{font-size:30px;line-height:1.15;white-space:nowrap}}.p i{{font-size:25px;color:#5b6b88}}.r{{margin-top:auto;display:flex;justify-content:space-between;align-items:center}}.r em{{font-weight:800;font-size:29px;color:#0059b3}}.r u{{background:#0059b3;color:#fff;font-weight:700;font-size:23px;padding:8px 13px;border-radius:10px;white-space:nowrap}}
.k{{width:610px;background:#fff;border-radius:22px;padding:22px 28px;display:flex;flex-direction:column;box-shadow:0 4px 14px rgba(11,31,68,.1)}}
.k h2{{font-size:38px;margin-bottom:6px}}.c{{display:grid;grid-template-columns:1fr auto;border-bottom:2px solid #e6edf8;padding:7px 0;align-items:center}}.c b{{font-size:27px;font-weight:600}}.c i{{grid-row:2;font-size:22px;color:#5b6b88}}.c em{{grid-column:2;grid-row:1/3;font-size:29px;font-weight:700}}
.tt{{display:flex;justify-content:space-between;align-items:center;margin-top:auto;font-weight:800;font-size:36px}}.tt small{{display:block;font-size:22px;color:#5b6b88;font-weight:600;line-height:1.1}}.tt em{{font-size:60px;color:#15803d}}
.b{{background:#15983f;color:#fff;border-radius:18px;text-align:center;font-weight:800;font-size:40px;padding:15px;margin-top:4px}}</style>
<div class=top>{L(430)}<span>New Sale</span></div><div class=m><div class=g>{grid}</div><div class=k><h2>Cart (5)</h2>{cart}<div class=tt><span>Total<small>Discount Rs {disc}</small></span><em>Rs {n(net)}</em></div><div class=b>Complete Sale &amp; Print</div></div></div>""")
code=Code128('INV-000128').build()[0];x=0;bars=''
for m in re.finditer(r'1+|0+',code):
    s=m.group()
    if s[0]=='1':bars+=f'<rect x="{m.start()}" width="{len(s)}" height="60"/>'
bc=f'<svg viewBox="0 0 {len(code)} 60" width="380" height="74" preserveAspectRatio="none">{bars}</svg>'
rows="".join(f'<tr><td>{a}<td>{q}<td>{n(p)}<td>{n(q*p)}' for a,q,p in items)
pathlib.Path('receipt.html').write_text(f"""<meta charset=utf-8><style>{F}body{{width:576px;height:850px;padding:34px 30px 0;color:#111;text-align:center;background:#fff}}
.l svg{{display:block;margin:0 auto}}p{{font-size:23px;font-weight:600;line-height:1.35}}hr{{border:0;border-top:3px dashed #555;margin:10px 0}}
.f{{display:flex;justify-content:space-between;font-size:20px;font-weight:600;line-height:1.5}}table{{width:100%;border-collapse:collapse;font-size:21px;font-weight:600}}td,th{{padding:4px 0;text-align:right}}td:first-child,th:first-child{{text-align:left}}th{{font-weight:800}}
.s{{display:flex;justify-content:space-between;font-size:23px;font-weight:600;line-height:1.45}}.n{{background:#111;color:#fff;font-size:33px;font-weight:800;border-radius:8px;padding:5px 14px;margin:6px 0 14px}}</style>
<div class=l>{L(500)}</div><p style="margin-top:8px">Sahiwal | 0319 2223292</p><hr>
<div class=f><span>Invoice: INV-000128</span><span>23-12-2026</span></div><div class=f><span>Customer: Walk-in</span><span>10:30 AM</span></div><hr>
<table><tr><th>Item<th>Qty<th>Price<th>Total{rows}</table><hr><div class=s><span>Grand Total</span><span>Rs {n(sub)}</span></div><div class=s><span>Discount</span><span>Rs {disc}</span></div><div class="s n"><span>Net Total</span><span>Rs {n(net)}</span></div>
{bc}<p style="font-size:19px">INV-000128</p><p style="font-size:24px;font-weight:800">Thank you for your visit!</p>""")
