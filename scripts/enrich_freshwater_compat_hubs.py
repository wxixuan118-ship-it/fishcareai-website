#!/usr/bin/env python3
"""Add a tank-mate guide to freshwater compatibility hubs (compatibility/<species>/index.html).

Most freshwater hubs were a care-baseline card plus ~78 score rows: about 550 words, under the
650-word content gate in assets/site-compliance.js, so they carried no ads and gave readers no
summary. This writes, per species and only from data the site already publishes:

  - an intro paragraph with the hub's own verdict counts;
  - "Best tank mates" and "Fish to avoid" cards (8 each) ranked by the scores printed on the hub,
    each with the reason taken from the compatibility model (shared temperature/pH, temperament,
    adult size, swim zone, the curated special rules);
  - after the full list: water-parameter fit, size and predation, a stocking example with the
    model's minimum tank, how the score works, and a FAQ (+ FAQPage JSON-LD).

Species figures come from data-pipeline/generate_compatibility_pages(_v2).py (v1 SPECIES + V2_FACTS);
the raw enrichment file is not needed. Rankings use the hub's displayed scores (they are rescored by
scripts/compat_rescore.py / sync_hub_scores.py), never the model's raw score.

Blocks sit between <!-- hubguide:*:start/end --> markers, so reruns replace them. Score rows are not touched.

Usage: python3 scripts/enrich_freshwater_compat_hubs.py [--dry-run] [--min-words N] [slug ...]
  Without slugs: every freshwater hub whose <main> has fewer than --min-words words (default 650)
  or that already carries hubguide markers.
"""
from __future__ import annotations

import html
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data-pipeline"))
import generate_compatibility_pages as v1  # noqa: E402
import generate_compatibility_pages_v2 as v2  # noqa: E402

COMPAT = ROOT / "compatibility"
SITE = "https://www.fishcareai.com"
MARINE = {"blue-tang", "coral-beauty", "firefish-goby", "flame-angelfish", "foxface-rabbitfish", "lionfish",
          "pajama-cardinalfish", "percula-clownfish", "royal-gramma", "watchman-goby", "yellow-tang"}

# The catalogue's swim zone is a keyword guess that files every invertebrate and otocinclus as "mid".
ZONE_OVERRIDE = {
    "otocinclus": "surfaces", "nerite-snail": "surfaces", "mystery-snail": "surfaces",
    "cherry-shrimp": "surfaces", "bristlenose-pleco": "bottom", "clown-pleco": "bottom",
    "zebra-pleco": "bottom", "kuhli-loach": "bottom", "clown-loach": "bottom", "yoyo-loach": "bottom",
    "zebra-loach": "bottom", "weather-loach": "bottom", "hillstream-loach": "bottom",
    "dwarf-chain-loach": "bottom", "rainbow-shark": "bottom", "senegal-bichir": "bottom",
    "fire-eel": "bottom", "african-butterfly-fish": "top", "hatchetfish": "top",
}
ZONE_TEXT = {"top": "near the surface", "mid": "in midwater", "bottom": "on the bottom",
             "surfaces": "grazing on glass, plants and décor"}
SNAILS = {"nerite-snail", "mystery-snail"}
INVERTS = {"nerite-snail", "mystery-snail", "cherry-shrimp"}
KOI_NOTE = ("<p>Koi are pond fish. Our 100-gallon figure is only a floor for juveniles; adults reaching 24 in "
            "need a pond of roughly 1,000 gallons or more with strong filtration.</p>")


def load_species() -> None:
    stub = {s: {"environment": {}, "behavior": {}, "sections": {}, "difficulty_level": "intermediate"}
            for s in v2.V2_ADDITIONS}
    tmp = Path(tempfile.gettempdir()) / "fc_v2_stub.json"
    tmp.write_text(json.dumps(stub), encoding="utf-8")
    if not Path(v2.RAW_DATA).exists():
        v2.RAW_DATA = tmp
    v2.load_catalogue()


