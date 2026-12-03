"""Carpet, Rug & Flooring page images. No brands, no serial or warranty, no room-size calculator (square feet typed on the bill).
"Fitting charge" only (never installation). Bills add up:
Counter = runner 6 m x 900 = 5,400 + rug 1 x 28,000 = 28,000 + edge strip 20 ft x 30 = 600 + fitting charge 1 x 1,500 = 1,500 = 35,500.
Receipt (3 lines) = 5,400 + 28,000 + 1,500 = 34,900.
Quote QT-0526 = carpet 224 sq ft x 160 = 35,840 + underlay 224 sq ft x 40 = 8,960 + edge strip 60 ft x 30 = 1,800 + fitting charge 5,000 = 51,600;
advance 20,000; balance 31,600.
Run: python3 gen_carpet.py [name ...]"""
from gen_ind import g
from gen_fashion_beauty import mini_ui, ui_report, five_steps, hardware_scene
from gen_shoes_vehicle import phone_list, counter_monitor, printer_with
from gen_electrical_baby import unit_tablet
from _daily_common import run

BLUE = '#024691'


def cp_units():
    return unit_tablet('cpCpU', 'Units and Packing', 'Sq ft · Metre · Piece', 'One item, sold the way you sell it', 'Buy by the roll or box, sell by sq ft, metre, foot or piece',
                       [('Wall-to-wall Carpet', 'Roll 1,200 sq ft', 'Sq ft', '3,600 sq ft', 'Rs 160'), ('Vinyl Flooring', 'Roll 540 sq ft', 'Sq ft', '1,620 sq ft', 'Rs 120'),
                        ('Laminate Flooring', 'Box 22 sq ft', 'Sq ft', '880 sq ft', 'Rs 280'), ('Runner Carpet', 'Roll 25 metre', 'Metre', '75 metre', 'Rs 900'),
                        ('Edge Strip', 'Length 10 ft', 'Foot', '600 ft', 'Rs 30'), ('Rug Medallion 5x8', 'Piece', 'Piece', '14 pcs', 'Rs 28,000')],
                       'Stock drops in sq ft, metre or pieces on every sale', 'Sell 224 sq ft carpet')


def cp_quote_phone():
    return phone_list('cpCpQ', 'Quotation QT-0526', 'Drawing room · Ayesha Khan', [
        ('Carpet 224 sq ft', 'Rs 160 per sq ft', 'Rs 35,840', '#eaf1ff', BLUE), ('Underlay 224 sq ft', 'Rs 40 per sq ft', 'Rs 8,960', '#eaf1ff', BLUE),
        ('Edge strip 60 ft + fitting', 'Rs 1,800 + Rs 5,000', 'Rs 6,800', '#eaf1ff', BLUE), ('Total', 'Sent on WhatsApp', 'Rs 51,600', '#ecfdf3', '#15803d')], 'Convert to sale')


def cp_ledger_phone():
    return phone_list('cpCpL', 'Customer ledger', 'Ayesha Khan · 0321 4455667', [
        ('Quotation QT-0526', '2 Dec · agreed', 'Rs 51,600', '#eaf1ff', BLUE), ('Advance received', '3 Dec · cash', '-Rs 20,000', '#ecfdf3', '#15803d'),
        ('Final bill INV-4172', '6 Dec · from quote', 'Rs 51,600', '#eaf1ff', BLUE), ('Balance due', 'Statement on WhatsApp', 'Rs 31,600', '#fffbeb', '#92400e')], 'Receive payment')


def cp_monitor():
    return counter_monitor('cpMonCp', 'Carpet Counter', 'Search carpet, rug or flooring, or scan barcode',
                           [(46, 'Item', 'start'), (250, 'Qty / unit', 'start'), (400, 'Rate', 'middle'), (488, 'Amount', 'end')],
                           [('Runner Carpet', '6 metre', '900', '5,400'), ('Rug Medallion 5x8 Red', '1 piece', '28,000', '28,000'),
                            ('Edge Strip', '20 foot', '30', '600'), ('Fitting charge', '1 service', '1,500', '1,500')],
                           ('Metre, foot and piece on one bill', 'Fitting charge as a service line', 'Stock drops in the unit you sell'),
                           'Imran Qureshi · 0300 6677889', ['Cash', 'Bank', 'Udhaar'], 0, ('Fitting charge Rs 1,500', 'Service line on the bill'), 'Rs 35,500')


def scene_cp_process():
    return five_steps([
        ('Receive stock', mini_ui('GRN-0512 · Supplier', [('Carpet roll x 3', '3,600 sq ft'), ('Runner roll x 3', '75 m'), ('Rugs 5x8', '14 pcs')], 'Stock and cost updated'), 'Rolls into sq ft'),
        ('Send the quote', mini_ui('QT-0526', [('Carpet 224 sq ft', '35,840'), ('Underlay', '8,960'), ('Strip + fitting', '6,800')], 'Sent on WhatsApp', '#eaf1ff', BLUE), 'A4 quotation'),
        ('Take the advance', mini_ui('Ayesha Khan', [('Quote', '51,600'), ('Advance', '20,000'), ('Paid by', 'Cash')], 'On the customer ledger', '#fffbeb', '#92400e'), 'Advance on record'),
        ('Final bill', mini_ui('INV-4172', [('From quote', 'QT-0526'), ('Bill', '51,600'), ('Balance due', '31,600')], 'Made in one tap'), 'Quote to sale'),
        ('See profit', ui_report("Today's sales", 'Rs 2,14,800', '18 bills · 4 quotes · 2 advances'), 'Sales, stock and profit'),
    ])


SCENES = {
    'uptrendpos-carpet-shop-units-sqft': ('Sq ft, Metre, Piece', 'blue', lambda: g(cp_units(), 210, 150, 1.0),
        [(60, 770, 'Carpet by the sq ft', '#2F7BD9'), (330, 770, 'Rugs by the piece', '#2FA455')]),
    'uptrendpos-carpet-shop-quotation-fitting': ('Quotation and Advance', 'yellow', lambda: g(cp_quote_phone(), 230, 140, 1.0) + g(cp_ledger_phone(), 680, 140, 1.0),
        [(60, 780, 'Measure, quote, then sell', '#2F7BD9'), (440, 780, 'Advance on the ledger', '#2FA455')]),
    'uptrendpos-carpet-shop-pos-hardware': ('Carpet Shop Hardware', 'teal',
        lambda: hardware_scene(cp_monitor, lambda: printer_with('CITY CARPET HOUSE', [('Runner 6 m', '5,400'), ('Rug 5x8 x1', '28,000'), ('Fitting charge', '1,500')], 'Rs 34,900'),
                               cp_ledger_phone, ['Windows PC', 'Barcode scanner', 'Receipt printer', 'Owner phone', 'Type-C printer']),
        [(880, 110, 'Start with a phone', '#2FA455')]),
    'uptrendpos-carpet-shop-pos-process': ('Carpet Job, Step by Step', 'navy', scene_cp_process, [(60, 470, 'All connected', '#2FA455')]),
}

if __name__ == '__main__':
    run(SCENES)
