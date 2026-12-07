#!/usr/bin/env python3
"""Locale head tags for static pages, driven by scripts/data/i18n.json.

For every indexable static page (from scripts/data/seo-registry.json) this
writes one block between <!--i18n:--> and <!--/i18n--> just before </head>:

  * <meta property="og:locale"> for the page's locale (when the page has none
    of its own), and og:locale:alternate for its translations;
  * hreflang links ONLY for pages that have at least one translation listed in
    i18n.json "alternates". A page alone in its language gets no hreflang: a
    self-only hreflang set tells search engines nothing.

"alternates" maps the default-locale path to its translations:

    "alternates": {"/guides/betta-fish-care/": {"es": "/es/guides/betta-fish-care/"}}

Every page in a group then lists every member plus x-default (the default
locale URL), so the set is always reciprocal. A page's locale is read from its
URL prefix; <html lang> must agree (seo_registry.py --check reports mismatches).
Idempotent; removing a group from the file removes its tags on the next run.

    python3 scripts/i18n_hreflang.py && python3 scripts/seo_registry.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REG = ROOT / "scripts" / "data" / "seo-registry.json"
CFG = ROOT / "scripts" / "data" / "i18n.json"
SITE = "https://www.fishcareai.com"
BLOCK = re.compile(r"<!--i18n:-->.*?<!--/i18n-->\n?", re.S)


def load():
    cfg = json.loads(CFG.read_text())
    return cfg, cfg["default_locale"], cfg["locales"]


def locale_of(path: str, locales: dict, default: str) -> str:
    for code, loc in locales.items():
        pre = loc.get("prefix") or ""
        if pre and (path == f"/{pre}/" or path.startswith(f"/{pre}/")):
            return code
    return default


def groups(cfg: dict, default: str) -> dict[str, dict[str, str]]:
    """path -> {locale: path} for every member of every translation group."""
    out: dict[str, dict[str, str]] = {}
    for base, trans in cfg.get("alternates", {}).items():
        members = {default: base, **trans}
        if len(members) < 2:
            continue
        for path in members.values():
            out[path] = members
    return out


def block(path: str, lang: str, cfg: dict, default: str, locales: dict, base_text: str,
          grp: dict[str, str] | None) -> str:
    lines = []
    if not re.search(r'property="og:locale"', base_text):
        lines.append(f'<meta property="og:locale" content="{locales[lang]["og_locale"]}"/>')
    if grp:
        for code, p in sorted(grp.items()):
            if code != lang:
                lines.append(f'<meta property="og:locale:alternate" content="{locales[code]["og_locale"]}"/>')
        for code, p in sorted(grp.items()):
            lines.append(f'<link rel="alternate" hreflang="{locales[code]["hreflang"]}" href="{html.escape(SITE + p)}"/>')
        lines.append(f'<link rel="alternate" hreflang="x-default" href="{html.escape(SITE + grp[default])}"/>')
    if not lines:
        return ""
    return "<!--i18n:-->" + "".join(lines) + "<!--/i18n-->\n"


def main() -> None:
    cfg, default, locales = load()
    grp = groups(cfg, default)
    pages = json.loads(REG.read_text())["pages"]
    changed = 0
    for p in pages:
        if not p["indexable"] or p["owner"] != "static":
            continue
        f = ROOT / p["file"]
        text = f.read_text(encoding="utf-8")
        base = BLOCK.sub("", text)
        path = p["url"][len(SITE):]
        lang = locale_of(path, locales, default)
        b = block(path, lang, cfg, default, locales, base, grp.get(path))
        m = BLOCK.search(text)
        if m:  # keep the block where it is, so other head scripts don't reorder it
            new = text[:m.start()] + b + text[m.end():]
        else:
            i = base.lower().find("</head>")
            new = base[:i] + b + base[i:] if (b and i > 0) else base
        if new != text:
            f.write_text(new, encoding="utf-8")
            changed += 1
    print(f"{changed} pages updated; {len(grp)} pages in translation groups")


if __name__ == "__main__":
    main()
