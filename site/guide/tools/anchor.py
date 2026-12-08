"""Find a phrase on a screenshot with OCR (cached word boxes) -> box on the 1920x1080 picture."""
import os, re, json, difflib
from PIL import Image
import pytesseract
ROOT = '/home/claude/docs_work/raw/Documentation ScreenShots'
CACHE = '/home/claude/docs_work/ocrbox'

def words(folder, num):
    p = os.path.join(CACHE, f'{folder}_{num}.json')
    if os.path.exists(p):
        return json.load(open(p))
    im = Image.open(os.path.join(ROOT, folder, f'Screenshot ({num}).png')).convert('RGB')
    from PIL import ImageOps
    big = im.resize((im.width * 2, im.height * 2))
    out = []
    for img in (big, ImageOps.invert(ImageOps.grayscale(big))):
        d = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT, config='--psm 11')
        out += [(d['text'][i], d['left'][i] // 2, d['top'][i] // 2, (d['left'][i] + d['width'][i]) // 2, (d['top'][i] + d['height'][i]) // 2)
                for i in range(len(d['text'])) if d['text'][i].strip()]
    # sort reading order
    out.sort(key=lambda w: (round(w[2] / 12), w[1]))
    json.dump(out, open(p, 'w'))
    return out

def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

def lines(ws):
    uniq = []
    for w in ws:
        if any(abs(w[1] - u[1]) < 6 and abs(w[2] - u[2]) < 6 for u in uniq):
            continue
        uniq.append(w)
    uniq.sort(key=lambda w: (w[2] + w[4]) / 2)
    rows = []
    for w in uniq:
        c = (w[2] + w[4]) / 2
        if rows and abs(rows[-1][0] - c) <= 8:
            rows[-1][1].append(w)
        else:
            rows.append([c, [w]])
    return [sorted(r[1], key=lambda w: w[1]) for r in rows]


def find(folder, num, phrase, nth=0, region=None):
    ws = words(folder, num)
    if region:
        ws = [w for w in ws if w[1] >= region[0] and w[2] >= region[1] and w[3] <= region[2] and w[4] <= region[3]]
    n = len(phrase.split())
    hits = []
    for row in lines(ws):
        for i in range(len(row) - n + 1):
            seq = row[i:i + n]
            r = difflib.SequenceMatcher(None, norm(' '.join(w[0] for w in seq)), norm(phrase)).ratio()
            if r > 0.88:
                hits.append((r, (min(w[1] for w in seq), min(w[2] for w in seq), max(w[3] for w in seq), max(w[4] for w in seq))))
    if not hits:
        return None
    hits.sort(key=lambda h: (h[1][1], h[1][0]))
    return hits[min(nth, len(hits) - 1)][1]
