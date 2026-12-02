"""Coal Yard page images (2 Dec 2026). No brand names, no weighbridge visuals (weighbridge ticket, moisture deduction and freight are Coming soon).
Live: units ton / maund / kg / bag / truck / trolley with stock in ton, coal quality and lot fields, Daily Weight Book, udhaar ledger, A4 quotation.
Bill adds up: Afghan Coal 12.5 ton x 48,000 = 600,000 + Imported Coal 8 ton x 42,000 = 336,000 + Coal Bag 50 kg 10 x 2,600 = 26,000 -> Rs 962,000;
paid 400,000 by bank, 562,000 udhaar. Ledger: 250,000 - 200,000 + 562,000 = 612,000.
Weight Book: bought 40.0 t, sold 32.5 t, lost 0.4 t. Stock in the unit list: 186.4 + 312.0 + 94.8 + 41.2 + 13.0 + 58.5 = 705.9 t.
Run: python3 gen_coal.py [name ...]"""
from gen_ind import g
from gen_fashion_beauty import mini_ui, ui_report, five_steps, hardware_scene
from gen_shoes_vehicle import phone_list, phone_kv, counter_monitor, printer_with
from gen_electrical_baby import unit_tablet
from _daily_common import run

BLUE = '#024691'


def cy_units():
    return unit_tablet('cpCyU', 'Units and Rates', 'Ton · Maund · Bag', 'One coal item, sold by ton, maund, kg or bag', 'Stock kept by weight and shown in ton · 1 maund = 40 kg',
                       [('Afghan Coal 0-50 mm', 'Truck / ton', 'Ton, maund, kg', '186.4 ton', 'Rs 48,000 /t'),
                        ('Imported Coal (lot IMP-2611)', 'Ton', 'Ton, maund', '312.0 ton', 'Rs 42,000 /t'),
                        ('Local Steam Coal', 'Trolley / ton', 'Ton, maund', '94.8 ton', 'Rs 36,000 /t'),
                        ('Coal Fines 0-10 mm', 'Ton', 'Ton, kg', '41.2 ton', 'Rs 30,000 /t'),
                        ('Coal Bag 50 kg', 'Ton', 'Bag, kg', '13.0 ton', 'Rs 2,600 /bag'),
                        ('Lump Coal 50-100 mm', 'Truck / ton', 'Ton, maund', '58.5 ton', 'Rs 50,000 /t')],
                       'Every sale takes the right weight out of the yard', 'Sell 40 maund')


def cy_quality_phone():
    return phone_kv('cpCyQ', 'Coal item', 'Imported Coal · Lot IMP-2611', 'GCV 5,500 kcal/kg', 'Basis: as received · Lab report LR-0457',
                    [('Ash', '12.4 %'), ('Total moisture', '18.0 %'), ('Sulphur', '0.8 %'), ('Volatile / fixed carbon', '38.5 % / 31.1 %'), ('Vessel · GD no', 'MV Sea Star · GD-24518')],
                    'Best for: brick kiln, industry')


def cy_ledger_phone():
    return phone_list('cpCyL', 'Customer ledger', 'Madina Brick Kiln · 0301 7788990', [
        ('Bill INV-1180', '20 Nov · udhaar', 'Rs 250,000', '#fffbeb', '#92400e'), ('Payment', '28 Nov · bank', 'Rs 200,000', '#ecfdf3', '#15803d'),
        ('Bill INV-1214', '2 Dec · part udhaar', 'Rs 562,000', '#fffbeb', '#92400e'), ('Balance due', 'Statement on WhatsApp', 'Rs 612,000', '#eaf1ff', BLUE)], 'Send reminder')


def cy_weight_phone():
    return phone_kv('cpCyW', 'Daily Weight Book', '2 Dec · All coal items', 'Day closed', "Today's profit Rs 98,500",
                    [('Bought today', '40.0 ton'), ('Sold today', '32.5 ton'), ('Lost (dust, spill)', '0.4 ton'), ('Left in yard', '705.9 ton'), ('Bills today', '9')],
                    'Send day report')


