"""Top-up pass (Dec 2026): lift the 7 goldfish guide pages past 1500 article words.

Run after expand_thin_goldfish_pages_v2.py. Idempotent (skips pages that already
contain the first new section id).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from expand_thin_goldfish_pages import patch_html, patch_json  # noqa: E402
from expand_thin_goldfish_pages_v2 import callout  # noqa: E402

T = 'guides/telescope-goldfish-care/'

PAGES = {
T + 'tank-size': dict(json='telescope', slug='tank-size', sections=[
 ('equipment', 'Equipment checklist and ongoing upkeep',
  '<ul>'
  '<li><strong>Tank and stand</strong> rated for the filled weight, plus a lid.</li>'
  '<li><strong>Filter</strong> with plenty of biological media, and a sponge guard for the intake.</li>'
  '<li><strong>Liquid test kit</strong> for ammonia, nitrite, nitrate and pH, and a thermometer.</li>'
  '<li><strong>Water conditioner</strong>, a dedicated bucket and a gravel siphon.</li>'
  '<li><strong>Air pump and stone</strong> if surface movement is weak.</li>'
  '<li><strong>Spare sponge filter</strong> kept running for emergencies or quarantine.</li>'
  '</ul>'
  '<p>Budget time as well as money. A typical weekly routine of testing, a partial water change and a quick siphon takes around half an hour to an hour for a single tank. Larger tanks are not much more work per week, and their water stays stable for longer between changes.</p>'),
 ],
 faq=[
  ('Is a bigger tank harder to maintain?', 'Not usually. A larger volume dilutes waste and changes temperature more slowly, so it is often more forgiving. Water changes take a little longer, but problems develop less suddenly.'),
 ]),

T + 'breeding': dict(json='telescope', slug='breeding', sections=[
 ('rearing-tank', 'Setting up the rearing tank',
  '<ol>'
  '<li><strong>Choose a separate tank</strong> with a large, flat footprint and shallow-to-moderate water.</li>'
  '<li><strong>Use a mature sponge filter</strong> that has run in an established tank, so fry are not sucked in.</li>'
  '<li><strong>Match temperature and water</strong> to the spawning tank before moving the eggs.</li>'
  '<li><strong>Keep the base bare</strong> so uneaten food and dead eggs are easy to see and siphon.</li>'
  '<li><strong>Cover the tank</strong> to reduce dust, temperature swings and evaporation.</li>'
  '</ol>'),
 ('grading', 'Grading fry as they grow',
  '<p>Goldfish fry grow at different rates, and larger siblings can outcompete or even eat much smaller ones. Grading means sorting fry by size into separate containers so each group can feed well.</p>'
  '<ul>'
  '<li>Move the largest fry out first, rather than chasing tiny ones with a net.</li>'
  '<li>Increase tank space as the total mass of fish grows, not just their number.</li>'
  '<li>Watch body shape and swimming; fry that struggle to swim may need separate, gentle care.</li>'
  '</ul>'
  + callout('Plan the numbers:', 'decide how many juveniles you can raise to adult size before the eggs hatch, and keep only as many as your space and time allow.', 'tip')),
 ],
 faq=[
  ('How many telescope goldfish fry should I keep?', 'Keep only as many as you can house as adults. Most hobbyists raise a small number of the strongest fry and rehome or humanely manage the rest with professional guidance.'),
  ('How fast do telescope goldfish fry grow?', 'Growth depends on temperature, food and space. Well-fed fry in clean, roomy water grow noticeably within weeks, while crowded fry grow slowly and unevenly.'),
 ]),

T + 'feeding': dict(json='telescope', slug='feeding', sections=[
 ('life-stages', 'Feeding by life stage and season',
  '<h3>Juveniles</h3><p>Growing telescopes benefit from two or three smaller meals a day rather than one large one, as long as water quality keeps up. Use food sized for their mouths.</p>'
  '<h3>Adults</h3><p>One or two small meals a day are usually enough. Watch body shape from above: a healthy adult looks evenly rounded without a sunken belly or bulging sides.</p>'
  '<h3>Older or less active fish</h3><p>Older telescopes may eat more slowly and need food placed closer. Keep portions modest and watch for weight loss, which can be an early sign of illness.</p>'
  '<h3>Cooler water</h3><p>If the tank cools in winter, appetite and digestion slow. Reduce portions to match what the fish actually eats rather than keeping summer amounts.</p>'),
 ],
 faq=[
  ('Should I feed my telescope goldfish less in winter?', 'If the water is cooler, yes. Appetite and digestion slow at lower temperatures, so offer smaller portions and remove what is not eaten. A heated indoor tank may need little change.'),
  ('How do I know if my telescope goldfish is underweight?', 'Viewed from above, an underweight fish looks narrow behind the head with a hollow belly. Compare with older photos and seek advice if weight loss continues despite good feeding.'),
 ]),

T + 'swim-bladder': dict(json='telescope', slug='swim-bladder', sections=[
 ('prevention', 'Reducing the risk of buoyancy problems',
  '<ul>'
  '<li><strong>Feed sinking food in small portions</strong> so the fish eats calmly rather than gulping at the surface.</li>'
  '<li><strong>Keep the diet consistent</strong> and introduce new foods gradually.</li>'
  '<li><strong>Test water regularly</strong> and keep ammonia and nitrite at zero.</li>'
  '<li><strong>Avoid sudden temperature changes</strong> during water changes or in rooms that cool sharply at night.</li>'
  '<li><strong>Choose calm companions</strong> so a slow telescope is not rushed at meals.</li>'
  '<li><strong>Buy from sellers who keep healthy stock</strong>, and quarantine new fish.</li>'
  '</ul>'
  '<p>None of these steps guarantees that a fancy goldfish will never develop a buoyancy problem, but together they remove the most common avoidable causes.</p>'),
 ('vet-visit', 'What a fish vet may do',
  '<p>A veterinarian with fish experience will usually review the water results, history and videos before examining the fish. Depending on the case, they may sedate the fish briefly for a closer look, take skin or gill samples, or use imaging such as X-rays or ultrasound to look at the swim bladder and other organs. Treatment depends on what they find, and may range from diet and environment changes to medicine or, in some cases, a discussion about long-term welfare.</p>'
  + callout('Bring evidence:', 'a short video of the fish swimming and resting, your recent water results and a list of foods and treatments used make a consultation far more useful.', 'tip')),
 ],
 faq=[
  ('Can swim bladder problems kill a goldfish?', 'The buoyancy sign itself is not usually fatal, but serious underlying causes such as infection, organ disease or poor water can be. Persistent or worsening cases deserve professional assessment.'),
  ('Are telescope goldfish more prone to swim bladder problems?', 'Fancy, round-bodied goldfish such as telescopes appear more prone than slim, single-tailed goldfish, likely because their compact bodies leave less room for internal organs.'),
 ]),

T + 'diseases': dict(json='telescope', slug='diseases', sections=[
 ('other-conditions', 'Other conditions seen in telescopes',
  '<h3>Cloudy or damaged eyes</h3><p>Cloudiness, swelling or a scraped eye surface is common in telescopes because the eyes protrude. Check decor and water first, then follow the <a href="/guides/telescope-goldfish-care/eye-problems/">eye problems guide</a>.</p>'
  '<h3>Fungal growth</h3><p>White or grey cotton-like tufts usually grow on tissue that is already damaged or on dead eggs. Treat the underlying injury and water quality as well as the visible growth.</p>'
  '<h3>Gill and skin flukes</h3><p>These tiny parasites can cause flashing, rapid gill movement and excess mucus. They cannot be seen without a microscope, so a vet or experienced keeper with a microscope is needed to confirm them.</p>'
  '<h3>Ulcers</h3><p>Open, red sores on the body often involve bacterial infection and can deepen quickly. They warrant prompt professional advice rather than general-purpose remedies.</p>'
  '<h3>Swelling and raised scales</h3><p>A swollen body with raised, pinecone-like scales is a serious sign. See the <a href="/guides/telescope-goldfish-care/swim-bladder/">buoyancy and bloating guide</a> and seek help promptly.</p>'),
 ],
 faq=[
  ('Can goldfish diseases spread to humans?', 'It is uncommon, but some fish bacteria can infect cuts on human skin. Wear gloves if you have wounds on your hands, and wash your hands after working in the tank.'),
  ('What should I do if one of my telescope goldfish dies?', 'Remove the body promptly, test the water and watch the remaining fish closely. If the cause is unclear and other fish look unwell, ask a fish vet whether an examination would help.'),
 ]),

T + 'not-eating': dict(json='telescope', slug='not-eating', sections=[
 ('recovery', 'Encouraging appetite during recovery',
  '<ul>'
  '<li><strong>Offer soft, appealing food</strong> such as a complete gel food or thawed daphnia in small amounts.</li>'
  '<li><strong>Feed in calm conditions</strong>, at the usual spot and time, with faster companions fed elsewhere first.</li>'
  '<li><strong>Keep water excellent</strong>, because recovering fish are sensitive to small changes.</li>'
  '<li><strong>Change one thing at a time</strong> so you can tell what helped.</li>'
  '<li><strong>Remove leftovers</strong> after each attempt, even if the fish ate nothing.</li>'
  '</ul>'
  '<p>Appetite often returns gradually. A fish that takes a few pieces one day and a little more the next is usually moving in the right direction.</p>'),
 ('body-condition', 'Tracking body condition',
  '<p>Weight changes are easier to see in photos than in the tank. Take a photo from above and from the side once a week in the same spot. Signs of weight loss include a narrow area behind the head, a hollow belly and a visibly ridged back. A fish that is losing weight despite eating may have an internal problem and should be assessed.</p>'
  + callout('Keep a simple log:', 'date, what you offered, what was eaten, water results and anything unusual. A week of notes is often more useful to a vet than a single description.', 'tip')),
 ],
 faq=[
  ('Why is my telescope goldfish eating less in winter?', 'Cooler water slows goldfish metabolism, so appetite naturally drops. Check the thermometer, adjust portions and make sure the change is gradual rather than sudden.'),
  ('Is it normal for a goldfish to skip a meal?', 'An occasional skipped meal in an otherwise normal fish is not unusual. Repeated refusals, or a skipped meal with other signs, should be investigated.'),
 ]),

'guides/goldfish-care/tank-mate-groups': dict(json='goldfish', slug='tank-mate-groups', sections=[
 ('body-types', 'Matching goldfish body types',
  '<div class="table-wrap"><table><thead><tr><th scope="col">Body type</th><th scope="col">Examples</th><th scope="col">Best companions</th></tr></thead><tbody>'
  '<tr><td>Single-tailed, fast</td><td>Common, comet, shubunkin</td><td>Other single-tailed goldfish; often better suited to large tanks or ponds</td></tr>'
  '<tr><td>Twin-tailed, moderate speed</td><td>Fantail, ryukin, oranda</td><td>Other fancies of similar size and speed</td></tr>'
  '<tr><td>Slow or limited vision</td><td>Telescope, black moor, celestial, bubble eye, ranchu</td><td>Other slow fancies; keep sharp decor and fast fish away</td></tr>'
  '</tbody></table></div>'
  '<p>Matching body type matters more than matching colour. A mixed group of fast and slow goldfish often looks fine at first, then the slower fish gradually lose condition because they miss food.</p>'),
 ('space', 'Space for a mixed group',
  '<p>Every fish you add increases waste, oxygen demand and competition at meals. Start from adult sizes, not shop sizes, and use the <a href="/calculators/goldfish-tank-size/">goldfish tank size calculator</a> to estimate volume. Then check the footprint: slow fancy goldfish need room to turn and an open area to feed. If the plan only works on paper with perfect maintenance, choose fewer fish.</p>'),
 ('ponds', 'Ponds change the picture',
  '<p>A large, well-filtered pond can house single-tailed goldfish with more room than most tanks, and pond setups have their own stocking and seasonal considerations. Slow fancy varieties usually do better indoors. Read the <a href="/guides/goldfish-care/pond/">goldfish pond guide</a> before moving fish outdoors, and never add pond fish to natural waterways.</p>'),
 ],
 faq=[
  ('Can goldfish live with koi?', 'Single-tailed goldfish are often kept with koi in large ponds. Koi grow much larger and need pond-scale space and filtration, so fancy goldfish usually struggle in that setting.'),
  ('How many goldfish can I keep together?', 'It depends on tank size, filtration and the goldfish type. Use adult sizes and the tank size calculator, then leave room to spare rather than stocking to the maximum.'),
 ]),
}

if __name__ == '__main__':
    by_file = {}
    for rel, cfg in PAGES.items():
        print(rel, patch_html(rel, cfg))
        by_file.setdefault(cfg['json'], []).append(cfg)
    patch_json(by_file)
