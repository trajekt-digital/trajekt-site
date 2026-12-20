"""Unique, sourced facts for each dealer-system (DMS) page.

The 20 DMS pages share one template, so on their own they read as near-duplicates.
Each page gets a section built from _build/data/dms-facts.json (researched Dec 2026,
sources in that file): who makes the system, who it is for, what it already sends
out, whether it already has a Google or Meta vehicle feed, and where Trajekt fits.
Plus one FAQ that only makes sense for that system. Nothing here is a claim we
could not source; where the research found nothing, the copy says so.
"""
import html
import re

import dms_detail
import structured

E = html.escape

# path: (vendor, based, built_for, markets, sends, fit, faq_q, faq_a)
DMS = {
"motordesk-vehicle-feed.html": (
 "Chief Mechanic Limited, trading as MotorDesk", "United Kingdom",
 "Used, independent, franchised, van, motorcycle, motorhome and caravan dealers", "UK and Ireland",
 "AutoTrader through AutoTrader Connect, CarGurus, AA Cars, Car &amp; Classic, carwow and the Cazoo marketplaces, plus a Google Vehicle Ads feed URL, a Facebook Auto feed for a Meta vehicles catalogue, TikTok Auto Inventory, an XML feed and a REST API with webhooks.",
 "MotorDesk already gives you Google and Meta feed URLs. What it leaves to you is everything after that: the Merchant Center account, the vehicle ads application, the campaigns and fixing what Google or Meta rejects. That is the part we run. We use MotorDesk's feed or API as the source and handle titles, exclusions, margin labels and disapprovals, so nothing changes in how you use MotorDesk.",
 "MotorDesk already has a Google Vehicle Ads feed. Why would I need Trajekt?",
 "MotorDesk's feed gets your stock into Merchant Center, but its own help pages leave Google account setup and campaign management to the dealer. We take that feed as the source, then run the optimisation, disapproval fixes and campaign structure for Google and Meta together."),
"vehiso-vehicle-feed.html": (
 "Vehiso Ltd (launched 2022)", "United Kingdom",
 "Independent car, van and motorbike dealers, from single sites to multi-site groups", "UK",
 "Auto Trader through Auto Trader Connect, CarGurus, PistonHeads, Motors, eBay Motors, Cazoo and Gumtree, a daily AA Cars file, a Google vehicle ads feed URL, a Meta vehicle catalogue feed and a JSON REST API with webhooks.",
 "Vehiso includes Google and Meta vehicle feeds on its paid plans. You still need your own Merchant Center account, the vehicle ads application, Performance Max campaigns and someone to deal with rejections. We use Vehiso's feed or API as the source and manage that layer for you.",
 "Vehiso already includes Google and Meta feeds. What does Trajekt add?",
 "Vehiso gives you the feeds. The Merchant Center account, the vehicle ads application, Performance Max setup and ongoing disapproval fixes are yours to run. We take Vehiso's feed as the source and manage the rest: titles, exclusions, margin labels, and keeping Google and Meta approved."),
"autopromotor-vehicle-feed.html": (
 "Spidersnet", "United Kingdom",
 "Independent dealers, including motorhome stock", "UK",
 "eBay Motors, Auto Trader, BuyaCar, Spidersnet dealer websites and social posting. Spidersnet also runs Google Vehicle Ads for Autopromotor dealers as a managed service.",
 "If Spidersnet already runs Google Vehicle Ads for you, Google may be covered. We could not find a current Meta vehicle catalogue feed from Autopromotor, so Meta Automotive Inventory Ads is the usual gap we fill. We also run Google for dealers who want the feed and campaigns in accounts they own.",
 "Spidersnet already offers Google Vehicle Ads for Autopromotor. Do I need you?",
 "For Google alone, perhaps not: Spidersnet runs it as a managed service. We found no current Meta vehicle catalogue feed from Autopromotor, so Meta Automotive Inventory Ads is where we usually help. We can run Google too if you would rather own the feed and campaigns."),
"clickdms-vehicle-feed.html": (
 "Click Dealer Ltd", "United Kingdom",
 "Used car dealers, from small independents to growing groups", "UK",
 "Auto Trader, eBay Motors, CarGurus and other portals, the dealer's Click Dealer website, and Sage or Xero accounts. Click Dealer sells Google Vehicle Ads as a separate managed product.",
 "Click Dealer offers Google Vehicle Ads as its own product. We found no Meta vehicle catalogue feed from ClickDMS, so Meta Automotive Inventory Ads is the common gap. We also work with dealers who want Google and Meta run from one feed, in their own accounts.",
 "Click Dealer sells Google Vehicle Ads. Where does Trajekt fit?",
 "Click Dealer offers Google Vehicle Ads as a separate managed product. We found no Meta vehicle catalogue feed from ClickDMS, so Meta Automotive Inventory Ads is the usual gap. We can also run both channels from one feed in accounts you own."),
"dragondms-vehicle-feed.html": (
 "Dragon2000 Ltd", "United Kingdom",
 "Independent and franchised car dealers, plus van, motorhome, motorcycle and classic car dealers (the vendor says over 1,000 UK dealers and service centres)", "UK",
 "Auto Trader Connect, AA Cars, CarGurus, carwow, eBay Motors, Exchange &amp; Mart, PistonHeads and Used Cars NI, plus Sage accounts. Dragon2000 offers Google Vehicle Ads for dealers on Dragon2000-built websites.",
 "Dragon2000's Google Vehicle Ads offer is tied to its own websites. If your website comes from another provider, or you want Meta Automotive Inventory Ads as well, we build both from your DragonDMS stock.",
 "Dragon2000 offers Google Vehicle Ads. Does that cover me?",
 "Dragon2000 says its Google Vehicle Ads is for dealers on Dragon2000-built websites. If your site comes from someone else, or you also want Meta Automotive Inventory Ads, we build both feeds from your DragonDMS stock."),
"mydealershipview-vehicle-feed.html": (
 "MYTRADEVIEW LTD, trading as MyDealershipView", "United Kingdom",
 "Independent UK used car dealers, from home-based starters to prestige specialists", "UK",
 "AutoTrader through AutoTrader Connect, CarGurus, PistonHeads, Motors and AA Cars, free MYDV listing pages, dealer websites, and a paid social posting add-on. It also lists a managed Google Vehicle Ads and PPC add-on.",
 "MyDealershipView's social add-on posts stock as organic posts, which is not the same as Meta Automotive Inventory Ads. We build the Meta vehicle catalogue feed from your MYDV stock, and Google too if you want one specialist for both.",
 "MyDealershipView has a Google Vehicle Ads add-on. What about Meta?",
 "We found no Meta vehicle catalogue feed in MyDealershipView. Its social add-on posts stock as organic posts, which is different from Meta Automotive Inventory Ads. We build the Meta catalogue feed from your MYDV stock."),
"cardealer5-vehicle-feed.html": (
 "Car Dealer 5 Limited", "United Kingdom",
 "Independent UK used car dealers (the vendor says over 2,300 dealers)", "UK",
 "Stock in from Auto Trader, DealerKit and MotorDesk; adverts out to eBay Motors, AA Cars, CarGurus, AutoTrader, PistonHeads, Motors, Gumtree and others. Google Vehicle Ads runs through its partner Auto.Social.",
 "Car Dealer 5 is mainly a website platform with a DMS module, and it routes Google Vehicle Ads through a partner. We found no Meta vehicle catalogue feed, so we build Meta Automotive Inventory Ads from the same stock, and Google as well if you want both managed together.",
 "Car Dealer 5 works with Auto.Social for Google Vehicle Ads. Can you do Meta?",
 "Yes. Car Dealer 5 routes Google Vehicle Ads through its partner Auto.Social. We build Meta Automotive Inventory Ads from the same stock, and can run Google too if you want both channels managed together."),
"dealerkit-vehicle-feed.html": (
 "DealerKit", "United Kingdom",
 "Car dealerships; the vendor describes it as made by dealers, for dealers", "UK",
 "Stock synced to the main UK portals (Auto Trader, CarGurus, Motors and eBay appear as partners), a website stock feed supported by Car Dealer 5, and Xero or Sage accounts.",
 "We found no published Google or Meta vehicle feed from DealerKit. That is the gap we fill: we take the stock DealerKit already sends out and turn it into Google Vehicle Ads and Meta Automotive Inventory Ads feeds.",
 "Does DealerKit have its own Google or Meta vehicle feed?",
 "Not that we could find published. DealerKit syncs stock to the main UK portals and to Car Dealer 5 websites. We take that stock and build Google Vehicle Ads and Meta Automotive Inventory Ads feeds from it."),
"gemini-evolution-vehicle-feed.html": (
 "Gemini Computer Systems Ltd, trading as Gemini Systems", "Lincoln, United Kingdom",
 "Franchised and independent dealers, from single sites to multi-franchise groups (the vendor says over 600 dealership sites)", "UK",
 "Auto Trader, Autoweb and CarGurus, the Dealer Internet and DealerWeb website platforms, more than 100 manufacturer interfaces and an open API that the vendor says connects 35+ partners.",
 "We found no Google or Meta vehicle ads feed from Evolution. Its stock already leaves through portal and website integrations or the open API, and we build the Google and Meta feeds from whichever source is cleanest.",
 "How do you get stock out of Gemini Evolution?",
 "Usually through what already leaves it: a portal or website feed, or Gemini's open API. We take whichever is cleanest and build the Google and Meta vehicle feeds from it."),
"keyloop-vehicle-feed.html": (
 "Keyloop (registered office Reading)", "United Kingdom, trading worldwide",
 "Franchised retail groups and vehicle manufacturers (the vendor says 25,000+ retailers and 90 OEMs)", "Global",
 "Autoline, Drive and the Fusion platform, whose Vehicle Hub keeps Autotrader adverts in sync and pushes stock to the retailer's ecommerce site, plus an open API partner programme.",
 "Keyloop sells managed advertising, but we found no published Google Vehicle Ads or Meta vehicle catalogue feed from its DMS. We build those feeds from your Vehicle Hub or website stock and keep them approved, alongside whoever runs your campaigns.",
 "Keyloop offers marketing services. Why use a feed specialist?",
 "Keyloop sells managed advertising, but we found no published Google Vehicle Ads or Meta vehicle feed from its DMS. We build those feeds from your stock and keep them approved, working alongside whoever runs your campaigns."),
"reynolds-power-vehicle-feed.html": (
 "Reynolds and Reynolds Limited (US parent)", "Birmingham, United Kingdom",
 "Franchise and independent dealers, commercial vehicle operators and motorcycle retailers", "UK, US and Europe",
 "Autotrader, ATG and AutoWeb Design websites, CitNOW video and Qube integration are listed partners, with certified manufacturer interfaces including Ford and DAF.",
 "We found no published Google or Meta vehicle feed from POWER. Stock usually reaches the web through Autotrader or the dealer website, and we build the Google and Meta feeds from that source.",
 "Does Reynolds POWER produce a Google Vehicle Ads feed?",
 "We found no published vehicle ads feed from POWER. Stock usually reaches the web through Autotrader or the dealer website, and we build the Google and Meta feeds from that."),
"tekion-vehicle-feed.html": (
 "Tekion Corp", "California, US, with UK customers since 2025",
 "Franchised dealer groups", "North America and the UK",
 "Its Automotive Retail Cloud covers sales, service, parts and accounting, with third-party connections through Automotive Partner Cloud. Its UK partner list is not yet published.",
 "Tekion's UK rollout began in 2025, so most UK dealers' stock still reaches the web through their website provider or Auto Trader. We build Google and Meta vehicle feeds from whichever source is cleanest, in UK format.",
 "Tekion is new to the UK. Can you work with it?",
 "Yes. Tekion's first UK partnership was announced in 2025 and its UK integrations are still few, so stock usually reaches the web through the dealer website or Auto Trader. We build Google and Meta vehicle feeds from that, in miles and GBP."),
"titan-dms-vehicle-feed.html": (
 "Titan Dealer Management Solutions", "Australia, with a UK office in Warwick",
 "Car, agricultural, construction equipment, motorcycle and truck dealers", "Australia, New Zealand, UK and others",
 "Open APIs (the vendor says over 150 endpoints), partner integrations that are mostly Australian, and Power BI.",
 "Titan's listed integrations are mostly Australian, so UK portals and ad channels are not built in. Its open API or your website stock is enough for us to build UK-format Google and Meta vehicle feeds.",
 "Titan's integrations are mostly Australian. Is that a problem for UK vehicle ads?",
 "No. Titan's open API or your website stock is enough. We build UK-format Google and Meta vehicle feeds from it, in miles and GBP."),
"incadea-vehicle-feed.html": (
 "incadea GmbH, part of Volaris Group (Constellation Software)", "Munich, Germany",
 "Dealerships, importers and commercial vehicle businesses (the vendor says 4,000+ dealerships in more than 100 markets)", "Global",
 "Interfaces to 60+ OEM brands, an Open CRM Interface, an Open Accounting Interface and an API-first automotive cloud.",
 "We found no UK vehicle ads feed from incadea. Stock usually reaches UK ad channels through the dealer website or a portal, and we build the Google and Meta feeds from that or from incadea's interfaces.",
 "Does incadea have a UK vehicle ads feed?",
 "Not one we could find. incadea is built around OEM and importer networks, and stock usually reaches UK ad channels through the dealer website or a portal. We take that stock and build the Google and Meta vehicle feeds."),
"navigator-feed.html": (
 "Dealer Management Services Ltd, trading as DMS Navigator", "Sheffield, United Kingdom",
 "Independent, motorhome and leisure, and franchised dealers", "UK",
 "Two-way Auto Trader Connect sync, a vehicle stock list web service returned as XML or JSON with an API key, and a free API used by website providers including 67 Degrees, Gforces, Starkwood Media, Blueskies and AutoWeb.",
 "We found no Google or Meta vehicle feed from Navigator itself. Its stock list web service is the clean source: we read it and build the Google and Meta feeds, with no website in between.",
 "How does Trajekt read Navigator stock?",
 "Navigator publishes a vehicle stock list web service, returned as XML or JSON with an API key, which website providers already use. We read the same service, within Navigator's guidance of no more than hourly refreshes, and build the Google and Meta feeds from it."),
"automanager-vehicle-feed.html": (
 "AutoManager", "Canoga Park, California, US",
 "US used car and buy-here-pay-here dealers", "US",
 "Inventory exports to US partners, Facebook Marketplace posting, Craigslist, eBay Motors, and integrations with US services such as Dealertrack, RouteOne and Kelley Blue Book.",
 "AutoManager is a US product, and we found no UK presence. If you advertise UK stock from it, its inventory export is enough for us to build UK-format Google and Meta vehicle feeds.",
 "Is AutoManager used in the UK?",
 "We found no UK presence: AutoManager is built in California for US used car and buy-here-pay-here dealers, with US integrations. If your stock is in AutoManager and you advertise in the UK, we can work from its inventory export."),
"dealercenter-vehicle-feed.html": (
 "Nowcom Corporation", "United States",
 "US independent used car and buy-here-pay-here dealers (the vendor says 20,000+ dealerships)", "US",
 "Inventory to 30+ US marketing sites such as Facebook Marketplace, OfferUp and CarGurus, Craigslist posting, Facebook inventory and dealer website sync.",
 "DealerCenter is a US system: its sign-up covers US states and its data sources are American. For UK vehicle ads we build Google and Meta feeds from your stock in UK format.",
 "Does DealerCenter work for UK dealers?",
 "DealerCenter is built for the US: its sign-up covers US states and its valuation and credit sources are American. For UK Google and Meta vehicle ads we build the feeds from your stock in UK format."),
"goxee-vehicle-feed.html": (
 "Goxee Dealer Corp", "California, US",
 "Independent and franchise dealerships and dealer groups", "US and Canada",
 "148 listing integrations including CarGurus and Cars.com, Craigslist and Facebook Marketplace posting, a Facebook connection that syncs inventory for Facebook ads, FTPS and SFTP import, and spreadsheet export.",
 "Goxee is a North American product priced in US dollars. For UK Google Vehicle Ads and Meta Automotive Inventory Ads we build the feeds in UK format from Goxee's spreadsheet export.",
 "Goxee syncs inventory for Facebook ads. Do I still need a Meta feed?",
 "Goxee's Facebook connection is built for US and Canadian dealers. For UK Meta Automotive Inventory Ads and Google Vehicle Ads we build the feeds in UK format from Goxee's inventory export."),
"autologica-vehicle-feed.html": (
 "Autologica S.A., trading as Autologica Global", "Rosario, Argentina",
 "Medium and large multi-brand dealers, including trucks, motorcycles and agricultural equipment", "15 countries, mainly Latin America",
 "APIs and an integrations centre with 50+ integrations, OEM interfaces and third-party CRM connections.",
 "We found no UK presence for Autologica Sky. Its APIs can still supply stock data, which we turn into UK-format Google and Meta vehicle feeds.",
 "Is Autologica Sky used in the UK?",
 "We found no UK presence; Autologica's markets are mainly Latin America. Its APIs can still supply stock data, which we turn into Google and Meta vehicle feeds."),
"autox-vehicle-feed.html": (
 "IntelliSoft", "United Arab Emirates",
 "OEMs, distributors, dealer groups and fleet operators on SAP", "UAE and Oman",
 "An SAP S/4HANA based ERP and DMS with API access and its own showroom and pre-owned marketplace portals.",
 "We found no UK installations or Google and Meta vehicle feeds for autoX. Its APIs give us the stock, and we build the UK-format vehicle feeds from that.",
 "Does autoX connect to UK ad channels?",
 "Not that we could find: autoX's published projects are in the UAE and Oman, and it lists no UK portals. Its SAP based APIs can supply the stock, which we turn into Google and Meta vehicle feeds."),
}

