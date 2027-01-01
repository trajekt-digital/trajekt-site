"""Factual corrections to legacy page copy (found in the Dec 2026 review).

Each entry is (old, new) on the built HTML of that page. build.py warns if an `old` string is no
longer found, so a fix never silently stops applying after the source page changes.
"""
SHOPIFY_GOOGLE = (
    '<section id="google-shopping" style="padding:64px 24px"><div style="max-width:var(--max);margin:0 auto">\n'
    ' <h2 style="margin-bottom:12px">How to connect Shopify to Google Shopping</h2>\n'
    ' <p style="font-size:16px;margin-bottom:24px;max-width:680px">Shopify\'s own Google &amp; YouTube app is free and sends your products to Google for you. It suits a small shop with tidy product data. '
    'Use a separate feed when you want to change titles for Google only, set custom labels or reuse the same products for other channels. With Trajekt it takes four steps.</p>\n'
    ' <ol style="max-width:680px;padding-left:22px;line-height:1.7">\n'
    '  <li style="margin-bottom:12px"><strong>Connect your shop.</strong> Create a feed, choose Shopify, enter your .myshopify.com address, click Connect with Shopify and approve read-only access.</li>\n'
    '  <li style="margin-bottom:12px"><strong>Set your rules.</strong> Put the brand at the front of each title, add colour and size, and set custom labels from price, collection or stock.</li>\n'
    '  <li style="margin-bottom:12px"><strong>Run the feed.</strong> Check the products it flags, then copy the Google Shopping feed link.</li>\n'
    '  <li style="margin-bottom:12px"><strong>Add it to Merchant Center.</strong> Go to Settings, Data sources, Add product source, then Add products from a file. Paste the link and set a daily schedule.</li>\n'
    ' </ol>\n'
    ' <p style="max-width:680px;margin-top:16px">If the Google &amp; YouTube app is already sending products, stop it from sending them before you switch. Two sources with different product IDs can list everything twice.</p>\n'
    ' <h3 style="margin:32px 0 12px">Shopify products not showing on Google Shopping?</h3>\n'
    ' <p style="max-width:680px">Work through these in order: the product has an issue under Needs attention in Merchant Center, a rule has left it out of the feed, Merchant Center is not linked to Google Ads, or the campaign is paused or out of budget. '
    'Our guide to <a href="/blog/google-shopping-disapprovals">Google Shopping disapprovals</a> covers the first one.</p>\n'
    '</div></section>\n')
