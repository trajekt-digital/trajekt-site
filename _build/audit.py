"""Deep SEO audit of the built site (run after build.py). Read-only; prints a report and writes _build/audit.json.

Checks per page: title/description (length, uniqueness, keyword up front, CTR elements), H1, primary keyword
placement (title, H1, description, first 100 words, an H2, URL) and density, word count, visible FAQ vs FAQPage
schema parity, and JSON-LD validity against the properties Google uses for each rich result type."""
import html
import json
import re
import sys

from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"404.html", "privacy.html", "terms.html"}

STOP = set("a an and or the of for to in on with your you our we is are be by at from how what why when best uk free "
           "guide trajekt fix it vs | : - explained".split())


def text(h):
    h = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r"<(nav|footer)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'<div class="nav-drawer".*?</div>', " ", h, flags=re.S)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))).strip()


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def primary_keyword(title):
    """The phrase before the first ':' or '|' in the title, which is how every title on the site is built."""
    t = html.unescape(title).split("|")[0]
    t = re.split(r":| - ", t)[0]
    return t.strip().lower()


def kw_tokens(k):
    return [w for w in re.findall(r"[a-z0-9_]+", k.lower()) if w not in STOP]


def phrase_count(body, k):
    return len(re.findall(r"\b" + re.escape(k) + r"\b", body, flags=re.I)) if k else 0


def schema_blocks(h):
    out, bad = [], []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            d = json.loads(m.group(1))
        except Exception as ex:  # noqa: BLE001
            bad.append(str(ex)[:80])
            continue
        items = d.get("@graph", [d]) if isinstance(d, dict) else d
        for it in items if isinstance(items, list) else [items]:
            out.append(it)
    return out, bad


REQ = {  # what Google's rich results / knowledge features actually read
    "FAQPage": ["mainEntity"],
    "BreadcrumbList": ["itemListElement"],
    "Article": ["headline", "datePublished", "author", "image"],
    "BlogPosting": ["headline", "datePublished", "author", "image"],
    "TechArticle": ["headline", "datePublished", "author"],
    "HowTo": ["name", "step"],
    "SoftwareApplication": ["name", "offers", "applicationCategory"],
    "WebApplication": ["name", "offers", "applicationCategory"],
    "Organization": ["name", "url", "logo"],
    "Service": ["name", "provider"],
    "Product": ["name"],
    "DefinedTermSet": ["hasDefinedTerm"],
    "CollectionPage": ["name"],
}


def types(it):
    t = it.get("@type")
    return t if isinstance(t, list) else [t]


