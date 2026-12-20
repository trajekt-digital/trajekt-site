"""What the app really does, enforced on every built page (20 Dec 2026).

Checked against the app code. Shopify connects in one click. WooCommerce, BigCommerce, PrestaShop, Magento and any
other platform come in through a product feed link or file: there is no API key form for them. Ready-made feeds are
Google, Meta, ChatGPT and Awin. Every other channel is a custom feed built by the team. We never submit listings or
stock to a marketplace ourselves.

NODES swaps a whole text node, found by how it starts. RULES are patterns used on every page outside the blog.
BANNED fails the build if an old claim comes back.
"""
import html
import json
import re

READY = "Google, Meta, ChatGPT and Awin"
WOO = "a WooCommerce feed plugin, such as Product Feed PRO or CTX Feed"
BIG = "a feed app from the BigCommerce App Marketplace"
PRE = "a Google Shopping feed module from PrestaShop Addons"

# channel pages whose feed is built by the team, not chosen in the app
CUSTOM = {
    "tiktok-shopping-feed.html": "TikTok", "pinterest-product-feed.html": "Pinterest", "snapchat-product-feed.html": "Snapchat",
    "criteo-product-feed.html": "Criteo", "kelkoo-feed.html": "Kelkoo", "idealo-feed.html": "Idealo",
    "amazon-product-feed.html": "Amazon", "ebay-product-feed.html": "eBay", "onbuy-product-feed.html": "OnBuy",
    "perplexity-product-feed.html": "Perplexity", "microsoft-shopping-feed.html": "Microsoft", "microsoft-vehicle-ads.html": "Microsoft vehicle",
}
MARKET = {"amazon-product-feed.html", "ebay-product-feed.html", "onbuy-product-feed.html"}


def _platform(name, via, guide, where):
    """Nodes shared by the WooCommerce, BigCommerce and PrestaShop overview pages."""
    return [
        (f"Trajekt connects via the {name} REST API and maps", f"Trajekt reads the product feed your {name} store publishes and maps each column to the attribute a channel expects."),
        (f"Trajekt connects via the {name} Catalog API and maps", f"Trajekt reads the product feed your {name} store publishes and maps each column to the attribute a channel expects."),
        (f"Some {name} configurations export thumbnail", "Some feed exports carry thumbnail image links instead of full-size ones. Check the image column first: Google needs at least 500 x 500 pixels for every product from 31 January 2027 and recommends about 1500 x 1500. If your export has a full-size column, map that one."),
        (f"How does Trajekt connect to {name}?", None),
        (f"{name} uses a direct API connection", f"Most {name} stores publish a Google-format XML or CSV file made by {via}. Trajekt reads that file and builds a separate feed for each channel from it."),
        (f"Yes. Trajekt generates feeds for {name} and", f"Yes. One {name} source can supply your Google, Meta, ChatGPT and Awin feeds, each with its own rules. Our team builds other channels as custom feeds."),
        ("Active compare-at price mapped", "Sent when the product is on offer and lower than the regular price"),
        ("Variant-level URLs used", "Use the variant's own URL where your export provides one"),
        ("in_stock / out_of_stock per variant", "in_stock or out_of_stock for each variant, refreshed on every run"),
        ("Full-size URL (not thumbnail).", "Use the full-size image. Extra images go in additional_image_link"),
    ]


def _mc(name, via, guide):
    """Nodes shared by the BigCommerce and PrestaShop Google Shopping pages."""
    return [
        (f"Generate {name} API credentials", "Create a product feed in " + name),
        (f"In Trajekt: Add Store to {name}.", "In Trajekt, create a feed, choose the XML / Google source (it takes CSV too) and paste the link into Feed URL. If the file is password protected, add its username and password. Trajekt reads every product and variant the file lists."),
        ("Full custom attribute access", "Rules on any column in your export"),
        ("All channels from one integration", "Google, Meta, ChatGPT and Awin from one source"),
        (f"And ChatGPT, Meta, TikTok, Awin, and more", "Use the same source for your Meta, ChatGPT and Awin feeds. Every plan free for 90 days. No card needed."),
    ]


