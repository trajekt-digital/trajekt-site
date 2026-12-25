"""Single source of truth for FAQs, breadcrumbs and schema completeness (runs last in build_page).

1. FAQ parity: Google requires FAQPage markup to match questions visible on the page. Legacy pages carried
   schema questions that were never shown. Here every schema-only question is added to the visible FAQ, then
   FAQPage is rebuilt from what is visible, so the two can never drift again.
2. Breadcrumbs: one visible component (nav.crumbs) on every page, rendered from the BreadcrumbList schema,
   with real page names instead of placeholders such as "Article".
3. Schema completeness: Article/BlogPosting/TechArticle get headline, image, datePublished, dateModified, author,
   publisher and mainEntityOfPage; WebPage gets primaryImageOfPage; Organization gets logo and sameAs."""
import html
import json
import re
import subprocess
from functools import lru_cache
from pathlib import Path

SITE = "https://www.trajekt.co.uk"
ROOT = Path(__file__).resolve().parent.parent
ORG_ID = f"{SITE}/#organization"
LOGO = f"{SITE}/images/trajekt-logo-512.png"
E = lambda s: html.escape(s or "", quote=True)
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)


def _plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def _norm(s):
    return re.sub(r"\W+", " ", _plain(s).lower()).strip()


def _blocks(h):
    out = []
    for m in LD.finditer(h):
        try:
            out.append((m, json.loads(m.group(1))))
        except Exception:  # noqa: BLE001
            out.append((m, None))
    return out


def _items(d):
    if isinstance(d, dict) and "@graph" in d:
        return d["@graph"]
    return d if isinstance(d, list) else [d]


def _types(it):
    t = it.get("@type") if isinstance(it, dict) else None
    return t if isinstance(t, list) else [t]


def _dump(d):
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


