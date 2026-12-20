#!/usr/bin/env python3
"""QA gate for the built site. Exit code 1 on any hard failure."""
import json, re, sys, html as htmllib
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
from build import EMO, page_list  # noqa: E402

pages = page_list()
hard, soft = [], []
stats = Counter()
DECOR = re.compile(r"[—→←✓✔✗✘•‣★]|&mdash;|&#8212;|&#8594;|&rarr;|&#10003;")

def strip_code(h):
    h = re.sub(r"<script\b(?![^>]*ld\+json).*?</script>", "", h, flags=re.S | re.I)
    return re.sub(r"<style\b.*?</style>|<!--.*?-->", "", h, flags=re.S | re.I)

def exists(href):
    p = href.split("#")[0].split("?")[0]
    if not p or p == "/":
        return (ROOT / "index.html").exists()
    p = p.lstrip("/")
    cands = [ROOT / p, ROOT / (p + ".html"), ROOT / p / "index.html"]
    return any(c.exists() for c in cands)

from schemacheck import schema_faults  # noqa: E402

titles = Counter()
for path in pages:
    h = (ROOT / path).read_text()
    body = strip_code(h)
    vis = re.sub(r"<[^>]+>", " ", body)
    attrs = " ".join(re.findall(r'(?:content|alt|title|aria-label)="([^"]*)"', body))
    d = DECOR.findall(vis + " " + attrs)
    e = EMO.findall(vis + " " + attrs)
    if d or e:
        hard.append(f"{path}: house-style glyphs {Counter(d + e).most_common(5)}")
    n_h1 = len(re.findall(r"<h1\b", h))
    if path != "404.html" and n_h1 != 1:
        hard.append(f"{path}: {n_h1} h1")
    if path != "404.html" and 'rel="canonical"' not in h:
        hard.append(f"{path}: no canonical")
    if "/style.css" in h:
        hard.append(f"{path}: still references /style.css")
    n_nav, n_foot = h.count('<nav class="nav"'), h.count("<footer")
    if n_nav != 1 or n_foot != 1:
        hard.append(f"{path}: nav/footer count {n_nav}/{n_foot}")
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            ld = json.loads(blk)
        except Exception as ex:
            hard.append(f"{path}: bad JSON-LD ({ex})")
            continue
        for why in schema_faults(ld):
            hard.append(f"{path}: schema {why}")
    for href in re.findall(r'href="(/[^"]*)"', h):
        stats["links"] += 1
        if not exists(href):
            hard.append(f"{path}: broken link {href}")
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    t = htmllib.unescape(t.group(1).strip()) if t else ""
    titles[t] += 1
    md = re.search(r'<meta name="description" content="([^"]*)"', h)
    md = htmllib.unescape(md.group(1)) if md else ""
    if path in ("404.html",) or path.startswith("help/"):
        pass
    if not (30 <= len(t) <= 62):
        soft.append(f"title {len(t):>3}  {path}  {t}")
    if not (110 <= len(md) <= 165):
        soft.append(f"desc  {len(md):>3}  {path}")
    if 'noindex' in h:
        stats["noindex"] += 1

for t, n in titles.items():
    if n > 1:
        hard.append(f"duplicate title x{n}: {t}")

print(f"QA: {len(pages)} pages, {stats['links']} internal links checked, {stats['noindex']} noindex")

# CSS-injected glyphs: any non-ASCII content in the generated CSS must be neutralised by layer.css
_layer = (Path(__file__).parent / "layer.css").read_text()
for _css in (Path(__file__).parent.parent / "assets").glob("trajekt-*.css"):
    _legacy = _css.read_text().split(_layer[:200])[0] if _layer[:200] in _css.read_text() else _css.read_text()
    for _m in re.finditer(r"""([^{}]+)\{[^{}]*content:\s*(['"])([^'"]*)\2""", _legacy):
        if re.search(r'[^\x00-\x7f]', _m.group(3)):
            _sel = _m.group(1).strip().split("}")[-1].strip()
            if _sel not in _layer:
                hard.append(f"css glyph not overridden: {_sel} -> {_m.group(3)!r}")
print(f"HARD FAILURES: {len(hard)}")
for x in hard[:60]:
    print("  " + x)
print(f"length warnings: {len(soft)}")
for x in soft[:80]:
    print("  " + x)
sys.exit(1 if hard else 0)
