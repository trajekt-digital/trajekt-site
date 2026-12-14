#!/usr/bin/env python3
"""Checks a rewritten Trajekt post (_build/blog/<slug>.json) against _build/blog/BRIEF.md.
Usage: python3 _build/blog/check_post.py _build/blog/<slug>.json"""
import json, re, sys, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
f = sys.argv[1]
d = json.load(open(f))
body = d.get('body_html', '')
problems = []

allowed = set()
for line in open(os.path.join(HERE, 'LINKS.md')):
    m = re.match(r'(/[^\s|]*)\s*\|', line)
    if m:
        allowed.add(m.group(1).strip())

text = html.unescape(re.sub(r'<[^>]+>', ' ', body))
words = len(text.split())
if not 3500 <= words <= 4900:
    problems.append(f'WORDS {words} (want 3,500 to 4,900)')
for k in ['slug', 'title', 'crumb', 'seo_title', 'seo_description', 'summary', 'faqs', 'body_html', 'position', 'sources_count']:
    if not d.get(k):
        problems.append(f'MISSING key {k}')
st = d.get('seo_title', '')
full = st if st.endswith('| Trajekt') else st + ' | Trajekt'
if len(full) > 62:
    problems.append(f'SEO title with " | Trajekt" is {len(full)} chars (max 62)')
sd = len(d.get('seo_description', ''))
if not 140 <= sd <= 158:
    problems.append(f'SEO description {sd} chars (want 140 to 158)')
if len(d.get('title', '')) > 90:
    problems.append('title over 90 chars')
if len(d.get('crumb', '')) > 45:
    problems.append('crumb over 45 chars')
if len(d.get('summary', '')) > 300:
    problems.append('summary over 300 chars')
faqs = d.get('faqs') or []
if not 6 <= len(faqs) <= 8:
    problems.append(f'FAQs {len(faqs)} (want 6 to 8)')
for x in faqs:
    if set(x) != {'q', 'a'}:
        problems.append('FAQ items must be {"q","a"}')
        break

alltext = ' '.join([text, d.get('title', ''), d.get('seo_title', ''), d.get('seo_description', ''), d.get('summary', '')]
                   + [x.get('q', '') + ' ' + x.get('a', '') for x in faqs])
if re.search('[—–]', alltext + body) or re.search(r'&(m|n)dash;|&#821[12];', body):
    problems.append('DASH: em or en dash found')
if '!' in alltext:
    problems.append('exclamation mark found')
if re.search('[\U0001F300-\U0001FAFF☀-➿]', alltext):
    problems.append('emoji or decorative symbol found')
voice = [r"\bwe (?:have |had |'ve )?(?:tested|tried|trialled|measured|benchmarked)\b", r"\bour (?:test|testing|tests|clients?|customers?)\b",
         r"\bin our experience\b", r"\bwe(?:'ve| have) seen\b", r"\bwe found\b", r"\bwe ran\b", r"\bone of our\b", r"\bwe helped\b",
         r"\bcase study\b", r"\bour data shows\b"]
for v in voice:
    for m in re.finditer(v, alltext, re.I):
        problems.append(f'VOICE: "{alltext[max(0,m.start()-40):m.end()+40]}"')
hype = [r'\bultimate\b', r'\bmust-have\b', r'\bgame[- ]?changer\b', r'\bgame[- ]?changing\b', r'\binsane\b', r'\bepic\b', r'\brevolution(?:ary|ise|ize)?\b',
        r'\bunlock\b', r'\bsupercharge\b', r'\bskyrocket\b', r'\bseamless(?:ly)?\b', r'\bcutting[- ]edge\b', r'\bin today\'s\b', r'\bdelve\b',
        r'\blandscape\b', r'\bleverage\b', r'\brobust\b', r'\bgame plan\b', r'\btreasure trove\b', r'\bnavigate the\b']
for w in hype:
    for m in re.finditer(w, alltext, re.I):
        problems.append(f'WORD "{m.group(0)}": "{alltext[max(0,m.start()-40):m.end()+40]}"')
for w in [r'road to dirt', r"stuart'?s london", r'chelcova', r'ropers', r'gamola', r'power ?tool ?world', r'\bPTW\b', r'trials bike classifieds']:
    if re.search(w, alltext, re.I):
        problems.append(f'FORBIDDEN NAME {w}')

hrefs = re.findall(r'href="([^"]+)"', body)
internal = [x for x in hrefs if x.startswith('/')]
for x in internal:
    if x.split('#')[0].split('?')[0] not in allowed:
        problems.append(f'BAD internal link {x}')
if len(internal) < 12:
    problems.append(f'only {len(internal)} internal links (aim 12 to 25)')
for x in hrefs:
    if x.startswith('http') and 'trajekt.co.uk' not in x and not re.search(r'href="' + re.escape(x) + r'"[^>]*rel="noopener"', body):
        problems.append(f'external link without rel="noopener": {x}')

for cls in ['post-updated', 'post-keyfacts', 'post-callout', 'post-verdict', 'post-sources']:
    if f'class="{cls}' not in body:
        problems.append(f'MISSING block {cls}')
if '<table' not in body:
    problems.append('MISSING table')
if re.search(r'<h1', body):
    problems.append('h1 in body')
if re.search(r'<(script|style|iframe|img)\b', body):
    problems.append('no script/style/iframe/img in body')
if re.search(r'\sstyle="', body):
    problems.append('no inline style attributes in body')
if 'Related reading' not in body:
    problems.append('MISSING Related reading')
if re.search(r'<h2>\s*(FAQ|Frequently asked|Common questions)', body, re.I):
    problems.append('FAQ section in body (FAQs go in the faqs key only)')
m = re.search(r'<h2>Sources</h2>\s*<ol class="post-sources">(.*?)</ol>', body, re.S)
n = len(re.findall(r'<li', m.group(1))) if m else 0
if n < 12:
    problems.append(f'SOURCES {n} (want 12+)')
if m and '<a ' in m.group(1):
    problems.append('Sources list should be plain text, no links')
if body.count('<div') != body.count('</div>') or body.count('<table') != body.count('</table>'):
    problems.append('unbalanced div/table tags')

print(f'{f}: {words} words, {len(internal)} internal links, {n} sources, {len(faqs)} FAQs')
if problems:
    print('\n'.join('  - ' + p for p in problems))
    sys.exit(1)
print('OK')
