# uptrendpos.com: why it does not rank yet, and the plan to fix it

Prepared 21 Dec 2026. Data: Google Search Console through the MCP for SEO plugin (90 days, 20 Sep to 18 Dec 2026), Index Watch (21 Dec), rank tracker, and the competitor review `UpTrendPos_Competitor_Audit_Gaps_21Dec2026.md` (14 Pakistani POS sites).

Limits of this audit: no backlink numbers and no search-volume numbers were available (the Search Console MCP backlink and keyword-volume tools need a paid plan). Where this matters it is marked, with a free way to check.

---

## 1. Where the site stands (the numbers)

| Measure (90 days) | Value |
|---|---|
| Clicks | 96 |
| Impressions | 1,941 |
| Average position | 13.1 |
| Pages in sitemaps checked by Index Watch | 107, of which 95 indexed (89%) |
| Backlinks recorded in the plugin | 0 |

**Growth is real.** Impressions went from about 3 a day in early October to 80-130 a day in mid-December (about 30 times more). The site first appeared in Google on 3 Oct 2026, and marketing started on 1 Nov.

**Which pages get seen (90 days):**

| Page | Clicks | Impressions | Position |
|---|---|---|---|
| Home | 42 | 223 | 8.8 |
| Field marketing jobs | 3 | 307 | 4.9 (job searches such as "free jobs", not buyers) |
| FBR POS integration | 1 | 186 | 26.4 |
| Pricing | 2 | 149 | 14.0 |
| Pharmacy | 5 | 113 | 19.2 |
| Solar | 9 | 51 | 6.5 |
| Battery | 7 | 63 | 6.9 |
| Auto parts | 3 | 68 | 11.2 |
| Grocery | 2 | 60 | 10.1 |
| Mobile shop | 2 | 59 | 15.2 |
| Jewellery | 0 | 55 | 15.3 |
| Paint | 3 | 49 | 7.2 |

**The buyer searches that matter are on page 9-10 of Google:**

| Search | Position |
|---|---|
| pos software pakistan / pos software in pakistan | 92-95 |
| best pos software in pakistan | 93 |
| pos software price in pakistan | 54 |
| fbr pos integration / pos integration with fbr | 76-99 |
| pharmacy pos / pharmacy point of sale software | 68-94 |
| restaurant pos system | 92-144 |
| furniture pos | 49 |

**Niche searches already rank on page 1, but almost nobody searches them:** "paint store pos system" 2, "solar pos" 1, "perfume shop" 1, "makeup store pos software" 1, "gold shop software" 7, "pos for mobile shop" 2. Each had 1-5 impressions in 90 days.

---

## 2. Why it does not rank: the causes, in order of weight

### Cause 1. Authority: almost no links pointing to the site (biggest cause)
- **Evidence:** the money searches sit at positions 80-95 even though the pages exist and are indexed. Google understands the pages, it just trusts the competitors more. Mint POS, Hulm, myPOS, pointofsale.pk and Sada Hisab have been online for years, with client logos, reviews, press and directory links.
- The plugin has 0 backlinks recorded. The exact link count could not be measured here. Free check: Search Console > Links > "Top linking sites".
- **Without links, no amount of on-page work will move "pos software pakistan" from 92 to page 1.**

### Cause 2. The site is very new in Google
- First impression 3 Oct 2026. More than 50 pages (most industry pages, all Urdu Help Center pages) were indexed only between 9 and 20 Dec 2026. Google normally needs 2-6 months after indexing to settle rankings for a new domain.
- 12 URLs are still not indexed: 8 Urdu pages "unknown to Google" (vet, vape, coal, printing, Urdu privacy and others), 3 "Discovered, not indexed" (vape EN, Urdu toy, Urdu carpet), and 1 redirect (/ur/support/).

### Cause 3. Keyword targeting: the 37 industry pages chase long tails nobody searches, while the buyer searches have no strong page
- The industry pages work: most rank in the top 10 for their own niche. But "paint store pos system" gets about 1 search in 90 days.
- The real demand is in a few broad searches (POS software Pakistan, POS software price, FBR POS, billing software, inventory software, udhaar app, pharmacy software). Only Home, Pricing and the FBR page target them, and they have to compete with older sites.
- **Features live only as Help Center "how to" guides.** A guide answers "how do I…", not "which software should I buy", so it does not rank for buyer searches. Competitors (Mint, Sada Hisab, CloudPOS) have one sales page per feature: offline POS, udhaar khata, inventory, multi-branch, FBR.

