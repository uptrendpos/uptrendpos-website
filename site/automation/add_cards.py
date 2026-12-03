"""Add a business type's cards to Home (/), /industries/, /ur/ and /ur/industries/ (Abdul, 3 Dec 2026).

  python3 automation/add_cards.py <slug>     -> edits the 4 live page files in the asset repo (idempotent), runs ur_tool check

Card text comes from the queue entry (queue.json):
  "card_en": short English line for the hub card (max ~60 chars, from FACTS / specials only)
  "name_ur": Urdu name (GLOSSARY.md "business types" line)
  "card_ur": the same short line in Urdu (Latin terms like GCV or FBR inside <bdi>)
English name and group come from kit/.../data/industries.json. The card goes at the END of its group, and the hub group
count ("7 types" / "<bdi>7</bdi> کاروبار") goes up by one. Exit code 2 = something did not match: publish nothing.
"""
import html, json, pathlib, re, subprocess, sys

SITE = pathlib.Path(__file__).resolve().parents[1]
import os
ASSETS = pathlib.Path(os.environ.get('UTPK_ASSETS') or json.loads((SITE / 'automation/config.json').read_text())['assets_dir'])
REG = json.loads((SITE.parent / 'kit/uptrendpos-site-kit/data/industries.json').read_text())
U = 'https://uptrendpos.com/industries/'
FILES = {'home': 'pages/home.html', 'hub': 'pages/industries.html', 'ur_home': 'pages/ur.html', 'ur_hub': 'pages/ur/industries.html'}


def fail(msg):
    print('ADD_CARDS FAILED:', msg, file=sys.stderr)
    sys.exit(2)


def group_span(s, idx, head_re):
    """Start/end of the <ul> that belongs to group number idx (0-based) on a page whose group headings match head_re."""
    heads = [m for m in re.finditer(head_re, s)]
    if len(heads) < 7:
        fail(f'expected 7 group headings, found {len(heads)}')
    h = heads[idx]
    a = s.find('<ul', h.end())
    b = s.find('</ul>', a)
    return h, a, b


def main(slug):
    q = {x['slug']: x for x in json.loads((SITE / 'automation/queue.json').read_text())}
    t = next((x for x in REG['types'] if x['slug'] == slug), None)
    e = q.get(slug)
    if not t or not e:
        fail('slug missing in industries.json or queue.json')
    for k in ('card_en', 'name_ur', 'card_ur'):
        if not e.get(k):
            fail(f'queue entry has no "{k}"')
    gid = [g['id'] for g in REG['groups']].index(t['group'])
    name_en = html.escape(t['name'], quote=False)
    href = f'{U}{slug}/'
    rows = {
        'home': f'\n            <li><a href="{href}" data-page="{slug}">{name_en}</a></li>',
        'ur_home': f'\n            <li><a href="{href}" data-page="{slug}">{e["name_ur"]}</a></li>',
        'hub': f'\n          <li><a class="utp-tcard" href="{href}" data-page="{slug}"><strong>{name_en}</strong><span>{html.escape(e["card_en"], quote=False)}</span></a></li>',
        'ur_hub': f'\n<li><a class="utp-tcard" data-page="{slug}" href="{href}"><strong>{e["name_ur"]}</strong><span>{e["card_ur"]}</span></a></li>',
    }
    head_re = {'home': r'<div class="utp-ind-head">.*?<h3>[^<]+</h3>', 'ur_home': r'<div class="utp-ind-head">.*?<h3>[^<]+</h3>',
               'hub': r'<div class="utp-tgroup-head">.*?<h3>[^<]+</h3><span class="utp-count">[^<]*(?:<bdi>\d+</bdi>[^<]*)?</span>',
               'ur_hub': r'<div class="utp-tgroup-head">.*?<h3>[^<]+</h3><span class="utp-count">[^<]*(?:<bdi>\d+</bdi>[^<]*)?</span>'}
    changed = []
    for key, rel in FILES.items():
        f = ASSETS / rel
        s = f.read_text()
        if f'data-page="{slug}"' in s:
            print(f'{rel}: already has {slug}, skipped')
            continue
        h, a, b = group_span(s, gid, re.compile(head_re[key], re.S))
        li_end = s.rfind('</li>', a, b)
        if li_end < 0:
            fail(f'{rel}: group {gid} has no items')
        li_end += len('</li>')
        s = s[:li_end] + rows[key] + s[li_end:]
        if key in ('hub', 'ur_hub'):
            seg = h.group(0)
            m = re.search(r'(<bdi>)?(\d+)(</bdi>)?( types| کاروبار)</span>$', seg)
            if not m:
                fail(f'{rel}: group count not found')
            new_seg = seg[:m.start(2)] + str(int(m.group(2)) + 1) + seg[m.end(2):]
            s = s[:h.start()] + new_seg + s[h.end():]
        f.write_text(s)
        changed.append(rel)
        print(f'{rel}: added {slug} to group {REG["groups"][gid]["name"]}')
    tool = SITE / 'urdu-pages/ur_tool.py'
    for en, ur in (('pages/home.html', 'pages/ur.html'), ('pages/industries.html', 'pages/ur/industries.html')):
        r = subprocess.run([sys.executable, str(tool), 'check', str(ASSETS / en), str(ASSETS / ur)], capture_output=True, text=True)
        try:
            ok = json.loads(r.stdout).get('ok')
        except ValueError:
            ok = False
        if not ok:
            fail(f'ur_tool check failed for {ur}: {r.stdout[-600:]} {r.stderr[-300:]}')
    print(json.dumps({'changed': changed, 'check': 'ok'}))


if __name__ == '__main__':
    main(sys.argv[1])