FIX = {
    # Cookie consent banner + Meta pixel (Dec 2026): the policy must name what runs and how to choose.
    "privacy.html": [
        ('<h2 style="font-size:20px;margin-bottom:12px">8. Cookies</h2>',
         '<h2 id="cookies" style="font-size:20px;margin-bottom:12px">8. Cookies</h2>'),
        ("Last updated: 1 July 2026", "Last updated: 19 December 2026"),
        # Feed checker: "email me these results" records the address (19 Dec 2026).
        ('<p style="margin-bottom:12px"><strong>Usage data:</strong>',
         '<p style="margin-bottom:12px"><strong>Feed checker:</strong> When you run the free feed checker, we keep the feed link or store address you entered, the score and the date, so we can see how the tool is used and offer help with feeds that need it. If you ask us to email you your feed checker results, we keep the email address you enter, the feed link or store address you checked, and the score. We use them to send the report and to follow up with you about your feed. We delete them within 13 months, or sooner if you ask. We do not store the feed itself.</p>\n    <p style="margin-bottom:12px"><strong>Usage data:</strong>'),
        ("Trajekt uses the following third-party services: Google Tag Manager and Google Analytics (usage analytics), Stripe",
         "Trajekt uses the following third-party services: Google Tag Manager and Google Analytics (usage analytics, with your consent), Google Ads and Meta Platforms (advertising measurement, with your consent), Stripe"),
        ("Trajekt uses cookies for: session management (essential), analytics via Google Analytics (performance), and preference storage (functional). You can control cookies through your browser settings. Disabling analytics cookies does not affect your ability to use Trajekt.",
         "Essential cookies and local storage keep you signed in and remember your cookie choice; these are always on. With your consent we also use Google Analytics to understand how the site is used, and Google Ads and Meta (Facebook and Instagram) tags to measure our advertising and show our ads to people who have visited. Nothing in that second group runs until you choose Accept on the cookie banner. You can change your choice at any time with the Cookie settings link at the foot of every page, and you can also block cookies in your browser. Turning these off does not affect your ability to use Trajekt. Separately, we count visits to this site with our own visitor counter, which uses no cookies and stores nothing on your device. Once a page has been open for a few seconds, your browser tells us the page address and the site that sent you to it. To tell visitors apart within a single day, we turn your IP address and browser type into a one-way code using a key that is replaced every day. Your IP address is never stored, and the code is deleted the next day, so we keep only daily totals. To opt out in your browser, add ?notrack=1 to the end of any page address on this site."),
    ],
    # GS1 UK fees changed on 1 April 2025 (entry band now £50 a year plus VAT, 10 GTINs).
    "gtin-mpn-ean-guide.html": [
        ("GS1 UK membership starts from £119/year for small businesses and includes a company prefix for up to 10 products. Each additional product range increases the membership level.",
         "GS1 UK membership is an annual fee set by turnover, plus VAT. The smallest band is £50 a year for turnover under £100,000 and includes 10 GTINs; larger allocations cost more."),
    ],
    # One-click Connect with Shopify replaced the manual custom-app setup.
    "shopify-product-feed.html": [
        # 1 Jan 2027: /shopify-google-shopping merged in. Limits match the app's importer (api/importers/shopify.js).
        ('Step-by-step Shopify to Google Shopping connection guide <a href="/shopify-google-shopping">Shopify Google Shopping</a>',
         'Only need Google? Jump to <a href="#google-shopping">how to connect Shopify to Google Shopping</a>.'),
        ('<section style="background:var(--card);padding:64px 24px;border-top:1px solid var(--border)">\n<div style="max-width:var(--max);margin:0 auto">\n <h2 style="margin-bottom:12px">How Shopify data maps to feed attributes</h2>',
         SHOPIFY_GOOGLE + '<section style="background:var(--card);padding:64px 24px;border-top:1px solid var(--border)">\n<div style="max-width:var(--max);margin:0 auto">\n <h2 style="margin-bottom:12px">How Shopify data maps to feed attributes</h2>'),
        ('No Shopify app install needed', 'Connects in one click'),
        ('Trajekt pulls all product images (up to 5 per product) including featuredImage with altText.', 'Trajekt reads up to 11 images per product, the main image plus 10 more, which is the most Google accepts.'),
        ('Trajekt pulls all product metafields and makes them available as rules variables for feed enrichment.', 'Trajekt reads up to 50 metafields per product and you can use any of them in a rule.'),
        ('images (including featured image with alt text)', 'up to 11 images'),
        ('collections (up to 5 per product)', 'up to 20 collections per product'),
        ('metafields (up to 10 per product)', 'up to 50 metafields per product'),
        ('Trajekt pulls up to 5 collections per product via GraphQL.', 'Trajekt reads up to 20 collections per product.'),
        ('Yes. Trajekt pulls all product metafields accessible via the Admin GraphQL API. This includes', 'Yes. Trajekt reads up to 50 metafields per product. This includes'),
        ('twice daily, daily, or every few hours. Pricing', 'daily or twice a day depending on your plan. Pricing'),
        ('Trajekt supports scheduled sync intervals from every 30 minutes to once daily.', 'Daily or twice a day, depending on your plan, and you can start a run yourself at any time.'),
        ('The most common schedule is twice daily, enough to capture price changes, new arrivals, and stock updates.', 'If you are about to start a sale, run the feed by hand once the new prices are live.'),
        ('Trajekt requires read permissions for: Products and their variants, Inventory, Collections, Product metafields, and Storefront content (for published status). Write permissions are never requested, Trajekt only reads your product data.',
         'Read-only access to products, inventory and discounts. The products permission covers variants, collections and metafields. Discounts are used for Google promotions feeds. Trajekt never asks for permission to change your store.'),
        ('ensuring images meet Google&#8217;s 800&#215;800px recommended minimum.', 'so Google gets the original. Google needs at least 500 x 500 pixels for every product from 31 January 2027 and recommends about 1500 x 1500.'),
        ("Trajekt connects to your Shopify store via the Admin GraphQL API using Client ID and Client Secret credentials. You create a Custom App in your Shopify admin, grant read permissions for products and inventory, and paste the credentials into Trajekt. No app installation or Shopify app store review is required.",
         "Click Connect with Shopify in Trajekt, enter your store address and approve the read-only access Shopify shows you. Trajekt then reads your catalogue through the Shopify Admin GraphQL API. If you would rather not use the one-click connection, you can still create a custom app in your Shopify admin and paste its Client ID and Client Secret into Trajekt."),
        ("No. Trajekt uses Shopify's Admin API directly, no app installation, no Shopify app store listing, no partner account needed. You simply create a Custom App in your Shopify admin panel and paste the Client ID and Secret into Trajekt.",
         "Connecting is one click: Connect with Shopify adds Trajekt to your store with read-only access to products, inventory and discounts, and you can remove it from your Shopify admin at any time. You do not need a Shopify Partner account or any code."),
    ],
    # Never a real client in examples (standing rule): generic store instead.
    "chatgpt-product-feed.html": [
        ("https://stuartslondon.com/products/barbour-thornproofing-wax-tin", "https://www.mystore.co.uk/products/barbour-thornproofing-wax-tin"),
        ("Stuarts London · In stock · Free returns", "My Store · In stock · Free returns"),
        ("<td>Stuarts London</td>", "<td>My Store</td>"),
        ("<td>https://stuartslondon.com</td>", "<td>https://www.mystore.co.uk</td>"),
    ],
    # Dec 2026 review, second pass (Gav: "fix the rest").
    "blog/why-chatgpt-product-feed-matters.html": [
        ("ChatGPT Shopping launched initially for US merchants. UK expansion is confirmed throughout 2026. This creates a specific opportunity: merchants who build and validate their ChatGPT feed now will be positioned to activate the moment UK access opens, rather than scrambling to build it when everyone else is.",
         "ChatGPT Shopping launched first for US merchants and OpenAI has been widening access in stages, so check its merchant pages for where UK access stands today. Either way the opportunity is the same: merchants who build and validate their ChatGPT feed now are ready the moment access opens, rather than scrambling to build it when everyone else is."),
    ],
    "blog/openai-ads-explained.html": [
        ("Sponsored items are labelled but appear within the natural flow of the AI&#8217;s response, not in a separate ads block.",
         "OpenAI has said ads are clearly labelled and kept separate from the answer itself, and that they do not change what ChatGPT recommends."),
        ("OpenAI Ads appear as part of the AI&#8217;s answer. The LLM evaluates sponsored products against the user&#8217;s specific question before including them. An irrelevant sponsored product simply doesn&#8217;t appear, regardless of bid.",
         "OpenAI Ads sit alongside the answer rather than inside it, and they are only shown when they are relevant to the conversation. An irrelevant sponsored product simply does not appear, regardless of bid."),
        ("As of mid-2026, ChatGPT Shopping and OpenAI Ads are rolling out in the UK. The merchant programme is open for registration. Organic Shopping placements are active for registered merchants. Paid placements are in beta with expansion expected.",
         "OpenAI has been rolling out shopping and ads market by market, so check its merchant and advertiser pages for what is open in the UK today. Whatever the timing, the feed is the part you can get right in advance."),
    ],
    "help/billing-and-credits.html": [
        ("upgrades apply immediately and are prorated, and downgrades take effect from your next cycle.",
         "changes apply straight away: an upgrade is prorated, and a downgrade is credited against your next invoice. During your free period nothing is charged either way."),
    ],
    "help/plans-and-limits.html": [
        ("Upgrade or downgrade at any time from your billing area; changes take effect immediately and are prorated.",
         "Upgrade or downgrade at any time from your billing area. Changes take effect immediately: upgrades are prorated and downgrades are credited against your next invoice."),
    ],
    "blog/woocommerce-google-shopping-guide.html": [
        ("WooCommerce's built-in Google Listings &amp; Ads plugin gets products into Merchant Center, but with real limitations: it doesn't pull custom attributes (where most stores put GTIN/EAN data), has no rules engine,",
         "The Google for WooCommerce plugin (formerly Google Listings &amp; Ads) gets products into Merchant Center, but with real limitations: it has no rules engine,"),
        ("WooCommerce doesn't have a built-in EAN/barcode field. Most stores add GTINs via a custom product attribute named 'GTIN' or 'EAN', a dedicated plugin, or ACF.",
         "Recent WooCommerce versions include a GTIN, UPC, EAN or ISBN field in each product's inventory settings, but many stores still keep barcodes in a custom product attribute named 'GTIN' or 'EAN', a dedicated plugin, or ACF."),
    ],
    "blog/what-is-a-product-feed.html": [
        (" The UK ecommerce market hit £286 billion in 2026, and Shopping channels drive a significant portion of that, making feed quality a commercial priority, not just a technical one.",
         " Shopping channels drive a significant share of UK ecommerce revenue, which makes feed quality a commercial priority, not just a technical one."),
        ("Compressed columnar storage format preferred by OpenAI for large catalogues. Uncommon in day-to-day ecommerce but worth knowing exists.",
         "Compressed columnar storage format used for very large datasets. Uncommon in day-to-day ecommerce feeds but worth knowing exists."),
    ],
    "blog/tiktok-shop-uk-guide.html": [
        ("TikTok Shop UK launched in 2023 and has grown", "TikTok Shop launched in the UK in 2021 and has grown"),
    ],
    "blog/zero-impression-products-google-shopping.html": [
        ('# GTIN rule, branded products missing identifier', '# GTIN rule, own-brand products with no barcode'),
        ('AND vendor <span class="k">IS NOT EMPTY</span>', 'AND vendor <span class="k">EQUALS</span> <span class="s">"Your Own Brand"</span>'),
        ('# (and flag for manual GTIN lookup)', '# (branded products: find the real GTIN, never set "no")'),
    ],
    "blog/vehicle-ads-google-vs-meta.html": [
        (" Trajekt has been specifically tested with UK caravan and motorhome dealer data from Bailey, Coachman, Swift, and other major brands.",
         " The same feed carries leisure-vehicle detail such as berths, layout and length alongside make and model."),
        ("availability, make, model, year, condition, and store_code.", "availability, brand (the make), model, year, condition, and store_code."),
    ],
    "blog/demand-gen-product-feed-guide.html": [
        ("customer lists, similar audiences, in-market segments,", "customer lists, in-market segments, your own website visitors,"),
    ],
    "blog/google-shopping-disapprovals.html": [
        ("Minimum 250×250px for non-apparel, higher for apparel.", "Minimum 100×100px for non-apparel and 250×250px for apparel, and far larger in practice."),
    ],
    "blog/feed-audit-checklist.html": [
        ("(250×250px for Google, 500×500px for Meta)", "(Google: 100×100px, 250×250px for apparel; Meta: 500×500px)"),
    ],
    "blog/google-vehicle-ads-uk-guide.html": [
        ("<code>exterior_color</code>, <code>body_style</code>", "<code>color</code>, <code>body_style</code>"),
        ("<code>fuel</code>, <code>transmission</code>, <code>trim</code>", "<code>trim</code>, <code>engine</code>"),
        ("Petrol/diesel/electric/hybrid, auto/manual, improve match quality.", "Trim and engine detail improve match quality. Google's vehicle spec has no fuel or transmission attribute."),
    ],
}


