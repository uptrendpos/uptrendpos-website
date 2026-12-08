"""Stack the step pictures of articles into one review image: python3 review.py slug [slug...]"""
import sys, glob
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 26)
ims = []
for slug in sys.argv[1:]:
    for f in sorted(glob.glob(f'/home/claude/docs_work/help/uptrendpos-help-{slug}-*.webp'), key=lambda x: int(x.rsplit('-', 1)[1].split('.')[0])):
        im = Image.open(f).convert('RGB'); s = min(1, 700 / im.width, 700 / im.height); im = im.resize((int(im.width * s), int(im.height * s)))
        ims.append((f.split('help-')[1], im))
cols = 3; W = 720
rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
H = sum(max(i.height for _, i in r) + 40 for r in rows)
g = Image.new('RGB', (W * cols, H), '#777'); d = ImageDraw.Draw(g); y = 0
for r in rows:
    for k, (n, im) in enumerate(r):
        g.paste(im, (k * W, y + 34)); d.text((k * W + 4, y + 2), n.replace('.webp', '')[-40:], font=F, fill='yellow')
    y += max(i.height for _, i in r) + 40
g.save('/tmp/claude-0/s/489064656644/scratchpad/v/review.png'); print(g.size)
