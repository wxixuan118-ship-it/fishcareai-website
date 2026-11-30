#!/usr/bin/env python3
"""Render the Amazon category links (search links, not single products).

  build.py render   write the boxes into the pages
  build.py check    fail if a page is out of date

Only the text between the shop-links markers is replaced. On first render the
markers go in front of the page's "insert before" text. The rest of each page is
hand-edited. To remove a box, set "links" to [] and render.

No medicine links, prices, ratings or Amazon images. Each note has to agree with
the page it sits on. Single-product cards are a separate component (buying box).
"""
import html
import sys
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[2]
TAG = 'fishcareai-20'
VERSION = '20261130'

# key: (label, Amazon search)
CATEGORIES = {
    'air-pump': ('Air pumps', 'aquarium air pump'),
    'gravel-vacuum': ('Gravel vacuums', 'aquarium gravel vacuum'),
    'plant-substrate': ('Planted-tank substrate', 'aquarium plant substrate'),
    'live-plants': ('Live aquarium plants', 'live aquarium plants'),
    'co2-system': ('CO₂ systems', 'aquarium co2 system'),
    'plant-fertilizer': ('Plant fertilizer', 'aquarium plant fertilizer'),
    'thermometer': ('Aquarium thermometers', 'aquarium thermometer'),
    'auto-feeder': ('Automatic fish feeders', 'automatic fish feeder'),
    'algae-scraper': ('Algae scrapers', 'aquarium algae scraper'),
    'bacteria': ('Bottled bacteria', 'aquarium beneficial bacteria'),
    'driftwood-rocks': ('Driftwood and rocks', 'aquarium driftwood rocks'),
    'betta-tank': ('Betta tanks', 'betta fish tank'),
    'quarantine-tank': ('Quarantine tanks', 'quarantine fish tank'),
    'fish-net': ('Fish nets', 'aquarium fish net'),
    'stand': ('Aquarium stands', 'aquarium stand'),
}

# page: (heading, text to insert before, [(category, note), ...])
PAGES = {
    'aquascaping': ('Shop for aquascaping supplies', '<h2 id="fish">', [
        ('live-plants', 'Check that each plant suits your light level, and whether it needs CO₂.'),
        ('plant-fertilizer', 'Follow the label. Extra fertilizer can\'t make up for too much light.'),
        ('co2-system', 'Only needed for a high-tech tank. Too much CO₂ can suffocate fish.'),
        ('driftwood-rocks', 'Choose pieces sold for aquariums and test any rock you aren\'t sure about.'),
    ]),
    'aquascaping/iwagumi': ('Shop for iwagumi supplies', '<h2 id="fish">', [
        ('plant-substrate', 'Look for aqua soil. Plan for about 2 inches at the front and 4 inches at the back.'),
        ('co2-system', 'Most carpet plants need it. Look for a kit with a regulator.'),
    ]),
    'aquascaping/hardscape': ('Shop for hardscape materials', '<h2 id="build">', [
        ('driftwood-rocks', 'Do the vinegar and KH tests on unknown stones, and soak wood before it goes in.'),
        ('plant-substrate', 'For planted areas. New aqua soil can release ammonia, so test before adding fish.'),
    ]),
    'guides/aquarium-plant-care': ('Shop for planted-tank supplies', '<h2>Water Changes, Circulation and Clean Leaves</h2>', [
        ('plant-substrate', 'Most useful for plants that feed through their roots.'),
        ('plant-fertilizer', 'Check which nutrients it contains, and change one thing at a time.'),
        ('co2-system', 'Optional. Many low-demand plants grow well without it.'),
    ]),
    'guides/how-to-get-rid-of-algae-in-fish-tank': ('Shop for algae cleaning tools', '<h2 id="by-type">', [
        ('algae-scraper', 'Acrylic scratches easily, so check that the scraper is safe for your tank.'),
        ('gravel-vacuum', 'Match the tube and hose to your tank so you don\'t drain too much water.'),
    ]),
    'guides/how-to-cycle-a-fish-tank': ('Shop for bottled bacteria', '<h2 id="stalled">', [
        ('bacteria', 'Look for live nitrifying bacteria and check the expiry date. Keep testing: it doesn\'t replace a full cycle.'),
    ]),
    'guides/new-tank-syndrome': ('Shop for recovery supplies', '<h2 id="old-tank">', [
        ('air-pump', 'Check whether the air stone, airline and check valve are included.'),
        ('bacteria', 'Look for nitrifying bacteria. Keep up the water changes and testing.'),
    ]),
    'guides/how-to-lower-nitrates-in-aquarium': ('Shop for a gravel vacuum', '<h2 id="how-fast">', [
        ('gravel-vacuum', 'Match the tube and hose to your tank size so you can control how much water you drain.'),
    ]),
    'guides/saltwater-fish-quarantine': ('Shop for quarantine supplies', '<h2 id="treat">', [
        ('quarantine-tank', 'Results include small boxes. Use the sizes in the setup section for saltwater fish.'),
        ('fish-net', 'Keep one net just for the quarantine tank, and label it.'),
        ('thermometer', 'Choose one rated for saltwater.'),
    ]),
    'guides/betta-fish-care': ('Shop for betta tanks', '<h2 id="small-tank">', [
        ('betta-tank', 'Results include tanks that are too small. Choose at least 5 gallons with a lid, and allow for a heater and a gentle filter.'),
    ]),
    'guides/how-to-set-up-a-fish-tank': ('Shop for setup supplies', '<h2 id="maintenance">', [
        ('stand', 'Make sure it fits the tank\'s base and can hold the full weight of the filled tank.'),
        ('thermometer', 'Check the water temperature separately from the heater setting.'),
        ('gravel-vacuum', 'For water changes after setup. Match it to your tank size.'),
        ('fish-net', 'Pick soft mesh, large enough for your fish.'),
    ]),
    'tools/water-change-schedule': ('Shop for water change tools', '<h2 id="related">', [
        ('gravel-vacuum', 'Match the tube and hose to your tank size so you can control how much water you drain.'),
        ('thermometer', 'Use it to match the new water to the tank temperature.'),
    ]),
    'tools/fish-symptom-checker': ('Shop for sick-fish supplies', '<h2 id="how">', [
        ('quarantine-tank', 'For separating a sick fish. It must be big enough, and needs clean, dechlorinated water, heat if the fish needs it, and gentle filtration.'),
        ('air-pump', 'Adds surface movement. Check whether the air stone and airline are included.'),
        ('thermometer', 'Use it to match the temperature during water changes.'),
    ]),
    'tools/aquarium-weight-calculator': ('Shop for aquarium stands', '<h2 id="faq">', [
        ('stand', 'Compare its weight rating with your result above, and check the tank footprint and how the base must be supported.'),
    ]),
    'tools/fish-feeding-calculator': ('Shop for automatic feeders', '  </div>\n</section>\n\n<!-- FAQ SECTION -->', [
        ('auto-feeder', 'Check that it works with your food. Test the portion size for several days before you go away.'),
    ]),
}


