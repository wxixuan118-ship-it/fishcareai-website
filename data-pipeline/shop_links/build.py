#!/usr/bin/env python3
"""Render the affiliate link boxes: Amazon (searches, plus products in PRODUCTS),
Amazon product-only boxes (PRODUCT_PAGES) and partner stores (PARTNER_PAGES).

  build.py render   write the boxes into the pages
  build.py check    fail if a page is out of date

Only the text between the shop-links markers is replaced. On first render the
markers go in front of the page's "insert before" text. The rest of each page is
hand-edited. To remove a box, set "links" to [] and render.

No medicine links, prices, ratings or Amazon images. Each note has to agree with
the page it sits on. A key in PRODUCTS opens that product page instead of a search;
check the listing on Amazon before adding one. A box can hold both kinds.
Partner boxes use their own markers (partner-links) and their own notice, because
the Amazon Associate sentence must not cover another store.
Product cards are a separate component (buying box).
"""
import html
import sys
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parents[2]
TAG = 'fishcareai-20'
VERSION = '20261208'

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
    'api-test-kit': ('API Freshwater Master Test Kit', 'API Freshwater Master Test Kit'),
    'lid': ('Aquarium lids', 'aquarium lid'),
    'mesh-lid': ('Mesh lid covers', 'aquarium mesh lid cover'),
    'air-stone': ('Air stones', 'aquarium air stone'),
    'sponge-filter': ('Sponge filters', 'aquarium sponge filter'),
    'water-conditioner': ('Water conditioners', 'aquarium water conditioner'),
    'heater': ('Aquarium heaters', 'aquarium heater'),
    'filter': ('Aquarium filters', 'aquarium filter'),
    'canister-filter': ('Canister filters', 'aquarium canister filter'),
    'tank-kit': ('20-gallon aquarium starter kits', '20 gallon aquarium starter kit'),
    'oscar-food': ('Oscar food', 'oscar fish food'),
    'guppy-food': ('Guppy food', 'guppy fish food'),
    'betta-food': ('Betta food', 'betta fish food'),
    'parrot-food': ('Blood parrot food', 'blood parrot fish food'),
    # Campaign products (PRODUCT_PAGES). The search is a fallback only.
    'coospider-uv-600': ('Coospider 600 GPH filter with UV light', 'coospider aquarium filter uv 600gph'),
    'coospider-jup-01': ('Coospider JUP-01 filter with 9 W UV light', 'coospider jup-01'),
    'deggox-baffle': ('DEGGOX baffle for hang-on-back filter outlets', 'deggox filter baffle'),
    'pallipartners-binocular': ('PalliPartners binocular microscope, 40X–2000X', 'pallipartners binocular microscope'),
    'pallipartners-trinocular': ('PalliPartners trinocular microscope with 5 MP camera', 'pallipartners trinocular microscope'),
}

# key: ASIN. The comment gives the listing title and the date it was checked.
PRODUCTS = {
    'api-test-kit': 'B000255NCI',  # API Freshwater Master Test Kit 800-Test, 2026-11-30
    # Amazon Associates campaign products, added 2026-12-12. ASINs and descriptions come from
    # the campaign list; the listings could not be opened to check them. Page URLs have to be
    # submitted in Associates Central by: trinocular 2027-01-04, binocular 2027-01-06,
    # Coospider 2027-01-31, DEGGOX 2027-03-31.
    'coospider-uv-600': 'B0GGMJ6P43',
    'coospider-jup-01': 'B07DFR6CRQ',  # out of stock on 2026-12-12
    'deggox-baffle': 'B0HK3TFD39',
    'pallipartners-binocular': 'B0H3KQVSRV',
    'pallipartners-trinocular': 'B0GZ2PGJVL',
}

