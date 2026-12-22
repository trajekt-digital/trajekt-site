"""Help articles whose body is replaced at build time (20 Dec 2026).

TikTok, Pinterest, Microsoft and marketplace feeds are not feed types in the app: the app builds Google, Meta,
ChatGPT and Awin feeds, and anything else is a custom feed made by the team. The old articles said otherwise.
Each entry replaces everything from the <h1> to the related links. structured.sync_faq rebuilds the FAQ schema.
"""
import html
import re

CUSTOM = ('<p><strong>This feed is built for you.</strong> {name} is not one of the ready-made feed types in the app, which are Google, Meta, ChatGPT and Awin. '
          'Our team builds it as a <a href="/custom-product-feed">custom feed</a> from the products you have already connected. <a href="/contact">Ask us to set one up</a>, then use the steps below.</p>\n')

PAGES = {
"help/tiktok-shop-setup.html": dict(
    h1="Connect a TikTok product feed",
    lede="TikTok ads use a product catalogue, much like Meta's. Here is how to get a feed built, add it to TikTok and keep it updating.",
    body=CUSTOM.format(name="TikTok") + """<h2>Before you start</h2>
<ul>
<li>A TikTok for Business account with access to Ads Manager.</li>
<li>Your products connected in Trajekt, with prices in pounds and clean main images.</li>
<li>A decision on what the feed is for. A catalogue for adverts sends people to your website. A TikTok Shop sells inside TikTok and has its own seller account, listing rules and order handling.</li>
</ul>
<h2>Add the feed to TikTok</h2>
<ol class="kb-steps">
<li>Open Catalogue Manager in TikTok Ads Manager and create a catalogue for ecommerce products in the United Kingdom.</li>
<li>Choose to add products by a scheduled file, then paste the feed link we send you.</li>
<li>Set the schedule for shortly after your feed refreshes each day.</li>
<li>Check the first import. Read every rejected product's reason before you build an advert.</li>
</ol>
<h2>Get more from it</h2>
<p>People see the product before they read about it, so start with images. Fix small or marked photos first with our guide to <a href="/help/image-issues">image issues</a>. Short titles also work better than the long ones you would write for Google, and a custom feed can carry its own set.</p>
""",
    faqs=[("Can I create a TikTok feed myself in Trajekt?", "Not as a ready-made feed type. The app builds Google, Meta, ChatGPT and Awin feeds. Our team builds TikTok as a custom feed from the same connected products, and gives you a link to paste into TikTok."),
          ("Is a TikTok catalogue the same as a TikTok Shop?", "No. A catalogue powers adverts that send people to your own website. A TikTok Shop takes the order inside TikTok and needs a seller account, with its own listing, delivery and returns rules."),
          ("Why were some products rejected by TikTok?", "The usual causes are a missing required field, an image that will not load, or a price or stock status that does not match the product page. Read the reason shown against each product, fix the data and let the feed run again.")]),
"help/pinterest-setup.html": dict(
    h1="Connect a Pinterest product feed",
    lede="Pinterest can turn your catalogue into product Pins with a live price and stock status. Here is how to get a feed built and added to your business account.",
    body=CUSTOM.format(name="Pinterest") + """<h2>Claim your website first</h2>
<p>Pinterest only accepts products from a website you have claimed. In your business account settings, open the claimed accounts section, add your domain and follow the verification step. If this is missing, the whole catalogue is held back.</p>
<h2>Add the feed to Pinterest</h2>
<ol class="kb-steps">
<li>In your Pinterest business account, open Catalogues and create a data source.</li>
<li>Paste the feed link we send you, then set the country to the United Kingdom and the currency to pounds.</li>
<li>Choose a fetch time shortly after your feed refreshes.</li>
<li>Wait for the first fetch, then open the report and fix anything marked as an error.</li>
</ol>
<h2>Get more from it</h2>
<ul>
<li>Use photos that show the product in a room or being worn. Pinterest is a place for planning, and plain cut-outs get lost.</li>
<li>Describe the style and the use in your titles, such as "oak extending dining table for small spaces".</li>
<li>Group products with custom labels so your best ranges get their own adverts.</li>
</ul>
<p>The full field list is in our <a href="/pinterest-product-feed">Pinterest product feed guide</a>.</p>
""",
    faqs=[("Can I create a Pinterest feed myself in Trajekt?", "Not as a ready-made feed type. The app builds Google, Meta, ChatGPT and Awin feeds. Our team builds Pinterest as a custom feed from your connected products and sends you the link to add."),
          ("Why is my Pinterest catalogue not being approved?", "Check that your website is claimed first, as this stops everything else. Then check that product links go to that same domain, images load, and prices match the product pages. Pinterest shows the reason in the data source report."),
          ("How often does Pinterest read the feed?", "It fetches the file once a day at the time you choose. Set that for about an hour after your feed refreshes, so that Pinterest always reads the latest version.")]),
"help/microsoft-bing-setup.html": dict(
    h1="Set up a Microsoft Shopping feed",
    lede="Microsoft Shopping ads appear on Bing and across Microsoft's network. Its product fields are close to Google's, so a working Google feed does most of the job.",
    body="""<h2>Choose how products get in</h2>
<ul>
<li><strong>Google Import.</strong> Microsoft can copy products from your Google Merchant Center account on a schedule. If you already run a Google feed from Trajekt, this is the quickest route and needs nothing new.</li>
<li><strong>A separate Microsoft feed.</strong> Choose this if you want different titles, prices or exclusions for Microsoft. It is not a ready-made feed type in the app, so our team builds it as a <a href="/custom-product-feed">custom feed</a>.</li>
</ul>
<h2>Create your store</h2>
<ol class="kb-steps">
<li>Sign in to Microsoft Advertising and claim your website domain. An existing UET tag on your site can be used to prove you own it.</li>
<li>Go to Tools, then Microsoft Merchant Center, and create a store.</li>
<li>Add products with Google Import, or add a feed file.</li>
<li>Wait for Microsoft to review the store and its products, then create a Shopping or Performance Max campaign.</li>
</ol>
<h2>Check it after the first week</h2>
<p>Compare the number of approved products in Microsoft with the number in Google. If Microsoft has far fewer, open the rejected list: the same product can pass one and fail the other. Our <a href="/microsoft-shopping-feed">Microsoft Shopping feed guide</a> covers the fields, and <a href="/blog/microsoft-shopping-overlooked">why Microsoft Shopping is worth testing</a> covers the case for it.</p>
""",
    faqs=[("Can I reuse my Google Shopping feed for Bing?", "Yes. Use Google Import in Microsoft Merchant Center to copy products from your Google account. Microsoft's fields are close to Google's, so most products carry across without changes."),
          ("Do I need to verify my website for Microsoft Shopping?", "Yes. Microsoft asks you to claim your domain before you can create a store. If you already have its UET tag on your site, that can be used to validate it."),
          ("When is a separate Microsoft feed worth it?", "When you want something different on Microsoft, such as other titles, a smaller range or separate labels. If you want the same products presented the same way, Google Import is simpler.")]),
"help/marketplace-feeds.html": dict(
    h1="Product data for marketplaces: Amazon, eBay and OnBuy",
    lede="Marketplaces sell your product for you, so their rules are stricter than an advertising channel's. Here is what they need and where Trajekt can help.",
    body="""<h2>What Trajekt does and does not do</h2>
<p>Trajekt prepares product data. It does not list products on a marketplace, bring orders back or change marketplace prices. For those jobs you need the marketplace's own tools or a listing platform. If yours can read a product file, our team can build that file as a <a href="/custom-product-feed">custom feed</a> in the layout it asks for.</p>
<h2>What to get right first</h2>
<ul>
<li><strong>Barcodes.</strong> Marketplaces use them to match you to an existing product page. Start with <a href="/help/missing-gtins">missing GTINs</a>.</li>
<li><strong>Categories.</strong> Each marketplace has its own tree, and the category decides which other details are required.</li>
<li><strong>Attributes.</strong> Size, colour, material and condition usually have fixed lists of accepted values.</li>
<li><strong>Stock.</strong> Selling something you do not have hurts your seller account, so keep a small buffer on fast lines.</li>
</ul>
<h2>Amazon, eBay and OnBuy</h2>
<p>Amazon relies on matching to its existing catalogue, so a wrong barcode puts you on the wrong product. eBay gives you more control over your own listing, and item specifics do much of the work in its filters. OnBuy is a UK marketplace that also starts from product codes. Our guide to <a href="/blog/onbuy-uk-marketplace-guide">selling on OnBuy</a> covers it in detail.</p>
""",
    faqs=[("Does Trajekt list products on Amazon or eBay?", "No. Trajekt prepares product data and does not manage marketplace listings or orders. If your listing tool reads a product file, we can build one for it as a custom feed."),
          ("Do marketplaces need GTINs?", "Usually, for branded products. They use the barcode to match your offer to the right product page. Own-brand sellers can often apply for an exemption, so check the rules of each marketplace before you list."),
          ("Can I use the same catalogue for marketplaces and adverts?", "Yes. The products come from the same source, and each feed has its own layout and rules. Marketplace files usually need more attributes than a Google feed does.")]),
"help/chatgpt-shopping-setup.html": dict(
    h1="Set up a ChatGPT Shopping feed",
    lede="ChatGPT Shopping takes a different file from Google: one line of JSON for each product, delivered to OpenAI by SFTP. Trajekt builds it and sends it for you.",
    body="""<h2>Before you start</h2>
<ul>
<li>OpenAI decides which merchants can send products. You need to be accepted, and to have the SFTP details it gives you.</li>
<li>SFTP delivery is included from the Growth plan upwards.</li>
<li>Your product descriptions should read like a helpful answer. An assistant uses them to decide what to suggest.</li>
</ul>
<h2>Create the feed</h2>
<ol class="kb-steps">
<li>In Trajekt, create a feed and choose ChatGPT as the destination.</li>
<li>Check the preview. Every product needs a title, description, price in pounds, availability, image and link, and variants should be grouped.</li>
<li>Enter the SFTP host, username and folder from OpenAI, then run the feed once by hand.</li>
<li>Confirm the file arrived, then switch on the schedule. The file keeps the same name each time, so the newest version replaces the old one.</li>
</ol>
<h2>If products do not appear</h2>
<p>Delivery only means OpenAI has the file. It does not promise that a product will be shown. Check that the run finished, that your pages load without a login, and that price and stock match the page. Then work on thin descriptions, starting with your best sellers. <a href="/help/ai-enrich-descriptions">AI-enriched descriptions</a> can help when there are hundreds to fix.</p>
<p>Every field is explained in our <a href="/chatgpt-product-feed">ChatGPT product feed guide</a>.</p>
""",
    faqs=[("Do I need OpenAI approval to use a ChatGPT Shopping feed?", "Yes. OpenAI controls who can send products. Trajekt builds the file and delivers it, and you supply the SFTP details OpenAI gives you once you are accepted."),
          ("Which plan includes SFTP delivery?", "Growth, Pro and Agency. Every paid plan is free for the first 90 days, so you can test delivery before you pay."),
          ("Can I send my Google feed to ChatGPT instead?", "Not as it is. The field names, file type and way of grouping variants are different. Trajekt builds both from the same products, so you only maintain your data once.")]),
"help/vehicle-ads-setup.html": dict(
    h1="Set up Google and Meta Vehicle Ads",
    lede="Vehicle ads use their own feed, with one entry for each vehicle on your forecourt. Trajekt builds the Google and Meta versions from the same stock.",
    body="""<h2>Before you start</h2>
<ul>
<li>A stock file or link in CSV or XML with one row for each vehicle, or a Navigator DMS connection.</li>
<li>For Google: access to vehicle ads in the UK, which you apply for, and a Merchant Center account used for nothing else.</li>
<li>For Google: a Business Profile for each site, as its store code goes in the feed.</li>
<li>For Meta: a vehicles catalogue in Commerce Manager.</li>
</ul>
<h2>Create the Google feed</h2>
<ol class="kb-steps">
<li>Create a feed, choose Google Vehicles and connect your stock.</li>
<li>Check make, model, year, price, mileage, condition, colour and images. Mileage is sent in miles.</li>
<li>Match each vehicle to its store code exactly as it appears in your Business Profile.</li>
<li>Run the feed, then add its link in Merchant Center.</li>
</ol>
<h2>Create the Meta feed</h2>
<p>Create a second feed from the same source and choose Meta Vehicles. This makes a CSV file. Add its link to your vehicles catalogue and set a daily schedule.</p>
<p>Every Meta field and the approval steps are in our guide to <a href="/meta-vehicle-ads-feed">Meta automotive inventory ads</a>. If you would rather we ran both feeds, see our <a href="/for-automotive">automotive feed management</a> service.</p>
<h2>What gets vehicles rejected</h2>
<p>A price or mileage that differs from the vehicle page is the most common problem, followed by "coming soon" photos and wrong store codes. Our <a href="/merchant-center-errors">error guides</a> cover each one, and the <a href="/google-vehicle-ads-feed">Google Vehicle Ads feed guide</a> lists every field.</p>
""",
    faqs=[("Can one stock file feed both Google and Meta?", "Yes. Create one feed for each from the same source. Both update when your stock file does, so prices and sold vehicles stay in step."),
          ("Do I need to show the VIN in the UK?", "Not if you would rather leave it out. The VIN is optional for Google vehicle ads in the UK, as long as the vehicle's ID from your feed appears on its page."),
          ("How many vehicles do I need for Google?", "Google asks for at least 10 eligible vehicles for its first review. If your stock dips in winter, apply while it is high.")]),
"help/connect-woocommerce.html": dict(
    h1="Connect your WooCommerce store",
    lede="WooCommerce connects to Trajekt with a product feed link from a feed plugin. There are no API keys to create, and Trajekt gets no access to your WordPress admin.",
    body="""<h2>1. Create a product feed in WordPress</h2>
<p>Many WooCommerce shops already have a feed plugin. If yours does not, install one such as Product Feed PRO or CTX Feed, then create a Google Shopping feed. Set it up like this:</p>
<ul>
<li>Export <strong>variations</strong>, not only parent products, so every size and colour has its own row.</li>
<li>Include the product ID, parent ID, title, description, link, full-size image, price, sale price, stock status, brand and barcode.</li>
<li>Choose XML or CSV, and set the plugin to rebuild the file every day.</li>
</ul>
<h2>2. Copy the feed link</h2>
<p>Copy the link the plugin gives you and open it in a browser. You should see your products. The Google for WooCommerce plugin sends products straight to Google and gives you no link, so you need a feed plugin even if you already use it.</p>
<h2>3. Paste it into Trajekt</h2>
<ol class="kb-steps">
<li>Create a feed and choose the <em>XML / Google</em> source. It takes CSV too.</li>
<li>Paste the link into <em>Feed URL</em>. If the file is password protected, add its username and password.</li>
<li>Map the columns. Match your barcode column to <code>gtin</code> and the parent ID to <code>item_group_id</code>.</li>
<li>Choose Google, Meta, ChatGPT or Awin, then set a schedule that runs shortly after the plugin rebuilds its file.</li>
</ol>
<h2>If Trajekt cannot read the link</h2>
<p>Open the link in a private browser window. If you are asked to sign in or see a block page, your host or a security plugin is stopping visitors. Ask your host to allow the file. You can also <a href="/help/import-from-file">upload the file</a>, although an upload does not update itself.</p>
""",
    faqs=[("Does Trajekt need access to my WordPress admin?", "No. It only reads the feed link you paste. It cannot see orders or customers, and it cannot change anything in your shop."),
          ("Why are my sizes and colours missing?", "The plugin is probably exporting parent products only. Turn on variations in the plugin, rebuild the feed, then run Trajekt again."),
          ("Why are prices out of date?", "Trajekt reads whatever is in the file. Check when the plugin last rebuilt it, then set your Trajekt schedule to run just after.")]),
"help/connect-magento-bigcommerce-prestashop.html": dict(
    h1="Connect Magento, BigCommerce or PrestaShop",
    lede="All three connect the same way: your store publishes a product feed file, and you paste its link into Trajekt. There are no API keys to create.",
    body="""<h2>Find your feed link</h2>
<h3>Magento and Adobe Commerce</h3>
<p>Use the feed made by your Google Shopping or product feed extension, or by a scheduled export your developer sets up. The address often looks like <code>https://www.mystore.co.uk/media/feeds/products.xml</code>. See the <a href="/magento-product-feed">Magento product feed</a> overview and the <a href="/magento-google-shopping">Magento Google Shopping guide</a>.</p>
<h3>BigCommerce</h3>
<p>Use a feed app from the BigCommerce App Marketplace to create a Google Shopping feed with variants included, then copy the link it gives you. See the <a href="/bigcommerce-product-feed">BigCommerce product feed</a> overview.</p>
<h3>PrestaShop</h3>
<p>Install a Google Shopping feed module from PrestaShop Addons, generate a feed with combinations included, and copy its link. See the <a href="/prestashop-product-feed">PrestaShop product feed</a> overview.</p>
<h2>Add it to Trajekt</h2>
<ol class="kb-steps">
<li>Open the link in a browser and check it lists your products.</li>
<li>In Trajekt, create a feed, choose the <em>XML / Google</em> source (it takes CSV too) and paste the link into <em>Feed URL</em>. If the file is password protected, add its username and password.</li>
<li>Map the columns: title, price, image, link and so on. Map the parent ID or parent SKU to <code>item_group_id</code> so variants group correctly.</li>
<li>Choose your outputs, such as Google Shopping, Meta or Awin, and set a schedule that runs shortly after your store rebuilds its file.</li>
</ol>
<h2>Not listed?</h2>
<p>Any platform that can publish a CSV or XML file works the same way. You can also <a href="/help/import-from-file">upload a file or use a Google Sheet</a>.</p>
""",
    faqs=[("Do I need to create API credentials?", "No. Trajekt reads the product feed file your store publishes. You only need a username and password if the file itself is protected."),
          ("Will my variants come through?", "Yes, as long as the file lists each variant on its own row with a parent ID or parent SKU. If it only lists parent products, change that setting in your extension, app or module."),
          ("My platform is not one of these. Can I still use Trajekt?", "Yes. Use any CSV or XML file, or a Google Sheet. A link works best, because Trajekt reads it again on every run.")]),
}


def apply(h, path, warn):
    p = PAGES.get(path)
    if not p:
        return h
    i, j = h.find("<h1"), h.find('<div class="kb-related"')
    if i < 0 or j < i:
        warn.append((path, "help body markers"))
        return h
    faq = "".join(f"<details><summary>{q}</summary><div class=\"a\"><p>{a}</p></div></details>" for q, a in p["faqs"])
    new = (f'<h1 style="margin-bottom:16px">{p["h1"]}</h1>\n<p class="kb-lede">{p["lede"]}</p>\n\n{p["body"]}\n'
           f'<div class="kb-faq"><h2>Common questions</h2><div class="x-faq">{faq}</div></div>\n')
    old = re.search(r"<h1[^>]*>(.*?)</h1>", h[i:j], re.S).group(1).strip()
    h = h[:i] + new + h[j:]
    if old != p["h1"]:  # the same name sits in the breadcrumb and the article schema
        for o in {old, html.unescape(old)}:
            h = h.replace(f'aria-current="page">{o}<', f'aria-current="page">{p["h1"]}<')
            h = re.sub(r'("(?:name|headline)": ?")' + re.escape(o) + '"', lambda m: m.group(1) + p["h1"] + '"', h)
    return h
