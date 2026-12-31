"""Lace, Button & Tailoring Material page images (31 Dec 2026). No brands, no real shop. Figures add up:
Counter bill INV-1048 = Shuttle lace 10 gaz x 70 = 700 + metal button 12 x 15 = 180 + nalki 2 x 30 = 60 = 940; received 500; remaining 440.
Stock: Shuttle 8 rolls x 20 gaz = 160 gaz; after the sale 150. Buttons 5 packets x 100 = 500; after 488. Nalki 8 boxes x 12 = 96; after 94.
Run: python3 gen_lace.py [name ...]"""
from gen_ind import g, t, shadow
from gen_fashion_beauty import mini_ui, ui_report, five_steps, hardware_scene
from gen_shoes_vehicle import phone_list, phone_kv, counter_monitor, printer_with
from gen_electrical_baby import unit_tablet
from _daily_common import run

BLUE, NAVY = '#024691', '#10224A'


# ---------------------------------------------------------------- shop goods (drawn, no brands)
def lace_tail(x, y, w, h, body, line):
    """A strip of lace: net pattern, flower eyelets, scalloped right edge."""
    n = int(h // 26)
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{body}"/>']
    for i in range(n):
        cy = y + 13 + i * 26
        o += [f'<circle cx="{x+w}" cy="{cy}" r="13" fill="{body}" stroke="{line}" stroke-width="1.6"/>', f'<circle cx="{x+w+3}" cy="{cy}" r="4" fill="none" stroke="{line}" stroke-width="1.5"/>',
              f'<circle cx="{x+w/2}" cy="{cy}" r="3.2" fill="{line}"/>']
        for dx, dy in ((0, -8), (0, 8), (-8, 0), (8, 0)):
            o.append(f'<circle cx="{x+w/2+dx}" cy="{cy+dy}" r="3.6" fill="none" stroke="{line}" stroke-width="1.5"/>')
    o += [f'<line x1="{x+4}" y1="{y}" x2="{x+4}" y2="{y+h}" stroke="{line}" stroke-width="1.6" stroke-dasharray="4 4"/>', f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+h}" stroke="{line}" stroke-width="2"/>']
    return ''.join(o)


def lace_roll(x, y, r, body, line, tail=0):
    """Roll of lace seen from the side with its end hanging down."""
    o = [f'<ellipse cx="{x}" cy="{y+r+4}" rx="{r*.95}" ry="9" fill="url(#gShadow)"/>']
    if tail:
        o.append(lace_tail(x + r - 34, y, 34, tail, body, line))
    for i in range(16):
        import math
        a = i * math.pi / 8
        o.append(f'<circle cx="{x+math.cos(a)*r:.1f}" cy="{y+math.sin(a)*r:.1f}" r="{r*.17:.1f}" fill="{body}" stroke="{line}" stroke-width="1.6"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{body}" stroke="{line}" stroke-width="2"/>')
    for k in (.86, .74, .62, .5):
        o.append(f'<circle cx="{x}" cy="{y}" r="{r*k:.1f}" fill="none" stroke="{line}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    o += [f'<circle cx="{x}" cy="{y}" r="{r*.36:.1f}" fill="#e7d3b0" stroke="#c3a573" stroke-width="2"/>', f'<circle cx="{x}" cy="{y}" r="{r*.22:.1f}" fill="#8a6a3c"/>']
    return ''.join(o)


def nalki(x, y, c, dark, s=1.0):
    """Thread reel."""
    o = [f'<g transform="translate({x} {y}) scale({s})">', '<ellipse cx="30" cy="112" rx="36" ry="7" fill="url(#gShadow)"/>', '<rect x="0" y="0" width="60" height="14" rx="6" fill="#f3e4c8" stroke="#cdb283"/>',
         f'<rect x="7" y="13" width="46" height="84" rx="5" fill="{c}"/>']
    for i in range(10):
        o.append(f'<line x1="7" y1="{20+i*8}" x2="53" y2="{17+i*8}" stroke="{dark}" stroke-width="1.6" opacity=".55"/>')
    o += ['<rect x="0" y="96" width="60" height="14" rx="6" fill="#f3e4c8" stroke="#cdb283"/>', '</g>']
    return ''.join(o)


def button(x, y, r, c, rim):
    k = r * .28
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{rim}" stroke-width="2.4"/><circle cx="{x}" cy="{y}" r="{r*.7:.1f}" fill="none" stroke="{rim}" stroke-width="1.6"/>'
            + ''.join(f'<circle cx="{x+dx*k:.1f}" cy="{y+dy*k:.1f}" r="{r*.11:.1f}" fill="{rim}"/>' for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1))))


