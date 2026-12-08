#!/usr/bin/env python3
"""Inline links from guides to the tank size pages (idempotent).

    python3 scripts/add_tank_size_inline_links.py [--dry-run] [--report]

For each indexable guide under /guides/, the first plain-text mention of a
standard size ("55 gallon", "75-gallon tank", "20 gallons") in a paragraph,
list item or table cell becomes a link to that size page, as long as the guide
mentions that size at least MIN_MENTIONS times and does not already link it.
At most MAX_PER_PAGE added sizes per guide, most-mentioned first. Mentions such as
"per 10 gallons", "add 10 gallons", "5 gallon bucket", "20-gallon holding
tank", "10-gallons-per-inch" or the end of a range ("20-29 gallon") are skipped. Added links carry class="sizelink"; rerunning adds nothing new.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'data-pipeline', 'tank_sizes'))
from template import ALL_SIZES, size_url  # noqa: E402
from add_compat_uplinks import live  # noqa: E402

MIN_MENTIONS = 2
MAX_PER_PAGE = 3
SKIP = {'guides'}  # the /guides/ index lists, it doesn't discuss sizes
MENTION = re.compile(r'(?<![\d.,–\-/])\b(\d{1,3})([ -])gallons?\b(?:[ -](?:tank|aquarium)s?\b)?', re.I)
BAD_BEFORE = re.compile(r'\b(per|every|each|to|or|and|x|another|extra|add|adds|add at least|plus)\s+$|([–—\-]|&ndash;|&mdash;|&#8211;)\s*$', re.I)
BAD_AFTER = re.compile(r'^[\s-]*(bucket|jug|bottle|pail|container|tub|of water|per\b|shop|store|holding|quarantine|hospital|grow-out)', re.I)
TAG = re.compile(r'(<[^>]+>)')
ALLOW = {'p', 'li', 'td', 'dd'}
VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr', 'col', 'path', 'circle', 'rect', 'line'}
BLOCK = {'a', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'script', 'style', 'summary', 'button',
         'nav', 'aside', 'figcaption', 'th', 'code', 'label', 'select', 'option', 'title'}


def good(text, m):
    return not BAD_BEFORE.search(text[:m.start()]) and not BAD_AFTER.match(text[m.end():])


def process(html):
    m = re.search(r'<main\b.*?</main>', html, re.S)
    if not m:
        return html, []
    main = m.group(0)
    linked = {int(x) for x in re.findall(r'href="(?:https://www\.fishcareai\.com)?/(?:tank-sizes|tanks)/(\d+)-gallon', main)}
    counts = {}

    def walk(text_html, fn):
        """Call fn(index, text) for each eligible text node; return the parts."""
        parts, stack = TAG.split(text_html), []
        for i, part in enumerate(parts):
            if part.startswith('<'):
                t = re.match(r'</?([a-zA-Z0-9]+)', part)
                if not t:
                    continue
                name = t.group(1).lower()
                if part.startswith('</'):
                    if name in stack:
                        while stack and stack.pop() != name:
                            pass
                elif not part.endswith('/>') and name not in VOID:
                    stack.append(name)
            elif part.strip() and any(s in ALLOW for s in stack) and not any(s in BLOCK for s in stack):
                if fn(parts, i, part):
                    break
        return parts

    def count(parts, i, text):
        for mm in MENTION.finditer(text):
            g = int(mm.group(1))
            if g in ALL_SIZES and good(text, mm):
                counts[g] = counts.get(g, 0) + 1
    walk(main, count)
    want = [g for g, n in sorted(counts.items(), key=lambda x: (-x[1], x[0]))
            if n >= MIN_MENTIONS and g not in linked and live(size_url(g))]
    want = want[:max(0, MAX_PER_PAGE - main.count('class="sizelink"'))]
    done = []
    for g in want:
        def link(parts, i, text, g=g):
            for mm in MENTION.finditer(text):
                if int(mm.group(1)) == g and good(text, mm):
                    parts[i] = (f'{text[:mm.start()]}<a class="sizelink" href="{size_url(g)}">'
                                f'{mm.group(0)}</a>{text[mm.end():]}')
                    done.append(g)
                    return True
        main = ''.join(walk(main, link))
    return html[:m.start()] + main + html[m.end():], done


def main():
    dry = '--dry-run' in sys.argv
    total = pages = 0
    for root, dirs, files in os.walk(os.path.join(ROOT, 'guides')):
        dirs.sort()
        rel = os.path.relpath(root, ROOT)
        if 'index.html' not in files or rel in SKIP or not live('/' + rel + '/'):
            continue
        f = os.path.join(root, 'index.html')
        html = open(f, encoding='utf-8').read()
        new, added = process(html)
        if added:
            pages += 1
            total += len(added)
            if '--report' in sys.argv or dry:
                print(f'{rel}: {", ".join(str(g) for g in added)} gal')
            if not dry:
                open(f, 'w', encoding='utf-8').write(new)
    print(('DRY RUN ' if dry else '') + f'{total} links on {pages} guides')


if __name__ == '__main__':
    main()
