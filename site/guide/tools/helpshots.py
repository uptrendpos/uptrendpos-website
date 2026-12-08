"""Step screenshots for the UpTrendPos Help Center (one small, cleaned picture per important step).

Usage: python3 helpshots.py                 -> every article in help_shotlist.STEPS
       python3 helpshots.py how-to-make-a-sale ...  -> only those articles
Each step shot: (n, folder, number, box, hl)
  box = (x0, y0, x1, y1) on the 1920x1080 screenshot (only the part of the screen the step is about)
  hl  = optional (x0, y0, x1, y1) on the same screenshot: the button / field to look at, drawn as a yellow ring.
Output: /home/claude/docs_work/help/uptrendpos-help-<slug>-<n>.webp (WebP q84, max 1100 px wide, never upscaled).
Privacy: the same OCR repaint as the old guide (shots.clean): brands, customers, phones, private text.
"""
import os, sys, json
from PIL import Image, ImageDraw
import shots
from help_shotlist import STEPS

OUT = '/home/claude/docs_work/help'
os.makedirs(OUT, exist_ok=True)
ROOT = shots.ROOT


def ring(im, box, off):
    x0, y0, x1, y1 = (box[0] - off[0], box[1] - off[1], box[2] - off[0], box[3] - off[1])
    d = ImageDraw.Draw(im, 'RGBA')
    for i, a in ((10, 40), (7, 70), (4, 255)):
        d.rounded_rectangle((x0 - i, y0 - i, x1 + i, y1 + i), radius=12 + i, outline=(250, 200, 20, a), width=3 if a == 255 else 4)


def build(slug, n, folder, num, box, hl=None, extra=(), width=1100):
    fn = os.path.join(ROOT, folder, f'Screenshot ({num}).png')
    im = Image.open(fn).convert('RGB').crop(box)
    # own fixes first, so the OCR pass does not repaint them again; (box, None) blanks, (box, text, ink_box) writes
    for e in extra:
        if e[1] is None:
            ImageDraw.Draw(im).rectangle(e[0], fill=shots.bg_of(im, e[0]))
    for e in extra:
        if e[1] is not None:
            bg = shots.bg_of(im, e[0])
            ink = (34, 34, 34) if len(e) < 3 else e[2]
            f = shots.ImageFont.truetype(shots.FONTS['r'], max(8, round((e[0][3] - e[0][1]) * 1.15)))
            bb = f.getbbox(e[1])
            x = e[0][2] - (bb[2] - bb[0]) if len(e) > 3 and e[3] == 'r' else e[0][0]
            ImageDraw.Draw(im).text((x - bb[0], e[0][1] - bb[1]), e[1], font=f, fill=ink)
    fixes = shots.clean(im)
    if hl:
        ring(im, hl, box)
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    p = os.path.join(OUT, f'uptrendpos-help-{slug}-{n}.webp')
    im.save(p, 'WEBP', quality=84, method=6)
    return p, im.size, os.path.getsize(p), fixes


CONTENT = (340, 30, 1920, 1035)


def spec(st):
    """Turns a dict step spec into (n, folder, num, box, hl, extra).
    keys: n, f, s, box | at (phrase to centre on) + size (w, h) | none = whole content area; hl = phrase or box; pad = (x, y) around a phrase hl."""
    if isinstance(st, tuple):
        return st[0], st[1], st[2], st[3], (st[4] if len(st) > 4 else None), (st[5] if len(st) > 5 else ())
    from anchor import find
    f, num = st['f'], st['s']
    hl = st.get('hl')
    if isinstance(hl, str):
        b = find(f, num, hl, st.get('nth', 0), st.get('in'))
        if not b:
            raise SystemExit('highlight not found: %s %s %s' % (f, num, hl))
        px, py = st.get('pad', (16, 11))
        hl = (b[0] - px, b[1] - py, b[2] + px, b[3] + py)
        if st.get('hlx'):
            hl = (st['hlx'][0], hl[1], st['hlx'][1], hl[3])
    box = st.get('box')
    if box is None and st.get('at'):
        b = find(f, num, st['at'], st.get('nth', 0), st.get('in'))
        if not b:
            raise SystemExit('anchor not found: %s %s %s' % (f, num, st['at']))
        w, h = st.get('size', (900, 520))
        cx, cy = (b[0] + b[2]) // 2, (b[1] + b[3]) // 2
        x0 = min(max(CONTENT[0], cx - w // 2), CONTENT[2] - w)
        y0 = min(max(CONTENT[1], cy - int(h * st.get('ay', .45))), CONTENT[3] - h)
        box = (x0, y0, x0 + w, y0 + h)
    if box is None:
        box = CONTENT
    return st['n'], f, num, box, hl, st.get('extra', ())


if __name__ == '__main__':
    want = set(sys.argv[1:])
    sizes = {}
    sp = os.path.join(OUT, 'sizes.json')
    if os.path.exists(sp):
        sizes = json.load(open(sp))
    for slug, steps in STEPS.items():
        if want and slug not in want:
            continue
        for st in steps:
            n, folder, num, box, hl, extra = spec(st)
            p, size, b, fx = build(slug, n, folder, num, box, hl, extra)
            sizes[os.path.basename(p)] = size
            print(f'{slug:42s} {n} {size[0]}x{size[1]} {b // 1024:3d} KB fixes={fx}')
    json.dump(sizes, open(sp, 'w'), indent=0)
