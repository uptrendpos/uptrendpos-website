"""Builds pages/website_lace_v1.html - /industries/lace-shop-pos-software/ (template v3 + content playbook). Catalog 0. 31 Dec 2026, by hand with Abdul.
Source: claude/WEBSITE_Page_Data_Laces_Tailoring_Material_31Dec2026.md + claude/RECORD_Client_Lace_Center_Khanewal_Requirements_31Dec2026.md (project).
Business type in the app: "Laces, Buttons & Tailoring Material". Lace and bukram by gaz (2 decimals), buttons and nalki by the piece, roll and packet sizes
typed by the shop. NEVER here: stitching and lace on one bill or in one shop, ready lace catalog, setup fee, plan price, customer count, the Khanewal shop.
Bill pictures: site/lace-bills/make_bills.py (sample shop on Abdul's photos, phones hidden). Example bill (made up): 10 gaz x 70 = 700 + 12 x 15 = 180 + 2 x 30 = 60 = 940; received 500; remaining 440."""
from industry import render, plan, section, head, UP

K = 'lace shop POS software'
UD = '<a class="utp-link" href="https://uptrendpos.com/udhaar-khata-app/" data-page="udhaar-khata-app" data-track="lc_udhaar">udhaar khata app</a>'
INV = '<a class="utp-link" href="https://uptrendpos.com/inventory-management-software/" data-page="inventory-management-software" data-track="lc_inventory">stock tools</a>'
TLR = '<a class="utp-link" href="https://uptrendpos.com/industries/tailor-shop-pos-software/" data-page="tailor-shop-pos-software" data-track="lc_tailor">tailor shop POS software</a>'


def table(heads, rows, foot=()):
    h = '      <div class="utp-doc-table"><table><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in heads) + '</tr></thead><tbody>\n'
    for r in rows:
        h += '        <tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>\n'
    for r in foot:
        h += '        <tr><th scope="row"><strong>' + r[0] + '</strong></th>' + ''.join(f'<td>{"<strong>" + x + "</strong>" if x else ""}</td>' for x in r[1:]) + '</tr>\n'
    return h + '      </tbody></table></div>\n'


sold = section('utp-sold', 'utp-sold-title', head('Gaz, piece and packet', 'utp-sold-title', 'How each item is bought and sold',
               'In this lace shop POS software every item has its own way of selling. You type how many gaz are in your roll and how many pieces are in your packet, so the numbers match your own shop.')
               + table(['Item', 'You sell it by', 'You buy it by'],
                       [('Lace: Shuttle, Milky, Embroidery, Cut Dana, Fancy', 'Gaz, also 2.5 or 0.25 gaz', 'Gaz or roll'),
                        ('Bukram', 'Gaz', 'Gaz or roll'),
                        ('Buttons: simple, metal, fancy', 'Piece, or a full packet', 'Piece, dozen, packet or box'),
                        ('Nalki (thread reel)', 'Piece, or a full box', 'Piece, dozen or box')]))
FIGS = [('uptrendpos-lace-shop-bill-gaz-and-roll.webp', 'Thermal bill from a lace shop: 10 gaz of lace and 1 full roll of 40 gaz on one bill, net total 2,500 Rs, fully paid',
         'Loose gaz and a full roll, one bill', '10 gaz x 50 = 500 and 1 roll of 40 gaz x 50 = 2,000. The customer pays 2,500 and nothing remains.'),
        ('uptrendpos-lace-shop-bill-udhaar.webp', 'Thermal bill from a lace shop for a bulk buyer: 8 rolls, 320 gaz, net total 16,640 Rs, received 10,000 and remaining 6,640',
         'Bulk buyer with a balance', '8 rolls = 320 gaz x 52 = 16,640. Received 10,000 and the remaining 6,640 goes to the customer\'s khata.')]
