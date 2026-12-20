"""1.9.14 (20 Dec 2026): business models block on Home + Industries hub, EN + UR.
Retail POS is live; Wholesale, Warehouse, Distribution, Manufacturing are "Coming soon" (no links).
Idempotent: a page that already has class="utp-models" is left alone.
Usage: python3 add_models.py <assets repo path>
"""
import re, sys
A = sys.argv[1]
SV = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
IC = {
 'retail': '<path d="M3 9l1.5-5h15L21 9"/><path d="M4 9v11h16V9"/><path d="M9 20v-6h6v6"/><path d="M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/>',
 'wholesale': '<rect x="3" y="12" width="8" height="8" rx="1"/><rect x="13" y="12" width="8" height="8" rx="1"/><rect x="8" y="4" width="8" height="8" rx="1"/>',
 'warehouse': '<path d="M3 21V9l9-5 9 5v12"/><path d="M7 21v-8h10v8"/><path d="M7 17h10"/>',
 'distribution': '<path d="M3 6h11v10H3z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 'manufacturing': '<path d="M3 21V11l6 3v-3l6 3V7l6-3v17z"/><path d="M7 18h2M11 18h2M15 18h2"/>',
}
T = {
 'en': dict(h='One system, built step by step', p='Retail POS is live today. Wholesale, warehouse, distribution and manufacturing come next on the same system.',
            live='Live', soon='Coming soon', aria='What UpTrendPos covers',
            items=[('retail','Retail POS','Shops, counters and stores'),('wholesale','Wholesale','Bulk sales by carton, bag and piece'),
                   ('warehouse','Warehouse','Godown stock in more than one place'),('distribution','Distribution','Salesmen, routes and order booking'),
                   ('manufacturing','Manufacturing','Production from raw material')]),
 'ur': dict(h='ایک سسٹم، قدم بہ قدم', p='ریٹیل <bdi>POS</bdi> آج لائیو ہے۔ ہول سیل، گودام، ڈسٹری بیوشن اور مینوفیکچرنگ اسی سسٹم پر اگلے مرحلے ہیں۔',
            live='لائیو', soon='جلد آ رہا ہے', aria='UpTrendPos کن کاروباروں کے لیے ہے',
            items=[('retail','ریٹیل <bdi>POS</bdi>','دکانیں، کاؤنٹر اور اسٹور'),('wholesale','ہول سیل','کارٹن، بوری اور پیس میں تھوک فروخت'),
                   ('warehouse','گودام','ایک سے زیادہ جگہوں پر گودام کا اسٹاک'),('distribution','ڈسٹری بیوشن','سیلزمین، روٹ اور آرڈر بکنگ'),
                   ('manufacturing','مینوفیکچرنگ','خام مال سے پیداوار')]),
}
def block(lang, retail_href):
    t = T[lang]; li = []
    for key, name, line in t['items']:
        mi = '<span class="mi">' + SV + IC[key] + '</svg></span>'
        if key == 'retail':
            inner = mi + '<strong>' + name + '</strong><small>' + line + '</small><em class="utp-mtag live">' + t['live'] + '</em>'
            if retail_href:
                inner = '<a href="' + retail_href + '" data-track="models_retail">' + inner + '</a>'
            li.append('<li class="is-live">' + inner + '</li>')
        else:
            li.append('<li>' + mi + '<strong>' + name + '</strong><small>' + line + '</small><em class="utp-mtag">' + t['soon'] + '</em></li>')
    return ('\n      <div class="utp-models" role="region" aria-label="' + t['aria'] + '">\n        <div class="utp-models-head"><h3>' + t['h'] + '</h3><p>' + t['p'] + '</p></div>\n        <ol class="utp-models-row">\n          '
            + '\n          '.join(li) + '\n        </ol>\n      </div>\n')
JOBS = [  # file, section id, lang, retail link
 ('pages/home.html', 'utp-industries', 'en', 'https://uptrendpos.com/industries/'),
 ('pages/ur.html', 'utp-industries', 'ur', 'https://uptrendpos.com/industries/'),  # plugin turns it into the Urdu link on /ur/
 ('pages/industries.html', 'utp-types', 'en', ''),
 ('pages/ur/industries.html', 'utp-types', 'ur', ''),
]
for f, sid, lang, href in JOBS:
    p = A + '/' + f; s = open(p, encoding='utf-8').read()
    if 'class="utp-models"' in s:
        print(f, 'already has the block'); continue
    m = re.search(r'id="' + sid + r'"[^>]*>\s*<div class="utp-wrap">\s*<div class="utp-head">.*?</div>\n', s, re.S)
    assert m, (f, 'section head not found')
    s = s[:m.end()] + block(lang, href) + s[m.end():]
    open(p, 'w', encoding='utf-8').write(s); print(f, 'added')
