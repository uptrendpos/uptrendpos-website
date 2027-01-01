"""Run after ur_tool.py apply: python3 udhaar-khata-app.post.py <slug>.ur.html - numbers like 7+ and 7, 15, 30+ read left to right."""
import re, sys
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
h, k = re.subn(r'<bdi>([\d, ]+\+)</bdi>', r'<bdi dir="ltr">\1</bdi>', h)
print('plus', k); open(p, 'w', encoding='utf-8').write(h)