def audit_page(p):
    h = (ROOT / p).read_text(errors="ignore")
    if 'name="robots" content="noindex' in h:
        return None
    title = strip((re.search(r"<title>(.*?)</title>", h, re.S) or [None, ""])[1])
    desc = html.unescape((re.search(r'<meta name="description" content="([^"]*)"', h) or [None, ""])[1])
    h1s = [strip(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S)]
    h2s = [strip(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", h, re.S)]
    main = h[h.find("<h1"):] if "<h1" in h else h
    body = text(main)
    words = len(body.split())
    first100 = " ".join(body.split()[:100]).lower()
    kw = primary_keyword(title)
    toks = kw_tokens(kw)
    url = "/" + p.replace("index.html", "").replace(".html", "")
    n_phrase = phrase_count(body, kw)
    density = round(100 * n_phrase * max(1, len(kw.split())) / max(words, 1), 2)

    def covers(s):
        s = s.lower()
        return bool(toks) and all(t in s for t in toks)

    blocks, bad = schema_blocks(h)
    tset = Counter(t for it in blocks for t in types(it))
    missing = []
    for it in blocks:
        for t in types(it):
            for r in REQ.get(t, []):
                if not it.get(r):
                    missing.append(f"{t}.{r}")
        if "FAQPage" in types(it):
            for q in it.get("mainEntity", []):
                a = (q.get("acceptedAnswer") or {}).get("text", "")
                if not q.get("name") or not a:
                    missing.append("FAQPage.question/answer")
    # visible FAQ vs schema parity (same parser the build uses)
    import structured
    vis_q = [strip(q) for q, _ in structured.visible_faq(h)]
    sch_q = [q.get("name", "") for it in blocks if "FAQPage" in types(it) for q in it.get("mainEntity", [])]
    norm = lambda s: re.sub(r"\W+", " ", s.lower()).strip()
    sch_n = {norm(q) for q in sch_q}
    vis_n = {norm(q) for q in vis_q}
    faq_only_schema = [q for q in sch_q if norm(q) not in vis_n] if vis_q else sch_q
    faq_only_visible = [q for q in vis_q if norm(q) not in sch_n]
    return dict(
        path=p, url=url, title=title, tlen=len(title), desc=desc, dlen=len(desc), h1=h1s, n_h1=len(h1s), h2=h2s[:12],
        words=words, kw=kw, kw_title_front=title.lower().startswith(kw[:20]) if kw else False,
        kw_h1=any(covers(x) for x in h1s), kw_desc=covers(desc), kw_first100=covers(first100),
        kw_h2=any(covers(x) for x in h2s), kw_url=covers(url.replace("-", " ")), kw_count=n_phrase, density=density,
        schema_types=dict(tset), schema_bad=bad, schema_missing=sorted(set(missing)),
        faq_visible=len(vis_q), faq_schema=len(sch_q), faq_only_schema=faq_only_schema[:5], faq_only_visible=faq_only_visible[:5],
        desc_has_cta=bool(re.search(r"\b(free|get|see|learn|find|check|compare|book|start|fix|try)\b", desc, re.I)),
        desc_has_number=bool(re.search(r"\d", desc)), title_has_number=bool(re.search(r"\d", title)),
    )


def main():
    pages = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("*.html")
                   if not any(x.startswith(("_", ".")) or x == "reports" for x in p.relative_to(ROOT).parts) and p.name not in SKIP
                   and "node_modules" not in p.parts)
    rows = [r for r in (audit_page(p) for p in pages) if r]
    (Path(__file__).parent / "audit.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    n = len(rows)
    dup_t = {k: v for k, v in Counter(r["title"] for r in rows).items() if v > 1}
    dup_d = {k: v for k, v in Counter(r["desc"] for r in rows).items() if v > 1}
    dup_h1 = {k: v for k, v in Counter(r["h1"][0] if r["h1"] else "" for r in rows).items() if v > 1}
    print(f"pages audited: {n}")
    print(f"duplicate titles: {len(dup_t)}  duplicate descriptions: {len(dup_d)}  duplicate H1: {len(dup_h1)}")
    for k in ("kw_title_front", "kw_h1", "kw_desc", "kw_first100", "kw_h2", "kw_url", "desc_has_cta", "desc_has_number", "title_has_number"):
        print(f"  {k:16} {sum(r[k] for r in rows):4}/{n}")
    print("H1 count != 1:", [r["path"] for r in rows if r["n_h1"] != 1][:10])
    wc = sorted(rows, key=lambda r: r["words"])
    print("thinnest pages:", [(r["path"], r["words"]) for r in wc[:12]])
    print("word count buckets:", Counter(("<300" if r["words"] < 300 else "<600" if r["words"] < 600 else "<1000" if r["words"] < 1000 else "<1500" if r["words"] < 1500 else "1500+") for r in rows))
    dens = [r for r in rows if r["kw_count"] and r["density"] > 3]
    print("density > 3% (stuffing risk):", [(r["path"], r["density"]) for r in dens][:10])
    print("primary phrase never in body:", len([r for r in rows if r["kw_count"] == 0]))
    print("schema parse errors:", [(r["path"], r["schema_bad"]) for r in rows if r["schema_bad"]][:5])
    miss = Counter(m for r in rows for m in r["schema_missing"])
    print("schema missing props:", dict(miss))
    tcount = Counter(t for r in rows for t in r["schema_types"])
    print("schema types used:", dict(tcount))
    print("no FAQ at all:", len([r for r in rows if not r["faq_visible"] and not r["faq_schema"]]))
    print("FAQ visible but no schema:", [r["path"] for r in rows if r["faq_visible"] and not r["faq_schema"]][:12])
    print("FAQ schema but not visible:", [r["path"] for r in rows if r["faq_schema"] and r["faq_only_schema"]][:12])
    print("no BreadcrumbList:", len([r for r in rows if "BreadcrumbList" not in r["schema_types"]]))


if __name__ == "__main__":
    main()


def structure():
    """Duplicate content, breadcrumbs, alt text and internal linking across the whole site."""
    pages = sorted(str(p.relative_to(ROOT)) for p in ROOT.rglob("*.html")
                   if not any(x.startswith(("_", ".")) or x == "reports" for x in p.relative_to(ROOT).parts) and p.name != "404.html")
    url = lambda p: "/" + p.replace("index.html", "").replace(".html", "").rstrip("/") if p != "index.html" else "/"
    urls = {url(p): p for p in pages}
    raw = {p: (ROOT / p).read_text(errors="ignore") for p in pages}

    # ---- duplicate content: 5-word shingles of main body (nav/footer/panels stripped), Jaccard
    def body(h):
        h = h[h.find("<h1"):] if "<h1" in h else h
        h = re.sub(r'<section class="(?:x-sec|managed-panel)" data-panel=.*?</section>', " ", h, flags=re.S)   # shared panels
        h = re.sub(r'<section class="x-band".*?</section>', " ", h, flags=re.S)
        return text(h).lower()
    sh = {}
    for p in pages:
        w = re.findall(r"[a-z0-9]+", body(raw[p]))
        sh[p] = {" ".join(w[i:i + 5]) for i in range(max(0, len(w) - 4))}
    pairs = []
    ps = list(pages)
    for i, a in enumerate(ps):
        for b in ps[i + 1:]:
            A, B = sh[a], sh[b]
            if len(A) < 50 or len(B) < 50:
                continue
            j = len(A & B) / len(A | B)
            if j > 0.35:
                pairs.append((round(j, 2), a, b))
    pairs.sort(reverse=True)
    print(f"\nnear-duplicate page pairs (>35% shared 5-word phrases): {len(pairs)}")
    for x in pairs[:25]:
        print("  ", x)

    # ---- breadcrumbs: visible UI + schema, and the schema's last item is this page
    no_ui, no_schema, wrong_last = [], [], []
    for p in pages:
        h = raw[p]
        if p == "index.html":
            continue
        if not re.search(r'class="[^"]*(x-crumb|breadcrumb|crumbs)[^"]*"', h):
            no_ui.append(p)
        bl = [it for it in schema_blocks(h)[0] if "BreadcrumbList" in types(it)]
        if not bl:
            no_schema.append(p)
        else:
            last = bl[0]["itemListElement"][-1]
            item = last.get("item")
            item = item.get("@id") if isinstance(item, dict) else item
            if item and item.replace("https://www.trajekt.co.uk", "").rstrip("/") not in (url(p), url(p) + "/"):
                wrong_last.append((p, item))
    print(f"breadcrumbs: no visible trail {len(no_ui)} {no_ui[:8]}; no schema {len(no_schema)}; last item not this page {len(wrong_last)} {wrong_last[:5]}")

    # ---- images: alt text
    no_alt, empty_alt, total = Counter(), Counter(), 0
    bad_alt = Counter()
    for p in pages:
        for tag in re.findall(r"<img\b[^>]*>", raw[p]):
            total += 1
            m = re.search(r'\balt="([^"]*)"', tag)
            decorative = 'aria-hidden' in tag or 'role="presentation"' in tag
            if not m:
                no_alt[p] += 1
            elif not m.group(1).strip() and not decorative:
                empty_alt[p] += 1
            elif m and re.fullmatch(r"(image|photo|img|picture|logo|icon|\S+\.(jpg|png|webp|svg))", m.group(1).strip(), re.I):
                bad_alt[p] += 1
    # decorative images inside aria-hidden wrappers count as fine
    print(f"images: {total}; missing alt on {sum(no_alt.values())} ({len(no_alt)} pages) {list(no_alt.items())[:6]}; "
          f"empty alt (not marked decorative) {sum(empty_alt.values())} {list(empty_alt.items())[:6]}; filename-style alt {sum(bad_alt.values())}")

    # ---- internal links: inbound counts (body only, nav/footer excluded), orphans, click depth, anchors
    links, anchors = defaultdict(set), defaultdict(Counter)
    nav_links = defaultdict(set)
    generic = Counter()
    for p in pages:
        h = raw[p]
        navpart = "".join(re.findall(r"<nav.*?</nav>|<footer.*?</footer>|<div class=\"nav-drawer\".*?class=\"nav-cta\"", h, re.S))
        bodypart = re.sub(r"<nav.*?</nav>|<footer.*?</footer>|<div class=\"nav-drawer\".*?class=\"nav-cta\"", " ", h, flags=re.S)
        for href in re.findall(r'href="(/[^"#?]*)', navpart):
            nav_links[p].add(href.rstrip("/") or "/")
        for href, a in re.findall(r'<a\b[^>]*href="(/[^"#?]*)[^"]*"[^>]*>(.*?)</a>', bodypart, re.S):
            t = href.rstrip("/") or "/"
            if t in urls and t != url(p):
                links[p].add(t)
                at = strip(a)
                anchors[t][at.lower()] += 1
                if at.lower() in ("click here", "here", "read more", "learn more", "more", "this page"):
                    generic[at.lower()] += 1
    inbound = Counter(t for p in pages for t in links[p])
    orph = sorted(u for u in urls if inbound[u] == 0 and u != "/")
    print(f"internal links (body, excl. nav/footer): {sum(len(v) for v in links.values())} unique page->page links")
    print(f"  pages with 0 in-body inbound links: {len(orph)} {orph[:15]}")
    low = sorted((inbound[u], u) for u in urls if 0 < inbound[u] < 3)
    print(f"  pages with 1-2 in-body inbound links: {len(low)} {low[:15]}")
    outn = sorted((len(links[p]), p) for p in pages)
    print(f"  pages linking out to <3 pages in body: {len([x for x in outn if x[0] < 3])} {outn[:10]}")
    # click depth from home, using every link (nav included), the way a crawler sees it
    allg = {p: {urls[t] for t in (links[p] | nav_links[p]) if t in urls} for p in pages}
    depth, frontier = {"index.html": 0}, ["index.html"]
    while frontier:
        nxt = []
        for p in frontier:
            for q in allg[p]:
                if q not in depth:
                    depth[q] = depth[p] + 1
                    nxt.append(q)
        frontier = nxt
    print(f"  click depth from home: {dict(Counter(depth.values()))}; unreachable: {[p for p in pages if p not in depth][:10]}")
    print(f"  generic anchor text uses: {dict(generic)}")
    one_anchor = [(u, list(c)[0]) for u, c in anchors.items() if len(c) == 1 and sum(c.values()) >= 5]
    print(f"  pages always linked with one identical anchor (5+ links): {len(one_anchor)} {one_anchor[:6]}")
    (Path(__file__).parent / "audit-links.json").write_text(json.dumps(
        {"inbound": dict(inbound), "orphans": orph, "pairs": pairs, "depth": depth}, indent=1))


if __name__ == "__main__" and "--structure" in sys.argv:
    structure()
