#!/usr/bin/env python3
"""Add reading-path and on-page tool blocks to live content pages.

Idempotent: every block sits between <!--fc-engage:NAME:start--> and
<!--fc-engage:NAME:end--> markers and is removed and re-written on each run.

  guides/**            TOC (long pages without one), related reading (pages
                       without a related section), "up next" strip, stocking
                       mini form (species/beginner guides), symptom mini form
                       (freshwater disease guides), click-to-load video
  compatibility/*-and-*  "add another fish" mini form + "up next" strip
  aquarium-fish-diseases/  symptom mini form (freshwater pages only)

Only pages that nginx serves with 200 and whose canonical is themselves are
touched or linked to. Run from the repo root:  python3 scripts/add_engagement_blocks.py
"""
import glob
import html
import json
import os
import re
import sys

VER = '20261207e'
CSS = f'<link rel="stylesheet" href="/assets/engage.css?v={VER}">'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
DRY = '--dry' in sys.argv


# ---------------------------------------------------------------- live pages
def load_rules(ng):
    exact, regex = {}, []
    for m in re.finditer(r'location\s+(=|~\*?)\s+(\S+)\s*\{([^{}]*)\}', ng):
        op, pat, body = m.groups()
        r = re.search(r'return\s+(\d{3})', body)
        if not r:
            continue
        code = int(r.group(1))
        if op == '=':
            exact[pat] = code
        else:
            try:
                regex.append((re.compile(pat, re.I if op == '~*' else 0), code))
            except re.error:
                pass
    return exact, regex


RULES = load_rules(open('nginx.conf', encoding='utf-8').read())


def status(path):
    exact, regex = RULES
    for p in (path, path + 'index.html', path.rstrip('/')):
        if p in exact:
            return exact[p]
    for rx, code in regex:
        if rx.search(path):
            return code
    return 200


def url_of(f):
    return '/' + f[: -len('index.html')]


_live = {}


def is_live(path):
    """path like /guides/x/ -> True if served 200 and self-canonical."""
    if path in _live:
        return _live[path]
    f = path.lstrip('/') + 'index.html'
    ok = os.path.exists(f) and status(path) == 200
    if ok:
        s = open(f, encoding='utf-8').read()
        m = re.search(r'<link[^>]*rel="canonical"[^>]*>', s)
        if m:
            c = re.search(r'href="https://www\.fishcareai\.com([^"]*)"', m.group(0))
            if c and c.group(1).rstrip('/') != path.rstrip('/'):
                ok = False
    _live[path] = ok
    return ok


def h1_of(path, short=True):
    s = open(path.lstrip('/') + 'index.html', encoding='utf-8').read()
    m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else path
    t = re.sub(r'\s+', ' ', t)
    if short and ':' in t and len(t) > 48:
        t = t.split(':')[0].strip()
    return t


# ---------------------------------------------------------------- helpers
def strip_blocks(s):
    s = re.sub(r'<!--fc-engage:([a-z-]+):start-->.*?<!--fc-engage:\1:end-->\n?', '', s, flags=re.S)
    s = re.sub(r'<link rel="stylesheet" href="/assets/engage\.css[^"]*">\n?', '', s)
    s = re.sub(r'<script defer src="/assets/engage\.js[^"]*"[^>]*></script>\n?', '', s)
    return s


def block(name, body):
    return f'<!--fc-engage:{name}:start-->{body}<!--fc-engage:{name}:end-->'


def add_assets(s, nxt=None):
    attrs = ''
    if nxt:
        attrs = f' data-next="{html.escape(nxt[0])}" data-next-title="{html.escape(nxt[1])}"'
    s = s.replace('</head>', CSS + '\n</head>', 1)
    i = s.rfind('</body>')
    return s[:i] + f'<script defer src="/assets/engage.js?v={VER}"{attrs}></script>\n' + s[i:]


def spans(s, tag):
    out = []
    for m in re.finditer(rf'<{tag}\b', s):
        e = s.find(f'</{tag}>', m.start())
        if e > 0:
            out.append((m.start(), e))
    return out