# Product-only boxes with their own markers (product-links), so a page can carry one next to
# its search box. page: (heading, text to insert before, [(product key, note), ...])
PRODUCT_PAGES = {
    'guides/how-to-get-rid-of-algae-in-fish-tank': ('Filters with a UV light for green water', '<h2 id="drops">', [
        ('coospider-uv-600', 'For large tanks. At 4–6 times turnover, 600 GPH suits roughly 100–150 gallons, so go by the flow rate, not the widest tank range on the listing.'),
        ('coospider-jup-01', 'Listed for 40–80 gallon tanks. Out of stock when we added this link in December 2026.'),
    ]),
    'guides/betta-fish-care/tank-setup': ('Soften a hang-on-back filter', '<h2 id="heating">', [
        ('deggox-baffle', 'Sits on the filter outlet to spread the flow. Check that it fits your filter\'s outlet width, and keep a pre-filter sponge on the intake.'),
    ]),
    'guides/saltwater-fish-quarantine': ('Microscopes for checking skin and gill samples', '<h2 id="faq">', [
        ('pallipartners-binocular', 'Parasites such as marine ich are looked for at 40X–400X, so this range covers it. Taking a skin or gill sample safely takes training; ask an aquatic vet first.'),
        ('pallipartners-trinocular', 'The camera lets you send a photo of what you see to a vet or a fish health forum.'),
    ]),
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
    'aquascaping/hardscape': ('Shop for hardscape materials', '<h2 id="test">', [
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
    'guides/how-to-cycle-a-fish-tank': ('Shop for cycling supplies', '<h2 id="dose">', [
        ('api-test-kit', 'Tests ammonia, nitrite, nitrate and pH, the readings you track each day of the cycle.'),
        ('bacteria', 'Look for live nitrifying bacteria and check the expiry date. Keep testing: it doesn\'t replace a full cycle.'),
    ]),
    'guides/new-tank-syndrome': ('Shop for recovery supplies', '<h2 id="plan">', [
        ('api-test-kit', 'Tests ammonia, nitrite, nitrate and pH, so you can see when the readings drop.'),
        ('air-pump', 'Check whether the air stone, airline and check valve are included.'),
        ('air-stone', 'Needs an air pump and airline. It adds oxygen but doesn\'t remove ammonia or nitrite.'),
        ('bacteria', 'Look for nitrifying bacteria. Keep up the water changes and testing.'),
    ]),
    'guides/how-to-lower-nitrates-in-aquarium': ('Shop for nitrate supplies', '<h2 id="how-fast">', [
        ('api-test-kit', 'Includes a nitrate test. Test before and after a water change to see how far it fell.'),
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
    'guides/how-to-set-up-a-fish-tank': ('Shop for setup supplies', '<h2 id="tank-size">', [
        ('filter', 'Choose one rated for your tank size, with a flow your fish can handle.'),
        ('heater', 'For tropical fish. Choose a thermostatic heater rated for your tank and room.'),
        ('water-conditioner', 'Check that it treats both chlorine and chloramine, and follow the label dose.'),
        ('stand', 'Make sure it fits the tank\'s base and can hold the full weight of the filled tank.'),
        ('thermometer', 'Check the water temperature separately from the heater setting.'),
        ('gravel-vacuum', 'For water changes after setup. Match it to your tank size.'),
        ('fish-net', 'Pick soft mesh, large enough for your fish.'),
    ]),
    'tools/water-change-schedule': ('Shop for water change supplies', '<h2 id="method">', [
        ('water-conditioner', 'Check that it treats both chlorine and chloramine, and follow the label dose.'),
        ('gravel-vacuum', 'Match the tube and hose to your tank size so you can control how much water you drain.'),
        ('thermometer', 'Use it to match the new water to the tank temperature.'),
    ]),
    'tools/fish-symptom-checker': ('Shop for sick-fish supplies', '<h2 id="emergency">', [
        ('quarantine-tank', 'For separating a sick fish. It must be big enough, and needs clean, dechlorinated water, heat if the fish needs it, and gentle filtration.'),
        ('air-pump', 'Adds surface movement. Check whether the air stone and airline are included.'),
        ('thermometer', 'Use it to match the temperature during water changes.'),
    ]),
    'tools/aquarium-weight-calculator': ('Shop for aquarium stands', '<h2 id="how">', [
        ('stand', 'Compare its weight rating with your result above, and check the tank footprint and how the base must be supported.'),
    ]),
    'tools/fish-feeding-calculator': ('Shop for automatic feeders', '  </div>\n</section>\n\n<!-- FAQ SECTION -->', [
        ('auto-feeder', 'Check that it works with your food. Test the portion size for several days before you go away.'),
    ]),
    'tools/betta-fish-water-parameters': ('Shop for a liquid test kit', '  </div>\n</section>\n\n<!-- ── How It Works ── -->', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. GH and KH need a separate kit.'),
    ]),
    'tools/water-parameter-checker': ('Shop for a freshwater test kit', '  </div>\n</section>\n\n<!-- ── How It Works ── -->', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. Use a thermometer for temperature and a separate kit for GH.'),
    ]),
    'guides/parrot-fish-care/water-parameters': ('Shop for a liquid test kit', '<h2 id="ph">', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH.'),
    ]),
    'guides/oscar-fish-care/water-parameters': ('Shop for a liquid test kit', '<h2 id="temperature">', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. KH needs a separate test.'),
    ]),
    'guides/betta-fish-care/tank-setup': ('Shop for betta tank equipment', '<h2 id="heating">', [
        ('lid', 'Measure the tank first. Leave about an inch of warm air above the water.'),
        ('mesh-lid', 'You can trim mesh to cover cable gaps. A full mesh top lets warm air escape.'),
        ('sponge-filter', 'Match it to your tank size. It needs an air pump and airline.'),
    ]),
    'guides/zebra-danio-fish-care': ('Shop for a secure lid', '<section id="zebra-danio-pages">', [
        ('lid', 'Measure the tank first, and cover filter cutouts and cable gaps.'),
        ('mesh-lid', 'Choose one that fits tightly and leaves no gaps around equipment.'),
    ]),
    'guides/oscar-fish-care/food': ('Shop for oscar food', '<h2 id="how-often">', [
        ('oscar-food', 'Look for sinking or slow-sinking cichlid pellets with whole fish or krill meal first. Match the pellet size to your fish.'),
    ]),
    'guides/parrot-fish-care/food': ('Shop for blood parrot food', '<h2 id="color">', [
        ('parrot-food', 'Results may include floating food. Choose small sinking pellets: 1–3 mm for juveniles, 3–5 mm for adults.'),
    ]),
    'guides/betta-fish-care/feeding': ('Shop for betta food', '<h2 id="frozen-live">', [
        ('betta-food', 'Look for small pellets with fish or insect protein first and at least 40% crude protein.'),
    ]),
    'guides/guppy-fish-care': ('Shop for guppy food', '<section class="card" id="feeding">', [
        ('guppy-food', 'Look for a complete micro-pellet or flake for small tropical fish.'),
    ]),
    # The heater-by-model table under #heater-buy already links heaters.
    'guides/betta-fish-care/temperature': ('Shop for a betta tank heater', '<h2 id="parameters">', []),
    'guides/how-to-choose-an-aquarium': ('Shop for 20-gallon aquarium kits', '<h2 id="footprint">', [
        ('tank-kit', 'Choose the size for your fish first. 20 gallons is too small for many species. Then check the tank size, what\'s included, and whether the filter and light suit your fish.'),
    ]),
    'guides/aquarium-water-parameters': ('Shop for a liquid test kit', '<h2 id="parameters">', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. GH, KH and temperature need separate tests.'),
    ]),
    'tools/aquarium-cycle-tracker': ('Shop for a liquid test kit', '<h2 id="fishless">', [
        ('api-test-kit', 'Tests ammonia, nitrite, nitrate and pH, the readings this tracker asks for.'),
    ]),
    'guides/goldfish-care/water-parameters': ('Shop for a liquid test kit', '<section id="heater"', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH.'),
    ]),
    'guides/rainbow-fish-care/water-parameters': ('Shop for a liquid test kit', '<h2 id="temperature">', [
        ('api-test-kit', 'For ammonia, nitrite, nitrate and pH. Rainbow fish want hard water, so add a GH/KH kit.'),
    ]),
    'calculators/guppy-tank-size': ('Shop for guppy tank equipment', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('sponge-filter', 'Match it to your tank size. It needs an air pump and airline.'),
        ('heater', 'Choose one rated for your tank that can hold 76–78°F.'),
    ]),
    'calculators/oscar-fish-tank-size': ('Shop for an oscar tank filter', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('canister-filter', 'Results may include small models. Look for one rated for at least twice your tank volume: 150 gallons or more for a 75-gallon tank.'),
    ]),
}