# Step 1 of "How it works", per system: where the stock actually comes from.
SOURCE = {
    "motordesk-vehicle-feed.html": "We read MotorDesk's XML feed or REST API, or the Google feed URL it already produces.",
    "vehiso-vehicle-feed.html": "We read Vehiso's JSON REST API, or the Google feed URL it already produces.",
    "autopromotor-vehicle-feed.html": "We read your Autopromotor stock from the feed behind your Spidersnet website and portal adverts.",
    "clickdms-vehicle-feed.html": "We read your ClickDMS stock from the feed it already sends to your website and the portals.",
    "dragondms-vehicle-feed.html": "We read your DragonDMS stock book from the feed it already sends to your website and advertisers.",
    "mydealershipview-vehicle-feed.html": "We read your MYDV stock from a data export or the feed behind your dealer website.",
    "cardealer5-vehicle-feed.html": "We read your stock from the Car Dealer 5 website feed, or from Auto Trader if that is where it starts.",
    "dealerkit-vehicle-feed.html": "We read your DealerKit stock from the feed it already sends to the portals and your website.",
    "gemini-evolution-vehicle-feed.html": "We read your Evolution stock through Gemini's open API, or a website or portal feed.",
    "keyloop-vehicle-feed.html": "We read your stock from Keyloop's Vehicle Hub, its open API, or your website feed.",
    "reynolds-power-vehicle-feed.html": "We read your POWER stock from your website provider's feed or your Autotrader stock.",
    "tekion-vehicle-feed.html": "We read your Tekion stock from your website provider's feed or from Auto Trader.",
    "titan-dms-vehicle-feed.html": "We read your stock through Titan's open API or your website feed.",
    "incadea-vehicle-feed.html": "We read your stock from incadea's open interfaces or your website feed.",
    "automanager-vehicle-feed.html": "We read AutoManager's inventory export or your website feed.",
    "dealercenter-vehicle-feed.html": "We read DealerCenter's inventory export or your website feed.",
    "goxee-vehicle-feed.html": "We read the spreadsheet export from Goxee's Inventory Manager.",
    "autologica-vehicle-feed.html": "We read your stock from Autologica's APIs or your website feed.",
    "autox-vehicle-feed.html": "We read your stock from autoX's SAP based APIs or a stock file.",
}

