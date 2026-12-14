# Trajekt — Growth execution notes (branch: growth-exec)

Working record for the autonomous execution of the 541-point Managed Feed Desk plan.
Guardrails held: **all work on the `growth-exec` branch; nothing pushed to `main` or deployed without Gav's explicit go.** Items needing Gav (credentials, external applications, business decisions) are queued, not faked.

Last updated: 2026-12-14.

---

## A. The two foundational audits (done, read-only)

### A1. Google API / errored-feeds audit — the "Merchant API migration" lead is a DEAD END
The plan's P0 theory (R-04/R-05) was that the deprecated Google Content API (sunset 18 Aug 2026, HTTP 410) was causing the errored feeds. **It is not.** Trajekt never pushes products to Google — it *generates* feed files (RSS XML / CSV) that Merchant Center PULLS via scheduled fetch. There is no Content API or Merchant API product-upload path anywhere in the repo (grep for `content.googleapis.com`, `shoppingcontent`, `merchantapi`, `amountMicros` = 0 hits). The only Google host called at runtime is the Google **Ads** API (reporting), which is current (v25).

**The real causes of the two errored feeds (per `FEED-RELIABILITY-REPORT.md`):**
- **PowerTool World – Google Shopping:** HTTP 403 from the external source `www.powertoolworld.co.uk/media/MMDB.xml` — their side blocks the fetch. Needs: resilient fetch (UA/headers, retry, or an agreed source URL with the client).
- **Road to Dirt (~57–66k products):** Shopify paged pull terminates/truncates at the import time budget. Fix path = `use_bulk=true` (`run-feed.js:249` → `fetchViaBulk`), but the bulk path currently fails on a no-op submit and reverts to paged.

**Plan corrections:** R-04 → DONE (audited). R-05 "Merchant API migration" → N/A as a feed-error fix (re-scope to "keep Google Ads API version current"). R-06 "fix the two errored feeds" → re-point at (1) PTW external-403 source handling, (2) Road-to-Dirt bulk-pull fix. These are real code changes in the live app pipeline and are **held for a reviewed step** (untested feed-pipeline edits are exactly what breaks client feeds).

### A2. Marketing-site SEO + IA audit — structure is SOUND; gaps are depth, hubs, a few fixes
189 real indexable pages (= sitemap). **No broken internal links. No orphans except `404.html`. Every page has title + meta + canonical + exactly one H1 + schema.** Pricing Free/£19/£49/£99 is consistent. So the architecture already beats Shoptimised (77) and rivals Feedonomics — confirming the earlier finding that the gap is depth/authority/rankings/conversion, **not** page count or structure.

Concrete issues found (all fixable without disturbing ranking URLs):
1. **DMS cluster is thin/programmatic** — 19 `*-vehicle-feed.html` at ~78% average similarity, identical templated title/desc/H1, 1 inbound link each. 5 target **US-only** DMS (DealerCenter, AutoManager, autoX, Goxee, MyDealershipView) with low UK relevance.
2. **Over-length meta** — 29 titles >60 chars and 26 descriptions >160 (almost all the DMS + vehicle cluster).
3. **Schema depth gap** — DMS pages carry only WebPage+BreadcrumbList (no FAQPage, no SoftwareApplication/Offer); vehicle money pages lack SoftwareApplication/Offer. `chatgpt-product-feed.html` is the gold-standard `@graph` to copy.
4. **No hubs** — `/vs`, `/industries`, `/services`, `/tools` don't exist; `for-automotive/-ecommerce/-fashion/-agencies` aren't in the nav; comparison pages linked only ad-hoc.
5. **30 weakly-linked pages** (1 inbound) — incl. the 5 `*-google-shopping.html` and `google-shopping-title-checker.html`.
6. **Cannibalisation** — several 1-intent-many-pages clusters (disapprovals ×4, titles ×5, custom labels ×4, ChatGPT how-to near-dup, platform double-ups).

---

## B. Decisions for Gav (do NOT guess — business/outward-facing)

