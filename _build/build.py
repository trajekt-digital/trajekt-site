#!/usr/bin/env python3
"""Trajekt 2026 site build.

Reads every page from git ref BASE (the untouched live site on `main`), applies the 2026
design system, chrome, CTAs and house-style cleanup, and writes the result into the working
tree. Bespoke pages live in _build/pages/ and override the base source. Re-running is safe:
output is always regenerated from BASE + _build sources, never from previous output.

  python3 _build/build.py            # build everything
  python3 _build/build.py --check    # build, then run the QA gate
"""
import json, os, re, subprocess, sys, html as htmllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import chrome  # noqa: E402
import shell  # noqa: E402
import images  # noqa: E402
import errors  # noqa: E402
import glossary  # noqa: E402
import structured  # noqa: E402
import dms  # noqa: E402
import related  # noqa: E402
import faqx  # noqa: E402
import corrections  # noqa: E402
import claims  # noqa: E402
import helpfix  # noqa: E402
import truth  # noqa: E402
import llms  # noqa: E402
CORR_MISS = []

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "_build"
# Source pages = the pre-2026 live site. main now holds BUILT output (deployed 2026-12-14), so never read main.
BASE = os.environ.get("TRAJEKT_BASE", "8ea369d")
VER = "2026c"
CSS_PATH = f"/assets/trajekt-{VER}.css"
JS_PATH = f"/assets/trajekt-{VER}.js"
AUDIT_API = "https://app.trajekt.co.uk/api/audit-request"


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout


def base_file(path):
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout.decode("utf-8")


# ══ Colour transform (light legacy palette -> Direction A) ═══════════════════════
TEXT = {"#1a1a18": "#f3f4f7", "#6b6b68": "#bfc2cb", "#767674": "#8a8d97", "#a8a8a5": "#7a7d87", "#4f6bcd": "#a79dff",
        "#7c5cbf": "#c4b5fd", "#92600a": "#f0b45a", "#b91c1c": "#ef7d68", "#2d2d6b": "#c9c2ff", "#b8a9e8": "#c4b5fd",
        "#7ec8e3": "#a79dff", "#d0d0ce": "#5d6069", "#e5e5e3": "#3a3b42", "#333": "#d6d8de", "#333333": "#d6d8de",
        "#555": "#bfc2cb", "#666": "#a9acb5", "#999": "#8a8d97", "#5dcaa5": "#6fd3a1", "#0d2b36": "#ffffff", "#4dffa8": "#c4bcff", "#28ca41": "#6fd3a1",
        "var(--card)": "#ffffff", "var(--card2)": "#ffffff", "var(--bg)": "#ffffff"}
BG = {"#fff": "#101014", "#ffffff": "#101014", "#f7f7f5": "#15161b", "#f2f2f0": "#08080a", "#fafaf8": "#121217",
      "#fafafa": "#121217", "#f5f5f3": "#121217", "#1a1a18": "#1b1b22", "#eef2ff": "rgba(111,99,255,.12)",
      "#f3eeff": "rgba(171,159,255,.10)", "#c7d2f8": "rgba(171,159,255,.28)", "#4f6bcd": "#6f63ff", "#7c5cbf": "#7d6cff",
      "#fff8ec": "rgba(240,180,90,.10)", "#fff0f0": "rgba(239,125,104,.10)", "#e5e5e3": "rgba(255,255,255,.08)",
      "#d0d0ce": "rgba(255,255,255,.16)", "#7ec8e3": "#6f63ff", "#2d2d6b": "#1d1a3d", "#92600a": "#b8862f",
      "#b91c1c": "#c2553f", "#f0fdf4": "rgba(87,200,146,.10)", "#ecfdf5": "rgba(87,200,146,.10)",
      "var(--ink)": "var(--ink-bg)", "var(--t1)": "var(--ink-bg)", "var(--blue)": "var(--accent)",
      "var(--purple)": "#7d6cff", "var(--green)": "#2f9e6e", "var(--amber)": "#b8862f", "var(--red)": "#c2553f"}
BORDER = {"#e5e5e3": "rgba(255,255,255,.08)", "#d0d0ce": "rgba(255,255,255,.16)", "#c7d2f8": "rgba(171,159,255,.28)",
          "#4f6bcd": "#6f63ff", "#1a1a18": "rgba(255,255,255,.22)", "#eef2ff": "rgba(111,99,255,.2)", "#7ec8e3": "#6f63ff",
          "#fff": "rgba(255,255,255,.14)", "#ffffff": "rgba(255,255,255,.14)", "var(--ink)": "rgba(255,255,255,.3)",
          "#f7f7f5": "rgba(255,255,255,.06)", "#f2f2f0": "rgba(255,255,255,.06)"}
COLOR_TOKEN = re.compile(r"#[0-9a-fA-F]{3,8}\b|var\(--[a-z0-9-]+\)")


def _map_value(prop, val):
    p = prop.lower()
    if p.startswith("background"):
        table = BG
    elif p.startswith("border") or p.startswith("outline") and p != "outline-color" or p in ("box-shadow", "column-rule"):
        table = BORDER
    else:
        table = TEXT
    val = COLOR_TOKEN.sub(lambda m: table.get(m.group(0).lower(), m.group(0)), val)
    val = re.sub(r"rgba\(\s*79\s*,\s*107\s*,\s*205\s*,", "rgba(111,99,255,", val)
    if p == "box-shadow":
        val = re.sub(r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*\.0?\d+\s*\)", "rgba(0,0,0,.35)", val)
    return val


DECL = re.compile(r"(?P<prop>-?[a-zA-Z][a-zA-Z-]*)\s*:\s*(?P<val>[^;{}\"]+)")


def transform_css(css):
    # only touch declarations inside rule blocks / attribute values
    return DECL.sub(lambda m: f"{m.group('prop')}:{_map_value(m.group('prop'), m.group('val'))}", css)


def transform_svg_attrs(h):
    def f(m):
        attr, col = m.group(1), m.group(2)
        if col.lower() in ("#fff", "#ffffff", "none", "currentcolor"):
            return m.group(0)
        return f'{attr}="{TEXT.get(col.lower(), col)}"'
    return re.sub(r'\b(fill|stroke|stop-color)="(#[0-9a-fA-F]{3,8})"', f, h)


# ══ House-style text cleanup (no emoji, no em dashes, no decorative glyphs) ══════
EMO_CHARS = (r"\U0001F000-\U0001FAFF☀-➿⬀-⯿←-⇿✓✔✗✘"
             r"★☆▶►⭐⏰-⏿⌚⌛")
EMO = re.compile(rf"(?:[\U0001F1E6-\U0001F1FF]{{2}}|[{EMO_CHARS}](?:️|‍[{EMO_CHARS}]️?)*)️?")
TICKS = {"✓", "✔", "✅"}
CROSSES = {"✗", "✘", "✖", "✕", "❌"}
ARROWS = re.compile(r"[←-⇿⟶➜➔]")
ENTITY_FIX = {"&mdash;": "—", "&rarr;": "→", "&larr;": "←", "&check;": "✓", "&bull;": "•",
              "&#8212;": "—", "&#x2014;": "—"}
KEEP_ENTITY = {8211, 8216, 8217, 8220, 8221, 8230, 8250, 8249, 163, 169, 174, 8482, 215, 247, 176, 8364, 160, 38, 60, 62, 34, 39}


def decode_glyph_entities(s):
    for k, v in ENTITY_FIX.items():
        s = s.replace(k, v)

    def dec(m):
        n = int(m.group(1), 16) if m.group(1) else int(m.group(2))
        if n in KEEP_ENTITY or n < 0x2010:
            return m.group(0)
        return chr(n)
    return re.sub(r"&#x([0-9a-fA-F]+);|&#(\d+);", dec, s)


def icon_for(ch):
    if re.match(r"[\U0001F1E6-\U0001F1FF]", ch):
        return chrome.EMOJI_ICON["FLAG"]
    return chrome.EMOJI_ICON.get(ch.replace("️", "").replace("‍", "")[:1], None) or \
        chrome.EMOJI_ICON.get(ch.replace("️", ""), "sparkles")


ICON_HOSTS = r"feat-icon|req-icon|link-pill-icon|icon-box|ib-[a-z]+|fi-[a-z]+|hiw-icon|step-icon|ch-icon|card-icon|kb-icon|uk-icon|mp-icon|ci"


def replace_icon_hosts(h):
    pat = re.compile(rf'(<(div|span)\b[^>]*class="[^"]*\b(?:{ICON_HOSTS})\b[^"]*"[^>]*>)\s*((?:{EMO.pattern}\s*)+)(</\2>)')
    return pat.sub(lambda m: m.group(1) + chrome.icon(icon_for(EMO.findall(m.group(3))[0])) + m.group(4), h)


def clean_text_token(t):
    if not t.strip():
        return t
    if t.strip() == "—":
        return t.replace("—", "–")
    # ticks / crosses become inline SVG
    t = EMO.sub(lambda m: (f' {chrome.icon("check", "ico-tick")} ' if m.group(0).replace("️", "") in TICKS
                           else f' {chrome.icon("x", "ico-cross")} ' if m.group(0).replace("️", "") in CROSSES
                           else m.group(0)), t)
    stripped = t.strip()
    # arrows: at the edges of a token they are decoration; between words they mean "to"
    if ARROWS.fullmatch(stripped or "x"):
        return ""
    t = re.sub(rf"^(\s*){ARROWS.pattern}\s*", r"\1", t)
    t = re.sub(rf"\s*{ARROWS.pattern}(\s*)$", r"\1", t)
    # two or more arrows in one run of text is a menu path (Settings > Advanced > REST API)
    sep = " &gt; " if len(ARROWS.findall(t)) >= 2 else " to "
    t = re.sub(rf"\s*{ARROWS.pattern}\s*", sep, t)
    # remaining emoji are decoration
    t = EMO.sub("", t)
    # bullets / triangular bullets
    t = re.sub(r"\s+•\s+", ' <span class="dot-sep" aria-hidden="true"></span>', t)
    t = re.sub(r"^\s*[•‣]\s*", "", t)
    t = t.replace("‣", "").replace("•", "")
    return t


def fix_dashes(s, heading=False):
    # Only touch text that actually contains an em dash: real commas elsewhere
    # (e.g. "</a>, <a>" link lists) must survive untouched.
    if "—" not in s:
        return s
    s = re.sub(r"^\s+—\s*", ": ", s)                # "</strong> — definition": a term separator
    s = re.sub(r"(^|>)—\s*", r"\1", s)              # a dash hard against an opening tag is decoration
    if heading:
        s = re.sub(r"\s*—\s*", ": ", s, count=1)
    s = re.sub(r"\s*—\s*([,.;:!?])", r"\1", s)      # dash before punctuation
    s = re.sub(r"\s*—\s*", ", ", s)
    s = re.sub(r",\s*([,.;:!?])", r"\1", s)
    return s


