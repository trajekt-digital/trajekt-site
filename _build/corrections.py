"""Factual corrections to legacy page copy (found in the Dec 2026 review).

Each entry is (old, new) on the built HTML of that page. build.py warns if an `old` string is no
longer found, so a fix never silently stops applying after the source page changes.
"""
FIX = {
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
