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

## G. Held for Gav / reviewed step (NOT auto-applied)

- Agency pricing change · dark-vs-light rebuild · US-only DMS redirects · all page merges/301s · live feed-pipeline code fixes (PTW 403, Road-to-Dirt bulk) · anything needing credentials (GA4/GTM, Stripe, Supabase, Search Console) or external applications (Shopify submit, Awin, Google VFSP/CSS).
