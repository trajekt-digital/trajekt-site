"""Post-build pass: in-body "related reading" links, so every page gets links in from its cluster.

Runs after all pages are written (it needs every page's title). It:
  - appends cluster links to existing .related-links boxes,
  - adds a related box to blog posts and other pages without one,
  - rotates DMS siblings so each DMS page is linked from four others,
  - weights blog suggestions towards posts with few inbound links.
Anchors are the target page's own title (before ":" or "|"), so they are always descriptive.
"""
import html
import re
from collections import Counter

E = html.escape
STOP = set("a an and are as at be by for from how in into is it its of on or the to vs what when which why with your you our we uk feed feeds product products guide complete trajekt".split())

EXTRA = {
    "google-shopping-feed.html": ["/shopify-google-shopping", "/woocommerce-google-shopping", "/magento-google-shopping",
                                  "/bigcommerce-google-shopping", "/prestashop-google-shopping", "/blog/demand-gen-product-feed-guide",
                                  "/product-feed-glossary"],
    "shopify-product-feed.html": ["/shopify-google-shopping", "/blog/shopify-to-chatgpt-end-to-end"],
    "woocommerce-product-feed.html": ["/woocommerce-google-shopping"],
    "magento-product-feed.html": ["/magento-google-shopping", "/blog/magento-product-feed-pitfalls"],
    "bigcommerce-product-feed.html": ["/bigcommerce-google-shopping", "/blog/bigcommerce-feed-management"],
    "prestashop-product-feed.html": ["/prestashop-google-shopping"],
    "product-feed-optimisation.html": ["/blog/custom-labels-advanced-guide", "/blog/product-feed-keyword-research-google-shopping",
                                       "/blog/seasonal-feed-bidding-strategy-google-shopping", "/product-feed-glossary", "/tools"],
    "custom-labels-guide.html": ["/blog/custom-labels-advanced-guide", "/blog/feed-driven-campaign-segmentation-google-shopping",
                                 "/blog/ghost-campaigns-google-shopping"],
    "feed-disapprovals.html": ["/merchant-center-errors/product-limit", "/feed-error-decoder", "/gtin-checker", "/product-feed-glossary"],
    "gtin-mpn-ean-guide.html": ["/gtin-checker", "/meta-catalogue-errors/invalid-gtin"],
    "meta-shopping-feed.html": ["/meta-catalogue-errors/description-uppercase-or-same-as-title", "/meta-catalogue-errors/invalid-product-category",
                                "/meta-catalogue-errors/advertising-restriction", "/meta-catalogue-errors/invalid-gtin"],
    "instagram-shopping-feed.html": ["/meta-catalogue-errors/invalid-product-category", "/meta-catalogue-errors/advertising-restriction"],
    "chatgpt-product-feed.html": ["/blog/openai-ads-explained", "/blog/ai-commerce-rise-of-conversational", "/blog/shopify-to-chatgpt-end-to-end"],
    "google-ai-mode-feed.html": ["/blog/ai-commerce-rise-of-conversational"],
    "kelkoo-feed.html": ["/blog/kelkoo-vs-google-shopping"],
    "onbuy-product-feed.html": ["/blog/onbuy-uk-marketplace-guide"],
    "for-ecommerce.html": ["/for-fashion"],
    "for-agencies.html": ["/for-ecommerce", "/vs", "/tools"],
    "dms-vehicle-feeds.html": ["/blog/dms-google-meta-vehicle-ads"],
    "vehicle-ads-guide.html": ["/blog/dms-google-meta-vehicle-ads", "/dms-vehicle-feeds"],
    "product-feed-management.html": ["/product-feed-management-software", "/for-ecommerce", "/vs", "/tools", "/about"],
    "product-feed-management-software.html": ["/vs", "/tools", "/about"],
    "for-automotive.html": ["/dms-vehicle-feeds", "/blog/dms-google-meta-vehicle-ads", "/about"],
    "contact.html": ["/about"],
    "vs/index.html": ["/product-feed-management-software", "/for-ecommerce", "/for-agencies"],
    "tools.html": ["/product-feed-management-software", "/meta-catalogue-errors/description-uppercase-or-same-as-title"],
    "for-fashion.html": ["/for-ecommerce"],
    "pinterest-product-feed.html": ["/for-fashion"],
    "tiktok-shopping-feed.html": ["/for-fashion", "/for-ecommerce"],
    "pricing.html": ["/vs", "/about", "/for-ecommerce", "/product-feed-management-software"],
    "google-merchant-center.html": ["/merchant-center-errors/product-limit", "/feed-error-decoder"],
}
# 20 Dec 2026: pages the technical audit found with fewer than three content links pointing at them.
for _p, _us in {
    "blog/optimise-awin-product-data-feed.html": ["/affiliate-product-feeds"],
    "shopify-google-shopping.html": ["/vs/simprosys"],
    "awin-product-feed.html": [
        "/affiliate-product-feeds"
    ],
    "motorbike-dealers.html": [
        "/google-ads-motorbike-dealers"
    ],
    "for-automotive.html": [
        "/google-ads-motorbike-dealers",
        "/advertise-motorhomes",
        "/advertise-caravans",
        "/advertise-campervans",
        "/help/vehicle-ads-setup"
    ],
    "tools.html": [
        "/free-product-feed-tool"
    ],
    "product-feed-management-software.html": [
        "/free-product-feed-tool",
        "/product-feed-automation"
    ],
    "product-feed-automation.html": [
        "/free-product-feed-tool",
        "/help/ai-vs-manual-rules",
        "/help/quick-start"
    ],
    "ai-product-feed-rules.html": [
        "/help/ai-vs-manual-rules"
    ],
    "woocommerce-product-feed.html": [
        "/help/connect-woocommerce"
    ],
    "woocommerce-google-shopping.html": [
        "/help/connect-woocommerce"
    ],
    "amazon-product-feed.html": [
        "/help/marketplace-feeds"
    ],
    "ebay-product-feed.html": [
        "/vs/channeladvisor", "/help/marketplace-feeds"
    ],
    "onbuy-product-feed.html": [
        "/vs/channeladvisor", "/help/marketplace-feeds"
    ],
    "meta-shopping-feed.html": [
        "/help/meta-catalogue-setup"
    ],
    "instagram-shopping-feed.html": [
        "/help/meta-catalogue-setup"
    ],
    "microsoft-shopping-feed.html": [
        "/help/microsoft-bing-setup"
    ],
    "pinterest-product-feed.html": [
        "/help/pinterest-setup"
    ],
    "tiktok-shopping-feed.html": [
        "/help/tiktok-shop-setup"
    ],
    "integrations.html": [
        "/help/quick-start",
        "/help/security-api-credentials",
        "/help"
    ],
    "how-it-works.html": [
        "/help/quick-start",
        "/help"
    ],
    "shopify-product-feed.html": [
        "/help/security-api-credentials"
    ],
    "for-agencies.html": [
        "/help/white-label",
        "/product-feed-management-software"
    ],
    "feed-disapprovals.html": [
        "/help/validation-warnings",
        "/merchant-center-errors/account-suspended"
    ],
    "google-merchant-center.html": [
        "/merchant-center-errors/account-suspended"
    ],
    "contact.html": [
        "/help"
    ],
    "chatgpt-product-feed.html": [
        "/perplexity-product-feed",
        "/help/chatgpt-shopping-setup"
    ],
    "google-ai-mode-feed.html": [
        "/perplexity-product-feed"
    ],
    "google-shopping-feed.html": [
        "/product-feed-automation"
    ],
    "product-feed-optimisation.html": [
        "/product-feed-automation",
        "/product-feed-management-software"
    ],
    "custom-product-feed.html": [
        "/criteo-product-feed",
        "/affiliate-product-feeds"
    ]
}.items():
    EXTRA.setdefault(_p, []).extend(_us)
