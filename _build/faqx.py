"""Extra FAQs for blog and help pages that had none (_build/data/faq-extra-*.json).

Drafted only from each page's own text, then reviewed. Appended in the page's own FAQ markup
(or a new FAQ section); structured.sync_faq then builds FAQPage from what is visible.
"""
import json
from pathlib import Path

import structured

DATA = {}
for f in sorted((Path(__file__).parent / "data").glob("faq-extra-*.json")):
    DATA.update(json.loads(f.read_text()))


def apply(h, path):
    pairs = DATA.get(path)
    if not pairs:
        return h
    have = {structured._norm(q) for q, _ in structured.visible_faq(h)}
    pairs = [(q, a) for q, a in pairs if structured._norm(q) not in have]
    if not pairs:
        return h
    if path.startswith("help/") and '<div class="kb-related">' in h and not have:
        # keep help FAQs inside the article column, above "Related articles"
        items = "".join(f'<details><summary>{structured.E(q)}</summary><div class="a"><p>{structured.E(a)}</p></div></details>' for q, a in pairs)
        block = f'<div class="kb-faq"><h2>Common questions</h2><div class="x-faq">{items}</div></div>\n'
        i = h.find('<div class="kb-related">')
        return h[:i] + block + h[i:]
    return structured.append_faq(h, pairs)
