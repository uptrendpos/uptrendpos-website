# HANDOFF: uptrendpos.com website automation and Site Kit (17 Nov 2026)

This file is the restart point for a new chat about the uptrendpos.com website. Read it first, then the website repo HANDOFF.md (sections 12-15) and LOG.md.

## 1. Where everything lives
| What | Where |
|---|---|
| Website source (builders, Site Kit plugin, automation) | GitHub `uptrendpos/uptrendpos-website` (private): `site/` builders + images, `kit/uptrendpos-site-kit/` plugin, `site/automation/` (queue.json, FACTS.md, DAILY_RUNBOOK.md, daily.py, config.json), `LOG.md` |
| Public assets read by the plugin | GitHub `uptrendpos/uptrendpos-site-assets` (public): `pages/<slug>.html`, `img/*.webp`, `plugin/uptrendpos-site-kit-<ver>.zip` |
| Plugin asset source option | `https://raw.githubusercontent.com/uptrendpos/uptrendpos-site-assets/main/` |
| Design reference docs | `claude/CONTENT_STRATEGY_Website_Copy_Playbook_27Oct2026.md`, `claude/DESIGN_Business_Type_Card_Ribbon_11Nov2026.md`, `claude/HANDOFF_Website_SiteKit_v1_20Oct2026.md` (sections 12-15) |

## 2. Live site state (checked 17 Nov 2026)
- UpTrendPos Site Kit **1.9.0** live (8 Dec: guide phone-jump fix + pricing installments, sections 16-17; 1.8.9: user guide EN+UR + features +17, section 16; 1.8.8: see section 15 for 1.7.9-1.8.8: catalog counts, delete-account page, printing studio, Instagram strip, TikTok). 1.7.8 (2 Dec: features page + nav, plan lists from the app, section 14). 1.7.6/1.7.7 (1 Dec: Restaurants "New" menu tag, section 14). 1.7.5 (1 Dec: restaurant / coal yard / carpet business types, section 13). 1.7.4 (30 Nov: plans Basic/Pro/Enterprise + One-Time License Terms page, section 12). 1.7.3 (27 Nov: second phone number). 1.7.2 (26 Nov: Urdu twins + daily Urdu task, section 11). 1.6.9 (25 Nov: /ur/ Urdu Home + language switch, download folders, ribbon removed; see section 10). 1.6.6 (23 Nov: Home-only card ribbon v2, Urdu page styles/fonts). Before: 1.6.4 (23 Nov: 7-day trial text, `/replace` endpoint; 1.6.3 = security headers + blog styles; 1.6.2 = prices, `/page` accepts `home`) (WP 7.1.4, PHP 8.3, Hello Elementor, Elementor 4.3.6, Rank Math, UpdraftPlus, WP-Optimize).
- LiteSpeed Cache is **deactivated**; WP-Optimize is the cache. The plugin purge clears both.
- WPVibe plugin is **no longer installed**. Site work goes through the **"UpTrendPos" WordPress connector** (AGRSoft MCP Server plugin: wp_rest_request, wp_options, wp_plugins, wp_run_cron, wp_purge_cache...).
- Industries menu: fixed short list of 9 types in 3 columns + "+N more business types" link (registry `menu`). New verticals never grow the menu.
- Card ribbon and the old Urdu overview page were removed on 25 Nov; Urdu = /ur/ (Urdu copy of Home) with an EN/UR switch in the header (section 10).

## 3. Site Kit REST API (namespace utpk/v1)
| Endpoint | Use |
|---|---|
| GET /status | version, last_backup, every business type with page_id, status, designed, live |
| POST /backup `{"now":true}` | runs UpdraftPlus inside the request (~30-60 s), returns done:true. Without now it schedules WP-Cron, which did NOT fire on its own on 11 Nov |
| POST /media `{name,url,alt}` | adds or replaces an image in uploads root, never makes -1/-2 copies |
| POST /page `{slug,html_url,publish}` | (slugs: business types, core pages, and `home` since 1.6.2) puts page code in the Elementor HTML widget, publishes, fills Rank Math + featured image, purges cache |
| POST /media-cleanup `{"apply":true}` | removes duplicate/unused uptrendpos-*.webp older than 48 h |
| POST /replace `{pairs:[{find,replace}],apply}` | (1.6.4) plain-text find/replace on all UpTrendPos pages + blog posts + Rank Math title/description; dry run without apply |
| POST /self-update `{"version":"x.y.z"}` | admins only: installs a NEWER Site Kit from asset repo `plugin/uptrendpos-site-kit-<ver>.zip` (zip and version checked). Raw GitHub caches ~5 min, so publish a new version number rather than re-using one |