def house_style(h):
    """Apply emoji/glyph/em-dash rules to everything except <script>/<style>/comments."""
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->)", h, flags=re.S | re.I)
    out = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            if part.lower().startswith("<script") and "ld+json" in part[:120]:
                part = fix_dashes(decode_glyph_entities(part))
                part = EMO.sub("", part)
            out.append(part)
            continue
        part = decode_glyph_entities(part)
        part = replace_icon_hosts(part)
        # headings and titles: em dash becomes a colon
        part = re.sub(r"<(title|h1|h2|h3)(\b[^>]*)>(.*?)</\1>",
                      lambda m: f"<{m.group(1)}{m.group(2)}>{fix_dashes(m.group(3), True)}</{m.group(1)}>", part, flags=re.S)
        part = re.sub(r'(<meta\s+(?:property|name)="(?:og:title|twitter:title)"\s+content=")([^"]*)"',
                      lambda m: m.group(1) + fix_dashes(m.group(2), True) + '"', part)
        toks = re.split(r"(<[^>]+>)", part)
        for j, tok in enumerate(toks):
            if tok.startswith("<"):
                tok = EMO.sub("", fix_dashes(tok)) if ("—" in tok or EMO.search(tok)) else tok
                tok = ARROWS.sub("", tok) if tok.startswith("<meta") or tok.startswith("<img") else tok
            else:
                tok = fix_dashes(clean_text_token(tok))
                tok = re.sub(r"[ \t]{2,}", " ", tok)
            toks[j] = tok
        out.append("".join(toks))
    return "".join(out)


# ══ Page classification ═════════════════════════════════════════════════════════
NO_PANEL = {"index.html", "privacy.html", "terms.html", "404.html", "contact.html", "about.html", "pricing.html",
            "google-shopping-title-checker.html", "blog/index.html", "feed-audit.html", "managed-feed-management.html"}
AUDIT_FIRST_EXTRA = {"product-feed-management.html", "product-feed-management-software.html", "for-agencies.html",
                     "for-ecommerce.html", "for-fashion.html", "product-feed-optimisation.html", "feed-disapprovals.html"}


def cluster(path):
    p = path.lower()
    if p.startswith("help/"):
        return None
    if re.search(r"vehicle|automotive|autotrader|dms|dealer|motorhome|caravan|campervan|leisure", p):
        return "auto"
    if "awin" in p:
        return "awin"
    if path in NO_PANEL:
        return None
    return "managed"


def audit_first(path):
    return cluster(path) in ("auto", "awin") or path in AUDIT_FIRST_EXTRA


# ══ CTA rework ══════════════════════════════════════════════════════════════════
def btn(href, text, primary, extra=""):
    cls = "btn btn-primary btn-lg" if primary else "btn btn-outline btn-lg"
    return f'<a href="{href}" class="{cls}"{extra}>{text}</a>'


# ══ Hero: both ways to work with us, side by side (Gav, 16 Dec 2026) ═══════════════
# Every commercial hero shows the managed service and the self-serve platform together,
# so a visitor never has to guess which one the page is selling.
MANAGED_FROM = "From £300 a month"
TWO_WAYS_SKIP = {"for-agencies.html"}


def two_ways(path, managed_first=True):
    ref = path.replace(".html", "").replace("/index", "") or "home"
    if ref == "index":
        ref = "home"
    v = {"auto": "&amp;v=auto", "awin": "&amp;v=awin"}.get(cluster(path), "")
    arrow = chrome.icon("arrow")
    managed = (f'<a class="x-way x-way-m" href="{chrome.AUDIT_URL}?ref={ref}{v}" data-cta="audit">'
               '<span class="x-way-k">Fully managed</span>'
               f'<span class="x-way-p">{MANAGED_FROM}</span>'
               '<span class="x-way-d">Our specialists build, run and fix your feeds. Quoted after a free audit.</span>'
               f'<span class="x-way-b">Book a free feed audit{arrow}</span></a>')
    self_serve = (f'<a class="x-way" href="{chrome.APP_URL}" data-cta="selfserve">'
                  '<span class="x-way-k">Do it yourself</span>'
                  '<span class="x-way-p">Free for 90 days</span>'
                  '<span class="x-way-d">Run your own feeds on the platform. Then from £19 a month, no card needed.</span>'
                  f'<span class="x-way-b">Start free{arrow}</span></a>')
    pair = managed + self_serve if managed_first else self_serve + managed
    return f'<div class="x-ways" data-block="two-ways">{pair}</div>'


def rework_ctas(h, path):
    ref = path.replace(".html", "").replace("/index", "")
    audit_href = f"{chrome.AUDIT_URL}?ref={ref}"

    def actions(m):
        kind, inner = m.group(1), m.group(2)
        apps = [a for a in re.findall(r"<a [^>]*>.*?</a>", inner, re.S) if "app.trajekt.co.uk" in a]
        if not apps:
            return m.group(0)
        if kind == "hero-actions" and path not in TWO_WAYS_SKIP:
            return two_ways(path, audit_first(path))
        if kind == "cta-actions" or audit_first(path):
            new = btn(audit_href, "Book a free feed audit", True, ' data-cta="audit"') + \
                btn(chrome.APP_URL, "Start free on the platform", False)
        else:
            new = btn(chrome.APP_URL, "Start free", True) + \
                btn(audit_href, "Or book a free feed audit", False, ' data-cta="audit"')
        return f'<div class="{kind}">{new}</div>'
    return re.sub(r'<div class="(hero-actions|cta-actions)">(.*?)</div>', actions, h, flags=re.S)


def insert_panel(h, path):
    kind = cluster(path)
    if path in dms.DMS:  # these pages already carry the managed/self-serve choice at the top; the panel repeated on all 14
        return h
    if not kind or 'data-panel="' in h:
        return h
    panel = chrome.panel_html(kind, path)
    i = h.find('class="cta-banner"')
    if i > -1:
        s = h.rfind("<section", 0, i)
        if s > -1:
            return h[:s] + panel + "\n" + h[s:]
    j = h.find("<footer")
    return h[:j] + panel + "\n" + h[j:] if j > -1 else h


# ══ SEO overrides ═══════════════════════════════════════════════════════════════
SEO = json.loads((BUILD / "seo.json").read_text()) if (BUILD / "seo.json").exists() else {}


def attr_esc(s):
    return htmllib.escape(s, quote=True)


SEO_CTR = {k: v for k, v in json.loads((BUILD / "seo-ctr.json").read_text()).items() if not k.startswith("_")} \
    if (BUILD / "seo-ctr.json").exists() else {}


def apply_seo(h, path, table=None):
    o = (SEO if table is None else table).get(path)
    if not o:
        return h
    if "title" in o:
        t = attr_esc(o["title"])
        h = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", h, count=1, flags=re.S)
        h = re.sub(r'(<meta\s+property="og:title"\s+content=")[^"]*"', rf'\g<1>{t}"', h)
        h = re.sub(r'(<meta\s+name="twitter:title"\s+content=")[^"]*"', rf'\g<1>{t}"', h)
    if "description" in o:
        d = attr_esc(o["description"])
        h = re.sub(r'(<meta\s+name="description"\s+content=")[^"]*"', rf'\g<1>{d}"', h, count=1)
        h = re.sub(r'(<meta\s+property="og:description"\s+content=")[^"]*"', rf'\g<1>{d}"', h)
        h = re.sub(r'(<meta\s+name="twitter:description"\s+content=")[^"]*"', rf'\g<1>{d}"', h)
    if "h1" in o:
        h = re.sub(r"<h1(\b[^>]*)>.*?</h1>", lambda m: f"<h1{m.group(1)}>{o['h1']}</h1>", h, count=1, flags=re.S)
    return h


# ══ Chrome swap ═════════════════════════════════════════════════════════════════
LEGACY_TRACKER = re.compile(r"<script>\s*/\* CTA click tracking: fires a GA4 event.*?</script>", re.S)
LEGACY_BURGER = re.compile(r"<script>\s*\(function\(\)\{\s*var burger = document.getElementById\('nav-burger'\);.*?</script>", re.S)


ICON_TAGS = '<link rel="icon" type="image/svg+xml" href="/images/trajekt-icon.svg?v=2">\n<link rel="icon" type="image/png" sizes="96x96" href="/images/favicon-96.png?v=2">\n<link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png?v=2">\n<link rel="apple-touch-icon" sizes="180x180" href="/images/apple-touch-icon.png?v=2">'


def swap_chrome(h):
    nav = chrome.nav_html()
    h, n1 = re.subn(r'<nav class="nav">.*?</nav>\s*<div class="nav-drawer"[^>]*>.*?</div>', lambda m: nav, h, count=1, flags=re.S)
    h, n2 = re.subn(r"<footer.*?</footer>", lambda m: chrome.footer_html(), h, count=1, flags=re.S)
    # stylesheet: one render-blocking link to the versioned file (no preload duplicate)
    h = h.replace("""<link rel="preload" href="/style.css" as="style" onload="this.onload=null;this.rel='stylesheet'">""", "")
    h = h.replace('<link rel="stylesheet" href="/style.css">', f'<link rel="stylesheet" href="{CSS_PATH}">')
    # the old tracker sent start_free_click to Google Ads only; site.js now covers Ads + GA4 (GTM)
    h = LEGACY_TRACKER.sub("", h)
    h = LEGACY_BURGER.sub("", h)
    if JS_PATH not in h:
        h = h.replace("</body>", f'<script src="{JS_PATH}" defer></script>\n</body>', 1)
    h = h.replace('<link rel="icon" type="image/svg+xml" href="/images/favicon.svg">', ICON_TAGS)
    h = h.replace('/images/favicon.svg', '/images/trajekt-logo-512.png')  # schema logo
    # Favicons changed to purple dots on white (18 Dec 2026): version every icon link so browsers refetch
    h = re.sub(r'(href="/images/(?:trajekt-icon\.svg|favicon-(?:32|96)\.png|apple-touch-icon\.png))(?=")', r'\1?v=2', h)
    if 'name="theme-color"' not in h:
        h = h.replace("</head>", '<meta name="theme-color" content="#08080a">\n</head>', 1)
    return h, n1, n2


def transform_inline_styles(h):
    h = re.sub(r'style="([^"]*)"', lambda m: f'style="{transform_css(m.group(1))}"', h)
    h = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + transform_css(m.group(2)) + m.group(3), h, flags=re.S)
    return transform_svg_attrs(h)


# ══ Photography ═════════════════════════════════════════════════════════════════
def _add_class(tag, cls):
    if re.search(r'\bclass="', tag):
        return re.sub(r'\bclass="', f'class="{cls} ', tag, count=1)
    return tag[:-1] + f' class="{cls}">'


HERO_OPEN = re.compile(r'<(section|header)\b[^>]*>')


