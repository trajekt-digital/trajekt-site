"""Unsourced or out-of-date claims on product and landing pages (Dec 2026 claims review).

Same shape as FIX in corrections.py: each entry is (old, new) on the built HTML of that page,
applied in order. Every number kept or added comes from a primary source or from the researched
rewrites in _build/blog/*.json (source noted in the comment above each group). Where no source
exists, the claim is replaced with a qualitative statement or a Trajekt spec stated on /pricing.
"""

CLAIMS = {
    # ------------------------------------------------------------------------------------------
    # Microsoft Shopping. Sources: StatCounter UK search share Nov 2026 (all devices 7.01%,
    # desktop 20.83%); Microsoft Learn: minimum bid (GBP 0.01 shopping tab), 30-day offer expiry,
    # Google import, Performance Max in all markets. See _build/blog/microsoft-shopping-overlooked.json.
    # Removed: 56M UK users, 40% over GBP 75K, 15% / 15-30% lower CPCs (no primary source).
    # ------------------------------------------------------------------------------------------
    "microsoft-shopping-feed.html": [
        ("Microsoft Shopping reaches a distinctly different, higher-value demographic than Google.",
         "Bing handled 20.83% of UK desktop searches in November 2026, according to StatCounter, and approved products can appear free in the Bing shopping tab."),
        ("</svg> 56M UK monthly Bing users</span>",
         "</svg> 20.83% of UK desktop search</span>"),
        ("</svg> Lower CPCs than Google Shopping</span>",
         "</svg> UK minimum Shopping bid of £0.01</span>"),
        ('<span class="hi">56M</span></div><div class="stat-lbl">monthly UK users across Bing and Microsoft properties</div>',
         '<span class="hi">7.01%</span></div><div class="stat-lbl">Bing share of UK search across all devices, November 2026 (StatCounter)</div>'),
        ('<span class="hi">40%</span></div><div class="stat-lbl">of Bing UK audience has household income over £75K</div>',
         '<span class="hi">20.83%</span></div><div class="stat-lbl">Bing share of UK desktop search, November 2026 (StatCounter)</div>'),
        ('<span class="hi">15%</span></div><div class="stat-lbl">typical CPC reduction on Microsoft vs Google Shopping</div>',
         '<span class="hi">30 days</span></div><div class="stat-lbl">before Microsoft expires an offer that is not refreshed</div>'),
        ("The key difference is the audience, Microsoft reaches users who don't use Google, often with higher household income.",
         "The key difference is reach: Bing took 20.83% of UK desktop searches in November 2026, according to StatCounter, and Google Shopping ads do not appear there."),
        ("Microsoft UK audience skews toward professionals aged 35+ with higher household income. About 40% earn over £75K annually. CPCs are typically 15-30% lower than Google Shopping.",
         "Bing's UK audience leans towards desktop: StatCounter puts Bing at 7.01% of UK searches across all devices in November 2026, but 20.83% on desktop. Click prices are set by auction and depend on your category and competitors, and there is no published UK benchmark comparing them with Google, so judge them on your own data."),
        ("Yes, especially for higher-value products. The lower CPC and higher-income audience often delivers better ROI than Google for certain product categories. Free listings provide additional value with no extra cost.",
         "For most UK retailers already running Google Shopping well, yes. The extra cost is low: free listings in the Bing shopping tab, a UK minimum bid of £0.01 and an import that reuses your Google data. The limit is scale, since Bing holds about 7% of UK search across devices, so treat it as an addition to Google rather than a replacement."),
    ],
    # ------------------------------------------------------------------------------------------
    # Microsoft vehicle ads. Sources: Microsoft Learn "Use automotive ads to showcase your models
    # and inventory" (hlp_ba_conc_feeds_autos: Search campaign + placeholder RSA, not available in
    # Shopping campaigns, available globally in English, serves in Search and Audience placements,
    # no keywords required, feed reusable for dynamic remarketing) and "Automotive listing inventory
    # ads' dynamic data feeds" (hlp_ba_conc_feedsattributes_autos: CSV/TSV/XLSX/ZIP, required
    # attributes, image rules 640x360 to 1920x1080), both read 14 Dec 2026; StatCounter UK desktop
    # share Nov 2026. Removed: 40% over GBP 75K, 15-30% lower CPCs, GBP CPC ranges, free organic
    # vehicle listings, Merchant Center / Google import / Shopping campaign setup (contradicted by
    # Microsoft's own pages), MSN Autos / Cars.com audiences (unsourced).
    # ------------------------------------------------------------------------------------------
    "microsoft-vehicle-ads.html": [
        ("with <em>lower CPCs than Google</em>", "with <em>the stock feed you already have</em>"),
        ("Microsoft Automotive Ads on Bing give UK dealers a cost-effective alternative to Google Vehicle Ads, reaching a demographic of higher-income, professional buyers at typically lower CPCs.",
         "Microsoft Automotive Ads put UK dealers' stock in front of Bing searchers, who made 20.83% of UK desktop searches in November 2026 according to StatCounter."),
        ("</svg> 40% higher-income Bing audience</span>", "</svg> 20.83% of UK desktop search</span>"),
        ("</svg> Lower CPCs than Google</span>", "</svg> Search and Audience placements</span>"),
        ("</svg> Google format import compatible</span>", "</svg> Microsoft automotive feed format</span>"),
        ('<span class="hi">40%</span></div><div class="stat-lbl">of Bing UK audience has household income over £75K</div>',
         '<span class="hi">20.83%</span></div><div class="stat-lbl">Bing share of UK desktop search, November 2026 (StatCounter)</div>'),
        ('<span class="hi">15-30%</span></div><div class="stat-lbl">lower CPCs on Bing vs Google for automotive searches</div>',
         '<span class="hi">0</span></div><div class="stat-lbl">keywords to manage: Microsoft builds automotive ads from your feed</div>'),
        ('<span class="hi">Free</span></div><div class="stat-lbl">organic vehicle listings available in Microsoft Shopping without ad spend</div>',
         '<span class="hi">2</span></div><div class="stat-lbl">placements, Search and Audience, served from one automotive feed</div>'),
        ("<h3>Google format compatible</h3><p>Microsoft Advertising can import Google-compatible vehicle feeds. Trajekt's Google Vehicle Ads XML often works directly for Microsoft's automotive campaigns.</p>",
         "<h3>Microsoft's own feed format</h3><p>Microsoft's automotive ads use a dynamic data feed in CSV, TSV, XLSX or ZIP format, not Google's vehicle XML. Trajekt builds it from the same stock data as your Google feed.</p>"),
        ("<h3>Lower CPCs</h3><p>Bing automotive CPCs are typically 15-30% lower than Google for equivalent positions, delivering comparable quality clicks at lower cost.</p>",
         "<h3>No keywords to manage</h3><p>Microsoft generates automotive ads from the attributes in your feed, such as make, model, price and images, so there are no keyword lists to build or maintain.</p>"),
        ("<h3>Premium demographic</h3><p>Microsoft's UK audience skews toward professionals and business users aged 35+ with higher household income, valuable for premium and prestige vehicle dealers.</p>",
         "<h3>Desktop reach</h3><p>Bing's share of UK search is far higher on desktop than across all devices: 20.83% against 7.01% in November 2026, according to StatCounter.</p>"),
        ("<h3>Free listings</h3><p>Like Google's free Shopping listings, Microsoft offers organic vehicle listings in Bing search without ad spend, a free additional traffic source from your feed.</p>",
         "<h3>Dynamic remarketing</h3><p>Microsoft lets you reuse the same automotive feed in an Audience campaign for dynamic remarketing, so people who viewed your stock can see it again.</p>"),
        ("Microsoft Automotive Ads target users based on vehicle research behaviour on Bing and MSN properties, similar to Google Vehicle Ads intent signals.",
         "Microsoft matches automotive ads to vehicle searches using your feed data and serves them in both Search and Audience placements."),
        ("They use a vehicle-specific feed format and appear in Bing Shopping results for automotive queries.",
         "They are built from a dynamic data feed attached to a Search campaign, not a Shopping campaign, and Microsoft documents them as available globally in English."),
        ("Very similar. Microsoft Automotive Ads use a product feed format that closely mirrors Google Shopping feed format. Microsoft Advertising's direct import tool can often import your Google Merchant Center data directly, including vehicle feeds. Trajekt generates a single feed format compatible with both platforms.",
         "No. Microsoft's automotive ads use their own dynamic data feed: a spreadsheet file (CSV, TSV, XLSX or ZIP) with attributes such as Vehicle ID, Make, Model, Title, Price, Image URLs and Final URL. They are not created through Merchant Center. Trajekt builds this file from the same stock data as your Google vehicle feed."),
        ("Microsoft's UK Bing audience demographic is particularly attractive for automotive: higher household income (40%+ earn over £75K), professional employment, and age 35+ skew. CPCs are typically 15-30% lower than Google for equivalent automotive searches. Additionally, Microsoft offers free organic vehicle listings, a cost-free traffic source from your vehicle feed.",
         "Bing handled 20.83% of UK desktop searches in November 2026, according to StatCounter, and Google Vehicle Ads do not reach those searchers. Microsoft builds the ads from your feed with no keywords to manage and serves them in Search and Audience placements. Click prices are auctioned and vary by market, so judge Microsoft on your own cost per enquiry."),
        ("Register at ads.microsoft.com. Set up Microsoft Merchant Center (Tools > Merchant Center). Upload your vehicle feed (import from Google or submit fresh). Create a Shopping campaign in Microsoft Advertising and enable Automotive Ad Extensions. Configure targeting by location (radius around dealership).",
         "In Microsoft Advertising, create a Search campaign with a Drive conversions or Generate leads goal and a placeholder Responsive Search ad. Then upload your automotive feed under Tools, Business data, Dynamic data feeds (Autos, Listing inventory), referencing that campaign, and add a schedule with your feed URL so it refreshes automatically. Set location targeting around your dealership."),
        ("Microsoft Advertising's Google Import tool can import your Google Merchant Center vehicle feed directly. This is the quickest way to get started, if you're already running Google Vehicle Ads via Trajekt, import the same feed URL into Microsoft and you're live. Some Microsoft-specific configuration may still be needed.",
         "Not as it stands. Microsoft says automotive ads are not available in Shopping campaigns, and they need Microsoft's own dynamic data feed rather than a Merchant Center import. If Trajekt already runs your Google vehicle feed, it can produce the Microsoft file from the same stock source."),
        ("Microsoft Automotive Audiences are remarketing lists built from users who have visited vehicle-related pages on MSN Autos, Cars.com partner sites, and other automotive content on Microsoft's network. These audiences can be used to retarget automotive researchers with your vehicle inventory ads.",
         "Microsoft lets you reuse your automotive ads feed for dynamic remarketing: set up an Audience campaign and associate the same feed, so people who have already viewed your vehicles can be shown them again."),
        ("Yes, especially for dealers in competitive markets where Google Vehicle Ads CPCs are high. The incremental traffic from Microsoft at lower CPCs adds volume without significant additional cost. The premium demographic also tends to result in higher quality enquiries for premium and luxury vehicles.",
         "For most dealers already running Google Vehicle Ads it is worth testing. Bing took 20.83% of UK desktop searches in November 2026 (StatCounter), and the feed can come from the same stock source. There is no published UK benchmark for automotive click prices on Bing against Google, so measure cost per enquiry on your own account."),
        ("Yes. Microsoft offers free organic vehicle listings in Bing Shopping similar to Google's free product listings. These appear without any ad spend when you have a valid vehicle feed in Microsoft Merchant Center. This makes Microsoft a cost-free additional traffic source on top of paid campaigns.",
         "Microsoft's help does not document free listings for vehicles. Automotive ads are paid ads built from a dynamic data feed attached to a Search campaign, and Microsoft says they are not available in Shopping campaigns, which is where its free product listings come from."),
        ("Microsoft vehicle ads image requirements are similar to Google: clear vehicle images, minimum 200x200px (though larger is better), no promotional text overlays, showing the actual vehicle being advertised. Multiple images are supported and recommended.",
         "Microsoft asks for image URLs that do not redirect, in formats such as JPEG, PNG or GIF, and recommends a resolution of at least 640 x 360 and at most 1920 x 1080 pixels at 4:3, 1.5:1 or 16:9. Put exterior shots first, then the interior, and avoid people, borders, watermarks and promotional text. Several images can be listed, and placeholder images are disapproved."),
        ("Automotive CPCs vary significantly by vehicle type and market competition. As a general guideline: Google Vehicle Ads £1.00-£3.00+ per click for cars; Microsoft Vehicle Ads typically £0.70-£2.00 for equivalent searches. The difference is smaller for niche categories (caravans, motorhomes) where overall search volumes are lower.",
         "Neither Google nor Microsoft publishes UK automotive click prices, and auction prices depend on vehicle type, location and competition. Microsoft lists lower cost per click among the benefits of automotive ads but gives no figure or comparison with Google. Compare cost per enquiry on your own accounts rather than relying on a quoted range."),
        ("correct field mapping for Microsoft Merchant Center vehicle categories.",
         "and the attributes Microsoft's automotive feed expects."),
        ("Microsoft uses its own XML schema for Automotive Ads",
         "Microsoft uses its own dynamic data feed (CSV, TSV, XLSX or ZIP) for automotive ads"),
        ("Trajekt generates your Microsoft vehicle feed from the same source as your Google Vehicle Ads, lower CPCs, higher-income demographic, free organic listings included.",
         "Trajekt generates your Microsoft vehicle feed from the same source as your Google Vehicle Ads, so one stock connection keeps both channels current."),
    ],
    # ------------------------------------------------------------------------------------------
    # ChatGPT product feed. Sources: OpenAI product feed schema
    # https://developers.openai.com/commerce/specs/file-upload/products (read 14 Dec 2026: required
    # fields item_id, title, description, url, brand, seller_name, image_url, availability, price,
    # target_countries, store_country; seller_url, return_policy, is_eligible_search optional;
    # availability values incl. pre_order and unknown; standard uploads target US; no file-size,
    # shard or refresh-interval figure published); Ofcom Online Nation 2026 (18.9m UK adults visited
    # ChatGPT, Aug 2026) and ONS retail sales Oct 2026 (29.2% online), both cited in
    # _build/blog/why-chatgpt-product-feed-matters.json; OpenAI ads facts from
    # _build/blog/openai-ads-explained.json. Trajekt schedules match /pricing (Starter daily,
    # Growth and above twice daily, SFTP on Growth and above).
    # ------------------------------------------------------------------------------------------
    "chatgpt-product-feed.html": [
        ("ChatGPT processes over 50 million shopping queries every day. Trajekt converts your catalogue to OpenAI's JSONL spec and delivers it via SFTP on schedule, no manual work, no errors, no disapprovals.",
         "Ofcom says 18.9 million UK adults visited ChatGPT in August 2026. Trajekt converts your catalogue to OpenAI's product feed format, checks the required fields and delivers the file on schedule."),
        ("<span>SFTP delivery included</span>", "<span>SFTP delivery on Growth and above</span>"),
        ('[<span class="fp-str">"GB"</span>],\n <span class="fp-key">"group_id"</span>',
         '[<span class="fp-str">"GB"</span>],\n <span class="fp-key">"store_country"</span>: <span class="fp-str">"GB"</span>,\n <span class="fp-key">"seller_name"</span>: <span class="fp-str">"My Store"</span>,\n <span class="fp-key">"group_id"</span>'),
        (">Trajekt generates this JSONL automatically from your Shopify store</p>",
         ">Illustrative record showing field shapes. OpenAI's standard upload currently targets the US, so confirm UK support with OpenAI before relying on GB values.</p>"),
        ('<span class="grad">50M</span></div>\n <div class="stat-lbl">shopping queries processed by ChatGPT every single day</div>',
         '<span class="grad">18.9M</span></div>\n <div class="stat-lbl">UK adults visited ChatGPT in August 2026 (Ofcom)</div>'),
        ('<span class="grad">£286B</span></div>\n <div class="stat-lbl">UK ecommerce market in 2026, the 3rd largest in the world</div>',
         '<span class="grad">29.2%</span></div>\n <div class="stat-lbl">of Great Britain retail sales were made online in October 2026 (ONS)</div>'),
        ('<span class="grad">500K</span></div>\n <div class="stat-lbl">products per shard file, OpenAI\'s maximum catalogue limit</div>',
         '<span class="grad">11</span></div>\n <div class="stat-lbl">fields OpenAI\'s product feed schema marks as required, all checked by Trajekt</div>'),
        ('<span class="grad">15min</span></div>\n <div class="stat-lbl">minimum feed refresh interval, keep stock and prices live</div>',
         '<span class="grad">2&#215;</span></div>\n <div class="stat-lbl">daily auto-refresh on Growth and above, daily on Starter</div>'),
        ("Hundreds of millions of people use ChatGPT every week, and more of them are asking it what to buy instead of searching Google. When they do, ChatGPT answers with real products pulled from merchant feeds.",
         "OpenAI says hundreds of millions of people use ChatGPT to find, understand and compare products. When they ask what to buy, ChatGPT answers with real products, drawn from merchant feeds and the public web."),
        ("on your chosen schedule, every 30 minutes, twice daily, or daily.",
         "on your chosen schedule: daily on Starter, or twice daily on Growth and above."),
        ("Based on the official OpenAI Commerce spec (version 2026-01-30).",
         "Checked against OpenAI's product feed schema on 14 December 2026."),
        ('<td><span class="req">Required</span></td><td>in_stock / out_of_stock / preorder / backorder</td>',
         '<td><span class="req">Required</span></td><td>in_stock / out_of_stock / pre_order / backorder / unknown</td>'),
        ('<td><span class="req">Required</span></td><td>Merchant storefront URL.</td>',
         '<td><span class="opt">Optional</span></td><td>Merchant storefront URL.</td>'),
        ('<td><span class="req">Required</span></td><td>URL of merchant\'s returns policy page.</td>',
         '<td><span class="opt">Optional</span></td><td>URL of merchant\'s returns policy page.</td>'),
        ('<td>Array of ISO 3166-1 alpha-2 country codes.</td>',
         '<td>Array of ISO 3166-1 alpha-2 country codes. Standard uploads currently use US.</td>'),
        ('<td>Country where the merchant operates from.</td>',
         '<td>Country of the seller\'s store. Standard uploads currently use US.</td>'),
        ('<td><span class="req">Required</span></td><td>Boolean. Controls product discoverability in ChatGPT.</td>',
         '<td><span class="opt">Optional</span></td><td>Boolean. Defaults to true; false hides the item from search.</td>'),
        ('<td><span class="req">Required</span></td><td>Boolean. Enables Instant Checkout if configured.</td>',
         '<td><span class="rec">Conditional</span></td><td>Boolean. Only needed to opt into checkout where enabled.</td>'),
        ('<td><span class="rec">Recommended</span></td><td>Groups variants under the same parent product.</td>',
         '<td><span class="rec">For variants</span></td><td>Groups variants under the same parent product.</td>'),
        ('<td><span class="rec">Recommended</span></td><td>JSON object of variant dimensions that actually vary.</td>',
         '<td><span class="rec">For variants</span></td><td>JSON object of variant dimensions that actually vary.</td>'),
        ('<td><span class="rec">Recommended</span></td><td>Boolean. True when product has multiple variants.</td>',
         '<td><span class="rec">For variants</span></td><td>Boolean. True when product has multiple variants.</td>'),
        ('<td><span class="rec">Recommended</span></td><td>Brand or manufacturer name.</td>',
         '<td><span class="req">Required</span></td><td>Brand or manufacturer name.</td>'),
        ('<td><span class="rec">Recommended</span></td><td>Global Trade Item Number (barcode/EAN).</td>',
         '<td><span class="opt">Optional</span></td><td>Global Trade Item Number (barcode/EAN).</td>'),
        ('Based on OpenAI Product Feed Specification v2026-01-30. <a href="https://developers.openai.com/commerce/product-feeds/spec"',
         'Checked against OpenAI\'s product feed schema on 14 December 2026. <a href="https://developers.openai.com/commerce/specs/file-upload/products"'),
        ("OpenAI's preferred format is Parquet with zstd compression for large catalogues. For most merchants under 50,000 products, compressed JSONL (.jsonl.gz) is the recommended choice, it handles nested variant data cleanly without the escaping headaches that CSV creates. CSV (.csv.gz) also works. All formats must use UTF-8 encoding. Trajekt outputs JSONL by default.",
         "OpenAI's product feed schema accepts JSONL and delimited files such as CSV or TSV, with one row per item or variant. JSONL handles nested variant data cleanly, while JSON objects inside CSV or TSV cells have to be serialised as JSON. Trajekt outputs JSONL by default."),
        ("is delivered via SFTP push rather than uploaded to a merchant centre,",
         "is delivered to OpenAI by upload, hosted URL or SFTP rather than through Google Merchant Center,"),
        ("Required fields include: item_id, title, description (plain text only), url, image_url, price (with currency code), availability, seller_name, seller_url, return_policy, target_countries, store_country, is_eligible_search, and is_eligible_checkout. Missing any of these will cause the product to be rejected.",
         "OpenAI's schema marks 11 fields as required: item_id, title, description (plain text only), url, brand, seller_name, image_url, price (with currency code), availability, target_countries and store_country. Variants also need group_id, variant_dict and listing_has_variations. seller_url and return_policy are optional but worth sending."),
        ("OpenAI accepts updates as frequently as every 15 minutes. Full feed submissions are currently required, there is no support for incremental updates, so the entire catalogue must be resubmitted each time. For most retailers, twice daily is sufficient to keep pricing and availability current. Fashion retailers and those with frequent stock changes should update more often. Trajekt supports any schedule from every 30 minutes to once daily.",
         "OpenAI does not publish a minimum refresh interval. It asks you to update the feed when data changes, for example when a sale starts or ends, and each delivery is a full snapshot of the catalogue. For most retailers, twice daily keeps pricing and availability current. Trajekt refreshes feeds daily on Starter and twice daily on Growth, Pro and Agency, and on the Free plan you run feeds manually."),
        ("Organic product discovery in ChatGPT is currently free, products appearing in ChatGPT's shopping results incur no fees. OpenAI's Instant Checkout feature (where users purchase directly inside ChatGPT) may involve a small transaction fee when it becomes widely available, but the current organic programme is free. Trajekt's ChatGPT feed conversion is included in all plans including the free tier.",
         "OpenAI's merchant page says there are no fees on purchases that start in ChatGPT, and none on purchases made on your own site. OpenAI is moving away from a standalone Instant Checkout, so purchases complete on your own site. ChatGPT ads are a separate, paid option. Trajekt's ChatGPT feed conversion is included in all plans, including the free plan."),
        ("Organic product discovery in ChatGPT is currently free, there are no fees for products appearing in ChatGPT's shopping results. OpenAI has indicated that Instant Checkout (where users can buy directly inside ChatGPT) may involve a small transaction fee, but organic product recommendations are free. Trajekt's ChatGPT feed conversion is included in all plans.",
         "OpenAI's merchant page says there are no fees on purchases that start in ChatGPT, and none on purchases made on your own site. OpenAI is moving away from a standalone Instant Checkout, so purchases complete on your own site. ChatGPT ads are a separate, paid option. Trajekt's ChatGPT feed conversion is included in all plans."),
        ("Organic product discovery in ChatGPT is currently free, there are no fees for products appearing in ChatGPT&#x27;s shopping results. OpenAI has indicated that Instant Checkout (where users can buy directly inside ChatGPT) may involve a small transaction fee, but organic product recommendations are free. Trajekt&#x27;s ChatGPT feed conversion is included in all plans.",
         "OpenAI&#x27;s merchant page says there are no fees on purchases that start in ChatGPT, and none on purchases made on your own site. OpenAI is moving away from a standalone Instant Checkout, so purchases complete on your own site. ChatGPT ads are a separate, paid option. Trajekt&#x27;s ChatGPT feed conversion is included in all plans."),
        ("OpenAI supports up to 500,000 products per shard file, with each file targeting under 500MB. If your catalogue exceeds this, split it into multiple consistently-named shard files. There is no stated upper limit on total catalogue size. Trajekt handles large catalogues and automatic sharding, the shard filenames stay consistent across updates so OpenAI's ingestion pipeline treats each as a stable source.",
         "OpenAI's product feed schema does not publish a per-file product or file-size limit, so check with OpenAI during onboarding if your catalogue is very large. On Trajekt, the number of products depends on your plan, from 50 on Free to unlimited on Agency, and filenames stay consistent across deliveries so each upload replaces the last cleanly."),
        ("OpenAI supports up to 500,000 products per shard file, with file sizes targeting under 500MB per shard. If your catalogue is larger, you split it into multiple consistent shard files. There is no stated upper limit on total catalogue size. Trajekt handles sharding automatically for large catalogues.",
         "OpenAI's product feed schema does not publish a per-file product or file-size limit, so check with OpenAI during onboarding if your catalogue is very large. On Trajekt, the number of products depends on your plan, from 50 on Free to unlimited on Agency."),
        ("ChatGPT Shopping launched with US merchants first in late 2026, with OpenAI confirming international expansion throughout 2026. UK merchants should register at chatgpt.com/merchants now to join the waitlist and secure early access as the programme expands internationally. Preparing your feed now means you can launch the moment UK access opens, Trajekt can generate your compliant JSONL feed immediately, ready to push when your SFTP credentials arrive.",
         "OpenAI's merchant page says shopping is live for ChatGPT users in the US and will expand to more regions over time, with no UK date given, and its feed schema says the standard upload targets the US. ChatGPT can still read UK product pages through its search crawler, and UK businesses can buy ChatGPT ads self-serve. Trajekt can generate your feed now, so it is ready when OpenAI confirms UK feed support."),
        ("Shopify merchants have a streamlined path as Shopify is a pre-qualified platform within OpenAI's merchant programme.",
         "OpenAI's Help Center says Shopify merchants are integrated through Shopify Catalog, so a direct feed is optional and mainly adds control over your data."),
        ("Shopify merchants have a streamlined path as Shopify is a pre-qualified platform with OpenAI's infrastructure.",
         "OpenAI's Help Center says Shopify merchants are integrated through Shopify Catalog, so a direct feed is optional and mainly adds control over your data."),
        ("Shopify merchants have a streamlined path as Shopify is a pre-qualified platform with OpenAI&#x27;s infrastructure.",
         "OpenAI&#x27;s Help Center says Shopify merchants are integrated through Shopify Catalog, so a direct feed is optional and mainly adds control over your data."),
        (" No Shopify app needed, just your API credentials.", " Connecting takes one click with Connect with Shopify."),
        # OpenAI Ads panel: placement, UK status and ranking claims corrected to OpenAI's own pages.
        ('color:#a79dff">BREAKING</span>', 'color:#a79dff">LIVE IN THE UK</span>'),
        ("In 2026 OpenAI began testing sponsored product placements within ChatGPT Shopping results, a direct signal that ChatGPT will become a paid advertising channel alongside its organic product discovery layer. For UK ecommerce merchants and agencies, this is as significant as Google launching Shopping ads in 2012. The merchants who are already indexed, with complete feeds and optimised product data, will be first-mover advantages when the ads platform scales.",
         "OpenAI began testing ads in ChatGPT in the US on 9 February 2026, and its own update of 11 August 2026 records the launch in the UK. Ads sit below ChatGPT's answer, labelled as sponsored and kept separate from it, and Ads Manager has a product feed campaign type that builds ads from your catalogue. For UK merchants, a clean product feed now matters for paid placements as well as organic discovery."),
        ("What we know (as of mid-2026)", "What OpenAI has published (December 2026)"),
        ("</span> OpenAI is testing sponsored product placements in ChatGPT</div>", "</span> ChatGPT ads are live in the UK, bought self-serve in Ads Manager</div>"),
        ("</span> Ads appear within conversational shopping responses</div>", "</span> Ads appear below the answer, labelled and separate from it</div>"),
        ("</span> Product data comes from the same merchant feed</div>", "</span> Product feed campaigns build ads from your catalogue</div>"),
        ("</span> Feed quality is central to both organic and paid placement</div>", "</span> Ads show only to logged-in adults on the Free and Go plans</div>"),
        ("</span> UK rollout is expanding, early access for registered merchants</div>", "</span> Organic feed uploads still target the US by default</div>"),
        ("</span> Your JSONL feed is the product data source for OpenAI Ads</div>", "</span> Ads Manager feeds follow OpenAI's product feed schema</div>"),
        ("</span> Feed quality affects both organic ranking and ad quality scores</div>", "</span> Organic results are ranked on availability, price, quality and seller type</div>"),
        ("</span> Factual, specific descriptions improve placement in both surfaces</div>", "</span> Accurate prices and stock matter on both surfaces</div>"),
        ("</span> Merchants already in the index will get early ads access</div>", "</span> Ad landing pages must not block OAI-AdsBot or OAI-SearchBot</div>"),
        ("How OpenAI Ads are expected to work</h3>", "How ChatGPT ads work</h3>"),
        ("Based on what OpenAI has disclosed and what we know from their merchant documentation, sponsored placements in ChatGPT work differently from Google Shopping ads in a few important ways.",
         "Based on OpenAI's Help Center, developer documentation and ad policies, ChatGPT ads differ from Google Shopping ads in a few important ways."),
        ("""<strong>Context-native placement.</strong> Rather than a dedicated "Shopping" tab, OpenAI Ads appear inline within ChatGPT's conversational responses. When a user asks "what's the best waterproof jacket under £150 for hiking?", ChatGPT generates a response that may include both organically-selected products and sponsored placements, but the sponsored items must still be relevant to the query. Irrelevant sponsored products are filtered out by the LLM layer, which means bid alone doesn't win placement. Feed quality and relevance matter.""",
         """<strong>Below the answer, not inside it.</strong> OpenAI shows ads below ChatGPT's response, visually separated and labelled as sponsored. Products recommended inside the answer are organic: OpenAI's shopping help page states that product results are not ads. Ads are matched to the conversation, and when several advertisers match, the most relevant is shown first."""),
        ("""<strong>Feed-driven, not keyword-driven.</strong> OpenAI Ads are not keyword campaigns in the Google Ads sense. You don't bid on individual keywords, the system uses your product feed data to determine which queries your products are eligible to appear for, then applies bid logic within those eligible placements. This is closer to Google Shopping's structure than Google Search: your product data determines eligibility, your bid determines priority within eligible placements.""",
         """<strong>Context, not keywords.</strong> ChatGPT ads are not keyword campaigns in the Google Ads sense. PPC Land reports that ad groups use context hints in place of keyword lists, and Ads Manager offers CPM, CPC and conversion-optimised bidding. A product feed campaign builds its ads from your catalogue, so the feed decides what can be shown."""),
        ("""<strong>Description quality as a ranking signal.</strong> OpenAI's product selection model evaluates description quality as a primary relevance signal. For organic results, this means better descriptions to more placements. For sponsored results, the model will likely use a quality score analogous to Google's Ad Rank, a combination of bid and relevance. A poor description at a high bid may lose to a well-written description at a lower bid. This is the single most important implication for feed optimisation: description quality is not just a nice-to-have for ChatGPT, it is, effectively, your quality score.""",
         """<strong>No published auction formula.</strong> OpenAI has not published how bids and relevance combine, so claims that your product description acts as a quality score are speculation. What OpenAI does publish is how organic shopping results are ranked: availability, price, quality and whether you are the maker or primary seller. Accurate, specific product data serves both."""),
        ("The parallel with Google Shopping 2012</h3>", "Is this Google Shopping in 2012 again?</h3>"),
        ("When Google launched paid Shopping ads in 2012, merchants with well-optimised product feeds already in Google's index had a massive advantage. They could move budget into the new paid surface immediately, with product data that was already optimised. Merchants who were starting from scratch had to build that foundation first. The ChatGPT Ads opportunity is structurally identical, being in the index now, with quality feed data, is the competitive moat that enables rapid deployment when UK paid access widens.",
         "Some coverage compares ChatGPT ads with Google's move to paid Shopping in 2012. The comparison has limits: ChatGPT's organic product results are not an auction, and OpenAI ranks merchants on current availability, price, quality and seller type rather than on how long they have been listed. The practical lesson still holds: a complete, accurate feed is the part you can prepare before you spend."),
        ('<div style="font-size:24px;margin-bottom:10px">1️⃣</div>', '<div style="font-size:24px;margin-bottom:10px">1</div>'),
        ('<div style="font-size:24px;margin-bottom:10px">2️⃣</div>', '<div style="font-size:24px;margin-bottom:10px">2</div>'),
        ('<div style="font-size:24px;margin-bottom:10px">3️⃣</div>', '<div style="font-size:24px;margin-bottom:10px">3</div>'),
        ("Get your store into OpenAI's merchant programme now. Early registration means you're in the index before UK paid access opens. chatgpt.com/merchants is the registration point.",
         "Apply through chatgpt.com/merchants. OpenAI has not given a UK date for feed-driven shopping, but applying now means your details are in place when it does."),
        ("Optimise descriptions for LLM relevance</h4>", "Write factual, specific descriptions</h4>"),
        ("Rewrite product descriptions to be factual, specific, and use-case-led. Trajekt's AI enrichment layer does this automatically using Claude, your descriptions are rebuilt for AI-channel quality scoring.",
         "Rewrite product descriptions to be factual, specific and use-case-led. Trajekt's AI Rules can rewrite descriptions in bulk to that standard."),
        ("Trajekt connects your store to OpenAI's merchant programme, generates your JSONL feed, delivers via SFTP, and enriches your descriptions for AI-channel relevance. The merchants setting this up in 2026 are the ones who'll own ChatGPT Shopping when UK paid access scales.",
         "Trajekt connects your store, generates your OpenAI product feed, delivers it on schedule and can enrich descriptions with AI Rules, so your catalogue is ready for organic ChatGPT shopping and for ads."),
        (">The 50M daily queries article</a>", ">How big is ChatGPT shopping?</a>"),
        ("Join UK merchants already preparing for the AI commerce revolution. Connect your store, set your schedule, and Trajekt handles everything else, JSONL conversion, SFTP delivery, and automatic updates.",
         "Connect your store, set your schedule, and Trajekt handles the rest: conversion to OpenAI's format, delivery and regular updates."),
    ],
    # ------------------------------------------------------------------------------------------
    # OpenAI Ads. Sources: _build/blog/openai-ads-explained.json (OpenAI Help Center, ads announcements
    # and update of 11 Aug 2026 recording the UK launch; placement below the answer; Free and Go plans;
    # GBP 15 minimum daily budget; CPM/CPC/conversion bidding; Ads Manager feed as CSV/TXT, hosted URL or
    # SFTP, separate from organic; no published auction formula; OAI-AdsBot rule) and OpenAI product feed
    # schema (required fields). Removed: 50M daily queries, UK rollout in progress, inline placement,
    # relevance-score formula, 2012 CPA claims, 'first UK platform' claims (unverifiable).
    # ------------------------------------------------------------------------------------------
    'openai-ads.html': [
        ('<meta name="description" content="What UK merchants need to know about OpenAI Ads, how ChatGPT advertising works, what your feed needs, and how to get in front of 50M daily shopping queries.">',
         '<meta name="description" content="ChatGPT ads for UK merchants: where they appear, UK self-serve status, product feed campaigns, budgets and what your feed needs before you spend.">'),
        ('<meta name="twitter:description" content="OpenAI Ads bring sponsored product placements to ChatGPT. Here\'s what UK merchants need to know about ChatGPT advertising, how the feed works, and how to get your products in front of 50M daily shopping queries.">',
         '<meta name="twitter:description" content="ChatGPT ads for UK merchants: where they appear, UK self-serve status, product feed campaigns, budgets and what your feed needs before you spend.">'),
        ('<meta property="og:description" content="OpenAI Ads bring sponsored product placements to ChatGPT. What UK merchants need to know, and how to prepare with Trajekt.">',
         '<meta property="og:description" content="ChatGPT ads for UK merchants: where they appear, UK self-serve status, product feed campaigns, budgets and what your feed needs before you spend.">'),
        ('Emerging channel, UK rollout in progress',
         'Live in the UK, self-serve in Ads Manager'),
        ('Sponsored product placements inside ChatGPT conversations. 50 million daily shopping queries. A platform that selects products by relevance and description quality, not just bid. For UK ecommerce merchants, this is the most significant new advertising channel since Google Shopping launched paid placements in 2012.',
         "Paid ads shown below ChatGPT's answers, labelled as sponsored and kept separate from the answer itself. OpenAI's own update of 11 August 2026 records the UK launch, and UK businesses can buy the ads self-serve in Ads Manager. For retailers, the part that matters most is the product feed campaign type, which builds ads from your catalogue."),
        ("Trajekt connects your Shopify or WooCommerce store to OpenAI's merchant programme, generating your JSONL feed, delivering via SFTP, enriching descriptions for LLM quality scoring, and keeping everything updated automatically.",
         "Trajekt connects your Shopify or WooCommerce store, generates product feeds in OpenAI's format, delivers them on schedule and can rewrite descriptions with AI Rules, so the data behind your ads stays accurate."),
        ('letter-spacing:-1px">50M+</div><div style="font-size:13px;color:rgba(255,255,255,.5);margin-top:4px">daily shopping queries in ChatGPT</div>',
         'letter-spacing:-1px">£15</div><div style="font-size:13px;color:rgba(255,255,255,.5);margin-top:4px">minimum daily budget for a sterling-billed ads account</div>'),
        ('margin-top:4px">OpenAI Ads beta launch</div>',
         'margin-top:4px">UK launch recorded by OpenAI on 11 August</div>'),
        ('letter-spacing:-1px">1st</div><div style="font-size:13px;color:rgba(255,255,255,.5);margin-top:4px">Trajekt: early UK platform with ChatGPT JSONL</div>',
         'letter-spacing:-1px">2</div><div style="font-size:13px;color:rgba(255,255,255,.5);margin-top:4px">ChatGPT plans that show ads: Free and Go</div>'),
        ('Bid dominates placement, higher bid wins in similar quality',
         "Placement set by bid and Google's own relevance signals"),
        ('Context-native, appear inside conversational AI responses',
         "Shown below ChatGPT's answer, labelled as sponsored"),
        ('Semantic matching, LLM understands query intent, not just keywords',
         'Matched to the conversation, with context hints instead of keyword lists'),
        ('Relevance score (from description quality) combines with bid',
         'No published auction formula; CPM, CPC and conversion bidding'),
        ('Description is the primary signal, the LLM reads and evaluates it',
         'Product feed ads take titles and descriptions straight from your feed'),
        ('Product must genuinely answer the user&#8217;s specific query',
         'When several advertisers match, the most relevant is shown first'),
        ('Feed completeness across all fields improves eligibility',
         'Landing pages must not block OAI-AdsBot or OAI-SearchBot'),
        ('The key implication: description quality is your quality score',
         'The key implication: your feed is your ad copy'),
        ('In Google Ads, quality score is a combination of expected CTR, ad relevance, and landing page experience. In OpenAI Ads, the equivalent signal is how well your product description answers the user&#8217;s specific conversational query, evaluated by the same LLM that generated the response.',
         'OpenAI&#8217;s product feed ads show product images, titles, star ratings, prices, sale prices and brand, and the ad template lets you choose only the image field. Titles and descriptions come straight from your feed. OpenAI has not published how bids and relevance combine, so treat any claim that descriptions act as a quality score as speculation.'),
        ('A vague description ("great jacket, multiple colours") at a high bid will lose to a specific description ("waterproof Pertex Equilibrium nylon shell with 15,000mm HH rating, taped seams, adjustable storm hood, packable to chest pocket, designed for sustained rain in UK upland conditions") at a lower bid. This is fundamentally unlike any other advertising channel and requires a different approach to feed optimisation.',
         'A vague description ("great jacket, multiple colours") tells a shopper nothing when it appears in an ad. A specific one ("waterproof nylon shell with taped seams, adjustable storm hood, packs into its chest pocket") does the selling for you, and the same copy serves organic ChatGPT results and Google Shopping.'),
        ('The same JSONL feed used for organic ChatGPT Shopping powers OpenAI Ads. But certain fields matter significantly more in a paid context.',
         "Ads Manager product feeds follow OpenAI's product feed schema and are uploaded as CSV or TXT, from a hosted HTTPS URL or by SFTP. They are separate from organic ChatGPT shopping: products uploaded only to an Ads Manager feed do not appear in organic conversations."),
        (' item_id<br>title<br>description<br>link<br>image_link<br>price<br>availability\n',
         ' item_id<br>title<br>description<br>url<br>brand<br>image_url<br>price<br>availability<br>seller_name<br>target_countries<br>store_country\n'),
        ('Missing any of these = product excluded entirely. Trajekt validates all rows before delivery.',
         "The fields OpenAI's product feed schema marks as required. Trajekt checks them on every row before delivery."),
        ('Fields that improve relevance scoring',
         'Fields shown in the ad'),
        (' description <br>brand<br>condition<br>gtin<br>product_type<br>color / size<br>material\n',
         ' title<br>image_url<br>price<br>sale_price<br>brand<br>star_rating\n'),
        ('Description quality is disproportionately important. The LLM evaluates it for query relevance.',
         "OpenAI's product feed ads show images, titles, star ratings, prices, sale prices and brand, taken straight from your feed."),
        ('Fields that separate you from competitors',
         'Fields that make records complete'),
        (' additional_image_link<br>sale_price<br>shipping<br>item_group_id<br>age_group<br>gender\n',
         ' additional_image_urls<br>group_id<br>variant_dict<br>gtin<br>return_policy<br>ads_metadata\n'),
        ('Complete catalogue data gives the LLM more to match against, and more confidence in recommending your product.',
         'Fuller records help shoppers compare, and ads_metadata carries values such as custom labels. OpenAI warns not to invent keys.'),
        ('POOR, fails LLM relevance scoring',
         'POOR, tells the shopper nothing'),
        ('Vague, promotional, no specs. LLM cannot match to specific queries.',
         'Vague, promotional, no specs. Nothing a shopper can compare.'),
        ('STRONG, high LLM relevance score',
         'STRONG, specific and factual'),
        ('Specific, factual, use-case-led. LLM matches to: waterproof rating queries, hiking jacket queries, lightweight jacket queries, trail running queries.',
         'Specific, factual, use-case-led. It answers what shoppers ask: how waterproof, how heavy and what it is for.'),
        ('Trajekt is the only UK-built feed tool with full OpenAI JSONL support, SFTP delivery, and AI description enrichment optimised for LLM quality scoring.',
         "Trajekt generates feeds in OpenAI's format, delivers them by SFTP on Growth and above, and can rewrite descriptions with AI Rules."),
        ('AI description enrichment for LLM quality scoring',
         'AI description enrichment'),
        ('AI description enrichment for LLM scoring',
         'AI description enrichment'),
        ('150&#8211;300 words',
         '150 to 300 words'),
        ('Trajekt delivers your JSONL file to OpenAI&#8217;s SFTP endpoint on a daily schedule.',
         'Trajekt delivers your feed file to OpenAI&#8217;s SFTP endpoint twice a day on Growth and above, the plans that include SFTP delivery.'),
        ('Price changes, stock changes, and new products are all reflected in OpenAI&#8217;s index on the next daily feed run.',
         'Price changes, stock changes and new products are picked up on the next scheduled feed run.'),
        ('Daily refresh keeps your index current',
         'Scheduled refresh keeps your feed current'),
        ('The first-mover window is open right now',
         'Is there a first-mover window?'),
        ('When Google launched paid Shopping placements in 2012, most UK merchants were slow to adopt. Those who moved early, with well-optimised feeds already in Google&#8217;s index, dominated category CPAs for the next two years before competitive pressure normalised the channel.',
         'Some coverage compares ChatGPT ads with Google&#8217;s move to paid Shopping in 2012 and promises early movers lower costs for years. There is no evidence for that yet: OpenAI has not published an auction formula, and there is no independent UK performance benchmark.'),
        ('The ChatGPT Ads opportunity follows the same pattern. UK access is in rollout. The ads platform is in beta. Competition for placement is minimal. The merchants who get their JSONL feeds live, get their descriptions optimised for LLM scoring, and get their stores registered in OpenAI&#8217;s merchant programme in 2026 are building the structural advantage that will be very hard to replicate when the channel becomes competitive.',
         'What is true is that ChatGPT ads are live in the UK now, bought self-serve in Ads Manager with a minimum daily budget of £15 for a sterling-billed account. Whether product feed campaigns are open to UK accounts is not confirmed publicly, so check your own account, and treat early UK results as your own test.'),
        ('The cost to prepare is the same as Trajekt&#8217;s standard feed management subscription. The upside is being indexed and optimised when UK ChatGPT Ads scale. There is no rational argument for waiting.',
         'The feed work is the same whatever the ads timing: accurate prices, stock, titles and descriptions help organic ChatGPT results, Google Shopping and any ads you run.'),
        ('Early movers owned the channel for 2+ years. Late adopters paid 3&#8211;5x higher CPAs.',
         'Often cited as proof that early movers win. No published data shows a lasting cost advantage for early adopters.'),
        ('Brands on TikTok Shop in 2022 built audiences and reviews that are now effectively permanent advantages.',
         'Brands that joined early built audiences and reviews that still count in their favour.'),
        ('UK rollout in progress. Feed setup takes hours with Trajekt. First-mover window is closing as each month passes.',
         'Live in the UK, self-serve in Ads Manager. A Trajekt feed can be set up in hours.'),
        ('OpenAI Ads (also referred to as ChatGPT Ads or ChatGPT Shopping Ads) are sponsored product placements that appear within ChatGPT&#8217;s responses to shopping-related queries. When a user asks ChatGPT to recommend products, relevant sponsored listings appear alongside organic results. The ads platform uses the same JSONL product feed as ChatGPT&#8217;s organic shopping layer.',
         'ChatGPT Ads (also called OpenAI Ads) are paid placements that OpenAI shows below ChatGPT&#8217;s answer, labelled as sponsored and run on systems separate from the model that writes the answer. They appear only to logged-in adults on the Free and Go plans. For retailers, Ads Manager has a product feed campaign type that builds ads from your catalogue, using a feed that is separate from organic ChatGPT shopping.'),
        ('OpenAI Ads (also referred to as ChatGPT Ads or ChatGPT Shopping Ads) are sponsored product placements that appear within ChatGPT’s responses to shopping-related queries. When a user asks ChatGPT to recommend products, relevant sponsored listings appear alongside organic results. The ads platform uses the same JSONL product feed as ChatGPT’s organic shopping layer.',
         'ChatGPT Ads (also called OpenAI Ads) are paid placements that OpenAI shows below ChatGPT’s answer, labelled as sponsored and run on systems separate from the model that writes the answer. They appear only to logged-in adults on the Free and Go plans. For retailers, Ads Manager has a product feed campaign type that builds ads from your catalogue, using a feed that is separate from organic ChatGPT shopping.'),
        ('As of mid-2026, OpenAI&#8217;s shopping features and sponsored placements are rolling out globally with UK access expanding. Merchants registered in the OpenAI merchant programme are positioned to receive early access as UK paid placements become available. Getting registered and indexed now is the critical first step.',
         'Yes. OpenAI&#8217;s own update of 11 August 2026 records the launch in the UK, and its Help Center lists the United Kingdom for self-serve Ads Manager, provided the billed legal entity is based in the UK. Whether product feed campaigns are open to UK accounts is not confirmed publicly, so check your own account.'),
        ('As of mid-2026, OpenAI’s shopping features and sponsored placements are rolling out globally with UK access expanding. Merchants registered in the OpenAI merchant programme are positioned to receive early access as UK paid placements become available. Getting registered and indexed now is the critical first step.',
         'Yes. OpenAI’s own update of 11 August 2026 records the launch in the UK, and its Help Center lists the United Kingdom for self-serve Ads Manager, provided the billed legal entity is based in the UK. Whether product feed campaigns are open to UK accounts is not confirmed publicly, so check your own account.'),
        ('The process has three steps: (1) Register your store at chatgpt.com/merchants to join OpenAI&#8217;s merchant programme and receive SFTP credentials. (2) Generate a JSONL product feed from your Shopify or WooCommerce store, Trajekt does this automatically. (3) Configure SFTP delivery so your feed is uploaded to OpenAI&#8217;s endpoint on a daily schedule. Trajekt handles steps 2 and 3 automatically once you add your OpenAI SFTP credentials.',
         'For ads, open an Ads Manager account at ads.openai.com, go to Tools, Feeds, Create Feed and choose a manual CSV or TXT upload, a hosted HTTPS URL or SFTP. Then create a campaign with the type set to Product feed and pick the feed in an ad group. Organic ChatGPT shopping is separate: Shopify merchants are covered through Shopify Catalog, and others can apply for a direct feed at chatgpt.com/merchants. Trajekt generates the feed and handles SFTP delivery.'),
        ('The process has three steps: (1) Register your store at chatgpt.com/merchants to join OpenAI’s merchant programme and receive SFTP credentials. (2) Generate a JSONL product feed from your Shopify or WooCommerce store, Trajekt does this automatically. (3) Configure SFTP delivery so your feed is uploaded to OpenAI’s endpoint on a daily schedule. Trajekt handles steps 2 and 3 automatically once you add your OpenAI SFTP credentials.',
         'For ads, open an Ads Manager account at ads.openai.com, go to Tools, Feeds, Create Feed and choose a manual CSV or TXT upload, a hosted HTTPS URL or SFTP. Then create a campaign with the type set to Product feed and pick the feed in an ad group. Organic ChatGPT shopping is separate: Shopify merchants are covered through Shopify Catalog, and others can apply for a direct feed at chatgpt.com/merchants. Trajekt generates the feed and handles SFTP delivery.'),
        ('Google Shopping primarily matches products to queries via title keywords and GTIN completeness. ChatGPT Shopping evaluates product descriptions using the same LLM that processes the user&#8217;s query, meaning description quality, specificity, and factual accuracy are the primary relevance signals, not keyword density. A detailed, factual description that genuinely explains what the product is, what it&#8217;s made of, what it&#8217;s used for, and who it suits will significantly outperform a keyword-stuffed title with a thin description in ChatGPT placements.',
         'Google Shopping matches products to searches from your feed data, with titles carrying much of the weight. OpenAI ranks organic ChatGPT shopping results on availability, price, quality and whether you are the maker or primary seller, and its product feed ads take titles and descriptions straight from your feed. A detailed, factual description that explains what the product is, what it is made of, what it is for and who it suits therefore works as ad copy as well as product data.'),
        ('Google Shopping primarily matches products to queries via title keywords and GTIN completeness. ChatGPT Shopping evaluates product descriptions using the same LLM that processes the user’s query, meaning description quality, specificity, and factual accuracy are the primary relevance signals, not keyword density. A detailed, factual description that genuinely explains what the product is, what it’s made of, what it’s used for, and who it suits will significantly outperform a keyword-stuffed title with a thin description in ChatGPT placements.',
         'Google Shopping matches products to searches from your feed data, with titles carrying much of the weight. OpenAI ranks organic ChatGPT shopping results on availability, price, quality and whether you are the maker or primary seller, and its product feed ads take titles and descriptions straight from your feed. A detailed, factual description that explains what the product is, what it is made of, what it is for and who it suits therefore works as ad copy as well as product data.'),
        ('Yes. Trajekt was the first UK feed management platform to support the OpenAI JSONL format. We generate spec-compliant JSONL from your store data, deliver via SFTP automatically, validate every row before delivery, and enrich descriptions using Claude for LLM-optimised quality scoring. All plans include ChatGPT Shopping JSONL generation, including the free plan (up to 50 products).',
         "Yes. Trajekt generates feeds in OpenAI's product feed format from your store data, checks every row before delivery, delivers by SFTP on Growth and above, and can rewrite descriptions with AI Rules. Every plan includes ChatGPT feed generation, including the free plan (up to 50 products)."),
        ('The cost structure for OpenAI Ads had not been publicly detailed as of mid-2026, the platform was in beta with a limited set of partner merchants. The expectation, based on OpenAI&#8217;s statements, is that OpenAI Ads will operate on a cost-per-click or revenue-share model. Trajekt&#8217;s role is feed management, the feed cost is Trajekt&#8217;s subscription (starting at £0). OpenAI Ads spend itself will be a separate billing relationship with OpenAI.',
         'You set your own budget in Ads Manager. Campaigns bill per 1,000 impressions (CPM) or per click (CPC), or optimise towards conversions while billing on clicks or impressions. The minimum daily budget for an account billed in sterling is £15. Trajekt&#8217;s part is the feed, covered by your Trajekt plan from £0; ad spend is billed separately by OpenAI.'),
        ('The cost structure for OpenAI Ads had not been publicly detailed as of mid-2026, the platform was in beta with a limited set of partner merchants. The expectation, based on OpenAI’s statements, is that OpenAI Ads will operate on a cost-per-click or revenue-share model. Trajekt’s role is feed management, the feed cost is Trajekt’s subscription (starting at £0). OpenAI Ads spend itself will be a separate billing relationship with OpenAI.',
         'You set your own budget in Ads Manager. Campaigns bill per 1,000 impressions (CPM) or per click (CPC), or optimise towards conversions while billing on clicks or impressions. The minimum daily budget for an account billed in sterling is £15. Trajekt’s part is the feed, covered by your Trajekt plan from £0; ad spend is billed separately by OpenAI.'),
        ('OpenAI uses JSONL format (JSON Lines, one JSON object per line, one product per line) delivered via SFTP. The required fields are: item_id, title, description, link, image_link, price, and availability. Additional recommended fields include brand, condition, gtin, and product_type. Trajekt generates this format automatically from your Shopify or WooCommerce product data and validates each row against the spec before SFTP delivery.',
         "OpenAI's product feed schema accepts JSONL and delimited files such as CSV, and Ads Manager feeds are uploaded as CSV or TXT, from a hosted HTTPS URL or by SFTP. The required fields are item_id, title, description, url, brand, seller_name, image_url, price, availability, target_countries and store_country. Trajekt generates this format from your Shopify or WooCommerce product data and checks each row before delivery."),
        ("OpenAI Ads are sponsored product placements that appear within ChatGPT shopping responses. When a user asks ChatGPT for product recommendations, sponsored listings may appear alongside organic results. The product data comes from merchants' JSONL product feeds submitted to OpenAI's merchant programme.",
         "OpenAI Ads are paid placements shown below ChatGPT's answer, labelled as sponsored and kept separate from it. Products recommended inside the answer are organic, not ads. Product feed ads are built from a catalogue feed uploaded to Ads Manager."),
        ('OpenAI Ads are sponsored product placements that appear within ChatGPT shopping responses. When a user asks ChatGPT for product recommendations, sponsored listings may appear alongside organic results. The product data comes from merchants&#x27; JSONL product feeds submitted to OpenAI&#x27;s merchant programme.',
         'OpenAI Ads are paid placements shown below ChatGPT&#x27;s answer, labelled as sponsored and kept separate from it. Products recommended inside the answer are organic, not ads. Product feed ads are built from a catalogue feed uploaded to Ads Manager.'),
        ('OpenAI Ads appear within conversational AI responses rather than a dedicated shopping tab. Placement eligibility is determined by product feed data and LLM relevance scoring rather than keyword bidding. Description quality functions like a quality score, well-written, factual descriptions improve both organic and paid placement.',
         'ChatGPT ads appear below the answer rather than in a dedicated shopping tab, and they are matched to the conversation rather than to keyword lists. OpenAI has not published an auction formula. Product feed ads take titles and descriptions straight from your feed, so clear, factual descriptions matter.'),
        ('OpenAI Ads use the same JSONL product feed as organic ChatGPT Shopping. Required fields include: item_id, title, description, link, image_link, price, and availability. The feed is delivered to OpenAI via SFTP on a scheduled basis. Trajekt generates and delivers this feed automatically from your Shopify or WooCommerce store.',
         "Product feed ads use a feed uploaded to Ads Manager as CSV or TXT, from a hosted HTTPS URL or by SFTP, following OpenAI's product feed schema. Required fields include item_id, title, description, url, brand, image_url, price and availability. It is separate from organic ChatGPT shopping. Trajekt generates and delivers this feed from your Shopify or WooCommerce store."),
        ("Trajekt connects your ecommerce store to OpenAI's merchant programme: it generates a spec-compliant JSONL product feed, delivers it via SFTP on a daily schedule, validates each row against OpenAI's spec before delivery, and enriches product descriptions using AI for better LLM relevance scoring in both organic and paid ChatGPT placements.",
         "Trajekt connects your store, generates a product feed in OpenAI's format, checks each row before delivery, delivers it by SFTP on Growth and above, and can rewrite product descriptions with AI Rules so the copy that appears in your ads is clear and factual."),
        ('Trajekt connects your ecommerce store to OpenAI&#x27;s merchant programme: it generates a spec-compliant JSONL product feed, delivers it via SFTP on a daily schedule, validates each row against OpenAI&#x27;s spec before delivery, and enriches product descriptions using AI for better LLM relevance scoring in both organic and paid ChatGPT placements.',
         'Trajekt connects your store, generates a product feed in OpenAI&#x27;s format, checks each row before delivery, delivers it by SFTP on Growth and above, and can rewrite product descriptions with AI Rules so the copy that appears in your ads is clear and factual.'),
        ('Get into OpenAI Ads before your competitors do',
         'Get your feed ready for ChatGPT ads'),
    ],
    # ------------------------------------------------------------------------------------------
    # AI feed rules. Removed '30% average CTR improvement' and '10,000 products enriched per hour'
    # (no source, no benchmark). Replaced with Trajekt product facts stated on /pricing (AI Rules on every
    # plan as pay-as-you-go credits; cached results, unchanged products use no credits).
    # ------------------------------------------------------------------------------------------
    'ai-product-feed-rules.html': [
        ('<span class="hi">30%</span></div><div class="stat-lbl">average CTR improvement from AI-enriched product titles and descriptions</div>',
         '<span class="hi">Every plan</span></div><div class="stat-lbl">includes AI Rules, Free and Starter too, billed as pay-as-you-go credits</div>'),
        ('<span class="hi">10,000</span></div><div class="stat-lbl">products enriched per hour with Trajekt\'s AI Rules engine</div>',
         '<span class="hi">Cached</span></div><div class="stat-lbl">results are reused, so unchanged products never use credits</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Pinterest. Sources: DataReportal 'Pinterest users, stats, data and trends' (18.2m UK ad reach,
    # Oct 2026) and Pinterest Business Help Centre 'Data source specification' (7 required fields,
    # item_group_id for variants, main image at least 1000 x 1500), via
    # _build/blog/pinterest-shopping-uk-guide.json. Removed: 14M UK users, 72% purchased (untraceable),
    # 100x100 minimum (out of date), 'vertical outperforms square' (unsourced).
    # ------------------------------------------------------------------------------------------
    'pinterest-product-feed.html': [
        ('Pinterest reaches 14 million UK users each month, with 72% reporting a purchase they discovered on the platform.',
         "Pinterest's ad tools showed 18.2 million UK users reachable with ads in October 2026, according to DataReportal."),
        ('</svg> 14M UK Pinterest users monthly</span>',
         '</svg> 18.2M UK ad reach (DataReportal)</span>'),
        ('<span class="hi">14M</span></div><div class="stat-lbl">monthly active Pinterest users in the UK</div>',
         '<span class="hi">18.2M</span></div><div class="stat-lbl">UK users reachable with Pinterest ads, October 2026 (DataReportal)</div>'),
        ('<span class="hi">72%</span></div><div class="stat-lbl">of Pinterest users have bought something they discovered on the platform</div>',
         '<span class="hi">7</span></div><div class="stat-lbl">required catalogue fields, plus item_group_id for variants</div>'),
        ('recommended image ratio, vertical images outperform square on Pinterest',
         'recommended image ratio for Pinterest shopping ads (1000 x 1500 pixels)'),
        ('Minimum: 100x100px (too small for performance).',
         "Pinterest's specification sets a minimum of 1000 x 1500 pixels for the main image, so smaller square packshots fall short."),
        ('Strongly recommended: google_product_category, item_group_id,',
         'item_group_id is required for variants. Strongly recommended: google_product_category,'),
    ],
    # ------------------------------------------------------------------------------------------
    # Feed disapprovals. Sources: Google Merchant Center Help (image_link spec: 500 x 500 minimum from
    # 31 Jan 2027; website check up to 12 hours; account reviews 3 to 7 working days / up to 7 days),
    # via _build/blog/google-shopping-disapprovals.json. Removed: '60% from 3 issues', '24-48h review',
    # '24-72 hours', 100x100 / 250x250 minimums, '0 disapprovals' guarantee (unsourced).
    # ------------------------------------------------------------------------------------------
    'feed-disapprovals.html': [
        ('<span class="hi">60%</span></div><div class="stat-lbl">of product disapprovals are caused by just 3 issues: price, availability, and image quality</div>',
         '<span class="hi">500 x 500</span></div><div class="stat-lbl">pixel image minimum for all products from 31 January 2027 (Google)</div>'),
        ('<span class="hi">24-48h</span></div><div class="stat-lbl">typical review time after fixing a disapproval and resubmitting</div>',
         '<span class="hi">12 hours</span></div><div class="stat-lbl">maximum wait for a website check you request after fixing a price, stock or page issue</div>'),
        ('<span class="hi">0</span></div><div class="stat-lbl">disapprovals Trajekt allows through from avoidable field issues</div>',
         '<span class="hi">3 to 7</span></div><div class="stat-lbl">working days for a typical account review, per Google\'s help pages</div>'),
        ('Most Google Merchant Center disapprovals are caused by the same 10 issues.',
         'Most Google Merchant Center disapprovals come from a short list of causes.'),
        ('image is smaller than the minimum (100x100px for non-apparel, 250x250px for apparel),',
         "image is smaller than Google's minimum (Google's image_link page now states 500 x 500 pixels for all products from 31 January 2027),"),
        ('After fixing a disapproval and resubmitting your feed, Google typically reviews within 24-48 hours for most disapproval types. Policy-related disapprovals (prohibited products, misrepresentation) may take longer. Item-level fixes through Merchant Center UI can sometimes process faster than full feed resubmissions.',
         "It depends on the issue. For price, availability or landing page issues you can request a website check from the product's Needs attention section, and Google says it can take up to 12 hours. Product data fixes clear after Google next processes your updated feed and recrawls the page. Account reviews take longer: Google's pages give 3 to 7 working days, or up to about 7 days."),
        ('After fixing the underlying issue and submitting an updated feed, Merchant Center processes most disapprovals within 24-72 hours. Policy violations requiring a formal review request take longer, typically 3-7 business days.',
         "Data fixes clear after Google next processes your updated feed and recrawls the page, and a requested website check takes up to 12 hours. Account reviews take longer: Google's pages give 3 to 7 working days, or up to about 7 days."),
    ],
    # ------------------------------------------------------------------------------------------
    # OnBuy. Sources: OnCommerce UK seller pricing page (15% standard sales fee from 4 Feb 2026, 7% to
    # 20% by category, GBP 0.25 minimum, plans GBP 25 / 69 / 249, no listing fees) and OnBuy press office
    # (21 markets), via _build/blog/onbuy-uk-marketplace-guide.json. Removed: 5-9% commission, UK-only,
    # 38M / 35M products, 5M+ buyers, 'fastest-growing' (company claims or out of date).
    # ------------------------------------------------------------------------------------------
    'onbuy-product-feed.html': [
        ("List your products on OnBuy, the UK's fastest-growing online marketplace.",
         'List your products on OnBuy, the UK-founded marketplace that now sells into 21 markets.'),
        ("Get your products on the <em>UK's fastest-growing marketplace</em>",
         'Get your products on <em>OnBuy</em>'),
        ("OnBuy is a UK-founded, UK-focused marketplace with 38 million products and growing. Unlike Amazon, OnBuy charges no listing fees and doesn't sell its own products.",
         'OnBuy is a UK-founded marketplace that now lists into 21 markets from one seller account. It sells no stock of its own and charges no listing fees: you pay a monthly plan and a fee on each sale.'),
        ('<span class="hi">38M</span></div><div class="stat-lbl">products listed on OnBuy across all categories</div>',
         '<span class="hi">15%</span></div><div class="stat-lbl">standard OnBuy sales fee since 4 February 2026, 7% to 20% by category</div>'),
        ('<span class="hi">0%</span></div><div class="stat-lbl">listing fees, OnBuy charges commission on sales only</div>',
         '<span class="hi">£0</span></div><div class="stat-lbl">listing fees. Plans run from £25 a month, plus a fee on each sale</div>'),
        ('<span class="hi">5M+</span></div><div class="stat-lbl">registered UK buyers on OnBuy</div>',
         '<span class="hi">21</span></div><div class="stat-lbl">markets reachable from one OnCommerce seller account</div>'),
        ("OnBuy is a UK-founded online marketplace launched in 2016. Unlike Amazon, OnBuy doesn't sell its own products, every item is sold by third-party merchants. OnBuy charges no listing fees, only a commission on sales (typically 5-9% depending on category). It focuses exclusively on the UK market with 5 million+ registered buyers.",
         "OnBuy is a UK-founded online marketplace launched in 2016. Unlike Amazon, OnBuy doesn't sell its own products, every item is sold by third-party merchants. It charges no listing fees: sellers pay a monthly plan from £25 and a sales fee, 15% for most products since 4 February 2026. It is now run by OnCommerce and sells into 21 markets."),
        ('OnBuy commission rates vary by category: electronics typically 5%, fashion 8-9%, sports & outdoors 7%, home & garden 8%. OnBuy charges no monthly fee or listing fee, only a percentage of each completed sale. This makes it low-risk to list your entire catalogue.',
         'The standard sales fee is 15% of the total price including delivery, effective from 4 February 2026. Some categories differ, from 7% for consumer electronic devices and large appliances to 20% for jewellery, with a minimum of £0.25 per product. There are no listing fees, but every seller pays a monthly plan: Standard £25, Partner £69 or Professional £249.'),
        ('Yes, OnBuy is growing fast in the UK as an Amazon alternative. Its no-listing-fee model means low risk to list. It attracts price-conscious UK buyers and has partnerships with Google Shopping and cashback sites. For merchants already selling on Amazon, OnBuy is a natural complement with minimal additional setup effort.',
         "It can be, if your products have clean barcodes. OnBuy's standard 15% fee matches Amazon UK's everything else rate, so the case is extra demand rather than lower cost. OnBuy positions itself as a cashback marketplace and now reaches 21 markets from one account. For merchants already selling on Amazon, the same barcoded product data carries across with little extra setup."),
        ('OnBuy is currently UK-only. All listings are in GBP and target UK buyers. There is no international expansion announced yet, making it exclusively a UK channel.',
         'No. OnBuy added 12 European markets in September 2025 and 8 more in March 2026, so a seller account now reaches 21 countries. OnCommerce, the company that runs OnBuy, also lets eligible sellers list on easyShop and Comet from the same account.'),
        ('Lite, Standard, or Advanced)',
         'Standard, Partner or Professional)'),
        ("OnBuy is the UK's fastest-growing marketplace with 35 million products.",
         'OnBuy is a UK-founded marketplace that now sells into 21 markets.'),
        ('OnBuy is the UK&#x27;s fastest-growing marketplace with 35 million products.',
         'OnBuy is a UK-founded marketplace that now sells into 21 markets.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Vehicle ads guide. Sources: Google Merchant Center Help on vehicle ads (open beta in UK, 10 eligible
    # vehicles, review up to 5 business days, data quality review 3 to 5 working days, image rules,
    # categories 920 / 4243, US-only trailer expansion May 2026) and Meta Automotive Ads reference
    # (vehicle_id required, vin optional, up to 20 images, rv_camper / trailer types), via
    # _build/blog/google-vehicle-ads-uk-guide.json, vehicle-ads-google-vs-meta.json and
    # advertise-leisure-vehicles-online.json. Removed: 73%, 30%, 24-48h, GBP 0.50-3.00 CPCs,
    # 1200x900 minimum, 'tested with UK caravan dealer data'.
    # ------------------------------------------------------------------------------------------
    'vehicle-ads-guide.html': [
        ('<span class="hi">73%</span></div><div class="stat-lbl">of UK car buyers use Google to research their purchase</div>',
         '<span class="hi">10</span></div><div class="stat-lbl">eligible vehicles Google needs before its initial policy review</div>'),
        ('<span class="hi">30%</span></div><div class="stat-lbl">of UK car buyers research on social media before purchasing</div>',
         '<span class="hi">20 vs 11</span></div><div class="stat-lbl">maximum images per vehicle: Meta vs Google (1 main plus 10)</div>'),
        ('<span class="hi">24-48h</span></div><div class="stat-lbl">review time for new Google Vehicle Ads after feed submission</div>',
         '<span class="hi">5 days</span></div><div class="stat-lbl">typical upper limit for Google\'s initial policy review, in business days</div>'),
        ('Running both consistently outperforms either alone.',
         'Running both covers buyers who are searching and buyers who are still browsing.'),
        ('For Meta, VIN is required in the spec but UK dealers typically use an internal reference. Trajekt handles this automatically.',
         'For Meta, vehicle_id is required and vin is optional, so UK dealers can use their stock number. Trajekt handles this automatically.'),
        ('Google Merchant Center account with Vehicle Ads enabled, Google Business Profile',
         "a dedicated Google Merchant Center account allowlisted for vehicle ads (the UK is an open beta, so you apply through Google's contact form), Google Business Profile"),
        ('make, model, year, condition, price, image_link, store_code, and unique vehicle ID. The store_code must match your Business Profile location.',
         "brand (the make), model, year, condition, price, image_link, store_code and a unique vehicle id. The store_code must match your Business Profile location, and Google's initial review needs at least 10 eligible vehicles."),
        ("Yes. Both Google Vehicle Ads and Meta Automotive Inventory Ads support all vehicle types including caravans, motorhomes, campervans, and other recreational vehicles. They're not limited to cars and trucks. Trajekt has been specifically tested with UK caravan and motorhome dealer inventory data.",
         "Mostly. Meta's vehicles catalogue has native rv_camper and trailer types, so motorhomes, campervans and caravans all fit. Google's vehicle spec lists camper vans (920) and travel trailers (4243) as supported categories, but its only dated expansion to towed trailers was for the US, so confirm which leisure types are eligible when you apply for the UK open beta."),
        ('Google Vehicle Ads use a CPC model within Google Ads campaigns. You set bids at the vehicle group level (similar to product groups in Shopping campaigns). Pricing depends on competition in your market, car dealer CPCs typically range from £0.50 to £3.00+ per click depending on vehicle type and location.',
         'Google Vehicle Ads run in Performance Max or Standard Shopping campaigns, and you pay through the auction like other Google Ads. Google does not publish UK vehicle click prices, and they depend on vehicle type, location and competition, so set bids from your own cost per enquiry.'),
        ('For Google Vehicle Ads: exterior front three-quarter view on a clean background, at least 1200x900px. For Meta: exterior shots from multiple angles, interior, and detail shots. Include as many high-quality images as each platform supports, Google accepts up to 10 additional images; Meta accepts image[0] through image[2] as standard.',
         'For Google Vehicle Ads: a front-to-side exterior view at roughly 45 degrees as the main image, at least 500 x 500 pixels and ideally 1500 x 1500 or larger, with no watermarks, logos or text. For Meta: exterior shots from multiple angles, interior and detail shots. Google accepts up to 10 additional images; Meta accepts up to 20 images per vehicle.'),
        ('Google Vehicle Ads: after submitting your feed, allow 24-48 hours for review and indexing. New vehicle listings after that point typically go live within a few hours. Meta AIA: catalogue processing is typically same-day, but ad delivery optimisation may take a few days to warm up.',
         'Google Vehicle Ads: once allowlisted, the initial policy review needs at least 10 eligible vehicles and typically takes up to 5 business days, and a separate data quality review can take 3 to 5 working days from upload. After that, new vehicles are picked up as your feed refreshes. Meta needs no allowlist for the standard website destination, but delivery depends on pixel events matching your catalogue.'),
    ],
    # ------------------------------------------------------------------------------------------
    # WooCommerce to Google Shopping. Sources: WooCommerce 9.2 release (Aug 2024, core 'GTIN, UPC, EAN or
    # ISBN' field), WooCommerce variable product docs (variations do not inherit GTIN) and Google for
    # WooCommerce plugin docs (attribute mapping, names sent unchanged, no custom labels, no feed URL),
    # via _build/blog/woocommerce-google-shopping-guide.json. Removed: 'no native barcode field' and
    # 'plugin does not export custom attribute GTINs' (out of date since 2024).
    # ------------------------------------------------------------------------------------------
    'woocommerce-google-shopping.html': [
        ("WooCommerce's native Google integration misses GTINs, custom attributes, and proper variable product handling.",
         'The free Google for WooCommerce plugin sends your product names unchanged, has no custom labels and gives you no feed URL for other channels.'),
        ('</span> Custom attribute GTINs/EANs not exported</div>',
         '</span> Product names sent unchanged</div>'),
        ('</span> Variable products handled inconsistently</div>',
         '</span> No feed URL for other channels</div>'),
        ("WooCommerce doesn't have a native barcode field, so most stores add GTINs via a custom attribute that doesn't flow through to basic feed exports.",
         "WooCommerce 9.2 (August 2024) added a core GTIN, UPC, EAN or ISBN field, but many stores still hold barcodes in a custom attribute or an older plugin field, and a variation does not inherit its parent's GTIN."),
        ("WooCommerce's built-in Google Listings & Ads plugin syncs basic product data but doesn't access custom attributes (where most stores put GTINs and brand data), has no rules engine for title optimisation, doesn't support custom labels, and handles variable products inconsistently.",
         "The free Google for WooCommerce plugin (formerly Google Listings & Ads) syncs product data, including the core GTIN field, but sends product names unchanged, has no rules engine for title optimisation, doesn't support custom labels and produces no feed URL for other channels."),
    ],
    # ------------------------------------------------------------------------------------------
    # BigCommerce. Growth plan limit aligned with /pricing (25,000 products; Agency unlimited). Removed
    # '60K+ BigCommerce stores in the UK' (unsourced); replaced with BigCommerce's 600-variant limit
    # (BigCommerce Help Center, via _build/blog/bigcommerce-feed-management.json).
    # ------------------------------------------------------------------------------------------
    'bigcommerce-product-feed.html': [
        ('<span class="hi">60K+</span></div><div class="stat-lbl">BigCommerce stores in the UK</div>',
         '<span class="hi">600</span></div><div class="stat-lbl">maximum variants per BigCommerce product, each a separate feed row</div>'),
        ('<span class="hi">50K</span></div><div class="stat-lbl">products per feed supported on Growth plan</div>',
         '<span class="hi">25,000</span></div><div class="stat-lbl">products on the Growth plan, unlimited on Agency</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Awin. Awin's column descriptions define parent_product_id as the product ID of other bundled
    # products, not a variant group (via _build/blog/awin-affiliate-feed-guide.json). No '225,000+
    # publishers' or '3 to 5 business day review' claims found on this page.
    # ------------------------------------------------------------------------------------------
    'awin-product-feed.html': [
        ('<td>Groups variants such as sizes and colours under one product.</td>',
         '<td>Product ID of other products in a bundle. Not a variant group: send sizes and colours as separate rows.</td>'),
        ('<h3>Identifiers and variants</h3><p>EAN or GTIN for comparison matching, <code>parent_product_id</code> for variants, and a <code>currency</code> column for every market.</p>',
         '<h3>Identifiers and variants</h3><p>EAN or GTIN for comparison matching, one row per size and colour with the size and colour columns filled, and a <code>currency</code> column for every market.</p>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Perplexity. Sources: Perplexity 'Shop like a Pro' (18 Nov 2024) and 'Shopping that puts you first'
    # (25 Nov 2025) posts and Perplexity crawler docs, via _build/blog/ai-commerce-rise-of-conversational.json:
    # free Merchant Program via sign-up form, US first, no published feed specification, robots.txt
    # changes about 24 hours. Removed: 'accepts Google Shopping XML', 15M+ users, 40% commercial intent,
    # '15 million to 100+ million', 'fastest-growing', first-mover claims (unsourced).
    # ------------------------------------------------------------------------------------------
    'perplexity-product-feed.html': [
        ("Trajekt prepares your product feed for Perplexity's merchant programme, using Google.",
         "Trajekt prepares your product feed for Perplexity's merchant programme."),
        ("Perplexity AI is one of the fastest-growing AI search engines, processing millions of shopping queries daily. Unlike ChatGPT's proprietary JSONL format, Perplexity accepts the standard Google Shopping feed format, meaning your existing Google feed can power Perplexity commerce with minimal extra work.",
         'Perplexity shows shoppable products and runs a free Merchant Program, joined through a sign-up form. It has not published a product feed specification or a UK shopping date, so confirm the format it accepts when you apply. Trajekt builds that feed from the same store data as your Google Shopping feed.'),
        ('</svg> Google Shopping format accepted</span>',
         '</svg> Free Merchant Program</span>'),
        ('</svg> Fastest-growing AI search engine</span>',
         '</svg> Crawler access checked</span>'),
        ('</svg> No separate format needed</span>',
         '</svg> Same source as your Google feed</span>'),
        ('<span class="hi">15M+</span></div><div class="stat-lbl">monthly active users on Perplexity AI globally</div>',
         '<span class="hi">24 hours</span></div><div class="stat-lbl">for a robots.txt change to apply, according to Perplexity</div>'),
        ('<span class="hi">40%</span></div><div class="stat-lbl">of Perplexity queries have commercial intent</div>',
         '<span class="hi">Nov 2025</span></div><div class="stat-lbl">shopping relaunched free for all US users, with PayPal-powered checkout</div>'),
        ('<span class="hi">Same format</span></div><div class="stat-lbl">as Google Shopping, minimal extra work to add Perplexity</div>',
         '<span class="hi">Not published</span></div><div class="stat-lbl">Perplexity feed specification, so confirm the format when you apply</div>'),
        ("<h3>Google format accepted</h3><p>Perplexity's merchant programme accepts Google Shopping format feeds, your existing Trajekt Google Shopping XML can power Perplexity commerce without a separate format.</p>",
         '<h3>Format confirmed on application</h3><p>Perplexity has not published a feed specification. Trajekt generates feeds from the same store data as your Google Shopping feed, so a Perplexity feed starts from clean data.</p>'),
        ("Perplexity's merchant programme accepts Google Shopping format feeds, specifically the RSS XML format used by Google Merchant Center. This is a significant advantage: if you're already running Google Shopping via Trajekt, your existing feed URL may be compatible with Perplexity's merchant programme with little additional work.",
         'Perplexity has not published a product feed specification. Its announcements describe a free Merchant Program joined through a sign-up form, with product discovery drawing on Shopify-powered stores and the web. If you apply, confirm the accepted format with Perplexity directly. A clean Google Shopping feed from Trajekt is a sensible starting point.'),
        ("ChatGPT Shopping uses OpenAI's proprietary JSONL format delivered via SFTP. Perplexity accepts Google Shopping XML format. This makes adding Perplexity much easier for merchants already on Google Shopping, one additional channel from your existing feed. ChatGPT requires a separate feed specification and SFTP setup.",
         'ChatGPT has a published product feed schema: JSONL or delimited files, delivered by upload, hosted URL or SFTP. Perplexity has not published one, so its accepted format has to be confirmed when you apply. In both cases the same clean product data does most of the work.'),
        ('Perplexity is growing fast, from 15 million to 100+ million users within a year. As AI search adoption grows, its commerce functionality will become increasingly important. Early adoption while the programme is new provides first-mover advantage, similar to early Google Shopping adoption in 2012.',
         'Not yet a proven one. Perplexity launched shopping in November 2024 and relaunched it as free for all US users in November 2025, but neither announcement names a UK date. Treat it as a channel to prepare for: allow PerplexityBot in robots.txt and keep your product pages and data accurate.'),
        ("Perplexity's merchant programme pricing model is evolving. As of 2026, there is no public pricing for organic product listings, Perplexity is focused on growing its commerce ecosystem.",
         'Perplexity describes its Merchant Program as free, and it has published no pricing for product listings.'),
        ("perplexity.ai/merchant or contact Perplexity's commerce team. The programme is expanding, early adoption is valuable for first-mover advantage as Perplexity's user base grows. Provide your Google Shopping compatible feed URL as part of the application.",
         "Perplexity's Merchant Program sign-up form, linked from its shopping announcements. Ask which feed format it accepts and whether UK stores are eligible yet, as its shopping features launched for US users first."),
    ],
    # ------------------------------------------------------------------------------------------
    # Google AI Mode. Sources: Google announcement of AI Mode UK rollout (28 Jul 2025), Google Search
    # Central 'AI features and your website' (Merchant Center feeds help, no special markup, inclusion
    # not guaranteed) and Ofcom 2026 (64% of UK adults used an AI chatbot in the last six months), via
    # _build/blog/ai-commerce-rise-of-conversational.json. Removed: '25% of UK searches', '3x more
    # likely to click', 'schema boosts AI Overview inclusion' (unsourced / contradicted by Google).
    # ------------------------------------------------------------------------------------------
    'google-ai-mode-feed.html': [
        ('AI Overviews now surface product recommendations directly in search results, powered by the same Google Merchant Center feed as standard Shopping ads.',
         'Google says AI Overviews and AI Mode can include product listings, and that Merchant Center feeds help products appear, the same feed as standard Shopping ads.'),
        ('</svg> Structured data matters more</span>',
         '</svg> No special AI markup needed</span>'),
        ('<span class="hi">25%</span></div><div class="stat-lbl">of UK Google searches now return AI Overview results</div>',
         '<span class="hi">64%</span></div><div class="stat-lbl">of UK adults used an AI chatbot in the last six months (Ofcom, 2026)</div>'),
        ('<span class="hi">3×</span></div><div class="stat-lbl">more likely to click AI-recommended products with complete feed data</div>',
         '<span class="hi">Jul 2025</span></div><div class="stat-lbl">Google began rolling out AI Mode in the UK (28 July)</div>'),
        ('<span class="hi">Schema</span></div><div class="stat-lbl">structured data on product pages boosts AI Overview inclusion</div>',
         '<span class="hi">No</span></div><div class="stat-lbl">special schema markup needed for AI features, per Google Search Central</div>'),
        ("Google's AI Overviews pull product data from Merchant Center. Your existing Trajekt Google Shopping feed already powers AI Mode product recommendations.",
         'Google Search Central says Merchant Center feeds can help products appear in AI Overviews and AI Mode, though inclusion is not guaranteed. Your Trajekt Google Shopping feed is that route in.'),
        ('Google AI Mode is rolling out globally including the UK. AI Overviews with product recommendations have been appearing in UK Google searches since 2024 and are expanding. UK merchants should ensure their Merchant Center feeds are optimised now as AI Mode becomes more prevalent.',
         'Yes. Google announced on 28 July 2025 that AI Mode was rolling out in the UK, as a tab on the results page and in the Google app. Google says AI Overviews and AI Mode draw on the Search index and that Merchant Center feeds help products appear, so a clean Merchant Center feed is the way in. In-chat checkout through AI Mode has not been announced for the UK.'),
        ('accepting Google format feeds)',
         'which has not published a feed specification)'),
    ],
    # ------------------------------------------------------------------------------------------
    # Caravans. Sources: Google vehicle data specification (category 4243 travel trailers), Google vehicle
    # ads overview (UK open beta) and 'Expansion to ATVs and non-motorised vehicles' (May 2026, US only);
    # Meta Automotive Ads reference (vehicle_type trailer, no VIN for trailers), via
    # _build/blog/advertise-leisure-vehicles-online.json. Removed: unqualified 'yes' on Google caravan
    # eligibility and 'most dealers reach more buyers for less' (unsourced).
    # ------------------------------------------------------------------------------------------
    'advertise-caravans.html': [
        ('and you pay for clicks, not per-listing classified fees.',
         'and you pay for clicks, not per-listing classified fees. Meta supports caravans as a vehicle type today; on Google, UK Vehicle Ads is an allowlisted open beta and towed caravans need confirming when you apply.'),
        ("Yes. Caravans are handled under the vehicle/other-inventory feed rather than the car VIN flow, so a registration plate isn't required. Trajekt maps caravan-specific fields (berths, layout, MTPLM) and handles the identifiers each channel needs.",
         "Possibly, but confirm it first. Google's vehicle spec lists travel trailers (category 4243) as supported, but UK Vehicle Ads is an allowlisted open beta and Google's only dated expansion to towed trailers, in May 2026, was for the US. Ask which leisure types are eligible when you apply. Meta is simpler: its vehicles catalogue has a trailer type and needs no VIN for trailers. Trajekt maps caravan-specific fields (berths, layout, MTPLM) and handles the identifiers each channel needs."),
        ('Most dealers find they reach more of the right buyers for less, and keep full control of the budget.',
         'You set the budget and can see exactly what each enquiry costs, so you can compare it with what the portals charge.'),
        ('Vehicle XML with correct UK handling. <span style="color:var(--blue)">Learn more',
         'Vehicle XML with correct UK handling. UK access is an open beta, so confirm caravan eligibility when you apply. <span style="color:var(--blue)">Learn more'),
        ('Automotive Inventory Ads from the same stock. <span style="color:var(--blue)">Learn more',
         'Automotive Inventory Ads from the same stock, using Meta\'s trailer vehicle type for caravans. <span style="color:var(--blue)">Learn more'),
    ],
    # ------------------------------------------------------------------------------------------
    # Kelkoo. Sources: Kelkoo Group company and product pages (founded in France 1999; 29 markets incl.
    # UK; Kelkoo, LeGuide, Ciao; Premium CSS Partner; lower-CPC claim with no figure; 3,000-character
    # description limit), via _build/blog/kelkoo-vs-google-shopping.json. Removed: 40M+ visitors, 90% in
    # purchase mode, 15 markets, '10-40p' CPC ranges, 'typically cheaper than Google', 'UK's leading'.
    # ------------------------------------------------------------------------------------------
    'kelkoo-feed.html': [
        ("Submit your products to Kelkoo, the UK's leading price comparison shopping engine.",
         'Submit your products to Kelkoo, the price comparison and shopping network that covers the UK.'),
        ("Kelkoo is one of the UK's largest price comparison and shopping discovery platforms, reaching millions of UK price-conscious shoppers every month.",
         'Kelkoo Group runs comparison sites and a publisher network, lists the United Kingdom among its 29 markets, and can also place your Google Shopping ads as a Premium CSS Partner.'),
        ('<span class="hi">40M+</span></div><div class="stat-lbl">monthly visitors across Kelkoo\'s European shopping network</div>',
         '<span class="hi">29</span></div><div class="stat-lbl">markets Kelkoo Group says it operates in, including the UK</div>'),
        ('<span class="hi">90%</span></div><div class="stat-lbl">of Kelkoo users are in active purchase decision mode</div>',
         '<span class="hi">1999</span></div><div class="stat-lbl">year Kelkoo was founded in France</div>'),
        ('<span class="hi">15</span></div><div class="stat-lbl">European markets available through Kelkoo\'s network</div>',
         '<span class="hi">3,000</span></div><div class="stat-lbl">character limit for Kelkoo descriptions (Google allows 5,000)</div>'),
        ('Kelkoo operates in 15 European markets. From one Trajekt connection, generate country-specific Kelkoo feeds for different European markets with localised pricing.',
         'Kelkoo Group says it operates in 29 markets. From one Trajekt connection, generate country-specific Kelkoo feeds with localised pricing.'),
        ('Yes. Kelkoo operates in 15 European markets: UK, France, Germany, Italy, Spain, Netherlands, Belgium, Sweden, Norway, Denmark, Finland, Austria, Switzerland, Poland, and Portugal.',
         'Yes. Kelkoo Group says it operates in 29 markets, including the UK.'),
        ('Kelkoo is a European price comparison shopping engine founded in France and operating in 15 European markets including the UK. It aggregates product listings from retailers and presents them to shoppers comparing prices. Unlike Google Shopping, Kelkoo specialises exclusively in price comparison and is particularly strong in the UK, France, Germany, and Scandinavia.',
         'Kelkoo is a price comparison and shopping network founded in France in 1999. Kelkoo Group runs comparison sites including Kelkoo, LeGuide and Ciao, sells traffic to retailers through its publisher network, and lists the UK among its 29 markets. It can also place Shopping ads on Google as a comparison shopping service (CSS).'),
        ("Kelkoo typically reaches more price-sensitive buyers who are further along in the purchase decision. Both charge CPC, but Kelkoo's inventory is typically cheaper than Google Shopping for the same categories.",
         "Kelkoo's own pages promise lower CPCs through its CSS bidding advantage but give no figure, so treat any saving as a sales claim until you see it in your own account."),
        ("CPC bids vary significantly by category. Electronics: 10-40p per click. Fashion: 15-50p. Sports: 15-40p. Home & garden: 10-30p. Start with Kelkoo's recommended bids for your category and optimise based on conversion rate.",
         "Kelkoo does not publish CPC ranges by category, and prices depend on your category and competition. Start with Kelkoo's recommended bids for your category and optimise based on conversion rate."),
        ('damaging your Kelkoo quality score and costing you',
         'costing you'),
        ("<em>UK's leading price comparison engine</em>",
         '<em>Kelkoo price comparison network</em>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Custom labels. Google Merchant Center 'Custom label 0 to 4' says values are not case-sensitive;
    # Microsoft Advertising requires an exact match (via _build/blog/custom-labels-advanced-guide.json).
    # No '20 to 40% ROAS' or '60 to 80% impression share' claims found on non-blog pages.
    # ------------------------------------------------------------------------------------------
    'custom-labels-guide.html': [
        ('Values are case-sensitive. Keep values simple and consistent:',
         'Merchant Center does not treat values as case-sensitive, but Microsoft Advertising needs an exact match, so keep values simple and consistent:'),
        ('<span class="hi">30%</span></div><div class="stat-lbl">average improvement in campaign efficiency from proper bid segmentation</div>',
         '<span class="hi">100</span></div><div class="stat-lbl">maximum characters per custom label value, with up to 1,000 unique values per label</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. ChatGPT claim. Source: Ofcom (18.9 million UK adults visited ChatGPT, August 2026). Removed unsourced '50M daily shopping queries', 'before any competitor' and 'already in the index'.
    # ------------------------------------------------------------------------------------------
    'about.html': [
        ('We launched ChatGPT Shopping JSONL feed support before any competitor. 50M daily shopping queries. UK rollout expanding through 2026. Trajekt merchants are already in the index.',
         "Trajekt builds OpenAI's product feed format alongside Google and Meta. Ofcom says 18.9 million UK adults visited ChatGPT in August 2026."),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. ChatGPT claim (Ofcom 18.9 million, August 2026); stats strip 8h/40% (no source) replaced with Trajekt plan specs from /pricing.
    # ------------------------------------------------------------------------------------------
    'for-agencies.html': [
        ('ChatGPT processes 50 million shopping queries every day. UK access is rolling out in 2026.',
         'Ofcom says 18.9 million UK adults visited ChatGPT in August 2026. ChatGPT ads are now live in the UK.'),
        ('<span class="hi">8h</span></div><div class="stat-lbl">average hours per week agencies spend on manual feed management tasks</div>',
         '<span class="hi">Unlimited</span></div><div class="stat-lbl">products on the Agency plan, refreshed twice daily</div>'),
        ('<span class="hi">40%</span></div><div class="stat-lbl">of PPC agencies say feed quality is the biggest barrier to Shopping performance</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. ChatGPT claim (Ofcom); Awin '225,000+ UK publishers' removed (no current Awin source); stat 8h (no source) replaced with the 90-day free offer from /pricing.
    # ------------------------------------------------------------------------------------------
    'for-ecommerce.html': [
        ('ChatGPT Shopping is emerging rapidly, 50M daily queries with UK rollout in 2026.',
         'ChatGPT is a newer channel: Ofcom says 18.9 million UK adults visited it in August 2026.'),
        ('Awin extends reach across 225,000+ UK publishers.',
         'Awin adds reach through its network of affiliate publishers.'),
        ('<span class="hi">8h</span></div><div class="stat-lbl">average hours per week ecommerce managers spend on feed management</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. Channel list and TikTok FAQ. Sources: Ofcom Online Nation 2026 (TikTok 29.7m UK adults), DataReportal (Pinterest 18.2m UK ad reach), Ofcom (ChatGPT 18.9m), TikTok catalogue spec (sku_id, price with currency code, 150-character titles). Removed 67%, 20M, 14M, 225K+, 50M daily queries, separate currency column, 60-character titles.
    # ------------------------------------------------------------------------------------------
    'for-fashion.html': [
        ('#fyp fashion, 20M UK users',
         'short video, 29.7M UK adults (Ofcom, May 2026)'),
        ('2:3 vertical images, 14M UK users',
         '2:3 vertical images, 18.2M UK ad reach (DataReportal)'),
        ('225K+ UK publishers, fashion blogs',
         'affiliate publishers and fashion blogs'),
        ('50M daily queries, UK rollout 2026',
         '18.9M UK adults visited in August 2026 (Ofcom)'),
        ('TikTok Shop is particularly effective for fashion, 67% of UK TikTok users report the app influenced a purchase decision, and fashion is one of the top-performing categories. Trajekt generates TikTok Shop CSV with the correct format (separate currency column, 60-character optimised titles, video_link field support)',
         "Ofcom puts TikTok's UK adult reach at 29.7 million in May 2026, and fashion suits its short-video format. Trajekt generates the TikTok catalogue feed in the correct format (sku_id as the identifier, prices with a currency code, titles within the 150-character limit, video_link support)"),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. CSS saving. Google says its own CSS keeps a margin but does not publish it; the '20%' figure is CSS sales material (via _build/blog/kelkoo-vs-google-shopping.json).
    # ------------------------------------------------------------------------------------------
    'google-merchant-center.html': [
        ('receive a CPC reduction that passes approximately 20% savings to the advertiser.',
         "can pay less per click, because Google Shopping, Google's own CSS, keeps a margin that other CSSs do not. Google does not publish the size of that margin, so treat any quoted saving as a sales claim until you see it in your own account."),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. Removed unsourced '25-35% CTR' research claim and '50M daily queries'; ChatGPT reach from Ofcom (18.9 million UK adults, August 2026).
    # ------------------------------------------------------------------------------------------
    'product-feed-management-software.html': [
        ('Research consistently shows 25-35% CTR improvements from feed optimisation alone.',
         'Better titles, identifiers and categories help Google match products to more relevant searches.'),
        ('50M daily queries, most tools miss this entirely.',
         'Ofcom says 18.9 million UK adults visited ChatGPT in August 2026.'),
        ('With 50M daily ChatGPT shopping queries and UK rollout in progress, this is the most important channel most feed tools are missing.',
         "With 18.9 million UK adults visiting ChatGPT in August 2026 (Ofcom), it is worth checking whether your feed tool supports OpenAI's product feed format."),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. Removed unsourced 30%+ impressions, 25-40% CTR, 30% CTR stat, '60% misled' (no source found per _build/blog/why-incorrect-product-data-costs-you.json), GBP 286B, 50M. Replacements: Google 150-character titles and 500 x 500 image minimum from 31 January 2027 (Google Merchant Center Help via blog JSON), ONS 29.2% online share October 2026 (fetched), Ofcom ChatGPT 18.9m.
    # ------------------------------------------------------------------------------------------
    'product-feed-optimisation.html': [
        ('can increase impressions by 30%+ and significantly improve CTR.',
         'helps Google match the product to more relevant searches.'),
        ('Research consistently shows 25-40% CTR improvement from title optimisation alone.',
         'Clear titles help shoppers and Google understand the product.'),
        ('<span class="hi">30%</span></div><div class="stat-lbl">average CTR increase from optimised product titles and descriptions</div>',
         '<span class="hi">150</span></div><div class="stat-lbl">characters Google allows in a product title, room for the words shoppers search</div>'),
        ('<span class="hi">60%</span></div><div class="stat-lbl">of UK shoppers felt misled after encountering incorrect product data</div>',
         '<span class="hi">500 x 500</span></div><div class="stat-lbl">pixel minimum for Google product images from 31 January 2027</div>'),
        ('<span class="hi">£286B</span></div><div class="stat-lbl">UK ecommerce market in 2026, feed quality directly impacts your share</div>',
         '<span class="hi">29.2%</span></div><div class="stat-lbl">of GB retail sales were made online in October 2026 (ONS)</div>'),
        ('<span class="hi">50M</span></div><div class="stat-lbl">ChatGPT shopping queries daily, each needs clean, structured product data</div>',
         '<span class="hi">18.9M</span></div><div class="stat-lbl">UK adults visited ChatGPT in August 2026 (Ofcom), another channel that reads your feed</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. Stats strip: 30% CTR, GBP 906B and '60% misled' had no source. Replaced with Google 150-character titles, ONS 29.2% (October 2026, fetched) and Google 500 x 500 image minimum from 31 January 2027.
    # ------------------------------------------------------------------------------------------
    'google-shopping-feed.html': [
        ('<span class="hi">30%</span></div><div class="stat-lbl">average CTR increase from optimised Google Shopping titles and descriptions</div>',
         '<span class="hi">150</span></div><div class="stat-lbl">characters Google allows in a product title, room for the words shoppers search</div>'),
        ('<span class="hi">£906B</span></div><div class="stat-lbl">projected UK ecommerce market by 2030, Shopping ads drive a huge share</div>',
         '<span class="hi">29.2%</span></div><div class="stat-lbl">of GB retail sales were made online in October 2026 (ONS)</div>'),
        ('<span class="hi">60%</span></div><div class="stat-lbl">of customers felt misled after encountering incorrect product data online</div>',
         '<span class="hi">500 x 500</span></div><div class="stat-lbl">pixel minimum for Google product images from 31 January 2027</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. Removed unsourced '25-40%' and '30%+' CTR claims and the 30% stat; Meta 200-character title limit from _build/blog/product-titles-guide.json.
    # ------------------------------------------------------------------------------------------
    'product-title-optimisation.html': [
        ('Studies show 25-40% CTR improvement from properly structured titles. The title',
         'Titles matter more than most fields. The title'),
        ('The best merchants optimise titles specifically for Shopping, and see 30%+ CTR improvements as a result.',
         'The best merchants write titles specifically for Shopping.'),
        ('<span class="hi">30%</span></div><div class="stat-lbl">average CTR improvement from well-optimised Google Shopping titles</div>',
         '<span class="hi">200</span></div><div class="stat-lbl">character title limit in Meta catalogues, so one title rarely suits every channel</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. Stats 30% match quality and 60% of disapprovals had no source. Replaced with Google identifier specs from _build/blog/gtin-mpn-ean-which-identifiers.json.
    # ------------------------------------------------------------------------------------------
    'gtin-mpn-ean-guide.html': [
        ('<span class="hi">30%</span></div><div class="stat-lbl">improvement in match quality when GTINs are submitted correctly</div>',
         '<span class="hi">14</span></div><div class="stat-lbl">maximum GTIN digits Google accepts (8, 12, 13 or 14)</div>'),
        ('<span class="hi">60%</span></div><div class="stat-lbl">of Google Shopping disapprovals involve incorrect or missing identifiers</div>',
         '<span class="hi">70</span></div><div class="stat-lbl">maximum characters for brand and mpn in Google</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. Stats 3.5B, 30% ROAS and 60% social discovery had no source. Replaced with Meta catalogue specs from _build/blog/product-titles-guide.json (200-character titles) and product-images-feed-guide.json (50 extra images).
    # ------------------------------------------------------------------------------------------
    'meta-shopping-feed.html': [
        ('<span class="hi">3.5B</span></div><div class="stat-lbl">daily active users across Meta\'s family of apps</div>',
         '<span class="hi">2</span></div><div class="stat-lbl">apps, Facebook and Instagram, served from one catalogue</div>'),
        ('<span class="hi">30%</span></div><div class="stat-lbl">average ROAS improvement from accurate, complete catalogues</div>',
         '<span class="hi">200</span></div><div class="stat-lbl">character title limit in Meta catalogues</div>'),
        ('<span class="hi">60%</span></div><div class="stat-lbl">of UK shoppers discover new products via social media</div>',
         '<span class="hi">50</span></div><div class="stat-lbl">extra images Meta\'s catalogue accepts per item</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. '250K+ SKUs in Trajekt's largest plan' contradicted /pricing (Agency is unlimited); '29% of top 10,000 sites' had no source. Adobe 2.4.7 support date from _build/blog/magento-product-feed-pitfalls.json.
    # ------------------------------------------------------------------------------------------
    # magento-product-feed.html: page rebuilt as a bespoke page (_build/pages), Dec 2026.
    # ------------------------------------------------------------------------------------------
    # Sweep. 'Unlimited products on Growth and Pro' contradicted /pricing (25,000 and 100,000). '28%' and '1M+ UK stores' had no source.
    # ------------------------------------------------------------------------------------------
    'woocommerce-product-feed.html': [
        ('<span class="hi">Unlimited</span></div><div class="stat-lbl">products supported, no catalogue size limits on Growth and Pro plans</div>',
         '<span class="hi">100,000</span></div><div class="stat-lbl">products on Pro and unlimited on Agency (25,000 on Growth)</div>'),
        ('<span class="hi">28%</span></div><div class="stat-lbl">of all ecommerce websites globally run on WooCommerce</div>',
         '<span class="hi">2&#215;</span></div><div class="stat-lbl">daily automatic refresh on Growth and above</div>'),
        ('<span class="hi">1M+</span></div><div class="stat-lbl">WooCommerce stores in the UK</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
        ('WooCommerce doesn&#8217;t have a native barcode field in all versions. Trajekt maps your custom barcode/EAN attribute directly to the gtin feed field via a rule.',
         'WooCommerce 9.2 (August 2024) added a core GTIN, UPC, EAN or ISBN field, but many stores still hold barcodes in a custom attribute or plugin field. Trajekt maps whichever field holds the barcode to gtin via a rule.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. '500K+ UK stores, the UK's largest ecommerce platform' and '7,000+ metafields' had no source. Shopify limits from _build/blog/shopify-feed-management.json.
    # ------------------------------------------------------------------------------------------
    'shopify-product-feed.html': [
        ('<span class="hi">500K+</span></div><div class="stat-lbl">Shopify stores in the UK, the UK\'s largest ecommerce platform</div>',
         '<span class="hi">2,048</span></div><div class="stat-lbl">maximum variants per Shopify product, across up to 3 options</div>'),
        ('<span class="hi">7,000+</span></div><div class="stat-lbl">metafields Trajekt can access via the Admin GraphQL API</div>',
         '<span class="hi">20</span></div><div class="stat-lbl">barcodes Shopify now allows on a single product or variant</div>'),
        ('Shopify doesn&#8217;t have a native barcode field in all versions. Trajekt maps your custom barcode/EAN attribute directly to the gtin feed field via a rule.',
         'Shopify has a barcode field on every variant, but some stores leave it empty, hold internal codes there or keep EANs in a metafield. Trajekt maps whichever field holds the real barcode to gtin via a rule.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. '300K+ PrestaShop stores' had no source; replaced with the Trajekt refresh spec from /pricing.
    # ------------------------------------------------------------------------------------------
    'prestashop-product-feed.html': [
        ('<span class="hi">300K+</span></div><div class="stat-lbl">PrestaShop stores across Europe</div>',
         '<span class="hi">2&#215;</span></div><div class="stat-lbl">daily automatic refresh on Growth and above</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. '92% of advertisers', '3x ROAS', '700 million daily users', '700M+ profiles' and '20K+ publishers' had no source.
    # ------------------------------------------------------------------------------------------
    'criteo-product-feed.html': [
        ('<span class="hi">92%</span></div><div class="stat-lbl">of Criteo advertisers report improved ROAS vs standard display</div>',
         '<span class="hi">2&#215;</span></div><div class="stat-lbl">daily feed refresh on Growth and above, so prices and stock stay current</div>'),
        ('<span class="hi">3×</span></div><div class="stat-lbl">average return on ad spend for Criteo dynamic retargeting in retail</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
        ("Criteo's network reaches over 700 million daily active users across 20,000+ publishers.",
         'Criteo shows ads across a large network of publisher websites and apps.'),
        ("This data is matched to Criteo's network of 700M+ identified shopper profiles.",
         "This data is matched to Criteo's shopper data."),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. '5x more likely to purchase' had no source.
    # ------------------------------------------------------------------------------------------
    'snapchat-product-feed.html': [
        ('<span class="hi">5×</span></div><div class="stat-lbl">more likely to purchase from brands they discover on Snapchat vs other platforms</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Sweep. CPC comparisons ('15-25% lower', 'typically lower', category pence ranges, 'higher conversion') had no source.
    # ------------------------------------------------------------------------------------------
    'idealo-feed.html': [
        ('<span class="hi">Average</span></div><div class="stat-lbl">15-25% lower CPC than Google Shopping for comparable product categories</div>',
         '<span class="hi">2×</span></div><div class="stat-lbl">daily feed refresh on Growth and above, so Idealo prices match your site</div>'),
        ('Idealo buyers are typically further in the purchase funnel, making conversion rates higher for price-competitive products. CPCs on Idealo are typically lower than Google Shopping.',
         'Idealo shoppers are comparing prices, so it suits price-competitive products. Compare your cost per sale with Google Shopping before scaling spend.'),
        ('CPC rates are typically lower than Google Shopping. Electronics: 5-25p. Appliances: 10-30p. Sports: 8-20p.',
         'Idealo does not publish CPC ranges by category here, and rates depend on category and competition.'),
    ],
    # ------------------------------------------------------------------------------------------
    # TikTok. Sources: TikTok Ads Manager Help 'Catalog product parameters' (9 required + 27 optional,
    # sku_id required, price as number plus currency code, title up to 150, video 9:16 at least
    # 720 x 1280), TikTok Shop Academy UK (9% commission incl. VAT; Shop title guidance 25 to 80),
    # Retail Gazette (UK launch 2021), Ofcom Online Nation 2026 (29.7m UK adults, 59%), via
    # _build/blog/tiktok-shop-uk-guide.json. Refresh aligned with /pricing (no hourly plan).
    # Removed: separate currency column, id for ads catalogues, 60-char truncation, 2-5% commission,
    # 20M users, 67% purchase influence, 'fastest-growing'.
    # ------------------------------------------------------------------------------------------
    'tiktok-shopping-feed.html': [
        ("TikTok Shop is the fastest-growing commerce channel in the UK. Trajekt converts your products to TikTok's CSV format, with the separate currency column TikTok requires (not embedded in price like Google), 60-char optimised titles, and video link support.",
         "Ofcom puts TikTok's UK adult reach at 29.7 million in May 2026. Trajekt converts your products to TikTok's catalogue format, with sku_id as the identifier, prices written with a currency code, titles within TikTok's 150-character limit, and video link support."),
        ('</svg> Separate currency column auto-added</span>',
         "</svg> Price with currency code, as TikTok's spec shows</span>"),
        ('</svg> Hourly refresh available</span>',
         '</svg> Twice-daily refresh on Growth and above</span>'),
        ('<span class="hi">67%</span></div><div class="stat-lbl">of TikTok users say the app influenced a purchase decision</div>',
         '<span class="hi">9%</span></div><div class="stat-lbl">standard TikTok Shop UK commission, stated as inclusive of VAT</div>'),
        ('<span class="hi">20M+</span></div><div class="stat-lbl">UK TikTok users, one of the highest penetration rates in Europe</div>',
         '<span class="hi">29.7M</span></div><div class="stat-lbl">UK adults on TikTok in May 2026, 59% of online adults (Ofcom)</div>'),
        ('<span class="hi">60</span></div><div class="stat-lbl">character title length TikTok algorithmically favours on the FYP</div>',
         '<span class="hi">150</span></div><div class="stat-lbl">maximum title length in characters in TikTok\'s ads catalogue spec</div>'),
        ('<h3>60-char title optimisation</h3><p>TikTok FYP truncates titles aggressively. Trajekt applies a 60-char title preference, short punchy names outperform long descriptive ones on TikTok.</p>',
         "<h3>Title limits handled</h3><p>TikTok's ads catalogue allows titles of up to 150 characters, and its Shop guidance suggests 25 to 80. Trajekt rules front-load the important words, as TikTok's best-practice page advises.</p>"),
        ('<h3>Currency column fix</h3><p>Most common TikTok feed error: embedding "GBP" in the price field. TikTok requires a separate currency column. Trajekt emits both columns correctly.</p>',
         "<h3>Price and currency</h3><p>TikTok's catalogue spec writes price as a number with an ISO currency code, such as 15.00 GBP, and defaults to the catalogue currency. Keep GBP on every price and match your catalogue's currency.</p>"),
        ('Trajekt correctly uses sku_id for TikTok Shop (in-app commerce) and id for advertising-only catalogues, using the wrong identifier causes catalogue sync failures.',
         "TikTok's ads catalogue spec requires sku_id as the identifier, so a Google-style id column is renamed while keeping the same value. TikTok Shop listings use Seller Center's product and SKU model instead of feed columns."),
        ('white-space:nowrap">id</td>',
         'white-space:nowrap">sku_id</td>'),
        ('Max 60 chars, truncated on TikTok',
         'Max 150 characters, no promotional text'),
        ('>279.00</td>',
         '>279.00 GBP</td>'),
        ('Numeric only, currency in separate column',
         'Number plus ISO currency code'),
        ('white-space:nowrap">currency</td>',
         'white-space:nowrap">item_group_id</td>'),
        ('white-space:nowrap">GBP</td>',
         'white-space:nowrap">BEAUFORT-NAVY</td>'),
        ('Separate currency column required',
         'Same value on every variant'),
        ('Optional, boosts visibility',
         'Optional, vertical 9:16, at least 720 x 1280'),
        ('Why does TikTok require a separate currency column?',
         'Does TikTok need a separate currency column?'),
        ('TikTok requires the currency code (GBP) as a separate column, not embedded in the price field like Google accepts. Feeds imported from Google-compatible CSV often fail because they include \\"12.50 GBP\\" in the price field. Trajekt emits a numeric-only price column and a separate currency column.',
         "No. TikTok's catalogue parameters page shows price as a number with a currency code, such as 15.00 GBP, and says currency defaults to the catalogue's target country. Keep GBP on every price and match your catalogue currency."),
        ('TikTok requires the currency code (GBP) as a separate column, not embedded in the price field like Google accepts. Feeds imported from Google-compatible CSV often fail because they include "12.50 GBP" in the price field. Trajekt emits a numeric-only price column and a separate currency column.',
         "No. TikTok's catalogue parameters page shows price as a number with a currency code, such as 15.00 GBP, and says currency defaults to the catalogue's target country. Keep GBP on every price and match your catalogue currency."),
        ("60 characters is TikTok's algorithmic preference for FYP cards. TikTok's UI truncates titles aggressively and favours short, punchy names over long descriptive ones. Trajekt applies a 60-char truncation rule for TikTok feeds, different from your Google or Meta title strategy.",
         "TikTok's ads catalogue allows up to 150 characters, and TikTok Shop guidance suggests more than 25 and ideally 80 or fewer. No TikTok page we read gives a 60-character cut-off, so front-load the important words, as TikTok's best-practice page advises."),
        ('9 required fields: sku_id (or id for ads-only), title, description, availability, condition, price, currency (separate column), link, and image_link. TikTok supports up to 27 fields total.',
         '9 required fields: sku_id, title, description, availability, condition, price (with currency code), link, image_link and brand. TikTok lists 27 optional fields on top.'),
        ('Use sku_id for TikTok Shop (in-app commerce). Use id for advertising-only catalogues not linked to TikTok Shop. Using the wrong identifier causes catalogue sync failures.',
         "In TikTok's ads catalogue specification, sku_id is the required identifier, so rename a Google-style id column and keep the same value so pixel events still match. TikTok Shop listings do not use feed columns: they use Seller Center's product and SKU model."),
        ('TikTok Shop charges a platform commission on each sale, typically 2-5% for most UK categories. There are no fees to list products or maintain your catalogue.',
         "TikTok Shop UK's standard commission is 9%, stated as inclusive of VAT, charged on the item price plus customer-paid shipping. Build your margin model on 9% rather than a launch or promotional rate."),
        ('TikTok Shop accepts a CSV product feed with specific field requirements including a separate currency column, optimised 60-character titles, and a video_link field for product videos. Trajekt generates TikTok-specific CSV from your Shopify or WooCommerce data.',
         "TikTok's ads catalogue takes a product feed with 9 required fields, sku_id as the identifier, prices written with a currency code and an optional video_link field. TikTok Shop itself takes listings through Seller Center, a batch template, a connector or the API. Trajekt generates the catalogue feed from your Shopify or WooCommerce data."),
        ('TikTok has over 20 million monthly active UK users. TikTok Shop launched in the UK in 2023 and has become',
         "Ofcom puts TikTok's UK adult reach at 29.7 million in May 2026, 59% of online adults. TikTok Shop launched in the UK in 2021 and has become"),
        ('Trajekt generates your TikTok-ready CSV, correct currency column, 60-char titles, video links, and all 27 optional fields for maximum FYP placement.',
         "Trajekt generates your TikTok catalogue feed with sku_id, prices with a currency code, titles within the 150-character limit, video links and TikTok's 27 optional fields."),
    ],
}


# Follow-up sweep (Dec 2026, second pass). Written against the built pages AFTER the pairs above,
# so each list here runs after that page's CLAIMS list.
CLAIMS2 = {
    # ------------------------------------------------------------------------------------------
    # Second pass. Removed three unattributed testimonials (no named, verifiable source) and the whole block. Removed unverified claims: 7,000 to 22,000+ phantom products, '3x or more', non-ASCII and double-quote rejection (not in OpenAI's product feed spec), 'resolves all of these'.
    # ------------------------------------------------------------------------------------------
    'chatgpt-product-feed.html': [
        ('<!-- HOW IT WORKS -->\n<section style="background:var(--card2);border-top:1px solid var(--border);border-bottom:1px solid var(--border);padding:56px 24px">\n<div style="max-width:var(--max);margin:0 auto">\n <div style="text-align:center;margin-bottom:36px">\n <div style="font-size:13px;font-weight:600;color:var(--t3);text-transform:uppercase;letter-spacing:.07em">Trusted by UK merchants and agencies</div>\n </div>\n <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px">\n <div style="background:var(--card);border:1px solid var(--border);border-radius:var(--r-lg);padding:24px">\n <div style="display:flex;gap:4px;margin-bottom:12px">\n <span style="color:#F59E0B;font-size:16px"></span>\n </div>\n <p style="font-size:15px;color:var(--t1);margin-bottom:16px;line-height:1.65">&#8220;Finally a feed tool that handles ChatGPT Shopping. Set it up in an afternoon, feeds running the same day. The rules engine is exactly what we needed for custom label management.&#8221;</p>\n <div style="font-size:13px;font-weight:600;color:var(--t1)">PPC agency, London</div>\n <div style="font-size:12px;color:var(--t3)">Managing 8 client stores</div>\n </div>\n <div style="background:var(--card);border:1px solid var(--border);border-radius:var(--r-lg);padding:24px">\n <div style="display:flex;gap:4px;margin-bottom:12px">\n <span style="color:#F59E0B;font-size:16px"></span>\n </div>\n <p style="font-size:15px;color:var(--t1);margin-bottom:16px;line-height:1.65">&#8220;Switched from DataFeedWatch. The UK-specific handling, EAN validation, GBP pricing, Vehicle Ad VIN support, actually works without workarounds. Saved hours of manual feed fixes every week.&#8221;</p>\n <div style="font-size:13px;font-weight:600;color:var(--t1)">Automotive retailer, Midlands</div>\n <div style="font-size:12px;color:var(--t3)">3,200 vehicle listings</div>\n </div>\n <div style="background:var(--card);border:1px solid var(--border);border-radius:var(--r-lg);padding:24px">\n <div style="display:flex;gap:4px;margin-bottom:12px">\n <span style="color:#F59E0B;font-size:16px"></span>\n </div>\n <p style="font-size:15px;color:var(--t1);margin-bottom:16px;line-height:1.65">&#8220;The free plan is genuinely useful, not a crippled trial. We used it to validate the setup for a month before moving a 12,000-product WooCommerce store onto the Growth plan.&#8221;</p>\n <div style="font-size:13px;font-weight:600;color:var(--t1)">Fashion retailer, Manchester</div>\n <div style="font-size:12px;color:var(--t3)">12,000 products across Google, Meta &amp; TikTok</div>\n </div>\n </div>\n</div>\n</section>\n',
         ''),
        ('<li>Non-ASCII characters in any text field</li>',
         '<li>Missing required fields such as brand or seller_name</li>'),
        ('<li>Double quotes in product titles or descriptions</li>',
         '<li>Prices that differ from your product page</li>'),
        ('Strips all HTML, non-ASCII chars, and special characters',
         'Strips HTML from descriptions'),
        ('We strip HTML, remove non-ASCII characters, delete "Stylist Notes" and "Product Features" sections, remove double quotes, and normalise whitespace. ChatGPT rejects any HTML in descriptions.',
         'We strip HTML, delete "Stylist Notes" and "Product Features" sections and normalise whitespace, so descriptions reach OpenAI as plain text.'),
        ('Incorrect variant_dict causes ChatGPT to multiply your product count by 3× or more.',
         'Dimensions that do not vary are left out of variant_dict.'),
        ('If you include a colour dimension in variant_dict for every product, even single-colour products, OpenAI\'s internal engine generates all possible colour × size combinations from your catalogue. A 7,000-product catalogue becomes 22,000+ "products" in ChatGPT, most of which are phantom. This tanks approval rates and wastes your feed budget.',
         'If you include a colour dimension in variant_dict for every product, even single-colour products, the feed describes variation that does not exist. Keep variant_dict to the dimensions that genuinely change within each group_id.'),
        ('Including a colour dimension for a single-colour product causes OpenAI to generate all possible colour combinations from your catalogue, multiplying your product count dramatically and causing most products to be rejected. Trajekt calculates variant dimensions correctly by analysing your entire catalogue before generating output.',
         'Including a dimension that does not vary, such as colour on a single-colour product, misdescribes the product group to ChatGPT. Trajekt calculates variant dimensions correctly by analysing your entire catalogue before generating output.'),
        ('non-ASCII characters (curly quotes, em dashes, copyright symbols), double-quote characters in text fields, missing required fields, incorrect variant_dict causing product count inflation, and description content OpenAI considers promotional rather than factual. Trajekt automatically resolves all of these before submission.',
         'missing required fields, variant_dict listing dimensions that do not vary, and promotional wording in descriptions. Trajekt checks for these before each run, and price or URL problems are fixed at source in your store.'),
        ('non-ASCII characters in text fields, double quote characters in descriptions (they break CSV parsing), incorrect variant_dict causing product inflation, and missing required fields.',
         'variant_dict listing dimensions that do not vary, and missing required fields.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'about.html': [
        ('Our AI enrichment layer (powered by Claude) rewrites',
         'Our AI enrichment layer rewrites'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed; 'without hallucination', 'outperforms your competitors' and '100% validated' (unverified) removed.
    # ------------------------------------------------------------------------------------------
    'ai-product-feed-rules.html': [
        ("Trajekt's AI Rules use Claude to process thousands of products automatically",
         "Trajekt's AI Rules process thousands of products automatically"),
        ('instructions that apply Claude AI to specific fields',
         'instructions that apply AI to specific fields'),
        ('Which AI model does Trajekt use for feed rules?',
         'How does Trajekt keep AI feed rules accurate?'),
        ('Trajekt uses Claude (by Anthropic) for AI feed rules. Claude is particularly well-suited for product data enrichment because of its ability to follow precise instructions, maintain consistent formatting, and generate factual content without hallucination.',
         'Each AI rule works from the source fields you choose and the prompt you write, so output stays tied to your own product data. Results are cached, and you can review output before it goes into a feed.'),
        ('structured prompts that instruct Claude to only use',
         'structured prompts that instruct the AI to only use'),
        ('the exact prompt that Claude follows',
         'the exact prompt the AI follows'),
        ("Yes. Trajekt uses Claude (Anthropic's AI) for description enrichment",
         'Yes. Trajekt uses AI for description enrichment'),
        ('Yes. Trajekt uses Claude (Anthropic&#x27;s AI) for description enrichment',
         'Yes. Trajekt uses AI for description enrichment'),
        ("Trajekt's AI Rules use Claude AI to rewrite product data at scale, improving titles, enriching descriptions, extracting missing attributes, and generating channel-specific copy that outperforms your competitors.",
         "Trajekt's AI Rules rewrite product data at scale, improving titles, enriching descriptions, extracting missing attributes and generating channel-specific copy."),
        ('> Claude AI powered</span>',
         '> AI powered</span>'),
        ('<span class="hi">100%</span></div><div class="stat-lbl">of your AI enriched output is validated before being included in feeds</div>',
         '<span class="hi">Your prompt</span></div><div class="stat-lbl">you set the prompt, source fields and output field for every rule</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'for-agencies.html': [
        ('Trajekt uses Claude to rewrite',
         'Trajekt uses AI to rewrite'),
        ('Screenshot the Merchant Center Diagnostics tab',
         "Screenshot Merchant Center's Needs attention tab"),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'how-it-works.html': [
        ('Trajekt uses Claude to rewrite',
         'Trajekt uses AI to rewrite'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'openai-ads.html': [
        ('Trajekt uses Claude to rewrite',
         'Trajekt uses AI to rewrite'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'pricing.html': [
        ('AI description enrichment (Claude)',
         'AI description enrichment'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'product-feed-automation.html': [
        ('Claude-powered description rewriting',
         'AI description rewriting'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'product-feed-management-software.html': [
        ('Claude-powered description rewriting',
         'AI description rewriting'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'product-feed-optimisation.html': [
        ('apply Claude AI to specific fields',
         'apply AI to specific fields'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Model name removed (neutral 'AI').
    # ------------------------------------------------------------------------------------------
    'help/ai-enrichment-overview.html': [
        ('Which AI model does Trajekt use to improve product data?',
         'How does Trajekt use AI to improve product data?'),
        ('Trajekt uses Claude to improve product data at scale.',
         'Trajekt uses AI to improve product data at scale.'),
        ('AI enrichment uses Claude to improve your product data',
         'AI enrichment uses AI models to improve your product data'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. BigCommerce has native gtin, upc and mpn fields on variants (BigCommerce Catalog API, product variants reference, fetched).
    # ------------------------------------------------------------------------------------------
    'bigcommerce-product-feed.html': [
        ('BigCommerce doesn&#8217;t have a native barcode field in all versions. Trajekt maps your custom barcode/EAN attribute directly to the gtin feed field via a rule.',
         'BigCommerce stores GTIN, UPC and MPN on each variant. Where a store keeps EANs in a custom field instead, Trajekt maps that field to gtin via a rule.'),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. PrestaShop has native EAN-13 or JAN, UPC, ISBN and MPN fields on products and combinations (PrestaShop 1.7 user guide, Managing products, fetched).
    # ------------------------------------------------------------------------------------------
    'prestashop-product-feed.html': [
        ('PrestaShop doesn&#8217;t have a native barcode field in all versions. Trajekt maps your custom barcode/EAN attribute directly to the gtin feed field via a rule.',
         'PrestaShop has EAN-13 or JAN, UPC, ISBN and MPN fields on products and combinations, but they are often left empty. Trajekt maps whichever field holds the barcode to gtin via a rule.'),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'criteo-product-feed.html': [
        ('<span class="hi">20K+</span></div><div class="stat-lbl">websites and apps in the Criteo publisher network</div>',
         '<span class="hi">XML</span></div><div class="stat-lbl">feed in Criteo\'s format, generated from your store data</div>'),
        ('across 20,000+ websites, apps, and retail media networks.',
         'across publisher websites, apps and retail media networks.'),
        ('20,000+ publisher network',
         'Publisher and retail media network'),
        ('Criteo works best with sufficient website traffic to build retargeting audiences, typically 10,000+ monthly visitors minimum.',
         'Criteo works best with enough website traffic to build retargeting audiences.'),
        ('Google Shopping and Meta advertising typically offer better options for lower-traffic merchants.',
         'For smaller sites, Google Shopping and Meta are usually the better place to start.'),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'ebay-product-feed.html': [
        ('<span class="hi">30M</span></div><div class="stat-lbl">UK shoppers visit eBay monthly</div>',
         '<span class="hi">2×</span></div><div class="stat-lbl">daily automatic refresh on Growth and above, so stock and prices stay current</div>'),
        ('<span class="hi">2B</span></div><div class="stat-lbl">live listings on eBay globally</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
        ('<span class="hi">300+</span></div><div class="stat-lbl">item specifics per eBay category, Trajekt maps the right ones</div>',
         '<span class="hi">Item specifics</span></div><div class="stat-lbl">mapped from your product attributes for each eBay category</div>'),
        ('<span class="hi">24h</span></div><div class="stat-lbl">typical time for eBay to index new listings in search</div>',
         '<span class="hi">EAN</span></div><div class="stat-lbl">matching lets listings use eBay\'s product catalogue records</div>'),
        ("eBay remains one of the UK's largest marketplaces with 30 million UK visitors monthly.",
         'eBay is a long-established UK marketplace for new and used goods.'),
        ('30M UK monthly visitors',
         'New and used goods'),
        ('has pre-existing product records for millions of products identified by EAN/barcode.',
         'has product records for many branded products, identified by EAN or other barcode.'),
        ('eBay charges: insertion fees (zero for first 1000 listings per month for private sellers), final value fees (typically 10-12.8% depending on category), and optional promoted listings fees.',
         "eBay's fees depend on whether you sell as a private or business seller, your category and any shop subscription, and promoted listings cost extra. Check eBay's current UK fees page before setting prices."),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'google-ai-mode-feed.html': [
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'idealo-feed.html': [
        ('<span class="hi">70M</span></div><div class="stat-lbl">monthly visitors across Idealo\'s European platform</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
        ('<span class="hi">18M</span></div><div class="stat-lbl">monthly UK shoppers using price comparison sites</div>',
         '<span class="hi">CSV</span></div><div class="stat-lbl">feed generated from your store data in Idealo\'s format</div>'),
        ("Europe's largest price comparison platform",
         'a price comparison platform founded in Germany'),
        ("Idealo attracts 70 million monthly visitors across Europe, including millions from the UK. As Europe's largest price comparison engine, Idealo connects",
         'Idealo connects'),
        ('70M European monthly visitors',
         'Price comparison shoppers'),
        ("Idealo is Europe's largest price comparison and product discovery platform, founded in Germany and operating in 6 European markets: Germany, UK, France, Austria, Italy, and Spain. Idealo attracts 70 million monthly visitors comparing prices across millions of products.",
         'Idealo is a price comparison and product discovery platform founded in Germany.'),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'instagram-shopping-feed.html': [
        ('<span class="hi">2B</span></div><div class="stat-lbl">monthly active Instagram users globally</div>',
         '<span class="hi">2×</span></div><div class="stat-lbl">daily automatic refresh on Growth and above, so stock and prices stay current</div>'),
        ('<span class="hi">130M</span></div><div class="stat-lbl">accounts tap product tags in Instagram posts each month</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
        ('<span class="hi">4</span></div><div class="stat-lbl">maximum product tags per Instagram post from your catalogue</div>',
         '<span class="hi">Tags</span></div><div class="stat-lbl">link posts to products in your Meta catalogue</div>'),
        ('2B monthly active users',
         'One catalogue for Facebook and Instagram'),
        ('Approval typically takes 1-5 business days.',
         'Meta does not publish a fixed review time.'),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'kelkoo-feed.html': [
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    # magento-product-feed.html: page rebuilt as a bespoke page (_build/pages), Dec 2026.
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'microsoft-shopping-feed.html': [
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'onbuy-product-feed.html': [
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'perplexity-product-feed.html': [
        ('Perplexity evaluates descriptions for factual accuracy and relevance to natural language queries.',
         'Perplexity answers natural-language questions, so clear, factual descriptions give it more to work with.'),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'pinterest-product-feed.html': [
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '11+ other channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'snapchat-product-feed.html': [
        ('<span class="hi">21M</span></div><div class="stat-lbl">UK monthly active Snapchat users</div>',
         '<span class="hi">2×</span></div><div class="stat-lbl">daily automatic refresh on Growth and above, so stock and prices stay current</div>'),
        ('<span class="hi">75%</span></div><div class="stat-lbl">of UK Snapchat users are aged 13-34</div>',
         '<span class="hi">Snap Pixel</span></div><div class="stat-lbl">events match shoppers to products in your catalogue</div>'),
        ('21M UK Snapchat users',
         'Dynamic Product Ads'),
        ('Snapchat reaches 21 million UK users, with 75% aged 13-34.',
         "Snapchat's UK audience skews young."),
        ('Snapchat reaches 21 million UK users monthly. The demographic is heavily skewed young: 75% aged 13-34.',
         "Snapchat's UK audience skews young."),
        ('CPMs are typically lower than Instagram for the same young demographic.',
         'Compare cost per sale with your Meta campaigns before scaling spend.'),
        ('75% aged 13-34',
         'Snap Pixel retargeting'),
        ('and 11+ other channels from the same store connection. One connect, all channels updated automatically.',
         'and the other channels Trajekt supports, from the same store connection. One connection keeps every channel updated.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. '12 channels' (uncounted) made neutral.
    # ------------------------------------------------------------------------------------------
    'for-ecommerce.html': [
        ('<span class="hi">12</span></div><div class="stat-lbl">channels Trajekt can feed simultaneously from one store connection</div>',
         '<span class="hi">1</span></div><div class="stat-lbl">store connection feeds every channel you add</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. 'Infinite combinations' replaced with Google's 24 to 48 hour label update time (via _build/blog/custom-labels-advanced-guide.json).
    # ------------------------------------------------------------------------------------------
    'custom-labels-guide.html': [
        ('<span class="hi">Infinite</span></div><div class="stat-lbl">combinations of labels possible across your 5 custom label fields</div>',
         '<span class="hi">24 to 48 hours</span></div><div class="stat-lbl">for a new or edited label value to reach Google Ads</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Awin 'one of the largest' (unsourced) made neutral.
    # ------------------------------------------------------------------------------------------
    'product-feed-glossary.html': [
        ('One of the largest affiliate networks in the UK and Europe.',
         'An affiliate network used by many UK and European retailers.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Merchant Center renamed Diagnostics to the Needs attention tab on the Products page (Google Merchant Center Help, via _build/blog/google-shopping-disapprovals.json).
    # ------------------------------------------------------------------------------------------
    'feed-disapprovals.html': [
        ('go to Products > Diagnostics to see all disapprovals by issue type. You can filter by disapproval reason and use the \\"Fix\\" functionality for some issues.',
         'open Products in the left menu and select the Needs attention tab to see products grouped by issue. Some issues offer a fix directly in Merchant Center.'),
        ('go to Products > Diagnostics to see all disapprovals by issue type. You can filter by disapproval reason and use the "Fix" functionality for some issues.',
         'open Products in the left menu and select the Needs attention tab to see products grouped by issue. Some issues offer a fix directly in Merchant Center.'),
        ('Products > All Products and filter by Status: Disapproved. Or go to Products > Diagnostics for a breakdown by issue type showing affected product counts.',
         'Products in the left menu, then the Needs attention tab, which groups products by issue and shows how many are affected.'),
        ('Check Merchant Center Diagnostics tab for your specific issues.',
         "Check the Needs attention tab on Merchant Center's Products page for your specific issues."),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Placement wording aligned with the vehicle ads blog JSON ('match your stock to people searching on Google').
    # ------------------------------------------------------------------------------------------
    'vehicle-ads-guide.html': [
        ('Google Vehicle Ads appear in Google Search results and the Shopping tab when users actively search for vehicles',
         'Google Vehicle Ads match your stock to people searching for vehicles on Google'),
        ('They appear in Google Search and Shopping.',
         'They show when people search for vehicles on Google.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Unsourced 60%, 385M, 40+, 24h and processing times removed; replaced with Trajekt plan facts from /pricing.
    # ------------------------------------------------------------------------------------------
    'amazon-product-feed.html': [
        ('<span class="hi">60%</span></div><div class="stat-lbl">of UK online shoppers start product searches on Amazon</div>',
         '<span class="hi">2×</span></div><div class="stat-lbl">daily automatic refresh on Growth and above, so stock and prices stay current</div>'),
        ('<span class="hi">385M</span></div><div class="stat-lbl">active product listings on Amazon.co.uk</div>',
         '<span class="hi">90 days</span></div><div class="stat-lbl">free on every paid plan, no card needed</div>'),
        ('<span class="hi">40+</span></div><div class="stat-lbl">Amazon product categories each with their own flat-file format</div>',
         '<span class="hi">Per category</span></div><div class="stat-lbl">Amazon flat-file templates differ by category, and Trajekt maps each one</div>'),
        ('<span class="hi">24h</span></div><div class="stat-lbl">Amazon processing time after feed submission</div>',
         '<span class="hi">1</span></div><div class="stat-lbl">store connection for Amazon and your other channels</div>'),
        ('Amazon typically processes product feeds within 15-30 minutes for inventory updates and 1-24 hours for new product listings or substantial product updates.',
         'Amazon does not publish fixed processing times, and new listings usually take longer than stock and price updates.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Merchant Center's old Diagnostics page is now the Needs attention tab on the Products page (Google Merchant Center Help, via _build/blog/google-shopping-disapprovals.json).
    # ------------------------------------------------------------------------------------------
    'google-merchant-center.html': [
        ('You can monitor progress in the Diagnostics tab.',
         'You can monitor progress on the Products page.'),
        ('check the Diagnostics tab in Merchant Center.',
         'check the Needs attention tab on the Products page in Merchant Center.'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Merchant Center's old Diagnostics page is now the Needs attention tab on the Products page (Google Merchant Center Help, via _build/blog/google-shopping-disapprovals.json).
    # ------------------------------------------------------------------------------------------
    'product-feed-errors.html': [
        ('check the Diagnostics tab for specific error codes',
         'check the Needs attention tab on the Products page for the specific issue'),
        ('Check the Merchant Center Diagnostics tab immediately',
         "Check Merchant Center's Needs attention tab immediately"),
        ('Check Google Merchant Center Diagnostics at least weekly',
         "Check Google Merchant Center's Needs attention tab at least weekly"),
        ('3. Click <strong>Diagnostics</strong></div>',
         '3. Click the <strong>Needs attention</strong> tab</div>'),
        ('4. Click <strong>Item issues</strong> tab</div>',
         '4. Switch off <strong>Prioritised fixes</strong> to see every issue</div>'),
        ('5. Filter by <strong>Disapproved</strong></div>',
         '5. Download the list to count products per issue</div>'),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Merchant Center's old Diagnostics page is now the Needs attention tab on the Products page (Google Merchant Center Help, via _build/blog/google-shopping-disapprovals.json).
    # ------------------------------------------------------------------------------------------
    'shopify-google-shopping.html': [
        ('(check Diagnostics tab)',
         '(check the Needs attention tab)'),
        ('Check Merchant Center Diagnostics first, it shows',
         "Check Merchant Center's Needs attention tab first, it shows"),
    ],
    # ------------------------------------------------------------------------------------------
    # Second pass. Non-ASCII rule for ChatGPT is not in OpenAI's product feed spec; removed.
    # ------------------------------------------------------------------------------------------
    'product-feed-fields.html': [
        (' For ChatGPT, must also be free of non-ASCII characters (curly quotes, em dashes).',
         ''),
    ],
}

for _page, _pairs in CLAIMS2.items():
    CLAIMS.setdefault(_page, []).extend(_pairs)

# Measurement fix (Dec 2026): the title checker sent its event only with gtag, which routes to
# Google Ads, so GA4 (loaded through GTM) never saw it. Route it through trajektTrack, which pushes
# to the GTM dataLayer (GA4 event tag) and still calls gtag (Ads).
CLAIMS.setdefault("google-shopping-title-checker.html", []).append(
    ("if(typeof gtag==='function'){gtag('event','title_checker_run',{titles:graded.length,avg_score:avg,page_path:location.pathname});}",
     "if(typeof window.trajektTrack==='function'){window.trajektTrack('title_checker_run',{titles:graded.length,avg_score:avg});}else if(typeof gtag==='function'){gtag('event','title_checker_run',{titles:graded.length,avg_score:avg,page_path:location.pathname});}"))


# 15 Dec 2026 overnight: Google product category page. 11 of 21 quick-reference IDs were wrong (5697 is
# Bicycle Activewear, not Coats & Jackets; 31/499 don't exist; 1 is Animals & Pet Supplies). Rebuilt from
# Google's en-GB taxonomy (data/google-product-taxonomy-en-GB.json), added the category finder, and
# corrected the category count and the 'updated quarterly' claim (current file is 2021-09-21).
CLAIMS.setdefault("google-product-category.html", []).extend([('<h2 style="margin-bottom:16px">Common UK GPC values: quick reference</h2>\n<div style="background:var(--card);border:1px solid var(--border);border-radius:var(--r-lg);overflow:hidden;margin-bottom:40px">\n <div style="background:var(--card2);padding:12px 16px;font-size:12px;font-weight:700;color:var(--t3);text-transform:uppercase;letter-spacing:.05em;display:grid;grid-template-columns:1fr 80px"><span>Category path</span><span>Numeric ID</span></div>\n <table style="width:100%;border-collapse:collapse">\n <tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Apparel & Accessories</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">1</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Apparel & Accessories > Clothing</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">1604</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Apparel & Accessories > Clothing > Outerwear > Coats & Jackets</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">5697</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Apparel & Accessories > Shoes</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">187</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Apparel & Accessories > Handbags, Wallets & Cases</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">171</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Electronics</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">222</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Electronics > Computers</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">328</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Electronics > Audio</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">31</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Home & Garden</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">536</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Home & Garden > Furniture</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">436</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Home & Garden > Kitchen & Dining</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">638</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Sporting Goods</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">499</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Sporting Goods > Exercise & Fitness</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">990</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Toys & Games</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">1239</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Baby & Toddler</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">537</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Health & Beauty</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">491</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Health & Beauty > Health Care</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">491</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Food, Beverages & Tobacco</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">422</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Pet Supplies</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">1</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Vehicles & Parts</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">888</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Vehicles & Parts > Vehicle Parts & Accessories</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">913</td></tr>\n </table>\n <div style="padding:12px 16px;font-size:12px;color:var(--t3)">IDs are illustrative examples, always verify current IDs in Google&#8217;s official taxonomy file as these are updated quarterly.</div>\n</div>\n\n', '<h2 style="margin-bottom:16px">Common UK GPC values: quick reference</h2>\n<div style="background:var(--card);border:1px solid var(--border);border-radius:var(--r-lg);overflow:hidden;margin-bottom:40px">\n <div style="background:var(--card2);padding:12px 16px;font-size:12px;font-weight:700;color:var(--t3);text-transform:uppercase;letter-spacing:.05em;display:grid;grid-template-columns:1fr 80px"><span>Category path (UK English)</span><span>Numeric ID</span></div>\n <table style="width:100%;border-collapse:collapse">\n <tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Clothing &amp; Accessories</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">166</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Clothing &amp; Accessories &gt; Clothing</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">1604</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Clothing &amp; Accessories &gt; Clothing &gt; Outerwear &gt; Coats &amp; Jackets</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">5598</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Clothing &amp; Accessories &gt; Shoes</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">187</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Clothing &amp; Accessories &gt; Handbags, Wallets &amp; Cases</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">6551</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Electronics</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">222</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Electronics &gt; Computers</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">278</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Electronics &gt; Audio</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">223</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Home &amp; Garden</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">536</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Furniture</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">436</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Home &amp; Garden &gt; Kitchen &amp; Dining</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">638</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Sporting Goods</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">988</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Sporting Goods &gt; Exercise &amp; Fitness</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">990</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Toys &amp; Games</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">1239</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Baby &amp; Toddler</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">537</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Health &amp; Beauty</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">469</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Health &amp; Beauty &gt; Healthcare</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">491</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Food, Beverages &amp; Tobacco</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">412</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Animals &amp; Pet Supplies &gt; Pet Supplies</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">2</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Vehicles &amp; Parts</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">888</td></tr><tr><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border)">Vehicles &amp; Parts &gt; Vehicle Parts &amp; Accessories</td><td style="font-size:13px;padding:10px 16px;border-bottom:1px solid var(--border);font-family:monospace;color:var(--blue)">5613</td></tr>\n </table>\n <div style="padding:12px 16px;font-size:12px;color:var(--t3)">Checked against Google&#8217;s en-GB taxonomy file (version 2021-09-21). The UK file says &#8220;Clothing &amp; Accessories&#8221; where the US file says &#8220;Apparel &amp; Accessories&#8221;, but the numeric ID is the same in every language, so it is the safest value to send. Use the finder above for anything not listed.</div>\n</div>\n\n'), ('<h2 style="margin-bottom:16px">How to find the right category</h2>', '<section class="gpc-finder" id="finder" aria-labelledby="gpc-finder-h">\n <h2 id="gpc-finder-h">Find your Google product category</h2>\n <p>Search all 5,595 categories in Google&#8217;s UK English taxonomy. Type what you sell, then copy the numeric ID into your feed&#8217;s <code>google_product_category</code> column.</p>\n <div class="gpc-box">\n  <label for="gpc-q">What do you sell?</label>\n  <input id="gpc-q" type="search" placeholder="Try: running shoes, sofa, dog beds" autocomplete="off" spellcheck="false" data-src="/data/google-product-taxonomy-en-GB.json">\n  <p class="gpc-meta" aria-live="polite">Searches the full list in your browser. US words such as sneakers, couch or cell phone work too.</p>\n  <ol class="gpc-list" aria-label="Matching categories"></ol>\n  <p class="gpc-foot">Mapping hundreds of product types? <a href="/managed-feed-management">We can map your whole catalogue</a>, or <a href="/feed-audit#check">check your feed for free</a> to see which products are missing a category.</p>\n </div>\n</section>\n\n<h2 style="margin-bottom:16px">How to find the right category</h2>'), ('google_product_category = <span style="color:#a79dff">5697</span>', 'google_product_category = <span style="color:#a79dff">5598</span>'), ('a hierarchical list of over 6,000 product categories', 'a hierarchical list of 5,595 product categories'), ('<span style="font-weight:600">6,000+</span>', '<span style="font-weight:600">5,595</span>'), ('<span style="color:var(--t2)">Updated</span><span style="font-weight:600">Quarterly by Google</span>', '<span style="color:var(--t2)">Current file</span><span style="font-weight:600">2021-09-21</span>'), ('Google updates its taxonomy quarterly, adding new categories for emerging product types and reorganising existing ones. The taxonomy file includes a version date. If you hardcode GPC values in your feed, check quarterly that your mappings are still current.', 'Rarely now. The current file is version 2021-09-21, and Google has not published a newer one since. Categories can still be added or retired, so check the version line at the top of the file before a big remap.')])
for _p in ("meta-shopping-feed.html", "pinterest-product-feed.html"):
    CLAIMS.setdefault(_p, []).append(('white-space:nowrap">5697</td>', 'white-space:nowrap">5598</td>'))
CLAIMS["google-product-category.html"].append((
    "Map google_product_category correctly and stop showing for the wrong searches. Numeric IDs, text paths and common UK categories, with rules to do it at scale.",
    "Search all 5,595 Google product categories in UK English and copy the ID. Plus how to map google_product_category correctly, with checked UK examples."))


# 15 Dec 2026 overnight fact-check (verified against Google's taxonomy file, developers.google.com
# Content API sunset guide, learn.microsoft.com products resource, developers.openai.com feed spec).
CLAIMS.setdefault('google-shopping-feed.html', []).extend([('For example, 1604 covers outerwear, 5672 covers tops and shirts.', 'For example, 5598 is Coats & Jackets and 212 is Shirts & Tops.'), ('<td>1604 (Outerwear)</td>', '<td>5598 (Coats &amp; Jackets)</td>'), ('Google also accepts feeds via the Content API for large-scale or frequently-updating catalogues.', 'Large or fast-changing catalogues can also send products through Google’s Merchant API, which replaced the Content API for Shopping (switched off from August 2026).'), ('Primary product image URL. HTTPS. Min 250×250px.', 'Primary product image URL. HTTPS. At least 100×100px (250×250px for clothing).'), ('<span class="field-name">gtin</span></td><td><span class="rec">Recommended</span></td><td>Global Trade Item Number (EAN/barcode). Strongly recommended.</td>', '<span class="field-name">gtin</span></td><td><span class="req">Required</span></td><td>Global Trade Item Number (EAN/barcode). Required for every product the manufacturer has assigned one to.</td>'), ('<span class="field-name">color</span></td><td><span class="rec">Recommended</span></td><td>Product colour.</td>', '<span class="field-name">color</span></td><td><span class="req">Required</span></td><td>Product colour. Required for clothing sold in the UK.</td>'), ('<span class="field-name">size</span></td><td><span class="rec">Recommended</span></td><td>Product size.</td>', '<span class="field-name">size</span></td><td><span class="req">Required</span></td><td>Product size. Required for clothing and shoes sold in the UK.</td>')])
CLAIMS.setdefault('product-feed-fields.html', []).extend([('white-space:nowrap">5697</td>', 'white-space:nowrap">5598</td>'), ('Your own category hierarchy. Pipe-separated levels.', 'Your own category hierarchy, levels separated with &gt;.')])
CLAIMS.setdefault('microsoft-shopping-feed.html', []).extend([('HTTPS, min 220×220px', 'HTTP or HTTPS, 200×200px recommended, up to 3.9 MB'), ('New / Used / Refurbished (capitalised)', 'new / used / refurbished (defaults to new)'), ("Required: id, title, description, link, price, image_link, and availability. Same as Google's core required fields. Recommended: brand, condition, product_type, gtin, and mpn.", 'Required: id, title, description, link, price, image_link, availability and brand, plus gtin and mpn whenever the manufacturer has assigned them. condition is also required but defaults to new. Recommended: product_type.')])
CLAIMS.setdefault('chatgpt-product-feed.html', []).extend([('Unique product variant identifier. Max 100 chars.', 'Unique product variant identifier. Keep it stable and never reuse it for a different item.')])


# 15 Dec 2026: link the category finder from the pages that deal with google_product_category.
CLAIMS.setdefault('merchant-center-errors/invalid-product-category.html', []).extend([('or the full path exactly as in Google&#x27;s taxonomy. Send one, not both.</li>', 'or the full path exactly as in Google&#x27;s taxonomy. Send one, not both. Our free <a href="/google-product-category#finder">category finder</a> looks up the ID.</li>')])
CLAIMS.setdefault('meta-catalogue-errors/invalid-product-category.html', []).extend([('<li>Download the supported list for the field you use from Meta&#x27;s category help page.</li>', '<li>Download the supported list for the field you use from Meta&#x27;s category help page. For google_product_category, our free <a href="/google-product-category#finder">category finder</a> searches Google&#x27;s list.</li>')])
CLAIMS.setdefault('product-feed-fields.html', []).extend([('Numeric IDs are preferred (more stable across taxonomy updates).</td>', 'Numeric IDs are preferred (more stable across taxonomy updates). Look one up with our <a href="/google-product-category#finder">category finder</a>.</td>'), ("google_product_category uses Google's fixed taxonomy (e.g. 'Apparel & Accessories > Clothing > Outerwear > Coats & Jackets').", "google_product_category uses Google's fixed taxonomy (e.g. 'Clothing & Accessories > Clothing > Outerwear > Coats & Jackets' in the UK English file, ID 5598).")])
CLAIMS.setdefault('google-shopping-feed.html', []).extend([("<td>Google's product taxonomy category ID or path.</td>", '<td>Google\'s product taxonomy category ID or path. Find yours with our <a href="/google-product-category#finder">category finder</a>.</td>'), ('improving visibility in category-based Shopping searches.</p></div>', 'improving visibility in category-based Shopping searches. Our free <a href="/google-product-category#finder">category finder</a> looks up any ID.</p></div>')])

CLAIMS["google-product-category.html"].append(("</head>", '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","@id":"https://www.trajekt.co.uk/google-product-category#finder-app","name":"Google product category finder","url":"https://www.trajekt.co.uk/google-product-category#finder","applicationCategory":"BusinessApplication","operatingSystem":"Any","isAccessibleForFree":true,"description":"Searches all 5,595 categories in Google\'s UK English product taxonomy and returns the numeric google_product_category ID to copy into a product feed.","provider":{"@id":"https://www.trajekt.co.uk/#organization"}}</script>\n</head>'))

# 16 Dec 2026: the app has no Microsoft vehicle output (outputs: Google Shopping, Google vehicles, Meta, Meta vehicles,
# Awin, ChatGPT, promotions, local, master). Microsoft automotive feeds are built by the managed service as a custom feed.
CLAIMS.setdefault("microsoft-vehicle-ads.html", []).extend([
    ("Can Trajekt generate both Google and Microsoft vehicle feeds?", "Can Trajekt run both Google and Microsoft vehicle feeds?"),
    ("Yes. Trajekt connects to your inventory source once and generates Google Vehicle Ads XML and Microsoft-compatible vehicle feed format simultaneously. Run both platforms from one Trajekt configuration.",
     "Yes, as a managed service. We connect to your stock source once: the Trajekt app produces the Google Vehicle Ads feed, and we build and maintain the Microsoft automotive feed as a custom feed from the same data, so both stay in step."),
    ("Yes. Trajekt generates Microsoft Automotive Ads feeds from the same vehicle inventory used for Google Vehicle Ads. UK-specific formatting: miles, GBP, and the attributes Microsoft",
     "Yes, through the managed service: we build the Microsoft automotive feed as a custom feed from the same stock data as your Google Vehicle Ads feed (the self-serve app has no Microsoft vehicle output). UK-specific formatting: miles, GBP, and the attributes Microsoft"),
    ("Trajekt handles both formats from the same source data, so you don", "On the managed service we build both from the same source data, so you don"),
    ("Trajekt generates Microsoft-compatible vehicle feeds from your existing inventory source.", "We build Microsoft-compatible vehicle feeds from your existing inventory source, as part of the managed service."),
    ("Trajekt generates your Microsoft vehicle feed from the same source as your Google Vehicle Ads", "We build your Microsoft vehicle feed from the same source as your Google Vehicle Ads"),
])

# 16 Dec 2026: /vehicle-ads-guide is now a bespoke page (_build/pages/vehicle-ads-guide.html) written from sourced research,
# so the corrections for the old template no longer apply.
CLAIMS.pop("vehicle-ads-guide.html", None)

# 16 Dec 2026: contextual links to the Auto Trader alternatives guide.
CLAIMS.setdefault("used-car-dealer-feed.html", []).append((
    "The dominant car portals keep raising subscription costs, and every listing sits next to a dozen competitors.",
    'The dominant car portals keep raising subscription costs, and every listing sits next to a dozen competitors (our guide to <a href="/autotrader-alternatives">Auto Trader alternatives</a> sets out what dealers pay and the options).'))

# 18 Dec 2026 key-page refresh: Microsoft Merchant Center store steps, sourced from
# learn.microsoft.com/en-us/advertising/guides/product-ads and
# about.ads.microsoft.com/en/solutions/ad-products-formats/retail/shopping-campaigns (+ /performance-max).
# Replaces the unsourced "Products > Feeds, Scheduled fetch" path.
CLAIMS.setdefault("microsoft-shopping-feed.html", []).extend([
    ("How do I set up Microsoft Merchant Center?", "How do I create a Microsoft Merchant Center store?"),
    ("Go to ads.microsoft.com, create a Microsoft Advertising account, then Tools > Microsoft Merchant Center > Create Store. Verify your website, add a feed under Products > Feeds, choose Scheduled fetch, enter your Trajekt URL.",
     "Sign in to Microsoft Advertising (or create an account), then claim your website domain: Microsoft requires this before you can build a store, and an existing UET tag on your site can be used to validate it. Next go to Tools > Microsoft Merchant Center, click Create store and enter your store details. Add products with Google Import from your Google Merchant Center account, by uploading a feed file (FTP or SFTP), or through the Content API. Microsoft reviews the store and its product offers before any eligible ads can serve."),
    ("Microsoft's equivalent of Performance Max uses the same product feed as Shopping campaigns.",
     "Performance Max on Microsoft Advertising can use the same Merchant Center product feed as Shopping campaigns."),
])


# 21 Dec 2026 refresh of /chatgpt-product-feed. Opened that day: developers.openai.com product feed schema and
# "Submit product feeds" guide, chatgpt.com/merchants, help.openai.com 11128490. Removes five repeated FAQs, the
# unsourced approval-rate and product-count claims, and claims that Trajekt tests URLs (it only checks their format).
CLAIMS.setdefault("chatgpt-product-feed.html", []).extend([
    ('<div class="faq-item"><button class="faq-q">Does ChatGPT Shopping cost money for merchants?</button><div class="faq-a">OpenAI&#x27;s merchant page says there are no fees on purchases that start in ChatGPT, and none on purchases made on your own site. OpenAI is moving away from a standalone Instant Checkout, so purchases complete on your own site. ChatGPT ads are a separate, paid option. Trajekt&#x27;s ChatGPT feed conversion is included in all plans.</div></div><div class="faq-item"><button class="faq-q">How many products can I submit to the ChatGPT product feed?</button><div class="faq-a">OpenAI\'s product feed schema does not publish a per-file product or file-size limit, so check with OpenAI during onboarding if your catalogue is very large. On Trajekt, the number of products depends on your plan, from 50 on Free to unlimited on Agency.</div></div><div class="faq-item"><button class="faq-q">Can I use my existing Shopify store to feed ChatGPT Shopping?</button><div class="faq-a">Yes. OpenAI&#x27;s Help Center says Shopify merchants are integrated through Shopify Catalog, so a direct feed is optional and mainly adds control over your data. Trajekt connects directly to your Shopify store via the Admin GraphQL API, pulls all product and variant data, converts it to OpenAI&#x27;s JSONL spec with proper field mapping, and pushes the file to your SFTP endpoint automatically on schedule.</div></div><div class="faq-item"><button class="faq-q">What is the variant_dict field in the ChatGPT feed?</button><div class="faq-a">The variant_dict is a JSON object that describes dimensions by which product variants differ, such as {&quot;color&quot;: &quot;Navy&quot;, &quot;size&quot;: &quot;M&quot;}. It must only contain dimensions that actually vary within the product group, if all variants of a product share the same colour, do not include colour in variant_dict. Including unnecessary dimensions causes OpenAI to inflate your product count significantly. Trajekt calculates variant dimensions correctly by analysing your entire catalogue before output.</div></div><div class="faq-item"><button class="faq-q">My products are getting disapproved in ChatGPT, what&#x27;s wrong?</button><div class="faq-a">Common causes of ChatGPT feed disapprovals include: URLs returning 404 errors, price mismatches between feed and website, descriptions containing HTML markup, variant_dict listing dimensions that do not vary, and missing required fields. Trajekt automatically strips HTML, cleans descriptions of problematic characters, and validates all URLs before submission.</div></div>',
     ''),
    ("The process has four steps: 1) Register at chatgpt.com/merchants and complete business verification, 2) Receive your unique SFTP endpoint credentials from OpenAI after approval, 3) Format your product catalogue to OpenAI's spec with all required fields in JSONL format, 4) Push the compressed file to your SFTP endpoint on a regular schedule. Trajekt automates steps 3 and 4 entirely, connect your Shopify or XML source, set your schedule, and Trajekt handles the rest.",
     "OpenAI's setup guide, checked on 21 December 2026, starts in ChatGPT's Business Hub (chatgpt.com/business-hub). Claim your business, verify your identity, choose the countries and currencies you sell in, then prepare a feed that follows OpenAI's schema. You can upload it by hand, give OpenAI a hosted HTTPS link or send it by SFTP. Each delivery is a full snapshot of your catalogue. Trajekt builds the file and refreshes it on a schedule, with SFTP delivery on Growth and above."),
    ("OpenAI's merchant page says shopping is live for ChatGPT users in the US and will expand to more regions over time, with no UK date given, and its feed schema says the standard upload targets the US. ChatGPT can still read UK product pages through its search crawler, and UK businesses can buy ChatGPT ads self-serve. Trajekt can generate your feed now, so it is ready when OpenAI confirms UK feed support.",
     'Not for feeds yet, as far as OpenAI has published. On 21 December 2026 its merchant page said shopping is live for ChatGPT users in the US and will expand to more regions over time, with no UK date. Its feed schema says the shared format currently represents the US, Canada and Mexico, and that standard uploads target the US whatever country you put in the file. ChatGPT can still use public web pages to find products, and UK businesses can buy ChatGPT ads self-serve. Trajekt can build your feed now, so it is ready when OpenAI confirms UK support.'),
    ('The variant_dict field is a JSON object that describes the dimensions by which product variants differ, for example {"color": "Navy", "size": "M"}. Critically, it must only contain dimensions that actually vary within a product group. Including a dimension that does not vary, such as colour on a single-colour product, misdescribes the product group to ChatGPT. Trajekt calculates variant dimensions correctly by analysing your entire catalogue before generating output.',
     'variant_dict is a JSON object that holds the options selected for one variant, for example {"color": "Navy", "size": "M"}. OpenAI asks for a separate row per variant, each with its own item_id, a shared group_id, listing_has_variations set to true, the same option names across the group and a unique combination of options. Without a group_id and listing_has_variations, OpenAI ignores variant_dict. Trajekt looks across the whole catalogue first and fills it with the options that differ within each group.'),
    ('Common ChatGPT disapproval causes include: product URLs returning 404 or 301 redirect errors, price mismatches between feed and live website, HTML markup in description fields, missing required fields, variant_dict listing dimensions that do not vary, and promotional wording in descriptions. Trajekt checks for these before each run, and price or URL problems are fixed at source in your store.',
     "Start with the rules in OpenAI's schema. A row is rejected if availability is missing or not one of the listed values, and Google's preorder is written pre_order here. Then check that all 11 required fields have a value, that product and image links are public, that prices are written like 12.50 GBP, and that any GTIN has 8, 12, 13 or 14 digits with a valid check digit. Trajekt strips HTML from descriptions and converts availability values for you. Prices and broken links are fixed at source in your store."),
    ('What is the variant_dict field and why does it matter?',
     'What is the variant_dict field?'),
    ("My products keep getting disapproved, what's causing it?",
     'Why are my products being rejected from the ChatGPT feed?'),
    ('<div class="faq-item">\n <button class="faq-q">Is the ChatGPT shopping feed the same as my Google Shopping feed?</button>',
     '<div class="faq-item">\n <button class="faq-q">How do I apply to the ChatGPT merchant program?</button>\n <div class="faq-a">Use the form at chatgpt.com/merchants. It asks for your name, job title, work email, LinkedIn page, company, head office country, website, product categories and number of SKUs, and whether your feed already meets OpenAI\'s specification. The country list includes the United Kingdom. OpenAI says anyone who has already applied is on the waitlist, and that Shopify and Etsy sellers are already integrated and do not need to apply.</div>\n </div>\n <div class="faq-item">\n <button class="faq-q">Do I need a feed if ChatGPT already crawls my site?</button>\n <div class="faq-a">No. OpenAI\'s merchant page says a feed is not required, but gives you greater control over how your products appear and helps keep the information accurate and up to date. If you sell through Shopify, your catalogue already reaches ChatGPT through Shopify Catalog.</div>\n </div>\n <div class="faq-item">\n <button class="faq-q">Is the ChatGPT shopping feed the same as my Google Shopping feed?</button>'),
    ('It recommends real products pulled from merchant feeds, image, price, availability and a link. No feed, no seat at the table.',
     'It shows real products with an image, price and link, using merchant feeds and public web pages. A feed is not compulsory, but it gives you more control over what ChatGPT says about your products.'),
    ('ChatGPT answers from product feeds',
     'ChatGPT answers with real products'),
    ("High intent, no competing listings on the page. The shopper asked for exactly what you sell, and you're the answer.",
     'The shopper asked for what you sell. Where several shops stock the same item, OpenAI says it ranks them on availability, price, quality and whether you are the maker or main seller.'),
    ('Your product wins the moment',
     'Good data helps you get picked'),
    ('<span>Shopify &amp; WooCommerce native</span>',
     '<span>Shopify in one click, any other store by feed link</span>'),
    ("OpenAI's standard upload currently targets the US, so confirm UK support with OpenAI before relying on GB values.",
     "OpenAI's shared format currently covers the US, Canada and Mexico, so confirm UK support with OpenAI before relying on GB values."),
    ("<li>Including variant dimensions that don't actually vary</li>",
     '<li>Using different option names within one variant group</li>'),
    ('From your store to ChatGPT Shopping in minutes',
     'From your store to a ChatGPT product feed'),
    ('Trajekt handles every step of the ChatGPT feed pipeline, no developers, no spreadsheets, no manual exports.',
     'Trajekt builds the file, checks it and keeps it current. OpenAI decides which merchants and countries it accepts, so apply or claim your business there first.'),
    ("Checked against OpenAI's product feed schema on 14 December 2026.",
     "Checked against OpenAI's product feed schema on 21 December 2026."),
    ('Product name. Plain text only, max 150 chars.',
     'Product name, including the variant where relevant. Aim for 150 characters at most.'),
    ('Plain text description. No HTML, no markdown, no special characters.',
     'Factual, plain text description. Aim for 5,000 characters at most.'),
    ('Direct URL to product page. Must return HTTP 200.',
     'Product page for this item, with the variant selected where possible. Must be public.'),
    ('Primary product image URL. HTTPS required.',
     'Main image showing this variant. Must be public; HTTPS preferred.'),
    ('in_stock / out_of_stock / pre_order / backorder / unknown</td>',
     'in_stock / out_of_stock / pre_order / backorder / unknown. Any other value rejects the row.</td>'),
    ('Array of ISO 3166-1 alpha-2 country codes. Standard uploads currently use US.',
     'Array of two-letter country codes. The shared format currently covers US, CA and MX, and standard uploads use US whatever you enter.'),
    ("Country of the seller's store. Standard uploads currently use US.",
     "Country of the seller's store. Standard uploads use US whatever you enter."),
    ('JSON object of variant dimensions that actually vary.',
     'JSON object of the options selected for this variant.'),
    ('Global Trade Item Number (barcode/EAN).</td><td>5055975829374</td>',
     'Barcode number (EAN in the UK): 8, 12, 13 or 14 digits with a valid check digit.</td><td>09506000134352</td>'),
    ('Comma-separated additional product image URLs.',
     'More images of this item: an array in JSONL, a comma-separated list in CSV.'),
    ('Everything you need to win in ChatGPT Shopping',
     'What Trajekt does with your ChatGPT feed'),
    ("The ChatGPT feed has quirks that generic feed tools miss. Trajekt was built by PPC practitioners who know exactly what OpenAI's validation looks for.",
     'OpenAI has its own field names, availability values and variant rules. Trajekt applies them to your catalogue on every run.'),
    ('factual, clean, keyword-rich descriptions that ChatGPT understands and trusts.',
     'using facts from your own product data, for you to review.'),
    ("Use them in rules to enrich your feed with data that generic feed tools can't access.",
     'Use them in rules to add detail a basic export leaves out.'),
    ('Every field is validated before submission, URL accessibility, price format, character encoding, required field presence, and JSONL structure integrity. No nasty surprises.',
     'Trajekt checks required fields, availability values and price format before the file goes out. You can also run any ChatGPT feed through our <a href="/feed-audit#check">free feed checker</a>.'),
    ('The variant_dict problem: and why it matters',
     'How to fill in variant_dict'),
    ('The single biggest mistake UK merchants make with their ChatGPT feed is incorrect variant_dict usage. If you include a colour dimension in variant_dict for every product, even single-colour products, the feed describes variation that does not exist. Keep variant_dict to the dimensions that genuinely change within each group_id.',
     'Send one row per variant. Every row in the group shares a group_id that is different from its item_id, sets listing_has_variations to true, uses the same option names and has its own combination of options. If group_id or listing_has_variations is missing, OpenAI ignores variant_dict and the sizes and colours are not linked.'),
    ('Trajekt solves this by running a pre-pass over your entire catalogue to identify which dimensions actually vary within each product group before writing a single variant_dict. If a product only has one colour, colour is excluded from variant_dict entirely. This alone can increase your ChatGPT approval rate significantly.',
     'Trajekt reads the whole catalogue before it writes the feed, works out which options differ within each product, and puts those in variant_dict. Colour and size should also match the color and size fields on the same row, because OpenAI does not reconcile the two for you.'),
    ('<li>Validates all required fields before submission</li>',
     '<li>Checks required fields before the file is sent</li>'),
    ('Start getting your products into ChatGPT Shopping today',
     'Get your ChatGPT product feed ready'),
])


# 23 Dec 2026 refresh (run 3): Perplexity, Pinterest and Meta product feed pages. Sources, opened 23 Dec: Perplexity blog
# (18 Nov 2024, 25 Nov 2025), help centre 10352906 and 12932923, docs.perplexity.ai/guides/bots; Pinterest Business help
# before-you-get-started-with-catalogs and data-source-ingestion; Meta Business Help 120325381656392, 125074381480892,
# 1275400645914358, 686259348512056, 890714097648074. Trajekt's Meta output is Google-format XML (app api/run-feed.js).
CLAIMS.setdefault('perplexity-product-feed.html', []).extend([
    ('<h2 style="margin-bottom:40px">Perplexity Shopping Feed</h2>',
     '<h2 style="margin-bottom:40px">Perplexity shopping feed management: what we do</h2>'),
    ('<h3>Pricing accuracy</h3><p>Perplexity displays real-time pricing in shopping results. Price accuracy between feed and website is important for Perplexity listing quality.</p>',
     '<h3>Pricing accuracy</h3><p>Perplexity says it favours merchants who supply availability, reviews, pricing and specifications. We keep the price and stock in the feed in step with your website.</p>'),
    ("<h3>Structured data</h3><p>Complete, structured product data (GTINs, brand, category, specifications) helps Perplexity's AI understand and match your products to user queries.</p>",
     '<h3>Structured data</h3><p>GTIN, brand, category and specifications describe a product without guesswork. We fill the gaps in your store data before the feed goes anywhere.</p>'),
    ('<h3>Landing page quality</h3><p>Perplexity evaluates landing page quality alongside feed data. Well-structured product pages with schema markup perform better in AI search.</p>',
     '<h3>Product pages checked</h3><p>Perplexity also finds products on the web, so your product pages matter as much as a feed. We check that PerplexityBot can reach them and that they match the feed.</p>'),
    ("<h3>Daily refresh</h3><p>Keep pricing and availability current, Perplexity's AI surfaces real-time information and outdated data reduces listing quality.</p>",
     '<h3>Daily refresh</h3><p>Prices and stock change every day. The feed is rebuilt on a schedule, so it does not go stale between edits.</p>'),
    ('<div class="faq-item"><button class="faq-q">How do I join the Perplexity merchant programme?</button><div class="faq-a">Visit Perplexity\'s Merchant Program sign-up form, linked from its shopping announcements. Ask which feed format it accepts and whether UK stores are eligible yet, as its shopping features launched for US users first.</div></div>',
     '<div class="faq-item"><button class="faq-q">How do I join the Perplexity merchant programme?</button><div class="faq-a">Perplexity announced its Merchant Program in November 2024 with a sign-up form, aimed at large retailers and free to join. The old perplexity.ai/merchant address no longer loads (checked 23 December 2026), so start from the form linked in that announcement. Ask which feed format it accepts and whether UK stores are eligible yet.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What product data helps Perplexity AI understand your products?</button><div class="faq-a">Perplexity\'s AI evaluates: complete product titles with key attributes, detailed factual descriptions (no marketing fluff), accurate pricing, GTINs/barcodes, correct google_product_category assignment, and high-quality images. Products with complete structured data are better matched to natural language queries.</div></div>',
     '<div class="faq-item"><button class="faq-q">What product data helps Perplexity AI understand your products?</button><div class="faq-a">Perplexity\'s help centre says it favours merchants who provide availability, reviews, pricing and specifications. In feed terms that means a clear title, a factual description, a correct price and stock status, a GTIN and brand, and the specifications a shopper would compare.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How do AI search engines decide which products to show?</button><div class="faq-a">AI search engines like Perplexity evaluate multiple signals: feed data quality (completeness and accuracy), website authority, product reviews and ratings, price competitiveness, availability, and semantic relevance to the query. Unlike traditional keyword matching, AI engines understand product context and user intent, making factual, descriptive product data more important than keyword stuffing.</div></div>',
     '<div class="faq-item"><button class="faq-q">How does Perplexity decide which products to show?</button><div class="faq-a">Perplexity says it ranks products much as it ranks sources, by authority and relevance, and that past searches and saved preferences refine the results. Its help centre says merchants cannot pay to be listed. Other AI search engines have their own rules.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Is Perplexity a significant commerce channel for UK merchants?</button><div class="faq-a">Not yet a proven one. Perplexity launched shopping in November 2024 and relaunched it as free for all US users in November 2025, but neither announcement names a UK date. Treat it as a channel to prepare for: allow PerplexityBot in robots.txt and keep your product pages and data accurate.</div></div>',
     '<div class="faq-item"><button class="faq-q">Is Perplexity shopping available in the UK?</button><div class="faq-a">Not as far as Perplexity has said. Perplexity\'s help centre says Instant Buy is available to users in the United States, and none of its shopping announcements gives a UK date. Treat it as a channel to prepare for: allow PerplexityBot in robots.txt and keep your product pages and data accurate.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Can I use AI to improve my Perplexity product descriptions?</button><div class="faq-a">Yes, this is one of the highest-impact uses of Trajekt\'s AI Rules for Perplexity. AI search engines evaluate descriptions for factual richness and relevance to conversational queries. Rewriting descriptions to be structured, factual, and feature-rich (without marketing language) directly improves performance in AI search engines like Perplexity.</div></div>',
     '<div class="faq-item"><button class="faq-q">Can I use AI to improve my Perplexity product descriptions?</button><div class="faq-a">Yes. Trajekt\'s AI rules can rewrite thin or promotional descriptions into plain, factual ones using the data you already hold. Check the results before they go live, because an invented specification does more harm than a short description.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Does Perplexity charge for product listings?</button><div class="faq-a">Perplexity describes its Merchant Program as free, and it has published no pricing for product listings. Check perplexity.ai/merchant for current terms.</div></div>',
     '<div class="faq-item"><button class="faq-q">Does Perplexity charge for product listings?</button><div class="faq-a">Perplexity describes its Merchant Program as free for merchants, and says advertisers cannot pay to be listed in its product results.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What types of products perform well in Perplexity shopping?</button><div class="faq-a">Products with clear specifications, objective comparison points, and price sensitivity perform well: electronics, appliances, books, sports equipment, and tools. Products requiring subjective evaluation (art, luxury fashion) or personalised recommendation perform less well without detailed product data.</div></div>',
     ''),
    ('<div class="faq-item"><button class="faq-q">How does Perplexity handle product pricing?</button><div class="faq-a">Perplexity displays prices from your feed and cross-references them with publicly available pricing data. Price accuracy is important, significantly inflated or out-of-date prices reduce listing quality scores. Daily feed updates keep Perplexity listings current.</div></div>',
     ''),
    ('<div class="faq-item"><button class="faq-q">What format does Perplexity AI use for product feeds?</button><div class="faq-a">Perplexity AI uses a structured product feed for inclusion in Perplexity AI shopping results. Trajekt generates this format automatically from your Shopify, WooCommerce, Magento, or BigCommerce store, with daily automated updates and no manual uploads.</div></div>',
     ''),
    ('<p>Trajekt generates your Google Shopping compatible feed that also powers Perplexity commerce, with AI-optimised descriptions for conversational AI search.</p>',
     '<p>We check your product data and crawler access, then build a feed you can offer to Perplexity from the same products as your Google Shopping feed.</p>'),
    ('<section class="section" id="faq">',
     '<section class="section"><div class="container" style="max-width:860px">\n<h2 style="margin-bottom:16px">How to get your products into Perplexity shopping</h2>\n<p style="margin-bottom:14px">There are two routes: the product pages Perplexity finds for itself, and the data you give it. Most UK shops can only act on the first today, so start there.</p>\n<ol style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Let PerplexityBot in.</strong> It is the crawler that surfaces websites in Perplexity search results. Check robots.txt and any firewall or bot protection. Perplexity says a robots.txt change can take up to 24 hours to apply.</li>\n<li><strong>Make each product page complete.</strong> Show price, stock, specifications and reviews on the page itself.</li>\n<li><strong>Get one clean feed ready.</strong> A correct <a href="/google-shopping-feed">Google Shopping feed</a> already holds most of what any shopping assistant needs.</li>\n<li><strong>Apply to the Merchant Program.</strong> Ask about the feed format and UK eligibility before you pay anyone to build an integration.</li>\n</ol>\n<h2 style="margin:36px 0 16px">What an AI-ready product feed for Perplexity contains</h2>\n<p style="margin-bottom:14px">Perplexity has not published a specification, so nobody can sell you a certified Perplexity feed. These fields follow from what Perplexity says it looks for, and they work for <a href="/chatgpt-product-feed">ChatGPT</a> and Google too:</p>\n<ul style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Identity:</strong> a stable ID, GTIN, brand and MPN.</li>\n<li><strong>Offer:</strong> price in GBP, sale price, availability and the product link.</li>\n<li><strong>Specifications:</strong> size, colour, material, dimensions and compatibility as separate fields, not buried in the description.</li>\n<li><strong>Proof:</strong> genuine review ratings and counts, where you have them.</li>\n</ul>\n<h2 style="margin:36px 0 16px">Perplexity product feed integration: Shopify and other platforms</h2>\n<p style="margin-bottom:14px">When shopping launched in 2024, Perplexity said product discovery drew on platform integrations including Shopify, for stores that sell and ship to the US. Its help page for paying with PayPal also mentions merchants on BigCommerce, Shopware and Wix. Those are US arrangements, and we found no UK equivalent on 23 December 2026.</p>\n<p style="margin-bottom:14px">For more on getting product data ready for assistants, read our <a href="/blog/ai-commerce-feed-optimisation-guide">guide to optimising a feed for AI shopping</a>.</p>\n</div></section>\n<section class="section" id="faq">'),
])
CLAIMS.setdefault('pinterest-product-feed.html', []).extend([
    ("Trajekt converts your catalogue to Pinterest's CSV format with correct item_group_id handling, Google taxonomy mapping, and daily refresh.",
     'A Pinterest product feed needs seven fields and a link Pinterest can fetch every day. Our team builds it from your existing products, with variants grouped and categories mapped.'),
    ('2:3</span></div><div class="stat-lbl">recommended image ratio for Pinterest shopping ads (1000 x 1500 pixels)',
     '2:3</span></div><div class="stat-lbl">main image shape. Pinterest asks for at least 1000 x 1500 pixels'),
    ('Key fields Trajekt generates from your Shopify or WooCommerce product data.',
     'Pinterest also accepts TSV, XML and Google Sheets. These are the main fields we send from your store data.'),
    ('in stock / out of stock / preorder',
     'in stock / out of stock / pre-order'),
    ('2:3 ratio ideal for Pinterest',
     'At least 1000 x 1500 pixels'),
    ('Lifestyle images strongly recommended',
     'Up to 10. Pinterest makes a new Pin for each'),
    ('<h3>Vertical image selection</h3><p>Pinterest favours 2:3 (1000x1500px) vertical images. Trajekt rules can select the correct image orientation from your product image arrays.</p>',
     '<h3>Vertical image selection</h3><p>Pinterest asks for a main image of at least 1000 x 1500 pixels. Where your store holds several images, rules can choose which one goes first.</p>'),
    ('<h3>UTM tracking</h3><p>Trajekt adds Pinterest UTM parameters to your product URLs for accurate traffic attribution in your analytics.</p>',
     '<h3>UTM tracking</h3><p>Pinterest has an ad_link field for tracked links from shopping ads. We fill it with your UTM parameters, so the traffic shows up properly in your analytics.</p>'),
    ('<h3>Sale prices</h3><p>Pinterest displays sale prices prominently on Product Pins. Trajekt includes correctly formatted sale_price with GBP currency code.</p>',
     '<h3>Sale prices</h3><p>Pinterest treats sale_price as the current price when you send it. We include it only when it is lower than the full price, with the GBP code.</p>'),
    ('<h3>Daily fetch URL</h3><p>Pinterest fetches your Trajekt feed URL daily, keeping Product Pins current without manual uploads.</p>',
     '<h3>Daily fetch URL</h3><p>Pinterest reads a hosted feed once every 24 hours. You give it one link and nobody has to upload files by hand.</p>'),
    ('<div class="faq-item"><button class="faq-q">What format does Pinterest use?</button><div class="faq-a">Pinterest accepts CSV, TSV, and XML. TSV is most common. Files must be UTF-8 encoded. Pinterest Business Hub also supports Google Sheets for smaller catalogues.</div></div>',
     '<div class="faq-item"><button class="faq-q">What format does Pinterest use?</button><div class="faq-a">Pinterest accepts TSV, CSV, XML (RSS 2.0 or ATOM 1.0) and Google Sheets. Files must be UTF-8 encoded, and compressed files are fine as long as they are not password protected.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How do images affect Pinterest performance?</button><div class="faq-a">Images are critical on Pinterest. Recommended ratio: 2:3 (1000x1500px). Pinterest\'s specification sets a minimum of 1000 x 1500 pixels for the main image, so smaller square packshots fall short. Use clean product photography. Vertical images take more screen space in the feed.</div></div>',
     '<div class="faq-item"><button class="faq-q">What image size does a Pinterest product feed need?</button><div class="faq-a">Pinterest\'s specification asks for a main image of at least 1000 x 1500 pixels, so many square packshots fall short. You can add up to 10 extra images of at least 75 x 75 pixels, and Pinterest creates a new Pin for each. If you replace an image, give it a new link or Pinterest will not pick up the change.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Does Pinterest Shopping work in the UK?</button><div class="faq-a">Yes. Pinterest Shopping and Catalogue functionality is fully available for UK merchants. You need a verified Pinterest Business Account with a claimed website. Shopping Ads are available in the UK.</div></div>',
     '<div class="faq-item"><button class="faq-q">Does Pinterest Shopping work in the UK?</button><div class="faq-a">Yes. The UK is one of the countries where businesses can buy Pinterest ads directly, and Pinterest launched shopping features here in 2020. You need a business account, a claimed website and a site that shows contact details, a delivery policy and a refund policy.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How often does Pinterest refresh catalogue data?</button><div class="faq-a">Pinterest processes catalogue updates daily. Provide a hosted feed URL for automatic fetching. Trajekt generates your Pinterest CSV daily and provides a stable fetch URL for Pinterest Business Hub.</div></div>',
     '<div class="faq-item"><button class="faq-q">How often does Pinterest refresh catalogue data?</button><div class="faq-a">Pinterest reads a hosted feed once every 24 hours, and you can choose the start time. If you upload files by hand instead, update them at least every 30 days or Pinterest stops showing the products organically. After 90 days they stop showing in ads too.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What is the checkout_link field?</button><div class="faq-a">checkout_link is a separate URL for tracked checkout. It differentiates Pinterest-referred purchases in analytics. Trajekt can add UTM parameters to product URLs for Pinterest traffic attribution.</div></div>',
     '<div class="faq-item"><button class="faq-q">What is the ad_link field in a Pinterest feed?</button><div class="faq-a">ad_link holds a tracked version of the product link, used for traffic from Pinterest shopping ads. Put your UTM parameters there and keep the normal product address in link. Older guides mention checkout_link, but it is not in Pinterest\'s current catalogue specification.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What are the image requirements for Pinterest Shopping Ads?</button><div class="faq-a">High-quality product images, clean backgrounds, no promotional overlays. Vertical 2:3 (1000x1500px) for best performance. Include multiple angles via additional_image_link.</div></div>',
     ''),
    ('<div class="faq-item"><button class="faq-q">What format does Pinterest use for product feeds?</button><div class="faq-a">Pinterest uses a CSV product feed with Pinterest-specific fields including additional_image_link for multiple product images. Trajekt generates this format automatically from your Shopify, WooCommerce, Magento, or BigCommerce store, with daily automated updates and no manual uploads.</div></div>',
     ''),
    ('<div class="faq-item"><button class="faq-q">How often should I update my Pinterest product feed?</button><div class="faq-a">Daily updates are recommended for Pinterest. This ensures prices, availability, and new products are kept current. Trajekt automates this on a daily or twice-daily schedule.</div></div>',
     ''),
    ('<section class="section" id="faq">',
     '<section class="section"><div class="container" style="max-width:860px">\n<h2 style="margin-bottom:16px">How to set up a Pinterest product feed</h2>\n<p style="margin-bottom:14px">These are the steps in Pinterest\'s own help pages, checked on 23 December 2026. The account owner has to add the first feed.</p>\n<ol style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Prepare the account.</strong> Use a Pinterest business account, claim your website and install the Pinterest tag.</li>\n<li><strong>Host the feed.</strong> It needs a direct link that Pinterest can open without extra clicks. Dropbox links do not work.</li>\n<li><strong>Add it.</strong> On a desktop, open the menu, choose Catalogues and product groups, then Add data source, and use the Provide URL link tab.</li>\n<li><strong>Choose the country and language with care.</strong> You cannot change either one later. Set the default currency to GBP.</li>\n<li><strong>Test, then create.</strong> Paste a sample into the test box, fix any errors, then click Create Pins. Pinterest emails you about the status.</li>\n</ol>\n<p style="margin-bottom:14px">Our <a href="/help/pinterest-setup">Pinterest setup article</a> covers the Trajekt side.</p>\n<h2 style="margin:36px 0 16px">Pinterest product feed optimisation: fix these first</h2>\n<ul style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Missing required fields.</strong> Pinterest says the whole catalogue fails if a required field is missing or badly formatted, not just the one product.</li>\n<li><strong>Prices without GBP.</strong> A price with no currency code is read as US dollars.</li>\n<li><strong>Small or square images.</strong> Check the main image against the 1000 x 1500 minimum.</li>\n<li><strong>Titles without the variant.</strong> Pinterest asks for colour and size in the title, up to 500 characters.</li>\n<li><strong>Changed images on old links.</strong> A new image needs a new address.</li>\n</ul>\n<p style="margin-bottom:14px">Not sure Pinterest suits your products? Read <a href="/blog/pinterest-shopping-uk-guide">whether Pinterest Shopping is worth it in the UK</a>, or see how we handle <a href="/managed-feed-management">feed management</a> across every channel.</p>\n</div></section>\n<section class="section" id="faq">'),
])
CLAIMS.setdefault('meta-shopping-feed.html', []).extend([
    ("Meta's shopping catalogue powers Dynamic Product Ads, Instagram Shopping, and Advantage+ Catalogue campaigns. Trajekt converts your catalogue to Meta's CSV format and keeps it refreshed daily, correct item groups, image validation, and sale prices included.",
     'A Facebook product feed is the file that fills your Meta catalogue, which supplies Advantage+ catalogue ads and Shops on Facebook and Instagram. Trajekt builds it from your store, groups the variants and refreshes it on a schedule.'),
    ('Shopify & WooCommerce native</span>',
     'Shopify in one click, others by feed link</span>'),
    ('DPA retargeting ready</span>',
     'Works with catalogue ads</span>'),
    ('<span class="hi">50</span></div><div class="stat-lbl">extra images Meta\'s catalogue accepts per item</div>',
     '<span class="hi">500 x 500</span></div><div class="stat-lbl">pixels, the smallest product image Meta accepts</div>'),
    ('minimum feed refresh Meta supports',
     'the most frequent scheduled upload Meta offers'),
    ('Format: <strong>CSV</strong>. Key fields Trajekt generates from your Shopify or WooCommerce product data.',
     'Format: <strong>XML</strong>, using the Google Merchant Centre field names Meta also reads. Meta accepts CSV, TSV, XLSX and Google Sheets too. These are the main fields.'),
    ('<h3>Image validation</h3><p>Meta rejects images under 500x500px. Trajekt validates image dimensions and flags low-resolution products before your feed reaches Meta.</p>',
     '<h3>Missing images flagged</h3><p>Meta needs JPEG or PNG images of at least 500 x 500 pixels and under 8 MB. Trajekt warns you when products have no image, and rules can choose a better one.</p>'),
    ('<h3>Item group handling</h3><p>Correct item_group_id grouping enables Meta to show the right variant to the right person based on their browsing history.</p>',
     '<h3>Item group handling</h3><p>Variants of one product share an item_group_id, so Meta treats each size and colour as part of the same item.</p>'),
    ('<h3>Sale prices</h3><p>Trajekt includes sale_price and sale_price_effective_date, so discounted products show the strikethrough price in ads.</p>',
     '<h3>Sale prices</h3><p>Trajekt sends sale_price, and sale_price_effective_date when your data has the dates. Without dates, Meta keeps the sale price until you remove it.</p>'),
    ('<h3>DPA retargeting</h3><p>Full Pixel-compatible feed setup so Dynamic Product Ads can retarget visitors with the exact products they browsed.</p>',
     '<h3>IDs that match your pixel</h3><p>Meta matches the ID in your feed to the content ID your pixel sends, and they must be identical. A rule can change the feed ID to match.</p>'),
    ('<h3>Scheduled fetch URL</h3><p>Provide Commerce Manager with your Trajekt URL and Meta fetches updates automatically on your chosen schedule.</p>',
     '<h3>Scheduled fetch URL</h3><p>Give Commerce Manager your Trajekt link and choose an hourly, daily or weekly schedule. Meta collects the file for you.</p>'),
    ('<div class="faq-item open"><button class="faq-q">What is a Meta shopping catalogue?</button><div class="faq-a">A Meta shopping catalogue is a product data file uploaded to Meta Commerce Manager. It powers Dynamic Product Ads on Facebook and Instagram, Facebook Shop, Instagram Shop, and Advantage+ Catalogue campaigns. Required fields include id, title, description, availability, condition, price, link, image_link, and brand.</div></div>',
     '<div class="faq-item open"><button class="faq-q">What is the difference between a Facebook product feed and a Meta catalogue?</button><div class="faq-a">A Meta catalogue holds the product data behind your ads and Shops on Facebook and Instagram. A product feed is the file that fills it. You manage both in Commerce Manager, and Meta recommends keeping to one catalogue.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What format does Meta use?</button><div class="faq-a">Meta accepts CSV, TSV, RSS XML, and ATOM XML. CSV is most common. Commerce Manager also supports Google Sheets for smaller catalogues. All files must be UTF-8 encoded. Trajekt generates correctly formatted CSV with all required headers.</div></div>',
     '<div class="faq-item"><button class="faq-q">What format does Meta use?</button><div class="faq-a">Meta accepts CSV, TSV, XLSX, XML (RSS or ATOM) and Google Sheets, up to 4 GB a file. It suggests splitting a file with more than a million items. Trajekt produces an XML feed in the Google Merchant Centre format, which Commerce Manager lets you select when you add it.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How is Meta feed different from Google Shopping?</button><div class="faq-a">Similar required fields but different formats and delivery. Google uses XML submitted to Merchant Center. Meta uses CSV uploaded to Commerce Manager. Meta has unique fields like rich_text_description. Item grouping and variant handling also differ.</div></div>',
     '<div class="faq-item"><button class="faq-q">How is Meta feed different from Google Shopping?</button><div class="faq-a">The core fields are nearly the same, and Commerce Manager can read a file formatted for Google Merchant Centre. The rules differ in places: Meta needs images of at least 500 x 500 pixels, allows titles of up to 200 characters and suggests keeping them under 65. Keep a separate feed for each, so a change for one does not affect the other.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What are Meta Dynamic Product Ads?</button><div class="faq-a">DPAs are automated ads showing relevant products from your catalogue to users who previously viewed or interacted with your products. The Meta Pixel with standard events (ViewContent, AddToCart) including product id enables automatic retargeting with the exact products someone browsed.</div></div>',
     '<div class="faq-item"><button class="faq-q">What are Meta Dynamic Product Ads?</button><div class="faq-a">Dynamic product ads are now called Advantage+ catalogue ads. They pick products from your catalogue for each person, based on interest and activity such as products viewed on your site. For that to work, the product ID in the feed must exactly match the content ID in your Meta pixel.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How often should I update my Meta feed?</button><div class="faq-a">Meta processes updates daily with a scheduled fetch URL. For frequently-changing stock or prices, configure hourly updates. Outdated availability wastes ad spend and frustrates customers.</div></div>',
     '<div class="faq-item"><button class="faq-q">How often should I update my Meta feed?</button><div class="faq-a">At least once a day, and more often if prices or stock move quickly. Meta offers hourly, daily and weekly schedules for a hosted feed. Set the upload for shortly after your feed is rebuilt, so Meta always collects the latest version.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What image requirements does Meta have?</button><div class="faq-a">Minimum 500x500px. Optimal: 1080x1080px square or 1200x628px landscape. No promotional text overlays in the primary image. Multiple images per product via additional_image_link improve ad creative selection.</div></div>',
     '<div class="faq-item"><button class="faq-q">What size should Facebook catalogue images be?</button><div class="faq-a">Product images must be JPEG or PNG, at least 500 x 500 pixels and no more than 8 MB. For Shops, Meta recommends 1024 x 1024 pixels and shows images as squares. Avoid text over the product, promo codes and watermarks.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How do I set up a Meta product catalogue?</button><div class="faq-a">Go to Meta Business Suite > Commerce Manager > Create Catalogue. Choose E-commerce. Add products via data feed, paste your Trajekt feed URL and set your refresh schedule. Meta fetches automatically.</div></div>',
     '<div class="faq-item"><button class="faq-q">How do I create a Facebook catalogue?</button><div class="faq-a">In Commerce Manager, add a catalogue, keep Online products selected, choose your business portfolio, give it a name and connect your Meta pixel. Then add your product feed as a data file with a schedule. You need full control of the business portfolio.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Does Trajekt support Advantage+ Catalogue campaigns?</button><div class="faq-a">Yes. Trajekt feed output is fully compatible with Meta Advantage+ Catalogue campaigns. Feed completeness is critical for Advantage+, more fields means better AI targeting.</div></div>',
     '<div class="faq-item"><button class="faq-q">Does Trajekt support Advantage+ Catalogue campaigns?</button><div class="faq-a">Yes. Those campaigns read from your Meta catalogue, and Trajekt supplies the feed that fills it. You build and run the campaigns in Meta Ads Manager.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Can I use the same feed for Facebook and Instagram?</button><div class="faq-a">Yes. One Meta Commerce Manager catalogue automatically populates both Facebook Shop and Instagram Shop. Trajekt keeps it updated daily.</div></div>',
     '<div class="faq-item"><button class="faq-q">Can I use the same feed for Facebook and Instagram?</button><div class="faq-a">Yes. One Meta catalogue supplies ads and Shops on both Facebook and Instagram, so you need only one feed.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What format does Meta Shopping use?</button><div class="faq-a">Meta (Facebook and Instagram) Shopping uses a CSV or TSV product catalogue feed with fields including id, title, description, availability, condition, price, link, and image_link. Trajekt generates this format automatically from your Shopify or WooCommerce store.</div></div>',
     ''),
    ('<div class="faq-item"><button class="faq-q">How often should I update my Meta product catalogue?</button><div class="faq-a">Daily updates are recommended. Meta caches your product catalogue and slow updates cause price or availability mismatches in Dynamic Product Ads. Trajekt refreshes your Meta feed daily or twice daily automatically.</div></div>',
     ''),
    ('<div class="faq-item"><button class="faq-q">Does Trajekt support Meta Advantage+ Shopping?</button><div class="faq-a">Yes. Trajekt generates Meta-compatible product catalogues used by Advantage+ Shopping campaigns, Dynamic Product Ads, and Instagram Shopping, all from the same store connection.</div></div>',
     ''),
    ('<p>Trajekt generates your Meta catalogue feed with correct item groups, image validation, and daily auto-updates.</p>',
     '<p>Trajekt builds your Meta catalogue feed with variants grouped, missing images flagged and scheduled updates.</p>'),
    ('<section class="section" id="faq">',
     '<section class="section"><div class="container" style="max-width:860px">\n<h2 style="margin-bottom:16px">How to add a product feed to your Meta catalogue</h2>\n<p style="margin-bottom:14px">These are the steps in Meta\'s own help pages, checked on 23 December 2026. You need full control of the catalogue.</p>\n<ol style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Create the catalogue.</strong> In Commerce Manager, add a catalogue for online products and connect your Meta pixel.</li>\n<li><strong>Open Data sources.</strong> Click Add, then Data file.</li>\n<li><strong>Pick the file format.</strong> Commerce Manager is selected by default. For a Trajekt feed, or any feed made for Google, choose Google Merchant Centre instead.</li>\n<li><strong>Paste the feed link.</strong> Choose Use a URL or Google Sheets. The link must open the file itself, not a web page.</li>\n<li><strong>Check the field matching.</strong> Meta suggests a match for any column it does not recognise. Set the default currency to GBP.</li>\n<li><strong>Set the schedule.</strong> Pick hourly, daily or weekly, timed just after your feed is rebuilt.</li>\n</ol>\n<p style="margin-bottom:14px">Meta then shows how many products were added and any errors. Look those up in our <a href="/meta-catalogue-errors">Meta catalogue error library</a>, and see the <a href="/blog/product-images-feed-guide">image requirements by channel</a> if pictures are the problem. Selling vehicles? They need a different catalogue type: read the <a href="/meta-vehicle-ads-feed">Meta automotive inventory ads setup guide</a>.</p>\n</div></section>\n<section class="section" id="faq">'),
])

# 25 Dec 2026 refresh (run 4): Amazon and Instagram feed pages. Sources in _build/data/refresh-log.md.
CLAIMS.setdefault('amazon-product-feed.html', []).extend([
    ('<h2 style="margin-bottom:40px">Amazon Product Feed</h2>',
     '<h2 style="margin-bottom:40px">Product data for Amazon: what we prepare</h2>'),
    ('<strong>Tab-delimited flat file (category-specific template)</strong>',
     '<strong>Spreadsheet template (flat file) downloaded from Seller Central</strong>'),
    ('5055329871234',
     '5012345678900'),
    ('browse_node_id</td>',
     'recommended_browse_nodes</td>'),
    ('1731262031</td>',
     'Number from Amazon</td>'),
    ('White background required',
     'Pure white background, at least 1000 x 1000 pixels'),
    ('EAN-13 barcode',
     '13-digit EAN from GS1'),
    ('<div class="faq-item open"><button class="faq-q">How does Amazon product listing work?</button><div class="faq-a">Amazon uses flat-file CSV templates that are category-specific. You download the template for your product category from Seller Central, populate it with your product data, and upload it. Amazon processes the file, matches products to existing ASINs where possible, and creates new listings for new products. The process is more complex than Google Shopping or Meta.</div></div>',
     '<div class="faq-item open"><button class="faq-q">What is an Amazon product feed?</button><div class="faq-a">It is a file, or a stream of data sent through an API, that creates and updates your Amazon listings in bulk. Most sellers use the file: a spreadsheet template downloaded from Seller Central, with one row for each product, uploaded through Add Products. Amazon either matches a row to a product it already lists or creates a new product page.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What is an Amazon flat file?</button><div class="faq-a">An Amazon flat file is a category-specific CSV template from Amazon Seller Central. Each product category (Clothing, Electronics, Home & Garden etc.) has its own template with different required and optional fields. Common fields across all categories include item_sku, brand_name, item_name, product_description, bullet_point1-5, feed_product_type, and recommended_browse_nodes.</div></div>',
     '<div class="faq-item"><button class="faq-q">What is an Amazon flat file?</button><div class="faq-a">A flat file is the spreadsheet template Seller Central gives you for listing in bulk. The columns you must fill in depend on the type of product. Amazon advises downloading the current template for your category instead of reusing an old or generic one, because the mandatory columns change.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How do I avoid creating duplicate Amazon listings?</button><div class="faq-a">Include your product GTIN (EAN barcode) in your Amazon feed. Amazon matches products to existing ASINs by GTIN. If an ASIN already exists for your product, Amazon links your listing to that ASIN rather than creating a duplicate. Brand-registered sellers can also suppress unauthorised listings via Brand Registry.</div></div>',
     '<div class="faq-item"><button class="faq-q">How do I avoid creating duplicate Amazon listings?</button><div class="faq-a">Use the correct GTIN, which for most UK stock is the 13-digit EAN on the barcode. Amazon uses it to match your row to an existing product page, or ASIN. For variations, check that each child row points to the right parent SKU, as a wrong parent can create a standalone duplicate.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What is the Amazon Marketplace Web Service (MWS)?</button><div class="faq-a">Amazon MWS (now replaced by SP-API) is Amazon\'s API for programmatic Seller Central access. Trajekt uses Amazon SP-API to submit product feeds, update inventory, and retrieve listing status programmatically, removing the need for manual flat-file uploads via Seller Central interface.</div></div>',
     '<div class="faq-item"><button class="faq-q">Does Amazon have a product feed API?</button><div class="faq-a">Yes, the Selling Partner API, which replaced Marketplace Web Service (MWS). Since 31 July 2025 it no longer accepts the old XML and flat file listing feeds. Software now has to use the Listings Items API or the JSON listings feed. Amazon says files that sellers upload in Seller Central are not affected. Trajekt does not connect to the API: we prepare the file, and you or your marketplace tool submit it.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Does Amazon accept Google Shopping XML?</button><div class="faq-a">No. Amazon uses its own flat-file CSV format, completely different from Google Shopping XML. You cannot submit a Google Shopping feed to Amazon. Each Amazon product category requires a different template.</div></div>',
     '<div class="faq-item"><button class="faq-q">Can I use my Google Shopping feed for Amazon?</button><div class="faq-a">Not as it is. Amazon needs its own template, with its own column names and category fields. The product data underneath is much the same, so a clean Google feed is a good starting point: titles, barcodes, brand, prices and images can be mapped across, and the Amazon-only fields added.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What Amazon policies should I know about?</button><div class="faq-a">Key Amazon policies: products must be brand new unless listing as used/collectible; prices must match your listed price; prohibited products list is extensive (check your category); images must meet Amazon\'s requirements (white background, product fills 85%+ of frame, minimum 1000px); titles have character limits (typically 200 characters).</div></div>',
     '<div class="faq-item"><button class="faq-q">What are the image and title rules for Amazon UK?</button><div class="faq-a">The main image needs a pure white background (RGB 255, 255, 255), the product filling at least 85% of the frame, and no text, logos or badges. Amazon UK asks for at least 1000 x 1000 pixels. Its listing guide sets a title limit of 200 characters, or 80 or 150 in some categories. A shorter 75 character limit was reported in July 2026, so check the limit shown in your own Seller Central account.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How long does Amazon take to process product feeds?</button><div class="faq-a">Amazon does not publish fixed processing times, and new listings usually take longer than stock and price updates. New ASINs may take longer to appear in search results as Amazon crawls and indexes the listing page.</div></div>',
     '<div class="faq-item"><button class="faq-q">How do I know if my Amazon upload worked?</button><div class="faq-a">Download the processing report. It shows which rows failed and why. Fix those rows and upload them again, not the whole file. Amazon suggests testing with 5 to 10 products before you send a full catalogue.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What format does Amazon UK use for product feeds?</button><div class="faq-a">Amazon accepts product data via Seller Central flat file uploads (tab-delimited text) or via the Selling Partner API. The exact format varies by product category, each Amazon category has its own template with specific required attributes.</div></div>',
     '<div class="faq-item"><button class="faq-q">Do I need a Professional account to upload in bulk?</button><div class="faq-a">Yes, going by the plan table on Amazon UK. Listing in bulk, managing stock with feeds and spreadsheets, and API access are ticked for the Professional plan only. Amazon UK shows that plan at £25 a month excluding VAT, plus selling fees (checked 25 December 2026).</div></div>'),
    ('<section class="section" id="faq">',
     '<section class="section"><div class="container" style="max-width:860px">\n<h2 style="margin-bottom:16px">How to upload an Amazon product feed in Seller Central</h2>\n<p style="margin-bottom:14px">These steps come from Amazon\'s own seller guides, checked on 25 December 2026. Menu names can differ slightly between accounts.</p>\n<ol style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Get the right template.</strong> In the Catalogue menu choose Add Products, open the Spreadsheet tab and download a blank template. There are separate ones for products Amazon already lists, for new products and for updating details.</li>\n<li><strong>Set the product type first.</strong> It decides which other columns you have to complete.</li>\n<li><strong>Fill in one row per product.</strong> Variations need a parent row, and each child row needs the parent SKU and its own size or colour.</li>\n<li><strong>Test with 5 to 10 products.</strong> Amazon recommends this, because one template mistake can repeat across hundreds of rows.</li>\n<li><strong>Upload and read the processing report.</strong> Correct only the rows that failed, then send those again.</li>\n</ol>\n<h2 style="margin:36px 0 16px">Common Amazon flat file errors and what fixes them</h2>\n<p style="margin-bottom:14px">The codes and fixes below are from Amazon UK\'s listing troubleshooting guide.</p>\n<ul style="margin:0 0 18px 22px;line-height:1.8"><li><strong>8541, conflict with an authoritative source.</strong> Your data disagrees with a contributor Amazon trusts more, often the brand owner. Check the brand name and your Brand Registry status.</li>\n<li><strong>8572, GTIN mismatch.</strong> The barcode does not match the GS1 record Amazon checks. Use a genuine GS1 number or apply for an exemption. Our guide explains <a href="/blog/gtin-mpn-ean-which-identifiers">which product identifier you need</a>.</li>\n<li><strong>8008 or 8801, variation errors.</strong> The parent and child setup is wrong, or two children share the same size or colour.</li>\n<li><strong>5665, brand not recognised.</strong> Use the exact registered brand name, or enter Generic if the product has no brand.</li>\n<li><strong>99010, missing required attribute.</strong> Download the current template for the category and complete every required column.</li>\n<li><strong>Broken characters.</strong> Save the file as UTF-8.</li>\n</ul>\n<p style="margin-bottom:14px">Most of these begin in the product data, so fix them at the source and every channel benefits. See <a href="/blog/product-titles-guide">title limits by channel</a> and <a href="/blog/product-images-feed-guide">image rules by channel</a>.</p>\n</div></section>\n<section class="section" id="faq">'),
])
CLAIMS.setdefault('instagram-shopping-feed.html', []).extend([
    ('Instagram Shopping lets you tag products in posts, Reels, Stories, and Live, turning content into a shoppable storefront. The same Meta Commerce Manager catalogue powers both Facebook and Instagram Shopping. Trajekt keeps it updated daily.',
     'An Instagram product feed is the file that fills your Meta catalogue, so you can tag products in posts, show them in your shop and run catalogue ads. Trajekt builds it from your store and refreshes it on a schedule. The same feed covers Facebook.'),
    ('Stories, Reels & Lives supported',
     'Product tags and ads'),
    ('Instagram Shopping Feed: what Trajekt does for you',
     'Instagram product feed management: what Trajekt does'),
    ('<h3>One catalogue, both platforms</h3><p>Your Meta Commerce Manager catalogue automatically populates both Facebook Shop and Instagram Shop. One Trajekt feed keeps both updated.</p>',
     '<h3>One catalogue, both platforms</h3><p>Facebook and Instagram read the same catalogue in Commerce Manager, so one Trajekt feed keeps both up to date.</p>'),
    ('<h3>Product tagging</h3><p>All fields needed for product tagging in posts, stories, and Reels, image_link, price, availability, are included and validated.</p>',
     '<h3>Product tagging</h3><p>The feed carries the title, price, stock status, link and image that a tagged product needs. Meta approves each product before its tag appears.</p>'),
    ('<h3>Reels & Stories</h3><p>Instagram Shopping Ads in Reels and Stories use your catalogue. Trajekt includes high-quality square and vertical images.</p>',
     '<h3>Images checked</h3><p>Trajekt warns you when products have no image, and rules can choose a better one from those your store supplies.</p>'),
    ("<h3>Discovery surface</h3><p>Products in posts appear in Instagram's Shopping explore tab. Correct google_product_category improves discovery placement.</p>",
     '<h3>Variants grouped</h3><p>Sizes and colours of one product share an item_group_id, so Meta treats them as versions of the same item.</p>'),
    ("<h3>Checkout ready</h3><p>Trajekt prepares your feed with all checkout-required fields so you're ready when Instagram Checkout expands in the UK.</p>",
     '<h3>Links to your own checkout</h3><p>Shoppers now pay on your website, not in the app. Every product carries the link to its own page on your store.</p>'),
    ('<h3>Daily updates</h3><p>Price changes, new arrivals, and stock updates reflected in your Instagram Shop daily.</p>',
     '<h3>Scheduled updates</h3><p>New products, prices and stock changes go into the feed at each refresh, and Meta collects the file on the schedule you set.</p>'),
    ('<strong>Same Meta catalogue CSV as Facebook Shopping</strong>. Key fields Trajekt generates from your Shopify or WooCommerce product data.',
     '<strong>XML</strong>, using the Google Merchant Centre field names Meta also reads. It is the same file as the <a href="/meta-shopping-feed">Facebook product feed</a>. These are the main fields.'),
    ('Square or vertical images perform better on Instagram',
     'JPEG or PNG, at least 500 x 500 pixels'),
    ('Lifestyle images for Instagram placement',
     'Extra images of the same product'),
    ('Trajekt keeps your Meta Commerce Manager catalogue updated daily, automatically powering Instagram Shop, product tagging, and Shopping Ads.',
     'Trajekt builds the feed behind your Meta catalogue and refreshes it on a schedule, ready for product tags, your shop and catalogue ads.'),
    ('<div class="faq-item open"><button class="faq-q">How does Instagram Shopping work?</button><div class="faq-a">Instagram Shopping lets businesses tag products from their Instagram Shop in feed posts, Stories, Reels, and Live. When a user taps a tag, they see product details and can click through to buy. Instagram Shopping uses a Meta Commerce Manager catalogue, the same one used for Facebook Shopping.</div></div>',
     '<div class="faq-item open"><button class="faq-q">What is an Instagram product catalogue feed?</button><div class="faq-a">It is the file that supplies your products to a catalogue in Meta Commerce Manager. Instagram uses that catalogue for product tags, your shop and ads. When someone taps a tagged product they see its details and can go to your website to buy it.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Do I need a separate feed for Instagram?</button><div class="faq-a">No. Instagram and Facebook Shopping both use the same Meta Commerce Manager product catalogue. If you have a Meta catalogue set up with Trajekt for Facebook, your products are automatically available for Instagram product tagging and Shopping Ads.</div></div>',
     '<div class="faq-item"><button class="faq-q">Do I need a separate feed for Instagram?</button><div class="faq-a">No. Facebook and Instagram use the same Meta catalogue, so one feed supplies both.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What are the requirements for Instagram Shopping?</button><div class="faq-a">You need: a business Instagram account, Meta commerce policy compliance, a connected Facebook Page, a Commerce Manager catalogue, and a verified website. Products must be physical goods available for purchase.</div></div>',
     '<div class="faq-item"><button class="faq-q">What do I need for an Instagram shop in the UK?</button><div class="faq-a">You need an Instagram business account in your Meta business portfolio, a catalogue in Commerce Manager and a checkout URL on your own website. You must also meet Meta\'s commerce eligibility requirements. A Facebook Page is optional if you only sell on Instagram. Meta lists the UK as an open beta country for the full Shops experience, so some sellers may not have every feature.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What image format works best for Instagram Shopping?</button><div class="faq-a">Square images (1:1, minimum 500x500px) work for feed posts. Vertical 9:16 for Stories and Reels. Recommended: 1080x1080px square. Trajekt selects appropriate images from your product image arrays.</div></div>',
     '<div class="faq-item"><button class="faq-q">What size should Instagram catalogue images be?</button><div class="faq-a">Use JPEG or PNG images of at least 500 x 500 pixels and no more than 8 MB. For Shops, Meta recommends 1024 x 1024 pixels and shows images as squares. Keep promotional text and watermarks off the product image.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What is Instagram Checkout?</button><div class="faq-a">Instagram Checkout allows users to purchase without leaving Instagram. Currently available in the US and expanding to the UK. Trajekt prepares your feed with all checkout-required fields so you can activate immediately when it becomes available.</div></div>',
     '<div class="faq-item"><button class="faq-q">Can customers check out on Instagram in the UK?</button><div class="faq-a">No. Meta moved Shops on Facebook and Instagram to website checkout in September 2025, and has since confirmed that checkout inside the apps has been retired. Shoppers can still browse your shop on Instagram, but they pay on your website. You must add a checkout URL for your shop to be visible.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How do I tag products in Instagram posts?</button><div class="faq-a">After setting up Instagram Shop, compose a post and tap the product tag icon. Search for the product by name and add the tag. Up to 5 products per post or 20 in a carousel. Requires an approved Instagram Shop.</div></div>',
     '<div class="faq-item"><button class="faq-q">How do I tag products in Instagram posts?</button><div class="faq-a">Create the post, open More options, tap Tag products, tap the photo and search for the item. You can tag up to 20 products and shops in a photo post, and a carousel can hold 20 tags in total. If you have a shop, the products you tag are added to it automatically.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What products are not allowed on Instagram Shopping?</button><div class="faq-a">Prohibited: alcohol (unless approved), tobacco, weapons, drugs, adult content, live animals, unsafe supplements, counterfeit goods, and gambling products. Ensure your catalogue excludes non-compliant products.</div></div>',
     '<div class="faq-item"><button class="faq-q">Why is my product tag not showing on Instagram?</button><div class="faq-a">Meta reviews every product against its Commerce Policies, and a tag stays hidden until the product is approved. Stock matters too. Instagram says a product tag in a story is removed when the item is out of stock, and does not currently come back when stock returns. Check the product\'s status in Commerce Manager first, then the stock value in your feed.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How do I connect Shopify to Instagram Shopping?</button><div class="faq-a">Set up Meta Business Suite, create a Commerce Manager catalogue, connect your Instagram business account, and apply for Instagram Shopping access. Trajekt generates the correctly formatted catalogue feed and updates it daily.</div></div>',
     '<div class="faq-item"><button class="faq-q">How do I connect Shopify to an Instagram product feed?</button><div class="faq-a">Connect your Shopify store to Trajekt in one click, create a feed with Meta as the destination, then add its link to your catalogue in Commerce Manager as a scheduled data file. On other platforms, Trajekt reads the product feed link or file your store already produces.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What are Instagram Shopping Ads?</button><div class="faq-a">Shopping Ads are paid promotions using your catalogue to serve personalised product ads in feed, Stories, Reels, and Explore. Dynamic product ads retarget users who visited your website with the exact products they viewed.</div></div>',
     '<div class="faq-item"><button class="faq-q">Can I run Instagram product ads without a shop?</button><div class="faq-a">Yes. Meta says you do not need a shop to create ads with product tags or to boost posts that have them. You do need an eligible catalogue in Commerce Manager. Advantage+ catalogue ads use the same catalogue to choose products for each person.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How long does Instagram Shopping approval take?</button><div class="faq-a">Meta does not publish a fixed review time. Meta reviews your business, website, catalogue, and commerce policy compliance. A complete, accurate catalogue speeds up review.</div></div>',
     '<div class="faq-item"><button class="faq-q">How long does Instagram shop approval take?</button><div class="faq-a">Meta says its review of a new commerce account can take up to 4 weeks. The status shows in Commerce Manager, and Meta emails you if there is something you need to do.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">Can I use Instagram Shopping for fashion and apparel?</button><div class="faq-a">Yes, fashion is one of the strongest Instagram Shopping categories. Include size, color, gender, and age_group for apparel. These enable filtering in Instagram Shop and improve discovery.</div></div>',
     '<div class="faq-item"><button class="faq-q">Which fields matter for fashion on Instagram?</button><div class="faq-a">Add size, color, gender and age_group, and give every size and colour of one style the same item_group_id. Without the group ID, each variant looks like an unrelated product.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">What format does Instagram Shopping use for product feeds?</button><div class="faq-a">Instagram Shopping uses a Meta product catalogue (same format as Facebook), CSV with standard ecommerce fields. Trajekt generates this format automatically from your Shopify, WooCommerce, Magento, or BigCommerce store, with daily automated updates and no manual uploads.</div></div>',
     '<div class="faq-item"><button class="faq-q">What format is an Instagram product feed?</button><div class="faq-a">The same as any Meta catalogue feed. Meta accepts CSV, TSV, XLSX, XML and Google Sheets. Trajekt produces XML in the Google Merchant Centre format, which you select when you add the feed in Commerce Manager.</div></div>'),
    ('<div class="faq-item"><button class="faq-q">How often should I update my Instagram Shopping product feed?</button><div class="faq-a">Daily updates are recommended for Instagram Shopping. This ensures prices, availability, and new products are kept current. Trajekt automates this on a daily or twice-daily schedule.</div></div>',
     '<div class="faq-item"><button class="faq-q">How often should I update my Instagram product feed?</button><div class="faq-a">At least once a day, and more often if stock or prices move quickly. Meta can collect a hosted feed hourly, daily or weekly. Set it for shortly after your feed is rebuilt, so Meta always gets the latest version.</div></div>'),
    ('<section class="section" id="faq">',
     '<section class="section"><div class="container" style="max-width:860px">\n<h2 style="margin-bottom:16px">How to connect a product feed to Instagram</h2>\n<p style="margin-bottom:14px">Based on Meta\'s help pages, checked in December 2026. You need full control of the business portfolio and the catalogue.</p>\n<ol style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Create a catalogue.</strong> In Commerce Manager, add a catalogue for online products.</li>\n<li><strong>Add your feed.</strong> Under Data sources, add a data file by URL. For a Trajekt feed choose Google Merchant Centre as the file format. Our <a href="/meta-shopping-feed">Meta product feed guide</a> covers each screen.</li>\n<li><strong>Set the schedule.</strong> Hourly, daily or weekly, timed just after your feed is rebuilt.</li>\n<li><strong>Set up the shop.</strong> Connect your Instagram business account, add a delivery profile and a checkout URL, then publish. Skip this step if you only want ads.</li>\n<li><strong>Tag a product.</strong> Wait until Meta has approved the product, or the tag will not show.</li>\n</ol>\n<h2 style="margin:36px 0 16px">What has changed for UK Instagram shops</h2>\n<ul style="margin:0 0 18px 22px;line-height:1.8"><li><strong>Checkout is on your website.</strong> Meta made the switch in September 2025. A shop without a checkout URL is not visible.</li>\n<li><strong>Shops are managed in Commerce Manager.</strong> UK businesses can no longer set up or manage a shop from inside the Instagram app. Use Commerce Manager or a partner platform.</li>\n<li><strong>Some features may be missing.</strong> Meta still describes the UK as an open beta for the full Shops and Shops ads experience.</li>\n</ul>\n<p style="margin-bottom:14px">With payment on your own site, a wrong price or a sold out item in the feed sends a shopper to a page that says something different. That makes accurate, frequent updates the main job. See the <a href="/blog/product-images-feed-guide">image rules by channel</a> and <a href="/blog/product-titles-guide">title limits by channel</a> for the other common fixes.</p>\n</div></section>\n<section class="section" id="faq">'),
])
