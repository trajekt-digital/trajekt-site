"""Offline structured-data checks shared by qa.py (the build gate) and techaudit.py."""
import re

URL_KEYS = {"url", "item", "contentUrl", "logo", "image", "sameAs", "mainEntityOfPage", "target", "urlTemplate", "downloadUrl"}
REQUIRED = {"BreadcrumbList": ["itemListElement"], "FAQPage": ["mainEntity"], "Question": ["name", "acceptedAnswer"],
            "Article": ["headline", "image", "datePublished", "author"], "BlogPosting": ["headline", "image", "datePublished", "author"],
            "TechArticle": ["headline", "image", "datePublished", "author"], "Organization": ["name"], "HowTo": ["name", "step"]}


def schema_faults(ld):
    """Everything Search Console reports as a structured data issue that we can check offline: empty or relative
    URLs, breadcrumb items with no name/position/URL, and missing required properties."""
    out, st = [], [ld]
    while st:
        x = st.pop()
        if isinstance(x, list):
            st += x
            continue
        if not isinstance(x, dict):
            continue
        t = x.get("@type")
        for ty in (t if isinstance(t, list) else [t]):
            if set(x) <= {"@id", "@type", "name", "url"} and ty != "Question":
                continue  # a reference to a node defined elsewhere
            for k in REQUIRED.get(ty, []):
                if not x.get(k):
                    out.append(f"{ty} has no {k}")
            if ty == "BreadcrumbList":
                for i, e in enumerate(x.get("itemListElement") or []):
                    if not e.get("name") or e.get("position") != i + 1 or not e.get("item"):
                        out.append(f"breadcrumb {i + 1} incomplete: {str(e)[:90]}")
        for k, v in x.items():
            if k in URL_KEYS:
                for u in (v if isinstance(v, list) else [v]):
                    if isinstance(u, str) and not re.match(r"https?://[^\s\"<>]+$", u):
                        out.append(f"{t}.{k} is not a full URL: {u[:60]!r}")
            if isinstance(v, (dict, list)):
                st.append(v)
    return out