# Pages rebuilt from scratch on 20 Dec 2026 (_build/pages/): fixes written for their old copy no longer apply.
REWRITTEN = {"product-feed-management-software.html", "product-feed-optimisation.html", "product-feed-automation.html",
             "google-shopping-feed.html", "vs/feedonomics.html", "vs/datafeedwatch.html", "vs/channable.html",
             "vs/feedoptimise.html", "vs/simprosys.html", "vs/channeladvisor.html",
             "advertise-caravans.html", "advertise-motorhomes.html", "advertise-campervans.html",
             "used-car-dealer-feed.html",  # 27 Dec 2026
             "idealo-feed.html", "bigcommerce-google-shopping.html"}  # 1 Jan 2027


def apply(h, path, warn):
    if path in REWRITTEN:
        return h
    for old, new in FIX.get(path, []):
        if old in h:
            h = h.replace(old, new)
        elif new not in h:
            warn.append((path, old[:60]))
    return h


# Overnight 15 Dec 2026: internal links to under-linked commercial pages (each anchor sits in visible
# copy only, never inside JSON-LD; each `old` occurs once on its page).
_L = '<a href="/product-feed-management-software">'
_E = '<a href="/for-ecommerce">'
for _path, _pairs in {
    "about.html": [('margin-bottom:28px">Trajekt is a product feed management platform built',
                    'margin-bottom:28px">Trajekt is a ' + _L + 'product feed management platform</a> built')],
    "blog/kelkoo-vs-google-shopping.html": [('This is the problem a feed management tool solves.',
                    'This is the problem a ' + _L + 'feed management tool</a> solves.')],
    "blog/microsoft-shopping-overlooked.html": [('pointing directly to your feed management tool, separate',
                    'pointing directly to your ' + _L + 'feed management tool</a>, separate')],
    "vs/simprosys.html": [('Trajekt is a platform-agnostic feed management tool with',
                    'Trajekt is a platform-agnostic ' + _L + 'feed management tool</a> with')],
    "product-feed-management-software.html": [('<div class="faq-a">Modern product feed management software is designed for ecommerce managers and marketers',
                    '<div class="faq-a">Modern product feed management software is designed for ' + _E + 'ecommerce managers and marketers</a>')],
}.items():
    FIX.setdefault(_path, []).extend(_pairs)


