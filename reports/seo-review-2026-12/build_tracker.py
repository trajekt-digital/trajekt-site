"""Builds seo-review-tracker.xlsx from the review data in this folder plus the site build's audit files.

Re-run after `python3 _build/audit.py` and `python3 _build/audit.py --structure` to refresh the page sheet:
    python3 reports/seo-review-2026-12/build_tracker.py
"""
import json
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
B = ROOT / "_build"

# ── data ────────────────────────────────────────────────────────────────────────
audit = {a["url"]: a for a in json.loads((B / "audit.json").read_text())}
links = json.loads((B / "audit-links.json").read_text())
inbound = links.get("inbound", {})
seo = json.loads((B / "seo.json").read_text())
rot = json.loads((B / "data" / "REFRESH-ROTATION.json").read_text())
in_rotation = {p: i + 1 for i, run in enumerate(rot["runs"]) for p in run}
page_actions = rot["page_actions"]
sitemap = re.findall(r"<loc>https://www\.trajekt\.co\.uk([^<]*)</loc>\s*<lastmod>([^<]+)</lastmod>",
                     (ROOT / "sitemap.xml").read_text())


def psv(name):
    rows = [l.split("|") for l in (HERE / name).read_text().strip().splitlines()]
    return rows[0], rows[1:]


_, gsc_rows = psv("gsc-pages-3m.psv")
gsc = {}
for r in gsc_rows:
    u = r[0].split(" ")[0]
    if u.startswith("/") or u == "/":
        gsc[u.rstrip("/") or "/"] = dict(clicks=int(r[1]), impr=int(r[2]), ctr=float(r[3]), pos=float(r[4]))

NOT_INDEXED = set(rot.get("crawled_not_indexed_2026_12_14", []))
CHANGED_ON_BRANCH = {
    "/feed-audit": "Title, description, H1 now use 'checker / validator' (searched phrasing)",
    "/openai-ads": "Title and H1 lead with 'ChatGPT Ads'",
    "/google-ai-mode-feed": "Truncated title fixed",
    "/supplemental-feed": "Truncated title fixed",
    "/product-feed-fields": "Title/description now 'Google Shopping feed specification'",
    "/gtin-checker": "Title/H1 add EAN + check digit; 2 new FAQs",
    "/google-merchant-center": "3 new FAQs from autocomplete (link to Ads, vs Business Profile, vs Manufacturer Center)",
    "/google-product-category": "Title now leads with 'finder' (the page has a working finder)",
    "/merchant-center-errors/account-suspended": "NEW page (sourced from Google help), linked from hub and misrepresentation",
    "/merchant-center-errors/misrepresentation": "Links to the new account-suspended page",
}

# demand-led owner actions for the pages that matter most (from demand-research.md, GSC, AI tests)
MANUAL = {
    "/": "Brand: 'trajekt' ranks 9.0 for its own name (ferries and a US pitching-machine firm share it). Organization alternateName/knowsAbout added on branch. Off-site profiles should say 'Trajekt Feeds'.",
    "/meta-vehicle-ads-feed": "Best asset: 1,970 impr @10.2, cited by Google AI Mode. Refreshed 16 Dec; measure CTR from 15 Jan. Earn links (DMS partner pages, VFSP) to push into top 5.",
    "/awin-product-feed": "1,521 impr @11.0, 0.3% CTR. Retitled 16 Dec; measure from 15 Jan. Not cited by AI engines (they use help.awin.com): add an Awin field-spec table and Awin partner listing.",
    "/product-feed-management": "Head term pos 44-50 with tiny UK demand (10-100/mo). Do not chase; de-cannibalise with /product-feed-management-software (rotation action).",
    "/for-automotive": "Owns 'automotive feed management' (355 impr @10.8). Rotation refreshed 16 Dec. Needs a case study with numbers.",
    "/google-vehicle-ads-feed": "Head 'google vehicle ads uk' 137 impr @38.9; 100-1k UK searches/mo. Rotation action set; VFSP listing is the real lever.",
    "/vehicle-ads-guide": "Keep as cross-channel hub (rotation action).",
    "/google-shopping-feed": "296 impr @28 for 'google shopping feed'; generic and competitive. Link the planned feed template post.",
    "/microsoft-shopping-feed": "693 impr @27; retitle to 'Microsoft Merchant Center' (rotation action).",
    "/chatgpt-product-feed": "Cited by ChatGPT for 'how to get products into ChatGPT shopping'. Add dated FAQs (rotation action).",
    "/perplexity-product-feed": "Good positions (11-14) on low-demand terms; GEO asset, low priority for more work.",
    "/managed-feed-management": "Conversion page for Meta ads (1.0 page/visit on 16 Dec). Add proof + checker CTA (rotation action).",
    "/vs/shoptimised": "'shoptimised' is the largest competitor term in the UK (1k-10k/mo); page sits at 27.8. Add pricing/CSS sections (rotation action).",
    "/vs/feedonomics": "'feedonomics alternative' 37 impr @19.7. Review sites own this SERP: get listed on Capterra/G2.",
    "/vs/channable": "Pos 46. Review sites own this SERP: get listed on Capterra/G2.",
    "/pricing": "Only 3 impressions. Fine: pricing is reached from other pages. Keep schema Offer in sync with real prices.",
    "/merchant-center-errors": "Library launched 14-15 Dec; not yet in GSC data. Track indexing ratio of the 29 pages by 31 Jan.",
    "/meta-catalogue-errors": "Library launched 14-15 Dec; not yet in GSC data. Track indexing ratio by 31 Jan.",
    "/blog/demand-gen-product-feed-guide": "312 impr @8.3, 0.6% CTR: page 1 already. Title/meta CTR rewrite candidate (next rotation).",
    "/blog/awin-affiliate-feed-guide": "246 impr @8.3, 0 clicks: page 1, CTR problem. Rewrite title/meta to the Awin query.",
    "/blog/gtin-mpn-ean-which-identifiers": "143 impr @8.7, 0 clicks: page 1, CTR problem. Lead the title with 'GTIN vs EAN vs MPN'.",
    "/blog/vehicle-ads-google-vs-meta": "525 impr @13.6: striking distance. Add comparison table + link to both feed pages.",
    "/blog/advertise-leisure-vehicles-online": "172 impr @13.6; consumer-intent traffic. Keep dealer framing.",
    "/magento-product-feed": "Rebuilt 16 Dec (Magento session). Searchers say 'Magento 2', not 'Adobe Commerce'.",
}


