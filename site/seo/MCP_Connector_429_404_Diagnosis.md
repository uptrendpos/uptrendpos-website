# MCP for SEO plugin: why claude.ai connectors fail with 429 / 404, and what to fix

Prepared 21 Dec 2026 from a live Claude session that had about 20 of these connectors attached at once.
Purpose: hand this file to the Claude chat that maintains the WordPress MCP plugin ("MCP for SEO" / AGRSoft MCP Server), so the plugin is fixed once and connectors stay connected on every site.

Honesty note: the session could only see the error code each connector returned. It could NOT see the WordPress, plugin, Hostinger or CDN logs. "Evidence" below is what was observed; "Likely cause" items are hypotheses ranked by how well they fit the evidence. Each one has a check that confirms or rules it out.

---

## 1. What was observed (21 Dec 2026, 07:31-07:48 PKT)

| Connector name in claude.ai | Site | Result |
|---|---|---|
| UpTrendPos | uptrendpos.com | 429 on every try (07:31, 07:33, 07:34, 07:42) |
| Uptrendpos_MCP (added by owner 07:42) | uptrendpos.com | "connecting", then 429 at once; after the key was regenerated it turned 404 |
| MCP_for_SEO_uptrendpos_com (new key, 07:46) | uptrendpos.com | 429 on its first ever connection |
| AGRSoft | agrsoft.com | 429 at 07:31, connected by itself at 07:33 |
| AGRSoft_UK | (UK site) | 429 all morning |
| AGRSoft_PK | (PK site) | 404, then 429 |
| learningquranacademy + Learningquranacademy | learningquranacademy.com | 429 (two connectors for one site) |
| learnquranislam + Learn_Quran_Islam | learnquranislam.com | 429 (two connectors for one site) |
| AGKbiosolutions | agkbiosolutions.com | 404 (old connector) |
| mystiquesound | mystiquesound.com | 404 (old connector) |
| century-tool--adam, trunorthsolar--adam | Adam's sites | 404 |
| MCP_for_SEO_agkbiosolutions_com, MCP_for_SEO_mystiquesound_com, MCP_for_SEO_iptvbelgique_co, iptvexperte, iptvsverige, SSPerfumes | various | connected, working |

**Later the same minute (about 07:50):** `MCP_for_SEO_uptrendpos_com` and `learningquranacademy` changed to **"connected, but listing their tools failed"**. So `initialize` now succeeds, but the very next request, `tools/list` (117 tools), fails. That points straight at C3 / R5 below: either the 2nd-3rd request of the handshake hits the limit, or `tools/list` is too heavy or slow and times out.

**08:31-08:33:** `MCP_for_SEO_uptrendpos_com` loaded all its tools. The first `tools/call` (`rank_tracker list`) then failed with "Error POSTing to endpoint: Too Many Requests". After a 60-second pause, the next `tools/call` (`rank_tracker add`, 85 keywords) worked. So the limit is time-window based and also applies to tool calls, not only to the handshake: a burst (handshake + first call) trips it, and a short pause clears it.

Key facts from this table:
1. **A brand-new key got 429 on its very first request.** So the key is not the problem; the block sits before or around the key check (per IP, per site, per host, or a cached response).
2. **Many different sites returned 429 in the same minutes,** while other sites on the same plugin worked. So the block is shared by a group of sites (same hosting account/server, same CDN/firewall, or same blocked client IP), not by one site.
3. **AGRSoft recovered by itself in about 2 minutes; the others did not** while Claude kept retrying. A block that never clears while the client keeps knocking points to a sliding / extending ban.
4. **404 = old connector URLs** (AGKbiosolutions and mystiquesound are 404 while their newer MCP_for_SEO_* twins work). After key regeneration the previous connector went from 429 to 404, so an old key/URL answers 404 instead of a clear "key revoked".
5. **Duplicate connectors for the same site** (uptrendpos x3, learnquran x2 each, agkbio x2, mystique x2). Every duplicate multiplies the requests that site receives.

How the Claude client behaves (important for the rate limit):
- At the start of a session, and again on **every user message while a connector is failing**, Claude reconnects every attached connector: `initialize`, `notifications/initialized`, `tools/list` (117 tools), often `prompts/list` / `resources/list`. That is 3-5 HTTP requests per connector per attempt, and several attempts within a minute.
- All claude.ai connector traffic leaves from a **small pool of Anthropic egress IPs**, shared by every connector and every customer. Any limit or firewall rule keyed by client IP treats all of that as one "client".

---

## 2. Likely causes, ranked

### C1. Rate limit keyed by client IP (plugin or host) - most likely
- **Evidence:** new key blocked at once; many sites blocked together; all traffic comes from shared Anthropic IPs.
- **Where it can sit:** (a) the plugin's own limiter if it counts per IP; (b) Hostinger firewall / Imunify360 / ModSecurity / LiteSpeed anti-bot on `/wp-json/`; (c) Hostinger CDN or Cloudflare "bot / DDoS protection".
- **Check:** in the plugin, look for how the limiter key is built (`$_SERVER['REMOTE_ADDR']`, `HTTP_X_FORWARDED_FOR`). In hPanel check Security > Firewall / Malware scanner logs and Advanced > Access logs for 429 on the MCP route; look at the response headers of a 429 (`server: hcdn`, `cf-ray`, `x-litespeed-*` tell you which layer answered).
- **Fix:** limit per **API key / connection id**, never per IP. Allowlist the MCP route in the host firewall/CDN (see section 3, R6).