# Magento, 16 Dec 2026: the app has no Magento connector (no API, no extension). A Magento or Adobe Commerce
# store connects by pasting the XML or CSV feed URL its feed extension or export publishes. Only the Magento
# part of each sentence is changed; claims about other platforms are left for Gav to review.
_MG = '<a href="/magento-product-feed">'
for _path, _pairs in {
    "help/connect-magento-bigcommerce-prestashop.html": [
        ('<p class="kb-lede">Magento, BigCommerce and PrestaShop each connect through their own API. The pattern is the same: create read-only credentials in your platform, then add them to a new source in Trajekt.</p>',
         '<p class="kb-lede">Magento and Adobe Commerce stores connect through the product feed file they already publish, so there is nothing to install. The steps for BigCommerce and PrestaShop follow.</p>'),
        ('<p>Create an integration under <em>System &gt; Extensions &gt; Integrations</em> with read access to catalogue and inventory, then activate it to get an access token. Add a Magento source in Trajekt with your base URL and token. Configurable products and their child variants are pulled through.</p>',
         '<p>Trajekt does not connect to the Magento API, so you do not create an integration or share an access token. It reads the XML or CSV product feed your store already publishes, usually made by a Google Shopping or product feed extension, or by a scheduled export your developer sets up.</p>'
         '<ol><li>Find your feed&#8217;s web address, for example <code>https://www.mystore.co.uk/media/feeds/products.xml</code>, and open it in a browser to check it lists your products.</li>'
         '<li>In Trajekt, create a feed, choose the <em>XML / Google</em> source (it takes CSV too) and paste the address into <em>Feed URL</em>. If the file is password protected, add its username and password.</li>'
         '<li>Map the columns: which one is the title, price, image, link and so on. Map a parent SKU column to <code>item_group_id</code> so the variants of configurable products group correctly.</li>'
         '<li>Choose your outputs, such as Google Shopping, Meta or Awin, and schedule the feed. Set your extension to regenerate its file shortly before each Trajekt run.</li></ol>'
         '<p>More detail: the ' + _MG + 'Magento product feed</a> overview and the <a href="/magento-google-shopping">Magento Google Shopping guide</a>.</p>'),
    ],
    "for-ecommerce.html": [
        ("Trajekt natively connects to Shopify (Admin GraphQL API), WooCommerce (REST API), Magento 2 / Adobe Commerce (REST API), and BigCommerce (V3 API). For other platforms, Trajekt can pull from any XML or CSV feed URL.",
         "Trajekt natively connects to Shopify (Admin GraphQL API), WooCommerce (REST API) and BigCommerce (V3 API). Magento 2 and Adobe Commerce stores, and any other platform, connect through an XML or CSV feed URL, such as the one a Magento feed extension publishes."),
    ],
    "how-it-works.html": [
        ("Link Shopify, WooCommerce, Magento or BigCommerce with a guided API connection, or point Trajekt at a CSV, XML file or Google Sheet.",
         "Link Shopify, WooCommerce or BigCommerce with a guided API connection, or point Trajekt at a CSV or XML feed, such as the one your Magento store already publishes, or a Google Sheet."),
        ("Link Shopify, WooCommerce, Magento or BigCommerce via API, or point Trajekt at any CSV, XML or Google Sheet.",
         "Link Shopify, WooCommerce or BigCommerce via API, or point Trajekt at any CSV, XML or Google Sheet, such as the feed a Magento store already publishes."),
        ("As well as connecting Shopify, WooCommerce, Magento and BigCommerce directly, Trajekt can read a CSV, XML file or Google Sheet as the source, useful for suppliers, dropship catalogues or custom exports.",
         "As well as connecting Shopify, WooCommerce and BigCommerce directly, Trajekt can read a CSV, XML file or Google Sheet as the source. That is how Magento stores connect, and it suits suppliers, dropship catalogues and custom exports too."),
        ('<span class="hiw-chip"> Magento</span>', '<span class="hiw-chip"> BigCommerce</span>'),
    ],
    "integrations.html": [
        ('<span class="intg-desc">Adobe Commerce &amp; Magento Open Source, including configurable products.</span>',
         '<span class="intg-desc">Adobe Commerce and Magento Open Source, from the product feed your store already publishes.</span>'),
        ("Trajekt connects directly to Shopify, WooCommerce, Magento (Adobe Commerce), BigCommerce and PrestaShop. It can also read any CSV, XML file or Google Sheet as a source, so supplier files and custom exports work too.",
         "Trajekt connects directly to Shopify, WooCommerce, BigCommerce and PrestaShop. Magento and Adobe Commerce stores connect through the XML or CSV product feed they already publish, and any CSV, XML file or Google Sheet can be a source, so supplier files and custom exports work too."),
    ],
    "product-feed-automation.html": [
        ("Pulls your complete product catalogue from Shopify, WooCommerce, Magento, or BigCommerce via API.",
         "Pulls your complete product catalogue from Shopify, WooCommerce or BigCommerce via API, or from the XML or CSV feed your Magento store publishes."),
    ],
    # Internal link from the free tool's sidebar to the Magento page (it listed only the Shopify guide).
    "free-product-feed-tool.html": [
        ('">Shopify connection guide <span style="color:var(--t3)"></span></a>',
         '">Shopify connection guide <span style="color:var(--t3)"></span></a>'
         '<a href="/magento-product-feed" style="display:block;padding:10px 0;font-size:14px;color:var(--t1);text-decoration:none;display:flex;align-items:center;justify-content:space-between">Magento and Adobe Commerce feeds <span style="color:var(--t3)"></span></a>'),
    ],
}.items():
    FIX.setdefault(_path, []).extend(_pairs)


