#!/usr/bin/env python3
"""Imperial Tropicals stock check and link picks.

  check_stock.py validate        offline: handles in catalog, pages live (no 301/410)
  check_stock.py fetch [--all]   refresh stock from imperialtropicals.com (handles in
                                 species.json; --all = whole catalog), then write picks
  check_stock.py picks           write picks.json from catalog.json without fetching

Stock comes from Shopify's public /products.json (250 products a request; a
product is in stock when any size is). Per-product requests get 429s, so don't.
A handle missing from the store list is marked "gone" and never picked;
replace it in species.json.

picks.json is what the partner boxes will render: page -> products in stock, at
most the group's "max", in species.json order. A page with no stock gets [] and
its box disappears. Links are product pages only (Mike's rule); the affiliate
parameter is added at render time, once Affiliatly approves the account.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CATALOG = HERE / 'catalog.json'
SPECIES = HERE / 'species.json'
PICKS = HERE / 'picks.json'
BASE = 'https://imperialtropicals.com/products/'
UA = 'fishcareai-stock-check/1.0'


def load(p):
    return json.loads(p.read_text())


def save(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')


def redirected(page, nginx):
    pat = re.compile(r'location\s+=\s+/' + re.escape(page) + r'/?\s*\{\s*return\s+(301|302|404|410)')
    return pat.search(nginx)


def validate():
    cat, sp = load(CATALOG), load(SPECIES)
    nginx = (ROOT / 'nginx.conf').read_text()
    errors = []
    for g, spec in sp['groups'].items():
        for h in spec['products']:
            if h not in cat:
                errors.append(f'group {g}: handle not in catalog: {h}')
        if len(spec['products']) != len(set(spec['products'])):
            errors.append(f'group {g}: duplicate handle')
    for page, g in sp['pages'].items():
        if g not in sp['groups']:
            errors.append(f'{page}: unknown group {g}')
        if not (ROOT / page / 'index.html').is_file():
            errors.append(f'{page}: no index.html')
        if redirected(page, nginx):
            errors.append(f'{page}: redirected or removed in nginx.conf')
        if page.startswith(('fish-health', 'compatibility')):
            errors.append(f'{page}: batch 1 is species guides only')
    for e in errors:
        print('ERROR', e)
    print(f'validate: {len(sp["pages"])} pages, {len(sp["groups"])} groups, {len(errors)} errors')
    return not errors


def get_json(url, tries=4):
    """GET with backoff: Shopify answers 429 when asked too often."""
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == tries - 1:
                raise
            wait = int(e.headers.get('Retry-After') or 0) or 30 * (attempt + 1)
            print(f'  429, waiting {wait}s')
            time.sleep(wait)


def fetch_all_products():
    """Whole store from /products.json, 250 a page: a few requests instead of one per fish."""
    stock = {}
    page = 1
    while True:
        data = get_json(f'https://imperialtropicals.com/products.json?limit=250&page={page}')
        items = data.get('products', [])
        for it in items:
            stock[it['handle']] = any(v.get('available') for v in it.get('variants', []))
        if len(items) < 250:
            return stock
        page += 1
        time.sleep(3)


def fetch(all_handles):
    cat, sp = load(CATALOG), load(SPECIES)
    handles = sorted(cat) if all_handles else sorted({h for g in sp['groups'].values() for h in g['products']})
    stock = fetch_all_products()
    if len(stock) < 100:
        sys.exit(f'store list looks wrong ({len(stock)} products); nothing changed')
    today = date.today().isoformat()
    changed = []
    for h in handles:
        p = cat[h]
        if h not in stock:
            if not p.get('gone'):
                changed.append(f'{h}: gone (not in the store list)')
            p['gone'] = True
            p['available'] = False
        else:
            p.pop('gone', None)
            if p['available'] != stock[h]:
                changed.append(f'{h}: {"back in stock" if stock[h] else "sold out"}')
            p['available'] = stock[h]
        p['checked'] = today
    save(CATALOG, cat)
    new = sorted(set(stock) - set(cat))
    print(f'fetch: store has {len(stock)} products; {len(handles)} of ours checked, {len(changed)} changed; '
          f'{len(new)} store products not in catalog.json')
    for c in changed:
        print('  ', c)


def picks():
    cat, sp = load(CATALOG), load(SPECIES)
    out = {}
    for page, g in sorted(sp['pages'].items()):
        spec = sp['groups'][g]
        chosen = [h for h in spec['products'] if cat[h]['available'] and not cat[h].get('gone')][:spec['max']]
        out[page] = [{'handle': h, 'name': cat[h]['name'], 'url': BASE + h} for h in chosen]
    save(PICKS, out)
    empty = [p for p, v in out.items() if not v]
    print(f'picks: {len(out)} pages, {sum(len(v) for v in out.values())} links, {len(empty)} pages with no stock')
    for p in empty:
        print('   no stock:', p)


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['validate']:
        sys.exit(0 if validate() else 1)
    elif args and args[0] == 'fetch' and args[1:] in ([], ['--all']):
        if not validate():
            sys.exit(1)
        fetch('--all' in args)
        picks()
    elif args == ['picks']:
        picks()
    else:
        sys.exit(__doc__)
