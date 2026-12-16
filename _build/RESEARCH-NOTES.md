# Research notes behind page claims (checked 2026-12-14)

Every factual claim on the Awin / automotive pages should trace to a line here. Not served (see .vercelignore).

## Awin (advertiser side)
- Setup: Toolbox > My Product Feeds > Add a New Feed. Up to 10 feeds per programme; max 1M products per feed.
- Transfer: HTTP(S) (10 min server timeout), (S)FTP, or manual upload. Scheduled daily (up to 4x/day) or weekly. Awin recommends updating at least every 24h.
- Format: CSV preferred ("Whenever possible, please prefer a CSV file"); comma/semicolon/pipe/tab; UTF-8; zip/gzip optional; no .xls. XML possible via Awin DTD 1.4.
- Flow: Awin downloads and samples the file, then column mapping (docs say matching headers map automatically; in our hands-on setup Dec 2026 they showed as suggestions to confirm, so tell users to check every mapping), then category mapping to Awin categories (unmapped shown red).
- Duplicate product_id: only first kept. Feeds not updated for 2 years are deleted.
- Classic mandatory: deep_link, product_id (max 75, unique), product_name, price; image_url must be non-empty. FAQ also lists description, merchant_category as mandatory. Treat all as required in practice.
- Common: description, merchant_category, currency (ISO 4217), brand_name, ean, mpn, product_GTIN, in_stock, stock_quantity, rrp_price, product_price_old, delivery_cost, delivery_time, condition, colour, parent_product_id, alternate_image..., custom1-9.
- Enhanced feeds = Google product spec (id, title, description, link, image_link, availability, price required). From 2 Apr 2026 new Retail feeds submit in Google Shopping format; legacy remains for Generic/Fashion/Shopping verticals.
- Advertiser API: POST https://api.awin.com/advertisers/{id}/awinfeeds/{vertical}/{locale}/products, JSON Lines, Bearer token, retail vertical, 5 req/min, up to 2M products fast, one error rejects the whole feed, still labelled pilot.
- Publisher side ("API" intent #2): Create-a-Feed downloads (CSV) and GET https://api.awin.com/publishers/{id}/awinfeeds/download/{advertiserId}-{vertical}-{locale}.jsonl (Enhanced only).
- Feed Health: green / amber (usable with issues: failed products, missing descriptions, unmapped merchant_category) / red (fatal: mapping incomplete, bad URL/FTP, wrong file format). Red scheduled feeds get unscheduled; last working feed stays live for affiliates.
- Sources: help.awin.com/developers/docs/managing-your-feed, /accepted-feed-formats, /hosting-feeds, /enhanced-feeds-prod-spec, /new-enhanced-google-feeds-faq, /downloading-feeds-using-create-a-feed; help.awin.com/apidocs/retail-advertiser-productapidocumentation; help.awin.com/docs/checking-your-product-feed-health

## Meta Automotive Inventory Ads
- Required: vehicle_id, title, description, url, make, model, year, mileage.value, mileage.unit (MI/KM), image[0].url (up to 20), body_style, price ("18000 GBP"), exterior_color, state_of_vehicle (New/Used/CPO); dealership address + latitude/longitude.
- Optional: vin, transmission, drivetrain, fuel_type, trim, interior_color, condition, sale_price, availability, date_first_on_lot, status, dealer_name, dealer_phone, custom_label_0-4 (range re-checked against the feed reference in motorbike-research.md, 15 Dec 2026).
- CSV/TSV/XML; scheduled URL feed or upload; Commerce Manager vehicles catalogue; needs Page, ad account, pixel/app events.
- UK availability NOT confirmed in Meta docs: do not assert it as a fact.
- Source: developers.facebook.com/docs/marketing-api/auto-ads/reference and /guides/catalog

## Google Vehicle ads
- UK = OPEN BETA: apply via contact form; must be allowlisted. Dedicated Merchant Center account, business country = UK, no Shopping ads/free listings/data sources/Google Ads link during allowlisting. Irreversible.
- Required: id, google_product_category (916), vehicle_fulfillment, VIN (UK/EEA may use id), image_link, price (incl. all taxes, "8000.00 GBP"), condition, brand, model, year, mileage ("24533 Miles"), color. store_code + link_template for in-store; link for online. UK/EEA: id must appear on landing page.
- Since mid-April 2026: disapprovals when availability/condition/price/mileage/VIN/brand/model mismatch the landing page.
- Sources: support.google.com/merchants/answer/11189169, /15560833, /11192663, /16911068

## Microsoft Automotive ads
- Feed-based (DynamicDataAutosListingFeed), Bing SERP + image + Audience ads, no Merchant Center needed, up to 100 feeds / 5M items. Launched 2021 as open beta in US and UK; current status unconfirmed on Microsoft pages.
- Source: learn.microsoft.com/en-us/advertising/guides/auto-inventory-feeds
