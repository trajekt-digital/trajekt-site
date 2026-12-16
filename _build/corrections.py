"""Factual corrections to legacy page copy (found in the Dec 2026 review).

Each entry is (old, new) on the built HTML of that page. build.py warns if an `old` string is no
longer found, so a fix never silently stops applying after the source page changes.
"""
FIX = {
    # Cookie consent banner + Meta pixel (Dec 2026): the policy must name what runs and how to choose.
    "privacy.html": [
        ('<h2 style="font-size:20px;margin-bottom:12px">8. Cookies</h2>',
         '<h2 id="cookies" style="font-size:20px;margin-bottom:12px">8. Cookies</h2>'),
        ("Last updated: 1 July 2026", "Last updated: 16 December 2026"),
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
        ("Trajekt connects to your Shopify store via the Admin GraphQL API using Client ID and Client Secret credentials. You create a Custom App in your Shopify admin, grant read permissions for products and inventory, and paste the credentials into Trajekt. No app installation or Shopify app store review is required.",
         "Click Connect with Shopify in Trajekt, enter your store address and approve the read-only access Shopify shows you. Trajekt then reads your catalogue through the Shopify Admin GraphQL API. If you would rather not use the one-click connection, you can still create a custom app in your Shopify admin and paste its Client ID and Client Secret into Trajekt."),
        ("No. Trajekt uses Shopify's Admin API directly, no app installation, no Shopify app store listing, no partner account needed. You simply create a Custom App in your Shopify admin panel and paste the Client ID and Secret into Trajekt.",
         "Connecting is one click: Connect with Shopify adds Trajekt to your store with read-only access to products, inventory and collections, and you can remove it from your Shopify admin at any time. You do not need a Shopify Partner account or any code."),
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


def apply(h, path, warn):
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
