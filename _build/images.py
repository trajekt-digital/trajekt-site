"""Photography for every page.

A curated library of free-licence Unsplash photos (images.json: id, theme, alt, lum = mean
luminance 0-255 measured from a thumbnail). Each page gets a cinematic hero photo and, where the
layout allows, a second in-page photo. Pools are chosen from the page path; within a pool the
least-used photo wins, so the set is spread evenly and neighbouring pages don't repeat.
Hotlinked from Unsplash's image CDN (auto=format serves AVIF/WebP at the requested width).
"""
import json
import re
import zlib
from pathlib import Path

LIB = json.loads((Path(__file__).parent / "images.json").read_text())
BY_ID = {x["id"]: x for x in LIB}
CDN = "https://images.unsplash.com/photo-"
# Our own dashboard-style images (built by _build/hero_charts.py, self-hosted in /images/hero/ at 800, 1400
# and 2200 wide). Ids start "tj-"; they replace stock dashboards that showed unrelated metrics.
LOCAL_WIDTHS = (800, 1400, 2200)
# Stock dashboards swapped for ours at render time (the library keeps the stock ids, so the picker's choices
# and every other page's photo stay exactly as they were).
SWAP = {
    "1551288049-bebda4e38f71": ("tj-margin-sales-v1", "A sales and margin dashboard"),
    "1460925895917-afdab827c52f": ("tj-roas-labels-v1", "A ROAS by custom label dashboard"),
    "1504868584819-f8e8b4b6d7e3": ("tj-feed-health-v1", "A feed health and impressions dashboard"),
}

# Hand-picked heroes for the hub pages (kept out of the shared pools so they stay unique).
FEATURE = {
    "index.html": ("1620121692029-d088224ddc74", ""),
    "for-automotive.html": ("1783739486848-e19870bf782b", ""),
    "managed-feed-management.html": ("1603202662747-00e33e7d1468", ""),
    "awin-product-feed.html": ("1563013544-824ae1b704d3", ""),
    "feed-audit.html": ("1551288049-bebda4e38f71", ""),
}
RESERVED = {v[0] for v in FEATURE.values()} | {"1692406069831-0bb7ea297645", "1452830978618-d6feae7d0ffa", "1441984904996-e0b6ba687e04"}  # + homepage route cards

RULES = [  # first match wins: (pattern on path, pools in order of preference)
    (r"motorbike|motorcycle", ["moto", "auto"]),
    (r"motorhome|caravan|campervan|leisure", ["leisure", "auto"]),
    (r"vehicle|automotive|autotrader|dms|dealer|navigator|car-|used-car|motor", ["auto"]),
    (r"fashion", ["retail"]),
    (r"chatgpt|openai|perplexity|gemini|agentic|ai-|google-ai|conversational", ["tech"]),
    (r"^vs/|agenc|about|contact|managed|how-it-works|feed-audit|pricing", ["people", "tech"]),
    (r"shopify|woocommerce|magento|bigcommerce|prestashop|onbuy|ebay|amazon|idealo|kelkoo|criteo|"
     r"pinterest|instagram|tiktok|snapchat|meta-shopping|ecommerce|awin|affiliate|marketplace|images", ["retail", "tech"]),
    (r"^help/|merchant-center-errors|error|disapproval", ["tech", "people"]),
    (r"privacy|terms|404", ["tech"]),
    (r".", ["tech", "retail", "people"]),
]
HERO_MAX_LUM = 140      # a strong veil sits over heroes; very bright photos still wash out
INLINE_MAX_LUM = 175

_used = {"hero": {}, "inline": {}}  # separate counters: editing a page's body never reshuffles heroes


def pools_for(path):
    for pat, pools in RULES:
        if re.search(pat, path):
            return pools
    return ["tech"]


def _pick(path, slot, max_lum, avoid=()):
    used = _used["hero" if slot == "hero" else "inline"]
    pools = pools_for(path)
    cands = [x for x in LIB if x["theme"] in pools and x["lum"] <= max_lum
             and x["id"] not in RESERVED and x["id"] not in avoid]
    if not cands:
        cands = [x for x in LIB if x["id"] not in RESERVED and x["id"] not in avoid and x["theme"] != "moto"]
    seed = zlib.crc32(f"{path}:{slot}".encode())
    # least used first; earlier pool preferred; stable hash breaks ties
    best = min(cands, key=lambda x: (used.get(x["id"], 0), pools.index(x["theme"]) if x["theme"] in pools else 9,
                                     zlib.crc32(f"{seed}{x['id']}".encode())))
    used[best["id"]] = used.get(best["id"], 0) + 1
    return best


def src(pid, w, q=62):
    pid = SWAP.get(pid, (pid,))[0]
    if pid.startswith("tj-"):
        lw = next((x for x in LOCAL_WIDTHS if x >= w), LOCAL_WIDTHS[-1])
        return f"/images/hero/{pid}-{lw}.jpg"
    return f"{CDN}{pid}?auto=format&fit=crop&w={w}&q={q}"


def srcset(pid, widths, q=62):
    pid = SWAP.get(pid, (pid,))[0]
    if pid.startswith("tj-"):
        return ", ".join(f"{src(pid, w)} {w}w" for w in LOCAL_WIDTHS)
    return ", ".join(f"{src(pid, w, q)} {w}w" for w in widths)


def hero_layer(path):
    if path in FEATURE:
        pid = FEATURE[path][0]
    else:
        pid = _pick(path, "hero", HERO_MAX_LUM)["id"]
    img = (f'<img src="{src(pid, 1600)}" srcset="{srcset(pid, (768, 1280, 1600, 2200))}" sizes="100vw" '
           f'alt="" width="1600" height="900" fetchpriority="high" decoding="async">')
    return pid, f'<div class="x-ph" aria-hidden="true">{img}<span class="x-ph-veil"></span></div>'


def inline_figure(path, avoid=(), cls="x-photo", slot="inline"):
    x = _pick(path, slot, INLINE_MAX_LUM, avoid)
    pid = x["id"]
    img = (f'<img src="{src(pid, 1400)}" srcset="{srcset(pid, (640, 1024, 1400, 2000))}" '
           f'sizes="(max-width: 1200px) 100vw, 1200px" alt="{SWAP.get(pid, (pid, x["alt"]))[1]}" width="1400" height="600" '
           f'loading="lazy" decoding="async">')
    return pid, f'<figure class="{cls}">{img}</figure>'


def card_img(pid, alt=""):
    return (f'<img src="{src(pid, 900)}" srcset="{srcset(pid, (480, 900, 1300))}" sizes="(max-width: 760px) 100vw, 33vw" '
            f'alt="{alt}" width="900" height="560" loading="lazy" decoding="async">')
