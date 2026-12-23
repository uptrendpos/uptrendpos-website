"""Device scene artwork: laptop = real UpTrendPos Sales screen (product search + cart, no drawer), phone = same bill, receipt = same bill."""
import re,pathlib
from barcode.codex import Code128
logo=pathlib.Path('logo.svg').read_text()
L=lambda w:re.sub(r'width="1200" height="240"',f'width="{w}" height="{w//5}"',logo,count=1)
F="".join(f"@font-face{{font-family:P;font-weight:{w};src:url(poppins-latin-{w}-normal.woff2)}}" for w in (400,500,600,700,800))+"*{box-sizing:border-box;margin:0;padding:0}em,i,u{font-style:normal;text-decoration:none}body{font-family:P;color:#14171f;background:#fff}"
def ic(i,c,z,sw=2): return re.sub(r'width="24"\s+height="24"',f'width="{z}" height="{z}"',re.sub(r"<!--.*?-->","",pathlib.Path(f"node_modules/lucide-static/icons/{i}.svg").read_text(),flags=re.S),count=1).replace("currentColor",c).replace('stroke-width="2"',f'stroke-width="{sw}"')
NV="#052c73"
items=[("5-FU Injection 250 mg","Highnoon Laboratories Ltd",250,1),("Askprin 75mg Tablet","Citi pharma ltd",1200,0),("3-Sporin Capsules 400mg","Werrick Pharmaceuticals",450,1),("5-Frotu Infusion 20ml","Punjab Medical Services",300,1)]
tot=sum(x[2] for x in items);assert tot==2200
n=lambda v:f"{v:,}"
prods=[("Askprin 75mg Tablet","Citi pharma ltd",1200,11,0),("3-Sporin Capsules 400mg","Werrick Pharmaceuticals",450,46,1),("5-Frotu Infusion 20ml","Punjab Medical Services",300,44,1),("Askprin 150mg Tablet","Citi pharma ltd",60,43,0)]
rx='<u class=rx>Rx</u>'
P="".join(f'<div class=p><div><b>{a}</b><i>{m}</i><p><u class=pr>Rs.{n(r)}</u><u class=st>Stock: {s}</u>{rx if x else ""}</p></div><span class=ad>{ic("shopping-cart","#fff",38,2.4)}Add</span></div>' for a,m,r,s,x in prods)
C="".join(f'<div class=c><div><b>{a}</b><i>{m}</i></div><s>&minus;</s><q>1</q><s>+</s><em>Rs.{n(r)}</em></div>' for a,m,r,x in items)
pathlib.Path('dev_screen.html').write_text(f"""<meta charset=utf-8><style>{F}q{{quotes:none}}s{{text-decoration:none}}
body{{width:1600px;height:1000px;overflow:hidden;position:relative}}
.t{{height:88px;border-bottom:2px solid #e3e7ee;display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:700;position:relative}}.t div{{position:absolute;right:34px;display:flex;gap:30px}}
.l{{position:absolute;left:0;top:88px;width:790px;height:912px;padding:18px 22px 0 26px;border-right:2px solid #e3e7ee}}
.se{{height:84px;border-radius:18px;background:#f4f5f7;border:2px solid #e6e8ec;display:flex;align-items:center;gap:18px;padding:0 24px;font-size:29px;color:#6b7280;white-space:nowrap}}.se svg:last-child{{margin-left:auto}}
.sh{{display:flex;justify-content:space-between;align-items:center;font-size:28px;color:#6b7280;height:66px}}.sh u{{border:2px solid #dfe3ea;border-radius:14px;color:{NV};font-weight:600;padding:3px 18px;font-size:27px}}
.p{{border:2px solid #e6e9ef;border-radius:22px;height:176px;margin-bottom:16px;padding:0 20px 0 24px;display:flex;align-items:center;justify-content:space-between;box-shadow:0 3px 8px rgba(11,31,68,.05)}}
.p b,.c b{{display:block;font-size:35px;font-weight:600;line-height:1.25;white-space:nowrap}}.p i,.c i{{display:block;font-size:26px;color:#6b7280;line-height:1.3;white-space:nowrap}}
.p p{{display:flex;gap:12px;margin-top:8px}}.p p u{{font-size:28px;font-weight:700;border-radius:11px;padding:3px 15px}}.pr{{background:#e3e9f3;color:{NV}}}.st{{background:#e6f3e8;color:#22752f}}.rx{{background:#fbe3e3;color:#c62828}}
.ad{{background:{NV};color:#fff;border-radius:16px;width:156px;height:112px;display:flex;align-items:center;justify-content:center;gap:10px;font-size:32px;font-weight:600}}
.r{{position:absolute;left:790px;right:0;top:88px;height:912px;padding:0 24px 0 24px}}.h{{height:98px;display:flex;align-items:center;gap:18px;font-size:38px;font-weight:700}}.h u{{background:{NV};color:#fff;border-radius:24px;font-size:28px;padding:3px 18px}}.h span{{margin-left:auto;font-size:28px;font-weight:600;color:#475069;background:#eef0f4;border:2px solid #dfe3ea;border-radius:13px;padding:5px 18px}}
.c{{background:#fafbfc;border:2px solid #e6e9ef;border-radius:20px;height:126px;margin-bottom:14px;padding:0 20px;display:flex;align-items:center;gap:12px}}.c div{{flex:1;min-width:0}}.c b{{font-size:32px}}.c i{{font-size:25px}}
.c s{{width:46px;height:46px;border-radius:11px;background:#e3e9f3;color:{NV};font-size:34px;font-weight:600;display:flex;align-items:center;justify-content:center;line-height:1}}.c q{{font-size:30px;font-weight:600}}.c em{{font-size:32px;font-weight:700;color:{NV};width:134px;text-align:right}}</style>
<div class=t>Sales<div>{ic("cloud-check","#22752f",50) if pathlib.Path("node_modules/lucide-static/icons/cloud-check.svg").exists() else ic("cloud","#22752f",50)}{ic("bell",NV,48)}</div></div>
<div class=l><div class=se>{ic("search",NV,42,2.6)}Search by name, company or batch{ic("scan-barcode",NV,46)}</div><div class=sh>Showing 12 products<u>All categories</u></div>{P}</div>
<div class=r><div class=h>{ic("shopping-cart",NV,44,2.6)}Cart<u>4</u><span>Udhaar</span></div>{C}</div>""")
M="".join(f'<div class=c><div><b>{a}</b><i>Qty 1</i></div><em>Rs.{n(r)}</em></div>' for a,r in zip(["5-FU Injection","Askprin 75mg","3-Sporin 400","5-Frotu 20ml"],[x[2] for x in items]))
pathlib.Path('dev_phone.html').write_text(f"""<meta charset=utf-8><style>{F}body{{width:520px;height:1080px;overflow:hidden;background:#fff}}
.t{{height:176px;padding-top:84px;text-align:center;font-size:44px;font-weight:700;border-bottom:3px solid #e3e7ee}}.h{{height:98px;display:flex;align-items:center;gap:16px;font-size:42px;font-weight:700;padding:0 26px}}.h u{{background:{NV};color:#fff;border-radius:26px;font-size:32px;padding:2px 20px}}
.c{{margin:0 20px 14px;background:#fafbfc;border:3px solid #e6e9ef;border-radius:22px;height:124px;display:flex;align-items:center;justify-content:space-between;padding:0 20px}}.c b{{display:block;font-size:35px;font-weight:600;line-height:1.25;white-space:nowrap}}.c i{{display:block;font-size:28px;color:#6b7280;line-height:1.2}}.c em{{font-size:37px;font-weight:700;color:{NV}}}
.z{{margin:0 24px;height:104px;border-top:3px solid #cfd6e2;display:flex;align-items:center;justify-content:space-between;font-size:39px;font-weight:700}}.z em{{font-size:54px;font-weight:800;color:{NV}}}.b{{margin:0 20px;background:{NV};color:#fff;border-radius:24px;height:104px;display:flex;align-items:center;justify-content:center;font-size:43px;font-weight:700}}</style>
<div class=t>Sales</div><div class=h>{ic("shopping-cart",NV,46,2.6)}Cart<u>4</u></div>{M}<div class=z>Total<em>Rs.{n(tot)}</em></div><div class=b>Complete Sale</div>""")
code=Code128('INV-000128').build()[0]
bars="".join(f'<rect x="{m.start()}" width="{len(m.group())}" height="60"/>' for m in re.finditer('1+',code))
rr="".join(f'<div class=f><span>{a.replace("Capsules","Caps")}</span><span>{n(r)}</span></div>' for a,_,r,_ in items)
pathlib.Path('dev_receipt.html').write_text(f"""<meta charset=utf-8><style>{F}body{{width:576px;height:760px;padding:40px 34px 0;color:#111;text-align:center}}
.l svg{{display:block;margin:0 auto 14px}}.q{{font-size:30px;font-weight:600}}hr{{border:0;border-top:4px dashed #777;margin:16px 0}}.f{{display:flex;justify-content:space-between;font-size:34px;font-weight:600;line-height:1.6;white-space:nowrap}}
.g{{background:#0b1f44;color:#fff;border-radius:12px;font-size:44px;font-weight:800;padding:4px 20px;margin:4px 0 24px}}</style><div class=l>{L(508)}</div><div class=q>Invoice INV-000128</div><hr>{rr}<hr><div class="f g"><span>TOTAL</span><span>Rs {n(tot)}</span></div><svg viewBox="0 0 {len(code)} 60" width="440" height="92" preserveAspectRatio="none">{bars}</svg>""")
