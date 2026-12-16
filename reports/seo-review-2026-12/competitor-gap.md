# Competitor SEO / GEO gap analysis: Trajekt vs feed-management rivals

Pulled 16 Dec 2026. Read-only public research: robots.txt, sitemaps, public pages and web search. No sign-ins, no forms.

## Method and caveats (read first)

- **Sitemaps.** Parsed recursively for Shoptimised (76 URLs), DataFeedWatch (666), Feedonomics (236), GoDataFeed (2,582), Simprosys (72), Productsup (1,527), Feedoptimise (89), Intelligent Reach (2,592, including tag and attachment junk), Lengow (2,448, five languages) and Mergado (4,356, mostly Czech/Hungarian). The lists are in the scratchpad, not the repo.
  - Channable sits behind a Vercel bot checkpoint (HTTP 429 to curl), so I read its sitemap in chunks through a fetcher. Its section list is complete but its topic list is partial. Its blog is the bulk (2,522 URLs per the 14 Dec benchmark).
  - Counts in the inventory table come from rough URL-pattern regexes across all languages. Use them to compare scale, not as exact figures.
- **SERPs.** The only search tool available is a US-based web search API with an undisclosed index. It is **not Google UK**. The "top 5" below are the first five distinct domains that tool returned. Treat them as a proxy for who owns each topic, not as true UK rank positions.
- **Trajekt in that index.** Trajekt did not appear for **any** query, including `trajekt.co.uk`, `site:trajekt.co.uk` and "Trajekt product feed management". Brand queries returned Slavic ferry sites ("trajekt" means ferry) and an Endole record for Trajekt Digital Ltd.
  - Either this index has not crawled trajekt.co.uk or ranks it very low. It is worth checking Bing Webmaster Tools coverage, because AI assistants such as ChatGPT search and Copilot draw partly on non-Google indexes. That is an inference, not something verified.
- **Trajekt's real UK positions.** Where available, these come from the GSC export already in this folder (`gsc-queries-3m.psv`, 15 Sep to 14 Dec 2026, 3-month average position). Volumes come from `keyword-planner-uk-2026-12-16.psv` (UK ranges).

---

## (a) Competitor profiles

### Shoptimised (UK, closest managed rival)

**Profile.** Small site (76 URLs), and none of it is programmatic SEO. It has no integration, channel or platform pages, no comparison pages and no glossary.

It wins on proof and authority instead:
- **Case studies with money in the URL.** 8 of them, for example `/how-thortful-turned-dormant-products-into-1m-incremental-revenue/`, `/savile-row-500k-incremental-revenue-case-study/`, `/bully-darts-234-revenue-growth-case-study/` and `/how-marine-super-store-turned-hidden-catalogue-potential-into-4m-incremental-revenue/`.
- **Google CSS Premium Partner status.** It runs four owned CSSs: Crowd Shopper, High Street One, Find the Trend and Cascade Shopping. It claims about 20% lower CPCs.
- **Awards posts.** UK Search Awards, Northern Digital Awards, and "three award wins 2026".
- **A logo wall.** Schuh, Jigsaw, Hawes & Curtis, Charles Clinkard and agencies including Croud, s360 and Visualsoft.
- **Timely "Industry Insights" built on its own campaign data.** Examples: Black Friday 2026 forecast, "The untold truth about Black Friday: what thousands of campaigns really reveal", December budget, Halloween trends, PMax adoption results, and an open letter from the CSS group on DMA enforcement.

It also has an `/ai-information/` page. This is a human-readable fact sheet written for LLMs, with services, proof points (1,500+ brands, £500m+ incremental revenue, 153m SKUs, 90% retention), pricing (£119.99 to £499.99 a month self-serve, Feed Accelerator from £500 a month, performance-fee managed tiers) and terminology. Its free entry offers are a feed audit and a Shopping health check.

Weaknesses: the homepage counters and the Reviews.io score render as "0+" and "0.9" without JavaScript, and its data posts have no methodology or named author.

**Copy:** £-figure case studies, a `/facts` or `/ai-information` page, and seasonal data posts. Out-do it on methodology and authorship. It has no automotive, Awin or AI-shopping content at all, so Trajekt's verticals are uncontested by it.

### DataFeedWatch (Cart.com)

**Profile.** 578 blog posts plus four other content engines:
- **`/academy/` (24 pages).** Each page is a definitional term, such as gtin, mpn, item-group-id, custom-labels, google-taxonomy and product-feed-specification. That is effectively a per-URL glossary.
- **`/ebook/` (10 gated downloads)** and **`/checklist/` (2).** One is "select-best-feed-tool".
- **`/comparison/` (6).** DataFeedWatch vs Channable, ChannelAdvisor, Feedonomics, GoDataFeed, Lengow and Productsup.
- **`/shopping-cart/` (9 platform pages).**

Its blog covers automotive (`automotive-feed-management`, `facebook-automotive-ads`, `microsoft-automotive-ads`, `vehicle-ads-google-shopping`, `google-vehicle-ads-errors`, `ecommerce-automotive-industry-analysis`) and Awin and UK affiliate topics (`the-guide-to-increasing-sales-with-awin`, `affiliate-channels-for-uk-fashion-retailers`). Its "40 Common Merchant Center Errors" post ranks for error-list queries.

Original data: the **Feed Marketing Report** (2022, about 15,000 stores, gated). Its findings include a 5.47% disapproval rate for Shopify sellers and 64.7% of retailers filtering products out of feeds.

Trust: G2 4.7 from 740+ reviews, "18,500+ brands, 2,000+ channels", 63+ case studies, named coaches and managed-service leads, public pricing, and managed service from $750 a month.

