"""Builds the core page /pos-software-features/ (Abdul, 2 Dec 2026): every UpTrendPos feature in one place, in plain words,
with the plan that has it and the business types that use it most. Source: Abdul's 31 tenant-app drawer screenshots (app v1.2.8,
Enterprise demo) and the Pay / upgrade plan lists (Basic 12, Pro 19, Enterprise 31 features). Internal tools (ledger checks) are
left out on purpose. 8 Dec 2026: +17 cards from the full tenant screenshot audit (letterhead, picture on bills, bill barcode, tare, maund/ton, set-off, routes, expiry, ABC, shared barcode, sweep, budgets/YEC, 2-step, Urdu app, request a field, hold/exchange, shared counter). Output: assets repo pages/pos-software-features.html.
Business filter: chips with data-fx="key" filter cards that carry data-biz="key key ..." (JS in Site Kit 1.7.8)."""
import html as H
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import industry  # noqa: E402
from build_fbr import ico as _fbr_ico, ICON  # noqa: E402

OUT = '/home/claude/assets/pages/pos-software-features.html'
U = 'https://uptrendpos.com'


def ico(n, c):
    return _fbr_ico(n, c)


PRO, ENT = 'Pro+', 'Enterprise'
# business filter: key -> (label, [industry slugs shown as links on cards])
BIZ = [
    ('grocery', 'Grocery and mart', 'grocery-store-pos-software'),
    ('pharmacy', 'Pharmacy', 'pharmacy-pos-software'),
    ('food', 'Restaurant and bakery', 'restaurant-pos-software'),
    ('meat', 'Chicken and meat', 'meat-shop-pos-software'),
    ('agri', 'Agri and grain', 'fertilizer-shop-pos-software'),
    ('fashion', 'Clothing and shoes', 'clothing-store-pos-software'),
    ('electronics', 'Mobile and electronics', 'mobile-shop-pos-software'),
    ('hardware', 'Hardware and paint', 'hardware-store-pos-software'),
    ('beauty', 'Cosmetics and baby', 'cosmetics-store-pos-software'),
    ('showroom', 'Furniture and showrooms', 'furniture-shop-pos-software'),
]
BIZ_NAME = {k: n for k, n, _ in BIZ}
BIZ_SLUG = {k: s for k, _, s in BIZ}
ALL = [k for k, _, _ in BIZ]

