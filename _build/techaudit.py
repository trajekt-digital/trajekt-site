#!/usr/bin/env python3
"""Full technical SEO audit of every built page (20 Dec 2026).

python3 _build/techaudit.py             offline: every page, every check
python3 _build/techaudit.py --live      also fetches every sitemap URL, redirect and image on www.trajekt.co.uk
python3 _build/techaudit.py --external  also checks every external link once

One block per check with the pages affected. A check with no block passed.
"""
import html as H, json, re, struct, subprocess, sys, urllib.parse
from collections import Counter, defaultdict, deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.trajekt.co.uk"
sys.path.insert(0, str(Path(__file__).parent))
ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
from build import page_list  # noqa: E402
from schemacheck import schema_faults  # noqa: E402

F = defaultdict(list)          # check -> [(page, detail)]
bad = lambda check, page, detail="": F[check].append((page, str(detail)[:170]))
PAGES = [p for p in page_list()]
SRC = {p: (ROOT / p).read_text() for p in PAGES}
VC = json.loads((ROOT / "vercel.json").read_text())
REDIR = {r["source"]: r["destination"] for r in VC.get("redirects", [])}


def url_of(p):
    u = "/" + p[:-5]
    return "/" if u == "/index" else (u[:-6] if u.endswith("/index") else u)


PATHS = {url_of(p): p for p in PAGES}


def meta(h, attr, name):
    m = re.search(rf'<meta\s+{attr}="{re.escape(name)}"\s+content="([^"]*)"', h) or \
        re.search(rf'<meta\s+content="([^"]*)"\s+{attr}="{re.escape(name)}"', h)
    return H.unescape(m.group(1)) if m else None


def plain(x):
    x = re.sub(r"<(script|style|svg)\b.*?</\1>|<!--.*?-->", " ", x, flags=re.S)
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


def content(h):
    a = h.find("<main")
    a = a if a >= 0 else h.find("<h1")
    ends = [x for x in (h.find('class="fcp"'), h.rfind("<footer")) if x > a]
    return h[a:min(ends)] if ends else h[a:]


def img_size(path):
    b = path.read_bytes()[:400000]
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", b[16:24])
    if b[:2] == b"\xff\xd8":
        i = 2
        while i < len(b) - 9:
            if b[i] != 0xFF:
                i += 1
                continue
            if b[i + 1] in (0xC0, 0xC1, 0xC2):
                hh, ww = struct.unpack(">HH", b[i + 5:i + 9])
                return ww, hh
            i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        if b[12:16] == b"VP8X":
            return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
        if b[12:16] == b"VP8 ":
            return struct.unpack("<H", b[26:28])[0] & 0x3FFF, struct.unpack("<H", b[28:30])[0] & 0x3FFF
        if b[12:16] == b"VP8L":
            n = int.from_bytes(b[21:25], "little")
            return (n & 0x3FFF) + 1, ((n >> 14) & 0x3FFF) + 1
    return None