# Step 2: what changes once the feed is live, per system.
LIVE = {
    "motordesk-vehicle-feed.html": "MotorDesk updates non-AutoTrader channels every 30 minutes to daily; we check each refresh, fix rejections and keep Google and Meta in step.",
    "vehiso-vehicle-feed.html": "Vehiso holds back vehicles Google would reject; we fix the reason so they go live instead of sitting out.",
    "autopromotor-vehicle-feed.html": "Meta gets the same stock as your Spidersnet Google feed, so both channels show the same cars at the same prices.",
    "clickdms-vehicle-feed.html": "Your Meta catalogue mirrors the stock ClickDMS sends to the portals, with sold cars removed on each refresh.",
    "dragondms-vehicle-feed.html": "Stock entered once in the DragonDMS stock book flows through to Google and Meta, with sold units dropped on each refresh.",
    "mydealershipview-vehicle-feed.html": "Every MYDV vehicle with photos, price and mileage lands in Meta and Google, and leaves when it sells.",
    "cardealer5-vehicle-feed.html": "Your Car Dealer 5 website and your vehicle ads show the same stock, refreshed together.",
    "dealerkit-vehicle-feed.html": "The stock you already manage in DealerKit feeds Google and Meta too, with sold cars removed automatically.",
    "gemini-evolution-vehicle-feed.html": "Multi-site groups get each vehicle mapped to the right branch store_code, so ads point to the right forecourt.",
    "keyloop-vehicle-feed.html": "Reserved or under-offer vehicles can stay out of ads, matching how Vehicle Hub treats Autotrader adverts.",
    "reynolds-power-vehicle-feed.html": "Franchise and used stock can be split into separate campaigns with custom labels.",
    "tekion-vehicle-feed.html": "As Tekion's UK integrations grow, we switch the source without touching your campaigns.",
    "titan-dms-vehicle-feed.html": "Car stock goes to vehicle ads; agricultural and plant stock can be filtered out or sent elsewhere.",
    "incadea-vehicle-feed.html": "Each franchise and site is mapped to its own store_code, so group stock shows at the right location.",
    "navigator-feed.html": "Motorhome and caravan stock gets the leisure fields buyers filter on, such as berths and layout, where your data has them.",
    "automanager-vehicle-feed.html": "US fields such as miles and dollar pricing are converted to UK format before anything is submitted.",
    "dealercenter-vehicle-feed.html": "US fields are converted to UK format, and US-only destinations are left out.",
    "goxee-vehicle-feed.html": "Each export is converted to UK format and checked before it reaches Google or Meta.",
    "autologica-vehicle-feed.html": "Non-car stock such as trucks or agricultural machines can be filtered out of vehicle ads.",
    "autox-vehicle-feed.html": "Vehicle and equipment stock from your SAP data is separated so only road vehicles reach vehicle ads.",
}
META_A = {
    "motordesk-vehicle-feed.html": "MotorDesk already produces a Facebook Auto feed for a Meta vehicles catalogue. We manage that catalogue: fixing rejections, adding labels and keeping it matched to your Google feed.",
    "vehiso-vehicle-feed.html": "Vehiso already produces a Meta vehicle catalogue feed. We manage the catalogue and the ads side, and keep it matched to your Google feed.",
    "goxee-vehicle-feed.html": "Goxee's Facebook option is built for US and Canadian dealers. We build a UK Meta Automotive Inventory Ads catalogue from the same stock.",
    "dealercenter-vehicle-feed.html": "DealerCenter's Facebook inventory option is built for US dealers. We build a UK Meta Automotive Inventory Ads catalogue from the same stock.",
}

