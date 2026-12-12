#!/usr/bin/env python3
"""Light re-theme for pages whose inline CSS is hard-coded dark.

Reads a page's own <style> rules and emits overrides that map its dark palette
to the Clearwater light palette: dark backgrounds become pale tints of the same
hue, light text becomes ink, pale borders become hairlines. Rules for the site
chrome (nav, hero band, footer, consent, floating buttons) are left alone,
because Clearwater keeps those dark.

Used by scripts/apply_clearwater.py for the pages listed in AUDITED_AUTO. The
mapping is mechanical, so a page is only listed after the contrast audit.
"""
import colorsys
import os
import re

SCOPE = 'html.cw-auto'
INK, INK2, MU = '#0B2238', '#2E4A63', '#56708A'
LINE = '#DCE8EF'
CHROME = re.compile(
    r'(?:^|[\s>+~,(])[a-z]*(?:\.nb\b|\.nlinks\b|\.nl\b|\.hbg\b|\.brand\b|\.logo\b|\.ft\b|\.ftcol\b|\.ftg\b'
    r'|\.ftbr\b|\.ftb\b|\.legal-links\b|\.consent|#fishcare|#fc-|\.fab\b|\.fab-|\.fcab|\.ffab|\.hero\b|\.guide-hero\b'
    r'|\.guide-photo-hero\b|\.wiki-hero\b|\.sp-hero\b|\.fc-crumbs\b|\.app-cta|\.happ)')
COLOR = re.compile(r'#[0-9a-fA-F]{3,8}\b|rgba?\([^()]*\)')
PROPS = ('color', 'background', 'background-color', 'border', 'border-color', 'border-top', 'border-bottom',
         'border-left', 'border-right', 'border-top-color', 'border-bottom-color', 'border-left-color',
         'border-right-color', 'outline', 'outline-color', 'fill', 'stroke', 'caret-color')


def parse(c):
    c = c.strip()
    if c.startswith('#'):
        h = c[1:]
        if len(h) in (3, 4):
            h = ''.join(x * 2 for x in h)
        if len(h) not in (6, 8):
            return None
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return r, g, b, a
    nums = re.findall(r'[\d.]+%?', c)
    if len(nums) < 3:
        return None
    try:
        vals = [float(n[:-1]) * 2.55 if n.endswith('%') else float(n) for n in nums[:3]]
        a = float(nums[3][:-1]) / 100 if len(nums) > 3 and nums[3].endswith('%') else float(nums[3]) if len(nums) > 3 else 1.0
    except ValueError:
        return None
    return int(vals[0]), int(vals[1]), int(vals[2]), a


def lum(r, g, b):
    f = lambda v: v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(r / 255) + .7152 * f(g / 255) + .0722 * f(b / 255)


def fmt(r, g, b, a=1.0):
    if a >= .995:
        return '#%02X%02X%02X' % (r, g, b)
    return 'rgba(%d,%d,%d,%s)' % (r, g, b, ('%.2f' % a).rstrip('0').rstrip('.'))


def hls(r, g, b):
    return colorsys.rgb_to_hls(r / 255, g / 255, b / 255)


def from_hls(h, l, s):
    r, g, b = colorsys.hls_to_rgb(h, max(0, min(1, l)), max(0, min(1, s)))
    return int(round(r * 255)), int(round(g * 255)), int(round(b * 255))


def map_bg(c):
    """Background colour: dark surfaces become pale tints. Returns (css, changed)."""
    p = parse(c)
    if not p:
        return c, False
    r, g, b, a = p
    L = lum(r, g, b)
    h, l, s = hls(r, g, b)
    if a < .995:
        if L > .7:                      # white veil = a raised panel on the dark page -> white card
            return ('#FFFFFF' if a >= .03 else fmt(11, 34, 56, .02)), True
        if L < .12:                     # black/navy veil -> faint ink veil
            return fmt(11, 34, 56, round(min(a, .6) * .1, 3)), True
        if s > .35:                     # tinted glass (cyan, green, amber): keep hue, soften
            return fmt(r, g, b, round(min(a, .18), 3)), a > .18
        return c, False
    if l < .28:                         # solid dark surface
        nl = .985 - l * .28
        return fmt(*from_hls(h, nl, min(s, .55) * .6)), True
    return c, False


