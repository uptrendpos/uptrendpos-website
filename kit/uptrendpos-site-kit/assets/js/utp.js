/* UpTrendPos Site Kit 1.2 - front-end script (header, hero stages, page tools, tracking) */
(function () {
  'use strict';

  var CFG = window.UTPK || {};
  var LIVE = CFG.live || [];
  var L = CFG.links || {};
  var MOTION = CFG.motion !== false;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function ready(fn) {
    if (document.readyState !== 'loading') fn();
    else document.addEventListener('DOMContentLoaded', fn);
  }
  function push(o) { window.dataLayer = window.dataLayer || []; window.dataLayer.push(o); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ================= Icons for the hero stages ================= */
  var I = {
    box: '<path d="M21 8l-9-5-9 5 9 5 9-5z"/><path d="M3 8v8l9 5 9-5V8M12 13v8"/>',
    clock: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    wa: '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.8 2.3.9 2.5c.1.2 1.6 2.5 4 3.5 1.5.6 2 .7 2.8.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/>',
    bolt: '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    book: '<path d="M4 4h11a3 3 0 0 1 3 3v13H7a3 3 0 0 1-3-3z"/><path d="M8 8h6M8 12h6"/>',
    qr: '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h3v3h-3zM20 14v6h-3"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.5-4.5"/>',
    pill: '<rect x="3" y="8.5" width="18" height="7" rx="3.5" transform="rotate(-45 12 12)"/><path d="M9.5 9.5l5 5"/>',
    cal: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    shield: '<path d="M12 3l7.5 3v5.5c0 4.5-3.2 8.2-7.5 9.5-4.3-1.3-7.5-5-7.5-9.5V6z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/>',
    scissors: '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.1 8.1L20 20M8.1 15.9L20 4"/>',
    ruler: '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    doc: '<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h6"/>',
    sync: '<path d="M19.5 8A8 8 0 0 0 5 7.5M4.5 16a8 8 0 0 0 14.5.5"/><path d="M19.5 3.5V8H15M4.5 20.5V16H9"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    star: '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    pin: '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17.5" cy="9" r="2.5"/><path d="M16 14.2a5 5 0 0 1 5.5 5.8"/>',
    layers: '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    store: '<path d="M3 9l2-5h14l2 5"/><path d="M3 9h18v11H3zM9 20v-6h6v6"/>',
    offline: '<path d="M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0"/><path d="M3 3l18 18"/>',
    printer: '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
    phone: '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    scan: '<path d="M3 7V4h3M21 7V4h-3M3 17v3h3M21 17v3h-3M7 8v8M10 8v8M13 8v8M16 8v8"/>',
    tv: '<rect x="2" y="5" width="20" height="13" rx="2"/><path d="M8 21h8M12 18v3"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.6 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.6-3.8-9S9.5 5.5 12 3z"/>',
    bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    gem: '<path d="M6 3h12l3 6-9 12L3 9z"/><path d="M3 9h18M9 3l3 6 3-6"/>',
    spark: '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/>',
    tag: '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'
  };
  function ic(k, s) {
    return '<svg width="' + (s || 18) + '" height="' + (s || 18) + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (I[k] || I.check) + '</svg>';
  }

  /* ================= Hero stage: "UpTrendPos atom" =================
     Each page shows 6 market gaps. One gap = [problem, icon, colour, solution title, solution line].
     The 6 icons ride the 3 orbits as electrons; the gap cards take turns (2 on screen at most). */
  var C = { b: '#2F7BD9', g: '#22c55e', y: '#FAE814', t: '#2FA9B0' };
  var P = {
    home: [['Typing thousands of products by hand', 'pill', 'b', 'Ready catalogs, one click', '17,000+ medicines, 5,500+ beauty, 1,100+ electronics', 'Ready catalogs'],
      ['No printer at a small counter', 'printer', 'g', 'Print from your phone', 'Thermal printer by USB Type-C cable', 'Phone printing'],
      ['Paper bills get lost', 'wa', 'y', 'WhatsApp invoices', 'With your e-signature and invoice style', 'WhatsApp bills'],
      ['Light or internet goes off', 'offline', 'b', 'Billing keeps working offline', 'Saved on the device, synced later', 'Works offline'],
      ['Qist written in a diary', 'cal', 'g', 'Installments with receipts', 'A receipt for every payment, a certificate at the end', 'Qist receipts'],
      ['Staff change stock without asking', 'shield', 'y', 'Manager PIN approvals', 'Stock reversals need the manager PIN', 'Manager PIN']],
    grocery: [['Typing every item by hand', 'box', 'b', '7,000+ products ready', 'Search, tick and add to your shop', '7,000+ products'],
      ['Carton, pack and piece prices', 'layers', 'g', 'Loose and pack sale', 'Carton, pack, piece or kg on one bill', 'Loose + pack'],
      ['Udhaar written in a register', 'book', 'y', 'Udhaar khata', 'Every credit sale in the customer ledger', 'Udhaar khata'],
      ['No printer at the counter', 'printer', 'b', 'Print from your phone', 'Small thermal printer by Type-C cable', 'Phone printing'],
      ['Stock runs out without warning', 'box', 'g', 'Low stock + demand list', 'Know what to reorder in time', 'Low stock alerts'],
      ['No barcode scanner', 'scan', 'y', 'Phone camera scanner', 'Scan barcodes inside the app', 'Camera scanner']],
    pharmacy: [['Weeks of typing medicine names', 'pill', 'b', '17,000+ medicines loaded', 'Search, tick and add in one go', '17,000+ medicines'],
      ['Customer asks for a salt, not a brand', 'search', 'g', 'Salt search', 'Every brand of the same salt', 'Salt search'],
      ['Expired stock found too late', 'clock', 'y', 'Batch and expiry alerts', 'Sell or return before the date', 'Expiry alerts'],
      ['Rx medicine sold without a check', 'shield', 'b', 'Rx and controlled checks', 'A prescription tick on the bill', 'Rx checks'],
      ['Hunting for the right shelf', 'layers', 'g', 'Rack and shelf number', 'Set once on the GRN, shown at sale', 'Rack and shelf'],
      ['FBR rules for big pharmacies', 'qr', 'y', 'FBR invoice + QR code', 'On the Pro and Enterprise plans', 'FBR + QR code']],
    tailor: [['Sizes lost in an old register', 'ruler', 'b', 'Sizes by customer ID', 'Old register numbers work as the ID', 'Sizes by ID'],
      ['Who is cutting, who is stitching?', 'scissors', 'g', 'Order status', 'Booked, cutting, stitching, ready, delivered', 'Order status'],
      ['Workshop gets the wrong size', 'doc', 'y', 'Workshop size slip', 'Thermal, A4 or WhatsApp slip', 'Size slip'],
      ['Advance and balance mixed up', 'book', 'b', 'Advance and balance', 'Collect the rest at delivery', 'Advance + balance'],
      ['Forgotten delivery dates', 'cal', 'g', 'Delivery dates', 'Every order with its own date', 'Delivery dates'],
      ['Customers keep calling for updates', 'wa', 'y', 'Slip on WhatsApp', 'Send the order slip in one tap', 'WhatsApp slip']],
    mobile: [['Hours typing phone models', 'phone', 'b', '700+ products ready', 'Phones, accessories and computers', '700+ products'],
      ['Which IMEI did we sell?', 'qr', 'g', 'IMEI from purchase to sale', 'Saved on the GRN, picked at sale', 'IMEI tracking'],
      ['Warranty claims without proof', 'shield', 'y', 'Warranty lookup', 'Find the bill by IMEI or serial', 'Warranty lookup'],
      ['Qist written in a diary', 'cal', 'b', 'Qist plans', 'Advance, monthly dues and receipts', 'Qist plans'],
      ['No printer at the counter', 'printer', 'g', 'Print from your phone', 'Thermal printer by Type-C cable', 'Phone printing'],
      ['Paper bills get lost', 'wa', 'y', 'WhatsApp invoices', 'Bill as a picture or PDF', 'WhatsApp bills']],
    solar: [['Days typing panels and inverters', 'sun', 'b', '1,100+ products ready', 'Panels, inverters, batteries, wire', '1,100+ products'],
      ['Which inverter did we sell him?', 'qr', 'g', 'Serial on every unit', 'From purchase to sale', 'Serial numbers'],
      ['Quotes on paper get lost', 'doc', 'y', 'A4 quotations', 'Send on WhatsApp, convert to a sale', 'A4 quotations'],
      ['Warranty claims without proof', 'shield', 'b', 'Warranty lookup', 'Bill, customer and date by serial', 'Warranty lookup'],
      ['Systems sold on a diary', 'cal', 'g', 'Solar on qist', 'Advance, markup and monthly dues', 'Solar on qist'],
      ['Wire stock never matches', 'layers', 'y', 'Wire by the meter', 'Sell any length on the bill', 'Wire by meter']],
    electronics: [['Typing every appliance model', 'tv', 'b', '1,100+ products ready', 'Electronics, appliances and CCTV', '1,100+ products'],
      ['Serial numbers on paper', 'qr', 'g', 'Serial tracking', 'From purchase to sale', 'Serial tracking'],
      ['Warranty fights at the counter', 'shield', 'y', 'Warranty lookup', 'Proof in seconds', 'Warranty lookup'],
      ['CCTV kits quoted on paper', 'doc', 'b', 'CCTV quotations', 'A4 quote, convert to a sale', 'CCTV quotes'],
      ['AC and fridge on qist', 'cal', 'g', 'Qist plans', 'Every due date tracked', 'Qist plans'],
      ['Light goes off at rush time', 'offline', 'y', 'Billing keeps working offline', 'Synced when back online', 'Works offline']],
    clothing: [['Typing every design by hand', 'box', 'g', '950+ products ready', 'Search, tick, add, set your price', '950+ products'],
      ['Which size is left?', 'layers', 'b', 'Stock per size and colour', 'Own stock for every size', 'Size stock'],
      ['Typing one design 12 times', 'box', 'g', 'Variant generator', 'Colour x size in one go', 'Variants'],
      ['Prices written by hand', 'tag', 'y', 'Barcode tags', 'Size and price on the tag', 'Barcode tags'],
      ['Exchanges spoil the stock', 'sync', 'b', 'Exchange on the same bill', 'Stock fixed on its own', 'Easy exchange'],
      ['Long queues in the Eid rush', 'scan', 'y', 'Scan and bill fast', 'Hold bills, add counters', 'Fast billing']],
    cosmetics: [['Weeks of typing products', 'spark', 'b', '5,500+ products ready', 'Makeup, skin and hair care', '5,500+ products'],
      ['Expired creams on the shelf', 'clock', 'g', 'Batch and expiry alerts', 'Sell first or return', 'Expiry alerts'],
      ['Which shade is left?', 'layers', 'y', 'Stock for every shade', 'Low stock and demand list', 'Shade stock'],
      ['Testers vanish from stock', 'box', 'b', 'Sample and damage entries', 'Stock and cost stay right', 'Testers'],
      ['Wrong price at the counter', 'scan', 'g', 'Barcode billing', 'Fixed price on every bill', 'Barcode billing'],
      ['Udhaar kept in a diary', 'book', 'y', 'Udhaar khata', 'Statement on WhatsApp', 'Udhaar khata']],
    shoes: [['Typing every shoe by hand', 'box', 'g', '200+ products ready', 'Search, tick, add, set your price', '200+ products'],
      ['Ten boxes opened for one size', 'box', 'b', 'Pairs for every size', 'Know in seconds if a 42 is there', 'Size stock'],
      ['Typing size by size', 'layers', 'g', 'Variant generator', 'Colour x size in one go', 'Variants'],
      ['Prices written on the box', 'tag', 'y', 'Box labels', 'Barcode, size and price', 'Box labels'],
      ['Size swaps spoil the count', 'sync', 'b', 'Swap on the same bill', 'Stock fixed on its own', 'Size swap'],
      ['Rush when schools open', 'scan', 'y', 'Scan and bill fast', 'Hold bills, add counters', 'Fast billing']],
    vehicle: [['Which chassis did we sell?', 'qr', 'b', 'Chassis on every unit', 'From purchase to sale', 'Chassis no.'],
      ['Qist kept in a diary', 'cal', 'g', 'Qist with a guarantor', 'Advance, monthly dues, guarantor', 'Qist plans'],
      ['Warranty claims without proof', 'shield', 'y', 'Warranty lookup', 'Bill and date by chassis', 'Warranty lookup'],
      ['Models and colours mixed up', 'layers', 'b', 'Model year x colour', 'Own units for each', 'Variants'],
      ['Quotes lost on paper', 'doc', 'g', 'A4 quotations', 'Send on WhatsApp, convert to a sale', 'A4 quotes'],
      ['Cash short after a big day', 'users', 'y', 'Cash sessions', 'Who sold and who took cash', 'Cash control']],
    electrical: [['Wire stock never matches', 'bolt', 'b', 'Wire by the meter', 'Buy by coil, sell by meter', 'Wire by meter'],
      ['Open boxes, lost pieces', 'box', 'g', 'Box to piece', 'Sell one or the full box', 'Box to piece'],
      ['Quotes lost on paper', 'doc', 'y', 'A4 quotes', 'Send on WhatsApp, convert to a sale', 'A4 quotes'],
      ['Electricians\' udhaar in a diary', 'book', 'b', 'Udhaar khata', 'Statement on WhatsApp', 'Udhaar khata'],
      ['Fused bulbs never counted', 'shield', 'g', 'Damage entries', 'Stock and cost stay right', 'Damage'],
      ['Many models of one LED', 'layers', 'y', 'Watt x colour', 'Own stock for each model', 'LED models']],
    baby: [['Typing every item by hand', 'box', 'g', '350+ products ready', 'Search, tick, add, set your price', '350+ products'],
      ['Loose pieces never counted', 'box', 'b', 'Pack or piece', 'Stock kept in pieces', 'Pack or piece'],
      ['The right size is out', 'layers', 'g', 'Stock for every size', 'Newborn to XL', 'Diaper sizes'],
      ['Expired baby food', 'clock', 'y', 'Batch and expiry alerts', 'Sell first or return', 'Expiry alerts'],
      ['Wrong price at the counter', 'scan', 'b', 'Barcode billing', 'Fixed price on every bill', 'Barcode billing'],
      ['Regular mothers on credit', 'book', 'y', 'Udhaar khata', 'Statement on WhatsApp', 'Udhaar khata']],
    fbr: [['Fines for bills without FBR', 'qr', 'b', 'FBR invoice number', 'Printed on every bill', 'FBR invoice no.'],
      ['Buyers cannot check the bill', 'search', 'g', 'QR code to verify', 'The buyer scans it to check', 'QR to verify'],
      ['Forgetting the Re 1 fee', 'bolt', 'y', 'Re 1 POS fee added', 'On its own, on every bill', 'Re 1 POS fee'],
      ['Going live without testing', 'shield', 'b', 'Sandbox mode', 'Test bills before production', 'Sandbox mode'],
      ['Two counters, one setup', 'store', 'g', 'Own POS ID per counter', 'Separate FBR details for each', 'POS ID per counter'],
      ['Who changed the bill?', 'doc', 'y', 'Audit trail', 'Deletes and changes logged', 'Audit trail']],
    pricing: [['Paying before you try', 'check', 'b', '7-day free trial', 'Test every feature first', '7-day trial'],
      ['Limits on bills', 'doc', 'g', 'Unlimited invoices', 'On every plan', 'Unlimited bills'],
      ['Stuck on a small plan', 'layers', 'y', 'Move up any time', 'Your data stays the same', 'Move up any time'],
      ['Staff commission done by hand', 'users', 'b', 'Staff commission', 'In every plan', 'Staff commission'],
      ['Second shop, second software', 'store', 'g', 'Up to 2 branches', 'Own stock and prices for each', 'Up to 2 branches'],
      ['Paying for every update', 'star', 'y', 'Free updates', 'New features on every plan', 'Free updates']],
    downloads: [['Stuck on one computer', 'store', 'b', 'Windows app', 'Full counter with scanner and printer', 'Windows app'],
      ['Owner away from the shop', 'phone', 'g', 'Android app', 'Sell and check sales on the phone', 'Android app'],
      ['No install allowed', 'globe', 'y', 'Web app', 'live.uptrendpos.com in any browser', 'Web app'],
      ['Internet drops all day', 'offline', 'b', 'Works offline', 'Bills save on the device', 'Works offline'],
      ['Data different on each device', 'sync', 'g', 'Auto sync', 'One account everywhere', 'Auto sync'],
      ['No barcode scanner', 'scan', 'y', 'Phone camera scanner', 'Scan barcodes inside the app', 'Camera scanner']],
    about: [['Foreign software, foreign rules', 'pin', 'b', 'Built in Sahiwal', 'For how Pakistani shops work', 'Made in Sahiwal'],
      ['No one to call for help', 'wa', 'g', 'Help in Urdu and English', 'WhatsApp, phone, email and tickets', 'Urdu + English'],
      ['One app does not fit every shop', 'layers', 'y', '30+ business types', 'Ready fields, units and catalogs', '30+ business types'],
      ['Paying for every update', 'star', 'b', 'Free updates', 'New features on every plan', 'Free updates'],
      ['Missing important events', 'bell', 'g', 'In-app notifications', 'For owner, staff, customers and vendors', 'Notifications'],
      ['Profit is a guess', 'chart', 'y', 'Double-entry accounts', 'Trial balance and profit and loss', 'Real accounts']],
    hub: [['Pharmacy and medical store', 'pill', 'b', '17,000+ medicines ready', 'Batch, expiry and salt search', 'Pharmacy'],
      ['Beauty and cosmetics', 'spark', 'g', '5,500+ beauty items ready', 'Add to your shop in one click', 'Beauty'],
      ['Electronics, solar and CCTV', 'sun', 'y', '1,100+ products ready', 'Serials and warranty lookup', 'Electronics + solar'],
      ['Mobile and computer shop', 'phone', 'b', '700+ products ready', 'IMEI from purchase to sale', 'Mobile shop'],
      ['Tailoring and boutique', 'scissors', 'g', 'Sizes by customer ID', 'Orders and delivery dates', 'Tailor shop'],
      ['Jewellery and more', 'gem', 'y', 'Tools for your trade', 'Gold rate, warranty, variants and more', 'Jewellery']],
    contact: [['Not sure which plan fits', 'wa', 'b', 'Free demo on WhatsApp', 'Made for your shop type', 'WhatsApp demo'],
      ['Staff prefer Urdu', 'users', 'g', 'Urdu or English', 'We talk the way you like', 'Urdu or English'],
      ['Setup feels hard', 'check', 'y', 'Setup help', 'Products, printer and staff training', 'Setup help'],
      ['Far from Sahiwal', 'pin', 'b', 'Help in every city', 'WhatsApp, phone and email', 'Every city'],
      ['An issue after you buy', 'doc', 'g', 'Support tickets', 'Raise a ticket inside the app', 'Support tickets'],
      ['Busy all day at the shop', 'clock', 'y', 'Mon to Sat, 10 to 7', 'Pakistan time', 'Mon to Sat']]
  };

  /* Where the plugin images live (the nucleus logo). */
  var IMG = CFG.img || (function () {
    var sc = document.currentScript && document.currentScript.src;
    return sc ? sc.replace(/js\/utp\.js.*$/, 'img/') : '';
  })();

  /* 1.2 stage: a white UpTrendPos nucleus, 6 floating tool nodes around it with flowing data lines,
     and one small "problem -> fix" card at a time. The active node lights up with its card. */
  function buildStage(el) {
    var key = el.getAttribute('data-stage') || 'home';
    var gaps = P[key];
    if (!gaps) { // 1.5: a new business type carries its own 6 items in the page code (no plugin update needed)
      try { gaps = JSON.parse(el.getAttribute('data-stage-items') || 'null'); } catch (e) { gaps = null; }
    }
    if (!gaps || !gaps.length) gaps = P.home;
    var compact = el.clientWidth && el.clientWidth < 460;
    if (compact) el.classList.add('is-compact');
    var cs = getComputedStyle(el);
    var cw = parseFloat(cs.getPropertyValue('--cw')) || 560, ch = parseFloat(cs.getPropertyValue('--ch')) || 540;
    var R = parseFloat(cs.getPropertyValue('--R')) || 196;
    var cx = cw / 2, cy = parseFloat(cs.getPropertyValue('--cy')) || ch / 2;
    var h = '<div class="at-canvas" aria-hidden="true"><span class="at-glow"></span><span class="at-dust">';
    for (var d = 0; d < 22; d++) {
      var x = (d * 37 % 97) + 1.5, y = (d * 53 % 91) + 4;
      h += '<i style="left:' + x + '%;top:' + y + '%;animation-delay:' + ((d * 0.71) % 5).toFixed(2) + 's"></i>';
    }
    h += '</span><span class="at-ring r1"></span><span class="at-ring r3"></span><div class="at-spin"><span class="at-ring r2"></span>';
    h += '<svg class="at-lines" width="' + cw + '" height="' + ch + '" viewBox="0 0 ' + cw + ' ' + ch + '">';
    var nodes = '';
    gaps.forEach(function (gp, i) {
      var ang = -90 + i * 60, rad = ang * Math.PI / 180;
      var nx = (cx + R * Math.cos(rad)).toFixed(1), ny = (cy + R * Math.sin(rad)).toFixed(1);
      h += '<line class="at-line" data-i="' + i + '" x1="' + cx + '" y1="' + cy + '" x2="' + nx + '" y2="' + ny + '" style="--c:' + C[gp[2]] + '"/>';
      nodes += '<span class="at-node ' + gp[2] + '" data-i="' + i + '" style="left:' + nx + 'px;top:' + ny + 'px;--i:' + i + ';--c:' + C[gp[2]] + '"><span class="at-node-in">'
        + '<span class="at-dot">' + ic(gp[1], 22) + '</span><span class="at-lab">' + esc(gp[5] || gp[3]) + '</span></span></span>';
    });
    h += '</svg>' + nodes + '</div>';
    h += '<span class="at-wave"></span><span class="at-wave w2"></span>';
    h += '<div class="at-nuc"><span class="at-nuc-ring"></span><span class="at-nuc-in">'
      + (IMG ? '<img src="' + IMG + 'logo-stacked.svg" width="1816" height="1370" alt="" decoding="async">' : '<b>UpTrend POS</b>') + '</span></div>';
    gaps.forEach(function (gp, i) {
      h += '<div class="at-card ' + (i % 2 ? 'b' : 'a') + '" data-i="' + i + '"><p class="q">' + esc(gp[0]) + '</p><div class="a2"><span class="ic' + (gp[2] === 'y' ? ' y' : '') + '" style="--c:' + C[gp[2]] + '">' + ic(gp[1], 16) + '</span><span><strong>' + esc(gp[3]) + '</strong><small>' + esc(gp[4]) + '</small></span></div></div>';
    });
    h += '</div>';
    el.innerHTML = h;
    function fit() {
      el.style.setProperty('--s', (el.clientWidth / cw).toFixed(4));
    }
    fit();
    if (window.ResizeObserver) new ResizeObserver(fit).observe(el);
    else window.addEventListener('resize', fit);

    var parts = el.querySelectorAll('.at-node,.at-line,.at-card');
    var cur = -1;
    function show(i) {
      cur = i;
      parts.forEach(function (n) { n.classList.toggle('on', +n.getAttribute('data-i') === i); });
    }
    show(0);
    var still = reduce || !MOTION;
    if (still) { el.classList.add('is-still'); return; }
    var timer = null, visible = true;
    function play() { if (!timer && visible) timer = setInterval(function () { show((cur + 1) % gaps.length); }, 3600); }
    function stop() { clearInterval(timer); timer = null; }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (l) {
        visible = l[0].isIntersecting;
        el.classList.toggle('is-paused', !visible);
        if (visible) play(); else stop();
      }).observe(el);
    }
    document.addEventListener('visibilitychange', function () { if (document.hidden) stop(); else play(); });
    play();
  }

  ready(function () {
    var body = document.body;
    var inEditor = body.classList.contains('elementor-editor-active') || /elementor-preview/.test(location.search);

    /* ================= Header ================= */
    var nav = document.getElementById('utp-nav');
    if (nav) {
      var isStatic = nav.classList.contains('is-static');
      var onScroll = function () { if (!isStatic) nav.classList.toggle('is-solid', window.scrollY > 12); };
      onScroll();
      window.addEventListener('scroll', onScroll, { passive: true });

      var mBtn = nav.querySelector('.utn-mbtn');
      var mega = mBtn && document.getElementById(mBtn.getAttribute('aria-controls'));
      var setMega = function (open) {
        if (!mega) return;
        mega.classList.toggle('is-open', open);
        mBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      };
      if (mBtn && mega) {
        var li = mBtn.parentNode, t;
        var hoverable = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
        mBtn.addEventListener('click', function (e) { e.stopPropagation(); setMega(hoverable ? true : !mega.classList.contains('is-open')); });
        if (hoverable) {
          li.addEventListener('mouseenter', function () { clearTimeout(t); setMega(true); });
          li.addEventListener('mouseleave', function () { t = setTimeout(function () { setMega(false); }, 180); });
        }
        document.addEventListener('click', function (e) { if (!li.contains(e.target)) setMega(false); });
        document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setMega(false); setMenu(false); } });
        li.addEventListener('focusout', function (e) { if (!li.contains(e.relatedTarget)) setMega(false); });
      }

      var burger = nav.querySelector('.utn-burger');
      var setMenu = function (open) {
        nav.classList.toggle('is-menu', open);
        if (open) nav.classList.remove('is-hidden');
        if (burger) {
          burger.setAttribute('aria-expanded', open ? 'true' : 'false');
          burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
        }
        document.documentElement.style.overflow = open ? 'hidden' : '';
      };
      if (burger) burger.addEventListener('click', function () { setMenu(!nav.classList.contains('is-menu')); });
      nav.querySelectorAll('.utn-drawer a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
      window.addEventListener('resize', function () { if (window.innerWidth > 1260) setMenu(false); });

      nav.querySelectorAll('a').forEach(function (a) {
        a.addEventListener('click', function () {
          var h = a.getAttribute('href') || '';
          var kind = a.getAttribute('data-track') || 'nav_link';
          push({ event: (h.indexOf('wa.me/') !== -1 || h.indexOf('tel:') === 0 || h.indexOf('mailto:') === 0) ? 'utp_contact_click' : 'utp_cta_click', utp_target: kind, utp_page: location.pathname });
        });
      });
    }

    /* ================= Old footer template still on the page: hide it with its wrapper ================= */
    document.querySelectorAll('div.utp-foot').forEach(function (old) {
      var box = old.closest('[data-elementor-type], footer, .site-footer') || old;
      if (box.querySelector && box.querySelector('#utp-nav, footer.utp-foot') && box !== old) box = old;
      box.style.display = 'none';
    });

    /* ================= Footer ================= */
    var foot = document.querySelector('footer.utp-foot') || document.querySelector('.utp-foot');
    if (foot) {
      foot.querySelectorAll('[data-utp-year]').forEach(function (y) { y.textContent = new Date().getFullYear(); });
      foot.querySelectorAll('a').forEach(function (a) {
        a.addEventListener('click', function () {
          var h = a.getAttribute('href') || '';
          var kind = a.getAttribute('data-track') || (h.indexOf('tel:') === 0 ? 'footer_call' : (h.indexOf('mailto:') === 0 ? 'footer_email' : 'footer_link'));
          push({ event: (h.indexOf('tel:') === 0 || h.indexOf('mailto:') === 0 || h.indexOf('wa.me/') !== -1) ? 'utp_contact_click' : 'utp_cta_click', utp_target: kind, utp_page: location.pathname });
        });
      });
    }

    var root = document.querySelector('.utp');
    if (!root) return;

    /* ================= Full width + no gap above the page ================= */
    function layout() {
      root.style.setProperty('--utp-vw', (document.documentElement.getBoundingClientRect().width || document.documentElement.clientWidth) + 'px'); // 1.8.2: fractional width, no 1px edge gap on phones
      if (!nav) return;
      root.style.marginTop = '';
      var ab = document.getElementById('wpadminbar');
      var top = root.getBoundingClientRect().top + window.scrollY - (ab ? ab.offsetHeight : 0);
      if (top > 0 && top < 300) root.style.marginTop = (-top) + 'px';
    }
    layout();
    window.addEventListener('load', layout);
    var rt;
    window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(layout, 120); });

    /* ================= Hero stages ================= */
    root.querySelectorAll('.utp-stage[data-stage]').forEach(buildStage);

    /* ================= 1.7.8 Features page: filter by business ================= */
    var fxChips = root.querySelectorAll('.utp-fx-chip');
    if (fxChips.length) {
      var fxCount = root.querySelector('.utp-fx-count');
      var fxUr = root.classList.contains('utp-urdu');
      var fxApply = function (key) {
        var shown = 0;
        root.querySelectorAll('.utp-fx-group').forEach(function (g) {
          var vis = 0;
          g.querySelectorAll('.utp-fx-card').forEach(function (c) {
            var ok = key === 'all' || (' ' + c.getAttribute('data-biz') + ' ').indexOf(' ' + key + ' ') > -1;
            c.hidden = !ok;
            if (ok) { vis++; c.classList.add('is-in'); }
          });
          g.hidden = vis === 0;
          shown += vis;
        });
        fxChips.forEach(function (b) { var on = b.getAttribute('data-fx') === key; b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); });
        if (fxCount) fxCount.textContent = key === 'all' ? '' : (fxUr ? shown + ' فیچرز آپ کے کاروبار کے لیے' : shown + ' features for this business');
      };
      fxChips.forEach(function (b) { b.addEventListener('click', function () { fxApply(b.getAttribute('data-fx')); }); });
    }

    /* ================= Scroll reveal + showcase tilt ================= */
    var canMove = MOTION && !reduce && !inEditor && 'IntersectionObserver' in window;
    var show = root.querySelectorAll('.utp-showcase');
    if (canMove) {
      var sel = '.utp-head,.utp-fcard,.utp-fgroup,.utp-step,.utp-tcard,.utp-rep li,.utp-hw-card,.utp-plan,.utp-usp-row,.utp-split>.utp-figure,.utp-band,.utp-partner,.utp-strip,.utp-callout,.utp-cmp-box,.utp-faq-list,.utp-reviewed,.utp-final-box,.utp-ind-group,.utp-tgroup,.utp-duo>*,.utp-checker,.utp-risk,.utp-hwlist li,.utp-card,.utp-node,.utp-stats li,.utp-doc-sec';
      var els = Array.prototype.filter.call(root.querySelectorAll(sel), function (e) { return !e.closest('.utp-hero') && !e.closest('.utp-marquee'); });
      els.forEach(function (e) {
        var sib = 0, s = e.previousElementSibling;
        while (s && sib < 6) { if (s.className === e.className) sib++; s = s.previousElementSibling; }
        e.style.setProperty('--rv-d', (sib * 0.07) + 's');
        e.classList.add('utp-rv');
      });
      var io = new IntersectionObserver(function (list) {
        list.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
      els.forEach(function (e) { io.observe(e); });
      show.forEach(function (e) { io.observe(e); });
      setTimeout(function () { els.forEach(function (e) { if (e.getBoundingClientRect().top < window.innerHeight) e.classList.add('in'); }); }, 900);
    } else {
      show.forEach(function (e) { e.classList.add('in'); });
    }

    /* ================= Endless scroll strips ================= */
    if (!reduce) {
      root.querySelectorAll('.utp-marquee').forEach(function (box) {
        var track = box.querySelector('.utp-mq-track');
        if (!track || track.getAttribute('data-ready')) return;
        var items = Array.prototype.slice.call(track.children);
        function addCopy() {
          items.forEach(function (li) {
            var c = li.cloneNode(true);
            c.setAttribute('aria-hidden', 'true');
            c.querySelectorAll('img').forEach(function (im) { im.setAttribute('alt', ''); });
            c.querySelectorAll('a').forEach(function (a) { a.setAttribute('tabindex', '-1'); });
            track.appendChild(c);
          });
        }
        var guard = 0;
        while (track.scrollWidth < box.offsetWidth && guard < 10) { addCopy(); guard++; }
        Array.prototype.slice.call(track.children).forEach(function (li) {
          var c = li.cloneNode(true);
          c.setAttribute('aria-hidden', 'true');
          c.querySelectorAll('img').forEach(function (im) { im.setAttribute('alt', ''); });
          c.querySelectorAll('a').forEach(function (a) { a.setAttribute('tabindex', '-1'); });
          track.appendChild(c);
        });
        track.style.setProperty('--utp-mq', Math.max(20, Math.round(track.scrollWidth / 2 / 45)) + 's');
        track.setAttribute('data-ready', '1');
      });
    }

    /* ================= Links to pages that are not live (backup; the server already does this) ================= */
    if (LIVE.length) {
      root.querySelectorAll('a[data-page]').forEach(function (a) {
        var slug = a.getAttribute('data-page');
        if (LIVE.indexOf(slug) !== -1) return;
        if (a.hasAttribute('data-hide-until-live')) { a.parentNode.removeChild(a); return; }
        var s = document.createElement('span');
        s.className = a.className;
        s.innerHTML = a.innerHTML;
        a.parentNode.replaceChild(s, a);
      });
    }

    /* ================= Downloads page ================= */
    var ua = navigator.userAgent || '';
    var os = 'other';
    if (/Android/i.test(ua)) os = 'android';
    else if (/iPhone|iPad|iPod/i.test(ua) || (/Macintosh/i.test(ua) && navigator.maxTouchPoints > 1)) os = 'ios';
    else if (/Windows/i.test(ua)) os = 'windows';
    // 1.9.13: the Urdu twin has id "utp-downloads-ur", so match the page by its class too.
    var isDl = root.id === 'utp-downloads' || root.classList.contains('utp-dl');
    var target = 'web';
    if (isDl) {
      var UR = root.classList.contains('utp-urdu');
      var T = UR ? { ver: 'ورژن ', upd: 'اپ ڈیٹ ', soon: 'جلد آ رہا ہے', and: 'اینڈرائیڈ کے لیے ڈاؤن لوڈ کریں', win: 'ونڈوز کے لیے ڈاؤن لوڈ کریں', apk: 'اینڈرائیڈ APK', w11: 'ونڈوز 10 / 11', trial: '7 دن کی مفت آزمائش' }
                 : { ver: 'Version ', upd: 'Updated ', soon: 'Coming soon', and: 'Download for Android', win: 'Download for Windows', apk: 'Android APK', w11: 'Windows 10 / 11', trial: '7-day free trial' };
      var meta = function (v, s) {
        var p = [];
        if (v) p.push(T.ver + v);
        if (s) p.push(s);
        if (L.updated) p.push(T.upd + L.updated);
        return p.join(' · ');
      };
      ['apk', 'exe'].forEach(function (key) {
        root.querySelectorAll('[data-dl="' + key + '"]').forEach(function (a) {
          if (L[key]) { a.setAttribute('href', L[key]); a.removeAttribute('aria-disabled'); }
          else { a.setAttribute('href', '#utp-get'); a.setAttribute('aria-disabled', 'true'); a.textContent = T.soon; }
        });
      });
      var mApk = root.querySelector('[data-meta="apk"]'), mExe = root.querySelector('[data-meta="exe"]');
      if (mApk) mApk.textContent = meta(L.apkVersion, L.apkSize);
      if (mExe) mExe.textContent = meta(L.exeVersion, L.exeSize);
      var rApk = root.querySelector('[data-req="apk"]');
      if (rApk && L.apkMinAndroid) rApk.textContent = L.apkMinAndroid;
      if (os === 'android' && L.apk) target = 'apk';
      if (os === 'windows' && L.exe) target = 'exe';
      var smart = document.getElementById('utp-smart'), smartText = document.getElementById('utp-smart-text'), smartNote = document.getElementById('utp-smart-note');
      if (smart && smartText) {
        if (target === 'apk') { smart.href = L.apk; smartText.textContent = T.and; if (smartNote) smartNote.textContent = (meta(L.apkVersion, L.apkSize) || T.apk) + ' · ' + T.trial; }
        else if (target === 'exe') { smart.href = L.exe; smartText.textContent = T.win; if (smartNote) smartNote.textContent = (meta(L.exeVersion, L.exeSize) || T.w11) + ' · ' + T.trial; }
      }
      if (os === 'ios') { var ios = document.getElementById('utp-ios'); if (ios) ios.classList.add('is-rec'); }
      else {
        var recKey = target === 'apk' ? 'android' : (target === 'exe' ? 'windows' : 'web');
        var card = root.querySelector('.utp-card[data-os="' + recKey + '"]');
        if (card) card.classList.add('is-rec');
      }
    }

    /* ================= Tabs ================= */
    var tabs = root.querySelectorAll('[role="tab"]');
    function openTab(name) {
      tabs.forEach(function (t) {
        var on = t.getAttribute('data-tab') === name;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        var pan = document.getElementById(t.getAttribute('aria-controls'));
        if (pan) pan.hidden = !on;
      });
    }
    tabs.forEach(function (t) { t.addEventListener('click', function () { openTab(t.getAttribute('data-tab')); }); });
    if (tabs.length) {
      var want = os === 'android' ? 'android' : (os === 'windows' ? 'windows' : 'web');
      var has = root.querySelector('[role="tab"][data-tab="' + want + '"]');
      openTab(has ? want : tabs[0].getAttribute('data-tab'));
    }

    /* ================= Pricing: monthly / yearly ================= */
    var billBtns = root.querySelectorAll('[data-bill]');
    function setBill(mode) {
      billBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-bill') === mode ? 'true' : 'false'); });
      root.querySelectorAll('.utp-amt[data-' + mode + '], .utp-bill-note[data-' + mode + ']').forEach(function (el) { el.textContent = el.getAttribute('data-' + mode); });
    }
    billBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        setBill(b.getAttribute('data-bill'));
        push({ event: 'utp_cta_click', utp_target: 'billing_' + b.getAttribute('data-bill'), utp_page: location.pathname });
      });
    });

    /* ================= Branded images: no right-click save or drag ================= */
    root.querySelectorAll('.utp-hw-card img, .utp-hero-img img, .utp-showcase img').forEach(function (im) {
      im.addEventListener('contextmenu', function (e) { e.preventDefault(); });
      im.addEventListener('dragstart', function (e) { e.preventDefault(); });
    });

    /* ================= Contact page: move a separate Fluent Forms widget into the form card ================= */
    var slot = root.querySelector('#utp-form-slot');
    if (slot && !inEditor && !slot.querySelector('form')) {
      var ff = document.querySelector('.fluentform_wrapper_' + (slot.getAttribute('data-form-id') || '1'));
      if (ff && root.contains(ff)) ff = null;
      if (!ff) document.querySelectorAll('.fluentform').forEach(function (f) { if (!ff && !root.contains(f)) ff = f; });
      if (ff) {
        var holder = ff.closest('.elementor-widget');
        slot.innerHTML = '';
        slot.appendChild(ff);
        if (holder && !holder.contains(root)) holder.style.display = 'none';
      }
    }

    /* ================= FBR page: Tier-1 checker ================= */
    root.querySelectorAll('[data-utp-checker]').forEach(function (box) {
      var msg = box.querySelector('.utp-check-msg'), res = box.querySelector('.utp-check-result'), wa = box.querySelector('[data-utp-check-wa]');
      var base = wa ? wa.getAttribute('href').split('?text=')[0] : '';
      box.addEventListener('change', function () {
        var on = [];
        box.querySelectorAll('input[type="checkbox"]:checked').forEach(function (c) { on.push(c.value); });
        if (msg) msg.textContent = msg.getAttribute(on.length ? 'data-yes' : 'data-none');
        if (res) res.classList.toggle('is-yes', on.length > 0);
        if (wa) {
          var t = on.length ? 'Hi, I checked the Tier-1 list on your website. True for my shop: ' + on.join(', ') + '. I need FBR POS integration.' : 'Hi, I checked the Tier-1 list on your website and need help with FBR POS integration';
          wa.setAttribute('href', base + '?text=' + encodeURIComponent(t));
        }
        push({ event: 'utp_tier1_check', utp_ticks: on.length, utp_page: location.pathname });
      });
    });

    /* ================= Lead + click tracking (GTM / GA4) ================= */
    root.querySelectorAll('a[href^="tel:"], a[href^="mailto:"], a[href*="wa.me/"]').forEach(function (a) {
      if (a.hasAttribute('data-track')) return;
      a.addEventListener('click', function () {
        var h = a.getAttribute('href') || '';
        push({ event: 'utp_contact_click', utp_target: h.indexOf('tel:') === 0 ? 'call' : (h.indexOf('mailto:') === 0 ? 'email' : 'whatsapp'), utp_page: location.pathname });
      });
    });
    root.querySelectorAll('[data-track]').forEach(function (a) {
      a.addEventListener('click', function () {
        if (a.getAttribute('aria-disabled') === 'true') return;
        var t = a.getAttribute('data-track');
        if (a.id === 'utp-smart') t = 'hero_' + target;
        var h = a.getAttribute('href') || '';
        var contact = h.indexOf('wa.me/') !== -1 || h.indexOf('tel:') === 0 || h.indexOf('mailto:') === 0;
        push({ event: isDl ? 'utp_download_click' : (contact ? 'utp_contact_click' : 'utp_cta_click'), utp_target: t, utp_page: location.pathname });
      });
    });
  });
})();