def esc(value):
    return html.escape(value, quote=True)


def render_box(page, heading, links, prefix='shop'):
    if not links:
        return ''
    intro = 'This link opens' if len(links) == 1 else 'These links open'
    products = sum(key in PRODUCTS for key, _ in links)
    if products == len(links):
        what = ('a product page on Amazon. We haven\'t tested this product. ' if len(links) == 1
                else 'product pages on Amazon. We haven\'t tested these products. ')
    elif products == 0:
        what = 'Amazon search results. We haven\'t tested or checked the products listed there. '
    else:
        what = ('Amazon: the first opens a product page, the others open search results. '
                'We haven\'t tested or checked these products. ')
        if links[0][0] not in PRODUCTS or products != 1:
            sys.exit(f'{page}: put the one product link first in a mixed box')
    items = []
    for key, note in links:
        label, query = CATEGORIES[key]
        if key in PRODUCTS:
            url = f'https://www.amazon.com/dp/{PRODUCTS[key]}?' + urlencode({'tag': TAG})
            action, aria = 'View on Amazon', f'View {label} on Amazon'
        else:
            url = 'https://www.amazon.com/s?' + urlencode({'k': query, 'tag': TAG})
            action, aria = 'Search Amazon', f'Search Amazon for {label}'
        items.append(
            f'<li><div><strong>{esc(label)}</strong><span>{esc(note)}</span></div>'
            f'<a href="{esc(url)}" data-category="{key}" target="_blank" rel="sponsored nofollow noopener" '
            f'aria-label="{esc(aria)} (paid link, opens in a new tab)">{action}</a></li>')
    return '\n'.join([
        f'<link rel="stylesheet" href="/assets/shop-links.css?v={VERSION}">',
        f'<aside class="shop-links" data-shop-links="{prefix}-{esc(page.split("/")[-1])}" aria-label="{esc(heading)}">',
        f'<p class="sl-heading">{esc(heading)}</p>',
        '<p class="sl-note"><strong>Paid links.</strong> As an Amazon Associate I earn from qualifying purchases. '
        f'{intro} {what}'
        '<a href="/affiliate-disclosure/">Affiliate disclosure</a></p>',
        '<ul>', *items, '</ul>', '</aside>',
        f'<script defer src="/assets/shop-links.js?v={VERSION}"></script>',
    ])