def cy_monitor():
    return counter_monitor('cpMonCy', 'Coal Yard Office', 'Search coal by name, size or lot',
                           [(46, 'Coal item', 'start'), (250, 'Weight / unit', 'start'), (410, 'Rate', 'middle'), (488, 'Amount', 'end')],
                           [('Afghan Coal 0-50 mm', '12.5 ton', '48,000', '600,000'), ('Imported Coal IMP-2611', '8 ton', '42,000', '336,000'),
                            ('Coal Bag 50 kg', '10 bag', '2,600', '26,000')],
                           ('Net weight from the kanda slip', 'Ton, maund, kg or bag', 'A4 invoice for bulk buyers'),
                           'Madina Brick Kiln · 0301 7788990', ['Cash', 'Bank', 'Udhaar'], 2, ('Paid now Rs 400,000', 'Rs 562,000 on the ledger'), 'Rs 962,000')


def scene_cy_process():
    return five_steps([
        ('Stock in', mini_ui('GRN-0318 · Truck', [('Afghan Coal', '20.0 t'), ('Lot', 'AF-1207'), ('Net weight', 'Kanda slip')], 'Stock and cost updated'), 'Stock in ton'),
        ('Quality on item', mini_ui('Lab report LR-0457', [('GCV', '5,500'), ('Ash', '12.4 %'), ('Moisture', '18.0 %')], 'Saved on the coal item', '#fffbeb', '#92400e'), 'Lab values'),
        ('Quote and bill', mini_ui('QT-0091 to INV-1214', [('Afghan 12.5 t', '600,000'), ('Imported 8 t', '336,000'), ('Bags x10', '26,000')], 'Total Rs 962,000', '#eaf1ff', BLUE), 'A4 invoice'),
        ('Udhaar, payment', mini_ui('Madina Brick Kiln', [('Bill', '962,000'), ('Paid (bank)', '400,000'), ('On ledger', '562,000')], 'Reminder on WhatsApp'), 'On record'),
        ('Close the day', ui_report('Daily Weight Book', 'Rs 98,500', '40.0 t bought · 32.5 t sold · 0.4 t lost'), 'Profit today'),
    ])


SCENES = {
    'uptrendpos-coal-yard-ton-maund-units': ('Ton, Maund and Bag Units', 'blue', lambda: g(cy_units(), 210, 150, 1.0),
        [(60, 770, 'Bill by weight', '#2F7BD9'), (330, 770, 'Stock in ton', '#2FA455')]),
    'uptrendpos-coal-yard-quality-udhaar': ('Coal Quality and Kiln Udhaar', 'yellow', lambda: g(cy_quality_phone(), 230, 140, 1.0) + g(cy_ledger_phone(), 680, 140, 1.0),
        [(60, 780, 'GCV, ash, moisture', '#2F7BD9'), (440, 780, 'Udhaar for kilns', '#2FA455')]),
    'uptrendpos-coal-yard-pos-hardware': ('Coal Yard Hardware', 'teal',
        lambda: hardware_scene(cy_monitor, lambda: printer_with('SHAH COAL DEPOT', [('Afghan Coal 12.5 t', '600,000'), ('Imported Coal 8 t', '336,000'), ('Coal Bag 50 kg x10', '26,000')], 'Rs 962,000'),
                               cy_weight_phone, ['Windows PC', 'Barcode scanner', 'Receipt printer', 'Owner phone', 'Type-C printer']),
        [(880, 110, 'Start with a phone', '#2FA455')]),
    'uptrendpos-coal-yard-pos-process': ('Coal Yard Day, Step by Step', 'navy', scene_cy_process, [(60, 470, 'All connected', '#2FA455')]),
}

if __name__ == '__main__':
    run(SCENES)
