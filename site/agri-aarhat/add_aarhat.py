"""Add the Crop Buying (Aarhat khata) feature to the website (12 Dec 2026, Abdul):
- fertilizer-shop-pos-software (EN): new section #utp-aarhat after #utp-grain, one FAQ, SEO description + keywords
- pos-software-features (EN + UR): new card after "Daily Weight Book" in #fx-weight
Facts only from Abdul's message and his 12 Dec app screenshots (crop register -> crop order -> receive, khata number,
marka, moisture, kanda slip photos before/after, tora katt + chungi/mazdur cut in kg, net kg = maund + bags, rate per
maund, commission percent or fixed -> Commission Book (shop income), rest -> farmer's khata, Adjust udhaar, Pay out,
account like a khata copy with paid/cut, credit, balance, weight and amount locked, crop into stock with sale price,
all crops of this farmer, share). Idempotent.
python3 add_aarhat.py <assets pages dir>"""
import re, sys

D = sys.argv[1].rstrip('/') + '/'

ICO_BOOK = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><path d="M4 4h11a3 3 0 0 1 3 3v13H7a3 3 0 0 1-3-3z"/><path d="M8 8h6M8 12h6M8 16h3"/></svg>')
ICO_SCALE = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
             'stroke-linejoin="round" aria-hidden="true"><path d="M12 3v17M7.5 20h9M5 7h14"/><path d="M5 7l-3 6.5a3.2 3.2 0 0 0 6 0zM19 7l-3 6.5a3.2 3.2 0 0 0 6 0z"/></svg>')
ICO_COIN = ('<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15 9.5c-.6-1-1.7-1.5-3-1.5-1.7 0-3 .9-3 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.2-3 2.2-1.4 0-2.6-.6-3.2-1.6M12 6.5v11"/></svg>')

