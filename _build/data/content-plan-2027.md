# Trajekt content plan, Dec 2026 to Feb 2027

Replaces the 1,000-page plan in `page-plan-research.md` (kept for its research, not its targets).

## 1. Verdict: about 60 more pages, not 820

Evidence from Search Console (sc-domain:trajekt.co.uk, pulled 14 Dec 2026):

- 246 pages in the sitemap, 164 indexed. **27 pages are "Crawled, currently not indexed"**: Google fetched them and chose not to index them.
- The rejected pages are almost all **generic Google Shopping how-to content**: title guides, disapprovals, custom labels, GTIN guide, campaign segmentation, seasonal bidding, and the hubs `/product-feed-fields`, `/google-product-category` and `/product-feed-errors`.
- Those three hubs are exactly what the 1,000-page plan wanted to multiply (80 Google attribute pages, 40 category pages, 60 glossary pages, 165 error pages). If Google won't index the hub, it won't index 80 children of it.
- What earns impressions is **niche and specific**: Meta automotive inventory ads (2,286 impressions, position 9), Awin feeds (1,653, position 10.6), automotive feed management (position 8.3), Perplexity (position 12 to 14), Microsoft/Bing, the vs pages.
- 3 months total: 15.2k impressions, 66 clicks. The constraint is authority and rank on the pages we have, not page count (see memory note trajekt-seo-competitive-baseline).

Rule for every new page: (1) a real query with evidence (Search Console impressions, autocomplete, or a competitor ranking with it), (2) it serves the managed desk, automotive, affiliate or a channel we actually support, (3) Trajekt can say something specific that a template page can't, (4) it doesn't compete with an existing page for the same query.

Build in waves of 15 to 20. **Gate:** only start the next wave if at least 80% of the previous wave is indexed within 6 weeks and the 27 rejected pages are being fixed (section 4).

## 2. The ~60 pages worth adding

| Group | Pages | Count | Evidence | Wave |
|---|---|---|---|---|
| Vehicle ads errors (Google VA, Meta AIA) | price mismatch with landing page, mileage mismatch, missing VIN, image rules, dealership address, vehicle not eligible, condition mismatch, feed fetch errors, duplicate vehicle IDs, missing model year | 10 | Automotive is the best-performing area; Google started checking every vehicle against its page in April 2026; little competition | 1 |
| UK vehicle marketplaces / stock sources | Auto Trader, Motors, CarGurus, Gumtree Motors, eBay Motors, Facebook Marketplace vehicles | 6 | "automotive data feed for marketplaces" 60 impressions; dealers' core question is "can I reuse my Auto Trader stock" | 1 |
| Automotive segments | vans/LCV, motorcycles, EV dealers, franchise/new cars | 4 | Existing leisure-vehicle content earns (159 impressions); segment-specific fields | 1 |
| Vehicle ads UK compliance | finance wording (FCA/CAP), price display incl. VAT on commercials, mileage/history claims | 3 | Unique UK expertise, supports managed automotive | 2 |
| More UK DMS / website providers | the largest UK providers not yet covered (check dms-facts.json; only providers with a confirmed export route) | 6 | 15 DMS pages exist; add only providers with a sourced export method | 2 |
| Affiliate networks | Rakuten, Webgains, CJ, impact.com, Tradedoubler, TradeTracker | 6 | Awin page 1,653 impressions; "awin product feed api" 118 | 1 |
| Awin sub-pages | Awin feed API and Enhanced feeds; Awin vertical feeds | 2 | "awin product feed api" 118 @16.5; "optimize awin product data feed" 90 | 1 |
| Google feed types Trajekt supports | Promotions feed (live feature), local inventory, product reviews | 3 | Autocomplete "google merchant promotions feed", "google product reviews feed" | 2 |
| New channels | Reddit, Copilot shopping, PriceRunner, Fruugo | 4 | Autocomplete "pricerunner product feed", "fruugo feeds"; competitor pages exist | 3 |
| UK platforms | EKM, ShopWired, Wix | 3 | UK-specific platforms, only if Trajekt imports them (feed URL or CSV) | 3 |
| Comparisons | Productsup, GoDataFeed, Lengow, Mergado, "best feed tools UK" | 5 | vs pages already earn (Shoptimised 122, Feedonomics 119, Channable 94) | 2 |
| Free tools | vehicle ads feed checker, ChatGPT feed validator (app already has one), category finder | 3 | Free-tool wedge in the managed-desk plan; tools pages index | 2 |
| Templates | Google feed CSV, Meta catalogue CSV, vehicle ads feed | 3 | Autocomplete "google shopping feed template download"; third parties rank | 3 |
| Vertical requirements | automotive parts, tyres | 2 | Adjacent to automotive | 3 |
| **Total** | | **60** | | |

