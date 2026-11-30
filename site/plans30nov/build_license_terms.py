# Builds the page code of /one-time-license-terms/ (UpTrendPos one-time license terms), same legal template as Privacy Policy.
# Abdul, 30 Nov 2026: one-time license rules from the final terms banner + clear data-loss / no-guarantee terms.
# No amounts on the site: license price, yearly support charge, setup fee and visit charges are shared on WhatsApp or a call.
import html as H

E = H.escape
SECS = [
 ('lt-what', 'What the one-time license is', [
  ('p', 'The one-time license lets your business use UpTrendPos by paying once for the license, instead of paying every month. It is sold for the same three plans as our monthly plans, with the same limits:'),
  ('table', [('Plan', 'Branches and users'), ('Basic', '1 branch, 3 users'), ('Pro', '1 branch, 6 users'), ('Enterprise', '2 branches, 9 users')]),
  ('p', 'The license price is shared on WhatsApp or a call. These terms are for the one-time license. Our <a href="https://uptrendpos.com/terms-and-conditions/" data-page="terms-and-conditions">Terms and Conditions</a> and <a href="https://uptrendpos.com/privacy-policy/" data-page="privacy-policy">Privacy Policy</a> also apply. If they say something different, these terms win for the one-time license.'),
 ]),
 ('lt-incl', 'What the one-time installation includes', [
  ('ul', ['A permanent license for the branches and users of your plan',
          'Setup with your products, your logo and your bill design',
          'Basic training for you and your staff',
          'The first year of cloud backup, updates and support']),
 ]),
 ('lt-pay', 'Payment', [
  ('ul', ['The full license amount is paid before the license is turned on.',
          'Advance or installments are possible only with a written agreement.',
          'The license is issued in the name of your business.',
          'Computers, printers, scanners and other hardware are not included.']),
 ]),
 ('lt-support', 'Yearly support and backup (from the second year)', [
  ('p', 'From the second year, a yearly support charge keeps these services running:'),
  ('ul', ['Daily cloud backup of your data, and restore when you need it',
          'Updates, bug fixes and new FBR rules',
          'Online sync between your phone, computer and the web app',
          'Support on WhatsApp, phone and remote screen sharing (AnyDesk)']),
  ('p', 'We remind you 15 days before the due date, and you have 30 days to pay. The yearly charge for your plan is shared on WhatsApp or a call.'),
 ]),
 ('lt-lapse', 'If you do not renew yearly support', [
  ('p', '<strong>Your software is never locked.</strong> It keeps working on your device. These keep working:'),
  ('ul', ['Billing, returns and udhaar', 'Stock, purchases and reports', 'The data saved on your device', 'Export of your data to Excel']),
  ('p', 'These stop until you renew:'),
  ('ulx', ['Cloud backup', 'Updates and new FBR rules', 'Online sync and the web app', 'Free support']),
  ('p', 'You can restart support at any time by paying the charge for the current year. While support is stopped, keeping a copy of your data is your own responsibility.'),
 ]),
 ('lt-data', 'Your data', [
  ('ul', ['Your data belongs to you. Export it to Excel at any time.',
          'We never sell or share your business data.',
          'If you stop using UpTrendPos, you get a full export of your data.',
          'Keep your devices, passwords and admin PIN safe. Do not share them.']),
 ]),
 ('lt-safe', 'Data safety and what we cannot guarantee', [
  ('p', 'After installation, UpTrendPos runs on your own computers and phones. The safety of those devices and of the data saved on them is your responsibility.'),
  ('p', '<strong>We do not guarantee against loss or damage of data</strong> caused by any of these:'),
  ('ulx', ['A broken computer, phone or hard disk, or a device that is stolen, burnt or wet',
          'Viruses or other harmful software on your device',
          'Formatting the device, or reinstalling Windows or Android',
          'Deleting or uninstalling the app before your data has synced',
          'Power failure or a sudden shutdown while the app is saving',
          'Wrong entries or deletes made by you or your staff',
          'Changes made to your device by other people or other software']),
  ('p', 'Cloud backup only protects data that has synced to your account while yearly support is active. Open the app online every day so it syncs, and export your data to Excel regularly as your own copy.'),
  ('p', 'Getting data back from a broken device is not part of the license. If we try to help, it is on a best effort basis, with no promise that the data can be recovered.'),
  ('p', 'UpTrendPos is provided as it is. During active support we fix the problems you report, but we do not promise that the software will be free of every error or will run without any break. New Windows or Android versions and new hardware are supported only while yearly support is active.'),
  ('p', 'We are not responsible for problems caused by hardware, internet, electricity, or by the FBR system and your own FBR registration.'),
  ('p', '<strong>Limit of our responsibility:</strong> in every case, our total responsibility is limited to the license amount you paid. We are not responsible for loss of profit, sales, business or other indirect loss.'),
 ]),
 ('lt-upgrade', 'Branches, users and upgrades', [
  ('ul', ['Extra branches or users are added on a quotation.',
          'Move to a bigger plan by paying the difference of the installation.',
          'The license cannot be sold, given or copied to another business.',
          'While support is active, we move the license to a new device for free.',
          'Custom features or reports are priced separately.']),
 ]),
 ('lt-visits', 'Support and visit charges', [
  ('ul', ['Remote support on WhatsApp or AnyDesk is free while yearly support is active. Without active support, remote help is charged per issue.',
          'Shop visits in the city, and visits outside the city with travel costs, are charged.',
          'All charges are paid before the work starts.',
          'One visit covers up to 2 hours of work. Each extra hour is charged.',
          'Ask us on WhatsApp for the current charges.']),
 ]),
 ('lt-refund', 'Refunds and other terms', [
  ('ul', ['If UpTrendPos does not work as shown in your demo, you can cancel within 30 days of installation. We refund the license amount after keeping 20% for setup and training.',
          'There is no refund after 30 days. The yearly support charge is not refundable.',
          'If the software is copied, cracked or sold again, support ends with no refund.',
          'We tell you about changes to these terms 30 days before. Changes never affect a year you have already paid for.']),
 ]),
 ('lt-law', 'Law and questions', [
  ('p', 'These terms follow the laws of Pakistan. Any dispute goes to the courts of Sahiwal.'),
  ('contact', ''),
 ]),
]


