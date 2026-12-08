#!/usr/bin/env python3
"""Close the tools <-> calculators <-> tank-sizes loop.

Adds a static (crawlable) "Tank size guides and next tools" block to each
species tank-size calculator and to the volume-based tools, and makes sure
those pages load /assets/tool-related-recommendations.js, which shows a
result-driven card ("Next steps for your ~20 gallon tank") after a
calculation.

Block markers: <!--tanklinks:start--> / <!--tanklinks:end-->, inserted just
before </main>; re-running replaces it.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from add_compat_uplinks import live  # noqa: E402

START, END = '<!--tanklinks:start-->', '<!--tanklinks:end-->'
SCRIPT = '<script defer src="/assets/tool-related-recommendations.js?v=20261207-next"></script>'
SIZES = [(5, 'nano, one betta'), (10, 'betta or nano school'), (20, 'first community tank'),
         (29, 'classic community'), (40, '40 breeder, cichlid pairs'), (50, 'larger schools'),
         (55, 'angelfish, big community'), (100, 'oscars, large cichlids')]
SPECIES = {
    'angelfish-tank-size': ('angelfish-care', 'Angelfish care guide'),
    'betta-fish-tank-size': ('betta-fish-care', 'Betta fish care guide'),
    'discus-fish-tank-size': ('discus-fish-care/tank-size', 'Discus tank size guide'),
    'goldfish-tank-size': ('goldfish-care', 'Goldfish care guide'),
    'guppy-tank-size': ('guppy-fish-care', 'Guppy care guide'),
    'koi-fish-tank-size': ('koi-fish-care', 'Koi fish care guide'),
    'molly-fish-tank-size': ('molly-fish-care', 'Molly fish care guide'),
    'oscar-fish-tank-size': ('oscar-fish-care/tank-size', 'Oscar tank size guide'),
    'swordtail-fish-tank-size': ('swordtail-fish-care-and-breeding', 'Swordtail care guide'),
    'zebra-danio-tank-size': ('zebra-danio-fish-care', 'Zebra danio care guide'),
    'grouper-fish-tank-size': ('grouper-fish-care/tank-size', 'Grouper tank size guide'),
    'rainbow-fish-tank-size': ('rainbow-fish-care/tank-size', 'Rainbowfish tank size guide'),
    'tang-fish-tank-size': ('tang-fish-care/tank-size', 'Tang tank size guide'),
}
TOOLS = [('/tools/fish-tank-stocking-calculator/', 'Fish tank stocking calculator'),
         ('/tools/aquarium-heater-calculator/', 'Aquarium heater calculator'),
         ('/tools/aquarium-weight-calculator/', 'Aquarium weight calculator'),
         ('/tools/aquarium-size-calculator/', 'Aquarium volume calculator'),
         ('/tools/aquarium-equipment-calculator/', 'Aquarium equipment calculator')]
PAGES = [f'calculators/{s}' for s in SPECIES] + [
    'tools/aquarium-size-calculator', 'tools/fish-tank-stocking-calculator', 'tools/aquarium-heater-calculator',
    'tools/aquarium-weight-calculator', 'tools/aquarium-substrate-calculator', 'tools/aquarium-equipment-calculator']
COLDWATER = {'goldfish-tank-size', 'koi-fish-tank-size'}


def build(page):
    url = f'/{page}/'
    slug = page.split('/')[-1]
    sizes = ''.join(f'<li><a href="/tank-sizes/{g}-gallon-fish-tank/">{g} gallon fish tank</a> <span>· {d}</span></li>'
                    for g, d in SIZES if live(f'/tank-sizes/{g}-gallon-fish-tank/'))
    tools = [(u, t) for u, t in TOOLS if u != url and live(u)
             and not (slug in COLDWATER and 'heater' in u)]
    if slug in SPECIES and live(f'/guides/{SPECIES[slug][0]}/'):
        tools.insert(0, (f'/guides/{SPECIES[slug][0]}/', SPECIES[slug][1]))
    tools_html = ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in tools)
    return f'''{START}
<section id="tank-size-guides" style="margin:32px 0">
  <h2>Tank size guides and next tools</h2>
  <p>Got a number? Open the guide for that tank size for its dimensions, filled weight and stocking ideas, then size the heater and check the stocking for the same volume.</p>
  <ul style="columns:2 220px;column-gap:28px;line-height:1.9">{sizes}</ul>
  <ul style="columns:2 220px;column-gap:28px;line-height:1.9">{tools_html}</ul>
</section>
{END}'''


def main():
    dry = '--dry-run' in sys.argv
    n = 0
    for page in PAGES:
        f = os.path.join(ROOT, page, 'index.html')
        html = open(f, encoding='utf-8').read()
        block = build(page)
        if START in html:
            new = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, html, flags=re.S)
        else:
            new = html.replace('</main>', block + '\n</main>', 1)
        new = re.sub(r'<script defer src="/assets/tool-related-recommendations\.js[^"]*"></script>', SCRIPT, new)
        if SCRIPT not in new:
            new = new.replace('</body>', SCRIPT + '\n</body>', 1)
        if new != html:
            n += 1
            if not dry:
                open(f, 'w', encoding='utf-8').write(new)
    print(('DRY RUN ' if dry else '') + f'{n}/{len(PAGES)} pages changed')


if __name__ == '__main__':
    main()
