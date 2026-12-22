"""Error libraries: one page per platform issue, plus a hub per library.

Google Merchant Center: _build/data/gmc-errors.json -> /merchant-center-errors(/<slug>)
Meta catalogue:         _build/data/meta-errors.json -> /meta-catalogue-errors(/<slug>)
Each entry lists the official help pages it was researched from. Fragments use the bespoke <!--META-->
format, so shell.py wraps them exactly like hand-built pages.
"""
import html
import json
from pathlib import Path

SITE = "https://www.trajekt.co.uk"
LIBS = {
    "merchant-center-errors": dict(
        data="gmc-errors.json", platform="Google Merchant Center", short="Merchant Center", issue="product issue",
        crumb="Merchant Center errors", pill="Merchant Center error library", help="Google Merchant Center Help",
        where="Products, Needs attention", affects="Shopping ads and free listings",
        hub_title="Google Merchant Center Errors: Fix Guide Library | Trajekt",
        hub_desc="Every common Google Merchant Center product issue explained: what each error means, why it happens and step-by-step fixes, with feed examples. UK focused.",
        hub_h1="Google Merchant Center errors, explained and fixed.",
        hub_lead="Look up the exact issue Merchant Center is showing you. Each page explains what it means, why it happens, how to fix it step by step and how to stop it coming back, based on Google's own help documentation. UK car dealers will find the <a href=\"#google-vehicle-ads-issues\">Google Vehicle ads issues</a> in their own section.",
        hub_where="in Merchant Center, open <strong>Products</strong> and filter to <strong>Needs attention</strong>. Each issue names the attribute involved in square brackets, for example <code>[gtin]</code> or <code>[price]</code>. Match that text to the list below.",
        guide=("/product-feed-errors", "Product feed errors guide"),
        titles={
            "inconsistent-language": "Inconsistent Language Error in Merchant Center | Trajekt",
            "missing-apparel-attributes": "Missing Size, Color, Gender, Age Group: Fix It | Trajekt",
            "missing-variant-attribute": "Missing Variant Attribute Value: How to Fix It | Trajekt",
            "automatic-updates-mismatched-price": "Automatic Item Updates Mismatched Price: Fix | Trajekt",
            "account-suspended": "Merchant Center Account Suspended? UK Fix Checklist | Trajekt",
            "vehicle-price-mismatch": "Vehicle Price Mismatch: Google Vehicle Ads Fix | Trajekt",
            "vehicle-mileage-mismatch": "Vehicle Mileage Mismatch: Google Vehicle Ads Fix | Trajekt",
            "vehicle-mismatch": "Vehicle Mismatch (VIN, Brand, Model): How to Fix | Trajekt",
            "vehicle-availability-mismatch": "Vehicle Availability Mismatch: How to Fix | Trajekt",
            "vehicle-condition-mismatch": "Vehicle Condition Mismatch: New or Used Fix | Trajekt",
            "vehicle-description-page-errors": "Vehicle Description Page Errors: Google Fix | Trajekt",
            "vehicle-missing-required-attribute": "Vehicle Ads Missing Required Attribute: Fix | Trajekt",
            "vehicle-image-issues": "Invalid Vehicle Image or Overlay: How to Fix | Trajekt",
            "vehicle-store-code-issues": "Vehicle Ads Store Code Issues: How to Fix | Trajekt",
            "vehicle-pending-data-quality-review": "Pending Initial Data Quality Review: Vehicle Ads | Trajekt",
            "vehicle-duplicate-vin": "Duplicate Offer With Same VIN: How to Fix | Trajekt",
        }),
    "meta-catalogue-errors": dict(
        data="meta-errors.json", platform="Meta Commerce Manager", short="Meta catalogue",
        crumb="Meta catalogue errors", pill="Meta catalogue error library", help="the Meta Business Help Centre and Meta developer documentation",
        where="Commerce Manager, Issues", affects="Advantage+ catalogue ads and vehicle ads",
        hub_title="Meta Catalogue Errors: Commerce Manager Fix Guide | Trajekt",
        hub_desc="Every common Meta Commerce Manager catalogue issue explained, for product and vehicle catalogues: what it means, why it happens and how to fix it.",
        hub_h1="Meta catalogue errors, explained and fixed.",
        hub_lead="Look up the exact issue Commerce Manager is showing you, for product catalogues and vehicle catalogues used by Automotive Inventory Ads. Each page explains what it means, why it happens, how to fix it and how to stop it coming back, based on Meta's own documentation.",
        hub_where="in Meta Commerce Manager, open your catalogue and go to <strong>Issues</strong> (sometimes shown as <strong>Diagnostics</strong>). Each issue shows how many items it affects and the field involved. Match that text to the list below. Meta does not publish names for vehicle catalogue issues, so those entries are named by what goes wrong.",
        guide=("/meta-vehicle-ads-feed", "Meta vehicle ads feed guide"),
        titles={'missing-required-field': 'Meta Catalogue: A Required Field Is Missing | Trajekt',
            'missing-or-invalid-price': 'Meta Catalogue Price or Currency Errors: Fix | Trajekt',
            'duplicate-ids': 'Meta Catalogue Duplicate IDs: How to Fix | Trajekt',
            'id-conflicts-with-group-id': 'Meta ID Conflicts With Group ID: How to Fix | Trajekt',
            'universal-identifier-missing': 'Meta Universal Identifier Missing: Fix | Trajekt',
            'invalid-gtin': 'Invalid GTIN in Meta Catalogue: How to Fix | Trajekt',
            'missing-or-invalid-image': 'Meta Catalogue Missing or Invalid Images: Fix | Trajekt',
            'image-too-small': 'Meta Catalogue Image Too Small: How to Fix | Trajekt',
            'broken-link': 'Broken Links in Meta Catalogue: How to Fix | Trajekt',
            'description-uppercase-or-same-as-title': 'Meta Description Uppercase or Same as Title | Trajekt',
            'invalid-product-category': 'Meta Invalid Product Category: How to Fix | Trajekt',
            'policy-violation': 'Meta Catalogue Policy Violations: How to Fix | Trajekt',
            'advertising-restriction': 'Meta Commerce Account Disabled or Restricted | Trajekt',
            'low-catalogue-match-rate': 'Low Meta Catalogue Match Rate: How to Fix | Trajekt',
            'incorrect-product-data': 'Meta Ads Showing Wrong Product Data: Fix | Trajekt',
            'feed-file-cannot-be-accessed': "Meta Data Feed File Couldn't Be Accessed: Fix | Trajekt", 'incorrect-number-of-columns': 'Meta Feed Incorrect Number of Columns: Fix | Trajekt',
            'unsupported-file-format': "Meta Feed HTML Format Isn't Supported: Fix | Trajekt", 'vehicle-missing-required-fields': 'Meta Vehicle Catalogue Missing Required Field | Trajekt',
            'vehicle-invalid-vin': 'Meta Vehicle Ads VIN Missing or Invalid: Fix | Trajekt',
            'vehicle-missing-mileage': 'Meta Vehicle Feed Missing Mileage: How to Fix | Trajekt',
            'vehicle-invalid-body-style': 'Meta Vehicle Feed Invalid body_style: Fix | Trajekt',
            'vehicle-invalid-state-of-vehicle': 'Meta Invalid state_of_vehicle Value: Fix | Trajekt',
            'vehicle-price-format': 'Meta Vehicle Feed Price Errors: How to Fix | Trajekt',
            'vehicle-image-issues': 'Meta Vehicle Catalogue Image Errors: Fix | Trajekt'}),
}
# Defaults used by build.py for the Merchant Center link panel.
BASE = "merchant-center-errors"
SEV_LABEL = {"disapproved": "Disapproved", "limited performance": "Limited performance",
             "warning": "Warning", "account suspension": "Account suspension"}