def add_photos(h, path):
    if 'class="x-ph"' in h:
        return h
    if "images.unsplash.com" not in h.split("</head>")[0]:
        h = h.replace("</head>", '<link rel="preconnect" href="https://images.unsplash.com">\n</head>', 1)
    d = h.find('id="nav-drawer"')
    after_nav = h.find("</div>", d) + 6 if d > -1 else h.find("</nav>")
    used = []
    kb = h.find('<div class="kb-layout">')
    m = HERO_OPEN.search(h, after_nav)
    if kb > -1 and (not m or m.start() > kb):
        # help articles: a cinematic band above the article layout
        pid, layer = images.hero_layer(path)
        band = (f'<section class="x-kbband has-ph">{layer}<div class="x-wrap"><p class="x-kbband-k">Trajekt help centre</p>'
                f'<p class="x-kbband-t">Step-by-step help from the people who run feeds every day.</p></div></section>\n')
        return h[:kb] + band + h[kb:]
    hero_end = after_nav
    if m:
        pid, layer = images.hero_layer(path)
        used.append(pid)
        tag = _add_class(m.group(0), "has-ph")
        h = h[:m.start()] + tag + layer + h[m.end():]
        close = "</header>" if m.group(1) == "header" else "</section>"
        hero_end = h.find(close, m.start()) + len(close)
    # in-page photography
    if path.startswith("blog/") and path != "blog/index.html":
        hs = [x.start() for x in re.finditer(r"<h2\b", h)]
        hs = [i for i in hs if i > hero_end]
        if hs:
            at = hs[1] if len(hs) >= 3 else hs[0]
            pid, fig = images.inline_figure(path, used, "x-photo x-photo-article")
            h = h[:at] + fig + h[at:]
        return h
    if path in ("privacy.html", "terms.html", "404.html"):
        return h
    secs = [x.start() for x in re.finditer(r"<section\b", h)]
    secs = [i for i in secs if i > hero_end]
    slots = [2] if len(secs) >= 4 else ([1] if len(secs) >= 2 else ([0] if secs else []))
    if len(secs) >= 8:
        slots.append(5)
    for k, si in enumerate(reversed(slots)):  # insert from the bottom so offsets hold
        pid, fig = images.inline_figure(path, used, "x-photoband", f"band{k}")
        used.append(pid)
        h = h[:secs[si]] + f'<div class="x-photoband-wrap">{fig}</div>\n' + h[secs[si]:]
    return h


ERRLIB_PAGES = {"product-feed-errors.html", "feed-disapprovals.html", "google-merchant-center.html", "gtin-mpn-ean-guide.html",
                "blog/google-shopping-disapprovals.html", "blog/gtin-mpn-ean-which-identifiers.html", "blog/product-images-feed-guide.html",
                "help/feed-errors.html", "help/google-merchant-center-setup.html", "help/merchant-center-disapprovals.html", "google-shopping-feed.html", "supplemental-feed.html"}
ERRLIB_PICK = ["missing-gtin", "mismatched-price", "mismatched-availability", "image-too-small", "missing-shipping",
               "product-page-unavailable", "invalid-product-category", "text-on-image", "misrepresentation"]
META_ERRLIB_PAGES = {"meta-shopping-feed.html", "meta-vehicle-ads-feed.html", "instagram-shopping-feed.html",
                     "vehicle-ads-guide.html", "blog/vehicle-ads-google-vs-meta.html"}
META_ERRLIB_PICK = ["vehicle-missing-required-fields", "vehicle-invalid-vin", "vehicle-invalid-body-style", "vehicle-image-issues",
                    "missing-or-invalid-price", "duplicate-ids", "low-catalogue-match-rate", "policy-violation", "feed-file-cannot-be-accessed"]


GVA_ERRLIB_PAGES = {"google-vehicle-ads-feed.html", "used-car-dealer-feed.html", "dms-vehicle-feeds.html", "for-automotive.html",
                    "autotrader-alternatives.html"}
GVA_ERRLIB_PICK = ["vehicle-price-mismatch", "vehicle-mileage-mismatch", "vehicle-availability-mismatch", "vehicle-mismatch",
                   "vehicle-description-page-errors", "vehicle-image-issues", "vehicle-store-code-issues",
                   "vehicle-missing-required-attribute", "vehicle-pending-data-quality-review"]


def errors_group(pick, by):
    return next((by[s].get("group") for s in pick if s in by), None)


def insert_error_library(h, path):
    if 'data-panel="errlib"' in h:
        return h
    if path in GVA_ERRLIB_PAGES:
        base, pick, name, src = errors.BASE, GVA_ERRLIB_PICK, "Google Vehicle ads", "Google's own help pages"
    elif path in ERRLIB_PAGES:
        base, pick, name, src = errors.BASE, ERRLIB_PICK, "Merchant Center", "Google's own help pages"
    elif path in META_ERRLIB_PAGES:
        base, pick, name, src = "meta-catalogue-errors", META_ERRLIB_PICK, "Meta catalogue", "Meta's own documentation"
    else:
        return h
    by = {e["slug"]: e for e in errors.load(base)}
    items = [by[s] for s in pick if s in by]
    if not items:
        return h
    links = "".join(f'<a class="x-card" href="/{base}/{e["slug"]}"><span class="x-tag">{errors.E(e.get("attribute") or "page / account")}</span>'
                    f'<h3>{errors.E(e["error"])}</h3></a>' for e in items)
    panel = (f'<section class="x-sec" data-panel="errlib"><div class="x-wrap"><p class="x-eyebrow">{name} error library</p>'
             f'<h2 class="x-h2">Look up the exact error you are seeing.</h2>'
             f'<p class="x-lead" style="max-width:680px">Each one explained with causes, a step-by-step fix and a feed example, based on {src}.</p>'
             f'<div class="x-grid3" style="margin-top:28px">{links}</div>'
             + (f'<p style="margin-top:26px"><a class="x-more" href="/{base}#google-vehicle-ads-issues">See all {sum(1 for e in by.values() if e.get("group") == errors_group(pick, by))} Google Vehicle ads issues</a></p></div></section>\n'
                if name == "Google Vehicle ads" else
                f'<p style="margin-top:26px"><a class="x-more" href="/{base}">See all {len(by)} {name} errors</a></p></div></section>\n'))
    for marker in ('class="cta-banner"', '<section class="x-band"'):
        i = h.find(marker)
        if i > -1:
            s0 = i if marker.startswith("<section") else h.rfind("<section", 0, i)
            if s0 > -1:
                return h[:s0] + panel + h[s0:]
    j = h.find("<footer")
    return h[:j] + panel + h[j:] if j > -1 else h


def expand_photo_tokens(s):
    def card(m):
        pid, alt = m.group(1), m.group(2)
        return f'<span class="x-route-img">{images.card_img(pid, alt)}</span>'
    return re.sub(r"\{\{CARDIMG:([0-9a-f-]+)\|([^}]*)\}\}", card, s)



# ══ Share cards (og:image) ══════════════════════════════════════════════════════
OG_DIR = "images/og"


def og_slug(path):
    p = path[:-5] if path.endswith(".html") else path
    if p == "index":
        return "home"
    if p.endswith("/index"):
        p = p[:-6]
    return p.replace("/", "-")


def og_eyebrow(path):
    p = path.lower()
    if p.startswith("help/"):
        return "Help centre"
    if p.startswith("blog/"):
        return "Trajekt blog"
    if p.startswith("vs/"):
        return "Compare"
    if re.search(r"motorbike|motorcycle", p):
        return "Motorbike dealers"
    if re.search(r"motorhome|caravan|campervan|leisure", p):
        return "Leisure vehicles"
    if re.search(r"vehicle|automotive|autotrader|dms|dealer|navigator", p):
        return "Automotive"
    if "awin" in p or "affiliate" in p:
        return "Affiliate"
    if p.startswith("merchant-center-errors"):
        return "Merchant Center errors"
    if p.startswith("meta-catalogue-errors"):
        return "Meta catalogue errors"
    if re.search(r"feed-audit|managed|for-agencies", p):
        return "Managed feed management"
    return "Product feed management"


def set_og_image(h, path):
    url = f"{shell.SITE}/{OG_DIR}/{og_slug(path)}.jpg"
    h = re.sub(r'(<meta\s+property="og:image"\s+content=")[^"]*"', rf'\g<1>{url}"', h)
    h = re.sub(r'(<meta\s+name="twitter:image"\s+content=")[^"]*"', rf'\g<1>{url}"', h)
    if 'property="og:image"' not in h:
        h = h.replace("</head>", f'<meta property="og:image" content="{url}">\n</head>', 1)
    if 'name="twitter:image"' not in h:
        h = h.replace("</head>", f'<meta name="twitter:image" content="{url}">\n</head>', 1)
    if 'og:image:width' not in h:
        h = re.sub(r'(<meta\s+property="og:image"[^>]*>)', r'\1\n<meta property="og:image:width" content="1200">'
                   r'\n<meta property="og:image:height" content="630">', h, count=1)
    return h


def og_card(h, path):
    t = re.search(r'<meta\s+property="og:title"\s+content="([^"]*)"', h) or re.search(r"<title>(.*?)</title>", h, re.S)
    title = htmllib.unescape(t.group(1)) if t else "Trajekt"
    title = re.sub(r"\s*[|:]\s*Trajekt( Help)?\s*$", "", title).strip()
    ph = re.search(r'class="x-ph"[^>]*><img src="[^"]*photo-([0-9a-f-]+)\?', h)
    if path == "index.html":
        title = "We run your product feeds. You run your business."
    return {"slug": og_slug(path), "title": title, "eyebrow": og_eyebrow(path), "photo": ph.group(1) if ph else ""}


# ══ Build ═══════════════════════════════════════════════════════════════════════
def page_list():
    names = git("ls-tree", "-r", "--name-only", BASE).split("\n")
    pages = [n for n in names if n.endswith(".html") and not n.startswith("_") and "/_" not in n]
    extra = [str(p.relative_to(BUILD / "pages")) for p in (BUILD / "pages").rglob("*.html")] if (BUILD / "pages").exists() else []
    news = {f"blog/{s}.html" for s in NEW_POSTS}
    return sorted((set(pages) | set(extra) | news | set(errors.paths()) | set(glossary.paths())) - {r + ".html" for r in REMOVED} - {m + ".html" for m in MERGED})