Plugin release steps: edit `kit/`, bump `UTPK_VERSION` + header + readme, `php -l`, zip `uptrendpos-site-kit/` folder to the assets repo `plugin/`, push both repos, backup (`/backup {"now":true}`), then `/self-update`.

## 4. Daily page automation
- Scheduled task "UpTrendPos daily industry page" (trig_01PU1dBHeyE2hfiPkAMq6tSp): every day 07:47 PKT, 1 page, live by ~08:00, push + email notification, auto approval. Re-enabled 1 Dec 2026 for Coal Yard (2 Dec) and Carpet (3 Dec), see section 13; then one feature-update run per day (section 14).
- Prompt updated 17 Nov: use the "UpTrendPos" connector for the four allowed utpk/v1 writes (WPVibe gone); backup with `{"now":true}`.
- Missed days: 12, 15 and 16 Nov left no trace (no page, no log) - most likely the run could not reach a WordPress tool. Watch the next notifications.
- Queue: all 21 original types published by 26 Nov; restaurant built by hand 1 Dec; coal + carpet queued; then update entries meat, fertilizer, hardware, furniture.
- Other scheduled tasks: "UpTrendPos daily social post" is **paused** (since 5 Nov).

## 5. Standing rules (do not break)
- 1 page a day at 8 am PKT; publish directly when the gates pass; notification only.
- Content only from FACTS.md + queue entry; unbuilt features only with the grey "Coming soon" tag; plan tags Pro+ / Enterprise only (since 30 Nov 2026).
- Never on the site: any fee AMOUNT besides plan prices (setup/training fee, one-time license price, yearly support, visit charges; saying a setup fee exists with "contact us for the amount" is allowed since 30 Nov), competitor names, AGR, "FBR approved/certified", customer counts, product brand names, iOS app, free plan, internal ledger-check tool names.
- Header menu stays short (9 top types); Home and the hub always list and link every live type automatically.
- Media library always clean: no duplicates, only used images.
- Always take a backup before plugin changes or publishing.
- Simple English for Pakistani shop owners, brand "UpTrendPos", Rs for money.

## 6. Open items
1. Watch that the 18 Nov run (tyre-shop-pos-software) publishes through the UpTrendPos connector; if it fails, check the notification and the trigger's connectors.
2. After the queue finishes: decide the next content plan (feature pages, blog, Marriage Hall / Generators verticals once active).
3. Social post automation stays paused until Abdul says resume.

## 7. Price change 17 Nov 2026
- Plans now: Premium Rs 1,000, Enterprise Rs 2,000, Custom Rs 5,000 a month (yearly 12,000 / 24,000 / 60,000; first year with 10% off 10,800 / 21,600 / 54,000). (Names changed 30 Nov - see section 12.)
- Updated live: /pos-software-pricing/ (cards, yearly toggle, table, FAQ, Rank Math description), Home FAQ, About FAQ, schema offers, llms.txt. Page code in asset repo `pages/pos-software-pricing.html`, `pages/about-uptrendpos.html`, `pages/home.html`; sources in website repo `site/core/`.
- Pricing flyer re-made in 4K with only the prices changed (installation charges unchanged on the flyer; never on the website).

## 8. Free trial 14 -> 7 days (23 Nov 2026)
- Abdul's decision: the free trial is **7 days** everywhere on the site; everything else unchanged.
- Site Kit **1.6.4** live (built on the 1.6.3 security/blog release; repo `kit/` now matches the live plugin, including `inc/security.php`). Header badge, menu drawer, footer CTA, page animations, download-button note and llms.txt say 7-day.
- New endpoint **POST /utpk/v1/replace** `{pairs:[{find,replace}], apply}`: plain-text find/replace (no `<` or `>`) across the front page, core pages, business-type pages and blog posts, plus Rank Math title/description. Run with `apply:false` first to see the counts. The apply call can time out at the gateway (Bad Gateway) but still finishes; re-run the dry run to confirm 0 left.
- Run on 23 Nov: 38 pages + 2 blog posts, 189 changes; DB re-scan shows no "14-day"/"14 days" left. Builders, core pages, FACTS.md and asset pages updated so new daily pages also say 7-day.
- Lesson: before a plugin release, `git pull` both repos AND check GET /utpk/v1/status version; never reuse a version number (1.6.3 zip was overwritten by mistake and restored within minutes; live was never affected).
- Not done (app side): the trial length inside the app / Super Admin package trial settings is not part of the website; change it there so the app matches.
- Terms page "Last updated" date (20 Oct 2026) was left unchanged as asked.