def esc(s: str) -> str:
    return html.escape(str(s), quote=False)


def zone(slug: str) -> str:
    return ZONE_OVERRIDE.get(slug) or v1.SPECIES[slug].get("zone", "mid")


def num(x: float) -> str:
    return f"{x:g}"


def temp_band(a, b):
    lo, hi = max(a["temp_min"], b["temp_min"]), min(a["temp_max"], b["temp_max"])
    return lo, hi


def ph_band(a, b):
    lo, hi = max(a["ph_min"], b["ph_min"]), min(a["ph_max"], b["ph_max"])
    return lo, hi


def parse_pairs(slug: str, text: str):
    rows = []
    for href, color, score in re.findall(
            r'<a class="pair" href="/compatibility/([a-z0-9-]+)/">.*?<b style="color:(#[0-9A-Fa-f]+)">([^<]+)</b>',
            text, re.S):
        if href.startswith(slug + "-and-"):
            other = href[len(slug) + 5:]
        elif href.endswith("-and-" + slug):
            other = href[: -len(slug) - 5]
        else:
            continue
        if other not in v1.SPECIES:
            continue
        m = re.match(r"(\d+)/100\s*·\s*(.+)", html.unescape(score).strip())
        if not m:
            continue
        rows.append({"other": other, "href": f"/compatibility/{href}/", "score": int(m.group(1)),
                     "verdict": m.group(2).strip()})
    return rows


def first_sentence(text: str) -> str:
    text = text.strip()
    return text if text.endswith(".") else text + "."


def good_reason(s, o) -> str:
    a, b = v1.SPECIES[s], v1.SPECIES[o]
    parts = []
    lo, hi = temp_band(a, b)
    plo, phi = ph_band(a, b)
    if hi - lo >= 3:
        parts.append(f"shares {lo}–{hi}°F")
    elif hi >= lo:
        parts.append(f"temperatures meet only at {deg(lo, hi)}, so hold the heater there")
    if phi - plo >= 0.4:
        parts.append(f"pH {plo:.1f}–{phi:.1f}")
    ta, tb = a["temperament"], b["temperament"]
    if ta == tb == "peaceful":
        parts.append("both are peaceful")
    elif "aggressive" not in (ta, tb):
        parts.append(f"{b['name']} is {'peaceful' if tb == 'peaceful' else 'semi-aggressive'}")
    ratio = max(a["size"], b["size"]) / max(.25, min(a["size"], b["size"]))
    if ratio < 2:
        parts.append(f"close in adult size ({num(b['size'])} in vs {num(a['size'])} in)")
    else:
        parts.append(f"adult size {num(b['size'])} in")
    za, zb = zone(s), zone(o)
    if za != zb:
        parts.append(f"it spends its time {ZONE_TEXT[zb]}, away from {a['name']}")
    return "; ".join(parts) + "."


GENERIC = ("cool-water fish and", "adult size gap creates")


def deg(lo, hi) -> str:
    return f"{lo}°F" if lo == hi else f"{lo}–{hi}°F"


def predator(a_slug, b_slug):
    """(eater, prey) when the size rule applies and the bigger fish is not peaceful, else None."""
    a, b = v1.SPECIES[a_slug], v1.SPECIES[b_slug]
    big, small = (a, b) if a["size"] >= b["size"] else (b, a)
    if big["size"] / max(.25, small["size"]) >= 3 and big.get("eats_small") and big["temperament"] != "peaceful":
        return big, small
    return None