# groups: (id, eyebrow, h2, intro, [cards]); card = (icon, colour, title, text, plan, biz keys or ALL)
G = [
 ('fx-sell', 'Selling', 'Sell fast at the counter',
  'The sale screen is where your day is won or lost. These tools keep the queue moving, even when the light or the internet goes.', [
  ('bill', 'g', 'Fast billing, returns and udhaar', 'Search by name, scan a barcode or tap a quick button. Take cash, bank or udhaar on the same bill. A return or a bill edit keeps the same bill number, so your records never get messy.', '', ALL),
  ('bolt', 'y', 'Quick product buttons', 'Put up to 20 of your best sellers on the sale screen as big buttons. Tea, bread, a cold drink or a pizza deal goes on the bill with one tap.', '', ['grocery', 'food', 'meat', 'pharmacy']),
  ('pc', 'b', 'Keyboard shortcuts', 'F-keys for the sale screen and menus. A cashier on a computer bills without touching the mouse, which matters in the evening rush.', '', ALL),
  ('bill', 'b', 'Hold, recall and exchange', 'Put a bill on hold while a customer fetches one more item, serve the next one, then recall it. Exchanges load the old bill, show what is already paid and settle only the difference, on the same bill number.', '', ALL),
  ('users', 't', 'Shared counter for many cashiers', 'Several cashiers can sell on one counter in one cash session, while every bill still shows who made it. Logins with their own drawer keep their own cash.', '', ['grocery', 'food', 'pharmacy', 'fashion']),
  ('wifi', 't', 'Works without internet', 'Cash bills save on your PC or phone when the internet or light goes, and sync on their own when it is back. If two offline counters sell the last piece, the app shows it under Stock mismatches so you can fix it.', '', ALL),
  ('doc', 'n', 'Sales orders', 'Take an order today and deliver it later: a cake for Saturday, a sofa next week, a bulk order for a shop. The order waits until you deliver and bill it.', ENT, ['food', 'showroom', 'hardware', 'agri']),
  ('users', 'g', 'Salesman on each sale', 'Pick the salesman on every bill, so you know who sold what and pay commission on real sales.', ENT, ['fashion', 'electronics', 'showroom', 'hardware']),
 ]),
 ('fx-weight', 'Weight and measure', 'Sell and buy by weight, the right way',
  'Many Pakistani businesses do not sell by the piece. They buy and sell by kg, maund or ton. UpTrendPos handles weight properly, down to the last gram.', [
  ('ruler', 'y', 'Daily Weight Book', 'One screen for every day: how many kg you bought, sold, have left and lost, with the profit of the day. Made for chicken and meat shops, and for dealers who buy wheat, rice or other grain from farmers and sell it on. Stock in, sell and close the day from the same place.', '', ['meat', 'agri', 'food']),
  ('scan', 'b', 'Weighing-scale barcodes', 'Your weighing scale prints a label with the weight or the price. Scan it at the counter and the right item, weight and amount go on the bill.', '', ['grocery', 'meat', 'food']),
  ('box', 't', 'Packing units', 'Buy by the carton and sell by the piece, or buy by the bag and sell by the kg. Box, strip, piece, kg and your own units, all on one product.', '', ['grocery', 'pharmacy', 'hardware', 'agri']),
  ('box', 'b', 'Container weight (tare)', 'Weigh in a basket or crate? Pick the container in the weight box and its weight is taken off by itself, so the customer pays only for the goods.', '', ['grocery', 'meat', 'food', 'agri']),
  ('ruler', 'n', 'Maund and ton display', 'Keep stock in kg and show it in maund (40 kg) or ton (1,000 kg) where your trade talks that way. Up to 3 decimals, so 1.250 kg is billed exactly.', '', ['agri', 'hardware', 'meat']),
 ]),
 ('fx-customers', 'Customers', 'Udhaar, installments and loyal customers',
  'Most shops in Pakistan run on trust and credit. These tools keep every rupee of udhaar and every installment on record.', [
  ('book', 'g', 'Customer ledger (udhaar khata)', 'Every customer has a clear khata: bills, udhaar, payments and balance. No more lost registers or arguments at the counter.', '', ALL),
  ('phone', 'g', 'WhatsApp payment reminders', 'Send udhaar and installment reminders on WhatsApp in one tap. Polite, clear and with the right amount.', '', ALL),
  ('star', 'y', 'Customer CRM', 'Contacts, order history and WhatsApp offers for your regular customers. Import or export your customer list any time.', '', ['grocery', 'fashion', 'beauty', 'electronics']),
  ('sync', 'g', 'Party set-off', 'A customer who is also your supplier? Net his udhaar against what you owe him in one entry, with both ledgers updated.', '', ['agri', 'hardware', 'electronics', 'grocery']),
  ('truck', 'b', 'Areas and routes', 'Group customers by area and route for recovery visits, filters and an area-wise sales report.', '', ['agri', 'grocery', 'pharmacy', 'hardware']),
  ('cal', 'b', 'Installments (qist)', 'Sell on installments with a plan for each customer, a recovery report by days late and a dashboard of what is due.', PRO, ['electronics', 'showroom']),
 ]),
 ('fx-stock', 'Stock and purchases', 'Know your stock without counting by hand',
  'Stock is your money sitting on shelves. These tools show what you have, what is running low and what is not selling.', [
  ('box', 'b', 'Stock list with alerts', 'Stock of every product, low stock and expiry alerts, and the total value of your stock at cost and sale price.', '', ALL),
  ('layers', 'y', 'Damage and stock count', 'Record damage, free samples and stock adjustments, and run a proper stock count. Losses stay on record instead of disappearing.', '', ALL),
  ('branch', 'n', 'Stock transfers between branches', 'Send stock from one branch and receive it at the other. Both branches stay correct.', '', ALL),
  ('truck', 't', 'Purchase orders and goods received', 'Order from suppliers, receive the goods, enter the supplier bill and pay. Average cost updates on its own.', '', ALL),
  ('search', 'g', 'Reorder list', 'Items running low, so you know exactly what to buy next and nothing runs out on a busy day.', '', ALL),
  ('clock', 'y', 'Batch and expiry alerts', 'Every stock-in keeps its batch and expiry. See expired, 30-day and 90-day stock with its value before it turns into a loss.', '', ['pharmacy', 'grocery', 'beauty', 'agri']),
  ('chart', 'n', 'Stock dashboard and ABC analysis', 'Stock value at cost and retail, turnover, days of stock, dead stock and an ABC list of the products that bring 80% of your sales.', '', ALL),
  ('tag', 'b', 'Size and colour products', 'Make every size and colour of a product in one go, each with its own barcode and stock.', '', ['fashion', 'hardware']),
  ('scan', 'y', 'Barcode and price labels', 'Make barcodes and print price labels for products that come without one.', PRO, ['grocery', 'fashion', 'beauty', 'pharmacy']),
  ('scan', 'g', 'One barcode for many products', 'Ten flavours of one chips packet at the same price? Put one barcode on all of them. Each keeps its own stock and the sale screen asks which one with one tap.', PRO, ['grocery', 'beauty', 'fashion']),
 ]),
 ('fx-prices', 'Prices and offers', 'Price lists, deals and discount control',
  'Give the right price to the right customer, run offers with dates, and stop staff from giving away your profit.', [
  ('tag', 'g', 'Price lists and offers with dates', 'Wholesale prices for dealers, retail prices for walk-in customers, and offers that start and end on their own.', '', ALL),
  ('star', 'y', 'Promotions', 'Run sales and offers on chosen products or categories, so the discount is right on every bill.', ENT, ['grocery', 'fashion', 'beauty']),
  ('heart', 'b', 'Deals and bundles', 'Sell a set of products at one price: a family deal, a gift pack or a starter kit.', ENT, ['food', 'beauty', 'grocery']),
  ('shield', 'n', 'Discount limits', 'Set the most discount a cashier can give on a bill, in % and in Rs.', '', ALL),
 ]),
 ('fx-bills', 'Bills and printing', 'Bills your customers trust',
  'Your bill is your shop\'s face. Make it clear, branded and easy to share.', [
  ('printer', 'b', 'Printer settings for each bill', 'Choose the printer and paper size for each kind of bill: 80mm, 58mm or A4. Restaurants also get kitchen printing.', '', ALL),
  ('doc', 'y', 'Bill design', 'Your logo, header and footer on every bill, with ready bill styles.', '', ALL),
  ('phone', 'g', 'Bills on WhatsApp', 'Send the bill on WhatsApp right after the sale. Pro and Enterprise also share bills as online links.', '', ALL),
  ('star', 'n', 'Signatures and bill styles', 'Your signature and your team\'s signatures on quotations and bills.', '', ['hardware', 'showroom', 'agri']),
  ('doc', 'n', 'Print on your own letterhead', 'Have printed letterhead paper? Turn it on and the app skips its own header and footer and leaves the space you set at the top and bottom, so A4 and A5 bills land neatly on your paper.', '', ALL),
  ('star', 'b', 'Product picture on the bill', 'Add a photo from the camera or a file to one bill, for example the exact sofa, phone or suit the customer bought. Put it under the shop name, above the footer or beside the items. It is printed on that bill only and never fills your storage.', '', ['showroom', 'electronics', 'fashion', 'beauty']),
  ('qr', 'y', 'Bill barcode, balance and amount in words', 'Each receipt can carry its own barcode: scan it in Sales History to reprint or return. Credit bills can show the previous balance and total due, the amount in words, and your NTN and STRN. Reprints can say DUPLICATE COPY.', '', ALL),
  ('qr', 'y', 'FBR invoices with QR code', 'FBR invoice number and QR code on each bill for shops that must report to FBR. Tax mode and digital invoices in one place.', PRO, ['pharmacy', 'grocery', 'fashion', 'electronics']),
  ('tax', 't', 'Tax engine', 'More than one tax rate when your products need it.', ENT, ['grocery', 'electronics']),
 ]),
 ('fx-money', 'Money and accounts', 'Real accounts, without an accountant on the counter',
  'Every sale, purchase and expense posts to proper double-entry accounts on its own. You see profit, not guesses.', [
  ('cash', 'g', 'Cash counter shifts', 'Open and close the cash drawer for each shift and count the cash. Short or over shows straight away.', '', ALL),
  ('coin', 'b', 'Cash, bank and cheques', 'Bank and cash accounts, cash in hand, cash at each counter and cheques due.', '', ALL),
  ('chart', 'y', 'Expenses and income', 'Rent, bills and daily shop expenses, and every rupee in and out, by date.', '', ALL),
  ('book', 'n', 'Double-entry accounts', 'Vouchers, ledger, trial balance, profit and loss and balance sheet. Budgets, recurring vouchers and bank matching too.', '', ALL),
  ('cash', 'b', 'Day-end bank sweep', 'Card and bank sales wait in a clearing account until you sweep them into the bank that got the money, so your bank balance matches the statement.', '', ALL),
  ('book', 'n', 'Budgets, recurring entries and year-end close', 'Set a monthly budget per account, post rent or salary entries each month with one tap, tick off the bank statement, keep a cheque register and close the financial year step by step.', '', ALL),
  ('shield', 't', 'Approvals', 'Vouchers, reversals, purchase orders and stock changes can wait for the owner\'s OK.', '', ALL),
  ('box', 'g', 'Fixed assets', 'Keep your shop\'s fridges, generators, computers and furniture on record as assets.', ENT, ALL),
 ]),
 ('fx-reports', 'Reports', 'Reports that answer real questions',
  'Open a report from the counter or from home, and send it as Excel or PDF.', [
  ('chart', 'b', 'Report Center', '16 ready reports: daily sales, item-wise sales and profit, category, brand, cashier and customer sales, discounts, udhaar, returns, low stock, purchases and more. Excel or PDF.', '', ALL),
  ('clock', 'y', 'Peak hours', 'See the busy hours of your counter, so you put more staff at the right time.', '', ['grocery', 'food', 'pharmacy']),
  ('layers', 'n', 'Dead stock', 'Products in stock but not sold for 30, 60, 90 or 180 days, so your money is not stuck on the shelf.', '', ALL),
  ('chart', 'g', 'Profit dashboard', 'Profit and margins by day, month and product.', PRO, ALL),
  ('cal', 't', 'Monthly closing and owner overview', 'The profit of each month and the whole shop at a glance for the owner.', '', ALL),
 ]),
 ('fx-team', 'Staff', 'Run your team with less stress',
  'Give every person their own login and only the screens they need.', [
  ('user', 'b', 'Users and access', 'Staff logins and what each person can open. Cashiers sell; only you see cost and profit.', '', ALL),
  ('coin', 'y', 'Staff commission', 'Commission rules for each staff member, and a report of what each one earned.', '', ['fashion', 'electronics', 'showroom', 'beauty']),
  ('clock', 'g', 'Attendance with PIN', 'Staff mark time in and time out with their own PIN. Shifts, departments and job titles.', ENT, ALL),
  ('cash', 'n', 'Salaries and payroll', 'Pay salaries, advances and deductions, with salary structure, leave and a monthly salary sheet.', ENT, ALL),
 ]),
 ('fx-safe', 'Safety', 'Your shop data, safe and in your control',
  'Owners worry about staff deleting bills and data getting lost. These tools are built for that worry.', [
  ('shield', 'g', 'Audit trail', 'See who deleted or changed what, and when.', PRO, ALL),
  ('shield', 'b', 'Security log and alerts', 'FBR setting changes, role changes and tampering alerts in one log.', PRO, ALL),
  ('shield', 'g', '2-step login and auto-lock', 'Ask for a 6-digit code from an authenticator app at login, for the owner and managers or for everyone. The app locks itself when nobody uses it, and unlocks with the password or the counter PIN.', '', ALL),
  ('bell' if 'bell' in ICON else 'spark', 'y', 'Alerts and morning briefing', 'Choose the alerts you want and get a morning briefing of your shop, with an alert history.', '', ALL),
  ('sync', 't', 'Sync and backup', 'See sync status, sync now, and back up or restore your data.', '', ALL),
  ('phone', 'n', 'Devices', 'See where your account is signed in and log out other devices.', '', ALL),
 ]),
 ('fx-setup', 'Your setup', 'Set it up your way',
  'Every business is different. UpTrendPos opens ready for your type of business, and you can shape it further.', [
  ('store', 'g', 'Ready for your business type', 'Pick your business at sign up. Product fields, units and tools open ready for it, like expiry for pharmacies, sizes for clothing and kitchen printing for restaurants.', '', ALL),
  ('layers', 'b', 'Product fields', 'Show or hide extra product fields for your business, like batch, size, karat or warranty.', '', ALL),
  ('doc', 'y', 'Import from Excel and product photos', 'Bring in your products and data from Excel, and add photos to products.', ENT, ALL),
  ('mode', 'n', 'Appearance and side menu', 'Colours and dark mode, and hide the side menu headings your business does not use.', '', ALL),
  ('phone', 'g', 'Urdu app and Urdu bills', 'Use the whole app in Urdu or English with the same screens: side menu, Language, App Language. Bills and receipts can print in Urdu. Barcode labels, exports and what you type yourself stay as they are.', '', ALL),
  ('search', 'y', 'Ask for a new field', 'Need a field your trade uses, like a shade number on paint? Request it from the add-product screen and we add it to your business type.', '', ALL),
  ('headset', 't', 'Help inside the app', 'Report a problem with screenshots from inside the app, and get app updates for Android, web and desktop.', '', ALL),
 ]),
]