def map_fg(c):
    """Text colour: light text becomes ink, mid accents are darkened. Returns (css, changed)."""
    p = parse(c)
    if not p:
        return c, False
    r, g, b, a = p
    L = lum(r, g, b)
    h, l, s = hls(r, g, b)
    if L < .115:                        # already dark enough for a light page
        return c, False
    if s > .45 and l < .84:             # accent text -> same hue, dark enough on white and on pale tints
        while lum(*from_hls(h, l, s)) > .115 and l > .15:
            l -= .02
        return fmt(*from_hls(h, l, min(s, .9))), True
    if a < .5 or L < .45:
        return MU, True
    if a < .8 or L < .7:
        return INK2, True
    return INK, True


def map_line(c):
    p = parse(c)
    if not p:
        return c, False
    r, g, b, a = p
    L = lum(r, g, b)
    h, l, s = hls(r, g, b)
    if a < .995:
        if L > .5 and s < .9 and a <= .5:
            return fmt(11, 34, 56, round(min(a + .04, .22), 3)), True
        if L > .5:
            return fmt(*from_hls(h, .42, min(s, .7)), round(max(a, .45), 2)), True
        return c, False
    if L < .22:
        return LINE, True
    if L > .5 and s > .45:
        return fmt(*from_hls(h, .42, min(s, .7))), True
    return c, False


BUTTONISH = re.compile(
    r'btn|button|badge|chip|pill|\bcta\b|-cta|cta-|\btab\b|tab-|step|num\b|icon|dot\b|bar\b|fill|progress|active|\bact\b'
    r'|selected|checked|:hover|:focus|\.on\b|\.b[paos]\b|\.bsm\b|\.blg\b|primary|submit|score|level|status|verdict|label|marker|bullet')


def map_tint(c):
    """A mid-tone or dark container fill becomes a pale tint of the same hue."""
    p = parse(c)
    if not p:
        return c, False
    r, g, b, a = p
    if a < .6:
        return map_bg(c)
    h, l, s = hls(r, g, b)
    if lum(r, g, b) > .6:
        return c, False
    return fmt(*from_hls(h, .965 - min(l, .5) * .1, min(s, .6) * .55)), True


def map_decl(prop, val, sel=''):
    """Returns the mapped value, or None when nothing in it needs to change."""
    if 'var(' in val and not COLOR.search(val):
        return None
    if prop == 'color' or prop in ('fill', 'stroke', 'caret-color'):
        fn = map_fg
    elif prop.startswith('background'):
        fn = map_bg
        if is_accent_fill(val):
            fn = map_accent if BUTTONISH.search(sel) else map_tint
        elif 'gradient' in val:
            fn = map_tint
    else:
        fn = map_line
    changed = [False]

    def sub(m):
        out, ch = fn(m.group(0))
        changed[0] = changed[0] or bool(ch)
        return out
    new = COLOR.sub(sub, val)
    return new if changed[0] else None


def is_accent_fill(val):
    """True when a background is a button-like fill: solid, saturated, mid-tone.

    A gradient that also has a dark stop is a dark panel or hero, not a button,
    so it is inverted like any other dark surface."""
    accent = False
    for m in COLOR.finditer(val):
        p = parse(m.group(0))
        if not p or p[3] < .6:
            continue
        h, l, s = hls(*p[:3])
        if l < .28:
            return False
        if s > .4 and .1 < lum(*p[:3]) < .6:
            accent = True
    return accent


def map_accent(c):
    """Keep an accent fill, darkened until white text on it passes AA."""
    p = parse(c)
    if not p or p[3] < .6:
        return c, False
    h, l, s = hls(*p[:3])
    if lum(*p[:3]) <= .15:
        return c, False
    while lum(*from_hls(h, l, s)) > .15 and l > .2:
        l -= .02
    return fmt(*from_hls(h, l, s), p[3]), True