# ── Offer: "Every plan free for 90 days. No card needed. Then from £19 a month, or stay on the free plan."
# Agreed with Gav 2026-12-14. Matches the app (Stripe + Shopify Billing + Admin > Settings). The permanent
# free plan still exists, so statements about it stay; only the call-to-action microcopy and the pricing
# page change.
OFFER = "Every plan free for 90 days. No card needed. Then from £19 a month, or stay on the free plan."
OFFER_SHORT = "Every plan free for 90 days. No card needed."
OFFER_SWAPS = [
    ("Free plan available, no credit card needed.", OFFER_SHORT),
    ("Free plan available, no card needed.", OFFER_SHORT),
    ("Free plan, no card needed.", OFFER_SHORT),
    ("Free plan, no credit card, no time limit.", "Every plan free for 90 days, or stay on the free plan for good. No card needed."),
    ("Free plan, no credit card. Starter £19/mo.", "Every plan free for 90 days, no card needed. Then Starter £19/mo."),
    ("Free plan, no credit card.", OFFER_SHORT),
    ("see the difference. No credit card required.", "see the difference. " + OFFER_SHORT),
    ("same connection. Free plan available.</p>", "same connection. " + OFFER_SHORT + "</p>"),
    ("REST API connection. Free plan available.</p>", "REST API connection. " + OFFER_SHORT + "</p>"),
    ("AI description enrichment. Free plan available.</p>", "AI description enrichment. " + OFFER_SHORT + "</p>"),
    ("Free plan available. Paid plans from £19/month", "Every plan free for 90 days, no card needed. Paid plans from £19/month"),
    ("</svg> No credit card required<", "</svg> Every plan free for 90 days, no card needed<"),
]
PRICING_FAQ_Q = "Is every plan really free for 90 days?"
PRICING_FAQ_A = ("Yes. Every paid plan starts with 90 days free, and you do not need a card to start. Pick Starter, Growth or Pro "
                 "and use it in full. Add a card before the 90 days are up to stay on that plan, from £19 a month. If you do not, "
                 "your account moves to the free plan automatically and your feeds and settings are kept. You get the 90 days once "
                 "per account, and switching plan during them keeps the days you have left. Shopify App Store installs get the "
                 "same 90 days through Shopify billing.")
FREE_PLAN_A = ("Yes. Alongside the 90 days free on every paid plan, Trajekt has a permanent free plan with up to 50 products, "
               "1 store and 2 feeds, with no card and no time limit. Use it for as long as you like, or upgrade when you need more.")


