"""Product feed glossary: /product-feed-glossary, generated from _build/data/glossary.json.
One page, A to Z, every term anchored (#slug) and linked to the page that covers it in depth.
DefinedTermSet schema so search engines and AI answer engines can cite individual definitions."""
import html
import json
import re
from pathlib import Path

DATA = Path(__file__).parent / "data" / "glossary.json"
SITE = "https://www.trajekt.co.uk"
PATH = "product-feed-glossary.html"
E = lambda s: html.escape(s or "", quote=True)


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def load():
    return json.loads(DATA.read_text())["terms"] if DATA.exists() else []


def paths():
    return [PATH] if load() else []


def fragment(path):
    terms = sorted(load(), key=lambda x: x["term"].lower().lstrip("_"))
    letters = {}
    for t in terms:
        letters.setdefault(t["term"].lstrip("_")[0].upper(), []).append(t)
    meta = {
        "title": "Product Feed Glossary: Feed Terms Explained A to Z | Trajekt",
        "description": f"{len(terms)} product feed terms explained in plain English, from GTIN and item_group_id to custom labels, supplemental feeds and vehicle ads. UK focused.",
        "path": "/product-feed-glossary",
        "breadcrumb": [["Home", "/"], ["Product feed glossary", "/product-feed-glossary"]],
        "schema": [{"@type": "DefinedTermSet", "@id": f"{SITE}/product-feed-glossary#terms", "name": "Product feed glossary",
                    "inLanguage": "en-GB", "dateModified": "2026-12-14",
                    "hasDefinedTerm": [{"@type": "DefinedTerm", "@id": f"{SITE}/product-feed-glossary#{slug(t['term'])}",
                                        "name": t["term"], "description": t["def"],
                                        "inDefinedTermSet": f"{SITE}/product-feed-glossary#terms"} for t in terms]}],
    }
    nav = "".join(f'<a href="#letter-{k.lower()}">{k}</a>' for k in sorted(letters))
    blocks = []
    for k in sorted(letters):
        items = "".join(
            f'<div class="x-term" id="{slug(t["term"])}"><h3>{E(t["term"])}</h3><p>{E(t["def"])}</p>'
            + ('<p class="x-term-links">' + " ".join(f'<a href="{E(u)}">{E(n)}</a>' for n, u in t.get("links", [])) + "</p>" if t.get("links") else "")
            + "</div>" for t in letters[k])
        blocks.append(f'<div class="x-letter" id="letter-{k.lower()}"><h2 class="x-h2">{k}</h2><div class="x-terms">{items}</div></div>')
    body = f"""<section class="x-hero">
 <div class="x-wrap">
  {{{{BREADCRUMB}}}}
  <span class="pill"><span class="d"></span>{len(terms)} terms</span>
  <h1 class="x-h1">Product feed glossary.</h1>
  <p class="x-lead">The terms you meet when running product and vehicle feeds for Google, Meta, Awin and AI shopping, explained in plain English, with a link to the page that covers each one in depth.</p>
 </div>
</section>
<section class="x-sec">
 <div class="x-wrap">
  <nav class="x-az" aria-label="Glossary letters">{nav}</nav>
  {"".join(blocks)}
 </div>
</section>
<section class="x-band">
 <div class="x-wrap">
  <h2 class="x-h2">Would you rather not learn all of this?</h2>
  <p class="x-lead">We run product and vehicle feeds for UK businesses, so you do not have to. Start with a free audit of your feed.</p>
  <div class="x-cta"><a class="btn btn-primary btn-lg" href="/feed-audit?ref=product-feed-glossary" data-cta="audit">Get a free feed audit</a><a class="btn btn-outline btn-lg" href="/feed-error-decoder">Feed error decoder</a></div>
 </div>
</section>
"""
    return "<!--META\n" + json.dumps(meta, ensure_ascii=False, indent=1) + "\n-->\n" + body
