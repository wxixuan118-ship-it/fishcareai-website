"""Original explanatory SVG diagrams for the goldfish / telescope guide pages.

Same palette and type scale as assets/guides/telescope-goldfish/eye-signs.svg.
Run directly to (re)write the SVG files.
"""
from pathlib import Path
from html import escape as e
import textwrap

R = Path(__file__).resolve().parent.parent
STYLE = """<style>
.bg{fill:#f1f7fb}.card{fill:#fff;stroke:#d7e5ed;stroke-width:1.2}
.ok{fill:#edf7f1;stroke:#1d7a52;stroke-width:1.6}.warn{fill:#fdf6ec;stroke:#b97514;stroke-width:1.6}
.urgent{fill:#fdeeea;stroke:#c2412d;stroke-width:1.8}.q{fill:#fff;stroke:#17658a;stroke-width:1.6}
.h{font:600 19px system-ui,sans-serif;fill:#123d52}.sub{font:14px system-ui,sans-serif;fill:#597589}
.bh{font:600 15.5px system-ui,sans-serif;fill:#123d52}.t{font:14px system-ui,sans-serif;fill:#20394b}
.tag{font:600 12px system-ui,sans-serif;fill:#17658a;letter-spacing:.06em}.tagu{font:600 12px system-ui,sans-serif;fill:#c2412d;letter-spacing:.06em}
.lbl{font:600 12.5px system-ui,sans-serif;fill:#597589}.arr{stroke:#597589;stroke-width:1.8;fill:none;marker-end:url(#a)}
.sand{fill:#f3e7cf}.water{fill:#e3f1f8;stroke:#17658a;stroke-width:2}.fish{fill:#e8873a}.fish2{fill:#d9762c}
.dash{fill:none;stroke:#17658a;stroke-width:1.6;stroke-dasharray:6 5}.plant{fill:#7fb07a}
.dot{fill:#17658a}.line{stroke:#b9d3e0;stroke-width:3}
</style>"""
DEFS = '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#597589"/></marker></defs>'


def wrap(text, width_px, size=14):
    return textwrap.wrap(text, max(10, int(width_px / (size * 0.53))))


def box(x, y, w, kind, head, body='', tag='', tagcls='tag', min_h=0):
    out, cy = [], y + 22
    lines = []
    if tag:
        lines.append(f'<text class="{tagcls}" x="{x+16}" y="{cy}">{e(tag)}</text>'); cy += 21
    for ln in wrap(head, w - 32, 15.5):
        lines.append(f'<text class="bh" x="{x+16}" y="{cy}">{e(ln)}</text>'); cy += 20
    for ln in wrap(body, w - 32) if body else []:
        lines.append(f'<text class="t" x="{x+16}" y="{cy}">{e(ln)}</text>'); cy += 19
    h = max(min_h, cy - y - 4)
    out.append(f'<rect class="{kind}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>')
    return ''.join(out + lines), h


def arrow(x1, y1, x2, y2, label='', lx=None, ly=None):
    s = f'<path class="arr" d="M{x1} {y1}L{x2} {y2}"/>'
    if label:
        s += f'<text class="lbl" x="{lx if lx is not None else (x1+x2)/2+6}" y="{ly if ly is not None else (y1+y2)/2+4}">{e(label)}</text>'
    return s


def fish(cx, cy, s=1.0, flip=False):
    tr = f'translate({cx},{cy}) scale({-s if flip else s},{s})'
    return (f'<g transform="{tr}"><path class="fish2" d="M-20 0 L-34 -11 L-31 0 L-34 11Z"/>'
            f'<ellipse class="fish" cx="0" cy="0" rx="21" ry="13"/><circle cx="14" cy="-7" r="5.2" fill="#2b3a45"/>'
            f'<circle cx="14" cy="7" r="5.2" fill="#2b3a45"/></g>')


def doc(w, h, title, desc, body, head, sub):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{e(title)}</title>\n<desc id="d">{e(desc)}</desc>\n{STYLE}{DEFS}\n'
            f'<rect class="bg" width="{w}" height="{h}" rx="14"/>'
            f'<text class="h" x="24" y="34">{e(head)}</text><text class="sub" x="24" y="56">{e(sub)}</text>\n{body}\n</svg>\n')


