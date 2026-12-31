"""Two thermal-bill pictures for /industries/lace-shop-pos-software/ (Abdul, 31 Dec 2026: "hide the number, make the bills a bit nicer, add them to the page").
Base = Abdul's own photos of two bills printed from the app in gaz (INV-000007, INV-000008). The paper, light and counter stay real; the print is set again:
same layout, same quantities, rates and totals, but a sample shop (name, logo), hidden phones, "Item" and "Received" spelled right, shop name once.
The real shop is a prospect, so its name, logo and phone never go on the site. The photos are NOT in this repo.
Run: python3 make_bills.py PHOTO7.jpg PHOTO8.jpg FONT.woff2 OUTDIR"""
import asyncio, base64, pathlib, random, sys
import cv2, numpy as np
from playwright.async_api import async_playwright

P7, P8, FONT, OUT = sys.argv[1:5]
FW, FH = 1000, 1960
LOGO = '<svg width="250" height="250" viewBox="-125 -125 250 250" fill="none" stroke="#111" stroke-width="5">' + ''.join(
    f'<circle cx="{102*np.cos(a):.1f}" cy="{102*np.sin(a):.1f}" r="13"/>' for a in np.linspace(0, 2*np.pi, 25)[:-1]) + \
    '<circle r="88"/><circle r="78" stroke-width="2.5" stroke-dasharray="6 6"/><g stroke-width="6" stroke-linejoin="round"><path d="M-34,-50h68v16h-68zM-34,34h68v16h-68z" fill="#111"/><path d="M-25,-34v68M25,-34v68M-25,-18l50,-9M-25,-1l50,-9M-25,16l50,-9M-25,32l50,-9"/></g></svg>'


def bars(seed):
    r = random.Random(seed); x = 0; o = ''
    while x < 600:
        w = r.choice([5, 5, 8, 12]); o += f'<rect x="{x}" y="0" width="{w}" height="112" fill="#111"/>'; x += w + r.choice([5, 5, 8, 12])
    return f'<svg width="606" height="112">{o}</svg>'


def bill(no, cust, time, lines, total, received):
    rows = ''.join(f'<div class="r"><span class="i">{n}{"<small>" + p + "</small>" if p else ""}</span><span>{q}</span><span>{pr}</span><span>{t:,}</span></div>' for n, p, q, pr, t in lines)
    tot = ''.join(f'<div class="t{" b" if b else ""}"><span>{a}</span><span>{v:,} Rs</span></div>' for a, v, b in
                  [('Grand Total', total, 0), ('Discount', 0, 0), ('Net Total', total, 1), ('Received', received, 0), ('Remaining', total - received, 1)])
    ff = base64.b64encode(pathlib.Path(FONT).read_bytes()).decode()
    return f'''<html><style>@font-face{{font-family:T;src:url(data:font/woff2;base64,{ff})}}
*{{box-sizing:border-box}} body{{margin:0;width:{FW}px;height:{FH}px;background:#fff;color:#111;font:46px/1.17 T;-webkit-text-stroke:.7px #111}}
.c{{text-align:center}} h1{{font:400 88px/1 T;margin:14px 0 20px;-webkit-text-stroke:2.4px #111}} hr{{border:0;border-top:4px dashed #333;margin:20px 0}} .inv{{font-size:50px}}
.r{{display:grid;grid-template-columns:1fr 200px 150px 180px;margin:5px 0}} .r span:not(.i){{text-align:right;white-space:nowrap}} .r small{{display:block;font-size:44px;padding-left:46px}} .h{{-webkit-text-stroke:1.8px #111}}
.t{{display:grid;grid-template-columns:1fr 290px;text-align:right;margin:4px 0}} .b{{-webkit-text-stroke:1.8px #111}} .f{{font-size:42px;margin-top:28px}}</style><body>
<div class="c">{LOGO}<h1>City Lace House</h1></div><div class="c">Main Bazaar<br>Phone: 03XX XXXXXXX</div><hr><div class="c inv">Invoice</div>
<div>Invoice No: {no}<br>Customer: {cust}<br>Date: 31-Dec-26, {time}</div><hr><div class="r h"><span class="i">Item</span><span>Qty</span><span>Price</span><span>Total</span></div><hr>
{rows}<hr>{tot}<hr><div class="c" style="margin-top:26px">{bars(no)}<br>{no}</div><div class="c f">Thank you for your visit!<br>Developed by UpTrendPos | 0319 2223292</div></body></html>'''