# A second system-specific question for the pages whose unique content is thinnest.
FAQ2 = {
    "autologica-vehicle-feed.html": ("Can you handle multi-brand, multi-site Autologica stock?", "Yes. Each vehicle is mapped to its branch's store_code, and brands can be split into separate campaigns with custom labels, so a multi-franchise network's stock shows at the right location."),
    "autox-vehicle-feed.html": ("What if autoX holds vehicles and equipment together?", "We filter by type so only road vehicles reach Google and Meta vehicle ads. Equipment can go to a standard Shopping feed or be left out entirely."),
    "automanager-vehicle-feed.html": ("Can I advertise AutoManager stock in the UK without changing systems?", "Yes. AutoManager stays as it is. We read its export on a schedule and handle the UK conversion: miles, pounds and Google's UK vehicle attributes."),
    "titan-dms-vehicle-feed.html": ("Can you read stock straight from Titan's API?", "Yes. Titan publishes open APIs, which the vendor says cover over 150 endpoints. We read stock from them on a schedule, so nothing is exported by hand."),
    "reynolds-power-vehicle-feed.html": ("Can franchise groups on POWER split new and used stock?", "Yes. Franchise and used vehicles can carry different custom labels, so Google and Meta campaigns bid on them separately, and each site keeps its own store_code for location matching."),
    "incadea-vehicle-feed.html": ("Can multi-franchise incadea groups run one vehicle feed?", "Yes. One feed can carry every franchise and site, with each vehicle mapped to its own location and brand labels for separate campaigns, so a group runs Google and Meta from a single source."),
    "dealerkit-vehicle-feed.html": ("Can DealerKit stock reach Google and Meta at the same time?", "Yes. The same DealerKit stock builds both feeds, so a car added, repriced or sold changes in both channels on the next refresh, with no second system to update."),
    "dealercenter-vehicle-feed.html": ("Can I keep DealerCenter and still run UK vehicle ads?", "Yes. DealerCenter stays as it is. We read its inventory export on a schedule and convert it to UK format before it reaches Google or Meta."),
    "goxee-vehicle-feed.html": ("Does Goxee's FTPS or SFTP import help?", "That route brings stock into Goxee. For UK vehicle ads we work the other way, reading Goxee's inventory export and converting it to UK format for Google and Meta."),
}

