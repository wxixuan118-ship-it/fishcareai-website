#!/usr/bin/env python3
"""Add a "Plan the tank" upward-link card to every compatibility pair page.

For the two species on a pair page it links, when the target exists and is
indexable:
  * each species' care guide and its tank-size / tank-mates subpage
  * the /tank-sizes/ page for the smallest standard tank that meets the pair's
    minimum (parsed from the page's own Quick Facts)
  * the species tank-size calculator(s)
  * the stocking and heater calculators

  * both species' compatibility hubs (/compatibility/<species>/): the
    breadcrumb only names the first species, so the second hub had no link

The card sits between <!--uplinks:start--> / <!--uplinks:end--> just before
</main>, so re-running replaces it (idempotent). compat_rescore.py patches
only lines that differ between its two renders, so it leaves this block alone.

  python3 scripts/add_compat_uplinks.py --dry-run   # counts only
  python3 scripts/add_compat_uplinks.py
"""
import os, re, sys
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_redirects():
    """Exact-match `location = /x/ { return 301 /y/; }` rules from nginx.conf."""
    red = {}
    try:
        conf = open(os.path.join(ROOT, 'nginx.conf'), encoding='utf-8').read()
    except OSError:
        return red
    for src, dst in re.findall(r'location\s*=\s*(\S+)\s*\{\s*return 30[18]\s+([^;\s]+);', conf):
        red[src] = dst.split('#')[0]
    return red


def indexable(html, url):
    m = re.search(r'<meta[^>]+name="robots"[^>]+content="([^"]*)"', html)
    if m and 'noindex' in m.group(1):
        return False
    if 'http-equiv="refresh"' in html[:4000]:
        return False
    c = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]*)"', html)
    if c and re.sub(r'^https?://[^/]+', '', c.group(1)).rstrip('/') != url.rstrip('/'):
        return False
    return True

START, END = '<!--uplinks:start-->', '<!--uplinks:end-->'

RAINBOW = {'bosemans-rainbowfish', 'neon-rainbowfish', 'threadfin-rainbowfish'}
CORY = {'peppered-cory', 'sterbai-cory'}
TANG = {'yellow-tang', 'blue-tang'}

GUIDE = {
    'angelfish': 'angelfish-care', 'amano-shrimp': 'amano-shrimp-care-guide',
    'betta-fish': 'betta-fish-care', 'blue-tang': 'blue-tang-care-guide',
    'bristlenose-pleco': 'bristlenose-pleco-care-guide', 'cardinal-tetra': 'cardinal-tetra-care-guide',
    'cherry-shrimp': 'cherry-shrimp-care-guide', 'corydoras': 'corydoras-care-guide',
    'discus': 'discus-fish-care-requirements', 'firefish-goby': 'firefish-care-guide',
    'goldfish': 'goldfish-care', 'guppy': 'guppy-fish-care', 'julii-cory': 'julii-cory-care-guide',
    'koi': 'koi-fish-care', 'molly': 'molly-fish-care', 'mystery-snail': 'mystery-snail-care-guide',
    'neon-tetra': 'neon-tetra-care-guide', 'nerite-snail': 'nerite-snail-care-guide',
    'oscar': 'oscar-fish-care', 'otocinclus': 'otocinclus-care-guide', 'panda-cory': 'panda-cory-care-guide',
    'pea-puffer': 'puffer-fish-care', 'percula-clownfish': 'clownfish-care-guide',
    'platy': 'platy-care-guide', 'pleco': 'pleco-care-guide', 'pygmy-corydoras': 'pygmy-cory-care-guide',
    'swordtail': 'swordtail-fish-care-and-breeding', 'yellow-tang': 'yellow-tang-care-guide',
    'zebra-danio': 'zebra-danio-fish-care', 'watchman-goby': 'goby-care-guide',
    **{s: 'rainbow-fish-care' for s in RAINBOW}, **{s: 'corydoras-care-guide' for s in CORY},
}
# (path, anchor) – species-specific subpages
TANK_SIZE_SUB = {
    'discus': ('discus-fish-care/tank-size', 'Discus tank size'),
    'oscar': ('oscar-fish-care/tank-size', 'Oscar tank size'),
    'pea-puffer': ('puffer-fish-care/tank-size', 'Puffer fish tank size'),
    **{s: ('tang-fish-care/tank-size', 'Tang tank size') for s in TANG},
    **{s: ('rainbow-fish-care/tank-size', 'Rainbowfish tank size') for s in RAINBOW},
}
TANK_MATES_SUB = {
    'angelfish': ('angelfish-tank-mates', 'Angelfish tank mates'),
    'betta-fish': ('betta-fish-care/tank-mates', 'Betta fish tank mates'),
    'discus': ('discus-fish-care/tank-mates', 'Discus tank mates'),
    'koi': ('koi-fish-care/tank-mates', 'Koi tank mates'),
    'oscar': ('oscar-fish-care/tank-mates', 'Oscar tank mates'),
    'pea-puffer': ('puffer-fish-care/tank-mates', 'Puffer fish tank mates'),
    **{s: ('tang-fish-care/tank-mates', 'Tang tank mates') for s in TANG},
    **{s: ('rainbow-fish-care/tank-mates', 'Rainbowfish tank mates') for s in RAINBOW},
}
CALC = {
    'angelfish': 'angelfish-tank-size', 'betta-fish': 'betta-fish-tank-size', 'discus': 'discus-fish-tank-size',
    'goldfish': 'goldfish-tank-size', 'guppy': 'guppy-tank-size', 'koi': 'koi-fish-tank-size',
    'molly': 'molly-fish-tank-size', 'oscar': 'oscar-fish-tank-size', 'swordtail': 'swordtail-fish-tank-size',
    'zebra-danio': 'zebra-danio-tank-size', **{s: 'tang-fish-tank-size' for s in TANG},
    **{s: 'rainbow-fish-tank-size' for s in RAINBOW},
}
# Size/growth pages; anchors rotate per pair so ~80 links don't all repeat one phrase.
SIZE_GROWTH = {
    'angelfish': ('how-big-do-angelfish-get', ['How big angelfish get', 'Angelfish size and growth']),
    'oscar': ('oscar-fish-care/size-growth', ['Oscar fish size chart', 'Oscar fish growth chart',
                                             'How big oscars get', 'Oscar size by age']),
    'goldfish': ('goldfish-care/size-growth', ['Goldfish size and growth', 'How big goldfish get']),
    'koi': ('koi-fish-care/size-growth', ['Koi size and growth', 'How big koi get']),
    'pea-puffer': ('puffer-fish-care/size-growth', ['Puffer fish size by species']),
    **{s: ('tang-fish-care/size-growth', ['Tang size and growth']) for s in TANG},
}
# /fish-health/fish/<slug> hubs live on the species app (not in this repo);
# the list was checked against production (200, self-canonical, index).
try:
    with open(os.path.join(ROOT, 'scripts', 'data', 'live_health_hubs.txt')) as _f:
        HEALTH_HUBS = {l.strip() for l in _f if l.strip() and not l.startswith('#')}