1. **Agency pricing: £149/mo vs "Agency POA".** The live site prices Agency at **£149/month** consistently (pricing.html, index.html, for-agencies.html, 7 more + schema `Offer`). The strategy/SEO_CHECKLIST says **Agency POA**, and the managed-desk plan (BL-01) implies higher managed/agency pricing (~£550 managed / ~£1,200+ agency). These three disagree. **Changing live prices is Gav's call** — not auto-changed. Decision needed: keep £149, move to POA, or set the new managed/agency ladder.
2. **Design direction: full dark-editorial rebuild vs elevate the light system.** The whole live site is a coherent *light* system. Hero direction A (chosen) is *dark editorial*. We cannot have both without a staging rebuild reviewed in one glance (task D-12). Current approach: build the new direction as a **staging prototype** (`_staging/`, not deployed); live pages untouched until approved. Decision needed at review: adopt dark rebuild (then migrate 136 pages + 301s) or keep/elevate light.
3. **US-only DMS pages:** redirect (301) the 5 US-only DMS pages into the hub, or keep? (Recommend redirect — thin + low UK relevance.)
4. **Page merges / 301s** (disapprovals ×4 → `feed-disapprovals.html`; `product-feed-management-software.html` → `product-feed-management.html`; `blog/shopify-to-chatgpt.html` → end-to-end; two custom-label blogs → one): these change live URLs, so **held for sign-off** before applying.

---

## C. Query → page ownership map (lock this; stop cannibalisation)

| Intent | Owning page | Supporting |
|---|---|---|
| automotive feed management | `for-automotive.html` | `dms-vehicle-feeds.html`, `blog/trajekt-for-automotive-what-it-does.html` |
| google vehicle ads uk | `google-vehicle-ads-feed.html` | `blog/google-vehicle-ads-uk-guide.html` |
| meta automotive inventory ads | `meta-vehicle-ads-feed.html` | `blog/vehicle-ads-google-vs-meta.html` |
| google shopping feed | `google-shopping-feed.html` | `google-merchant-center.html`, `*-google-shopping.html` |
| awin product feed | `awin-product-feed.html` | `blog/awin-affiliate-feed-guide.html` |
| merchant center disapproved/suspended | `feed-disapprovals.html` | `help/merchant-center-disapprovals.html`, `blog/google-shopping-disapprovals.html` |
| chatgpt product feed | `chatgpt-product-feed.html` | `blog/shopify-to-chatgpt-end-to-end.html` |
| product feed management (brand) | `product-feed-management.html` | `product-feed-automation.html`, `for-ecommerce.html` |
| managed vs DIY feeds | **NEW: `/managed-feed-service`** | the managed-desk repositioning surface |

---

## D. Managed-desk IA delta (additive — no ranking URL changes)

1. **Managed Desk** — new `/managed-feed-service` (owns "managed vs DIY"); add nav item between Feed Management and Pricing.
2. **Industries hub** — new `/industries` linking existing `for-automotive/-ecommerce/-fashion`; add nav dropdown.
3. **Agencies** — promote existing `for-agencies.html` into nav.
4. **Free Tools hub** — new `/tools` linking `google-shopping-title-checker.html`, `free-product-feed-tool.html` (fixes weak linking).
5. **Comparisons hub** — create missing `vs/index.html`.
6. **AI Commerce** — consolidate ChatGPT Feed + OpenAI Ads nav items under one `/ai-commerce` dropdown.

---

## E. What's been built / changed on this branch so far

- `_staging/` — new **dark-editorial staging prototype** (direction A): `index, platform, rules-and-ai, managed, automotive, pricing` + `styles.css`. Not linked from the live site; not deployed. Images inlined. **Emoji / em dashes / decorative glyphs: 0** (house rule).
- `_staging/rules-and-ai.html` — **world-class Rules & AI page** (the explicit new ask): articulates all 17 rule types + conditional + performance rules + the Claude AI layer (titles, descriptions, attributes with the no-fabrication guardrail, auto-GPC, model/credits transparency, per-channel, preview, recipes). Full SEO: SoftwareApplication + BreadcrumbList + FAQPage schema, title/meta/canonical/OG, one H1, breadcrumb, 6-Q FAQ, CTAs.
- `GROWTH_EXEC_NOTES.md` — this file.

---

## F. Safe fixes applied to LIVE pages on this branch (reviewable, not deployed)

(See commits.) Mechanical, additive, pure-upside only — no URL changes, no pricing changes, no merges.

---

## H. PERFORMANCE REVIEW — real Search Console + GA4 data (pulled 2026-12-14, last 3 months)

This is the evidence base that should drive the build. Done before building further, per Gav.