SKIP_H2 = re.compile(r'^(related|sources|references|editorial|share|more .*resources|continue|explore|keep exploring|'
                     r'the .* series|.*topic guides|how we|corrections|before buying|where to buy)', re.I)


def content_h2s(s):
    """[(start, end, inner_html, id)] for h2s between the h1 and the footer, outside <aside>."""
    h1 = s.find('<h1')
    foot = s.find('<footer')
    foot = foot if foot > 0 else len(s)
    asides = spans(s, 'aside')
    out = []
    for m in re.finditer(r'<h2\b([^>]*)>(.*?)</h2>', s, re.S):
        if m.start() < h1 or m.start() > foot:
            continue
        if any(a <= m.start() <= b for a, b in asides):
            continue
        idm = re.search(r'\bid="([^"]+)"', m.group(1))
        out.append((m.start(), m.end(), m.group(2), idm.group(1) if idm else None))
    return out


def text(inner):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', inner))).strip()


def slugify(t):
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', t.lower())).strip('-')[:60] or 'section'


def ensure_id(s, h):
    """Give the h2 an id if it has none. Returns (s, id)."""
    start, end, inner, hid = h
    if hid:
        return s, hid
    base = slugify(text(inner))
    hid, n = base, 2
    while f'id="{hid}"' in s:
        hid = f'{base}-{n}'
        n += 1
    tag_end = s.find('>', start)
    s = s[:tag_end] + f' id="{hid}"' + s[tag_end:]
    return s, hid


def insert_before_h2(s, idx, html_block):
    """Insert before the idx-th content h2 (0-based); clamps to the last one."""
    hs = content_h2s(s)
    if not hs:
        return s, False
    h = hs[min(idx, len(hs) - 1)]
    return s[:h[0]] + html_block + '\n' + s[h[0]:], True


def content_end(s):
    """Position at the end of the main content column."""
    hs = content_h2s(s)
    if not hs:
        return None
    last = hs[-1][1]
    ends = [p for p in (s.find('</article>', last), s.find('</main>', last), s.find('<aside', last), s.find('<footer', last)) if p > 0]
    return min(ends) if ends else None


# ---------------------------------------------------------------- data
FISH = json.load(open('scripts/data/compat_checker_fish.json', encoding='utf-8'))  # [[name, slug], ...]
FISH_SLUGS = [f[1] for f in FISH]


def fish_match(x):
    for sl in FISH_SLUGS:
        if sl == x or sl.startswith(x + '-') or x == sl.split('-')[0]:
            return sl
    return None


VIDEOS = {
    '/guides/how-to-cycle-a-fish-tank/': ('vur3JIfoEtk', 'Best Nitrogen Cycle Guide for Beginners (Different Methods Explained)', 'Aquarium Co-Op'),
    '/guides/how-to-get-rid-of-algae-in-fish-tank/': ('4c4MoOD-zpI', 'How to Get Rid of Aquarium Algae: Causes, Different Types, & Algae Eaters', 'Aquarium Co-Op'),
    '/guides/betta-fish-care/': ('NibQ-ZoUWkA', 'HOW TO: Care for Betta Fish', 'Fluval Aquatics'),
    '/guides/ich-treatment/': ('EO2WPrekSF8', 'How To Treat Ich On Fish - Tested On 1,000s Of Fish', 'Aquarium Co-Op'),
    '/guides/guppy-fish-care/': ('oU9q2pz-grQ', 'How to Grow Massive, Colorful Guppies Faster', 'Aquarium Co-Op'),
    '/guides/how-to-set-up-a-fish-tank/': ('jAK9OTQEriQ', 'Setting up Your First Fish Tank: Ultimate Aquarium Beginner Guide', 'The Nerdy Fish Girl'),
    '/guides/aquarium-plant-care/': ('kP1ZjOd8Fi8', 'How To Build A Beautiful Planted Tank For Fish (Easy)', 'Aquarium Co-Op'),
}

