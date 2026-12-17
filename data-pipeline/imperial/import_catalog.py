#!/usr/bin/env python3
"""Turn an Imperial Tropicals catalog CSV into catalog.json.

  import_catalog.py <csv>

The CSV has: Product name, Category, Product URL, Availability, Checked on.
Every URL must be a product page (Mike's rule: link product pages only).
Re-importing keeps nothing from the old catalog.json: the CSV is the source.
check_stock.py refreshes "available" and "checked" afterwards.
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCT_URL = re.compile(r'^https://imperialtropicals\.com/products/([a-z0-9-]+)$')


def main(path):
    products = {}
    with open(path, encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            url = row['Product URL'].strip()
            m = PRODUCT_URL.match(url)
            if not m:
                sys.exit(f'not a product page: {url}')
            handle = m.group(1)
            if handle in products:
                sys.exit(f'duplicate handle: {handle}')
            avail = row['Availability'].strip()
            if avail not in ('In stock', 'Sold out'):
                sys.exit(f'unknown availability {avail!r} for {handle}')
            products[handle] = {
                'name': row['Product name'].strip(),
                'category': row['Category'].strip(),
                'available': avail == 'In stock',
                'checked': row['Checked on'].strip(),
            }
    out = HERE / 'catalog.json'
    out.write_text(json.dumps(dict(sorted(products.items())), ensure_ascii=False, indent=1) + '\n')
    n_in = sum(p['available'] for p in products.values())
    print(f'{len(products)} products, {n_in} in stock -> {out.name}')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