### C2. Ban window that extends on every blocked request
- **Evidence:** AGRSoft cleared in about 2 minutes, but sites that Claude kept retrying stayed blocked for 15+ minutes.
- **Check:** in the limiter code, does a request that is already blocked still increment the counter or reset the ban expiry (`set_transient(..., $ttl)` on every hit)?
- **Fix:** fixed window; blocked requests do not count and never extend the ban; always send `Retry-After`.

### C3. Limit too low for the MCP handshake, or tools/list too heavy
- **Evidence:** uptrendpos and learningquranacademy reached "connected" (initialize OK) but `tools/list` failed. One connect = 3-5 requests; with retries and duplicates a single site can see 20-60 requests in a minute with no real work done.
- **Fix:** do not count `initialize`, `notifications/*`, `tools/list`, `prompts/list`, `resources/list`, `ping` against the limit (or give them a separate generous bucket). Count only `tools/call`, and weight heavy tools (`wp_run_php`, `audit_run`, `backup`, `gsc_*`).

### C4. 429 or 404 response cached by CDN / page cache
- **Evidence:** fits "new key still 429" if the edge serves a cached error for the same URL. uptrendpos.com runs behind Hostinger CDN (hcdn) plus WP-Optimize page cache.
- **Check:** look for `x-cache: HIT`, `age:` or `cf-cache-status: HIT` headers on the 429/404.
- **Fix:** the MCP route sends `Cache-Control: no-store, private` and `X-LiteSpeed-Cache-Control: no-cache` on every response including errors; exclude the route from WP-Optimize, LiteSpeed and the CDN cache.

### C5. Shared hosting resource limits (entry processes / PHP workers)
- **Evidence:** possible if several of the 429 sites share one Hostinger account; 20 connectors reconnecting at once plus WP-Cron jobs (backups, Index Watch, daily pushes) can exceed concurrent-process limits. Hostinger may answer that with 429/503.
- **Check:** hPanel > Hosting > Resource usage (Entry processes, CPU, "limits reached" at 07:30). Note which of the 429 sites share an account.
- **Fix:** keep MCP responses fast (cache `tools/list`), move heavy jobs off peak, stagger the plugin's own cron jobs across sites.

### C6. Plugin "busy" lock answers 429
- **Possible if** the plugin returns 429 while a long job (backup, audit, automation run, scheduled review) holds a mutex.
- **Check:** search the plugin for `429` and for lock/transient names around automation and review runs.
- **Fix:** read-only requests and handshake never wait on a job lock; a busy write returns a normal JSON error ("busy, retry in N s"), not HTTP 429.

### C7. Rotated key / old URL answers 404 (cause of the 404 group)
- **Evidence:** old connectors 404; Uptrendpos_MCP went 429 to 404 right after the key was regenerated; newer twins work.
- **Fix:** a wrong, old or revoked key returns **401** with a JSON message ("This key was revoked on <date>; reconnect with the new key"). Never 404. Keep the endpoint URL stable; the key must not be part of the path.

### C8. Duplicate connectors (operator side, multiplies C1-C5)
- **Evidence:** 2-3 connectors per site in the same account.
- **Fix:** one connector per site, named `MCP_for_SEO_<domain>`. Remove the extra ones listed in section 4.

---

## 3. Requirements for the plugin fix (give this to the plugin chat)

**R1. Rate limiting**
- Key the limiter on API key / connection id. Never on IP (`REMOTE_ADDR`, `X-Forwarded-For`).
- Handshake and discovery methods (`initialize`, `notifications/*`, `ping`, `tools/list`, `prompts/list`, `resources/list`) are never limited, or have their own bucket of at least 120/min.
- `tools/call`: default at least 120/min and 3,000/hour per key, set in the admin screen; heavy tools cost more points.
- Fixed window. Blocked requests do not increment the counter or extend the window.
- Every 429 carries `Retry-After` (seconds) and a JSON body `{error:"rate_limited", retry_after, limit, window, key_id}`.
- Admin screen: current usage per key, "Unblock now" button, log of the last 200 throttled requests (time, method, tool, key id, IP).

**R2. No caching of the MCP endpoint**
- Every response, including errors, sends `Cache-Control: no-store, private`, `Pragma: no-cache`, `X-LiteSpeed-Cache-Control: no-cache`, and `Vary: Authorization`.
- On activation and on every update, add the route to the exclude lists of LiteSpeed Cache, WP-Optimize, WP Rocket and W3TC when those are active; show a warning if a CDN is detected.

**R3. Stable connection, no surprise disconnects**
- One stable endpoint URL per site (`/wp-json/<ns>/v1/mcp`). The key goes in the `Authorization: Bearer` header (or a query parameter only if claude.ai requires it). It is never part of the path.
- Keys never expire on their own. Rotation has a **grace period**: the old key keeps working for 24 hours (setting), then returns 401 "revoked".
- Preferred: support **OAuth 2.1** as the MCP spec describes for remote servers (dynamic client registration, PKCE, refresh tokens). claude.ai can then refresh tokens itself and the owner never pastes keys again.