# Freshwater disease-topic pages -> symptom checker prefill (values from /tools/fish-symptom-checker/)
SYMPTOM_PAGES = {
    '/guides/ich-treatment/': ['white_spots'],
    '/guides/fin-rot-treatment/': ['fin_rot'],
    '/guides/cloudy-eye-treatment/': [],
    '/guides/pop-eye-treatment/': [],
    '/guides/black-spot-disease/': [],
    '/guides/new-tank-syndrome/': ['gasping'],
    '/guides/how-to-take-care-of-fish-without-oxygen/': ['gasping'],
    '/guides/discus-fish-care/diseases/': [],
    '/guides/goldfish-care/bloating-dropsy/': [],
    '/guides/goldfish-care/bottom-sitting/': [],
    '/guides/goldfish-care/gasping/': ['gasping'],
    '/guides/goldfish-care/injuries/': ['fin_rot'],
    '/guides/goldfish-care/not-eating/': ['not_eating'],
    '/guides/goldfish-care/spots-colour/': ['white_spots', 'pale'],
    '/guides/goldfish-care/swim-bladder/': ['sideways'],
    '/aquarium-fish-diseases/angelfish-diseases/': [],
    '/aquarium-fish-diseases/discus-diseases/': [],
}
SIGNS = [('white_spots', 'White spots like salt grains'), ('fin_rot', 'Ragged or rotting fins'),
         ('gasping', 'Gasping at the surface'), ('sideways', 'Lying on its side or upside down'),
         ('not_eating', 'Not eating'), ('pale', 'Faded or pale color')]

STOCK_KEYS = ['angelfish', 'betta', 'guppy', 'guppies', 'molly', 'platy', 'swordtail', 'zebra-danio', 'discus',
              'tetra', 'cory', 'oscar', 'pleco', 'rainbow', 'beginner', 'how-to-set-up', 'how-to-choose']
STOCK_EXTRA = {'/guides/goldfish-care/', '/guides/goldfish-care/tank-setup/', '/guides/goldfish-care/size-growth/'}

# Related reading for live guides that have no related section of their own.
CLUSTERS = [
    ('angelfish', r'angelfish', ['/calculators/angelfish-tank-size/', '/compatibility/angelfish/', '/tools/fish-compatibility-checker/']),
    ('discus', r'discus', ['/calculators/discus-fish-tank-size/', '/tools/water-parameter-checker/', '/compatibility/discus/']),
    ('pleco', r'pleco|algae', ['/tools/fish-tank-stocking-calculator/', '/guides/how-to-get-rid-of-algae-in-fish-tank/']),
    ('zebra', r'zebra-danio|beginner', ['/calculators/zebra-danio-fish-tank-size/', '/compatibility/zebra-danio/', '/tools/fish-tank-stocking-calculator/']),
    ('water', r'water|ammonia|nitrate|cycle|cloudy', ['/tools/water-parameter-checker/', '/tools/aquarium-cycle-tracker/', '/tools/water-change-schedule/']),
]
TOOL_TITLES = {
    '/tools/fish-compatibility-checker/': 'Fish Compatibility Checker',
    '/tools/water-parameter-checker/': 'Water Parameter Checker',
    '/tools/fish-tank-stocking-calculator/': 'Fish Tank Stocking Calculator',
    '/tools/aquarium-cycle-tracker/': 'Aquarium Cycle Tracker',
    '/tools/water-change-schedule/': 'Water Change Schedule',
}


def page_exists(p):
    return os.path.exists(p.lstrip('/') + 'index.html') and status(p) == 200


def title_for(p):
    if p in TOOL_TITLES:
        return TOOL_TITLES[p], 'Free tool'
    kind = 'Calculator' if p.startswith('/calculators/') else 'Tank mates' if p.startswith('/compatibility/') else 'Guide'
    return h1_of(p), kind