async def shots(items):
    async with async_playwright() as p:
        b = await p.chromium.launch(); out = []
        for h in items:
            pg = await b.new_page(viewport={'width': FW, 'height': FH}, device_scale_factor=2)
            await pg.set_content(h); await pg.wait_for_timeout(400)
            print('content', await pg.evaluate('document.body.scrollHeight'), 'of', FH)
            out.append(cv2.imdecode(np.frombuffer(await pg.screenshot(), np.uint8), cv2.IMREAD_GRAYSCALE))
        await b.close(); return out


def compose(photo, up, text, quad, wipe, crop, name):
    im = cv2.imread(photo); im = cv2.resize(im, None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC) if up != 1 else im
    quad, wipe = np.float32(quad) * up, np.float32(wipe) * up
    k = int(im.shape[1] * .05) | 1
    blank = cv2.morphologyEx(cv2.medianBlur(im, 5), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    m0 = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m0, [wipe.astype(np.int32)], 1)  # smooth with paper only, never with the counter
    wt = cv2.GaussianBlur(m0, (0, 0), k * .45)[..., None] + 1e-4
    blank = cv2.GaussianBlur(blank.astype(np.float32) * m0[..., None], (0, 0), k * .45) / wt
    rng = np.random.default_rng(7); g = cv2.GaussianBlur(rng.normal(0, 1, im.shape[:2]).astype(np.float32), (0, 0), 1.1)
    blank += (g / g.std() * 1.6)[..., None]
    m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [wipe.astype(np.int32)], 1); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]
    out = im.astype(np.float32) * (1 - m) + blank * m
    h, w = text.shape; H = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), quad)
    ink = 1 - cv2.warpPerspective(text, H, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA, borderValue=255).astype(np.float32) / 255
    ink = cv2.GaussianBlur(ink, (0, 0), .8)[..., None] * (.93 + .03 * (g / g.std()))[..., None]
    out = out * (1 - ink) + np.float32([44, 38, 42]) * ink
    x0, y0, x1, y1 = [int(v * up) for v in crop]; out = np.clip(out[y0:y1, x0:x1], 0, 255).astype(np.uint8)
    out = cv2.resize(out, (960, 1292), interpolation=cv2.INTER_AREA)
    out = np.clip(out.astype(np.float32) * 1.07 + 4, 0, 255).astype(np.uint8)
    cv2.imwrite(f'{OUT}/{name}.webp', out, [cv2.IMWRITE_WEBP_QUALITY, 84]); print(name, pathlib.Path(f'{OUT}/{name}.webp').stat().st_size // 1024, 'KB')


a, b = asyncio.run(shots([
    bill('INV-000007', 'Walk-in', '12:23 PM', [('Shuttle Lace', '', '10 gaz', 50, 500), ('Shuttle Lace', '1 Roll (40 gaz)', '40 gaz', 50, 2000)], 2500, 2500),
    bill('INV-000008', 'Rabia Aslam', '12:24 PM', [('Shuttle Lace', '8 Roll (320 gaz)', '320 gaz', 52, 16640)], 16640, 10000)]))
s = 1932 / 1659
S = lambda pts: [(x * s, y * s) for x, y in pts]
compose(P7, 1, a, S([(446, 236), (1122, 224), (1176, 1664), (408, 1680)]), S([(440, 200), (1128, 190), (1150, 1000), (1190, 1760), (396, 1770), (418, 1000)]),
        [v * s for v in (258, 118, 1318, 1545)], 'uptrendpos-lace-shop-bill-gaz-and-roll')
compose(P8, 2, b, [(258, 92), (690, 92), (700, 1012), (221, 1008)], [(250, 76), (700, 74), (706, 560), (712, 1068), (208, 1064), (232, 560)], (142, 26, 800, 912), 'uptrendpos-lace-shop-bill-udhaar')