def block(kind, val):
    if kind == 'p':
        return '<p>%s</p>' % val
    if kind == 'ul':
        return '<ul class="utp-checks">%s</ul>' % ''.join('<li>%s</li>' % x for x in val)
    if kind == 'ulx':
        return '<ul class="utp-checks is-x">%s</ul>' % ''.join('<li>%s</li>' % x for x in val)
    if kind == 'table':
        head, rows = val[0], val[1:]
        return ('<div class="utp-doc-table"><table><thead><tr><th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></div>'
                % (head[0], head[1], ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % r for r in rows)))
    if kind == 'contact':
        return ('<div class="utp-doc-contact"><p><strong>UpTrendPos</strong><br>House No 193/A, Umer Block, Shadab Town, Sahiwal 57000, Punjab, Pakistan</p>'
                '<p>Phone and WhatsApp: <a href="tel:+923192223292">0319 2223292</a> or <a href="tel:+923151777384">0315 1777384</a><br>'
                'Email: <a href="mailto:sales@uptrendpos.com">sales@uptrendpos.com</a></p></div>')


toc = ''.join('<li><a href="#%s">%d. %s</a></li>' % (sid, i + 1, E(t)) for i, (sid, t, _) in enumerate(SECS))
body = ''
for i, (sid, t, blocks) in enumerate(SECS):
    body += ('\n        <section class="utp-doc-sec" id="%s" aria-labelledby="%s-h">\n          <h2 id="%s-h"><span class="utp-doc-n">%d</span>%s</h2>\n          %s\n        </section>'
             % (sid, sid, sid, i + 1, E(t), ''.join(block(k, v) for k, v in blocks)))

