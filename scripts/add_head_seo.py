#!/usr/bin/env python3
"""Fill missing Open Graph / Twitter tags and JSON-LD on indexable static pages.

Reads scripts/data/seo-registry.json (run scripts/seo_registry.py first) and,
for every indexable static page that has no og:title or no JSON-LD, writes a
block between <!--seo-head:--> and <!--/seo-head--> just before </head>. Pages
that already carry their own og tags or JSON-LD are left alone. Re-running
replaces the block, so it is idempotent. Never changes URLs or visible content.

    python3 scripts/add_head_seo.py && python3 scripts/seo_registry.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG = ROOT / "scripts" / "data" / "seo-registry.json"
SITE = "https://www.fishcareai.com"
BRAND = " | FishCare AI"
BLOCK = re.compile(r"<!--seo-head:-->.*?<!--/seo-head-->\n?", re.S)

# schema.org type for pages that need more than a plain WebPage.
PAGE_TYPES = {
    "/about/": "AboutPage",
    "/contact/": "ContactPage",
    "/compatibility/": "CollectionPage",
    "/tanks/": "CollectionPage",
}
# Which link prefixes a hub's ItemList collects.
HUB_LINKS = {
    "/compatibility/": ["/compatibility/"],
    "/tanks/": ["/tanks/", "/tank-sizes/"],
}
SECTION_NAMES = {
    "guides": "Guides",
    "compatibility": "Compatibility",
    "tanks": "Tank Sizes",
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def short(title: str) -> str:
    return title[: -len(BRAND)] if title.endswith(BRAND) else title


def breadcrumb(url: str, title: str) -> dict:
    path = url[len(SITE):]
    parts = [p for p in path.strip("/").split("/") if p]
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    if len(parts) > 1 and parts[0] in SECTION_NAMES:
        items.append({"@type": "ListItem", "position": 2, "name": SECTION_NAMES[parts[0]],
                      "item": f"{SITE}/{parts[0]}/"})
    items.append({"@type": "ListItem", "position": len(items) + 1, "name": short(title), "item": url})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def page_schema(url: str, p: dict, text: str, indexable: set[str]) -> dict:
    path = url[len(SITE):]
    kind = PAGE_TYPES.get(path, "WebPage")
    node = {
        "@context": "https://schema.org",
        "@type": kind,
        "name": short(p["title"]),
        "description": p["description"],
        "url": url,
        "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "name": "FishCare AI", "url": SITE + "/"},
        "publisher": {"@type": "Organization", "name": "FishCare AI", "url": SITE + "/"},
    }
    if kind == "CollectionPage":
        # The hub's own links one level below it, in page order.
        seen: list[str] = []
        prefixes = "|".join(re.escape(x) for x in HUB_LINKS.get(path, [path]))
        for href in re.findall(rf'href="((?:{prefixes})[a-z0-9-]+/?)"', text):
            if href != path and href not in seen and SITE + href in indexable:
                seen.append(href)
        if seen:
            node["mainEntity"] = {
                "@type": "ItemList",
                "numberOfItems": len(seen),
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + h}
                                    for i, h in enumerate(seen)],
            }
    return node


def block(p: dict, text: str, indexable: set[str]) -> str:
    url, title, desc = p["url"], p["title"], p["description"]
    lines = ["<!--seo-head:-->"]
    if not p["og"]:
        lines += [
            f'<meta property="og:type" content="website"/>',
            f'<meta property="og:site_name" content="FishCare AI"/>',
            f'<meta property="og:title" content="{esc(title)}"/>',
            f'<meta property="og:description" content="{esc(desc)}"/>',
            f'<meta property="og:url" content="{esc(url)}"/>',
            f'<meta name="twitter:card" content="summary"/>',
            f'<meta name="twitter:title" content="{esc(title)}"/>',
            f'<meta name="twitter:description" content="{esc(desc)}"/>',
        ]
    if not p["schema"]:
        for node in (page_schema(url, p, text, indexable), breadcrumb(url, title)):
            data = json.dumps(node, ensure_ascii=False).replace("</", "<\\/")
            lines.append(f'<script type="application/ld+json">{data}</script>')
    lines.append("<!--/seo-head-->")
    return "\n".join(lines)


def main() -> None:
    pages = json.loads(REG.read_text())["pages"]
    indexable = {p["url"] for p in pages if p["indexable"]}
    # Species-app URLs are not in this registry; trust nginx-served app paths.
    changed = 0
    for p in pages:
        if not p["indexable"] or p["owner"] != "static":
            continue
        f = ROOT / p["file"]
        text = f.read_text(encoding="utf-8")
        had_block = "<!--seo-head:-->" in text
        base = BLOCK.sub("", text)
        if had_block:
            # Judge what the page has on its own, without our block.
            p = {**p, "og": 'property="og:title"' in base,
                 "schema": ["x"] if "application/ld+json" in base else []}
        if p["og"] and p["schema"]:
            new = base
        else:
            i = base.lower().find("</head>")
            if i < 0:
                continue
            new = base[:i] + block(p, base, indexable) + "\n" + base[i:]
        if new != text:
            f.write_text(new, encoding="utf-8")
            changed += 1
            print("updated", p["url"])
    print(f"{changed} pages updated")


if __name__ == "__main__":
    main()