### H1. Search Console (trajekt.co.uk) — the numbers
- **66 clicks / 15,200 impressions / 0.4% CTR / avg position 22.8** (3 months). 651 ranking queries, 165 ranking pages.
- **Almost every click is brand.** "trajekt" = 4 clicks @ pos 8.6 (4.7% CTR). Nearly every non-brand query has **0 clicks** despite ranking. **The problem is CTR + ranking depth, not demand.**

### H2. Impressions are concentrated in a few page-1 automotive/Awin pages bleeding clicks
| Page | Impr | Pos | CTR |
|---|---|---|---|
| `/meta-vehicle-ads-feed` | **2,286** | 9.2 | 0.6% |
| `/awin-product-feed` | **1,653** | 10.6 | 0.2% |
| `/product-feed-management` | **1,588** | 44.3 | 0.1% |
| `/for-automotive` | 768 | 20.9 | 0.3% |
| `/vehicle-ads-guide` | 632 | 21.6 | 0.5% |
| `/google-vehicle-ads-feed` | 392 | 34.4 | 1.3% |
| `/blog/vehicle-ads-google-vs-meta` | 558 | 13.1 | 0.4% |

**Single highest-ROI action on the whole site:** rewrite title/meta (CTR) on `/meta-vehicle-ads-feed` (2,286 impr, already page 1, 0.6% CTR) and `/awin-product-feed` (1,653 impr, page 1, 0.2% CTR). Lifting these two from <1% to ~3% CTR is ~90 extra clicks/quarter from two pages, no new content needed.

### H3. Query themes (by impressions) — automotive dominates, confirming the beachhead
- **Automotive/vehicle (strongest: high impr + best positions):** automotive feed management 348 @ **10.9**; automotive product feed 236 @ 27.6; vehicle ads 164 @ 18.3; meta automotive inventory ads 144 @ **14.0**; leisure vehicle dealership pricing display 135 @ **14.3**; automotive inventory ads meta 112 @ 14.8; google vehicle ads uk 134 @ 38.8; auto's feed management 77 @ **13.2**. → **Automotive is unambiguously the beachhead.**
- **Awin (good positions, uncontested):** awin product data feeds 128 @ 17.5; awin product feed api 118 @ 16.5; awin product feed 25 @ **9.5**; awin product feeds 22 @ **8.2**. → Secondary beachhead; push to top 3.
- **AI commerce (first-mover working):** perplexity shopping feed management 73 @ 13.8; perplexity product feed 69 @ 14.3; product feeds for perplexity 47 @ **11.9**; chatgpt shopping feed 46 @ 43.7. → Good positions on Perplexity; ChatGPT needs ranking work.
- **Generic head terms (big impr, terrible positions — long game):** product feed management 352 @ 50.2; feed management 161 @ 63.7; product feed optimisation 111 @ 66.8. → Page 5-6; not quick wins.
- **Comparison intent (bottom-funnel):** shoptimised 104 @ 27.7; feedonomics alternative 38 @ 19.9; channable competitors 23 @ 27.0.
- **Bing/Microsoft:** a large cluster of 20-78 impr terms @ pos 22-44 → connector + content opportunity.

### H4. GA4 (property 546621418) — the measurement blind spot is REAL
- **Key events: "No data available."** No conversion/key events configured. GA4 itself prompts "Complete your implementation by collecting Lead Gen Key Event." → **F-02 confirmed: we are flying blind on conversions.** This is the #1 measurement fix.
- **Search Console is NOT linked to GA4** (GA4 shows the "Link your Search Console property" recommendation). → **F-04 confirmed.** 1-min setup, but it changes Gav's GA4 config → held for consent.
- **Traffic is tiny and bot-inflated.** Last 7 days: 48 active users, 51 sessions, 176 events. Top locations: **Singapore 16-17, Ashburn (AWS), Shanghai, Luoyang** — datacentre bots. **Real UK users ≈ 9/week.** Channels: Direct 42 (mostly bots), Organic 9. → **F-05 confirmed: bots inflate everything; filter them.**

