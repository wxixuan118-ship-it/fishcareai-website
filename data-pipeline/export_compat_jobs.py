"""Export top-N compatibility jobs (facts + scores) for the Gemini writer."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_compatibility_pages as v1
import generate_compatibility_pages_v2 as v2

v2.load_catalogue()
v1.compute_compat = v2.enhanced_compat

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 250
rows = []
for sa, sb in __import__('itertools').combinations(sorted(v1.SPECIES), 2):
    pair = f"{sa}-and-{sb}"
    if pair in v2.REMOVED_PAIRS:
        continue
    r = v2.enhanced_compat(sa, sb)
    rows.append((v2.seo_priority(sa, sb, r), pair, sa, sb, r))

rows.sort(key=lambda x: -x[0])
jobs = []
for prio, pair, sa, sb, r in rows[:LIMIT]:
    a, b = v1.SPECIES[sa], v1.SPECIES[sb]
    mt = v1.min_tank_size(a, b)
    m = v1.pair_math(a, b, mt)
    alts = []
    for other in v1.SPECIES:
        if other in (sa, sb):
            continue
        rr = v2.enhanced_compat(sa, other)
        if rr["verdict"] != "incompatible":
            alts.append((rr["score"], v1.SPECIES[other]["name"]))
    alts.sort(key=lambda x: -x[0])
    jobs.append({
        "pair": pair, "priority": prio,
        "a": {k: a[k] for k in ("name", "sci", "temp_min", "temp_max", "ph_min", "ph_max", "temperament", "size", "min_group", "diet")},
        "b": {k: b[k] for k in ("name", "sci", "temp_min", "temp_max", "ph_min", "ph_max", "temperament", "size", "min_group", "diet")},
        "score": r["score"], "verdict": r["verdict"],
        "issues": r.get("issues", [])[:3],
        "min_tank": mt, "gpi": round(m["gpi"], 2), "inches": round(m["inches"], 1),
        "t_lo": m["t_lo"], "t_hi": m["t_hi"], "p_lo": round(m["p_lo"], 2), "p_hi": round(m["p_hi"], 2),
        "ratio": round(m["ratio"], 2),
        "alternatives": [n for _, n in alts[:3]],
    })

out = Path('/tmp/compat_jobs.json')
out.write_text(json.dumps(jobs, ensure_ascii=False, indent=1))
print(f'wrote {len(jobs)} jobs to {out}; top={jobs[0]["pair"]} prio={jobs[0]["priority"]}; last={jobs[-1]["pair"]} prio={jobs[-1]["priority"]}')
