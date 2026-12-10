# Builds /field-marketing-jobs/ (Abdul, 10 Dec 2026): field marketing partners, free training in Sahiwal,
# one-time commission per new customer, apply on WhatsApp only (no form).
# Facts: commission Basic 2,500 / Pro 4,000 / Enterprise 9,500; one-time license 7,000 / 10,000 / 14,000;
# bonus slab (option A, 10 Dec): 5-9 sales a month = Rs 5,000, 10+ = Rs 12,000 in total, never both; paid every Saturday after the customer's payment reaches us.
# Never on the page: setup fee or license amounts, percentages that reveal them.
import html as H
WA = 'https://wa.me/923192223292?text=' + 'Assalam%20o%20Alaikum%2C%20I%20want%20to%20apply%20for%20the%20UpTrendPos%20field%20marketing%20job.%20Name%3A%20%20City%3A%20'
IC = {
 'shop': '<path d="M3 9l1.5-5h15L21 9M4 9v11h16V9M3 9h18M9 20v-6h6v6"/>',
 'phone': '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
 'send': '<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',
 'cash': '<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/>',
 'star': '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 'cal': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>',
}
def ico(k, c):
    return '<div class="utp-ico sm %s"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></div>' % (c, IC[k])
def card(k, c, h, p):
    return '<article class="utp-fcard">%s<h3>%s</h3><p>%s</p></article>' % (ico(k, c), h, p)

FAQ = [
 ('Is this a salary job?', 'No. This is a commission job with no salary and no fixed hours. You earn a commission once for every new shop that buys UpTrendPos through you, plus a bonus when you make 5 or 10 sales in a month. There are no targets and no penalties.'),
 ('Do I have to sell the software myself?', 'No. You visit shops, show the software and tell the owner what it can do for his shop. When a shop owner is interested, you send him to our office or to our team on WhatsApp. Our team gives the demo, closes the deal and sets up the software.'),
 ('Where is the training and how long is it?', 'The training is free and takes 2 days at our office in Sahiwal: House No 193/A, Umer Block, Shadab Town, Sahiwal. You learn the software, what to say to each type of shop and how to answer common questions. You also get a demo account to show shops.'),
 ('Can I work from my own city?', 'Yes. After the training you can work in your own city or area anywhere in Pakistan. You register your leads on WhatsApp and our team talks to the shop owner by phone or online.'),
 ('If I make 10 sales in a month, do I get both bonuses?', 'No. The bonus is one slab. 5 to 9 paid customers in a month gives Rs 5,000. 10 or more gives Rs 12,000 in total, not Rs 5,000 plus Rs 12,000. A customer counts in the month his first payment reaches us, and the count starts again from zero every month. Your commission on every sale is paid as well.'),
 ('When and how is the commission paid?', 'Commission is paid every Saturday for the customers whose payment has reached us that week. If a customer pays in installments, your commission is paid in the same parts. Commission for a one-time license is paid 30 days after the sale.'),
 ('How do I apply?', 'Send us a message on WhatsApp at 0319 2223292 with your name and city. We will call you, tell you the next training date and answer your questions. There is no form to fill.'),
]

