#!/usr/bin/env python3
"""Builds assets/fish-shop.js: Imperial Tropicals links on high-traffic pages.

  python3 data-pipeline/fish_shop/build.py <store-list.csv>

The CSV is the list the store sends us (Product name, Product URL, Availability).
Only products marked "In stock" are used. A fish whose listed products are all
sold out gets no box, so re-run this whenever a new list arrives.
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parents[1] / 'assets' / 'fish-shop.js'

# Site slug (as used in /compatibility/ and /fish-health/ URLs) -> name, store handles
# in order of preference. Matched by hand on the scientific name.
FISH = {
    'guppy': ('Guppies', 'assorted-fancy-guppy red-dragon-mosaic-guppy tequila-sunrise-guppy-poecilia-reticulata'),
    'molly': ('Mollies', 'black-molly creamsicle-dalmatian-molly-poecilia-sphenops dalmatian-molly'),
    'platy': ('Platies', 'assorted-platy-xiphophorus-maculatus red-wag-platy red-calico-platy'),
    'swordtail': ('Swordtails', 'mixed-swordtail green-swordtail neon-swordtail'),
    'angelfish': ('Angelfish', 'silver-angelfish-pterophyllum-scalare marble-angelfish koi-veil-tail-angelfish'),
    'oscar': ('Oscars', 'tiger-oscar-astronotus-ocellatus albino-red-tiger-oscar-astronotus-ocellatus red-velvet-oscar-astronotus-ocellatus'),
    'discus': ('Discus', 'red-eye-discus-symphysodon-tarzoo red-turquoise-discus-symphysodon-aequifasciata'),
    'honey-gourami': ('Honey gouramis', 'honey-gourami-trichogaster-chuna'),
    'bristlenose-pleco': ('Bristlenose plecos', 'albino-bushy-nose longfin-chocolate-pleco green-dragon-bushynose-ancistrus-sp'),
    'neon-tetra': ('Neon tetras', 'neon-tetra-paracheirodon-innesi'),
    'congo-tetra': ('Congo tetras', 'congo-tetra-phenacogrammus-interruptus'),
    'ember-tetra': ('Ember tetras', 'ember-tetra-hyphessobrycon-amandae'),
    'black-neon-tetra': ('Black neon tetras', 'black-neon-tetra-hyphessobrycon-herbertaxelrodi'),
    'glowlight-tetra': ('Glowlight tetras', 'glo-light-tetra albino-glowlight-tetra-hemigrammus-erythrozonus'),
    'serpae-tetra': ('Serpae tetras', 'red-fin-serpae-tetra-hyphessobrycon-eques longfin-serpae-tetra-hyphessobrycon-eques'),
    'black-skirt-tetra': ('Black skirt tetras', 'black-skirt-tetra-gymnocorymbus-ternetzi'),
    'black-phantom-tetra': ('Black phantom tetras', 'black-phantom-tetra'),
    'lemon-tetra': ('Lemon tetras', 'lemon-tetra'),
    'red-eye-tetra': ('Red eye tetras', 'red-eye-tetra'),
    'x-ray-tetra': ('X-ray tetras', 'pristella-tetra-pristella-maxillaris'),
    'columbian-tetra': ('Colombian tetras', 'red-and-blue-colombian-tetra-hyphessobrycon-columbianus'),
    'harlequin-rasbora': ('Harlequin rasboras', 'rasbora-heteromorpha'),
    'white-cloud-mountain-minnow': ('White cloud minnows', 'gold-white-cloud-mountain-minnow'),
    'cherry-barb': ('Cherry barbs', 'cherry-barb long-fin-cherry-barb-puntius-titteya albino-cherry-barb-puntius-titteya'),
    'tiger-barb': ('Tiger barbs', 'tiger-barb albino-tiger-barbs'),
    'rosy-barb': ('Rosy barbs', 'rosy-barb-pethia-conchonius rosy-barb'),
    'denison-barb': ('Denison barbs', 'roseline-shark-tank-raised'),
    'corydoras': ('Corydoras', 'panda-cory-corydoras-panda bronze-cory-corydoras-aeneus gold-laser-cory-corydoras-sp-cw010'),
    'bronze-cory': ('Bronze corys', 'bronze-cory-corydoras-aeneus'),
    'panda-cory': ('Panda corys', 'panda-cory-corydoras-panda'),
    'peacock-cichlid': ('Peacock cichlids', 'eureka-peacock-aulonocara-sp ob-peacock-aulonocara dragon-blood-peacock-aulonocara-sp'),
    'electric-yellow-cichlid': ('Yellow labs', 'yellow-labs'),
    'frontosa-cichlid': ('Frontosas', 'kigoma-7-stripe-frontosa-cyphotilapia-frontosa six-stripe-frontosa-cyphotilapia-frontosa-burundi-lake-tanganyika'),
    'severum-cichlid': ('Severums', 'gold-severum-heros-efasciatus green-severum'),
    'german-blue-ram': ('Ram cichlids', 'electric-blue-ram-mikrogeophagus-ramirezi gold-ram-mikrogeophagus-ramirezi'),
    'green-terror-cichlid': ('Green terrors', 'green-terror-andinoacara-rivulatus'),
    'neon-rainbowfish': ('Neon dwarf rainbowfish', 'neon-dwarf-rainbowfish-1'),
    'bosemans-rainbowfish': ('Boesemani rainbowfish', 'boesemani-rainbowfish-melanotaenia-boesemani'),
    'threadfin-rainbowfish': ('Threadfin rainbowfish', 'threadfin-rainbowfish-iriatherina-werneri'),
    'rainbowfish': ('Rainbowfish', 'boesemani-rainbowfish-melanotaenia-boesemani turquoise-rainbowfish neon-dwarf-rainbowfish-1'),
    'clown-loach': ('Clown loaches', 'clown-loach'),
    'yoyo-loach': ('Yoyo loaches', 'yo-yo-loach-botia-lohachata'),
    'senegal-bichir': ('Senegal bichirs', 'senegal-bichir-polypterus-senegalus'),
    'pictus-catfish': ('Pictus catfish', 'pictus-catfish-pimelodus-pictus'),
    'silver-dollar': ('Silver dollars', 'silver-dollar-metynnis-hypsauchen'),
}

# Guides and calculators: path prefix -> fish. Pages about sick fish are skipped in the script.
PAGES = {
    '/calculators/guppy-tank-size/': 'guppy',
    '/calculators/molly-fish-tank-size/': 'molly',
    '/calculators/angelfish-tank-size/': 'angelfish',
    '/calculators/oscar-fish-tank-size/': 'oscar',
    '/calculators/swordtail-fish-tank-size/': 'swordtail',
    '/calculators/discus-fish-tank-size/': 'discus',
    '/guides/rainbow-fish-care/boesemani/': 'bosemans-rainbowfish',
    '/guides/rainbow-fish-care/': 'rainbowfish',
    '/guides/oscar-fish-care/': 'oscar',
    '/guides/swordtail-fish-care-and-breeding/': 'swordtail',
    '/guides/molly-fish-care/': 'molly',
    '/guides/guppy-fish-care/': 'guppy',
    '/guides/angelfish-care/': 'angelfish',
    '/guides/discus-fish-care/': 'discus',
}


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8-sig')))
    store = {r['Product URL'].rsplit('/', 1)[1]: r for r in rows}
    fish, sold_out = {}, []
    for slug, (name, handles) in FISH.items():
        unknown = [h for h in handles.split() if h not in store]
        if unknown:
            print('not in the list:', slug, unknown)
        items = [[store[h]['Product name'].split(' (')[0].replace('Hoplisoma', 'Corydoras'), h]
                 for h in handles.split() if h in store and store[h]['Availability'] == 'In stock']
        if items:
            fish[slug] = {'n': name, 'p': items[:3]}
        else:
            sold_out.append(slug)
    template = (HERE / 'fish-shop.template.js').read_text()
    OUT.write_text(template.replace('/*FISH*/{}', json.dumps(fish, separators=(',', ':')))
                   .replace('/*PAGES*/{}', json.dumps(PAGES, separators=(',', ':'))))
    print(len(fish), 'fish,', sum(len(f['p']) for f in fish.values()), 'products; sold out:', sold_out)


if __name__ == '__main__':
    main()