### H5. What the data CHANGES about priorities (evidence-based)
1. **Organic is not yet a channel** (~9 real UK users/week; 66 organic clicks/quarter). So the managed-desk GTM must be **outbound-led now** (OB workstream) — SEO is a compounding medium-term play, not next week's clients. Build accordingly: outbound + the zero-risk audit wedge first.
2. **SEO quick wins are CTR + ranking on the existing page-1 automotive/Awin assets** — NOT new pages. Rewrite titles/metas on `meta-vehicle-ads-feed`, `awin-product-feed`, `for-automotive`, and push `product-feed-management` (pos 44) + `google-vehicle-ads-feed` (pos 34) up.
3. **Automotive-first is confirmed by data**, not just strategy. Lead the site, the outbound and the content with automotive; Awin + Perplexity/AI are the strong seconds.
4. **Measurement must be fixed before we can judge anything** (F-02/04/05). This needs GTM/GA4 access and a deploy → **held for Gav** (see below). Until then every "did it work?" is unanswerable.

**Plan status updated:** S-01, S-02, S-03 (SC triage + query→page map) = DONE from this review. F-02/F-04/F-05 = confirmed (diagnosed, fixes pending access).

---

## G. Held for Gav / reviewed step (NOT auto-applied)

- Agency pricing change · dark-vs-light rebuild · US-only DMS redirects · all page merges/301s · live feed-pipeline code fixes (PTW 403, Road-to-Dirt bulk) · anything needing credentials (GA4/GTM, Stripe, Supabase, Search Console) or external applications (Shopify submit, Awin, Google VFSP/CSS).

## I. 2026 SITE BUILD (commit b06f0ce, growth-exec, NOT deployed)

### I1. Measurement root cause (why GA4 had no key events)
- The page-level gtag `GT-M3KMQZWH` routes ONLY to Google Ads `AW-16511670068`. GA4 `G-VV5KEK1JLX` loads only via GTM `GTM-WCT2PCQT`.
  So the old `start_free_click` gtag events never reached GA4. Not a config typo; an architecture gap.
- Fix on branch: `site.js` pushes every event to the dataLayer AND gtag. Events: `sign_up_click`, `sign_in_click`,
  `audit_cta_click`, `audit_form_start`, `generate_lead`, `audit_form_fallback`, `email_click`, `booking_click`.
