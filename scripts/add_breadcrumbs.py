#!/usr/bin/env python3
"""Visible breadcrumb + BreadcrumbList JSON-LD on every indexable static page.

For each indexable static page in scripts/data/seo-registry.json:
  * no BreadcrumbList JSON-LD  -> one is written between <!--crumb-ld:--> and
    <!--/crumb-ld--> just before </head> (Home > Section > Page).
  * no visible breadcrumb      -> the trail from the page's BreadcrumbList is
    rendered between <!--crumbs:--> and <!--/crumbs--> right after the global
    navigation (or at the start of <main>/<body> when there is none).

A page "has" a visible breadcrumb when it already carries aria-label="Breadcrumb"
or an element whose class contains "crumb" outside our block. Labels come from
the JSON-LD, which is written in the page's language; the only UI string
(aria-label) is looked up by <html lang> in scripts/data/i18n.json, so translated
pages get the right label without changes here. Idempotent: re-running replaces
the blocks.

    python3 scripts/add_breadcrumbs.py && python3 scripts/seo_registry.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG = ROOT / "scripts" / "data" / "seo-registry.json"
I18N = ROOT / "scripts" / "data" / "i18n.json"
SITE = "https://www.fishcareai.com"

VIS = re.compile(r"<!--crumbs:-->.*?<!--/crumbs-->\n?", re.S)
LD = re.compile(r"<!--crumb-ld:-->.*?<!--/crumb-ld-->\n?", re.S)
SECTION_NAMES = {
    "guides": "Guides", "tools": "Tools", "calculators": "Tank Size Calculators",
    "compatibility": "Compatibility", "wiki": "Wiki", "tanks": "Tank Sizes",
    "tank-sizes": "Tank Sizes", "aquarium-fish-diseases": "Fish Diseases",
}
STYLE = ("<style>nav.fc-crumbs{background:#0a2638;border-bottom:1px solid rgba(255,255,255,.08);"
         "font:13px/1.4 system-ui,-apple-system,'Segoe UI',sans-serif}nav.fc-crumbs ol{max-width:1120px;margin:0 auto;"
         "padding:9px 22px;list-style:none;display:flex;flex-wrap:wrap;gap:4px 0}nav.fc-crumbs li{display:inline;"
         "white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%;color:#b9d3e3!important}"
         "nav.fc-crumbs li+li:before{content:'\\203A';margin:0 8px;color:#6f8fa5}nav.fc-crumbs a{color:#7fd0ff!important;"
         "text-decoration:none}nav.fc-crumbs a:hover{text-decoration:underline}nav.fc-crumbs li[aria-current]"
         "{color:#eafbff!important}</style>")


def ui(lang: str, key: str) -> str:
    cfg = json.loads(I18N.read_text())
    loc = cfg["locales"].get(lang) or cfg["locales"][cfg["default_locale"]]
    return loc["ui"][key]


def ld_nodes(text: str):
    for b in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', text, re.S | re.I):
        try:
            d = json.loads(b)
        except Exception:
            continue
        stack = [d]
        while stack:
            o = stack.pop()
            if isinstance(o, dict):
                yield o
                stack.extend(v for v in o.values() if isinstance(v, (dict, list)))
            elif isinstance(o, list):
                stack.extend(o)


def crumb_items(text: str):
    for n in ld_nodes(text):
        if n.get("@type") == "BreadcrumbList" and n.get("itemListElement"):
            items = sorted(n["itemListElement"], key=lambda e: int(e.get("position", 0)))
            out = []
            for e in items:
                item = e.get("item")
                url = item.get("@id") if isinstance(item, dict) else item
                name = e.get("name") or (item.get("name") if isinstance(item, dict) else "")
                if name:
                    out.append((html.unescape(str(name)), url))
            return out
    return None


def short_title(p: dict, text: str) -> str:
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S | re.I)
    name = re.sub(r"<[^>]+>", " ", h1.group(1)) if h1 else p["title"]
    name = " ".join(html.unescape(name).split())
    for sep in (" | ", " — ", " - ", ": "):
        if len(name) > 48 and sep in name:
            name = name.split(sep)[0]
    return name.strip()


def generated_crumbs(p: dict, text: str):
    path = p["url"][len(SITE):]
    parts = [x for x in path.strip("/").split("/") if x]
    items = [("Home", SITE + "/")]
    if len(parts) > 1 and parts[0] in SECTION_NAMES:
        items.append((SECTION_NAMES[parts[0]], f"{SITE}/{parts[0]}/"))
    items.append((short_title(p, text), p["url"]))
    return items


def ld_block(items) -> str:
    node = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}
    data = json.dumps(node, ensure_ascii=False).replace("</", "<\\/")
    return f'<!--crumb-ld:--><script type="application/ld+json">{data}</script><!--/crumb-ld-->\n'


def vis_block(items, lang: str) -> str:
    li = []
    for i, (name, url) in enumerate(items):
        n = html.escape(name)
        if i == len(items) - 1:
            li.append(f'<li aria-current="page">{n}</li>')
        else:
            href = url[len(SITE):] if url and url.startswith(SITE) else (url or "/")
            li.append(f'<li><a href="{html.escape(href)}">{n}</a></li>')
    return (f'<!--crumbs:-->{STYLE}<nav class="fc-crumbs" aria-label="{html.escape(ui(lang, "breadcrumb"))}">'
            f'<ol>{"".join(li)}</ol></nav><!--/crumbs-->\n')


def has_visible(base: str) -> bool:
    body = base[base.lower().find("<body"):]
    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", "", body, flags=re.S | re.I)
    return bool(re.search(r'aria-label="breadcrumb"|class="[^"]*crumb', body, re.I))


def insert_point(base: str) -> int:
    m = re.search(r'<nav\b[^>]*id="fishcare-global-navigation"', base)
    if m:
        end = base.find("</nav>", m.end())
        if end > 0:
            return end + len("</nav>")
    m = re.search(r"<main\b[^>]*>", base, re.I) or re.search(r"<body\b[^>]*>", base, re.I)
    return m.end() if m else -1


def main() -> None:
    pages = json.loads(REG.read_text())["pages"]
    vis_n = ld_n = 0
    for p in pages:
        if not p["indexable"] or p["owner"] != "static" or p["url"] == SITE + "/":
            continue
        f = ROOT / p["file"]
        text = f.read_text(encoding="utf-8")
        base = LD.sub("", VIS.sub("", text))
        items = crumb_items(base)
        new = text
        if items is None:
            items = generated_crumbs(p, base)
            blk = ld_block(items)
            m = LD.search(new)
            if m:  # replace in place so other head scripts don't reorder it
                new = new[:m.start()] + blk + new[m.end():]
            else:
                i = new.lower().find("</head>")
                new = new[:i] + blk + new[i:] if i > 0 else new
            ld_n += 1
        elif LD.search(new):
            new = LD.sub("", new)  # the page now has its own BreadcrumbList
        if not has_visible(VIS.sub("", new)):
            blk = vis_block(items, p.get("lang") or "en")
            m = VIS.search(new)
            if m:
                new = new[:m.start()] + blk + new[m.end():]
            else:
                j = insert_point(new)
                if j > 0:
                    new = new[:j] + "\n" + blk + new[j:]
            vis_n += 1
        elif VIS.search(new):
            new = VIS.sub("", new)  # the page now has its own breadcrumb
        if new != text:
            f.write_text(new, encoding="utf-8")
            print("updated", p["url"])
    print(f"visible breadcrumbs: {vis_n} pages; BreadcrumbList added: {ld_n} pages")


if __name__ == "__main__":
    main()
