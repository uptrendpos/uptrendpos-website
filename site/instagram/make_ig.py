"""Build 1080-wide WebP masters for the Instagram section into the assets repo img/ folder."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from ig_list import *
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/uptrendpos-site-assets/img/'
def save(im, name):
    im = im.convert('RGB'); w, h = im.size
    r = w / h
    if abs(r - 1) < 0.01: im = im.resize((1080, 1080), Image.LANCZOS)
    else: im = im.resize((1080, 1350), Image.LANCZOS)
    im.save(OUT + name + '.webp', 'WEBP', quality=82, method=6)
    return im.size
def reel(path):
    im = Image.open(path); w, h = im.size
    top = int(h * 215 / 1920); return im.crop((0, top, w, top + int(w * 1.25)))
out = []
for slug, p, cap in EN_ROW1: out.append(('uptrendpos-ig-' + slug, save(Image.open(p), 'uptrendpos-ig-' + slug), 'en', 1, cap))
for slug, p, cap in UR_ROW1: out.append(('uptrendpos-ig-' + slug, save(Image.open(p), 'uptrendpos-ig-' + slug), 'ur', 1, cap))
import glob
for n, slug, ce, cu in REELS:
    pe = glob.glob(R + 'English/UpTrendPos-Reel-%s-*-EN.jpg' % n)[0]; pu = glob.glob(R + 'Urdu/UpTrendPos-Reel-%s-*-UR.jpg' % n)[0]
    out.append(('uptrendpos-ig-biz-' + slug, save(reel(pe), 'uptrendpos-ig-biz-' + slug), 'en', 2, ce + ' - UpTrendPos POS software'))
    out.append(('uptrendpos-ig-ur-biz-' + slug, save(reel(pu), 'uptrendpos-ig-ur-biz-' + slug), 'ur', 2, cu + ' کے لیے POS سافٹ ویئر'))
import json
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'ig_built.json'), 'w'), ensure_ascii=False, indent=0)
print(len(out), 'images')