# ── 1. FAQ parity ─────────────────────────────────────────────────────────────────────────────────────────
LEGACY_Q = re.compile(r'<div class="faq-item[^"]*">\s*<button class="faq-q"[^>]*>(.*?)</button>\s*<div class="faq-a"[^>]*>(.*?)</div>\s*</div>', re.S)
NEW_Q = re.compile(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>\s*<div class="a">(.*?)</div>\s*</details>', re.S)


def _strip_nav(h):
    return re.sub(r'<div class="nav-drawer".*?class="nav-cta">.*?</a>\s*</div>', "", h, flags=re.S)


def visible_faq(h):
    body = _strip_nav(h)
    return [(m.group(1), m.group(2)) for m in LEGACY_Q.finditer(body)] + [(m.group(1), m.group(2)) for m in NEW_Q.finditer(body)]


def schema_faq(h):
    out = []
    for _, d in _blocks(h):
        for it in _items(d) if d else []:
            if "FAQPage" in _types(it):
                for q in it.get("mainEntity", []):
                    a = (q.get("acceptedAnswer") or {}).get("text", "")
                    if q.get("name") and a:
                        out.append((q["name"], a))
    return out


def faq_section(pairs, heading="Frequently asked questions"):
    items = "".join(f'<details><summary>{E(_plain(q))}</summary><div class="a"><p>{E(_plain(a))}</p></div></details>' for q, a in pairs)
    return (f'<section class="x-sec" data-block="faq"><div class="x-wrap x-narrow"><span class="x-eyebrow">Questions</span>'
            f'<h2 class="x-h2">{heading}</h2><div class="x-faq">{items}</div></div></section>\n')


def _insert_before_end(h, block):
    for marker in ('class="cta-banner"', '<section class="x-band"', '<footer'):
        i = h.find(marker)
        if i > -1:
            s0 = i if marker.startswith("<") else h.rfind("<section", 0, i)
            if s0 > -1:
                return h[:s0] + block + h[s0:]
    return h


def append_faq(h, extra):
    """Append (q, a) pairs to the page's visible FAQ, in the markup style it already uses."""
    body = _strip_nav(h)
    legacy = list(LEGACY_Q.finditer(body))
    new = list(NEW_Q.finditer(body))
    if legacy:
        last = legacy[-1].group(0)
        add = "".join(f'<div class="faq-item"><button class="faq-q">{E(_plain(q))}</button><div class="faq-a">{E(_plain(a))}</div></div>' for q, a in extra)
    elif new:
        last = new[-1].group(0)
        add = "".join(f'<details><summary>{E(_plain(q))}</summary><div class="a"><p>{E(_plain(a))}</p></div></details>' for q, a in extra)
    else:
        return _insert_before_end(h, faq_section(extra))
    i = h.rfind(last)
    return h[:i + len(last)] + add + h[i + len(last):]


# Repeats of another question on the same page. claims.py takes them off the page; the last sync must not
# bring them back from the old structured data (21 Dec 2026, /chatgpt-product-feed).
DROP_FAQ = {
    "Does ChatGPT Shopping cost money for merchants?", "How many products can I submit to the ChatGPT product feed?",
    "Can I use my existing Shopify store to feed ChatGPT Shopping?", "What is the variant_dict field in the ChatGPT feed?",
    "My products are getting disapproved in ChatGPT, what's wrong?",
    # 23 Dec 2026: Perplexity, Pinterest and Meta feed pages (repeats, or questions reworded in claims.py)
    'How do AI search engines decide which products to show?',
    'Is Perplexity a significant commerce channel for UK merchants?',
    'What types of products perform well in Perplexity shopping?',
    'How does Perplexity handle product pricing?',
    'What format does Perplexity AI use for product feeds?',
    'How do images affect Pinterest performance?',
    'What is the checkout_link field?',
    'What are the image requirements for Pinterest Shopping Ads?',
    'What format does Pinterest use for product feeds?',
    'How often should I update my Pinterest product feed?',
    'What is a Meta shopping catalogue?',
    'What image requirements does Meta have?',
    'How do I set up a Meta product catalogue?',
    'What format does Meta Shopping use?',
    'How often should I update my Meta product catalogue?',
    'Does Trajekt support Meta Advantage+ Shopping?',
    # 25 Dec 2026: Amazon and Instagram feed pages (questions reworded in claims.py)
    'How does Amazon product listing work?',
    'What is the Amazon Marketplace Web Service (MWS)?',
    'Does Amazon accept Google Shopping XML?',
    'What Amazon policies should I know about?',
    'How long does Amazon take to process product feeds?',
    'What format does Amazon UK use for product feeds?',
    'How does Instagram Shopping work?',
    'What are the requirements for Instagram Shopping?',
    'What image format works best for Instagram Shopping?',
    'What is Instagram Checkout?',
    'What products are not allowed on Instagram Shopping?',
    'How do I connect Shopify to Instagram Shopping?',
    'What are Instagram Shopping Ads?',
    'How long does Instagram Shopping approval take?',
    'Can I use Instagram Shopping for fashion and apparel?',
    'What format does Instagram Shopping use for product feeds?',
    'How often should I update my Instagram Shopping product feed?',
}


def sync_faq(h, final=False):
    vis = visible_faq(h)
    seen = {_norm(q) for q, _ in vis} | ({_norm(q) for q in DROP_FAQ} if final else set())
    extra = []
    for q, a in schema_faq(h):
        if _norm(q) not in seen:
            seen.add(_norm(q))
            extra.append((q, a))
    if extra:
        h = append_faq(h, extra)
        vis = visible_faq(h)
    # rebuild FAQPage from the visible questions only
    for m, d in reversed(_blocks(h)):
        if not d:
            continue
        if isinstance(d, dict) and "@graph" in d:
            g = [it for it in d["@graph"] if "FAQPage" not in _types(it)]
            if len(g) != len(d["@graph"]):
                d["@graph"] = g
                h = h[:m.start(1)] + _dump(d) + h[m.end(1):]
        elif any("FAQPage" in _types(it) for it in _items(d)):
            h = h[:m.start()] + h[m.end():]
    if vis:
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in vis]}
        h = h.replace("</head>", f'<script type="application/ld+json">{_dump(faq)}</script>\n</head>', 1)
    return h


