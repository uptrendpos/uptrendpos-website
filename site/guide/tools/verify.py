import glob, re, pytesseract, sys
from PIL import Image, ImageOps
pat = re.compile(r'(dalda|kisan|lipton|supreme|7up|\bjup\b|pepsi|unilever|panadol|surf ?excel|dettol|meezan|demo|walk through|0316|0312|0315|02349|molfix|spray, ?syp|syp ?&|abdul|agr|custom plan|P7\b|S86|\bAbd\b|Mr Ali|lahori|naans)', re.I)
for f in sorted(glob.glob('/home/claude/docs_work/shots/*.webp')):
    im = Image.open(f).convert('RGB'); im = im.resize((im.width*2, im.height*2))
    t = pytesseract.image_to_string(im) + '\n' + pytesseract.image_to_string(ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=2))
    hits = sorted(set(m.group(0) for m in pat.finditer(t)))
    if hits: print(f.split('guide-')[1], hits)
