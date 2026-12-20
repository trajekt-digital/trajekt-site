# Trajekt blog rewrite brief (14 December 2026)

You are rewriting ONE existing post on www.trajekt.co.uk, the site of Trajekt: a UK product feed management company. Its main offer is a **managed feed service** (a human-run feed desk, from £300 a month, quoted after a free feed audit). It also has a **self-serve platform** (every plan free for 90 days, no card, then from £19 a month, or stay on the free plan). Automotive (Google Vehicle Ads, Meta Automotive Inventory Ads, dealer DMS feeds) and Awin affiliate feeds are the specialist areas.

Readers: UK ecommerce managers, PPC and paid social specialists, agency account managers, and vehicle dealer marketing teams. They know what a product feed is. They want specifics they can act on.

The bar: the depth of a 4,000-word reference guide that a specialist would bookmark. Better researched, more specific and more useful than anything else ranking for the topic. The current post is thin. Keep its topic and URL, and its search intent, but you are not bound by its structure or claims. Many of its claims are unsourced or out of date: check everything.

## Read first
1. The current post: `trajekt-site/blog/<slug>.html` (read the article text; ignore nav and footer).
2. `trajekt-site/_build/blog/LINKS.md`: the ONLY internal paths you may link to, with page titles. It includes every other blog post: read the titles of posts close to yours and give yours a distinct angle so the two do not compete for the same search.
3. For ANY claim about what Trajekt does, read the relevant local page first and only say what it says: `trajekt-site/pricing.html`, `managed-feed-management.html`, `feed-audit.html`, `for-automotive.html`, `awin-product-feed.html`, and the channel or feature page for your topic. Never invent Trajekt features, numbers, clients or results.