def bad_reason(s, o) -> str:
    r = v2.enhanced_compat(s, o)
    a, b = v1.SPECIES[s], v1.SPECIES[o]
    issues = [i for i in r["issues"] if i and not any(g in i for g in GENERIC)]
    if s in INVERTS or o in INVERTS:
        issues = [i for i in issues if not re.search(r"fin damage|fighting|chasing", i)]
    lo, hi = temp_band(a, b)
    out = []
    if hi < lo:
        out.append(f"No shared temperature: {a['name']} needs {a['temp_min']}–{a['temp_max']}°F, "
                   f"{b['name']} {b['temp_min']}–{b['temp_max']}°F.")
        issues = [i for i in issues if not re.search(r"temperature|°F|cool water|warm water", i, re.I)]
    pr = predator(s, o)
    if pr:
        out.append(f"{pr[0]['name']} grows to about {num(pr[0]['size'])} in and can prey on "
                   f"{pr[1]['name']} ({num(pr[1]['size'])} in).")
    if issues and len(out) < 2:
        out.append(first_sentence(re.sub(r"(\d+)–\1°F", r"\1°F", issues[0])))
    if not out:
        ratio = max(a["size"], b["size"]) / max(.25, min(a["size"], b["size"]))
        if ratio >= 3:
            out.append(f"Adult sizes differ about {ratio:.0f}× ({num(a['size'])} in vs {num(b['size'])} in), "
                       "enough for the larger fish to bully or outcompete the smaller one.")
        else:
            out.append(f"{b['name']} is {b['temperament']}, and the margins on water and space are thin.")
    return " ".join(out[:2])


def li(row, reason) -> str:
    name = v1.SPECIES[row["other"]]["name"]
    return (f'<li><a href="{row["href"]}"><strong>{esc(name)}</strong></a> '
            f'<span class="hg-score">{row["score"]}/100 · {esc(row["verdict"])}</span> — {esc(reason)}</li>')


def names(slugs, n=None) -> str:
    items = [v1.SPECIES[x]["name"] for x in (slugs[:n] if n else slugs)]
    if not items:
        return ""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def popular(slugs):
    return sorted(slugs, key=lambda x: -v2.POPULARITY.get(x, 50))


