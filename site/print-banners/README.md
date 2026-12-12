# Print banners (2 Dec 2026, Urdu RTL 12 Dec 2026)
Monthly + one-time pricing, one-time terms (back side), and the two installment flyers, EN + UR, 3393x4800.
Kinds: monthly | onetime | terms | setupqist (monthly plans, setup fee in 2 installments) | licqist (one-time license in 4 installments).
Urdu (12 Dec): same blocks as English, but every Urdu text starts from the RIGHT (rtl inside each card/box); reading order
also starts on the right (Basic card on the right, terms card 1 top-right, WhatsApp QR on the right). Installment amounts are print/social only, never on the website.
Build: copy poppins-latin-*.woff2 from kit/assets/fonts and the full Jameel Noori woff2 as jnn.woff2 here, then
`python3 gen.py <en|ur> <kind>` and `node shotq.js out_<kind>_<lang>.html out.png 3` (prints overflow issues and block positions).
Social copy (whole A4 inside a 4:5 frame, nothing cut on Facebook/Instagram): `node social.js out.png out_Social_4x5.png <navy %: 27.6 pricing, 20.6 terms>`.
