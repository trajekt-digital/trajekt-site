"""Google Merchant Center error library: one page per product issue, plus a hub.

Data: _build/data/gmc-errors.json (researched from Google Merchant Center Help; sources listed per entry).
Pages: /merchant-center-errors (hub) and /merchant-center-errors/<slug>. Fragments use the bespoke
<!--META--> format, so shell.py wraps them exactly like hand-built pages.
"""
import html
import json
from pathlib import Path

DATA = Path(__file__).parent / "data" / "gmc-errors.json"
SITE = "https://www.trajekt.co.uk"
BASE = "merchant-center-errors"
HUB_PATH = f"{BASE}/index.html"
SEV_LABEL = {"disapproved": "Disapproved", "limited performance": "Limited performance",
             "warning": "Warning", "account suspension": "Account suspension"}
SEV_ORDER = ["account suspension", "disapproved", "limited performance", "warning"]
E = lambda s: html.escape(s or "", quote=True)


def load():
    if not DATA.exists():
        return []
    return json.loads(DATA.read_text())["errors"]


def paths():
    errs = load()
    if not errs:
        return []
    return [HUB_PATH] + [f"{BASE}/{e['slug']}.html" for e in errs]


def _clip(s, n):
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "."


TITLE_OVERRIDE = {
    "inconsistent-language": "Inconsistent Language Error in Merchant Center | Trajekt",
    "missing-apparel-attributes": "Missing Size, Color, Gender, Age Group: Fix It | Trajekt",
    "missing-variant-attribute": "Missing Variant Attribute Value: How to Fix It | Trajekt",
    "automatic-updates-mismatched-price": "Automatic Item Updates Mismatched Price: Fix | Trajekt",
}


def _title(e):
    err = e["error"]
    if e["slug"] in TITLE_OVERRIDE:
        return TITLE_OVERRIDE[e["slug"]]
    for t in (f"{err} in Merchant Center: How to Fix | Trajekt", f"{err}: How to Fix It | Trajekt",
              f"Fix {err} in Merchant Center | Trajekt", f"{err}: Fix | Trajekt"):
        if 30 <= len(t) <= 62:
            return t
    return _clip(err, 50) + " | Trajekt"


def _desc(e):
    tail = " Causes, step-by-step fixes and feed examples."
    s = e["summary"].strip()
    d = s + tail
    if len(d) > 160:
        d = s if len(s) <= 160 else _clip(s, 158)
    if len(d) < 110:
        d = (d + " Fix it in Merchant Center and stop it coming back.")[:165]
    return d


def _meta(obj):
    return "<!--META\n" + json.dumps(obj, ensure_ascii=False, indent=1) + "\n-->\n"


def _li(items):
    return "".join(f"<li>{E(x)}</li>" for x in items)


def page(e, by_slug):
    slug, err = e["slug"], e["error"]
    path = f"/{BASE}/{slug}"
    sev = SEV_LABEL.get(e.get("severity", ""), e.get("severity", "").capitalize())
    attr = e.get("attribute") or ""
    faq = [
        {"@type": "Question", "name": f"What does {err} mean in Google Merchant Center?",
         "acceptedAnswer": {"@type": "Answer", "text": e["summary"]}},
        {"@type": "Question", "name": f"How do I fix {err}?",
         "acceptedAnswer": {"@type": "Answer", "text": " ".join(f"{i + 1}. {s}" for i, s in enumerate(e["fix_steps"]))}},
    ]
    meta = {
        "title": _title(e), "description": _desc(e), "path": path,
        "breadcrumb": [["Home", "/"], ["Merchant Center errors", f"/{BASE}"], [err, path]],
        "schema": [
            {"@type": "TechArticle", "@id": f"{SITE}{path}#article", "headline": f"{err}: what it means and how to fix it",
             "about": "Google Merchant Center product issue", "dateModified": "2026-12-14", "inLanguage": "en-GB",
             "author": {"@id": f"{SITE}/#organization"}, "publisher": {"@id": f"{SITE}/#organization"},
             "isBasedOn": e.get("sources", [])},
            {"@type": "FAQPage", "mainEntity": faq},
        ],
    }
    facts = [("Status", sev or "Issue"), ("Attribute", attr or "Account or page level"),
             ("Where it shows", "Products, Needs attention"), ("Affects", "Shopping ads and free listings")]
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
  <span class="pill"><span class="d"></span>Merchant Center error library</span>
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
  <div class="x-callout">{{{{ICON:shield}}}}<div><strong>How we handle it:</strong> {E(e.get("trajekt_help", ""))} <a href="/managed-feed-management">See the managed service</a>.</div></div>
  <p class="x-micro" style="margin-top:26px">Based on Google Merchant Center Help: {src}</p>
 </div>
