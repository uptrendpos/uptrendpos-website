# Daily SEO run: runbook (uptrendpos.com)

Set up 21 Dec 2026 from `SEO_Audit_and_Ranking_Plan_21Dec2026.md`. Abdul's decisions that day: feature/content pages are allowed (the "no new English pages" rule of 18 Dec stays for new business types only); NO competitor names anywhere on the site; one task a day, published directly when the gates pass, then a notification.

## 0. Start
1. Clone or pull both repos: `uptrendpos/uptrendpos-website` (private) and `uptrendpos/uptrendpos-site-assets` (public). Read `site/automation/FACTS.md`, this runbook, `SEO_QUEUE.json`, and `site/HANDOFF_Website_Automation_SiteKit.md` sections 3, 5 and 24.
2. Connector: **MCP_for_SEO_uptrendpos_com** (tools `mcp__MCP_for_SEO_uptrendpos_com__*`). Site Kit endpoints are reached with its `wp_rest_request` (route `/utpk/v1/...`).
3. **Rate limit:** the connector returns 429 "Too Many Requests" on bursts. Wait 15-20 s between connector calls. On 429 wait 60 s and retry, at most 3 times; if it still fails, stop, log "blocked by 429" and notify. Never run more than about 25 connector calls in one run.
4. Check `GET /utpk/v1/status` version matches `UTPK_VERSION` in the repo; if not, stop and notify (someone else released).

## 1. Pick the task
Take the first item in `SEO_QUEUE.json` with `status` "todo". If its kind is `needs-person`, mark it `waiting-person`, notify Abdul, and take the next item. One task per run. Large tasks may be split: do part, set `status` "partial" with a `progress` note.

## 2. Rules (never break)
- Content only from FACTS.md and text already live on uptrendpos.com. Unbuilt features only with the grey "Coming soon" tag. Plan tags Pro+ / Enterprise as on the Features page.
- Never on the site: competitor names, any fee amount besides plan prices, "FBR approved/certified", customer counts, "free plan", iOS app, product brand names, PRA / SRB / KPRA / BRA support, internal tool names.
- Brand always "UpTrendPos". Free trial 7 days. Udhaar, qist and FBR invoices work offline and sync later.
- **SEO title / description live in the page code** (`data-seo-title`, `data-seo-desc`, `data-seo-kw` on the root div of the asset HTML). Change them there and republish with `/page`. Do not use the plugin's seo_update for Site Kit pages: the page code overwrites Rank Math.
- Page code may not contain `<script>`, `<style>`, comments, iframes, forms or on* attributes (`/page` rejects them). Root must be `<div class="utp ...">`.
- Before republishing any page: live md5 (`GET /utpk/v1/source?slug=&lang=&fields=md5`) must equal the repo file md5 from before your edit; if not, stop (someone changed it live).
- Backup (`POST /utpk/v1/backup {"now":true}`) before the first publish of the run.
- Urdu pages are made by the separate daily Urdu task. For a new English page, append an entry to `site/urdu-pages/queue.json` (kind "core", status "queued", note "added by SEO run <date>") before the legal pages. For changed English pages, add a note to the Urdu twin entry, unless the change was title/desc only and you also edited the Urdu asset file yourself (allowed for title/desc and link lists; Urdu twin keeps English hrefs).

## 3. How to build a new feature page (C1-C8)
- Slug is already registered in Site Kit 1.9.15 (`utpk_core_page_list`). Write `pages/<slug>.html` in the assets repo, copying the section structure and classes of `pages/fbr-pos-integration.html` and `pages/pos-software-features.html` (hero with H1 + 2 buttons WhatsApp/trial, problem, how it works, feature cards, which plan, which businesses use it (links to 4-6 industry pages), related Help Center guides (2-4 links), FAQ 5-7 questions, final CTA).
- Gates before publish: 1,000-1,600 words; one H1; focus keyword in H1, first paragraph, title and description; 8+ internal links (industries, guides, Pricing, Features, Download); no forbidden words (section 2); every claim traceable to FACTS.md.
- Publish: `POST /utpk/v1/page {"slug":"<slug>","html_url":"https://raw.githubusercontent.com/uptrendpos/uptrendpos-site-assets/main/pages/<slug>.html","publish":true}`. Raw GitHub caches about 5 minutes after a push: wait before calling.
- Add the page to the Features page or Home only as a text link inside an existing section (small edit, same md5 rule).
- Add 2-3 keywords for the page to the rank tracker (`rank_tracker add`, "keyword | /slug/").

## 4. Blog tasks (C11+)
New posts need approval in the plugin: `content_propose` (title, outline, target keyword). Mark the task `waiting-approval` with the request id and notify Abdul to approve it in the plugin Action center. The next run checks `content_requests`; if approved, `content_create` with the full post, then link it from the matching page.

## 5. Finish every run
1. Check the changed URLs: `GET /utpk/v1/check?path=/<slug>/` (status 200, title, description, H1, canonical).
2. `gsc_request_indexing` for each changed or new URL; `wp_purge_cache` if the page did not purge itself.
3. Update `SEO_QUEUE.json` (status "done", date, URLs, short note), append a dated line to `LOG.md`, commit as "UpTrendPos Bot" with the Co-Authored-By line, rebase, push both repos.
4. On Mondays also add a short KPI snapshot to the notification: clicks and impressions last 7 days vs the 7 before (gsc_search_analytics with compare), the money keywords from `rank_tracker list`, and Index Watch indexed %.
5. Notification text: what was done (links), what is next, anything blocked or waiting for Abdul.
