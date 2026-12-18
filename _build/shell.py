"""Wraps bespoke page fragments (_build/pages/*.html) in the shared document shell.

Fragment format: a leading <!--META {json} --> block, then the page body (everything
between nav and footer). META keys: title, description, path, og_title?, og_image?,
breadcrumb [[name, path], ...], schema [ {json-ld}, ... ], noindex?
"""
import json, re, html

SITE = "https://www.trajekt.co.uk"

HEAD_TAGS = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GT-M3KMQZWH"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GT-M3KMQZWH');
</script>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-WCT2PCQT');</script>
<!-- End Google Tag Manager -->"""

ORG = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Trajekt",
       "alternateName": ["Trajekt Feeds", "Trajekt product feed management"], "url": SITE,
       "legalName": "Trajekt Digital Ltd", "foundingDate": "2022-08-16",
       "identifier": {"@type": "PropertyValue", "propertyID": "Companies House company number", "value": "14300040"},
       "address": {"@type": "PostalAddress", "streetAddress": "Crabtree Hall Business Centre, Little Holtby",
                   "addressLocality": "Northallerton", "postalCode": "DL7 9NY", "addressCountry": "GB"},
       "logo": f"{SITE}/images/trajekt-logo-512.png", "email": "hello@trajekt.co.uk", "areaServed": "GB",
       "description": "Specialist product feed management for UK automotive, affiliate and ecommerce brands: managed service and feed platform.",
       "sameAs": ["https://www.linkedin.com/company/trajekt-feeds/", "https://www.facebook.com/profile.php?id=61597378510997"],
       "knowsAbout": ["Product feed management", "Google Merchant Center", "Google Shopping feeds", "Meta Automotive Inventory Ads",
                      "Google Vehicle Ads", "Awin product feeds", "ChatGPT product feeds"]}


def parse(fragment):
    m = re.match(r"\s*<!--META\s*(\{.*?\})\s*-->", fragment, re.S)
    if not m:
        raise ValueError("bespoke page missing <!--META {...} --> block")
    return json.loads(m.group(1)), fragment[m.end():]


def shell(fragment):
    meta, body = parse(fragment)
    e = lambda s: html.escape(s, quote=True)
    url = SITE + ("" if meta["path"] == "/" else meta["path"])
    graph = [ORG]
    if meta.get("breadcrumb"):
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + ("" if p == "/" else p)}
            for i, (n, p) in enumerate(meta["breadcrumb"])]})
    graph += meta.get("schema", [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    og_img = meta.get("og_image", f"{SITE}/images/og-home.png")
    robots = "noindex, follow" if meta.get("noindex") else "index, follow, max-image-preview:large"
    crumbs = ""
    if meta.get("breadcrumb") and meta["path"] != "/":
        parts = []
        for i, (n, p) in enumerate(meta["breadcrumb"]):
            last = i == len(meta["breadcrumb"]) - 1
            parts.append(f'<span aria-current="page">{n}</span>' if last else f'<a href="{p}">{n}</a>')
        crumbs = '<nav class="crumbs" aria-label="Breadcrumb">' + '<span class="sl" aria-hidden="true">/</span>'.join(parts) + "</nav>"
    body = body.replace("{{BREADCRUMB}}", crumbs)
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
{HEAD_TAGS}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(meta["title"])}</title>
<meta name="description" content="{e(meta["description"])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/images/trajekt-icon.svg?v=2">
<link rel="icon" type="image/png" sizes="96x96" href="/images/favicon-96.png">
<link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/images/apple-touch-icon.png">
<meta name="google-site-verification" content="mYo0kZVYjmc0syCSaVZJQ_J5CDAWYcdjkKAEsZ6JhR0">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Trajekt">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{e(meta.get("og_title", meta["title"]))}">
<meta property="og:description" content="{e(meta["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(meta.get("og_title", meta["title"]))}">
<meta name="twitter:description" content="{e(meta["description"])}">
<meta name="twitter:image" content="{og_img}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body class="v26">
<a id="skip-to-content" href="#main-content">Skip to main content</a>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WCT2PCQT" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<nav class="nav"></nav><div class="nav-drawer"></div>
<main id="main-content">
{body.strip()}
</main>
<footer></footer>
</body>
</html>
"""