</section>
{f'''<section class="x-sec alt">
 <div class="x-wrap">
  <p class="x-eyebrow">Related</p><h2 class="x-h2">Errors that often come with this one.</h2>
  <div class="x-grid3" style="margin-top:28px">{rel_html}</div>
  <p style="margin-top:28px"><a class="x-more" href="/{BASE}">All Merchant Center errors</a></p>
 </div>
</section>''' if rel_html else ''}
<section class="x-band">
 <div class="x-wrap">
  <h2 class="x-h2">Tired of chasing feed errors?</h2>
  <p class="x-lead">A specialist reviews your Merchant Center diagnostics and feed, line by line, and tells you exactly what to fix. Free, with no obligation.</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref={BASE}/{slug}" data-cta="audit">Book a free feed audit</a><a class="btn btn-outline btn-lg" href="/product-feed-errors">Product feed errors guide</a></div>
 </div>
</section>
"""
    return _meta(meta) + body


def hub(errs):
    groups = []
    for sev in SEV_ORDER + sorted({e.get("severity", "") for e in errs} - set(SEV_ORDER)):
        items = [e for e in errs if e.get("severity", "") == sev]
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
        "title": "Google Merchant Center Errors: Fix Guide Library | Trajekt",
        "description": "Every common Google Merchant Center product issue explained: what each error means, why it happens and step-by-step fixes, with feed examples. UK focused.",
        "path": f"/{BASE}",
        "breadcrumb": [["Home", "/"], ["Merchant Center errors", f"/{BASE}"]],
        "schema": [{"@type": "CollectionPage", "@id": f"{SITE}/{BASE}#page", "name": "Google Merchant Center error library",
                    "inLanguage": "en-GB", "dateModified": "2026-12-14",
                    "mainEntity": {"@type": "ItemList", "itemListElement": items}}],
    }
    body = f"""<section class="x-hero">
 <div class="x-wrap">
  {{{{BREADCRUMB}}}}
  <span class="pill"><span class="d"></span>{len(errs)} errors explained</span>
  <h1 class="x-h1">Google Merchant Center errors, explained and fixed.</h1>
  <p class="x-lead">Look up the exact issue Merchant Center is showing you. Each page explains what it means, why it happens, how to fix it step by step and how to stop it coming back, based on Google's own help documentation.</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref={BASE}" data-cta="audit">Get a free feed audit</a><a class="btn btn-outline btn-lg" href="/product-feed-errors">Product feed errors guide</a></div>
 </div>
</section>
<section class="x-sec">
 <div class="x-wrap">
  <div class="x-callout" style="margin-top:0">{{{{ICON:book}}}}<div><strong>Where to find your issues:</strong> in Merchant Center, open <strong>Products</strong> and filter to <strong>Needs attention</strong>. Each issue names the attribute involved in square brackets, for example <code>[gtin]</code> or <code>[price]</code>. Match that text to the list below.</div></div>
  {"".join(groups)}
 </div>
</section>
<section class="x-band">
 <div class="x-wrap">
  <h2 class="x-h2">Would you rather not fix these yourself?</h2>
  <p class="x-lead">We run product feeds for UK brands and keep Merchant Center clean, every day. Start with a free audit of your feed and diagnostics.</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref={BASE}" data-cta="audit">Book a free feed audit</a><a class="btn btn-outline btn-lg" href="/managed-feed-management">The managed service</a></div>
 </div>
</section>
"""
    return _meta(meta) + body


def fragment(path):
    errs = load()
    if path == HUB_PATH:
        return hub(errs)
    slug = path[len(BASE) + 1:-5]
    by_slug = {e["slug"]: e for e in errs}
    return page(by_slug[slug], by_slug)
