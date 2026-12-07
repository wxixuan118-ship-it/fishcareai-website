"""Expand 7 borderline-thin goldfish guide pages (Dec 2026 audit: 476-499 words).

Adds one table section and two practical FAQs per page to the live HTML
(FAQPage schema kept identical to the visible FAQ) and mirrors the same
content into the cluster JSON so a later regeneration keeps it.
Idempotent: pages that already contain the new section id are skipped.
"""
from pathlib import Path
import html, json, re

R = Path(__file__).resolve().parent.parent
NEW_DATE = '2026-12-07'
NEW_DATE_TXT = 'December 7, 2026'
e = html.escape


def table(head, rows):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


T = 'guides/telescope-goldfish-care/'
PAGES = {
 # ------------------------------------------------------------------ tank-size
 T + 'tank-size': dict(json='telescope', slug='tank-size', sections=[(
  'planning-table', 'Telescope tank size by number of fish',
  table(['Stocking', 'Starting volume', 'Footprint priority', 'Practical note'], [
   ['One adult telescope', 'About 30 US gal (114 L)', 'Length and width before height', 'Leave a clear lane so the fish can turn without touching decor'],
   ['Compatible pair', '40–50 US gal (151–189 L)', 'Broad front-to-back depth', 'Feed at two spots so neither fish loses its share'],
   ['Group of three adults', 'About 324 L (85 US gal)', '120 × 60 cm, as in the Practical Fishkeeping example', 'Add filtration capacity and maintenance time with each fish'],
   ['Juveniles growing out', 'Plan for adult size from the start', 'Same as the adult plan', 'Upgrade before crowding or rising nitrate appears, not after'],
  ]) + '<p>These figures are planning allowances for slow, fancy telescopes rather than legal minimums. A tank that meets the volume but has a narrow footprint, sharp decor or a strong current can still fail the eye-safety checks above.</p>')],
  faq=[
   ('How many telescope goldfish can go in a 40 gallon tank?', 'Treat 40 US gallons as a starting point for one compatible pair, not a group. A third adult needs a substantially larger footprint, such as the 120 × 60 cm example, plus extra filtration.'),
   ('What size filter does a telescope goldfish tank need?', 'There is no single turnover figure. Choose a filter with generous biological media for the full tank volume, then baffle or spread the outflow so a slow telescope is not pushed around.'),
  ]),
 # ------------------------------------------------------------------ breeding
 T + 'breeding': dict(json='telescope', slug='breeding', sections=[(
  'checklist', 'Telescope breeding checklist by stage',
  table(['Stage', 'What to prepare', 'Common mistake'], [
   ['Conditioning adults', 'Stable cycled water, a complete varied diet and room to separate fish', 'Forcing spawning with abrupt temperature swings'],
   ['Spawning', 'Spawning mops or fine-leaved plants and smooth decor that cannot catch the eyes', 'Leaving a telescope with a male that chases it to exhaustion'],
   ['Eggs', 'A separate cycled tank with matched water and gentle aeration', 'Moving eggs into an unfiltered bowl or bucket'],
   ['Fry', 'Tiny, frequent portions, a mature sponge filter and careful siphoning', 'Overfeeding until leftovers foul the water'],
   ['Juveniles', 'Size grading, extra tank space and homes arranged in advance', 'Keeping more young fish than you can house as adults'],
  ]) + '<p>Work through the stages before the first spawn rather than during it. Most breeding problems in telescopes come from rushing: fish spawn unexpectedly, eggs end up in poor water and growing fry outpace the available space.</p>')],
  faq=[
   ('How many eggs does a telescope goldfish lay?', 'A single spawning can produce hundreds of eggs or more. That is why rearing space, food and rehoming plans should be ready before you encourage breeding.'),
   ('Should I separate male and female telescope goldfish?', 'Separation is not routinely required. Move fish apart if chasing becomes persistent, causes injury or leaves the female unable to rest or feed.'),
  ]),
 # ------------------------------------------------------------------ feeding
 T + 'feeding': dict(json='telescope', slug='feeding', sections=[(
  'formats', 'Food formats compared for telescopes',
  table(['Format', 'Why it helps', 'What to watch'], [
   ['Small sinking pellets', 'Stay where a slow, poorly sighted fish can find them', 'Pellet size must fit the mouth; remove any left on the bottom'],
   ['Complete gel food', 'Soft, easy to place in a dish and easy to see being eaten', 'Choose a nutritionally complete recipe and remove leftovers promptly'],
   ['Floating pellets or flakes', 'Widely available and easy to portion', 'Faster companions often eat them before the telescope finds them'],
   ['Thawed frozen foods', 'Add variety and encourage reluctant feeders', 'Thaw fully and use as an occasional addition, not the staple'],
   ['Blanched vegetables', 'Low-calorie variety and fibre', 'Not a complete diet; remove uneaten pieces the same day'],
  ]) + '<p>Many keepers combine one complete sinking staple with small, occasional extras. Whatever format you choose, judge success by whether the telescope itself eats, not by whether the food disappears.</p>')],
  faq=[
   ('How much should I feed a telescope goldfish?', 'Start with a small portion it finishes within about two minutes, once or twice a day. Adjust using body condition, water tests and how much the telescope actually eats.'),
   ('Can telescope goldfish eat tropical fish flakes?', 'They can eat them, but a complete goldfish food is the better staple. Floating flakes are also harder for a telescope to find than sinking pellets or gel food.'),
  ]),
 # ------------------------------------------------------------------ swim-bladder
 T + 'swim-bladder': dict(json='telescope', slug='swim-bladder', sections=[(
  'signs-table', 'Buoyancy signs and how urgent they are',
  table(['What you see', 'Check first', 'Urgency'], [
   ['Floats after meals, then recovers', 'Meal size, food format and how fast the fish eats', 'Monitor and review feeding'],
   ['Persistent floating or upside down', 'Water tests, onset date and a short video', 'Seek fish veterinary advice'],
   ['Sinks and struggles to rise', 'Ammonia, nitrite, oxygen, breathing and weakness', 'Prompt assessment'],
   ['Swelling with raised scales', 'View from above, appetite and breathing', 'Urgent veterinary help'],
   ['Long-standing mild tilt in a fancy fish', 'Whether it still eats and rests normally', 'Monitor for any new change'],
  ]) + '<p>The table is a triage aid, not a diagnosis. A sign that is getting worse moves up a level, and any buoyancy change that appears together with laboured breathing or several sick fish should be treated as urgent.</p>')],
  faq=[
   ('Can a telescope goldfish recover from swim bladder problems?', 'Some fish recover once a correctable water or feeding problem is fixed. Others have anatomical or internal causes that need ongoing management, so the outlook depends on the cause.'),
   ('Should I lower the water level for a floating goldfish?', 'Only under professional guidance and only in a filtered, stable setup. Lower water can help some fish reach food, but it does not treat the underlying cause.'),
  ]),
 # ------------------------------------------------------------------ diseases
 T + 'diseases': dict(json='telescope', slug='diseases', sections=[(
  'signs', 'Common telescope disease signs at a glance',
  table(['Sign', 'Possible causes to consider', 'Sensible first step'], [
   ['Frayed or shortened fins', 'Nipping, abrasion, poor water or infection', 'Test water, remove sharp decor and take dated photos'],
   ['Scattered white spots', 'Ich, breeding tubercles or other skin changes', 'Note distribution and behaviour; seek an examination'],
   ['Cloudy or swollen eye', 'Injury, poor water or infection', 'Check decor and follow the eye problems guide'],
   ['Red streaks in fins', 'Poor water, stress or infection', 'Test ammonia and nitrite immediately'],
   ['Rubbing against surfaces', 'Parasites or water irritants', 'Test water and watch the whole group'],
   ['Rapid gill movement', 'Low oxygen, gill disease or toxins', 'Increase aeration, test water and act promptly'],
  ]) + '<p>Several signs share the same first step because water problems cause or worsen many conditions. Treat the table as a way to organise observations before speaking to a vet, not as a list of matching cures.</p>')],
  faq=[
   ('Can I use aquarium salt for telescope goldfish?', 'Salt is used in some specific protocols, but it is not a universal cure and can harm fish or plants when misused. Use it only for an identified purpose with measured dosing.'),
   ('How long should I quarantine a new telescope goldfish?', 'Several weeks of observation in a separate cycled tank is a common practice. Extend the period if the newcomer shows any sign of illness before mixing fish or equipment.'),
  ]),
 # ------------------------------------------------------------------ not-eating
 T + 'not-eating': dict(json='telescope', slug='not-eating', sections=[(
  'first-48-hours', 'A practical log for the first 48 hours',
  table(['When', 'What to do', 'What to record'], [
   ['First hour', 'Test ammonia, nitrite, temperature and pH; check filter flow and aeration', 'Readings and any equipment fault'],
   ['Same day', 'Offer one small sinking portion with faster companions distracted', 'Whether it approaches, misses, spits out or ignores food'],
   ['Days 1–2', 'Repeat small observed meals, remove leftovers and retest water', 'Appetite, droppings, breathing and resting position'],
   ['At any point', 'Contact an aquatic vet for collapse, laboured breathing or rapid swelling', 'A short video and the timeline so far'],
  ]) + '<p>A written log turns a vague worry into evidence. It shows whether the fish is improving, whether a water fix helped and which detail a veterinarian should look at first.</p>')],
  faq=[
   ('How long can a telescope goldfish go without eating?', 'Healthy adults can tolerate short gaps, but a sudden refusal is a symptom to investigate rather than a period to wait out. Act promptly if other signs appear.'),
   ('Why does my telescope goldfish spit out its food?', 'Food that is too large, too hard or unfamiliar is often spat out. Try smaller or softer pieces, and seek advice if spitting comes with breathing or mouth changes.'),
  ]),
 # ------------------------------------------------------------------ tank-mate-groups
 'guides/goldfish-care/tank-mate-groups': dict(json='goldfish', slug='tank-mate-groups', sections=[
  ('traits', 'Traits of a safer goldfish companion',
   table(['Trait to look for', 'Why it matters'], [
    ['Similar swimming speed', 'Slow fancy goldfish lose food to fast, darting fish'],
    ['Too large to be swallowed', 'Adult goldfish eat almost anything that fits in their mouth'],
    ['Same long-term temperature range', 'Goldfish are cool-water fish; a permanent compromise suits neither species'],
    ['No fin-nipping or rasping', 'Long fins and fancy eyes are easy targets, and some plecos rasp skin'],
    ['Tolerates a heavy waste load', 'Goldfish produce more waste than most community fish'],
    ['No special flow or water needs', 'Hillstream loaches, for example, need fast, highly oxygenated water'],
   ]) + '<p>A companion that fails any one of these checks is a poor long-term match, even if it looks peaceful in a shop tank.</p>'),
  ('introduce', 'Introducing a companion safely',
   '<p>Quarantine the newcomer in a separate cycled tank and watch it eat before mixing. After the move, check every fish at each meal for the first weeks: missed food, clamped fins or new marks are early warnings. Keep the quarantine tank running as a fallback so you can separate fish the same day if the pairing fails.</p>'),
  ],
  faq=[
   ('Can goldfish live with tropical fish?', 'Most tropical community fish are a poor match. Goldfish prefer cooler water, produce heavy waste and may eat small fish, so long-term compromises usually fail one species.'),
   ('Can goldfish live with snails or shrimp?', 'Shrimp are usually eaten and are better kept separately. Some large snails can work, but small snails may be swallowed, so check the exact species first.'),
  ],
  rename_faq=True),
}


