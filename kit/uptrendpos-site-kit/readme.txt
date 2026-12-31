=== UpTrendPos Site Kit ===
Version: 1.9.21
Requires at least: 6.3
Requires PHP: 7.4
License: GPL-2.0-or-later

One plugin for the whole uptrendpos.com front end. It replaces the two WPCode snippets
"UpTrendPos Design System" (HTML) and "UpTrendPos SEO Snippet" (PHP).

== What it does ==
* Design system: all CSS and JS for the page designs, self-hosted Poppins font (no Google Fonts call).
* Header on every page: top bar, logo, Industries mega menu, FBR, Pricing, Download, About, Contact,
  WhatsApp button and "Start free trial". Mobile drawer with the same links.
* Footer on every page.
* Animated hero "stage" on every page: white UpTrendPos logo in the centre, six tool nodes with
  flowing data lines and one small problem -> fix card at a time. Each page picks its preset with
  <div class="utp-stage" data-stage="pharmacy">. Home has a dark blue hero; every other page a light one.
* Live pages are automatic: a page is "live" when it is published and set to index in Rank Math.
  The menu, footer, hub schema and every in-page link follow this on their own.
* Schema merged into Rank Math: Organization, SoftwareApplication with the 3 plan offers,
  WebPage (about, publisher, reviewedBy, lastReviewed, page image, audience), FAQPage from the
  page FAQ, industries hub CollectionPage + ItemList, BreadcrumbList for every page.
* Automatic image ALT text, Fluent Forms shortcode inside Elementor HTML widgets,
  Open Graph image fallback, /llms.txt, 301s for old URLs, clean head, lang="en-PK".
* UpTrendPos > SEO Health: checks every page and copies the SEO title, description,
  keywords and index setting from the page code into Rank Math with one click.
* UpTrendPos > Settings: download links (APK / Windows), page reviewer (EEAT), on/off switches.

== New page in future ==
1. Paste the page HTML into one Elementor HTML widget.
2. Publish.
3. UpTrendPos > SEO Health > tick the page > "Fill Rank Math from page code".
4. Purge the cache. Nothing else to paste anywhere.

== Changelog ==
= 1.9.21 (31 Dec 2026) =
* Business search, Urdu desktop: search box on the right, text on the left.

= 1.9.20 (31 Dec 2026) =
* Business search: also answers what was typed before the script was ready (slow internet); the box keeps the site font.

