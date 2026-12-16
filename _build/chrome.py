"""Shared site chrome for the 2026 rebuild: icons, nav, footer, CTAs, managed panels.

Everything here is plain HTML strings. No emoji, no em dashes, no decorative glyphs:
icons are inline SVG line drawings that inherit currentColor.
"""

AUDIT_URL = "/feed-audit"
APP_URL = "https://app.trajekt.co.uk"
BOOKING_URL = "https://calendar.app.google/1wCfDuNrQB5SVvS88"

# ── Icons (24x24 line icons, stroke=currentColor) ─────────────────────────────
ICONS = {
    "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/>',
    "refresh": '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/><path d="M3 21v-5h5"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18z"/>',
    "pound": '<path d="M17 19H7c2-1.5 3-3.5 3-6V9a3.5 3.5 0 0 1 6.5-1.8"/><path d="M7 13h7"/>',
    "truck": '<path d="M3 6h11v10H3z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>',
    "cpu": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    "tool": '<path d="M14.5 4.5a4.5 4.5 0 0 0 5 6l-9.8 9.8a2.1 2.1 0 0 1-3-3L16.5 7.5a4.5 4.5 0 0 0-2-3z"/>',
    "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.3"/>',
    "bike": '<circle cx="5.5" cy="16" r="3.5"/><circle cx="18.5" cy="16" r="3.5"/><path d="M5.5 16 9 10h5l4.5 6"/><path d="M14 10l-1.5-3.5H10M15.5 6.5H18"/>',
    "car": '<path d="M5 16h14v-4l-2-5H7l-2 5z"/><circle cx="8" cy="16.5" r="1.6"/><circle cx="16" cy="16.5" r="1.6"/><path d="M5 12h14"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21a2 2 0 0 1 2-2h13"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "box": '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
    "sparkles": '<path d="M12 3l1.8 4.7 4.7 1.8-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M2 20h20"/>',
    "trend": '<path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "plug": '<path d="M9 2v5M15 2v5M6 7h12v4a6 6 0 0 1-12 0z"/><path d="M12 17v5"/>',
    "hash": '<path d="M5 9h14M5 15h14M10 3 8 21M16 3l-2 18"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "cart": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2 3h3l2.7 12.4a2 2 0 0 0 2 1.6h7.8a2 2 0 0 0 2-1.5L21 8H6"/>',
    "puzzle": '<path d="M10 3h4v3a2 2 0 1 0 4 0V3h3v7h-3a2 2 0 1 0 0 4h3v7h-7v-3a2 2 0 1 0-4 0v3H3v-7h3a2 2 0 1 0 0-4H3V3z"/>',
    "signal": '<path d="M5 12a7 7 0 0 1 14 0"/><path d="M8.5 12a3.5 3.5 0 0 1 7 0"/><circle cx="12" cy="12" r="1"/><path d="M12 13v8"/>',
    "image": '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 17-5-5-9 8"/>',
    "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13 7 4 4"/>',
    "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clipboard": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9z"/><path d="M9 12h6M9 16h4"/>',
    "arrowup": '<path d="M7 17 17 7M8 7h9v9"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h1M14 7h1M9 11h1M14 11h1M9 15h1M14 15h1M10 21v-3h4v3"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20a7 7 0 0 1 14 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 13.5a7 7 0 0 1 4 6.5"/>',
    "window": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/>',
    "folder": '<path d="M3 6h6l2 2h10v11H3z"/>',
    "alert": '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17v.5"/>',
    "swap": '<path d="M7 7h13l-3-3M17 17H4l3 3"/>',
    "palette": '<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10" r="1"/><circle cx="12" cy="7.5" r="1"/><circle cx="16" cy="10" r="1"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "scale": '<path d="M12 3v18M5 21h14M5 7h14M5 7l-3 7h6zM19 7l-3 7h6z"/>',
    "star": '<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.3 6.4 20.2l1.1-6.2L3 9.6l6.2-.9z"/>',
    "upload": '<path d="M12 16V4M7 9l5-5 5 5M4 20h16"/>',
    "bulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "ban": '<circle cx="12" cy="12" r="9"/><path d="m5.6 5.6 12.8 12.8"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/>',
    "tv": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="m8 3 4 3 4-3"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "store": '<path d="M4 10v10h16V10"/><path d="M3 4h18l-1 6H4z"/>',
    "bag": '<path d="M5 8h14l-1 13H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}

# emoji / glyph -> icon name
EMOJI_ICON = {
    "🔄": "refresh", "🔁": "refresh", "🌎": "globe", "🌍": "globe", "🌏": "globe", "🌐": "globe", "💰": "pound", "💷": "pound",
    "🚚": "truck", "🚉": "truck", "🤖": "cpu", "🔧": "tool", "🛠": "tool", "🔨": "tool", "🏷": "tag", "🆓": "tag",
    "🚗": "car", "🚙": "car", "🚐": "car", "🏎": "car", "🚘": "car", "📘": "book", "📚": "book", "📖": "book", "🔗": "link",
    "📦": "box", "🛋": "box", "✨": "sparkles", "🧠": "sparkles", "🆕": "sparkles", "📊": "chart", "📈": "trend",
    "🔌": "plug", "🔢": "hash", "🔍": "search", "🔎": "search", "🛒": "cart", "🧩": "puzzle", "📡": "signal",
    "🏪": "store", "🛍": "bag", "🖼": "image", "📝": "pen", "✍": "pen", "⚡": "zap", "📷": "camera", "📸": "camera",
    "🎵": "music", "📌": "pin", "📍": "pin", "📋": "clipboard", "🚀": "arrowup", "🏢": "building", "🏬": "building",
    "👤": "user", "👥": "users", "🪟": "window", "📂": "folder", "📁": "folder", "⚠": "alert", "🎨": "palette",
    "🎯": "target", "🔶": "target", "⚙": "settings", "📱": "phone", "👻": "chat", "💬": "chat", "⚖": "scale",
    "⭐": "star", "★": "star", "📤": "upload", "💡": "bulb", "🛡": "shield", "🔒": "shield", "📅": "calendar",
    "🗓": "calendar", "🚫": "ban", "🔑": "key", "📺": "tv", "✅": "check", "✓": "check", "✔": "check",
    "✗": "x", "✘": "x", "✖": "x", "✕": "x", "❌": "x", "💌": "mail", "📧": "mail", "✉": "mail", "👁": "eye",
    "⏱": "clock", "⏰": "clock", "🕐": "clock", "FLAG": "pin",
}


def icon(name, cls="ico", size=None):
    path = ICONS.get(name, ICONS["sparkles"])
    sz = f' width="{size}" height="{size}"' if size else ""
    return (f'<svg class="{cls}" viewBox="0 0 24 24"{sz} fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')


LOGO_MARK = ('<span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none">'
             '<circle cx="4.5" cy="19.5" r="1.7" fill="#ab9fff" fill-opacity=".45"/>'
             '<circle cx="9.6" cy="11.4" r="2.3" fill="#ab9fff" fill-opacity=".7"/>'
             '<circle cx="18" cy="5.8" r="3.3" fill="#6f63ff"/></svg></span>')

# ── Navigation (mega menu) ─────────────────────────────────────────────────────
NAV = [
    ("Services", [
        ("Managed feed management", "/managed-feed-management", "We build, run and optimise your feeds"),
        ("Free feed audit", AUDIT_URL, "A specialist review of your live feed"),
        ("For agencies", "/for-agencies", "White-label feed management for clients"),
        ("Custom feeds", "/custom-product-feed", "A feed for any platform, built for you"),
        ("Self-serve platform", "/how-it-works", "Run your own feeds on Trajekt"),
        ("Rules and AI", "/ai-product-feed-rules", "What the feed engine can do"),
    ]),
    ("Automotive", [
        ("Automotive feed management", "/for-automotive", "Managed vehicle feeds for UK dealers"),
        ("Meta automotive inventory ads", "/meta-vehicle-ads-feed", "Facebook and Instagram vehicle ads"),
        ("Google vehicle ads", "/google-vehicle-ads-feed", "Vehicle listings in Google Search"),
        ("Microsoft vehicle ads", "/microsoft-vehicle-ads", "Automotive ads on Bing"),
        ("DMS integrations", "/dms-vehicle-feeds", "Keyloop, MotorDesk, Tekion and more"),
        ("Motorhomes and caravans", "/advertise-motorhomes", "Leisure vehicle dealers"),
        ("Motorbike dealers", "/motorbike-dealers", "Bike stock on Meta, parts and gear on Google"),
        ("Vehicle ads guide", "/vehicle-ads-guide", "Google, Meta and Microsoft for UK dealers"),
        ("Auto Trader alternatives", "/autotrader-alternatives", "Dealer costs and options compared"),
    ]),
    ("Affiliate", [
        ("Awin product feeds", "/awin-product-feed", "Feed setup, mapping and optimisation"),
        ("Affiliate network feeds", "/affiliate-product-feeds", "Every UK affiliate network, compared"),
        ("Idealo", "/idealo-feed", "UK price comparison feed"),
        ("Kelkoo", "/kelkoo-feed", "Kelkoo offers and feed spec"),
        ("Criteo", "/criteo-product-feed", "Retargeting product feed"),
    ]),
    ("Platforms", [
        ("Shopify", "/shopify-product-feed", "Connect with Shopify in one click"),
        ("WooCommerce", "/woocommerce-product-feed", "Feeds from your WooCommerce store"),
        ("Magento and Adobe Commerce", "/magento-product-feed", "Built from your existing Magento feed"),
        ("BigCommerce", "/bigcommerce-product-feed", "Feeds from your BigCommerce store"),
        ("PrestaShop", "/prestashop-product-feed", "Feeds from your PrestaShop store"),
        ("Any other platform", "/help/import-from-file", "Start from a CSV, XML file or Google Sheet"),
        ("All integrations", "/integrations", None),
    ]),
    ("Channels", [
        ("Google Shopping", "/google-shopping-feed", None),
        ("Google Merchant Center", "/google-merchant-center", None),
        ("Meta catalogue", "/meta-shopping-feed", None),
        ("Microsoft Shopping", "/microsoft-shopping-feed", None),
        ("TikTok Shop", "/tiktok-shopping-feed", None),
        ("Pinterest", "/pinterest-product-feed", None),
        ("Amazon", "/amazon-product-feed", None),
        ("ChatGPT shopping", "/chatgpt-product-feed", None),
        ("Perplexity", "/perplexity-product-feed", None),
        ("Google AI Mode", "/google-ai-mode-feed", None),
        ("Custom feed for any platform", "/custom-product-feed", None),
        ("All integrations", "/integrations", None),
    ]),
    ("Resources", [
        ("Blog", "/blog", "Guides and analysis"),
        ("Help centre", "/help", "Setup and troubleshooting"),
        ("Merchant Center errors", "/merchant-center-errors", "Every Google issue, explained and fixed"),
        ("Meta catalogue errors", "/meta-catalogue-errors", "Product and vehicle catalogue issues"),
        ("Free tools", "/tools", "Feed checker, error decoder, GTIN and title checkers"),
        ("Glossary", "/product-feed-glossary", "Feed terms explained A to Z"),
        ("Free feed health check", "/feed-audit#check", "Score your feed in seconds"),
        ("Compare Trajekt", "/vs", "Against Feedonomics, Channable and others"),
    ]),
]


def nav_html():
    items = []
    for label, links in NAV:
        wide = " wide" if len(links) > 8 else ""
        rows = []
        for (t, h, d) in links:
            sub = f'<span class="nm-d">{d}</span>' if d else ""
            rows.append(f'<a href="{h}"><span class="nm-t">{t}</span>{sub}</a>')
        items.append(
            f'<div class="nav-item"><button class="nav-top" type="button" aria-expanded="false">{label}'
            f'<span class="chev" aria-hidden="true"></span></button>'
            f'<div class="nav-menu{wide}">{"".join(rows)}</div></div>')
    items.append('<a class="nav-top" href="/pricing">Pricing</a>')
    drawer = []
    for label, links in NAV:
        drawer.append(f'<details><summary>{label}</summary>' +
                      "".join(f'<a href="{h}">{t}</a>' for (t, h, d) in links) + '</details>')
    drawer.append('<a class="nd-solo" href="/pricing">Pricing</a>')
    drawer.append(f'<a class="nd-solo" href="{APP_URL}">Sign in</a>')
    drawer.append(f'<a class="nd-solo" href="{AUDIT_URL}">Book a free feed audit</a>')
    drawer.append(f'<a href="{APP_URL}" class="nav-cta">Start for free</a>')
    return (
        '<nav class="nav" aria-label="Main"><div class="nav-inner">'
        f'<a href="/" class="nav-logo" aria-label="Trajekt home">{LOGO_MARK}trajekt</a>'
        f'<div class="nav-links">{"".join(items)}</div>'
        f'<div class="nav-right"><a class="nav-signin" href="{APP_URL}">Sign in</a>'
        f'<a href="{APP_URL}" class="nav-cta">Start for free</a></div>'
        '<button class="nav-burger" id="nav-burger" aria-label="Open menu" aria-expanded="false" aria-controls="nav-drawer">'
        '<span></span><span></span><span></span></button>'
        '</div></nav>'
        f'<div class="nav-drawer" id="nav-drawer" role="dialog" aria-label="Mobile navigation">{"".join(drawer)}</div>'
    )


# ── Footer ─────────────────────────────────────────────────────────────────────
FOOTER_COLS = [
    ("Services", [("Managed feed management", "/managed-feed-management"), ("Free feed audit", AUDIT_URL),
                  ("For agencies", "/for-agencies"), ("Self-serve platform", "/how-it-works"),
                  ("Rules and AI", "/ai-product-feed-rules"), ("Feed optimisation", "/product-feed-optimisation"),
                  ("Pricing", "/pricing")]),
    ("Automotive", [("Automotive feed management", "/for-automotive"), ("Meta automotive inventory ads", "/meta-vehicle-ads-feed"),
                    ("Google vehicle ads", "/google-vehicle-ads-feed"), ("Microsoft vehicle ads", "/microsoft-vehicle-ads"),
                    ("DMS integrations", "/dms-vehicle-feeds"), ("Used car dealers", "/used-car-dealer-feed"),
                    ("Motorbike dealers", "/motorbike-dealers"),
                    ("Motorhomes", "/advertise-motorhomes"), ("Caravans", "/advertise-caravans"),
                    ("Campervans", "/advertise-campervans"), ("Vehicle ads guide", "/vehicle-ads-guide"),
                    ("Auto Trader alternatives", "/autotrader-alternatives")]),
    ("Affiliate and retail", [("Awin", "/awin-product-feed"), ("Affiliate networks", "/affiliate-product-feeds"), ("Google Shopping", "/google-shopping-feed"),
                              ("Meta catalogue", "/meta-shopping-feed"), ("Microsoft Shopping", "/microsoft-shopping-feed"),
                              ("TikTok Shop", "/tiktok-shopping-feed"), ("Pinterest", "/pinterest-product-feed"),
                              ("Amazon", "/amazon-product-feed"), ("eBay", "/ebay-product-feed"),
                              ("Idealo", "/idealo-feed"), ("Kelkoo", "/kelkoo-feed")]),
    ("Platforms", [("Shopify", "/shopify-product-feed"), ("WooCommerce", "/woocommerce-product-feed"),
                   ("Magento and Adobe Commerce", "/magento-product-feed"),
                   ("BigCommerce", "/bigcommerce-product-feed"), ("PrestaShop", "/prestashop-product-feed"),
                   ("All integrations", "/integrations")]),
    ("AI shopping", [("ChatGPT shopping", "/chatgpt-product-feed"), ("Perplexity", "/perplexity-product-feed"),
                     ("Google AI Mode", "/google-ai-mode-feed"), ("OpenAI Ads", "/openai-ads"),
                     ("AI feed rules", "/ai-product-feed-rules")]),
    ("Compare", [("vs Feedonomics", "/vs/feedonomics"), ("vs Channable", "/vs/channable"),
                 ("vs DataFeedWatch", "/vs/datafeedwatch"), ("vs Shoptimised", "/vs/shoptimised"),
                 ("vs ChannelAdvisor", "/vs/channeladvisor"), ("vs Feedoptimise", "/vs/feedoptimise"),
                 ("vs Simprosys", "/vs/simprosys"), ("vs FeedSEO", "/vs/feedseo")]),
    ("Company", [("About", "/about"), ("How it works", "/how-it-works"), ("Integrations", "/integrations"),
                 ("Help centre", "/help"), ("Blog", "/blog"), ("Contact", "/contact"), ("Sign in", APP_URL)]),
]


def footer_html():
    cols = "".join(
        f'<div class="footer-col"><h4>{h}</h4>' + "".join(f'<a href="{u}">{t}</a>' for t, u in links) + '</div>'
        for h, links in FOOTER_COLS)
    return (
        '<footer class="footer"><div class="footer-top">'
        '<div class="footer-brand">'
        f'<a href="/" class="footer-logo" aria-label="Trajekt home">{LOGO_MARK}trajekt</a>'
        '<p>Specialist product feed management for UK automotive, affiliate and ecommerce brands. '
        'Run by people, powered by our own feed engine.</p>'
        f'<a class="btn btn-primary" href="{AUDIT_URL}">Book a free feed audit</a>'
        '<a class="footer-mail" href="mailto:hello@trajekt.co.uk">hello@trajekt.co.uk</a>'
        '<div class="footer-social">'
        '<a href="https://www.linkedin.com/company/trajekt-feeds/" target="_blank" rel="noopener" aria-label="Trajekt on LinkedIn">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zm7 0h3.8v1.5h.05c.53-.95 1.83-1.95 3.77-1.95 4.03 0 4.78 2.53 4.78 5.82v5.63h-4v-4.99c0-1.19-.02-2.72-1.66-2.72-1.66 0-1.92 1.3-1.92 2.63v5.08h-4z"/></svg></a>'
        '<a href="https://www.facebook.com/profile.php?id=61597378510997" target="_blank" rel="noopener" aria-label="Trajekt on Facebook">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.53l.38-2.94H13.5V8.68c0-.85.24-1.43 1.46-1.43h1.56V4.62a20.9 20.9 0 0 0-2.27-.12c-2.25 0-3.79 1.37-3.79 3.89v2.17H7.92v2.94h2.54V21z"/></svg></a>'
        '</div>'
        '</div>'
        f'<div class="footer-grid">{cols}</div></div>'
        '<div class="footer-bottom"><span>&#169; 2026 Trajekt. Built in the UK for UK businesses.'
        '<span class="fb-legal">Trajekt Digital Ltd, registered in England and Wales, company number 14300040. '
        'Registered office: Crabtree Hall Business Centre, Little Holtby, Northallerton, DL7&#160;9NY.</span></span>'
        '<div class="fb-links"><a href="/privacy">Privacy</a><a href="/privacy#cookies" data-cookie-settings>Cookie settings</a><a href="/terms">Terms</a>'
        '<a href="/sitemap.xml">Sitemap</a><a href="/llms.txt">llms.txt</a></div></div></footer>'
    )


# ── Managed / bespoke panels injected on cluster pages ─────────────────────────
PANELS = {
    "auto": {
        "eyebrow": "Managed for dealers",
        "h": "Rather we ran your vehicle feeds for you?",
        "p": "Most dealers do not want another tool to learn. Our automotive desk connects your DMS, builds a compliant feed "
             "for every channel you advertise on, and watches it every day so stock, prices and images stay right.",
        "items": [
            ("plug", "DMS connected for you", "Keyloop, MotorDesk, Tekion, DragonDMS and more, or a direct stock file."),
            ("shield", "Kept approved", "We monitor disapprovals and fix them before they cost you leads."),
            ("car", "Built for vehicles", "Mileage, registration year, VAT-inclusive pricing and image order handled properly."),
            ("chart", "Reported in plain English", "What is live, what changed and what we fixed, every week."),
        ],
    },
    "awin": {
        "eyebrow": "Managed for affiliate brands",
        "h": "Want your Awin feed handled end to end?",
        "p": "Awin feeds fail quietly: a column maps wrong, prices drift from the site, stock goes stale and publishers stop "
             "promoting you. We set the feed up, map every column with you once, and keep it accurate every day.",
        "items": [
            ("swap", "Mapped and verified", "Every Awin column mapped and checked against your live site."),
            ("refresh", "Accurate every day", "Prices, sale prices, stock and deep links refreshed on schedule."),
            ("tag", "Publisher-ready data", "Clean titles, brands, categories and images publishers can use."),
            ("layers", "Every other channel too", "The same product data powers Google, Meta and AI shopping feeds."),
        ],
    },
    "managed": {
        "eyebrow": "Done for you",
        "h": "Prefer a specialist to run your feeds?",
        "p": "Trajekt is a feed platform and a managed service. If you would rather not run feeds yourself, our team builds, "
             "monitors and optimises them for you on the same engine, with a named specialist you can talk to.",
        "items": [
            ("clipboard", "Audit first", "We review your current feed and show you what is costing you."),
            ("settings", "Built and connected", "Your catalogue connected, rules written, every channel set up."),
            ("eye", "Watched daily", "Disapprovals and data drift caught and fixed, not just reported."),
            ("trend", "Optimised weekly", "Titles, attributes and labels improved where it moves results."),
        ],
    },
}


def panel_html(kind, page):
    p = PANELS[kind]
    items = "".join(
        f'<div class="mp-item">{icon(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in p["items"])
    ref = page.replace(".html", "")
    return (
        f'<section class="managed-panel" data-panel="{kind}"><div class="container">'
        f'<div class="mp-head"><span class="eyebrow">{p["eyebrow"]}</span><h2>{p["h"]}</h2><p>{p["p"]}</p></div>'
        f'<div class="mp-grid">{items}</div>'
        f'<div class="mp-cta"><a class="btn btn-primary btn-lg" href="{AUDIT_URL}?ref={ref}" data-cta="audit">Book a free feed audit</a>'
        '<a class="btn btn-outline btn-lg" href="/managed-feed-management">How the managed service works</a></div>'
        '</div></section>'
    )