page = '''<div class="utp utp-jobs" id="utp-jobs" data-seo-title="Field Marketing Jobs in Pakistan: Earn Commission | UpTrendPos" data-seo-desc="Join UpTrendPos as a field marketing partner. Free 2-day training in Sahiwal, then visit shops in your city and earn a commission on every new customer." data-seo-kw="field marketing jobs, marketing jobs in Pakistan, commission based jobs, sales jobs Sahiwal, UpTrendPos jobs" data-seo-robots="index">

  <section class="utp-hero utp-hero-sm" aria-labelledby="utp-h1">
    <div class="utp-wrap">
      <nav class="utp-crumb" aria-label="Breadcrumb">
        <ol>
          <li><a href="https://uptrendpos.com/">Home</a></li>
          <li><span aria-current="page">Field Marketing Jobs</span></li>
        </ol>
      </nav>
      <p class="utp-kicker">We are hiring</p>
      <h1 id="utp-h1">Field Marketing Jobs: <span class="utp-hl">Earn on Every Shop</span> You Bring</h1>
      <p class="utp-lead">Visit shops in your city, show them UpTrendPos and send interested owners to us. We train you for free, our team closes the deal, and you earn a commission on every new customer.</p>
      <div class="utp-cta">
        <a class="utp-btn utp-btn-primary" href="%(wa)s" target="_blank" rel="noopener" data-track="jobs_hero_whatsapp">Apply on WhatsApp</a>
        <a class="utp-btn utp-btn-ghost" href="tel:+923192223292" data-track="jobs_hero_call">Call 0319 2223292</a>
      </div>
      <ul class="utp-doc-meta">
        <li>Job type: <strong>Commission, part time or full time</strong></li>
        <li>Training: <strong>Free, 2 days in Sahiwal</strong></li>
        <li>Work area: <strong>Your own city</strong></li>
      </ul>
    </div>
  </section>

  <section class="utp-sec" aria-labelledby="utp-do-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">The job</span>
        <h2 id="utp-do-title">What you will do</h2>
        <p>You do not need to be a computer expert. You need to talk to shop owners. We do the rest.</p>
      </div>
      <div class="utp-fgrid c3">
        %(c1)s
        %(c2)s
        %(c3)s
      </div>
    </div>
  </section>

  <section class="utp-sec utp-alt" aria-labelledby="utp-earn-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Your earning</span>
        <h2 id="utp-earn-title">What you earn on every new customer</h2>
        <p>You get a commission once for every new shop that buys UpTrendPos through you. There is no limit: the more shops you bring, the more you earn.</p>
      </div>
      <div class="utp-doc-table"><table><thead><tr><th scope="col">The customer buys</th><th scope="col">Your commission</th></tr></thead><tbody>
        <tr><th scope="row">Basic plan</th><td><strong>Rs 2,500</strong></td></tr>
        <tr><th scope="row">Pro plan</th><td><strong>Rs 4,000</strong></td></tr>
        <tr><th scope="row">Enterprise plan</th><td><strong>Rs 9,500</strong></td></tr>
        <tr><th scope="row">One-time license, Basic</th><td><strong>Rs 7,000</strong></td></tr>
        <tr><th scope="row">One-time license, Pro</th><td><strong>Rs 10,000</strong></td></tr>
        <tr><th scope="row">One-time license, Enterprise</th><td><strong>Rs 14,000</strong></td></tr>
      </tbody></table></div>
      <div class="utp-fgrid c3">
        %(c4)s
        %(c5)s
        %(c6)s
      </div>
    </div>
  </section>

  <section class="utp-sec" aria-labelledby="utp-train-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Free training</span>
        <h2 id="utp-train-title">How you start</h2>
        <p>Four simple steps from your first message to your first commission.</p>
      </div>
      <ol class="utp-step-grid">
        <li class="utp-step"><h3>Message us</h3><p>Send your name and city on WhatsApp. We call you and tell you the next training date.</p></li>
        <li class="utp-step"><h3>2-day training</h3><p>Free training at our office in Sahiwal. You learn the software and what to say to each type of shop.</p></li>
        <li class="utp-step"><h3>Sign and start</h3><p>Give a copy of your CNIC, sign the partner agreement and get your demo account.</p></li>
        <li class="utp-step"><h3>Visit and earn</h3><p>Visit shops, register your leads on WhatsApp and earn on every shop that buys.</p></li>
      </ol>
    </div>
  </section>

  <section class="utp-sec utp-alt" aria-labelledby="utp-who-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Who can apply</span>
        <h2 id="utp-who-title">This job is a good fit for you if</h2>
      </div>
      <ul class="utp-checks">
        <li>You already visit shops, for example as a sales rep for medicines, grocery or mobile goods.</li>
        <li>You know shop owners in your area, or you like talking to new people.</li>
        <li>You have a smartphone with WhatsApp.</li>
        <li>You are a student, a shopkeeper or anyone who wants extra income in free time.</li>
        <li>You can come to Sahiwal for the 2-day training.</li>
      </ul>
    </div>
  </section>

  <section class="utp-sec" aria-labelledby="utp-rules-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Simple rules</span>
        <h2 id="utp-rules-title">Rules for field marketing partners</h2>
        <p>Clear rules keep the work fair for every partner.</p>
      </div>
      <ol class="utp-doc-steps">
        <li>Register every lead on WhatsApp before you visit: shop name, owner name, phone number and city. The partner who registers a shop first keeps it for 60 days.</li>
        <li>Commission is paid once for every new customer, after the customer's payment reaches us. There is no commission on later monthly or yearly fees.</li>
        <li>If a customer pays in installments, your commission is paid in the same parts.</li>
        <li>Commission for a one-time license is paid 30 days after the sale.</li>
        <li>Commission is paid every Saturday to your bank account or mobile wallet.</li>
        <li>There is no salary, no travel allowance and no target.</li>
        <li>Never take money from a customer. Every payment goes directly to UpTrendPos.</li>
        <li>Share only our official prices, features and material. Do not promise discounts or features we do not offer.</li>
        <li>A copy of your CNIC and a signed partner agreement are needed before you start.</li>
        <li>UpTrendPos can end the partnership for wrong promises or misconduct. Commission already earned on paid customers is still paid.</li>
      </ol>
    </div>
  </section>

  <section class="utp-sec utp-alt" aria-labelledby="utp-dl-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Job banners</span>
        <h2 id="utp-dl-title">Download and share the job banners</h2>
        <p>Save the banners to read them later, share them on WhatsApp or print them. The front shows the job and the commission. The back shows the rules.</p>
      </div>
      <div class="utp-fgrid c2">
        <article class="utp-fcard"><a href="%(dl)s/uptrendpos-field-marketing-job-front-en.jpg" target="_blank" rel="noopener" data-track="jobs_banner_front_view"><img src="https://uptrendpos.com/wp-content/uploads/uptrendpos-field-marketing-job-front-en.webp" width="1131" height="1600" alt="UpTrendPos field marketing job banner: what you do, commission on every new customer and monthly bonus" loading="lazy" decoding="async"></a><h3>Front: the job and your commission</h3><p>What you do, the commission for every plan, the monthly bonus and how to apply.</p><div class="utp-cta"><a class="utp-btn utp-btn-primary" href="%(dl)s/uptrendpos-field-marketing-job-front-en.jpg" download data-track="jobs_banner_front_download">Download front banner</a></div></article>
        <article class="utp-fcard"><a href="%(dl)s/uptrendpos-field-marketing-job-rules-en.jpg" target="_blank" rel="noopener" data-track="jobs_banner_rules_view"><img src="https://uptrendpos.com/wp-content/uploads/uptrendpos-field-marketing-job-rules-en.webp" width="1131" height="1600" alt="UpTrendPos field marketing partner rules banner: how you start and 10 simple rules" loading="lazy" decoding="async"></a><h3>Back: the partner rules</h3><p>How you start in four steps and the 10 rules every partner follows.</p><div class="utp-cta"><a class="utp-btn utp-btn-primary" href="%(dl)s/uptrendpos-field-marketing-job-rules-en.jpg" download data-track="jobs_banner_rules_download">Download rules banner</a></div></article>
      </div>
    </div>
  </section>

  <section class="utp-sec" aria-labelledby="utp-faq-title">
    <div class="utp-wrap">
      <div class="utp-head">
        <span class="utp-eyebrow">Questions</span>
        <h2 id="utp-faq-title">Field marketing job questions</h2>
      </div>
      <div class="utp-faq-list">%(faq)s
      </div>
    </div>
  </section>

  <section class="utp-final" aria-labelledby="utp-final-title">
    <div class="utp-wrap">
      <div class="utp-final-box">
        <h2 id="utp-final-title">Ready to start earning?</h2>
        <p>Send your name and city on WhatsApp. We will call you back with the next training date.</p>
        <div class="utp-cta">
          <a class="utp-btn utp-btn-primary" href="%(wa)s" target="_blank" rel="noopener" data-track="jobs_final_whatsapp">Apply on WhatsApp</a>
          <a class="utp-btn utp-btn-ghost" href="tel:+923151777384" data-track="jobs_final_call_2">Call 0315 1777384</a>
        </div>
      </div>
    </div>
  </section>
</div>
''' % {
 'wa': WA,
 'dl': 'https://uptrendpos.com/wp-content/uploads/utpk/jobs',
 'c1': card('shop', 'b', 'Visit shops', 'Go to grocery stores, pharmacies, clothing, mobile, hardware and other shops in your area.'),
 'c2': card('phone', 'g', 'Show UpTrendPos', 'Show the owner our demo on your phone and explain how it helps with billing, stock and udhaar.'),
 'c3': card('send', 'y', 'Send them to us', 'Send interested owners to our office or our WhatsApp. Our team gives the full demo and closes the deal.'),
 'c4': card('star', 'y', 'Monthly bonus', 'Make 5 to 9 sales in a month and get Rs 5,000 extra. Make 10 or more and get Rs 12,000 extra in total. You get one of the two, not both.'),
 'c5': card('cal', 'b', 'Paid every Saturday', 'Your commission comes every Saturday for the customers whose payment reached us that week.'),
 'c6': card('cash', 'g', 'No limit', 'No target and no cap. Every new shop you bring adds to your earning.'),
 'faq': ''.join('\n        <details>\n          <summary>%s</summary>\n          <p>%s</p>\n        </details>' % (q, a) for q, a in FAQ),
}
open('/home/claude/uptrendpos-site-assets/pages/field-marketing-jobs.html', 'w', encoding='utf-8').write(page)
for bad in ('<script', '<style', '<form', '<!--', ' on', '15,000', '25,000', '60,000', '70,000', '%'):
    if bad == ' on' : continue
    assert bad not in page.replace('%2C', '').replace('%20', '').replace('%3A', ''), bad
print(len(page))