# ── 2. Breadcrumbs ────────────────────────────────────────────────────────────────────────────────────────
PLACEHOLDER = {"article", "guide", "post", "page", "help article"}
# Middle crumbs must point at the real hub for that section (several legacy trails pointed at a sibling page).
CRUMB_FIX = {
    ("Compare", "/vs/datafeedwatch"): ("Compare", "/vs"),
    ("Channels", "/google-shopping-feed"): ("Channels", "/integrations"),
    ("Platforms", "/shopify-product-feed"): ("Integrations", "/integrations"),
    ("AI Channels", "/chatgpt-product-feed"): ("Channels", "/integrations"),
    ("Channels", "/meta-shopping-feed"): ("Meta catalogue", "/meta-shopping-feed"),
    ("Vehicle Ads", "/google-vehicle-ads-feed"): ("Automotive", "/for-automotive"),
    ("Affiliate", "/awin-product-feed"): None,
    ("DMS Feeds", "/dms-vehicle-feeds"): ("DMS feeds", "/dms-vehicle-feeds"),
}
PAGE_CRUMBS = {  # explicit trails where the legacy one was wrong
    "navigator-feed.html": [("Automotive", "/for-automotive"), ("DMS feeds", "/dms-vehicle-feeds")],
    "dms-vehicle-feeds.html": [("Automotive", "/for-automotive")],
    "shopify-product-feed.html": [("Integrations", "/integrations")],
    "vs/datafeedwatch.html": [("Compare", "/vs")],
}


def short_name(h):
    t = _plain((re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S) or [None, ""])[1])
    if not t:
        t = _plain((re.search(r"<title>(.*?)</title>", h, re.S) or [None, ""])[1]).split("|")[0]
    t = t.strip().rstrip(".")
    if len(t) > 60:
        t = re.split(r":| - |, ", t)[0].strip()
    return t[:70]


def breadcrumb_items(h):
    for _, d in _blocks(h):
        for it in _items(d) if d else []:
            if "BreadcrumbList" in _types(it):
                return it
    return None


def fix_breadcrumbs(h, path):
    if path == "index.html":
        return h
    bl = breadcrumb_items(h)
    if not bl:
        return h
    els = bl["itemListElement"]
    name = short_name(h)
    changed = False
    path_of = lambda e: ((e.get("item") or {}).get("@id") if isinstance(e.get("item"), dict) else (e.get("item") or "")).replace(SITE, "") or "/"
    mids = [(e.get("name", ""), path_of(e)) for e in els[1:-1]]
    if path in PAGE_CRUMBS:
        new_mids = PAGE_CRUMBS[path]
    else:
        new_mids = []
        for m in mids:
            fixed = CRUMB_FIX.get(m, m)
            if fixed and fixed[1] != path_of(els[-1]) and fixed not in new_mids:
                new_mids.append(fixed)
    if new_mids != mids and len(els) >= 2:
        els = [els[0]] + [{"@type": "ListItem", "name": n, "item": f"{SITE}{u}"} for n, u in new_mids] + [els[-1]]
        for i, e in enumerate(els):
            e["position"] = i + 1
        changed = True
    if els and (els[-1].get("name", "").strip().lower() in PLACEHOLDER or not els[-1].get("name")) and name:
        els[-1]["name"] = name
        changed = True
    if changed:
        for m, d in _blocks(h):
            if d and any(it is bl or ("BreadcrumbList" in _types(it)) for it in _items(d)):
                for it in _items(d):
                    if "BreadcrumbList" in _types(it):
                        it["itemListElement"] = els
                h = h[:m.start(1)] + _dump(d) + h[m.end(1):]
                break
    # Google (20 Dec 2026 email): "Invalid URL in field 'id' (in 'itemListElement.item')". Old templates left the
    # last item empty or wrote a bare path, so every item becomes an absolute URL; the last one is this page.
    canon = (re.search(r'<link rel="canonical" href="([^"]+)"', h) or [None, None])[1]
    urls_fixed = False
    for i, el in enumerate(els):
        v = el.get("item")
        v = (v.get("@id") or v.get("url") or "") if isinstance(v, dict) else (v or "")
        want = v if v.startswith("http") else (f"{SITE}{v}" if v.startswith("/") else (canon if i == len(els) - 1 else f"{SITE}/"))
        if want == SITE:
            want = f"{SITE}/"
        if want and el.get("item") != want:
            el["item"] = want
            urls_fixed = True
    if urls_fixed:
        for m, d in _blocks(h):
            hit = False
            for it in _items(d) if d else []:
                if "BreadcrumbList" in _types(it):
                    it["itemListElement"] = els
                    hit = True
            if hit:
                h = h[:m.start(1)] + _dump(d) + h[m.end(1):]
                break
    parts = []
    for i, el in enumerate(els):
        item = el.get("item")
        item = item.get("@id") if isinstance(item, dict) else item
        nm = E(el.get("name", ""))
        if i == len(els) - 1:
            parts.append(f'<span aria-current="page">{nm}</span>')
        else:
            href = (item or "/").replace(SITE, "") or "/"
            parts.append(f'<a href="{E(href)}">{nm}</a>')
    nav = '<nav class="crumbs crumbs-flow" aria-label="Breadcrumb">' + '<span class="sl" aria-hidden="true">/</span>'.join(parts) + "</nav>"
    if 'class="crumbs"' in h:
        return re.sub(r'<nav class="crumbs"[^>]*>.*?</nav>', nav.replace("crumbs crumbs-flow", "crumbs"), h, count=1, flags=re.S)
    trail = re.compile(r'<(div|p)\b[^>]*>\s*<a href="/"[^>]*>Home</a>(?:(?!</?(?:div|p|h1|section)\b).)*?</\1>', re.S)
    m = trail.search(h)
    if m and ("&#8250;" in m.group(0) or "›" in m.group(0) or "/" in _plain(m.group(0))):
        return h[:m.start()] + nav + h[m.end():]
    i = h.find("<h1")
    return h[:i] + nav + h[i:] if i > -1 else h