**Copy:** academy-style term pages, a vehicle-ads error post (which Trajekt should beat with a full library), the "services vs software" explainer, and a feed-data report.

### Channable

**Profile.** A large multilingual blog. Section pages include `/products/*` (feed tool, marketplace integrator, PPC tool, CSS, AI product listing, Labelizer), two industry pages, 100+ `/success-stories/` and a partner programme.

GEO and digital-PR assets:
- `/google-ads-performance-benchmark`, a free EU/EEA ecommerce benchmark (CPC, CTR, CVR, CPA, ROAS). It surfaced in the benchmark SERP.
- `/ai-product-search-audit`, an AI visibility audit offer.
- `/invisible-to-unmissable`.
- A blog post, "The state of eCommerce feed management in 2026". It surfaced in the "best tools" SERP.

Competitor-capture posts sit on the blog rather than in a vs section: `feedonomics-alternatives` (#2 for "feedonomics alternative" in the tool), `channable-vs-lengow` and `channable-vs-channelengine`. It also has heavy agentic-commerce coverage (`agentic-commerce`, `agentic-commerce-aeo-strategy`, `ai-ready-product-data`, `google-shopping-ai-mode`) and a CSS offer.

**Copy:** an ungated benchmark page and "alternatives" roundups written as blog listicles, which rank better than one-to-one vs pages.

### Feedonomics (BigCommerce / Commerce.com)

**Profile.** 236 URLs, but very structured:
- **24 channel pages**, including Awin, CJ, Impact, Partnerize and Rakuten affiliate pages, and Google and Microsoft local inventory.
- **8 platform pages.**
- **12 `/comparison/*-best-alternative/` pages**, including one against Shopify's free Google app.
- **23 success stories**, including Euro Car Parts.
- **9 "who-we-serve" verticals**, including vehicles-and-automotive, auto-parts, real-estate and jobs.
- **10 reports**, including the Product Feedprint™ Benchmark, a 2023 merchant trends report and an AI search optimisation guide.
- **6 webinars**, including "AI-ready feeds: Gemini, Perplexity".
- **Multiple free-audit landing pages**, one per trade show. Its audit offer adds a gift-card incentive.

Its automotive page is generic. It has no Google Vehicle Ads, no Meta AIA, no DMS and no UK content.

Its misrepresentation article ranks in the tool's top 5 for "misrepresentation merchant center".

**Copy:** affiliate-network channel pages (Awin, Rakuten, CJ, Impact, Partnerize), an "alternative to the free Shopify Google app" page, and vertical "who we serve" pages.

### GoDataFeed

**Profile.** The most aggressive programmatic SEO in the set:
- **1,607 `/disapproval/` pages** across 9 channels (Amazon, eBay, Google, Meta, Microsoft, Pinterest, Snapchat, TikTok, Walmart), plus a `/decoder` and `/decoder-channel/*`. The pages are thin and templated: four short sections ("what it means", "why", "how to fix", "pitfalls") and a demo CTA.
- **53 integrations**, including chatgpt, perplexity, microsoft-copilot and google-ai-overviews.
- **33 feature pages**, 20 guides and 16 webinars.
- **23 `/reviews/*` pages**, one per customer review.
- **Persona pages** under `/customers/` by job role.
- **Agency partner pages.**

Free tools:
- `/feed-scorecard`, a 26-criterion self-assessment that scores a feed 0 to 100 per channel, ungated, with an upsell to an audit.
- `/feed-xray`, an in-browser feed analyser.
- `/true-margin`, a calculator for net proceeds and break-even ROAS per channel, with a bulk CSV mode gated by email.

It also has a "Feed Forensics" issue series of PDFs (variant grouping errors, title structure, disapproved-product gaps, custom-label gaps) built on its own audit data, for example "1 in 5 apparel listings has an active disapproval". It has `/managed-feed-services` and a white-label agency offer, and ranks in the top 5 for "managed feed management service" and "white label feed management".

**Copy:** a calculator, a scorecard, data-led issue series and per-review pages. **Do not** copy the 1,600 thin error pages. Trajekt's deeper 55-page library is the better model, extended selectively.

### Simprosys

**Profile.** A Shopify and Woo app vendor (72 URLs). It has platform landing pages (Shopify, Woo, Wix, Ecwid, Shopline), a `/simprotips/` blog of about 50 posts focused on Google and Microsoft Ads tactics, a `/customer-reviews` page and a BrightonSEO sponsorship post.

**Copy:** little. Its trust comes from app-store reviews. Trajekt already has `/vs/simprosys`.

### Productsup

**Profile.** An enterprise content engine:
- **122 glossary terms**, each on its own URL (`/glossary/term/*`), plus 75 in German.
- **51 guides and reports:** commerce trends reports for 2024, 2025 and 2026, "The AI invisibility trap", "State of smart commerce", a Constellation Research market overview, a feed-management RFP checklist and an agency value sheet.
- **86 webinars, 46 events and 68 media/press pages.**
- **43 featured-integration pages:** Awin, ChatGPT, Perplexity, Gemini, Copilot, Kelkoo, Idealo, Google local inventory ads, Manufacturer Center and others.
- **32 named customer stories,** including AutoScout24 and N Brown.
- **7 industry pages,** including automotive.
- **Leadership pages** for named executives.

It appears repeatedly in SERPs for Awin, ChatGPT, Perplexity, Idealo, Channable alternative and Feedonomics alternative. That presence comes mainly from its integration and compare pages.

**Copy:** per-term glossary URLs, an RFP checklist, and AI-channel integration pages (Copilot, Gemini).

### Feedoptimise (UK)

**Profile.** 89 URLs:
- **Integration pages** by source, feed, agentic-commerce/openai-chatgpt, google-shopping-css and web-crawling.
- **Product feature pages:** A/B testing, AI feed agent, image editor.
- **A managed-service solution page.**
- **A practical, AI-forward blog of 51 posts:** an MCP server for Claude/ChatGPT, UCP prep, a vehicle ads feed guide for Google, Meta and TikTok, a misrepresentation suspension post, Meta match rate, weather-driven labels, and statistically significant feed A/B testing.

It also operates a CSS. It is a small site, but it covers Trajekt's AI and vehicle topics directly.

**Copy:** a UCP/Gemini explainer, a CSS explainer, and feed A/B testing methodology.

### Intelligent Reach (UK, now Athos Commerce)

**Profile.** Acquired by Searchspring in April 2024. Searchspring merged with Klevu to form Athos Commerce in January 2025, and the site now announces "Meet AthosCommerce.com – our new home online".

Its sitemap is large but legacy:
- **235 `/platform/our-partners/*` partner pages.**
- **75 guides,** including "best 14 UK marketplaces", "selling auto parts and accessories online", "Google Shopping CSS" and local inventory ads.
- **19 `/how-to-sell-on/*` marketplace guides.**
- **21 success stories,** with UK fashion clients such as PrettyLittleThing.
- **40 ebooks and 36 webinars.**
- **A free feed audit page,** which ranks in the top 5 for "free product feed audit".

**Opportunity:** UK mid-market customers of a brand being folded into a US platform are a natural "Intelligent Reach alternative" audience. Trajekt has no `/vs/intelligent-reach`.

### Lengow

**Profile.** French marketplace-first vendor:
- **119 integration pages per language** (`/integrations/awin` and `/integrations/google-vehicle-ads` both rank).
- **281 "get-to-know-more" explainers,** including "what is an EAN barcode", "ChatGPT product feed", "how to get ready for ChatGPT ads in Europe" and "looking for a Channable alternative".
- **145 resources:** "sell on X" marketplace guides, case studies and "marketplace horror stories".
- **NetRivals price-intelligence pages.**

**Copy:** integration pages for vehicle ads, and "how to get ready for ChatGPT ads in Europe/UK".

### Mergado (CZ)

**Profile.** Mostly Czech. In English it has:
- **103 `/agencies/*` partner pages.** This is a certified-specialist directory that creates reciprocal links.
- **`/mergado-vs-channable`, `/mergado-vs-lengow` and `/mergado-vs-channable-vs-lengow`.** Three-way comparisons.
- **An academy with certification courses** and `/mergado-mcp`, an MCP server for AI agents.
- **A Mergado TV video library.**

**Copy:** a certified agency or specialist directory, three-way comparisons, and an MCP page if Trajekt exposes one.

### UK automotive feed and vehicle-ads providers (verified)

- **Google's own list.** Google's "Vehicle Feed Service Provider" list (support.google.com/google-ads/answer/15531232) names **11 UK/GB providers**: AdFeeder, 67 Degrees, ATG, Auto Social Ltd, Autoweb, Haswent, Bluesky Interactive, We Advertise Any Car, Localise, ClickDealer and D2C Media. **Trajekt is not listed.**
  - Becoming a provider requires a Merchant Center Advanced account, contact with Google, and at least five dealer sub-accounts passing the Vehicle Ads data quality review (support.google.com/merchants/answer/15534850).
- **Spidersnet** (dealer websites and marketing). It has a Google Vehicle Ads service page and three GVA posts. One of them, "Google Vehicle Ads: what UK dealers are actually getting back" (10 Aug 2026), reports about £9 per enquiry, about 17p clicks and about 200 enquiries per dealer a year, plus a named North Star Sussex result (750 enquiries from £5,650). It is the closest model for a Trajekt UK vehicle-ads benchmark. Spidersnet is #4 in the tool for "car dealer vehicle feed facebook and google ads uk".
- **Keyloop** (DMS). Its `/meta-auto-inventory-ads` page is #1 for "meta automotive inventory ads uk" in the tool. It uses SFTP hourly feeds and claims about £5 cost per lead and £40 cost per sale (vendor claims).
- **LOCALiQ Motors (UK).** A managed Facebook AIA service bundled with Exchange and Mart ("Smart Auto Stock Ads"). It shows Google Partner, Meta Business Partner and Microsoft Advertising Partner badges, three automotive case studies with figures (2.07% CTR, 1,152 leads) and an awards carousel. It does not appear to offer Google Vehicle Ads.
- **Car Dealer 5 + Auto Social.** A Google Vehicle Ads self-service or managed offer, exclusive to Car Dealer 5 DMS users. It ranks #3 for "google vehicle ads uk".
- **Also present:** iVendi (GVA news post ranks), Clickthrough Marketing ("Google vehicle ads UK: where are they now"), Impression ("motors feed automation" case), Car Dealer Magazine (news coverage that ranks #2 for "google vehicle ads uk") and Driftrock.
- **Not verified:** Auto Trader does not visibly offer a dealer stock feed to Meta or Google ads. Its Facebook Marketplace page is consumer-facing.

### URL inventory by content type (rough regex counts, all languages)

| Site | Total | Integrations / channels / platforms | Compare / alternatives | Glossary | Error pages | Case studies | Webinars | Academy | Reports / ebooks | Industry |
|---|---|---|---|---|---|---|---|---|---|---|
| Shoptimised | 76 | 0 | 0 | 0 | 0 | 8 | 0 | 0 | ~6 data posts | 0 |
| DataFeedWatch | 666 | 15 | 7 pages + blog | 0 (24 academy) | 1 big post + GVA errors post | 22 | 1 | 24 | 12 + 1 report | ~18 blog |
| Feedonomics | 236 | 35 | 12 | 0 | 0 | 23 | 6 | 0 | 10 | 9 |
| GoDataFeed | 2,582 | 53 | ~3 | 1 | **1,607** + decoder | 17 | 16 | 1 | ~20 guides | 2 + personas |
| Simprosys | 72 | 5 platform | 0 | 0 | 1 | 0 (reviews page) | 0 | 0 | 0 | 0 |
| Productsup | 1,527 | 43 | ~6 | **122 + 75 DE** | 0 | 32 + 26 DE | 86 + 48 DE | 0 | 51 | 7 |
| Feedoptimise | 89 | 18 | 0 | 0 | 2 blog | 0 | 0 | 0 | 0 | 0 |
| Intelligent Reach | 2,592 | 235 partners | 0 | 0 | 2 blog | 21 | 36 | 0 | 40 ebooks | some |
| Lengow | 2,448 | 119 × 5 languages | ~12 blog | 0 | 0 | ~50 | 15 | 0 | ~30 | some |
| Mergado | 4,356 | 10 platforms | 3 | 0 | 0 | n/a | some | courses | n/a | 0 |
| Channable | ~2,500 | channel pages (partial read) | blog posts | 0 | 1 blog post | 100+ | n/a | 0 | benchmark + audit | 2 |
| **Trajekt** | **244** | ~45 channel + platform + DMS | **8 vs** | 1 page | **55** (29 GMC + 26 Meta) | **0** | 0 | 0 | 0 | 4 |

None of the competitors has free calculators except GoDataFeed (`/true-margin`). Free self-assessment tools exist only at GoDataFeed (scorecard, X-Ray) and Channable (AI search audit).

---

## (b) SERP table

"Top 5" means the first five distinct domains the US search API returned (not Google UK). "Trajekt GSC" is the 3-month average UK Google position from `gsc-queries-3m.psv` for that query or the closest variant. A dash means no impressions in the export. UK volume comes from Keyword Planner ranges.

| # | Query | Top 5 domains (search tool) | Trajekt in tool? | Trajekt GSC avg pos (closest query) | UK vol |
|---|---|---|---|---|---|
| 1 | product feed management uk | vml.com, capterra.co.uk, softwareadvice.co.uk, getapp.co.uk, old.rithum.com | No | "product feed management" 50.1 (360 impr.) | 10–100 |
| 2 | google shopping feed management agency uk | visionary-marketing.co.uk, seoworks.co.uk, onefeed.co.uk, opace.agency, assertive-media.co.uk | No | "google shopping feed management" 41.0 | 10–100 |
| 3 | managed feed management service | godatafeed.com, cloud.google.com (irrelevant), productsup.com, datafeedwatch.com, vml.com | No | – | n/a |
| 4 | feed management software | All livestock/dairy software (agproud, vas.com, capterra, sourceforge, lactanet) | No | 32.8 | 10–100 |
| 5 | awin product feed | help.awin.com, commercemarketplace.adobe.com (Plumrocket), help.shopwired.co.uk, Awin PDF (document360), pricefy.io; then feedonomics, shoppingfeeder, productsup, lengow | No | **9.7** ("awin product feeds" 8.1) | 10–100 |
| 6 | meta automotive inventory ads uk | keyloop.com, localiq.co.uk, developers.facebook.com, support.google.com, warc.com | No | "meta automotive inventory ads" **13.9** | 10–100 |
| 7 | google vehicle ads uk | support.google.com, cardealermagazine.co.uk, cardealer5.co.uk, ivendi.com, clickthrough-marketing.com; spidersnet #7 | No | 38.9 ("vehicle ads" 18.3) | 10–100 (GVA 100–1k) |
| 8 | chatgpt product feed | developers.openai.com, gauravtiwari.org, apps.shopify.com, linkedin.com, learn.chatgpt.com; lengow, godatafeed, productsup lower | No | 37.8 | 10–100 |
| 9 | perplexity product feed (merchants) | shopify.com, bigcommerce.com, help.godatafeed.com, productsup.com, datafeedwatch.com | No | **14.2** | 10–100 |
| 10 | merchant center suspended (how to fix) | support.google.com, searchengineland.com, help.shopify.com, community.shopify.com | No | – | 10–100 |
| 11 | misrepresentation merchant center | support.google.com, community.shopify.com, seroundtable.com, fiverr.com, feedonomics.com | No | – | 10–100 |
| 12 | shopify google shopping feed | shopify.com, apps.shopify.com, help.shopify.com, help.awin.com | No | "shopify product feed" 58.6 | n/a |
| 13 | woocommerce product feed (google shopping) | woocommerce.com, wordpress.org, ionos.com | No | – | n/a |
| 14 | best product feed management tools 2026 | slashdot.org, lilachbullock.com, pricefy.io, sourceforge.net, cropink.com; channable, omr, marpipe, productsup next | No | "product feed management tools" 22.7 | n/a |
| 15 | datafeedwatch alternative | cbinsights.com, alternativeto.net, capterra (×9 locales), getapp, g2.com | No | "datafeedwatch competitors" 39.1 | 10–100 |
| 16 | channable alternative | capterra.com, softwareadvice.com, g2.com, cbinsights.com, productsup.com; lengow, pricefy, feedonomics, adnabu | No | "channable competitors" 27.9; "alternatives" 64.5 | 10–100 |
| 17 | shoptimised alternative | capterra.com, getapp.co.uk, sourceforge.net, debutify.com (wrong product), g2.com | No | "shoptimised" 27.8 (105 impr.) | n/a |
| 18 | feedonomics alternative | capterra.com, **channable.com**, g2.com, gartner.com, cbinsights.com; productsup, wiserreview, marpipe | No | **19.7** | n/a |
| 19 | google shopping css partner uk | support.google.com, developers.google.com, google.ch, blog.google, apps.shopify.com; channable, feedoptimise, awin, visionary next | No | – | n/a |
| 20 | car dealer vehicle feed for facebook and google ads uk | support.google.com, cardealer5.co.uk, developers.facebook.com, spidersnet.co.uk, clickdealer.co.uk; impressiondigital, localiq | No | "dealer stock feed advertising" 43.5 | n/a |
| 21 | affiliate product feed management awin optimisation | feedonomics.com, help.awin.com, wiki.awin.com, shoppingfeeder.com, wisepim.com | No | "optimize awin product data feed" 18.7 | 10–100 |
| 22 | product feed optimisation | business.pinterest.com, g2.com (Feedoptimise), developers.google.com, community.shopify.com, pimcore.com; channable, intelligentreach, bidnamic | No | 66.3 | n/a |
| 23 | free product feed audit google shopping | apps.shopify.com, linkedin.com, feedonomics.com, godatafeed.com, prisync.com; intelligentreach next | No | – | n/a |
| 24 | google merchant center errors list | support.google.com, developers.google.com, storegrowers.com, webtoffee.com, **datafeedwatch.com** | No | – | (GMC 1k–10k) |
| 25 | meta catalogue errors | developers.facebook.com, community.shopify.com, apps.shopify.com, wordpress.org, help.godatafeed.com | No | – | n/a |
| 26 | tiktok shop product feed uk | supplychain.amazon.co.uk, business.tiktokshop.com, bigcommerce.co.uk, newsroom.tiktok.com, aftership.com; productsup | No | "tiktok shop feed management" 20.1 | n/a |
| 27 | google shopping benchmarks by industry | wordstream.com, searchenginejournal.com, emarketer.com, storegrowers.com, expertbeacon.com; **channable.com benchmark** next | No | – | n/a |
| 28 | white label feed management for agencies | godatafeed.com, feedonomics.com, juicer.io, productsup.com, clickup.com | No | – | n/a |
| 29 | google ai mode shopping feed | shopify.com, bigcommerce.com, community.shopify.com, datafeedwatch.com, support.google.com; channable, productsup | No | – | n/a |
| 30 | custom labels google shopping | support.google.com, apps.shopify.com, godatafeed.com, seerinteractive.com, datafeedwatch.com | No | – | n/a |
| 31 | google vehicle ads errors | support.google.com, developers.google.com, **datafeedwatch.com** (only third party) | No | – | n/a |
| 32 | agentic commerce protocol product feed | developers.openai.com, docs.stripe.com, forrester.com, dev.to, klarna.com | No | – | "agentic commerce" 1k–10k |
| 33 | auto parts feed (fitment) | feedonomics.com, scubemarketing.com, productsup.com, hedgescompany.com, promodo.com | No | – | n/a |
| 34 | feed software vs managed service | datafeedwatch.com, godatafeed.com, feedonomics.com, productsup.com, directiveconsulting.com | No | – | n/a |
| 35 | idealo product feed uk | productsup.com, apps.shopify.com, datafeedwatch.com, sites.google.com, store.shopware.com | No | 26.6 | n/a |
| 36 | dms vehicle feed (keyloop/motordesk) | keyloop.com, support.google.com, improvado.io, buyerbridge.com, developers.google.com | No | "automotive feed management" **10.8** | n/a |
| 37 | google product category taxonomy | support.google.com, developers.facebook.com, webappick.com, feedonomics.com, webtoffee.com | No | – | n/a |
| 38 | gtin checker free | gitea.com, workspace.google.com, gs1.org, a pages.dev tool, npmjs.com | No | – | **100–1k** |
| 39 | Brand: trajekt / trajekt.co.uk | Ferry sites + endole.co.uk (Trajekt Digital Ltd) | No | "trajekt" **9.0** (brand not #1) | – |

**SERP read-out**

1. **Review aggregators own every "X alternative" query.** Capterra, G2, GetApp, Software Advice and SourceForge take the top slots, and they also take "product feed management uk". Vendor pages that break through are written as multi-option roundups: Channable's "5 top Feedonomics alternatives" and Productsup's compare pages. Trajekt's vs pages sit at positions 20 to 65.
2. **Official documentation dominates technical queries.** Google, Meta, OpenAI, Awin and Stripe docs lead for errors, suspensions, vehicle ads, ChatGPT feeds and ACP. Third parties win only where they add a list or a fix library (DataFeedWatch's "40 errors", its GVA errors post) or a vendor-neutral explainer (Search Engine Land, SER).
3. **Automotive SERPs are a UK trade-press plus dealer-supplier space.** Keyloop, LOCALiQ, Car Dealer 5, Spidersnet, iVendi and Car Dealer Magazine own them. Feed SaaS vendors barely appear, apart from DataFeedWatch's errors post and Lengow's GVA integration. Trajekt's GSC positions are already its best here (10.8 to 13.9), which is the clearest winnable cluster.
4. **Awin SERPs are Awin's own help plus plugins.** Trajekt is already page 1 (8 to 10). Few feed vendors invest here.
5. **"Feed management software" without "product" is a livestock query.** Keep "product" in titles.

---

## (c) Ranked gap list

Fit is scored against Trajekt's managed, human-fronted, automotive-first, Awin and AI-shopping positioning. "Evidence it ranks" is what I could observe. Nothing here confirms Google UK positions for competitors.

| Rank | Gap (topic / page type) | Competitors that have it | Evidence it ranks or works | Fit | Recommended Trajekt page(s) |
|---|---|---|---|---|---|
| 1 | **Google Vehicle Ads error library** (mileage mismatch at 3% tolerance, invalid shop code, pending data-quality review, duplicate VIN/ID, price out of expected range, image/URL instability, generic landing page, ship-to-store) | DataFeedWatch (one post, "6 common vehicle ads errors"); Google help only | DataFeedWatch is the only non-Google result for "google vehicle ads errors". Google added a vehicle data-quality account issue in April 2026, so demand is rising. | **High** | `/merchant-center-errors/vehicle-*` (8–10 pages) plus a hub "Google Vehicle Ads errors: UK fix guide". Mirror the 7 existing Meta vehicle error pages. |
| 2 | **Listing on Google's Vehicle Feed Service Provider list** (trust and referral, not content) | 11 UK providers incl. AdFeeder, ClickDealer, Auto Social, 67 Degrees | Google sends dealers to "contact one of the existing providers". The list ranks for provider queries. | **High** | Apply once 5 dealer sub-accounts pass review (MC Advanced account, contact Google). Then add "Google Vehicle Feed Service Provider" to `/google-vehicle-ads-feed` and `/for-automotive`. |
| 3 | **Original UK vehicle-ads benchmark** (cost per enquiry, CPC, CTR: Google vs Meta vs Microsoft, by price band and region) | Spidersnet (one post, ~£9 per enquiry, ~17p per click); Keyloop and LOCALiQ (vendor claims) | No independent UK dataset exists. Car Dealer Magazine covers GVA and ranks #2. | **High** (GEO and digital PR) | `/research/uk-vehicle-ads-benchmark-2027`, ungated, with n, dates and a methodology block. Pitch to Car Dealer Magazine and AM Online. Refresh quarterly. |
| 4 | **Case studies with numbers** | Shoptimised 8 (£ in the slug); DataFeedWatch 22; Feedonomics 23; Channable 100+; Productsup 32; LOCALiQ 3 automotive | Shoptimised's case URLs are its main proof asset. A Feedonomics auto-parts case ranks on casestudies.com. | **High** | `/case-studies` hub plus 3 starter cases: one dealer (Meta AIA or GVA enquiries and cost), one Awin advertiser (products live, feed-health fix), one AI-shopping or Shopify merchant. Named, or anonymised with a method note. |
| 5 | **Review-platform presence** (Capterra UK, GetApp, Software Advice, G2) | DataFeedWatch (G2 740+), Shoptimised, Feedoptimise, GoDataFeed, Productsup | Aggregators hold the top 5 for every "X alternative" query and for "product feed management uk". | **High** | Claim free Gartner Digital Markets and G2 listings. Seed 10+ genuine reviews. Then add a `/reviews` page (GoDataFeed model). |
| 6 | **"Best X" roundups** (not one-to-one vs pages) | Channable "feedonomics-alternatives" (#2 in the tool); pricefy, marpipe and productsup listicles; Mergado three-way pages | Roundups outrank vs pages (Trajekt vs pages at 20–65 in GSC). | **High–Med** | Blog: "Best product feed management services UK (2027)", "Feedonomics / Channable / DataFeedWatch alternatives for UK brands", "Best vehicle feed providers for UK dealers", "Best Awin feed tools". Be honest and include the competitors' genuine strengths. |
| 7 | **Awin depth: errors, feed health, CSS-through-Awin, Shopify plugin vs feed tool** | Nobody beyond Feedonomics, Productsup and Lengow integration pages; DataFeedWatch's single Awin post | Trajekt already sits at 8–10 for Awin queries. Awin's own help leads. Awin runs a CSS (awin.com news ranks for "google shopping css"). | **High** | `/awin-feed-errors` (feed-health statuses, mandatory fields, delimiter/BOM issues), `/blog/awin-shopify-plugin-vs-feed-tool`, `/blog/google-css-through-awin`, `/awin-vs-rakuten-vs-impact-feed-specs`. |
| 8 | **Vertical: auto parts / aftermarket (fitment, ktype, eBay Motors compatibility)** | Feedonomics (auto-parts page, ACES/PIES post, Euro Car Parts case); Intelligent Reach (auto parts guides); Productsup automotive | Feedonomics ranks #1 for auto-parts fitment feed queries. No UK-specific content (ktype, MOT-era vehicle data). | **High–Med** | `/for-auto-parts` plus `/blog/google-shopping-car-parts-uk-fitment`. A natural extension of "automotive-first". |
| 9 | **Free tools that create links and leads** (feed scorecard, break-even ROAS/POAS calculator, AI-shopping readiness checker, vehicle feed validator) | GoDataFeed (scorecard, X-Ray, true-margin); Channable (AI product search audit); Shoptimised (health check) | GoDataFeed and Feedonomics audit pages rank top 5 for "free product feed audit". | **High** (vehicle validator, AI readiness); **Med** (ROAS calculator) | `/vehicle-feed-checker` (paste a feed URL or CSV, validate against Google and Meta vehicle specs; unique), `/ai-shopping-readiness-checker` (ACP/OpenAI and Perplexity required fields), `/break-even-roas-calculator`. |
| 10 | **Original UK feed-health or AI-readiness data** (digital PR) | DataFeedWatch Feed Marketing Report (15k stores); Feedonomics Feedprint; Productsup trends reports; GoDataFeed Feed Forensics series; Channable benchmark | WordStream's 2019 numbers still dominate benchmark SERPs: the data gap is open. Channable's benchmark surfaces. | **High–Med** | `/research/state-of-uk-product-feeds-2027` (aggregate anonymised audit, decoder and GTIN-checker data: % disapproved by error type, GTIN validity by vertical). Also an "AI shopping readiness of the top 500 UK retailers" study from public product pages and schema. State n and limits. |
| 11 | **Multichannel error coverage beyond GMC and Meta** (Microsoft Merchant Center, TikTok Shop, Pinterest) | GoDataFeed (1,607 thin pages over 9 channels); Lengow; DataFeedWatch posts | GoDataFeed and help pages show up for Meta/TikTok error queries. Thin pages do not obviously rank. | **Med** | 8–12 Microsoft Merchant Center error pages (Trajekt has Microsoft Vehicle Ads), 8–10 TikTok Shop listing errors. Keep the depth standard of the GMC library. |
| 12 | **More vs / alternative pages** | Feedonomics 12; DataFeedWatch 6; Mergado three-way | GSC: "feedonomics alternative" 19.7 and "channable competitors" 27.9, so they rank but are not top 10 yet. | **Med** | `/vs/godatafeed`, `/vs/productsup`, `/vs/intelligent-reach` (UK customers unsettled by the Athos rebrand), `/vs/lengow`, `/vs/shopify-google-youtube-app` (Feedonomics has the equivalent), `/vs/spidersnet` or `/vs/localiq-motors` (automotive managed rivals; weigh partner sensitivity). |
| 13 | **Per-term glossary URLs** (GEO definitional answers) | Productsup 122 terms; DataFeedWatch academy 24 | Productsup glossary pages appear for "product feed management uk" and "feed management". | **Med** | Split the top 20–30 terms out of `/product-feed-glossary` into `/glossary/<term>`: item_group_id, gtin, custom labels, supplemental feed, VIN/vehicle ID, state_of_vehicle, ACP, CSS, feed rules. Keep the A–Z hub. |
| 14 | **Google CSS explainer and offer** | Shoptimised (CSS Premium Partner, 4 CSSs, 20% CPC claim); Channable CSS; Feedoptimise CSS; DataFeedWatch css-offer; Awin CSS | Channable, Feedoptimise, Awin and Visionary rank for "google shopping css partner uk". | **Med** | `/google-css-uk`: what a CSS is, UK availability, the honest saving range, and how Trajekt works with a CSS partner. Do not claim to be a CSS. |
| 15 | **AI-channel integration pages not yet covered** (Microsoft Copilot shopping, Gemini / Google UCP, Klarna APP) | GoDataFeed (copilot, google-ai-overviews); Productsup (gemini, copilot); Feedoptimise (UCP post) | GSC shows "copilot shopping feed management" impressions (pos 61). | **Med–High** | `/copilot-shopping-feed`, `/blog/universal-commerce-protocol-ucp-explained` (pairs with the existing ACP explainer). |
| 16 | **Checklists and RFP templates** (gated or ungated) | Productsup "feed management RFP checklist", "agency value sheet"; DataFeedWatch "select best feed tool" checklist; GoDataFeed cheat sheets | Lead-gen rather than ranking. Useful for managed-service buyers. | **Med** | `/managed-feed-provider-checklist` (questions to ask any feed agency), `/vehicle-ads-launch-checklist-uk`. |
| 17 | **Seasonal data posts** (Black Friday, Q4 budget, January sales) | Shoptimised (forecast, December budget, Halloween, "Fake Friday") | Newsy and timely. No ranking evidence seen. | **Med** | A quarterly "UK Shopping and vehicle-ads pulse" post from managed accounts. Name the author. |
| 18 | **Vertical pages beyond cars and leisure** (vans/LCV, motorcycles, marine, plant) | Feedonomics (vehicles, real estate, jobs); Productsup 7 industries | Shoptimised's Marine Super Store case suggests marine demand. | **Med–Low** | `/for-van-dealers`, `/for-motorcycle-dealers` (Meta AIA and GVA cover these), `/for-marine-dealers` only if there are clients. |
| 19 | **Webinars / academy / video** | Productsup 86; Intelligent Reach 36; GoDataFeed 16; DataFeedWatch academy; Mergado certification | Low organic value, but good for conversions and YouTube. | **Low–Med** | Short recorded "feed clinics" (vehicle feed teardown, Awin feed teardown) with full transcripts on the related pages. |
| 20 | **Local inventory ads** | Feedonomics (Google and Microsoft LIA channels); Productsup guide; Intelligent Reach; Lengow | Google docs dominate. Vendors appear lower. | **Low–Med** | One `/local-inventory-ads-feed` page for UK multi-store retailers. |
| 21 | **Partner / agency directories, "how to sell on X" marketplace guides, persona pages** | Mergado 103 agencies; Intelligent Reach 235 partners and 19 marketplace guides; GoDataFeed personas | Mostly reciprocal-link and long-tail plays. | **Low** | Defer. Revisit an agency-partner directory once white-label partners exist. |

---

## (d) Trust / E-E-A-T and conversion devices Trajekt lacks

Checked against the site source in this worktree.

**Trajekt already has:**
- A named founder byline (Gav Lowther) on the about page, guides and the help centre.
- Transparent GBP pricing (£19, £49 and £99 a month, 90 days free).
- A free feed audit.
- Free tools: GTIN checker, title checker and error decoder.
- Deep error libraries.
- llms.txt and llms-full.txt.
- Organisation schema.

**Gaps, in priority order:**

1. **Zero third-party reviews.** There is no G2, Capterra, Trustpilot, Reviews.io or Google Business Profile rating. Competitor benchmarks: DataFeedWatch G2 4.7 (740+ reviews), GoDataFeed's per-review pages, Simprosys's reviews page and Shoptimised on Reviews.io. This is also the main blocker for every "alternative" SERP.
2. **Zero case studies or results with numbers.** Every rival has them. Shoptimised puts £ figures in URLs and LOCALiQ shows dealer CTR and lead counts.
3. **No partner credentials.** Missing:
   - Google's Vehicle Feed Service Provider list (11 UK firms are on it).
   - Google Partner, Meta Business Partner and Microsoft Advertising Partner badges (LOCALiQ shows all three).
   - Google CSS partnership (Shoptimised: Premium Partner).
   - An Awin technology or partner directory listing (not verified whether Awin has one; worth asking).
   - A Shopify App Store listing with reviews.
   - "Shopify Partner" appears only in an FAQ saying no Partner account is needed.
4. **No client logos and no scale numbers.** Rivals show 1,500 to 18,500 brands, £500m incremental revenue and 153m SKUs. Trajekt (founded 2025) should publish honest operational numbers: dealers live, vehicles synced per day, feeds run per day, SKUs processed. Render them server-side, because Shoptimised's JavaScript counters show "0+" to crawlers.
5. **No awards or press.** Shoptimised posts its UK Search Awards and Northern Digital Awards wins. Automotive-specific options: the Car Dealer Power supplier awards (rated by dealers), and AM Online or Car Dealer Magazine coverage of the vehicle-ads benchmark.
6. **No original research.** See gaps 3 and 10. This is the main GEO citation lever: Spidersnet's single UK GVA data post is currently the only UK dealer dataset.
7. **Thin team / E-E-A-T.** There is only one named person.
   - There is no team page and no LinkedIn `sameAs` for the founder.
   - The Organisation schema has no `legalName` or Companies House number. The search tool surfaced "Trajekt Digital Ltd" (Northallerton) with a confusing Active/Dissolved related-company record, and the brand name collides with "ferry" in Slavic languages.
   - Add `legalName`, `identifier` (company number), `sameAs` (LinkedIn, Companies House, G2/Capterra once live) and `founder` (Person with `sameAs`) so search engines and LLMs can resolve the entity.
8. **No public security / sub-processor / DPA page.** GoDataFeed has `/compliance/security`, `/gdpr` and `/sub-processors`. Channable has `/data-security` and a bug bounty. Dealer groups and agencies ask for these in procurement. Trajekt only has `/help/security-api-credentials`.
9. **No human-readable "facts for AI" page.** Shoptimised's `/ai-information/` packages services, pricing, proof points and terminology for assistants. Trajekt's llms.txt covers machines. A visible `/about/facts` page with the same content (and real proof points once they exist) helps both people and models.
10. **Audit offer could carry more incentive and proof.** Feedonomics adds a gift card and runs per-event audit landing pages. GoDataFeed pairs a self-serve scorecard with the audit. Trajekt's audit page would convert better with a sample audit excerpt, a turnaround SLA and a named reviewer.

---

## Original-data pieces worth modelling (GEO / digital PR)

| Piece | Owner | Data / sample | Gated | Notes for Trajekt |
|---|---|---|---|---|
| Feed Marketing Report | DataFeedWatch | ~15,000 stores' feeds (2022) | Yes, plus an infographic | Stats still quoted (Shopify 5.47% disapproved). Shows how long a feed dataset keeps getting cited. |
| Product Feedprint™ Benchmark | Feedonomics | Customer data, n not stated | Unclear | Coined metric ("Feedprint"). A named metric is an easy citation hook, but it is weak without n. |
| Google Ads performance benchmark (EU/EEA ecommerce) | Channable | CPC, CTR, CVR, CPA, ROAS from platform data | Free | Surfaces in benchmark SERPs. A UK-only equivalent does not exist. |
| Commerce trends reports 2024–2026; "AI invisibility trap"; "State of smart commerce" | Productsup | Surveys | Gated | Annual cadence, built for press. |
| Feed Forensics issues 01–04 | GoDataFeed | Catalog audit data 2024–25, n not stated | Ungated PDF | Small, repeatable, single-finding issues ("1 in 5 apparel listings disapproved"). Easy for Trajekt to copy using audit data. |
| Black Friday forecast; "untold truth about Black Friday"; PMax adoption results | Shoptimised | "Thousands of campaigns", no methodology | Ungated | Timely, but no author or method. Trajekt can win on transparency. |
| "Google Vehicle Ads: what UK dealers are actually getting back" | Spidersnet | Its dealer clients, 12 months; ~£9 per enquiry, ~17p per click | Ungated | **Direct model** for a Trajekt UK vehicle-ads benchmark (Google vs Meta vs Microsoft, with n). |
| Shopping benchmarks | WordStream / LocaliQ | 2019 per-industry tables | Ungated | Still the most-cited source despite its age. Shows the demand for fresh UK numbers. |

**Bottom line.** Trajekt already matches or beats rivals on programmatic coverage. It has more DMS, vehicle and AI-channel pages than any competitor, and deeper error pages than GoDataFeed's thin ones. Its gaps are in **proof and authority** (reviews, case studies, partner listings, original data) and in a handful of **uncontested automotive, Awin and AI topics**:
- the Google Vehicle Ads error library
- a vehicle feed validator
- the UK vehicle-ads benchmark
- auto-parts fitment
- Awin feed errors
- Copilot and UCP

The automotive cluster is where Trajekt's GSC positions are already best (10–14), so it is the fastest route to page one.