SEV_ORDER = ["account suspension", "disapproved", "limited performance", "warning"]
E = lambda s: html.escape(s or "", quote=True)


def load(base=BASE):
    f = Path(__file__).parent / "data" / LIBS[base]["data"]
    if not f.exists():
        return []
    return json.loads(f.read_text())["errors"]


def paths():
    out = []
    for base in LIBS:
        errs = load(base)
        if errs:
            out += [f"{base}/index.html"] + [f"{base}/{e['slug']}.html" for e in errs]
    return out


def _clip(s, n):
    """Shorten to whole sentences within n characters; never end mid-sentence."""
    if len(s) <= n:
        return s
    end = max(s.rfind(". ", 0, n), s.rfind("? ", 0, n))
    if end >= 40:
        return s[:end + 1]
    cut = s[:n].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "\u2026"


def _title(e, L):
    err, short = e["error"], L["short"]
    if e["slug"] in L["titles"]:
        return L["titles"][e["slug"]]
    for t in (f"{err} in {short}: How to Fix | Trajekt", f"{err}: How to Fix It | Trajekt",
              f"Fix {err} in {short} | Trajekt", f"{err}: Fix | Trajekt"):
        if 30 <= len(t) <= 62:
            return t
    return _clip(err, 50) + " | Trajekt"