bill = section('utp-bill', 'utp-bill-title', head('Example bills', 'utp-bill-title', 'What a lace shop bill looks like',
               'This is how a bill in gaz looks on a thermal printer: gaz, rate, total, received and remaining. The shop name and logo here are samples. On your bill they are yours.')
               + '      <div class="utp-bills">\n' + ''.join(
                   f'        <figure>\n          <img src="{UP}{i}" width="960" height="1292" loading="lazy" decoding="async" alt="{a}">\n          <figcaption><strong>{h}</strong><span>{p}</span></figcaption>\n        </figure>\n'
                   for i, a, h, p in FIGS) + '      </div>\n      <h3 class="utp-bills-h">Lace, buttons and nalki on one bill</h3>\n'
               + table(['Item', 'Quantity', 'Rate', 'Amount'],
                       [('Shuttle Lace Medium White', '10 gaz', 'Rs&nbsp;70', 'Rs&nbsp;700'), ('Metal Button Golden', '12 pieces', 'Rs&nbsp;15', 'Rs&nbsp;180'), ('Nalki Thread White', '2 pieces', 'Rs&nbsp;30', 'Rs&nbsp;60')],
                       [('Total', '', '', 'Rs 940'), ('Received', '', '', 'Rs 500'), ('Remaining', '', '', 'Rs 440')])
               + '      <p class="utp-note">This is an example with made-up items. The bill also carries your shop name, logo, phone and address, and prints on a thermal receipt or an A4 page.</p>\n')