# ------------------------------------------------------------------ tank footprints (to scale)
def tank_footprints():
    k = 3.6  # px per cm
    b = []
    def tank(x, y, L, W, tag, head, line):
        w, h = L * k, W * k
        b.append(f'<rect class="water" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>')
        b.append(f'<text class="tag" x="{x+14}" y="{y+24}">{e(tag)}</text>')
        b.append(f'<text class="bh" x="{x+14}" y="{y+45}">{e(head)}</text>')
        b.append(f'<text class="t" x="{x+14}" y="{y+65}">{e(line)}</text>')
    tank(24, 80, 90, 35, 'ONE ADULT', '90 × 35 cm footprint', '≈ 30 US gal (114 L), 36 cm deep')
    b.append(fish(290, 180, 1.0))
    tank(372, 80, 90, 45, 'COMPATIBLE PAIR', '90 × 45 cm footprint', '≈ 48 US gal (182 L), 45 cm deep')
    b.append(fish(620, 205, 1.0)); b.append(fish(520, 218, 1.0, flip=True))
    tank(24, 280, 120, 60, 'GROUP OF THREE ADULTS', '120 × 60 cm footprint', '≈ 85 US gal (324 L), 45 cm deep')
    b.append(f'<text class="t" x="38" y="365">Practical Fishkeeping example for three adults</text>')
    b.append(fish(300, 420, 1.0)); b.append(fish(200, 455, 1.0, flip=True)); b.append(fish(400, 455, 1.0))
    lg, _ = box(480, 280, 216, 'card', 'How to read this', 'Top view, drawn to scale. Each orange shape is about a 15 cm adult telescope, tail included. Extra height adds litres but not turning room.', min_h=216)
    b.append(lg)
    return doc(720, 520, 'Telescope goldfish tank footprints drawn to scale',
               'Top-down scale drawing of three aquarium footprints: 90 by 35 centimetres for one adult telescope goldfish, 90 by 45 centimetres for a pair, and 120 by 60 centimetres for three adults, each with goldfish shapes at adult size for comparison.',
               ''.join(b), 'Tank footprints for telescope goldfish, to scale', 'Compare the floor area each fish gets, not just the gallon number.')


# ------------------------------------------------------------------ breeding timeline
def breeding_timeline():
    rows = [
        ('WEEKS BEFORE', 'Condition the adults', 'Stable, clean water and a complete varied diet. Set up and cycle the rearing tank now.'),
        ('SPAWNING DAY, OFTEN EARLY MORNING', 'Spawn, then move the eggs', 'Lift mops with eggs into the rearing tank. Check telescope eyes after the chase.'),
        ('ABOUT 2–7 DAYS (WARMER = FASTER)', 'Eggs hatch', 'Remove white, fuzzy eggs. Keep aeration gentle and temperature steady.'),
        ('NEXT 2–3 DAYS', 'Larvae live on their yolk', 'Fry hang on glass and plants. No food is needed until they swim freely.'),
        ('ONCE FREE-SWIMMING', 'Tiny first foods, often', 'Fry food or baby brine shrimp several times a day, with small matched water changes.'),
        ('WEEKS TO MONTHS', 'Grow-out and grading', 'Eyes and colour develop slowly. Separate by size and arrange homes early.'),
    ]
    b = ['<path class="line" d="M52 86V474"/>']
    y = 76
    for tag, head, body in rows:
        b.append(f'<circle class="dot" cx="52" cy="{y+20}" r="8"/>')
        bx, h = box(80, y, 616, 'card', head, body, tag=tag)
        b.append(bx); y += h + 12
    H = y + 12
    return doc(720, H, 'Telescope goldfish breeding timeline from conditioning to grow-out',
               'Vertical timeline with six stages: conditioning adults, spawning day, eggs hatching in about two to seven days, larvae living on yolk for two to three days, first foods once free-swimming, and grow-out over weeks to months.',
               ''.join(b), 'From spawn to juvenile: what happens when', 'Timings vary with temperature; use them to plan, not as deadlines.')


