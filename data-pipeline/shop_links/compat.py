#!/usr/bin/env python3
"""Amazon boxes on compatibility pages, built from the numbers already on each page.

    python3 data-pipeline/shop_links/compat.py render   # write the boxes
    python3 data-pipeline/shop_links/compat.py check    # fail if any box is out of date

Run render again after compat_rescore.py / compat_quant.py change a score, tank or range.

Pairs rated Compatible or Use Caution: a shared tank, a heater, and a thermometer
(refractometer for saltwater). Pairs rated Not Compatible never get a shared tank:
the box offers one tank per species. Koi get pond gear, never an indoor tank or heater;
goldfish get no heater of their own. Sizes over 125 gallons are rarely sold online, so the tank is left out.
"""
import html
import re
import sys

import build

BOX = re.compile(r'<!-- shop-links:start -->.*?<!-- shop-links:end -->\n?', re.S)
SIZES = [(5, 'tank-5'), (20, 'tank-20'), (29, 'tank-29'), (40, 'tank-40-breeder'),
         (55, 'tank-55'), (75, 'tank-75'), (125, 'tank-125')]
MARINE = {'blue-tang', 'coral-beauty', 'firefish-goby', 'flame-angelfish', 'foxface-rabbitfish',
          'lionfish', 'pajama-cardinalfish', 'percula-clownfish', 'royal-gramma', 'watchman-goby',
          'yellow-tang'}
# No numbers on these pages (hand-written or older layout).
SKIP = {'betta-fish-and-amano-shrimp', 'betta-fish-and-ghost-shrimp', 'koi-and-pleco',
        'koi-and-turtles', 'koi', 'goldfish'}


def text(source):
    body = BOX.sub('', source)
    body = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', body)
    body = re.sub(r'</(p|li|h\d|tr|div|section)>', '\n', body)
    body = html.unescape(re.sub(r'<[^>]+>', ' ', body))
    return '\n'.join(re.sub(r'\s+', ' ', line).strip() for line in body.split('\n'))


def number(value):
    return int(value.replace(',', ''))


def tank(gallons):
    return next(((size, key) for size, key in SIZES if gallons <= size), None)


def meter(slugs, temp):
    if MARINE & set(slugs):
        return ('refractometer', 'Measures salinity. Check it before adding a fish and at water changes.')
    return ('thermometer', f'Check that the water stays at {temp}.')


def pair(slug, t):
    a, b = slug.split('-and-', 1)
    verdict = re.search(r'(Not Compatible|Use Caution|Compatible) — Compatibility Score: \d+/100', t)[1]
    name_a, gal_a, name_b, gal_b, both = re.search(
        r'\n ?Tank size (.+?) alone: ([\d,]+) gal; (.+?) alone: ([\d,]+) gal; together: ([\d,]+) gal', t).groups()
    gal_a, gal_b, both = number(gal_a), number(gal_b), number(both)
    temp_a, temp_b = re.search(r'\n ?Temperature (\d+–\d+°F) (\d+–\d+°F)', t).groups()
    hold = re.search(r'Hold the water at (\d+)°F', t)
    shared = re.search(r'\n ?Shared temperature (\d+(?:–\d+)?°F)', t)
    links = []
    if verdict != 'Not Compatible':
        heading = 'For a tank that suits both fish' if verdict == 'Compatible' else 'If you try this pair'
        if 'koi' in (a, b):
            return ('For a pond with both fish' if verdict == 'Compatible' else heading), [
                ('pond-test-kit', 'Test before adding new fish, then weekly while the pond settles.'),
                ('pond-thermometer', f'Both fish share {shared[1]}. Read it at mid-depth.')]
        size = tank(both)
        if size:
            note = (f'{both} gallons is the minimum for this pair.' if size[0] == both
                    else f'This pair needs at least {both} gallons, so a {size[0]} covers it.')
            links.append((size[1], note))
        if hold:
            links.append(('heater', f'Set it to {hold[1]}°F, inside the {shared[1]} range both share.' if '–' in shared[1]
                          else f'Set it to {hold[1]}°F, the only temperature that suits both. There is no margin.'))
        links.append(meter((a, b), shared[1]))
        return heading, links
    sides = [(s, n, tank(g), g, temp) for s, n, g, temp in
             ((a, name_a, gal_a, temp_a), (b, name_b, gal_b, temp_b))]
    tanks = [x for x in sides if x[2] and x[0] != 'koi']
    if len(tanks) == 2 and tanks[0][2] == tanks[1][2]:
        x, y = tanks
        links.append((x[2][1], f'One for each species: at least {x[3]} gallons for {x[1]} '
                               f'and {y[3]} for {y[1]}.'))
    else:
        links += [(x[2][1], f'A tank just for {x[1]}: at least {x[3]} gallons.') for x in tanks]
    warm = [x for x in sides if x[0] not in ('koi', 'goldfish')]
    if warm:
        ranges = ' and '.join(f'{x[4]} for {x[1]}' for x in warm)
        links.append(('heater', ('One per tank: ' if len(warm) == 2 else 'Set for ') + ranges + '.'))
    if len(links) < 2:
        links.append(('refractometer', 'Measures salinity in each tank.') if MARINE & {a, b}
                     else ('thermometer', 'One per tank, to check the heater or the room.'))
    return 'For keeping them in separate tanks', links


def hub(slug, t):
    temp = re.search(r'\n ?Temperature (\d+–\d+°F)', t)[1]
    links = []
    alone = re.search(r'minimum for a single-species setup is about ([\d,]+) gallons', t)
    size = tank(number(alone[1])) if alone else None
    if size:
        gallons = number(alone[1])
        links.append((size[1], f'About {gallons} gallons is the minimum before tank mates. Go larger with them.'))
    links.append(('heater', f'An adjustable one, set inside {temp}.'))
    links.append(meter((slug,), temp))
    return 'Tank basics for this fish', links


def before(slug, source):
    """The markup the box goes in front of; it must occur once."""
    if '-and-' in slug:
        return '<!--uplinks:start-->'
    found = re.findall(r'(?:<(?:section|div)\b[^>]*>\s*)?<h2[^>]*>(?:How these scores are worked out|'
                       r'Corals and invertebrates|Compatibility guides|Betta fish compatibility scores by species)</h2>',
                       source)
    if not found:
        sys.exit(f'{slug}: no place for the box')
    scores = [x for x in found if 'How these scores' in x]
    return (scores or found)[0]


def main():
    command = sys.argv[1] if len(sys.argv) == 2 else ''
    if command not in ('render', 'check'):
        sys.exit(__doc__)
    total = links_total = 0
    out = {}
    for path in sorted((build.ROOT / 'compatibility').glob('*/index.html')):
        slug = path.parent.name
        if slug in SKIP:
            continue
        old = path.read_bytes().decode('utf-8')
        t = text(old)
        try:
            heading, links = (pair if '-and-' in slug else hub)(slug, t)
        except TypeError:
            sys.exit(f'{slug}: a number is missing from the page')
        new = build.apply(old, f'compatibility/{slug}', heading, before(slug, old), links)
        total += 1
        links_total += len(links)
        if new != old:
            out[path] = new
    if command == 'check' and out:
        sys.exit(f'{len(out)} pages out of date, run render')
    for path, page in out.items():
        path.write_bytes(page.encode('utf-8'))
    print(f'{command} ok: {total} pages, {links_total} links, {len(out)} changed')


if __name__ == '__main__':
    main()