### Cause 4. Trust signals are missing
- No visible reviews, ratings, customer names or case studies. Hulm shows 9 Google reviews, myPOS 20, Mint 5. ManageKaro links each testimonial to the shop's Google Maps listing.
- Google Business Profile exists (Sahiwal, hours Mon-Sat 10-7). How many reviews it has must be checked.
- No LocalBusiness schema (Site Kit outputs Organization, WebSite and WebPage only).

### Cause 5. Low CTR on pages that are already seen
- Pricing: 149 impressions, 1.3% CTR. FBR page: 186 impressions at position 26, 0.5% CTR. Jewellery: 55 impressions, 0 clicks.
- Titles and descriptions there are not winning the click.

### Cause 6. Some impressions are not buyers
- 307 of 1,941 impressions (16%) come from job searches ("free jobs", "new jobs in pakistan") on the field marketing jobs page. That is fine for hiring, but it inflates the total and does not bring shop owners.

### Two "gaps" in the competitor file that are not real
- **"llms.txt missing":** Site Kit serves /llms.txt (about 11 KB, generated). The MCP for SEO plugin's own llms.txt setting was switched off on purpose on 8 Dec so it cannot overwrite it. Nothing to fix.
- **"LocalBusiness schema switched off":** correct that it is not output, but it should come from Site Kit (one source of schema), not from a second plugin, to avoid duplicate Organization nodes.

---

## 3. Conflicts with standing rules (decisions only Abdul can make)

The competitor file recommends some actions that break rules already set for this website.

| Recommendation | Standing rule it conflicts with | Needs |
|---|---|---|
| Comparison pages ("UpTrendPos vs Mint / Hulm / Sada Hisab"), "Asaan POS alternative" | **No competitor names on the site** (Site Kit rules, section 5) | Abdul to lift or keep the rule |
| Feature landing pages, Supermarket page, Bakery page, city pages, new blog guides | **No new English pages until the new verticals are tested** (18 Dec 2026) | Abdul to allow content pages (non-vertical), or wait |
| PRA / SRB / KPRA / BRA pages, salon, integrations | Only live features may be claimed | Hamza to confirm what the app really does |
| "Free POS software" page | "Free plan" is never on the site | Only as "free download + 7-day free trial + free demo" |

---

## 4. The plan

Principle: **links and trust move the money keywords; pages and content give Google something to rank.** Both are needed. No rankings are promised: with steady work, movement on the main searches is usually visible in 2-4 months.

### Phase A. On the existing site, no new pages (allowed today, starts at once)

| # | Task | Why | Done when |
|---|---|---|---|
| A1 | Rewrite SEO title + meta description of Pricing, FBR POS integration, Pharmacy, Jewellery, Mobile shop, Home (EN + UR) for CTR, e.g. Pricing aimed at "POS software price in Pakistan" with "from Rs 1,000 a month" and "7-day free trial" | Pages already seen but not clicked | Live, indexing requested; CTR checked after 28 days |
| A2 | FBR POS page: add a short section answering "FBR POS integration" questions directly (who must comply, how UpTrendPos sends invoices, offline sync, which plan) using only FACTS.md | 186 impressions at position 26: the page is relevant but thin for that search | Live EN + UR |
| A3 | Internal links: every industry page links to the 3-4 Help Center guides that matter for it and to Features/Pricing; Help Center guides link back to the matching industry pages; Home links to the 8 strongest industry pages with keyword anchors | Spreads the little authority the site has; tells Google which page is for which search | Links added, no broken links |
| A4 | LocalBusiness (SoftwareCompany) schema from Site Kit: Sahiwal address, both phones, hours Mon-Sat 10-7, GBP link, sameAs socials | Local trust + map pack for "pos software sahiwal" type searches | Valid in Rich Results test |
| A5 | Index the last 12 URLs: request indexing; add internal links to the 3 "Discovered" pages; check /ur/support/ redirect is meant | Pages Google does not know cannot rank | Index Watch 100% |
| A6 | Rank tracker clean-up: remove "industries near me", "fbr pos integration near me", "free jobs"; add the money keywords (pos software pakistan, pos software price in pakistan, billing software pakistan, inventory software pakistan, udhaar app, offline pos software, fbr pos software, pharmacy software pakistan) with target pages | Track what brings customers | Done |
| A7 | Demo videos (existing YouTube) embedded on Home, Pricing, Downloads and the top 5 industry pages | Trust + time on page | Live |

