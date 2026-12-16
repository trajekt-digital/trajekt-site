# Search Console indexing, sitemaps, crawl (pulled 16 Dec 2026, sc-domain:trajekt.co.uk)

Performance, last 3 months (15 Sep to 14 Dec 2026): 69 clicks, 14.9k impressions, 0.5% CTR, avg position 23.6. 671 queries, 168 pages with impressions.
Only 1 non-brand query has a click ("chatgpt shopping ads", 1 click). Brand "trajekt" 4 clicks / 81 impressions @ 9.0 (the brand does not rank #1 for its own name).

## Page indexing
- Indexed 164. Not indexed 58:
  - Page with redirect 25 (expected: merged/removed pages + apex/http variants)
  - Crawled - currently not indexed 27 (list below; most last crawled Jul-Sep 2026, i.e. BEFORE the 14 Dec rewrites)
  - Not found (404) 2: /search?q={search_term_string} (old SearchAction schema, already removed) and apex /feed.csv. Harmless.
  - Redirect error 1: https://trajekt.co.uk/ai-product-feed-rules (apex, last crawled 29 Jul)
  - Alternative page with proper canonical 1
  - Discovered - currently not indexed 2 (validation passed)
- Crawled - currently not indexed (last crawled): /blog/what-is-a-product-feed (6 Dec), /blog/ai-commerce-rise-of-conversational (10 Oct), apex+www /bigcommerce-google-shopping (22 Sep), /blog/product-titles-guide (21 Sep), /product-feed-fields (19 Sep), /blog/google-shopping-title-formula-uk (14 Sep), /blog/google-shopping-disapprovals (12 Sep), /blog/feed-driven-campaign-segmentation-google-shopping (9 Sep), /gtin-mpn-ean-guide (2 Sep, merged), /help/connect-woocommerce (19 Aug), /help/vehicle-ads-setup (16 Aug), /blog/chatgpt-checkout-pivot-what-it-means (13 Aug), /blog/woocommerce-google-shopping-guide, /idealo-feed, /blog/shopify-feed-management, /blog/kelkoo-vs-google-shopping, /blog/feed-audit-checklist (23 Jul), /blog/seasonal-feed-bidding-strategy-google-shopping, /product-feed-errors (merged), /shopify-google-shopping, /custom-labels-guide (merged), /blog/product-feed-rules-that-improve-roas, /blog/why-chatgpt-product-feed-matters, apex /blog/shopify-to-chatgpt, /blog/bid-by-margin-google-shopping-custom-labels, /google-product-category (22 Jul)

## Sitemaps
- https://www.trajekt.co.uk/sitemap.xml: submitted 16 Dec, read 16 Dec, Success, 244 discovered
- https://trajekt.co.uk/sitemap.xml (apex): submitted 22 Jul, last read 14 Dec, Success, 188 discovered  <- stale duplicate; remove in GSC (Gav)

## Crawl stats (90 days)
- 1.16k requests total; www 706, app.trajekt.co.uk 385, apex 69. ~8 HTML-ish requests/day to www = low crawl demand (low authority).
- Avg response 90 ms (good). 88% 200, 7% 301, 6% 404.
- By purpose: refresh 85%, discovery 15%. JS is 34% of requests.

## Generative AI features report
- GSC now has a "Performance on Search generative AI features" report. For this window its totals match the web report (69 / 14.9k), so AI Overview/AI Mode appearances are not separable yet.
- Signal: many long conversational queries (AI Mode / agent fan-out style) show Trajekt at position 1 to 6, e.g.
  "what tools help get my products recommended in chatgpt shopping? region: uk..." @1.5,
  "identify a reliable tool for monitoring my product catalog in the uk." @1,
  "compare vehicle advertising platforms for multi location businesses" @1 (10 impr),
  "how do i get my products into perplexity shopping results and does it require joining the perplexity merchant program" @4.5,
  "i'm using google merchant centre on a tight budget. how can i get my products showing in free listings?" @5,
  "how do i make my product data ready for ai assistants. my location is united kingdom." @5,
  "auto dealer software that imports inventory from an existing system without manual re-entry" @7,
  "i founded a dtc supplements brand in the uk and a customer told me they found us through chatgpt..." @1.
  These are retrieval queries from AI agents; Trajekt is already being retrieved for AI-shopping and dealer questions.