def apply_offer(h, path):
    for a, b in OFFER_SWAPS:
        h = h.replace(a, b)
    if path != "pricing.html":
        return h
    # Hero
    h = h.replace(">Start free. Scale when you need to.</h1>", ">Every plan free for 90 days.</h1>", 1)
    h = re.sub(r'(<p style="font-size:17px;[^"]*">)All plans include every channel, Google Shopping, ChatGPT, Meta, TikTok, Awin, and more\. No per-channel fees, no hidden costs\.(</p>\s*<p style="font-size:13px;color:var\(--t3\)">)Prices in GBP\. Billed monthly\. Cancel anytime\.</p>',
               lambda m: m.group(1) + "No card needed. Then from £19 a month, or stay on the free plan." + m.group(2)
               + "Every channel on every plan, no per-channel fees. Prices in GBP, billed monthly, cancel any time.</p>", h, count=1)
    # Paid plan cards: Starter, Growth, Pro (Agency is by enquiry)
    n = 0
    def card(m):
        nonlocal n
        n += 1
        return m.group(0) + ('<div class="plan-free">Free for 90 days</div>' if n <= 3 else "")
    h = re.sub(r'<div class="plan-per">per month</div>', card, h)
    h = re.sub(r'>Start (Starter|Growth|Pro)</a>', '>Start 90 days free</a>', h)
    # FAQ: visible
    h = re.sub(r'(<button class="faq-q">Is there a free plan\?</button><div class="faq-a">).*?(</div>)',
               lambda m: m.group(1) + FREE_PLAN_A + m.group(2), h, count=1, flags=re.S)
    h = h.replace('<div class="faq-item open"><button class="faq-q">Do all plans include all channels?',
                  f'<div class="faq-item open"><button class="faq-q">{PRICING_FAQ_Q}</button><div class="faq-a">{PRICING_FAQ_A}</div></div>\n'
                  '    <div class="faq-item"><button class="faq-q">Do all plans include all channels?', 1)
    # FAQ: schema
    def schema(m):
        data = json.loads(m.group(1))
        if data.get("@type") != "FAQPage":
            return m.group(0)
        for q in data["mainEntity"]:
            if q["name"] == "Is there a free plan?":
                q["acceptedAnswer"]["text"] = FREE_PLAN_A
            if q["name"] == "What does Trajekt cost?":
                t = q["acceptedAnswer"]["text"]
                q["acceptedAnswer"]["text"] = "Every paid plan is free for the first 90 days, with no card needed. " + t
        if not any(q["name"] == PRICING_FAQ_Q for q in data["mainEntity"]):
            data["mainEntity"].insert(0, {"@type": "Question", "name": PRICING_FAQ_Q,
                                          "acceptedAnswer": {"@type": "Answer", "text": PRICING_FAQ_A}})
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"
    h = re.sub(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@type":"FAQPage".*?)</script>', schema, h, count=1, flags=re.S)
    # Closing banner
    h = re.sub(r"<h2>Start free today: no credit card needed</h2>\s*<p>Connect your store and generate your first feed in under 10 minutes\. Free plan available forever\. Upgrade when you're ready\.</p>",
               "<h2>Every plan free for 90 days</h2>\n    <p>No card needed. Then from £19 a month, or stay on the free plan. Connect your store and generate your first feed in under 10 minutes.</p>", h, count=1)
    h = h.replace(">Create free account</a>", ">Start 90 days free</a>", 1)
    return h


# ══ Pricing page: managed service first, platform plans second ══════════════════
MANAGED_PRICING_Q = "How much does managed feed management cost?"
MANAGED_PRICING_A = ("Managed feed management starts from £300 a month. The exact fee is priced on scope: how many products or vehicles you have, how many channels "
                     "you run, where your data comes from and how much optimisation you want. We quote a monthly fee after a "
                     "free feed audit, so the number reflects your real feed rather than a tier you have to fit into. If you "
                     "would rather run the feeds yourself, the platform plans below start free.")
MANAGED_ITEMS = [
    ("user", "A named specialist", "One person who knows your catalogue and channels, not a ticket queue."),
    ("settings", "Setup and migration", "Store or DMS connected and every channel built or moved across with no gap."),
    ("eye", "Daily monitoring and fixes", "Disapprovals and data errors caught by the engine and fixed by a person."),
    ("clipboard", "A weekly report", "What is live, what changed, what we fixed and what we recommend next."),
]


def apply_managed_pricing(h, path):
    if path != "pricing.html":
        return h
    # Hero: lead with the managed service, offer the platform as the alternative.
    h = h.replace(">Every plan free for 90 days.</h1>", ">Managed or self-serve. Pick how you want your feeds run.</h1>", 1)
    h = h.replace("No card needed. Then from £19 a month, or stay on the free plan.</p>",
                  "Have our specialists run your feeds, from £300 a month. Or run them yourself on "
                  "the platform: every plan free for 90 days, no card needed, then from £19 a month.</p>", 1)
    items = "".join(f'<div class="mp-item">{chrome.icon(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in MANAGED_ITEMS)
    managed = (
        '<section class="managed-panel" data-block="managed-pricing" id="managed"><div class="container">'
        '<div class="mp-head"><span class="eyebrow">Managed service</span><h2>We run your feeds. From £300 a month.</h2>'
        '<p>A specialist team builds, watches and improves your product and vehicle feeds across Google, Meta, Microsoft, '
        'Awin and AI shopping. Fully managed starts from £300 a month. The exact fee depends on your catalogue size, channels, data sources and how much '
        'optimisation you want, and we quote it after a free audit of your current feed.</p></div>'
        f'<div class="mp-grid">{items}</div>'
        f'<div class="mp-cta"><a class="btn btn-primary btn-lg" href="{chrome.AUDIT_URL}?ref=pricing" data-cta="audit">Book a free feed audit</a>'
        '<a class="btn btn-outline btn-lg" href="/managed-feed-management">How the managed service works</a></div>'
        '</div></section>\n'
        '<section class="section" style="padding-bottom:0"><div class="container" style="text-align:center">'
        '<span class="eyebrow">Self-serve platform</span>'
        '<h2 style="margin:14px 0 12px">Prefer to run it yourself?</h2>'
        '<p style="font-size:17px;color:var(--t2);max-width:640px;margin:0 auto">The same engine our specialists use. '
        'Every plan free for 90 days, no card needed. Then from £19 a month, or stay on the free plan.</p>'
        '</div></section>\n'
    )
    i = h.find('<div class="plans-grid"')
    s = h.rfind("<section", 0, i) if i > -1 else -1
    if s > -1:
        h = h[:s] + managed + h[s:]
    else:
        CORR_MISS.append(("pricing.html", "managed pricing section"))
    # FAQ: visible + schema
    h = h.replace('<div class="faq-item open"><button class="faq-q">' + PRICING_FAQ_Q,
                  f'<div class="faq-item open"><button class="faq-q">{MANAGED_PRICING_Q}</button><div class="faq-a">{MANAGED_PRICING_A}</div></div>\n'
                  '    <div class="faq-item"><button class="faq-q">' + PRICING_FAQ_Q, 1)
    def schema(m):
        data = json.loads(m.group(1))
        if not any(q["name"] == MANAGED_PRICING_Q for q in data["mainEntity"]):
            data["mainEntity"].insert(0, {"@type": "Question", "name": MANAGED_PRICING_Q,
                                          "acceptedAnswer": {"@type": "Answer", "text": MANAGED_PRICING_A}})
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"
    h = re.sub(r'<script type="application/ld\+json">(\{"@context":"https://schema.org","@type":"FAQPage".*?)</script>', schema, h, count=1, flags=re.S)
    # Closing banner: both routes.
    h = h.replace("<h2>Every plan free for 90 days</h2>", "<h2>Want it handled, or want to drive?</h2>", 1)
    h = h.replace("<p>No card needed. Then from £19 a month, or stay on the free plan. Connect your store and generate your first feed in under 10 minutes.</p>",
                  "<p>Book a free audit and we will quote the managed service on your real feed. Or start on the platform: every plan free for 90 days, no card needed.</p>", 1)
    return h


# ══ Author: Gav on every article; a short factual profile on /about ═══════════════
BYLINE = '<span>By <a href="/about#gav" rel="author">Gav Lowther</a></span>'
ABOUT_GAV = (
    '<section class="section" id="gav"><div class="container" style="max-width:760px">'
    '<span class="eyebrow">Who writes our guides</span>'
    '<h2 style="margin:14px 0 16px">Gav Lowther, founder</h2>'
    '<p style="font-size:17px;color:var(--t2);line-height:1.7">Gav founded Trajekt and leads the managed feed service. '
    'His work is product feeds and paid search for UK retailers, vehicle dealers and affiliate brands: getting catalogues '
    'and dealer stock into Google, Meta, Microsoft, Awin and AI shopping channels accurately, and keeping them there.</p>'
    '<p style="font-size:17px;color:var(--t2);line-height:1.7">He writes the guides on this blog and the help centre. '
    'Questions about anything here, or about your own feeds, go to him through the '
    '<a href="/feed-audit">free feed audit</a> or <a href="/contact">contact</a>.</p>'
    '</div></section>\n')


AUTHOR_BIO = ("Gav founded Trajekt and leads its managed feed service. He works on product feeds and paid search for UK "
              "retailers, vehicle dealers and affiliate brands.")


def apply_author(h, path):
    h = h.replace("<span>By Trajekt</span>", BYLINE)
    # Some headers carry two dates ("3 Feb 2026" then "February 4, 2026 · 6 min read"): keep the second,
    # in one span with the byline so it wraps cleanly.
    h = re.sub(re.escape(BYLINE) + r'<span>&#183;</span><span>[^<]*\d{4}</span><span>&#183;</span><span>([^<]*\d{4}[^<]*read)</span>',
               lambda m: '<span>By <a href="/about#gav" rel="author">Gav Lowther</a> &nbsp;&#183;&nbsp; ' + m.group(1) + "</span>", h)
    if path.startswith("blog/") and path != "blog/index.html" and 'rel="author"' not in h:
        # Posts whose header shows only the date: put the byline in front of it.
        def meta(m):
            inner = m.group(2)
            if inner.lstrip().startswith("<span>"):
                # One span, so the byline and date wrap together on narrow screens.
                return m.group(1) + inner.replace("<span>", '<span>By <a href="/about#gav" rel="author">Gav Lowther</a> &nbsp;&#183;&nbsp; ', 1)
            return m.group(1) + 'By <a href="/about#gav" rel="author">Gav Lowther</a> &nbsp;&#183;&nbsp; ' + inner
        h = re.sub(r'(</h1>\s*<div style="[^"]*color:var\(--t3\)[^"]*">)(.*?</div>)', meta, h, count=1, flags=re.S)
    # Author box at the foot of each post.
    h = re.sub(r'(<div style="width:52px;height:52px;border-radius:50%;[^"]*">)(</div>\s*<div>\s*<div style="font-size:14px;font-weight:700;color:var\(--t1\);margin-bottom:4px">)Trajekt Editorial(</div>\s*<div style="font-size:13px;color:var\(--t3\);margin-bottom:8px">)Product Feed &amp; Ecommerce Specialists(</div>\s*<p style="font-size:14px[^"]*">).*?(</p>)',
               lambda m: m.group(1) + '<span style="font-size:16px;font-weight:600;color:#fff">GL</span>' + m.group(2)
               + '<a href="/about#gav" rel="author" style="color:inherit;text-decoration:none">Gav Lowther</a>' + m.group(3)
               + "Founder, Trajekt" + m.group(4) + AUTHOR_BIO + m.group(5), h, flags=re.S)
    # One post's source has the box split from its avatar: swap the text on its own.
    h = re.sub(r'(<div style="font-size:14px;font-weight:700;color:var\(--t1\);margin-bottom:4px">)Trajekt Editorial(</div>\s*<div style="font-size:13px;color:var\(--t3\);margin-bottom:8px">)Product Feed &amp; Ecommerce Specialists(</div>\s*<p style="font-size:14px[^"]*">).*?(</p>)',
               lambda m: m.group(1) + '<a href="/about#gav" rel="author" style="color:inherit;text-decoration:none">Gav Lowther</a>'
               + m.group(2) + "Founder, Trajekt" + m.group(3) + AUTHOR_BIO + m.group(4), h, flags=re.S)
    if path == "about.html" and 'id="gav"' not in h:
        i = h.find('class="cta-banner"')
        s = h.rfind("<section", 0, i) if i > -1 else -1
        if s == -1:
            s = h.find("<footer")
        h = h[:s] + ABOUT_GAV + h[s:]
    return h


# ══ Removed pages (Gav, 2026-12-14: no UK presence). 301 to /dms-vehicle-feeds in vercel.json. ═══
REMOVED = {"automanager-vehicle-feed", "dealercenter-vehicle-feed", "goxee-vehicle-feed",
           "autologica-vehicle-feed", "autox-vehicle-feed"}
# Thin duplicates merged into the stronger page (15 Dec 2026 quality review, content-plan-2027.md section 5).
# The source page stops being built, links to it are rewritten to the target, and vercel.json 301s it.
MERGED = {
    "vs/feedseo": "vs",  # 20 Dec 2026: no working site or current information could be found for FeedSEO
    "vs/shoptimised": "vs",  # 18 Dec 2026: owner wants no mention of Shoptimised anywhere on the site
    "gtin-mpn-ean-guide": "blog/gtin-mpn-ean-which-identifiers",
    "custom-labels-guide": "blog/custom-labels-advanced-guide",
    "product-feed-errors": "feed-error-decoder",
    # 16 Dec 2026 Awin/automotive review: each blog guide competed with its money page for the same head query
    # (GSC query-by-page: /google-vehicle-ads-feed at 55 behind three other pages for "google vehicle ads").
    # The guide's content was folded into the page, so one URL carries the topic.
    "blog/google-vehicle-ads-uk-guide": "google-vehicle-ads-feed",
    "blog/awin-affiliate-feed-guide": "awin-product-feed",
    "blog/meta-automotive-inventory-ads-uk-setup": "meta-vehicle-ads-feed",
    "shopify-google-shopping": "shopify-product-feed",  # 1 Jan 2027: never indexed, 0 impressions in 28 days
}


def rewrite_merged(h, path):
    # No mention of Shoptimised anywhere (owner's instruction, 18 Dec 2026): drop any link naming it.
    h = re.sub(r'<a\b[^>]*>[^<]*Shoptimised[^<]*</a>\s*', '', h, flags=re.I)
    for src, dst in MERGED.items():
        h = re.sub(r'href="(?:https://www\.trajekt\.co\.uk)?/' + re.escape(src) + r'(?=["#?])', 'href="/' + dst, h)
        if path == dst + ".html":
            # The merge target would now link to itself: drop list items that were only that link,
            # and unwrap any other self-link to plain text.
            h = re.sub(r'<li>\s*<a\b[^>]*href="/' + re.escape(dst) + r'"[^>]*>.*?</a>\s*</li>\s*', '', h, flags=re.S)
            h = re.sub(r'<a\b[^>]*href="/' + re.escape(dst) + r'"[^>]*>(.*?)</a>', r'\1', h, flags=re.S)
    return h


REMOVED_H3 = ["Autologica Sky", "autoX (IntelliSoft)", "DealerCenter", "AutoManager", "Goxee Dealer"]


def strip_removed(h, path):
    # Links: drop chips and list links whole; inside a paragraph keep the words, lose the link.
    pat = re.compile(r'<a\b[^>]*href="/(?:' + "|".join(REMOVED) + r')"[^>]*>(.*?)</a>', re.S)
    def link(m):
        before = h[:m.start()]
        in_p = before.rfind("<p") > before.rfind("</p>")
        return m.group(1) if in_p else ""
    h = pat.sub(link, h)
    # The DMS listicle: drop each removed system's section.
    if path == "blog/dms-google-meta-vehicle-ads.html":
        for name in REMOVED_H3:
            h = re.sub(r"<h3>" + re.escape(name) + r"</h3>.*?(?=<h[23][ >])", "", h, count=1, flags=re.S)
    # The counts follow the list.
    h = h.replace("The 20 dealer management systems", "The 15 dealer management systems")
    h = h.replace("The 20 DMS platforms", "The 15 DMS platforms").replace("The 20 DMS most used", "The 15 DMS most used")
    h = h.replace("Below are the 20 dealer management systems", "Below are the 15 dealer management systems")
    return h


# ══ Shopify: one-click "Connect with Shopify" (OAuth app), not the old custom-app token ══════
SHOPIFY_STEPS_HTML = (
    '<ol class="kb-steps">'
    '<li><strong>Create a feed with Shopify as the source</strong><br>In Trajekt, add a feed and choose Shopify.</li>'
    '<li><strong>Enter your .myshopify.com domain</strong><br>For example yourshop.myshopify.com, even if your shop uses a custom domain.</li>'
    '<li><strong>Click Connect with Shopify</strong><br>Shopify opens and asks you to approve read-only access to products, inventory and discounts.</li>'
    '<li><strong>Approve and you are back in Trajekt</strong><br>The connection is saved and your first catalogue import starts.</li></ol>')
SHOPIFY_HELP_BODY = (
    '<p class="kb-lede">Connecting Shopify takes one click: you approve Trajekt in your Shopify admin and it reads your catalogue '
    'through Shopify\'s Admin API, including barcodes, metafields, every variant and live stock levels.</p>\n'
    '<h2>What you will need</h2>\n<p>Your shop\'s permanent <strong>.myshopify.com domain</strong> and a Shopify login that can approve apps. '
    'There is no app to create and no keys to copy.</p>\n'
    '<h2>Connect with Shopify</h2>\n<p>Open your feed\'s source settings in Trajekt, enter the .myshopify.com domain and click '
    '<strong>Connect with Shopify</strong>. Shopify shows what Trajekt is asking for: read-only access to products, inventory and '
    'discounts (discounts are used for Google promotions feeds). Approve it and Shopify sends you straight back to Trajekt, which '
    'confirms the connection and starts the first import.</p>\n'
    '<h2>Manual API access, if you need it</h2>\n<p>If your organisation does not allow app approvals, the feed settings also have a '
    'manual option: create an app in Shopify with read_products and read_inventory access and paste its Client ID and Client secret '
    'into Trajekt. The one-click route is simpler and is what we recommend.</p>\n'
    '<h2>Do it later if you prefer</h2>\n<p>You can create a feed and explore Trajekt first and connect Shopify from the feed\'s settings '
    'whenever you are ready. The feed runs once the connection is in place.</p>\n' + SHOPIFY_STEPS_HTML)
SHOPIFY_DESC = "How to connect a Shopify store to Trajekt in one click: approve read-only access in Shopify and your catalogue imports."
SHOPIFY_BLOG = (
    "Connecting Shopify takes one click. In Trajekt, create a feed with Shopify as the source, enter your .myshopify.com domain "
    "and click <strong>Connect with Shopify</strong>. Shopify asks you to approve read-only access to products, inventory and "
    "discounts, then sends you back to Trajekt and the first catalogue import starts. There is no app to create and no token to copy. "
    'Step by step: <a href="/help/connect-shopify">connect your Shopify store</a>.')


def apply_shopify_connect(h, path):
    if path == "help/connect-shopify.html":
        i = h.find('<p class="kb-lede">'); j = h.find("</ol>", i)
        if i > -1 and j > -1 and 'class="kb-steps"' in h[i:j + 5]:
            h = h[:i] + SHOPIFY_HELP_BODY + h[j + 5:]
        else:
            CORR_MISS.append((path, "shopify help body"))
        h = h.replace("How to connect a Shopify store to Trajekt using an Admin API access token, step by step, no app install required.", SHOPIFY_DESC)
        def ld(m):
            d = json.loads(m.group(1))
            items = d.get("@graph", [d])
            for it in items:
                if it.get("@type") == "HowTo":
                    it["step"] = [
                        {"@type": "HowToStep", "position": 1, "name": "Create a feed with Shopify as the source", "text": "In Trajekt, add a feed and choose Shopify."},
                        {"@type": "HowToStep", "position": 2, "name": "Enter your .myshopify.com domain", "text": "For example yourshop.myshopify.com, even if your shop uses a custom domain."},
                        {"@type": "HowToStep", "position": 3, "name": "Click Connect with Shopify", "text": "Shopify asks you to approve read-only access to products, inventory and discounts."},
                        {"@type": "HowToStep", "position": 4, "name": "Approve and return to Trajekt", "text": "The connection is saved and the first catalogue import starts."}]
                if it.get("@type") == "FAQPage":
                    for q in it.get("mainEntity", []):
                        if q.get("name") == "Does connecting via API affect my storefront?":
                            q["name"] = "Does connecting Shopify affect my storefront?"
                            q["acceptedAnswer"]["text"] = "No. Trajekt asks for read-only access, so it can read your catalogue but makes no changes to your store, themes or orders."
            return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"
        h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, h, flags=re.S)
        h = re.sub(r"Does connecting via API affect my storefront\?(</[a-z]+>\s*<[^>]+>)No\. A read-only custom app only lets Trajekt read your catalogue\. It makes no changes to your store, themes or orders\.",
                   r"Does connecting Shopify affect my storefront?\1No. Trajekt asks for read-only access, so it can read your catalogue but makes no changes to your store, themes or orders.", h)
    elif path == "blog/shopify-feed-management.html":
        h, n = re.subn(r'<h2>Setting up Trajekt with Shopify: the quick guide</h2>\s*<ol>.*?</ol>\s*<p>No Shopify app listing.*?</p>',
                       '<h2>Setting up Trajekt with Shopify: the quick guide</h2>\n<p>' + SHOPIFY_BLOG + "</p>", h, count=1, flags=re.S)
        if not n: CORR_MISS.append((path, "shopify setup"))
    elif path == "blog/shopify-to-chatgpt.html":
        h, n = re.subn(r"<p>Trajekt connects to your Shopify store via the Admin GraphQL API\. In your Shopify admin:.*?</p>",
                       "<p>" + SHOPIFY_BLOG + "</p>", h, count=1, flags=re.S)
        if not n: CORR_MISS.append((path, "shopify setup"))
    elif path == "blog/shopify-to-chatgpt-end-to-end.html":
        h, n = re.subn(r"(<h2>Phase 2: Connecting your Shopify store[^<]*</h2>\s*)<p>In your Shopify admin:.*?</p>",
                       lambda m: m.group(1) + "<p>" + SHOPIFY_BLOG + " The first import usually takes a few minutes, longer for very large catalogues.</p>", h, count=1, flags=re.S)
        if not n: CORR_MISS.append((path, "shopify setup"))
    return h


# ══ Rewritten long-form posts: _build/blog/<slug>.json replaces the article (Dec 2026 rewrite) ═════
BLOG_DIR = BUILD / "blog"


PUBLISHED = json.loads((Path(__file__).parent / "blog" / "PUBLISHED.json").read_text())
_MONTHS = "January February March April May June July August September October November December".split()


def _nice_date(iso, short=False):
    y, m, d = (int(x) for x in iso[:10].split("-"))
    mon = _MONTHS[m - 1][:3] if short else _MONTHS[m - 1]
    return f"{d} {mon} {y}"


# New posts (2027 schedule): a _build/blog/<slug>.json with "new": true and no page in BASE. The page is
# made from a template post (slug swapped), then apply_blog_rewrite fills it from the JSON exactly as for
# a rewrite. Optional "category" sets the badge. A post goes live only once PUBLISHED.json has its date.
NEW_POST_TEMPLATE = "feed-audit-checklist"
NEW_POST_TEMPLATE_BADGE = "Feed Strategy"


def new_posts():
    out = {}
    for f in sorted(BLOG_DIR.glob("*.json")):
        if f.name in ("ANGLES.json", "PUBLISHED.json"):
            continue
        try:
            d = json.loads(f.read_text())
        except Exception:
            continue
        if isinstance(d, dict) and d.get("new") and d.get("slug") == f.stem and f.stem in PUBLISHED:
            out[f.stem] = d
    return out


NEW_POSTS = new_posts()


def new_post_source(path):
    slug = path[5:-5]
    d = NEW_POSTS[slug]
    src = base_file(f"blog/{NEW_POST_TEMPLATE}.html").replace(f"/blog/{NEW_POST_TEMPLATE}", f"/blog/{slug}")
    return src.replace(f">{NEW_POST_TEMPLATE_BADGE}</span>", f">{htmllib.escape(d.get('category') or 'Guide')}</span>", 1)


def _new_post_card(slug, d):
    return (f'<a href="/blog/{slug}" style="display:block;background:var(--card);border:1px solid var(--border);border-radius:var(--r-lg);padding:24px;text-decoration:none;transition:box-shadow .15s" onmouseover="this.style.boxShadow=\'0 4px 20px rgba(0,0,0,.08)\'" onmouseout="this.style.boxShadow=\'none\'">\n'
            '  <div style="margin-bottom:10px"></div>\n'
            f'  <h2 style="font-size:17px;font-weight:700;color:var(--t1);margin-bottom:8px;line-height:1.35">{htmllib.escape(d["title"])}</h2>\n'
            f'  <p style="font-size:14px;color:var(--t2);line-height:1.6;margin-bottom:14px">{htmllib.escape(d["summary"])}</p>\n'
            '  <span style="font-size:13px;color:var(--blue);font-weight:600">Read article</span>\n</a>\n')


def apply_blog_index(h, path):
    """Blog index: cards carry the rewritten titles and summaries, newest first, with publish dates;
    the featured card is the automotive flagship guide."""
    if path != "blog/index.html":
        return h
    def data(slug):
        f = BLOG_DIR / (slug + ".json")
        return json.loads(f.read_text()) if f.exists() else None
    def mins_of(d):
        return max(1, round(len(htmllib.unescape(re.sub(r"<[^>]+>", " ", d["body_html"])).split()) / 230))
    g0 = h.find('<div id="blog-grid"')
    if g0 < 0:
        return h
    g1 = h.find(">", g0) + 1
    have = set(re.findall(r'<a href="/blog/([a-z0-9-]+)" style="display:block;', h[g1:]))
    extra = "".join(_new_post_card(s, d) for s, d in NEW_POSTS.items() if s not in have)
    if extra:
        h = h[:g1] + "\n" + extra + h[g1:]
    cards = list(re.finditer(r'<a href="/blog/([a-z0-9-]+)" style="display:block;.*?</a>\s*', h[g1:], re.S))
    if not cards:
        return h
    end = g1 + cards[-1].end()
    out = []
    for m in cards:
        slug, card = m.group(1), m.group(0).strip()
        if f"blog/{slug}" in MERGED:
            continue
        d = data(slug)
        if d:
            card = re.sub(r'(<h2[^>]*>).*?(</h2>)', lambda x: x.group(1) + htmllib.escape(d["title"]) + x.group(2), card, count=1, flags=re.S)
            card = re.sub(r'(<p style="font-size:14px[^>]*>).*?(</p>)', lambda x: x.group(1) + htmllib.escape(d["summary"]) + x.group(2), card, count=1, flags=re.S)
            if slug in PUBLISHED:
                card = card.replace('<span style="font-size:13px;color:var(--blue);font-weight:600">Read article</span>',
                    f'<span style="display:flex;justify-content:space-between;gap:10px;align-items:center"><span style="font-size:13px;color:var(--blue);font-weight:600">Read article</span>'
                    f'<span style="font-size:12px;color:var(--t3)">{_nice_date(PUBLISHED[slug], True)} &#183; {mins_of(d)} min read</span></span>', 1)
        out.append((PUBLISHED.get(slug, ""), card))
    out.sort(key=lambda x: x[0], reverse=True)
    h = h[:g1] + "\n" + "\n".join(c for _, c in out) + "\n" + h[end:]
    # ItemList schema: drop posts merged into commercial pages, renumber the rest
    def _itemlist(m):
        try:
            j = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        def walk(o):
            if isinstance(o, dict):
                if o.get("@type") == "ItemList" and isinstance(o.get("itemListElement"), list):
                    keep = [e for e in o["itemListElement"] if not any(
                        str(e.get("url", "")).rstrip("/").endswith("/" + k) for k in MERGED if k.startswith("blog/"))]
                    for i, e in enumerate(keep, 1):
                        e["position"] = i
                    o["itemListElement"] = keep
                    if "numberOfItems" in o:
                        o["numberOfItems"] = len(keep)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(j)
        return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
    h = re.sub(r'<script type="application/ld\+json">(.*?)</script>',
               lambda m: _itemlist(m) if '"ItemList"' in m.group(1) else m.group(0), h, flags=re.S)
    # Featured card: the Google Vehicle Ads guide, merged into its commercial page on 16 Dec 2026
    fd = {"title": "Google Vehicle Ads UK: the complete dealer guide to access, feeds and approval",
          "summary": "Who qualifies for the UK open beta, the setup order, every attribute Google lists for UK stock, "
                     "the feed-versus-page checks, finance and VAT rules, and the disapprovals you will see by name."}
    f0 = h.find('<a href="/blog/why-chatgpt-product-feed-matters" style="text-decoration:none;display:grid')
    if f0 > -1:
        f1 = h.find("</a>", f0) + 4
        feat = (f'<a href="/google-vehicle-ads-feed" style="text-decoration:none;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;background:var(--card);border:1px solid var(--border);border-radius:var(--r-lg);padding:36px;margin-bottom:40px">\n'
                '<div>\n<span class="article-cat cat-purple">Automotive, Featured</span>\n'
                f'<h2 style="color:var(--t1);margin-bottom:12px;font-size:clamp(18px,2.5vw,26px)">{htmllib.escape(fd["title"])}</h2>\n'
                f'<p style="margin-bottom:20px">{htmllib.escape(fd["summary"])}</p>\n'
                '<div style="display:flex;gap:12px;align-items:center"><span class="btn btn-blue" style="font-size:13px;padding:8px 16px">Read article</span>'
                f'<span style="font-size:12px;color:var(--t3)">Updated 16 Dec 2026</span></div>\n</div>\n'
                '<div style="background:var(--card2);border-radius:var(--r-lg);padding:28px;display:flex;flex-direction:column;gap:12px">'
                '<div style="background:var(--ink-bg);border-radius:8px;padding:16px;font-family:monospace;font-size:11px;color:#a79dff;line-height:1.8">'
                '<div style="color:rgba(255,255,255,.4);margin-bottom:6px">vehicles.xml, Google vehicle ads</div>'
                '<div>&lt;g:id&gt;STK-20418&lt;/g:id&gt;</div><div>&lt;g:brand&gt;Ford&lt;/g:brand&gt;</div>'
                '<div>&lt;g:model&gt;Puma&lt;/g:model&gt;</div><div>&lt;g:mileage&gt;18450 miles&lt;/g:mileage&gt;</div>'
                '<div>&lt;g:price&gt;17995.00 GBP&lt;/g:price&gt;</div></div>'
                '<div style="background:var(--blue-lt);border-radius:8px;padding:14px;font-size:13px;color:var(--blue)">'
                'Since April 2026 Google checks every vehicle in the feed against its page. Price or mileage that disagree bring an account warning, then disapproval.</div>'
                '</div>\n</a>')
        h = h[:f0] + feat + h[f1:]
    return h


def _blog_data(path):
    if not path.startswith("blog/") or path == "blog/index.html":
        return None
    f = BLOG_DIR / (path[5:-5] + ".json")
    return json.loads(f.read_text()) if f.exists() else None


def _attr(s):
    return htmllib.escape(s, quote=True)


def apply_blog_rewrite(h, path):
    d = _blog_data(path)
    if not d:
        return h
    a = h.find("<article")
    ends = [h.find(x, a) for x in ('<section class="section section-alt x-related"', '<section class="managed-panel"',
                                   '<section class="x-sec" data-block="faq"', '<section id="main-content"', "<footer")]
    ends = [e for e in ends if e > a]
    if a < 0 or not ends:
        CORR_MISS.append((path, "blog rewrite: article region"))
        return h
    e = min(ends)
    old = h[a:e]
    ph = re.search(r'<div class="x-ph".*?</div>', old, re.S)
    badges = re.findall(r'<span style="[^"]*background:var\(--blue-lt\)[^"]*">([^<]+)</span>', old)
    crumb = d.get("crumb") or d["title"]
    words = len(htmllib.unescape(re.sub(r"<[^>]+>", " ", d["body_html"])).split())
    mins = max(1, round(words / 230))
    pub = PUBLISHED.get(path[5:-5])
    badge_html = "".join(
        f'<span style="display:inline-flex;font-size:11px;font-weight:600;padding:3px 10px;border-radius:20px;background:var(--blue-lt);color:var(--blue)">{x}</span>'
        for x in badges[:3])
    author = ('<div class="post-author"><div class="av">GL</div><div><b><a href="/about#gav" rel="author" style="color:inherit;text-decoration:none">'
              'Gav Lowther</a></b><span>Founder, Trajekt</span><p>' + AUTHOR_BIO + "</p></div></div>")
    new = (
        '<article class="post">\n<header style="background:var(--card);border-bottom:1px solid var(--border);padding:56px 24px 48px" class="has-ph">'
        + (ph.group(0) if ph else "")
        + '<div style="max-width:760px;margin:0 auto"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a>'
        '<span class="sl" aria-hidden="true">/</span><a href="/blog">Blog</a><span class="sl" aria-hidden="true">/</span>'
        f'<span aria-current="page">{htmllib.escape(crumb)}</span></nav>'
        f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px">{badge_html}</div>'
        f'<h1>{htmllib.escape(d["title"])}</h1><p class="post-lede">{htmllib.escape(d["summary"])}</p>'
        f'<div class="post-meta"><span>By <a href="/about#gav" rel="author">Gav Lowther</a> &nbsp;&#183;&nbsp; '
        + (f'Published {_nice_date(pub)} &nbsp;&#183;&nbsp; ' if pub else '')
        + f'Updated {d.get("updated", "14 December 2026")} &nbsp;&#183;&nbsp; {mins} min read</span></div></div></header>\n'
        f'<div class="post-wrap"><div class="article-body post-body">{d["body_html"]}</div></div>\n{author}\n</article>\n')
    h = h[:a] + new + h[e:]
    # Old FAQ out (visible and schema); the new FAQs go in, and sync_faq rebuilds FAQPage from them.
    h = re.sub(r'<section class="x-sec" data-block="faq".*?</section>\s*', "", h, flags=re.S)
    def ld(m):
        try:
            j = json.loads(m.group(1))
        except Exception:
            return m.group(0)
        items = j.get("@graph", [j]) if isinstance(j, dict) else j
        keep = []
        for it in items:
            t = it.get("@type")
            if t == "FAQPage":
                continue
            if t in ("BlogPosting", "Article"):
                it["headline"] = d["title"][:110]
                it["description"] = d["seo_description"]
                it["dateModified"] = d.get("date_modified", "2026-12-14T09:00:00+00:00")
                if pub: it["datePublished"] = pub
                it["wordCount"] = words
            keep.append(it)
        if not keep:
            return ""
        if isinstance(j, dict) and "@graph" in j:
            j["@graph"] = keep
        else:
            j = keep[0] if len(keep) == 1 else keep
        return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False, separators=(",", ":")) + "</script>"
    h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, h, flags=re.S)
    h = structured.append_faq(h, [(x["q"], x["a"]) for x in d["faqs"]])
    title = d["seo_title"] if d["seo_title"].endswith("| Trajekt") else d["seo_title"] + " | Trajekt"
    h = re.sub(r"<title>[^<]*</title>", f"<title>{htmllib.escape(title)}</title>", h, count=1)
    for pat, val in ((r'(<meta name="description" content=")[^"]*', d["seo_description"]),
                     (r'(<meta name="twitter:description" content=")[^"]*', d["seo_description"]),
                     (r'(<meta property="og:description" content=")[^"]*', d["seo_description"]),
                     (r'(<meta name="twitter:title" content=")[^"]*', d["title"]),
                     (r'(<meta property="og:title" content=")[^"]*', d["title"])):
        h = re.sub(pat, lambda m: m.group(1) + _attr(val), h, count=1)
    return h