/* 1.8.5 Instagram slider: arrows, progress, keyboard, gentle autoplay (pauses on hover / touch / reduced motion) */
(function(){
  var s=document.querySelector('.utp-ig');if(!s)return;
  var t=s.querySelector('.ig-track'),p=s.querySelector('.ig-prev'),n=s.querySelector('.ig-next'),bar=s.querySelector('.ig-prog i');
  function step(){var c=t.querySelector('.ig-card');return c?c.getBoundingClientRect().width+parseFloat(getComputedStyle(t).columnGap||18):300;}
  function upd(){var max=t.scrollWidth-t.clientWidth;p.disabled=t.scrollLeft<4;n.disabled=t.scrollLeft>max-4;if(bar){var w=Math.max(12,t.clientWidth/t.scrollWidth*100);bar.style.width=w+'%';bar.style.transform='translateX('+(max>0?t.scrollLeft/max*(100/w*100-100):0)+'%)';}}
  p.addEventListener('click',function(){t.scrollBy({left:-step()*2,behavior:'smooth'});});
  n.addEventListener('click',function(){t.scrollBy({left:step()*2,behavior:'smooth'});});
  t.addEventListener('scroll',function(){window.requestAnimationFrame(upd);},{passive:true});
  t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){t.scrollBy({left:step()});e.preventDefault();}if(e.key==='ArrowLeft'){t.scrollBy({left:-step()});e.preventDefault();}});
  window.addEventListener('resize',upd);upd();
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var hold=false,vis=false,timer;
  ['mouseenter','touchstart','focusin'].forEach(function(e){s.addEventListener(e,function(){hold=true;},{passive:true});});
  ['mouseleave','focusout'].forEach(function(e){s.addEventListener(e,function(){hold=false;});});
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){vis=es[0].isIntersecting;}).observe(s);}
  timer=setInterval(function(){if(hold||!vis||document.hidden)return;var max=t.scrollWidth-t.clientWidth;t.scrollTo({left:t.scrollLeft>=max-4?0:t.scrollLeft+step(),behavior:'smooth'});},4500);
})();