c = dict(
    key='lc', file='website_lace_v1.html', root='utp-lc', root_id='utp-lace-shop', focus=K,
    secondary=['lace and button shop software', 'tailoring material', 'gaz', 'bukram', 'nalki', 'udhaar'],
    crumb='Lace, Button &amp; Tailoring Material', kicker='For lace, button and tailoring material shops',
    h1='Lace shop POS software <span class="utp-hl">that sells by gaz</span>',
    lead=('UpTrendPos is lace shop POS software for lace, button and tailoring material shops in Pakistan. '
          'Sell lace by gaz, buttons by piece and nalki by box from one screen. '
          'Type 10 gaz or 2.5 gaz and the amount is ready. The bill, the stock and the customer\'s balance are updated together, also without internet.'),
    wa_demo='Hi, I want a free demo of UpTrendPos for my lace and button shop', demo_btn='Free lace shop demo',
    smart_note='Lace, buttons, nalki and bukram · Demo in Urdu or English',
    ticks=['Works offline', 'Windows, Android and web', 'Thermal and A4 bills'],
    hero_img=('uptrendpos-lace-shop-sell-by-gaz.webp', 'Lace shop POS software selling lace by gaz at a counter in Pakistan, with lace rolls, buttons and nalki'),
    ticker_label='Lace shop highlights',
    ticker=['Lace by gaz', 'Also 2.5 or 0.25 gaz', 'Full roll or cut piece', 'Buttons by piece', 'Nalki by box', 'Rate for bulk buyers', 'Balance on the bill', 'Works without internet'],
    jump=[('utp-problems', 'Problems'), ('utp-gaz', 'Sell by gaz'), ('utp-sold', 'Units'), ('utp-bill', 'Example bills'), ('utp-features', 'Features'), ('utp-process', 'How it works'),
          ('utp-reports', 'Reports'), ('utp-faq', 'FAQ')],
    problems=('Common problems lace shop owners face without POS software',
              'A lace shop sells hundreds of small things, and most of them are cut from a roll. The gaz is measured by hand, the total is worked out on a calculator, '
              'and the balance goes into a register. Good lace shop POS software fixes these problems first.',
              [('Every total is worked out by hand', 'One customer takes 2.5 gaz, the next takes 7 gaz, and each lace has its own rate. In a rush the total goes wrong.',
                'Type the gaz. The rate is already saved, so the amount is ready at once.'),
               ('Nobody knows what is left on the roll', 'After a few cuts the roll looks full, but it is not. You find out when a customer needs 12 gaz.',
                'Stock goes down in gaz with every bill, so the screen shows what is left before you cut.'),
               ('Hundreds of laces, hundreds of rates', 'Shuttle, Milky, Cut Dana, Embroidery: only one person in the shop remembers every rate.',
                'Save the type, size, colour, design number and rate once. After that anyone can search and sell it.'),
               ('Buttons bought in packets, sold in pieces', 'A packet comes in, and 12 buttons go out. By the evening the count is a guess.',
                'Tell the system how many pieces are in your packet. Buy by packet, sell by piece, and the stock stays right.'),
               ('The balance is in a register', 'A customer pays a part now and the rest later. The page is lost or both sides remember a different amount.',
                'Every customer has a khata with bills, payments and balance, and you can send it on WhatsApp.'),
               ('Load-shedding stops the counter', 'The internet goes, and customers are standing with lace in their hands.',
                'Our lace shop POS software keeps billing on the Windows and Android apps and syncs when the internet is back.')]),
    usp=dict(id='utp-gaz', eyebrow='Made for lace, button and tailoring material shops', h2='Sell by gaz, by roll or by piece in one lace shop POS software',
             p='Most billing apps only know the piece. A lace shop cuts from a roll, opens packets and gives a lower rate to a bulk buyer. UpTrendPos handles all of it.',
             rows=[('uptrendpos-lace-shop-sell-by-gaz.webp',
                    'Lace shop software on a tablet at the counter: Shuttle, Milky and Cut Dana lace in gaz, metal buttons and nalki in pieces, with lace rolls and buttons beside it',
                    'Part of a gaz or the whole roll, on one bill',
                    'Set lace and bukram to gaz once. At the counter you type 10 gaz, 2.5 gaz or 0.25 gaz, or you pick the full roll. '
                    'You tell the system how many gaz are in the roll, for example 1 roll = 20 gaz, and it does the rest: the amount on the bill and the gaz left in stock. '
                    'A full roll and loose gaz of the same lace can stand on the same bill. Buttons and nalki sell by the piece and come in by the dozen, packet or box. '
                    f'Low stock alerts and the other {INV} tell you what to reorder.',
                    ['Lace and bukram by gaz', 'Full roll and cut piece together', 'Buttons and nalki by piece', 'Stock always shown in gaz or pieces']),
                   ('uptrendpos-lace-shop-fields-khata.webp',
                    'Lace details saved on the phone in lace shop POS software: lace type, size, made in, colour and design number, and a customer khata with the remaining balance',
                    'Save each lace once, then find it in seconds',
                    'Each lace has its own fields: lace type, size, made in, colour and design number. Buttons have type, size and colour, nalki has a shade number, and bukram has a width. '
                    'All fields are optional. Keep the ones you use, hide the rest, and change the lists to your own words. Add the purchase rate and the sale rate, and the item is ready to sell. '
                    f'When a customer pays only a part, the rest goes to his khata, with every bill and payment in one place. See how the {UD} works.',
                    ['Lace type, size, colour and design number', 'Purchase rate and sale rate', 'Search by name or design number', 'Received and remaining on the bill'])]),
    caps=('What you can do with our lace shop POS software',
          'UpTrendPos is complete lace and button shop software for Pakistan, and it works just as well as tailoring material shop software. Billing, stock, udhaar, suppliers and accounts all work together.',
          [('ruler', 'g', 'Sell by gaz', ['10 gaz, 2.5 gaz or 0.25 gaz', 'Full roll or cut piece', 'Amount ready at once']),
           ('box', 'b', 'Open the packet', ['Buy by packet or box', 'Sell by piece', 'You set the packet size']),
           ('search', 'y', 'Find any lace', ['Type, size and colour', 'Design number', 'Scan a barcode']),
           ('book', 't', 'Run the khata', ['Part payment on the bill', 'Balance on the ledger', 'Statement on WhatsApp']),
           ('users', 'n', 'Serve bulk buyers', ['Special price list', 'Lower rate per gaz', 'Udhaar with a limit']),
           ('chart', 'g', 'Know your profit', ['Sales and profit every day', 'Stock value at cost', 'Reports on your phone'])]),
    features=('Lace shop POS software features, in full detail',
              'Here is everything a lace, button and tailoring material shop gets in UpTrendPos. Choose Laces, Buttons &amp; Tailoring Material as your business type, or message us on WhatsApp '
              'and our team sets up gaz, roll sizes and your lace list with you.',
              [('bill', 'g', 'Billing at the counter', ['Search by name or scan a barcode', 'Gaz, roll, piece and packet on one bill', 'Quick bill and calculator',
                                                        'Discount on the bill', 'Hold a bill and serve the next customer', 'Cash, bank or udhaar']),
               ('doc', 'b', 'A clear bill', ['Shop logo, phone and address', 'Gaz, rate and amount on every line', 'Total, received and remaining',
                                             'Thermal receipt, A4 invoice or WhatsApp', 'Bills in Urdu, English or both', 'Bills without the UpTrendPos badge' + plan('Pro+')]),
               ('layers', 'y', 'Lace, buttons and stock', ['Lace fields: type, size, made in, colour, design number', 'Button fields: type, size, colour', 'Nalki shade number and bukram width',
                                                           'Low stock alerts and demand list', 'Damage entries for torn or stained lace', 'Stock audit and adjustment entries']),
               ('cash', 't', 'Customers and udhaar', ['Customer list with phone number', 'Udhaar khata with every bill and payment', 'Udhaar limit per customer',
                                                      'Payment reminders on WhatsApp', 'Statements as PDF, print or WhatsApp', 'Special price lists for bulk buyers']),
               ('truck', 'n', 'Suppliers and purchases', ['Purchase by gaz, roll, dozen, packet or box', 'Purchase order, goods received (GRN) and purchase invoice', 'Supplier ledger and balance due',
                                                          'Average cost updates on its own', 'Returns to the supplier', 'Expenses in your accounts']),
               ('shield', 'b', 'Staff, cash and safety', ['Own login and access for each staff member', 'Cash sessions: open and close the drawer per shift',
                                                          'Staff commission rules and report', 'Profit dashboard' + plan('Pro+'),
                                                          'Barcode labels for rolls and packets' + plan('Pro+'), 'Backup and restore'])],
              '<em class="utp-ptag">Pro+</em> means Pro and Enterprise plans. Everything else is in every plan of our lace shop POS software. '
              '<a class="utp-link" href="https://uptrendpos.com/pos-software-pricing/" data-track="lc_feat_pricing">See what each plan includes</a> or '
              '<a class="utp-link" href="https://uptrendpos.com/pos-software-features/" data-track="lc_feat_all">see all features</a>.'),
    hardware=('Lace shop POS hardware you need',
              'You do not need costly machines. Our lace shop POS software works with common devices from any computer market in Pakistan.',
              ('uptrendpos-lace-shop-pos-hardware.webp', 'Lace shop POS hardware: Windows PC, barcode scanner, receipt printer, owner phone and small Type-C printer'),
              [('pc', 'b', 'Windows PC or laptop', 'For the main counter, purchases and A4 bills for bulk buyers.'),
               ('phone', 'g', 'Android phone or tablet', 'For a small shop, or beside the lace racks where you measure and cut.'),
               ('bill', 't', '80mm receipt printer', 'A thermal printer by USB for counter bills. No ink needed.'),
               ('printer', 'y', 'Small Type-C printer', 'Plugs into the phone with a USB Type-C cable to print receipts.'),
               ('scan', 'n', 'USB barcode scanner', 'Useful when your button packets and nalki boxes have a barcode.'),
               ('tag', 'g', 'Barcode label printer', 'Print labels with name, design number and rate for your rolls.' + plan('Pro+'))],
              'Hi, will my printer and scanner work with UpTrendPos for my lace shop?'),
    setups=('Start small, grow when you are ready',
            'Our lace shop POS software works on a phone, a phone with a small printer, or a full counter PC. All use the same account.',
            [('phone', 'g', 'Phone only', 'For a small lace shop', ['Android phone with the UpTrendPos app', 'Bills on WhatsApp', 'Stock, sales and udhaar']),
             ('printer', 'y', 'Phone and Type-C printer', 'For a shop that needs receipts', ['Everything in phone only', 'Small thermal printer by USB Type-C cable', 'Paper bill with the balance on it']),
             ('pc', 'b', 'Counter PC', 'For big lace and button dealers', ['Windows PC with the UpTrendPos app', 'USB scanner, 80mm printer and A4 printer', 'Owner checks sales on the phone'])]),
    process=('How lace shop POS software works, from roll to profit',
             'This is the full cycle of a lace shop in UpTrendPos lace shop POS software. Each step feeds the next: when you save a bill, the stock, the customer balance and your accounts change on their own.',
             ('uptrendpos-lace-shop-pos-process.webp', 'How lace shop software works: add laces, enter stock in gaz, type the gaz on the bill, print or send it, and see stock, balance and profit'),
             [('Add your items', 'Add laces, buttons, nalki and bukram with their rates, or send us your list and our team helps you load it.'),
              ('Enter your stock', 'Type the gaz and pieces you have today. New rolls and packets come in with the supplier\'s bill.'),
              ('Type the gaz', 'Search the lace, type 2.5 or 10 gaz, add buttons and nalki, and take the payment.'),
              ('Print or send the bill', 'Print a thermal receipt or send it on WhatsApp. It shows received and remaining.'),
              ('See your profit', 'Stock, balances, sales and cost are ready. Check the day report at night.')]),
    offline=('Keep your lace shop billing during load-shedding',
             'A customer with a wedding order cannot wait for the internet. Our lace shop POS software is built offline-first: bills save on your PC or phone and sync when the internet is back.',
             [('Your counter', 'Bills and stock save on the device, even offline'), ('Your account', 'Sales sync when the internet is back'), ('Owner\'s phone', 'Check sales and udhaar from home')],
             'Cash bills, udhaar and qist work offline and sync when the internet is back.'),
    benefits=('Top benefits of UpTrendPos for your lace shop',
              'Lace is a business of small cuts, many designs and part payments. This is what owners get from lace shop POS software made for that.',
              [('No wrong totals', 'The rate is saved and the amount is worked out for you, even for 2.5 gaz.'),
               ('True roll stock', 'You see the gaz left on each lace, so you do not promise what you do not have.'),
               ('Anyone can sell', 'A new helper searches the lace and sells it at the right rate.'),
               ('Bulk rate without a mistake', 'A bulk buyer gets his own price list, and the counter customer pays the normal rate.'),
               ('Balances never lost', 'Every part payment sits on the customer\'s khata with date and bill number.'),
               ('Real profit', 'Purchase rate, sale rate, discounts and expenses come together, so your lace shop POS software shows what you really earn.')]),
    reports=('Reports a lace shop owner checks every day',
             'Our lace shop POS software keeps these reports ready. Check them from the counter or from home, and send any report on WhatsApp.',
             [('Sales and profit today', 'Lace, buttons and material sold, profit and cash in the drawer.'),
              ('Balances to collect', 'What each customer still owes, and how old each amount is.'),
              ('Stock and demand list', 'Gaz left on each lace, buttons and nalki in pieces, and what to reorder.'),
              ('Supplier payables', 'What you owe each lace and button supplier and how old each bill is.')],
             ['Sales history', 'Stock valuation', 'Inventory movements', 'Damage report', 'Dead stock', 'Profit and loss', 'AR aging', 'Cash sessions', 'Day book', 'Customer ledger', 'Monthly closing']),
    duo=('Safety and FBR', 'Safe records and FBR-ready bills',
         'Part payments and udhaar need tight control. Big lace and button dealers may also need FBR invoices. Our lace shop POS software handles both.',
         ('Your records stay safe', ['Each shop\'s data is kept separate from every other shop', 'Staff only see what their login allows', 'Stock audits recorded',
                                     'Audit trail of deletes and changes' + plan('Pro+'), 'Backup and restore for your shop data'], ''),
         ('FBR-ready bills for big dealers', ['FBR invoice number and QR code on each bill' + plan('Pro+'), 'Re 1 FBR POS fee added on its own',
                                             'Each counter with its own FBR details', 'Billing keeps running offline, reported later', 'Not on FBR POS? Keep it off and bill as normal'],
          'See how <a href="https://uptrendpos.com/fbr-pos-integration/" data-page="fbr-pos-integration">FBR POS integration works in UpTrendPos</a>.', 'qr')),
    segments=('Lace shop POS software for every kind of lace and button business',
              'From one small shop in the bazaar to a big dealer who sells full rolls, UpTrendPos lace shop POS software fits the way you sell.',
              [('ruler', 'g', 'Lace shop', 'Shuttle, Milky, Embroidery, Cut Dana and Fancy lace by gaz, each with its own rate.'),
               ('spark', 'y', 'Button shop', 'Simple, metal and fancy buttons by piece, with size and colour saved on each.'),
               ('scissors', 'b', 'Tailoring material shop', 'Nalki, bukram and buttons for tailors, on cash or udhaar.'),
               ('box', 'n', 'Lace wholesaler', 'Full rolls and packets, a special price list and A4 bills.'),
               ('users', 't', 'Supplier to tailors', 'Tailors and boutiques who buy every week, each with a clean khata.'),
               ('branch', 'g', 'Two lace shops', 'Each branch with its own stock, and one owner view of both.')]),
    plans=('Which plan fits your lace shop?', 'Every plan of our lace shop POS software includes selling by gaz and piece, lace and button fields, price lists, udhaar, suppliers and offline billing. '
           'Plans change by branches, users and a few advanced tools.',
           [('Basic', 'One lace shop', 'One branch and up to 3 users. Billing, stock, udhaar, purchases and accounts.'),
            ('Pro', 'A busy lace and button dealer', 'One branch and up to 6 users. Adds profit dashboard, barcode labels, FBR invoices, qist and audit trail.'),
            ('Enterprise', 'Two shops, one owner', 'Up to 2 branches and 9 users, with every module, including staff attendance and salary.')]),
    faq=('Lace shop POS software questions', [
        ('Can I sell lace by gaz?', 'Yes. Type 10 gaz, 2.5 gaz or 0.25 gaz on the bill. The amount and the stock are worked out for you.'),
        ('Can I sell a full roll and also cut pieces of the same lace?', 'Yes. Tell the system how many gaz are in the roll. A full roll and loose gaz can stand on the same bill, and stock drops in gaz.'),
        ('Can I sell buttons by piece and buy them by packet?', 'Yes. You set how many pieces are in one packet, dozen or box. You buy by packet and sell by piece.'),
        ('What do I do first to sell by gaz?', 'Message us on WhatsApp before you add your laces. Our team turns on gaz for your shop, checks that your app is up to date and shows you how to type a roll size. The demo is free.'),
        ('Do I get a ready list of laces?', 'No. Lace names and designs are different in every shop, so you add your own. You can also send us your list, and our team helps you load it with your opening stock.'),
        ('Can a customer pay part now and the rest later?', 'Yes. The bill shows received and remaining, and the balance goes into the customer\'s khata. Send a reminder or a statement on WhatsApp.'),
        ('Can I give a lower rate to a bulk buyer?', 'Yes. Make a special price list for wholesale customers. The counter customer still pays the normal rate.'),
        ('Does it work without internet?', 'Yes. Billing goes on offline on the Windows and Android apps, and the data is sent when the internet is back.'),
        ('Which device and printer do I need?', 'A Windows laptop, an Android phone or tablet, or a browser. A thermal receipt printer is enough for the counter.'),
        ('I also do stitching. Can I use it?', f'We have a separate setup for tailor shops, with sizes and delivery dates. See our {TLR}, or contact us and we will show you what fits your shop.'),
        ('Can my staff use it in Urdu?', 'Yes. The app works in Urdu or English. Change it from the side menu, or on the login screen. Bills can print in Urdu, English or both.'),
        ('How much does lace shop POS software cost?', 'It depends on your plan. There is a 7-day free trial, and after that you pay monthly or yearly. See all prices on our <a href="https://uptrendpos.com/pos-software-pricing/">pricing page</a>.')]),
    related=[('tailor-shop-pos-software', 'Tailor Shop &amp; Boutique'), ('clothing-store-pos-software', 'Clothing &amp; Garments'),
             ('undergarments-shop-pos-software', 'Undergarments &amp; Hosiery'), ('artificial-jewellery-shop-pos-software', 'Artificial Jewellery')],
    final=('Try UpTrendPos in your lace shop for 7 days',
           'Add your first laces and buttons today and make your first bill in gaz, or message us and we will set it up with you. Simple lace shop POS software for Pakistani lace, button and tailoring material shops.'),
    custom=dict(sold=sold, bill=bill),
    order=['problems', 'usp', 'sold', 'bill', 'caps', 'feats', 'hwsec', 'setups', 'proc', 'offline', 'bens', 'reps', 'duo', 'segs', 'plans', 'faq', 'rel'],
)
render(c)