QUIZ_CALLOUTS = {
    '/guides/best-freshwater-fish-for-beginners/': 'which',
    '/guides/fish-care-for-beginners/': 'which',
    '/guides/how-to-choose-an-aquarium/': 'which',
    '/guides/how-to-cycle-a-fish-tank/': 'ready',
    '/guides/new-tank-syndrome/': 'ready',
    '/guides/how-to-set-up-a-fish-tank/': 'ready',
    '/guides/how-to-prepare-water-for-fish-tank/': 'ready',
    '/guides/how-to-take-care-of-a-fish-for-kids/': 'trivia',
    '/guides/fish-care-chart/': 'trivia',
}
QUIZZES = {
    'which': ('/tools/which-fish-should-i-get/', 'Not sure which fish to start with?',
              'Answer 5 questions about your tank, heater and tap water and get 3 beginner fish that fit.', 'Take the fish quiz →'),
    'ready': ('/tools/is-my-tank-ready-for-fish/', 'Is your tank ready for fish yet?',
              'Answer 8 quick questions about cycling and water tests and see what to fix before adding fish.', 'Check my tank →'),
    'trivia': ('/tools/fishkeeping-quiz/', 'How much do you know about fish care?',
               'Ten quick questions on water, feeding and popular fish, with an explanation for every answer.', 'Take the quiz →'),
}
ASSET_ONLY = ['index.html', 'tools/which-fish-should-i-get/index.html', 'tools/is-my-tank-ready-for-fish/index.html',
              'tools/fishkeeping-quiz/index.html']


# ---------------------------------------------------------------- blocks
def quiz_block(key):
    href, h, p, cta = QUIZZES[key]
    return block('quiz', f'<div class="fc-mini fc-quiz"><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p>'
                 f'<a class="fc-btn" href="{href}">{html.escape(cta)}</a></div>')


def toc_block(items):
    lis = ''.join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in items)
    return block('toc', f'<details class="fc-toc" open><summary>On this page ({len(items)} sections)</summary><ol>{lis}</ol></details>')


def related_block(links):
    lis = ''.join(f'<li><a href="{p}">{html.escape(t)}<small>{k}</small></a></li>' for p, t, k in links)
    return block('related', f'<section class="fc-related" aria-labelledby="fc-related-h"><h2 id="fc-related-h">Keep reading</h2><ul>{lis}</ul></section>')


def stock_block():
    return block('stock', '<div class="fc-mini fc-stock"><h3>Plan your stocking</h3>'
                 '<p>Enter your tank size to see how many fish it can hold with the stocking calculator.</p>'
                 '<form action="/tools/fish-tank-stocking-calculator/" method="get">'
                 '<label for="fc-gal">Tank size (US gallons)</label>'
                 '<input id="fc-gal" name="gal" type="number" min="1" max="5000" step="1" inputmode="numeric" placeholder="e.g. 20" required>'
                 '<button class="fc-btn" type="submit">Check my tank →</button></form></div>')


def symptom_block(pre, cold):
    chk = ''.join(f'<label><input type="checkbox" name="s" value="{v}"{" checked" if v in pre else ""}> {html.escape(t)}</label>' for v, t in SIGNS)
    sel = ('<label for="fc-type">Tank type</label><select id="fc-type" name="type">'
           f'<option value="tropical"{"" if cold else " selected"}>Tropical</option>'
           f'<option value="cold"{" selected" if cold else ""}>Coldwater (goldfish, koi)</option></select>')
    return block('symptom', '<div class="fc-mini fc-symptom"><h3>Not sure what your fish has?</h3>'
                 '<p>Tick what you see and the symptom checker will tell you what to test and what to do first.</p>'
                 f'<form action="/tools/fish-symptom-checker/" method="get"><div class="fc-chk">{chk}</div>{sel}'
                 '<button class="fc-btn" type="submit">Check symptoms →</button></form></div>')


def compat_block(fish, names):
    have = set(fish)
    opts = ''.join(f'<option value="{sl}">{html.escape(n)}</option>' for n, sl in FISH if sl not in have)
    who = ' and '.join(names)
    q = ','.join(fish)
    return block('compat', '<div class="fc-mini fc-compat"><h3>Adding a third species?</h3>'
                 f'<p>Pick another fish and check it against {html.escape(who)} in the compatibility checker.</p>'
                 f'<form action="/tools/fish-compatibility-checker/" method="get" data-fish="{q}">'
                 f'<label for="fc-add">Add</label><select id="fc-add" name="add">{opts}</select>'
                 '<button class="fc-btn" type="submit">Check all together →</button></form>'
                 f'<p class="fc-alt">Or <a href="/tools/fish-compatibility-checker/?fish={q}">open this pair in the checker</a>.</p></div>')