# Partner stores (not Amazon). key: (store name, affiliate URL, button text)
PARTNERS = {
    '2hr-aquarist': ('2Hr Aquarist', 'https://www.2hraquarist.com/vikiwu2', 'Visit 2Hr Aquarist'),
    # Impact link, lands on the Chewy home page (2026-12-04). Notes say so.
    'chewy': ('Chewy', 'https://chewy.sjv.io/Pz7KjN', 'Visit Chewy'),
}

# page: (heading, text to insert before, [(partner, label, note), ...])
# On pages that also have an Amazon box, use the same "insert before" text so the
# partner box sits right under it.
PARTNER_PAGES = {
    'aquascaping': ('Planted-tank store', '<h2 id="fish">', [
        ('2hr-aquarist', 'Fertilizers and aquascaping guides',
         'Match the fertilizer to your light and CO₂. A low-tech tank needs far less than a high-tech one.'),
    ]),
    'aquascaping/iwagumi': ('Planted-tank store', '<h2 id="fish">', [
        ('2hr-aquarist', 'Fertilizers and aquascaping guides',
         'Carpet plants under CO₂ use more nutrients. Start low and raise the dose slowly.'),
    ]),
    'guides/aquarium-plant-care': ('Planted-tank store', '<h2>Water Changes, Circulation and Clean Leaves</h2>', [
        ('2hr-aquarist', 'Fertilizers and planted-tank guides',
         'This guide also cites 2Hr Aquarist\'s planting method as a source. Change one thing at a time.'),
    ]),
    'guides/how-to-get-rid-of-algae-in-fish-tank': ('Planted-tank store', '<h2 id="by-type">', [
        ('2hr-aquarist', 'Fertilizers and planted-tank guides',
         'Fast-growing plants compete with algae. Fix light and cleaning first, and don\'t overdose fertilizer.'),
    ]),
    'guides/black-beard-algae': ('Planted-tank store', '<h2 id="faq">', [
        ('2hr-aquarist', 'Fertilizers and planted-tank guides',
         'Black beard algae mostly comes from unstable CO₂ and poor flow. Fix those first: fertilizer alone won\'t clear it.'),
    ]),    'guides/how-to-set-up-a-fish-tank': ('Also at Chewy', '<h2 id="maintenance">', [
        ('chewy', 'Aquarium equipment at Chewy',
         "Opens Chewy's home page; search there for filters, heaters and water conditioner if you'd rather compare another store."),
    ]),
    'guides/betta-fish-care': ('Also at Chewy', '<h2 id="small-tank">', [
        ('chewy', 'Betta supplies at Chewy',
         "Opens Chewy's home page; search there for betta tanks of 5 gallons or more, with a filter and heater."),
    ]),
    'guides/betta-fish-care/tank-setup': ('Also at Chewy', '<h2 id="cycling">', [
        ('chewy', 'Betta tank equipment at Chewy',
         "Opens Chewy's home page; search there for a gentle filter, an adjustable heater and a lid."),
    ]),
    'guides/betta-fish-care/feeding': ('Also at Chewy', '<h2 id="frozen-live">', [
        ('chewy', 'Betta food at Chewy',
         "Opens Chewy's home page; search there for betta pellets or frozen foods."),
    ]),
    'guides/betta-fish-care/temperature': ('Also at Chewy', '<h2 id="parameters">', [
        ('chewy', 'Aquarium heaters at Chewy',
         "Opens Chewy's home page; search there for an adjustable heater sized for your tank."),
    ]),
    'tools/betta-fish-water-parameters': ('Also at Chewy', '  </div>\n</section>\n\n<!-- ── How It Works ── -->', [
        ('chewy', 'Test kits at Chewy',
         "Opens Chewy's home page; search there for a liquid freshwater test kit."),
    ]),
    'tools/water-change-schedule': ('Also at Chewy', '<h2 id="related">', [
        ('chewy', 'Water change supplies at Chewy',
         "Opens Chewy's home page; search there for a gravel vacuum and water conditioner."),
    ]),
    'guides/oscar-fish-care/food': ('Also at Chewy', '<h2 id="how-often">', [
        ('chewy', 'Oscar food at Chewy',
         "Opens Chewy's home page; search there for large cichlid pellets."),
    ]),
    'guides/parrot-fish-care/food': ('Also at Chewy', '<h2 id="color">', [
        ('chewy', 'Blood parrot food at Chewy',
         "Opens Chewy's home page; search there for small cichlid or parrot fish pellets."),
    ]),
    'guides/guppy-fish-care': ('Also at Chewy', '<section class="card" id="feeding">', [
        ('chewy', 'Guppy food at Chewy',
         "Opens Chewy's home page; search there for small tropical flakes or micro pellets."),
    ]),
    'guides/zebra-danio-fish-care': ('Also at Chewy', '<section id="zebra-danio-pages">', [
        ('chewy', 'Aquarium lids at Chewy',
         "Opens Chewy's home page; search there for a lid that fits your tank; danios jump."),
    ]),
    'guides/how-to-choose-an-aquarium': ('Also at Chewy', '<h2 id="buy-checklist">', [
        ('chewy', 'Aquarium kits at Chewy',
         "Opens Chewy's home page; search there for 20-gallon kits and check the filter and heater included."),
    ]),
    'calculators/guppy-tank-size': ('Also at Chewy', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('chewy', 'Guppy tank equipment at Chewy',
         "Opens Chewy's home page; search there for a sponge filter and an adjustable heater."),
    ]),
    'calculators/oscar-fish-tank-size': ('Also at Chewy', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('chewy', 'Oscar tank filters at Chewy',
         "Opens Chewy's home page; search there for a canister filter rated above your tank size."),
    ]),
}