NODES = {
"woocommerce-product-feed.html": _platform("WooCommerce", "a feed plugin", "", "") + [
    ("Trajekt connects to WooCommerce via the REST API, pulling", f"Paste the feed link from {WOO}, into Trajekt. We turn that one file into separate, corrected feeds for Google Shopping, Meta, ChatGPT and Awin, and refresh them on a schedule."),
    ("WooCommerce REST API native", "Works with your feed plugin"),
    ("Custom attributes supported", "XML or CSV feed link"),
    ("Variable products handled", "Variations grouped correctly"),
    ("All channels from one connection", "Google, Meta, ChatGPT and Awin"),
    ("REST API connection", "Connects by feed link"),
    ("REST API", "XML or CSV"),
    ("direct connection, no plugin installation required", "read from the link your WooCommerce feed plugin publishes"),
    ("Trajekt connects via WooCommerce REST API using", "Trajekt reads the XML or CSV link your feed plugin publishes. No API keys, no access to your WordPress admin and no change to your theme."),
    ("WooCommerce variable products (with size", "When your plugin exports variations, each size and colour becomes its own row, grouped by a shared item_group_id."),
    ("WooCommerce custom product attributes are pulled", "Any attribute you add to the plugin's export becomes a column you can use in rules: brand, material, barcode or your own fields."),
    ("WooCommerce product categories map", "Use rules to turn your WooCommerce categories into Google product categories and product types, one rule per category."),
    ("WooCommerce sale prices and scheduled", "Include the regular and sale price in your export and Trajekt sends both, so channels can show the saving. Add sale dates if your plugin exports them."),
    ("Trajekt syncs with your WooCommerce store", "Trajekt reads your feed link again on every scheduled run. Set the plugin to rebuild its file shortly before, so new prices and stock are in it."),
    ("Trajekt connects via the WooCommerce REST API using a Consumer Key", f"Through a product feed link. Install {WOO}, create a Google Shopping feed with your variations included, and copy its link. In Trajekt, create a feed, choose the XML / Google source and paste the link. Trajekt reads it again on every run."),
    ("Trajekt pulls: product names", "Everything your plugin puts in the file. Include the product ID, parent ID, title, description, link, image, price, sale price, stock, brand, barcode, category, colour and size. If a column is missing from the file, Trajekt cannot see it, so add it in the plugin first."),
    ("WooCommerce variable products with multiple", "Set the plugin to export variations, not only parent products. Each size or colour then has its own row with its own price and stock. Map the parent ID to item_group_id so Google and Meta group them."),
    ("Yes. Trajekt pulls all WooCommerce product attributes", "Yes, once your plugin exports them. Add each attribute to the feed as a column and it becomes available in Trajekt's rules, so you can map brand, barcode, material or any field of your own."),
    ("GTINs are typically stored", "Since WooCommerce 9.2 there is a GTIN, UPC, EAN or ISBN field in each product's Inventory tab, and one on each variation. Use that for new products. If your barcodes sit in an older attribute or plugin field, export that column and map it to gtin in Trajekt."),
    ("Trajekt connects to individual WooCommerce REST API endpoints", "Yes. Each site in the network publishes its own feed link, and you add each one to Trajekt as a separate store or feed. The number of stores depends on your plan."),
    ("Trajekt works with standard WooCommerce REST API output", "Any plugin that publishes an XML or CSV product feed at a web address. Product Feed PRO and CTX Feed are two common ones. Google for WooCommerce is different: it sends products straight to Google and gives you no feed link to reuse."),
    ("Trajekt checks stock_status", "Your export lists each product's stock status and Trajekt sends it as in_stock or out_of_stock. You can also use a rule to leave out-of-stock products out of a feed."),
    ("Yes. Trajekt fetches WooCommerce products in paginated", "Yes. Trajekt reads the finished file, so your shop does not have to answer thousands of separate requests. Plans cover 50 products on Free, 2,000 on Starter, 25,000 on Growth, 100,000 on Pro and unlimited on Agency."),
    ("Trajekt pulls the featured image", "The ones in your export. Put the full-size featured image in the main image column and gallery images in the additional image columns."),
    ("Yes. Most WooCommerce stores store GTINs", "Yes, if the attribute is a column in your plugin's feed. Map that column to gtin with one rule and it applies to every product."),
    ("Yes. Trajekt pulls WooCommerce variations as individual", "Yes, when the export includes variations. Each row keeps its own ID, colour and size, and shares an item_group_id with the rest of its product. That is the structure Google and Meta ask for."),
    ("Connect your WooCommerce store to every channel", "Put your WooCommerce feed to work"),
    ("Trajekt pulls your WooCommerce catalogue via REST API", "Paste your feed link and build Google, Meta, ChatGPT and Awin feeds from it, refreshed on a schedule."),
],
"woocommerce-google-shopping.html": [
    ("The free Google for WooCommerce plugin sends your product names unchanged", "The free Google for WooCommerce plugin sends your product names unchanged, has no custom labels and gives you no feed link for other channels. Trajekt takes the feed a WooCommerce feed plugin publishes, improves it with rules and hands Merchant Center a cleaner version."),
    ("Google only, no TikTok", "Google only, with nothing for Meta, Awin or ChatGPT"),
    ("What Trajekt adds via REST API", "What Trajekt adds"),
    ("All custom attributes, GTIN", "Rules on any column you export"),
    ("All channels from one connection", "Google, Meta, ChatGPT and Awin from one source"),
    ("Create WooCommerce REST API credentials", "Create a product feed in WooCommerce"),
    ("WooCommerce > Settings > Advanced > REST API > Add Key.", "Install a feed plugin such as Product Feed PRO or CTX Feed and create a Google Shopping feed. Choose to export"),
    ("Read", "variations"),
    (". Copy the Consumer Key", ", add your barcode and brand fields, set it to rebuild daily, then copy the feed link."),
    ("Connect your store in Trajekt", "Paste the link into Trajekt"),
    ("In Trajekt: Add Store to WooCommerce.", "In Trajekt, create a feed, choose the XML / Google source (it takes CSV too) and paste the link into Feed URL. Trajekt reads every product and variation in the file."),
    ("In Trajekt's rules engine, map your WooCommerce", "Tell Trajekt which column holds what: your barcode column to"),
    (", your Brand attribute to", ", your brand column to"),
    (". This is the step WooCommerce's native", ". Do it once and it applies to every product."),
    ("Set up a Google Merchant Center account, verify", "Set up a Google Merchant Center account and verify your website. Then either use the free Google for WooCommerce plugin, or publish a product feed from a feed plugin, improve it in Trajekt and give Merchant Center the Trajekt link to fetch each day. The second route gives you control of titles, labels and what is left out."),
    ("Trajekt connects via WooCommerce's REST API using", "It reads the XML or CSV feed link your WooCommerce feed plugin publishes. No API keys are needed. Trajekt sees the columns in that file, so include variations, barcode, brand, stock, regular price, sale price and full-size images."),
    ("Each variation needs its own feed row", "Each variation needs its own feed row with a unique ID, its own colour and size, and a shared item_group_id that matches the parent product. Set your feed plugin to export variations, then map the parent ID to item_group_id in Trajekt."),
    ("Yes. The same WooCommerce REST API connection", "Yes. Trajekt can build a ChatGPT feed from the same WooCommerce source as your Google feed and deliver it by SFTP on Growth and above. OpenAI decides which merchants it accepts, so apply there first."),
    ("Does Trajekt require installing a WooCommerce plugin?", None),
    ("No plugin installation needed.", "Not one of ours. You do need a feed plugin that publishes your products as an XML or CSV link, and several are free. If your store already has one, use the link you have."),
    ("And ChatGPT, Meta, TikTok, Awin, and 9 more", "Use the same source for your Meta, ChatGPT and Awin feeds. Every plan free for 90 days. No card needed."),
],
"bigcommerce-product-feed.html": _platform("BigCommerce", "a feed app", "", "") + [
    ("BigCommerce's native channel integrations are limited.", f"Create a product feed with {BIG} and paste its link into Trajekt. We turn that one file into separate, corrected feeds for Google Shopping, Meta, ChatGPT and Awin, and refresh them on a schedule."),
    ("BigCommerce API native", "Works with your feed app"),
    ("Custom fields supported", "XML or CSV feed link"),
    ("Variant products handled", "Variants grouped correctly"),
    ("Multi-channel from one connection", "Google, Meta, ChatGPT and Awin"),
    ("REST API", "XML or CSV"),
    ("BigCommerce V2/V3 API, no app install", "read from the link your BigCommerce feed app publishes"),
    ("channels from one BigCommerce connection", "ready-made channels: Google, Meta, ChatGPT and Awin"),
    ("API connection", "Connects by feed link"),
    ("Trajekt connects via BigCommerce's V3 Products API", "Trajekt reads the XML or CSV link your feed app publishes. No API account, no access token and no access to your BigCommerce admin."),
    ("BigCommerce variant products with option", "When your export includes variants, each option combination becomes its own row, grouped by a shared item_group_id."),
    ("BigCommerce product custom fields are available", "Any custom field you add to the export becomes a column you can use in rules: brand, material, barcode or your own fields."),
    ("BigCommerce sale prices are pulled", "Include the regular and sale price in your export and Trajekt sends both, so channels can show the saving."),
    ("All BigCommerce product images are pulled", "Put the main image in the image column and the rest in the additional image columns, and each channel gets the set it accepts."),
    ("Trajekt syncs with BigCommerce on your chosen", "Trajekt reads your feed link again on every scheduled run. Set the app to rebuild its file shortly before."),
    ("Trajekt connects via the BigCommerce API. In BigCommerce", f"Through a product feed link. Use {BIG} to create a Google Shopping feed with variants included, and copy its link. In Trajekt, create a feed, choose the XML / Google source and paste the link. Trajekt reads it again on every run."),
    ("Trajekt pulls: product names", "Everything your feed app puts in the file. Include the product ID, parent ID, title, description, link, image, price, sale price, stock, brand, barcode, category and options. If a column is missing from the file, Trajekt cannot see it."),
    ("BigCommerce variants (option combinations) are", "Set the app to export variants, not only parent products. Each one then has its own row with its own price and stock. Map the parent ID to item_group_id so Google and Meta group them."),
    ("GTINs can be stored in BigCommerce's", "In BigCommerce's own GTIN field, on the variant where the product has options. If your barcodes are in a custom field, export that column and map it to gtin in Trajekt."),
    ("Yes. BigCommerce product custom fields are accessible", "Yes, once your feed app exports them. Each custom field becomes a column you can map or use in a rule."),
    ("Trajekt pulls BigCommerce category names", "Your export carries the category name. Use rules to turn it into a Google product category, or send it as product_type."),
    ("Yes. Trajekt fetches BigCommerce products in paginated", "Yes. Trajekt reads the finished file. Growth covers up to 25,000 products, Pro up to 100,000 and Agency (£149 a month) is unlimited."),
    ("For headless BigCommerce implementations", "Yes, as long as something publishes your catalogue as an XML or CSV link. Check that the product links in that file point at your live storefront and not the default BigCommerce address."),
    ("From one BigCommerce connection, Trajekt can generate", "Google Shopping, Meta (Facebook and Instagram), ChatGPT and Awin are ready-made in the app. Our team builds others, such as Microsoft, TikTok and Pinterest, as custom feeds."),
    ("No. Trajekt only needs read-only API access", "No. Trajekt only reads a feed link, so it has no access to your admin, orders or customers."),
    ("BigCommerce's native Google Shopping integration is limited.", "Export variants and custom fields from the start. It is much easier to ignore a column in Trajekt than to rebuild the export later."),
    ("Connect your BigCommerce store to every channel today", "Put your BigCommerce feed to work"),
    ("Trajekt connects to BigCommerce's API and generates", "Paste your feed link and build Google, Meta, ChatGPT and Awin feeds from it, refreshed on a schedule."),
],
"bigcommerce-google-shopping.html": _mc("BigCommerce", BIG, "") + [
    ("BigCommerce's native Google integration gets you listed.", "BigCommerce's own Google integration gets you listed. Trajekt takes the product feed your store publishes, fixes titles, identifiers and variants with rules, adds custom labels and gives Merchant Center a cleaner file every day."),
    ("In BigCommerce Admin: Settings > API > API Accounts > Create API Account (V2/V3). Set OAuth", f"Use {BIG} to build a Google Shopping feed. Include variants, GTIN, brand and any custom fields you want to use, set it to rebuild daily, and copy its link."),
    ("BigCommerce's native Google Shopping integration (via", "Variant barcodes are easy to miss, because BigCommerce does not show the variant GTIN field in its control panel. Check them in a product export before you build the feed, or Google may see one barcode on every size."),
    ("BigCommerce product variants (called SKUs in their API)", "BigCommerce variants become individual feed rows. Each has its own ID, its own colour and size, and a shared item_group_id that matches the parent product. Your feed app must be set to export variants for this to work."),
    ("Yes. Trajekt uses BigCommerce's V3 Catalog API", "There is nothing of ours to install. You do need a feed app in BigCommerce that publishes your products as an XML or CSV link, which Trajekt then reads."),
    ("BigCommerce offers a Google Channel app", "Yes. BigCommerce has its own route to Google, now through the Feedonomics Surface app. It suits one or two channels with clean data. A separate feed layer such as Trajekt earns its place when you want title rules, custom labels or different data for each channel."),
    ("Yes. BigCommerce has native UPC and MPN fields", "Yes. BigCommerce has GTIN, UPC and MPN fields on products and on variants. Include them in your export and map them once in Trajekt to gtin and mpn."),
    ("How do I generate BigCommerce API credentials for Trajekt?", "Do I need BigCommerce API credentials for Trajekt?"),
    ("In BigCommerce Admin: Settings > API > API Accounts > Create API Account (V2/V3). Set Product", "No. Trajekt does not connect to the BigCommerce API. Copy the product feed link from your feed app and paste it into Trajekt."),
],
"prestashop-product-feed.html": [
    ("Sale prices changing in PrestaShop", "PrestaShop's specific prices can start and stop at a set time, but your module's file only changes when it is rebuilt. Schedule the module's cron job to run just before each Trajekt run, and start a manual run when a promotion goes live."),
    ("PrestaShop has EAN-13 or JAN, UPC", "PrestaShop has EAN-13, UPC, ISBN and MPN fields on products and on combinations, but the combination ones are often empty. Fill those in first, because a size or colour does not borrow its parent's barcode in most exports."),
    ("Default PrestaShop product names are", "A PrestaShop combination usually shares its parent's name, so every size has the same title. Use a rule to add the colour and size from their own columns, with the manufacturer at the front."),
    ("PrestaShop has no native custom label", "Build custom labels from columns you already export, such as price, stock quantity, manufacturer or category. Use them to split campaigns by margin, season or clearance."),
    ("Some PrestaShop configurations export", "PrestaShop saves each photo in several sizes, such as home, medium and large. Choose the largest type in your module's settings. Google needs at least 500 x 500 pixels for every product from 31 January 2027."),
    ("PrestaShop's combination system maps cleanly", "Name your attribute groups plainly, Colour and Size, before you export. Vague group names make the columns harder to map"),
    ("Daily updates are recommended for PrestaShop.", "At least once a day. The order matters more than the number: the module rebuilds its file first, then Trajekt reads it, then Google and Meta fetch the result."),
    ("HTML stripped automatically", "Send the long description if you have one. The short one is often only a line"),
    ("Trajekt rules restructure for Shopping", "Put the manufacturer first, then the name, colour and size"),
    ("GBP format: 29.99 GBP.", "Export the price with VAT included, in pounds"),
    ("Mapped to GPC numeric IDs", "One rule for each PrestaShop category"),
    ("PrestaShop combinations become rows", "Combination ID becomes the row ID, parent product ID becomes item_group_id"),
] + _platform("PrestaShop", "a feed module", "", "") + [
    ("PrestaShop powers thousands of UK", f"Create a product feed with {PRE} and paste its link into Trajekt. We turn that one file into separate, corrected feeds for Google Shopping, Meta, ChatGPT and Awin, and refresh them on a schedule."),
    ("PrestaShop API native", "Works with your feed module"),
    ("Combinations/variants handled", "Combinations grouped correctly"),
    ("All channels supported", "Google, Meta, ChatGPT and Awin"),
    ("REST API", "XML or CSV"),
    ("PrestaShop API connection, no module", "read from the link your PrestaShop feed module publishes"),
    ("connection to your PrestaShop store powers", "PrestaShop feed link supplies all your channel feeds"),
    ("API connection", "Connects by feed link"),
    ("Trajekt connects via PrestaShop's built-in REST API using", "Trajekt reads the XML or CSV link your feed module publishes. No webservice key and no access to your PrestaShop admin."),
    ("PrestaShop's combination system (colour", "When your module exports combinations, each colour and size becomes its own row, grouped by a shared item_group_id."),
    ("PrestaShop categories are pulled", "Use rules to turn your PrestaShop categories into Google product categories, one rule per category."),
    ("PrestaShop's EAN13 field maps", "Include the EAN-13 field in your export and map it to gtin once. Correct barcodes help Google match your products."),
    ("PrestaShop's price reduction and specific", "Include the full price and the reduced price in your export and Trajekt sends both, so channels can show the saving."),
    ("Trajekt syncs with PrestaShop daily", "Trajekt reads your feed link again on every scheduled run. Set the module to rebuild its file shortly before."),
    ("Trajekt connects via PrestaShop's built-in REST API. In your", f"Through a product feed link. Install {PRE}, generate a feed with combinations included, and copy its link. In Trajekt, create a feed, choose the XML / Google source and paste the link. Trajekt reads it again on every run."),
    ("Trajekt pulls: product names", "Everything your module puts in the file. Include the product ID, parent ID, title, description, link, image, price, reduced price, stock, manufacturer, EAN-13, category, colour and size. If a column is missing from the file, Trajekt cannot see it."),
    ("PrestaShop combinations are product variants", "Set the module to export combinations, not only parent products. Each one then has its own row with its own price, stock and barcode. Map the parent ID to item_group_id so Google and Meta group them."),
    ("PrestaShop has a built-in EAN13 field at both", "In PrestaShop's EAN-13 field, on the combination where a product has sizes or colours, and on the product where it does not. Include that field in your export and map it to gtin."),
    ("PrestaShop supports multiple languages", "Yes. Most feed modules create one file per language. Paste the English file's link into Trajekt for the UK, and add the others as separate feeds."),
    ("PrestaShop's specific prices system", "Yes, if your module exports both prices. The normal price goes in price and the reduced one in sale_price. Both must match what a shopper sees on the page, including VAT."),
    ("What PrestaShop API permissions does Trajekt need?", "Does Trajekt need PrestaShop API access?"),
    ("Trajekt requires read access to:", "No. Trajekt does not use the PrestaShop webservice. It reads a feed link, so it has no access to your admin, orders or customers."),
    ("Trajekt works with PrestaShop 1.7.x", "Yes. Trajekt works with any version that can publish an XML or CSV product feed at a web address. Check that the feed module you choose supports your version."),
    ("Trajekt checks the quantity and availability", "Your export lists each product's availability and Trajekt sends it as in_stock or out_of_stock. You can also use a rule to leave out-of-stock products out of a feed."),
    ("From one PrestaShop connection, Trajekt generates", "Google Shopping, Meta (Facebook and Instagram), ChatGPT and Awin are ready-made in the app. Our team builds others, such as Microsoft, TikTok and Pinterest, as custom feeds."),
    ("No. Trajekt uses the PrestaShop API with read-only", "No. Trajekt only reads the feed link you give it."),
    ("PrestaShop product features mapped via REST API", "Add product features to your export, then map them in rules"),
    ("Connect your PrestaShop store to every channel", "Put your PrestaShop feed to work"),
    ("Trajekt connects to PrestaShop's API and generates", "Paste your feed link and build Google, Meta, ChatGPT and Awin feeds from it, refreshed on a schedule."),
],
"prestashop-google-shopping.html": [
    ("In Trajekt: Add Store to PrestaShop.", "Create a feed in Trajekt and pick the XML / Google source, which also reads CSV. Paste the module's link into Feed URL. Some modules protect the file with a token in the link, so copy the whole address."),
    ("In Trajekt's rules engine, map your GTIN", "Match EAN-13 to gtin, manufacturer to brand and the parent product ID to item_group_id. Then add a title rule that puts the manufacturer first and the colour and size last."),
    ("Trajekt generates a stable feed URL", "Run the feed once, check the issues list and fix anything marked as an error. Then copy the Google Shopping feed URL, which stays the same from now on."),
    ("In Google Merchant Center Next: Products", "In Merchant Center, open Data sources, add a product source by file link and paste the Trajekt URL. Set the fetch time to shortly after your Trajekt run."),
    ("PrestaShop product combinations (the PrestaShop", "A PrestaShop combination is one size and colour of a product. In a feed, each one is its own row with its own ID, price, stock and EAN-13, and all of them carry the parent product ID as item_group_id."),
    ("PrestaShop product combinations (variants) become", "Each combination your module exports becomes one row with its own ID, colour and size. Trajekt keeps the parent product ID as item_group_id, so Google shows them as one product with options."),
    ("Custom labels for bid management", "Custom labels from price, stock or manufacturer"),
    ("No-code title optimisation rules", "Title rules that add manufacturer, colour and size"),
] + _mc("PrestaShop", PRE, "") + [
    ("PrestaShop's native Google integration gets you listed.", "A PrestaShop feed module gets your products into a file. Trajekt takes that file, fixes titles, identifiers and combinations with rules, adds custom labels and gives Merchant Center a cleaner version every day."),
    ("What Trajekt adds over native integration", "What Trajekt adds to your module's feed"),
    ("In PrestaShop Admin: Advanced Parameters > Webservice > Add New Key.", f"Install {PRE} and generate a feed. Include combinations, EAN-13, manufacturer and any product features you want to use, schedule it to rebuild daily, and copy its link."),
    ("PrestaShop's Webservice API requires enabling", "Many modules export only the parent product by default, so every size and colour collapses into one row. Open the feed file and check it lists your combinations before you paste the link into Trajekt."),
    ("Trajekt supports PrestaShop 1.7 and above", "Any version that can publish an XML or CSV product feed at a web address. Check that the feed module you choose supports your version."),
    ("How do I enable PrestaShop Webservice for Trajekt?", "Do I need to enable the PrestaShop webservice for Trajekt?"),
    ("In PrestaShop Admin: Advanced Parameters > Webservice > toggle", "No. Trajekt does not connect to the PrestaShop webservice. Copy the product feed link from your feed module and paste it into Trajekt."),
    ("Yes. PrestaShop product features (the custom", "Yes, if your module exports them. Each feature becomes a column you can map, which is useful for material, pattern or age group."),
    ("PrestaShop has third-party modules for Google", "Not built in. Modules from PrestaShop Addons create the feed, and some let you edit titles or labels. Trajekt sits after the module and adds rules, AI descriptions, checks and separate feeds for Google, Meta, ChatGPT and Awin."),
    ("PrestaShop has a native EAN13 field", "Include the EAN-13 field in your module's export and map it to gtin in Trajekt. If your barcodes are stored in a product feature, export that feature and map it the same way."),
],
"shopify-product-feed.html": [
    ("Trajekt connects to Shopify via the Admin GraphQL API, pulling", "Connect Shopify to Trajekt in one click and it reads your full catalogue: variants, metafields, collections and images. That one connection supplies your Google Shopping, Meta, ChatGPT and Awin feeds."),
    ("All channels from one connection", "Google, Meta, ChatGPT and Awin"),
    (": all channels, automated", ": Google, Meta, ChatGPT and Awin from one connection."),
    ("Trajekt connects via Shopify's Admin GraphQL API, pulling", "Trajekt reads your products through Shopify's Admin GraphQL API, including variants, metafields, collections, SEO fields, tags and images. Access is read-only."),
    ("No Shopify app, no partner account", "Click Connect with Shopify, approve read-only access and your products start to load. No code and no partner account."),
    ("Trajekt is a more capable alternative", "Trajekt does more than the Google & YouTube sales channel. It has rules for titles and custom labels, reads metafields, and builds Meta, ChatGPT and Awin feeds from the same connection. The Google & YouTube channel is simpler and free, and suits a small catalogue with clean data."),
    ("Connect your Shopify store to every channel today", "Connect your Shopify store today"),
    ("Trajekt pulls your complete Shopify catalogue via GraphQL", "One connection for your Google, Meta, ChatGPT and Awin feeds, refreshed daily or twice a day depending on your plan."),
],
"shopify-google-shopping.html": [
    ("All channels from one connection", "Google, Meta, ChatGPT and Awin"),
    ("Create your Shopify API credentials", "Click Connect with Shopify"),
    ("Meta, TikTok, Awin, Pinterest from same data", "Meta, ChatGPT and Awin from the same data"),
    ("No. Trajekt uses a direct Admin API connection", "Connecting is one click. Connect with Shopify adds Trajekt to your store with read-only access, and you can remove it from your Shopify admin at any time. You do not need a partner account or any code."),
    ("And ChatGPT, Meta, TikTok, and 9 more", "Use the same connection for your Meta, ChatGPT and Awin feeds. Every plan free for 90 days. No card needed."),
],
"for-ecommerce.html": [
    ("Ecommerce teams spend hours on product feeds", "Ecommerce teams lose hours to manual exports, format conversions and channel uploads. Connect Shopify or paste a feed link, and Trajekt builds and refreshes your Google, Meta, ChatGPT and Awin feeds. Our team can build any other channel for you."),
    ("All channels from one store", "One source for every feed"),
    ("store connection feeds every channel you add", "store connection or feed link supplies every feed you build"),
    ("Connect Shopify, WooCommerce, Magento, or BigCommerce in minutes", "Shopify connects in one click. WooCommerce, BigCommerce, Magento and PrestaShop connect with the feed link your plugin, app or extension publishes. No developer needed."),
    ("All channels", "Google, Meta, ChatGPT and Awin"),
    ("Google Shopping, ChatGPT, Meta, Instagram, TikTok, Pinterest", "Ready-made feeds for Google, Meta, ChatGPT and Awin from one source. Our team builds Microsoft, TikTok, Pinterest, Criteo, Kelkoo, Idealo and other feeds to order."),
    ("No. Trajekt is designed to be used by marketers", "No. Shopify connects in one click and other platforms connect by pasting a feed link. Rules are written in plain IF and THEN steps. Someone may need to install a feed plugin on your store the first time."),
    ("Trajekt natively connects to Shopify", "Shopify connects directly, with read-only access. WooCommerce, BigCommerce, PrestaShop, Magento and any other platform connect through an XML or CSV product feed link, or an uploaded file. Vehicle dealers can connect Navigator DMS."),
    ("On the Agency plan, unlimited channels.", "As many as you need. Google Shopping, Google Vehicle Ads, Meta, Meta vehicles, ChatGPT and Awin are ready-made. Free includes 2 feeds and paid plans have no feed limit. Our team builds anything else as a custom feed."),
    ("Yes, this is the most common Trajekt use case.", "Yes. Connect Shopify once and build separate Google, Meta, ChatGPT and Awin feeds from it. Each has its own format and its own rules, so a title can be different on each channel."),
    ("Trajekt pulls sale prices from your store", "Trajekt reads the sale price from your store or source feed on every run and sends it as sale_price. Google and Meta can then show the original price struck through, if both prices match your product page."),
    ("Trajekt checks stock status on every feed refresh.", "Trajekt reads stock status on every run and updates each feed. You can also use a rule to leave out-of-stock products out of a particular feed."),
    ("Trajekt has a free plan (up to 50 products", "There is a permanent free plan for up to 50 products, 1 store and 2 feeds. Paid plans run from £19 a month for 2,000 products to £149 a month for unlimited products. There are no per-channel fees in the app. AI is included on every plan and billed from pay-as-you-go credits. Managed and custom feeds are quoted after a free audit, from £300 a month."),
    ("Most UK ecommerce merchants should prioritise", "Most UK shops should get Google Shopping right first, then Meta, then whatever fits the category: Awin for affiliate reach, TikTok for fashion and beauty, Pinterest for home. Apply to OpenAI early if you want ChatGPT, because it chooses which merchants to accept."),
    ("Trajekt is primarily designed for B2C", "Trajekt is built for shops that sell to the public. Trade suppliers who also advertise on Google Shopping can use it too, with rules to filter and format the range."),
    ("Connect your store and Trajekt generates feeds for every channel", "Connect Shopify or paste a feed link, then build your Google, Meta, ChatGPT and Awin feeds."),
],
"how-it-works.html": [
    ("Link Shopify, WooCommerce or BigCommerce with a guided", "Connect Shopify in one click. For WooCommerce, BigCommerce, Magento, PrestaShop or anything else, paste the link to the product feed your store publishes, or upload a CSV or XML file. Trajekt reads every product, variant, price, image and stock level in it."),
    ("You can add API details later", "Not on Shopify? A feed link is all you need"),
    ("Admin API access token", "Access"),
    ("shpat_", "Read-only, approved in Shopify"),
    ("Pick your channels and Trajekt builds the exact", "Choose Google, Meta, ChatGPT or Awin and Trajekt builds the format each one needs, then delivers it by link or SFTP. Our team builds other channels to order. From then on your feeds refresh on a schedule, so prices, stock and new lines stay current."),
    ("TikTok", "Awin"),
    ("Pinterest", "Google vehicles"),
    ("No. Connecting a store uses standard API", "No. Shopify connects in one click and other platforms connect by pasting a link. Rules are written in plain IF and THEN steps, and delivery is automatic."),
    ("Yes. As well as connecting Shopify, WooCommerce", "Yes. Upload a CSV or XML file, or paste a link to one, including a published Google Sheet. A link is better than an upload because Trajekt reads it again on every run. WooCommerce, BigCommerce, Magento and PrestaShop stores connect the same way."),
],
"integrations.html": [
    ("Connect your shop once and Trajekt keeps", "Connect Shopify in one click, or paste a product feed link from any other platform. Google, Meta, ChatGPT and Awin feeds are ready-made in the app. Our team builds the other channels below as custom feeds."),
    ("Direct API connections pull your full", "Shopify connects directly. Every other platform connects through the product feed it already publishes, usually from a plugin, app or extension."),
    ("Connect your WordPress store and pull", "Paste the link from a feed plugin such as Product Feed PRO or CTX Feed."),
    ("Full catalogue with variants, custom fields", "Paste the link from a BigCommerce feed app."),
    ("Products, combinations and features from", "Paste the link from a PrestaShop feed module."),
    ("Publish to 20+ channels", "Channels we build feeds for"),
    ("Each one gets the exact format and delivery", "Google, Meta, ChatGPT and Awin are ready-made, and you can run them yourself. The rest are custom feeds made by our team."),
    ("Formatted product data for Amazon listings", "Custom feed. Product data prepared for Amazon's category templates."),
    ("Keep eBay listings in sync", "Custom feed. Product data prepared in eBay's format."),
    ("Feed the fast-growing UK marketplace", "Custom feed. Product data prepared for OnBuy's template."),
    ("Product feed formatted for TikTok", "Custom feed for TikTok's ads catalogue."),
    ("Product Pins and shopping ads", "Custom feed for Product Pins and shopping ads."),
    ("Microsoft Shopping feed for Bing", "Custom feed, or import your Google feed in Microsoft Merchant Center."),
    ("Dynamic product ads feed for Snapchat", "Custom feed for Snapchat's product catalogue."),
    ("Catalogue feed for Criteo", "Custom feed for Criteo retargeting."),
    ("Comparison shopping feed for Kelkoo", "Custom feed for Kelkoo's price comparison."),
    ("Price comparison feed formatted for Idealo", "Custom feed for Idealo's price comparison."),
    ("Automotive feed for Microsoft Advertising", "Custom feed for Microsoft's automotive ads."),
    ("Get your products into Perplexity", "Custom feed. Perplexity has not published a feed format, so confirm it when you apply."),
    ("Trajekt can output custom XML, CSV or JSONL to any URL", "Our team builds custom XML, CSV and JSONL feeds to a partner's specification and delivers them by link or SFTP. Tell us what you need."),
    ("Your store links in via API", "Connect Shopify, or paste a product feed link. Every feed you build starts from that one source."),
    ("Trajekt connects directly to Shopify, WooCommerce", "Shopify connects directly, with read-only access. WooCommerce, BigCommerce, PrestaShop, Magento and Adobe Commerce connect through the XML or CSV product feed they publish. Any other CSV, XML file or published Google Sheet works too, so supplier files are fine."),
    ("Google Shopping, ChatGPT Shopping, Perplexity, Google AI Mode", "In the app: Google Shopping, local inventory, promotions and vehicle ads, Meta products and vehicles, ChatGPT and Awin. Built by our team: Microsoft, TikTok, Pinterest, Snapchat, Criteo, Kelkoo, Idealo, marketplaces and other affiliate networks."),
    ("Because Trajekt can output custom XML", "Send us the partner's specification. Our team builds custom XML, CSV and JSONL feeds and delivers them by link or SFTP, and we will confirm the field mapping before you commit."),
    ("No. You connect your store once and every channel", "No. Every feed is built from one source, so there is no separate Trajekt app for each channel."),
    ("Connect your store, reach every channel", "Connect your store and build your first feed"),
],
"pricing.html": [
    ("Every channel on every plan", "Google, Meta, ChatGPT and Awin feeds on every plan, with no per-channel fees. Prices in GBP, billed monthly, cancel any time."),
    ("All channels", "Google, Meta, ChatGPT and Awin"),
    ("Google Shopping, ChatGPT, Meta, TikTok, Pinterest", "All four are ready to use on every plan, including Google and Meta vehicle feeds. Need another channel? Our team builds it as a custom feed."),
    ("Shopify, WooCommerce, Magento, BigCommerce, PrestaShop, and", "Connect Shopify in one click, or use an XML or CSV feed link from WooCommerce, Magento, BigCommerce, PrestaShop or any other platform."),
    ("Do all plans include all channels?", "Which channels can I run myself?"),
    ("Yes. Every paid plan includes all supported channels", "Google Shopping, local inventory, promotions and vehicle ads, Meta products and vehicles, ChatGPT and Awin. They are on every plan with no per-channel fee. Microsoft, TikTok, Pinterest, Criteo, Kelkoo, Idealo, marketplaces and other networks are custom feeds built by our team and quoted separately."),
    ("Are all channels included in every plan?", "Do I pay extra for each channel?"),
    ("Yes. Every Trajekt plan, including the free plan, includes access", "Not for the ready-made ones. Google, Meta, ChatGPT and Awin feeds are on every plan, including Free. Plans differ in how many products, stores and feeds you can have and how often they refresh. Custom feeds for other channels are quoted separately."),
    ("Every plan includes all channels.", "Google, Meta, ChatGPT and Awin feeds on every plan. No per-channel fees, no setup costs, no contracts."),
    ("Meta / TikTok / Awin / Pinterest", "Meta and Awin"),
],
"for-agencies.html": [
    ("All channels included", "Google, Meta, ChatGPT and Awin included"),
    ("Add the client store in Trajekt, Shopify", "Connect the client's Shopify store in one click, or paste the product feed link from WooCommerce, Magento, BigCommerce or any other platform. Then set titles, custom labels and category mapping for that client's range."),
    ("Different clients need different channels", "Each client needs a different mix. One runs Google Shopping and Awin, another Meta and ChatGPT. Each store has its own feeds and rules, and those channels are on every plan at no extra cost. Our team builds anything else as a custom feed."),
    ("Good for boutique agencies", "Good for small agencies with a handful of accounts. Up to 3 stores and 25,000 products."),
    ("Trajekt supports all major channels", "Google Shopping, local inventory, promotions and vehicle ads, Meta products and vehicles, ChatGPT and Awin are ready-made on every plan. Our team builds Microsoft, TikTok, Pinterest, Criteo and other formats as custom feeds."),
],
"for-fashion.html": [
    ("Fashion has stricter feed requirements", "Fashion has stricter feed rules than most categories: on-model images, correct gender, size and colour, and ranges that change every season. Trajekt handles them from one Shopify connection or product feed link."),
    ("Yes. Ofcom puts TikTok's UK adult reach", "Our team builds it for you as a custom feed. It is not one of the ready-made feeds in the app. Ofcom puts TikTok's UK adult reach at 29.7 million in May 2026, and fashion suits its short video format. A TikTok catalogue needs sku_id as the identifier, prices with a currency code and titles within 150 characters."),
],
"free-product-feed-tool.html": [
    ("1 store (Shopify, WooCommerce", "1 store, connected by Shopify or feed link"),
    ("All channels available (Google", "Google, Meta, ChatGPT and Awin feeds"),
    ("50 products. 1 store. 2 feeds. The full", "50 products. 1 store. 2 feeds. The full rules engine. Google, Meta, ChatGPT and Awin. No time limit. That's what free means."),
    ("The free plan includes: 1 store", "1 store (Shopify, or any platform with a product feed link), up to 50 products, 2 feeds from Google, Meta, ChatGPT and Awin, the full rules engine, AI rules billed from pay-as-you-go credits, and runs you start yourself. Scheduled refreshes start on paid plans."),
    ("50 products. All channels available.", "50 products. Google, Meta, ChatGPT and Awin. The full rules engine. Upgrade when your catalogue grows."),
],
"about.html": [
    ("Trajekt connects your Shopify, WooCommerce, Magento", "Connect a Shopify store in one click, or paste a product feed link from WooCommerce, Magento, BigCommerce or any other platform. Trajekt builds your Google, Meta, ChatGPT and Awin feeds and keeps them updated. Our team builds feeds for other channels, such as Microsoft, TikTok and Pinterest."),
],
"help/quick-start.html": [
    ("You need two things: a store", "You need two things: your products and a channel to send them to. Shopify connects in one click. For WooCommerce, Magento, BigCommerce, PrestaShop or anything else, have your product feed link ready, or a CSV or XML file to upload."),
    ("Add your store via API", "Connect Shopify, paste a product feed link or upload a file. Trajekt reads your catalogue."),
    ("Just two things: a store or product file", "Your products and a channel to send them to. Shopify connects in one click. Every other platform connects with an XML or CSV product feed link, or an uploaded file."),
],
"help/plans-and-limits.html": [
    ("Every Trajekt plan includes all channels", "Every plan includes Google, Meta, ChatGPT and Awin feeds, the rules engine and AI. Plans differ mainly by how many products and stores they cover. AI usage is billed separately from pay-as-you-go credits."),
    ("Every plan, including Free, includes AI enrichment along", "Every plan, including Free, includes AI along with the rules engine and all the ready-made feed types. AI usage is billed from pay-as-you-go credits, so you only pay for what you use."),
],
"help/index.html": [
    ("Generate a TikTok-format product feed", "How to get a TikTok product feed built and added to TikTok Catalogue Manager."),
    ("Publish your catalogue to Pinterest", "Claim your website, add a product feed to Pinterest and fix the usual approval problems."),
    ("Use Trajekt to generate product data feeds for UK", "What Amazon, eBay and OnBuy need from your product data, and what Trajekt does and does not do."),
    ("Connect a WooCommerce (WordPress) store", "Connect a WooCommerce store to Trajekt with the product feed link from your feed plugin.")],
"privacy.html": [("To generate product feeds, Trajekt reads product data", "To generate product feeds, Trajekt reads product data from your store through the Shopify Admin API, or from the product feed link or file you give us. This data, product titles, descriptions, prices, images, inventory, is processed to generate feed outputs and is not sold or shared with third parties.")],
"product-feed-management.html": [
    ("Shopify connects through its Admin API", "Shopify connects through its Admin API, which brings through variants, metafields, collections and inventory. WooCommerce, BigCommerce, PrestaShop, Magento and Adobe Commerce stores come in through the product feed they publish, and anything else can come in as a scheduled file or link."),
    ("Google Shopping, Meta (Facebook and Instagram), Microsoft, TikTok", "Google Shopping, Meta (Facebook and Instagram), Awin and ChatGPT as standard, plus vehicle feeds for Google and Meta. Our team builds Microsoft, TikTok, Pinterest, marketplace and partner feeds to each one's specification. Products come from Shopify directly, or from the product feed any other platform publishes."),
],
"blog/woocommerce-google-shopping-guide.html": [
    ("On the feed tool side, a read-only REST API key", "Feed tools get your products in one of two ways: a read-only REST API key, or the feed link a plugin publishes. Trajekt uses the second. The"),
    ("covers hosts that block the REST API.", "shows how to find that link. Self-serve plans are on the"),
],
"blog/bigcommerce-feed-management.html": [
    ("Any feed layer reads BigCommerce through", "Some feed tools read BigCommerce through a store-level API account, where read-only scopes for Products and Inventory are enough. Trajekt reads the product feed link a BigCommerce feed app publishes instead. Trajekt's"),
],
"amazon-product-feed.html": [
    ("Trajekt connects your Shopify or WooCommerce store to Amazon", "Have your products prepared in Amazon's category templates, with barcodes, variations and prices checked before you upload."),
    ("Amazon's product listing requirements are among", "Amazon's listing rules are among the most complex in ecommerce: a different template for each category, bullet points, ASIN matching and stock. Our team prepares your product data in the template you need. You, or your marketplace tool, upload it and manage the listings."),
    ("Amazon UK & EU supported", "Amazon UK templates"), ("Flat-file format generation", "Built by our team"), ("Inventory sync daily", "Prices and stock from your store"),
    ("daily automatic refresh on Growth", "daily refresh on Growth and above, so the file holds current stock and prices"),
    ("Amazon flat-file templates differ by category, and", "Amazon's flat-file templates differ by category, so each is mapped separately"),
    ("store connection for Amazon and your", "product source for Amazon and your other feeds"),
    ("Amazon uses category-specific flat files with different", "Amazon uses a different flat file for each category. We map your product data to the one your range needs."),
    ("Trajekt helps match your products to existing", "Correct barcodes let Amazon match your products to listings that already exist, which lowers the risk of duplicates. We check yours before the file goes out."),
    ("Amazon requires product feature bullet", "Amazon templates include bullet point fields. AI rules can draft them from your descriptions for you to approve."),
    ("For brand-registered sellers, Trajekt", "We fill in the brand and manufacturer fields from your catalogue. Brand Registry and A+ content are handled in Seller Central."),
    ("Inventory sync", "Stock and price"),
    ("Trajekt syncs your stock levels to Amazon", "The file carries the stock and price from your latest feed run. It does not change listings on its own, so use a marketplace tool if you need live stock control."),
    ("Generate feeds for Amazon.co.uk, Amazon.de", "We can prepare a file for other Amazon marketplaces from the same products, with the right language and currency."),
    (". Key fields Trajekt generates", ". The key fields, with an example for each."),
    ("Amazon product bullet points (bullet_point1", "They are short product features shown near the title, held in the fields bullet_point1 to bullet_point5. Each should cover one thing a buyer needs to know. AI rules can draft them from your descriptions."),
    ("Yes. Trajekt pulls inventory from your Shopify", "You can, but a product feed is the wrong tool for it. Trajekt prepares product data and does not update Amazon stock. Use a marketplace connector that updates quantities through the day, or you risk overselling."),
    ("Amazon MWS (now replaced by SP-API)", "It was Amazon's API for software to manage Seller Central, and the Selling Partner API has replaced it. Trajekt does not connect to either. We prepare the file, and you or your marketplace tool submit it."),
    ("Amazon uses \"browse nodes\" for", "Amazon sorts products with browse nodes, which are numeric category IDs. Choose the most specific one that fits, because it decides where shoppers find you. We map your categories to nodes when we build your file, and you approve the list."),
    ("Yes. Many UK merchants sell across both", "Yes, and many UK shops do. The same product source can supply your Google and Meta feeds and the Amazon file our team builds. Keep stock in step with a marketplace tool."),
    ("Yes. Trajekt generates Amazon UK product feed files", "We prepare the file for Seller Central's bulk upload, with title, description, bullet points, price and the fields your category needs. Trajekt does not submit it or manage the listings."),
    ("Yes. Trajekt correctly structures parent-child", "Yes. We set out parent and child rows in the file, with the variation theme Amazon asks for, so sizes and colours sit under one listing."),
],
"ebay-product-feed.html": [
    ("Trajekt syncs your Shopify or WooCommerce catalogue to eBay", "Have your products prepared in eBay's format, with item specifics, titles and prices checked before you upload."),
    ("Your products on eBay:", "Your product data,"), ("synced automatically", "ready for eBay"), ("from your store", ""),
    ("eBay is a long-established UK marketplace", "eBay needs its own title length, condition codes and item specifics for each category. Our team prepares your catalogue in that format from your existing products. You, or your marketplace tool, upload it and manage the listings."),
    ("eBay UK & global markets", "eBay UK format"), ("Inventory sync daily", "Built by our team"),
    ("daily automatic refresh on Growth", "daily refresh on Growth and above, so the file holds current stock and prices"),
    ("eBay requires category-specific item specifics", "Each eBay category asks for its own item specifics. We map your product attributes to them."),
    ("Inventory sync", "Stock and price"),
    ("Trajekt syncs your stock levels from Shopify", "The file carries the stock and price from your latest feed run. It does not change listings on its own, so use a marketplace tool if you need live stock control."),
    ("Separate pricing rules for eBay can be set", "Use rules to set different prices for eBay, such as an added percentage to cover fees or a minimum price."),
    ("eBay requires images without borders", "eBay does not allow borders, text or watermarks on photos. We flag products whose images need another look."),
    ("Listing sync", "New products"),
    ("New products added to your Shopify store automatically", "New products appear in the file on the next run. Creating the listing on eBay is still done by you or your marketplace tool."),
    (". Key fields Trajekt generates", ". The key fields, with an example for each."),
    ("eBay item specifics are structured", "They are product details such as brand, colour, size and material that buyers use to filter results. They vary by category and some are required. We map your product attributes to them when we build your file."),
    ("Trajekt pulls inventory from Shopify daily", "Use a marketplace connector that updates eBay quantities through the day. Trajekt prepares product data and does not update eBay stock, so relying on a daily file alone would risk overselling."),
    ("Yes. Trajekt generates your eBay listings", "Yes. The same product source can supply your website's Google and Meta feeds and the eBay file our team builds, with its own titles and prices."),
    ("Trajekt can generate feeds for eBay.co.uk", "We can prepare a file for other eBay sites from the same products. Each needs its own currency, delivery options and, ideally, translated titles."),
],
"onbuy-product-feed.html": [
    ("Trajekt generates your OnBuy CSV", "Have your products prepared in OnBuy's CSV format, with barcodes and categories checked before you upload."),
    ("OnBuy is a UK-founded marketplace that now lists", "OnBuy is a UK-founded marketplace that now lists into 21 markets from one seller account. It sells no stock of its own and charges no listing fees: you pay a monthly plan and a fee on each sale. Our team prepares your products in OnBuy's CSV format, and you upload it in your seller account."),
    ("Inventory sync daily", "Built by our team"),
    ("format required, Trajekt generates", "format required, prepared for you by our team"),
    ("Trajekt generates the correct OnBuy seller CSV", "We build the seller CSV with the fields OnBuy needs: product name, condition, price, quantity, barcode, brand and category."),
    ("Set OnBuy-specific pricing rules", "Use rules to set different prices for OnBuy, such as an added margin or a minimum price."),
    ("Inventory sync", "Stock and price"),
    ("Trajekt syncs your stock levels daily", "The file carries the stock and price from your latest feed run. It does not change listings on its own, so use a marketplace tool if you need live stock control."),
    ("OnBuy uses its own category taxonomy.", "OnBuy has its own categories. We map yours to them when we build the file."),
    ("New products, price changes, and stock updates pushed", "New products and price changes are in the file on the next run, ready for you to upload."),
    (". Key fields Trajekt generates", ". The key fields, with an example for each."),
    ("The underlying product data is the same, but OnBuy", "The product data is the same, but the templates and categories differ. Our team can prepare both files from one source."),
    ("No. OnBuy added 12 European", "Yes. OnBuy added 12 European markets in September 2025 and 8 more in March 2026, so a seller account now reaches 21 countries. OnCommerce, the company that runs OnBuy, also lets eligible sellers list on easyShop and Comet from the same account."),
    ("Register at onbuy.com/sellers.", "Register at onbuy.com/sellers, choose a plan (Standard, Partner or Professional) and verify your business details. Then list products by CSV upload in the Seller Portal or through the OnBuy API. We can prepare the CSV for you."),
],
"openai-ads.html": [("Same connection for Google + Meta + TikTok", "Same products for Google, Meta and Awin")],
"product-feed-fields.html": [("Trajekt maps your product data to all Google", "Trajekt maps your product data to Google's attributes, checks the required fields, and builds Google, Meta, ChatGPT and Awin feeds from one source.")],
"idealo-feed.html": [("The underlying data is the same but the format", "The product data is the same, but the format, field names and categories differ. Our team can build both feeds from one source.")],
"kelkoo-feed.html": [
    ("Kelkoo Group says it operates in 29 markets. From one", "Kelkoo Group says it operates in 29 markets. We can build a separate feed for each country you sell to, with its own currency and prices."),
    ("Yes. Kelkoo Group says it operates in 29", "Yes. Kelkoo Group says it operates in 29 markets, including the UK. Each country needs its own feed with local currency and prices, and our team can build them from one product source."),
],
"tiktok-shopping-feed.html": [
    ("Hourly refresh", "Scheduled refresh"),
    ("TikTok processes updates quickly. Trajekt supports hourly", "Once a day suits most shops. If prices or stock change often, Growth and above refresh twice a day. Set TikTok's own fetch to run shortly after."),
    ("TikTok supports hourly refresh schedules.", "Daily is enough for most shops. On Growth and above your feed refreshes twice a day, which suits fast-moving ranges and regular price changes. Set TikTok to fetch the file shortly after each refresh."),
    ("Yes. Trajekt generates both TikTok Shop CSV", "Partly. Your Google feed is ready-made in the app. Our team builds the TikTok catalogue feed from the same products. TikTok Shop listings and orders are managed in TikTok's Seller Center."),
],
}

