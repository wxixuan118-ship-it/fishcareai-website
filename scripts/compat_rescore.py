"""Rescore compatibility pair pages and fix the pair tank minimum (Tasks 15-16).

How it works ("rebase"): for every pair page, the original generator renders
the page twice from the same seeds:
  OLD - exactly the rules and data that produced the live pages (verified to
        reproduce all 3,184 live scores);
  NEW - corrected rules:
        * the pair minimum tank is never below either species' own minimum;
        * the size-gap predation cap uses the gape model in compat_quant.swallow
          (quarter-length rule, armored catfish, shrimp and snail rules)
          instead of "3x longer and either fish eats small fish";
        * clown loach and discus are no longer flagged as fish-eaters.
Every line that differs between OLD and NEW is replaced in the live page only
where the OLD line is found verbatim and exactly once, so edits made after
generation (onpage upgrades, the quant card, manual fixes) are preserved.
Lines that cannot be placed are reported, never guessed.

Usage:
  python3 scripts/compat_rescore.py --report          # score/verdict changes, no writes
  python3 scripts/compat_rescore.py slug [slug ...]
  python3 scripts/compat_rescore.py --range a-l | --all  [--dry-run]
"""
from __future__ import annotations

import argparse
import copy
import difflib
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compat_quant as q  # noqa: E402

v1, v2 = q.v1, q.v2
COMPAT = q.COMPAT

# The 25 hand-written deep bodies (data-pipeline/compatibility_deep/*.json) do not
# depend on score or tank, so both renders get the same placeholder; this also
# avoids reading files that may be iCloud placeholders.
_DEEP_FILES = {p.name for p in v2.DEEP.iterdir()} if v2.DEEP.exists() else set()
v2.render_deep_json = lambda sa, sb: ("<!--deep-json-->" if f"{sa}-and-{sb}.json" in _DEEP_FILES else None)
_TOP = v2.top_pairs()
v2.top_pairs = lambda: _TOP

ORIG_ENHANCED = v2.enhanced_compat
ORIG_MIN_TANK = v1.min_tank_size


def _dataset(fixed):
    data = copy.deepcopy(q.SPECIES)
    for slug, fish in data.items():
        # Scoring uses the generator's own zones; compat_quant.ZONE is display-only.
        fish["zone"] = v2._zone(slug, {}) if slug in v1.SPECIES and slug not in v2.V2_FACTS else (
            v2.V2_FACTS[slug][9] if slug in v2.V2_FACTS else fish["zone"])
        fish.setdefault("desc", "")
        fish.setdefault("care", "intermediate")
        fish.setdefault("diet", "omnivore")
        fish.setdefault("wiki", v2.WIKI_FINAL.get(slug, f"/wiki/{slug}/"))
    if not fixed:
        data["clown-loach"]["eats_small"] = True
        data["discus"]["eats_small"] = True
    return data


# Keep v1's original records for fields only v1 has (desc, wiki, care...).
_V1_ORIG = copy.deepcopy(v1.SPECIES)
_ORDER = list(_V1_ORIG) + list(v2.V2_ADDITIONS)   # generator insertion order (tie-breaks)
OLD = {s: _dataset(False)[s] for s in _ORDER}
NEW = {s: _dataset(True)[s] for s in _ORDER}
for slug, rec in _V1_ORIG.items():
    for key, value in rec.items():
        if key not in ("eats_small", "zone", "min_tank_gal"):
            OLD[slug].setdefault(key, value)
            NEW[slug].setdefault(key, value)
        if key in ("desc", "wiki", "care", "diet"):
            OLD[slug][key] = value
            NEW[slug][key] = value


def new_min_tank(a, b):
    return max(ORIG_MIN_TANK(a, b), a.get("min_tank_gal", 0), b.get("min_tank_gal", 0))


# Hand-written pilot pages whose copy argues a hard "no" keep their original score,
# so the verdict never contradicts the long-form text written for them.
_PILOT_SRC = (q.ROOT / "data-pipeline" / "upgrade_compatibility_pilot.py").read_text(encoding="utf-8")
PILOT_LOCK = {frozenset(q.split_slug(k) or ()) for k, cat in re.findall(
    r'^\s+"([a-z0-9-]+-and-[a-z0-9-]+)": \("(\w+)"', _PILOT_SRC, re.M) if cat not in ("caution", "compatible")}


def new_compat(sa, sb):
    a, b = v1.SPECIES[sa], v1.SPECIES[sb]
    if frozenset((sa, sb)) in PILOT_LOCK:
        saved = a["eats_small"], b["eats_small"]
        a["eats_small"], b["eats_small"] = OLD[sa]["eats_small"], OLD[sb]["eats_small"]
        try:
            return ORIG_ENHANCED(sa, sb)
        finally:
            a["eats_small"], b["eats_small"] = saved
    saved = a["eats_small"], b["eats_small"]
    a["eats_small"] = b["eats_small"] = False          # disable the old size-gap cap
    try:
        r = ORIG_ENHANCED(sa, sb)
    finally:
        a["eats_small"], b["eats_small"] = saved
    if r["score"] == 0 or frozenset((sa, sb)) == frozenset(("discus", "cardinal-tetra")):
        return r
    level, sentence = q.swallow(a, b, sa, sb)
    cap = None
    shrimp = "cherry-shrimp" in (sa, sb)
    big = a if a["size"] >= b["size"] else b
    if level == "High":
        cap = 58 if shrimp and not big.get("eats_small") else 32
    elif level == "Moderate" and not shrimp and (big.get("eats_small") or "armored" in sentence or "snail" in sentence):
        cap = 58
    if level != "Low":
        # Same slot the old predation issue used: after water-type and special-rule notes.
        special_bad, special_warn, _ = v1.get_special_rule(sa, sb)
        slot = (a["water"] != b["water"]) + bool(special_bad or special_warn)
        r["issues"].insert(slot, f"{sentence} Predation risk: {level.lower()}.")
    if cap is not None and r["score"] > cap:
        r["score"] = cap
    r["verdict"] = "compatible" if r["score"] >= 75 else "caution" if r["score"] >= 45 else "incompatible"
    r["color"] = {"compatible": "#27AE60", "caution": "#F39C12", "incompatible": "#E74C3C"}[r["verdict"]]
    return r