# ══ Free feed checker promo on every page (Gav, 18 Dec 2026) ═══════════════════════
# A compact band above the footer on every page except the checker itself. The box submits to
# /feed-audit?url=...&channel=... and the checker pre-fills and runs from those params (site.js).
# Vehicle pages default to Google Vehicle ads, Awin pages to Awin, everything else to Google Shopping.
PROMO_SKIP = {"feed-audit.html", "404.html"}


def insert_checker_promo(h, path):
    if path in PROMO_SKIP or 'id="feed-check"' in h or 'class="fcp"' in h:
        return h
    j = h.rfind("<footer")
    if j < 0:
        return h
    c = cluster(path)
    chan, head, what = {
        "auto": ("google_vehicles", "How healthy is your vehicle feed?",
                 "Paste your vehicle feed link and we score it against Google Vehicle ads: required fields, pricing, mileage, images and more."),
        "awin": ("awin", "How healthy is your Awin feed?",
                 "Paste your feed link and we score it against Awin's feed requirements: required fields, deep links, pricing, stock and more."),
    }.get(c, ("google", "How healthy is your Google Shopping feed?",
              "Paste your feed link or Shopify store and we run over 150 checks built on Google's product data specification, including the new AI attributes."))
    band = (
        '<section class="fcp" aria-labelledby="fcp-h"><div class="container fcp-in">'
        '<div class="fcp-copy"><span class="fcp-eyebrow">Free feed checker</span>'
        f'<h2 id="fcp-h">{head}</h2><p>{what} See every issue and the products affected in seconds. Free, no sign-up.</p></div>'
        '<form class="fcp-form" action="/feed-audit#check" method="get">'
        '<input name="url" inputmode="url" autocomplete="url" spellcheck="false" required maxlength="2000" '
        'placeholder="yourstore.co.uk" aria-label="Your feed link or store address">'
        f'<input type="hidden" name="channel" value="{chan}">'
        '<button type="submit" class="btn btn-primary">Check my feed</button>'
        '<a class="fcp-more" href="/feed-audit">See what it checks</a></form>'
        '</div></section>\n'
    )
    return h[:j] + band + h[j:]