except OSError:
    HEALTH_HUBS = set()
SIZES = [5, 10, 20, 29, 40, 50, 55, 75, 100, 125]
# 75 and 125 gallon still live under the /tanks/ hub (URLs are frozen).
SIZE_URL = {75: '/tanks/75-gallon-fish-tank/', 125: '/tanks/125-gallon-fish-tank/'}


def size_url(g):
    return SIZE_URL.get(g, f'/tank-sizes/{g}-gallon-fish-tank/')
COLDWATER = {'goldfish', 'koi', 'hillstream-loach', 'weather-loach'}


def live(url, _cache={}):
    """True if /url/ exists as a static page, is indexable and not 301'd."""
    if url not in _cache:
        red = _cache.setdefault('__red', load_redirects())
        f = os.path.join(ROOT, url.strip('/'), 'index.html')
        ok = url not in red and os.path.exists(f)
        if ok:
            with open(f, encoding='utf-8', errors='ignore') as fh:
                ok = indexable(fh.read(), url)
        _cache[url] = ok
    return _cache[url]


def split_pair(slug, hubs):
    parts = slug.split('-and-')
    best = (parts[0], '-and-'.join(parts[1:]))
    for i in range(1, len(parts)):
        a, b = '-and-'.join(parts[:i]), '-and-'.join(parts[i:])
        if a in hubs or b in hubs:
            best = (a, b)
    return best


def species_names(html, a, b):
    """Display names as the page itself writes them (from the H1/title)."""
    for pat in (r'<title>Can (.+?) Live With (.+?)\?', r'<h2>(.+?) and (.+?) by the Numbers</h2>',
                r'<title>(.+?) &amp; (.+?):'):
        m = re.search(pat, html)
        if m:
            return m.group(1).strip(), m.group(2).strip()
    t = lambda s: s.replace('-', ' ').title()
    return t(a), t(b)


