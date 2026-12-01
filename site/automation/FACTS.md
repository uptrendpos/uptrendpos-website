# UpTrendPos website facts for the daily automation (source of truth)

Write ONLY what is on this list or in the queue entry's `specials`. If a feature is not here, leave it out or tag it `soon()` (grey "Coming soon"). Never guess.

## Every business type gets (built, every plan unless tagged)
- Billing: scan barcode (USB scanner or phone camera), search by name, quick bill and calculator, hold a bill, discount on the bill, cash / bank / udhaar.
- Thermal receipt (80mm, or small Type-C printer plugged into the phone) or A4 invoice with logo; bill on WhatsApp as picture or PDF.
- Returns and bill edits keep the same invoice number.
- Units (UOM): carton / box / pack / piece / kg / gram / meter / litre on one bill, stock always in the selling unit.
- Variant generator: two dimensions (e.g. size x colour, shade x size, model x colour) make all items in one go, each with its own stock and price.
- Categories and brands; add your own products. Ready catalog: use the queue entry's `catalog` value (Abdul, 30 Oct 2026). If it is a count (e.g. "300+"), say "<count> <trade> products already loaded: search, tick and add the ones you sell, then set your own stock and price" and follow the catalog wording pattern of site/build_cosmetics.py / build_mobile.py (counts under 150 = one line only, never in the H1, title or hero). If it is 0, say "your shop starts with an empty list, you add only what you sell". Any shop can also add products from the full UpTrendPos catalog of 38,000+ products by name or category (live; total confirmed by Abdul 30 Oct 2026, more coming). Never write a higher total.
- Batch number and expiry date on purchase; expiring/expired alerts; batch-wise stock and expiry report (only where it fits the trade).
- Low stock alerts; demand list (what to reorder).
- Inventory movements: damage, sample, adjustment, stock audit.
- Purchases: purchase order, goods received (GRN), purchase invoice; supplier ledger and balance due; average cost updates on its own; returns to supplier; A4 print of PO/GRN.
- A4 quotation with logo, send on WhatsApp, convert to a sale in one tap.
- Customers: list with phone, udhaar khata, payments on the ledger, statements as PDF / print / WhatsApp.
- Staff: own login and access per staff member; cash sessions (open/close drawer per shift); cashier records.
- Accounts: double-entry accounts and reports, expenses, profit and loss, trial balance, day book, monthly closing, stock valuation, AR aging.
- Offline-first: Windows and Android keep billing without internet and sync later. Say: "Cash bills work offline. Udhaar (and qist) need internet, so every device shows the same balance."
- Backup and restore; each shop's data kept separate.
- Windows, Android and web (live.uptrendpos.com). 7-day free trial.
- Free trial (Abdul, 27 Nov 2026): 7 days, no fee. In the trial the shop can pick any of the 3 plans (Basic, Pro or Enterprise) and it runs free for 7 days. After 7 days the shop buys a plan to keep using UpTrendPos (the plan it tried or any other, monthly or yearly). The trial itself has no fee.
- Setup fee (Abdul, 30 Nov 2026, replaces 27 Nov): paid plans have a one-time setup and training fee, non-refundable once paid. Pages MAY say the fee exists ("A one-time setup and training fee applies to paid plans. Contact us for the amount."), but NEVER an amount. Industry pages: do not mention it.
- One-time license (Abdul, 30 Nov 2026): Basic, Pro and Enterprise are also sold as a one-time license (same limits). Price on request only (WhatsApp or call). First year of backup, updates and support included; from the second year a yearly support charge (amount never on the site). Software is never locked; without support it keeps billing, stock, reports and Excel export, while cloud backup, updates/new FBR rules, online sync/web app and free support stop. Rules: /one-time-license-terms/ (no data-loss guarantee, liability capped at the license amount, refund within 30 days minus 20%). Visit charges exist; amounts never on the site.
- Phone (Abdul, 27 Nov 2026): main number 0319 2223292 (call and WhatsApp, always first); second number 0315 1777384 is shown next to it wherever the main number is shown (tel:+923151777384). WhatsApp buttons use the main number.

## Business-type facts added 1 Dec 2026 (Abdul)
- Restaurants, Fast Food & Bakery (live page /industries/restaurant-pos-software/, built by hand 1 Dec 2026): interim setup before the S28 food sprint. Live: table number on dine-in orders, kitchen order slip (KOT) for the cook, menu fields per group (item type, spice level, veg / non-veg, serving size, prep time; pizza size / crust; burgers / patty; BBQ, karahi & handi portion; pasta; bakery cake weight / flavour / egg-free; desserts; coffee & cafe cup size / milk / shots; beverages; deals & combos items + serves; halal and allergens; raw material / kitchen stock), quotations, UOM, variant generator, thermal 80mm default. Coming soon only: kitchen display screen, floor plan / table status, recipe-based raw stock deduction, phone delivery with riders, online / aggregator orders, reservations, PRA / SRB links. Never claim PRA e-IMS or SRB integration.
- Coal Yard (Abdul, 30 Nov 2026; CF-18 fields): sells coal by the ton. Units Ton, Maund, Kg, Gram, Bag, Truck, Trolley, Piece (stock kept in the base weight, shown in ton). Daily Weight Book in the business pack (see "Daily Weight Book" below). Fields: Coal Item (item type, coal rank, origin, size, sold by), Quality / Lab Test (GCV kcal/kg, GCV basis, ash %, total moisture %, sulphur %, volatile matter %, fixed carbon %, lab report no), Supply & Lot (lot / shipment no, vessel / ship name, mine / source, port / route, GD / import doc no), Use & Packing (bag weight kg, packing, best for), Supplier / Importer. Expiry and batch OFF. Coming soon only: weighbridge ticket per truck (gross / tare / net), moisture deduction, freight.
- Carpet, Rug & Flooring (Abdul, 1 Dec 2026): sell by square foot or metre (roll cut, wall-to-wall), sizes and designs as variants (variant generator), quotations first (measure the room, send the quote, convert to a sale), fitting charge added on the bill as a service line. Write "fitting charge", never "installation charge".

