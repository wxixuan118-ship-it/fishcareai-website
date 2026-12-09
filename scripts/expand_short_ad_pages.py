"""Add useful sections to the five pages that sat under the 650-word ad gate.

Idempotent: each block is wrapped in <!-- adgate-expand:start/end --> and is
replaced on re-run. Guide pages get new <h2> sections before the FAQ (plus
TOC entries); compatibility pair pages get a new card before Species Profiles.
"""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
S, E = '<!-- adgate-expand:start -->', '<!-- adgate-expand:end -->'
TS, TE = '<!-- adgate-expand-toc:start -->', '<!-- adgate-expand-toc:end -->'

def items(rows):
    return '<div class="list">' + ''.join(f'<div class="item"><strong>{t}</strong><p>{d}</p></div>' for t, d in rows) + '</div>'

def points(rows):
    return ''.join(f'<div class="point point-ok"><span class="point-icon" aria-hidden="true">💡</span><span><strong>{t}</strong> {d}</span></div>' for t, d in rows)

def table(head, rows):
    return ('<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')

GUIDES = {
 'guides/fish-care-kit': [
  ('kit-by-setup', 'Fish care kit checklist by setup',
   '<p>A kit for a betta bowl and a kit for a koi pond share the basics, but the extras change with water volume and the fish you keep. Start with the must-haves for your setup and add the second column as the tank grows.</p>' +
   table(['Setup', 'Must-have', 'Worth adding'], [
    ['Betta or small tank (5–10 gal)', 'Conditioner, liquid test kit, thermometer, small siphon, 1–2 gallon bucket', 'Spare heater of the same wattage, small battery air pump'],
    ['Community tank (20–55 gal)', 'Conditioner, liquid test kit, gravel vacuum, 5-gallon bucket, thermometer', 'Spare sponge filter kept running in the tank, quarantine tub'],
    ['Large or cichlid tank (75+ gal)', 'Water-change hose that runs to a sink, large net, conditioner dosed by full volume', 'Spare heater, backup air pump, extra filter media'],
    ['Outdoor pond', 'Pond test kit with KH, pond net, dechlorinator sized for the pond', 'Aerator, pond thermometer for deciding when to stop feeding in autumn'],
   ])),
  ('storing-and-restocking', 'Storing and restocking the kit',
   items([
    ('Keep it dry and in one box.', 'Store the kit in a lidded box away from the tank hood, heaters and direct sun. Humidity and heat shorten the life of food and test reagents.'),
    ('Check dates twice a year.', 'Liquid test reagents and many conditioners carry an expiry date. An expired reagent can read "0 ppm ammonia" when the water is not safe.'),
    ('Keep a seeded spare filter.', 'A sponge filter that lives in your main tank carries beneficial bacteria, so a hospital tank set up with it starts with filtration that already works.'),
    ('Restock before you run out.', 'Replace conditioner and test bottles when they reach about a quarter full, so a weekend emergency never finds the kit empty.'),
   ])),
 ],
 'guides/how-to-take-care-of-a-fish-for-kids': [
  ('weekly-chart', 'A weekly fish care chart for kids',
   '<p>A simple chart on the fridge turns fish care into a routine kids can follow. Each job has a kid part and an adult part, so the fish stay safe while the child learns.</p>' +
   table(['When', 'Kid job', 'Adult job'], [
    ['Every day', 'Say hello, count the fish, check they swim and eat', 'Measure the food portion'],
    ['Every day', 'Read the thermometer and write the number down', 'Fix the heater if the number changes'],
    ['Once a week', 'Wipe the outside glass with a dry cloth', 'Test the water and do a partial water change'],
    ['Once a week', 'Add measured conditioner to the new water with help', 'Check the new water is the same temperature'],
    ['Once a month', 'Help rinse the filter sponge in old tank water', 'Check the filter, plugs and cables'],
   ])),
  ('tell-an-adult', 'Signs to tell an adult right away',
   items([
    ('A fish is gasping at the surface.', 'This can mean low oxygen or dirty water. An adult should test the water and check the filter is running.'),
    ('White spots, fuzzy patches or torn fins.', 'These can be signs of illness or fighting. An adult can look up the symptom and decide whether the fish needs a separate tank.'),
    ('A fish is not eating for two days.', 'Healthy fish usually come to the front at feeding time. Skipping meals is an early clue that something is wrong.'),
    ('The water looks cloudy or smells bad.', 'Cloudy or smelly water often means leftover food or waste. Kids can help by feeding less; adults handle the water change.'),
   ])),
 ],
 'guides/fish-care-chart': [
  ('reading-the-columns', 'What each column in the chart means',
   items([
    ('Minimum home', 'The smallest tank or pond that suits an adult fish of that species. Buy for the adult size, not the size in the store.'),
    ('Temperature', 'The comfortable range in °F. Fish you keep together need ranges that overlap by a few degrees, so the heater can sit in the middle.'),
    ('Group needs', 'Whether the fish lives alone, in pairs or in a school. Schooling fish kept in too small a group are often stressed and hide.'),
    ('Care level', 'How forgiving the fish is of beginner mistakes. "Beginner" fish still need a cycled tank; "Advanced" fish need very stable water.'),
   ])),
  ('worked-example', 'Worked example: picking fish for a 20-gallon tank',
   '<p>Start with the "Minimum home" column: betta, zebra danio, molly and swordtail all fit a 20-gallon tank on size. Then compare temperatures. Zebra danios (64–75°F) and bettas (76–81°F) have no overlap, so they should not share a tank. Mollies (75–80°F) and swordtails (72–79°F) overlap at 75–79°F and both prefer harder water, so they are a natural match.</p>' +
   '<p>Group needs decide the final stocking. Both are livebearers that do best in groups with more females than males, and both breed readily. A 20-gallon tank suits one of these groups; keeping both together is more comfortable in a 29-gallon or larger tank. Check the full species guides before buying, because the chart cannot show temperament or breeding plans.</p>'),
 ],
}

