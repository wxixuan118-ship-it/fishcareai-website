"""Move the curated goldfish tank-mate guidance onto /compatibility/goldfish/ (Dec 2026).

/guides/goldfish-care/tank-mate-groups/ has 301'd to this hub since 2026-11-19, so
the hub owns "goldfish tank mates". Adds screening gates + body-type table above the
pair list and group notes, introduction steps, warning signs and an FAQ (with
FAQPage schema) below it. Pair rows, nav and footer are untouched, so
sync_hub_scores.py and upgrade_compat_hubs.py keep working. Idempotent.
"""
from pathlib import Path
import html
import json

R = Path(__file__).resolve().parent.parent
F = R / 'compatibility/goldfish/index.html'
MARK = 'id="screening"'

CSS = ('.hub h3{font-size:1.02rem;color:var(--pd);margin:18px 0 6px}.hub .card ul{padding-left:22px;margin:10px 0 14px}'
       '.hub .card li{margin:6px 0;color:var(--mu);font-size:.95rem;line-height:1.7}.hub .card li strong{color:var(--tx)}'
       '.hub figure{margin:16px 0}.hub figure img{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--bd);background:var(--bg)}'
       '.hub figure.photo img{max-height:340px;object-fit:cover}.hub figcaption{font-size:.8rem;color:var(--mu);margin-top:6px;line-height:1.6}'
       '.hub .card p a,.hub .card li a,.hub figcaption a{color:#7debff}'
       '.hub .note{border-left:4px solid #f0b44c;background:rgba(240,180,76,.12);border-radius:10px;padding:12px 16px;margin:14px 0;font-size:.93rem;color:rgba(234,251,255,.9)}'
       '.hub .faq{margin-top:20px}')

ABOVE = (
 '<section class="card" id="screening"><h2>Four gates every goldfish companion must pass</h2>'
 '<p>Broad shop names such as tetra, pleco or loach cover fish with very different needs, so screen the exact species. '
 'A single “yes” on the left of the chart is enough reason to keep it in a separate tank. Temperature overlap alone does not make a pairing compatible.</p>'
 '<figure><img src="/assets/guides/goldfish/companion-screening.svg" width="720" height="703" loading="lazy" decoding="async" '
 'alt="Flowchart of four screening questions for a goldfish tank mate: mouth size, temperature and flow, speed and nipping, and waste tolerance">'
 '<figcaption>Passing every gate does not guarantee success; it means a monitored trial with a backup tank is reasonable.</figcaption></figure></section>'
 '<section class="card" id="body-types"><h2>Match goldfish body types first</h2>'
 '<p>The most reliable goldfish tank mates are other goldfish with the same build and swimming speed.</p>'
 '<table class="cmp-table"><thead><tr><th scope="col">Body type</th><th scope="col">Examples</th><th scope="col">Best companions</th></tr></thead><tbody>'
 '<tr><td>Single-tailed, fast</td><td>Common, comet, shubunkin</td><td>Other single-tailed goldfish; often suited to large tanks or ponds</td></tr>'
 '<tr><td>Twin-tailed, moderate speed</td><td>Fantail, ryukin, oranda</td><td>Other fancies of similar size and speed</td></tr>'
 '<tr><td>Slow or limited vision</td><td>Telescope, black moor, celestial, bubble eye, ranchu</td><td>Other slow fancies; see the <a href="/guides/telescope-goldfish-care/tank-mates/">telescope tank mates guide</a></td></tr>'
 '</tbody></table>'
 '<p>A mix of fast and slow goldfish often looks fine at first, then the slower fish lose condition because they keep missing food.</p></section>'
)