### Phase B. Authority and trust (off-site, starts at once, never stops)

| # | Task | Owner | Target |
|---|---|---|---|
| B1 | Google reviews: ask every active and trial shop for a review on the GBP (WhatsApp message + QR card at install) | Abdul's team | 5 real reviews in 30 days, then 3-5 a month |
| B2 | Show real reviews on Home, Pricing and the industry page of that trade (only with permission; review schema only for reviews visible on the page) | Website | After 5 reviews |
| B3 | 3 short case studies with real shops (pharmacy, grocery, solar or battery shop, since those pages already get clicks) | Abdul + website | 1 per 2 weeks |
| B4 | Citations / directories with the same NAP: Pakistani business directories, software listing sites (Capterra/G2/SoftwareSuggest/GetApp free listings), Crunchbase, LinkedIn company page, YouTube, Facebook, Instagram, TikTok links in bio | Abdul's team or SEO order | 20-30 listings in 60 days |
| B5 | Real links: field marketing partners' and dealers' sites, computer market dealers, POS hardware sellers, Pakistani tech/business blogs (guest posts on "FBR POS for small shops", "offline billing in load-shedding"), PR on launch of the Urdu POS | Abdul / off-page order | 5-10 quality referring domains a month |
| B6 | Free check every month: Search Console > Links (top linking sites) | Abdul | Count rising |

### Phase C. New content pages (only after Abdul allows; see section 3)

In this order, each EN + UR, built from FACTS.md only, linked from the matching industry pages and Help Center guides:
1. Feature sales pages: Offline POS software, Udhaar khata app, Inventory / stock management software, Installment (qist) software, Barcode billing software, Android POS app, Multi-branch POS.
2. Supermarket / Mart POS (split from Grocery) and Bakery & Sweets (split from Restaurant).
3. Sahiwal page (real office, GBP), then only cities where UpTrendPos has real customers or partners.
4. Blog guides, 2 a week: POS software price in Pakistan 2026; FBR POS registration step by step; who is a Tier-1 retailer; how to check an FBR invoice; khata app vs POS; cloud vs desktop POS; thermal printer and barcode scanner buying guide.
5. Free tools later: barcode label maker, invoice/receipt maker, GST calculator (link magnets).

### Phase D. Only after decisions

- Comparison hub + "UpTrendPos vs …" + "Asaan POS alternative": only if Abdul lifts the "no competitor names" rule; every competitor fact dated with a source link, no negative claims.
- PRA / SRB / KPRA / BRA, FBR Digital Invoicing, salon, integrations: only what Hamza confirms works.

---

## 5. Schedule

| When | Work |
|---|---|
| Week 1 (22-28 Dec) | A1, A5, A6 (quick), A4 (Site Kit release), B1 starts |
| Week 2 (29 Dec-4 Jan) | A2, A3, A7; B4 starts |
| Weeks 3-4 | Phase C items 1 (if allowed), B3 first case study, B5 first links |
| Monthly | Report: clicks, impressions, money-keyword positions, indexed %, reviews, referring domains; adjust |

## 6. How progress is measured

| KPI | Now (90 days) | Target by end of March 2027 (not a promise) |
|---|---|---|
| Impressions a day | about 90 | 300+ |
| Clicks a month | about 35 | 150+ |
| "pos software price in pakistan" | 54 | top 20 |
| "fbr pos integration" | about 80 | top 30 |
| Google reviews | check | 15+ |
| Referring domains (Search Console Links) | check | 30+ |
| Indexed pages (Index Watch) | 89% | 100% |