STANDOUT = [
 ('ruler', 'y', 'A Daily Weight Book', 'Kg bought, sold, left and lost each day, with profit. Few POS apps in Pakistan have this.'),
 ('wifi', 't', 'Offline that really works', 'Bills keep running in load-shedding, and offline counters that oversell are caught for you.'),
 ('phone', 'g', 'WhatsApp everything', 'Bills, udhaar reminders and offers go out on WhatsApp in one tap.'),
 ('bolt', 'b', 'Built for speed', '20 quick buttons and F-key shortcuts, so the queue never builds up.'),
 ('shield', 'n', 'Owner control', 'Approvals, discount limits, audit trail and a security log keep staff honest.'),
 ('book', 'y', 'Real accounts', 'Double-entry accounts, cash shifts and 16 ready reports, without an accountant.'),
]

FAQ = [
 ('What features does UpTrendPos POS software have?', 'UpTrendPos has fast billing with udhaar, stock and purchases, weight selling with a Daily Weight Book, price lists and offers, WhatsApp bills and reminders, double-entry accounts, cash shifts, 16 ready reports, staff logins and, on bigger plans, FBR invoices, installments, payroll, promotions and sales orders.'),
 ('Which features are in every plan?', 'Every plan has billing, returns and udhaar, stock, purchase orders and GRN, double-entry accounts, expenses, reports, price lists, staff commission, notes, bill design, backup and restore, and offline billing. See the full list on the <a href="' + U + '/pos-software-pricing/" data-page="pos-software-pricing">pricing page</a>.'),
 ('What is the Daily Weight Book?', 'It is one screen for each day that shows how many kg you bought, sold, have left and lost, with the profit of the day. Chicken and meat shops use it, and so do dealers who buy wheat, rice or other grain from farmers and sell it on.'),
 ('Does UpTrendPos work without internet?', 'Yes. Cash bills save on your Windows PC or Android phone and sync when the internet is back. If two offline counters sell the same last piece, the app shows it under Stock mismatches so you can correct it. Udhaar works offline too and syncs to every device when the internet is back.'),
 ('Can I send bills and reminders on WhatsApp?', 'Yes. Send the bill on WhatsApp right after the sale, and send udhaar and installment reminders in one tap. Pro and Enterprise also share bills as online links.'),
 ('Can I stop staff from deleting bills or giving big discounts?', 'Yes. Each person gets their own login and only the screens you allow. Set the most discount a cashier can give, put changes on approval, and on Pro and Enterprise see every delete and change in the audit trail.'),
 ('Which features change by business type?', 'Your business type switches on the right tools: expiry and batch for pharmacies, sizes and colours for clothing, kitchen printing for restaurants, weight selling for meat and grain, installments and warranty for electronics. See your business on the <a href="' + U + '/industries/" data-page="industries">industries page</a>.'),
 ('Can I try every feature before I pay?', 'Yes. Start a 7-day free trial, or message us on WhatsApp for a free demo in Urdu or English for your type of business.'),
]


