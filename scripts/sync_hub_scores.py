"""Sync score / verdict / colour on compatibility hub links from each pair page's verdict chip.

Hub links look like
  <a class="pair" href="/compatibility/<pair>/">...<b style="color:#HEX">NN/100 · Verdict</b></a>
The pair page is the source of truth. Idempotent. Usage: python3 scripts/sync_hub_scores.py [--dry-run]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPAT = ROOT / "compatibility"
CHIP = re.compile(r'class="verdict-chip" style="background:(#[0-9A-Fa-f]{6})">\S+ ([^<—]+?) — Compatibility Score: (\d+)/100')
LINK = re.compile(r'(<a class="pair" href="/compatibility/([a-z0-9-]+-and-[a-z0-9-]+)/">.*?<b style="color:)(#[0-9A-Fa-f]{6})(">)(\d+)/100 · ([^<]+?)(</b>)', re.S)

chips = {}


def chip(pair):
    if pair not in chips:
        p = COMPAT / pair / "index.html"
        m = CHIP.search(p.read_text(encoding="utf-8")) if p.exists() else None
        chips[pair] = (m.group(1), m.group(2).strip(), m.group(3)) if m else None
    return chips[pair]


def main(dry):
    files = changed = links = 0
    for hub in sorted(COMPAT.iterdir()):
        f = hub / "index.html"
        if "-and-" in hub.name or not f.exists():
            continue
        t = f.read_text(encoding="utf-8")

        def fix(m):
            nonlocal links
            c = chip(m.group(2))
            if not c:
                return m.group(0)
            color, verdict, score = c
            new = f"{m.group(1)}{color}{m.group(4)}{score}/100 · {verdict}{m.group(7)}"
            if new != m.group(0):
                links += 1
            return new

        out = LINK.sub(fix, t)
        files += 1
        if out != t:
            changed += 1
            if not dry:
                f.write_text(out, encoding="utf-8")
    print({"hubs": files, "hubs_changed": changed, "links_changed": links})


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