def build(slug: str, text: str):
    sp = v1.SPECIES[slug]
    name = sp["name"]
    rows = parse_pairs(slug, text)
    if len(rows) < 10:
        return None
    rows.sort(key=lambda r: (-r["score"], -v2.POPULARITY.get(r["other"], 50)))
    comp = [r for r in rows if r["verdict"].lower().startswith("compatible")]
    caut = [r for r in rows if "caution" in r["verdict"].lower()]
    notc = [r for r in rows if r["verdict"].lower().startswith("not")]
    best = rows[:8]
    worst = sorted(rows, key=lambda r: (r["score"], -v2.POPULARITY.get(r["other"], 50)))[:8]
    sci = sp.get("sci") or ""
    kind = "invertebrate" if slug in INVERTS else "fish"
    temper = {"peaceful": "peaceful", "semi": "semi-aggressive", "aggressive": "aggressive"}[sp["temperament"]]
    care = {"beginner": "beginner-friendly", "intermediate": "intermediate", "advanced": "advanced"}.get(sp.get("care"), "")

    intro = (
        f'<p class="hg-lede">{esc(name)}{f" (<em>{esc(sci)}</em>)" if sci and sci != "Aquarium species" else ""} '
        f"is {'an' if temper[0] in 'aeiou' else 'a'} {temper}, {care} {kind} that reaches about {num(sp['size'])} in and needs "
        f"{sp['temp_min']}–{sp['temp_max']}°F at pH {sp['ph_min']:.1f}–{sp['ph_max']:.1f}. "
        f"We scored {len(rows)} species against it: {len(comp)} come out Compatible, {len(caut)} Use Caution "
        f"and {len(notc)} Not Compatible. The two short lists below give the best and worst matches with the "
        f"reason for each; every name links to the full pair guide.</p>"
    )

    best_card = (
        f'<section class="card hg-card"><h2>Best tank mates for {esc(name)}</h2>'
        f"<p>The highest-scoring species on this page, in order. Scores include water, temperament, size, "
        f"swim zone and group needs.</p><ul class=\"hg-list\">"
        + "".join(li(r, good_reason(slug, r["other"])) for r in best) + "</ul></section>"
    )
    worst_card = (
        f'<section class="card hg-card"><h2>Fish to avoid with {esc(name)}</h2>'
        f"<p>The lowest-scoring pairings and the main reason each fails.</p><ul class=\"hg-list\">"
        + "".join(li(r, bad_reason(slug, r["other"])) for r in worst) + "</ul></section>"
    )

    # Water fit
    full, edge, none_ = [], [], []
    ph_miss = []
    for r in rows:
        o = v1.SPECIES[r["other"]]
        lo, hi = temp_band(sp, o)
        (full if hi - lo >= 3 else edge if hi >= lo else none_).append(r["other"])
        plo, phi = ph_band(sp, o)
        if phi < plo:
            ph_miss.append(r["other"])
    compat_slugs = [r["other"] for r in comp] or [r["other"] for r in best]
    t_lo = max([sp["temp_min"]] + [v1.SPECIES[x]["temp_min"] for x in compat_slugs[:5]])
    t_hi = min([sp["temp_max"]] + [v1.SPECIES[x]["temp_max"] for x in compat_slugs[:5]])
    keep = "keep the water" if sp["water"] == "coldwater" else "a heater set"
    setpoint = (
        f"With the top {'Compatible' if comp else 'scoring'} species, {keep} inside {t_lo}–{t_hi}°F suits all of them."
        if t_hi - t_lo >= 2 else
        f"The top matches do not share one comfortable band, so pick tank mates for the temperature you keep "
        f"rather than the other way round."
    )
    water = (
        f'<section class="card hg-card"><h2>Water parameters: who fits {esc(name)}</h2>'
        f"<p>{esc(name)} needs {sp['temp_min']}–{sp['temp_max']}°F. Of the {len(rows)} species scored here, "
        f"{len(full)} share at least 3°F of that range, {len(edge)} meet it only at the edge (0–2°F, no margin "
        f"for a drifting heater), and {len(none_)} share no temperature at all"
        + (f", including {esc(names(popular(none_), 4))}" if none_ else "") + ".</p>"
        f"<p>For pH, {name} is listed at {sp['ph_min']:.1f}–{sp['ph_max']:.1f}. "
        + (f"{len(ph_miss)} species have a pH range that does not meet it at all"
           + (f" (for example {esc(names(popular(ph_miss), 3))})" if ph_miss else "") + ". "
           if ph_miss else "Every species on this page overlaps that range somewhere, though some only narrowly. ")
        + f"{esc(setpoint)} Test before adding new fish and change no more than one parameter at a time.</p></section>"
    )

    # Size and predation
    size = sp["size"]
    eaten_by_it = [r["other"] for r in rows if (p := predator(slug, r["other"])) and p[0] is sp]
    if slug in SNAILS:
        eats_it = [r["other"] for r in rows
                   if any(re.search(r"\beat|snail", i, re.I) for i in v2.enhanced_compat(slug, r["other"])["issues"])]
    else:
        eats_it = [r["other"] for r in rows if (p := predator(slug, r["other"])) and p[1] is sp]
    sz = [f"<p>Adult {esc(name)} reach about {num(size)} in. Our model treats a fish as at risk when a predatory "
          f"tank mate is three or more times its length, since most fish can swallow prey about a third of their own size.</p>"]
    if eaten_by_it:
        sz.append(f"<p>By that rule {esc(name)} is a predation risk to {len(eaten_by_it)} of the species here, "
                  f"including {esc(names(popular(eaten_by_it), 5))}. Shrimp, fry and the smallest fish go first; "
                  f"slow, bottom-dwelling fish of similar bulk are usually left alone.</p>")
    else:
        sz.append(f"<p>{esc(name)} is not flagged as a predator of any species on this page at adult size.</p>")
    if eats_it:
        sz.append(f"<p>In the other direction, {len(eats_it)} species "
                  + ("are known to eat or pick at snails" if slug in SNAILS else "grow large and predatory enough to eat " + esc(name))
                  + ", "
                  f"such as {esc(names(popular(eats_it), 5))}. Keep them apart even if the tank is large.</p>")
    else:
        sz.append(f"<p>No species on this page is both predatory and large enough to treat adult {esc(name)} as food.</p>")
    size_card = f'<section class="card hg-card"><h2>Size and predation</h2>{"".join(sz)}</section>'

    # Stocking example
    zone_mates = {}
    for x in ([r["other"] for r in comp] if comp else []):
        zone_mates.setdefault(zone(x), x)
    picks = [x for z, x in zone_mates.items() if z != zone(slug)][:2] or [r["other"] for r in comp][:2]
    tank = max([sp.get("min_tank_gal") or 20]
               + [v1.min_tank_size(sp, v1.SPECIES[x]) for x in picks]
               + [v1.SPECIES[x].get("min_tank_gal") or 20 for x in picks])
    grp = lambda x: max(1, v1.SPECIES[x].get("min_group", 1))  # noqa: E731
    combo = ", ".join(f"{grp(x)} {v1.SPECIES[x]['name']}" for x in picks)
    stock = (
        f'<section class="card hg-card"><h2>Stocking {esc(name)} with tank mates</h2>'
        f"<p>{esc(name)} spends its time {ZONE_TEXT[zone(slug)]}"
        + (f" and should be kept as a group of at least {sp['min_group']}" if sp.get("min_group", 1) > 1 else
           " and can be kept singly")
        + f". Our minimum for a single-species setup is about {sp.get('min_tank_gal') or 20} gallons.</p>"
        + (f"<p>One balanced example from the Compatible list: {grp(slug)} {esc(name)} with {esc(combo)}. "
           f"Each uses a different level of the tank, and our pair estimates put the starting point at "
           f"about {tank} gallons. Add the calmest group first and the most confident species last.</p>"
           if picks else
           f"<p>No species on this page scores Compatible with {esc(name)}. Many keepers house it alone; if you "
           f"add tank mates, choose from the top of the Use Caution list, go well above the minimum tank size and "
           f"have a spare tank ready.</p>")
        + (KOI_NOTE if slug == "koi" else "")
        + f"<p>Use the <a href=\"/tools/fish-tank-stocking-calculator/\">stocking calculator</a> to check a full list "
          f"against your tank size and filter.</p></section>"
    )

    method = (
        '<section class="card hg-card"><h2>How these scores are worked out</h2>'
        "<p>Each pair is scored out of 100 from six inputs: shared temperature range (20%), shared pH (15%), "
        "temperament (25%), adult size ratio (20%), swim-zone overlap (8%) and group needs (12%). Hard problems "
        "cap the score whatever the average says: no shared temperature, a pH gap, two aggressive species, or a "
        "predator three times the size of its tank mate. Pairs scoring 70 or more are Compatible, 45–69 Use "
        "Caution, below 45 Not Compatible. Individual fish vary, so treat a score as a starting point and watch "
        "the first two weeks closely.</p></section>"
    )

    # FAQ
    top5 = [r["other"] for r in best[:5]]
    bot = worst[:4]
    pop_partner = next((x for x in popular([r["other"] for r in rows]) if x != slug), None)
    pr = next(r for r in rows if r["other"] == pop_partner) if pop_partner else None
    faqs = [
        (f"What fish can live with {name}?",
         (f"The best-scoring matches are {names(top5)}. They share {name}'s water range and are unlikely "
          f"to fight with or eat it." if all(r["score"] >= 70 for r in best[:5]) else
          (f"None of the species we scored is rated Compatible. The least risky options are {names(top5)}, "
           f"and even those need a large tank and close watching." if not comp else
           f"Only {len(comp)} of the species we scored {'is' if len(comp) == 1 else 'are'} rated Compatible: "
           f"{names([r['other'] for r in comp])}. The next best, {names([r['other'] for r in caut[:3]])}, "
           f"are Use Caution pairings that need a larger tank and close watching."))),
        (f"What fish should not live with {name}?",
         " ".join(f"{v1.SPECIES[r['other']]['name']} ({r['score']}/100): {bad_reason(slug, r['other'])}" for r in bot)),
        (f"What tank size does {name} need with tank mates?",
         f"About {sp.get('min_tank_gal') or 20} gallons for {name} alone"
         + (f" in a group of {sp['min_group']}" if sp.get("min_group", 1) > 1 else "")
         + (f"; plan for roughly {tank} gallons once you add a couple of compatible species."
            if tank > (sp.get("min_tank_gal") or 20) else
            "; a tank that size also has room for a couple of the compatible species above.")),
    ]
    if pr:
        faqs.append((f"Can {name} live with {v1.SPECIES[pop_partner]['name']}?",
                     f"Our score is {pr['score']}/100 ({pr['verdict']}). "
                     + (good_reason(slug, pop_partner).capitalize() if pr["score"] >= 70 else bad_reason(slug, pop_partner))))
    faq_html = ('<section class="card hg-card"><h2>' + esc(name) + " tank mates: FAQ</h2>"
                + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faqs) + "</section>")
    faq_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a in faqs]}, ensure_ascii=False) + "</script>")

    css = ('<style id="hubguide-css">.hg-lede{font-size:1.02rem;margin:0 0 1rem}.hg-card{margin:1.25rem 0}'
           '.hg-list{margin:.6rem 0 0 1.1rem;padding:0}.hg-list li{margin:.45rem 0;line-height:1.55}'
           '.hg-score{font-size:.82rem;opacity:.75;white-space:nowrap}.hg-card h3{margin:1rem 0 .3rem}</style>')
    return {
        "intro": css + intro,
        "top": best_card + worst_card,
        "deep": water + size_card + stock + method + faq_html,
        "ld": faq_ld,
    }