def esc(value):
    return html.escape(value, quote=True)


def render_box(page, heading, links):
    if not links:
        return ''
    intro = 'This link opens' if len(links) == 1 else 'These links open'
    items = []
    for key, note in links:
        label, query = CATEGORIES[key]
        url = 'https://www.amazon.com/s?' + urlencode({'k': query, 'tag': TAG})
        items.append(
            f'<li><div><strong>{esc(label)}</strong><span>{esc(note)}</span></div>'
            f'<a href="{esc(url)}" data-category="{key}" target="_blank" rel="sponsored nofollow noopener" '
            f'aria-label="Search Amazon for {esc(label)} (paid link, opens in a new tab)">Search Amazon</a></li>')
    return '\n'.join([
        f'<link rel="stylesheet" href="/assets/shop-links.css?v={VERSION}">',
        f'<aside class="shop-links" data-shop-links="shop-{esc(page.split("/")[-1])}" aria-label="{esc(heading)}">',
        f'<p class="sl-heading">{esc(heading)}</p>',
        '<p class="sl-note"><strong>Paid links.</strong> As an Amazon Associate I earn from qualifying purchases. '
        f'{intro} Amazon search results. We haven\'t tested or checked the products listed there. '
        '<a href="/affiliate-disclosure/">Affiliate disclosure</a></p>',
        '<ul>', *items, '</ul>', '</aside>',
        f'<script defer src="/assets/shop-links.js?v={VERSION}"></script>',
    ])


def apply(source, page, heading, before, links):
    start, end = '<!-- shop-links:start -->', '<!-- shop-links:end -->'
    if start not in source:
        if source.count(before) != 1:
            sys.exit(f'{page}: expected one {before!r}, found {source.count(before)}')
        source = source.replace(before, f'{start}{end}\n{before}')
    if source.count(start) != 1 or source.count(end) != 1:
        sys.exit(f'{page}: expected one pair of markers')
    head, rest = source.split(start)
    tail = rest.split(end)[1]
    box = render_box(page, heading, links)
    return head + start + (f'\n{box}\n' if box else '') + end + tail


def main():
    command = sys.argv[1] if len(sys.argv) == 2 else ''
    if command not in ('render', 'check'):
        sys.exit(__doc__)
    out, stale = {}, []
    for page, (heading, before, links) in PAGES.items():
        path = ROOT / page / 'index.html'
        old = path.read_bytes().decode('utf-8')  # bytes: keep line endings
        new = apply(old, page, heading, before, links)
        if new != old:
            out[path] = new
            stale.append(page)
    if command == 'check' and stale:
        sys.exit('out of date, run render: ' + ', '.join(stale))
    for path, text in out.items():
        path.write_bytes(text.encode('utf-8'))
    print(f'{command} ok: {len(PAGES)} pages, {len(out)} changed')


if __name__ == '__main__':
    main()