/* 1.8.6 Instagram profile embed: load only when the visitor comes near it (keeps pages fast) */
(function(){var f=document.querySelector('.utp-ig .ig-frame[data-src]');if(!f)return;
function go(){if(f.dataset.src){f.src=f.dataset.src;f.removeAttribute('data-src');}}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){go();io.disconnect();}},{rootMargin:'600px 0px'});io.observe(f);}else{go();}})();

/* 1.8.9 User guide (#utp-guide): search filter, active section in the contents, mobile contents toggle, screenshot zoom */
(function(){var g=document.getElementById('utp-guide');if(!g)return;
var secs=[].slice.call(g.querySelectorAll('.gd-sec')),links=[].slice.call(g.querySelectorAll('.gd-toc-list a')),toc=g.querySelector('.gd-toc'),btn=g.querySelector('[data-gd-toc]'),none=g.querySelector('.gd-none'),parts=[].slice.call(g.querySelectorAll('.gd-part-h'));
var byId={};links.forEach(function(a){byId[a.getAttribute('href').slice(1)]=a;});
function setOn(id){links.forEach(function(a){a.classList.toggle('is-on',a.getAttribute('href')==='#'+id);});}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)setOn(e.target.id);});},{rootMargin:'-120px 0px -65% 0px'});secs.forEach(function(s){io.observe(s);});}
/* 1.9.0: land every jump below the fixed header and, on phones, below the sticky contents bar */
var mq=window.matchMedia('(max-width:1024px)');
function goTo(el){if(!el)return;var bar=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--utn-bar'))||(mq.matches?64:78);
var off=bar+(mq.matches&&btn?8+btn.offsetHeight+16:24);var y=el.getBoundingClientRect().top+window.pageYOffset-off;
window.scrollTo({top:Math.max(0,y),behavior:'smooth'});if(history.replaceState)history.replaceState(null,'','#'+el.id);setOn(el.id);}
function closeToc(){if(toc){toc.classList.remove('is-open');}if(btn)btn.setAttribute('aria-expanded','false');}
if(btn){btn.addEventListener('click',function(){var o=!toc.classList.contains('is-open');toc.classList.toggle('is-open',o);btn.setAttribute('aria-expanded',o?'true':'false');});}
g.querySelectorAll('a[href^="#gd-"]').forEach(function(a){a.addEventListener('click',function(e){var el=document.getElementById(a.getAttribute('href').slice(1));if(!el)return;e.preventDefault();closeToc();requestAnimationFrame(function(){goTo(el);});});});
document.addEventListener('click',function(e){if(toc&&toc.classList.contains('is-open')&&!toc.contains(e.target))closeToc();});
if(location.hash&&location.hash.indexOf('#gd-')===0){var h=document.getElementById(location.hash.slice(1));if(h)window.addEventListener('load',function(){setTimeout(function(){goTo(h);},60);});}
var q=g.querySelector('[data-gd-search]'),txt=secs.map(function(s){return s.textContent.toLowerCase();});
if(q){q.addEventListener('input',function(){var v=q.value.trim().toLowerCase(),shown=0;
secs.forEach(function(s,i){var ok=!v||txt[i].indexOf(v)>-1;s.hidden=!ok;var a=byId[s.id];if(a)a.parentNode.hidden=!ok;if(ok)shown++;});
parts.forEach(function(p){var n=p.nextElementSibling,any=false;while(n&&!n.classList.contains('gd-part-h')&&n.classList.contains('gd-sec')){if(!n.hidden)any=true;n=n.nextElementSibling;}p.hidden=!any;});
g.querySelectorAll('.gd-part').forEach(function(li){li.hidden=!li.querySelector('li:not([hidden])');});
if(none)none.hidden=shown>0;});
q.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();var f=secs.filter(function(s){return!s.hidden;})[0];if(f)goTo(f);}});}
var lb=g.querySelector('[data-gd-lb]');if(lb){var im=lb.querySelector('img');
g.querySelectorAll('[data-gd-zoom]').forEach(function(a){a.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey)return;e.preventDefault();im.src=a.getAttribute('href');im.alt=(a.querySelector('img')||{}).alt||'';lb.hidden=false;document.documentElement.style.overflow='hidden';});});
function close(){lb.hidden=true;im.removeAttribute('src');document.documentElement.style.overflow='';}
lb.addEventListener('click',close);document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden)close();});}
})();