def strip_blocks(text: str) -> str:
    return re.sub(r"<!-- hubguide:(\w+):start -->.*?<!-- hubguide:\1:end -->", "", text, flags=re.S)


def wrap(key, body):
    return f"<!-- hubguide:{key}:start -->{body}<!-- hubguide:{key}:end -->"


def main_words(text: str) -> int:
    m = re.search(r"<main\b.*?</main>", text, re.S)
    body = m.group(0) if m else text
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    return len(html.unescape(re.sub(r"<[^>]+>", " ", body)).split())


def apply(slug: str, dry: bool):
    path = COMPAT / slug / "index.html"
    text = path.read_text(encoding="utf-8")
    blocks = build(slug, text)
    if not blocks:
        return None
    out = strip_blocks(text)
    m = re.search(r'<main class="hub">', out)
    if not m:
        return None
    out = out[:m.end()] + wrap("intro", blocks["intro"]) + out[m.end():]
    h2 = out.find("<h2>Compatibility guides</h2>")
    if h2 < 0:
        return None
    out = out[:h2] + wrap("top", blocks["top"]) + out[h2:]
    end = out.find("</main>")
    out = out[:end] + wrap("deep", blocks["deep"]) + out[end:]
    out = out.replace("</head>", wrap("ld", blocks["ld"]) + "</head>", 1)
    before, after = main_words(text), main_words(out)
    if not dry:
        path.write_text(out, encoding="utf-8")
    return before, after


def main():
    args = [a for a in sys.argv[1:]]
    dry = "--dry-run" in args
    min_words = 650
    if "--min-words" in args:
        min_words = int(args[args.index("--min-words") + 1])
        del args[args.index("--min-words"):args.index("--min-words") + 2]
    slugs = [a for a in args if not a.startswith("--")]
    load_species()
    if not slugs:
        for d in sorted(COMPAT.iterdir()):
            f = d / "index.html"
            if "-and-" in d.name or d.name in MARINE or not f.exists() or d.name not in v1.SPECIES:
                continue
            t = f.read_text(encoding="utf-8")
            if "hubguide:" in t or main_words(t) < min_words:
                slugs.append(d.name)
    for s in slugs:
        res = apply(s, dry)
        print(f"{s}: {'skipped' if res is None else f'{res[0]} -> {res[1]} words'}")


if __name__ == "__main__":
    main()