def _desc(e, L):
    """110 to 160 characters: whole sentences of the summary, topped up with what the page offers."""
    import re as _re
    sents = _re.split(r"(?<=[.?!]) ", e["summary"].strip())
    d = ""
    for x in sents:
        if len((d + " " + x).strip()) > 158:
            break
        d = (d + " " + x).strip()
    groups = ((" Causes, step-by-step fixes and feed examples.", " Causes, fixes and feed examples."),
              (f" Fix it in {L['short']} and stop it coming back.", " How to stop it coming back."))
    for group in groups:
        if len(d) >= 110:
            break
        for tail in group:
            if len(d + tail) <= 160:
                d += tail
                break
    if len(d) < 110:
        d = e["summary"][:157].rsplit(" ", 1)[0].rstrip(",;:") + "\u2026"
    return d


def _meta(obj):
    return "<!--META\n" + json.dumps(obj, ensure_ascii=False, indent=1) + "\n-->\n"


def _li(items):
    return "".join(f"<li>{E(x)}</li>" for x in items)


def page(e, by_slug, BASE):
    L = LIBS[BASE]
    slug, err = e["slug"], e["error"]
    path = f"/{BASE}/{slug}"
    sev = SEV_LABEL.get(e.get("severity", ""), e.get("severity", "").capitalize())
    attr = e.get("attribute") or ""
    faq = [
        {"@type": "Question", "name": f"What does {err} mean in {L['platform']}?",
         "acceptedAnswer": {"@type": "Answer", "text": e["summary"]}},
        {"@type": "Question", "name": f"How do I fix {err}?",
         "acceptedAnswer": {"@type": "Answer", "text": " ".join(f"{i + 1}. {s}" for i, s in enumerate(e["fix_steps"]))}},
    ]
    meta = {
        "title": _title(e, L), "description": _desc(e, L), "path": path,
        "breadcrumb": [["Home", "/"], [L["crumb"], f"/{BASE}"], [err, path]],
        "schema": [
            {"@type": "TechArticle", "@id": f"{SITE}{path}#article", "headline": f"{err}: what it means and how to fix it",
             "about": f"{L['platform']} {L.get('issue', 'catalogue issue')}", "dateModified": "2026-12-14", "inLanguage": "en-GB",
             "author": {"@id": f"{SITE}/#organization"}, "publisher": {"@id": f"{SITE}/#organization"},
             "isBasedOn": e.get("sources", [])},
            {"@type": "FAQPage", "mainEntity": faq},
        ],
    }
    facts = [("Status", sev or "Issue"), ("Attribute", attr or "Account or page level"),
             ("Where it shows", e.get("where", L["where"])), ("Affects", e.get("affects", L["affects"]))]
    guide = tuple(e["guide"]) if e.get("guide") else L["guide"]
    ex = e.get("feed_example") or None
    ex_html = ""
    if ex and (ex.get("bad") or ex.get("good")):
        ex_html = f"""
<section class="x-sec alt">
 <div class="x-wrap">
  <p class="x-eyebrow">Feed example</p>
  <h2 class="x-h2">What triggers it, and the fix.</h2>
  <div class="x-grid2" style="margin-top:28px">
   <div class="x-card"><span class="x-tag x-tag-bad">Triggers the issue</span><pre class="x-code"><code>{E(ex.get("bad", ""))}</code></pre></div>
   <div class="x-card"><span class="x-tag x-tag-good">Corrected</span><pre class="x-code"><code>{E(ex.get("good", ""))}</code></pre></div>
  </div>
 </div>
</section>"""
    uk = f'<div class="x-callout">{{{{ICON:pin}}}}<div><strong>UK note:</strong> {E(e["uk_notes"])}</div></div>' if e.get("uk_notes") else ""
    rel = [by_slug[s] for s in e.get("related", []) if s in by_slug][:6]
    rel_html = "".join(
        f'<a class="x-card" href="/{BASE}/{r["slug"]}"><span class="x-tag">{E(SEV_LABEL.get(r.get("severity", ""), ""))}</span>'
        f'<h3>{E(r["error"])}</h3><p>{E(_clip(r["summary"], 120))}</p></a>' for r in rel)
    src = " ".join(f'<a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(u.replace("https://", ""))}</a>'
                   for u in e.get("sources", []))
    aka = ""
    if e.get("aka"):
        aka = '<p class="x-micro" style="margin-top:14px">Also shown as: ' + ", ".join(f"<code>{E(a)}</code>" for a in e["aka"]) + "</p>"
    body = f"""<section class="x-hero">
 <div class="x-wrap">
  {{{{BREADCRUMB}}}}
  <span class="pill"><span class="d"></span>{L["pill"]}</span>
  <h1 class="x-h1 x-h1-err"><span class="x-errname">{E(err)}</span><span>What it means and how to fix it.</span></h1>
  <p class="x-lead">{E(e["summary"])}</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref={BASE}/{slug}" data-cta="audit">Get a free feed audit</a><a class="btn btn-outline btn-lg" href="https://app.trajekt.co.uk">Start for free</a></div>
  {aka}
 </div>
</section>
<section class="x-sec">
 <div class="x-wrap">
  <div class="x-facts">{"".join(f'<div class="x-fact"><div class="n x-fact-sm">{E(v)}</div><div class="l">{E(k)}</div></div>' for k, v in facts)}</div>
  <div class="x-grid2" style="margin-top:56px;align-items:start">
   <div><p class="x-eyebrow">Why it happens</p><h2 class="x-h2">Common causes.</h2><ul class="x-list" style="margin-top:22px">{_li(e["causes"])}</ul></div>
   <div><p class="x-eyebrow">The fix</p><h2 class="x-h2">How to fix it.</h2><ol class="x-ol">{_li(e["fix_steps"])}</ol></div>
  </div>
 </div>
</section>{ex_html}
<section class="x-sec">
 <div class="x-wrap x-narrow">
  <p class="x-eyebrow">Stop it coming back</p>
  <h2 class="x-h2">Prevent it.</h2>
  <ul class="x-list" style="margin-top:22px">{_li(e["prevent"])}</ul>
  {uk}
  <div class="x-callout">{{{{ICON:shield}}}}<div><strong>How we handle it:</strong> {E(e.get("trajekt_help", ""))} {'For UK dealers this is part of our <a href="/for-automotive">automotive feed management</a> service.' if slug.startswith("vehicle-") else '<a href="/managed-feed-management">See the managed service</a>.'}</div></div>
  {f'<p style="margin-top:22px">Full guide: <a href="{guide[0]}">{E(guide[1])}</a>.</p>' if e.get("guide") else ""}
  <p class="x-micro" style="margin-top:26px">Based on {L["help"]}: {src}</p>
 </div>
</section>
{f'''<section class="x-sec alt">
 <div class="x-wrap">
  <p class="x-eyebrow">Related</p><h2 class="x-h2">Errors that often come with this one.</h2>
  <div class="x-grid3" style="margin-top:28px">{rel_html}</div>
  <p style="margin-top:28px"><a class="x-more" href="/{BASE}">All {L["crumb"]}</a></p>
 </div>
</section>''' if rel_html else ''}
<section class="x-band">
 <div class="x-wrap">
  <h2 class="x-h2">Tired of chasing feed errors?</h2>
  <p class="x-lead">A specialist reviews your {L["short"]} diagnostics and feed, line by line, and tells you exactly what to fix. Free, with no obligation.</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref={BASE}/{slug}" data-cta="audit">Book a free feed audit</a><a class="btn btn-outline btn-lg" href="{guide[0]}">{guide[1]}</a></div>
 </div>
</section>
"""
    return _meta(meta) + body