PAIRS = {
 'compatibility/koi-and-turtles': ('Better options than mixing koi and turtles',
   points([
    ('Separate systems are the only safe setup.', 'A divider or fenced corner rarely works: turtles climb, dig and push through barriers, and one shared filter means one shared water quality problem.'),
    ('Turtles need different water.', 'Slider turtles need a dry basking spot, UVB lighting and warmer water, while koi do best in cool, well-oxygenated water. Turtles also produce heavy waste that a koi filter is not sized for.'),
    ('Koi pond companions that work.', 'Single-tail goldfish such as comets and shubunkins share the koi temperature range and are too fast for koi to bully. Japanese trapdoor snails tolerate pond winters and help with leftover food.'),
    ('Never release a turtle into a pond or lake.', 'Red-eared sliders are invasive in many regions, and releasing them is illegal in many areas. Contact a local reptile rescue if you can no longer keep one.'),
   ])),
 'compatibility/koi-and-pleco': ('Algae control in a koi pond without a pleco',
   points([
    ('Plecos do not survive pond winters.', 'Common plecos need 74–80°F water. Most outdoor ponds drop well below that in autumn, so a pleco added in summer is unlikely to make it through the year.'),
    ('Shade and plants starve algae.', 'Water lilies and floating plants that shade part of the surface cut the light algae needs and use the same nutrients.'),
    ('UV clarifiers clear green water.', 'A UV clarifier sized for the pond volume clumps single-cell algae so the filter can remove it, without adding another animal.'),
    ('Feed less and filter more.', 'Most pond algae grows on nutrients from uneaten food and koi waste. Feeding only what the koi finish in a few minutes, plus good mechanical filtration, does more than any algae eater.'),
    ('Cold-hardy helpers.', 'Japanese trapdoor snails survive cold winters and graze on soft algae and leftover food. Koi kept indoors as juveniles can share a tank with a bristlenose pleco for a while, but will outgrow it.'),
   ])),
}

def upsert(html, block, anchor_re, where='before'):
    html = re.sub(re.escape(S) + r'.*?' + re.escape(E), '', html, flags=re.S)
    m = re.search(anchor_re, html)
    if not m: raise SystemExit('anchor not found: ' + anchor_re)
    i = m.start()
    return html[:i] + S + block + E + '\n' + html[i:]

for rel, secs in GUIDES.items():
    p = ROOT / rel / 'index.html'; h = p.read_text()
    block = ''.join(f'<h2 id="{i}">{t}</h2>{body}' for i, t, body in secs)
    h = upsert(h, block, r'<h2 id="faq">')
    h = re.sub(re.escape(TS) + r'.*?' + re.escape(TE), '', h, flags=re.S)
    toc = TS + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in secs) + TE
    h = h.replace('<li><a href="#faq">FAQ</a></li>', toc + '<li><a href="#faq">FAQ</a></li>', 1)
    t0 = h.find('On this page ('); t1 = h.find('</details>', t0)
    n = h[t0:t1].count('<li><a href="#')
    h = h[:t0] + re.sub(r'On this page \(\d+ sections\)', f'On this page ({n} sections)', h[t0:], count=1)
    p.write_text(h); print('updated', rel)

for rel, (title, body) in PAIRS.items():
    p = ROOT / rel / 'index.html'; h = p.read_text()
    block = f'<div class="card">\n      <h2>{title}</h2>\n      {body}\n    </div>\n\n    '
    h = upsert(h, block, r'<div class="card">\s*<h2>Species Profiles')
    p.write_text(h); print('updated', rel)