/* 1.9.1 Help Center (#utp-help): hub search over every topic, step contents highlight, screenshot zoom, phone side list closed */
(function(){var h=document.getElementById('utp-help');if(!h)return;
var q=h.querySelector('[data-hc-search]'),box=h.querySelector('[data-hc-results]');
if(q&&box){var items=[].slice.call(h.querySelectorAll('.hc-list a')).map(function(a){var c=a.closest('.hc-cat');return{a:a,t:(a.textContent+' '+(a.getAttribute('data-k')||'')+' '+(c?c.querySelector('h2').textContent:'')).toLowerCase(),c:c?c.querySelector('h2').textContent:''};});
var none=box.getAttribute('data-none')||'No topic found.',cur=-1;
function esc(s){return s.replace(/[&<>"]/g,function(x){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[x];});}
function run(){var v=q.value.trim().toLowerCase();cur=-1;if(!v){box.hidden=true;box.innerHTML='';return;}
var words=v.split(/\s+/),hit=items.filter(function(it){return words.every(function(w){return it.t.indexOf(w)>-1;});}).slice(0,8);
box.innerHTML=hit.length?hit.map(function(it){return'<a href="'+it.a.getAttribute('href')+'">'+esc(it.a.firstChild.textContent)+'<small>'+esc(it.c)+'</small></a>';}).join(''):'<p>'+none+'</p>';
if(!hit.length){var w=h.querySelector('[data-hc-wa]');if(w){box.firstChild.appendChild(document.createTextNode(' '));var l=document.createElement('a');l.href=w.getAttribute('href');l.textContent=w.textContent.trim();l.target='_blank';l.rel='noopener';box.firstChild.appendChild(l);}}
box.hidden=false;}
q.addEventListener('input',run);
q.addEventListener('keydown',function(e){var ls=[].slice.call(box.querySelectorAll('a[href^="http"],a[href^="/"]'));if(!ls.length)return;
if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();cur=(cur+(e.key==='ArrowDown'?1:-1)+ls.length)%ls.length;ls.forEach(function(x,i){x.classList.toggle('is-on',i===cur);});}
if(e.key==='Enter'){e.preventDefault();location.href=ls[Math.max(0,cur)].href;}
if(e.key==='Escape'){q.value='';run();}});
document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement!==q&&!/INPUT|TEXTAREA/.test((document.activeElement||{}).tagName||'')){e.preventDefault();q.focus();}});
document.addEventListener('click',function(e){if(!box.contains(e.target)&&e.target!==q)box.hidden=true;});
q.addEventListener('focus',function(){if(q.value.trim())box.hidden=false;});}
var side=h.querySelector('.ga-side');if(side){var mq=window.matchMedia('(max-width:1024px)');var fix=function(){if(mq.matches)side.removeAttribute('open');else side.setAttribute('open','');};fix();if(mq.addEventListener)mq.addEventListener('change',fix);
side.querySelector('summary').addEventListener('click',function(e){if(!mq.matches)e.preventDefault();});}
var tl=[].slice.call(h.querySelectorAll('.ga-toc a'));if(tl.length&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){tl.forEach(function(a){a.classList.toggle('is-on',a.getAttribute('href')==='#'+e.target.id);});}});},{rootMargin:'-110px 0px -60% 0px'});
h.querySelectorAll('.ga-step h2[id]').forEach(function(s){io.observe(s);});}
var lb=h.querySelector('[data-hc-lb]');if(lb){var im=lb.querySelector('img');
h.querySelectorAll('[data-hc-zoom]').forEach(function(a){a.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey)return;e.preventDefault();im.src=a.getAttribute('href');im.alt=(a.querySelector('img')||{}).alt||'';lb.hidden=false;document.documentElement.style.overflow='hidden';});});
var close=function(){lb.hidden=true;im.removeAttribute('src');document.documentElement.style.overflow='';};
lb.addEventListener('click',close);document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden)close();});}
})();

