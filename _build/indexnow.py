"""Tell Bing (and the other IndexNow engines) about new or changed pages, after a deploy.

Bing's index feeds Microsoft Copilot and is one of the indexes behind AI answer engines, and Trajekt
gets very few Bing crawls. IndexNow asks Bing to recrawl named URLs straight away.

The key file is /<KEY>.txt in the site root (served by Vercel). Run only AFTER the pages are live:

    python3 _build/indexnow.py /magento-product-feed /merchant-center-errors/account-suspended   # dry run
    python3 _build/indexnow.py --send /magento-product-feed ...                                  # submit
    python3 _build/indexnow.py --send --changed                                                  # every sitemap URL whose lastmod is today

Dry run by default: it prints what it would send and sends nothing.
"""
import datetime
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.trajekt.co.uk"
KEY = "9bca77b40d90902e8cb2a98b96de082d"


def sitemap():
    xml = (ROOT / "sitemap.xml").read_text()
    return re.findall(r"<url>\s*<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", xml)


def main(argv):
    send = "--send" in argv
    paths = [a for a in argv if not a.startswith("--")]
    urls = [p if p.startswith("http") else SITE + ("" if p.startswith("/") else "/") + p for p in paths]
    if "--changed" in argv:
        today = datetime.date.today().isoformat()
        urls += [u for u, d in sitemap() if d.startswith(today)]
    urls = sorted(set(urls))
    if not (ROOT / f"{KEY}.txt").exists():
        sys.exit(f"key file {KEY}.txt missing from the site root")
    if not urls:
        sys.exit("no URLs given (pass paths, or --changed)")
    body = {"host": "www.trajekt.co.uk", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls[:10000]}
    print(f"{len(urls)} URL(s):", *urls[:20], "..." if len(urls) > 20 else "", sep="\n  ")
    if not send:
        print("dry run: nothing sent (add --send after the deploy is live)")
        return
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow:", r.status, "(200 or 202 = accepted)")


if __name__ == "__main__":
    main(sys.argv[1:])
