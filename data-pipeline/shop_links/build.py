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
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlencode

ROOT = Path(__file__).resolve().parents[2]
# Amazon tracking IDs, one per page type, so Associates reports show which pages sell
# (created 2026-12-17). fishcareai-20 stays for the fish-health test-kit link in
# assets/app-cta.js. Keep in step with assets/calc-shop.js and with hand-edited pages
# outside the markers (guides/aquarium-heater, guides/canister-filter,
# guides/betta-fish-care/temperature): scripts/amazon_tags.py rewrites those.
TAG_CALC = 'fishcareai-calc-20'        # calculators/ and tools/
TAG_SPECIES = 'fishcareai-species-20'  # guides/<species>-fish-care/ and goldfish-care/
TAG_COMPAT = 'fishcareai-compat-20'    # compatibility/ (boxes come from compat.py)
TAG_GEAR = 'fishcareai-gear-20'        # every other guide and aquascaping page
SPECIES_GUIDE = re.compile(r'^guides/[a-z-]*fish-care(/|$)')


def tag_for(page):
    if page.startswith(('calculators/', 'tools/')):
        return TAG_CALC
    if page.startswith('compatibility/'):
        return TAG_COMPAT
    if SPECIES_GUIDE.match(page):
        return TAG_SPECIES
    return TAG_GEAR
