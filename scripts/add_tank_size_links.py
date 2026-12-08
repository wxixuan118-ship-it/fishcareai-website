#!/usr/bin/env python3
"""Internal links for the tank size cluster (idempotent).

    python3 scripts/add_tank_size_links.py [--dry-run]

1. <!--sizenav:--> on every /tank-sizes/ page, in "Compare Other Aquarium
   Sizes": an "All tank sizes" row, plus species tank-size calculator links on
   pages without a per-species table. The /tanks/ 75 and 125 gallon pages
   already list every size in their sidebar.
2. <!--equiplinks:--> in the equipment section of all 10 size pages: links to
   the fish tank filter, aquarium heater and (50 gal+) canister filter guides.
3. In /guides/aquarium-heater/ (#size table) and /guides/fish-tank-filter/
   (#flow table), the "N gal (L)" row labels link to the matching size page.

Blocks 1 and 2 come from render_size_nav() / render_equip_links() in
data-pipeline/tank_sizes/template.py, so regenerated pages match.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'data-pipeline', 'tank_sizes'))
from template import ALL_SIZES, SIZE_URL, render_size_nav, render_equip_links, size_url  # noqa: E402

DRY = '--dry-run' in sys.argv


def block_re(name):
    return re.compile(rf'<!--{name}:-->.*?<!--/{name}-->\n?', re.S)


def put(html, name, block, anchor, before=True):
    """Remove any old block, then insert the new one before/after anchor."""
    html = block_re(name).sub('', html)
    if anchor not in html:
        return html, False
    rep = block + '\n' + anchor if before else anchor + '\n' + block
    return html.replace(anchor, rep, 1), True


def write(f, old, new):
    if new != old:
        print(('would update ' if DRY else 'updated ') + os.path.relpath(f, ROOT))
        if not DRY:
            open(f, 'w', encoding='utf-8').write(new)


def size_pages():
    for g in ALL_SIZES:
        f = os.path.join(ROOT, size_url(g).strip('/'), 'index.html')
        old = html = open(f, encoding='utf-8').read()
        if g not in SIZE_URL:
            html, ok = put(html, 'sizenav', render_size_nav(g), '<p style="margin-top:14px">Browse every size')
            if not ok:
                print('sizenav anchor missing:', f)
            html, ok = put(html, 'equiplinks', render_equip_links(g),
                           '<div class="cta-row"><a class="btn btn-ghost" href="/tools/aquarium-equipment-calculator/">')
        else:  # old /tanks/ template: after the equipment table
            html = block_re('equiplinks').sub('', html)
            m = re.search(r'Equipment &amp; Setup Cost</h2>.*?</table>', html, re.S)
            ok = bool(m)
            if ok:
                html = html[:m.end()] + '\n' + render_equip_links(g) + html[m.end():]
        if not ok:
            print('equiplinks anchor missing:', f)
        write(f, old, html)


def guide_tables():
    for guide, section in (('aquarium-heater', 'size'), ('fish-tank-filter', 'flow')):
        f = os.path.join(ROOT, 'guides', guide, 'index.html')
        old = open(f, encoding='utf-8').read()
        start = old.index(f'id="{section}"')
        end = old.index('</table>', start)
        seg = old[start:end]

        def link(m):
            g = int(m.group(1))
            if g not in ALL_SIZES:
                return m.group(0)
            return f'<tr><td><a href="{size_url(g)}">{g} gal</a> {m.group(2)}</td>'
        seg = re.sub(r'<tr><td>(\d+) gal (\([\d,]+ L\))</td>', link, seg)
        write(f, old, old[:start] + seg + old[end:])


if __name__ == '__main__':
    size_pages()
    guide_tables()