SECTION = f'''
  <section class="utp-sec" id="utp-aarhat" aria-labelledby="utp-aarhat-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">New: crop buying with aarhat khata</span>
        <h2 id="utp-aarhat-title">Crop buying with an aarhat khata: every farmer's account in one book</h2>
        <p>Do you buy wheat, rice or corn from the farmers you give udhaar to? Now you can do it inside UpTrendPos. Each farmer gets a khata number. The crop is weighed, the cuts and your commission come off, the rest goes into his khata, his old udhaar is cleared from it, and his full account reads like your paper khata copy.</p>
      </div>
      <div class="utp-step-grid utp-step-3">
        <div class="utp-step"><h3>Give the farmer a khata number</h3><p>Add the farmer as a customer once and give him a khata number. Find his account later by khata number or by name.</p></div>
        <div class="utp-step"><h3>Register the crop</h3><p>Open Crop Buying, pick the crop, the farmer's khata number and his marka, and note the moisture of the crop.</p></div>
        <div class="utp-step"><h3>Weigh it with the kanda slip</h3><p>Enter the kanda weight and add photos of the kanda slip before and after. Tora katt and chungi or mazdoori come off, and the net weight shows in kg, maund and bags.</p></div>
        <div class="utp-step"><h3>Rate and commission</h3><p>Set the rate per maund. Your commission is worked out as a percentage or a fixed amount, and it goes into the shop's income in the Commission Book.</p></div>
        <div class="utp-step"><h3>The rest goes into his khata</h3><p>The crop value after commission is credited to the farmer's khata. One tap on Adjust udhaar clears his old udhaar from this crop money.</p></div>
        <div class="utp-step"><h3>Pay him and keep the khata running</h3><p>Pay the farmer in parts or all at once with Pay out. Every payment shows in his khata until the balance reads zero.</p></div>
      </div>
    </div>
  </section>

  <section class="utp-sec utp-alt" id="utp-aarhat-khata" aria-labelledby="utp-aarhat-khata-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Aarhat khata</span>
        <h2 id="utp-aarhat-khata-title">The aarhat khata (ledger book) of a farmer, with an example</h2>
        <p>Open a crop and you see the farmer's account like a khata copy: what the crop was worth, what was cut or paid, and what is still due to him. Read it from top to bottom. The balance column shows what you still owe the farmer after each line.</p>
      </div>
      <div class="utp-doc-table">
        <table>
          <thead><tr><th>Detail</th><th>Paid / cut (Rs)</th><th>Credit (Rs)</th><th>Balance (Rs)</th></tr></thead>
          <tbody>
            <tr><th>Wheat, 49 maund at Rs 3,500 per maund</th><td></td><td>171,500</td><td>171,500</td></tr>
            <tr><th>Commission 2% (kept by the shop)</th><td>3,430</td><td></td><td>168,070</td></tr>
            <tr><th>Old udhaar adjusted</th><td>9,100</td><td></td><td>158,970</td></tr>
            <tr><th>Paid in cash</th><td>15,000</td><td></td><td>143,970</td></tr>
            <tr><th>Paid in cash</th><td>120,000</td><td></td><td>23,970</td></tr>
            <tr><th>Paid in cash, crop fully paid</th><td>23,970</td><td></td><td>0</td></tr>
          </tbody>
        </table>
      </div>
      <div class="utp-fgroups">
        <article class="utp-fgroup">
          <div class="utp-fgroup-head"><div class="utp-ico sm b">{ICO_SCALE}</div><h3>Weight from the kanda slip</h3></div>
          <ul class="utp-checks"><li>Kanda weight: 2,000 kg</li><li>Tora katt: 25 kg off</li><li>Chungi and mazdoori: 15 kg off</li><li>Net weight: 1,960 kg = 49 maund (19 bags + 60 kg)</li></ul>
        </article>
        <article class="utp-fgroup">
          <div class="utp-fgroup-head"><div class="utp-ico sm g">{ICO_COIN}</div><h3>Rate and commission</h3></div>
          <ul class="utp-checks"><li>Rate: Rs 3,500 per maund</li><li>Crop value: Rs 171,500</li><li>Commission 2%: Rs 3,430 to shop income</li><li>Goes to his khata: Rs 168,070</li></ul>
        </article>
        <article class="utp-fgroup">
          <div class="utp-fgroup-head"><div class="utp-ico sm y">{ICO_BOOK}</div><h3>Udhaar and payments</h3></div>
          <ul class="utp-checks"><li>Old udhaar adjusted: Rs 9,100</li><li>Paid in three parts: Rs 158,970</li><li>Balance: 0, crop fully paid</li></ul>
        </article>
      </div>
      <p class="utp-note">The numbers above are an example. Your rate, cuts and commission are your own.</p>
    </div>
  </section>

  <section class="utp-sec" id="utp-aarhat-tools" aria-labelledby="utp-aarhat-tools-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Commission and settings</span>
        <h2 id="utp-aarhat-tools-title">Commission Book and one-time settings for crop buying</h2>
        <p>All your commission adds up in one place, and the crop settings are set once, so every new crop entry is quick.</p>
      </div>
      <div class="utp-fgroups">
        <article class="utp-fgroup">
          <div class="utp-fgroup-head"><div class="utp-ico sm y">{ICO_BOOK}</div><h3>Commission Book</h3></div>
          <ul class="utp-checks"><li>Net commission as shop income</li><li>Earned and given commission</li><li>Today, this month or all time</li><li>Crop, customer and vendor commission</li></ul>
        </article>
        <article class="utp-fgroup">
          <div class="utp-fgroup-head"><div class="utp-ico sm t">{ICO_BOOK}</div><h3>Safe and clear for the farmer</h3></div>
          <ul class="utp-checks"><li>Weight and amount lock once the crop is received</li><li>Kanda slip photos stay with the crop</li><li>The received crop goes into your stock in kg, with your sale price</li><li>All crops of a farmer on one screen, and share his account</li></ul>
        </article>
        <article class="utp-fgroup">
          <div class="utp-fgroup-head"><div class="utp-ico sm g">{ICO_SCALE}</div><h3>Set once in Product Settings</h3></div>
          <ul class="utp-checks"><li>Maund size: 40 kg is already set, change it once if you use another</li><li>Bag (tora) weight: 100 kg is already set and filled on every crop entry; change it on an entry when needed</li><li>Commission in Rs or % for customers and for vendors</li><li>Customer commission and vendor commission can be turned on or off</li></ul>
        </article>
      </div>
      <p class="utp-note">Crop Buying (aarhat khata) is part of the Agri Inputs business type in our fertilizer shop POS software.</p>
    </div>
  </section>
'''
FAQ = '''
        <details>
          <summary>Can I buy crops from farmers on an aarhat khata?</summary>
          <p>Yes. Give each farmer a khata number, register his crop with the kanda weight and slip photos, and set the rate per maund. Tora katt and chungi come off the weight, your commission (a percentage or a fixed amount) goes to shop income, and the rest is credited to his khata. Clear his old udhaar from it with one tap and pay him in parts until the khata reads zero.</p>
        </details>'''