- Search Console is now LINKED to GA4 (done in Gav's GA4, 2026-12-14).
- Bot traffic (Singapore/Ashburn datacentres): GA4 has no setting for this (data filters are IP-based internal/dev only;
  known bots are already excluded). Handle at report level: segment by country/city or exclude in Explorations.

### I2. Found live, fixed on branch
- https://www.trajekt.co.uk/SEO_CHECKLIST.md is publicly served (200). `.vercelignore` now excludes `*.md`, `_build`,
  `_staging`, `_template.html`, `_base.css`. Takes effect on deploy.
- Real client name in the homepage hero mock-up: removed (new homepage).
- Invalid `SearchAction` schema on homepage (no /search exists): removed.
- 59 of 190 pages overflowed horizontally on phones (legacy inline grids, no breakpoint). All 190 now fit at 375px.
- Text tick/cross glyphs injected through CSS `content` (pricing, vs pages): replaced with drawn SVG marks; QA now guards it.

### I3. What was built
- Build system `_build/`: `build.py` (reads main, writes output; `--check` runs QA), `shell.py` (bespoke page head/schema),
  `chrome.py` (nav, mega menu, footer, vertical panels, icons), `layer.css`, `site.js`, `seo.json`, `qa.py`.
  Re-run after ANY change on main: `python3 _build/build.py --check`.
- New/rebuilt pages: `/` (managed-first, three routes), `/feed-audit` (lead form), `/managed-feed-management`,
  `/for-automotive` (target: automotive feed management), `/awin-product-feed` (target: awin product feed / data feeds / API).
  All facts on the auto and Awin pages are from `_build/RESEARCH-NOTES.md` (sourced, Dec 2026).
- Every legacy page: new nav/footer, audit-first CTAs on auto/Awin/managed clusters, vertical "managed" panel.
- 51 title/description rewrites aimed at the page-1 pages bleeding CTR (H2) plus the DMS cluster, help, legal.
- Sitemap regenerated by the build (190 URLs, honest lastmod). llms.txt leads with the managed service.
- QA: 0 hard failures, 0 length warnings, 28,252 internal links checked, audit form tested (validation, success,
  fallback, events) with the network stubbed.

## J. FOR GAV (in order)
1. **Review the preview, then deploy the site**: merge `growth-exec` (trajekt-site) to main. Deploy = live.
2. **Deploy the app** commit `0cb6d03` (trajekt-deploy, `api/audit-request.js`) BEFORE or WITH the site, and confirm
   `RESEND_API_KEY` is set in the app's Vercel env (probably is; welcome emails use it). Leads go to `LEADS_TO`
   (default info@trajekt.digital). Without it the form still works: it falls back to a pre-filled email.
   NOTE: trajekt-deploy has ~10 uncommitted `api/*.js` modifications that are NOT from this work. Check them before deploying.
3. **GTM (2 minutes)**: add a GA4 Event tag, trigger = Custom Event, regex
   `^(sign_up_click|sign_in_click|audit_cta_click|audit_form_start|generate_lead|email_click|booking_click|audit_form_fallback|tool_use)$`,
   event name `{{Event}}`. Publish. Then in GA4 mark `generate_lead` and `sign_up_click` as key events.
4. **Confirm wording**: the audit page promises "reply within one working day". Change in `_build/pages/feed-audit.html` if not.
5. **Pricing decision**: managed pricing is "priced on scope" everywhere (no numbers). Self-serve prices unchanged.
6. After deploy: resubmit sitemap in Search Console; request indexing for /, /for-automotive, /awin-product-feed,
   /meta-vehicle-ads-feed, /managed-feed-management, /feed-audit.

## K. Photography, logo and favicon (2026-12-14, evening)
- Every page now carries real photography (Direction A, concept A hero treatment): a full-bleed hero photo with a dark veil on all 191 pages, plus an in-page photo band (or an in-article figure on blog posts). Help articles get a photo band above the article.
- Library: 177 curated free-licence Unsplash photos in `_build/images.json` (theme + alt + measured brightness). `_build/images.py` picks by page topic (automotive, leisure, retail, people, tech), least-used first, so 164 different photos are spread across the site, max 3 uses each, no neighbouring pages repeat. Hand-picked heroes for the five hub pages. Hotlinked from Unsplash's CDN (auto-format AVIF/WebP, responsive srcset); every URL verified 200.
- Logo: the stroked "T" tile is replaced by three ascending data points (Gav picked "dots"). Favicon set: /images/trajekt-icon.svg + favicon-32/96 PNG + apple-touch-icon + 512px schema logo. Old /images/favicon.svg overwritten with the new mark.
- Header CTA is "Start for free" (app). Audit stays in the mobile drawer and Services menu.
- Open item: the 15 per-page og-*.png share images still carry the old look.
- Share images: one 1200x630 card per page at /images/og/<slug>.jpg (title + section + the page's hero photo + dots logo), rendered by headless Chrome from `_build/og-template.html` via `_build/render-og.sh` (incremental: only cards whose data changed). og:image/twitter:image + width/height set by the build. Fixes 3 pages that pointed at a missing og-default.jpg.
- Hub rewrites (bespoke): /meta-vehicle-ads-feed (old page had Meta required/optional fields wrong and an invalid CARAVAN body_style), /google-vehicle-ads-feed (old page used category 920 = camper vans; cars are 916; Google ignores submitted titles), /product-feed-management (pillar; dropped unattributed testimonials and unsourced stats). Facts sourced from Meta/Google docs; see the agent notes in the commit.
- To confirm before launch: the channel list on /product-feed-management FAQ (Amazon, eBay, OnBuy, Criteo, Idealo, Kelkoo, Snapchat still supported?).
- Titles: vs/* now "X Alternative: Trajekt vs X"; vehicle-ads-guide de-cannibalised from the blog Google-vs-Meta post; Perplexity title covers product + shopping feed.
- Merchant Center error library: /merchant-center-errors hub + 28 error pages generated by `_build/errors.py` from `_build/data/gmc-errors.json` (researched from ~55 Google Merchant Center Help pages, sources listed per entry; current 2026 issue names, old names in `aka`). TechArticle + FAQPage + CollectionPage schema; in Resources nav, llms.txt and sitemap. Spot-check severity labels before launch: unsupported-gtin, invalid-gtin, excessive-capitalization, invalid-price (set "disapproved"), invalid-product-category ("limited performance"), duplicate-variant / missing-variant-attribute ("warning"), product-limit ("disapproved" = not uploaded).
- /custom-product-feed: custom feeds for any platform (Gav 2026-12-14: 'any feed can be customised for any platform, just get in touch and we will build it'; needs expanding later). Channel list on /product-feed-management replaced with this offer (Amazon/eBay/OnBuy/Criteo/Idealo/Kelkoo/Snapchat claims removed there). Audit form gained a 'Custom feed build' service option, prefilled via ?service=custom. In Services + Channels nav.
- 90 DAYS FREE (Gav 2026-12-14): 'Every plan free for 90 days. No card needed. Then from £19 a month, or stay on the free plan.' Site: pricing hero/cards/FAQ (+schema), homepage platform section + FAQ, CTA microcopy on ~39 pages (build.py apply_offer), llms.txt. App: trajekt-deploy branch free-90-days (separate worktree ../trajekt-free90), Stripe+Shopify+admin; must deploy together with the site.

## L. SAVED FOR GAV: 90 days free go-live checklist (2026-12-14)

Site (trajekt-site, branch growth-exec) and app (trajekt-deploy, branch **free-90-live**, worktree ../trajekt-free90) must go live TOGETHER.
free-90-live (2026-12-14) = the offer rebuilt on top of the app's current main (security sweeps #2/#3 and the QA fix sprint), conflicts resolved, plus the audit-request endpoint. The old free-90-days branch is superseded; don't merge it.
1. Deploy both at once: merge growth-exec into main (trajekt-site) and free-90-live into main (trajekt-deploy).
2. Run migrations/2026-12-16-free-period-90-days.sql in staging AND prod, AFTER 2026-12-15-qa-D-billing.sql. It also redefines the signup trigger so new accounts start on Free (otherwise qa-D's "trial on signup" would read the same setting and give a second free period). The Admin > Settings toggle alone is NOT enough for this reason.
3. Stripe dashboard: add `customer.subscription.trial_will_end` to the webhook endpoint's events; in Customer portal settings allow updating payment methods (trial users add a card there).
4. Shopify Partner Dashboard: paste listing pricing from trajekt-deploy docs/shopify-listing-pricing.md (Free / Starter / Growth / Pro, 90-day trial).
5. Decide USD prices for non-GBP Shopify shops: currently $25 / $65 / $129 (rounded equivalents of 19 / 49 / 99).
6. After deploy: click through Billing as a test account in staging (Stripe test mode): start a plan (no card), switch plan, check "Free until" in Billing and Admin > Users.

## M. SEO build, second pass (2026-12-14, late)

All on growth-exec, NOT deployed.
- **Free tools** (plan PT-05, PT-15): `/gtin-checker` (bulk GTIN/EAN/UPC: length, GS1 check digit, scientific-notation
  and lost-zero damage, restricted 2/02/04 and coupon 05/99/981-984 ranges, duplicates, CSV export) and
  `/feed-error-decoder` (paste an error, ranked matches across both error libraries; index embedded at build time).
  Both run fully in the browser. Both push a `tool_use` dataLayer event (added to the GTM regex in section J).
- **Glossary** (S-31): `/product-feed-glossary`, 53 terms from `_build/data/glossary.json` via `_build/glossary.py`,
  DefinedTermSet schema, every term anchored and linked to its owning page. Add terms by editing the JSON.
- **Meta catalogue error library**: `/meta-catalogue-errors` hub + 25 pages (product and vehicle catalogues) from
  `_build/data/meta-errors.json`. Meta publishes no vehicle issue names, so those 7 entries are named by what goes
  wrong (stated on the hub). Unverified points (vin required or not, extra body_style values) are stated in the pages.
  Error panel now also on 5 Meta pages (`META_ERRLIB_PAGES` in build.py).
- **Hubs** (IA plan D4, D5): `/tools` and `/vs` (comparisons hub with a managed vs self-serve table). Resources menu
  regrouped: tools sit behind "Free tools".
- **Fixed, also broken on the live site**: `/free-product-feed-tool` title was truncated ("Permanent Free Plan, No |
  Trajekt"); new title and description in seo.json.
- **Cache safety**: `/assets/` is served immutable for a year, but the file name was fixed (`trajekt-2026c`), so any later
  CSS/JS change would never have reached returning visitors. Asset names are now content hashes, set by the build.
- Error page descriptions are now whole sentences, 110 to 160 characters.

## N. SEO build, third pass: review and rework (2026-12-14, night)

All on growth-exec, NOT deployed. Audits: `python3 _build/audit.py` (per page) and `python3 _build/audit.py --structure`
(duplicates, breadcrumbs, alt text, links). Both write JSON into `_build/`.
- **Schema** (`_build/structured.py`, runs on every page): FAQPage is now built only from the questions visible on the page.
  98 questions that existed only in schema were added to their pages. Articles have image, datePublished (from git),
  author, publisher (full Organization with logo) and mainEntityOfPage. HowTo steps were filled from the page.
  SoftwareApplication shows the real £0 to £149 price range. Tested: 140 type and property pairs on validator.schema.org,
  0 invalid. Google Rich Results Test passes for Article, Breadcrumb and Software app. The only notice is the optional
  aggregateRating, which we leave out because there are no real reviews.
  Note: Google shows FAQ rich results only for government and health sites, so FAQ markup now helps Bing and AI answers,
  not Google snippets.
- **Breadcrumbs**: one visible trail on every page, matching its BreadcrumbList. Placeholder crumbs now show the page name.
  Middle crumbs point at real hubs (Compare to /vs, Channels to /integrations and so on).
- **Titles and descriptions for click-through** (seo.json): about 36 pages rewritten from Search Console queries
  (`_build/data/gsc-queries-2026-12.md`), plus 17 titles that were cut off mid-phrase. Keyword-led H1s on 20 money and
  comparison pages.
- **Dealer-system pages** (`_build/dms.py`, facts in `_build/data/dms-facts.json` with sources): each of the 20 pages now
  has an "at a glance" section (maker, base, who it is for, what it already sends, whether it has its own Google or Meta
  feed, where Trajekt fits) and 1 or 2 questions specific to that system. The repeated card grid, steps and FAQ were trimmed.
  Shared text between any two pages went from 74% to under 35%. Stale claims fixed: incadea is no longer Cox Automotive,
  Titan's "170+ reports" removed, and the Navigator stock list is described as a web service, not an export.
  MotorDesk and Vehiso already give dealers Google and Meta feed URLs, and the copy says so.
- **Internal links** (`_build/related.py`, a pass after the build): related-reading boxes by cluster, weighted towards weakly
  linked pages. Before: 4 pages with no in-body links pointing to them and 45 with only 1 or 2. After: /terms has none and
  /privacy has 2 (both fine). Every page is within 2 clicks of the home page.
- **FAQs on blog and help pages** (`_build/faqx.py`, `_build/data/faq-extra-*.json`): 267 questions on 90 pages, drafted
  only from each page's own text, then reviewed. Claims that could not be backed up were cut, for example "ChatGPT never
  crawls", Perplexity's product sources and Kelkoo's "own XML format". Pages with no FAQ went from 102 to 10 (hubs,
  legal, contact). Pages under 300 words went from 46 to 10. No help page is now over 3% keyword density.
- **Factual corrections** (`_build/corrections.py`; the build warns if one stops applying): the Google for WooCommerce plugin
  name, WooCommerce's built-in GTIN field, the unsourced £286bn stat, the Parquet claim, the TikTok Shop UK launch year
  (2021), and the GTIN rule example (it set identifier_exists=no on branded products, which breaks Google policy).
  Also Google vehicle fields (color not exterior_color; no fuel or transmission), retired similar audiences, and Google
  image minimums. Menu paths now render as "Settings > Advanced > REST API" instead of "Settings to Advanced to REST API".
- **Content for Gav to check (not changed, needs your product knowledge)**: (a) 3 Shopify blog posts still describe the
  "Develop apps" custom-app token, not the one-click Connect with Shopify app. (b) The openai-ads-explained post says
  ads sit inside answers, but OpenAI's stated format is labelled ads shown separately. (c) why-chatgpt-product-feed-matters
  still leans on in-chat checkout. (d) Help pages disagree on plan changes: one says they are prorated immediately, the
  other says downgrades apply next cycle. (e) Real brand names appear as examples on several posts (Barbour, Nike,
  Halfords, H&M, and Bailey, Coachman and Swift on the vehicle post). They are not clients, but worth a look.
  (f) The 90-day banner shows on blog posts, so growth-exec must not go live before the app side of the offer.
- **Decisions for Gav**: (1) real sameAs profiles (LinkedIn, etc.) and named authors with bios would strengthen E-E-A-T;
  none were invented. (2) The US and overseas DMS pages (AutoManager, DealerCenter, Goxee, Autologica, autoX) have no UK
  presence. Redirect or keep them (section B3). (3) Research flags to check: Spidersnet's 2019 Facebook Marketplace
  feed may have ended, and MyDealershipView's Google Vehicle Ads add-on shows as "coming soon" on one of its sites.
