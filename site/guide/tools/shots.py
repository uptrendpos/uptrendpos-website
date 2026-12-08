"""Crop, clean (replace brand/customer/private text) and export guide screenshots as WebP.

Usage: python3 shots.py            -> builds every shot in SHOTS into out/
       python3 shots.py g-pos ...  -> only those
Each shot: (out_name, folder, number, crop_mode, extra_paint)
crop_mode: 'content' = remove app sidebar + window chrome, 'full' = only window chrome, (x0,y0,x1,y1) = custom box on 1920x1080.
"""
import os, re, sys, difflib
from PIL import Image, ImageDraw, ImageFont, ImageStat
import pytesseract, warnings
warnings.filterwarnings('ignore')

ROOT = '/home/claude/docs_work/raw/Documentation ScreenShots'
OUT = '/home/claude/docs_work/shots'
os.makedirs(OUT, exist_ok=True)
FONTS = {
    'r': '/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf',
    'm': '/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf',
    'b': '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',
}

# Canonical line -> replacement (case-insensitive fuzzy match on OCR line text)
CANON = [
    ('7up Free Tin 250ML', 'Lemon Drink Tin 250ml'),
    ('Dalda Banaspati Ghee 1 kg Pouch', 'Banaspati Ghee 1 kg Pouch'),
    ('Kisan Banaspati Ghee 1 kg Pouch', 'Desi Banaspati Ghee 1 kg Pouch'),
    ('Dalda SunFlower Oil 3L', 'Sunflower Cooking Oil 3 L'),
    ('Lipton Danedar Strong Tea 170gm', 'Danedar Strong Tea 170 g'),
    ('Supreme Tea 900G', 'Family Pack Tea 900 g'),
    ('PepsiCo · 7up', 'Drinks Co'),
    ('PepsiCo', 'Drinks Co'),
    ('Dalda Foods · Dalda', 'Ghee Mills'),
    ('Dalda Foods', 'Ghee Mills'),
    ('Kisan Ghee · Kisan', 'Desi Ghee Co'),
    ('Kisan Ghee', 'Desi Ghee Co'),
    ('Unilever Pakistan · Lipton', 'Tea House'),
    ('Unilever Pakistan · Supreme', 'Tea House'),
    ('Unilever Pakistan', 'Tea House'),
    ('Panadol Extra 24 tablets', 'Cooking Oil 1 L Bottle'),
    ('1. Panadol Extra 24 tablets', '1. Cooking Oil 1 L Bottle'),
    ('Surf Excel 1 kg', 'Washing Powder 1 kg'),
    ('2. Surf Excel 1 kg', '2. Washing Powder 1 kg'),
    ('Dettol Soap 115 g', 'Bath Soap 115 g'),
    ('3. Dettol Soap 115 g', '3. Bath Soap 115 g'),
    ('N/S Spray, Syp & Drops are not returnable.', 'Goods once sold are exchanged with the bill only.'),
    ('Customer Walk through', 'Customer Walk-in'),
    ('Punjabi Organic', 'Desi Farms'),
    ('e.g. Panadol 500mg Tablet', 'e.g. Cooking Oil 1 L Bottle'),
    ('e.g. Panadol — Tablet, Syrup, 500mg, 650mg', 'e.g. Tea — 95 g, 190 g, 475 g, 900 g'),
    ('Override price (from P7)', 'Override price'),
    ('Mr Ali', 'Ali Raza'),
    ('Markup Rs 18,998.67', 'Markup Rs 19,000'),
    ('Rs 18,998.67', 'Rs 19,000'),
    ('Markup: 10.0% (+Rs 18999)', 'Markup: 10.0% (+Rs 19000)'),
    ('Markup: 10.0% (+Rs 18999) 1/3 paid', 'Markup: 10.0% (+Rs 19000)   1/3 paid'),
    ('Abd', 'Hamid'),
    ('Saved now; used when price lists arrive', 'Sell at a price other than the price list'),
    ('Demo · Installments', 'Ahmed Khan · Installments'),
    ('Demo 01 Admin', 'Shop Owner'),
    ('demo01@uptrendpos.com', 'owner@yourshop.pk'),
]
BRAND_WORDS = re.compile(r'(punjabi organic|18,998|18998|\babd\b|mr ali|\bP7\b|dalda|kisan|lipton|supreme|7up|jup\b|pepsi|unilever|panadol|surf|dettol|meezan|demo|walk through|0316|0312|0315|0234|02349|lahori|molfix|spray, syp)', re.I)
# Word-level swaps for lines that do not match a canonical line
WORDS = {'demo92': 'Bilal', 'Demo92': 'Usman', 'Demo': 'Ahmed', 'Abd': 'Hamid', 'Ali': 'Ali Raza', 'Meezan': 'Bank',
         'Dalda': 'Ghee', 'Kisan': 'Desi', 'Lipton': 'Tea', 'Supreme': 'Family', '7up': 'Lemon', 'Panadol': 'Cooking',
         'PepsiCo': 'Drinks', 'Unilever': 'Tea', 'Pakistan': 'House'}