# ── Google OAuth verification (18 Dec 2026) ─────────────────────────────────────────────────────
# Google checks the homepage's privacy policy for a Google user data section with the Limited Use
# statement, and that claims match the requested scope (adwords = one full-access scope; we only read).
_H = '<h2 style="font-size:20px;margin-bottom:12px">'
_P = '<p style="margin-bottom:12px">'
_NEXT = '  </div>\n\n  <div>\n    '
_GOOGLE_PRIVACY = (
    '<h2 id="google-user-data" style="font-size:20px;margin-bottom:12px">6a. Google user data</h2>\n'
    '    ' + _P + '<strong>Google API Services Limited Use.</strong> Trajekt&#8217;s use and transfer of information received from Google APIs adheres to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>\n'
    '    ' + _P + '<strong>What we access.</strong> When you link a Google Ads account to a feed in the Trajekt app, Trajekt receives an OAuth refresh token for that Google login and reads, through the Google Ads API reporting endpoints: the list of Google Ads accounts that login can access (account ID, name and currency), so you can choose which one to link; and aggregated, product-level performance metrics (impressions, clicks, cost, conversions and conversion value) for your own Shopping and Performance Max campaigns, over a reporting window of up to the last 90 days. We do not access your name, email address, contacts, billing details or any data about your customers.</p>\n'
    '    ' + _P + '<strong>About the Google Ads permission.</strong> Google Ads offers a single OAuth scope (https://www.googleapis.com/auth/adwords), so Google&#8217;s consent screen describes it as permission to see, edit, create and delete your Google Ads data. Trajekt only ever reads reporting data with it. Our code calls only the Google Ads API reporting (search) methods and never creates, changes or deletes anything in your Google Ads account.</p>\n'
    '    ' + _P + '<strong>How we use it.</strong> We use this data solely to provide features inside your own Trajekt account: showing product performance and running the performance-based feed rules you set up, for example labelling or excluding products by clicks, cost or conversions. We do not use Google user data for advertising, profiling, credit or lending decisions, or any unrelated purpose. We do not use it to develop, improve or train AI or machine learning models, and we do not send it to third-party AI services. No Trajekt staff read your Google user data except with your permission (for example, for support), where needed for security, or to comply with the law.</p>\n'
    '    ' + _P + '<strong>Who we share it with.</strong> We do not sell Google user data or transfer it to data brokers, advertisers or any other third party. It is stored and processed only by the infrastructure providers that run the service on our behalf (Supabase for the database and Vercel for hosting), solely to provide the features above.</p>\n'
    '    ' + _P + '<strong>How we protect it.</strong> Google OAuth tokens and performance data are stored server-side only and are never sent to your browser or to other customers. Data is encrypted in transit and at rest, and database access is restricted so each customer can only read data for their own feeds.</p>\n'
    '    <p><strong>Retention and deletion.</strong> Performance data is refreshed on each sync and older figures are replaced, so we hold only the current reporting window. When you disconnect Google Ads in Trajekt, we delete the stored token and all Google Ads performance data for that feed straight away. You can also revoke access at any time from your <a href="https://myaccount.google.com/permissions">Google account permissions</a> page. If you close your Trajekt account or ask us to delete your data, we delete your Google tokens and Google Ads performance data with the rest of your account data.</p>\n'
)
_CONNECTED_TERMS = (
    '<h2 id="connected-accounts" style="font-size:20px;margin-bottom:12px">6a. Connected advertising accounts</h2>\n'
    '    ' + _P + 'You can connect your own advertising accounts, such as Google Ads or Meta, to a feed so Trajekt can read product performance data and use it in the feed rules you set up. You confirm you are authorised to connect any account you link.</p>\n'
    '    ' + _P + 'Trajekt only reads reporting data from a connected account and never creates, changes or deletes anything in it. Google Ads has a single permission level, so Google&#8217;s consent screen lists full access to your Google Ads data; Trajekt still only reads reports.</p>\n'
    '    <p>How we handle this data, including our compliance with the Google API Services User Data Policy and its Limited Use requirements, is set out in section 6a of our <a href="/privacy#google-user-data">Privacy Policy</a>. You can disconnect an account at any time in Trajekt or from your Google account permissions, and we then delete the stored access token and the performance data we hold for it. We are not responsible for the accuracy, availability or policies of third-party advertising platforms, or for any advertising outcome.</p>\n'
)
FIX["privacy.html"].append((_H + "7. Your rights</h2>", _GOOGLE_PRIVACY + _NEXT + _H + "7. Your rights</h2>"))
FIX.setdefault("terms.html", []).extend([
    ("Last updated: 1 July 2026", "Last updated: 18 December 2026"),
    (_H + "7. Limitation of liability</h2>", _CONNECTED_TERMS + _NEXT + _H + "7. Limitation of liability</h2>"),
])