def page_type(u):
    for pre, t in [("/blog", "Blog"), ("/help", "Help"), ("/merchant-center-errors", "Error library (Google)"),
                   ("/meta-catalogue-errors", "Error library (Meta)"), ("/vs", "Comparison")]:
        if u.startswith(pre):
            return t
    if u.endswith("-vehicle-feed") or u in ("/navigator-feed", "/dms-vehicle-feeds"):
        return "DMS / vehicle"
    if u in ("/for-automotive", "/meta-vehicle-ads-feed", "/google-vehicle-ads-feed", "/vehicle-ads-guide",
             "/microsoft-vehicle-ads", "/used-car-dealer-feed") or u.startswith("/advertise-"):
        return "Automotive money page"
    if u in ("/gtin-checker", "/feed-error-decoder", "/google-shopping-title-checker", "/feed-audit", "/tools",
             "/free-product-feed-tool", "/google-product-category", "/product-feed-glossary"):
        return "Free tool / reference"
    if any(x in u for x in ("shopify", "woocommerce", "magento", "bigcommerce", "prestashop")):
        return "Platform"
    if u in ("/", "/pricing", "/about", "/contact", "/how-it-works", "/integrations", "/privacy", "/terms",
             "/managed-feed-management", "/custom-product-feed") or u.startswith("/for-"):
        return "Core / service"
    return "Channel"


def auto_issues(u, a, g):
    out = []
    if g:
        if g["impr"] >= 100 and g["pos"] <= 12 and g["ctr"] < 1.5:
            out.append("CTR: page 1 but under 1.5% CTR; rewrite title/meta to the top query")
        elif g["impr"] >= 50 and 12 < g["pos"] <= 30:
            out.append("Striking distance (pos 12-30): deepen, add internal links from strong pages, earn links")
        elif g["impr"] >= 50 and g["pos"] > 30:
            out.append("Ranks beyond page 3: authority/intent gap; not a quick win")
    elif u not in CHANGED_ON_BRANCH:
        out.append("No impressions in 3 months (new, not indexed, or no demand)")
    if u in NOT_INDEXED:
        out.append("Crawled, not indexed (last crawled before 14 Dec rewrite): re-request; merge/noindex if still out by 31 Jan")
    if a:
        if a.get("words", 999) < 300 and not u.startswith("/help") and u not in ("/contact",):
            out.append(f"Thin: {a['words']} words")
        if a.get("tlen", 0) > 60:
            out.append(f"Title {a['tlen']} chars")
        if a.get("dlen", 0) > 160:
            out.append(f"Description {a['dlen']} chars")
        if a.get("n_h1") != 1:
            out.append("H1 count != 1")
    if inbound.get(u, 99) <= 2 and u not in ("/terms", "/privacy"):
        out.append(f"Weak internal linking ({inbound.get(u, 0)} in-body inbound)")
    return out


def priority(u, g, issues):
    if u in CHANGED_ON_BRANCH:
        return "P0 (done on branch)"
    if g and g["impr"] >= 300:
        return "P1"
    if u in MANUAL or (g and g["impr"] >= 100):
        return "P2"
    if any(i.startswith("Crawled, not indexed") for i in issues):
        return "P2"
    return "P3"


# ── workbook ────────────────────────────────────────────────────────────────────
wb = Workbook()
HDR = Font(bold=True, color="FFFFFF")
FILL = PatternFill("solid", fgColor="1A1A1F")
WRAP = Alignment(wrap_text=True, vertical="top")


