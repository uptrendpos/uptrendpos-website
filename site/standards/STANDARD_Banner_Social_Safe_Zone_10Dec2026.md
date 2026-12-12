# Standard: Banner Social Safe Zone (UpTrendPos)

Decided by Abdul on 10 Dec 2026, after a job banner posted on Facebook lost its logo at the top and its contact footer at the bottom. Applies to every banner from now on: ads, posts, print and job banners, English and Urdu.

## Why banners get cut
- Facebook and Instagram show a portrait image at most 4:5 (width x 1.25) in the feed. A taller image is cropped evenly at the top and the bottom.
- A4 portrait (1131 x 1600 design px) shown at 4:5 keeps 1131 x 1414, so about 93 px is cut from the top and 93 px from the bottom.
- The Instagram profile grid also crops the sides by about 34 px.

## The rules
1. **Top and bottom safe margin.** Only background may sit in the top and bottom bands. For A4 1131 x 1600, all content (logo, kicker, headline, text, cards, CTA, QR codes, phone numbers, website) stays inside y 108 to 1492. For other heights, the safe band is (height - width x 1.25) / 2 plus at least 15 px.
2. **Side margin.** Keep content at least 48 px from the left and right edges (60 px for 4:5 ads).
3. **Logo position.** The logo sits in a header row inside the safe zone: on the LEFT for English banners and on the RIGHT for Urdu banners. The kicker or badge sits on the other side of the same row.
4. **Footer.** The CTA, QR codes and contact numbers end above the bottom safe line. Decorative colour bars may run to the edge because losing them does not matter.
5. **Check before sending.** Render the banner, draw the two 4:5 crop lines and confirm nothing important crosses them. For the job banners, `site/jobs/shot_job.js` reports `safe: ok`, `over: 0` and the remaining slack.
6. **Native 4:5 is still the first choice for ads and posts.** Use 2160 x 2700 (Meta upload copy 1640 x 2048). The safe margin rule covers every format that is taller than 4:5, such as A4 print banners shared on social media.
7. **Upload PNG to Facebook,** because Facebook blurs JPG.
8. **Urdu.** Urdu keeps the English design and sections, but everything starts from the RIGHT (Abdul, 12 Dec 2026): logo right, text right-to-left and right-aligned, first card / first plan / first step on the right, ticks on the right; phone numbers stay in LTR order. Proofread every rendered Urdu line at zoom before sending: no merged nuqtas, and numbers in the correct order (add RLM U+200F around separators between numbers).
