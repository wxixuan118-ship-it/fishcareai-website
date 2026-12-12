#!/usr/bin/env python3
"""Switch light-native pages from the dark glass override to the Clearwater theme.

A page is switched when it links assets/fishcare-glass-redesign.css AND its own
inline CSS is a light theme (dark --tx / body text colour). Pages whose inline
CSS is dark (tools-dark-page, aquarium-fish-diseases, some wiki pages) keep the
glass stylesheet. Idempotent: rerun after regenerating pages, because the
generators still emit the glass <link>.

    python3 scripts/apply_clearwater.py          # apply
    python3 scripts/apply_clearwater.py --check  # report only
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = '20261212'
SKIP_DIRS = {'.git', 'node_modules', 'data-pipeline', 'reports', 'admin', 'docs'}
# Light by their variables, but large parts of their inline CSS were written
# for the dark theme. They keep the glass stylesheet until converted by hand.
KEEP_GLASS = ('tools/', 'contact/', 'FishCare.html', 'guides/aquarium-water-parameters/')
GLASS = re.compile(r'<link\b[^>]*fishcare-glass-redesign\.css[^>]*>\s*')
BLOCK = (
    '<!--clearwater:start-->'
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700'
    '&amp;family=Plus+Jakarta+Sans:wght@400;500;600;700;800&amp;display=swap" media="print" onload="this.media=\'all\'">'
    '<link rel="stylesheet" href="/assets/fc-clearwater.css?v=%s">'
    '<!--clearwater:end-->\n' % VERSION
)
OLD_BLOCK = re.compile(r'<!--clearwater:start-->.*?<!--clearwater:end-->\n?', re.S)


def lum(hexc):
    h = hexc.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)


def is_light(html):
    if re.search(r'<body[^>]*class="[^"]*tools-dark-page', html):
        return False
    css = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', html, flags=re.S))
    m = re.search(r'--tx:\s*(#[0-9a-fA-F]{3,6})', css) or \
        re.search(r'body\s*\{[^}]*?(?<![-\w])color:\s*(#[0-9a-fA-F]{3,6})', css)
    return bool(m) and lum(m.group(1)) < 0.2


def main():
    check = '--check' in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    changed = kept = 0
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, ROOT)
            if only and not any(rel.startswith(o) for o in only):
                continue
            html = open(p, encoding='utf-8').read()
            if rel.startswith(KEEP_GLASS):
                kept += 1
                continue
            if OLD_BLOCK.search(html):
                new = OLD_BLOCK.sub(lambda m: BLOCK, html, count=1)
            elif GLASS.search(html) and is_light(html):
                first = [True]
                def sub(m):
                    if first[0]:
                        first[0] = False
                        return BLOCK
                    return ''
                new = GLASS.sub(sub, html)
            else:
                kept += 1
                continue
            if new != html:
                changed += 1
                if not check:
                    open(p, 'w', encoding='utf-8').write(new)
    print('%s %d pages; left %d untouched' % ('would change' if check else 'changed', changed, kept))


if __name__ == '__main__':
    main()