GENERATED = set(errors.paths()) | set(glossary.paths())


def build_page(path):
    bespoke = BUILD / "pages" / path
    generated = path in GENERATED
    if generated:
        src = shell.shell(glossary.fragment(path) if path in glossary.paths() else errors.fragment(path))
    else:
        if bespoke.exists():
            src = shell.shell(bespoke.read_text())
        elif path.startswith("blog/") and path[5:-5] in NEW_POSTS:
            src = new_post_source(path)
        else:
            src = base_file(path)
    src = re.sub(r"\{\{ICON:([a-z]+)\}\}", lambda m: chrome.icon(m.group(1)), src)
    src = expand_photo_tokens(src)
    src = src.replace("{{TWO_WAYS}}", two_ways(path, True)).replace("{{TWO_WAYS:self}}", two_ways(path, False))
    if '{{ERROR_' in src:
        src = src.replace('{{ERROR_INDEX}}', errors.decoder_index()).replace('{{ERROR_LIBS}}', errors.libs_cards())
    h = src
    if not bespoke.exists() and not generated:
        h = transform_inline_styles(h)
    h, n1, n2 = swap_chrome(h)
    h = house_style(h)
    if not bespoke.exists() and not generated:
        h = rework_ctas(h, path)
        h = insert_panel(h, path)
    h = apply_seo(h, path)
    h = insert_error_library(h, path)
    h = dms.apply(h, path)
    h = faqx.apply(h, path)
    h = corrections.apply(h, path, CORR_MISS)
    h = apply_offer(h, path)
    h = apply_managed_pricing(h, path)
    h = apply_author(h, path)
    h = strip_removed(h, path)
    h = apply_shopify_connect(h, path)
    h = helpfix.apply(h, path, CORR_MISS)
    h = apply_blog_rewrite(h, path)
    h = apply_seo(h, path, SEO_CTR)  # CTR pass (seo-ctr.json) wins over every earlier title/description
    h = apply_blog_index(h, path)
    h = add_photos(h, path)
    h = set_og_image(h, path)
    h = structured.sync_faq(h)
    h = structured.fix_breadcrumbs(h, path)
    h = structured.enrich_schema(h, path, TODAY)
    # audit form endpoint
    h = h.replace('data-endpoint=""', f'data-endpoint="{AUDIT_API}"')
    # Sourced-claims sweep (claims.py): written against the final built page, so it runs last.
    for _old, _new in ([] if path in corrections.REWRITTEN else claims.CLAIMS.get(path, [])):
        if _old in h:
            h = h.replace(_old, _new)
        elif _new not in h:
            CORR_MISS.append((path, 'claim: ' + _old[:60]))
    # Merged pages (MERGED): runs last so links added by blog rewrites and claims are caught too.
    h = truth.apply(h, path, CORR_MISS)  # what the app really does: connections and channels
    h = structured.sync_faq(h, final=True)  # answers may have changed, so rebuild the FAQ data from the page
    h = rewrite_merged(h, path)
    h = autolink(h, path)
    h = insert_checker_promo(h, path)
    truth.check(h, path, CORR_MISS)
    return h, (n1, n2)