def build(html, a, b):
    na, nb = species_names(html, a, b)
    pick = sum(map(ord, a + b))  # stable per pair
    m = re.search(r'Min\. Tank</td><td[^>]*>([\d,]+) gal', html)
    min_gal = int(m.group(1).replace(',', '')) if m else None
    links = []  # (href, anchor)
    # Ignore this script's own earlier block, so a rerun is idempotent.
    body = re.sub(re.escape(START) + r'.*?' + re.escape(END), '', html, flags=re.S)

    def add(href, anchor):
        if live(href) and href not in (h for h, _ in links):
            links.append((href, anchor))

    for s, n in ((a, na), (b, nb)):
        add(f'/compatibility/{s}/', f'All {n} tank mates')

    for s, n in ((a, na), (b, nb)):
        if s in GUIDE:
            add(f'/guides/{GUIDE[s]}/', f'{n} care guide')
        if s in TANK_SIZE_SUB:
            add(f'/guides/{TANK_SIZE_SUB[s][0]}/', TANK_SIZE_SUB[s][1])
        if s in TANK_MATES_SUB:
            add(f'/guides/{TANK_MATES_SUB[s][0]}/', TANK_MATES_SUB[s][1])
        if s in SIZE_GROWTH:
            path, anchors = SIZE_GROWTH[s]
            add(f'/guides/{path}/', anchors[pick % len(anchors)])
    for s, n in ((a, na), (b, nb)):
        if s in HEALTH_HUBS and f'/fish-health/fish/{s}' not in (h for h, _ in links) \
                and f'href="/fish-health/fish/{s}"' not in body:
            links.append((f'/fish-health/fish/{s}', f'{n} health problems'))
    species_links = list(links)
    links.clear()

    tank = None
    if min_gal:
        tank = next((g for g in SIZES if g >= min_gal), None)
    calc = []
    for s, n in ((a, na), (b, nb)):
        if s in CALC and live(f'/calculators/{CALC[s]}/'):
            u = f'/calculators/{CALC[s]}/'
            if u not in (c[0] for c in calc):
                calc.append((u, f'{n.split(" (")[0]} tank size calculator'))

    e = escape
    out = [f'{START}\n<div class="card uplinks">\n  <h2>Plan a tank for {e(na)} and {e(nb)}</h2>']
    p = []
    if min_gal and tank:
        size_a = f'<a href="{size_url(tank)}">{tank} gallon fish tank guide</a>'
        if tank == min_gal:
            p.append(f'This pair needs at least {min_gal} gallons. The {size_a} covers its dimensions, filled weight and stocking.')
        else:
            p.append(f'This pair needs at least {min_gal} gallons, so the nearest standard size is covered in the {size_a}: dimensions, filled weight and stocking.')
    elif min_gal:
        p.append(f'This pair needs at least {min_gal:,} gallons, more than most home aquariums; size the build with the '
                 f'<a href="/tools/aquarium-size-calculator/">aquarium size calculator</a> and check the floor with the '
                 f'<a href="/tools/aquarium-weight-calculator/">aquarium weight calculator</a>.')
    if calc:
        p.append('Check the numbers for your own group with the ' +
                 ' and the '.join(f'<a href="{u}">{e(t)}</a>' for u, t in calc) + '.')
    stock = '<a href="/tools/fish-tank-stocking-calculator/">fish tank stocking calculator</a>'
    if a in COLDWATER or b in COLDWATER:
        p.append(f'Then confirm the full community fits with the {stock}.')
    else:
        p.append(f'Then confirm the full community fits with the {stock} and size the heater for the '
                 f'{("shared temperature range" if "Temp. Overlap" in html else "tank")} with the '
                 '<a href="/tools/aquarium-heater-calculator/">aquarium heater calculator</a>.')
    out.append('  <p>' + ' '.join(p) + '</p>')
    if species_links:
        out.append('  <ul>' + ''.join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in species_links) + '</ul>')
    out.append(f'</div>\n{END}')
    return '\n'.join(out)


def main():
    dry = '--dry-run' in sys.argv
    d = os.path.join(ROOT, 'compatibility')
    hubs = {x for x in os.listdir(d) if '-and-' not in x and x != 'index.html'}
    stats = {'pages': 0, 'written': 0, 'links': 0, 'tank': 0, 'calc': 0, 'guide': 0}
    for slug in sorted(os.listdir(d)):
        if '-and-' not in slug:
            continue
        f = os.path.join(d, slug, 'index.html')
        if not os.path.exists(f):
            continue
        html = open(f, encoding='utf-8').read()
        a, b = split_pair(slug, hubs)
        block = build(html, a, b)
        stats['pages'] += 1
        stats['links'] += block.count('<a href=')
        stats['tank'] += block.count('-gallon-fish-tank/')
        stats['calc'] += block.count('/calculators/')
        stats['guide'] += block.count('/guides/')
        if START in html:
            new = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, html, flags=re.S)
        else:
            new = html.replace('</main>', block + '\n  </main>', 1)
        if new != html:
            stats['written'] += 1
            if not dry:
                open(f, 'w', encoding='utf-8').write(new)
    print(('DRY RUN ' if dry else '') + str(stats))


if __name__ == '__main__':
    main()