# ---- agri page (EN)
p = D + 'fertilizer-shop-pos-software.html'
h = open(p, encoding='utf-8').read()
h = re.sub(r'\n  <section class="utp-sec[^"]*" id="utp-aarhat[^"]*".*?</section>\n', '\n', h, flags=re.S)
h = re.sub(r'\n        <details>\n          <summary>Can I buy crops from farmers on an aarhat khata\?</summary>.*?</details>', '', h, flags=re.S)
i = h.index('id="utp-grain"'); j = h.index('</section>', i) + len('</section>')
h = h[:j] + '\n' + SECTION.rstrip('\n') + h[j:]
i = h.index('id="utp-faq"'); k = h.index('</details>', h.index('<details open>', i)) + len('</details>')
h = h[:k] + FAQ + h[k:]
old_desc = re.search(r'data-seo-desc="([^"]*)"', h).group(1)
new_desc = 'Fertilizer shop POS software for Pakistani agri dealers: bag and kg units, expiry alerts, farmer udhaar, and crop buying with an aarhat khata.'
assert 100 <= len(new_desc) <= 160, len(new_desc)
h = h.replace(f'data-seo-desc="{old_desc}"', f'data-seo-desc="{new_desc}"')
h = re.sub(r'data-seo-kw="([^"]*)"', lambda m: 'data-seo-kw="' + (m.group(1) if 'aarhat' in m.group(1) else m.group(1) + ', aarhat khata software, crop buying software') + '"', h)
assert len(re.findall(r'<section[^>]*id="utp-aarhat', h)) == 3 and h.count('on an aarhat khata?') == 1
open(p, 'w', encoding='utf-8').write(h)
print('ok agri EN', len(new_desc))

# ---- features page cards (EN + UR)
EN_CARD = ('<article class="utp-fcard utp-fx-card" data-biz="agri"><div class="utp-ico sm g">' + ICO_BOOK + '</div>'
           '<h3>Crop buying with aarhat khata</h3><p>Buy wheat, rice or corn from your farmers, with a khata number for each farmer. '
           'Enter the kanda weight with slip photos; tora katt and chungi come off, your commission (a percentage or a fixed amount) goes to '
           'shop income, and the rest goes into the farmer\'s khata. Clear his old udhaar from it and pay him out, with his full account like a khata copy. Maund size and bag weight are set once, and commission can be in Rs or % for customers and vendors.</p>'
           '<p class="utp-fx-used"><span>Used most by:</span> <a href="https://uptrendpos.com/industries/fertilizer-shop-pos-software/" '
           'data-page="fertilizer-shop-pos-software">Agri and grain</a></p></article>')
UR_CARD_TXT = ('<h3>آڑھت کھاتے کے ساتھ فصل کی خریداری</h3><p>اپنے کسانوں سے گندم، چاول یا مکئی خریدیں، اور ہر کسان کو ایک کھاتہ نمبر دیں۔ '
               'کنڈے کا وزن پرچی کی تصویروں کے ساتھ درج کریں۔ توڑا کاٹ اور چونگی کٹ جاتی ہے، آپ کا کمیشن (فیصد یا مقررہ رقم) دکان کی آمدنی میں جاتا ہے، '
               'اور باقی رقم کسان کے کھاتے میں جمع ہو جاتی ہے۔ اسی رقم سے اس کا پرانا ادھار کاٹیں اور اسے ادائیگی کریں، اور اس کا پورا حساب کھاتے کی نقل کی طرح دیکھیں۔ من اور بوری کا وزن ایک بار سیٹ ہوتا ہے، اور گاہکوں اور سپلائرز کا کمیشن روپے یا فیصد میں رکھا جا سکتا ہے۔</p>')
for lang, path, after in (('en', 'pos-software-features.html', '<h3>Daily Weight Book</h3>'),
                          ('ur', 'ur/pos-software-features.html', None)):
    p = D + path
    h = open(p, encoding='utf-8').read()
    h = re.sub(r'<article class="utp-fcard utp-fx-card" data-biz="agri"><div class="utp-ico sm g">.*?</article>', '', h, flags=re.S)
    sec_i = h.index('id="fx-weight"')
    first = h.index('<article class="utp-fcard utp-fx-card"', sec_i)
    end = h.index('</article>', first) + len('</article>')
    if lang == 'en':
        assert after in h[first:end]
        card = EN_CARD
    else:
        old = h[first:end]
        used = re.search(r'<p class="utp-fx-used">.*?</p>', old, re.S).group(0)
        label = re.search(r'<span>[^<]*</span>', used).group(0)
        link = re.search(r'<a [^>]*data-page="fertilizer-shop-pos-software"[^>]*>[^<]*</a>', used).group(0)
        card = ('<article class="utp-fcard utp-fx-card" data-biz="agri"><div class="utp-ico sm g">' + ICO_BOOK + '</div>' + UR_CARD_TXT
                + f'<p class="utp-fx-used">{label} {link}</p></article>')
    h = h[:end] + card + h[end:]
    open(p, 'w', encoding='utf-8').write(h)
    print('ok features', lang)
