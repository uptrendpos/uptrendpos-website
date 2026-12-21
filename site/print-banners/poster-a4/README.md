# A4 wall poster v2, English + Urdu (21 Dec 2026)
Three equal parts: header (Point of Sale Software), 14 main business types + "not listed? contact us", green contact footer with WhatsApp QR.
Print only. Needs `npm i lucide-static@0.468.0`, `pip install segno`, Poppins woff2 files and the full Jameel Noori Nastaleeq font as `jnn.woff2` (npm package jameel-noori, fonts/jameel-noori-nastaleeq4.woff2) next to gen2.py.
- `python3 gen2.py en|ur [bleed|social]` -> poster_<lang>[_bleed|_social].html (social = native 4:5, 1280x1600, render at scale 1.6875 for 2160x2700)
- PNG 8K 6786x9600: `node shot2.js poster_en.html out.png 1131 1600 6` (4K: scale 3)
- PDF A4: `node pdf.js poster_en.html out.pdf 1131 1600 210mm 297mm`; bleed: `node pdf.js poster_en_bleed.html out.pdf 1165 1634 216mm 303mm`
- Urdu: dir=rtl sits on <body>, not <html>, or the scaled PDF shifts sideways.