VAR_BG = re.compile(r'^--(?:.*-)?(?:bg|panel\d*|card|surface|navy\d*|deep|abyss|glass|dark)\b|^--c-navy')
VAR_FG = re.compile(r'^--(?:.*-)?(?:tx|text|ink|mu|muted|fg|white)\b')
VAR_LINE = re.compile(r'^--(?:.*-)?(?:bd|line|border)\b')


def map_var(name, val):
    if not COLOR.fullmatch(val.strip()):
        return None
    fn = map_bg if VAR_BG.search(name) else map_fg if VAR_FG.search(name) else map_line if VAR_LINE.search(name) else None
    if fn is None:
        p = parse(val)
        if not p:
            return None
        fn = map_fg if lum(*p[:3]) > .45 else map_bg
        # accents: dark enough to be text on white and a fill under white text
        if fn is map_bg:
            out, ch = map_accent(val.strip())
            return out if ch else None
    out, ch = fn(val.strip())
    return out if ch else None


def scope(sel):
    parts = []
    for s in sel.split(','):
        s = s.strip()
        if not s:
            continue
        if re.match(r'^(html|:root)\b', s):
            s = re.sub(r'^(html|:root)', SCOPE, s, count=1)
        elif re.match(r'^body\b', s):
            s = SCOPE + ' ' + s
        else:
            s = SCOPE + ' body ' + s
        parts.append(s)
    return ','.join(parts)


def blocks(css):
    """Yield (prelude, body, is_at_block) for top-level blocks."""
    i, n = 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            return
        prelude = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == '{':
                depth += 1
            elif css[k] == '}':
                depth -= 1
            k += 1
        body = css[j + 1:k - 1]
        yield prelude, body, prelude.startswith('@')
        i = k


