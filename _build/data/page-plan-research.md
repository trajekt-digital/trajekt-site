# Page plan research: 246 → ~1,000 useful pages (checked 2026-12-14)

What this file covers: competitor site structures, counts of real entities, demand signals, and a proposed set of page clusters.
Not served (it sits in _build/data).
Every count comes from a page or file that was actually fetched on 2026-12-14. The source URL sits next to each figure.
Anything marked **[unverified]** came only from a search snippet, or the page could not be read.

Tools used:
- `curl` for sitemaps and the Google taxonomy file.
- WebFetch for documentation pages.
- Google autocomplete (`suggestqueries.google.com`, hl=en-GB, gl=gb) for demand signals.
- WebSearch, which returns US results, to see which pages rank.
- Two research sub-agents for affiliate networks and platforms, and for UK automotive and verticals. Their source URLs are kept in full below.

Two blocked sources:
- `support.google.com` served a reCAPTCHA to curl. Google Help pages were therefore read through WebFetch, which returns a model summary rather than the raw HTML. Treat the attribute totals as ±2 and re-count from the live page before publishing a figure.
- BuiltWith is behind a bot check. UK platform counts come from StoreLeads instead.

---

## 1. Competitor site structures (from their sitemaps)

Method: download each site's `sitemap.xml` (or the index named in robots.txt) and count `<loc>` URLs by first path segment. For multilingual sites only the English URLs are counted unless stated otherwise.

| Competitor | Sitemap fetched | Total URLs | Page types at scale (URL count) | Notes |
|---|---|---|---|---|
| **GoDataFeed** | https://www.godatafeed.com/sitemap.xml | 2,581 | **/disapproval/ 1,607** (an error library: Amazon 602, Google 213, eBay 200, Microsoft 143, Walmart 114, Meta 105, Pinterest 97, TikTok 71, Snapchat 62); /blog 477; /blog-tags 195; /integrations 53; /blog-categories 36; /features 33; /guides 20; /decoder-channel 9 (one hub per channel); /integration-categories 9; /compliance 5 | The largest error library in the sector. **Quality check:** the page https://www.godatafeed.com/disapproval/google-not-performing-automatic-item-updates-for-price has about 200–250 words of templated core copy. Its fix steps are generic and contain no price-specific guidance. This is the scaled-content pattern to avoid, and it is also the gap Trajekt can beat with real substance. |
| **Channable** | https://www.channable.com/sitemap.xml | 2,522 (all languages) | English only: /blog 375; /success-stories 125; **/integrations 98** (channels plus platforms such as Shopware, Squarespace, Lightspeed, Ecwid and Akeneo, and converters such as csv-converter and xml-converter); /videos 56; /downloads 19; /products 16. Localised copies: de, fr, es, nl, it and pl (blog plus integrations). | robots.txt and sitemap_index returned 429. No glossary, error library or field reference in the sitemap. |
| **Productsup** | https://www.productsup.com/sitemap.xml | 1,528 | /blog 454; **/glossary 134** (term pages plus 6 category pages and 5 A–Z pages); /webinars 86; /media 68; /guides 51; /events 46; **/featured-integrations 43** (including chatgpt, perplexity, gemini, copilot, reddit, google-manufacturer-center, google-local-inventory-ads, bmecat and etim); /customers 32; /industries 8 (automotive, fashion, consumer electronics and others); /compare 4. German copies of the same. | The only competitor with a large glossary of separate term pages. |
| **DataFeedWatch** | https://www.datafeedwatch.com/sitemap.xml | 667 | **/blog 578** (about 20 are spec or error posts, e.g. /blog/google-vehicle-ads-errors, /blog/common-feed-errors-facebook-dynamic-product-ads, /blog/feed-errors-bing-merchant-center-fix-them); **/academy 24** (attribute and term explainers: /academy/item-group-id, /academy/gtin, /academy/mpn, /academy/custom-labels, /academy/google-taxonomy, /academy/data-feed-attributes); /ebook 10; /shopping-cart 9 (Magento, OpenCart, Lightspeed, Shopware, BigCommerce, WooCommerce, PrestaShop, Shopify, Volusion); /integrations 7; /comparison 7 | Owned by Cart.com. Mostly blog. |
| **Lengow** | https://www.lengow.com/sitemap.xml | 2,449 (all languages) | English: /get-to-know-more 281 (evergreen explainers, e.g. "how to export a product feed in shopify plus"); /resources 145; **/integrations 119** (includes /integrations/google-vehicle-ads); /solutions 49; /industries-we-work-with 10; /cross-border-e-commerce 5. Then fr, de, es and it copies. | Marketplace-heavy (French and EU marketplaces). |
| **Mergado** | https://www.mergado.com/sitemap.xml | 4,356 (across .com, .cz, .sk and .hu) | www.mergado.com only, 551 URLs: /blog 205; /agencies 102 (agency directory); /tag 53; /tv 19; /ecommerce-platforms 3; /xml-feed-errors-1, -2 and -3; vs pages 3 | Mostly Czech-market content. |
| **Feedonomics** | https://feedonomics.com/sitemap.xml | 237 | /blog 88; **/integrations 35** (channels such as awin, cj-affiliate, impact, rakuten, partnerize, tiktok-shop, google-local-inventory-ads and shein; platforms such as salesforce-commerce-cloud, netsuite and oracle); /success-stories 23; /product 23; /resources 19; **/comparison 12** ("X best alternative"); /who-we-serve 9 (including vehicles-and-automotive, auto-parts-feed-management and real-estate) | A small marketing site. |
| **Producthero** | https://www.producthero.com/sitemap.xml | 153 | /post 99; /cases 33. Free-tool pages: /price-benchmark, /labelizer, /optimizer, /google-css-guide | |
| **Shoptimised** | https://shoptimised.com/post-sitemap.xml and /page-sitemap.xml | 77 (40 posts, 37 pages) | /technology 12; /solutions 5; free tools /free-google-shopping-health-check and /product-feed-audit | The UK competitor nearest to Trajekt. It is small. |

**What the competitor set tells us**
1. No competitor publishes a per-attribute reference at scale. The nearest are DataFeedWatch's 24 /academy pages. This gap is the most defensible opportunity.
2. Only GoDataFeed runs an error library at scale (1,607 pages), and its pages are thin. Trajekt's 28 + 25 error pages are already deeper (their fields are causes, fix_steps, feed_example, uk_notes and sources).
3. Integration directories run from 35 (Feedonomics) to 98–119 (Channable, Lengow). Trajekt has about 20 channel pages, 5 platform pages and 15 DMS pages.
4. A glossary of separate term pages exists only at Productsup (134).
5. No competitor publishes UK automotive DMS, marketplace or vehicle-field content at depth. Lengow and Feedonomics each have a single vehicle page.