def sheet(title, headers, rows, widths, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = title
    ws.append(headers)
    for r in rows:
        ws.append(r)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for c in ws[1]:
        c.font, c.fill = HDR, FILL
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = WRAP
    ws.freeze_panes = "B2"
    if rows:
        ref = f"A1:{get_column_letter(len(headers))}{len(rows) + 1}"
        t = Table(displayName=re.sub(r"\W", "", title), ref=ref)
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
    return ws


TASKS = json.loads((HERE / "tasks.json").read_text())
sheet("Plan (owned tasks)",
      ["ID", "Rank", "Horizon", "Area", "Task", "Evidence (why)", "Expected impact", "How it is measured",
       "Baseline (16 Dec 2026)", "Target", "Owner", "Status", "Effort"],
      [[t[k] for k in ("id", "rank", "horizon", "area", "task", "evidence", "impact", "measure", "baseline",
                       "target", "owner", "status", "effort")] for t in TASKS],
      [7, 6, 12, 14, 48, 48, 30, 36, 26, 22, 14, 22, 8], first=True)

rows = []
for u, lastmod in sitemap:
    u = u or "/"
    key = u.rstrip("/") or "/"
    a = audit.get(key) or audit.get(u)
    g = gsc.get(key)
    iss = auto_issues(key, a, g)
    act = []
    if key in CHANGED_ON_BRANCH:
        act.append("DONE on branch: " + CHANGED_ON_BRANCH[key])
    if key in MANUAL:
        act.append(MANUAL[key])
    if key in page_actions:
        act.append("Rotation: " + page_actions[key])
    rows.append([
        key, page_type(key), a["title"] if a else "", a["tlen"] if a else None, a["dlen"] if a else None,
        "; ".join(a["h1"]) if a else "", a["words"] if a else None, a.get("faq_visible") if a else None,
        ", ".join(sorted(a["schema_types"])) if a else "", inbound.get(key), lastmod,
        g["clicks"] if g else 0, g["impr"] if g else 0, g["ctr"] if g else None, g["pos"] if g else None,
        "Crawled, not indexed" if key in NOT_INDEXED else ("Indexed (has impressions)" if g else "Unknown / new"),
        f"run {in_rotation[key]}" if key in in_rotation else "",
        "\n".join("- " + i for i in iss), "\n".join(act), priority(key, g, iss),
        "Claude" if key in CHANGED_ON_BRANCH or key in in_rotation else "Claude (content) / Gav (links)",
        "Done on branch, not deployed" if key in CHANGED_ON_BRANCH else "Open",
    ])
rows.sort(key=lambda r: (r[19], -(r[12] or 0)))
sheet("Pages (audit)",
      ["URL", "Type", "Title", "Title len", "Desc len", "H1", "Words", "Visible FAQs", "Schema types",
       "In-body inbound links", "Sitemap lastmod", "GSC clicks 3m", "GSC impr 3m", "GSC CTR %", "GSC avg pos",
       "Index status", "Refresh rotation", "Issues (automatic)", "Action / owner notes", "Priority", "Owner", "Status"],
      rows, [40, 18, 44, 8, 8, 36, 8, 8, 30, 9, 11, 8, 9, 8, 8, 18, 9, 50, 60, 12, 16, 18])

h, q = psv("gsc-queries-3m.psv")
sheet("GSC queries (3m)", ["Query", "Clicks", "Impressions", "CTR %", "Position"],
      [[r[0], int(r[1]), int(r[2]), float(r[3]), float(r[4])] for r in q], [52, 8, 12, 8, 9])

h, k = psv("keyword-planner-uk-2026-12-16.psv")
sheet("Keyword volumes (UK)", ["Keyword", "Avg monthly searches (UK)", "3-month change", "YoY", "Competition",
                               "Top bid low £", "Top bid high £"], k, [40, 14, 10, 10, 12, 10, 10])

sched = json.loads((B / "blog" / "SCHEDULE.json").read_text())
sheet("Content calendar", ["Date", "Slug", "Category", "Working title", "Target queries", "Supports", "Status", "Angle"],
      [[s["date"], s["slug"], s["category"], s["working_title"], ", ".join(s["target_queries"]), s["supports"],
        s["status"], s["angle"]] for s in sched], [11, 34, 12, 46, 40, 26, 10, 80])

OFF = json.loads((HERE / "offsite.json").read_text())
sheet("Off-site, links, PR", ["#", "Target", "Type", "Why / evidence", "Route", "Cost", "Owner", "Status"],
      OFF, [5, 40, 16, 50, 46, 10, 10, 26])

GEO = json.loads((HERE / "geo-panel.json").read_text())
sheet("GEO panel", ["#", "Question", "Engine", "16 Dec 2026: Trajekt cited?", "Sources the engine used",
                    "Re-test 16 Jan", "Re-test 16 Feb", "Re-test 16 Mar"], GEO, [5, 60, 16, 22, 60, 14, 14, 14])

wb.save(HERE / "seo-review-tracker.xlsx")
print("rows:", len(rows), "tasks:", len(TASKS))