RULES = [
    (r"Connect your store and generate feeds for every channel automatically\.", "Connect Shopify or paste a product feed link, then build Google, Meta, ChatGPT and Awin feeds that update on a schedule."),
    (r"Trajekt connects your store to every channel, Google Shopping, ChatGPT, Meta, TikTok, and more\.", "Build Google, Meta, ChatGPT and Awin feeds from your store or product feed link."),
    (r"Trajekt generates this format automatically from your Shopify, WooCommerce, Magento, or BigCommerce store, with daily automated updates and no manual uploads\.", None),
    (r"Yes\. Trajekt generates feeds for (.+?) and the other channels Trajekt supports, from the same store connection\. One connection keeps every channel updated\.", None),
]
CALL = ('<div class="x-truth" style="max-width:var(--max);margin:22px auto;padding:0 24px"><div style="background:var(--blue-lt);border-left:3px solid var(--blue);border-radius:0 var(--r) var(--r) 0;'
        'padding:14px 18px;font-size:15px;color:var(--t2)"><strong style="color:var(--t1)">This feed is built for you.</strong> {name} is not one of the ready-made feeds in the app, which are Google, Meta, ChatGPT and Awin. '
        'Our team builds it as a <a href="/custom-product-feed">custom feed</a> from your existing products and quotes it after a <a href="/feed-audit">free audit</a>.{extra}</div></div>\n')