BELOW = (
 '<section class="card" id="group-notes"><h2>Common companion groups at a glance</h2>'
 '<h3>Tetras</h3><p>Most tetras are small, tropical schooling fish. Neons fit easily in an adult goldfish mouth, and cooler-tolerant species such as Buenos Aires tetras are fin-nippers. See <a href="/compatibility/goldfish-and-neon-tetra/">goldfish and neon tetra</a>.</p>'
 '<h3>Plecos</h3><p>The common pleco can grow beyond 30 cm and needs tropical temperatures. Some plecos have been reported to rasp the slime coat of slow goldfish at night. Smaller species such as the bristlenose are still tropical, so none is a simple “goldfish cleaner”.</p>'
 '<h3>Shrimp and snails</h3><p>Goldfish readily eat shrimp, including adults. Small snails are often eaten, while large snails may survive but add waste and can have antennae picked at. Keep shrimp in their own tank and check snail species individually, for example <a href="/compatibility/goldfish-and-mystery-snail/">goldfish and mystery snail</a>.</p>'
 '<h3>Minnows</h3><p>White cloud mountain minnows tolerate cool water but are small enough to be eaten by large goldfish. Minnows sold as feeders may have an uncertain health history, so quarantine is essential.</p>'
 '<h3>Loaches</h3>'
 '<figure class="photo"><img src="/assets/encyclopedia/real/weather-loach-wikimedia-real.jpg" width="1600" height="1090" loading="lazy" decoding="async" alt="Weather loach resting on sandy substrate">'
 '<figcaption>Weather loaches tolerate cool water but grow long and are restricted in some regions. Photo: Wikimedia Commons, see <a href="/image-credits/">image credits</a>.</figcaption></figure>'
 '<p>Weather (dojo) loaches tolerate cool water and are sometimes kept with goldfish, but they grow long, need a secure lid and are restricted or prohibited in some regions (<a href="/compatibility/goldfish-and-weather-loach/">goldfish and weather loach</a>). '
 'Hillstream loaches need fast, highly oxygenated flow that fancy goldfish cannot handle (<a href="/compatibility/goldfish-and-hillstream-loach/">goldfish and hillstream loach</a>). Clown and kuhli loaches are tropical.</p>'
 '<h3>Turtles</h3><p>Turtles bite and eat fish, need basking areas and produce heavy waste. Keep them in a separate, purpose-built enclosure.</p>'
 '<h3>Koi and ponds</h3><p>Single-tailed goldfish are often kept with koi in large ponds, but koi need pond-scale space and filtration (<a href="/compatibility/goldfish-and-koi/">goldfish and koi</a>). Slow fancy varieties usually do better indoors; read the <a href="/guides/goldfish-care/pond/">goldfish pond guide</a> before moving fish outdoors.</p></section>'
 '<section class="card" id="introduce"><h2>Introducing a companion safely</h2>'
 '<ul><li><strong>Check the exact species:</strong> adult size, long-term temperature range and group needs.</li>'
 '<li><strong>Plan the waste load:</strong> use the <a href="/calculators/goldfish-tank-size/">goldfish tank size calculator</a> with adult sizes, then leave room to spare.</li>'
 '<li><strong>Quarantine first</strong> in a separate cycled tank and watch the newcomer eat.</li>'
 '<li><strong>Watch every meal</strong> for the first weeks after mixing.</li>'
 '<li><strong>Keep the quarantine tank running</strong> so you can separate fish the same day if the pairing fails.</li></ul>'
 '<h3>Signs a mix is not working</h3>'
 '<ul><li>One fish rarely reaches food before it is gone.</li><li>New splits, nips or shortened fins.</li>'
 '<li>Pale patches or scrapes that appear overnight.</li><li>Hiding or clamped fins in a fish that used to patrol the tank.</li>'
 '<li>Nitrate rising faster after the companion was added.</li></ul>'
 '<div class="note"><strong>Act early:</strong> separate the fish at the first consistent warning sign. Waiting to see whether things improve usually means waiting for an injury.</div></section>'
)

FAQ = [
 ('What are the best tank mates for goldfish?', 'Other goldfish with a similar body type and swimming speed are the most reliable choice. Give them enough space and check that every fish eats and rests normally.'),
 ('Can goldfish live with tropical fish?', 'Most tropical community fish are a poor match. Goldfish prefer cooler water, produce heavy waste and may eat small fish, so long-term compromises usually fail one species.'),
 ('Can goldfish live with snails or shrimp?', 'Shrimp are usually eaten and are better kept separately. Some large snails can work, but small snails may be swallowed, so check the exact species first.'),
 ('Can goldfish live with bettas?', 'No. Bettas are tropical fish with long fins that suit warm, calm water, while goldfish prefer cooler water and produce heavy waste. Neither species does well in a compromise setup.'),
 ('Can comet goldfish live with fancy goldfish?', 'It is usually not ideal. Comets and commons swim much faster and often outcompete slow fancy goldfish for food. Keep each body type with similar fish where possible.'),
 ('Can goldfish live with bristlenose plecos?', 'It is not recommended. Bristlenose plecos are smaller than common plecos but still tropical, and plecos have been reported to rasp the skin of slow goldfish.'),
 ('Do goldfish need a companion?', 'Goldfish are social and often do well with other goldfish, but a companion of another species is never required. If space allows a second fish, choose another compatible goldfish.'),
]


def main():
    t = F.read_text()
    if MARK in t:
        print('skip (already ported)')
        return
    e = html.escape
    faq_html = ('<section class="card faq" id="faq"><h2>Goldfish tank mate questions</h2>'
                + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ) + '</section>')
    schema = {'@context': 'https://schema.org', '@type': 'FAQPage',
              'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}
    assert t.count('<h2>Compatibility guides</h2>') == 1 and t.count('</main>') == 1
    t = t.replace('<h2>Compatibility guides</h2>', ABOVE + '<h2 id="pairs">Compatibility guides</h2>', 1)
    t = t.replace('</main>', BELOW + faq_html + '</main>', 1)
    t = t.replace('</style>', CSS + '</style>', 1)
    t = t.replace('</head>', '<script type="application/ld+json">' + json.dumps(schema) + '</script>\n</head>', 1)
    F.write_text(t)
    print('ported')


if __name__ == '__main__':
    main()
