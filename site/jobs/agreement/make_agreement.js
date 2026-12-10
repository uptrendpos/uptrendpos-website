// UpTrendPos Field Marketing Partner Agreement (10 Dec 2026). A4 Word file; PDF made with LibreOffice.
// Terms as approved by Abdul on 10 Dec 2026 (commission once per new customer, bonus, Saturday payment, rules).
// Bonus = slab (option A, approved 10 Dec 2026 23:06): 5-9 = Rs 5,000, 10+ = Rs 12,000 in total, never added together.
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType,
  BorderStyle, LevelFormat, Footer, PageNumber, HeadingLevel, VerticalAlign } = require('docx');

const NAVY = '13296B', GREEN = '1BA548', GREY = '5A6280', LINE = 'C9D3EA', TINT = 'EEF2FB';
const W = 9906; // A4 width 11906 minus 2 x 1000 margins

const r = (t, o = {}) => new TextRun({ text: t, font: 'Arial', size: o.size || 21, bold: o.bold, color: o.color, italics: o.italics });
const B = (t) => r(t, { bold: true });
const p = (runs, o = {}) => new Paragraph({ children: typeof runs === 'string' ? [r(runs)] : runs, alignment: o.align,
  spacing: { before: o.before ?? 0, after: o.after ?? 100, line: 276 }, keepNext: o.keepNext });
const h = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, keepNext: true, spacing: { before: 240, after: 100 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: LINE, space: 3 } }, children: [r(t, { bold: true, size: 24, color: NAVY })] });
const b = (...parts) => new Paragraph({ numbering: { reference: 'bul', level: 0 }, spacing: { after: 60, line: 270 },
  children: parts.map(x => typeof x === 'string' ? r(x) : x) });

const line = { style: BorderStyle.SINGLE, size: 4, color: LINE };
const borders = { top: line, bottom: line, left: line, right: line };
function cell(content, w, o = {}) {
  const kids = (Array.isArray(content) ? content : [content]).map(c => typeof c === 'string'
    ? p([r(c, { bold: o.bold, color: o.color, size: o.size })], { after: 0, align: o.align }) : c);
  return new TableCell({ width: { size: w, type: WidthType.DXA }, borders, verticalAlign: VerticalAlign.CENTER, columnSpan: o.span,
    shading: o.fill ? { type: ShadingType.CLEAR, color: 'auto', fill: o.fill } : undefined,
    margins: { top: o.pad ?? 90, bottom: o.pad ?? 90, left: 120, right: 120 }, children: kids });
}
function table(cols, rows) {
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: cols,
    rows: rows.map(row => new TableRow({ cantSplit: true, children: row })) });
}

// Partner details (fill-in table)
const kv = [3700, 6206];
const fields = ['Full name', "Father's name", 'CNIC number', 'Phone / WhatsApp number', 'City and work area', 'Home address',
  "Bank account or mobile wallet (in the Partner's own name)", 'Partner code (given by UpTrendPos)', 'Training dates', 'Agreement start date'];
const partyTable = table(kv, [
  [cell('Partner details', W, { span: 2, fill: TINT, bold: true, color: NAVY })],
  ...fields.map(f => [cell(f, kv[0], { size: 19, bold: true, pad: 150 }), cell('', kv[1], { pad: 150 })]),
]);

// Commission table
const cc = [4953, 4953];
const comm = table(cc, [
  [cell('The new customer buys', cc[0], { fill: NAVY, bold: true, color: 'FFFFFF' }), cell('Partner commission (once)', cc[1], { fill: NAVY, bold: true, color: 'FFFFFF' })],
  ...[['Basic plan (monthly or yearly)', 'Rs 2,500'], ['Pro plan (monthly or yearly)', 'Rs 4,000'], ['Enterprise plan (monthly or yearly)', 'Rs 9,500'],
    ['One-time license, Basic', 'Rs 7,000'], ['One-time license, Pro', 'Rs 10,000'], ['One-time license, Enterprise', 'Rs 14,000']]
    .map(([a, c], i) => [cell(a, cc[0], { fill: i % 2 ? TINT : undefined }), cell(c, cc[1], { bold: true, fill: i % 2 ? TINT : undefined })]),
]);
const bonus = table(cc, [
  [cell('New customers in one calendar month', cc[0], { fill: GREEN, bold: true, color: 'FFFFFF' }), cell('Monthly bonus', cc[1], { fill: GREEN, bold: true, color: 'FFFFFF' })],
  [cell('0 to 4 paid customers', cc[0], { fill: TINT }), cell('No bonus (commission only)', cc[1], { fill: TINT })],
  [cell('5 to 9 paid customers', cc[0]), cell('Rs 5,000', cc[1], { bold: true })],
  [cell('10 or more paid customers', cc[0], { fill: TINT }), cell('Rs 12,000 in total', cc[1], { bold: true, fill: TINT })],
]);