HOWTO = {
"woocommerce-google-shopping.html": [("Create a product feed in WooCommerce", "Install a feed plugin, create a Google Shopping feed that exports variations, add barcode and brand, and copy the feed link."),
    ("Paste the link into Trajekt", "Create a feed, choose the XML / Google source and paste the link into Feed URL."),
    ("Map your columns", "Tell Trajekt which columns hold the barcode, brand and other fields."),
    ("Set up title rules", "Build titles from brand, product name, colour and size."),
    ("Add your feed URL to Merchant Center", "Add the Trajekt feed URL as a scheduled fetch and set it to daily.")],
"help/connect-woocommerce.html": [("Create a product feed", "In WordPress, create a Google Shopping feed with a feed plugin and include variations."),
    ("Copy the feed link", "Copy the XML or CSV link and open it in a browser to check it lists your products."),
    ("Paste it into Trajekt", "Create a feed, choose the XML / Google source and paste the link into Feed URL.")],
"shopify-google-shopping.html": [("Connect with Shopify", "Enter your store address and approve read-only access."),
    ("Let Trajekt read your catalogue", "Trajekt loads products, variants, metafields and images."),
    ("Build rules", "Set titles, categories and custom labels."),
    ("Copy your feed URL", "Copy the Google Shopping feed URL from Trajekt."),
    ("Add it to Merchant Center", "Add the URL as a scheduled fetch and set it to daily.")],
}
for _p, _n, _v in (("bigcommerce", "BigCommerce", "feed app"), ("prestashop", "PrestaShop", "feed module")):
    HOWTO[f"{_p}-google-shopping.html"] = [(f"Create a product feed in {_n}", f"Use a {_v} to create a Google Shopping feed with variants included, and copy its link."),
        ("Paste the link into Trajekt", "Create a feed, choose the XML / Google source and paste the link into Feed URL."),
        ("Map fields and set rules", "Map barcode and brand, then set title rules and custom labels."),
        ("Copy your Trajekt feed URL", "Copy the Google Shopping feed URL from Trajekt."),
        ("Add it to Merchant Center", "Add the URL as a scheduled fetch and set it to daily.")]