def patch_html(rel, cfg):
    f = R / rel / 'index.html'
    t = f.read_text()
    first_id = cfg['sections'][0][0]
    if f'<section id="{first_id}">' in t:
        return 'skip (already patched)'
    sec_html = ''.join(f'<section id="{sid}"><h2>{e(h)}</h2>{body}</section>' for sid, h, body in cfg['sections'])
    assert t.count('<section id="faq">') == 1
    t = t.replace('<section id="faq">', sec_html + '<section id="faq">', 1)
    details = ''.join(f'<details open><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in cfg['faq'])
    assert t.count('</section><section id="sources">') == 1
    t = t.replace('</section><section id="sources">', details + '</section><section id="sources">', 1)
    toc = ''.join(f'<a href="#{sid}">{e(h)}</a>' for sid, h, _ in cfg['sections'])
    faq_link = re.search(r'<a href="#faq">[^<]*</a>', t)
    t = t[:faq_link.start()] + toc + t[faq_link.start():]
    if cfg.get('rename_faq'):
        t = t.replace('<h2>Frequently asked question</h2>', '<h2>Frequently asked questions</h2>', 1)
        t = t.replace('<a href="#faq">Frequently asked question</a>', '<a href="#faq">Frequently asked questions</a>', 1)
    # FAQPage schema
    m = re.search(r'<script type="application/ld\+json">(\{[^<]*"FAQPage"[^<]*\})</script>', t)
    schema = json.loads(m.group(1))
    schema['mainEntity'] += [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in cfg['faq']]
    t = t[:m.start(1)] + json.dumps(schema) + t[m.end(1):]
    # dates
    t = re.sub(r'"dateModified": "\d{4}-\d{2}-\d{2}"', f'"dateModified": "{NEW_DATE}"', t)
    if 'Updated <time' in t:
        t = re.sub(r'Updated <time datetime="[^"]+">[^<]+</time>', f'Updated <time datetime="{NEW_DATE}">{NEW_DATE_TXT}</time>', t, count=1)
    else:
        t = re.sub(r'(<p class="meta">[^\n]*?)<time datetime="[^"]+">[^<]+</time>', rf'\1<time datetime="{NEW_DATE}">{NEW_DATE_TXT}</time>', t, count=1)
    f.write_text(t)
    return 'patched'


def patch_json(cfg_by_file):
    for name, items in cfg_by_file.items():
        f = R / f'data-pipeline/{name}-cluster.json'
        d = json.loads(f.read_text())
        for cfg in items:
            p = next(x for x in d['pages'] if x['slug'] == cfg['slug'])
            faq = p['faq'] if isinstance(p['faq'][0], list) else [p['faq']]
            if cfg['sections'] and any(s[0] == cfg['sections'][0][0] for s in p['sections']):
                continue
            if not cfg['sections'] and (not cfg['faq'] or any(q == cfg['faq'][0][0] for q, _ in faq)):
                continue
            p['sections'] += [list(s) for s in cfg['sections']]
            p['faq'] = faq + [list(x) for x in cfg['faq']]
            p['updated'] = NEW_DATE
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1))


def patch_sitemap(rels):
    f = R / 'sitemaps/guides.xml'
    t = f.read_text()
    for rel in rels:
        loc = f'https://www.fishcareai.com/{rel}/'
        t = re.sub(rf'(<loc>{re.escape(loc)}</loc>\s*<lastmod>)[^<]+', rf'\g<1>{NEW_DATE}', t)
    f.write_text(t)


if __name__ == '__main__':
    by_file = {}
    for rel, cfg in PAGES.items():
        print(rel, patch_html(rel, cfg))
        by_file.setdefault(cfg['json'], []).append(cfg)
    patch_json(by_file)
    patch_sitemap(PAGES)
