# -*- coding: utf-8 -*-
"""'Used by' block for Help Center topics (A3-help, 27 Dec 2026). Data: help_content.USED_BY + IND_NAMES.
Placed right after <section class="ga-can">...</section>. Urdu links go straight to the /ur/ twins."""
import html as H
import re
from help_content import USED_BY, IND_NAMES

U = 'https://uptrendpos.com'
TXT = {'en': 'Used by these businesses', 'ur': 'یہ کاروبار اسے استعمال کرتے ہیں'}


def used_by(slug, lang):
    inds = USED_BY.get(slug)
    if not inds:
        return ''
    pre = U + ('/industries/' if lang == 'en' else '/ur/industries/')
    nm = lambda s: H.escape(IND_NAMES[s][0]) if lang == 'en' else re.sub(r'([A-Za-z0-9]+)', r'<bdi>\1</bdi>', H.escape(IND_NAMES[s][1]))  # noqa: E731
    li = ''.join('<li><a href="%s%s/" data-track="help_used_by">%s</a></li>' % (pre, s, nm(s)) for s in inds)
    return '<section class="ga-can ga-used"><h2>%s</h2><ul class="ga-ticks">%s</ul></section>' % (TXT[lang], li)
