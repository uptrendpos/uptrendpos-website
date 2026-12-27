"""A3-help (SEO catch-up 27 Dec 2026): add the 'Used by' industry links to Help Center topic pages, EN + UR.
Same markup as build_help.py (site/guide/used_by.py). Inserted right after the 'What else you can do' section.
Idempotent: a page that already has class "ga-used" is skipped.
Usage: python3 add_used_by.py <assets_pages_dir> slug [slug ...]"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'guide'))
from used_by import used_by  # noqa: E402


def insert(path, slug, lang):
    s = open(path, encoding='utf-8').read()
    if 'ga-used' in s:
        return 'skip'
    i = s.find('<section class="ga-can">')
    j = s.find('</section>', i)
    if i < 0 or j < 0:
        raise SystemExit('no ga-can section in ' + path)
    j += len('</section>')
    b = used_by(slug, lang)
    if not b:
        raise SystemExit('no USED_BY entry for ' + slug)
    open(path, 'w', encoding='utf-8').write(s[:j] + b + s[j:])
    return 'ok'


if __name__ == '__main__':
    pages = sys.argv[1]
    for slug in sys.argv[2:]:
        print(slug, 'en', insert(os.path.join(pages, 'guide', slug + '.html'), slug, 'en'))
        print(slug, 'ur', insert(os.path.join(pages, 'ur', 'guide', slug + '.html'), slug, 'ur'))