def render_partner_box(page, heading, links):
    if not links:
        return ''
    names = sorted({PARTNERS[key][0] for key, _, _ in links})
    items = []
    for key, label, note in links:
        store, url, action = PARTNERS[key]
        items.append(
            f'<li><div><strong>{esc(label)}</strong><span>{esc(note)}</span></div>'
            f'<a href="{esc(url)}" data-category="{key}" target="_blank" rel="sponsored nofollow noopener" '
            f'aria-label="{esc(action)} (paid link, opens in a new tab)">{esc(action)}</a></li>')
    return '\n'.join([
        f'<link rel="stylesheet" href="/assets/shop-links.css?v={VERSION}">',
        f'<aside class="shop-links" data-shop-links="partner-{esc(page.split("/")[-1])}" aria-label="{esc(heading)}">',
        f'<p class="sl-heading">{esc(heading)}</p>',
        f'<p class="sl-note"><strong>Paid link.</strong> We earn a commission if you buy from {esc(" or ".join(names))} '
        'through this link, at no extra cost to you. We haven\'t tested their products. '
        '<a href="/affiliate-disclosure/">Affiliate disclosure</a></p>',
        '<ul>', *items, '</ul>', '</aside>',
        f'<script defer src="/assets/shop-links.js?v={VERSION}"></script>',
    ])


