"""Export Gemini jobs for compatibility pairs ordered by GSC clicks."""
import csv, json, sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_compatibility_pages as v1
import generate_compatibility_pages_v2 as v2

v2.load_catalogue()
v1.compute_compat = v2.enhanced_compat

CSV = '/Users/viki/Documents/fishcareai/adsense-audit/compat-pages-with-clicks-2026-11-30.csv'
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 60
DONE = {p.stem for p in Path('data-pipeline/compatibility_deep').glob('*.json') if not p.stem.startswith('_')}

rows = []
for r in csv.DictReader(open(CSV)):
    slug = r['slug']
    if '-and-' not in slug:
        continue
    sa, sb = slug.split('-and-', 1)
    if sa not in v1.SPECIES or sb not in v1.SPECIES:
        continue
    rows.append((int(r['clicks']), int(r['impr']), slug, sa, sb))

rows.sort(key=lambda x: (-x[0], -x[1]))
jobs = []
for clicks, impr, pair, sa, sb in rows:
    if pair in DONE:
        continue
    a, b = v1.SPECIES[sa], v1.SPECIES[sb]
    r = v2.enhanced_compat(sa, sb)
    mt = v1.min_tank_size(a, b)
    m = v1.pair_math(a, b, mt)
    alts = []
    for other in v1.SPECIES:
        if other in (sa, sb):
            continue
        p2 = (sa + '-and-' + other) if sa < other else (other + '-and-' + sa)
        if p2 in v2.REMOVED_PAIRS:
            continue
        rr = v2.enhanced_compat(sa, other)
        if rr['verdict'] != 'incompatible':
            alts.append((rr['score'], v1.SPECIES[other]['name']))
    alts.sort(key=lambda x: -x[0])
    jobs.append({
        'pair': pair, 'priority': clicks * 100 + min(impr, 500), 'clicks': clicks, 'impr': impr,
        'a': {k: a[k] for k in ('name', 'sci', 'temp_min', 'temp_max', 'ph_min', 'ph_max', 'temperament', 'size', 'min_group', 'diet')},
        'b': {k: b[k] for k in ('name', 'sci', 'temp_min', 'temp_max', 'ph_min', 'ph_max', 'temperament', 'size', 'min_group', 'diet')},
        'score': r['score'], 'verdict': r['verdict'], 'issues': r.get('issues', [])[:3],
        'min_tank': mt, 'gpi': round(m['gpi'], 2), 'inches': round(m['inches'], 1),
        't_lo': m['t_lo'], 't_hi': m['t_hi'], 'p_lo': round(m['p_lo'], 2), 'p_hi': round(m['p_hi'], 2),
        'ratio': round(m['ratio'], 2), 'alternatives': [n for _, n in alts[:3]],
    })
    if len(jobs) >= LIMIT:
        break

Path('/tmp/compat_jobs_traffic.json').write_text(json.dumps(jobs, ensure_ascii=False, indent=1))
print(f'jobs={len(jobs)} first={jobs[0]["pair"] if jobs else "-"} last={jobs[-1]["pair"] if jobs else "-"}')