# ══ Contextual links to the money pages (16 Dec 2026 Awin/automotive review) ═════
# Search Console showed /google-vehicle-ads-feed losing "google vehicle ads" to weaker pages: vehicle pages
# mention Google Vehicle ads up to ten times each but link it only from the nav. On automotive and affiliate
# pages, the first unlinked mention in body copy (inside a <p> or <li>, outside nav/footer, not in a heading)
# becomes a link, unless the page already links the target in its body.
AUTOLINK = [
    ("auto", r"Google Vehicle [Aa]ds", "/google-vehicle-ads-feed"),
    ("auto", r"Meta Automotive Inventory Ads", "/meta-vehicle-ads-feed"),
    ("auto", r"Microsoft (?:Advertising )?(?:vehicle|automotive) ads", "/microsoft-vehicle-ads"),
    ("any", r"Awin product (?:data )?feeds?", "/awin-product-feed"),
    ("any", r"affiliate (?:product )?feeds", "/affiliate-product-feeds"),
]


PAGES_BUILDING = set()  # filled by main() from page_list()


def autolink(h, path):
    c = cluster(path)
    a, b = h.find('<main'), h.rfind('</main>')
    if a < 0 or b < 0:  # older template pages have no <main>: use the content between the h1 and the footer
        a, b = h.find('<h1'), h.rfind('<footer')
    if a < 0 or b <= a:
        return h
    body = h[a:b]
    for scope, pat, target in AUTOLINK:
        if scope == "auto" and c != "auto":
            continue
        tgt = target.lstrip("/") + ".html"
        if path == tgt or tgt not in PAGES_BUILDING:
            continue
        if re.search(r'href="(?:https://www\.trajekt\.co\.uk)?' + re.escape(target) + r'(?=["#?])', body):
            continue
        done = False

        def para(m):
            nonlocal done
            if done:
                return m.group(0)
            # split the paragraph into tags and text; only link text that is not already inside an <a>
            toks, depth = re.split(r"(<[^>]+>)", m.group(0)), 0
            for i, t in enumerate(toks):
                if t.startswith("<a ") or t.startswith("<a>"):
                    depth += 1
                elif t.startswith("</a"):
                    depth -= 1
                elif not t.startswith("<") and depth == 0 and not done:
                    mm = re.search(r"\b" + pat + r"\b", t)
                    if mm:
                        toks[i] = t[:mm.start()] + f'<a href="{target}">{mm.group(0)}</a>' + t[mm.end():]
                        done = True
            return "".join(toks)
        body = re.sub(r"<(p|li)\b[^>]*>.*?</\1>", para, body, flags=re.S)
    return h[:a] + body + h[b:]


# ══ Sitemap ═════════════════════════════════════════════════════════════════════
TODAY = "2026-12-14"


# Real "last changed" dates. The sitemap used to stamp one fixed date on 183 pages, which gives Google no reason
# to recrawl a page we have just improved. The ledger keeps a hash of each page's own words (title, description
# and body copy, not the nav, footer or related links); the date moves only when those words change.
LASTMOD = BUILD / "data" / "lastmod.json"


def content_hash(h):
    import hashlib
    a = h.find("<h1")
    ends = [x for x in (h.find('class="fcp"'), h.find('class="related'), h.rfind("<footer")) if x > a]
    body = re.sub(r"<(script|style|svg)\b.*?</\1>", "", h[a:min(ends)], flags=re.S)
    text = re.sub(r"\W+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", body)))
    t = (re.search(r"<title>(.*?)</title>", h, re.S) or ["", ""])[1]
    d = (re.search(r'<meta name="description" content="([^"]*)', h) or ["", ""])[1]
    return hashlib.sha256(f"{t}|{d}|{text}".encode()).hexdigest()[:16]


def content_date(ledger, p, h, fallback):
    import datetime
    k = content_hash(h)
    if p not in ledger or ledger[p][0] != k:
        ledger[p] = [k, datetime.date.today().isoformat()]
    return ledger[p][1]


def write_sitemap(pages):
    """Regenerate sitemap.xml from the built pages: canonical URL of every indexable page, with its real change date."""
    ledger = json.loads(LASTMOD.read_text()) if LASTMOD.exists() else {}
    old = {}
    try:
        for m in re.finditer(r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", base_file("sitemap.xml")):
            old[m.group(1)] = m.group(2)
    except Exception:
        pass
    rows = []
    for p in pages:
        h = (ROOT / p).read_text()
        if re.search(r'<meta\s+name="robots"\s+content="[^"]*noindex', h):
            continue
        c = re.search(r'<link\s+rel="canonical"\s+href="([^"]+)"', h)
        if not c:
            continue
        url = c.group(1)
        rows.append((url, content_date(ledger, p, h, old.get(url))))
    LASTMOD.write_text(json.dumps(dict(sorted(ledger.items())), indent=0) + "\n")
    rows.sort(key=lambda r: (r[0] != "https://www.trajekt.co.uk/", r[0]))
    body = "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n" for u, d in rows)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
    return len(rows)


# Every link into the app says which tab to open: "Sign in" links land on the Sign in tab, every other
# app link (Start for free, Get started, Start 90 days free ...) goes to app onboarding (/onboarding/), where a
# signed-out visitor creates an account first. Sign in keeps ?view=signin, which the app reads.
APP_LINK_RE = re.compile(r'(<a\b[^>]*?\bhref=")https://app\.trajekt\.co\.uk(?:/onboarding/?|/?(?:\?view=\w+)?)("[^>]*>)(.*?)(</a>)', re.S)
SIGNUP_URL = "https://app.trajekt.co.uk/onboarding/"  # Gav, 16 Dec 2026: every sign-up CTA opens app onboarding


def app_link_intent(h):
    def rep(m):
        text = re.sub(r"<[^>]+>", " ", m.group(3))
        view = "signin" if re.search(r"\b(sign|log)\s*in\b", text, re.I) else "signup"
        url = "https://app.trajekt.co.uk/?view=signin" if view == "signin" else SIGNUP_URL
        return f"{m.group(1)}{url}{m.group(2)}{m.group(3)}{m.group(4)}"
    return APP_LINK_RE.sub(rep, h)


CONSENT_DEFAULT = """<!-- Consent Mode v2: nothing non-essential until the visitor chooses (site.js banner) -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  (function(){var c=(document.cookie.match(/(?:^|; )tj_consent=([^;]+)/)||[])[1];
  var g=c==='granted'?'granted':'denied';
  gtag('consent','default',{ad_storage:g,ad_user_data:g,ad_personalization:g,analytics_storage:g,wait_for_update:500});
  gtag('set','ads_data_redaction',g==='denied');gtag('set','url_passthrough',true);})();
</script>"""


def consent_default(h):
    """Consent defaults must run before gtag.js and GTM, so they go first in <head>."""
    if "gtag('consent','default'" in h:
        return h
    i = h.find("<!-- Google tag (gtag.js) -->")
    if i < 0:
        i = h.find('<script async src="https://www.googletagmanager.com/gtag/js')
    if i < 0:
        return h
    return h[:i] + CONSENT_DEFAULT + "\n" + h[i:]


def technical(h, path):
    """Last pass on every page: the sitewide faults found by techaudit.py on 20 Dec 2026."""
    if 'id="main-content"' not in h:  # skip link went nowhere on 14 rebuilt posts
        h = h.replace('<article class="post">', '<article class="post" id="main-content">', 1)
    h = re.sub(r'(<iframe src="https://www\.googletagmanager\.com/ns\.html[^"]*")(?![^>]*title=)', r'\1 title="Google Tag Manager"', h)
    if 'property="og:site_name"' not in h:
        h = re.sub(r'(<meta property="og:type"[^>]*>)', r'\1\n<meta property="og:site_name" content="Trajekt">', h, count=1)
    # Heading outline: a jump such as h2 to h4 confuses screen readers and parsers. Keep the look, state the true level.
    a, b = h.find("<h1"), h.rfind("<footer")
    prev = [1]

    def level(m):
        n = int(m.group(1))
        want = min(n, prev[0] + 1)
        prev[0] = want
        return m.group(0) if want == n or "aria-level" in m.group(2) else f'<h{n}{m.group(2)} role="heading" aria-level="{want}">'
    if 0 <= a < b:
        h = h[:a] + re.sub(r"<h([1-6])\b([^>]*)>", level, h[a:b]) + h[b:]
    return h


def main():
    global CSS_PATH, JS_PATH
    (ROOT / "assets").mkdir(exist_ok=True)
    legacy = base_file("style.css")
    css = "/* Trajekt 2026. Generated by _build/build.py: legacy rules colour-mapped, then the 2026 layer. */\n"
    css += transform_css(legacy) + "\n" + (BUILD / "layer.css").read_text()
    js = (BUILD / "site.js").read_text()
    if re.search(r"gtag\('event',\s*name\b", js):   # GTM would pass this copy on to GA4 as a second event
        raise SystemExit("site.js: the Google Ads copy of an event needs the ads_ prefix, or GA4 counts it twice")
    # /assets/ is served immutable for a year (vercel.json), so the file name carries a content hash:
    # any CSS or JS change gets a new URL and reaches returning visitors on the next deploy.
    import hashlib
    CSS_PATH = f"/assets/trajekt-{hashlib.sha256(css.encode()).hexdigest()[:10]}.css"
    JS_PATH = f"/assets/trajekt-{hashlib.sha256(js.encode()).hexdigest()[:10]}.js"
    for old in (ROOT / "assets").glob("trajekt-*.css"):
        old.unlink()
    for old in (ROOT / "assets").glob("trajekt-*.js"):
        old.unlink()
    (ROOT / CSS_PATH.lstrip("/")).write_text(css)
    (ROOT / JS_PATH.lstrip("/")).write_text(js)
    pages = page_list()
    PAGES_BUILDING.update(pages)
    for r in list(REMOVED) + list(MERGED):
        (ROOT / (r + ".html")).unlink(missing_ok=True)
    miss = []
    for p in pages:
        h, (n1, n2) = build_page(p)
        if n1 != 1 or n2 != 1:
            miss.append((p, n1, n2))
        h = app_link_intent(h)
        h = consent_default(h)
        # Source tracking goes after a #, so each page does not create its own crawlable /feed-audit?ref=... URL (site.js reads it)
        h = technical(h, p)
        h = re.sub(r'href="(?:https://www\.trajekt\.co\.uk)?/feed-audit\?ref=', 'href="/feed-audit#ref=', h)
        out = ROOT / p
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(h)
    n_rel = related.run(ROOT, pages)
    cards = []
    for p in pages:
        if p != "404.html":
            cards.append(og_card((ROOT / p).read_text(), p))
    (BUILD / "og-cards.json").write_text(json.dumps(cards, indent=1))
    n = write_sitemap(pages)
    llms.write(ROOT, pages)
    print(f"related links added on {n_rel} pages")
    if CORR_MISS:
        print("CORRECTIONS NOT APPLIED (source text changed):", CORR_MISS)
    print(f"built {len(pages)} pages  css={len(css)//1024}KB  chrome-miss={miss}  sitemap={n}")


if __name__ == "__main__":
    main()
    if "--check" in sys.argv:
        subprocess.run([sys.executable, str(BUILD / "qa.py")], check=False)