VERSION = '20261213'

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
    'carnivore-pellets': ('Carnivore pellets', 'carnivore fish food pellets'),
    'feeding-tongs': ('Long feeding tongs', 'aquarium feeding tongs long'),
    'marine-carnivore-pellets': ('Large marine carnivore pellets', 'marine carnivore fish pellets large'),
    'fish-vitamins': ('Vitamin and HUFA supplements', 'marine fish food vitamin supplement'),
    'tank-75': ('75-gallon aquariums', '75 gallon aquarium'),
    'feeding-tweezers': ('Aquarium feeding tweezers', 'aquarium feeding tweezers'),
    'powerhead': ('Powerheads and wavemakers', 'aquarium powerhead wavemaker'),
    'protein-skimmer': ('Protein skimmers', 'aquarium protein skimmer'),
    'koi-wheat-germ': ('Wheat germ koi food', 'wheat germ koi food'),
    'koi-food': ('Koi staple and growth food', 'koi fish food pellets'),
    'pond-thermometer': ('Pond thermometers', 'pond thermometer'),
    'angelfish-food': ('Angelfish and cichlid pellets', 'angelfish food pellets'),
    'discus-food': ('Discus pellets and granules', 'discus fish food pellets'),
    'feeding-cone': ('Feeding cones and rings', 'aquarium worm feeder cone'),
    'micro-pellets': ('Micro pellets for small fish', 'micro pellets fish food small'),
    # Species care guides.
    'goldfish-food': ('Sinking goldfish pellets', 'sinking goldfish food pellets'),
    'goldfish-gel': ('Goldfish gel food', 'goldfish gel food'),
    'tank-40': ('40-gallon aquariums', '40 gallon aquarium'),
    'tank-20-long': ('20-gallon long aquariums', '20 gallon long aquarium'),
    'intake-sponge': ('Pre-filter sponges', 'aquarium filter intake sponge'),
    'pond-aerator': ('Pond air pumps', 'pond aerator air pump'),
    'pond-deicer': ('Floating pond de-icers', 'floating pond deicer'),
    'pond-pump': ('Koi pond pumps', 'koi pond pump'),
    'pond-uv': ('Pond UV clarifiers', 'pond uv clarifier'),
    'pond-filter': ('Koi pond filters', 'koi pond filter'),
    'pond-test-kit': ('Liquid pond test kits', 'pond water liquid test kit'),
    'pond-conditioner': ('Pond water conditioners', 'pond water conditioner dechlorinator'),
    'filter-socks': ('Filter socks', 'aquarium filter socks'),
    'auto-top-off': ('Auto top-off systems', 'aquarium auto top off system'),
    'refractometer': ('Refractometers', 'aquarium salinity refractometer'),
    'marine-salt': ('Marine salt mix', 'marine salt mix aquarium'),
    'heater-guard': ('Heater guards', 'aquarium heater guard'),
    'nori': ('Plain dried nori for fish', 'dried seaweed sheets marine fish'),
    'seaweed-clip': ('Seaweed clips', 'aquarium seaweed clip'),
    'herbivore-pellets': ('Spirulina and herbivore pellets', 'marine herbivore spirulina pellets'),
    'spirulina-flakes': ('Flakes with spirulina', 'spirulina flake fish food'),
    # Tank-size pages (tank-sizes/, tanks/).
    'tank-5': ('5-gallon aquariums', '5 gallon aquarium'),
    'kit-10': ('10-gallon aquarium starter kits', '10 gallon aquarium starter kit'),
    'tank-20': ('20-gallon aquariums', '20 gallon aquarium'),
    'tank-125': ('125-gallon aquariums', '125 gallon aquarium'),
    'tank-29': ('29-gallon aquariums', '29 gallon aquarium'),
    'tank-40-breeder': ('40-gallon breeder tanks', '40 gallon breeder aquarium'),
    'tank-50': ('50-gallon aquariums', '50 gallon aquarium'),
    'tank-55': ('55-gallon aquariums', '55 gallon aquarium'),
    'hob-filter-10': ('Filters for 10–20 gallons', 'hang on back aquarium filter 10 20 gallon'),
    'hob-filter-20': ('Hang-on-back filters for 20–40 gallons', 'hang on back aquarium filter 20 40 gallon'),
    'hob-filter-30': ('Hang-on-back filters for 30–55 gallons', 'hang on back aquarium filter 30 55 gallon'),
    'heater-25': ('25 W adjustable heaters', '25W adjustable aquarium heater'),
    'heater-50': ('50 W adjustable heaters', '50W adjustable aquarium heater'),
    'heater-100': ('100 W adjustable heaters', '100W adjustable aquarium heater'),
    'heater-150': ('150 W adjustable heaters', '150W adjustable aquarium heater'),
    'heater-200': ('200 W adjustable heaters', '200W adjustable aquarium heater'),
    'heater-250': ('250 W adjustable heaters', '250W adjustable aquarium heater'),
    'heater-controller': ('Heater controllers', 'aquarium heater temperature controller'),
    'stand-30x12': ('Stands for 29-gallon tanks', '29 gallon aquarium stand 30 x 12'),
    'stand-36x18': ('Stands for 40-gallon breeders', '40 gallon breeder aquarium stand 36 x 18'),
    'stand-55': ('Stands for 55-gallon tanks', '55 gallon aquarium stand 48 inch'),
    'stand-75': ('Stands for 75-gallon tanks', '75 gallon aquarium stand 48 x 18'),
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
    'aquascaping': ('What a planted aquascape needs', '<h2 id="fish">', [
        ('live-plants', 'Check that each plant suits your light level, and whether it needs CO₂.'),
        ('plant-fertilizer', 'Follow the label. Extra fertilizer can\'t make up for too much light.'),
        ('co2-system', 'Only needed for a high-tech tank. Too much CO₂ can suffocate fish.'),
        ('driftwood-rocks', 'Choose pieces sold for aquariums and test any rock you aren\'t sure about.'),
    ]),
    'aquascaping/iwagumi': ('What an iwagumi layout needs', '<h2 id="fish">', [
        ('plant-substrate', 'Look for aqua soil. Plan for about 2 inches at the front and 4 inches at the back.'),
        ('co2-system', 'Most carpet plants need it. Look for a kit with a regulator.'),
    ]),
    'aquascaping/hardscape': ('Stone, wood and soil for this layout', '<h2 id="test">', [
        ('driftwood-rocks', 'Do the vinegar and KH tests on unknown stones, and soak wood before it goes in.'),
        ('plant-substrate', 'For planted areas. New aqua soil can release ammonia, so test before adding fish.'),
    ]),
    'guides/aquarium-plant-care': ('What helps plants grow', '<h2>Water Changes, Circulation and Clean Leaves</h2>', [
        ('plant-substrate', 'Most useful for plants that feed through their roots.'),
        ('plant-fertilizer', 'Check which nutrients it contains, and change one thing at a time.'),
        ('co2-system', 'Optional. Many low-demand plants grow well without it.'),
    ]),
    'guides/how-to-get-rid-of-algae-in-fish-tank': ('Tools for clearing algae', '<h2 id="by-type">', [
        ('algae-scraper', 'Acrylic scratches easily, so check that the scraper is safe for your tank.'),
        ('gravel-vacuum', 'Match the tube and hose to your tank so you don\'t drain too much water.'),
    ]),
    'guides/how-to-cycle-a-fish-tank': ('What you need to cycle a tank', '<h2 id="dose">', [
        ('api-test-kit', 'Tests ammonia, nitrite, nitrate and pH, the readings you track each day of the cycle.'),
        ('bacteria', 'Look for live nitrifying bacteria and check the expiry date. Keep testing: it doesn\'t replace a full cycle.'),
    ]),
    'guides/new-tank-syndrome': ('What helps in the first days', '<h2 id="plan">', [
        ('api-test-kit', 'Tests ammonia, nitrite, nitrate and pH, so you can see when the readings drop.'),
        ('air-pump', 'Check whether the air stone, airline and check valve are included.'),
        ('air-stone', 'Needs an air pump and airline. It adds oxygen but doesn\'t remove ammonia or nitrite.'),
        ('bacteria', 'Look for nitrifying bacteria. Keep up the water changes and testing.'),
    ]),
    'guides/how-to-lower-nitrates-in-aquarium': ('What you need to bring nitrate down', '<h2 id="how-fast">', [
        ('api-test-kit', 'Includes a nitrate test. Test before and after a water change to see how far it fell.'),
        ('gravel-vacuum', 'Match the tube and hose to your tank size so you can control how much water you drain.'),
    ]),
    'guides/saltwater-fish-quarantine': ('What a quarantine tank needs', '<h2 id="treat">', [
        ('quarantine-tank', 'Results include small boxes. Use the sizes in the setup section for saltwater fish.'),
        ('fish-net', 'Keep one net just for the quarantine tank, and label it.'),
        ('thermometer', 'Choose one rated for saltwater.'),
    ]),
    'guides/betta-fish-care': ('Tanks big enough for a betta', '<h2 id="small-tank">', [
        ('betta-tank', 'Results include tanks that are too small. Choose at least 5 gallons with a lid, and allow for a heater and a gentle filter.'),
    ]),
    'guides/how-to-set-up-a-fish-tank': ('Your setup shopping list', '<h2 id="tank-size">', [
        ('filter', 'Choose one rated for your tank size, with a flow your fish can handle.'),
        ('heater', 'For tropical fish. Choose a thermostatic heater rated for your tank and room.'),
        ('water-conditioner', 'Check that it treats both chlorine and chloramine, and follow the label dose.'),
        ('stand', 'Make sure it fits the tank\'s base and can hold the full weight of the filled tank.'),
        ('thermometer', 'Check the water temperature separately from the heater setting.'),
        ('gravel-vacuum', 'For water changes after setup. Match it to your tank size.'),
        ('fish-net', 'Pick soft mesh, large enough for your fish.'),
    ]),
    'tools/water-change-schedule': ('What makes water changes easier', '<h2 id="method">', [
        ('water-conditioner', 'Check that it treats both chlorine and chloramine, and follow the label dose.'),
        ('gravel-vacuum', 'Match the tube and hose to your tank size so you can control how much water you drain.'),
        ('thermometer', 'Use it to match the new water to the tank temperature.'),
    ]),
    'tools/fish-symptom-checker': ('Useful to have when a fish is sick', '<h2 id="emergency">', [
        ('quarantine-tank', 'For separating a sick fish. It must be big enough, and needs clean, dechlorinated water, heat if the fish needs it, and gentle filtration.'),
        ('air-pump', 'Adds surface movement. Check whether the air stone and airline are included.'),
        ('thermometer', 'Use it to match the temperature during water changes.'),
    ]),
    'tools/aquarium-weight-calculator': ('Stands rated for this weight', '<h2 id="how">', [
        ('stand', 'Compare its weight rating with your result above, and check the tank footprint and how the base must be supported.'),
    ]),
    'tools/fish-feeding-calculator': ('Going away? Automatic feeders', '  </div>\n</section>\n\n<!-- FAQ SECTION -->', [
        ('auto-feeder', 'Check that it works with your food. Test the portion size for several days before you go away.'),
    ]),
    'tools/betta-fish-water-parameters': ('The test kit for these readings', '  </div>\n</section>\n\n<!-- ── How It Works ── -->', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. GH and KH need a separate kit.'),
    ]),
    'tools/water-parameter-checker': ('No test kit yet? This one covers these readings', '  </div>\n</section>\n\n<!-- ── How It Works ── -->', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. Use a thermometer for temperature and a separate kit for GH.'),
    ]),
    'guides/parrot-fish-care/water-parameters': ('The test kit for these readings', '<h2 id="ph">', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH.'),
    ]),
    'guides/oscar-fish-care/water-parameters': ('The test kit for these readings', '<h2 id="temperature">', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. KH needs a separate test.'),
    ]),
    'guides/betta-fish-care/tank-setup': ('Lids and a gentle filter for a betta tank', '<h2 id="heating">', [
        ('lid', 'Measure the tank first. Leave about an inch of warm air above the water.'),
        ('mesh-lid', 'You can trim mesh to cover cable gaps. A full mesh top lets warm air escape.'),
        ('sponge-filter', 'Match it to your tank size. It needs an air pump and airline.'),
    ]),
    'guides/zebra-danio-fish-care': ('Danios jump: lids that fit', '<section id="zebra-danio-pages">', [
        ('lid', 'Measure the tank first, and cover filter cutouts and cable gaps.'),
        ('mesh-lid', 'Choose one that fits tightly and leaves no gaps around equipment.'),
    ]),
    'guides/oscar-fish-care/food': ('Pellets made for oscars', '<h2 id="how-often">', [
        ('oscar-food', 'Look for sinking or slow-sinking cichlid pellets with whole fish or krill meal first. Match the pellet size to your fish.'),
    ]),
    'guides/parrot-fish-care/food': ('Pellets a blood parrot can eat', '<h2 id="color">', [
        ('parrot-food', 'Results may include floating food. Choose small sinking pellets: 1–3 mm for juveniles, 3–5 mm for adults.'),
    ]),
    'guides/betta-fish-care/feeding': ('Betta pellets to compare', '<h2 id="frozen-live">', [
        ('betta-food', 'Look for small pellets with fish or insect protein first and at least 40% crude protein.'),
    ]),
    'guides/snakehead-fish-care/feeding': ('Pellets and tongs for weaning', '<h2 id="not-eating">', [
        ('carnivore-pellets', 'Look for sinking predator pellets with whole fish or krill first. Match the pellet size to your fish.'),
        ('feeding-tongs', 'Long enough to keep your hand out of the tank. Snakeheads strike at movement.'),
    ]),
    'guides/grouper-fish-care/food': ('Pellets and vitamins for a grouper', '<h2 id="not-eating">', [
        ('marine-carnivore-pellets', 'Choose sinking pellets of 6–10 mm, and soak them before feeding.'),
        ('fish-vitamins', 'For soaking thawed frozen food. Dose as the label directs.'),
    ]),
    'guides/guppy-fish-care': ('Food sized for guppies', '<section class="card" id="feeding">', [
        ('guppy-food', 'Look for a complete micro-pellet or flake for small tropical fish.'),
    ]),
    # The heater-by-model table under #heater-buy already links heaters.
    'guides/betta-fish-care/temperature': ('Shop for a betta tank heater', '<h2 id="parameters">', []),
    'guides/how-to-choose-an-aquarium': ('20-gallon starter kits to compare', '<h2 id="footprint">', [
        ('tank-kit', 'Choose the size for your fish first. 20 gallons is too small for many species. Then check the tank size, what\'s included, and whether the filter and light suit your fish.'),
    ]),
    'guides/aquarium-water-parameters': ('The test kit for these readings', '<h2 id="parameters">', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH. GH, KH and temperature need separate tests.'),
    ]),
    'tools/aquarium-cycle-tracker': ('The test kit for these readings', '<h2 id="fishless">', [
        ('api-test-kit', 'Tests ammonia, nitrite, nitrate and pH, the readings this tracker asks for.'),
    ]),
    'guides/goldfish-care/water-parameters': ('The test kit for these readings', '<section id="heater"', [
        ('api-test-kit', 'For freshwater ammonia, nitrite, nitrate and pH.'),
    ]),
    'guides/rainbow-fish-care/water-parameters': ('The test kit for these readings', '<h2 id="temperature">', [
        ('api-test-kit', 'For ammonia, nitrite, nitrate and pH. Rainbow fish want hard water, so add a GH/KH kit.'),
    ]),
    'calculators/guppy-tank-size': ('What a guppy tank needs', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('sponge-filter', 'Match it to your tank size. It needs an air pump and airline.'),
        ('heater', 'Choose one rated for your tank that can hold 76–78°F.'),
    ]),
    # Added 2026-12-17 from GSC: pages with clicks and a buying need but no box.
    'guides/oscar-fish-care/size-growth': ('A tank and filter for a grown oscar', '<h2 id="faq">', [
        ('tank-75', 'The table above puts one adult at 75 gallons, or 125 with tank mates. Check that the stand and floor can take the filled weight.'),
        ('canister-filter', 'Look for one rated for at least twice your tank volume. Oscars produce a lot of waste.'),
    ]),
    'guides/oscar-fish-care/not-eating': ('Test the water before changing food', '<h2 id="faq">', [
        ('api-test-kit', 'For ammonia, nitrite, nitrate and pH. Fix the water first: as the steps above say, appetite usually comes back once the cause is gone.'),
    ]),
    'guides/puffer-fish-care/not-eating': ('For testing and target-feeding', '<h2 id="hiding">', [
        ('api-test-kit', 'For freshwater puffers: ammonia, nitrite, nitrate and pH. Brackish species also need a hydrometer or refractometer for specific gravity.'),
        ('feeding-tweezers', 'For putting food in front of the fish, as described above. Choose long ones with blunt tips.'),
    ]),
    'guides/tang-fish-care/tank-size': ('Flow, skimming and a lid for a tang tank', '<h2 id="faq">', [
        ('powerhead', 'The setup above calls for 20 times the tank volume per hour or more. Add up the rated flow of all pumps.'),
        ('protein-skimmer', 'Choose one rated above your tank\'s volume.'),
        ('mesh-lid', 'Tangs jump when startled. Measure the tank and cover gaps around equipment.'),
    ]),
    'tools/koi-feeding-calculator': ('Food and a thermometer for feeding by temperature', '<h2 style="color:#fff;margin:26px 0 12px">Overfeeding, Oxygen and Water Quality', [
        ('pond-thermometer', 'Feeding goes by water temperature, so measure the pond, not the air.'),
        ('koi-wheat-germ', 'For roughly 50–59 °F, as in the season guide above.'),
        ('koi-food', 'Staple or growth food for warmer water. Buy a pellet size your koi can take and a bag you will use within the season.'),
    ]),
    # Added 2026-12-17 from 90 days of GSC food and treatment queries. No medicine links:
    # the treatment pages get the testing and water-change kit their day-0 steps call for.
    'guides/what-do-angelfish-eat': ('A staple food for angelfish', '<h2 id="feeding-angelfish-fry">', [
        ('angelfish-food', 'Choose a cichlid pellet or tropical flake with a named fish or shrimp protein near the start of the ingredients, and little dust.'),
    ]),
    'guides/puffer-fish-care/food': ('For target-feeding hard-shelled food', '<h2 id="snails">', [
        ('feeding-tweezers', 'Puffers rarely take pellets, so you will be feeding snails, clams and shrimp pieces as in the table above. Long tweezers with blunt tips keep your fingers away from the beak.'),
    ]),
    'guides/discus-fish-care/food': ('Pellets and a feeding cone for discus', '<h2 id="feeding-frequency-and-portions">', [
        ('discus-food', 'Look for a food made for discus with 45% or more crude protein. Mix it with bloodworms at first if your fish are reluctant.'),
        ('feeding-cone', 'Holds bloodworms in one place so less ends up in the gravel.'),
    ]),
    'guides/rainbow-fish-care/food': ('Food small enough for rainbowfish', '<h2 id="schedule">', [
        ('micro-pellets', 'Choose 0.5–1 mm pellets with about 40% protein or more. As the table explains, larger pellets get spat out and foul the water.'),
    ]),
    'guides/fin-rot-treatment': ('For the day-0 test and daily water changes', '<h2 id="antibiotics">', [
        ('api-test-kit', 'Day 0 starts with ammonia, nitrite and nitrate. Retest before each water change.'),
        ('water-conditioner', 'Treat every bucket of tap water before it goes in.'),
        ('quarantine-tank', 'A small separate tank for the fish if you have to start medicine.'),
    ]),
    'guides/cloudy-eye-treatment': ('For the day-0 test and daily water changes', '<h2 id="antibiotics">', [
        ('api-test-kit', 'Day 0 starts with ammonia, nitrite, nitrate and pH. Keep the pH steady from change to change.'),
        ('water-conditioner', 'Treat every bucket of tap water before it goes in.'),
        ('quarantine-tank', 'A small hospital tank, in case the eye gets worse and you have to start medicine.'),
    ]),
    'calculators/oscar-fish-tank-size': ('Filters strong enough for an oscar', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('canister-filter', 'Results may include small models. Look for one rated for at least twice your tank volume: 150 gallons or more for a 75-gallon tank.'),
    ]),
}


