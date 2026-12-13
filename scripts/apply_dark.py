#!/usr/bin/env python3
"""Put every page except the homepage on the one dark theme (assets/fc-dark.css).

2026-12-13: the light Clearwater reading surface is kept on the homepage only.
Every other static page is dark again, on one shared system: fc-clearwater.css
still supplies type, layout and components; fc-dark.css, loaded right after it
and scoped by class "fc-dark" on <html>, flips its colour tokens to dark and
names each template's parts so they render as one set.

For each page this script
  * removes the old glass stylesheet, the Clearwater block, the per-family
    stylesheet and any <style data-cw-auto> light conversion
  * drops the light family classes (cw-auto, cw-vars, cw-static, ...)
  * inserts the Clearwater block + fc-dark.css before </head>
  * adds class "fc-dark" to <html>
  * on tool pages, moves the breadcrumb strip below the tool switcher

Idempotent. Generators still emit the glass <link>, so rerun after regenerating
pages. scripts/apply_clearwater.py is superseded and only calls this script.

    python3 scripts/apply_dark.py            # apply
    python3 scripts/apply_dark.py --check    # report only
    python3 scripts/apply_dark.py tools/     # only paths with this prefix
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_clearwater as cw
import cw_auto

ROOT = cw.ROOT
VERSION = '20261213'
LINK = '<!--fc-dark:start--><link rel="stylesheet" href="/assets/fc-dark.css?v=%s"><!--fc-dark:end-->\n' % VERSION
OLD_LINK = re.compile(r'<!--fc-(?:dark|tools):start-->.*?<!--fc-(?:dark|tools):end-->\n?', re.S)
FAMILY = ('cw-auto', 'cw-vars', 'cw-static', 'cw-diseases', 'cw-gold', 'cw-misc', 'fc-tools')
# Light on purpose (homepage) or with a design of their own.
SKIP_FILES = {'index.html', '__forms.html', 'offline.html', 'FishCare.html'}
SKIP_DIRS = cw.SKIP_DIRS | {'app'}
THEMED = re.compile(r'fishcare-glass-redesign\.css|fc-clearwater\.css|<!--fc-(?:dark|tools):start-->')
# Plain pages with only a few lines of CSS of their own: they get the theme too.
BARE = ('privacy/index.html', 'delete-account/index.html', 'unsubscribe/index.html')
# pages (pt-br) that link the Clearwater sheet and its fonts without the marker block
LOOSE = re.compile(r'<link\b[^>]*(?:fc-clearwater\.css|fonts\.googleapis\.com/css2\?family=Fraunces)[^>]*>\s*')

CRUMBS = re.compile(r'(?:<!--crumbs:-->)?<style>nav\.fc-crumbs.*?</style>\s*<nav class="fc-crumbs".*?</nav>(?:<!--/crumbs-->)?\s*', re.S)
SWITCHER = re.compile(r'<nav class="tool-nav".*?</nav>\s*', re.S)


def crumbs_after_switcher(html):
    """Same order on every tool: top bar, tool switcher, breadcrumb, title band."""
    c = CRUMBS.search(html)
    s = SWITCHER.search(html)
    if not c or not s or c.start() > s.start():
        return html
    block = c.group(0)
    html = html[:c.start()] + html[c.end():]
    s = SWITCHER.search(html)
    return html[:s.end()] + block + html[s.end():]


def html_class(html):
    def sub(m):
        attrs = m.group(1)
        c = re.search(r'\s*\bclass="([^"]*)"', attrs)
        names = [n for n in (c.group(1).split() if c else []) if n not in FAMILY and n != 'fc-dark']
        names.append('fc-dark')
        if c:
            attrs = attrs.replace(c.group(0), '')
        return '<html%s class="%s">' % (attrs, ' '.join(names))
    return cw.HTML_TAG.sub(sub, html, count=1)


def convert(html, rel=''):
    new = cw_auto.AUTO.sub('', html)
    new = OLD_LINK.sub('', new)
    new = cw.OLD_BLOCK.sub('', new)
    new = cw.GLASS.sub('', new)
    new = LOOSE.sub('', new)
    new = new.replace('</head>', cw.BLOCK + LINK + '</head>', 1)
    if rel.startswith('tools/'):
        new = crumbs_after_switcher(new)
    return html_class(new)


def pages(only=()):
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith('.')]
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, ROOT)
            if rel in SKIP_FILES or (only and not any(rel.startswith(o) for o in only)):
                continue
            yield p, rel


def main():
    check = '--check' in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith('--')]
    changed = skipped = 0
    for p, rel in pages(only):
        html = open(p, encoding='utf-8').read()
        if not (THEMED.search(html) or rel in BARE) or '</head>' not in html:
            skipped += 1
            continue
        new = convert(html, rel)
        if new != html:
            changed += 1
            if not check:
                open(p, 'w', encoding='utf-8').write(new)
    print('%s %d pages; %d have no site theme and were left alone' % ('would change' if check else 'changed', changed, skipped))


if __name__ == '__main__':
    main()