/* 1.9.5 Instagram section: tap a post to see it large (lightbox). Without JavaScript the card opens Instagram. */
(function(){var s=document.getElementById('utp-igm');if(!s)return;
var d=s.dataset,items=[],seen={};
Array.prototype.forEach.call(s.querySelectorAll('.igm-card'),function(a){var n=+a.getAttribute('data-n');if(seen[n])return;seen[n]=1;var im=a.querySelector('img');items[n]={full:a.getAttribute('data-full')||(im&&im.src),thumb:im&&im.currentSrc||(im&&im.src)||'',link:a.href,cap:im?im.alt:''};});
items=items.filter(Boolean);if(!items.length)return;
var ig='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor"/></svg>',
wa='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.6.3-.2.2-.8.8-.8 2s.8 2.3.9 2.5c.1.2 1.6 2.5 4 3.5 1.5.6 2 .7 2.8.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
ch=function(p){return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+p+'" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';};
var lb=document.createElement('div');lb.className='igm-lb';lb.hidden=true;lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','UpTrendPos on Instagram');
lb.innerHTML='<span class="igm-lb-n"></span><button type="button" class="igm-lb-x" aria-label="'+(d.lClose||'Close')+'">'+ch('M6 6l12 12M18 6 6 18')+'</button>'
+'<button type="button" class="igm-lb-nav is-prev" aria-label="'+(d.lPrev||'Previous')+'">'+ch('M15 5l-7 7 7 7')+'</button><button type="button" class="igm-lb-nav is-next" aria-label="'+(d.lNext||'Next')+'">'+ch('M9 5l7 7-7 7')+'</button>'
+'<div class="igm-lb-box"><img class="igm-lb-img" alt=""><p class="igm-lb-cap"></p><div class="igm-lb-act"><a class="igm-lb-btn is-ig" target="_blank" rel="noopener" data-track="instagram_post">'+ig+'<span></span></a><a class="igm-lb-btn is-wa" target="_blank" rel="noopener" data-track="instagram_whatsapp">'+wa+'<span>'+(d.lWa||'Ask on WhatsApp')+'</span></a></div></div>';
document.body.appendChild(lb);
var img=lb.querySelector('.igm-lb-img'),cap=lb.querySelector('.igm-lb-cap'),bIg=lb.querySelector('.is-ig'),bWa=lb.querySelector('.is-wa'),num=lb.querySelector('.igm-lb-n'),cur=0,last=null,
waText='Assalam o Alaikum, mujhe UpTrendPos ka free demo chahiye';
bWa.href=(d.wa||'https://wa.me/923192223292')+'?text='+encodeURIComponent(waText);
img.addEventListener('load',function(){lb.classList.remove('is-load');});
function show(n){cur=(n+items.length)%items.length;var it=items[cur];lb.classList.add('is-load');img.src=it.thumb;img.alt=it.cap;var full=new Image();full.onload=function(){if(items[cur]===it){img.src=it.full;}};full.src=it.full;
cap.textContent=it.cap;cap.hidden=!it.cap;num.textContent=(cur+1)+' / '+items.length;bIg.href=it.link;
bIg.querySelector('span').textContent=/instagram\.com\/[^\/]+\/?$/.test(it.link)?(d.lFollow||'Follow on Instagram'):(d.lOpen||'Open on Instagram');}
function open(n){last=document.activeElement;show(n);lb.hidden=false;document.documentElement.classList.add('igm-lock');s.classList.add('is-paused');requestAnimationFrame(function(){lb.classList.add('is-on');});lb.querySelector('.igm-lb-x').focus();}
function close(){lb.classList.remove('is-on');document.documentElement.classList.remove('igm-lock');s.classList.remove('is-paused');setTimeout(function(){lb.hidden=true;img.removeAttribute('src');},200);if(last&&last.focus)last.focus();}
s.addEventListener('click',function(e){var a=e.target.closest('.igm-card');if(!a||e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();open(+a.getAttribute('data-n')||0);});
lb.querySelector('.igm-lb-x').addEventListener('click',close);
lb.querySelector('.is-prev').addEventListener('click',function(){show(cur-1);});
lb.querySelector('.is-next').addEventListener('click',function(){show(cur+1);});
lb.addEventListener('click',function(e){if(e.target===lb)close();});
document.addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')close();else if(e.key==='ArrowLeft')show(cur-1);else if(e.key==='ArrowRight')show(cur+1);});
var x0=null;lb.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
lb.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)show(cur+(dx<0?1:-1));},{passive:true});
})();

