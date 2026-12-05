"""Expand thin wiki species pages with extra sections, FAQ and JSON-LD.

Rebuilds the article column (fixing stray closing tags and the duplicated
"Related Guides" heading), refreshes the sidebar table of contents and adds
Article, BreadcrumbList and FAQPage JSON-LD. Idempotent: safe to rerun.
Usage: python3 scripts/enrich_wiki_pages.py [slug ...]
"""
import html, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wiki_extra_data import WIKI

ROOT = Path(__file__).resolve().parent.parent
TODAY = "2026-12-05"
START, END = "<!-- wx:start -->", "<!-- wx:end -->"

# Small factual corrections to the original copy.
FIXES = {
    "jack-dempsey": [("Suitable companions in large tanks: convict cichlids, green terrors, firemouths, and large plecos.",
                      "Suitable companions in large tanks: firemouths, severums, silver dollars and large plecos.")],
    "pearl-gourami": [("Unlike most gouramis, can even be kept cautiously with bettas in large planted tanks.",
                       "Bettas are a gamble: both are labyrinth fish and may fight, so only try it in a large, heavily planted tank.")],
}


def build(slug):
    d = WIKI[slug]
    p = ROOT / "wiki" / slug / "index.html"
    t = p.read_text()
    a = t.index('<div class="artc" id="article">') + len('<div class="artc" id="article">')
    z = t.index('<aside class="sp-sidebar">')
    seg = t[a:z]
    links = re.search(r'<div class="guide-links">.*?</div>', seg, re.S).group(0)
    abox = re.search(r'<div class="abox">.*?</p></div></div>', seg, re.S).group(0)
    if START in seg:
        orig = seg[:seg.index(START)]
    else:
        orig = seg[:seg.index('<div class="abox">')]
    orig = orig.rstrip()
    for old, new in FIXES.get(slug, []) + d.get("fixes", []):
        orig = orig.replace(old, new)

    extra = []
    for sid, title, body in d["sections"]:
        extra.append(f'<h2 id="{sid}">{html.escape(title)}</h2>{body.strip()}')
    faq = "".join(f'<h3>{html.escape(q)}</h3><p>{html.escape(a_)}</p>' for q, a_ in d["faq"])
    extra.append(f'<h2 id="faq">Frequently Asked Questions</h2>{faq}')
    extra.append(f'<p class="reviewed" style="font-size:.85rem">Last reviewed {TODAY}</p>')
    article = (orig + "\n" + START + "\n" + "\n".join(extra) + "\n" + END + "\n" + abox +
               '\n<h2>Related Guides &amp; Species</h2>\n' + links + "\n</div>")
    t = t[:a] + article + t[z:]

    # Sidebar table of contents from the article's h2 ids.
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', article)
    toc = '<div class="toc-card"><h4>Contents</h4>' + "".join(f'<a href="#{i}">{h}</a>' for i, h in heads) + "</div>"
    t = re.sub(r'<div class="toc-card">.*?</div>', lambda m: toc, t, count=1, flags=re.S)

    # JSON-LD (replaced on rerun).
    t = re.sub(r'<script type="application/ld\+json" data-wiki="1">.*?</script>\n?', "", t, flags=re.S)
    title = html.unescape(re.search(r"<title>(.*?)</title>", t).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="(.*?)"', t).group(1))
    name = html.unescape(re.search(r'<span style="color:rgba\(255,255,255,.85\)">(.*?)</span>', t).group(1))
    url = f"https://www.fishcareai.com/wiki/{slug}/"
    img = re.search(r'class="sp-hero-img" src="([^"]+)"', t)
    lds = [
        {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
         "dateModified": TODAY, "author": {"@type": "Organization", "name": "FishCare AI Editorial Team"},
         "publisher": {"@type": "Organization", "name": "FishCare AI", "url": "https://www.fishcareai.com"},
         "image": "https://www.fishcareai.com" + img.group(1) if img else None,
         "mainEntityOfPage": {"@type": "WebPage", "@id": url}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.fishcareai.com/"},
            {"@type": "ListItem", "position": 2, "name": "Fish Encyclopedia", "item": "https://www.fishcareai.com/wiki/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q, a_ in d["faq"]]},
    ]
    if lds[0]["image"] is None:
        del lds[0]["image"]
    block = "".join('<script type="application/ld+json" data-wiki="1">' + json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "</script>\n" for x in lds)
    t = t.replace("</head>", block + "</head>", 1)
    p.write_text(t)


if __name__ == "__main__":
    for s in sys.argv[1:] or WIKI:
        build(s)