BANNED = re.compile(r"Consumer (?:Key|Secret)|(?:WooCommerce|BigCommerce|PrestaShop)(?:'s)?(?: built-in)? (?:REST |V3 |V2/V3 |Catalog )?API(?! documentation)|V3 (?:Catalog|Products) API|"
                    r"Webservice (?:API|key)|uses Amazon SP-API|connects? (?:natively|directly) to Shopify, WooCommerce|9 more channels|[Aa]ll channels from one|"
                    r"Shopify, WooCommerce, Magento, or BigCommerce store, with|supports hourly|syncs? your stock levels|by store address", re.I)


def _n(s):
    return re.sub(r"\s+", " ", html.unescape(s)).replace("\u2019", "'").strip()


def _walk(o, fn):
    if isinstance(o, dict):
        return {k: _walk(v, fn) for k, v in o.items()}
    if isinstance(o, list):
        return [_walk(v, fn) for v in o]
    return fn(o) if isinstance(o, str) else o


def apply(h, path, warn):
    blog = path.startswith("blog/")
    a, b = h.find("<h1"), h.rfind("<footer")
    if a < 0 or b < a:
        return h
    nodes, hit, changed = NODES.get(path, []), set(), {}
    name = CUSTOM.get(path)
    toks, skip = re.split(r"(<[^>]+>)", h[a:b]), 0
    for i, t in enumerate(toks):
        if t.startswith("<"):
            if re.match(r"<(script|style|nav)\b", t):
                skip += 1
            elif re.match(r"</(script|style|nav)\b", t):
                skip -= 1
            continue
        if skip or not t.strip():
            continue
        n, new = _n(t), None
        for k, (pre, rep) in enumerate(nodes):
            # short prefixes must be the whole node, so "Read" cannot swallow "Ready to automate"
            if rep is not None and (n == pre if len(pre) < 22 else n.startswith(pre)):
                hit.add(k)
                new = rep
                break
        if new is None:
            new = n
            for pat, rep in RULES:
                if "generates this format" in pat:
                    rep = ("Our team builds this feed for you, and it then refreshes on a schedule." if name else
                           "Trajekt builds this from your Shopify store or product feed link and refreshes it on a schedule.")
                elif "generates feeds for" in pat:
                    rep = (r"Yes. Google, Meta, ChatGPT and Awin feeds are ready-made in the app, and our team builds your \1 feed from the same products." if name else
                           r"Yes. One product source can supply your Google, Meta, ChatGPT and Awin feeds, each with its own rules.")
                new = re.sub(pat, rep, new)
            if new == n:
                continue
        changed[n] = new
        lead, tail = t[:len(t) - len(t.lstrip())], t[len(t.rstrip()):]
        toks[i] = lead + html.escape(new, quote=False) + tail
    body = "".join(toks)
    if name and 'class="x-truth"' not in body:
        j = body.find("</section>")
        extra = " You, or your marketplace tool, upload the file and manage the listings." if path in MARKET else ""
        if j > 0:
            body = body[:j + 10] + "\n" + CALL.format(name=name, extra=extra) + body[j + 10:]
        else:
            warn.append((path, "truth: no hero section for the custom feed note"))
    h = h[:a] + body + h[b:]
    plain = _n(re.sub(r"<[^>]+>", " ", body))
    for k, (pre, rep) in enumerate(nodes):
        shared = pre.startswith(("Some ", "Trajekt connects via the ", "Active compare", "Variant-level", "in_stock /", "Full-size URL", "WooCommerce uses a direct", "Yes. Trajekt generates feeds for", "All channels from one integration"))
        shared = shared or any(nodes[q][0] == pre for q in hit)  # an earlier, page-specific rule won
        if rep and k not in hit and not shared and _n(rep) not in plain:
            warn.append((path, "truth: " + pre[:60]))

    dm = re.search(r'<meta name="description" content="([^"]*)"', h)
    desc = html.unescape(dm.group(1)) if dm else ""

    def block(m):
        try:
            d = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        d = _walk(d, lambda s: changed.get(_n(s), s))
        for it in (d.get("@graph", [d]) if isinstance(d, dict) else d):
            if it.get("@type") in ("WebPage", "TechArticle", "HowTo") and it.get("description") and (path in NODES or name):
                it["description"] = desc  # the old page data repeated the old claims
            if it.get("@type") == "HowTo" and path in HOWTO:
                it["step"] = [{"@type": "HowToStep", "position": i, "name": x, "text": y} for i, (x, y) in enumerate(HOWTO[path], 1)]
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + m.group(3)
    if changed or path in HOWTO or path in NODES or name:
        h = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', block, h, flags=re.S)
    return h


def check(h, path, warn):
    """Old connection and channel claims must not come back (blog posts may describe other tools' APIs)."""
    if path.startswith(("blog/", "vs/")):
        return
    t = re.sub(r"<style\b.*?</style>", " ", h, flags=re.S)
    for m in BANNED.finditer(_n(re.sub(r"<[^>]+>", " ", t))):
        s = m.string[max(0, m.start() - 50):m.end() + 40]
        if re.search(r"does not (?:connect|use)|No\. Trajekt|Do(?:es| I) need|Does Trajekt need|has no WooCommerce|No webservice key", s):
            continue
        warn.append((path, "truth, banned claim: " + s))