def card(c):
    icon, col, title, text, plan, biz = c
    tag = ' <em class="utp-ptag">%s</em>' % plan if plan else ''
    keys = ' '.join(biz)
    if biz == ALL:
        used = '<p class="utp-fx-used"><span>Used by:</span> every business</p>'
    else:
        used = '<p class="utp-fx-used"><span>Used most by:</span> ' + ', '.join(
            '<a href="%s/industries/%s/" data-page="%s">%s</a>' % (U, BIZ_SLUG[k], BIZ_SLUG[k], H.escape(BIZ_NAME[k])) for k in biz) + '</p>'
    return ('<article class="utp-fcard utp-fx-card" data-biz="%s">%s<h3>%s%s</h3><p>%s</p>%s</article>'
            % (keys, ico(icon, col), H.escape(title), tag, H.escape(text), used))


def group(g):
    gid, eb, h2, intro, cards = g
    return ('\n  <section class="utp-sec%s utp-fx-group" id="%s" aria-labelledby="%s-h">\n    <div class="utp-wrap">\n      <div class="utp-head"><span class="utp-eyebrow">%s</span><h2 id="%s-h">%s</h2><p>%s</p></div>\n      <div class="utp-fgrid c3 utp-fx-grid">%s</div>\n    </div>\n  </section>'
            % (' utp-alt' if G.index(g) % 2 else '', gid, gid, H.escape(eb), gid, H.escape(h2), H.escape(intro), ''.join(card(c) for c in cards)))