/* 1.9.18 Business search (.utp-bf[data-bf]): finds a business type in English, Roman Urdu or Urdu and opens its page.
   Names and links come from the lists on the page (.utp-ind, .utp-models-row), extra words from the JSON block #utpk-find (front.php). */
(function(){var b=document.querySelector('.utp-bf[data-bf]');if(!b)return;
var q=b.querySelector('input'),pop=b.querySelector('.bf-pop'),ul=b.querySelector('.bf-res'),none=b.querySelector('.bf-none'),x=b.querySelector('.bf-x'),wa=b.querySelector('.bf-wa'),items=null,cur=-1,sure=false,part=false,timer=0,last='';
if(!q||!pop||!ul||!none)return;
var SKIP=' shop shops store stores dukan dukaan the a an of for and my mera meri ka ki ke ki hai ho pos software system app business karobar kaam work دکان دکانیں سٹور اسٹور کی کا کے کو میرا میری کاروبار کام سافٹ ویئر ';
function norm(s){s=String(s||'').toLowerCase();if(s.normalize)s=s.normalize('NFKD');
return s.replace(/[\u0300-\u036f\u064b-\u065f\u0670\u0621\u200e\u200f]/g,'').replace(/[\u064a\u0649]/g,'\u06cc').replace(/\u0643/g,'\u06a9').replace(/[\u0647\u0629]/g,'\u06c1').replace(/['\u2019]/g,'').replace(/[^a-z0-9\u0600-\u06ff]+|[\u060c\u061b\u061f\u06d4]/g,' ').trim();}
function words(s){s=norm(s);return s?s.split(/\s+/):[];}
SKIP=' '+words(SKIP).join(' ')+' ';
/* one sound, one spelling: farmacy = pharmacy, kiriyana = kiryana, joote = jootay */
function sound(w){return w.replace(/ph/g,'f').replace(/ck|q|c(?!h)/g,'k').replace(/w/g,'v').replace(/z/g,'s').replace(/ee|ea|ie|ey|y/g,'i').replace(/oo|ou/g,'u').replace(/a+i+/g,'e').replace(/(.)\1+/g,'$1');}
function near(a,c,m){if(Math.abs(a.length-c.length)>m)return false;var p=[],i,j,r,o;for(j=0;j<=c.length;j++)p[j]=j;for(i=1;i<=a.length;i++){r=[i];for(j=1;j<=c.length;j++){o=a[i-1]===c[j-1]?0:1;r[j]=Math.min(r[j-1]+1,p[j]+1,p[j-1]+o);}p=r;}return p[c.length]<=m;}
function load(){if(items)return;items=[];var f={},t,fe=document.getElementById('utpk-find');try{f=JSON.parse(fe.textContent)||{};}catch(e){}t=f.types||{};var seen={};
[].forEach.call(document.querySelectorAll('.utp-ind a[data-page]'),function(a){var s=a.getAttribute('data-page'),g=a.closest('.utp-ind-group'),k=t[s]||[];if(seen[s]||a.getAttribute('aria-disabled')==='true')return;seen[s]=1;
var h=g&&g.querySelector('h3'),tone=g?(' '+g.className+' ').match(/ (tg|tt|ty|tn) /):null,ur=b.closest('.utp-urdu');
items.push({n:a.textContent.trim(),d:!ur&&k[1]?k[1]:(h?h.textContent.trim():''),h:a.href,u:k[3]&&document.getElementById('utk-'+k[3])?k[3]:'',i:g&&g.querySelector('.utp-dot svg'),c:tone?tone[1]:'',N:words(a.textContent+' '+(k[0]||'')),F:words(k[2]),T:words((String(k[2]||'').match(/\*\S+/g)||[]).join(' ')),L:words((k[1]||'')+' '+(h?h.textContent:''))});});
[].forEach.call(document.querySelectorAll('.utp-models-row>li'),function(li,i){var a=li.querySelector('a'),s=li.querySelector('strong'),d=li.querySelector('small');if(!s)return;
items.push({n:s.textContent.trim(),d:d?d.textContent.trim():'',h:a?a.href:'',i:li.querySelector('.mi svg'),c:a?'tg':'ts',tag:a?null:li.querySelector('.utp-mtag'),N:words(s.textContent),F:words((f.models||[])[i]),T:[],L:[],m:1});});
items.forEach(function(it){it.S=it.N.concat(it.F).map(sound);});}
function one(t,it){var s=0,l=t.length,k=sound(t);function up(v){if(v>s)s=v;}
it.N.forEach(function(w){if(w===t)up(100);else if(w.indexOf(t)===0)up(l>1?85:50);else if(w.length>3&&t.indexOf(w)===0&&l-w.length<5)up(56);});
it.T.forEach(function(w){if(w===t)up(110);});
it.F.forEach(function(w){if(w===t)up(80);else if(l>1&&w.indexOf(t)===0)up(62);else if(w.length>3&&t.indexOf(w)===0&&l-w.length<5)up(55);});
if(s<55&&l>2)it.S.forEach(function(w){if(w===k)up(58);else if(k.length>3&&w.indexOf(k)===0)up(50);else if(k.length>3&&w.length>3&&w[0]===k[0]&&near(k,w,k.length>7?2:1))up(34);});
if(l>3)it.L.forEach(function(w){if(w.indexOf(t)===0)up(30);});
return s;}
function find(v){load();part=false;var t=words(v),u=t.filter(function(w){return SKIP.indexOf(' '+w+' ')<0;}),pool=items;if(!t.length)return[];
if(u.length)t=u;else{pool=items.filter(function(it){return it.m&&t.some(function(w){return it.F.indexOf(w)>-1;});});if(!pool.length)pool=items;} /* only "shop" or "dukan": the Retail row */
var all=pool.map(function(it,i){var sc=t.map(function(w){return one(w,it);});return{it:it,i:i,sc:sc,min:Math.min.apply(null,sc),max:Math.max.apply(null,sc),sum:sc.reduce(function(a,c){return a+c;},0)/sc.length};});
var r=all.filter(function(o){return o.min>0;});var mix=!r.length;if(mix){r=all.filter(function(o){return o.max>=55;});part=t.some(function(w,j){return!all.some(function(o){return o.sc[j]>=50;});});}
var top=r.reduce(function(m,o){return Math.max(m,o.sum);},0);if(!mix&&top>=50)r=r.filter(function(o){return o.sum>=Math.min(46,top);});
r.sort(function(a,c){return(mix?(c.it.h?1:0)-(a.it.h?1:0):0)||c.sum-a.sum||(a.it.m||0)-(c.it.m||0)||a.i-c.i;});return r.slice(0,8);}
function el(n,c,t){var e=document.createElement(n);if(c)e.className=c;if(t)e.textContent=t;return e;}
function row(o,i){var it=o.it,li=el('li'),a=el(it.h?'a':'div');li.id='utp-bf-o'+i;li.setAttribute('role','option');li.setAttribute('aria-selected','false');if(it.h){a.href=it.h;a.tabIndex=-1;}else li.setAttribute('aria-disabled','true');
var ic=el('i',it.c);ic.setAttribute('aria-hidden','true');if(it.u){var ns='http://www.w3.org/2000/svg',sv=document.createElementNS(ns,'svg'),us=document.createElementNS(ns,'use');sv.setAttribute('width','22');sv.setAttribute('height','22');us.setAttribute('href','#utk-'+it.u);sv.appendChild(us);ic.appendChild(sv);}else if(it.i)ic.appendChild(it.i.cloneNode(true));a.appendChild(ic);
var n=el('span','bf-n');n.appendChild(el('strong','',it.n));if(it.d)n.appendChild(el('small','',it.d));a.appendChild(n);if(it.tag)a.appendChild(it.tag.cloneNode(true));
if(it.h)a.addEventListener('click',function(){log(it.h);});li.appendChild(a);return li;}
function log(to){var v=norm(q.value).replace(/\d{4,}/g,'').slice(0,60);if(!v||(!to&&v===last))return;last=v;(window.dataLayer=window.dataLayer||[]).push({event:'utp_business_search',utp_query:v,utp_results:ul.children.length,utp_target:to||'',utp_page:location.pathname});}
function mark(i){var ls=ul.children;[].forEach.call(ls,function(li,j){li.classList.toggle('is-on',j===i);li.setAttribute('aria-selected',j===i?'true':'false');});cur=i;if(i>=0&&ls[i]){q.setAttribute('aria-activedescendant',ls[i].id);var t=ls[i].offsetTop,z=ls[i].offsetHeight;if(t<ul.scrollTop)ul.scrollTop=t-8;else if(t+z>ul.scrollTop+ul.clientHeight)ul.scrollTop=t+z-ul.clientHeight+8;}else q.removeAttribute('aria-activedescendant');}
function show(on){pop.hidden=!on;q.setAttribute('aria-expanded',on?'true':'false');}
function run(){var v=q.value.trim();x.hidden=!q.value;clearTimeout(timer);ul.textContent='';cur=-1;q.removeAttribute('aria-activedescendant');if(!norm(v)){show(false);return;}
var r=find(v);r.forEach(function(o,i){ul.appendChild(row(o,i));});ul.scrollTop=0;none.hidden=r.length>0&&!part;sure=r.length>0&&!part&&r[0].sum>=55&&(r.length===1||r[0].sum-r[1].sum>=20);
if(!none.hidden&&wa){var tx=wa.getAttribute('data-text');if(tx)wa.href=wa.href.split('?')[0]+'?text='+encodeURIComponent(tx.replace('{q}',v.slice(0,60)));}
show(true);timer=setTimeout(function(){log('');},1500);}
function go(){if(!norm(q.value)){q.focus();return;}if(pop.hidden)run();var ls=ul.children;if(!ls.length)return;if(cur<0&&!sure){mark(0);q.focus();return;}var a=ls[Math.max(0,cur)].querySelector('a');if(a)a.click();}
q.addEventListener('input',run);
q.addEventListener('focus',function(){load();if(norm(q.value)&&pop.hidden)run();if(window.innerWidth<=760)setTimeout(function(){b.scrollIntoView({block:'start',behavior:window.matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});},260);});
q.addEventListener('keydown',function(e){var n=ul.children.length;if((e.key==='ArrowDown'||e.key==='ArrowUp')&&n){e.preventDefault();if(pop.hidden)show(true);mark(cur<0?(e.key==='ArrowDown'?0:n-1):(cur+(e.key==='ArrowDown'?1:-1)+n)%n);}
else if(e.key==='Enter'&&!e.isComposing){e.preventDefault();go();}else if(e.key==='Escape'){if(!pop.hidden){e.preventDefault();show(false);}else if(q.value){q.value='';run();}}});
b.querySelector('.bf-go').addEventListener('click',go);
x.addEventListener('click',function(){q.value='';run();q.focus();});
[].forEach.call(b.querySelectorAll('.bf-chips button'),function(c){c.addEventListener('click',function(){q.value=c.textContent.trim();q.focus({preventScroll:true});run();});});
document.addEventListener('click',function(e){if(!b.contains(e.target))show(false);});
b.addEventListener('focusout',function(e){if(e.relatedTarget&&!b.contains(e.relatedTarget))show(false);});
x.hidden=!q.value;if(q.value&&document.activeElement===q)run(); /* typed before this script was ready (slow internet) */
})();