## 9. Home ribbon v2 + Urdu page (23 Nov 2026) - REMOVED 25 Nov, see section 10
- Abdul: old ribbon looked weak; wanted high quality, Home only. Built v2: concave 3D curve, full-bleed card art (33 WebP, generator site/arc/gen.py), Bebas Neue titles, hover shine. Hub and business-type pages no longer show it. 1.6.6 fixes Home detection (is_front_page() is false inside the output buffer, so the ribbon never rendered on Home before).
- Urdu page: one long animated RTL page with the whole site overview and Abdul's 10 Urdu images (uptrendpos-ur-*.webp). Font: Noto Nastaliq Urdu (SIL OFL) because Jameel Noori Nastaleeq has no clear web licence; loaded only on that page. Source site/urdu/build_urdu.py; republish with POST /utpk/v1/page slug pos-software-urdu.
- Open: the Urdu post images show older counts (mobile 670+, cosmetics 5,000+); page text uses current counts. New verticals (fertilizer, veterinary) are plain text until their pages go live.

## 10. Urdu Home (/ur/), language switch, downloads, printers (25 Nov 2026) - supersedes section 9
- Abdul: ribbon still not good -> **removed** (code, CSS/JS, Bebas Neue, 43 arc/ur media deleted, option `arc`=0). Old `/pos-software-urdu/` page **trashed** (id 3186); `/pos-software-urdu` and `/urdu` 301 to `/ur/`.
- **/ur/** (page 3204, core slug `ur`) = Urdu copy of the Home page: same sections and classes, RTL (`<html lang="ur-PK" dir="rtl">`), header + footer in Urdu (map in `inc/urdu.php` `utpk_ur_map()`), hreflang en-PK / ur-PK / x-default between `/` and `/ur/`, WebPage `inLanguage` ur-PK. Source: website repo `site/urdu-home/` (`build_ur_home.py`, `home_live.html`, `ur.html`); asset `pages/ur.html`; republish with `POST /utpk/v1/page {"slug":"ur",...}`.
- Font: **Jameel Noori Nastaleeq** (npm `jameel-noori` 1.1.2, "Free Of Charge For Urdu Lovers"). Full font 9.8 MB -> shipped as a **146 KB glyph subset** (HarfBuzz-shaped, every intermediate glyph kept, verified glyph-for-glyph vs the full font) + 2 KB label subset for the "اردو" switch. **Any new Urdu text needs a subset rebuild** (`site/urdu-home/README.md`).
- **Language switch** in header + mobile drawer: "اردو" on every English page -> /ur/; "English" on /ur/ -> /. Only shows while /ur/ is live.
- **Downloads:** Site Kit finds the newest file in `/downloadapk/` (.apk) and `/downloaddesktop/` (.exe/.msi/.msix/.zip) and uses its link + size everywhere (download page buttons, schema, /status `downloads`). Now: `1795510425565_version5.apk` (136 MB), `desktop_app.exe` (46.3 MB). Just upload a newer file with the file manager; cached max 1 h (GET /status refreshes it).
- **Verticals:** Gold shop already exists ("Jewellery & Gold Shop"), no new vertical. Mobile vertical renamed **"Mobile, Computer & Printer Shop"** (registry, menu label, mobile page H1/intro/card + new FAQ "Can I sell printers, toner and ink too?", lists on home/about/industries/electronics/watch). Separate printer page: later.
- **Compact design** on all pages: section padding 88->72 (mobile 52), H2 max 34px, hero H1 max 52px (mobile 29-36), buttons 14x24 / 15px, hero top gap 196px.
- Site Kit **1.6.9** live (1.6.8 + RTL full-width fix). /page now gives core pages their real title.
- Gap: new business types appear automatically on English Home/hub, **not on /ur/** (Urdu group headings). Add them by hand with an Urdu name, then rebuild the font subset.

## 11. Urdu twin of every page + daily Urdu task (26 Nov 2026)
- Abdul: after the industry queue finished, convert the WHOLE site to Urdu, 1 page a day at ~5 am, same design as English, Jameel Noori Nastaleeq, Urdu pages link to Urdu pages and English to English, friendly URLs, full SEO/technical/local SEO/speed/security checks every day.
- Site Kit **1.7.2** live. Urdu page = twin of the English page at `/ur/<same path>/` (core pages under /ur/, business types under `/ur/industries/<slug>/`); page meta `_utpk_lang=ur`, `_utpk_en=<English slug>`. English lookups skip twins.
- On Urdu pages every link to an English page that already has a live Urdu twin is rewritten to the twin (header, footer, page body); hreflang en-PK / ur-PK / x-default and the EN/UR switch pair each page with its twin; og:locale ur_PK; Urdu breadcrumbs.
- New endpoints: `POST /page {"lang":"ur","slug","title","html_url"}`, `POST /font` (installs `fonts/jameel-noori-nastaleeq-ur.woff2` from the asset repo into uploads/utpk/), `GET /source?slug=&pad=1` (page code, md5), `GET /check?path=` (fresh load: status, ms, size, title/desc/canonical/robots, hreflang, H1, links to EN/UR, images alt/WebP, NAP, security headers). `/status` lists Urdu pages + font.
- First twin live: **/ur/industries/** (page 3225).
- Pipeline (website repo `site/urdu-pages/`): `ur_tool.py` (next / source / extract / stage / apply / check / mark), `RUNBOOK.md`, `GLOSSARY.md` (standard Urdu words + business names + Urdu SEO rules), `queue.json` (core first, then business types, legal last), `build_font.sh` + `verify_font.py` (subset from ALL Urdu pages, must be 0 mismatches), `preview.js` (desktop/mobile render, overflow + small-text check).
- Scheduled task **"UpTrendPos daily Urdu page"** (trig_01SGEAXfjuTmzdxFKk9qVy7v): daily 04:36 PKT from 27 Nov, push notification, auto approval. Allowed writes only /backup, /page (lang ur), /font.
- Gaps: new business types added later need a queue entry; layout issues found by the run are reported, never fixed by the run (CSS = plugin release by a person).

## 12. Plans renamed + one-time license (30 Nov 2026)
- Abdul (final banners): plans are **Basic** (Rs 1,000/month, 1 branch, 3 users), **Pro** (Rs 2,000, 1 branch, 6 users; FBR, barcode, qist, P&L, audit trail, bills without badge), **Enterprise** (Rs 5,000, 2 branches, 9 users; attendance, payroll, all tools). Old names Premium/Enterprise/Custom retired. Rename map: Premium->Basic, Enterprise->Pro, Custom->Enterprise (script `site/plans30nov/planmap.py`). (Staff commission moved to every plan on 2 Dec, section 14.)
- Setup fee: the site now SAYS a one-time setup and training fee applies to paid plans, with a WhatsApp "Contact us for the amount" link (pricing plans note + FAQ). **No amounts anywhere** (setup fee, one-time license price, yearly support, visit charges).
- Pricing page: new "One-time license" section (3 license cards, what you get, "Never locked" band, WhatsApp "Ask for the one-time price" + "Read the license terms"), 2 FAQs, compare table branches 1/1/2, Rank Math desc mentions the one-time license. Same in Urdu on /ur/pos-software-pricing/.
- New page **/one-time-license-terms/** (id 3344, core slug `one-time-license-terms`, builder `site/plans30nov/build_license_terms.py`): 11 sections - what it is, installation includes, payment, yearly support from year 2, what keeps working/stops if not renewed (never locked), your data, data safety + no data-loss guarantee (device failure, virus, format, uninstall before sync, power, staff deletes), as-is, liability capped at license amount, upgrades, support/visit charges (no amounts), refunds (30 days minus 20%), Pakistani law / Sahiwal courts. Linked from pricing, footer ("License Terms"), Terms & Conditions (payments, refunds, chips; T&C last updated 30 Nov).
- Site Kit **1.7.4** live (config plans, llms.txt facts + policies link, hero stage texts, footer link + Urdu map, pages/schema lists, CSS once-section + `.utp-checks.is-x` cross list). 44 English pages + /ur/, /ur/industries/, /ur/pricing, /ur/fbr republished; contact-us via /replace (2 pairs). Font rebuilt (0 mismatches, /font v f6434e4e72). DB scan: no Premium/Custom plan words left.
- Automation: FACTS.md (plan names, fee rule, one-time license facts), GLOSSARY (plan names + license words), `ur_tool.py` FEE_AMOUNT gate (fee/charge word near an Rs amount fails), RUNBOOK + daily Urdu task prompt updated, queue + `one-time-license-terms` (last). All builders converted to the new names.
- Daily Urdu task: 29 and 30 Nov runs did not publish (30 Nov run failed: usage limit reached). 1 Dec run published /ur/download-pos-software/.
- Banner review notes for Abdul: "Most shops choose this" reads like a customer-count claim; second number 0315 1777384 missing on banners; one-time banner "free updates / online sync / web" need "with yearly support"; banner refund (30 days minus 20%) differs from the monthly-plan rule (setup fee non-refundable) - website keeps both, each for its own product.

## 13. New business types: Restaurant live, Coal Yard + Carpet scheduled (1 Dec 2026)
- Abdul's Super Admin categories (1 Dec) checked against the site: every category has a page except **Restaurants, Fast Food, Bakery**, **Coal Yard** (new, sells by the ton) and **Carpet / Rug / Flooring** (new). Overlaps keep one page each (Apparel = Clothing, Sanitary/Hardware = Hardware & Building Material, LED/Lighting = Electrical, Electronics/Solar = Electronics + Solar pages). All 3 new types have 0 ready catalog (Abdul).
- Site Kit **1.7.5** live: registry `data/industries.json` + `restaurant-pos-software` (group Daily needs), `coal-yard-software` and `carpet-shop-pos-software` (group Hardware, auto and home); sprite icons food / coal / rug. Home and hub auto-list them; links appear once each page is live.
- **/industries/restaurant-pos-software/** live (page 3442, built by hand: `site/build_restaurant.py`, `site/hw/gen_restaurant.py`, 3,105 words, keyword 0.84%, 11 FAQs, 4 images 3438-3441). Live claims only: table number on dine-in orders, kitchen slip (KOT), menu fields per group (pizza size/crust, burgers, BBQ/karahi, bakery cake weight/egg-free, cafe cup size/milk, deals & combos, halal/allergens, raw material stock), variant generator, quotations, UOM, 80mm default. Coming soon tags: kitchen display, floor plan, recipe-based raw stock, delivery riders, online/aggregator orders, PRA/SRB links. Competitor research (Pakistani restaurant POS sites, PRA EIMS handwritten-receipt ban for restaurants) shaped the copy; no PRA/SRB integration is claimed. Kitchen print is auto-enabled only in the food vertical (Abdul, 2 Dec).
- Restaurant added by hand to /, /industries/, /ur/ and /ur/industries/ lists (Daily needs count 5); Urdu font rebuilt (0 mismatches, /font v 07c455cd39).
- **Daily industry task re-enabled** (trig_01PU1dBHeyE2hfiPkAMq6tSp, 07:47 PKT): coal-yard-software on 2 Dec, carpet-shop-pos-software on 3 Dec, then update entries (section 14). Prompt allows only English business-type pages + media. Facts in FACTS.md "Business-type facts added 1 Dec 2026" (coal units ton/maund/bag/truck, lab values, lot/vessel/GD; carpet sq ft/metre, size x design variants, quotations, "fitting charge").
- Urdu queue: restaurant, coal, carpet added before the legal pages. When coal and carpet go live, add them by hand to the /ur/ and /ur/industries/ lists (the daily runs cannot), and to the English asset copies of home/industries so the twin check stays equal.
- Food sprint (S28) is separate; Abdul will share more details when it is complete, then the restaurant page gets the "outclass" upgrade (KDS, floor plan, delivery, recipes move from Coming soon to live).
- Repo note: HTML sources in `site/core` and `site/pages` were synced to Basic/Pro/Enterprise, but the live code of pricing, terms, home, industries and Urdu pages since 30 Nov lives in the asset repo `pages/`; never rebuild those from `site/` sources without porting first.
- Some daily runs failed with "usage limit reached" (Urdu 29/30 Nov); watch the notifications.

## 14. Features page, plan lists from the app, menu tag (1-2 Dec 2026)
- Site Kit **1.7.6 / 1.7.7**: Industries menu column 1 renamed "Daily needs, food and health", first item "Restaurants" (Fast food, cafe, bakery) with a **"New" tag** (menu, drawer, footer; Urdu نیا). Menu items take optional `"badge"` in `data/industries.json`. Urdu map key `'utn-new">New</em>'` (keys must not overlap).
- Site Kit **1.7.8** live: header nav "Features" -> **/pos-software-features/** (page 3453, builder `site/core/build_features.py`, asset `pages/pos-software-features.html`): 55 features in 11 groups, "Six things shop owners love most", business filter chips (grocery, pharmacy, food, meat, agri, fashion, electronics, hardware, beauty, showroom -> industry pages), plan tags Pro+ / Enterprise, 8 FAQs. Burger/drawer breakpoint moved 1060 -> **1260px** (6 nav links).
- **Plan lists follow the app** (Abdul, 2 Dec): Basic = billing, invoice design, price lists, notes, stock/PO/GRN, double-entry accounts, returns, expenses, reports, logins, backup, **staff commission**. Pro adds barcode & labels, FBR, installments, share links, white-label bills, P&L dashboard, audit. Enterprise adds promotions, bundles/deals, sales orders, salesman, tax engine, product photos, Excel import, premium reports, fixed assets, attendance + payroll. Pricing EN (22) + UR (3245) compare table and cards rebuilt (`plans/dec2/pricing_update.py`); "staff commission" no longer Pro-only on ~30 pages (/replace 15 pairs, DB scan 0 left; output filter in front.php strips old tags).
- Home EN + UR: 3 new tool cards (Daily Weight Book, WhatsApp bills and reminders, owner control) + "See all 55+ features" link. Font /font v 850c6326bd.
- FACTS.md: plan lists, **Daily Weight Book** (buy wheat/rice from farmers, chicken buy/sell, coal), kitchen print only in the food vertical, live tools list; never mention internal ledger-check tools.
- Queue: industry task after carpet does **update** runs, one per day: meat (weight book, scale barcode), fertilizer (grain buying + weight book), hardware (price lists, discount limits, sales orders), furniture (sales orders, salesman, WhatsApp reminders) - runbook section "Update entries". Urdu queue: pos-software-features twin first.
- Waiting: guide/documentation pages (EN + UR, side drawer + table of contents, not everything disclosed) after Abdul shares full tenant screenshots. When coal/carpet go live, add them by hand to /ur/ and /ur/industries/.

## 15. 2-8 Dec 2026: Site Kit 1.7.9 -> 1.8.8 (restart point for the next chat)
**Live: Site Kit 1.8.8.** Release steps unchanged (section 3). Before any release: `git pull` both repos + GET /utpk/v1/status version; never reuse a version number (other sessions also release: 1.8.2/1.8.3 on 3 Dec = Urdu header/footer keep English layout).

**Pages**
- /ur/pos-software-features/ (page 3539) live 2 Dec. ur_tool.py check fixed: FORBID words now whole-word ("AGR" no longer fires on data-biz="agri"), "Pro+" allowed. Mobile "overflow" on jump-nav strips is a false positive (overflow-x:auto).
- Coal Yard live 2 Dec (page 3536). Printing & Photo Studio registered 1.8.0 (`printing-studio-pos-software`, group gifts, printer icon); FACTS "Printing & Photo Studio" (4 field groups: Printing / Photo Studio / Custom Order (Job Card) / Gift & Decor; Appointments + Job Cards; no catalog count).
- /delete-account/ (page 3542, builder `site/dec3/build_delete_account.py`) = Google Play "delete account URL". In-app steps (menu > Delete account > password > Delete my account), request by WhatsApp/email/call, what is deleted, FBR invoices kept only for the legal period. Footer link "Delete Account". Urdu twin queued last.
- Daily queue now (8 Dec): furniture update, then auto-parts update (1,100+ catalog + "Use it in Urdu" section). Meat/fertilizer/hardware updates done. Features page (core page) still needs a by-hand "Urdu app and Urdu bills" card (daily task may not touch core pages). Urdu queue: 39 left, next electronics, solar, clothing.
- FACTS added: Urdu app (side menu > Language > App Language, same layout, Urdu prints; barcode labels/report exports/user data stay English - never "100% Urdu"); Catalog counts rule (read UpTrendPos > Catalog Counts; never the exact number).

**Plugin features added**
- 1.8.4 **Catalog Counts** (WP admin > UpTrendPos > Catalog Counts; REST GET/POST /utpk/v1/catalog `{counts:{slug:n}, total:n}`): app number -> rounded figure (1129 -> 1,100+) on the type page EN+UR, menus, Home/hub cards (cards with no figure get "X products ready."), Urdu labels, llms.txt; full-catalog total (page value 38,000+). Page code never edited: render-time swap of the registry "page value", never inside a bigger number. History log + cache purge. Set: Auto Spare Parts = 1129.
- 1.8.5-1.8.8 **Instagram strip** above the footer on every page (UpTrendPos > Instagram Feed; REST GET/POST /utpk/v1/instagram `{on, mode, handle, feed, manual:[{att,link,cap}], sync}`). Final design 1.8.7: compact always-moving strip (200px cards, 132px on phones, pauses on hover, edge fade, hides when empty). Sources: `behold` (feed link https://feeds.behold.so/<id>, pulled every 6 h, images saved locally 4:5 WebP), `api` (Instagram API token), `manual` (Media Library). **Now: manual, 7 own slides** (uptrendpos-ig-*.webp, ids 3590-3596, all open instagram.com/uptrendpos). No-login reading of Instagram is impossible from the server (429/404/401, embeds are JS shells; tested 5 Dec). **Waiting: Abdul's Behold feed link** -> POST /utpk/v1/instagram {"feed": "..."} switches mode and syncs.
- 1.8.6 **TikTok** (tiktok.com/@uptrendpos) in footer icons + Organization sameAs.
- 1.7.9 Urdu filter chips on the features page in Jameel 15-16px.
- Urdu font rebuilt for each new Urdu label (last /font v 4ec61e5059).

**Print / ad material (repo `site/print-banners/`)**
- `gen.py` + `banner.css`: monthly plans, one-time license, one-time terms (back side), EN + UR, 3393x4800 A4; Urdu keeps the English layout; centered footer with both numbers. Render: `python3 gen.py <en|ur> <monthly|onetime|terms>` then `node shot2.js out_<kind>_<lang>.html out.png 3`.
- `ad_new.html`: Urdu Ad 11 (new business types: food, coal yard, carpet, printing), 1932x1932.
- Open notes for Abdul (left unchanged on banners): Pro lists "Staff commission" (app: every plan); "Most shops choose this" reads like a customer-count claim; one-time banner "Free updates" vs terms (updates need yearly support).

**Business advice given (no site action)**: 138 trials, 0 paid in 2 weeks -> call active trials before expiry, split setup fee, ask why not, visit shops, get 3-5 video reviews. Market rating: product 9/10, trust 4/10; biggest gaps Play Store, demo video, reviews, payment methods. Play Store: no new account to dodge an old termination (appeal first); partner-owned org account OK; Play build must drop the in-app plan payment screen and self-update, Data Safety + delete URL above.

## 16. 8 Dec 2026: User guide EN + UR, features +17, Site Kit 1.8.9 (restart point for the next chat)
**Live: Site Kit 1.9.0.** Release steps unchanged (section 3).
- Source: Abdul's `Documentation_ScreenShots.zip` (356 tenant screenshots, app 1.3.1, Enterprise demo01 Grocery + demo289 Pharmacy). Full screen-by-screen audit notes: `site/guide/RECORD_Screenshot_Audit_Errors_08Dec2026.md` (also in the claude.ai project as `claude/RECORD_Screenshot_Audit_Errors_08Dec2026.md`). App errors were reported to Abdul there (accounting: overpayment into negative AR, Rs 1 installment markup rounding, exchange counted twice in reports, installment stock-out missing from stock reports, +8 h time on some screens; plus default bill footer shows our brand + pharmacy terms, white-label developer line, internal codes P7/S86).
- **/pos-software-guide/** (page 3660, core slug `pos-software-guide`) and Urdu twin **/ur/pos-software-guide/** (page 3663). ElOERP-style docs: hero with search box, sticky grouped contents (6 parts, 27 sections) with active-section highlight, quick start (6 steps), each section = lead, "Where" path, cleaned screenshot(s) in a browser frame (click = lightbox), How to (numbered) + What you can do (ticks), plan tags Pro+ / Enterprise; 6 FAQs, WhatsApp/trial box, reviewed block. Mobile: contents become a sticky drawer. Phone jump fix shipped in Site Kit 1.9.0 (scroll-margin from --utn-bar + drawer height, JS goTo offset, drawer closes on jump; tested 27 links x 5 widths x EN/UR, 0 fails) (page code may not hold <style>: /page rejects <script>, <style>, comments, iframes, forms and on* attributes).
- Builder: `site/guide/build_guide_docs.py` + content `site/guide/content.py` (EN and UR side by side; edit content there and rebuild both). Output: assets `pages/pos-software-guide.html`, `pages/ur/pos-software-guide.html`. Republish: `/page {"slug":"pos-software-guide"}` and `/page {"lang":"ur","slug":"pos-software-guide","title":"POS سافٹ ویئر یوزر گائیڈ"}`. Raw GitHub caches ~5 min: wait before republishing a changed file (a ?v= query did not bust it).
- Screenshots: 53 images `uptrendpos-guide-<name>.webp` (media 3607-3659, assets `img/`). Tool `site/guide/tools/shots.py` + `shotlist.py`: crop app chrome/sidebar, OCR (tesseract) and repaint brand, customer, phone and private text with Poppins (map CANON/WORDS: no product brands, Pakistani names, 0300 1234567), trim empty side columns, WebP q82. `verify.py` re-OCRs for leftovers. installment-plan needs the manual "19000)" patch after a rebuild (see shots.py history). Never use: bank/IBAN screens (#62-#66), #349, #352, #353, #48.
- Site Kit 1.8.9: core page + schema name + llms.txt line + footer Company link "User guide" (Urdu یوزر گائیڈ); CSS block `.utp-gd` (end of utp.css) and JS `#utp-guide` (search filter, scroll-spy, mobile contents, lightbox) at the end of utp.js.
- Features page: +17 cards (now 72; hold/recall/exchange, shared counter, tare, maund/ton, party set-off, areas/routes, batch & expiry alerts, stock dashboard/ABC, one barcode for many products (Pro+), letterhead, picture on bill, bill barcode/balance/amount in words, day-end sweep, budgets/recurring/year-end close, 2-step + auto-lock, Urdu app and Urdu bills, ask for a new field). EN via `site/core/build_features.py`; UR cards added by `site/guide/tools/ur_features_add.py` (Urdu hero "72+"). Home still says "55+ features" (still true).
- Urdu font rebuilt from all Urdu pages incl. the guide (0 mismatches), /font v b98f90ceb0, 343 KB.
- Open: guide shows the app as of 1.3.1; when screens change, re-shoot only the changed sections. Pending app fixes from the error record may change some captions (e.g. bill footer defaults).

## 17. 8 Dec 2026: Easy installments on the pricing page (no amounts)
- Abdul: customers who cannot pay at once may buy on installments. Monthly plans: the one-time setup and training fee in 2 equal installments. One-time license: 4 equal installments. Amounts are NEVER on the site (shared on WhatsApp/call); real amounts live only in claude.ai memory (areas/uptrendpos-pricing.md).
- /pos-software-pricing/ + /ur/pos-software-pricing/: new section `#utp-installments` (after the one-time license block): H2 "Buy POS software on easy installments", 3 cards (Monthly plans / One-time license / Clear written plan), WhatsApp CTA "Ask about installments", foot note "Installment amounts are shared on WhatsApp or a call". FAQ "Can I buy UpTrendPos on installments?" (FAQPage schema picks it up). Plans foot links to #utp-installments; one-time foot adds "can also be paid in 4 equal installments". Meta description + keywords add "Easy installments available" / "POS software on installments" (UR قسطوں پر POS سافٹ ویئر).
- Editor: `site/plans30nov/add_installments_dec8.py` (idempotent; asserts no fee amounts). Urdu font rebuilt (0 mismatches), /font v 6e9b9ad4f8.
- Print banners for installments were made by Abdul himself (EN+UR, setup-fee and license versions).
- Open: Abdul did not like the guide's look/feel ("optimized guide chahiye"); redo pending his direction.