def convert(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out = []
    for prelude, body, at in blocks(css):
        if at:
            if re.match(r'@(media|supports)\b', prelude):
                inner = convert(body)
                if inner:
                    out.append('%s{%s}' % (re.sub(r'\s+', ' ', prelude), inner))
            continue
        sel = re.sub(r'\s+', ' ', prelude)
        if not sel:
            continue
        is_root = bool(re.fullmatch(r'(:root|html)', sel))
        decls = []
        kept_bg = False
        pairs = []
        for d in body.split(';'):
            if ':' not in d:
                continue
            prop, val = d.split(':', 1)
            prop, val = prop.strip().lower(), re.sub(r'\s*!important\s*$', '', val.strip())
            pairs.append((prop, val))
        if is_root:
            for prop, val in pairs:
                if prop.startswith('--'):
                    new = map_var(prop, val)
                    if new:
                        decls.append('%s:%s' % (prop, new))
            if decls:
                out.append('%s:root{%s}' % (SCOPE, ';'.join(decls)))
            continue
        # chrome rules are skipped selector by selector
        sels = [s for s in sel.split(',') if not CHROME.search(' ' + s.strip())]
        if not sels:
            continue
        # a fill that stays (a button, a var() accent) keeps its own text colour
        for prop, val in pairs:
            if not prop.startswith('background'):
                continue
            if (is_accent_fill(val) and BUTTONISH.search(sel)) or ('var(--' in val and not COLOR.search(val) and BUTTONISH.search(sel)
                                        and not re.search(r'var\(--(?:bg|panel\d*|card|surface|foam|white)\b', val)):
                kept_bg = True
        for prop, val in pairs:
            if prop not in PROPS:
                continue
            if prop == 'color' and kept_bg:
                # pin the button's own text colour above the page-wide link colour
                decls.append('color:%s!important' % val)
                continue
            new = map_decl(prop, val, sel)
            if new:
                decls.append('%s:%s!important' % (prop, new))
        if kept_bg and not any(p == 'color' for p, _ in pairs) and BUTTONISH.search(sel) and any(
                p.startswith('background') and is_accent_fill(v) for p, v in pairs):
            decls.append('color:#fff!important')
        if decls:
            out.append('%s{%s}' % (scope(','.join(sels)), ';'.join(decls)))
    return '\n'.join(out)


STYLE = re.compile(r'<style(?![^>]*data-cw-auto)[^>]*>(.*?)</style>', re.S)
AUTO = re.compile(r'<style data-cw-auto>.*?</style>\n?', re.S)
INLINE = re.compile(r'style="([^"]*)"')


def inline_rules(html):
    """Overrides for hard-coded light text / dark panels in style="" attributes."""
    seen, out = set(), []
    body = html[html.find('<body'):]
    attrs = INLINE.findall(body)
    # elements that carry their own accent fill keep their text colour
    accents = []
    for st in attrs:
        for d in st.split(';'):
            d = d.strip()
            if d.lower().startswith('background') and is_accent_fill(d) and d not in accents:
                accents.append(d)
    keep = ''.join(':not([style*="%s"])' % a.replace('"', '\\"') for a in accents[:12])
    late = []
    for a in accents[:12]:
        sel = '%s body [style*="%s"]' % (SCOPE, a.replace('"', '\\"'))
        late.append('%s,%s *{color:#fff!important}' % (sel, sel))
    for st in attrs:
        for d in st.split(';'):
            if ':' not in d:
                continue
            prop, val = d.split(':', 1)
            prop, val = prop.strip().lower(), val.strip()
            if prop not in PROPS or (prop, val) in seen or '!important' in val:
                continue
            seen.add((prop, val))
            new = map_decl(prop, val, 'btn')
            if new:
                frag = '%s:%s' % (prop, val)
                for needle in (frag, frag.replace(':', ': ', 1)):
                    out.append('%s body [style*="%s"]%s:not(nav *):not(footer *):not(.hero *){%s:%s!important}'
                               % (SCOPE, needle.replace('"', '\\"'), keep if prop == 'color' else '', prop, new))
    return '\n'.join(out + late)


SHARED = re.compile(r'fc-clearwater|fishcare-glass|site-navigation|site-chrome|engage|share-cite|shop-links|fonts\.g')
LINK = re.compile(r'<link\b[^>]*rel="stylesheet"[^>]*>|<link\b[^>]*href="[^"]+\.css[^"]*"[^>]*>')


def linked_css(html, root):
    """CSS of the page's own local stylesheets (not the shared site ones)."""
    out = []
    for tag in LINK.findall(html):
        m = re.search(r'href="(/assets/[^"?]+\.css)', tag)
        if not m or SHARED.search(m.group(1)):
            continue
        path = os.path.join(root, m.group(1).lstrip('/'))
        if os.path.exists(path):
            out.append(open(path, encoding='utf-8').read())
    return out


def build(html, root=None):
    """The <style data-cw-auto> block for this page ('' when nothing maps)."""
    root = root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src = AUTO.sub('', html)
    sheets = linked_css(src, root) + STYLE.findall(src)
    css = '\n'.join(convert(c) for c in sheets)
    extra = inline_rules(src)
    css = '\n'.join(x for x in (css, extra) if x.strip())
    base = ('%s body{background:#F4F9FB!important;color:%s!important}\n' % (SCOPE, INK2))
    hero = ':is(.hero,.guide-hero,.guide-photo-hero,.wiki-hero,.sp-hero,nav.fc-crumbs)'
    guard = ('%(s)s body %(h)s,%(s)s body %(h)s :is(h1,h2,h3,p,li,span,div,strong,small,em,figcaption,time,address)'
             '{color:rgba(255,255,255,.9)!important}\n%(s)s body %(h)s a{color:#BFEFFF!important}\n' % {'s': SCOPE, 'h': hero})
    return '<style data-cw-auto>\n%s%s\n%s</style>\n' % (base, css, guard) if css.strip() else ''


if __name__ == '__main__':
    import sys
    print(build(open(sys.argv[1], encoding='utf-8').read()))