**Cut from the 1,000-page plan:** Google attribute reference (80), channel field pages (90), vehicle field pages (40), glossary term pages (60), Google category pages (40), platform x channel guides (70), most error-library expansion (180), most vertical pages (20). Reason: thin or templated, the hubs are already not indexed, or they would compete with existing pages.

## 3. Blog: 2 posts a week for 8 weeks

Schedule in `_build/blog/SCHEDULE.json`. Tuesdays and Thursdays, 09:00. Every post follows `_build/blog/BRIEF.md` (3,500+ words, 12+ opened sources, no invented claims) and must pass `check_post.py`.

| Date | Post | Supports |
|---|---|---|
| Tue 15 Dec | Meta Automotive Inventory Ads in the UK: setup, feed and catalogue | /meta-vehicle-ads-feed |
| Thu 17 Dec | Optimising an Awin product data feed: what publishers filter on | /awin-product-feed |
| Tue 22 Dec | Using your Auto Trader stock for Google and Meta vehicle ads | /for-automotive |
| Thu 24 Dec | Microsoft Merchant Center feed requirements, field by field | /microsoft-shopping-feed |
| Tue 29 Dec | Google Vehicle Ads disapprovals: the landing page checks | /google-vehicle-ads-feed |
| Thu 31 Dec | Outsourcing product feed management: options, costs, questions | /managed-feed-management |
| Tue 5 Jan | Vehicle finance in ads: FCA and CAP rules for dealer feeds | /vehicle-ads-guide |
| Thu 7 Jan | Google Merchant Center promotions feed: UK guide | /google-merchant-center |
| Tue 12 Jan | Electric vehicles in vehicle ads feeds: range, battery, charging | /for-automotive |
| Thu 14 Jan | Perplexity shopping for UK retailers: how products get in | /perplexity-product-feed |
| Tue 19 Jan | Van and LCV dealers: which vehicle ad formats you can use | /used-car-dealer-feed |
| Thu 21 Jan | Supplemental feeds and feed rules in Merchant Center Next | /supplemental-feed |
| Tue 26 Jan | Motorcycle dealers: getting stock into Google and Meta ads | /for-automotive |
| Thu 28 Jan | Affiliate feeds beyond Awin: Rakuten, Webgains and CJ compared | /awin-product-feed |
| Tue 2 Feb | TikTok automotive ads in the UK: what exists and what feeds need | /for-automotive |
| Thu 4 Feb | Running feeds for many clients: an agency playbook | /for-agencies |

Each post is submitted to Search Console on its publish day (priority queue).

## 4. Key-page refresh: 3 pages every other day

Rotation in `_build/data/REFRESH-ROTATION.json`, log in `_build/data/refresh-log.md`. Each run takes the next 3 pages and, per page:

1. Reads its Search Console queries (last 28 days) and position.
2. Fixes the title and meta description to match the queries it actually ranks for (striking distance: positions 8 to 30).
3. Checks every spec, limit and date against primary sources and corrects anything out of date.
4. Adds what searchers want and the page lacks (a section or FAQ), and links to the newest relevant blog post.
5. For the 27 "crawled, not indexed" pages: improves, merges into a stronger page (with a 301), or sets noindex. No thin page is left as it is.
6. Builds, runs the checks, deploys, and requests indexing for the changed URLs.

**Before editing a page, check `page_actions` in REFRESH-ROTATION.json and section 5 below: if the page has an action (MERGE, IMPROVE, RETITLE, DIFFERENTIATE, ENRICH), carry out that action, confirming with Search Console data first.**