# ── per page ────────────────────────────────────────────────────────────────
titles, descs, h1s = defaultdict(list), defaultdict(list), defaultdict(list)
inl, out, ext, imgs = defaultdict(set), defaultdict(set), defaultdict(set), defaultdict(set)
shingles, anchors = {}, defaultdict(Counter)
IDS = {p: set(re.findall(r'\bid="([^"]+)"', h)) for p, h in SRC.items()}
for p, h in SRC.items():
    u, is404 = url_of(p), p == "404.html"
    head = h[:h.find("</head>")]
    t = re.findall(r"<title>(.*?)</title>", head, re.S)
    if len(t) != 1:
        bad("title count is not 1", p, len(t))
    t = H.unescape(t[0].strip()) if t else ""
    d = meta(head, "name", "description") or ""
    titles[t].append(p)
    descs[d].append(p)
    if not is404:
        if not 30 <= len(t) <= 62: bad("title length outside 30-62", p, f"{len(t)} {t}")
        if not 110 <= len(d) <= 162: bad("meta description length outside 110-162", p, f"{len(d)} {d}")
    for name in ("description", "viewport", "robots"):
        n = len(re.findall(rf'<meta\s+name="{name}"', head))
        if n > 1 or (n == 0 and name != "robots"): bad(f"meta {name} count", p, n)
    if not re.search(r'<html[^>]*lang="en(-GB)?"', h): bad("html lang missing", p)
    if not re.search(r'<meta charset="?utf-8"?', head[:3500], re.I): bad("charset missing or late", p)
    canon = re.findall(r'<link\s+rel="canonical"\s+href="([^"]+)"', head)
    want = SITE + (u if u != "/" else "/")
    if not is404 and [c.rstrip('/') for c in canon] != [want.rstrip('/')]: bad("canonical is not this page's own URL", p, canon)
    rb = meta(head, "name", "robots") or ""
    if "noindex" in rb and not is404: bad("noindex", p, rb)
    # social
    for k in ("og:title", "og:description", "og:url", "og:image", "og:type", "og:site_name"):
        v = meta(head, "property", k)
        if not v and not is404: bad(f"{k} missing", p)
        if k == "og:url" and v and not is404 and v.rstrip("/") != want.rstrip("/"): bad("og:url differs from canonical", p, v)
        if k == "og:image" and v and not is404:
            if not v.startswith(SITE + "/"): bad("og:image not absolute", p, v)
            else:
                fp = ROOT / v[len(SITE) + 1:].split("?")[0]
                if not fp.exists(): bad("og:image file missing", p, v)
                elif img_size(fp) not in ((1200, 630), (2400, 1260)): bad("og:image not 1200x630", p, f"{v} {img_size(fp)}")
    if not meta(head, "name", "twitter:card") and not is404: bad("twitter:card missing", p)
    # headings
    hs = [(int((re.search(r'aria-level="(\d)"', at) or [0, a])[1]), plain(b)) for a, at, b in re.findall(r"<h([1-6])\b([^>]*)>(.*?)</h\1>", h[h.find("<h1"):h.rfind("<footer")], re.S)]
    n1 = [x for l, x in hs if l == 1]
    if len(n1) != 1: bad("h1 count is not 1", p, n1)
    elif not is404: h1s[n1[0].lower()].append(p)
    prev = 1
    for l, x in hs:
        if not x: bad("empty heading", p, f"h{l}")
        if l > prev + 1:
            bad("heading level skipped", p, f"h{prev} to h{l}: {x[:60]}")
            break
        prev = l
    # ids
    dup = [k for k, n in Counter(re.findall(r'\bid="([^"]+)"', re.sub(r"<script\b.*?</script>", "", h, flags=re.S))).items() if n > 1]
    if dup: bad("duplicate id attributes", p, dup[:6])
    # schema
    types = set()
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            ld = json.loads(blk)
        except Exception as e:  # noqa: BLE001
            bad("JSON-LD does not parse", p, e)
            continue
        for w in schema_faults(ld): bad("structured data fault", p, w)
        st = [ld]
        while st:
            x = st.pop()
            if isinstance(x, list): st += x
            elif isinstance(x, dict):
                ty = x.get("@type")
                types |= set(ty if isinstance(ty, list) else [ty])
                if ty == "BreadcrumbList" and x.get("itemListElement"):
                    last = x["itemListElement"][-1].get("item")
                    if last and last.rstrip("/") != want.rstrip("/"): bad("breadcrumb does not end on this page", p, last)
                    for e in x["itemListElement"]:
                        q = urllib.parse.urlparse(e.get("item") or "").path.rstrip("/") or "/"
                        if q not in PATHS: bad("breadcrumb links to a page that does not exist", p, e.get("item"))
                if ty == "Question":
                    qn = re.sub(r"\W+", "", (x.get("name") or "").lower())
                    if qn and qn not in re.sub(r"\W+", "", plain(h).lower()): bad("FAQ schema question not visible on page", p, x.get("name"))
                st += list(x.values())
    if not is404 and u != "/" and "BreadcrumbList" not in types: bad("no breadcrumb schema", p)
    if not is404 and len(types - {None}) < 2: bad("almost no schema", p, types)
    # links
    body = content(h)
    vis = re.sub(r"<script\b.*?</script>|<!--.*?-->", "", h, flags=re.S)
    bodyvis = re.sub(r"<script\b.*?</script>|<!--.*?-->", "", body, flags=re.S)
    for scope, frag in (("all", vis), ("body", bodyvis)):
        for tag, txt in re.findall(r"(<a\b[^>]*>)(.*?)</a>", frag, re.S):
            m = re.search(r'\bhref="([^"]*)"', tag)
            if not m:
                if scope == "all": bad("link without href", p, tag)
                continue
            href = H.unescape(m.group(1)).strip()
            name = plain(txt) or (re.search(r'aria-label="([^"]+)"', tag) or [None, ""])[1] or (re.search(r'alt="([^"]+)"', txt) or [None, ""])[1]
            if scope == "all" and not name: bad("link with no text", p, href)
            if scope == "body" and name.lower() in {"click here", "here", "read more", "learn more", "more", "this page", "link"}:
                bad("vague link text", p, f"{name} -> {href}")
            if href.startswith(("mailto:", "tel:")): continue
            if href.startswith("http://"): bad("insecure http link", p, href)
            pr = urllib.parse.urlparse(urllib.parse.urljoin(SITE + u, href))
            if pr.netloc == "www.trajekt.co.uk" or pr.netloc == "trajekt.co.uk":
                q = pr.path.rstrip("/") or "/"
                if pr.path != "/" and pr.path.endswith("/"): bad("internal link with trailing slash (redirects)", p, href)
                if q.endswith(".html") or q == "/index": bad("internal link to .html (redirects)", p, href)
                if pr.netloc == "trajekt.co.uk": bad("internal link to non-www (redirects)", p, href)
                if q in REDIR: bad("internal link to a redirect", p, href)
                elif q not in PATHS and not (ROOT / q.lstrip("/")).is_file(): bad("broken internal link", p, href)
                elif pr.fragment and q in PATHS and "=" not in pr.fragment and urllib.parse.unquote(pr.fragment) not in IDS[PATHS[q]]:
                    bad("link to a #section that does not exist", p, href)
                if pr.query and scope == "all" and "utm" not in pr.query: bad("internal link with a query string (crawlable duplicate)", p, href)
                if scope == "body" and q in PATHS and q != u:
                    inl[q].add(u); anchors[q][name[:70].lower()] += 1
                if q in PATHS and q != u: out[u].add(q)
            elif pr.scheme.startswith("http"):
                ext[href.split("#")[0]].add(p)
                if 'target="_blank"' in tag and "noopener" not in tag: bad("target=_blank without noopener", p, href)
    # images
    first = True
    for tag in re.findall(r"<img\b[^>]*>", vis):
        g = lambda a: (re.search(rf'\b{a}="([^"]*)"', tag) or [None, None])[1]
        s = H.unescape(g("src") or "")
        if g("alt") is None: bad("image without alt attribute", p, s)
        if not (g("width") and g("height")) and "style=" not in tag: bad("image without width and height (layout shift)", p, s)
        if s.startswith("/"):
            fp = ROOT / s.lstrip("/").split("?")[0]
            if not fp.exists(): bad("image file missing", p, s)
            else: imgs[s].add(p)
    # weight, words, mixed content
    if len(h.encode()) > 400_000: bad("HTML over 400 KB", p, f"{len(h.encode()) // 1024} KB")
    if re.search(r'(?:src|srcset)="http://', h): bad("mixed content", p)
    words = plain(body).split()
    if len(words) < 300 and not is404: bad("under 300 words", p, len(words))
    w = [x.lower() for x in words]
    shingles[p] = {hash(" ".join(w[i:i + 6])) for i in range(max(0, len(w) - 5))}
    for m in re.findall(r"\{\{[A-Z_:]+\}\}|lorem ipsum|\bTODO\b|\bundefined\b(?! )", plain(h)): bad("leftover placeholder", p, m)
    if re.search(r"<(iframe|object|embed)\b(?![^>]*title=)", vis): bad("iframe without title", p)
    for tag in re.findall(r"<(?:input|select|textarea)\b[^>]*>", vis):
        if re.search(r'type="(hidden|submit|button)"', tag): continue
        i = (re.search(r'\bid="([^"]+)"', tag) or [None, None])[1]
        if "aria-label" not in tag and not (i and f'for="{i}"' in vis) and not re.search(r"<label\b[^>]*>(?:(?!</label>).)*" + re.escape(tag), vis, re.S):
            bad("form field without label", p, tag)