# Stale or unsourced claims in the legacy copy, corrected from the research.
TEXT_FIX = {
    "incadea-vehicle-feed.html": [("used across international franchised groups under Cox Automotive", "used by dealer groups and importers in over 100 markets")],
    "navigator-feed.html": [("It exports a vehicle stock list report as XML.", "It publishes a vehicle stock list web service that returns XML or JSON.")],
    "titan-dms-vehicle-feed.html": [("open APIs, 170+ standard reports and Power BI dashboards", "open APIs and Power BI dashboards")],
}


def section(path):
    d = DMS[path]
    vendor, based, built_for, markets, sends, fit, _, _ = d
    rows = [("Made by", vendor), ("Based in", based), ("Built for", built_for), ("Markets", markets),
            ("Own Google vehicle feed", GV.get(path, "None found")), ("Own Meta vehicle feed", MV.get(path, "None found"))]
    dl = "".join(f'<div class="dline"><span>{E(k)}</span><span class="v">{E(v)}</span></div>' for k, v in rows)
    return (f'<section class="section x-dms"><div class="container"><div class="x-dms-grid">'
            f'<div><p class="section-label">At a glance</p><h2 class="section-title">{{NAME}}: what it is and what it already sends</h2>'
            f'<p><strong>What it does today.</strong> {sends}</p><h3>Where Trajekt fits</h3><p>{E(fit)}</p>'
            f'<p class="x-dms-src">Researched from the vendor\'s own pages and UK trade press, December 2026. Tell us if anything has changed.</p></div>'
            f'<div class="x-vis">{dl}</div></div></div></section>')