Order: money pages in striking distance first, then the not-indexed pages, then the weak positions. After 12 runs (about 24 days) the rotation restarts with fresh Search Console data.

## 5. Low-quality page review (SEO), 14 Dec 2026

Method: every page in the sitemap scored for main-content words, unique text after removing site-wide and family templates (6-word shingles), and its overlap with its most similar page; joined with Search Console's "Crawled, currently not indexed" list. Raw scores: rerun the script in the session notes, or see the summary below.

**Overall:** no page is a copy of another (highest text overlap 47%). The problems are topic overlap (several pages chasing one search) and template-heavy families. Google's "not indexed" verdict on 17 blog posts predates their 14 Dec rewrite (each is now 5,000+ words), so they are re-queued for indexing, not cut.

### Merge (301 the weaker page into the stronger, move any unique content across)

Done 15 Dec 2026 (overnight): the first three rows below are merged (MERGED in build.py, 301s in vercel.json, links rewritten site-wide). The rest wait for their Search Console check.

| Remove | Into | Why |
|---|---|---|
| /gtin-mpn-ean-guide (not indexed) | /blog/gtin-mpn-ean-which-identifiers (145 impressions, pos 8.7) | Same topic; the blog post is the one Google ranks |
| /custom-labels-guide (not indexed) | /blog/custom-labels-advanced-guide | Same topic; keep /help/custom-labels as the how-to in the app |
| /product-feed-errors (not indexed) | /feed-error-decoder | Generic error hub competing with the decoder tool, /merchant-center-errors and /meta-catalogue-errors |
| /bigcommerce-google-shopping (not indexed) | /bigcommerce-product-feed | Platform has 4 pages for one intent |
| /shopify-google-shopping (not indexed) | /shopify-product-feed | Same, 5 Shopify pages |
| /magento-google-shopping, /prestashop-google-shopping, /woocommerce-google-shopping | their /x-product-feed page | Same pattern; merge if Search Console shows under 20 impressions in 3 months |

### Improve, don't cut

- **/product-feed-fields, /google-product-category** (not indexed): reference hubs that repeat Google's docs. Rewrite each around what Google's docs don't give (UK examples, the fields that cause most disapprovals, a working category finder), or noindex if that isn't done by end of January.
- **/idealo-feed** (not indexed): too generic. Add the UK-specific setup (idealo UK categories, CSV spec, delivery costs) or merge into /kelkoo-feed as a UK price comparison page.
- **15 dealer-system pages** (/keyloop-vehicle-feed and others): about 720 words each, but only about 40% is specific to the provider. Add each provider's confirmed export route, fields and a worked example from dms-facts.json; any provider without a confirmed export route moves into /dms-vehicle-feeds instead of having its own page.
- **Leisure vehicles** (/advertise-caravans, /advertise-motorhomes, /advertise-campervans, /used-car-dealer-feed): 46 to 47% overlap with each other. Keep (separate searches) but rewrite the shared middle so each page covers its own vehicle's fields, portals and buyers.
- **/feed-disapprovals vs /blog/google-shopping-disapprovals vs /merchant-center-errors**: pick one target query each (service page, guide, error library) and retitle so they stop competing.

### Fine as they are

- Help centre pages (380 to 560 words): product documentation, short by design. /help/vehicle-ads-setup and /help/connect-woocommerce are not indexed; that is acceptable for docs but link them from the relevant service pages.
- /contact, /tools, /privacy, /terms: utility pages.

These actions are in the refresh rotation (runs 7 to 10 in _build/data/REFRESH-ROTATION.json), so the every-other-day task carries them out, with the Search Console check before each merge.

## 6. Social plan, January 2027 (added 20 Dec 2026)

Sixteen posts are written and drawn in trajekt-marketing: copy in content/2027-01/posts.json, images in out/posts-2027-01, source in design/v4_info.py. Twelve for the company pages (Mon, Wed, Fri 08:30) and four for the founder's own LinkedIn (Thu 12:15). Nothing is published without Gav's approval. Re-check the five tool prices on the day of the 20 January post.
