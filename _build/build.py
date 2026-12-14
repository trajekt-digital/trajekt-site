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
    if re.search(r"vehicle|automotive|dms|dealer|motorhome|caravan|campervan|leisure", p):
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


def rework_ctas(h, path):
    ref = path.replace(".html", "").replace("/index", "")
    audit_href = f"{chrome.AUDIT_URL}?ref={ref}"

    def actions(m):
        kind, inner = m.group(1), m.group(2)
        apps = [a for a in re.findall(r"<a [^>]*>.*?</a>", inner, re.S) if "app.trajekt.co.uk" in a]
        if not apps:
            return m.group(0)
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


def apply_seo(h, path):
    o = SEO.get(path)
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


ICON_TAGS = '<link rel="icon" type="image/svg+xml" href="/images/trajekt-icon.svg">\n<link rel="icon" type="image/png" sizes="96x96" href="/images/favicon-96.png">\n<link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png">\n<link rel="apple-touch-icon" sizes="180x180" href="/images/apple-touch-icon.png">'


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
        h = h.replace("</head>", '<link rel="preconnect" href="https://images.unsplash.com" crossorigin>\n</head>', 1)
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


def insert_error_library(h, path):
    if 'data-panel="errlib"' in h:
        return h
    if path in ERRLIB_PAGES:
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
             f'<p style="margin-top:26px"><a class="x-more" href="/{base}">See all {len(by)} {name} errors</a></p></div></section>\n')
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
    if re.search(r"motorhome|caravan|campervan|leisure", p):
        return "Leisure vehicles"
    if re.search(r"vehicle|automotive|dms|dealer|navigator", p):
        return "Automotive"
    if "awin" in p:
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
    return sorted(set(pages) | set(extra) | set(errors.paths()) | set(glossary.paths()))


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
MANAGED_PRICING_A = ("Managed feed management is priced on scope: how many products or vehicles you have, how many channels "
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
                  "Have our specialists run your feeds, priced on the scope of your catalogue. Or run them yourself on "
                  "the platform: every plan free for 90 days, no card needed, then from £19 a month.</p>", 1)
    items = "".join(f'<div class="mp-item">{chrome.icon(i)}<div><h3>{t}</h3><p>{d}</p></div></div>' for i, t, d in MANAGED_ITEMS)
    managed = (
        '<section class="managed-panel" data-block="managed-pricing" id="managed"><div class="container">'
        '<div class="mp-head"><span class="eyebrow">Managed service</span><h2>We run your feeds. Priced on scope.</h2>'
        '<p>A specialist team builds, watches and improves your product and vehicle feeds across Google, Meta, Microsoft, '
        'Awin and AI shopping. The monthly fee depends on your catalogue size, channels, data sources and how much '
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


GENERATED = set(errors.paths()) | set(glossary.paths())


def build_page(path):
    bespoke = BUILD / "pages" / path
    generated = path in GENERATED
    if generated:
        src = shell.shell(glossary.fragment(path) if path in glossary.paths() else errors.fragment(path))
    else:
        src = shell.shell(bespoke.read_text()) if bespoke.exists() else base_file(path)
    src = re.sub(r"\{\{ICON:([a-z]+)\}\}", lambda m: chrome.icon(m.group(1)), src)
    src = expand_photo_tokens(src)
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
    h = add_photos(h, path)
    h = set_og_image(h, path)
    h = structured.sync_faq(h)
    h = structured.fix_breadcrumbs(h, path)
    h = structured.enrich_schema(h, path, TODAY)
    # audit form endpoint
    h = h.replace('data-endpoint=""', f'data-endpoint="{AUDIT_API}"')
    return h, (n1, n2)


# ══ Sitemap ═════════════════════════════════════════════════════════════════════
TODAY = "2026-12-14"


def write_sitemap(pages):
    """Regenerate sitemap.xml from the built pages: canonical URL of every indexable page.
    Keeps main's lastmod unless the page is bespoke, SEO-overridden or new."""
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
        changed = (BUILD / "pages" / p).exists() or p in SEO or url not in old or p in GENERATED
        rows.append((url, TODAY if changed else old[url]))
    rows.sort(key=lambda r: (r[0] != "https://www.trajekt.co.uk/", r[0]))
    body = "".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n" for u, d in rows)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
    return len(rows)


def main():
    global CSS_PATH, JS_PATH
    (ROOT / "assets").mkdir(exist_ok=True)
    legacy = base_file("style.css")
    css = "/* Trajekt 2026. Generated by _build/build.py: legacy rules colour-mapped, then the 2026 layer. */\n"
    css += transform_css(legacy) + "\n" + (BUILD / "layer.css").read_text()
    js = (BUILD / "site.js").read_text()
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
    miss = []
    for p in pages:
        h, (n1, n2) = build_page(p)
        if n1 != 1 or n2 != 1:
            miss.append((p, n1, n2))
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
    print(f"related links added on {n_rel} pages")
    if CORR_MISS:
        print("CORRECTIONS NOT APPLIED (source text changed):", CORR_MISS)
    print(f"built {len(pages)} pages  css={len(css)//1024}KB  chrome-miss={miss}  sitemap={n}")


if __name__ == "__main__":
    main()
    if "--check" in sys.argv:
        subprocess.run([sys.executable, str(BUILD / "qa.py")], check=False)