= 1.9.19 (31 Dec 2026) =
* Business search: the search words are printed in the page (#utpk-find), not in window.UTPK, because the cache plugin joins
  window.UTPK into one file for all pages.

= 1.9.18 (31 Dec 2026) =
* Business search on Home (EN + UR): block with data-bf in the page code. Finds a business type in English, Roman Urdu or Urdu,
  accepts small spelling mistakes, opens the page in one tap. Words live in data/industries.json ("find"). Nothing found: WhatsApp.
= 1.9.17 (31 Dec 2026) =
* New business type: Lace, Button & Tailoring Material Shop (/industries/lace-shop-pos-software/), group Fashion and accessories, with its own icon. Header menu unchanged.
* Example bills block (.utp-bills): two bill photos side by side with captions, EN + UR.
= 1.9.16 (29 Dec 2026) =
* Industries menu made compact: about 300px high instead of 560px, no empty area on the left. The
  "more business types" link fills the free cells, the business stages are one line at the bottom.
* Header logo 160px wide on desktop (was 184px), 152px on tablets, 146px on phones.
= 1.9.15 (21 Dec 2026) =
* Sahiwal office as LocalBusiness schema (address, phones, hours, map) inside Organization.
* Core pages for the SEO plan: 7 feature sales pages + POS software in Sahiwal (draft until published), breadcrumb names, llms.txt lines once live.

= 1.9.14 (20 Dec 2026) =
* Business models in the Industries menu (desktop + mobile drawer, EN + UR): Retail POS Live; Wholesale, Warehouse, Distribution, Manufacturing Coming soon (no links).
* CSS for the .utp-models block placed on Home and the Industries hub (EN + UR) by site/models/add_models.py.

= 1.9.13 (18 Dec 2026) =
* Urdu Downloads page: Android and Windows buttons now get their download links (the script only matched the English page id), with Urdu button and version text.
* Sitemap: Rank Math sitemap cache is rebuilt whenever a page is published or changed through the API (91 pages were missing).
* Demo forms: WhatsApp number check for Pakistani mobile numbers, saved as 03xxxxxxxxx.
* Icons for Optical Shop and Fruit & Vegetables added; their registry entries stay pending (site/automation/industries_pending_1.9.12_optical_fruit.json).

= 1.9.12 (17 Dec 2026, prepared, not installed) =
* Two new business types: Optical Shop, and Fruit, Dry Fruit & Vegetables (registry + icons).

= 1.9.11 (16 Dec 2026) =
* Letterhead invoice preview block (.utp-lh): jewellery page section under the hero with the colour A4 letterhead bill, YouTube video link and 6 bill points (EN + UR right-to-left).

= 1.9.10 (14 Dec 2026) =
* Urdu numbered steps (.utp-rep): text padding moves to the right with the number badge, so the badge no longer sits on the first words of each step (8 Urdu industry pages).

= 1.9.9 (12 Dec 2026) =
* Urdu pages start from the right everywhere: header (logo right, menu from the right), footer (columns and text from the right) and the Instagram section header run right-to-left. Replaces the 1.8.2 / 1.8.3 English-layout rule.

= 1.9.8 (11 Dec 2026) =
* Pricing plans: "Download feature list (PDF)" link at the bottom of each plan card (styles for .utp-plan-dl, English and Urdu).

= 1.9.7 (10 Dec 2026) =
* New core page field-marketing-jobs (EN + Urdu twin): JobPosting schema on the English page, footer link "Field marketing jobs" (Urdu label), llms.txt line.

= 1.9.6 (10 Dec 2026) =
* Instagram section: manual posts show in one row unless a post is set to row 2 (Abdul removed the second row).

= 1.9.5 (10 Dec 2026) =
* Instagram section redesigned: header with profile, title and Follow button; two rows moving in opposite directions (row 1 posts and ads, row 2 one post for every business); cards keep their own shape (4:5 or square); tap opens a large view with Instagram and WhatsApp buttons, arrows, swipe and Esc.
* New image size utpk_ig (440 px) for the cards; manual posts take a row (1 or 2); up to 90 posts.

= 1.9.4 (9 Dec 2026) =
* Instagram strip: Urdu pages no longer half off-screen (RTL fix, same layout as English); each manual post can be set to English pages, Urdu pages or all; short lists repeat to fill the strip.
* Share image by language: pages without their own image use the English or Urdu default banner.

= 1.9.3 (8 Dec 2026) =
* Schema: add Organization, WebSite and WebPage nodes when Rank Math sends none, so every page now gets WebPage (language, reviewer, about, image) and BreadcrumbList, and hubs their CollectionPage. JSON-LD only; no visible change.

= 1.9.2 (8 Dec 2026) =
* Help Center schema works without a Rank Math WebPage node: topic pages get TechArticle + BreadcrumbList, the hub gets the ItemList of topics.

= 1.9.1 (8 Dec 2026) =
* Help Center: /pos-software-guide/ becomes a hub (search over every topic, start-here steps, 6 topic cards, FAQ) and each topic gets its own page /pos-software-guide/<topic>/ (28 topics, EN + Urdu twins under /ur/pos-software-guide/). POST /page accepts the topic slugs (utpk_guide_list) and makes them as children of the hub.
* Schema: hub = CollectionPage + ItemList of topics; topic = TechArticle. llms.txt lists live topics. Footer link renamed Help center (Urdu مدد کا مرکز).
* CSS .utp-hc (hub + topic pages, step timeline, zoomable step pictures, RTL) and JS #utp-help (topic search with keyboard, step contents highlight, lightbox, phone side list).

= 1.9.0 (8 Dec 2026) =
* User guide on phones: a jump from the contents (or a #link) lands below the fixed header and the sticky contents bar; sticky bar sits under the header at every width; tapping outside closes the contents.

= 1.8.9 (8 Dec 2026) =
* User guide page /pos-software-guide/ (+ Urdu twin /ur/pos-software-guide/): core page, schema name, llms.txt line, footer Company link "User guide" (Urdu یوزر گائیڈ).
* Guide CSS (.utp-gd: search box, grouped contents, zoomable screenshots, 2-column steps/points, mobile contents drawer, RTL) and JS (search filter, active section, contents toggle, lightbox).

= 1.8.8 (5 Dec 2026) =
* Instagram: new source "Instagram feed link" (Behold JSON feed): real @uptrendpos posts, pulled every 6 hours, images stored locally as 4:5 WebP.

= 1.8.7 (5 Dec 2026) =
* Instagram widget is now a compact, always-moving strip of posts (pauses on hover), small on phones. The profile embed is no longer used (Instagram shows it empty); with no posts the widget hides. REST /utpk/v1/instagram accepts a manual post list.

= 1.8.6 (5 Dec 2026) =
* Instagram "Username only" mode (default, no token): Instagram's own live profile view in a phone frame, lazy-loaded; the post slider takes over when the API is connected.
* TikTok link in the footer social icons and in Organization sameAs.

= 1.8.5 (5 Dec 2026) =
* Instagram feed slider above the footer (UpTrendPos > Instagram Feed): official Instagram API (token auto-renews, hourly sync, images saved locally as WebP) or manual posts from the Media Library. Off by default; arrows, swipe, progress bar, gentle autoplay, Urdu labels. REST /utpk/v1/instagram.

= 1.8.4 (5 Dec 2026) =
* New screen UpTrendPos > Catalog Counts: type the app catalog number per business type (and the full catalog); the site shows the rounded figure on the type page, menus, Home/hub cards, Urdu pages and llms.txt. Change history, cache purge, REST /utpk/v1/catalog.

= 1.8.3 (3 Dec 2026) =
* Urdu pages: the footer also keeps the English layout; every Urdu line in the header and footer keeps its own right-to-left word order.

= 1.8.2 (3 Dec 2026) =
* Urdu pages: the header keeps the English layout (logo left, buttons right); only the words are Urdu. Industries dropdown and mobile drawer stay right-to-left.
* Full-width page block uses the exact (fractional) screen width, so no 1px light line at the screen edges on phones.

= 1.8.1 (3 Dec 2026) =
* New core page /delete-account/ (account and data deletion, Google Play URL); footer link, llms.txt, Urdu label.

= 1.8.0 (2 Dec 2026) =
* New business type: Printing & Photo Studio (registry + printer icon).

= 1.7.9 (2 Dec 2026) =
* Urdu features page: filter chips use Jameel Noori Nastaleeq at 15-16px.

= 1.7.8 (2 Dec 2026) =
* New core page POS Software Features (/pos-software-features/): page list, schema name, llms.txt, header nav "Features" (shown once live, Urdu فیچرز). Business filter chips (JS) and features page CSS.
* Staff commission is in every plan (app plan lists): llms facts rewritten per plan, pricing stage text, and the old "Pro+" tag on staff commission lines is dropped on output.

= 1.7.7 (1 Dec 2026) =
* Urdu: the "New" tag now shows as نیا in the mobile drawer and footer too (map key no longer overlaps the item name key).

= 1.7.6 (1 Dec 2026) =
* Industries menu: Restaurants (Fast food, cafe, bakery) added first in column 1 ("Daily needs, food and health") with a "New" tag. Menu items take an optional "badge" in data/industries.json; the tag shows in the mega menu (highlighted card, pulsing dot, shine), the mobile drawer and the footer list. Urdu map: نیا.

= 1.7.5 (1 Dec 2026) =
* New business types in data/industries.json: Restaurant, Fast Food & Bakery (/industries/restaurant-pos-software/, group Daily needs), Coal Yard (/industries/coal-yard-software/) and Carpet, Rug & Flooring (/industries/carpet-shop-pos-software/) in Hardware, auto and home. Draft pages are made on their own; Home and the hub list them.
* New sprite icons: food, coal, rug.

= 1.7.4 (30 Nov 2026) =
* Plans renamed Premium/Enterprise/Custom -> Basic/Pro/Enterprise (Rs 1,000 / 2,000 / 5,000); limits 1 branch 3 users / 1 branch 6 users / 2 branches 9 users. Config, llms.txt facts, hero stage texts.
* New core page One-Time License Terms (/one-time-license-terms/): page list, schema short name, footer legal link "License Terms" (Urdu map), llms.txt policies.
* Pricing CSS: one-time license section (.utp-once-split, centred CTA), plans-foot links, cross-mark list variant .utp-checks.is-x.

= 1.7.3 (27 Nov 2026) =
* Second phone number 0315 1777384 next to the main number 0319 2223292: top bar (desktop), menu drawer, footer, schema (extra sales ContactPoint), llms.txt. Urdu map for the drawer line.

= 1.7.2 (26 Nov 2026) =
* GET /source: md5 + bytes, fields=md5 (no html), pad=1 (reply saved to a file by the connector).

= 1.7.1 (26 Nov 2026) =
* /check: internal link count fixed (regex delimiter), image notes list; Urdu pages get og:locale ur_PK.
* Urdu pages: bigger small text (15-18px) for Nastaleeq, card/list arrows point left, bundled font subset now covers the Urdu industries hub.

= 1.7.0 (26 Nov 2026) =
* Urdu twins of every page: /ur/<path>/ (core pages under /ur/, business types under /ur/industries/), page meta _utpk_lang=ur + _utpk_en=<English slug>. English lookups skip twins.
* POST /page {"lang":"ur","slug":"<English slug>","title":"<Urdu name>"} makes/updates the twin (needs utp-urdu, lang="ur", dir="rtl"); business types need the Urdu hub first.
* On Urdu pages every link to an English page with a live twin goes to the twin; hreflang en-PK/ur-PK/x-default and the language switch work per page pair.
* POST /font installs the Jameel Noori page-text subset from the asset repo (uploads/utpk/); GET /source returns one page's code; GET /check loads a page fresh and reports status, speed, head SEO, hreflang, links, images, NAP and security headers. /status lists Urdu pages and the font.
* Schema: Urdu breadcrumbs from /ur/, Urdu hub as CollectionPage, Urdu names. /replace also covers Urdu pages.
* RTL mirror CSS for every page template (lists, tables, breadcrumbs, steps, docs).

= 1.6.9 (25 Nov 2026) =
* /ur/: page block no longer shifts left on right-to-left pages (full-width margin from the right).

= 1.6.8 (25 Nov 2026) =
* Removed the Home business-type card ribbon (code, CSS, JS, Bebas Neue) and the old /pos-software-urdu/ page support (Noto Nastaliq). /pos-software-urdu and /urdu now 301 to /ur/.
* New: /ur/ = Urdu copy of Home. RTL (lang="ur-PK" dir="rtl"), header and footer in Urdu, Jameel Noori Nastaleeq self-hosted as a 146 KB glyph subset (shaped with HarfBuzz, checked glyph-for-glyph), hreflang en-PK / ur-PK / x-default between Home and /ur/, WebPage inLanguage ur-PK.
* New: language switch in the header and mobile menu ("اردو" on English pages, "English" on /ur/), shown once /ur/ is live.
* Download links: the newest file in /downloadapk/ (.apk) and /downloaddesktop/ (.exe/.msi/.msix/.zip) is used automatically (link + size), also in schema and /status.
* Mobile vertical now "Mobile, Computer & Printer Shop".
* Compact sizes and even spacing on every page (headings, hero, sections, buttons).
* /page: new core pages get their real title.

= 1.6.7 (23 Nov 2026) =
* Home ribbon: hero found with any whitespace ("<section\nclass=" after HTML minify).

= 1.6.6 (23 Nov 2026) =
* Home ribbon: also detects the Home page by its page code (is_front_page() is not reliable inside the output buffer).

= 1.6.5 (23 Nov 2026) =
* Business-type card ribbon v2: Home page only (right under the hero), concave 3D curve, full-bleed card art (uploads/uptrendpos-arc-<slug>.webp), Bebas Neue titles. Removed from the Industries hub and business-type pages. Media cleanup never removes uptrendpos-arc-*.webp.
* Urdu overview page /pos-software-urdu/: core page, Noto Nastaliq Urdu font (only on that page), RTL styles, scroll reveal, counters, reading progress bar; footer link "Urdu" when live.

= 1.6.4 (23 Nov 2026) =
* Free trial is now 7 days (header badge, menu drawer, footer, page animations, download button note, llms.txt).
* New POST /utpk/v1/replace: plain-text find and replace (no HTML) across every UpTrendPos page and blog post, with a dry run. Used for site-wide fact changes such as the trial length or prices.

= 1.6.3 (18 Nov 2026) =
* Security headers (HSTS, X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy, CSP upgrade-insecure-requests / frame-ancestors) written to .htaccess so cached pages get them too; PHP fallback if .htaccess is not writable; removed on deactivation.
* User enumeration closed for visitors (/wp/v2/users REST routes and ?author=N).
* Header logos load with fetchpriority=high (above-the-fold priority).

= 1.6.2 (17 Nov 2026) =
* New plan prices: Premium Rs 1,000, Enterprise Rs 2,000, Custom Rs 5,000 a month (schema offers + llms.txt facts).
* POST /utpk/v1/page also accepts slug "home" (only when it is the site front page).

= 1.6.1 (11 Nov 2026) =
* Business-type card ribbon (design reference: ondial.ai industry cards): tall cards on a gently curved track that
  moves on its own, pauses on hover, and can be dragged or swiped. Each card = a live business-type page (featured
  image, short name, one line). Added on output, so no page code changes: Home (inside "30+ types of shops", above
  the full list), Industries hub (under the hero) and every business-type page (before "Related"). New pages join
  on their own once they are live and have a featured image. Respects reduced motion (static swipe row then).
  Setting "arc" (on by default). Registry types may carry "short" (card name).
* POST utpk/v1/backup {"now":true} runs the UpdraftPlus backup inside the request (WP-Cron did not fire on its own).
* Cache purge after page/media/self-update now also clears WP-Optimize (LiteSpeed is off on the site).

= 1.5.2 (30 Oct 2026) =
* Catalog counts (Abdul, 30 Oct 2026): hero stages Cosmetics 5,500+, Mobile & Computer 700+, Grocery 7,000+, and a new
  catalog card for Clothing 950+, Shoes 200+ and Baby 350+; business-type lines with
  counts (Grocery 7,000+, Crockery 2,000+, Toys 1,000+, Clothing 950+, Bags 680+, Undergarments 400+, Baby 350+, Perfume 300+,
  Sports 250+, Shoes 200+, Stationery 200+, Watch 150+, Electronics and Solar 1,100+); menu sub-lines with counts.
* llms.txt facts: every catalog count plus the full catalog of 38,000+ products.
* Includes 1.5.1 (short Industries menu, guarded self-update endpoint).

= 1.5.1 (30 Oct 2026) =
* Industries mega menu, mobile menu and footer now use a FIXED short list of 9 top business types (registry "menu"), in 3 columns, centred under the header, with one "+N more business types" line. New business types no longer make the menu bigger; they show on Home, the Industries hub and "See all business types".
* POST utpk/v1/self-update {version}: installs a newer Site Kit only from <asset source>plugin/uptrendpos-site-kit-<version>.zip (administrators only; zip and version are checked). Lets future plugin updates go live without a manual upload.

= 1.5.0 (29 Oct 2026) =
* REST layer for the daily automation (utpk/v1, admin login only): status, image upload (same file name is
  replaced in place - no more "-1" copies), page code publish (through Elementor's own save, then SEO, featured
  image and cache purge), UpdraftPlus backup start, and media clean-up (merges "-1/-2" copies into the original
  file name and removes UpTrendPos images that nothing uses). It cannot delete pages, users, plugins or settings.
* Hero animation: a new business type can carry its own 6 items in the page code, so new pages need no plugin update.
= 1.4.0 (29 Oct 2026) =
* Home page and Industries hub always list every business type in data/industries.json. A type missing
  from the page code is added on output (linked once its page is live). No page re-paste needed.
* Missing pages are made for you: every business type or main page with no WordPress page gets a DRAFT
  page with the right URL, parent "Industries", the same Elementor layout as a designed page, one empty
  HTML widget, title hidden and noindex. Paste the page code and click Publish - SEO, index and featured
  image fill on their own. Runs after every plugin update and when a new business type is added; also a
  "Create missing pages now" button in SEO Health. A notice lists the drafts waiting for code.
* SEO Health card "Business type links" shows if Home or the hub code is behind the registry.
* New hero animations: Electrical & LED Lighting, Baby & Diaper Store.
= 1.3.1 (29 Oct 2026) =
* Automatic page setup: every time a page is saved, Rank Math gets the SEO title, description,
  focus keyword + secondary keywords and index setting from the page code. No button to click.
  A later Rank Math save can no longer empty these fields.
* Automatic featured image: the first picture in the page design becomes the featured image
  (also used for Facebook / WhatsApp previews). Pictures uploaded by File Manager are added to the
  Media Library on their own. A featured image you choose by hand is never replaced.
* On the first admin visit after this update, all designed pages are set up once.
* Two switches in UpTrendPos > Settings: "Auto SEO" and "Auto featured image".
* Installation fee removed from llms.txt (handled by the sales team, not the website).
* New: Shoes & Footwear and Vehicle Showroom hero animations; Vehicle Showroom in the Industries menu.
= 1.3.0 (29 Oct 2026) =
* New hero animations for the Clothing & Garments and Cosmetics & Beauty pages.
* Catalog counts in the hero animations: electronics, solar and CCTV 1,100+; mobile and computer 670+.
* Pricing page: style for the one-time installation fee line on each plan card.
= 1.2.1 (21 Oct 2026) =
* Fix: on phones, opening the menu after scrolling showed only a thin strip and the screen froze
  until the menu was closed. The scrolled header's blur effect trapped the menu panel; it is now
  switched off while the menu is open, so the panel always fills the screen.
= 1.2.0 (20 Oct 2026) =
* Light hero on every page except Home (Home keeps the dark blue hero). Header follows it.
* New orbit: white disc with the colour UpTrendPos logo, six floating tool nodes with labels,
  flowing data lines, turning colour ring. The active tool lights up with its card.
* Smaller cards, one at a time, on the left side (never under the WhatsApp button). On phones the
  card sits under the orbit, so it never covers a tool.
* No picture under the hero on any page (also hidden for old page code).
* Animation pauses when the hero is off screen or the tab is hidden.

= 1.1.0 (20 Oct 2026) =
* New hero animation: an atom with three orbits and the UpTrendPos core. Market-gap cards
  (problem -> UpTrendPos fix) change every few seconds. One set per page.
* Cleaner hero: smaller headline, underline instead of a yellow block, shorter lead.
* Staff commission now listed on the Enterprise plan (pricing stage, llms.txt).
* Old Elementor footer is hidden when the plugin footer is on, so the footer shows once.

= 1.0.0 (20 Oct 2026) =
* First version. Merges Design System (15 Oct) and SEO Snippet 2026-10-14c, adds header,
  mega menu, footer, hero stages, SEO Health screen, llms.txt, redirects.