---

## 2. Counts of real entities, from primary sources

### 2a. Google Merchant Center product data specification
Source: https://support.google.com/merchants/answer/7052112?hl=en-GB (read through WebFetch in two parts, 139k characters)

**About 88 distinct top-level attributes.** This counts custom_label_0–4 as one attribute; counted separately the total is about 92.

| Section | Attributes |
|---|---|
| Basic product data (12) | id, title, structured_title, description, structured_description, link, image_link, additional_image_link, video_link, virtual_model_link, mobile_link, warranty |
| Price and availability (14) | availability, availability_date, cost_of_goods_sold, expiration_date, price, sale_price, sale_price_effective_date, unit_pricing_measure, unit_pricing_base_measure, installment, subscription_cost, loyalty_program, auto_pricing_min_price, maximum_retail_price |
| Category (2) | google_product_category, product_type |
| Identifiers (4) | brand, gtin, mpn, identifier_exists |
| Detailed description (about 29) | adult, age_group, is_bundle, certification, gender, color, condition, document_link, energy_efficiency_class, min_energy_efficiency_class, max_energy_efficiency_class, item_group_id, item_group_title, material, multipack, pattern, popularity_rank, product_detail, product_length, product_width, product_height, product_highlight, product_weight, question_and_answer, related_product, size, size_type, size_system, variant_option |
| Shopping campaigns and other configurations (5) | ads_redirect, custom_label_0–4, promotion_id, lifestyle_image_link, short_title |
| Marketplaces (1) | external_seller_id |
| Destinations (4) | excluded_destination, included_destination, shopping_ads_excluded_country, pause |
| Delivery and returns (17) | shipping, carrier_shipping, handling_cutoff_time, minimum_order_value, shipping_label, shipping_weight, shipping_length, shipping_width, shipping_height, ships_from_country, max_handling_time, min_handling_time, shipping_transit_business_days, shipping_handling_business_days, free_shipping_threshold, return, return_policy_label |