n_feat = sum(len(g[4]) for g in G)
stage = [
    ['Queue at the counter', 'bolt', 'y', 'Quick buttons', '20 best sellers, one tap', 'Speed'],
    ['Weight sold by guess', 'search', 'b', 'Daily Weight Book', 'Kg in, out, left, lost', 'Weight'],
    ['Udhaar not paid', 'phone', 'g', 'WhatsApp reminders', 'Right amount, one tap', 'Udhaar'],
    ['Staff giving discounts', 'shield', 'y', 'Discount limits', 'Most % and Rs per bill', 'Control'],
    ['Stock stuck on shelves', 'box', 't', 'Dead stock report', '30 to 180 days', 'Stock'],
    ['Load-shedding stops billing', 'offline', 't', 'Works offline', 'Sync when back', 'Offline'],
]
stage_attr = H.escape(json.dumps(stage), quote=True)
WA = 'https://wa.me/923192223292?text=Hi%2C%20I%20want%20a%20free%20demo%20of%20UpTrendPos%20features'

jump = ''.join('<li><a href="#%s">%s</a></li>' % (g[0], H.escape(g[1])) for g in G)
chips = '<button type="button" class="utp-fx-chip is-on" data-fx="all" aria-pressed="true">All businesses</button>' + ''.join(
    '<button type="button" class="utp-fx-chip" data-fx="%s" aria-pressed="false">%s</button>' % (k, H.escape(n)) for k, n, _ in BIZ)