# 20 Dec 2026: the contents list linked to #feed, which did not exist, and the page never said who can run the account.
FIX.setdefault("google-merchant-center.html", []).extend([
    ('<div class="step-card">\n <div class="step-num">6</div>', '<div class="step-card" id="feed">\n <div class="step-num">6</div>'),
    ('<h2 id="faq" style="margin-bottom:32px">Frequently asked questions</h2>',
     '''<h2 id="management" style="margin-bottom:16px">Google Merchant Center management in the UK</h2>
<p style="margin-bottom:14px">Setting up takes an afternoon. Keeping an account healthy is a weekly job, and it usually goes wrong after a price change, a website update or a new product range. Whoever manages it, yourself or an agency, should do these things:</p>
<ul style="margin:0 0 18px 20px;line-height:1.9">
<li><strong>Every day:</strong> check that the feed ran, and that the number of approved products has not dropped.</li>
<li><strong>Every week:</strong> read new issues, fix the cause in the feed, and check that prices and stock match the website.</li>
<li><strong>Every month:</strong> review titles and images on products with views but few clicks, and check shipping and returns settings.</li>
<li><strong>When something changes:</strong> test the feed after a new theme, platform, plugin or domain.</li>
</ul>
<p style="margin-bottom:14px"><strong>Choosing an agency.</strong> Ask whether you keep ownership of the account, whether they fix the feed or only report on it, how quickly they act on a warning, and what it costs. Nobody can promise that Google will lift a suspension, so be wary of anyone who does.</p>
<p style="margin-bottom:40px">Trajekt\'s <a href="/managed-feed-management">managed service</a> covers the feed and Merchant Center from &pound;300 a month. Whoever runs it, keep the account in your own name and give them user access only.</p>
<h2 id="faq" style="margin-bottom:32px">Frequently asked questions</h2>'''),
])