def apply(source, page, heading, before, links, kind='shop-links', render=None):
    start, end = f'<!-- {kind}:start -->', f'<!-- {kind}:end -->'
    if start not in source:
        if source.count(before) != 1:
            sys.exit(f'{page}: expected one {before!r}, found {source.count(before)}')
        source = source.replace(before, f'{start}{end}\n{before}')
    if source.count(start) != 1 or source.count(end) != 1:
        sys.exit(f'{page}: expected one pair of markers')
    head, rest = source.split(start)
    tail = rest.split(end)[1]
    box = (render or render_box)(page, heading, links)
    return head + start + (f'\n{box}\n' if box else '') + end + tail


def main():
    command = sys.argv[1] if len(sys.argv) == 2 else ''
    if command not in ('render', 'check'):
        sys.exit(__doc__)
    out, stale = {}, []
    for page in dict.fromkeys([*PAGES, *PARTNER_PAGES, *PRODUCT_PAGES]):
        path = ROOT / page / 'index.html'
        old = path.read_bytes().decode('utf-8')  # bytes: keep line endings
        new = old
        if page in PAGES:
            new = apply(new, page, *PAGES[page])
        if page in PARTNER_PAGES:
            new = apply(new, page, *PARTNER_PAGES[page], kind='partner-links', render=render_partner_box)
        if page in PRODUCT_PAGES:
            new = apply(new, page, *PRODUCT_PAGES[page], kind='product-links',
                        render=lambda *args: render_box(*args, prefix='products'))
        if new != old:
            out[path] = new
            stale.append(page)
    if command == 'check' and stale:
        sys.exit('out of date, run render: ' + ', '.join(stale))
    for path, text in out.items():
        path.write_bytes(text.encode('utf-8'))
    pages = len(set(PAGES) | set(PARTNER_PAGES) | set(PRODUCT_PAGES))
    print(f'{command} ok: {pages} pages, {len(out)} changed')


if __name__ == '__main__':
    main()
