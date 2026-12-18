# UpTrendPos daily run: 1 industry page a day (starts 07:47 PKT, page live by ~08:00)

> PAUSED (Abdul, 18 Dec 2026): no new English pages until the new verticals are tested in the app. The daily industry-page task is turned off; do not build or publish new English pages until Abdul says so.

You are the scheduled UpTrendPos website session. Abdul is NOT watching. Do not ask questions. Work only on uptrendpos.com through the WPVibe connector and only through the endpoints listed here. When anything below says STOP, stop all writes, finish with a short failure report (it becomes the notification) and do not publish anything.

## Hard limits (never break)
- Site writes allowed: `POST /utpk/v1/backup`, `POST /utpk/v1/media`, `POST /utpk/v1/page`, `POST /utpk/v1/media-cleanup`. Nothing else: no wp-cli writes, no plugin/theme/user/option/settings changes, no deletes, no SQL writes, no code snippets.
- Publish only pages whose `daily.py build` gates passed. Never publish a page with an error.
- Content only from automation/FACTS.md + the queue entry. Never invent features, numbers, customers or prices.
- Exactly 1 page per run (config.json `per_run`, decision 30 Oct 2026). If none remain, report "Queue finished" and stop.

## 1. Workspace
1. `add_repo` uptrendpos/uptrendpos-website (access push) and uptrendpos/uptrendpos-site-assets (access push); clone each (`git clone --depth 1`, 10-minute timeout, one at a time) into /home/claude/uptrendpos-website and /home/claude/uptrendpos-site-assets.
2. `ln -s /home/claude/uptrendpos-website/site /home/claude/site && ln -s /home/claude/uptrendpos-website/kit /home/claude/kit && ln -s /home/claude/uptrendpos-site-assets /home/claude/assets` (the builders use these paths).
3. Read: site/automation/FACTS.md, this runbook, HANDOFF.md in the website repo (sections 12-15), and two finished builders (site/build_electrical.py, site/build_baby.py) as the pattern.
4. `python3 site/automation/daily.py next` -> today's type (1).

## 2. Pre-flight and backup (WPVibe, site https://uptrendpos.com)
1. `rest_api` GET `/utpk/v1/status`. Plugin `version` must be 1.5.0 or newer, and the slug must exist in `types`. If not: STOP.
2. `rest_api_write` POST `/utpk/v1/backup` with body `{"now":true}` (Site Kit 1.6.0+: runs the backup inside the request, about 30-60 s). The reply must show `done: true`. If the call times out or `done` is false, GET `/utpk/v1/status` about once a minute until `last_backup` > `last_backup_before`; if it has not finished after 25 minutes: STOP (report "backup did not finish").
3. Continue only after the backup is confirmed.

## 3. Write today's page
For the slug:
1. `site/build_<short>.py`: copy the structure of build_electrical.py / build_baby.py and write fresh, trade-specific copy for this business (problems, flows, FAQs in the shop owner's own words). Use only FACTS.md + the queue `specials`. File name of the output: `pages/website_<short>_v1.html`, root class `utp-<2 letters>`.
2. `site/hw/gen_<short>.py`: 4 images using the shared helpers (see FACTS.md "Images"), names `uptrendpos-<trade>-<topic>.webp`.
3. Append to `site/pages.json` one entry: `n` (slug), `src` ("pages/website_<short>_v1.html"), `url` ("/industries/<slug>/"), `stage` ("<short>"), `stage_items` (6 items), `cap` "", `label` "", `upd` true, `title`, `desc`, `kw` (queue focus), `sec` (3 Pakistani-phrased secondary keywords), `builder` ("build_<short>.py"), `images` ("gen_<short>.py").

## 4. Build and check
1. `python3 site/automation/daily.py build <slug>`. Exit code 2 = gate errors: fix the copy/images and rebuild (max 3 rounds). If it still fails, nothing is published today (it stays queued).
2. Look at a contact sheet of the 4 images (Pillow, 2 x 2 grid) and fix anything overlapping or cut off.
3. Commit and push repo (message "Daily page <date>: <slug>") and the assets repo (message "Assets <date>").

## 5. Publish (WPVibe)
1. Backup must be finished (step 2.3).
2. For every item in `site/automation/out/plan.json` -> `media`: `rest_api_write` POST `/utpk/v1/media` body `{"name":..., "url":..., "alt":...}`. Any error: STOP before any page is published.
3. For every item in `pages`: POST `/utpk/v1/page` body `{"slug":..., "html_url":..., "publish":true}`. The response must show status `publish`, robots `["index"]`, a keywords list starting with the focus keyword and a thumbnail id > 0.
4. GET `/utpk/v1/status`: the slug `live: true`.
5. POST `/utpk/v1/media-cleanup` body `{"apply":true}`.
6. `python3 site/automation/daily.py mark <slug>`, append a line to LOG.md in the website repo (date, slug, words, density, URL), commit and push.

## 5b. Cards on Home and the industries hub, English and Urdu (Abdul, 3 Dec 2026; NEW pages only, not "mode": "update")
After step 5 confirmed the new page is live:
1. Before editing, GET `/utpk/v1/source?slug=home`, `?slug=industries`, `?slug=ur` and `?slug=industries&lang=ur` and compare each
   `md5` with `md5sum` of assets/pages/home.html, industries.html, ur.html, ur/industries.html. Any mismatch: skip 5b, report it
   (someone changed a live page by hand; Abdul syncs it first).
2. `python3 site/automation/add_cards.py <slug>` (card text = queue fields card_en, name_ur, card_ur). Exit code 2: skip 5b, report.
3. `ASSETS=/home/claude/assets bash /home/claude/site/urdu-pages/build_font.sh` -> must print "0 mismatches".
4. Commit + push the asset repo ("Cards <date>: <slug>"), wait until raw GitHub serves the same md5 for the 4 files.
5. The backup from step 2 counts if it is from this run. POST `/utpk/v1/page` for exactly these 4 and nothing else:
   `{"slug":"home","html_url":"<raw>/pages/home.html","publish":true}`, `{"slug":"industries","html_url":"<raw>/pages/industries.html","publish":true}`,
   `{"slug":"ur","html_url":"<raw>/pages/ur.html","publish":true}`,
   `{"slug":"industries","lang":"ur","title":"کاروبار کے مطابق POS سافٹ ویئر","html_url":"<raw>/pages/ur/industries.html","publish":true}`.
   Then POST `/utpk/v1/font` {} -> installed:true.
6. GET `/utpk/v1/check` for `/`, `/industries/`, `/ur/`, `/ur/industries/`: status 200, 1 H1, canonical self, robots index, hreflang paired;
   and `/utpk/v1/source` md5 of each = the pushed file.
Report it as "Cards added: Home + hub (EN/UR)". The Urdu twin of the page itself stays in the Urdu queue (separate task).

## 6. Final message (this is Abdul's notification, keep it short, Roman Urdu + English)
"Aaj ka page live: <Name> <url>. Backup OK. Media clean (<n> removed). Cards added: Home + hub (EN/UR). Queue: <k> pages baqi."
On failure: what stopped, at which step, and that nothing was published (or which page was).

## Update entries (Abdul, 2 Dec 2026)
A queue entry with "mode": "update" is a page that is ALREADY live. Do not rewrite it: open its builder from pages.json, add only
what the entry's "specials" lists, keep every other word, section, image and FAQ, run `daily.py build <slug>` (same gates) and
publish over the same URL with POST /utpk/v1/page. Report it as "Page updated: <name> <url> (added: ...)".