# ------------------------------------------------------------------ feeding station
def feeding_station():
    b = ['<rect class="water" x="24" y="76" width="672" height="270" rx="10"/>',
         '<rect class="sand" x="26" y="300" width="668" height="44" rx="6"/>',
         '<text class="lbl" x="40" y="96">BACK GLASS</text><text class="lbl" x="40" y="336">FRONT GLASS</text>']
    for px in (180, 220, 570, 610):
        b.append(f'<path class="plant" d="M{px} 120 q-14 -22 0 -36 q14 14 0 36z"/><path class="plant" d="M{px+16} 124 q-12 -20 4 -32 q10 16 -4 32z"/>')
    b.append('<text class="t" x="256" y="112">Smooth plants and decor kept to the back</text>')
    b.append('<circle class="dash" cx="130" cy="262" r="58"/><text class="bh" x="84" y="178">Telescope</text><text class="bh" x="84" y="196">feeding spot</text>')
    b.append(fish(130, 282, 0.9))
    b.append('<circle class="dash" cx="590" cy="262" r="52"/><text class="bh" x="546" y="200">Second spot</text>')
    b.append(fish(570, 282, 0.8, flip=True)); b.append(fish(615, 262, 0.8, flip=True))
    b.append('<path class="arr" d="M220 200H500"/><path class="arr" d="M500 216H220"/><text class="t" x="290" y="196">Open swimming lane</text>')
    b.append('<rect x="640" y="80" width="40" height="34" rx="6" fill="#597589"/><text class="t" x="520" y="140">Baffled outlet</text>')
    steps = ['1  Feed at the same spot and time each day',
             '2  Release food close to the telescope and watch it eat',
             '3  Feed faster fish at the second spot first',
             '4  Remove leftovers after a few minutes']
    y = 372
    for s in steps:
        b.append(f'<text class="t" x="34" y="{y}">{e(s)}</text>'); y += 22
    return doc(720, y + 8, 'Telescope goldfish feeding station layout',
               'Top view of an aquarium with a marked telescope feeding spot near the front left on clear sand, a second feeding spot for faster companions at the right, decor kept to the back, an open swimming lane and a baffled filter outlet, followed by four feeding steps.',
               ''.join(b), 'A feeding station a slow, short-sighted fish can use', 'Top view of the tank, with the routine that goes with it.')


# ------------------------------------------------------------------ generic decision chain
def chain(start, steps, H_pad=16):
    """start: (head, body); steps: list of (question, kind, side_head, side_body)."""
    b = []
    s, h = box(24, 76, 330, 'card', start[0], start[1]); b.append(s)
    y = 76 + h
    for q, kind, sh, sb in steps:
        y0 = y + 34
        b.append(arrow(189, y + 2, 189, y0 - 2, 'no' if b and len(b) > 1 else '', 197, y + 22))
        qb, qh = box(24, y0, 330, 'q', q); b.append(qb)
        sbx, sh_ = box(396, y0, 300, kind, sh, sb); b.append(sbx)
        b.append(arrow(354, y0 + 26, 394, y0 + 26, 'yes', 360, y0 + 18))
        y = y0 + max(qh, sh_)
    return b, y + H_pad


def swim_bladder_flow():
    b, H = chain(('New floating, sinking or tilting', 'Note when it started and film normal swimming.'), [
        ('Ammonia, nitrite or temperature out of range?', 'warn', 'Fix the water first', 'Matched, conditioned water changes; retest daily.'),
        ('Starts after meals and eases within hours?', 'ok', 'Adjust feeding', 'Smaller portions, sinking food, slower pace.'),
        ('Swelling, raised scales, laboured breathing or several sick fish?', 'urgent', 'Urgent: contact a fish vet now', 'Do not wait for home remedies.'),
        ('Still present after a few days, or worse?', 'warn', 'Book a fish vet', 'Bring video, water results and diet notes.'),
    ])
    return doc(720, H, 'Telescope goldfish buoyancy problem decision path',
               'Decision flowchart for a telescope goldfish that floats, sinks or tilts: check water first, then whether the problem follows meals, then urgent signs such as swelling or laboured breathing, then whether it persists, with the action for each yes answer.',
               ''.join(b), 'Floating, sinking or tilting: what to check first', 'Work down the left column; a yes sends you right.')


def not_eating_flow():
    b = []
    s, h = box(160, 72, 400, 'card', 'Offer a small sinking portion and watch', 'Distract faster fish at the other end first.'); b.append(s)
    y = 72 + h + 40
    cols = [('Approaches but misses', 'Check for new eye cloudiness, decor changes and faster companions.', 'q'),
            ('Takes food, then spits it out', 'Try smaller or softer pieces; look at the mouth and gills.', 'q'),
            ('Ignores food entirely', 'Test water now and watch breathing, swelling and bottom sitting.', 'warn')]
    hs = []
    for i, (hd, bd, k) in enumerate(cols):
        x = 24 + i * 228
        b.append(arrow(360, 72 + h + 2, x + 105, y - 4))
        bx, bh = box(x, y, 210, k, hd, bd); b.append(bx); hs.append(bh)
    y += max(hs) + 24
    u, uh = box(24, y, 672, 'urgent', 'At any point: collapse, gasping, rapid swelling or several sick fish', 'Contact an aquatic vet promptly rather than waiting through more missed meals.', tag='URGENT', tagcls='tagu')
    b.append(u)
    return doc(720, y + uh + 18, 'Telescope goldfish not eating decision guide',
               'Flowchart that starts with offering a small sinking portion, then splits into three responses: approaches but misses, takes food then spits it out, or ignores food, each with what to check, plus an urgent box for collapse, gasping or rapid swelling.',
               ''.join(b), 'Why is it not eating? Watch one small meal', 'What the fish does with the food points to what to check.')