GV = {
    "motordesk-vehicle-feed.html": "Yes, feed URL", "vehiso-vehicle-feed.html": "Yes, feed URL",
    "autopromotor-vehicle-feed.html": "Managed by Spidersnet", "clickdms-vehicle-feed.html": "Sold separately",
    "dragondms-vehicle-feed.html": "Dragon2000 websites only", "mydealershipview-vehicle-feed.html": "Managed add-on",
    "cardealer5-vehicle-feed.html": "Via Auto.Social",
}
MV = {
    "motordesk-vehicle-feed.html": "Yes, feed URL", "vehiso-vehicle-feed.html": "Yes, feed URL",
    "goxee-vehicle-feed.html": "US and Canada only", "dealercenter-vehicle-feed.html": "US only",
}


def apply(h, path):
    if path not in DMS:
        return h
    for a, b in TEXT_FIX.get(path, []):
        h = h.replace(a, b)
    if path in SOURCE:
        h = re.sub(r"(<h3>Connect your stock</h3>\s*<p>).*?(</p>)", lambda m: m.group(1) + E(SOURCE[path]) + m.group(2), h, count=1, flags=re.S)
    # the "bespoke feed" FAQ repeats the feature card above it on every DMS page
    h = re.sub(r'<div class="faq-item"><button class="faq-q">What if my feed is bespoke or non-standard\?</button><div class="faq-a">.*?</div></div>\s*', "", h, count=1, flags=re.S)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S)
    title = re.sub(r"<[^>]+>", "", m.group(1)) if m else ""
    name = re.split(r"\s+to\s+|\s+\(|:|\s+DMS Vehicle", html.unescape(title))[0].strip() or path
    sec = section(path).replace("{NAME}", E(name))
    # The generic "Why X dealers" card grid repeats near-word-for-word across all 20 pages (the hub
    # /dms-vehicle-feeds carries those points). Replace it with this system's own facts.
    why = re.search(r'<section class="section section-alt">\s*<div class="container">\s*<p class="section-label">Why [^<]*</p>.*?</section>\s*', h, re.S)
    if why:
        h = h[:why.start()] + sec + "\n" + h[why.end():]
    else:
        i = h.find('<p class="section-label">How it works</p>')
        j = h.rfind("<section", 0, i) if i > 0 else -1
        if j < 0:
            j = h.find('<div class="faq-list"')
            j = h.rfind("<section", 0, j) if j > 0 else h.find("<footer")
        h = h[:j] + sec + "\n" + h[j:]
    # Steps 2 to 4 are the same process on every system page; the hub explains it once.
    h = re.sub(r'(<div class="step-item"><div class="step-num">Step 1</div>.*?</div>)\s*<div class="step-item"><div class="step-num">Step 2</div>.*?Step 4</div>.*?</p></div>',
               lambda m: m.group(1) + '<div class="step-item"><div class="step-num">Step 2</div><h3>Built, checked and kept live</h3><p>'
               + E(LIVE.get(path, "We shape it to Google's and Meta's vehicle specs, then keep it current as stock sells.")) + ' The full process is on the <a href="/dms-vehicle-feeds">DMS feeds hub</a>.</p></div>',
               h, count=1, flags=re.S)
    # Answers that should depend on what this system already does
    name_ = E(DMS[path][0].split(",")[0])
    h = re.sub(r'(<button class="faq-q">Does it do Meta as well\?</button><div class="faq-a">).*?(</div>)',
               lambda m: m.group(1) + E(META_A.get(path, "Yes. We found no Meta vehicle catalogue feed from this system, so we build one from the same stock and run it alongside Google.")) + m.group(2), h, count=1, flags=re.S)
    h = re.sub(r'<div class="faq-item"><button class="faq-q">Where do I start\?</button><div class="faq-a">.*?</div></div>\s*', "", h, count=1, flags=re.S)
    # 20 Dec 2026: system-specific stock routes and feed advice (dms_detail.py), placed before the FAQ. The two
    # answers that were word for word the same on every system page come off: the hub answers them once.
    more = dms_detail.section(path)
    if more:
        for q in (r"Is it UK-ready\?", r"Can you get my [^<]*\?"):
            h = re.sub(r'<div class="faq-item"><button class="faq-q">' + q + r'</button><div class="faq-a">.*?</div></div>\s*', "", h, count=1, flags=re.S)
        i = h.find('<div class="faq-list"')
        i = h.rfind("<section", 0, i) if i > 0 else h.find("<footer")
        h = h[:i] + more + h[i:]
    # one system-specific FAQ, in the page's own FAQ markup
    h = structured.append_faq(h, [(DMS[path][6], DMS[path][7])] + ([FAQ2[path]] if path in FAQ2 else []))
    return h