**R4. Correct status codes**
- 401 = missing, wrong or revoked key (with a reason).
- 403 = key is valid but the action is not allowed (read-only, write switched off).
- 404 = only a truly unknown route.
- 429 = only the R1 limiter.
- 503 + `Retry-After` = maintenance or a lock you cannot wait on.
- Never send HTML error pages to the MCP route; always JSON-RPC errors.

**R5. Fast, light handshake**
- Cache the `tools/list` result (object cache or transient, cleared on plugin update or settings change). Target under 300 ms for `initialize` and `tools/list`.
- Do not load Elementor, WooCommerce or other heavy code during handshake requests.
- Optional: a setting to expose a smaller tool set per site (many sites do not need the 117 tools).

**R6. Host and CDN compatibility**
- A built-in **Self-test** button (admin page) that calls the endpoint from outside through a loopback request and reports: status, which layer answered (headers `server`, `x-cache`, `cf-ray`, `x-litespeed-*`), cache headers present, and latency.
- Documentation and an admin notice telling the owner how to allowlist `/wp-json/<ns>/` in: Hostinger CDN (bypass cache + bot protection off for this path), Cloudflare (WAF skip rule + cache bypass), Imunify360 / ModSecurity, Wordfence and Solid Security (rate-limit allowlist), LiteSpeed reCAPTCHA / anti-bot.

**R7. Background jobs must not starve MCP**
- Plugin cron jobs (Index Watch, daily push, scheduled review, backups) run with a lock and spread out (random minute offset per site), never all at the same minute across 20 sites.
- MCP handshake and read requests never wait for those locks (see C6).

**R8. Health and status**
- `GET /wp-json/<ns>/v1/health` with no auth returns `{ok, plugin_version, php, wp, limiter: {mode:"per_key"}, cache_bypass: true}`. Never return secrets.
- Log every rejected request with a reason code (rate_limited, bad_key, revoked_key, firewall_suspected) so the next diagnosis takes minutes, not guesses.

---

## 4. Owner checklist (Abdul's side, no code)

1. **Remove duplicate and dead connectors** in claude.ai > Settings > Connectors. Keep one per site:
   - uptrendpos.com: keep `MCP_for_SEO_uptrendpos_com`; remove `UpTrendPos` and `Uptrendpos_MCP`. (Note: the old "UpTrendPos" connector also served the custom Site Kit tools used for this website; make sure the kept connector has the same access before removing it.)
   - learningquranacademy.com: keep one of `learningquranacademy` / `Learningquranacademy`.
   - learnquranislam.com: keep one of `learnquranislam` / `Learn_Quran_Islam`.
   - agkbiosolutions.com: remove `AGKbiosolutions` (404), keep `MCP_for_SEO_agkbiosolutions_com`.
   - mystiquesound.com: remove `mystiquesound` (404), keep `MCP_for_SEO_mystiquesound_com`.
   - `century-tool--adam`, `trunorthsolar--adam`, `AGRSoft_PK`: 404 = old key; reconnect once with the current key or remove.
2. **Do not regenerate keys or re-add connectors while a 429 is active.** Each attempt sends more requests and can extend the block.
3. **Attach only the connectors a chat needs** (for example, only uptrendpos in the UpTrendPos project). Twenty attached connectors means twenty reconnects on every session start.
4. Find out which of the 429 sites share one Hostinger account and server. If they all do, look at that account's firewall and resource limits first (C1, C5).

---

## 5. Acceptance tests after the plugin fix

1. Run 30 connects (initialize + tools/list) in 60 s with one key: no 429.
2. Run 300 `tools/call` reads in 60 s: 429 with `Retry-After`; after that many seconds the next call succeeds (the ban does not extend).
3. Run the same tests from two different keys on one site: the limits are independent.
4. Regenerate the key: the old key still works during the grace period, then returns 401 "revoked" (not 404).
5. Get a 429 and a 401: the response headers show `Cache-Control: no-store` and no `x-cache: HIT`; a second request from a new key is not served the cached error.
6. Self-test button: reports the answering layer and passes on a Hostinger + CDN site.
7. Attach 20 connectors in one claude.ai session and start a new chat: all connect within 30 s, none 429.
8. Run all plugin cron jobs at once: `initialize` stays under 1 s.

---

## 6. Prompt to paste in the plugin chat

> Attached is a diagnosis of our MCP for SEO WordPress plugin. claude.ai connectors keep failing with HTTP 429 (even with a brand-new key, and on several sites at the same minute) and 404 (old connectors after key rotation). Audit the plugin code for the causes C1-C7 (rate limiter key and window logic, cache headers, status codes, key rotation, handshake cost, cron locks) and implement requirements R1-R8 surgically, without breaking existing tools or safety rules. Show me where each cause is in the code (file and line) before changing it, then give the changes and a version bump, and confirm against the acceptance tests in section 5.
