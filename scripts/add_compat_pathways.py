#!/usr/bin/env python3
"""Add tank-size and species-health links to compatibility pair pages.

For every compatibility/<a>-and-<b>/index.html:
  - the "Minimum viable" tank cell links to the matching /tank-sizes/ page
    (nearest existing size at or above the stated minimum);
  - one species-health link is added under the species profile when that
    species has a /fish-health/fish/<slug> hub (validated list).

Idempotent: skips pages that already contain the link.
Run with --dry-run first.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPAT = ROOT / "compatibility"
HEALTH_LIST = ROOT / "data-pipeline" / "compat_health_slugs.json"

SIZES = {
    5: "/tank-sizes/5-gallon-fish-tank/",
    10: "/tank-sizes/10-gallon-fish-tank/",
    20: "/tank-sizes/20-gallon-fish-tank/",
    29: "/tank-sizes/29-gallon-fish-tank/",
    40: "/tank-sizes/40-gallon-fish-tank/",
    50: "/tank-sizes/50-gallon-fish-tank/",
    55: "/tank-sizes/55-gallon-fish-tank/",
    75: "/tanks/75-gallon-fish-tank/",
    100: "/tank-sizes/100-gallon-fish-tank/",
    125: "/tanks/125-gallon-fish-tank/",
}

TANK_CELL_RE = re.compile(
    r"(<strong>Minimum viable</strong></td><td>)(\d+)\s*gal(</td>)", re.I
)
H3_RE = re.compile(r'<h3[^>]*>(.*?)</h3>', re.S | re.I)
GUIDE_P_RE = re.compile(r'<p><a href="/guides/[^"]+">[^<]*</a></p>', re.I)


def tank_link(gallons: int) -> str | None:
    if gallons in SIZES:
        return SIZES[gallons]
    bigger = sorted(s for s in SIZES if s >= gallons)
    return SIZES[bigger[0]] if bigger else "/tanks/"


def split_pair(slug: str, known: set) -> tuple[str, str] | None:
    parts = slug.split("-and-")
    if len(parts) < 2:
        return None
    if len(parts) == 2:
        return parts[0], parts[1]
    # ambiguous: pick the split whose halves are both known species
    for i in range(1, len(parts)):
        a = "-and-".join(parts[:i])
        b = "-and-".join(parts[i:])
        if a in known and b in known:
            return a, b
    return parts[0], "-and-".join(parts[1:])


def insert_health(html, chosen, a, b, common):
    sp = html.find("Species Profiles")
    if sp < 0:
        return html, 0
    sect_start = html.find("</h2>", sp)
    if sect_start < 0:
        return html, 0
    next_h2 = html.find("<h2", sect_start)
    sect_end = next_h2 if next_h2 >= 0 else len(html)
    h3s = list(H3_RE.finditer(html, sect_start, sect_end))
    for idx, h3 in enumerate(h3s[:2]):
        species = a if idx == 0 else b
        if species != chosen:
            continue
        block_end = h3s[idx + 1].start() if idx + 1 < len(h3s) else sect_end
        gp = GUIDE_P_RE.search(html, h3.end(), block_end)
        if gp:
            insert_at = gp.end()
        else:
            first_p = html.find("</p>", h3.end(), block_end)
            if first_p < 0:
                return html, 0
            insert_at = first_p + len("</p>")
        name = common.get(chosen, chosen.replace("-", " ").title())
        extra = (f'\n      <p><a href="/fish-health/fish/{chosen}">'
                 f'→ {name} health problems</a></p>')
        return html[:insert_at] + extra + html[insert_at:], 1
    return html, 0


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    health = set(json.loads(HEALTH_LIST.read_text(encoding="utf-8"))) if HEALTH_LIST.exists() else set()
    common = {}
    for json_file in (ROOT / "data-pipeline" / "species_deep").glob("*.json"):
        try:
            payload = json.loads(json_file.read_text(encoding="utf-8"))
            common[payload.get("slug", json_file.stem)] = payload.get("common_name", "")
        except json.JSONDecodeError:
            pass
    known = health | set(common)

    pages = tank = health_links = skipped = 0
    for page in sorted(COMPAT.glob("*/index.html")):
        slug = page.parent.name
        if "-and-" not in slug:
            continue
        html = page.read_text(encoding="utf-8")
        if "noindex" in html[:4000]:
            skipped += 1
            continue
        pages += 1
        original = html

        # 1) minimum tank cell -> tank-size page
        m = TANK_CELL_RE.search(html)
        if m and 'href="/tank-sizes/' not in html[m.start():m.end() + 120] and 'href="/tanks/' not in html[m.start():m.end() + 120]:
            target = tank_link(int(m.group(2)))
            if target:
                html = html[:m.start()] + (
                    m.group(1) + f'<a href="{target}">{m.group(2)} gal</a>' + m.group(3)
                ) + html[m.end():]
                tank += 1

        # 2) one health link for the first species that has a hub
        pair = split_pair(slug, known)
        if pair:
            a, b = pair
            chosen = next((s for s in (a, b) if s in health), None)
            if chosen and f'href="/fish-health/fish/{chosen}"' not in html:
                html, added = insert_health(html, chosen, a, b, common)
                health_links += added

        if html != original:
            if not args.dry_run:
                page.write_text(html, encoding="utf-8")
            if args.dry_run and pages <= 5:
                print("sample:", slug, len(html) - len(original))

    print(f"pair pages: {pages}, tank links: {tank}, health links: {health_links}, skipped noindex: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