# Tank-size pages: the box closes the equipment section, and every size repeats that section's
# figures. No tanks for 100 and 125 gallons: those are mostly sold by local stores.
EQUIPMENT_END = '</section>\n<section class="ts-card" id="water">'
PAGES.update({
    'tank-sizes/5-gallon-fish-tank': ('Equipment sized for a 5 gallon tank', EQUIPMENT_END, [
        ('tank-5', 'About 60 lb once it is running, so a solid, level desk or dresser will hold it.'),
        ('sponge-filter', 'Gentle and shrimp-safe. Needs a small air pump; aim for about 20–30 GPH.'),
        ('heater-25', 'Enough for a betta in most rooms. Skip larger heaters and fixed “preset” ones.'),
    ]),
    'tank-sizes/10-gallon-fish-tank': ('Equipment sized for a 10 gallon tank', EQUIPMENT_END, [
        ('kit-10', 'Check the filter and heater in the box against the sizes above.'),
        ('hob-filter-10', 'About 40–60 GPH. Add a pre-filter sponge to the intake for shrimp and fry.'),
        ('heater-50', 'One adjustable 50 W heater covers almost every home.'),
    ]),
    'tank-sizes/20-gallon-fish-tank': ('Equipment sized for a 20 gallon tank', EQUIPMENT_END, [
        ('tank-kit', 'Check whether it is a 20 high or a 20 long: the light and stand differ.'),
        ('hob-filter-20', 'About 80–120 GPH of rated flow. Go toward the top for goldfish or livebearers.'),
        ('heater-100', 'One covers most homes. Check it with a separate thermometer.'),
    ]),
    'tank-sizes/29-gallon-fish-tank': ('Equipment sized for a 29 gallon tank', EQUIPMENT_END, [
        ('tank-29', 'Same 30 × 12 inch footprint as a 20 long, but 18 inches tall.'),
        ('hob-filter-30', 'About 120–180 GPH of rated flow. Go toward the top for goldfish or cichlids.'),
        ('heater-150', 'One suits most homes. A goldfish tank needs none.'),
        ('stand-30x12', 'About 320 lb running: use a purpose-built stand, not household furniture.'),
    ]),
    'tank-sizes/40-gallon-fish-tank': ('Equipment sized for a 40 breeder', EQUIPMENT_END, [
        ('tank-40-breeder', 'Look for the 36 × 18 inch footprint.'),
        ('canister-filter', 'About 160–240 GPH of rated flow. Go to the top for goldfish and cichlids.'),
        ('heater-200', 'One 200 W heater suits most homes. Goldfish tanks need none.'),
        ('stand-36x18', 'A 36 × 12 stand leaves the edges of a breeder unsupported.'),
    ]),
    'tank-sizes/50-gallon-fish-tank': ('Equipment sized for a 50 gallon tank', EQUIPMENT_END, [
        ('tank-50', 'Check the footprint first: 50s come in 36-inch and 48-inch lengths.'),
        ('canister-filter', 'Look for about 300–400 GPH on the box to get a true 200–300 GPH.'),
        ('heater-150', 'Enough in a 70°F room. A cool room or 84°F water may need 250 W.'),
    ]),
    'tank-sizes/55-gallon-fish-tank': ('Equipment sized for a 55 gallon tank', EQUIPMENT_END, [
        ('tank-55', 'The standard 4-foot size. Plan the stand and the floor before you buy.'),
        ('canister-filter', 'About 220–330 GPH. Go toward the top for rainbowfish, mbuna or livebearers.'),
        ('heater-150', 'Two at opposite ends heat more evenly, and one is a backup.'),
        ('stand-55', 'About 600 lb running: the stand must be built for a 55 and sit level.'),
    ]),
    'tanks/75-gallon-fish-tank': ('Equipment sized for a 75 gallon tank', EQUIPMENT_END, [
        ('tank-75', 'Plan the stand and the floor before you buy.'),
        ('canister-filter', 'One rated for 150+ gallons, or two medium ones: about 300–450 GPH in all.'),
        ('heater-150', 'Most keepers fit two, at opposite ends. Guard them in oscar or cichlid tanks.'),
        ('stand-75', 'Look for 48 × 18 inches. A 55 stand is 5 inches too shallow.'),
    ]),
    'tank-sizes/100-gallon-fish-tank': ('Equipment sized for a 100 gallon tank', EQUIPMENT_END, [
        ('canister-filter', 'Two mid-size canisters let you clean one at a time. Ignore “up to 100 gallons” labels.'),
        ('heater-250', 'Two, at opposite ends, cover warm discus water or a cool room.'),
        ('thermometer', 'A digital one at each end shows whether the heaters agree.'),
    ]),
    'tanks/125-gallon-fish-tank': ('Equipment sized for a 125 gallon tank', EQUIPMENT_END, [
        ('canister-filter', 'Two at opposite ends, about 500–750 GPH in all. Go toward the top for oscars.'),
        ('heater-200', 'Usually two, at opposite ends. Discus at 84°F or a cold room need more.'),
        ('heater-controller', 'Protects against a heater that sticks on, the bigger risk at this size.'),
    ]),
    'tanks': ('Shop by tank size', '<div><section><h2>Weight Considerations and Floor Support</h2>', [
        ('kit-10', 'A small first tank. Check the filter and heater that come in the box.'),
        ('tank-kit', 'More room for a community than a 10, and steadier water.'),
        ('tank-55', 'A 4-foot tank. It weighs about 600 lb running.'),
        ('stand', 'Match the stand to the exact footprint of the tank.'),
    ]),
})