## Plan tags (use `plan('Pro+')` exactly)
- Pro+ (Pro and Enterprise): FBR invoice number + QR code (Re 1 POS fee added on its own, each counter its own FBR details), barcode label printing, customer installments (qist) incl. guarantor, profit dashboard, audit trail rules and report, bills without the UpTrendPos badge.
- Enterprise only: staff attendance and salary (payroll), salary structure / leave / salary sheet, promotions, deals and bundles, sales orders, salesman on each sale, product photos, import from Excel, tax engine (more than one rate), premium reports, fixed assets.
- Every plan (app plan lists, 2 Dec 2026): billing, returns, udhaar, stock, PO/GRN, double-entry accounts, expenses, reports, price lists and offers with dates, notes, staff commission rules + report (NO plan tag any more), bill design / premium styles, user management, backup and restore. Pro adds: FBR, barcode and labels, installments, profit dashboard (analytics/P&L), audit trail + security log, white-label bills, bill share links.
- Full feature list with plan and business use: site/core/build_features.py (page /pos-software-features/). Link to it when a page mentions 'all features'.
- Daily Weight Book (Abdul, 2 Dec 2026): one screen per day with kg bought, sold, left and lost, with the day's profit; Stock in (buy), Sell (POS), Orders, Close the day. Works for products with 'Sell by weight / measure' ON. Used by chicken / meat shops and by dealers who buy wheat, rice or other grain from farmers and sell it on (and coal yards). Weighing-scale barcodes (labels with weight or price) are in App settings.
- Other live tools (drawer, 2 Dec 2026): quick product buttons (up to 20), F-key shortcuts, discount limits (% and Rs per bill), approvals, WhatsApp payment reminders, customer CRM (WhatsApp offers, import/export), stock transfers between branches, stock mismatches (offline counters that oversold), dead stock 30/60/90/180 days, peak-hours report, Report Center 16 reports Excel/PDF, monthly closing, owner overview, cash counter shifts, cash & cheques, budgets / recurring vouchers / bank matching, security log (Pro+), alerts with morning briefing, devices log-out, dark mode, customize side menu. Never mention ledger self-check tools (Books Check, Sales Voucher Check).
- Plan names (Abdul, 30 Nov 2026; renamed from Premium/Enterprise/Custom; never write Premium or Custom as a plan): Basic = 1 branch, up to 3 users (Rs 1,000/month). Pro = 1 branch, up to 6 users (Rs 2,000). Enterprise = up to 2 branches, 9 users (Rs 5,000). Prices only on the pricing page (never in industry pages).

## Coming soon (only with `soon()`)
Season sale offers / promotions, loyalty points, special price lists per customer group, stock transfer between branches, salon/service booking, repair job cards, registration/documents tracking, second serial per unit, buy-back / trade-in, delivery scheduling.

## Never write
- Any fee AMOUNT besides plan prices (setup/training fee, one-time license price, yearly support charge, visit charges) anywhere on the site. Saying a setup fee exists with "contact us for the amount" is allowed on pricing and terms (Abdul, 30 Nov 2026).
- "Free plan", "free forever", "unlimited offline", "certified", "FBR approved", "licensed integrator", "Pakistan's first / No. 1", customer counts, iOS app.
- Competitor names (ElOERP, Sada Hisab, any other) or comparisons by name. AGR / AGR Soft.
- Real product brand names in copy or mockups (use generic names). Health claims. Anything that targets minors.
- Serial tracking / warranty lookup for a type unless its queue `specials` says so (only electronics, solar, mobile, vehicle have them).

## Style
- Very simple English for Pakistani shop owners, short sentences, "you / your shop", Rs for money, Pakistani examples (udhaar, khata, qist, kiryana, Eid rush, load-shedding).
- Brand always "UpTrendPos".
- Template v3 (industry.py): problems (6, pain -> fix), usp (2 rows with images), caps (6), features (6 groups), hardware (6), setups (3), process (5 steps + one line that says what changes on its own), offline, benefits (6), reports (4 + chips), duo (safety + FBR), segments (6), plans (3), faq (11), related (4 live/registry slugs), final.
- Focus keyword density 0.80-0.95%, 2,500-3,000 words, keyword in H1, lead, first image ALT, title (<=60) and description (120-160).
- Design record (30 Oct 2026): social/docs/HANDOFF_Website_Catalog_Counts_and_Post_Design_30Oct2026.md is part of the website design record (counts table + palette + wording). Until the Site Kit ships its new components, daily pages keep template v3; use only the wording rules from it.
- Images: 4 per page, names `uptrendpos-<trade>-<topic>.webp`, never ending in `-<digits>`; built from the helpers in hw/gen_shoes_vehicle.py, hw/gen_electrical_baby.py, hw/gen_fashion_beauty.py (variant_tablet, unit_tablet, phone_list, phone_kv, counter_monitor, five_steps, hardware_scene). Pakistani names, Rs amounts that add up, no brands.
- Hero: `stage_items` = 6 x [problem, icon, colour, fix title, fix line, short label]; icons from: box clock wa bolt book qr search pill cal shield scissors ruler doc sync check star pin users layers store offline printer phone chart scan tv globe bell gem spark sun tag; colours b g y t.
