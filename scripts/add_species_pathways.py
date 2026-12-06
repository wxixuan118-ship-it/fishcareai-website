#!/usr/bin/env python3
"""Add the four downstream pathways to static species profiles.

For each species/<slug>/index.html, ensure the "Related" block links to:
  1. the care guide (when one exists),
  2. the compatibility hub /compatibility/<slug>/ (when one exists),
  3. the species health hub /fish-health/fish/<slug>,
  4. the stocking calculator.

Only adds links that are missing; never rewrites existing copy or other hrefs.
Run with --dry-run first.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECIES = ROOT / "species"
CONTENT = ROOT / "data-pipeline" / "species_deep"
TOOLS_LINK = "/tools/fish-tank-stocking-calculator/"

# /fish-health/fish/<slug> is served by the species app. These slugs 404 there
# (checked 2026-12-06), so the health slot is skipped rather than pointed at a
# dead route.
HEALTH_404 = {
    "altum-angelfish", "demasoni", "flying-fox", "golden-orfe",
    "iridescent-shark", "motoro-stingray", "mudskipper", "orange-chromide",
}


def robots_of(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'name="robots" content="([^"]*)"', text)
    return m.group(1) if m else ""


def live_index_page(path: Path) -> bool:
    return path.exists() and "noindex" not in robots_of(path)


def care_guide(slug: str) -> str | None:
    data = CONTENT / f"{slug}.json"
    if data.exists():
        try:
            payload = json.loads(data.read_text(encoding="utf-8"))
            for item in payload.get("related", []):
                href = item.get("href", "")
                if href.startswith("/guides/"):
                    target = ROOT / href.strip("/") / "index.html"
                    if live_index_page(target):
                        return href
        except json.JSONDecodeError:
            pass
    for href in (f"/guides/{slug}-care/", f"/guides/{slug}-fish-care/"):
        if live_index_page(ROOT / href.strip("/") / "index.html"):
            return href
    return None


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    changed = 0
    total_added = 0
    for page in sorted(SPECIES.glob("*/index.html")):
        slug = page.parent.name
        html = page.read_text(encoding="utf-8")
        common = slug.replace("-", " ").title()
        data = CONTENT / f"{slug}.json"
        if data.exists():
            try:
                common = json.loads(data.read_text(encoding="utf-8")).get("common_name", common)
            except json.JSONDecodeError:
                pass

        candidates = []
        care = care_guide(slug)
        if care:
            candidates.append((care, f"📘 {common} Care Guide"))
        if live_index_page(ROOT / "compatibility" / slug / "index.html"):
            candidates.append((f"/compatibility/{slug}/", f"🐠 {common} Tank Mates"))
        if slug not in HEALTH_404:
            candidates.append((f"/fish-health/fish/{slug}", f"🩺 {common} Health Problems"))
        candidates.append((TOOLS_LINK, "📐 Stocking Calculator"))

        tag = ""
        if data.exists():
            try:
                tag = json.loads(data.read_text(encoding="utf-8")).get("tag", "")
            except json.JSONDecodeError:
                pass
        if slug in ("angelfish", "altum-angelfish"):
            candidates.append(("/identify/angelfish-identification",
                               "🔍 Angelfish identification chart"))
        elif "Brackish" in tag:
            pass  # no brackish ID chart; skip rather than point at the wrong water type
        elif "Saltwater" in tag or "Marine" in tag:
            candidates.append(("/identify/saltwater-fish-identification",
                               "🔍 Identify a saltwater fish from a photo"))
        else:
            candidates.append(("/identify/freshwater-fish-identification",
                               "🔍 Identify a freshwater fish from a photo"))

        missing = [(href, label) for href, label in candidates
                   if f'href="{href}"' not in html]
        if not missing:
            continue

        start = html.find('<h2 id="related"')
        if start < 0:
            print("skip (no related section):", slug)
            continue
        div = html.find('<div class="guide-links"', start)
        if div < 0:
            print("skip (no guide-links):", slug)
            continue
        end = html.find("</div>", div)
        if end < 0:
            print("skip (unclosed):", slug)
            continue

        block = "".join(f'\n  <a href="{href}">{label}</a>' for href, label in missing)
        html = html[:end] + block + "\n" + html[end:]
        total_added += len(missing)
        changed += 1
        if args.dry_run:
            print(f"{slug}: +{len(missing)} " + ", ".join(h for h, _ in missing))
        else:
            page.write_text(html, encoding="utf-8")

    print(f"pages changed: {changed}, links added: {total_added}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
