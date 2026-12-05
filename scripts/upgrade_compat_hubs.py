"""Bring compatibility hub pages (compatibility/<species>/index.html) up to the site page standard.

Idempotent. For each hub it adds only what is missing:
  - the global site nav (after <body>) and footer (before the site scripts), copied from guides/canister-filter
  - Open Graph / Twitter tags
  - BreadcrumbList + CollectionPage JSON-LD (only when the page has no JSON-LD at all)
and corrects the "90" guide count in the title, description and hero line to the number of pair guides the hub
actually links. Score rows (<a class="pair">) are not touched; scripts/sync_hub_scores.py still owns them.

Usage: python3 scripts/upgrade_compat_hubs.py [--dry-run]
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPAT = ROOT / "compatibility"
SITE = "https://www.fishcareai.com"
OG_IMAGE = f"{SITE}/assets/freshwater-fish-care-hero-optimized.jpg"

_tpl = (ROOT / "guides/canister-filter/index.html").read_text(encoding="utf-8")
NAV = re.search(r'<nav class="nb fishcare-global-nav".*?</nav>', _tpl, re.S).group(0)
FOOT = re.search(r'<footer class="ft">.*?</footer>', _tpl, re.S).group(0)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def upgrade(slug, text):
    changes = []
    url = f"{SITE}/compatibility/{slug}/"
    pairs = {p for p in re.findall(r'href="/compatibility/([a-z0-9-]+-and-[a-z0-9-]+)/"', text) if slug in p.split("-and-")}
    n = len(pairs)

    # Guide counts: every generated hub claimed 90.
    for old, new in (
        ("90 Compatibility Guides", f"{n} Compatibility Guides"),
        ("with 90 aquarium species", f"with {n} aquarium species"),
        ("All 90 pair guides", f"All {n} pair guides"),
    ):
        if old in text and n and n != 90:
            text = text.replace(old, new)
            changes.append("count")

    title = html.unescape(re.search(r"<title>(.*?)</title>", text, re.S).group(1)).strip()
    dm = re.search(r'<meta name="description" content="([^"]*)">', text)
    desc = html.unescape(dm.group(1)) if dm else ""
    crumb = re.search(r'<span>›</span><a href="/compatibility/">Compatibility</a><span>›</span>([^<]+)</div>', text)
    name = html.unescape(crumb.group(1)).strip() if crumb else slug.replace("-", " ").title()

    if "og:title" not in text and dm:
        e = lambda v: html.escape(v, quote=True)
        og = (
            f'\n<meta property="og:type" content="website"><meta property="og:site_name" content="FishCare AI">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{OG_IMAGE}">'
            f'<meta name="twitter:card" content="summary_large_image">'
        )
        text = text.replace(dm.group(0), dm.group(0) + og, 1)
        changes.append("og")

    if "application/ld+json" not in text:
        bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Compatibility", "item": f"{SITE}/compatibility/"},
            {"@type": "ListItem", "position": 3, "name": name, "item": url}]}
        cp = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title.replace(" | FishCare AI", ""),
              "description": desc, "url": url,
              "isPartOf": {"@type": "WebSite", "name": "FishCare AI", "url": f"{SITE}/"}}
        text = text.replace("</head>", ld(bc) + "\n" + ld(cp) + "</head>", 1)
        changes.append("schema")

    if "fishcare-global-nav" not in text:
        assert text.count("<body>") == 1, slug
        text = text.replace("<body>", "<body>\n" + NAV, 1)
        changes.append("nav")

    if "<footer" not in text:
        anchor = '<script defer src="/assets/site-compliance.js'
        if anchor in text:
            text = text.replace(anchor, FOOT + "\n" + anchor, 1)
        else:
            text = text.replace("</body>", FOOT + "\n</body>", 1)
        changes.append("footer")

    return text, sorted(set(changes)), n


def main(dry):
    summary = {}
    for hub in sorted(COMPAT.iterdir()):
        f = hub / "index.html"
        if "-and-" in hub.name or not f.exists():
            continue
        old = f.read_text(encoding="utf-8")
        new, changes, n = upgrade(hub.name, old)
        if new != old:
            summary[hub.name] = (n, changes)
            if not dry:
                f.write_text(new, encoding="utf-8")
    kinds = {}
    for _, (_, ch) in summary.items():
        for c in ch:
            kinds[c] = kinds.get(c, 0) + 1
    print({"hubs_changed": len(summary), "by_change": kinds, "dry_run": dry})


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