def video_block(vid, title, channel):
    t = html.escape(title)
    return block('video', f'<figure class="fc-video" data-yt="{vid}"><div class="fc-video-frame">'
                 f'<button type="button" aria-label="Play video: {t}"><img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360"></button></div>'
                 f'<figcaption>Video: <a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">{t}</a> by {html.escape(channel)} on YouTube. '
                 'FishCare AI is not affiliated with this channel.</figcaption></figure>')


# ---------------------------------------------------------------- guides
RELATED_RX = re.compile(r'related|continue your|topic guides|keep exploring|explore|series|learning more|keep reading', re.I)


def has_related(s):
    h1 = s.find('<h1')
    foot = s.find('<footer')
    body = s[h1:foot if foot > 0 else None]
    for a, b in reversed([(x - h1, y - h1) for x, y in spans(s, 'aside') if h1 < x < (foot if foot > 0 else len(s))]):
        body = body[:a] + body[b:]
    for h in re.findall(r'<h[23][^>]*>(.*?)</h[23]>', body, re.S):
        if RELATED_RX.search(text(h)):
            return True
    return False


def next_for_guide(path, s, new_related):
    cands = [p for p, _, _ in new_related] if new_related else []
    # links in the last related-looking section
    heads = [m for m in re.finditer(r'<h[23][^>]*>(.*?)</h[23]>', s, re.S) if RELATED_RX.search(text(m.group(1)))]
    if heads:
        seg = s[heads[-1].end(): heads[-1].end() + 6000]
        cands += re.findall(r'href="(/guides/[^"#?]+/)"', seg)
    h1 = s.find('<h1')
    foot = s.find('<footer')
    cands += re.findall(r'href="(/guides/[^"#?]+/)"', s[h1:foot if foot > 0 else None])
    for c in cands:
        if c.startswith('/guides/') and c != path and c != '/guides/' and is_live(c):
            return c, h1_of(c)
    return None


def do_guide(f):
    path = url_of(f)
    if not is_live(path) or path == '/guides/':
        return None
    s0 = open(f, encoding='utf-8').read()
    s = strip_blocks(s0)
    did = []

    # TOC
    if not re.search(r'class="[^"]*\btoc\b', s):
        hs = [h for h in content_h2s(s) if not SKIP_H2.search(text(h[2]))]
        q = [h for h in hs if text(h[2]).endswith('?')]
        if len(q) > 3:
            hs = [h for h in hs if not text(h[2]).endswith('?')]
        if len(hs) >= 4:
            items = []
            for h in hs:
                # re-find the h2 (positions shift as ids are added)
                cur = [c for c in content_h2s(s) if c[2] == h[2]][0]
                s, hid = ensure_id(s, cur)
                items.append((hid, text(h[2])))
            first = content_h2s(s)
            idx = 1 if first and re.search(r'quick|short answer|summary|at a glance|overview', text(first[0][2]), re.I) and len(first) > 1 else 0
            if idx == 1 and items and items[0][0] == first[0][3]:
                items = items[1:]
            s, ok = insert_before_h2(s, idx, toc_block(items))
            if ok:
                did.append('toc')

    # Related reading
    new_rel = []
    if not has_related(s):
        for key, rx, extras in CLUSTERS:
            if re.search(rx, path):
                pool = sorted(p for p in {url_of(g) for g in glob.glob('guides/**/index.html', recursive=True)}
                              if re.search(rx, p) and p != path and p != '/guides/' and is_live(p))
                pool = pool[:5] + [e for e in extras if page_exists(e) and e != path]
                new_rel = [(p,) + title_for(p) for p in pool][:7]
                break
        if not new_rel:
            pool = ['/guides/fish-care-for-beginners/', '/guides/how-to-cycle-a-fish-tank/', '/guides/aquarium-water-parameters/',
                    '/tools/fish-tank-stocking-calculator/', '/tools/water-parameter-checker/']
            new_rel = [(p,) + title_for(p) for p in pool if p != path and page_exists(p)]
        pos = content_end(s)
        if pos and len(new_rel) >= 3:
            s = s[:pos] + related_block(new_rel) + '\n' + s[pos:]
            did.append('related')

    # Video
    if path in VIDEOS:
        s, ok = insert_before_h2(s, 1, video_block(*VIDEOS[path]))
        if ok:
            did.append('video')

    # Symptom form or stocking form (not both)
    if path in SYMPTOM_PAGES:
        s, ok = insert_before_h2(s, 2, symptom_block(SYMPTOM_PAGES[path], 'goldfish' in path))
        if ok:
            did.append('symptom')
    elif path in STOCK_EXTRA or any(k in path for k in STOCK_KEYS):
        s, ok = insert_before_h2(s, 3, stock_block())
        if ok:
            did.append('stock')

    if path in QUIZ_CALLOUTS:
        s, ok = insert_before_h2(s, 4, quiz_block(QUIZ_CALLOUTS[path]))
        if ok:
            did.append('quiz')

    nxt = next_for_guide(path, s, new_rel)
    s = add_assets(s, nxt)
    if nxt:
        did.append('next')
    if s != s0 and not DRY:
        open(f, 'w', encoding='utf-8').write(s)
    return did


