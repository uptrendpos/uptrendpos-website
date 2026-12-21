# UpTrendPos: Urdu banner and poster design standard

Set by Abdul on 21 Dec 2026, from the A4 wall poster (English + Urdu). Every future Urdu ad, banner, poster or flyer uses this font, these rules and this design language, unless Abdul says otherwise.

Reference design: `site/print-banners/poster-a4/` (generator `gen2.py`, run `python3 gen2.py ur`). Final files: `UpTrendPos_POS_Poster_A4_Urdu_8K.png` and `UpTrendPos_POS_Poster_A4_English_8K.png` (6786 x 9600).

---

## 1. Font

- **Urdu: Jameel Noori Nastaleeq**, the full font (npm package `jameel-noori`, file `fonts/jameel-noori-nastaleeq4.woff2`). Do not use the cut-down website font: it is missing letters.
- **English words and numbers inside Urdu** (FBR, phone numbers, uptrendpos.com, 7): Poppins, kept left-to-right inside the Urdu line.
- English version: Poppins 400-800.

## 2. Urdu text rules (the mistakes we fixed; never repeat them)

| Rule | Why |
|---|---|
| **No fake bold.** Jameel Noori has only one weight. Never thicken it with an outline (`-webkit-text-stroke`) or let the browser make bold (`font-weight: 700/800` without `font-synthesis: none`). | Fake bold made the dots (nuqte) and letters run into each other: پوائنٹ, آف (alif-madda and fe), سافٹ ویئر all merged. |
| Make Urdu text stand out with **size**, not thickness. Urdu sizes are about 1.3-1.5 times the English size. | Nastaleeq is hard to read when small. |
| **Line height 1.5-1.8** for Urdu. | Nastaleeq is tall; tighter lines make words sit inside each other. |
| **Word spacing**: about 0.2 em in body text, 0.1 em in small tiles. Never letter-spacing. | Words must not touch, but must not look scattered either. Letter-spacing breaks the joined letters. |
| Headline words: normal word gap only. Check the gap on the **final** image, not only the preview. | "سیل" ends with a long tail, so the gap looks bigger than it measures. Fixed at 4 px between سیل and سافٹ ویئر. |
| No yellow highlighter bar under Urdu words. | Abdul removed it. |
| Text always starts from the right (RTL); logo and icons on the right side. Set `dir="rtl"` on `<body>`, not `<html>`. | RTL on `<html>` shifts the page sideways in the print PDF. |

## 3. Urdu wording

- **"7 دن فری ٹرائل"**: English words written in Urdu letters, not "مفت آزمائش".
- **No alif at the start** of English loan words: **سٹور، سٹاک، سکین، سپیئر**. Never write اسٹور، اسٹاک، اسکین، اسپیئر.
- Shop setup line: **"دکان کا مکمل سیٹ اپ ہم کرتے ہیں: آئٹمز، سٹاف اور پرنٹر"** (not "پروڈکٹس، یوزرز").
- Headline: **پوائنٹ آف سیل سافٹ ویئر** on one line; سافٹ ویئر in green.
- Brand is always "UpTrendPos" (the logo artwork stays as it is). Main number 0319 2223292, always with 0315 1777384 next to it.

## 4. Design language (both languages)

- **A4 portrait, three equal parts** (header / centre / footer, one third each).
- **Header**: light background with a dot pattern (24 px grid) and soft green and blue glows; logo in a white card; yellow pill "7-day free trial" / "7 دن فری ٹرائل"; headline centred and as wide as the page allows; one sub-line; three white chips with a coloured border and a solid coloured icon block (blue, green, orange). Blue-yellow-green strip under the header.
- **Centre**: "Made for your business" / "آپ کے کاروبار کے لیے"; a 4 x 4 grid of tiles with an icon in a tinted square. The 14 main types: Pharmacy, Grocery & Mart, Solar, Electronics, Seeds & Fertilizer, Restaurants, Cosmetics, Clothing, Shoes & Footwear, Mobile Shops, Hardware & Sanitary, Paint Shops, Auto Spare Parts, Vehicle Showrooms. The last wide tile is light yellow with a dashed border, no icon: "Don't see your business? We set up many more. Contact us" / "آپ کا کاروبار یہاں نہیں؟ اور بھی بہت سے کاروبار، رابطہ کریں".
- **Footer**: green gradient with a white dot pattern; a large WhatsApp QR (navy rounded dots, green finder centres, WhatsApp icon in the middle, opens wa.me/923192223292 with "UpTrendPos free demo"); demo line as wide as the phone number; number very large; second number in a white pill, smaller than the first; bottom bar with a yellow check, the setup line and uptrendpos.com in yellow.
- **Never on a poster**: social icons, a list of all business types with counts, the business-type total, competitor names, fee amounts.
- Blue only as an accent: a large dark-blue area prints muddy and is hard to read on a wall.

## 5. Output and print

- Deliver **8K PNG (6786 x 9600)** of both languages in **one zip**, no PDF unless asked. (PNG 8K zip is about 35 MB; the same images as JPG 95% are about 8 MB with no visible difference.)
- For a print shop: white **vinyl sticker** with **matte lamination**, removable glue if the shop wants it; 3 mm bleed version if the printer asks.
- Before delivery: scan the QR on the final file, check that no Urdu dots or letters touch, and check the headline gap on the final image.