standout = ''.join('<article class="utp-fcard utp-fx-best">%s<h3>%s</h3><p>%s</p></article>' % (ico(i, c), H.escape(t), H.escape(p)) for i, c, t, p in STANDOUT)
faq = ''.join('\n        <details%s>\n          <summary>%s</summary>\n          <p>%s</p>\n        </details>' % (' open' if i == 0 else '', H.escape(q), a) for i, (q, a) in enumerate(FAQ))

page = '''<div class="utp utp-fx" id="utp-features-page" data-seo-title="POS Software Features: Everything in One App | UpTrendPos" data-seo-desc="All UpTrendPos POS software features in one place: fast billing, udhaar, weight book, stock, WhatsApp bills, accounts, reports and staff, by business type." data-seo-kw="POS software features, POS features list, billing software features Pakistan, POS system features" data-seo-robots="index">

  <section class="utp-hero" aria-labelledby="utp-h1">
    <div class="utp-wrap utp-hero-grid">
      <div class="utp-hero-copy">
        <nav class="utp-crumb" aria-label="Breadcrumb"><ol><li><a href="%(U)s/">Home</a></li><li><span aria-current="page">Features</span></li></ol></nav>
        <p class="utp-kicker">Everything in one app</p>
        <h1 id="utp-h1">POS software features <span class="utp-hl">made for Pakistani shops.</span></h1>
        <p class="utp-lead">These are the POS software features inside UpTrendPos, explained in plain words. Pick your business below to see the features it uses most. Every feature here is live in the app today, on Windows, Android and the web, and billing keeps running without internet.</p>
        <div class="utp-cta">
          <a class="utp-btn utp-btn-primary" href="https://live.uptrendpos.com/" target="_blank" rel="noopener" data-track="fx_hero_trial">Start 7-day free trial</a>
          <a class="utp-btn utp-btn-ghost" href="%(WA)s" target="_blank" rel="noopener" data-track="fx_hero_whatsapp">See them in a free demo</a>
        </div>
        <ul class="utp-ticks"><li>%(N)d+ features in plain words</li><li>Which plan has each one</li><li>Which businesses use it</li></ul>
      </div>
      <div class="utp-stage" data-stage="features" data-stage-items="%(ST)s" role="img" aria-label="Animated diagram: UpTrendPos at the centre with its tools circling it, showing common shop problems and the feature that fixes each one."></div>
    </div>
  </section>

  <section class="utp-sec utp-fx-best-sec" aria-labelledby="utp-best-h">
    <div class="utp-wrap">
      <div class="utp-head"><span class="utp-eyebrow">What makes us different</span><h2 id="utp-best-h">Six things shop owners love most</h2><p>Every POS app can print a bill. These are the POS software features that save real money and real stress in a Pakistani shop.</p></div>
      <div class="utp-fgrid c3">%(BEST)s</div>
    </div>
  </section>

  <nav class="utp-jump" aria-label="Feature groups"><div class="utp-wrap"><ul>%(JUMP)s<li><a href="#utp-faq">FAQ</a></li></ul></div></nav>

  <section class="utp-sec utp-fx-picker" aria-labelledby="utp-pick-h">
    <div class="utp-wrap">
      <div class="utp-head"><span class="utp-eyebrow">Feature finder</span><h2 id="utp-pick-h">Pick your business, see your features</h2><p>Tap your type of business. The list below shows the features it uses most. Tap All businesses to see everything again.</p></div>
      <div class="utp-fx-chips" role="group" aria-label="Filter features by business">%(CHIPS)s</div>
      <p class="utp-fx-count" aria-live="polite"></p>
    </div>
  </section>
%(GROUPS)s

  <section class="utp-sec utp-alt" id="utp-plans-fx" aria-labelledby="utp-fxplan-h">
    <div class="utp-wrap">
      <div class="utp-head"><span class="utp-eyebrow">Plans</span><h2 id="utp-fxplan-h">Which plan has which features?</h2><p>Features with no tag are in every plan. <em class="utp-ptag">Pro+</em> means Pro and Enterprise. <em class="utp-ptag">Enterprise</em> means the Enterprise plan only.</p></div>
      <div class="utp-fgrid c3">
        <article class="utp-fcard">%(I1)s<h3>Basic</h3><p>1 branch and 3 users. Billing, udhaar, stock, purchases, accounts, reports, price lists, staff commission, notes, bill design and backup.</p></article>
        <article class="utp-fcard">%(I2)s<h3>Pro</h3><p>1 branch and 6 users. Everything in Basic, plus FBR invoices, barcode labels, installments, profit dashboard, audit trail, bill links and bills without our badge.</p></article>
        <article class="utp-fcard">%(I3)s<h3>Enterprise</h3><p>2 branches and 9 users. Everything in Pro, plus attendance and payroll, promotions, deals and bundles, sales orders, salesman, product photos, Excel import, tax engine, premium reports and fixed assets.</p></article>
      </div>
      <div class="utp-cta utp-cta-center"><a class="utp-btn utp-btn-primary" href="%(U)s/pos-software-pricing/" data-page="pos-software-pricing" data-track="fx_pricing">Compare plans and prices</a></div>
    </div>
  </section>

  <section class="utp-sec" id="utp-faq" aria-labelledby="utp-faq-title">
    <div class="utp-wrap">
      <div class="utp-head"><span class="utp-eyebrow">FAQ</span><h2 id="utp-faq-title">POS software features: questions</h2></div>
      <div class="utp-faq-list">%(FAQ)s
      </div>
    </div>
  </section>

  <section class="utp-rv-sec" aria-label="About this page">
    <div class="utp-wrap">
      <div class="utp-reviewed">
        <span class="rv-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7.5 3v5.5c0 4.5-3.2 8.2-7.5 9.5-4.3-1.3-7.5-5-7.5-9.5V6z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/></svg></span>
        <p class="rv-tx">Written and checked against the live app by the <strong>UpTrendPos team</strong> in Sahiwal, Pakistan. Last updated <time datetime="2026-12-02">2 December 2026</time>. Something not clear? <a href="%(U)s/contact-us/" data-track="reviewed_contact">Ask us</a>.</p>
        <ul><li>Only features that are live</li><li>Local team in Sahiwal</li><li>Support in Urdu and English</li></ul>
      </div>
    </div>
  </section>

  <section class="utp-final" aria-labelledby="utp-final-title">
    <div class="utp-wrap">
      <div class="utp-final-box">
        <h2 id="utp-final-title">See every feature in your own shop for 7 days</h2>
        <p>Start free, or message us and we will show you the POS software features your business needs, in Urdu or English.</p>
        <div class="utp-cta">
          <a class="utp-btn utp-btn-primary" href="https://live.uptrendpos.com/" target="_blank" rel="noopener" data-track="fx_final_trial">Start 7-day free trial</a>
          <a class="utp-btn utp-btn-ghost" href="%(U)s/contact-us/" data-track="fx_final_contact">Book a free demo</a>
        </div>
        <div class="utp-contact">
          <a href="tel:+923192223292" data-track="fx_final_call">Call 0319 2223292</a>
          <a href="tel:+923151777384" data-track="fx_final_call_2">Call 0315 1777384</a>
          <a href="mailto:sales@uptrendpos.com" data-track="fx_final_email">sales@uptrendpos.com</a>
        </div>
      </div>
    </div>
  </section>
</div>
''' % dict(U=U, WA=WA, N=n_feat, ST=stage_attr, BEST=standout, JUMP=jump, CHIPS=chips, GROUPS=''.join(group(g) for g in G), FAQ=faq,
           I1=ico('store', 'g'), I2=ico('star', 'b'), I3=ico('branch', 'y'))
open(OUT, 'w').write(page)
import re
words = len(re.sub(r'<[^>]+>', ' ', page).split())
kw = len(re.findall(r'POS software features', page))
print('features', n_feat, 'words', words, 'kw', kw)
