"""llms-full.txt is llms.txt plus one line for every page in the sitemap, so the two can never disagree."""
import html
import re


def write(root, pages):
    out = [(root / "llms.txt").read_text().rstrip(), "", "## Every page", ""]
    for p in sorted(pages):
        if p == "404.html":
            continue
        h = (root / p).read_text()
        if re.search(r'<meta name="robots" content="[^"]*noindex', h):
            continue
        g = lambda pat: html.unescape((re.search(pat, h, re.S) or ["", ""])[1]).strip()
        out.append(f"- {g(r'<title>(.*?)</title>')}: {g(r'<link rel=.canonical. href=.([^>]*?).>')}")
        out.append(f"  {g(r'<meta name=.description. content=.([^>]*?).>')}")
    (root / "llms-full.txt").write_text("\n".join(out) + "\n")
