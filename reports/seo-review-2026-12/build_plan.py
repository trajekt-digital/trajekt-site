"""Builds plan.html (the published plan artifact) from tasks.json, offsite.json, geo-panel.json and the blog schedule."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = HERE.parent.parent / "_build"
ADDED = {"acp-vs-ucp-agentic-commerce-protocols", "best-product-feed-management-tools-uk", "chatgpt-ads-cost-uk",
         "google-shopping-feed-template", "facebook-catalogue-feed-template", "datafeedwatch-vs-channable-vs-feedonomics",
         "google-css-partners-uk-explained", "google-vehicle-ads-cost-uk", "shopify-merchant-center-misrepresentation",
         "uk-vehicle-ads-readiness-index-2027", "tiktok-shop-fees-uk"}
sched = json.loads((B / "blog" / "SCHEDULE.json").read_text())
assert ADDED <= {s["slug"] for s in sched}, ADDED - {s["slug"] for s in sched}
data = {
    "tasks": json.loads((HERE / "tasks.json").read_text()),
    "off": json.loads((HERE / "offsite.json").read_text()),
    "geo": json.loads((HERE / "geo-panel.json").read_text())[:12],
    "cal": [{"date": s["date"], "title": s["working_title"], "cat": s["category"], "q": ", ".join(s["target_queries"][:3]),
             "added": s["slug"] in ADDED} for s in sched],
    "demand": [
        {"topic": "Google Merchant Center help, GTIN", "vol": "1k-10k", "pos": "/google-merchant-center: position 18.6"},
        {"topic": "Shoptimised (competitor brand)", "vol": "1k-10k", "pos": "/vs/shoptimised: position 27.8"},
        {"topic": "Agentic commerce", "vol": "1k-10k", "pos": "Blog posts; protocol comparison scheduled"},
        {"topic": "DataFeedWatch, Channable, Feedonomics, Productsup", "vol": "100-1k", "pos": "Three /vs pages; four competitors have none"},
        {"topic": "Google Vehicle Ads", "vol": "100-1k", "pos": "/google-vehicle-ads-feed: position 34.8"},
        {"topic": "ChatGPT shopping", "vol": "100-1k", "pos": "Cited by ChatGPT; not by AI Mode"},
        {"topic": "GTIN checker, GTIN lookup", "vol": "100-1k", "pos": "/gtin-checker: new title on branch"},
        {"topic": "Google Shopping agency", "vol": "100-1k", "pos": "/managed-feed-management: little organic traffic"},
        {"topic": "Meta Automotive Inventory Ads", "vol": "10-100", "pos": "/meta-vehicle-ads-feed: position 10.2, cited by AI"},
        {"topic": "Awin product feed", "vol": "10-100", "pos": "/awin-product-feed: position 11.0"},
        {"topic": "Product feed management (software)", "vol": "10-100", "pos": "/product-feed-management: position 44"},
        {"topic": "Managed feed management", "vol": "none", "pos": "The positioning phrase; nobody searches it"},
    ],
    "ship": [
        "/feed-audit: title, description and H1 use 'free product feed checker and validator', the phrasing people search",
        "/openai-ads: title and H1 lead with 'ChatGPT Ads (OpenAI Ads)'",
        "/gtin-checker: 'GTIN and EAN checker' with check-digit wording, plus 2 FAQs on EAN formats and lookups",
        "/google-merchant-center: 3 FAQs from autocomplete (linking to Google Ads, vs Business Profile, vs Manufacturer Center)",
        "/product-feed-fields, /google-product-category, /google-ai-mode-feed, /supplemental-feed: titles fixed or matched to searches",
        "New page /merchant-center-errors/account-suspended (UK fix checklist sourced from Google's help pages), linked from the hub and the misrepresentation page, with an OG card",
        "Organization schema: legal name Trajekt Digital Ltd, company number 14300040, registered office, founding date, alternateName 'Trajekt Feeds', knowsAbout, sameAs",
        "robots.txt: Crawl-delay removed; explicit allows for Googlebot, Bingbot, OAI-SearchBot, GPTBot, ChatGPT-User, PerplexityBot, ClaudeBot, Applebot",
        "IndexNow key file and _build/indexnow.py (dry run by default)",
        "Image preconnect fixed (crossorigin removed so photos reuse the connection)",
        "17 stale OG cards re-rendered",
        "Content calendar +11 posts; 12 new page actions in the key-page refresh rotation",
    ],
    "kpi": [
        ["Non-brand organic clicks", "Search Console", "1 in 3 months", "40 a month"],
        ["Organic impressions", "Search Console", "About 5,000 a month", "10,000 a month"],
        ["Pages indexed", "Search Console, Pages", "164 of 222 known", "210+ (by 31 Jan)"],
        ["AI answers citing Trajekt", "GEO panel, 12 questions", "3 of 12", "6 of 12"],
        ["Review profiles and reviews", "Capterra, G2 and others", "0 profiles, 0 reviews", "5 profiles, 10 reviews"],
        ["New relevant referring domains", "Search Console, Links", "Not yet measured (export GSC Links first)", "+10 (DMS, listicles, press)"],
        ["Real feed-checker leads from organic", "Lead emails, Site visitors", "0-1", "10 a month"],
        ["Brand query 'trajekt'", "Search Console", "Position 9.0", "Position 1-3"],
        ["Bing indexed pages", "Bing Webmaster Tools", "Not verified", "200+"],
    ],
}
html = (HERE / "plan.template.html").read_text().replace("/*DATA*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
(HERE / "plan.html").write_text(html)
print("plan.html", len(html), "bytes;", len(data["tasks"]), "tasks,", len(data["cal"]), "posts")