for name, dct in (("title", titles), ("meta description", descs), ("h1", h1s)):
    for k, v in dct.items():
        if len(v) > 1: bad(f"duplicate {name}", v[0], f"{v[1:4]} {k[:70]}")
# crawl depth, orphans
depth, dq = {"/": 0}, deque(["/"])
while dq:
    x = dq.popleft()
    for y in out[x]:
        if y not in depth:
            depth[y] = depth[x] + 1
            dq.append(y)
for u, p in PATHS.items():
    if p == "404.html": continue
    if u not in depth: bad("orphan: no link path from the homepage", p)
    elif depth[u] > 3: bad("deeper than 3 clicks", p, depth[u])
    if len(inl[u]) < 3 and u != "/": bad("fewer than 3 pages link to it from their content", p, sorted(inl[u]))
# near duplicates (share of six-word runs in common)
ps = [p for p in PAGES if p != "404.html"]
for i, a in enumerate(ps):
    for b in ps[i + 1:]:
        A, B = shingles[a], shingles[b]
        if A and B:
            j = len(A & B) / min(len(A), len(B))
            if j > 0.45: bad("near-duplicate content (over 45% shared)", a, f"{b} {j:.0%}")
# sitemap
sm = (ROOT / "sitemap.xml").read_text()
locs = [x if x != SITE else SITE + "/" for x in re.findall(r"<loc>([^<]+)</loc>", sm)]
wantset = {SITE + (u if u != "/" else "/") for u, p in PATHS.items() if p != "404.html"}
for x in sorted(wantset - set(locs)): bad("page missing from sitemap", x)
for x in sorted(set(locs) - wantset): bad("sitemap URL is not a page", x)
if len(locs) != len(set(locs)): bad("sitemap duplicates", "sitemap.xml")
# redirects
for s, d0 in REDIR.items():
    if ":" in s: continue
    q = urllib.parse.urlparse(d0).path.rstrip("/") or "/"
    if q in REDIR: bad("redirect chain", s, f"{d0} -> {REDIR[q]}")
    elif q not in PATHS and not d0.startswith("http"): bad("redirect to a missing page", s, d0)
    if s in PATHS: bad("redirect source is also a page", s, d0)
