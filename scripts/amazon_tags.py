#!/usr/bin/env python3
"""Put the right Amazon tracking ID on every page's Amazon links.

  scripts/amazon_tags.py fix     rewrite tag=... on Amazon links in every index.html
  scripts/amazon_tags.py check   fail if any page has the wrong tag

The ID for each page comes from tag_for() in data-pipeline/shop_links/build.py.
Only amazon.com links with a fishcareai tag are touched. Pages without Amazon links
are left alone, and so is assets/app-cta.js (fish-health test kit, fishcareai-20).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data-pipeline' / 'shop_links'))
from build import tag_for  # noqa: E402

LINK = re.compile(r'(https://www\.amazon\.com/[^"\'\s<>]*?[?&](?:amp;)?tag=)(fishcareai[\w-]*)')
SKIP = {'node_modules', '.git'}


def main():
    command = sys.argv[1] if len(sys.argv) == 2 else ''
    if command not in ('fix', 'check'):
        sys.exit(__doc__)
    wrong, links = [], 0
    for path in sorted(ROOT.rglob('index.html')):
        if SKIP & set(path.parts):
            continue
        page = path.parent.relative_to(ROOT).as_posix()
        old = path.read_bytes().decode('utf-8')
        if 'tag=fishcareai' not in old:
            continue
        tag = tag_for(page)
        links += len(LINK.findall(old))
        new = LINK.sub(lambda m: m.group(1) + tag, old)
        if new != old:
            wrong.append(page)
            if command == 'fix':
                path.write_bytes(new.encode('utf-8'))
    if command == 'check' and wrong:
        sys.exit('wrong Amazon tag, run fix: ' + ', '.join(wrong))
    print(f'{command} ok: {links} Amazon links, {len(wrong)} pages {"changed" if command == "fix" else "to fix"}')


if __name__ == '__main__':
    main()
