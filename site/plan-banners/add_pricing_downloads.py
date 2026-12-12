"""Add a 'Download feature list (PDF)' link at the bottom of each plan card on the pricing page (EN + UR).
Idempotent: re-running replaces the existing block. Links point to uploads/utpk/plans/*.pdf (vector PDF, not touched
by the host image CDN). Styling: Site Kit 1.9.8 CSS block "1.9.8 Plan feature list download".
python3 add_pricing_downloads.py <assets-pages-dir>"""
import re, sys

D = sys.argv[1].rstrip('/') + '/'
BASE = 'https://uptrendpos.com/wp-content/uploads/utpk/plans/'
VER = '20261212'  # bump when the PDFs are replaced (same file names) so browsers and the CDN fetch the new file
TXT = {'en': ('Download feature list', 'PDF', 'Download the full {n}-feature list of the {P} plan as a PDF'),
       'ur': ('فیچرز کی مکمل فہرست ڈاؤن لوڈ کریں', 'PDF', '{P} پلان کے {n} فیچرز کی مکمل فہرست PDF میں ڈاؤن لوڈ کریں')}
PLANS = [('basic', 'Basic', 57), ('pro', 'Pro', 66), ('enterprise', 'Enterprise', 78)]


def block(lang, slug, P, n, nl):
    t, tag, aria = TXT[lang]
    return (f'{nl}<div class="utp-plan-dl"><a href="{BASE}uptrendpos-{slug}-plan-features-{lang}.pdf?v={VER}" '
            f'download="UpTrendPos-{P}-Plan-Features{"-Urdu" if lang == "ur" else ""}.pdf" '
            f'data-track="pricing_{slug}_features_pdf" aria-label="{aria.format(n=n, P=P)}">'
            f'<span class="utp-plan-dl-t">{t}</span> <span class="utp-plan-dl-tag">{tag}</span></a></div>')


for lang, path in (('en', 'pos-software-pricing.html'), ('ur', 'ur/pos-software-pricing.html')):
    h = open(D + path, encoding='utf-8').read()
    h = re.sub(r'\s*<div class="utp-plan-dl">.*?</div>', '', h, flags=re.S)  # idempotent
    arts = list(re.finditer(r'<article class="utp-plan[^"]*">.*?</article>', h, re.S))
    assert len(arts) == 3, (path, len(arts))
    out, pos = [], 0
    for (slug, P, n), m in zip(PLANS, arts):
        a = m.group(0)
        assert f'<h3>{P}</h3>' in a, (path, P)
        nl = '\n          ' if lang == 'en' else '\n'
        a = a.replace('</article>', block(lang, slug, P, n, nl) + ('\n        ' if lang == 'en' else '\n') + '</article>', 1)
        a = re.sub(r'(</ul>)\n\s*\n', r'\1\n', a)
        out.append(h[pos:m.start()]); out.append(a); pos = m.end()
    out.append(h[pos:])
    h = ''.join(out)
    assert h.count('class="utp-plan-dl"') == 3
    open(D + path, 'w', encoding='utf-8').write(h)
    print('ok', path)