# ── 3. Schema completeness ────────────────────────────────────────────────────────────────────────────────
@lru_cache(maxsize=None)
def git_dates(path):
    """First and last commit dates of the page on main (real history, not invented)."""
    try:
        out = subprocess.run(["git", "log", "main", "--follow", "--format=%cs", "--", path], cwd=ROOT,
                             capture_output=True, text=True, timeout=20).stdout.split()
    except Exception:  # noqa: BLE001
        out = []
    return (out[-1], out[0]) if out else (None, None)


# alternateName + knowsAbout disambiguate the brand ("trajekt" is also Croatian for ferry and a US pitching-machine maker).
ORG_ALT = ["Trajekt Feeds", "Trajekt product feed management"]
ORG_KNOWS = ["Product feed management", "Google Merchant Center", "Google Shopping feeds", "Meta Automotive Inventory Ads",
             "Google Vehicle Ads", "Awin product feeds", "ChatGPT product feeds"]
ORG_FULL = {"@type": "Organization", "@id": ORG_ID, "name": "Trajekt", "alternateName": ORG_ALT, "url": f"{SITE}/",
            "legalName": "Trajekt Digital Ltd", "foundingDate": "2022-08-16",
            "identifier": {"@type": "PropertyValue", "propertyID": "Companies House company number", "value": "14300040"},
            "address": {"@type": "PostalAddress", "streetAddress": "Crabtree Hall Business Centre, Little Holtby",
                        "addressLocality": "Northallerton", "postalCode": "DL7 9NY", "addressCountry": "GB"},
            "logo": {"@type": "ImageObject", "url": LOGO, "width": 512, "height": 512},
            "sameAs": ["https://www.linkedin.com/company/trajekt-feeds/", "https://www.facebook.com/profile.php?id=61597378510997"],
            "knowsAbout": ORG_KNOWS}
# Real published plans (pricing page): Free £0, Starter £19, Growth £49, Pro £99, Agency £149 a month.
PRICE_RANGE = {"@type": "AggregateOffer", "priceCurrency": "GBP", "lowPrice": "0", "highPrice": "149", "offerCount": 5,
               "url": f"{SITE}/pricing"}
ARTICLE = {"Article", "BlogPosting", "TechArticle", "NewsArticle"}
# Every article is authored by Gav (Gav, 2026-12-14: "make the author all me"). Facts only: no invented
# credentials and no sameAs profiles.
PERSON = {"@type": "Person", "@id": f"{SITE}/about#gav", "name": "Gav Lowther", "url": f"{SITE}/about#gav",
          "jobTitle": "Founder", "worksFor": {"@id": ORG_ID}}


