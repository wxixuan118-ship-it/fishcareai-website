#!/usr/bin/env python3
"""
Build the tank size pages.

    python3 data-pipeline/tank_sizes/build.py [content_75 ...]

Writes each content module's page at its live URL: /tank-sizes/<slug>/, or
/tanks/<slug>/ for 75 and 125 gallon (URLs are frozen, so those two stay under
the /tanks/ hub). Started 2026-09-12 as a 3-page experiment (50/55/100); the
other /tanks/ sizes moved to /tank-sizes/ on 2026-11-21 with 301s in
nginx.conf; 75 and 125 were rebuilt in place on 2026-12-08.

Generated pages then need the post-processing scripts, in this order:
    python3 scripts/add_tank_size_links.py
    python3 scripts/add_context_links.py
    python3 scripts/i18n_hreflang.py
    python3 scripts/seo_registry.py
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(HERE))

from template import render_page, diagram_svg, size_url  # noqa: E402

PAGES = ["content_55", "content_50", "content_100", "content_10", "content_5", "content_20", "content_29", "content_40",
         "content_75", "content_125"]
# Build only some pages: python3 build.py content_75 content_125
if len(sys.argv) > 1:
    PAGES = [m for m in sys.argv[1:]]

for mod_name in PAGES:
    page = importlib.import_module(mod_name).PAGE
    out_dir = REPO / size_url(page["gallons"]).strip("/")
    out_dir.mkdir(parents=True, exist_ok=True)
    html = render_page(page)
    d = page["diagram"]
    asset_dir = REPO / "assets" / "tank-sizes"
    asset_dir.mkdir(parents=True, exist_ok=True)
    svg = '<?xml version="1.0" encoding="UTF-8"?>\n' + diagram_svg(page["gallons"], d["l"], d["w"], d["h"], d["label"])
    (asset_dir / f"{page['slug']}-dimensions.svg").write_text(svg, encoding="utf-8")
    (out_dir / "index.html").write_text(html, encoding="utf-8")
    words = len(__import__("re").sub(r"<[^>]+>", " ", html.split("<main>")[1].split("</main>")[0]).split())
    print(f"wrote {out_dir.relative_to(REPO)}/index.html  ({len(html):,} bytes, ~{words:,} words in main)")