def button_tray(x, y):
    o = [f'<rect x="{x}" y="{y}" width="250" height="96" rx="16" fill="#fff" stroke="#d6deea" stroke-width="2"/>']
    cs = [('#f4c542', '#a87a10'), ('#dfe4ec', '#8b95a6'), ('#2F7BD9', '#0b3f86'), ('#f29bb2', '#b14a6a'), ('#ffffff', '#94a3b8'), ('#2FA455', '#14622f')]
    for i in range(12):
        c, r = cs[(i * 5 + i // 6) % 6]
        o.append(button(x + 28 + (i % 6) * 39, y + 28 + (i // 6) * 40, 15, c, r))
    return ''.join(o)


# ---------------------------------------------------------------- app screens
def lc_units():
    return unit_tablet('cpLcU', 'Stock', 'Gaz and piece', 'Lace in gaz, buttons in pieces', 'You type how many gaz are in your roll and how many pieces in your packet',
                       [('Shuttle Lace Medium White', 'Roll 20 gaz', 'Gaz', '160 gaz', 'Rs 70'), ('Milky Lace Small', 'Roll 40 gaz', 'Gaz', '92.5 gaz', 'Rs 55'),
                        ('Cut Dana Lace Large', 'Gaz', 'Gaz', '36.25 gaz', 'Rs 350'), ('Bukram', 'Roll 50 gaz', 'Gaz', '140 gaz', 'Rs 90'),
                        ('Metal Button Golden', 'Packet 100 pcs', 'Piece', '500 pcs', 'Rs 15'), ('Nalki Thread White', 'Box 12 pcs', 'Piece', '96 pcs', 'Rs 30')],
                       'Stock drops in gaz and pieces on every bill', 'Sell 10 gaz')


def lc_fields_phone():
    return phone_kv('cpLcF', 'Shuttle Lace Medium', 'Lace details', 'Rs 70 per gaz', '160 gaz in stock · Roll 20 gaz',
                    [('Lace type', 'Shuttle'), ('Lace size', 'Medium'), ('Made in', 'Pakistan'), ('Lace colour', 'White'), ('Design no', 'D-118'), ('Purchase rate', 'Rs 50')], 'Save item')


def lc_khata_phone():
    return phone_list('cpLcK', 'Customer khata', 'Rabia Aslam · 0300 1234567', [
        ('Bill INV-1048', '31 Dec · lace, buttons', 'Rs 940', '#eaf1ff', BLUE), ('Received', '31 Dec · cash', '-Rs 500', '#ecfdf3', '#15803d'),
        ('Remaining', 'Added to udhaar', 'Rs 440', '#fffbeb', '#92400e'), ('Statement', 'Send on WhatsApp', 'Send', '#ecfdf3', '#15803d')], 'Receive payment')


def lc_monitor():
    return counter_monitor('cpMonLc', 'Lace Counter', 'Search lace, button or design number, or scan barcode',
                           [(46, 'Item', 'start'), (270, 'Quantity', 'start'), (400, 'Rate', 'middle'), (488, 'Amount', 'end')],
                           [('Shuttle Lace Medium White', '10 gaz', '70', '700'), ('Metal Button Golden', '12 pieces', '15', '180'), ('Nalki Thread White', '2 pieces', '30', '60')],
                           ('Gaz and pieces on one bill', 'Type 10, 2.5 or 0.25 gaz', 'Stock left: 150 gaz of Shuttle lace'),
                           'Rabia Aslam · 0300 1234567', ['Cash', 'Bank', 'Udhaar'], 0, ('Received Rs 500', 'Remaining Rs 440 on khata'), 'Rs 940')


def lc_printer():
    return printer_with('CITY LACE HOUSE', [('Lace 10 gaz x 70', '700'), ('Button 12 x 15', '180'), ('Nalki 2 x 30', '60')], 'Rs 940')


# ---------------------------------------------------------------- scenes
def scene_counter():
    W = '#ffffff'
    shelf = ['<rect x="905" y="170" width="250" height="14" rx="6" fill="#c89a5b"/>', '<rect x="905" y="352" width="250" height="14" rx="6" fill="#c89a5b"/>',
             lace_roll(962, 122, 42, '#fdf1f5', '#d98aa5'), lace_roll(1082, 122, 42, '#eef9f1', '#6fb98a'),
             nalki(920, 240, '#e5484d', '#8f1d22'), nalki(990, 240, '#2F7BD9', '#0b3f86'), nalki(1060, 240, '#f4c542', '#a87a10')]
    counter = ['<rect x="-10" y="742" width="1220" height="170" fill="#d9ae72"/>', '<rect x="-10" y="742" width="1220" height="16" fill="#f0cf9c"/>', '<rect x="-10" y="758" width="1220" height="5" fill="#b98b4e" opacity=".6"/>']
    return ''.join(shelf + counter + [
        g(lc_units(), 60, 150, 1.0),
        g(lc_printer(), 868, 470, .62),
        lace_roll(104, 708, 58, W, '#8fa3bf', 140), lace_roll(262, 712, 52, '#fff7e0', '#d3a83c', 126),
        button_tray(392, 776), nalki(700, 640, '#2FA455', '#14622f', 1.0), nalki(772, 640, '#8b5e3c', '#4a2f1b', 1.0)])


def scene_fields():
    return g(lc_fields_phone(), 190, 130, 1.05) + g(lc_khata_phone(), 650, 130, 1.05) + lace_roll(92, 640, 56, '#ffffff', '#8fa3bf', 150) + lace_roll(1108, 300, 48, '#fdf1f5', '#d98aa5', 130) + nalki(1068, 560, '#2F7BD9', '#0b3f86', 1.0)


def scene_process():
    return five_steps([
        ('Add items', mini_ui('New item', [('Lace type', 'Shuttle'), ('Colour', 'White'), ('Rate per gaz', 'Rs 70')], 'Saved with design number'), 'Laces, buttons, nalki'),
        ('Enter stock', mini_ui('Purchase · Supplier', [('Shuttle, 8 rolls x 20', '160 gaz'), ('Metal button, 5 packets', '500 pcs'), ('Nalki, 8 boxes', '96 pcs')], 'Stock and cost updated'), 'Rolls into gaz'),
        ('Type the gaz', mini_ui('INV-1048', [('Lace 10 gaz x 70', '700'), ('Button 12 x 15', '180'), ('Nalki 2 x 30', '60')], 'Total Rs 940', '#eaf1ff', BLUE), 'Amount ready at once'),
        ('Send the bill', mini_ui('Rabia Aslam', [('Total', 'Rs 940'), ('Received', 'Rs 500'), ('Remaining', 'Rs 440')], 'Printed and on WhatsApp'), 'Balance on the khata'),
        ('See profit', ui_report("Today's sales", 'Rs 48,600', '37 bills · 212 gaz lace · 640 buttons'), 'Sales, stock and profit'),
    ])


SCENES = {
    'uptrendpos-lace-shop-sell-by-gaz': ('Lace by Gaz', 'yellow', scene_counter, [(620, 92, '1 roll = 20 gaz', '#2FA455')]),
    'uptrendpos-lace-shop-fields-khata': ('Lace Details and Khata', 'blue', scene_fields, [(60, 800, 'Find any lace in seconds', '#2F7BD9'), (820, 790, 'Balance Rs 440', '#FAE814')]),
    'uptrendpos-lace-shop-pos-hardware': ('Lace Shop Hardware', 'teal',
        lambda: hardware_scene(lc_monitor, lc_printer, lc_khata_phone, ['Windows PC', 'Barcode scanner', 'Receipt printer', 'Owner phone', 'Type-C printer']),
        [(880, 110, 'Start with a phone', '#2FA455')]),
    'uptrendpos-lace-shop-pos-process': ('Lace Shop, Step by Step', 'navy', scene_process, [(60, 470, 'All connected', '#2FA455')]),
}

if __name__ == '__main__':
    run(SCENES)
