"""25 Dec 2026 sweep over the business-type pages (EN + UR), from asset commit b0.
1. "Coming soon" removed from things that are live: season sale offers (Enterprise), stock transfer between branches, special price lists.
2. Staff commission is in every plan: Pro+ tag removed in Urdu (English repo files had it right, the live pages did not).
3. Plan legend follows; reviewed date 25 Dec 2026 on every page that changes. Glass page is done by glass_dec25.py."""
import re, glob, os, subprocess, json
A = '/home/claude/assets/'
show = lambda p: subprocess.run(['git', '-C', A, 'show', 'b0:' + p], capture_output=True, text=True, check=True).stdout
SOON_EN, SOON_UR = '<em class="utp-ptag soon">Coming soon</em>', '<em class="utp-ptag soon">جلد آ رہا ہے</em>'
ENT, PRO = '<em class="utp-ptag">Enterprise</em>', '<em class="utp-ptag">Pro+</em>'
LEG_EN, LEG_UR = SOON_EN + ' items are not live yet. ', None
LIVE = re.compile(r'^(Season sale offers|Sale offers)|^(Stock transfer between branches)|^(Special (?:prices|price lists|rates) for )')
RENAME = {'Season sale offers: % off, buy 2 get 1': ('Season sale offers: % off between two dates', 'سیزن سیل آفرز: چنی ہوئی تاریخوں میں % رعایت'),
          'Sale offers: % off, buy 1 get 1': ('Sale offers: % off between two dates', 'سیل آفرز: چنی ہوئی تاریخوں میں % رعایت')}
ENT_LEG_UR = re.search(r'<em class="utp-ptag">Enterprise</em>[^<]*۔ ', show('pages/ur/furniture-shop-pos-software.html')).group(0)
print('UR enterprise legend:', ENT_LEG_UR)
report = {}
for p in sorted(glob.glob(A + 'pages/*.html')):
    n = os.path.basename(p)
    if n.startswith(('glass-shop', 'pos-software-features')) or not os.path.exists(A + 'pages/ur/' + n):
        continue
    en, ur = show('pages/' + n), show('pages/ur/' + n)
    if 'utp-ptag soon' not in en and 'کمیشن' not in ur:
        continue
    e0, u0, did = en, ur, []
    item = re.compile(r'<li>((?:(?!</?li>).)*?)\s*<em class="utp-ptag soon">[^<]*</em>\s*</li>', re.S)
    ie, iu = item.findall(en), item.findall(ur)
    assert len(ie) == len(iu), (n, ie, iu)
    ent = False
    for a, b in zip(ie, iu):
        a = a.strip(); m = LIVE.match(a)
        if not m:
            continue
        ta, tb = RENAME.get(a, (a, b))
        tag = ' ' + ENT if m.group(1) else ''
        ent = ent or bool(tag)
        en, k1 = re.subn(r'<li>' + re.escape(a) + r'\s*<em class="utp-ptag soon">[^<]*</em>\s*</li>', lambda _: '<li>%s%s</li>' % (ta, tag), en)
        ur, k2 = re.subn(r'<li>' + re.escape(b) + r'\s*<em class="utp-ptag soon">[^<]*</em>\s*</li>', lambda _: '<li>%s%s</li>' % (tb, tag), ur)
        assert k1 == k2 == 1, (n, a, k1, k2)
        did.append(a)
    # Urdu staff commission tag
    ur, k = re.subn(r'(<li>[^<]*کمیشن[^<]*?)\s*' + re.escape(PRO) + r'\s*</li>', r'\1</li>', ur)
    if k:
        did.append('UR commission x%d' % k)
    if re.search(r'commission[^<]*<em class="utp-ptag">Pro', en):
        print('!! EN commission tag', n)
    # clothing FAQ
    if n == 'clothing-store-pos-software.html':
        x = 'Season sale offers, such as a percent off or buy 2 get 1 on chosen dates, are coming soon.'
        y = 'سیزن سیل آفرز، جیسے چنی ہوئی تاریخوں پر فیصد رعایت یا <bdi>2</bdi> خریدیں <bdi>1</bdi> مفت، جلد آ رہی ہیں۔'
        assert en.count(x) == 1 and ur.count(y) == 1, (en.count(x), ur.count(y), re.findall(r'سیزن سیل آفرز، جیسے[^۔]*۔', ur))
        en = en.replace(x, 'Season sale offers, such as a percent off between two dates, are part of the Enterprise plan, and the bill shows what the customer saved.')
        ur = ur.replace(y, 'سیزن سیل آفرز، جیسے چنی ہوئی تاریخوں میں فیصد رعایت، Enterprise پلان میں ہیں، اور بل پر گاہک کی بچت نظر آتی ہے۔')
    # legend
    if did:
        if ent and ENT + ' means' not in en:
            a = PRO + ' means Pro and Enterprise plans. '
            assert en.count(a) == 1, n
            en = en.replace(a, a + ENT + ' means the Enterprise plan. ')
            m = re.search(re.escape(PRO) + r'[^<]*Enterprise[^<]*۔ ', ur)
            assert m, n
            ur = ur[:m.end()] + ENT_LEG_UR + ur[m.end():]
        if not item.findall(en) and LEG_EN in en:
            en = en.replace(LEG_EN, '')
            ur, k = re.subn(re.escape(SOON_UR) + r' والے فیچرز ابھی لائیو نہیں ہیں۔ |' + re.escape(SOON_UR) + r'[^<]{0,60}۔ ', '', ur, count=1)
            assert k == 1, ('legend', n, re.findall(r'.{0,10}utp-ptag soon.{0,90}', ur))
            did.append('legend')
    if en == e0 and ur == u0 and not json.load(open('/tmp/live/en_stale.json')).count(n[:-5]):
        continue
    en, k1 = re.subn(r'<time datetime="[\d-]+">[^<]*</time>(\. Something not clear)', r'<time datetime="2026-12-25">25 December 2026</time>\1', en)
    ur, k2 = re.subn(r'<time datetime="[\d-]+">.*?</time>', '<time datetime="2026-12-25"><bdi>25</bdi> دسمبر <bdi>2026</bdi></time>', ur, count=1)
    if (k1, k2) != (1, 1):
        print('date', n, k1, k2)
    open(p, 'w', encoding='utf-8').write(en); open(A + 'pages/ur/' + n, 'w', encoding='utf-8').write(ur)
    report[n[:-5]] = did
for k, v in report.items():
    print(k, v)
print(len(report), 'pages')
json.dump(list(report), open('/tmp/live/sweep_slugs.json', 'w'))
