"""Run after ur_tool.py apply: python3 fbr-pos-integration.post.py <slug>.ur.html
1) <summary> is a flex row: text with <bdi> parts is wrapped in one <span> so words stay together.
2) section numbers such as 3(9A) become one <bdi>, 30+ reads left to right."""
import re, sys
p = sys.argv[1]; h = open(p, encoding='utf-8').read()
def f(m):
    c = m.group(2)
    return m.group(0) if '<bdi' not in c or c.startswith('<span>') else m.group(1) + '<span>' + c + '</span>' + m.group(3)
h = re.sub(r'(<summary[^>]*>)(.*?)(</summary>)', f, h, flags=re.S)
h, n = re.subn(r'<bdi>(\d+[A-Z]?)</bdi>\(<bdi>(\d+[A-Z]?)</bdi>\)', r'<bdi>\1(\2)</bdi>', h)
h, k = re.subn(r'<bdi>30\+</bdi>', '<bdi dir="ltr">30+</bdi>', h)
print('sections', n, 'plus', k)
open(p, 'w', encoding='utf-8').write(h)