Notes:
- Sub-attributes (warranty, installment, loyalty_program, certification, shipping, carrier_shipping, return and others) add about 60 more names. These belong on the parent attribute's page, not on pages of their own.
- Related, separately documented attributes found while checking, which need no page of their own: item_group_id_exclusion (https://support.google.com/merchants/answer/13837298) and item_group_title (https://support.google.com/merchants/answer/17085146).
- Each attribute has its own Google Help article (e.g. item_group_id: https://support.google.com/merchants/answer/6324507), so every attribute is documented as a distinct entity.

**Google product taxonomy:** 5,595 categories, 21 top-level, 192 second-level.
Source: https://www.google.com/basepages/producttype/taxonomy-with-ids.en-GB.txt (version 2021-09-21; downloaded and counted).

### 2b. Google Merchant Center item issues
- **Content API "Product issues" guide: 73 distinct issue codes** across 99 table rows (some codes repeat per attribute). Rough groups: about 11 image codes, about 12 identifier codes, about 9 shipping and tax codes, about 8 landing-page and URL codes, and the rest price, availability and value codes. Source: https://developers.google.com/shopping-content/guides/product-issues
- **Merchant Center Help "How to fix: …" articles: one per issue.** Ones seen include:
  - Additional or promotional info (answer/12470141)
  - Mismatched domains (12158934)
  - Mismatched product availability (12470049)
  - Product page unavailable (12158123)
  - Invalid checkout URLs (15091023)
  - Mismatched product price (12159029)
  - Automatic updates: mismatched price (14916353)
  - Incorrect landing page for checkout (14963002)
  - Generic landing page (15201422)
  - Incorrect value [size] (6142792)
  - Missing size/colour/gender/age group (14916941)
  - Incorrect GTIN (12468182)
  - Check if your online store is fully functional (12056511)

  The overview page https://support.google.com/merchants/answer/12153802 has no index of these articles, so an exact total is **not published**. GoDataFeed's 213 Google pages (above) are a rough ceiling for what a vendor can list.
- **Planning figure:** about 85–95 distinct GMC issues have real, distinct fixes (73 API codes plus the newer checkout, landing-page and policy "How to fix" articles). Trajekt has 28, so about 60 more are possible.

### 2c. Google vehicle ads
Source: https://support.google.com/merchants/answer/11192663?hl=en-GB (overview: https://support.google.com/merchants/answer/11189169)

**47 distinct attributes:**
- **9 always required:** google_product_category, vehicle_fulfillment, id, image_link, price, condition, brand, model, mileage
- **22 conditionally required:** availability, vin, store_code, link_template, link, vehicle_price_type, vehicle_msrp, vehicle_all_in_price, year, color, engine, date_first_registered, fuel_consumption, fuel_consumption_discharged_battery, co2_emissions, energy_consumption, electric_range, certification, emissions_standard, vehicle_mandatory_inspection_included, vehicle_expenses, vehicle_option
- **16 optional:** title, product_type, additional_image_link, mobile_link_template, mobile_link, ads_redirect, installment, certified_pre-owned, trim, body_style, description, custom_label_0–4, included_destination, excluded_destination, vehicle_category, warranty

UK specifics on the page:
- In the EEA and UK, the id must also appear on the landing page.
- UK prices must include all taxes and non-optional charges.
- vehicle_price_type and vehicle_msrp are not applicable in the UK.
- The page uses `brand` and has no `make` field.

### 2d. Meta
- **Product catalogue: 51 distinct fields.** Source: https://developers.facebook.com/docs/commerce-platform/catalog/fields
  - Every product (16): id, title, description, availability, condition, price, link, image_link, google_product_category, fb_product_category, brand, additional_image_link, video[n].url, rich_text_description, gtin, mpn
  - Some products (16): item_group_id, color, size, age_group, material, pattern, gender, additional_variant_attribute, sale_price, sale_price_effective_date, checkout_url, user_rating, rating_count, vendor_id, unit_price, expiration_date
  - Other (12): status, identifier_exists, shipping, shipping_weight, internal_label, custom_label_0–4, custom_number_0–4, product_type, mobile_link, applink, disabled_capabilities, quantity_to_sell_on_facebook
  - Agentic commerce (2): native_commerce, product_disclosures
  - India-only (5)
  - Category-specific fields sit on a separate page.
- **Automotive inventory (vehicle) catalogue: 36 distinct fields.** Source: https://developers.facebook.com/docs/marketing-api/auto-ads/reference
  - 14 required: vehicle_id, title, description, url, make, model, year, mileage.value, mileage.unit, image[0].url, body_style, price, exterior_color, state_of_vehicle
  - 1 conditionally required: fb_page_id
  - 18 optional: image tag, transmission, drivetrain, vin, fuel_type, tag, chrome_id, condition, sale_price, availability, availability_circle_radius(+unit), vehicle_type, trim, interior_color, date_first_on_lot, days_on_lot, status
  - 3 custom_number fields
  - A separate Dealership section (address, dealer_id, latitude, longitude, …) is not in the count.
- **Catalogue error types.** Meta publishes **11 diagnostic groups** and 2 severities (MUST_FIX, OPPORTUNITY). Source: https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/product-catalog/diagnostics.md
  - Groups: AR_VISIBILITY_ISSUES, ATTRIBUTES_INVALID, ATTRIBUTES_MISSING, CATEGORY, CHECKOUT, DA_VISIBILITY_ISSUES, EVENT_SOURCE_ISSUES, IMAGE_QUALITY, LOW_QUALITY_TITLE_AND_DESCRIPTION, POLICY_VIOLATION, SHOPS_VISIBILITY_ISSUES
  - The full item-level error list ("Catalog All Errors") comes only from an API. Its reference page (https://developers.facebook.com/docs/graph-api/reference/catalog-all-errors) returned 404, so **no public count could be verified**.
  - Proxy: GoDataFeed has 105 Meta error pages; Trajekt has 25.
  - Feed-upload severities are FATAL and WARNING: https://developers.facebook.com/docs/marketing-api/catalog/support

### 2e. Other channel specifications

| Channel | Count | Required | Source |
|---|---|---|---|
| **Microsoft Merchant Center** (Content API Product object = feed attributes) | **62 fields** (58 if customLabel0–4 count as one). About 6 are API-only metadata (id, kind, warnings, validatedDestinations, and others). | 16 "required for insert" (shipping fields only for DE). Microsoft-only: advertiserAILabel (`advertiser_ai_label` in feeds), sellerName, onlineOnly, feedLabel; several fields are kept only "for Google compatibility" and not used. | https://learn.microsoft.com/en-us/advertising/shopping-content/products-resource. The help.ads.microsoft.com feed attribute pages (51084, 51111) render with JavaScript only and came back empty. |
| **TikTok catalogue** | **36 fields** (40 counting 4 app-link bullets) | 9: sku_id, title, description, availability, condition, price, link, image_link, brand | https://ads.tiktok.com/help/article/catalog-product-parameters |
| **TikTok Automotive Ads** (vehicle catalogue) | Exists (Inventory Ads for dealers, Model Ads for OEMs). Field count not taken. | — | https://ads.tiktok.com/help/article/about-automotive-ads ; https://ads.tiktok.com/business/en-GB/blog/automotive-marketing-101 |
| **Pinterest** | **58 fields** | 8: id, title, description, link, image_link, price, availability, item_group_id (when there are variants) | https://help.pinterest.com/en/business/article/data-source-specification. The error-message page (https://help.pinterest.com/business/article/catalog-feed-error-messages) names no errors. |
| **OpenAI / ChatGPT product feed** | **53 fields**: 11 required, 10 conditionally required, 32 optional | item_id, title, description, url, brand, seller_name, image_url, availability, price, target_countries, store_country. Conditional: group_id, listing_has_variations, variant_dict, dimensions_unit, item_weight_unit, marketplace_seller, is_ads_eligible, is_eligible_checkout, seller_privacy_policy, seller_tos | https://developers.openai.com/commerce/specs/feed |
| **Awin classic CSV** | **75 generic columns + 162 vertical columns (237)**. XML: 49 + 69. Vertical sets: Fashion 6, Group Buying 14, Shopping 4 (energy_label, energy_label_link, energy_label_logo, google_taxonomy), Telcos 39, Telcos NL 25, Tickets 19, Travel 41, Travel NL 20, Books 4, Jobs 16, Education 13. | Awin's pages disagree: the FAQ lists 7 mandatory fields, the CSV notes mark 4 (deep_link, product_id, product_name, price, and image_url must be non-empty), and the XML spec marks 6. | https://help.awin.com/developers/docs/accepted-feed-formats ; https://help.awin.com/docs/product-feed-faqs ; https://help.awin.com/developers/docs/hosting-feeds ; Enhanced (Google-spec JSON): https://help.awin.com/developers/docs/enhanced-feeds-prod-spec. The existing RESEARCH-NOTES.md Awin section agrees with this. |

### 2f. Affiliate networks with product-feed programmes
Sources were opened by the affiliate and platform sub-agent.

| Network | Takes feeds | Formats / delivery | Fields | Source |
|---|---|---|---|---|
| Awin | Yes | CSV preferred, XML (DTD 1.4), Google format, Shopify and WooCommerce sync; pulled over HTTP(S), FTP or SFTP up to 4×/day | 75 + 162 (above) | help.awin.com (above) |
| Rakuten Advertising | Yes | Google product feed; CSV or TSV/TXT, .zip or .gz | 28 attributes (about 17 required) | https://rakutenadvertising.com/?p=7734 |
| CJ | Yes | "Shopping (Google Format)" over SFTP; impact.com lists CJ formats as TXT, CSV, PSV, XML | **[unverified]**: the developer portal renders only with JavaScript | https://help.exportfeed.com/article/30-next-steps-uploading-feed-to-cj-affiliate (third party) |
| impact.com | Yes | TXT/TSV, CSV, PSV, XML; Google, eBay, Connexity, CJ, Custom and Open formats; URL pull, cart import, FTP/SFTP, upload, API | 75 fields (9 always required) | https://help.impact.com/brand/what-would-you-like-to-learn-about/platform-features/product-catalogs/product-catalog-field-requirements |
| Webgains | Yes | Google Shopping format, CSV or XML (RSS/Atom); up to 25 feeds | 9 mandatory, 4 recommended, 10 custom | https://knowledgehub.webgains.com/home/product-feed ; https://knowledgehub.webgains.com/home/product-feeds-common-errors-troubleshooting |
| Partnerize | Yes | Any text format; API endpoints | **[unverified]** | https://api-docs.partnerize.com/brand/ |
| Tradedoubler | Yes | Products REST API, JSON or XML | 36 (10 required) | https://dev.tradedoubler.com/products/advertiser |
| TradeTracker (London office) | Yes | XML or tab-delimited CSV (third-party source) | **[unverified]** | https://tradetracker.com/ae/offices/ |
| Optimise Media | Yes | XML (RSS 2.0, omg namespace, XSD) or CSV | 10 required | https://docs.optimisemedia.com/docs/advertisers/getting-started/publisher-content/advertiserproductfeeds |
| Admitad | Yes | Google format or CSV. No UK office found. | 6 or 5 required | https://admitad.useresponse.com/knowledge-base/article/product-feed-what-it-is-and-how-to-upload-it-to-affiliate-program_3 |
| Daisycon | Yes | Per-industry standards. No UK presence. | **[unverified]** (403) | https://www.daisycon.com/en/developers/productfeeds/ |
| Sovrn / Skimlinks | No advertiser feed programme | Collects data from merchant feeds and APIs itself | — | https://developer.sovrn.com/reference/prod-data-api |

**Distinct, UK-relevant entities: about 9 networks** (Awin, Rakuten, CJ, impact.com, Webgains, Partnerize, Tradedoubler, TradeTracker, Optimise).

### 2g. UK ecommerce platforms beyond the 5 already covered
UK live-store counts from StoreLeads (`https://storeleads.app/reports/<slug>/GB/top-stores`, updated 11 Dec 2026). For scale, the same source gives Shopify 255,653, WooCommerce 198,549, BigCommerce 2,251 and PrestaShop 1,552.

| Platform | UK live stores | Native Google/Meta feed (source) |
|---|---|---|
| Wix | 130,482 | Google feed URL: https://support.wix.com/en/article/wix-stores-adding-a-product-feed-to-your-google-merchant-center-catalog |
| Squarespace | 25,567 | Google and Meta sync: https://www.squarespace.com/blog/how-to-sell-on-google |
| Ecwid | 9,999 (likely capped; the England page shows 3,280) | https://www.ecwid.com/google-shopping |
| Big Cartel | 9,651 | https://www.bigcartel.com/resources/help/article/google-shopping-integration |
| Shopify Plus | 6,645 | As Shopify |
| Magento / Adobe Commerce (one combined figure) | 5,460 | Meta extension on the Adobe marketplace. The Google channel is deprecated **[snippet]**. |
| OpenCart | 4,351 | "Google Base" feed **[snippet]** |
| EKM (UK) | 1,408 | https://ekm.freshdesk.com/support/solutions/articles/44001057228 |
| ShopWired (UK) | 746 | https://help.shopwired.co.uk/multichannel/google-shopping/migrating-from-the-google-feed-app |
| nopCommerce | 640 | Plugin (third-party write-up) |
| Bluepark (UK) | 574 | https://www.bluepark.co.uk |
| Visualsoft (UK) | 248 (its site claims 800+ clients) | https://www.visualsoft.co.uk |
| Salesforce Commerce Cloud | 236 | https://www.salesforce.com/uk/news/?p=66959 |
| Shopware | 166 | https://docs.shopware.com/en/shopware-6-en/saas/google-shopping-export |
| SAP Commerce Cloud | 80 | https://github.com/SAP-samples/commerce-cloud-btp-product-syndication |
| Lightspeed eCom | 75 | https://ecom-support.lightspeedhq.com/hc/en-us/articles/115003894447 |
| NetSuite SuiteCommerce | 67 | https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/chapter_1535554720.html |
| Sana Commerce | 55 | https://support.sana-commerce.com/Content/Sana-Apps/Marketplaces/Google/Google-Shopping-Feed.htm |
| Volusion | 46 | https://help.volusion.com/s/SettingUpVolusionsGoogleMerchantCenterIntegration |
| commercetools | no count (London office since 2019) | https://commercetools.com/press-releases/german-digital-commerce-software-business-opens-uk-office |
| Sellerdeck (UK) | no count (London address) | https://www.sellerdeck.co.uk |

**Platforms with real UK footprint and a documented feed mechanism: about 16** (from Wix down to Lightspeed, plus Sellerdeck). Zoey, Cart.com and Neto are too small in the UK to justify a page.

### 2h. UK automotive: providers and marketplaces not yet covered
Sources were opened by the automotive sub-agent.

Corrections to the brief:
- GForces / NetDirector now redirects to Keyloop, which is already covered.
- Dragon2000 is DragonDMS, already covered.
- Kerridge now serves parts and workshops (Klipboard), not vehicle dealers.

**Dealer website, stock and DMS providers not in the 15 existing pages (about 16 with a feed or API):**

| Provider | Feed / export evidence |
|---|---|
| Click Dealer | "easy stock feeds": https://www.clickdealer.co.uk/ |
| Codeweavers (Cox Automotive) | Vehicle Manager shares listings with third-party sites; API Suite: https://www.codeweavers.net/ |
| eDynamix | https://edynamix.com/platform/sales |
| Autoweb Design | CSV/REST; pushes to Auto Trader, CarGurus, eBay, Facebook and Google: https://www.autowebdesign.co.uk/ |
| Car Dealer Website Ltd | https://www.cardealerwebsite.co.uk/ |
| Haswent | pushes to Auto Trader and Google Vehicle Ads: https://haswent.com/ |
| Spidersnet | via Autopromotor: https://spidersnet.co.uk/services/websites/ |
| Bluesky Interactive | https://www.blueskyinteractive.co.uk/ |
| iVendi | https://www.ivendi.com/ |
| Nexus Point | https://www.nexuspoint.co.uk/ |
| Pinewood.AI | https://pinewood.ai/ |
| Leisure, moto and van DMSs | True Track / Pyramid DMS (https://truetracksoftware.co.uk/); Evopos (https://evopos.freshdesk.com/support/solutions/articles/14000029279-bennetts-classifieds); Catalyst / Platinum DMS (https://www.catalyst-uk.com/); DealerWebs / Bikes in Stock (https://www.bikesinstock.co.uk/dealer-hub/how-to-list-your-motorcycles-on-bikes-in-stock); Verendus UK (https://marineindustrynews.co.uk/verendus-uk-branch/) |
| Data sources (support pages, not product pages) | Auto Trader Connect (https://developers.autotrader.co.uk/); DVLA VES API; DVSA MOT History API (https://documentation.history.mot.api.gov.uk/); MotorCheck (https://www.motorcheck.co.uk/api); UKVD; CDL VIS; cap hpi |

**UK vehicle marketplaces that take dealer feeds (about 14):**

| Marketplace | Feed route and source |
|---|---|
| Auto Trader | Autotrader Connect API: https://www.autotrader.co.uk/partners/retailer/platform/autotrader-connect ; dealer export: https://www.autotrader.co.uk/partners/retailer/terms-and-conditions/dealer-export |
| eBay and Gumtree Motors | eBay Motors Pro XML schema: https://www.ebaymotorspro.co.uk/emp/developer.html |
| CarGurus UK | Via DMS: https://www.dragon2000.co.uk/cargurus-advertising-feed-now-live/ |
| PistonHeads | Via DMS |
| Carwow | Bespoke CSV over SFTP: https://dealer-help.carwow.co.uk/en/articles/8851323-can-i-set-up-a-bespoke-stock-feed |
| Car & Classic | CSV: https://help.carandclassic.com/can-i-set-up-a-feed-to-import-vehicles-from-my-own-site |
| Exchange & Mart | Via DMS |
| AA Cars | https://theaa.com/cars/advertise-with-us |
| Motors.co.uk → Cazoo | Status **[snippet]**: relaunched as a dealer marketplace in 2025; Motors' advertising business takes the Cazoo name from May 2026 |
| MCN (bikes, iVendi) | https://www.ivendi.com/mcn |
| Bikes in Stock | (above) |
| Bennetts Classifieds | (above) |
| Auto Trader motorhomes and caravans | Via DMS |
| TikTok Automotive Ads | (above) |

Not usable as page subjects:
- **Heycar** became drive.co.uk; **[unverified]**.
- **cinch** has no third-party dealer feed.
- **Facebook Marketplace** stopped free dealer listings in 2023; only paid AIA remains.
- **Caravan portals** (Caravan Finder, Practical Motorhome) are **[unverified]** as feed-taking.

### 2i. UK retail verticals with vertical-specific feed requirements
Google and Meta pages below were opened by the sub-agent. Meta Ad Standards pages on transparency.meta.com returned only titles.

| Vertical | Google policy / attribute page | Meta page | UK rule |
|---|---|---|---|
| Apparel | size https://support.google.com/merchants/answer/6324492 ; color 6324487 ; gender 6324479 ; age_group 6324463 | none | — |
| Alcohol | https://support.google.com/merchants/answer/6150139 | https://www.facebook.com/policies_center/commerce/alcohol (prohibited) | Licensing Act 2003 s146; CAP Code s18 |
| Pharmacy / medicines | https://support.google.com/merchants/answer/6150151 (GPhC registration plus Google certification) | https://www.facebook.com/policies_center/commerce/prescription_products_drugs_and_drug_paraphernalia | GPhC. The EU common logo now applies in Northern Ireland only: https://www.gov.uk/register-for-the-eu-common-logo |
| Supplements | https://support.google.com/merchants/answer/6165956 | https://www.facebook.com/policies_center/commerce/medical_and_healthcare_products | CAP Code s15 |
| Jewellery | ring sizes (UK) in 6324492; bullion unsupported in 6150006 | — | Hallmarking Dealer's Notice: https://www.gov.uk/guidance/hallmarking-how-businesses-can-comply-with-the-law |
| Furniture | product_detail 9218260 | recalled products | Furniture (Fire) (Safety) Regs 1988 |
| Tyres | spec 7052112 (energy-label certification) | — | https://www.gov.uk/guidance/eu-tyre-labelling-regulation-compliance-and-guidance ; part-worn tyres SI 1994/3117 |
| Auto parts | https://support.google.com/merchants/answer/6231538 | https://www.facebook.com/policies_center/commerce/vehicle_parts | C&U Regs reg 61A **[unverified]** |
| Bikes / e-bikes | 6150006 (motor-powered bicycles allowed with conditions) | — | https://www.gov.uk/electric-bike-rules |
| Electronics / energy | energy_efficiency_class https://support.google.com/merchants/answer/7562785 (UK/CH/NO only since Apr 2025); certification 13528839 | https://www.facebook.com/policies_center/commerce/digital_media_and_electronic_devices | https://www.gov.uk/guidance/the-energy-labelling-of-products |
| Refurbished / used | condition 6324469 | — | Consumer Rights Act 2015 s9 |
| Books | gtin/ISBN 6324461 | — | — |
| Toys / children | https://support.google.com/merchants/answer/17233634 | recalled products | Toys (Safety) Regs 2011 |
| Cosmetics | 6150151 (UK cap of 6% hydrogen peroxide) | https://www.facebook.com/policies_center/commerce/used_cosmetics | UK Responsible Person plus SCPN |
| Knives / weapons | https://support.google.com/merchants/answer/6150004 | https://www.facebook.com/policies_center/commerce/weapons_ammunition_and_explosives | CJA 1988 s141A; OWA 2019 s38 |
| Gambling | https://support.google.com/merchants/answer/6150164 | https://www.facebook.com/policies_center/commerce/gambling | Gambling Commission licence |
| CBD | 6165956 | drugs page | FSA novel foods |
| Tobacco / vapes | 6150004 | https://www.facebook.com/policies_center/commerce/tobacco_products_and_related_paraphenalia | single-use vape ban from 1 Jun 2025: https://www.gov.uk/guidance/single-use-vapes-ban |
| Fireworks | 6150004 | weapons page | https://www.gov.uk/fireworks-the-law |
| Contact lenses | no Google page found | medical page | Opticians Act 1989 s27 |
| Pet products | legal requirements 6150100 | https://www.facebook.com/policies_center/commerce/animals | VMD retail rules |
| Adult | https://support.google.com/merchants/answer/6150138 | https://www.facebook.com/policies_center/commerce/adult_products | — |
| Bundles | is_bundle https://support.google.com/merchants/answer/6324449 | — | — |

Hubs: Google https://support.google.com/merchants/answer/6149970 ; Meta https://www.facebook.com/policies_center/commerce

**About 22 verticals have a distinct mix of attribute rules, policy and UK law.** Food, solar and contact lenses are weak because no Google page was found.

---

## 3. Keyword demand signals

Evidence types:
- **AC**: Google UK autocomplete (hl=en-GB, gl=gb), pulled 2026-12-14. A suggestion appearing means real query volume exists.
- **GSC**: the file gsc-queries-2026-12.md (3 months).
- **RANK**: WebSearch results, US-biased.
- **COMP**: a competitor publishes this page type (section 1).

| Cluster | Example queries and evidence |
|---|---|
| Google attribute reference | AC "google shopping feed attributes" → google product feed attributes / google merchant feed specification / google merchant center feed attributes. AC "item_group_id" → item group id shopify / item group id meta / item group id facebook / item group id google merchant center. AC "identifier_exists" → identifier_exists false / identifier_exists no. AC "unit pricing measure google" → unit pricing measure google merchant center. AC "shipping_weight google" → shipping weight google merchant center. AC "excluded_destination" → excluded destination google shopping. RANK: Google's own per-attribute articles hold the top results (support.google.com/merchants/answer/6324507), and DataFeedWatch /academy/item-group-id is COMP. |
| Channel field pages (Meta, OpenAI, Awin, Microsoft, Pinterest, TikTok) | AC "openai product feed" → openai product feed specification / example / api / documentation / ads. AC "bing shopping feed" → bing product feed specification. AC "fb_product_category" → fb product category list. AC "facebook catalog" → facebook catalog image size / facebook catalog template / facebook catalog feed. GSC: "awin product feed api" 118 impr, "awin product data feeds" 125, "optimize awin product data feed" 90, "bing shopping feed requirements" 48, "chatgpt product feed" 30. |
| Vehicle field reference | GSC: "meta automotive inventory ads" 128 + 24 + 22, "automotive inventory ads" 94, "google vehicle ads feed" 39 + 15, "google vehicle feed" 18, "automotive product feed" 67 + 87 + 43. AC "google vehicle ads" → google vehicle ads feed / google vehicle ads example / google vehicle ads cost. AC "automotive inventory ads" → automotive inventory ads aia / tiktok automotive inventory ads / google automotive inventory ads. COMP: DataFeedWatch /blog/google-vehicle-ads-errors. |
| GMC errors | AC "how to fix google merchant center" → misrepresentation / suspension / disapproved products / missing inventory data. AC "misrepresentation merchant center" → misrepresentation merchant center fix / misrepresentation policy google merchant center. AC "merchant center next" → google merchant center next feed rules / supplemental feed google merchant center next. COMP: GoDataFeed 213 Google pages. |
| Meta and other error libraries | AC "meta commerce manager" → meta commerce manager catalog. GSC: /meta-catalogue-errors already earns impressions inside /meta-vehicle-ads-feed queries. COMP: GoDataFeed has Microsoft 143, Pinterest 97, TikTok 71, Amazon 602 and eBay 200 pages; DataFeedWatch has /blog/feed-errors-bing-merchant-center-fix-them and /blog/common-feed-errors-facebook-dynamic-product-ads. UK autocomplete for "pinterest catalog error" and "tiktok catalog error" returned nothing, so demand is low and long-tail. |
| Platform hubs and platform×channel | AC "shopware google shopping" → shopware 6 google shopping feed. AC "opencart google shopping feed" → opencart google merchant feed. AC "google shopping feed for" → …for opencart / for shopify; "product feed for" → for woocommerce / for chatgpt / for shopify. GSC: /prestashop-product-feed 108, /magento-product-feed 314 (pos 60). Wix, Squarespace, EKM, ShopWired and Big Cartel returned **no** feed-intent suggestions, so demand is unproven. COMP: Channable and Lengow integration directories. |
| Affiliate networks | GSC Awin queries (above); "product feed management solution for awin" 7. AC for rakuten, cj, webgains, partnerize and tradedoubler "product feed" returned only consumer noise, so B2B demand is low but the intent is commercial. COMP: Feedonomics /integrations/channels/{awin, cj, impact, rakuten, partnerize}. |
| Automotive providers and marketplaces | AC "dealer website provider uk" → car dealer website providers uk. AC "car dealer software uk" → car dealer management system uk / best car dealer management system uk / small used car dealer software. AC "caravan dealer software" → caravan dealership software. AC "motorhome dealer management system" → rv dealer management software. AC "cargurus dealer feed" → cargurus dealer fees / how much does cargurus charge dealers. AC "carwow dealer feed" → carwow for dealers / carwow dealer fees. GSC: "car dealer stock feeds" 8, "automotive data feed for marketplaces" 17 + 43. RANK: Capterra UK, GetApp and SourceForge directories rank for "best car dealer management system uk", with no feed-specialist content. |
| Industry / vertical | AC "alcohol google shopping" → google shopping alcohol. GSC /for-fashion and /blog vertical posts. "Google shopping pharmacy", "energy label google shopping" and "apparel google shopping requirements" returned no suggestions, so these are low-volume, high-intent queries (policy questions). |
| Google product category | AC "google product category" → list / taxonomy / finder / list id / code / shopify / numbers. AC "google product category list" → google shopping category list / google product type list. COMP: DataFeedWatch /academy/google-taxonomy. Trajekt has /google-product-category. |
| Glossary | COMP: Productsup has 134 term pages. AC "gtin" → gtin meaning / gtin vs upc / gtin lookup. GSC: /product-feed-glossary has no recorded impressions. |
| Free tools | AC "google shopping feed validator" → google merchant feed validator / google product feed validator / google shopping feed checker / google shopping xml feed validator. AC "google product category" → google product category finder. "chatgpt feed validator" returned nothing yet. COMP: Producthero (price-benchmark, labelizer); Shoptimised free health check. |
| Templates | AC "google shopping feed template" → google shopping feed template download / google product feed template / google merchant feed example / google shopping feed format. AC "facebook catalog template csv" → facebook product catalog csv template. AC "product feed xml example" → facebook product feed xml example / google product feed xml example. RANK: webappick.com and seo.ai template pages rank (third party, beatable). |
| vs / alternatives | GSC: "shoptimised" 104 + 18, /vs/feedonomics 119, /vs/channeladvisor 87, /vs/channable 94. AC "productsup alternative" → productsup alternatives. Lengow, Mergado, GoDataFeed and Producthero alternatives returned no suggestions. COMP: Feedonomics 12 "best alternative" pages; Productsup 4 compare pages. |
| New channels and feed types | AC "google promotions feed" → google merchant promotions feed. AC "product reviews feed google" → google product reviews feed. AC "pricerunner feed" → pricerunner product feed. AC "fruugo feed" → fruugo feeds. "local inventory ads feed" and "manufacturer center feed" returned no suggestions. COMP: Productsup and Feedonomics have local-inventory-ads, manufacturer-center, reddit, gemini and copilot pages. |

---

## 4. Proposed page clusters (target about 820 new pages → about 1,070 total)

Scaled-content guardrails, which apply to every cluster:
- A page ships only if it has at least 3 facts that appear on no other Trajekt page: limits, enum values, UK rule, worked feed example, fix path, or source citation. Store these in a JSON data file with a `sources` array per entry, as gmc-errors.json already does.
- No page is generated from a template with only the name swapped.
- Templates may share layout, never body copy.
- Each page links up to a hub and sideways to 3–6 genuinely related entities.
- Pages that fail the bar are noindexed or merged.

| # | Cluster | URL pattern | New pages | Entity list / where it comes from | Why each page has distinct substance | Priority | Example target queries |
|---|---|---|---|---|---|---|---|
| 1 | Google attribute reference | /product-feed-fields/google/{attribute} (hub /product-feed-fields exists) | **80** | 88 top-level attributes in the GMC spec (§2a). Merge trivially paired ones (e.g. min/max_energy_efficiency_class, product_length/width/height, shipping_length/width/height). | Each attribute has its own format, limits, enum values, requirement status per country and category, the GMC issues it triggers, Shopify/Woo source mapping, and how Meta/Microsoft/OpenAI name it | **1** | item group id google merchant center; identifier_exists false; unit pricing measure google merchant center; shipping weight google merchant center; excluded destination google shopping |
| 2 | Channel-specific field pages (only fields that are unique to a channel or differ materially from Google) | /product-feed-fields/{meta\|chatgpt\|awin\|microsoft\|pinterest\|tiktok}/{field} | **90** (OpenAI 25, Awin 25, Meta 20, Pinterest 8, Microsoft 6, TikTok 6) | OpenAI 53 fields; Awin 75 + verticals; Meta 51; Pinterest 58; Microsoft 62; TikTok 36 (§2d, 2e) | Only fields with no Google equivalent or different rules, e.g. OpenAI variant_dict, seller_tos, is_eligible_search; Awin deep_link, merchant_category, rrp_price, commission_group, custom1–9; Meta fb_product_category, rich_text_description, quantity_to_sell_on_facebook; Microsoft advertiser_ai_label, sellerName. Shared fields link to the Google page instead of duplicating it. | **1** for OpenAI, Awin and Meta; **2** for the rest | openai product feed specification; awin product feed api; fb product category list; bing product feed specification |
| 3 | Vehicle feed field reference (one page per concept, compared across Google VA, Meta AIA, Microsoft, TikTok and Auto Trader) | /vehicle-feed-fields/{field} | **40** | Google 47 + Meta 36 vehicle fields, deduplicated by concept (mileage, vin, body_style, state_of_vehicle/condition, vehicle_fulfillment, link_template, store_code, date_first_registered, co2_emissions, electric_range, fuel_type, transmission, trim, price incl. UK all-in rule, …) | Each concept has different names, enums and UK rules per platform. That comparison is the substance, and no competitor publishes it. Feeds Trajekt's strongest GSC cluster. | **1** | google vehicle ads feed; meta automotive inventory ads; automotive inventory ads aia; google vehicle ads example |
| 4 | Merchant Center errors, expansion | /merchant-center-errors/{slug} | **60** | 73 Content API issue codes plus the Help "How to fix" articles, minus the 28 already built (§2b) | Each issue has its own trigger, attribute, fix path and UK note. Reuse the gmc-errors.json schema (causes, fix_steps, feed_example, uk_notes, sources). | **1** | how to fix google merchant center misrepresentation; how to fix missing inventory data in google merchant center; mismatched domains merchant center |
| 5 | Meta catalogue errors, expansion | /meta-catalogue-errors/{slug} | **35** | Meta's 11 diagnostic groups broken into item-level errors seen in Commerce Manager; GoDataFeed's 105 as a ceiling. **The list must be built from Commerce Manager and Meta Help because there is no public enum.** | Per-error cause and fix, including vehicle-catalogue variants | **1** | meta commerce manager catalog errors; facebook catalog image size; meta vehicle catalogue missing field |
| 6 | New error libraries | /{microsoft\|tiktok\|pinterest\|vehicle-ads\|awin\|chatgpt\|amazon\|ebay}-feed-errors/{slug} | **165** (Microsoft 30, TikTok 25, Pinterest 20, Google vehicle ads 20, Awin 15, ChatGPT/OpenAI 15, Amazon 25, eBay 15) | Platform diagnostics and help pages; GoDataFeed per-channel counts show these are real entities (§1) | Per-error fixes that differ by channel. **Flag:** GoDataFeed's versions are thin templates, so ship only errors where Trajekt can write a specific cause, fix and example. Expect about 60% to make the cut. | **1** vehicle, Awin, ChatGPT; **2** Microsoft, TikTok, Pinterest; **3** Amazon, eBay | google vehicle ads errors; microsoft merchant center offer rejected; awin feed errors |
| 7 | New platform hubs | /{platform}-product-feed | **16** | Wix, Squarespace, Ecwid, Big Cartel, Shopify Plus, Adobe Commerce, OpenCart, EKM, ShopWired, nopCommerce, Bluepark, Visualsoft, Salesforce Commerce Cloud, Shopware, Lightspeed, Sellerdeck (§2g) | Each platform's native export and its gaps (missing GTIN field, variant handling, feed URL location), with UK store counts and doc citations | **2** (Wix, Squarespace, Shopify Plus, Adobe Commerce and OpenCart are 1–2) | shopware 6 google shopping feed; opencart google merchant feed; google shopping feed for opencart |
| 8 | Platform × channel setup guides | /{platform}-{channel}-feed (e.g. /wix-meta-catalogue-feed) | **70** | 21 platforms × the channels where the platform has a native path or a known gap (Google, Meta, Microsoft, TikTok, ChatGPT, Awin). Not the full grid. | Only combinations where the steps really differ. **FLAG, highest doorway risk:** drop any combination that would differ only by name. Start with the 5 existing platforms × ChatGPT, Awin and Meta. | **2/3** | product feed for woocommerce chatgpt; shopify awin feed; wix facebook catalog |
| 9 | Affiliate network feeds | /affiliate-feeds/{network} plus Awin sub-pages | **16** | 9 UK networks (§2f) plus Awin sub-pages: classic vs enhanced feed, vertical feeds (fashion, travel, telco), Shopify→Awin, WooCommerce→Awin, Awin feed API, Awin category mapping | Network formats, field counts and delivery differ (Rakuten 28 fields, Webgains 9 mandatory, Tradedoubler API JSON/XML, impact.com 75 fields) | **1** | awin product feed api; optimize awin product data feed; rakuten product feed specification; webgains product feed |
| 10 | Automotive: providers (DMS, website, stock) | /{provider}-vehicle-feed (as existing DMS pages) | **16** | Click Dealer, Codeweavers, eDynamix, Autoweb Design, Car Dealer Website, Haswent, Spidersnet, Bluesky, iVendi, Nexus Point, Pinewood.AI, Pyramid/True Track, Evopos, Catalyst, DealerWebs, Auto Trader Connect (§2h) | Each provider's export route (CSV, API, Auto Trader sync, none), with a cited source. Uses the dms-facts.json schema. | **1** | car dealer website providers uk; small used car dealer software; caravan dealership software |
| 11 | Automotive: UK marketplaces and channels | /vehicle-marketplaces/{portal}; /tiktok-automotive-ads | **15** | Auto Trader, eBay Motors Pro (eBay + Gumtree), CarGurus, PistonHeads, Carwow, Car & Classic, Exchange & Mart, AA Cars, Motors/Cazoo, MCN, Bikes in Stock, Bennetts, Auto Trader leisure, plus TikTok Automotive Ads (§2h) | Each portal's feed format (Carwow CSV/SFTP, eBay Motors Pro XSD, Car & Classic CSV, Auto Trader Connect API) and how it relates to Google/Meta vehicle ads | **1** | cargurus for dealers; carwow for dealers; tiktok automotive inventory ads; automotive data feed for marketplaces |
| 12 | Automotive segments | /for-automotive/{segment} | **6** | vans/LCV, motorcycles, EV dealers (electric_range, energy_consumption), franchise/OEM new cars (TikTok Model Ads, vehicle_msrp), trucks/HGV **[unverified portals]**, multi-site dealer groups | Segment-specific fields and portals. Existing leisure and used-car pages are excluded. | **2** | van dealer stock feed; motorcycle dealer software uk; ev dealer google vehicle ads |
| 13 | Automotive UK compliance | /vehicle-ads-guide/{topic} | **6** | Vehicle price display (all-in price rule, id on landing page), finance representative examples in ads (FCA CONC), CO2/fuel economy in ads, DVLA/MOT data use, mileage and history claims, ex-demo and pre-reg labelling | UK law plus platform rules for each topic. The checker needs primary sources per topic (legislation.gov.uk, FCA). | **2** | google vehicle ads uk price; car finance advert rules |
| 14 | Industry / vertical feed requirements | /industries/{vertical}-product-feeds | **22** | 22 verticals in §2i (apparel already exists at /for-fashion, so it is excluded or merged) | Each vertical combines different attributes, Google and Meta policies, and UK law (Challenge 25, GPhC, hallmarking, energy labels, tyre labels, vape ban) | **1** for automotive parts, tyres, alcohol, electronics/energy, pharmacy, jewellery; **2** for the rest | google shopping alcohol; energy label google shopping; refurbished google shopping |
| 15 | Google product category guides | /google-product-category/{category} | **40** | 21 top-level plus 19 second-level categories with special attribute rules (Apparel & Accessories > Clothing / Shoes, Vehicles & Parts > Vehicle Parts, Health & Beauty > Health Care, Electronics > …) from the taxonomy file (§2a) | Category-specific requirements (apparel attributes, energy labels, age rules) and common misclassifications. **FLAG, thin risk:** a list of sub-categories alone is not substance. Pair with the free category finder tool (cluster 17). Do not build per-leaf pages. | **3** | google product category list; google product category finder; google shopping category list |
| 16 | Glossary term pages | /product-feed-glossary/{term} | **60** | 53 terms already in glossary.json plus about 20 to add; keep only terms that can carry 300+ useful words | Definition, worked feed example, related attributes and errors. **FLAG, thin risk:** Productsup's 134 terms are the precedent, but short definitions are classic thin content. Keep the single A–Z page and split out only rich terms. | **3** | gtin vs upc; what is a supplemental feed; what is item group id |
| 17 | Free tools | /tools/{tool} | **15** | Feed validators (Google XML/CSV, Meta CSV, ChatGPT JSONL, Awin CSV, Google vehicle, Meta vehicle), Google category finder, custom-label builder, CSV↔XML converter, image-size checker, description length checker, VIN/registration lookup (DVLA VES API), shipping attribute builder, feed diff | A working tool is distinct substance; it reuses the existing parity engines (memory: engine parity) | **1** validators and category finder; **2** the rest | google merchant feed validator; google product category finder; google shopping feed checker |
| 18 | Feed templates and sample files | /feed-templates/{channel}-{format} | **25** | Google (XML, CSV, TSV), Google supplemental, local inventory, promotions, product reviews, Meta (CSV, XML), Meta vehicle, Google vehicle, Microsoft, TikTok, Pinterest, OpenAI JSONL, Awin CSV, Rakuten, Webgains, eBay Motors Pro-style XML, Carwow CSV, and others | A downloadable, valid file per spec with annotated columns and a source citation | **2** | google shopping feed template download; facebook product catalog csv template; google product feed xml example |
| 19 | Comparisons / alternatives | /vs/{competitor} | **15** | Productsup, GoDataFeed, Lengow, Mergado, Producthero, Intelligent Reach, Feedspark, ShoppingFeed, Sales & Orders, WakeUp Data, plus about 5 "best X for Y" roundups (UK automotive feeds, Awin feed tools, ChatGPT feed tools) | Factual feature and pricing comparison per competitor, sourced from their sites | **2** | productsup alternatives; shoptimised alternative; best feed management tool uk |
| 20 | New channels and Google feed types | /{channel}-product-feed | **25** | Google local inventory, promotions, product reviews, Manufacturer Center, free listings, YouTube Shopping, Gemini/AI Overviews shopping, Copilot shopping, Reddit, Klarna, PriceRunner, PriceSpy, Fruugo, ManoMano UK, Etsy, Zalando, Wayfair, Debenhams and B&Q (Mirakl), Google CSS, and others. **Each must be verified before writing:** feed spec URL and UK availability. | Each channel has its own spec, format and UK availability | **2** | google merchant promotions feed; google product reviews feed; pricerunner product feed |
| | **Total** | | **822** | | | | |

**Running total:** 246 existing + 822 = **about 1,068**. If the three flagged clusters (8, 15, 16) are cut to their safe cores (about 25, about 15 and about 25 pages), the total is about 970, still close to the 1,000 target.

**Flagged as thin-risk:**
- Cluster 8 (platform × channel): doorway pattern.
- Cluster 15 (category pages): taxonomy listing.
- Cluster 16 (glossary splits): short definitions.
- Cluster 6, Amazon and eBay errors: off-core, and GoDataFeed's thin pages show how this goes wrong.
- Cluster 12, the trucks/HGV segment: portals unverified.

**Suggested build order:**
1. Clusters 1, 3, 4 and 9, plus the vehicle, Awin and ChatGPT parts of 6. These sit on proven GSC demand.
2. Clusters 2, 10, 11 and 14, and the validators in 17.
3. Clusters 5 and 7, plus 18, 19 and 20.
4. The flagged clusters (8, 15, 16), last and only with strict substance gates.

## 5. Gaps and caveats
- Google Help pages were read through WebFetch summaries because curl hit a captcha. Re-count attributes from the live page before stating "88" publicly; quoting "80+" is safer.
- Meta: no public, complete list of item-level catalogue errors (the API reference returned 404).
- Microsoft: help.ads.microsoft.com renders with JavaScript only. The field count comes from the Content API Product object.
- Awin: its own pages disagree on mandatory fields (7 vs 4 vs 6).
- CJ, Partnerize, TradeTracker and Daisycon field lists are unverified.
- UK platform counts come from StoreLeads (live stores), not BuiltWith (bot-blocked). Ecwid's 9,999 is probably a display cap.
- Motors.co.uk/Cazoo status, Heycar and the caravan portals are snippet-level only.
- Autocomplete shows that demand exists, not how much. For volumes, pull Google Ads Keyword Planner data for the cluster seeds above before committing to clusters 6–8 and 15–16.