# ---------------------------------------------------------------- compatibility
def do_compat(f):
    path = url_of(f)
    pair = path.strip('/').split('/')[1]
    a, b = pair.split('-and-', 1)
    ma, mb = fish_match(a), fish_match(b)
    if not (ma or mb) or not is_live(path):
        return None
    s0 = open(f, encoding='utf-8').read()
    s = strip_blocks(s0)
    fish = [x for x in (ma, mb) if x]
    by_slug = {sl: n for n, sl in FISH}
    names = [by_slug[x] for x in fish]
    blk = compat_block(fish, names)
    anchor = s.find('<!--uplinks:start-->')
    if anchor < 0:
        anchor = s.find('</main>')
    if anchor < 0:
        return None
    s = s[:anchor] + blk + '\n' + s[anchor:]
    # up next: first live pair in "Related Compatibility Guides"
    nxt = None
    i = s.find('Related Compatibility Guides')
    if i > 0:
        for href, label in re.findall(r'<a[^>]+href="(/compatibility/[^"#?]+-and-[^"#?]+/)"[^>]*>(.*?)</a>', s[i:i + 5000], re.S):
            if href != path and is_live(href):
                nxt = (href, h1_of(href))
                break
    s = add_assets(s, nxt)
    if s != s0 and not DRY:
        open(f, 'w', encoding='utf-8').write(s)
    return ['compat'] + (['next'] if nxt else [])


def do_disease(f):
    path = url_of(f)
    if path not in SYMPTOM_PAGES or not is_live(path):
        return None
    s0 = open(f, encoding='utf-8').read()
    s = strip_blocks(s0)
    s, ok = insert_before_h2(s, 1, symptom_block(SYMPTOM_PAGES[path], False))
    s = add_assets(s)
    if s != s0 and not DRY:
        open(f, 'w', encoding='utf-8').write(s)
    return ['symptom'] if ok else None


def do_asset_only(f):
    s0 = open(f, encoding='utf-8').read()
    s = add_assets(strip_blocks(s0))
    if s != s0 and not DRY:
        open(f, 'w', encoding='utf-8').write(s)
    return ['assets']


if __name__ == '__main__':
    from collections import Counter
    c = Counter()
    pages = Counter()
    for f in ASSET_ONLY:
        if os.path.exists(f):
            pages['asset_only'] += 1
            c.update(do_asset_only(f))
    for fn, pat in ((do_guide, 'guides/**/index.html'), (do_compat, 'compatibility/*-and-*/index.html'),
                    (do_disease, 'aquarium-fish-diseases/*/index.html')):
        for f in sorted(glob.glob(pat, recursive=True)):
            r = fn(f)
            if r is not None:
                pages[fn.__name__] += 1
                c.update(r)
    print('pages', dict(pages))
    print('blocks', dict(c))