# image weight
for s, pp in imgs.items():
    k = (ROOT / s.lstrip("/").split("?")[0]).stat().st_size // 1024
    if k > 250: bad("image over 250 KB", s, f"{k} KB on {len(pp)} pages")


def get(u):
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-m", "25", "-A", "Mozilla/5.0 (compatible; link-check)", "-w", "%{http_code} %{redirect_url} %{time_starttransfer}", u],
                       capture_output=True, text=True).stdout.split(" ")
    return u, r[0], r[1], float(r[2] or 0)


if "--live" in ARGS:
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(get, sorted(set(locs))))
        slow = [r for r in res if r[3] > 1.2]
        for u, c, rd, s in res:
            if c != "200": bad("LIVE: sitemap URL does not return 200", u, f"{c} {rd}")
        for u, c, rd, s in slow: bad("LIVE: first byte over 1.2s", u, f"{s:.2f}s")
        for (u, c, rd, s), (src, d0) in zip(ex.map(get, [SITE + s for s in REDIR if ":" not in s]), [(s, d) for s, d in REDIR.items() if ":" not in s]):
            if c not in ("301", "308"): bad("LIVE: redirect is not permanent", u, c)
            elif rd.rstrip("/") != urllib.parse.urljoin(SITE, d0).rstrip("/"): bad("LIVE: redirect goes elsewhere", u, rd)
        for u, c, rd, s in ex.map(get, [SITE + s for s in imgs]):
            if c != "200": bad("LIVE: image does not load", u, c)
    print(f"live: {len(res)} pages, median first byte {sorted(r[3] for r in res)[len(res) // 2]:.2f}s")
if "--external" in ARGS:
    with ThreadPoolExecutor(10) as ex:
        for u, c, rd, s in ex.map(get, sorted(ext)):
            if c in ("404", "410", "000") or c.startswith("5"): bad("EXTERNAL: dead or failing link", u, f"{c} on {sorted(ext[u])[:3]}")
    print(f"external: {len(ext)} links")

print(f"TECH AUDIT: {len(PAGES)} pages, {len(locs)} in sitemap, {len(REDIR)} redirects, {len(imgs)} images, {len(ext)} external links")
for k in sorted(F, key=lambda k: -len(F[k])):
    print(f"\n## {k}: {len(F[k])}")
    for a, b in F[k][:int(next((x.split('=')[1] for x in ARGS if x.startswith('--max=')), 12))]:
        print(f"   {a}  {b}")
