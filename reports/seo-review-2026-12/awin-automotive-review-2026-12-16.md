# Awin and automotive: what more we can do (16 Dec 2026)

Sources: GSC `sc-domain:trajekt.co.uk`, 3 months to 14 Dec, query-by-page splits (read only).
Keyword Planner UK, Dec 2025 to Nov 2026 (read only, Discover only, no plan saved). Site audit from `_build/audit*.json`.

## What the data says

### Google Vehicle Ads: four pages split one query, and the wrong one wins
"google vehicle ads" has 100-1k UK searches a month, the biggest automotive term. Pages Google shows for "google vehicle*" queries:

| Page | Impr | Avg pos |
|---|---|---|
| /vehicle-ads-guide (general guide, one H2) | 156 | 38.9 |
| /google-vehicle-ads-feed (the dedicated page) | 131 | 55.0 |
| /blog/vehicle-ads-google-vs-meta | 109 | 25.0 |
| /blog/google-vehicle-ads-uk-guide (same title target as the page) | 4 | 44.8 |

The dedicated page has 22 internal inbound links. The Meta page has 63, and it ranks 13.6 for its head term. Same site, same template, so the difference is internal links and focus.

### Meta AIA: close to page 1, with mild overlap
/meta-vehicle-ads-feed: "meta automotive inventory ads" 128 impressions at 13.6, "automotive inventory ads meta" 106 at 14.5, "automotive inventory ads" 95 at 21.7. /blog/meta-automotive-inventory-ads-uk-setup targets the same keyword in its title.

### /for-automotive: page 1, zero clicks
"automotive feed management" 330 impressions at 8.3, 0 clicks; "auto's feed management" 70 at 7.9. This is a snippet (CTR) problem, not a ranking one.

### Awin: one page owns it, stuck on page 2
/awin-product-feed gets 461 of the 470 Awin impressions: "awin product data feeds" 121 at 17.0, "awin product feed api" 119 at 16.5, "optimize awin product data feed" 93 at 18.7. The 5,876-word blog guide gets 8 Awin impressions. It is dead weight competing for the same topic.

### New demand (Keyword Planner UK)
| Keyword | Monthly | Bid range | Note |
|---|---|---|---|
| alternatives to autotrader / autotrader alternative | 100-1k each | £0.17-1.25 | mixed: private sellers + dealers |
| autotrader dealer prices / autotrader for dealers cost | 10-100 each | £0.92-6.25 | dealer intent |
| autotrader price increase | 10-100 | - | dealer intent |
| car dealer marketing / advertising | 10-100 each | £3.87-19.44 | high value |
| car dealer facebook ads / facebook car ads | 10-100 each | - | |
| affiliate product feed / affiliate feed / affiliate data feed | 10-100 each | £2.20-7.69 | no Trajekt page |
| cj product feed / tradedoubler product feed | 10-100 each | - | competitors have pages |
| webgains / rakuten / impact / partnerize feed | <10 | - | hub section only |

### Gaps against competitors
- Meta vehicle error library: 7 pages. Google Vehicle Ads error library: 0 (a competitor runs `google-vehicle-ads-errors`).
- Affiliate networks: competitors have Awin, CJ, Impact, Partnerize and Rakuten pages; Trajekt has Awin only.
- No Auto Trader cost / alternative content anywhere in the space we checked.

## Recommendations, ranked

1. **Fix the Google Vehicle Ads cannibalisation** (on-site, Claude, 1 day).
   - Make /google-vehicle-ads-feed the only page targeting "google vehicle ads (uk)".
   - Retarget /vehicle-ads-guide to "vehicle ads / vehicle listing ads UK", where it already ranks 13.9-15.2. Give it a real H2 structure: it has one H2 today.
   - Retitle /blog/google-vehicle-ads-uk-guide to a distinct intent: costs and results.
   - Lift /google-vehicle-ads-feed from 22 to 60+ inbound links. Sources: the DMS pages, used-car, caravans, motorhomes, the Meta error pages, the help page, and exact-match anchors from the two blogs.
   - Measure: "google vehicle ads" average position from about 40 to under 15 by mid-Feb.
2. **Google Vehicle Ads error library** (Claude, 2-3 days, facts checked against Google's help pages).
   - 6-8 pages mirroring the Meta set: allowlist/eligibility, VIN, mileage, price mismatch, images, landing page mismatch, missing attributes.
   - Link them all to /google-vehicle-ads-feed. This also feeds recommendation 1.
3. **/for-automotive snippet** (Claude, 1 hour).
   - Rewrite the title and description for "automotive feed management". The page is already at position 8.3 with 0 clicks out of 330 impressions.
   - Target: 2%+ CTR.
4. **Meta AIA to page 1** (Claude, half day).
   - Retitle the Meta blog to a distinct intent (campaign setup and creative) so it stops competing.
   - Add internal links from the 7 Meta error pages using the exact anchor.
5. **Awin to page 1** (Claude, 1 day; Gav for the partner listing).
   - Fold the blog guide's best sections into /awin-product-feed: the field spec table (T20) and the publisher/Feed Health detail. Then 301 the blog to the page.
   - Add a short "Awin product feed API" section with exact steps. 119 impressions a month are asking for it.
   - Off-site: the Awin technology partner listing (T20/offsite 10) is still the main lever.
6. **Auto Trader cost and alternatives for dealers** (Claude drafts, Gav approves, 1 day).
   - Pitch: cut Auto Trader dependence by running your own stock on Google Vehicle Ads and Meta, and keep the leads.
   - Use only sourced Auto Trader facts, no invented prices.
7. **Affiliate hub /affiliate-product-feeds** (Claude, 1 day, after Gav confirms formats).
   - One hub for "affiliate product feed", with sections for Awin, CJ, Tradedoubler, Webgains, Rakuten, Impact and Partnerize. Separate pages only for CJ and Tradedoubler.
   - **Blocker:** state only what the app can actually output for each network (standing rule: no invented features).
8. **Dealer proof** (Gav). This is the GEO lever; the content above is SEO. The aim is to be cited, not just ranked.
   - VFSP application (T05) needs 5 dealer sub-accounts passing review. Gav: how many are live?
   - Plus one anonymised dealer case study (T13) and the readiness index (T17).