## Standard
- **3,500 to 4,500 words** of visible body text (checker allows 3,500 to 4,900). Every section earns its place: no padding, no generic filler, no restating the question.
- **At least 12 distinct sources you actually opened** (fetch the page, don't rely on search snippets). Prefer primary sources: Google Merchant Center Help and Google Ads Help, Google Ads API and Merchant API docs, Meta Business Help Centre and Meta developer docs, Microsoft Advertising Help, OpenAI and Stripe docs for agentic commerce, Shopify Help Center and Shopify dev docs, WooCommerce docs, Awin Advertiser and Publisher Success Centre, Amazon Seller Central UK, eBay UK, TikTok Shop UK seller docs, Pinterest Business Help, GS1 UK for barcodes, ASA and CAP Code for UK advertising rules, gov.uk, ONS and IMRG for UK ecommerce data, Ofcom, SMMT and Auto Trader market reports for automotive, and established trade press (Search Engine Land, Search Engine Journal, PPC Land, Retail Gazette, Internet Retailing, Marketing Week). Avoid competitor feed-tool blogs as sources of fact.
- **UK specifics**: £ prices and VAT treatment where relevant, UK sizes and units, UK availability of each feature or programme (say plainly when something is US-only or not yet confirmed for the UK), UK rules (ASA, CAP Code, Consumer Rights, FCA for vehicle finance wording, DVLA and HPI where relevant).
- **Things a reader can't find in one place**: at least one comparison or specification table (attribute requirements, channel differences, limits, timelines), worked examples (real attribute values, example titles, example rules written as IF/THEN), a checklist or step-by-step, common errors with their exact Merchant Center or Commerce Manager wording where you can confirm it.
- **A clear position**, argued with evidence, with the strongest counter-argument acknowledged, landed in the verdict box.
- Lead with the answer. Short paragraphs (3 to 4 sentences max). Sentences under 25 words where possible. UK English (optimise, colour, catalogue, programme).
- 6 to 8 FAQs from real search questions ("People also ask" style). Factual 2 to 4 sentence answers. They go in the `faqs` key, NOT in the body.

## What makes it a review someone finishes (added 20 December 2026)
The depth is already right. These five things are what separate a post people finish from one they skim. Every new post must have them:
1. **Open with the reader's situation, not the definition.** Two or three sentences on what has gone wrong or what they are about to decide, then the direct answer.
2. **Say where sources disagree.** If two official pages conflict, show both and say what to do about it.
3. **"Who this suits, and who should not bother."** Name at least three kinds of reader and give each a plain recommendation.
4. **The cost in pounds and in time**, when there is one, and what happens if the reader does nothing.
5. **A verdict with a condition that would change it.** "Do X, unless Y."
Aim for 3,500 to 4,200 words. Cut a section before you pad one.

**What the app really makes:** Google Shopping, local inventory, vehicles and promotions; Meta products and vehicles; Awin; ChatGPT; a master feed. Anything else (Microsoft, TikTok, Pinterest, Criteo, marketplaces) is a custom feed built by the team. Never write that it is self-serve.

## Hard rules (never break)
- NEVER claim or imply first-hand testing, client work or results: no "we tested", "we found", "in our experience", "we've seen", "our clients", "one of our customers", "case study", "our data shows". Attribute instead: "Google's documentation says", "Search Engine Land reported", "advertisers in Google's community forum report", "on paper".
- Every number (price, limit, percentage, date, character count, market figure) comes from a page you opened, and the Sources list includes that page. If you cannot confirm it, leave it out or say plainly that it is not confirmed.
- No hype or filler words: ultimate, must-have, game-changer, revolutionary, unlock, supercharge, skyrocket, seamless, cutting-edge, delve, landscape, leverage, robust, "in today's". No exclamation marks, no emoji, no decorative symbols, **no em dashes or en dashes** anywhere (use commas, colons, "to", or full stops; ranges as "3 to 5").
- Don't copy sentences from sources. Write it yourself. Quotes under 15 words, attributed, at most one per source.
- Never name real Trajekt clients or any retailer as if it were one. Never mention Road to Dirt, Stuart's London, Chelcova, Ropers, Gamola, PowerTool World or Trials Bike Classifieds. Well-known brands may appear only as neutral, illustrative examples of product titles or attributes, never as users of Trajekt or of any tool.
- No attacks on competitors. You may compare approaches factually; don't name competitor tools unless the post is a comparison.
- Mention the managed service where it genuinely helps the reader (usually once in the body, plus the "Where to next" block). Never make the post a sales page.

## Markup
`body_html` is an HTML fragment: no `<html>`, `<head>`, `<h1>`, no `<img>`, `<script>`, `<style>`, `<iframe>`, and no `style="..."` attributes (the site styles everything). Use, in this order:
1. Opening `<p>` that answers the question in 3 to 5 sentences.
2. `<p class="post-updated"><em>Updated 14 December 2026. Checked against Google, Meta and platform documentation current at that date.</em></p>` (name the documentation that actually applies to your topic).
3. `<div class="post-keyfacts">` with exactly 4 items: `<div><b>FACT</b><span>label</span></div>`. Short facts (a number, a date, a limit), each from a source.
4. `<aside class="post-callout"><strong>How this guide was put together.</strong> ...</aside>` naming the kinds of sources used. No "we tested" wording.
5. Body sections with plain `<h2>` headings (no ids) and `<h3>` where needed. At least one `<table>` with `<thead>` and `<tbody>` (first column as `<th>` in body rows). Use `<ul>`/`<ol>` for lists, `<code>` for attribute names and values, `<pre><code>` for multi-line examples (feed snippets, rules). `<blockquote>` for one short attributed quote if useful.
6. `<div class="post-verdict"><h3>The Trajekt verdict</h3><p><strong>Position in one sentence.</strong> Two to four sentences of reasoning, including the main counter-argument.</p></div>`
7. `<h2>Related reading</h2><ul>` with 3 to 5 existing posts or guides from LINKS.md.
8. `<h2>Where to next</h2><ul>` with 3 links: the most relevant service or channel page, `/feed-audit` (the free feed audit) and one more relevant page (often `/managed-feed-management`, `/for-automotive` or `/awin-product-feed`).
9. `<h2>Sources</h2><ol class="post-sources">` every source you opened: `<li>Publisher, "Page title", URL as plain text, accessed 14 December 2026</li>` (plain text only, no links). At least 12.

Internal links: only paths in LINKS.md, written exactly as listed (`/google-shopping-feed`, `/blog/feed-audit-checklist`). Link naturally where a reader would want to go next: 12 to 25 internal links in total, spread through the body, each anchor descriptive (never "click here"). External links in the body are allowed sparingly, to official documentation only, with `rel="noopener" target="_blank"`.

## Output
Write ONE JSON file at `trajekt-site/_build/blog/<slug>.json` (UTF-8) with these keys:
- `slug` (the post slug, unchanged), `title` (the H1, at most 90 chars, specific, no clickbait), `crumb` (short breadcrumb label, at most 45 chars), `seo_title` (at most 62 chars INCLUDING the suffix " | Trajekt", which you must include), `seo_description` (140 to 158 chars, says what the reader gets), `summary` (the lede under the H1: 1 to 2 sentences, plain text, at most 300 chars),
- `faqs` (list of {"q","a"}, 6 to 8), `body_html`, `word_count` (visible words in body_html), `sources_count`, `position` (one sentence), `unverified` (list of anything you could not confirm and therefore left out or flagged).

Then run `python3 _build/blog/check_post.py _build/blog/<slug>.json` from the `trajekt-site` folder and fix everything it reports until it prints OK. Do not run the site build (other writers are working in parallel; the build is run once at the end).
Do not commit, push or publish anything. Do not edit any other file.
Reply with: title, word count, the position taken, number of sources, the 3 most important sources, and anything unverified.
