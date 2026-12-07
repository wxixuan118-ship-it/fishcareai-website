#!/usr/bin/env python3
"""Build the three quiz pages under /tools/ from the water-change-schedule
page shell (head styles, nav, footer, site scripts), with /assets/quiz.js.

Species numbers come from /guides/best-freshwater-fish-for-beginners/; keep
them in step with that guide. Run from the repo root:
  python3 scripts/build_quiz_pages.py
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SHELL = open('tools/water-change-schedule/index.html', encoding='utf-8').read()
VER = '20261207e'
SITE = 'https://www.fishcareai.com'
UPDATED = 'December 7, 2026'

SPECIES = [
    dict(id='zebra-danio', name='Zebra Danio', min=10, cool=True, hard=False, ease=3, tags=['group', 'community'],
         tank='10+ gallons', temp='64–77°F', group='groups of 6+', url='/guides/zebra-danio-fish-care/',
         why='Fast, tough schooling fish that forgive most beginner mistakes and do not need a heater in a normal room.'),
    dict(id='guppy', name='Guppy', min=10, cool=False, hard=False, ease=3, tags=['group', 'breeding', 'color'],
         tank='10+ gallons', temp='72–82°F', group='2–3 females per male, or males only', url='/guides/guppy-fish-care/',
         why='Bright, peaceful livebearers that eat almost anything. They breed fast, so plan for fry or keep males only.'),
    dict(id='platy', name='Platy', min=10, cool=True, hard=True, ease=3, tags=['community', 'breeding', 'color'],
         tank='10+ gallons', temp='65–77°F', group='4–6, 2 females per male', url='/species/platy',
         why='The hardiest livebearer: calm, colorful and happy in harder tap water.'),
    dict(id='molly', name='Molly', min=20, cool=False, hard=True, ease=2, tags=['breeding', 'community'],
         tank='20+ gallons', temp='72–82°F', group='4–6, more females than males', url='/guides/molly-fish-care/',
         why='Bold livebearers that do best in hard, alkaline water.'),
    dict(id='betta-fish', name='Betta', min=5, cool=False, hard=False, ease=2, tags=['solo', 'color'],
         tank='5–10 gallons', temp='76–82°F', group='one male per tank', url='/guides/betta-fish-care/',
         why='One showpiece fish with a big personality, ideal for a small heated and filtered tank.'),
    dict(id='neon-tetra', name='Neon Tetra', min=10, cool=False, hard=False, ease=2, tags=['group', 'community', 'soft', 'color'],
         tank='10+ gallons', temp='69–79°F', group='schools of 8+', url='/species/neon-tetra',
         why='A glowing school for planted tanks; best in soft, slightly acidic water.'),
    dict(id='corydoras-catfish', name='Corydoras', min=20, cool=False, hard=False, ease=2, tags=['community', 'cleaner', 'soft'],
         tank='20+ gallons', temp='70–78°F', group='6+ of one species', url='/guides/corydoras-care-guide/',
         why='Peaceful bottom dwellers that tidy up leftover food. Keep them in a group on soft sand.'),
    dict(id='swordtail', name='Swordtail', min=20, cool=True, hard=True, ease=2, tags=['community', 'breeding', 'group'],
         tank='20+ gallons', temp='65–82°F', group='3 females per male minimum', url='/guides/swordtail-fish-care-and-breeding/',
         why='Active livebearers for a longer tank with a tight lid.'),
    dict(id='cherry-barb', name='Cherry Barb', min=20, cool=False, hard=False, ease=2, tags=['group', 'community', 'soft', 'color'],
         tank='20+ gallons', temp='73–81°F', group='schools of 8+', url='/species/cherry-barb',
         why='The most peaceful barb; males turn deep red in a planted tank.'),
    dict(id='bristlenose-pleco', name='Bristlenose Pleco', min=20, cool=True, hard=False, ease=2, tags=['cleaner', 'community', 'solo'],
         tank='20+ gallons', temp='60–80°F', group='usually one', url='/species/bristlenose-pleco',
         why='A small algae eater that stays about 5 inches, unlike the common pleco.'),
]

QUIZZES = [
    dict(
        slug='which-fish-should-i-get',
        title='Which Fish Should I Get? Beginner Fish Quiz',
        h1='Which Fish Should I Get? Take the 5-Question Beginner Fish Quiz',
        desc='Answer 5 quick questions about your tank size, heater, tap water and the look you want, and get 3 beginner fish that fit, with tank size and temperature for each.',
        icon='🐠',
        meta='🐠 5 questions &nbsp;|&nbsp; ⏱️ 1 minute &nbsp;|&nbsp; 🎯 3 matched species',
        intro='<p>Not sure which fish to start with? Answer five questions about your tank and what you want to see, and the quiz picks three <strong>beginner fish that fit your setup</strong>. It only suggests species whose minimum tank size, temperature and water type match your answers, using the numbers from our <a href="/guides/best-freshwater-fish-for-beginners/">best freshwater fish for beginners</a> guide.</p>',
        cfg=dict(id='which_fish', kind='recommend', species=SPECIES, questions=[
            dict(key='gal', q='How big is your tank (or the tank you plan to buy)?', options=[
                dict(label='Under 5 gallons or a bowl', value=3), dict(label='5–9 gallons', value=5),
                dict(label='10–19 gallons', value=10), dict(label='20–29 gallons', value=20), dict(label='30 gallons or more', value=30)]),
            dict(key='heat', q='Will the tank have a heater?', options=[
                dict(label='Yes, a heater set for tropical fish', value='heated'),
                dict(label='No heater; the room stays between about 65 and 77°F', value='none')]),
            dict(key='water', q='What is your tap water like?', options=[
                dict(label='Hard or alkaline (white scale on taps, pH 7.5+)', value='hard'),
                dict(label='Soft or slightly acidic (pH under 7)', value='soft'),
                dict(label='I don’t know', value='unknown')]),
            dict(key='style', q='What do you want your tank to look like?', options=[
                dict(label='One showpiece fish', value='solo'), dict(label='A busy school swimming together', value='group'),
                dict(label='A calm mix of different fish', value='community'), dict(label='Fish that breed and have babies', value='breeding')]),
            dict(key='cleaner', q='Do you want a fish that helps with leftover food or algae?', options=[
                dict(label='Yes', value='yes'), dict(label='Not important', value='no')]),
        ]),
        how='<h2>How the quiz picks your fish</h2><p>Every answer narrows the list of ten beginner species:</p><ul>'
            '<li><strong>Tank size</strong> removes any fish whose minimum tank is bigger than yours.</li>'
            '<li><strong>No heater</strong> keeps only fish that live in room-temperature water: zebra danios, platies, swordtails and bristlenose plecos.</li>'
            '<li><strong>Soft water</strong> removes mollies, platies and swordtails, which need harder, alkaline water.</li>'
            '<li><strong>The look you want</strong> and <strong>a clean-up crew</strong> rank what is left, with the most forgiving fish first.</li></ul>'
            '<p>Whatever you choose, <a href="/guides/how-to-cycle-a-fish-tank/">cycle the tank</a> before you add fish, and add a few at a time.</p>',
        faq=[('What is the easiest fish for a beginner?', 'Zebra danios, guppies and platies are the most forgiving. They handle a wide range of water and recover from small mistakes better than most fish.'),
             ('Can I keep a fish without a heater?', 'Yes, if the room stays between about 65 and 77°F. Zebra danios, platies and swordtails handle cooler water; bettas, tetras and guppies need a heater.'),
             ('What size tank should a beginner buy?', 'A 10–20 gallon tank is the easiest starting point. Larger volumes change temperature and water chemistry more slowly, so mistakes are less harmful.')],
    ),
    dict(
        slug='is-my-tank-ready-for-fish',
        title='Is My Tank Ready for Fish? 8-Question Checklist Quiz',
        h1='Is My Tank Ready for Fish? 8-Question Checklist',
        desc='Check whether your new aquarium is ready for fish: cycle, ammonia, nitrite, nitrate, dechlorinator, temperature and stocking, with a fix for anything that is not ready.',
        icon='✅',
        meta='✅ 8 questions &nbsp;|&nbsp; ⏱️ 1 minute &nbsp;|&nbsp; 🧪 Fix list for anything missing',
        intro='<p>Adding fish to a tank that is not ready is the most common reason new fish die. Answer eight yes-or-no questions about your tank and water tests, and you will get a clear <strong>ready, almost ready or not ready</strong> result with what to fix first.</p>',
        cfg=dict(id='tank_ready', kind='checklist', questions=[
            dict(q='Has the tank been running with its filter for at least 2 weeks?', short='Cycle time', critical=False,
                 fix='A new tank usually needs 2–6 weeks for beneficial bacteria to grow.', link=['/guides/how-to-cycle-a-fish-tank/', 'How to cycle a fish tank']),
            dict(q='Does ammonia test at 0 ppm?', short='Ammonia', critical=True,
                 fix='Any ammonia means the cycle is not finished. Keep cycling and test every few days.', link=['/guides/how-to-lower-ammonia-in-aquarium/', 'How to lower ammonia']),
            dict(q='Does nitrite test at 0 ppm?', short='Nitrite', critical=True,
                 fix='Nitrite is toxic and shows the second stage of the cycle is still running.', link=['/tools/aquarium-cycle-tracker/', 'Track your cycle']),
            dict(q='Does nitrate show on your test (above 0 ppm)?', short='Nitrate', critical=False,
                 fix='Some nitrate with zero ammonia and nitrite is the sign that the cycle has completed.', link=['/guides/aquarium-water-parameters/', 'Aquarium water parameters']),
            dict(q='Did you treat the tap water with a dechlorinator (water conditioner)?', short='Dechlorinator', critical=True,
                 fix='Chlorine and chloramine in tap water burn gills and kill filter bacteria. Treat every fill and every water change.', link=['/guides/how-to-prepare-water-for-fish-tank/', 'How to prepare water for a fish tank']),
            dict(q='Does the temperature stay steady in the right range for your fish?', short='Temperature', critical=False,
                 fix='Run the heater for a day or two and check the thermometer morning and night before adding fish.', link=['/tools/aquarium-heater-calculator/', 'Aquarium heater calculator']),
            dict(q='Have you checked that the fish you want fit your tank size?', short='Stocking', critical=False,
                 fix='Plan around adult size and add only a few fish at a time.', link=['/tools/fish-tank-stocking-calculator/', 'Fish tank stocking calculator']),
            dict(q='Do you have a liquid test kit for ammonia, nitrite and nitrate?', short='Test kit', critical=False,
                 fix='Strips are fine for a quick check, but a liquid kit is more reliable while a tank cycles.', link=['/guides/api-master-test-kit/', 'API Master Test Kit guide']),
        ], next=[['/tools/aquarium-cycle-tracker/', 'Aquarium cycle tracker'], ['/tools/water-parameter-checker/', 'Water parameter checker'],
                 ['/tools/which-fish-should-i-get/', 'Which fish should I get? quiz']]),
        how='<h2>What makes a tank ready</h2><p>A tank is ready when the <strong>nitrogen cycle</strong> is complete: bacteria in the filter turn fish waste (ammonia) into nitrite and then into much less harmful nitrate. You know it is done when ammonia and nitrite both read 0 ppm and nitrate is showing. Three answers are treated as critical, because getting them wrong harms fish within hours or days: ammonia, nitrite and dechlorinating the water.</p>'
            '<p>Read more in <a href="/guides/new-tank-syndrome/">new tank syndrome</a> and <a href="/guides/how-to-cycle-a-fish-tank/">how to cycle a fish tank</a>.</p>',
        faq=[('How long before I can add fish to a new tank?', 'Usually 2–6 weeks. Go by your water tests rather than the calendar: ammonia and nitrite at 0 ppm with some nitrate.'),
             ('Can I add fish on the same day I set up the tank?', 'Only with a fish-in cycle, which means very few fish, light feeding and daily testing. A fishless cycle is safer for the fish.'),
             ('How many fish should I add first?', 'Start with a few small, hardy fish so the bacteria can catch up with the extra waste, then add more over the following weeks.')],
    ),
    dict(
        slug='fishkeeping-quiz',
        title='Fishkeeping Quiz: 10 Questions Every Beginner Should Know',
        h1='Fishkeeping Quiz: How Much Do You Know About Fish Care?',
        desc='Test your aquarium knowledge with 10 quick questions on water quality, cycling, feeding and common fish. Each answer explains why and links to the full guide.',
        icon='🧠',
        meta='🧠 10 questions &nbsp;|&nbsp; ⏱️ 2 minutes &nbsp;|&nbsp; 📚 Explanation for every answer',
        intro='<p>How much do you really know about keeping fish? These ten questions cover the basics that keep fish alive: water quality, cycling, feeding and a few popular species. Every answer comes with a short explanation and a link to the full guide.</p>',
        cfg=dict(id='fishkeeping_trivia', kind='trivia', questions=[
            dict(q='In a cycled freshwater tank, what should ammonia read?', why='Ammonia should always be 0 ppm. Any reading means waste is building up faster than the filter can process it.',
                 link=['/guides/aquarium-water-parameters/', 'Aquarium water parameters'],
                 options=[dict(label='0 ppm', correct=True), dict(label='About 1 ppm'), dict(label='Up to 5 ppm'), dict(label='It does not matter')]),
            dict(q='How long does it usually take to cycle a new aquarium?', why='Most tanks take 2–6 weeks for beneficial bacteria to grow in the filter.',
                 link=['/guides/how-to-cycle-a-fish-tank/', 'How to cycle a fish tank'],
                 options=[dict(label='One day'), dict(label='2–6 weeks', correct=True), dict(label='6 months'), dict(label='It is ready as soon as the water is clear')]),
            dict(q='What does a water conditioner (dechlorinator) do?', why='It neutralizes chlorine and chloramine in tap water, which damage gills and kill filter bacteria.',
                 link=['/guides/how-to-prepare-water-for-fish-tank/', 'How to prepare water for a fish tank'],
                 options=[dict(label='Removes chlorine and chloramine', correct=True), dict(label='Raises the temperature'), dict(label='Feeds the fish'), dict(label='Removes nitrate')]),
            dict(q='What is the smallest tank we recommend for one betta?', why='A betta needs at least 5 gallons with a heater and filter. Bowls and cups swing in temperature and build up ammonia quickly.',
                 link=['/guides/betta-fish-care/', 'Betta fish care guide'],
                 options=[dict(label='A 1-quart cup'), dict(label='A 1-gallon bowl'), dict(label='5 gallons', correct=True), dict(label='75 gallons')]),
            dict(q='Tiny white spots like grains of salt on a fish’s body and fins usually mean…', why='That is the classic sign of ich (white spot disease), a parasite that needs treating promptly.',
                 link=['/guides/ich-treatment/', 'Ich treatment schedule'],
                 options=[dict(label='The fish is old'), dict(label='Ich (white spot disease)', correct=True), dict(label='Too much light'), dict(label='Normal breeding color')]),
            dict(q='How should zebra danios be kept?', why='Zebra danios are schooling fish and become stressed alone. Keep at least six.',
                 link=['/guides/zebra-danio-fish-care/', 'Zebra danio care'],
                 options=[dict(label='Alone'), dict(label='In pairs'), dict(label='In groups of 6 or more', correct=True), dict(label='With a goldfish')]),
            dict(q='Goldfish are best described as…', why='Goldfish are coldwater fish. They do best in cooler water than tropical community fish, and they need far more room than a bowl.',
                 link=['/guides/goldfish-care/water-parameters/', 'Goldfish water parameters'],
                 options=[dict(label='Tropical fish that need 82°F'), dict(label='Coldwater fish', correct=True), dict(label='Saltwater fish'), dict(label='Bowl fish that need no filter')]),
            dict(q='A common rule for how much to feed at once is…', why='Feed no more than the fish finish in about two minutes. Leftover food rots and raises ammonia.',
                 link=['/tools/fish-feeding-calculator/', 'Fish feeding calculator'],
                 options=[dict(label='As much as they will eat all day'), dict(label='What they finish in about two minutes', correct=True), dict(label='One big meal a week'), dict(label='A full pinch per fish')]),
            dict(q='Can two male bettas share a tank?', why='No. Male bettas are territorial and will fight, often to serious injury.',
                 link=['/guides/betta-fish-care/', 'Betta fish care guide'],
                 options=[dict(label='Yes, they keep each other company'), dict(label='Only in a 10-gallon tank'), dict(label='No, they will fight', correct=True), dict(label='Only if they are the same color')]),
            dict(q='Which of these is the main way to keep nitrate down?', why='Nitrate builds up over time. Regular partial water changes, live plants and careful feeding keep it low.',
                 link=['/tools/water-change-schedule/', 'Water change schedule'],
                 options=[dict(label='Adding more fish'), dict(label='Partial water changes', correct=True), dict(label='Turning the filter off at night'), dict(label='Adding aquarium salt')]),
        ], bands=[dict(min=9, text='Excellent. You know the fundamentals that keep fish healthy.'),
                  dict(min=6, text='Good start. A few gaps, but nothing a couple of guides won’t fix.'),
                  dict(min=0, text='Everyone starts somewhere. The guides below cover exactly what you missed.')],
            next=[['/tools/is-my-tank-ready-for-fish/', 'Is my tank ready for fish?'], ['/tools/which-fish-should-i-get/', 'Which fish should I get?']]),
        how='<h2>About this quiz</h2><p>The questions cover the mistakes that cause most beginner fish losses: skipping the cycle, untreated tap water, overfeeding and keeping fish in tanks that are too small or with the wrong companions. Answers follow our <a href="/editorial-policy/">editorial policy</a> and the linked care guides.</p>',
        faq=[('What do beginners get wrong most often?', 'Adding fish before the tank has cycled. Ammonia and nitrite spike in a new tank and harm fish within days.'),
             ('How often should I test my aquarium water?', 'Test every few days while a tank cycles, then weekly once it is stable, and any time fish look unwell.')],
    ),
]

QUIZ_CSS = """<style id="quiz-css">
#quiz{margin:22px 0;padding:22px;border-radius:16px;border:1px solid rgba(125,180,210,.35);background:rgba(37,150,215,.08)}
.qz-progress{height:6px;border-radius:6px;background:rgba(125,180,210,.25);overflow:hidden;margin-bottom:10px}
.qz-progress span{display:block;height:100%;background:#25D7FF;transition:width .25s}
.qz-step{font-size:.85rem;opacity:.75;margin:0 0 6px}
.qz-q{border:0;margin:0;padding:0}
.qz-q legend{font-size:1.2rem;font-weight:700;margin-bottom:12px;outline:none}
.qz-opt{display:flex;gap:10px;align-items:center;padding:12px 14px;margin:0 0 8px;border-radius:12px;border:1px solid rgba(125,180,210,.4);cursor:pointer}
.qz-opt:hover{background:rgba(37,150,215,.12)}
.qz-opt input{width:18px;height:18px;flex:none}
.qz-opt.ok{border-color:#39F2C5;background:rgba(57,242,197,.12)}
.qz-opt.bad{border-color:#FF6B78;background:rgba(255,107,120,.12)}
.qz-fb p{margin:10px 0 0;padding:10px 12px;border-radius:10px;background:rgba(0,0,0,.15)}
.qz-fb a,.qz-result a{color:inherit;text-decoration:underline}
.qz-nav{display:flex;justify-content:space-between;align-items:center;margin-top:14px}
.qz-back{color:inherit}
.qz-next[disabled]{opacity:.45;cursor:not-allowed}
.qz-result h2{margin-top:0}
.qz-card{padding:14px 16px;border-radius:12px;border:1px solid rgba(125,180,210,.4);margin:0 0 10px}
.qz-card h3{margin:0 0 4px}
.qz-card p{margin:0 0 6px}
.qz-facts{font-size:.9rem;opacity:.85}
.qz-note{font-size:.92rem;opacity:.85}
.qz-links,.qz-fix{padding-left:20px}
.qz-links li,.qz-fix li{margin:0 0 6px}
</style>"""


def page(q):
    url = f"{SITE}/tools/{q['slug']}/"
    s = SHELL
    t = html.escape(q['title'])
    d = html.escape(q['desc'])
    s = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*"/>', f'<meta name="description" content="{d}"/>', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*"/>', f'<link rel="canonical" href="{url}"/>', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*"/>', f'<meta property="og:title" content="{t}"/>', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*"/>', f'<meta property="og:description" content="{d}"/>', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*"/>', f'<meta property="og:url" content="{url}"/>', s, count=1)
    # structured data: replace the tool's own blocks
    s = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
    ld = [
        {'@context': 'https://schema.org', '@type': 'WebPage', 'name': q['title'], 'description': q['desc'], 'url': url,
         'dateModified': '2026-12-07', 'publisher': {'@type': 'Organization', 'name': 'FishCare AI', 'url': SITE + '/'}},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Tools', 'item': SITE + '/tools/'},
            {'@type': 'ListItem', 'position': 3, 'name': q['title'].split(':')[0].split('?')[0] + ('?' if '?' in q['title'].split(':')[0] else ''), 'item': url}]},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in q['faq']]},
    ]
    ldhtml = ''.join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    s = s.replace('</head>', ldhtml + '\n' + QUIZ_CSS + '\n</head>', 1)

    faq = ''.join(f'<h3>{html.escape(a)}</h3><p>{html.escape(b)}</p>' for a, b in q['faq'])
    others = [x for x in QUIZZES if x is not q]
    aside_links = ''.join(f'<a href="/tools/{x["slug"]}/">{x["icon"]} {html.escape(x["title"].split(":")[0])}</a>' for x in others)
    cfg = json.dumps(q['cfg'], ensure_ascii=False).replace('</', '<\\/')
    crumb = html.escape(q['title'].split(':')[0])
    main = f'''<main>
<section class="guide-hero">
  <div class="con">
    <div class="breadcrumb">
      <a href="/">Home</a><span>/</span>
      <a href="/tools/">Tools</a><span>/</span>
      <span style="color:rgba(255,255,255,.9)">{crumb}</span>
    </div>
    <div class="tag" style="background:rgba(255,255,255,.18);color:rgba(255,255,255,.92)">{q['icon']} Free Quiz</div>
    <h1>{html.escape(q['h1'])}</h1>
    <div class="guide-meta">{q['meta']}</div>
  </div>
</section>

<div class="artlay">
  <article class="artc">
    <p class="page-meta">Updated {UPDATED} · FishCare AI editorial team</p>
    {q['intro']}
    <div id="quiz" aria-live="polite"><noscript><p>This quiz needs JavaScript. You can read the same advice in our <a href="/guides/fish-care-for-beginners/">fish care for beginners</a> guide.</p></noscript></div>
    <script type="application/json" id="quiz-data">{cfg}</script>
    {q['how']}
    <h2>FAQ</h2>
    {faq}
  </article>
  <aside class="sidebar">
    <div class="cluster-nav">
      <p class="sb-h">More quizzes</p>
      {aside_links}
    </div>
    <div class="cluster-nav">
      <p class="sb-h">Free tools</p>
      <a href="/tools/fish-compatibility-checker/">🐟 Compatibility Checker</a>
      <a href="/tools/fish-tank-stocking-calculator/">📏 Stocking Calculator</a>
      <a href="/tools/aquarium-cycle-tracker/">🔄 Cycle Tracker</a>
      <a href="/tools/fish-symptom-checker/">🩺 Symptom Checker</a>
    </div>
  </aside>
</div>
</main>'''
    s = s[:s.find('<main>')] + main + s[s.find('</main>') + len('</main>'):]
    # drop the tool's own inline script after the footer; keep site-wide scripts in <head>
    foot_end = s.find('</footer>') + len('</footer>')
    tail = s[foot_end:]
    tail = re.sub(r'<script>.*?</script>', '', tail, flags=re.S)
    tail = tail.replace('</body>', f'<script defer src="/assets/quiz.js?v={VER}"></script>\n</body>', 1)
    s = s[:foot_end] + tail
    out = f"tools/{q['slug']}/index.html"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    return out


YES_NO = [dict(label='Yes', value='yes'), dict(label='No', value='no'), dict(label='Not sure', value='unsure')]
for _q in QUIZZES:
    if _q['cfg']['kind'] == 'checklist':
        for _x in _q['cfg']['questions']:
            _x['options'] = YES_NO

if __name__ == '__main__':
    for q in QUIZZES:
        print(page(q))