def hub(errs, BASE):
    L = LIBS[BASE]
    groups = []
    card = lambda e: (f'<a class="x-card" href="/{BASE}/{e["slug"]}"><span class="x-tag">{E(e.get("attribute") or "page / account")}</span>'
                      f'<h3><span class="x-errname x-errname-sm">{E(e["error"])}</span></h3><p>{E(_clip(e["summary"], 130))}</p></a>')
    named = []
    for e in errs:
        if e.get("group") and e["group"] not in named:
            named.append(e["group"])
    for g in named:
        items = [e for e in errs if e.get("group") == g]
        gid = g.lower().replace(" ", "-")
        lead = next((e["group_lead"] for e in items if e.get("group_lead")), "")
        groups.append(f'<h2 class="x-h2" id="{E(gid)}" style="margin-top:56px">{E(g)}</h2>'
                      + (f'<p class="x-sub" style="margin-top:12px">{lead}</p>' if lead else "")
                      + f'<div class="x-grid3" style="margin-top:24px">{"".join(card(e) for e in items)}</div>')
    rest = [e for e in errs if not e.get("group")]
    for sev in SEV_ORDER + sorted({e.get("severity", "") for e in rest} - set(SEV_ORDER)):
        items = [e for e in rest if e.get("severity", "") == sev]
        if not items:
            continue
        cards = "".join(
            f'<a class="x-card" href="/{BASE}/{e["slug"]}"><span class="x-tag">{E(e.get("attribute") or "page / account")}</span>'
            f'<h3><span class="x-errname x-errname-sm">{E(e["error"])}</span></h3><p>{E(_clip(e["summary"], 130))}</p></a>' for e in items)
        groups.append(f'<h2 class="x-h2" style="margin-top:56px">{E(SEV_LABEL.get(sev, sev.capitalize()))}</h2>'
                      f'<div class="x-grid3" style="margin-top:24px">{cards}</div>')
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/{BASE}/{e['slug']}", "name": e["error"]}
             for i, e in enumerate(errs)]
    meta = {
        "title": L["hub_title"],
        "description": L["hub_desc"],
        "path": f"/{BASE}",
        "breadcrumb": [["Home", "/"], [L["crumb"], f"/{BASE}"]],
        "schema": [{"@type": "CollectionPage", "@id": f"{SITE}/{BASE}#page", "name": f"{L['platform']} error library",
                    "inLanguage": "en-GB", "dateModified": "2026-12-14",
                    "mainEntity": {"@type": "ItemList", "itemListElement": items}}],
    }
    body = f"""<section class="x-hero">
 <div class="x-wrap">
  {{{{BREADCRUMB}}}}
  <span class="pill"><span class="d"></span>{len(errs)} errors explained</span>
  <h1 class="x-h1">{L["hub_h1"]}</h1>
  <p class="x-lead">{L["hub_lead"]}</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref={BASE}" data-cta="audit">Get a free feed audit</a><a class="btn btn-outline btn-lg" href="{L["guide"][0]}">{L["guide"][1]}</a></div>
 </div>
</section>
<section class="x-sec">
 <div class="x-wrap">
  <div class="x-callout" style="margin-top:0">{{{{ICON:book}}}}<div><strong>Where to find your issues:</strong> {L["hub_where"]}</div></div>
  <p class="x-sub" style="margin-top:18px">Not sure which one you have? <a href="/feed-error-decoder">Paste the text into the error decoder</a> and it finds the match for you.</p>
  {"".join(groups)}
 </div>
</section>
<section class="x-band">
 <div class="x-wrap">
  <h2 class="x-h2">Would you rather not fix these yourself?</h2>
  <p class="x-lead">We run product and vehicle feeds for UK businesses and keep {L["short"]} clean, every day. Start with a free audit of your feed and diagnostics.</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref={BASE}" data-cta="audit">Book a free feed audit</a><a class="btn btn-outline btn-lg" href="/managed-feed-management">The managed service</a></div>
 </div>
</section>
"""
    return _meta(meta) + body


def fragment(path):
    base, rest = path.split("/", 1)
    errs = load(base)
    if rest == "index.html":
        return hub(errs, base)
    by_slug = {e["slug"]: e for e in errs}
    return page(by_slug[rest[:-5]], by_slug, base)


def decoder_index():
    """Compact JSON of every library entry, for the /feed-error-decoder tool (embedded at build time)."""
    out = []
    for base, L in LIBS.items():
        for e in load(base):
            out.append({"slug": e["slug"], "lib": L["crumb"][:-1] if L["crumb"].endswith("s") else L["crumb"],
                        "url": f"/{base}/{e['slug']}", "error": e["error"], "aka": e.get("aka", []),
                        "attribute": e.get("attribute") or "", "summary": _clip(e["summary"], 170)})
    return json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def libs_cards():
    cards = []
    for base, L in LIBS.items():
        n = len(load(base))
        if n:
            cards.append(f'<a class="x-card" href="/{base}"><span class="x-tag">{n} errors</span><h3>{E(L["crumb"])}</h3>'
                         f'<p>{E(L["hub_desc"])}</p><span class="x-more">Browse the library</span></a>')
    return "".join(cards)
