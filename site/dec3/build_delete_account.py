# Builds /delete-account/ (UpTrendPos account deletion page for users and for the Google Play data-deletion URL).
# Abdul, 3 Dec 2026: the app already has Delete account (menu > Delete account > password > Delete my account).
# Facts only from the app screen: shop + all logins deactivated, FBR sales/tax invoices kept for the legally required period then removed.
import html as H

E = H.escape
WA = 'https://wa.me/923192223292?text=' + 'Hi%2C%20I%20want%20to%20delete%20my%20UpTrendPos%20account.%20Shop%20name%3A%20%20Registered%20email%20or%20phone%3A%20'
SECS = [
 ('da-app', 'Delete your account in the app', [
  ('p', 'The fastest way is from the UpTrendPos app. Use the shop owner (admin) login.'),
  ('ol', ['Open the UpTrendPos app and sign in with the owner (admin) account.',
          'Open the menu and tap <strong>Delete account</strong> at the bottom.',
          'Read the notice, then enter your password to confirm it is you.',
          'Tap <strong>Delete my account</strong>. Your shop is deactivated and every login is signed out at once.']),
 ]),
 ('da-web', 'Ask us to delete it (without the app)', [
  ('p', 'If you cannot open the app, send us a deletion request from the phone number or email address registered with your shop. Write your shop name and your registered email or phone number.'),
  ('ul', ['WhatsApp: <a href="%s" target="_blank" rel="noopener" data-track="delete_whatsapp">0319 2223292</a>' % WA,
          'Email: <a href="mailto:sales@uptrendpos.com?subject=Delete%%20my%%20UpTrendPos%%20account">sales@uptrendpos.com</a> with the subject "Delete my UpTrendPos account"',
          'Call: <a href="tel:+923192223292">0319 2223292</a> or <a href="tel:+923151777384">0315 1777384</a>']),
  ('p', 'We first check that the request comes from the shop owner, so nobody else can delete your shop. Then we delete the account and confirm it to you on WhatsApp or email.'),
 ]),
 ('da-deleted', 'What is deleted', [
  ('ul', ['Your shop account and all its logins: owner, staff and branch logins',
          'Your products, stock, customers, vendors, ledgers and udhaar records',
          'Your shop settings, bill design, logo and notes',
          'Your sign-in details (email, phone number and password)']),
  ('p', 'After deletion you cannot open this shop or its data again. This cannot be undone.'),
 ]),
 ('da-kept', 'What we keep, and for how long', [
  ('p', 'Sales and tax invoices that Pakistani tax law (FBR) requires a business to keep are retained only for the period the law requires. They are not used for anything else and are permanently removed when that period ends.'),
  ('p', 'Data saved on your own phone or computer stays there until you uninstall the app or clear its data.'),
 ]),
 ('da-before', 'Before you delete', [
  ('ul', ['Export your sales, stock and ledgers to Excel if you want your own copy. After deletion we cannot give your data back.',
          'If you only want to stop for a while, you do not need to delete. Talk to us and we will tell you your options.',
          'Deleting the account does not delete the app from your phone. Uninstall it as well if you no longer need it.']),
 ]),
 ('da-help', 'Questions', [
  ('p', 'This page is part of our <a href="https://uptrendpos.com/privacy-policy/" data-page="privacy-policy">Privacy Policy</a>. For any question about your data, contact us:'),
  ('contact', ''),
 ]),
]


def block(kind, val):
    if kind == 'p':
        return '<p>%s</p>' % val
    if kind == 'ul':
        return '<ul class="utp-checks">%s</ul>' % ''.join('<li>%s</li>' % x for x in val)
    if kind == 'ol':
        return '<ol class="utp-doc-steps">%s</ol>' % ''.join('<li>%s</li>' % x for x in val)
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

page = '''<div class="utp utp-legal" id="utp-delete-account" data-seo-title="Delete Your UpTrendPos Account and Data | UpTrendPos" data-seo-desc="How to delete your UpTrendPos account: in the app or by WhatsApp or email. What is deleted, what tax law makes us keep and for how long." data-seo-kw="delete UpTrendPos account, UpTrendPos data deletion, delete POS account" data-seo-robots="index">

  <section class="utp-hero utp-hero-sm" aria-labelledby="utp-h1">
    <div class="utp-wrap">
      <nav class="utp-crumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="https://uptrendpos.com/">Home</a></li>
          <li><a href="https://uptrendpos.com/privacy-policy/" data-page="privacy-policy">Privacy Policy</a></li>
          <li><span aria-current="page">Delete Account</span></li>
        </ol>
      </nav>
      <p class="utp-kicker">Your data</p>
      <h1 id="utp-h1">Delete Your <span class="utp-hl">UpTrendPos Account</span></h1>
      <p class="utp-lead">You can delete your UpTrendPos account and shop data at any time, from the app or by asking us. This page shows how, what is deleted and what the law makes us keep.</p>
      <ul class="utp-doc-meta">
        <li>Last updated: <strong>3 December 2026</strong></li>
        <li>App: <strong>UpTrendPos</strong> (Android, Windows and web)</li>
        <li>Developer: UpTrendPos, Sahiwal, Pakistan</li>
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
          <a href="https://wa.me/923192223292?text=Hi%%2C%%20I%%20have%%20a%%20question%%20about%%20deleting%%20my%%20account" target="_blank" rel="noopener" data-track="delete_toc_whatsapp">WhatsApp 0319 2223292</a>
          <a href="tel:+923151777384">Call 0315 1777384</a>
          <a href="mailto:sales@uptrendpos.com">sales@uptrendpos.com</a>
        </div>
      </aside>
      <div class="utp-doc-body">
        <div class="utp-short">
          <p class="utp-short-h">The short version</p>
          <ul class="utp-checks"><li>In the app: menu, <strong>Delete account</strong>, enter your password, <strong>Delete my account</strong>.</li><li>No app? Send a request on WhatsApp or email from your registered number or email.</li><li>Your shop, all logins and shop data are deleted. It cannot be undone.</li><li>Only sales and tax invoices that FBR law requires are kept, for the legal period, then removed.</li></ul>
        </div>%s
        <div class="utp-doc-end">
          <p>Last updated: <strong>3 December 2026</strong>. Read also:</p>
          <div class="utp-chips"><a href="https://uptrendpos.com/terms-and-conditions/">Terms and Conditions</a><a href="https://uptrendpos.com/privacy-policy/">Privacy Policy</a><a href="https://uptrendpos.com/contact-us/">Contact us</a></div>
        </div>
      </div>
    </div>
  </section>
  <section class="utp-rv-sec" aria-label="About this page">
    <div class="utp-wrap">
      <div class="utp-reviewed">
        <span class="rv-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7.5 3v5.5c0 4.5-3.2 8.2-7.5 9.5-4.3-1.3-7.5-5-7.5-9.5V6z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/></svg></span>
        <p class="rv-tx">Written in plain words and reviewed by the <strong>UpTrendPos team</strong> in Sahiwal, Pakistan. Last updated <time datetime="2026-12-03">3 December 2026</time>. Something not clear? <a href="https://uptrendpos.com/contact-us/" data-track="reviewed_contact">Ask us</a>.</p>
        <ul><li>Plain words</li><li>Your data, your choice</li><li>Questions answered on WhatsApp</li></ul>
      </div>
    </div>
  </section>
</div>
''' % (toc, body)
open('/home/claude/assets/pages/delete-account.html', 'w', encoding='utf-8').write(page)
print(len(page))