def enrich_schema(h, path, today):
    og = (re.search(r'<meta property="og:image" content="([^"]+)"', h) or [None, None])[1]
    canon = (re.search(r'<link rel="canonical" href="([^"]+)"', h) or [None, None])[1]
    title = _plain((re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S) or [None, ""])[1])
    first, last = git_dates(path)
    for m, d in reversed(_blocks(h)):
        if not d:
            continue
        touched = False
        for it in _items(d):
            if not isinstance(it, dict):
                continue
            ts = set(_types(it))
            if ts & ARTICLE:
                if not it.get("headline") and title:
                    it["headline"] = title[:110]; touched = True
                img = it.get("image")
                generic = not img or all(re.search(r"/images/og-[a-z-]+\.png$", str(x)) for x in (img if isinstance(img, list) else [img]))
                if og and generic and img != [og]:
                    it["image"] = [og]; touched = True
                if not it.get("datePublished"):
                    it["datePublished"] = it.get("dateModified") or first or today; touched = True
                if not it.get("dateModified"):
                    it["dateModified"] = last or it["datePublished"]; touched = True
                if it.get("author") != PERSON:
                    it["author"] = PERSON; touched = True
                v = it.get("publisher")
                is_org = isinstance(v, dict) and v.get("@type", "Organization") == "Organization" and \
                    (v.get("@id") == ORG_ID or v.get("name") == "Trajekt")
                if (not v or is_org) and v != ORG_FULL:
                    it["publisher"] = ORG_FULL; touched = True
                if not it.get("mainEntityOfPage") and canon:
                    it["mainEntityOfPage"] = canon; touched = True
                if not it.get("inLanguage"):
                    it["inLanguage"] = "en-GB"; touched = True
            if "WebPage" in ts or "CollectionPage" in ts:
                if og and not it.get("primaryImageOfPage"):
                    it["primaryImageOfPage"] = {"@type": "ImageObject", "url": og}; touched = True
                if not it.get("inLanguage"):
                    it["inLanguage"] = "en-GB"; touched = True
            if ts & {"SoftwareApplication", "WebApplication"} and "trajekt" in str(it.get("name", "")).lower() \
                    and "WebApplication" not in ts:
                o = it.get("offers")
                if isinstance(o, dict) and str(o.get("price")) == "0":
                    it["offers"] = PRICE_RANGE; touched = True
                if not it.get("operatingSystem"):
                    it["operatingSystem"] = "Web"; touched = True
                if not it.get("applicationCategory"):
                    it["applicationCategory"] = "BusinessApplication"; touched = True
            for k in ("provider", "author", "publisher"):
                v = it.get(k)
                if isinstance(v, dict) and set(v) == {"@id"} and v["@id"] == ORG_ID:
                    it[k] = ORG_FULL; touched = True
            if "Organization" in ts:
                if not it.get("logo"):
                    it["logo"] = {"@type": "ImageObject", "url": LOGO, "width": 512, "height": 512}; touched = True
                if not it.get("url"):
                    it["url"] = f"{SITE}/"; touched = True
                if it.get("name") == "Trajekt":
                    # Hand-written org nodes (e.g. /about had "#org", foundingDate "2025" and a country-only address)
                    # are the same registered company: one @id, and Companies House facts win (Gav, 16 Dec 2026).
                    for k in ("@id", "legalName", "foundingDate", "identifier", "address"):
                        if it.get(k) != ORG_FULL[k]:
                            it[k] = ORG_FULL[k]; touched = True
            if "HowTo" in ts and not it.get("step"):
                steps = visible_steps(h)
                if steps:
                    it["step"] = [{"@type": "HowToStep", "position": i + 1, "name": n, "text": t or n}
                                  for i, (n, t) in enumerate(steps)]
                    touched = True
        if touched:
            h = h[:m.start(1)] + _dump(d) + h[m.end(1):]
    return h


def visible_steps(h):
    """Steps as shown on the page: the h3s under the first h2 that mentions steps, each with its first paragraph."""
    m = re.search(r"<h2[^>]*>[^<]*\bsteps?\b[^<]*</h2>(.*?)(?=<h2)", h, re.S | re.I)
    if not m:
        return []
    out = []
    for hm in re.finditer(r"<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|$)", m.group(1), re.S):
        p = re.search(r"<p[^>]*>(.*?)</p>", hm.group(2), re.S)
        out.append((_plain(hm.group(1)), _plain(p.group(1)) if p else ""))
    return out
