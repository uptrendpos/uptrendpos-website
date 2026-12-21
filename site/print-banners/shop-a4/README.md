# A4 shop banner: 37 business types (21 Dec 2026)
Print only, never on the website. Needs `npm i lucide-static@0.468.0` and the Poppins woff2 files next to gen.py.
Footer QR opens WhatsApp 0319 2223292 with "UpTrendPos free demo" (needs `pip install segno`); scan-tested on the PNG and both PDFs.
- `python3 gen.py` -> shop_a4.html, `python3 gen.py bleed` -> shop_a4_bleed.html (3 mm bleed)
- PNG 3393x4800: `node shot.js shop_a4.html out.png 1131 1600 3`
- PDF A4: `node pdf.js shop_a4.html out.pdf 1131 1600 210mm 297mm`; bleed: `node pdf.js shop_a4_bleed.html out.pdf 1165 1634 216mm 303mm`
- Catalog figures = uptrendpos.com Catalog Counts on 21 Dec 2026; update CATALOG in gen.py when they change.