# Money page a blog post should point back to, by topic word.
TOPIC = [("vehicle", "/for-automotive"), ("dealer", "/for-automotive"), ("caravan", "/for-automotive"), ("awin", "/awin-product-feed"),
         ("chatgpt", "/chatgpt-product-feed"), ("openai", "/chatgpt-product-feed"), ("ai", "/ai-product-feed-rules"),
         ("meta", "/meta-shopping-feed"), ("shopify", "/shopify-product-feed"), ("woocommerce", "/woocommerce-product-feed"),
         ("magento", "/magento-product-feed"), ("bigcommerce", "/bigcommerce-product-feed"), ("kelkoo", "/kelkoo-feed"),
         ("onbuy", "/onbuy-product-feed"), ("gtin", "/gtin-checker"), ("disapproval", "/feed-disapprovals"),
         ("shopping", "/google-shopping-feed"), ("custom", "/custom-labels-guide")]


def url(p):
    return "/" if p == "index.html" else "/" + p.replace("index.html", "").replace(".html", "").rstrip("/")


def body_links(h):
    h = re.sub(r"<(script|style|nav|footer)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'<div class="nav-drawer".*?</div>', " ", h, flags=re.S)
    return {m.split("?")[0].split("#")[0].rstrip("/") or "/" for m in re.findall(r'href="(/[^"]*)"', h)}


def anchor(t):
    t = html.unescape(t).split("|")[0].strip()
    return re.split(r":\s", t)[0].strip()


def toks(s):
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def box(links, title="Related reading"):
    a = "".join(f'<a href="{u}">{E(t)}</a>' for u, t in links)
    return (f'<section class="section section-alt x-related"><div class="container"><div class="related-box">'
            f'<h2>{title}</h2><div class="related-links">{a}</div></div></div></section>\n')


def insert(h, block):
    for pat in (r'<section class="managed-panel" data-panel', r'<section class="x-sec" data-panel', r'<section class="cta-banner"',
                r'<section[^>]*class="[^"]*cta-banner', r'<section class="x-band"', r"<footer"):
        m = re.search(pat, h)
        if m:
            return h[:m.start()] + block + h[m.start():]
    return h


def run(root, pages):
    raw = {p: (root / p).read_text() for p in pages if p != "404.html"}
    U = {url(p): p for p in raw}
    title = {url(p): anchor(re.search(r"<title>(.*?)</title>", h, re.S).group(1)) for p, h in raw.items()}
    desc = {url(p): (re.search(r'<meta name="description" content="([^"]*)"', h) or [None, ""])[1] for p, h in raw.items()}
    inbound = Counter(t for p, h in raw.items() for t in body_links(h) if t != url(p))
    dms = sorted(p for p in raw if p.endswith("-vehicle-feed.html")) + ["navigator-feed.html"]
    for p in dms:  # sibling anchors: the system's name alone, not the shared "... Vehicle Feed for Google and Meta Ads" pattern
        title[url(p)] = re.split(r"\s+(?:DMS\s+)?Vehicle Feed", title[url(p)])[0].strip()
    blogs = sorted(p for p in raw if p.startswith("blog/") and p != "blog/index.html")
    plan = {}
    for i, p in enumerate(dms):
        # stride 4 so neighbouring pages never share a sibling set (shared link lists read as duplicate text)
        plan[p] = [url(dms[(i + k) % len(dms)]) for k in (1, 5, 9, 13)] + ["/dms-vehicle-feeds", "/blog/dms-google-meta-vehicle-ads"]
    gs = ["shopify", "woocommerce", "magento", "bigcommerce", "prestashop"]
    for i, g in enumerate(gs):
        plan.setdefault(f"{g}-google-shopping.html", []).extend(
            [f"/{gs[(i + k) % 5]}-google-shopping" for k in (1, 2, 3, 4)] + [f"/{g}-product-feed", "/google-shopping-feed"])
    # Store platform pages link to every sibling platform (Dec 2026: Magento was missing from the others).
    for g in gs:
        plan.setdefault(f"{g}-product-feed.html", []).extend([f"/{o}-product-feed" for o in gs if o != g] + ["/integrations"])
    for p, us in EXTRA.items():
        plan.setdefault(p, []).extend(us)
    for p in blogs:
        me = toks(title[url(p)] + " " + desc[url(p)])
        scored = []
        for q in blogs:
            if q == p:
                continue
            other = toks(title[url(q)] + " " + desc[url(q)])
            sim = len(me & other) / max(1, len(me | other))
            scored.append((sim + (0.06 if inbound[url(q)] < 3 else 0), url(q)))
        picks = [u for _, u in sorted(scored, reverse=True)[:3]]
        text = (title[url(p)] + " " + desc[url(p)]).lower()
        money = []
        for w, u in TOPIC:
            if re.search(rf"\b{w}", text) and u not in money:
                money.append(u)
        plan[p] = picks + money[:2] + ["/product-feed-glossary", "/blog"]
    changed = 0
    for p, targets in plan.items():
        if p not in raw:
            continue
        h = raw[p]
        have = body_links(h)
        add = []
        for u in targets:
            if u in U and u != url(p) and u not in have and u not in [x for x, _ in add]:
                add.append((u, "All articles" if u == "/blog" else title[u]))
        if not add:
            continue
        if '<div class="related-links">' in h:
            k = h.find('<div class="related-links">')
            end = h.find("</div>", k)
            h = h[:end] + "".join(f'<a href="{u}">{E(t)}</a>' for u, t in add) + h[end:]
        else:
            h = insert(h, box(add))
        if h != raw[p]:
            (root / p).write_text(h)
            changed += 1
    return changed
