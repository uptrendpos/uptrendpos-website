# Exact 4K copies of Abdul's own flyers (18 Dec 2026)
lic_en_exact.html + lic_exact.css = Abdul's English "One-Time License. Easy Installments." flyer (1087x1600), same text and layout.
Built from `gen.py en licqist` output with text matched to his file. Render (in /home/claude/banner with banner.css, fonts, QR PNGs):
`node fit.js lic_en_exact.html UpTrendPos_OneTime_License_Installments_EN_4K.png 3.53266` -> 3840x5652 PNG.

## Monthly Plans installments flyer (18 Dec 2026)
sq_en_exact.html + sq_exact.css = Abdul's English "Monthly Plans. Easy Installments." flyer (1254x1600), same text and layout.
PNG: `W=1254 TW=1124 node fit2.js sq_en_exact.html UpTrendPos_Monthly_Plans_Installments_EN_4K.png 4` -> 5016x6400.
Print PDF (vector, sharp at any size): `node pdf2.js sq_en_exact.html out.pdf 1254 1600 1124`; license: `node pdf2.js lic_en_exact.html out.pdf 1087 1600 973`.
Plan feature banners (Basic/Pro/Enterprise) are Abdul's own 4320x5400 PNGs (site/plan-banners/v3_en_source); print PDFs wrap them losslessly at 300 dpi (img2pdf).
