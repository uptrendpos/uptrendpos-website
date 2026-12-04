"""Printing & Photo Studio page images (4 Dec 2026). No brands, no design editor, no upload portal, no machine integration visuals.
Live (app v1.2.8 Printing Studio): product fields (Printing, Photo Studio, Custom Order / Job Card, Gift & Decor), Job Cards with status, Appointments.
Bills add up:
Counter = Visiting Cards 1,000 pcs 1 x 4,500 = 4,500 + Photo Print 6x8 10 x 150 = 1,500 + Name Mug 2 x 900 = 1,800 -> Rs 7,800 (receipt same 3 lines).
Wedding card job JC-0318 = 300 pcs x 60 = 18,000; advance 8,000; balance 10,000.
Run: python3 gen_printing.py [name ...]"""
from gen_ind import g
from gen_fashion_beauty import mini_ui, ui_report, five_steps, hardware_scene
from gen_shoes_vehicle import phone_list, phone_kv, counter_monitor, printer_with
from _daily_common import run

BLUE = '#024691'


def ps_fields_phone():
    return phone_kv('cpPsF', 'Product Fields · Printing', 'Visiting Card · shown on the counter', 'Printing fields ON', 'Paper, size, sides and lamination',
                    [('Print method', 'Offset'), ('Paper / media', 'Art card 350 gsm'), ('Page size', '3.5 x 2 in'), ('Colour · sides', '4 colour · both'),
                     ('Lamination', 'Matt'), ('Minimum order', '1,000 pcs')],
                    'Save product')


def ps_job_phone():
    return phone_kv('cpPsJ', 'Job Card JC-0318', 'Wedding cards · Bilal Ahmed', 'Design approval: Approved', 'Approved on WhatsApp · 2 Dec',
                    [('Names to print', 'Hamza & Ayesha'), ('Font / style', 'Urdu Nastaleeq'), ('Size (W x H)', '5 x 7 in'), ('Quantity', '300 pcs'),
                     ('Design received by', 'WhatsApp'), ('Delivery', 'Pick-up at shop')],
                    'Send order slip')


def ps_jobs_phone():
    return phone_list('cpPsL', 'Job Cards', 'Today · 4 open jobs', [
        ('JC-0318 Wedding cards', '300 pcs · Bilal Ahmed', 'Printing', '#eaf1ff', BLUE),
        ('JC-0319 Shop banner', '6 x 3 ft · Khan Traders', 'Approval', '#fffbeb', '#92400e'),
        ('JC-0320 Name mug', '2 pcs · Sana Tariq', 'Ready', '#ecfdf3', '#15803d'),
        ('JC-0321 Shields with logo', '12 pcs · City School', 'Delivered', '#f1f5f9', '#475569')], 'New job card')


def ps_appt_phone():
    return phone_list('cpPsA', 'Appointments', 'Sunday · Studio 1', [
        ('10:00 am Passport photos', 'Staff: Usman', '30 min', '#eaf1ff', BLUE),
        ('12:00 pm Family shoot', 'Staff: Sana · Malik family', '1 hour', '#ecfdf3', '#15803d'),
        ('3:00 pm Birthday shoot', 'Staff: Usman · Raza family', '2 hours', '#fffbeb', '#92400e'),
        ('6:00 pm Album pick-up', 'Staff: Sana · Ahmed family', '15 min', '#eaf1ff', BLUE)], 'Book a time slot')


def ps_monitor():
    return counter_monitor('cpMonPs', 'Print Counter', 'Search cards, prints, banners or gifts, or scan barcode',
                           [(46, 'Item', 'start'), (250, 'Details', 'start'), (400, 'Qty', 'middle'), (488, 'Amount', 'end')],
                           [('Visiting Cards', 'Matt · both sides', '1', '4,500'), ('Photo Print 6x8', 'Glossy', '10', '1,500'),
                            ('Name Mug', 'Name: Ali', '2', '1,800')],
                           ('1,000 cards on one line', 'Print details from product fields', 'Bill and order slip on WhatsApp'),
                           'Imran Qureshi · 0300 6677889', ['Cash', 'Bank', 'Udhaar'], 0, ('Cash Rs 7,800', 'Session: Day shift'), 'Rs 7,800')


def scene_ps_process():
    return five_steps([
        ('Quote the job', mini_ui('QT-0611 · Wedding cards', [('Cards 300 pcs', '18,000'), ('Size', '5 x 7 in'), ('Sent on', 'WhatsApp')], 'A4 quotation', '#eaf1ff', BLUE), 'Price agreed'),
        ('Open job card', mini_ui('JC-0318', [('Names', 'Hamza & Ayesha'), ('Advance', '8,000'), ('Paid by', 'Cash')], 'On the customer ledger', '#fffbeb', '#92400e'), 'Details saved'),
        ('Get approval', mini_ui('Design approval', [('Proof sent', '1 Dec'), ('Customer', 'Approved'), ('Status', 'Printing')], 'Then it goes to print'), 'Print after yes'),
        ('Print and deliver', mini_ui('INV-5207 · from QT-0611', [('Bill', '18,000'), ('Advance', '8,000'), ('Balance paid', '10,000')], 'Job card: Delivered'), 'Balance billed'),
        ('Close the day', ui_report("Today's sales", 'Rs 64,300', '37 bills · 9 job cards · 4 photo shoots'), 'Sales and profit'),
    ])


SCENES = {
    'uptrendpos-printing-product-fields': ('Print Details on Every Job', 'blue', lambda: g(ps_fields_phone(), 230, 140, 1.0) + g(ps_job_phone(), 680, 140, 1.0),
        [(60, 780, 'Paper, size and sides', '#2F7BD9'), (440, 780, 'Name, quantity and approval', '#2FA455')]),
    'uptrendpos-printing-job-cards-appointments': ('Job Cards and Appointments', 'yellow', lambda: g(ps_jobs_phone(), 230, 140, 1.0) + g(ps_appt_phone(), 680, 140, 1.0),
        [(60, 780, 'Status on every job', '#2F7BD9'), (440, 780, 'Shoots in time slots', '#2FA455')]),
    'uptrendpos-printing-pos-hardware': ('Print Counter Hardware', 'teal',
        lambda: hardware_scene(ps_monitor, lambda: printer_with('STAR PRINTERS & STUDIO', [('Visiting Cards', '4,500'), ('Photo Print x10', '1,500'), ('Name Mug x2', '1,800')], 'Rs 7,800'),
                               ps_jobs_phone, ['Windows PC', 'Barcode scanner', 'Receipt printer', 'Owner phone', 'Type-C printer']),
        [(880, 110, 'Start with a phone', '#2FA455')]),
    'uptrendpos-printing-pos-process': ('Print Job, Step by Step', 'navy', scene_ps_process, [(60, 470, 'All connected', '#2FA455')]),
}

if __name__ == '__main__':
    run(SCENES)