_CACHE = {"old": {}, "new": {}}


def _cached(mode, fn):
    cache = _CACHE[mode]

    def wrapper(sa, sb):
        key = (sa, sb)
        if key not in cache:
            cache[key] = fn(sa, sb)
        return cache[key]
    return wrapper


_FNS = {"old": _cached("old", ORIG_ENHANCED), "new": _cached("new", new_compat)}


def use(mode):
    # Swap whole dicts (no copying): every generator function looks SPECIES up at call time.
    v1.SPECIES = OLD if mode == "old" else NEW
    v2.enhanced_compat = _FNS[mode]
    v1.compute_compat = _FNS[mode]
    v1.min_tank_size = ORIG_MIN_TANK if mode == "old" else new_min_tank


_SEMI = re.compile(r"\b(is) semi\b(?![-\w])")
_AN = re.compile(r"\ba (?=[AEIOU])")


def normalize(text):
    """Replay the later sitewide copy fixes so rendered lines match live lines."""
    return _AN.sub("an ", _SEMI.sub(r"\1 semi-aggressive", text))


def render(sa, sb, mode):
    use(mode)
    result = v2.enhanced_compat(sa, sb)
    return normalize(v2.inject_v2(v1.make_page(sa, sb), sa, sb, result)), result


def score_of(sa, sb, mode):
    use(mode)
    return v2.enhanced_compat(sa, sb)


def rebase(live, old, new):
    """Apply OLD->NEW line changes to the live page. Returns (text, applied, failed)."""
    ol, nl = old.splitlines(keepends=True), new.splitlines(keepends=True)
    sm = difflib.SequenceMatcher(None, ol, nl, autojunk=False)
    applied, failed = 0, []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if tag in ("replace", "delete") and i2 - i1 == j2 - j1:
            pairs = list(zip(ol[i1:i2], nl[j1:j2]))       # line by line keeps anchors small
        else:
            pairs = [("".join(ol[i1:i2]), "".join(nl[j1:j2]))]
        for o, n in pairs:
            if o == n:
                continue
            if not o:                                        # pure insert: anchor on previous line
                anchor = ol[i1 - 1] if i1 else ""
                if anchor and live.count(anchor) == 1:
                    live = live.replace(anchor, anchor + n); applied += 1
                else:
                    failed.append(n[:120])
                continue
            if o not in live and n.strip() and n in live:
                continue                                     # already applied (rerun, or a repeated line)
            if live.count(o) == 1:
                live = live.replace(o, n); applied += 1
            elif live.count(o) > 1 and live.count(o) == old.count(o) and new.count(n) >= old.count(o):
                live = live.replace(o, n); applied += 1      # a line the template repeats
            elif live.count(o.rstrip("\n")) == 1:
                live = live.replace(o.rstrip("\n"), n.rstrip("\n")); applied += 1
            else:
                failed.append(o[:120])
    return live, applied, failed


def pages(args):
    names = sorted(d.name for d in COMPAT.iterdir() if "-and-" in d.name)
    if args.slugs:
        return args.slugs
    if args.range:
        lo, hi = args.range.split("-")
        return [n for n in names if lo <= n[0] <= hi]
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--range")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    stats, moves, fails = Counter(), Counter(), []
    for slug in pages(args):
        pair = q.split_slug(slug)
        if not pair:
            stats["skip"] += 1
            continue
        if args.report:
            o, n = score_of(*pair, "old"), score_of(*pair, "new")
            if o["score"] != n["score"]:
                stats["score-changed"] += 1
                moves[(o["verdict"], n["verdict"])] += 1
            continue
        p = COMPAT / slug / "index.html"
        live = p.read_text(encoding="utf-8")
        old, _ = render(*pair, "old")
        new, _ = render(*pair, "new")
        if old == new:
            stats["unchanged"] += 1
            continue
        out, applied, failed = rebase(live, old, new)
        stats["changed"] += 1
        if failed:
            stats["with-failures"] += 1
            fails.append((slug, failed))
        if not args.dry_run and out != live:
            p.write_text(out, encoding="utf-8")
    print(dict(stats))
    if moves:
        for k, v in sorted(moves.items(), key=lambda x: -x[1]):
            print(f"  {k[0]} -> {k[1]}: {v}")
    for slug, f in fails[:15]:
        print("FAIL", slug, f[:3])
    if fails:
        Path(q.ROOT.parent / "fishcareai-website" / "scripts").exists()


if __name__ == "__main__":
    main()
