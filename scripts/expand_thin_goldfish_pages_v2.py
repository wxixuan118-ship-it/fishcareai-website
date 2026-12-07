"""Second expansion pass (Dec 2026): bring the 7 goldfish guide pages to ~1500 words.

Adds rich-text sections (h3, lists, callouts), one original SVG diagram per page
(scripts/thin_pages_svg.py) or a credited photo, and 3-4 more FAQs. Reuses the
idempotent insert/schema/JSON helpers from expand_thin_goldfish_pages.py.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from expand_thin_goldfish_pages import patch_html, patch_json, R  # noqa: E402

CSS_VER = '20261207'


def fig(src, w, h, alt, cap):
    return (f'<figure class="fig"><img src="{src}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}">'
            f'<figcaption class="meta">{cap}</figcaption></figure>')


def callout(label, text, kind=''):
    return f'<div class="callout{(" " + kind) if kind else ""}"><strong>{label}</strong> {text}</div>'


TG = '/assets/guides/telescope-goldfish/'
T = 'guides/telescope-goldfish-care/'

PAGES = {
# =========================================================================== TANK SIZE
T + 'tank-size': dict(json='telescope', slug='tank-size', sections=[
 ('footprint', 'Why footprint matters more than gallons',
  '<p>Gallon figures are easy to compare on a shop label, but a telescope experiences its tank as floor area. A fish with limited vision and a short, round body needs room to <strong>turn without touching anything</strong>, and that room comes from length and front-to-back depth. A tall, narrow tank can hold the same volume as a long, shallow one while giving the fish far less space to manoeuvre.</p>'
  + fig(TG + 'tank-footprints.svg', 720, 520, 'Scale drawing of three tank footprints for telescope goldfish: 90 by 35 cm for one adult, 90 by 45 cm for a pair and 120 by 60 cm for three adults',
        'Drawn to scale from above. The pair tank gives each fish noticeably more turning room than the single tank, even though the gallon figures look similar.')
  + '<p>When you compare two tanks, divide the footprint by the number of adult fish rather than the volume. If one option gives each fish more floor area and a clear central lane, it is usually the better choice for telescopes, even at a slightly lower volume.</p>'),
 ('setup-steps', 'Step-by-step setup before the fish arrive',
  '<ol>'
  '<li><strong>Choose a level, strong stand.</strong> Water weighs about 1 kg per litre, so a filled 40-gallon tank with glass and substrate can approach 180 kg (400 lb). Keep it away from direct sun, radiators and doors that slam.</li>'
  '<li><strong>Add a thin layer of fine sand or leave the base bare.</strong> Both are easy to clean. Skip coarse gravel that traps food and mouth-sized pebbles.</li>'
  '<li><strong>Place smooth decor around the edges.</strong> Leave the centre open so the fish can swim a loop without hitting anything.</li>'
  '<li><strong>Fit the filter with an intake guard.</strong> A sponge pre-filter over the intake stops a slow fish or loose fins from being pulled against it.</li>'
  '<li><strong>Fill with dechlorinated water and start a fishless cycle.</strong> This commonly takes several weeks. Check temperature against the <a href="/guides/telescope-goldfish-care/water-parameters/">telescope water parameters guide</a>; many indoor tanks need no heater.</li>'
  '<li><strong>Stock only after repeated zero ammonia and nitrite readings.</strong> Add fish gradually rather than all at once.</li>'
  '</ol>'
  + callout('The tights test:', 'drag an old pair of nylon tights or a stocking across every ornament and rock before it goes in. If the fabric snags, the surface can scratch a telescope eye.', 'tip')),
 ('outgrown', 'Signs the tank is now too small',
  '<p>Telescopes grow for several years, so a setup that was generous for juveniles can become cramped. Watch for these signs:</p>'
  '<ul>'
  '<li><strong>Nitrate rises faster</strong> between water changes than it used to, even with the same feeding.</li>'
  '<li><strong>Repeated bumps</strong> into glass or decor, or new marks around the eyes.</li>'
  '<li><strong>Slower fish miss meals</strong> because they cannot reach food before companions.</li>'
  '<li><strong>Fish hover in one corner</strong> instead of patrolling the length of the tank.</li>'
  '</ul>'
  '<p>When you upgrade, move the established filter media or run the old filter on the new tank for several weeks. That carries the beneficial bacteria across and avoids a new cycle with fish present.</p>'),
 ('mistakes', 'Common telescope tank mistakes',
  '<ul>'
  '<li><strong>Tall show tanks</strong> with a small footprint that look impressive but restrict turning.</li>'
  '<li><strong>Castles and hollow ornaments</strong> with narrow holes that a telescope can wedge its head into.</li>'
  '<li><strong>Unguarded intakes</strong> and strong hang-on-back outflows that push a weak swimmer around.</li>'
  '<li><strong>Mixing with fast single-tailed goldfish</strong> that win every meal and may knock into the eyes.</li>'
  '<li><strong>Buying for juvenile size</strong> and postponing the upgrade until water quality has already slipped.</li>'
  '</ul>'),
 ],
 faq=[
  ('Do telescope goldfish need a lid?', 'A lid is a good idea. It reduces evaporation, keeps debris and pets out and prevents a startled fish from jumping. Leave a small gap or use a mesh section for gas exchange.'),
  ('Can I keep a telescope goldfish in a 20 gallon tank?', 'A 20-gallon tank is small for an adult telescope. It can serve as a temporary grow-out tank for a juvenile, but plan and budget for an adult-sized tank from the start.'),
  ('How often should I change the water in a telescope tank?', 'Many keepers change part of the water weekly, but the right amount depends on stocking and test results. Use nitrate readings to guide volume, and always match temperature and dechlorinate.'),
 ]),

# =========================================================================== BREEDING
T + 'breeding': dict(json='telescope', slug='breeding', sections=[
 ('timeline', 'From spawn to juvenile: the timeline',
  '<p>Goldfish development speeds up in warmer water and slows in cooler water, so the stages below are a planning guide rather than a countdown. The key is to have each piece of equipment ready <strong>before</strong> the stage that needs it.</p>'
  + fig(TG + 'breeding-timeline.svg', 720, 685, 'Timeline of telescope goldfish breeding stages from conditioning adults to grow-out, with typical timings for hatching and free-swimming fry',
        'Hatching usually takes from about two days to a week depending on temperature. Fry live on their yolk for a few days before they need food.')),
 ('spawning-signs', 'Signs a spawn is coming',
  '<ul>'
  '<li><strong>Persistent following:</strong> males trail one fish closely and nudge its lower body.</li>'
  '<li><strong>Breeding tubercles:</strong> small, evenly spaced white bumps on a male’s gill covers and front fin rays.</li>'
  '<li><strong>A fuller female</strong> that is otherwise active, eating and breathing normally.</li>'
  '<li><strong>Early-morning activity:</strong> goldfish commonly spawn shortly after lights come on.</li>'
  '</ul>'
  '<p>On spawning day, add spawning mops or fine-leaved plants if they are not already in place, keep the area free of sharp decor and watch the female closely. Spawning chases are vigorous, and a telescope’s protruding eyes are easily scraped. Once eggs are on the mops, lift them out to the rearing tank.</p>'
  + callout('Watch the eyes:', 'if a chase pushes a telescope into decor or glass repeatedly, separate the fish with a divider or second tank. A missed spawn is far less serious than an eye injury.', 'warn')),
 ('first-foods', 'First foods for telescope fry',
  '<p>Fry need food small enough for very small mouths, offered little and often. Common options include:</p>'
  '<ul>'
  '<li><strong>Commercial fry food</strong> in fine powder or liquid form.</li>'
  '<li><strong>Newly hatched brine shrimp</strong>, widely used once fry can take them.</li>'
  '<li><strong>Microworms</strong> or similar small live cultures.</li>'
  '</ul>'
  '<p>Feed small amounts several times a day and siphon debris carefully, because leftover fry food fouls a small tank quickly. Small, frequent water changes with matched, dechlorinated water are safer than occasional large ones.</p>'),
 ('rehoming', 'Planning for the offspring',
  '<p>A single spawn can produce far more fry than one household can keep. Many young will not develop the eye shape, colour or finnage of their parents, and that is normal. Decide in advance how many you can raise to adulthood, then ask local aquarium clubs or shops whether they accept home-bred goldfish.</p>'
  + callout('Never release goldfish outdoors.', 'Released goldfish can survive, breed and damage native wildlife, and releasing them is illegal in many areas.', 'warn')),
 ],
 faq=[
  ('At what age can telescope goldfish breed?', 'Many goldfish reach breeding maturity at around one to two years old, depending on growth and conditions. Younger or underweight fish should be allowed to grow before spawning is encouraged.'),
  ('Why are my telescope goldfish eggs turning white?', 'Eggs that turn opaque white are usually unfertilised or dead, and they often grow fungus. Remove them carefully so the fungus does not spread to healthy eggs.'),
  ('Do baby telescope goldfish have protruding eyes?', 'No. Fry hatch with ordinary-looking eyes, and the telescope shape develops gradually over the following weeks and months. Not every fry from a telescope pairing will develop it.'),
  ('Can I release extra goldfish into a pond or river?', 'No. Goldfish released into the wild can become invasive, and doing so is illegal in many places. Rehome extra fish through clubs, shops or other keepers instead.'),
 ]),

# =========================================================================== FEEDING
T + 'feeding': dict(json='telescope', slug='feeding', sections=[
 ('station', 'Build a feeding station',
  '<p>Telescopes see poorly and swim slowly, so they benefit from eating in the same place every day. A defined feeding station lets the fish learn where food arrives and lets you check that it actually eats.</p>'
  + fig(TG + 'feeding-station.svg', 720, 468, 'Top view of a telescope goldfish tank with a marked feeding spot near the front, a second spot for faster fish and an open swimming lane',
        'One clear, smooth feeding spot for the telescope and a second spot for faster companions reduce competition at every meal.')
  + '<ol>'
  '<li><strong>Pick a clear, smooth patch</strong> near the front glass where you can see the fish eat.</li>'
  '<li><strong>Feed at roughly the same time</strong> each day so the fish learns the routine.</li>'
  '<li><strong>Feed faster fish first</strong> at the other end, then release the telescope’s portion close to it.</li>'
  '<li><strong>Remove leftovers</strong> after a few minutes with a pipette or small siphon.</li>'
  '</ol>'
  '<p>Some keepers briefly soak dry pellets so they sink and soften before feeding. Evidence that soaking prevents buoyancy problems is limited, but it does no harm if the soaked food is fed straight away.</p>'),
 ('weekly-plan', 'A sample weekly feeding plan',
  '<p>This example plan suits a healthy adult in a stable indoor tank. Adjust portions to body condition and water tests.</p>'
  '<ul>'
  '<li><strong>Most days:</strong> one or two small meals of a complete sinking pellet or gel food.</li>'
  '<li><strong>Once or twice a week:</strong> replace one meal with thawed daphnia or brine shrimp.</li>'
  '<li><strong>Once or twice a week:</strong> offer a small piece of blanched, deshelled pea, spinach or courgette alongside the staple.</li>'
  '<li><strong>Every day:</strong> note whether the telescope ate, and remove anything left over.</li>'
  '</ul>'
  + callout('Simple portion check:', 'if food is still on the bottom after about two minutes, make the next portion smaller. Hungry-looking behaviour at the glass is not proof that the fish needs more.', 'tip')),
 ('overfeeding', 'Overfeeding and water quality',
  '<p>Uneaten food and extra waste break down into ammonia, which a filter must then process. Overfeeding is one of the most common causes of poor water in goldfish tanks. Signs include:</p>'
  '<ul>'
  '<li>Cloudy water or a film on the surface after meals.</li>'
  '<li>Ammonia or nitrite readings above zero in an established tank.</li>'
  '<li>Long trailing droppings and a fish that looks rounder week by week.</li>'
  '<li>Fast algae growth and a sour smell from the substrate.</li>'
  '</ul>'
  '<p>If you see these signs, reduce portions, siphon the substrate and test more often until readings settle.</p>'),
 ('holidays', 'Feeding while you are away',
  '<p>A healthy adult in a stable, cycled tank can usually manage a few days without food. That is safer than leaving a large amount of food in the tank. Avoid dissolving holiday blocks, which can foul the water. For longer trips, test an automatic feeder for a week beforehand, or leave pre-measured daily portions with a sitter and ask them not to top up extra food.</p>'),
 ],
 faq=[
  ('Can telescope goldfish eat bloodworms?', 'Yes, as an occasional treat from a reputable frozen source. Bloodworms are rich and not a complete diet, so offer them sparingly alongside a balanced staple.'),
  ('How long can a telescope goldfish go without food on holiday?', 'A healthy adult in a stable, cycled tank can usually go a few days without food. For longer trips, use a tested automatic feeder or a sitter with pre-measured portions.'),
  ('Should I soak pellets before feeding?', 'Soaking is optional. It makes pellets sink and soften, which some telescopes find easier to eat, but feed soaked food straight away and do not rely on it to prevent buoyancy problems.'),
  ('Why is my telescope goldfish always hungry?', 'Goldfish forage constantly and will beg at the glass even when well fed. Judge portions by body condition, droppings and water tests rather than begging behaviour.'),
 ]),

# =========================================================================== SWIM BLADDER
T + 'swim-bladder': dict(json='telescope', slug='swim-bladder', sections=[
 ('how-buoyancy-works', 'How goldfish buoyancy works',
  '<p>Goldfish control buoyancy with a gas-filled swim bladder that has <strong>two chambers</strong> and is connected to the gut by a small duct. By adding or releasing gas, a fish can hover at any depth with little effort. Anything that changes the size or position of the bladder, or the pressure around it, can make a fish float, sink or tilt.</p>'
  '<p>Fancy goldfish such as telescopes have been bred for short, rounded bodies. That compact shape leaves less room for internal organs, so a full gut, swelling or a mass can press on the swim bladder more easily than in a slim, single-tailed goldfish. This is one reason fancy varieties show buoyancy problems more often.</p>'),
 ('causes', 'Common causes, grouped',
  '<h3>Feeding-related</h3><ul><li>Large meals eaten quickly, especially floating food.</li><li>Sudden diet changes or very rich foods.</li></ul>'
  '<h3>Water-related</h3><ul><li>Ammonia or nitrite exposure.</li><li>Sudden temperature drops or swings.</li></ul>'
  '<h3>Health-related</h3><ul><li>Bacterial or other infections affecting internal organs.</li><li>Internal masses, cysts or organ enlargement.</li><li>Injury from a fall, net or collision.</li></ul>'
  '<h3>Body shape</h3><ul><li>Inherited body shape that leaves some fancy fish with a mild, long-standing tilt.</li></ul>'
  '<p>More than one cause can apply at once, which is why a single home remedy rarely fixes every case.</p>'),
 ('decision', 'Decide what to do next',
  fig(TG + 'buoyancy-decision.svg', 720, 590, 'Decision chart for a floating or sinking telescope goldfish: check water, feeding pattern, urgent signs and persistence, with an action for each',
      'Work down the left column. Water comes first because it is quick to test and affects every other cause.')),
 ('supportive-care', 'Supportive care while you get advice',
  '<ul>'
  '<li><strong>Keep water quality high</strong> with matched, conditioned partial changes and daily tests.</li>'
  '<li><strong>Reduce flow</strong> so the fish does not tire trying to hold position.</li>'
  '<li><strong>Offer small sinking meals</strong> close to the fish, and remove leftovers.</li>'
  '<li><strong>Remove rough decor</strong> that a floating or tilting fish could rub against.</li>'
  '<li><strong>Keep temperature steady</strong> within the normal range for telescopes.</li>'
  '<li><strong>Record changes daily</strong> with short videos from the same angle.</li>'
  '</ul>'
  + callout('One change at a time:', 'avoid adding several medicines, salts or food changes at once. If the fish improves or worsens, you will not know which change caused it, and combinations can be harmful.', 'warn')),
 ],
 faq=[
  ('Is swim bladder disease contagious?', 'Buoyancy trouble itself is not contagious, but an infection that causes it can be. If several fish show signs, treat it as a shared water or disease problem and seek advice.'),
  ('Why does my telescope goldfish float after eating?', 'Gulping floating food quickly or eating a large meal can cause temporary floating. Try smaller portions of sinking food, and seek advice if the problem lasts or keeps returning.'),
  ('Can a goldfish live upside down permanently?', 'Some fish with long-term buoyancy problems live for a time with careful management, but exposed skin can develop sores and welfare must be assessed. Discuss quality of life with a fish vet.'),
  ('Does Epsom salt help swim bladder problems?', 'Epsom salt is sometimes suggested for swelling, but it is not a universal cure and can be harmful if misused. Use it only on professional advice with measured dosing.'),
 ]),

# =========================================================================== DISEASES
T + 'diseases': dict(json='telescope', slug='diseases', sections=[
 ('triage-order', 'A triage order that avoids wasted treatments',
  '<p>The most common mistake with a sick goldfish is reaching for medicine before testing the water. Many symptoms are caused or worsened by ammonia, nitrite or temperature problems, and no medicine fixes those.</p>'
  + fig(TG + 'disease-triage.svg', 720, 490, 'Four-step triage order for a sick telescope goldfish beside a list of urgent signs that need immediate help',
        'Follow the steps in order unless one of the urgent signs on the right applies.')),
 ('telescope-risks', 'Why telescopes need extra caution',
  '<ul>'
  '<li><strong>Exposed eyes</strong> are easily scraped, and an injury can become infected.</li>'
  '<li><strong>Poor vision</strong> means they find food late and may lose condition when competing.</li>'
  '<li><strong>Slow swimming</strong> makes them targets for nippy or boisterous companions.</li>'
  '<li><strong>Round bodies</strong> make buoyancy and digestive problems more likely.</li>'
  '</ul>'
  '<p>Because of these traits, small problems in a telescope can escalate faster than in a sturdy common goldfish. Check eyes, fins and feeding daily, and keep the <a href="/guides/telescope-goldfish-care/eye-problems/">eye problems guide</a> to hand.</p>'),
 ('quarantine-setup', 'How to set up a quarantine tank',
  '<ol>'
  '<li><strong>Use a separate tank</strong> large enough for the fish to turn and swim comfortably.</li>'
  '<li><strong>Seed the filter in advance</strong> by running a spare sponge filter in the main tank, then moving it across.</li>'
  '<li><strong>Keep separate equipment</strong> such as nets, buckets and siphons, or disinfect and dry them between tanks.</li>'
  '<li><strong>Observe for several weeks</strong> and record appetite, breathing, skin and fins.</li>'
  '<li><strong>Test water often</strong>, because small tanks change quickly.</li>'
  '</ol>'
  + callout('Ready-made hospital filter:', 'keep one spare sponge filter running in your main tank at all times. It stays biologically active and can be moved to a hospital tank the moment you need it.', 'tip')),
 ('toolkit', 'A sensible fish-health toolkit',
  '<ul>'
  '<li>Liquid test kit for ammonia, nitrite, nitrate and pH.</li>'
  '<li>Reliable thermometer.</li>'
  '<li>Spare tank, cycled sponge filter and air pump.</li>'
  '<li>Water conditioner and a dedicated bucket and net.</li>'
  '<li>Phone camera for dated photos and short videos.</li>'
  '</ul>'
  '<p>Stockpiling medicines without a diagnosis is rarely helpful: products expire, and the wrong treatment can delay the right one.</p>'),
 ('medication-safety', 'Using medication safely',
  '<ul>'
  '<li><strong>Confirm the problem</strong> before choosing a product.</li>'
  '<li><strong>Remove activated carbon</strong>, which can absorb many medicines.</li>'
  '<li><strong>Dose by actual water volume</strong>, not the tank’s nominal size.</li>'
  '<li><strong>Increase aeration</strong>, since some treatments lower oxygen levels.</li>'
  '<li><strong>Do not combine treatments</strong> unless a professional advises it.</li>'
  '<li><strong>Watch filter health</strong> and test ammonia during and after treatment.</li>'
  '</ul>'),
 ],
 faq=[
  ('What does fin rot look like on a telescope goldfish?', 'Fin rot usually appears as ragged, shortening fin edges, sometimes with white or red margins. Compare dated photos to tell ongoing loss from an old, healed tear.'),
  ('Can telescope goldfish get ich from new plants?', 'Plants and water from an infected tank can carry parasites. Quarantine new plants in a separate tank or buy from fish-free sources to reduce the risk.'),
  ('Why is my telescope goldfish covered in slime?', 'Excess mucus or a cloudy coating on the skin can be a response to irritants, parasites or poor water. Test the water first and seek an examination if it persists.'),
 ]),

# =========================================================================== NOT EATING
T + 'not-eating': dict(json='telescope', slug='not-eating', sections=[
 ('decision', 'Read the clue in one small meal',
  '<p>What the fish does with food is the fastest way to narrow down the cause. Offer one small sinking portion and watch closely before changing anything else.</p>'
  + fig(TG + 'not-eating-decision.svg', 720, 404, 'Decision chart for a telescope goldfish that will not eat, split by whether it misses food, spits it out or ignores it',
        'A fish that tries and misses usually has a vision or competition problem; a fish that ignores food points first to water or illness.')),
 ('causes', 'Common reasons a telescope stops eating',
  '<ul>'
  '<li><strong>Water quality:</strong> ammonia or nitrite, low oxygen or a pH crash.</li>'
  '<li><strong>Temperature:</strong> cooler water slows metabolism and appetite; sudden drops cause stress.</li>'
  '<li><strong>New surroundings:</strong> recently moved fish often eat little for the first days.</li>'
  '<li><strong>Competition:</strong> faster companions take food before the telescope finds it.</li>'
  '<li><strong>Eye problems:</strong> cloudiness or injury make food harder to find.</li>'
  '<li><strong>Food issues:</strong> pieces too large or hard, stale food or a sudden change of brand.</li>'
  '<li><strong>Illness:</strong> parasites, infections and internal problems reduce appetite.</li>'
  '</ul>'
  + callout('Avoid while investigating:', 'tapping the glass, chasing the fish with a net, adding medicine “just in case” and force-feeding. Each adds stress without telling you more.', 'warn')),
 ('new-fish', 'When a newly bought telescope will not eat',
  '<p>A new fish may refuse food for a short time after transport. Keep the lights dim on the first day, keep the room quiet, and offer a small portion the next day. Many settle within a few days. Ideally the fish is in a quarantine tank, where you can watch it without competition from residents.</p>'
  '<p>If the newcomer still refuses food after a few days, or shows other signs such as clamped fins, rapid breathing or white spots, test the water and seek advice rather than waiting longer.</p>'),
 ('temperature', 'Seasonal and temperature effects',
  '<p>Goldfish are cool-water fish, and their appetite follows temperature. A tank near a cold window in winter can lose several degrees overnight, and a fish that ate eagerly in summer may eat less. Check the thermometer before assuming illness, and compare readings with the <a href="/guides/telescope-goldfish-care/water-parameters/">telescope water parameters guide</a>. Correct temperature slowly; a rapid swing causes more stress than the cool water itself.</p>'),
 ],
 faq=[
  ('Why does my telescope goldfish stay at the top but not eat?', 'Hanging at the surface, especially with fast gill movement, can point to low oxygen or poor water. Test immediately, increase aeration and see the gasping guide for urgent steps.'),
  ('Can stress make a goldfish stop eating?', 'Yes. Moving, new tank mates, loud surroundings and water changes can all reduce appetite briefly. Appetite usually returns once the cause settles; investigate if it does not.'),
  ('Will a sick goldfish still eat?', 'Often, at least early on. A normal appetite does not rule out illness, so keep watching breathing, swimming, skin and droppings as well as feeding.'),
 ]),

# =========================================================================== TANK MATE GROUPS
'guides/goldfish-care/tank-mate-groups': dict(json='goldfish', slug='tank-mate-groups', sections=[
 ('screening', 'Four gates every companion must pass',
  '<p>Before looking at any individual species, run it through four quick checks. A single “yes” on the left of the chart is enough reason to keep the species in a separate tank.</p>'
  + fig('/assets/guides/goldfish/companion-screening.svg', 720, 703, 'Flowchart of four screening questions for a goldfish tank mate: mouth size, temperature and flow, speed and nipping, and waste tolerance',
        'Passing every gate does not guarantee success; it means a monitored trial is reasonable.')),
 ('group-notes', 'Group-by-group notes',
  '<h3>Tetras</h3><p>Most tetras are small, tropical schooling fish. Neon and similar species fit easily in an adult goldfish mouth, and even cooler-tolerant species such as Buenos Aires tetras are known fin-nippers that target long goldfish fins.</p>'
  '<h3>Plecos</h3><p>The common pleco can grow beyond 30 cm and needs tropical temperatures. Some plecos have been reported to rasp the slime coat of slow goldfish at night. Smaller species such as the bristlenose are still tropical, so none is a simple “goldfish cleaner”.</p>'
  '<h3>Shrimp and snails</h3><p>Goldfish readily eat shrimp, including adults. Small snails are often eaten too, while large snails may survive but add waste and can have antennae picked at. Keep shrimp in their own tank and check snail species individually.</p>'
  '<h3>Minnows</h3><p>White cloud mountain minnows tolerate cool water but are small enough to be eaten by large goldfish. Minnows sold as feeder fish may have an uncertain health history, so quarantine is essential if you consider them at all.</p>'
  '<h3>Loaches</h3>'
  + fig('/assets/encyclopedia/real/weather-loach-wikimedia-real.jpg', 1600, 1090, 'Weather loach resting on sandy substrate', 'Weather loaches tolerate cool water but grow long and are restricted in some regions. Photo: Wikimedia Commons, see <a href="/image-credits/">image credits</a>.')
  + '<p>Weather (dojo) loaches tolerate cool water and are sometimes kept with goldfish, but they grow long, need a secure lid and are restricted or prohibited in some regions. Hillstream loaches need fast, highly oxygenated flow that fancy goldfish cannot handle. Clown and kuhli loaches are tropical.</p>'
  '<h3>Turtles</h3><p>Turtles bite and eat fish, need basking areas and dry land, and produce heavy waste. Keep them in a separate, purpose-built enclosure.</p>'
  '<h3>Other goldfish</h3><p>The most reliable companions are other goldfish of similar body type. Group fast single-tailed fish such as commons and comets together, and keep slow fancy varieties such as telescopes, orandas and ranchus with each other. See the <a href="/guides/telescope-goldfish-care/tank-mates/">telescope tank mates guide</a> for slow fancy pairings.</p>'),
 ('warning-signs', 'Signs a mix is not working',
  '<ul>'
  '<li><strong>Missed meals:</strong> one fish rarely reaches food before it is gone.</li>'
  '<li><strong>Fin damage:</strong> new splits, nips or shortened fins.</li>'
  '<li><strong>Night-time marks:</strong> pale patches or scrapes seen in the morning.</li>'
  '<li><strong>Hiding or clamped fins</strong> in a fish that used to patrol the tank.</li>'
  '<li><strong>Rising nitrate</strong> after adding the companion.</li>'
  '</ul>'
  + callout('Act early:', 'separate the fish at the first consistent warning sign. Waiting to see whether things improve usually means waiting for an injury.', 'warn')),
 ],
 faq=[
  ('Can goldfish live with bettas?', 'No. Bettas are tropical fish with long fins that suit warm, calm water, while goldfish prefer cooler water and produce heavy waste. Neither species does well in a compromise setup.'),
  ('Can comet goldfish live with fancy goldfish?', 'It is usually not ideal. Comets and commons swim much faster and often outcompete slow fancy goldfish for food. Keep each body type with similar fish where possible.'),
  ('Do goldfish need a companion?', 'Goldfish are social and often do well with other goldfish, but a companion of another species is never required. If space allows a second fish, choose another compatible goldfish.'),
 ]),
}


def bump_css(rel):
    f = R / rel / 'index.html'
    t = f.read_text()
    t = t.replace('href="/assets/goldfish-cluster.css"', f'href="/assets/goldfish-cluster.css?v={CSS_VER}"')
    f.write_text(t)


if __name__ == '__main__':
    by_file = {}
    for rel, cfg in PAGES.items():
        print(rel, patch_html(rel, cfg))
        bump_css(rel)
        by_file.setdefault(cfg['json'], []).append(cfg)
    patch_json(by_file)
