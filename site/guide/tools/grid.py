"""Contact grids of one screenshot folder: 3x3 per image, numbered. Usage: python3 grid.py Folder [Folder...]"""
import os, re, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = '/home/claude/docs_work/raw/Documentation ScreenShots'
F = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 30)
for folder in sys.argv[1:]:
    nums = sorted(int(re.search(r'\((\d+)\)', f).group(1)) for f in os.listdir(os.path.join(ROOT, folder)) if re.search(r'\((\d+)\)', f))
    for k in range(0, len(nums), 9):
        g = Image.new('RGB', (1920, 1080), 'white'); d = ImageDraw.Draw(g)
        for i, n in enumerate(nums[k:k + 9]):
            im = Image.open(os.path.join(ROOT, folder, f'Screenshot ({n}).png')).convert('RGB').crop((300, 0, 1920, 1040)).resize((640, 360))
            x, y = (i % 3) * 640, (i // 3) * 360
            g.paste(im, (x, y)); d.rectangle((x, y, x + 90, y + 40), fill='red'); d.text((x + 6, y + 2), str(n), font=F, fill='white')
            d.rectangle((x, y, x + 639, y + 359), outline='#333')
        p = f'/home/claude/docs_work/grids/{folder}_{k // 9 + 1}.png'; g.save(p); print(p, nums[k:k + 9])
