#!/usr/bin/env python3
"""Hand-written contextual links for pages with too few internal links in.

Each entry adds one short "Related reading" paragraph to a source page,
between <!--ctxlinks:start--> / <!--ctxlinks:end--> before </main>.
Re-running replaces the paragraph. Targets that are not live (missing,
noindex, 301'd) are dropped, and a source page that already links a target
in its body is not given a second link to it.

Find candidates with:  python3 scripts/audit_internal_links.py --low 3
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from add_compat_uplinks import live  # noqa: E402

START, END = '<!--ctxlinks:start-->', '<!--ctxlinks:end-->'

CHOOSE = ('/guides/how-to-choose-an-aquarium/', 'how to choose an aquarium')
KIDS = ('/guides/how-to-take-care-of-a-fish-for-kids/', 'fish care for kids')
POND = ('/guides/pond-filter/', 'pond filter guide')
ANGEL_SIZE = ('/guides/how-big-do-angelfish-get/', 'how big angelfish get')
ANGEL_FOOD = ('/guides/what-do-angelfish-eat/', 'what angelfish eat')

# source page -> sentence template; {0}, {1} ... are filled with links
SOURCES = {
    'tank-sizes/5-gallon-fish-tank': ('Not sure this is the right tank? Compare sizes, glass vs acrylic and kits in {0}. Setting it up for a child? Share the jobs using our guide to {1}.', [CHOOSE, KIDS]),
    'tank-sizes/10-gallon-fish-tank': ('Comparing a 10 gallon against the next size up? See {0}, including stands and used tanks. Buying it for a child? Our {1} guide splits the daily jobs.', [CHOOSE, KIDS]),
    'tank-sizes/20-gallon-fish-tank': ('Still choosing between 20 high and 20 long, glass or acrylic? See {0}.', [CHOOSE]),
    'tank-sizes/29-gallon-fish-tank': ('Weighing a 29 against a 20 long or a 40 breeder? See {0}.', [CHOOSE]),
    'tank-sizes/40-gallon-fish-tank': ('Comparing the 40 breeder with other footprints, or a kit with a stand? See {0}.', [CHOOSE]),
    'tank-sizes/50-gallon-fish-tank': ('Deciding between a 50 and a 55, or glass and acrylic at this size? See {0}.', [CHOOSE]),
    'tank-sizes/55-gallon-fish-tank': ('Buying new or used, glass or acrylic? See {0} before you choose a 55.', [CHOOSE]),
    'tank-sizes/100-gallon-fish-tank': ('At this size the stand, floor and glass thickness matter as much as the fish. See {0}.', [CHOOSE]),
    'tanks/75-gallon-fish-tank': ('Choosing between a 75, a 55 and a 90 on the same stand, or buying used? See {0}.', [CHOOSE]),
    'tanks/125-gallon-fish-tank': ('Buying a tank this heavy new or used, glass or acrylic? See {0} before you commit.', [CHOOSE]),
    'guides/fish-care-for-beginners': ('Starting a tank with your children? Our guide to {0} lists the safe, daily jobs kids can own.', [KIDS]),
    'guides/how-to-take-care-of-a-fish-in-a-bowl': ('If the bowl belongs to a child, {0} explains which jobs they can do and which need an adult.', [KIDS]),
    'calculators/angelfish-tank-size': ('Tank height matters because of fin span: see {0} for adult length, fin-to-fin height and growth speed, and {1} for feeding by age.', [ANGEL_SIZE, ANGEL_FOOD]),
    'aquarium-fish-diseases/angelfish-diseases': ('Stunting and poor diet are behind many problems here: check {0} against your fish and review {1}.', [ANGEL_SIZE, ANGEL_FOOD]),
    'guides/goldfish-care/pond': ('Choosing filtration for the pond itself? Our {0} compares pressurised, box and bead filters and sizes them by litres and fish load.', [POND]),
    'tools/koi-pond-calculator': ('Keeping goldfish or no fish rather than koi? The {0} sizes filtration for a garden pond.', [POND]),
    'tools/koi-pond-pump-calculator': ('Pump flow has to match the filter: for a garden or goldfish pond, see the {0}.', [POND]),
}


def body_links(html):
    main = html.split('<main', 1)[-1].split('</main>', 1)[0]
    main = re.sub(re.escape(START) + r'.*?' + re.escape(END), '', main, flags=re.S)
    return set(re.findall(r'href="([^"#?]+)', main))


def main():
    dry = '--dry-run' in sys.argv
    added = 0
    for page, (tpl, targets) in SOURCES.items():
        f = os.path.join(ROOT, page, 'index.html')
        if not os.path.exists(f):
            print('missing', page)
            continue
        html = open(f, encoding='utf-8').read()
        have = body_links(html)
        if any(not live(u) for u, _ in targets) or any(u in have for u, _ in targets):
            print('skip (target not live or already linked):', page)
            continue
        text = tpl.format(*(f'<a href="{u}">{a}</a>' for u, a in targets))
        block = f'{START}\n<p class="related-reading">{text}</p>\n{END}'
        if START in html:
            new = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, html, flags=re.S)
        else:
            new = html.replace('</main>', block + '\n</main>', 1)
        if new != html:
            added += len(targets)
            if not dry:
                open(f, 'w', encoding='utf-8').write(new)
    print(('DRY RUN ' if dry else '') + f'{added} links written')


if __name__ == '__main__':
    main()