# Species care guides, second batch (2026-12-18). Each note repeats its own page.
PAGES.update({
    'guides/discus-fish-care/requirements': ('For testing and steady heat', '<h2 id="water-changes-frequency-and-method">', [
        ('api-test-kit', 'A liquid kit. Strips are not accurate enough for the tight limits discus need.'),
        ('heater', 'Submersible, with a thermostat. Over 55 gallons, use two set to the same temperature.'),
        ('thermometer', 'Check the water with it. Do not rely on the heater dial.'),
    ]),
    'guides/discus-fish-care/tank-size': ('A tank and filters for a discus group', '<h2 id="use-the-tank-size-calculator">', [
        ('tank-75', 'Easier to keep stable than a 55 for a group of six.'),
        ('canister-filter', 'For a 75 gallon tank, at least 150–225 GPH.'),
        ('sponge-filter', 'Backup filtration and surface movement in warm water.'),
    ]),
    'guides/goldfish-care/feeding': ('A staple food for goldfish', '</section><section id="avoid">', [
        ('goldfish-food', 'Choose a complete food made for goldfish, in a size your fish can swallow.'),
    ]),
    'guides/goldfish-care/tank-setup': ('For a first goldfish tank', '<h2>Maintain without resetting the filter</h2>', [
        ('tank-40', 'For a first fancy goldfish, 30–40 gallons is a starting point. Choose a long one.'),
        ('filter', 'Protect the intake, and cycle the filter before adding fish where you can.'),
        ('water-conditioner', 'Check that it treats both chlorine and chloramine.'),
    ]),
    'guides/goldfish-care/pond': ('For summer oxygen and winter ice', '</section><section id="movement">', [
        ('pond-thermometer', 'Lets you follow the water through heat waves and cold spells.'),
        ('pond-aerator', 'Adds oxygen. Levels matter most at dawn and during heat waves.'),
        ('pond-deicer', 'Keeps a gap in the ice for gas exchange. It does not heat the pond.'),
    ]),
    'guides/grouper-fish-care/tank-size': ('Filtration and feeding for a grouper tank', '<h2 id="faq">', [
        ('protein-skimmer', 'Look for one rated at twice the tank volume.'),
        ('filter-socks', 'Changed twice a week, so a spare set helps.'),
        ('feeding-tongs', 'Keeps your hand away from a large predator at feeding time.'),
    ]),
    'guides/grouper-fish-care/water-parameters': ('Equipment that holds these numbers', '<h2 id="freshwater">', [
        ('protein-skimmer', 'Rated for twice the tank volume. The most important piece for a grouper.'),
        ('filter-socks', 'Change them twice a week, especially the day after a feed.'),
        ('auto-top-off', 'Replaces evaporated water so salinity does not climb.'),
    ]),
    'guides/koi-fish-care/feeding': ('Koi food by season, and a thermometer', '<h2 id="how-often">', [
        ('koi-food', 'For summer, 32–40% protein. Use 3 mm pellets under 6 inches, 5–7 mm for adults.'),
        ('koi-wheat-germ', 'For spring and autumn, when the water is between 50 and 60°F.'),
        ('pond-thermometer', 'Read it at mid-depth. Stop feeding below 50°F.'),
    ]),
    'guides/koi-fish-care/pond-setup': ('Pump, air and UV for a koi pond', '<h2 id="winter-predators">', [
        ('pond-pump', 'Size it after head loss: a 2,000-gallon pond needs 1,000–2,000 GPH.'),
        ('pond-aerator', 'Runs all year, day and night. Add a second air stone before a heat wave.'),
        ('pond-uv', 'About 10 watts per 1,000 gallons for green water. It does not replace a filter.'),
    ]),
    'guides/koi-fish-care/water-parameters': ('For the weekly pond test', '<h2 id="faq">', [
        ('pond-test-kit', 'Covers ammonia, nitrite and pH in most kits. Check whether KH is included.'),
        ('pond-conditioner', 'Treat all top-up water. Chloramine does not gas off on standing.'),
        ('pond-thermometer', 'Koi are comfortable at 59–77°F.'),
    ]),
    'guides/oscar-fish-care/tank-size': ('A tank, filter and lid for one oscar', '<h2 id="mistakes">', [
        ('tank-75', 'The working minimum for one adult. Look for a 48 × 18 inch footprint.'),
        ('canister-filter', 'Aim for 450–600 GPH of real flow in a 75 gallon tank.'),
        ('lid', 'A tight, weighted one. Oscars jump.'),
    ]),
    'guides/parrot-fish-care/tank-size': ('A tank, filter and lid for blood parrots', '<h2 id="cycling">', [
        ('tank-55', 'Room for a pair. One fish needs at least 30 gallons.'),
        ('canister-filter', 'About 350 GPH on the box for a 55 gallon tank. Baffle the outflow.'),
        ('lid', 'Startled cichlids jump.'),
    ]),
    'guides/puffer-fish-care/tank-size': ('For a pea puffer tank', '<h2 id="mistakes">', [
        ('tank-20-long', 'Holds a calmer group of pea puffers than a 20 tall.'),
        ('sponge-filter', 'Gentle flow for small tanks. Larger puffers need a canister or a sump.'),
        ('lid', 'Always. Puffers follow food to the surface and startle easily.'),
    ]),
    'guides/puffer-fish-care/water-parameters': ('For mixing and measuring brackish water', '<h2 id="cycling">', [
        ('refractometer', 'Measures specific gravity, so you can raise it by 0.002 a week at most.'),
        ('marine-salt', 'For brackish species only. Aquarium salt and table salt will not do.'),
        ('heater-guard', 'A puffer resting on a hot heater burns, and large ones can crack the glass.'),
    ]),
    'guides/rainbow-fish-care/tank-size': ('A tank, flow and lid for a rainbowfish school', '<h2 id="planted">', [
        ('tank-55', 'Fits 8–10 boesemani or turquoise rainbowfish.'),
        ('powerhead', 'A small one, for tanks of 4 feet or more. Rainbowfish play in the flow.'),
        ('lid', 'A tight one. Rainbowfish jump, especially at dawn.'),
    ]),
    'guides/snakehead-fish-care/tank-size': ('A filter and lid for a snakehead tank', '<h2 id="mistakes">', [
        ('canister-filter', 'The hoses seal cleanly through a lid. Guard the intake.'),
        ('lid', 'Solid, not mesh, and weighted or latched. Leave 2–4 inches of air under it.'),
    ]),
    'guides/snakehead-fish-care/water-parameters': ('For weekly tests and the winter cooldown', '<h2 id="cycling">', [
        ('api-test-kit', 'Test ammonia, nitrite and nitrate weekly with a liquid kit.'),
        ('thermometer', 'Shows whether the winter cooldown stays within 2–3°F a day.'),
        ('water-conditioner', 'Dechlorinate everything, including top-off water.'),
    ]),
    'guides/tang-fish-care/food': ('Nori, clips and pellets for tangs', '<h2 id="not-eating">', [
        ('nori', 'Half a sheet a day. Plain supermarket sushi nori is the same seaweed, if unseasoned.'),
        ('seaweed-clip', 'Holds the sheet in place while the fish graze.'),
        ('herbivore-pellets', 'Small sinking or slow-sinking ones. Soak them first.'),
    ]),
    'guides/tang-fish-care/water-parameters': ('Equipment that keeps a tang tank steady', '<h2 id="faq">', [
        ('auto-top-off', 'Use it with RO/DI water so salinity does not creep up.'),
        ('heater-controller', 'Runs two heaters at a set 77°F. Look for one with an alarm.'),
        ('refractometer', 'Aim for 1.025 specific gravity.'),
    ]),
    'guides/telescope-goldfish-care/feeding': ('Food a telescope can find', '</section><section id="station">', [
        ('goldfish-food', 'Small enough to swallow whole, with fish or krill near the top of the ingredients.'),
        ('goldfish-gel', 'Soft and easy to place in a dish. Choose a complete recipe.'),
    ]),
    'guides/telescope-goldfish-care/tank-size': ('From the equipment checklist', '</section><section id="faq">', [
        ('api-test-kit', 'A liquid kit for ammonia, nitrite, nitrate and pH.'),
        ('tank-40', 'Enough for a compatible pair. One telescope needs around 30 gallons.'),
        ('intake-sponge', 'Stops a slow fish or loose fins being pulled against the filter.'),
    ]),
    'guides/telescope-goldfish-care/water-parameters': ('For checking these readings', '</section><section id="response">', [
        ('api-test-kit', 'Covers ammonia, nitrite, nitrate and pH.'),
        ('thermometer', 'Check it in the day and overnight before deciding on a heater.'),
    ]),
    'guides/angelfish-care': ('A tank, heater and staple food for angelfish', '<h2 id="growth-development">', [
        ('tank-55', 'For a group of four to six. Check that it is about 20 inches tall.'),
        ('heater', 'Keep the water at 76–84°F, and check it with a separate thermometer.'),
        ('angelfish-food', 'A quality cichlid pellet or flake as the everyday staple.'),
    ]),
    'guides/goldfish-care': ('A test kit and staple food for goldfish', '<h2 id="types-of-goldfish-fancy-breeds-and-varieties">', [
        ('api-test-kit', 'Ammonia and nitrite should be undetectable.'),
        ('goldfish-food', 'A complete food made for goldfish. Sinking pellets help slow feeders.'),
    ]),
    'guides/koi-fish-care': ('Filter, air and food for a koi pond', '<h2 id="water-quality">', [
        ('pond-filter', 'Buy one rated for at least twice your pond volume.'),
        ('pond-aerator', 'Extra oxygen for warm weather and heavily stocked ponds.'),
        ('koi-food', 'The main food in warm water. Do not feed below 50°F.'),
    ]),
    'guides/molly-fish-care': ('Staple food and a heater for mollies', '</section>\n<section id="types">', [
        ('spirulina-flakes', 'Look for algae or spirulina in the ingredients.'),
        ('heater', 'An adjustable one sized for the tank. Check it with a separate thermometer.'),
    ]),
    'guides/oscar-fish-care': ('A tank, filter and food for an oscar', '<h2 id="price">', [
        ('tank-75', 'The working minimum for one adult. A pair needs 125 gallons.'),
        ('canister-filter', 'Aim for 6–8 times the tank volume per hour.'),
        ('oscar-food', 'Quality cichlid pellets as the staple. Avoid feeder fish.'),
    ]),
})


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
            url = f'https://www.amazon.com/dp/{PRODUCTS[key]}?' + urlencode({'tag': tag_for(page)})
            action, aria = 'Check price on Amazon', f'Check the price of {label} on Amazon'
        else:
            url = 'https://www.amazon.com/s?' + urlencode({'k': query, 'tag': tag_for(page)})
            action, aria = 'See options on Amazon', f'See {label} on Amazon'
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
    # Impact link. A 4th value on a page's entry is a Chewy search; the link then deep-links
    # to those results (?u=, format checked 2026-12-04). Without it the link opens Chewy's home page.
    'chewy': ('Chewy', 'https://chewy.sjv.io/Pz7KjN', 'See them at Chewy'),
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
        ('chewy', 'Aquarium filters at Chewy',
         "Filters to compare at a second store. Heaters and water conditioner are one search away.", 'aquarium filter'),
    ]),
    'guides/betta-fish-care': ('Also at Chewy', '<h2 id="small-tank">', [
        ('chewy', 'Betta tanks at Chewy',
         "Skip anything under 5 gallons, and check for a lid, a filter and room for a heater.", 'betta fish tank 5 gallon'),
    ]),
    'guides/betta-fish-care/tank-setup': ('Also at Chewy', '<h2 id="cycling">', [
        ('chewy', 'Sponge filters at Chewy',
         "Gentle filters for a betta. Add an adjustable heater and a lid.", 'aquarium sponge filter'),
    ]),
    'guides/betta-fish-care/feeding': ('Also at Chewy', '<h2 id="frozen-live">', [
        ('chewy', 'Betta food at Chewy',
         "Look for fish or insect protein first on the label.", 'betta fish food pellets'),
    ]),
    'guides/betta-fish-care/temperature': ('Also at Chewy', '<h2 id="parameters">', [
        ('chewy', 'Aquarium heaters at Chewy',
         "Pick an adjustable one sized for your tank, and check it with a thermometer.", 'adjustable aquarium heater'),
    ]),
    'tools/betta-fish-water-parameters': ('Also at Chewy', '  </div>\n</section>\n\n<!-- ── How It Works ── -->', [
        ('chewy', 'Test kits at Chewy',
         "Liquid kits for ammonia, nitrite, nitrate and pH.", 'freshwater master test kit'),
    ]),
    'tools/water-change-schedule': ('Also at Chewy', '<h2 id="related">', [
        ('chewy', 'Gravel vacuums at Chewy',
         "Gravel vacuums sized by tank. Water conditioner is one search away.", 'aquarium gravel vacuum'),
    ]),
    'guides/oscar-fish-care/food': ('Also at Chewy', '<h2 id="how-often">', [
        ('chewy', 'Oscar food at Chewy',
         "Sinking pellets sized for a large cichlid.", 'large cichlid pellets'),
    ]),
    'guides/parrot-fish-care/food': ('Also at Chewy', '<h2 id="color">', [
        ('chewy', 'Blood parrot food at Chewy',
         "Choose small sinking pellets a parrot's mouth can take.", 'blood parrot cichlid food'),
    ]),
    'guides/snakehead-fish-care/feeding': ('Also at Chewy', '<h2 id="not-eating">', [
        ('chewy', 'Carnivore pellets at Chewy',
         "Sinking pellets for predatory fish. Check the pellet size against your fish's mouth.", 'carnivore fish food pellets'),
    ]),
    'guides/guppy-fish-care': ('Also at Chewy', '<section class="card" id="feeding">', [
        ('chewy', 'Guppy food at Chewy',
         "Small flakes or micro pellets for tropical fish.", 'guppy fish food'),
    ]),
    'guides/zebra-danio-fish-care': ('Also at Chewy', '<section id="zebra-danio-pages">', [
        ('chewy', 'Aquarium lids at Chewy',
         "Measure the tank first and cover every gap.", 'aquarium lid'),
    ]),
    'guides/how-to-choose-an-aquarium': ('Also at Chewy', '<h2 id="buy-checklist">', [
        ('chewy', 'Aquarium kits at Chewy',
         "Check which filter is included; most kits still need a heater.", '20 gallon aquarium kit'),
    ]),
    'calculators/guppy-tank-size': ('Also at Chewy', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('chewy', 'Sponge filters at Chewy',
         "Sponge filters for a guppy tank. Add an adjustable heater.", 'aquarium sponge filter'),
    ]),
    'calculators/oscar-fish-tank-size': ('Also at Chewy', '  </div>\n\n  <!-- SPECS SIDEBAR -->', [
        ('chewy', 'Canister filters at Chewy',
         "Look for one rated well above your tank size.", 'aquarium canister filter'),
    ]),
}


def render_partner_box(page, heading, links):
    if not links:
        return ''
    names = sorted({PARTNERS[link[0]][0] for link in links})
    items = []
    for key, label, note, *query in links:
        store, url, action = PARTNERS[key]
        if query:
            if key != 'chewy':
                sys.exit(f'{page}: only Chewy links take a search')
            url += '?u=' + quote('https://www.chewy.com/s?' + urlencode({'query': query[0]}), safe='')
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
