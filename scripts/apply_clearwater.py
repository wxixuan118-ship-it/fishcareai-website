#!/usr/bin/env python3
"""Switch light-native pages from the dark glass override to the Clearwater theme.

A page is switched when it links assets/fishcare-glass-redesign.css AND its own
inline CSS is a light theme (dark --tx / body text colour). Pages whose inline
CSS is dark (tools-dark-page, aquarium-fish-diseases, some wiki pages) keep the
glass stylesheet. Idempotent: rerun after regenerating pages, because the
generators still emit the glass <link>.

Phase 2: page families whose own CSS is dark get the same stylesheet plus
assets/fc-clearwater-families.css, which re-themes them. The family is marked
with a class on <html> (cw-vars, cw-static, cw-diseases, cw-gold, cw-misc, cw-auto) so those
rules cannot leak onto other pages.

    python3 scripts/apply_clearwater.py          # apply
    python3 scripts/apply_clearwater.py --check  # report only
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cw_auto

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = '20261212'
SKIP_DIRS = {'.git', 'node_modules', 'data-pipeline', 'reports', 'admin', 'docs'}
# Light by their variables, but large parts of their inline CSS were written
# for the dark theme. They keep the glass stylesheet until converted by hand.
# Dark on purpose, or not converted yet.
KEEP_DARK = ('app/',)
KEEP_GLASS = ('tools/', 'contact/', 'FishCare.html', 'guides/aquarium-water-parameters/')
# Phase 2, checked page by page (contrast + overflow at 1280 and 375px).
# AUDITED_LIGHT pages are clean with the base stylesheet; AUDITED_MISC pages
# also need the small cw-misc fixes in fc-clearwater-families.css.
# Hard-coded dark pages re-themed by scripts/cw_auto.py and then audited.
AUDITED_AUTO = (
    'tanks/125-gallon-fish-tank/',
    'tanks/75-gallon-fish-tank/',
    'contact/',
    'guides/aquarium-plant-care/',
    'guides/aquarium-water-parameters/',
    'guides/discus-minimum-tank-size/',
    'guides/fish-tank-water/',
    'tools/aquarium-equipment-calculator/',
    'tools/aquarium-size-calculator/',
    'tools/aquarium-substrate-calculator/',
    'tools/betta-fish-water-parameters/',
    'tools/fish-feeding-calculator/',
    'tools/fish-tank-stocking-calculator/',
    'tools/koi-feeding-calculator/',
    'tools/koi-pond-calculator/',
    'tools/koi-pond-liner-calculator/',
    'tools/koi-pond-pump-calculator/',
    'tools/koi-pond-salt-calculator/',
    'tools/koi-pond-stocking-calculator/',
    'tools/water-parameter-checker/',
    'wiki/dragon-stone/',
    'wiki/hair-algae/',
)
if os.environ.get('CW_TRIAL'):  # audit run: try the converter on more pages
    AUDITED_AUTO = tuple(os.environ['CW_TRIAL'].split(','))
AUDITED_LIGHT = ("tools/fish-treatment-planner/", "tools/aquarium-weight-calculator/", "tools/fish-symptom-checker/", "tools/aquarium-heater-calculator/", "tools/aquarium-cycle-tracker/", "tools/aquarium-log/", "tools/water-change-schedule/", "tools/is-my-tank-ready-for-fish/", "tools/fishkeeping-quiz/", "tools/which-fish-should-i-get/", "disclaimer/", "affiliate-disclosure/", "terms/", "image-credits/", "support/", "editorial-policy/", "guides/petco-fish-care/", "guides/discus-aquascape/")
AUDITED_MISC = ('guides/index.html', 'wiki/index.html', "wiki/amano-shrimp/", "wiki/mystery-snail/", "wiki/aquarium-sand/", "wiki/reef-sand/", "wiki/green-water-algae/", "wiki/blue-green-algae/", "wiki/nerite-snail/", "wiki/cherry-shrimp/", "wiki/seiryu-stone/", "wiki/live-plants/", "wiki/aquarium-gravel/", "wiki/brown-algae/", "wiki/aquarium-driftwood/", "wiki/axolotl/", "guides/angelfish-eggs-hatching/", "guides/are-angelfish-aggressive/", "guides/angelfish-tank-mates/", "guides/angelfish-plants/", "guides/angelfish-eggs-fertilized/", "guides/angelfish-in-55-gallon-tank/", "guides/male-vs-female-angelfish/", "guides/angelfish-temperature/", "guides/how-big-do-angelfish-get/", "guides/angelfish-different-types/", "guides/angelfish-breeding/", "guides/what-do-angelfish-eat/")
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
FAMILY_LINK = '<link rel="stylesheet" href="/assets/fc-clearwater-families.css?v=%s">' % VERSION
BLOCK_FAMILY = BLOCK.replace('<!--clearwater:end-->', FAMILY_LINK + '<!--clearwater:end-->')
HTML_TAG = re.compile(r'<html\b([^>]*)>')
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


def family(rel, html):
    """Name of the dark page family this page belongs to, or None."""
    if rel.startswith(AUDITED_MISC):
        return 'cw-misc'
    if rel.startswith(AUDITED_AUTO):
        return 'cw-auto'
    # the tools hub uses the calculator template's variables, so it is exempt
    if rel != 'tools/index.html' and (rel.startswith(KEEP_GLASS) or rel.startswith(KEEP_DARK)):
        return None
    css = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', html, flags=re.S))
    if 'fish-health-static.css' in html:
        return 'cw-static'
    if 'goldfish-cluster.css' in html:
        return 'cw-gold'
    if rel.startswith('aquarium-fish-diseases/') and re.search(r'body\{background:#07192d', css):
        return 'cw-diseases'
    root = re.search(r':root\s*\{([^}]*)\}', css)
    # calculators: one template themed through --bg/--panel/--text
    if rel.startswith(('calculators/', 'tools/index.html')) and root and all(('--%s:' % v) in root.group(1) for v in ('panel', 'muted', 'line')):
        return 'cw-vars'
    return None


def with_class(html, name):
    def sub(m):
        attrs = m.group(1)
        c = re.search(r'\bclass="([^"]*)"', attrs)
        if c:
            if name in c.group(1).split():
                return m.group(0)
            return '<html' + attrs.replace(c.group(0), 'class="%s %s"' % (c.group(1), name)) + '>'
        return '<html' + attrs + ' class="%s">' % name
    return HTML_TAG.sub(sub, html, count=1)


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
            if rel.startswith(KEEP_GLASS) and not rel.startswith(AUDITED_LIGHT + AUDITED_MISC + AUDITED_AUTO) and rel != 'tools/index.html':
                kept += 1
                continue
            fam = family(rel, html)
            if fam:
                block = BLOCK_FAMILY
                new = cw_auto.AUTO.sub('', OLD_BLOCK.sub('', html))
                new = GLASS.sub('', new)
                if fam == 'cw-auto':
                    block = BLOCK + cw_auto.build(new)
                new = new.replace('</head>', block + '</head>', 1)
                new = with_class(new, fam)
            elif OLD_BLOCK.search(html):
                new = OLD_BLOCK.sub(lambda m: BLOCK, html, count=1)
            elif GLASS.search(html) and (is_light(html) or rel.startswith(AUDITED_LIGHT)):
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
