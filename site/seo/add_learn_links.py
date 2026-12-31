"""A3-ind (SEO catch-up 27 Dec 2026): add a short 'Learn how' link list to industry pages, EN + UR.

Inserts one section (id utp-learn) right after the 'Related' chips section, before the reviewed box.
Links: 4 matching Help Center guides + Features + Pricing. Urdu twins keep English hrefs (the plugin rewrites them).
Idempotent: a page that already has id="utp-learn" is skipped.

Usage: python3 add_learn_links.py <assets_pages_dir> slug [slug ...]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'guide'))
import help_content as h  # noqa: E402

TITLES = {row[0]: (row[3], row[4], row[2]) for row in h.INDEX}

# page slug -> (EN trade words, UR trade words, 4 guide slugs)
MAP = {
    'pharmacy-pos-software': ('medical store', 'میڈیکل اسٹور', ['how-to-check-stock', 'how-to-buy-stock-from-suppliers', 'how-to-manage-customer-udhaar', 'how-to-send-fbr-invoices']),
    'battery-shop-pos-software': ('battery shop', 'بیٹری شاپ', ['how-to-sell-on-installments', 'how-to-manage-customer-udhaar', 'how-to-return-or-exchange-a-sale', 'how-to-check-stock']),
    'auto-parts-pos-software': ('auto parts shop', 'آٹو پارٹس شاپ', ['how-to-add-products', 'how-to-check-stock', 'how-to-print-barcode-labels', 'how-to-manage-customer-udhaar']),
    'grocery-store-pos-software': ('kiryana store', 'کریانہ اسٹور', ['how-to-make-a-sale', 'how-to-print-barcode-labels', 'how-to-manage-customer-udhaar', 'how-to-buy-stock-from-suppliers']),
    'mobile-shop-pos-software': ('mobile shop', 'موبائل شاپ', ['how-to-sell-on-installments', 'how-to-add-products', 'how-to-return-or-exchange-a-sale', 'how-to-manage-customer-udhaar']),
    'jewellery-shop-pos-software': ('jewellery shop', 'جیولری شاپ', ['how-to-sell-on-installments', 'how-to-set-up-printers-and-letterhead', 'how-to-make-sales-orders-and-quotations', 'how-to-manage-customer-udhaar']),
    'solar-shop-pos-software': ('solar shop', 'سولر شاپ', ['how-to-make-sales-orders-and-quotations', 'how-to-sell-on-installments', 'how-to-buy-stock-from-suppliers', 'how-to-check-stock']),
    'paint-store-pos-software': ('paint store', 'پینٹ اسٹور', ['how-to-set-up-categories-and-units', 'how-to-make-sales-orders-and-quotations', 'how-to-manage-customer-udhaar', 'how-to-check-stock']),
    'baby-store-pos-software': ('baby store', 'بے بی اسٹور', ['how-to-add-products', 'how-to-print-barcode-labels', 'how-to-set-prices-offers-and-discounts', 'how-to-check-stock']),
    'lace-shop-pos-software': ('lace shop', 'لیس شاپ', ['how-to-set-up-categories-and-units', 'how-to-add-products', 'how-to-make-a-sale', 'how-to-manage-customer-udhaar']),
    'clothing-store-pos-software': ('clothing store', 'کپڑوں کی دکان', ['how-to-add-products', 'how-to-print-barcode-labels', 'how-to-return-or-exchange-a-sale', 'how-to-set-prices-offers-and-discounts']),
}

BASE = 'https://uptrendpos.com'


def chip(href, label, plan, page):
    tag = f' <em class="utp-ptag">{plan}</em>' if plan else ''
    return f'<a href="{href}" data-track="learn_{page}">{label}{tag}</a>'


def block(slug, ur):
    en_trade, ur_trade, guides = MAP[slug]
    chips = []
    for g in guides:
        t_en, t_ur, plan = TITLES[g]
        chips.append(chip(f'{BASE}/pos-software-guide/{g}/', t_ur if ur else t_en, plan, g))
    if ur:
        chips.append(chip(f'{BASE}/pos-software-features/', 'تمام فیچرز', '', 'pos-software-features'))
        chips.append(chip(f'{BASE}/pos-software-pricing/', 'قیمتیں اور پلان', '', 'pos-software-pricing'))
        eyebrow, h2 = 'سیکھیں', f'اپنی {ur_trade} UpTrendPos میں کیسے چلائیں'
        p = 'ہیلپ سینٹر میں ہر کام قدم بہ قدم تصویروں کے ساتھ سمجھایا گیا ہے۔'
    else:
        chips.append(chip(f'{BASE}/pos-software-features/', 'All features', '', 'pos-software-features'))
        chips.append(chip(f'{BASE}/pos-software-pricing/', 'Plans and prices', '', 'pos-software-pricing'))
        eyebrow, h2 = 'Learn how', f'Learn how to run your {en_trade} in UpTrendPos'
        p = 'Step-by-step Help Center guides with pictures of each screen.'
    return ('\n  <section class="utp-sec" id="utp-learn" aria-labelledby="utp-learn-title">\n'
            '    <div class="utp-wrap">\n      <div class="utp-head">\n'
            f'        <span class="utp-eyebrow">{eyebrow}</span>\n'
            f'        <h2 id="utp-learn-title">{h2}</h2>\n'
            f'        <p>{p}</p>\n      </div>\n'
            '      <div class="utp-chips">\n        ' + '\n        '.join(chips) + '\n      </div>\n'
            '    </div>\n  </section>\n')


def insert(path, slug, ur):
    s = open(path, encoding='utf-8').read()
    if 'id="utp-learn"' in s:
        return 'skip'
    i = s.find('utp-rel-title')
    j = s.find('</section>', i)
    if i < 0 or j < 0:
        raise SystemExit(f'no related section in {path}')
    j += len('</section>')
    s = s[:j] + block(slug, ur) + s[j:]
    open(path, 'w', encoding='utf-8').write(s)
    return 'ok'


if __name__ == '__main__':
    pages = sys.argv[1]
    for slug in sys.argv[2:]:
        print(slug, 'en', insert(os.path.join(pages, slug + '.html'), slug, False))
        print(slug, 'ur', insert(os.path.join(pages, 'ur', slug + '.html'), slug, True))