// Signatures
const sc = [4953, 4953];
const sigCell = (title, rows) => cell([p([r(title, { bold: true, color: NAVY })], { after: 140 }),
  ...rows.map(t => p([r(t + ' ', { size: 19 }), r('______________________________', { color: GREY, size: 19 })], { after: 260 }))], sc[0], { pad: 160 });
const sig = table(sc, [
  [sigCell('For UpTrendPos', ['Name:', 'Designation:', 'Signature:', 'Stamp:', 'Date:']),
   sigCell('Partner', ['Name:', 'CNIC:', 'Signature:', 'Thumb impression:', 'Date:'])],
  [sigCell('Witness 1', ['Name:', 'CNIC:', 'Signature:']), sigCell('Witness 2', ['Name:', 'CNIC:', 'Signature:'])],
]);

const doc = new Document({
  creator: 'UpTrendPos', title: 'Field Marketing Partner Agreement',
  numbering: { config: [{ reference: 'bul', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 460, hanging: 260 } } } }] }] },
  styles: { default: { document: { run: { font: 'Arial', size: 21 } } },
    paragraphStyles: [{ id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: 'Arial', size: 24, bold: true, color: NAVY }, paragraph: { spacing: { before: 240, after: 100 }, keepNext: true } }] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 900, bottom: 900, left: 1000, right: 1000 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
      r('UpTrendPos  ·  Field Marketing Partner Agreement  ·  Page ', { size: 16, color: GREY }),
      new TextRun({ children: [PageNumber.CURRENT], font: 'Arial', size: 16, color: GREY }), r(' of ', { size: 16, color: GREY }),
      new TextRun({ children: [PageNumber.TOTAL_PAGES], font: 'Arial', size: 16, color: GREY }),
      r('  ·  Partner initials: ________', { size: 16, color: GREY })] })] }) },
    children: [
      p([r('UpTrendPos', { bold: true, size: 30, color: GREEN })], { after: 0 }),
      p([r('House No 193/A, Umer Block, Shadab Town, Sahiwal, Pakistan  ·  0319 2223292  ·  0315 1777384  ·  sales@uptrendpos.com', { size: 17, color: GREY })], { after: 160 }),
      new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 40 }, border: { top: { style: BorderStyle.SINGLE, size: 12, color: NAVY, space: 8 } },
        children: [r('FIELD MARKETING PARTNER AGREEMENT', { bold: true, size: 34, color: NAVY })] }),
      p([r('A commission-only partnership for bringing new customers to UpTrendPos', { italics: true, color: GREY })], { align: AlignmentType.CENTER, after: 220 }),
      p([r('This agreement is between '), B('UpTrendPos'), r(', House No 193/A, Umer Block, Shadab Town, Sahiwal, Pakistan ("UpTrendPos"), and the person named below ("the Partner"). It starts on the agreement start date written below.')], { after: 160 }),
      partyTable,

      h('1. What this partnership is'),
      b('The Partner is an independent field marketing partner. The Partner is not an employee of UpTrendPos.'),
      b('The Partner earns a commission only. There is ', B('no salary, no travel or phone allowance and no target'), '.'),
      b('The Partner chooses his or her own working days and hours.'),

      h('2. The Partner\'s work'),
      b('Visit shops in the Partner\'s city or area and show UpTrendPos with the demo account given by UpTrendPos.'),
      b('Send interested shop owners to the UpTrendPos office, or to the UpTrendPos team on WhatsApp or phone.'),
      b('The UpTrendPos team gives the full demo, agrees the deal, takes the payment and sets up the software. The Partner does not sell, collect money or install anything.'),

      h('3. Training'),
      b('UpTrendPos gives free training of 2 days at its office in Sahiwal. The Partner pays his or her own travel and food.'),
      b('After the training the Partner gets a demo account and official material (price list, brochures, banners).'),
      b('The Partner starts work only after the training, a copy of the CNIC and this signed agreement.'),

      h('4. Registering leads'),
      b('Before visiting a shop, the Partner sends the lead on WhatsApp to ', B('0319 2223292'), ': shop name, owner name, phone number and city.'),
      b('The Partner who registers a shop first keeps that shop for ', B('60 days'), ' from the time of registration. If the shop buys within these 60 days, the commission goes to that Partner.'),
      b('No commission is paid for a shop that is already an UpTrendPos customer, or that was already in UpTrendPos leads (for example from ads, the website or another partner) before the Partner registered it.'),
      b('The time of the WhatsApp message decides who registered first. UpTrendPos keeps the record and its decision is final.'),

      h('5. Commission'),
      p('The Partner earns a commission once for every new customer who buys UpTrendPos through the Partner and pays:', { after: 120, keepNext: true }),
      comm,
      p('', { after: 120 }),
      b('There is no commission on the customer\'s later monthly or yearly fees, renewals, upgrades, extra branches, extra users or other services.'),
      b('A customer counts for commission only when the customer\'s payment has reached UpTrendPos.'),
      p([B('Monthly bonus.'), r(' On top of the commission, the Partner gets a bonus for paid new customers in one calendar month:')], { before: 120, after: 120, keepNext: true }),
      bonus,
      p('', { after: 80 }),
      b('The bonus is one slab, not added together. A Partner with 10 or more paid customers gets ', B('Rs 12,000 only'), ', not Rs 5,000 plus Rs 12,000. Example: 7 paid customers = Rs 5,000; 12 paid customers = Rs 12,000.'),
      b('A customer counts in the month in which the customer\'s first payment (or first installment) reaches UpTrendPos. Demo or trial accounts do not count.'),
      b('The count starts again from zero on the 1st of every month. Customers are not carried forward to the next month.'),
      b('A sale that is refunded, or found to be fake, is removed from the count. If this changes a bonus already paid, the difference is cut from the Partner\'s next payment.'),
      b('UpTrendPos counts the paid customers from its lead register and payment records and shares the monthly count with the Partner on WhatsApp before paying the bonus.'),

      h('6. Payment of commission'),
      b('Commission is paid ', B('every Saturday'), ' for the customers whose payment reached UpTrendPos in that week. The monthly bonus is paid on the first Saturday of the next month.'),
      b('If a customer pays in installments, the commission is paid in the same parts, as each installment reaches UpTrendPos.'),
      b('Commission for a one-time license is paid ', B('30 days after the sale'), '. If the customer takes a refund in those 30 days, no commission is paid for that sale.'),
      b('Payment goes only to the bank account or mobile wallet in the Partner\'s own name written above. UpTrendPos shares a statement of each payment on WhatsApp.'),
      b('Any tax that Pakistani law requires UpTrendPos to deduct will be deducted from the commission.'),

      h('7. Rules the Partner must follow'),
      b(B('Never take money from a customer.'), ' Every payment goes directly to UpTrendPos.'),
      b('Share only official UpTrendPos prices, features and material. Do not promise discounts, free months or features that UpTrendPos does not offer.'),
      b('Do not make social media pages, ads, visiting cards or websites in the UpTrendPos name without written approval from UpTrendPos.'),
      b('Do not register fake leads, shops that did not agree to be contacted, or your own shop as a lead.'),
      b('Be polite and honest with every shop owner. Keep shop and customer information private and use it only for this work.'),
      b('Do not offer another POS software to the shops the Partner has registered with UpTrendPos.'),

      h('8. Material and information'),
      b('The demo account, price lists, training material and customer information belong to UpTrendPos.'),
      b('When this agreement ends, the Partner stops using the demo account and deletes or returns all UpTrendPos material and customer information.'),

      h('9. Ending the agreement'),
      b('Either side can end this agreement at any time by a message on WhatsApp.'),
      b('UpTrendPos can end it at once if the Partner takes money from a customer, makes false promises, registers fake leads or behaves badly with shop owners.'),
      b('After the agreement ends, commission already earned on customers who have paid is still paid. Commission on sales found to be fake or dishonest is not paid, and if already paid, the Partner must return it.'),

      h('10. Changes to commission'),
      b('UpTrendPos can change the commission or bonus amounts by telling the Partner on WhatsApp at least 15 days before the change.'),
      b('Shops registered before the change keep the old amount for their 60-day period.'),

      h('11. Law and courts'),
      b('This agreement follows the laws of Pakistan. Any dispute will go to the courts at Sahiwal.'),
      b('This agreement is the full understanding between UpTrendPos and the Partner about this partnership.'),

      h('12. Signatures'),
      p('Both sides have read this agreement, understood it and signed it willingly. The Partner\'s CNIC copy is attached.', { after: 160, keepNext: true }),
      sig,
      p([r('Attached:  [  ] Copy of Partner\'s CNIC      [  ] Training completed      [  ] Demo account given', { size: 19, color: GREY })], { before: 200 }),
    ],
  }],
});

Packer.toBuffer(doc).then(buf => { fs.writeFileSync(process.argv[2] || 'UpTrendPos-Field-Marketing-Partner-Agreement.docx', buf); console.log('ok'); });