def disease_triage():
    b = []
    steps = [('1  Observe and record', 'Appetite, breathing, swimming, skin and fins. Are other fish affected?'),
             ('2  Test the water', 'Ammonia, nitrite, pH and temperature before any treatment.'),
             ('3  Correct water; separate if needed', 'Use a hospital tank with mature filter media, not a bare bucket.'),
             ('4  Get a diagnosis, then treat', 'Photos, video and your notes help a fish vet confirm the cause.')]
    y = 76
    for i, (hd, bd) in enumerate(steps):
        bx, h = box(24, y, 400, 'card', hd, bd); b.append(bx)
        if i < len(steps) - 1:
            b.append(arrow(224, y + h + 2, 224, y + h + 24))
        y += h + 26
    lines = ['Laboured or rapid breathing', 'Several fish sick at once', 'Bleeding or open ulcers', 'Severe swelling or raised scales', 'Collapse or rapid decline']
    ub = [f'<rect class="urgent" x="448" y="76" width="248" height="{y-102}" rx="12"/>',
          '<text class="tagu" x="464" y="100">SKIP AHEAD</text>', '<text class="bh" x="464" y="122">Get help now if you see:</text>']
    yy = 150
    for ln in lines:
        ub.append(f'<circle cx="472" cy="{yy-5}" r="4" fill="#c2412d"/><text class="t" x="484" y="{yy}">{e(ln)}</text>'); yy += 28
    b += ub
    return doc(720, y + 6, 'Telescope goldfish disease triage steps',
               'Four numbered steps for a sick telescope goldfish: observe and record, test the water, correct water and separate if needed, and get a diagnosis before treating, alongside a red box listing urgent signs such as laboured breathing, several sick fish, ulcers, severe swelling and collapse.',
               ''.join(b), 'A sick telescope: the order that avoids wasted treatments', 'Most mistakes come from medicating before step 2.')


def companion_screening():
    b, H = chain(('Proposed companion species', 'Use the exact species, not the shop group name.'), [
        ('Small enough to fit in an adult goldfish mouth?', 'urgent', 'Keep separately', 'It will likely be eaten, sooner or later.'),
        ('Needs tropical heat or fast, high-flow water?', 'warn', 'Keep separately', 'A permanent compromise suits neither fish.'),
        ('Much faster, a fin-nipper or a skin-rasper?', 'warn', 'Keep separately', 'Slow fancy goldfish lose food and fins.'),
        ('Cannot cope with a heavy waste load?', 'warn', 'Keep separately', 'Goldfish water is not community-tank water.'),
    ])
    b.append(arrow(189, H - 14, 189, H + 18, 'no', 197, H + 6)); H += 20
    ok, oh = box(24, H, 672, 'ok', 'Passed every gate: trial it with a backup tank ready', 'Quarantine first, then watch every meal for the first weeks.')
    b.append(ok)
    return doc(720, H + oh + 18, 'Goldfish companion screening gates',
               'Flowchart for screening a goldfish tank mate: four questions about mouth size, temperature and flow needs, speed and nipping, and waste tolerance; any yes means keep the species separately, and passing all four means a monitored trial with a backup tank.',
               ''.join(b), 'Four gates every goldfish companion must pass', 'One yes on the left is enough to keep the species apart.')


FILES = {
    'assets/guides/telescope-goldfish/tank-footprints.svg': tank_footprints,
    'assets/guides/telescope-goldfish/breeding-timeline.svg': breeding_timeline,
    'assets/guides/telescope-goldfish/feeding-station.svg': feeding_station,
    'assets/guides/telescope-goldfish/buoyancy-decision.svg': swim_bladder_flow,
    'assets/guides/telescope-goldfish/disease-triage.svg': disease_triage,
    'assets/guides/telescope-goldfish/not-eating-decision.svg': not_eating_flow,
    'assets/guides/goldfish/companion-screening.svg': companion_screening,
}

if __name__ == '__main__':
    import re
    for rel, fn in FILES.items():
        s = fn()
        (R / rel).write_text(s)
        w, h = re.search(r'viewBox="0 0 (\d+) (\d+)"', s).groups()
        print(rel, w, h)
