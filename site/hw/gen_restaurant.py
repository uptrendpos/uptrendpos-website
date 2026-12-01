"""Restaurant, Fast Food & Bakery page images (1 Dec 2026). No brand names, no aggregator logos, no floor-plan / kitchen-screen visuals
(those are Coming soon). Live: menu items with category fields, variant generator, table number on the order, kitchen slip (KOT), thermal bill.
Bill adds up: Zinger Burger 2 x 650 = 1,300 + Chicken Tikka Pizza Large / Pan 1,850 + Mint Margarita 3 x 350 = 1,050 -> Rs 4,200.
Cash session: 10,000 + 86,400 + 3,000 - 2,500 expense = 96,900.
Run: python3 gen_restaurant.py [name ...]"""
from gen_ind import g
from gen_fashion_beauty import mini_ui, ui_report, five_steps, hardware_scene
from gen_shoes_vehicle import variant_tablet, phone_list, phone_kv, counter_monitor, printer_with
from _daily_common import run


def rs_variants():
    return variant_tablet('cpRsV', 'Variant Generator', 'Size x Crust', 'Chicken Tikka Pizza · Spice level: Medium', 'Group: Pizza · Halal · Prep time 15 min',
                          'Size', ['Small', 'Medium', 'Large'], 'Crust', ['Thin', 'Pan'],
                          [('Chicken Tikka Pizza Small / Thin', 'PZ-CT-S-TH', 'Menu', 'Rs 850'), ('Chicken Tikka Pizza Medium / Pan', 'PZ-CT-M-PN', 'Menu', 'Rs 1,350'),
                           ('Chicken Tikka Pizza Large / Thin', 'PZ-CT-L-TH', 'Menu', 'Rs 1,750'), ('Chicken Tikka Pizza Large / Pan', 'PZ-CT-L-PN', 'Menu', 'Rs 1,850')],
                          '3 sizes x 2 crusts = 6 menu items, each with its own price', 'Create 6 items')


def rs_table_phone():
    return phone_kv('cpRsT', 'Dine-in order', 'Table 7 · Waiter: Bilal · 4 guests', 'Order sent to kitchen', 'Kitchen slip KOT-0412 printed · 8:42 pm',
                    [('Zinger Burger', '2 x 650'), ('Pizza Large / Pan', '1 x 1,850'), ('Mint Margarita', '3 x 350'), ('Table', 'Table 7'), ('Bill total', 'Rs 4,200')],
                    'Print bill for Table 7')


def rs_kot_phone():
    return phone_list('cpRsK', 'Kitchen slip · KOT-0412', 'Table 7 · Dine-in · 8:42 pm', [
        ('Zinger Burger', 'Spice level: Hot', 'Qty 2', '#fffbeb', '#92400e'), ('Chicken Tikka Pizza', 'Large / Pan', 'Qty 1', '#fffbeb', '#92400e'),
        ('Mint Margarita', 'Served: Chilled', 'Qty 3', '#eaf1ff', '#024691'), ('Note for the cook', 'One burger without mayo', 'Note', '#ecfdf3', '#15803d')], 'Reprint slip')


def rs_session_phone():
    return phone_kv('cpRsS', 'Cash session', 'Evening shift · Counter 1 · Hamid', 'Session closed', '5:00 pm to 1:00 am',
                    [('Opening cash', 'Rs 10,000'), ('Cash sales', 'Rs 86,400'), ('Udhaar received', 'Rs 3,000'), ('Gas cylinder expense', '- Rs 2,500'), ('Counted', 'Rs 96,900 · matched')],
                    'Send day report')


def rs_monitor():
    return counter_monitor('cpMonRs', 'Restaurant Counter', 'Search burgers, pizza, BBQ, drinks or deals',
                           [(46, 'Menu item', 'start'), (270, 'Choice', 'start'), (410, 'Qty', 'middle'), (488, 'Amount', 'end')],
                           [('Zinger Burger', 'Hot', '2', '1,300'), ('Chicken Tikka Pizza', 'Large / Pan', '1', '1,850'), ('Mint Margarita', 'Chilled', '3', '1,050')],
                           ('Table 7 · Dine-in', 'Kitchen slip KOT-0412 sent', 'Bill on WhatsApp or 80mm print'),
                           'Walk-in · Table 7', ['Cash', 'Bank', 'Udhaar'], 0, ('Cash Rs 4,200', 'Session: Evening shift'), 'Rs 4,200')


def scene_rs_process():
    return five_steps([
        ('Take the order', mini_ui('Table 7 · Dine-in', [('Zinger Burger', 'x2'), ('Pizza L / Pan', 'x1'), ('Mint Margarita', 'x3')], 'Waiter: Bilal'), 'Table number'),
        ('Kitchen slip', mini_ui('KOT-0412', [('Zinger Hot', 'x2'), ('Pizza L / Pan', 'x1'), ('Note', 'No mayo')], 'Printed for the cook', '#fffbeb', '#92400e'), 'Cook starts'),
        ('Serve and bill', mini_ui('INV-3108 · Table 7', [('Burgers', '1,300'), ('Pizza', '1,850'), ('Drinks', '1,050')], 'Total Rs 4,200', '#eaf1ff', '#024691'), 'Bill printed'),
        ('Get paid', mini_ui('Payment', [('Cash', 'Rs 4,200'), ('Bank', '—'), ('Udhaar', '—')], 'Cash session updated'), 'Cash, bank, udhaar'),
        ('Close the day', ui_report("Tonight's sales", 'Rs 89,400', '96 bills · 41 dine-in orders · 1 expense'), 'Sales and profit'),
    ])


SCENES = {
    'uptrendpos-restaurant-menu-variants': ('Menu Items, Sizes and Choices', 'blue', lambda: g(rs_variants(), 210, 150, 1.0),
        [(60, 770, 'Pizza size x crust', '#2F7BD9'), (330, 770, 'Own price each', '#2FA455')]),
    'uptrendpos-restaurant-table-kitchen-slip': ('Table Number and Kitchen Slip', 'yellow',
        lambda: g(rs_table_phone(), 230, 140, 1.0) + g(rs_kot_phone(), 680, 140, 1.0),
        [(60, 780, 'Table 7 on the order', '#2F7BD9'), (440, 780, 'Slip for the cook', '#2FA455')]),
    'uptrendpos-restaurant-pos-hardware': ('Restaurant Hardware', 'teal',
        lambda: hardware_scene(rs_monitor, lambda: printer_with('FOOD STREET GRILL', [('Zinger Burger x2', '1,300'), ('Pizza L / Pan', '1,850'), ('Mint Margarita x3', '1,050')], 'Rs 4,200'),
                               rs_session_phone, ['Windows PC', 'Barcode scanner', 'Receipt printer', 'Owner phone', 'Type-C printer']),
        [(880, 110, 'Start with a phone', '#2FA455')]),
    'uptrendpos-restaurant-pos-process': ('Restaurant Order, Step by Step', 'navy', scene_rs_process, [(60, 470, 'All connected', '#2FA455')]),
}

if __name__ == '__main__':
    run(SCENES)