page = '''<div class="utp utp-legal" id="utp-license-terms" data-seo-title="One-Time License Terms: Buy UpTrendPos Once | UpTrendPos" data-seo-desc="UpTrendPos one-time license terms: what the license includes, yearly support and backup, what keeps working if you stop, data safety, refunds and charges." data-seo-kw="one-time license terms, UpTrendPos one-time license, buy POS software once, lifetime POS license Pakistan" data-seo-robots="index">

  <section class="utp-hero utp-hero-sm" aria-labelledby="utp-h1">
    <div class="utp-wrap">
      <nav class="utp-crumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="https://uptrendpos.com/">Home</a></li>
          <li><a href="https://uptrendpos.com/pos-software-pricing/" data-page="pos-software-pricing">Pricing</a></li>
          <li><span aria-current="page">One-Time License Terms</span></li>
        </ol>
      </nav>
      <p class="utp-kicker">Legal</p>
      <h1 id="utp-h1">UpTrendPos <span class="utp-hl">One-Time License Terms</span></h1>
      <p class="utp-lead">These one-time license terms explain, in simple words, what you get when you buy UpTrendPos once, how yearly support works, what keeps working if you stop it, and what we cannot guarantee.</p>
      <ul class="utp-doc-meta">
        <li>Last updated: <strong>30 November 2026</strong></li>
        <li>Effective from: <strong>27 November 2026</strong></li>
        <li>Applies to: one-time license of the Basic, Pro and Enterprise plans</li>
      </ul>
    </div>
  </section>

  <section class="utp-sec utp-doc-wrap" aria-label="Document">
    <div class="utp-wrap utp-doc">
      <aside class="utp-toc" aria-label="On this page">
        <p class="utp-toc-h">On this page</p>
        <ol>%s</ol>
        <div class="utp-toc-help">
          <p><strong>Questions?</strong> We reply in Urdu or English.</p>
          <a href="https://wa.me/923192223292?text=Hi%%2C%%20I%%20have%%20a%%20question%%20about%%20the%%20one-time%%20license" target="_blank" rel="noopener" data-track="license_toc_whatsapp">WhatsApp 0319 2223292</a>
          <a href="tel:+923151777384">Call 0315 1777384</a>
          <a href="mailto:sales@uptrendpos.com">sales@uptrendpos.com</a>
        </div>
      </aside>
      <div class="utp-doc-body">
        <div class="utp-short">
          <p class="utp-short-h">The short version</p>
          <ul class="utp-checks"><li>Pay once for the license. Your software is never locked.</li><li>The first year of cloud backup, updates and support is included.</li><li>From the second year, a yearly support charge keeps backup, updates, FBR changes, sync and support running.</li><li>Your data is yours. Export it to Excel any time.</li><li>Your devices and the data on them are your responsibility. Keep them synced and keep your own copy.</li></ul>
        </div>%s
        <div class="utp-doc-end">
          <p>Last updated: <strong>30 November 2026</strong>. Read also:</p>
          <div class="utp-chips"><a href="https://uptrendpos.com/pos-software-pricing/">Pricing</a><a href="https://uptrendpos.com/terms-and-conditions/">Terms and Conditions</a><a href="https://uptrendpos.com/privacy-policy/">Privacy Policy</a><a href="https://uptrendpos.com/contact-us/">Contact us</a></div>
        </div>
      </div>
    </div>
  </section>
  <section class="utp-rv-sec" aria-label="About this page">
    <div class="utp-wrap">
      <div class="utp-reviewed">
        <span class="rv-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7.5 3v5.5c0 4.5-3.2 8.2-7.5 9.5-4.3-1.3-7.5-5-7.5-9.5V6z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/></svg></span>
        <p class="rv-tx">Written in plain words and reviewed by the <strong>UpTrendPos team</strong> in Sahiwal, Pakistan. Last updated <time datetime="2026-11-30">30 November 2026</time>. Something not clear? <a href="https://uptrendpos.com/contact-us/" data-track="reviewed_contact">Ask us</a>.</p>
        <ul><li>Plain words</li><li>Pakistani law</li><li>Questions answered on WhatsApp</li></ul>
      </div>
    </div>
  </section>
</div>
''' % (toc, body)
open('/home/claude/plans/out/one-time-license-terms.html', 'w', encoding='utf-8').write(page)
print(len(page))