def bg_of(im, box):
    x0, y0, x1, y1 = box
    strip = [im.crop((x0, max(0, y0 - 3), x1, max(1, y0 - 1))), im.crop((x0, y1 + 1, x1, min(im.height, y1 + 3)))]
    px = []
    for s in strip:
        px += list(s.getdata())
    px.sort(key=lambda p: sum(p))
    return px[len(px) // 2] if px else (255, 255, 255)


def ink_of(im, box, bg):
    reg = im.crop(box)
    best, bd = (30, 30, 30), -1
    for p in reg.getdata():
        d = sum(abs(a - b) for a, b in zip(p, bg))
        if d > bd:
            bd, best = d, p
    return best


def weight_of(im, box, bg):
    reg = im.crop(box)
    n = sum(1 for p in reg.getdata() if sum(abs(a - b) for a, b in zip(p, bg)) > 200)
    r = n / max(1, reg.width * reg.height)
    return 'b' if r > 0.30 else ('m' if r > 0.20 else 'r')


def _ratio(img, bg):
    n = sum(1 for p in img.getdata() if sum(abs(a - b) for a, b in zip(p, bg)) > 200)
    return n / max(1, img.width * img.height)


def draw_text(im, box, text, ref_text):
    x0, y0, x1, y1 = box
    bg = bg_of(im, box)
    ink = ink_of(im, box, bg)
    ref = ref_text or text
    h, wbox = y1 - y0, x1 - x0
    orig = im.crop(box)
    r0 = _ratio(orig, bg)
    best = None
    for wt in ('r', 'm', 'b'):
        # size from width (most reliable when ref == original text), capped by height
        size = 8
        for s in range(8, int(h * 2.4) + 2):
            f = ImageFont.truetype(FONTS[wt], s)
            bb = f.getbbox(ref)
            if (bb[2] - bb[0]) > wbox + 1 or (bb[3] - bb[1]) > h + 2:
                break
            size = s
        f = ImageFont.truetype(FONTS[wt], size)
        bb = f.getbbox(ref)
        tmp = Image.new('RGB', (max(1, bb[2] - bb[0]), max(1, bb[3] - bb[1])), bg)
        ImageDraw.Draw(tmp).text((-bb[0], -bb[1]), ref, font=f, fill=ink)
        tmp = tmp.resize((max(1, wbox), max(1, h)))
        score = abs(_ratio(tmp, bg) - r0)
        if best is None or score < best[0]:
            best = (score, wt, size)
    _, wt, size = best
    f = ImageFont.truetype(FONTS[wt], size)
    bb = f.getbbox(ref)
    d = ImageDraw.Draw(im)
    d.rectangle((x0 - 2, y0 - 2, x1 + 2, y1 + 2), fill=bg)
    d.text((x0 - bb[0], y1 - bb[3] if ref_text is None else y0 - bb[1]), text, font=f, fill=ink)


def lines_of(im, psm=11):
    data = pytesseract.image_to_data(im, output_type=pytesseract.Output.DICT, config='--psm %d' % psm)
    # psm 11 gives sparse words; group by block/par/line
    groups = {}
    for i, t in enumerate(data['text']):
        if not t.strip() or (len(t.strip()) == 1 and not t.strip().isalnum()):
            continue
        k = (data['block_num'][i], data['par_num'][i], data['line_num'][i])
        groups.setdefault(k, []).append((data['left'][i], data['top'][i], data['width'][i], data['height'][i], t))
    out = []
    for ws in groups.values():
        ws.sort()
        # split a group where the gap is large (columns)
        cur = [ws[0]]
        for w in ws[1:]:
            px = cur[-1][0] + cur[-1][2]
            if w[0] - px > max(28, cur[-1][3] * 2.2):
                out.append(cur); cur = [w]
            else:
                cur.append(w)
        out.append(cur)
    res = []
    for ws in out:
        x0 = min(w[0] for w in ws); y0 = min(w[1] for w in ws)
        x1 = max(w[0] + w[2] for w in ws); y1 = max(w[1] + w[3] for w in ws)
        res.append(((x0, y0, x1, y1), ' '.join(w[4] for w in ws), ws))
    return res


def clean(im, extra=()):
    n = 0
    for p in (11, 3):
        n += _clean(im, p)
    for (box, text) in extra:
        if text is None:
            ImageDraw.Draw(im).rectangle(box, fill=bg_of(im, box))
        else:
            draw_text(im, box, text, text)
    return n


def _clean(im, psm):
    """Replace brand / private text. Works on a 2x upscaled copy for OCR accuracy."""
    from PIL import ImageOps
    big = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    if psm == 3:
        big = ImageOps.autocontrast(big, cutoff=2)
    n = 0
    for (box, text, ws) in lines_of(big, psm):
        if not BRAND_WORDS.search(text):
            continue
        sbox = tuple(v // 2 for v in box)
        best, br = None, 0
        for a, b in CANON:
            r = difflib.SequenceMatcher(None, text.lower().replace('|', ''), a.lower()).ratio()
            if r > br:
                best, br = (a, b), r
        if best and br >= 0.72:
            draw_text(im, sbox, best[1], text if abs(len(text) - len(best[0])) > 3 else best[0]); n += 1
            continue
        # word-level: repaint only brand words
        for (x, y, w, h, t) in ws:
            if BRAND_WORDS.search(t) or re.fullmatch(r'0\d{8,10}', t.strip('.,')):
                core = t.strip('.,:·')
                rep = WORDS.get(core)
                if rep is None and core.lower().startswith('demo'):
                    rep = 'Bilal' if '9' in core else 'Ahmed'
                if rep is None:
                    rep = '0300 1234567' if re.fullmatch(r'0\d{8,10}', core) else ''
                b2 = (x // 2, y // 2, (x + w) // 2, (y + h) // 2)
                draw_text(im, b2, rep, core if rep else None) if rep else ImageDraw.Draw(im).rectangle(b2, fill=bg_of(im, b2))
                n += 1
    return n


def trim(im, top=70, pad=28, minw=760):
    """Cut empty side columns (forms sit in the middle of a wide window) so text reads bigger on phones."""
    from PIL import ImageChops
    g = im.convert('L').crop((0, top, im.width, im.height)).point(lambda v: 255 if v < 232 else 0)
    bb = g.getbbox()
    if not bb:
        return im
    x0, x1 = max(0, bb[0] - pad), min(im.width, bb[2] + pad)
    if x1 - x0 < minw:
        c = (x0 + x1) // 2
        x0, x1 = max(0, c - minw // 2), min(im.width, c + minw // 2)
    if (x1 - x0) > im.width * 0.86:
        return im
    return im.crop((x0, 0, x1, im.height))


def build(name, folder, num, crop='content', extra=(), width=1400):
    fn = os.path.join(ROOT, folder, f'Screenshot ({num}).png') if isinstance(num, int) else os.path.join(ROOT, folder, num)
    im = Image.open(fn).convert('RGB')
    if crop == 'content':
        box = (340, 30, 1920, 1030)
    elif crop == 'full':
        box = (0, 30, 1920, 1030)
    else:
        box = crop
    im = im.crop(box)
    n = clean(im, extra)
    im = trim(im)
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    p = os.path.join(OUT, f'uptrendpos-guide-{name}.webp')
    im.save(p, 'WEBP', quality=82, method=6)
    return p, im.size, os.path.getsize(p), n


if __name__ == '__main__':
    from shotlist import SHOTS
    want = set(sys.argv[1:])
    for s in SHOTS:
        if want and s[0] not in want:
            continue
        p, size, b, n = build(*s)
        print(f'{s[0]:22s} {size[0]}x{size[1]} {b // 1024:4d} KB  fixes={n}')
