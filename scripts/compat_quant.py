"""Quantitative compatibility analysis for compatibility/<a>-and-<b>/ pair pages (Tasks 14-16).

For each pair it computes, from the generator's verified species facts:
  - the exact shared temperature and pH bands, their width, how much of each
    species' range survives, and a heater / pH target;
  - the combined minimum tank (the figure already on the page), the adult
    inches of the minimum groups and the resulting gallons per inch;
  - swim-zone overlap;
  - swallow risk from the length ratio against a ~1/3-body-length gape rule;
  - the feeding-speed gap and what it means at feeding time.
It renders one "by the numbers" card and inserts it after the Compatibility
Overview card, between <!-- quant:start --> / <!-- quant:end --> markers, so
reruns replace it. Scores and verdicts on the page are not changed.

Usage:
  python3 scripts/compat_quant.py --sample          # the 20 trial pages
  python3 scripts/compat_quant.py slug [slug ...]   # specific pair pages
  python3 scripts/compat_quant.py --range a-l       # pages whose slug starts a..l
  python3 scripts/compat_quant.py --all
  add --dry-run to report without writing
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data-pipeline"))
import generate_compatibility_pages as v1  # noqa: E402
import generate_compatibility_pages_v2 as v2  # noqa: E402

COMPAT = ROOT / "compatibility"
START, END = "<!-- quant:start -->", "<!-- quant:end -->"

# Swim zone used for the analysis. The generator infers zone from the slug and
# leaves shrimp, snails and otocinclus in "mid", and bettas/gouramis in "mid".
ZONE = {
    "betta-fish": "top", "dwarf-gourami": "top", "honey-gourami": "top", "sparkling-gourami": "top",
    "cherry-shrimp": "bottom", "mystery-snail": "bottom", "nerite-snail": "bottom",
    "otocinclus": "surfaces", "pea-puffer": "mid", "african-butterfly-fish": "top",
    "pearl-danio": "top", "moonlight-gourami": "top", "three-spot-gourami": "top",
    "silver-arowana": "top", "zebra-danio": "top", "glowlight-danio": "mid",
}
ZONE_TEXT = {"top": "upper water", "mid": "midwater", "bottom": "bottom", "surfaces": "glass and plant surfaces"}

# Feeding speed: 3 fast and pushy, 2 moderate, 1 slow, nocturnal or picky.
FEED = {
    1: ["discus", "corydoras", "pygmy-corydoras", "julii-cory", "panda-cory", "peppered-cory", "sterbai-cory",
        "bristlenose-pleco", "clown-pleco", "zebra-pleco", "otocinclus", "kuhli-loach", "hillstream-loach",
        "pea-puffer", "sparkling-gourami", "honey-gourami", "chili-rasbora", "cherry-shrimp", "mystery-snail",
        "nerite-snail", "glass-catfish", "black-ghost-knifefish", "fire-eel", "senegal-bichir",
        "pajama-cardinalfish", "firefish-goby", "lionfish", "threadfin-rainbowfish", "keyhole-cichlid"],
    3: ["zebra-danio", "pearl-danio", "giant-danio", "tiger-barb", "rosy-barb", "denison-barb", "black-ruby-barb",
        "serpae-tetra", "red-eye-tetra", "guppy", "molly", "platy", "swordtail", "bosemans-rainbowfish",
        "neon-rainbowfish", "silver-dollar", "oscar", "texas-cichlid", "green-terror-cichlid", "jewel-cichlid",
        "peacock-cichlid", "electric-yellow-cichlid", "goldfish", "koi", "yoyo-loach", "rainbow-shark",
        "silver-arowana", "blue-tang", "yellow-tang", "three-spot-gourami"],
}
FEED_OF = {slug: speed for speed, slugs in FEED.items() for slug in slugs}
FEED_TEXT = {1: "slow", 2: "moderate", 3: "fast"}

INVERTS = {"cherry-shrimp", "mystery-snail", "nerite-snail"}
SNAIL_EATERS = {"pea-puffer", "clown-loach", "yoyo-loach", "oscar", "texas-cichlid", "green-terror-cichlid",
                "frontosa-cichlid"}
SNAIL_PICKERS = {"zebra-loach", "dwarf-chain-loach", "senegal-bichir"}
ARMORED = {"corydoras", "pygmy-corydoras", "julii-cory", "panda-cory", "peppered-cory", "sterbai-cory",
           "bristlenose-pleco", "clown-pleco", "zebra-pleco", "otocinclus"}
GRAZERS = {"otocinclus", "bristlenose-pleco", "clown-pleco", "nerite-snail", "mystery-snail", "hillstream-loach",
           "cherry-shrimp"}

SAMPLE = [
    "angelfish-and-lemon-tetra", "betta-fish-and-neon-tetra", "cardinal-tetra-and-discus",
    "goldfish-and-zebra-danio", "oscar-and-silver-dollar", "corydoras-and-guppy",
    "cherry-shrimp-and-guppy", "mystery-snail-and-pea-puffer", "blue-tang-and-yellow-tang",
    "neon-tetra-and-oscar", "goldfish-and-koi", "angelfish-and-tiger-barb",
    "bolivian-ram-and-kuhli-loach", "fire-eel-and-silver-dollar", "betta-fish-and-cherry-shrimp",
    "harlequin-rasbora-and-otocinclus", "clown-loach-and-tiger-barb", "discus-and-sterbai-cory",
    "molly-and-platy", "dwarf-gourami-and-honey-gourami",
]


def load_species():
    """v1 catalogue plus the 60 verified V2_FACTS records (no enrichment file needed)."""
    species = {slug: dict(fish) for slug, fish in v1.SPECIES.items()}
    for slug, row in v2.V2_FACTS.items():
        (sci, tmin, tmax, phmin, phmax, temperament, size, group, tank, zone, eats, water) = row
        species[slug] = {
            "name": re.sub(r"\bFish\b", "Fish", slug.replace("-", " ").title()), "sci": sci,
            "temp_min": tmin, "temp_max": tmax, "ph_min": phmin, "ph_max": phmax,
            "temperament": temperament, "size": size, "min_group": group, "min_tank_gal": tank,
            "zone": zone, "eats_small": eats, "water": water,
        }
    # The generator flags these as eating small fish; neither hunts tankmates.
    for slug in ("clown-loach", "discus"):
        species[slug]["eats_small"] = False
    for slug, fish in species.items():
        fish["zone"] = ZONE.get(slug, fish.get("zone") or v2._zone(slug, {}))
        fish.setdefault("min_tank_gal", v1.min_tank_size(fish, fish))
        fish["feed"] = FEED_OF.get(slug, 2)
    return species


SPECIES = load_species()


def split_slug(slug):
    for m in re.finditer("-and-", slug):
        a, b = slug[:m.start()], slug[m.end():]
        if a in SPECIES and b in SPECIES:
            return a, b
    return None


def c(f):
    return round((f - 32) * 5 / 9)


def fmt_ph(x):
    return f"{x:.1f}"


def plural(n, word):
    return f"{n} {word}" if n == 1 else f"{n} {word}s" if not word.endswith("s") else f"{n} {word}"


def swallow(a, b, sa, sb):
    """Return (level, sentence) for the larger animal eating the smaller one.

    Gape rule: a predatory fish swallows prey up to about a quarter of its own
    length outright and can take slim prey up to about a third. Armored catfish
    (spines, bony plates) drop one level unless they are tiny next to the predator.
    """
    # Invertebrates first: shell and size do not follow the fish rules.
    for inv, other, sinv, soth in ((a, b, sa, sb), (b, a, sb, sa)):
        if sinv in INVERTS and soth not in INVERTS:
            if sinv == "cherry-shrimp":
                if soth in GRAZERS or soth in ARMORED or soth == "kuhli-loach":
                    return "Low", f"{other['name']} grazes or scavenges rather than hunts, so adult shrimp are safe; only newborn shrimplets are at risk."
                if other["size"] < 1.5:
                    return "Low", f"At {other['size']:g} in, {other['name']} is too small to take adult shrimp; it only picks off newborn shrimplets."
                if other["size"] >= 2.5:
                    return "High", (f"At {other['size']:g} in, {other['name']} can swallow a {inv['size']:g}-inch cherry shrimp; "
                                    "only dense moss lets a colony keep breeding.")
                return "Moderate", f"{other['name']} is small, but it picks off shrimplets and freshly molted shrimp."
            if other.get("eats_small") and other["size"] >= 8 * inv["size"]:
                return "High", (f"At {other['size']:g} in, {other['name']} can swallow a {inv['size']:g}-inch "
                                f"{inv['name']} whole, shell and all.")
            if soth in SNAIL_EATERS and not (sinv == "nerite-snail" and soth == "pea-puffer"):
                return "High", f"{other['name']} eats snails and will pick a {inv['name']} out of its shell or nip it to death."
            if soth in SNAIL_EATERS or soth in SNAIL_PICKERS:
                return "Moderate", (f"{other['name']} hunts small snails; an adult {inv['name']} usually survives, "
                                    "but expect nipped tentacles and lost juveniles.")
            return "Low", f"{inv['name']} has a shell {other['name']} cannot crack; watch only for nipped tentacles."
    if sa in INVERTS and sb in INVERTS:
        return "Low", "Neither animal preys on the other."
    big, small, sbig, ssmall = (a, b, sa, sb) if a["size"] >= b["size"] else (b, a, sb, sa)
    ratio = small["size"] / big["size"]
    pct = round(ratio * 100)
    levels = ["Low", "Moderate", "High"]
    if big.get("eats_small") and ratio <= 0.25:
        lvl, why = 2, (f"{small['name']} is {pct}% of {big['name']}'s length, inside the quarter-length range a predatory "
                       "fish swallows outright, so expect losses once it is fully grown.")
    elif big.get("eats_small") and ratio <= 0.34:
        lvl, why = 1, (f"{small['name']} is {pct}% of {big['name']}'s length: slim or young fish can still be swallowed, "
                       "so add them at full adult size and keep the larger fish well fed.")
    elif ratio <= 0.2 and big["size"] >= 4:
        lvl, why = 1, (f"{big['name']} is not a dedicated predator, but at {round(1 / ratio, 1):g}× the length "
                       f"of {small['name']} it may eat one opportunistically.")
    else:
        return "Low", f"At {pct}% of {big['name']}'s length, {small['name']} is not a realistic meal."
    if ssmall in ARMORED and ratio > 0.2:
        lvl -= 1
        why += f" {small['name']} is armored with bony plates and fin spines, which lowers the risk."
    return levels[lvl], why


def tank_from_page(text):
    m = re.search(r"Min\. Tank Size</td><td[^>]*>(\d+) gallons", text)
    return int(m.group(1)) if m else None


def analyse(sa, sb, page_tank=None):
    a, b = SPECIES[sa], SPECIES[sb]
    A, B = a["name"], b["name"]
    rows, notes = [], []
    marine = "saltwater" in (a["water"], b["water"]) and a["water"] != b["water"]
    if marine:
        salt, fresh = (a, b) if a["water"] == "saltwater" else (b, a)
        rows.append(("Salinity", f"{salt['name']}: specific gravity 1.023–1.026", f"{fresh['name']}: freshwater (1.000)",
                     "No shared value"))
        notes.append(f"No setting serves both. {salt['name']} needs full-strength seawater and {fresh['name']} needs "
                     "freshwater, so every other number below is irrelevant: they cannot share an aquarium.")
        return rows, notes, {"marine": True}

    # Temperature
    lo, hi = max(a["temp_min"], b["temp_min"]), min(a["temp_max"], b["temp_max"])
    width = hi - lo
    if width < 0:
        temp_cell = f"None — {-width}°F gap between {min(a['temp_max'], b['temp_max'])}°F and {max(a['temp_min'], b['temp_min'])}°F"
        temp_action = "No heater setting suits both"
        notes.append(f"There is no temperature that keeps both healthy: the ranges miss by {-width}°F. "
                     "Keeping one species outside its range shortens its life even if it looks fine for months.")
    else:
        keep_a = round(width / max(1, a["temp_max"] - a["temp_min"]) * 100)
        keep_b = round(width / max(1, b["temp_max"] - b["temp_min"]) * 100)
        set_pt = round((lo + hi) / 2)
        band = f"{lo}°F ({c(lo)}°C) only" if width == 0 else f"{lo}–{hi}°F ({c(lo)}–{c(hi)}°C)"
        temp_cell = f"{band}, {width}°F wide; keeps {keep_a}% of {A}'s range and {keep_b}% of {B}'s"
        temp_action = (f"Hold the water at {set_pt}°F ({c(set_pt)}°C)" if set_pt >= 72 else
                       f"Keep at {set_pt}°F ({c(set_pt)}°C); usually no heater needed")
        if width < 3:
            notes.append((f"The shared band is only {width}°F wide" if width else f"The ranges meet only at {lo}°F") +
                         ", so a heater drifting by 2°F pushes one species "
                         f"out of range. Use a controller or a second thermometer and keep the room above {lo - 5}°F.")
        else:
            notes.append(f"Aim for {set_pt}°F, the middle of the {lo}–{hi}°F band, which leaves "
                         f"{set_pt - lo}°F of margin below and {hi - set_pt}°F above for heater drift and summer heat.")
    rows.append(("Shared temperature", temp_cell, temp_action, ""))

    # pH
    plo, phi = max(a["ph_min"], b["ph_min"]), min(a["ph_max"], b["ph_max"])
    pw = round(phi - plo, 1)
    if pw < 0:
        rows.append(("Shared pH", f"None — {A} {fmt_ph(a['ph_min'])}–{fmt_ph(a['ph_max'])}, {B} {fmt_ph(b['ph_min'])}–{fmt_ph(b['ph_max'])}",
                     f"Gap of {abs(pw):.1f} units", ""))
        notes.append(f"The pH ranges miss by {abs(pw):.1f}. Captive-bred fish often adapt, but plan for the species "
                     f"with the narrower range and hold pH steady rather than chasing a number.")
    else:
        target = round((plo + phi) / 2, 1)
        rows.append(("Shared pH", f"{fmt_ph(plo)}–{fmt_ph(phi)}, {pw:.1f} units wide", f"Target about {target:.1f}", ""))
        if pw < 0.5:
            notes.append(f"The pH overlap is only {pw:.1f} units. Test weekly and avoid buffers that swing pH; "
                         "stability matters more than the exact value.")

    # Tank and bioload
    own = max(a["min_tank_gal"], b["min_tank_gal"])
    tank = max(page_tank or v1.min_tank_size(a, b), own)
    if page_tank and page_tank < own:
        big_need = a if a["min_tank_gal"] >= b["min_tank_gal"] else b
        notes.append(f"The {page_tank}-gallon figure in the table above is a general floor; {big_need['name']} alone needs "
                     f"{own} gallons, so {own} gallons is the real minimum for this pair.")
    ga, gb = a["min_group"], b["min_group"]
    fish_in = [(f, g) for s, f, g in ((sa, a, ga), (sb, b, gb)) if s not in INVERTS]
    inches = round(sum(f["size"] * g for f, g in fish_in), 1)
    gpi = tank / inches if inches else 0
    calc = f"{ga} {A} + {gb} {B}"
    if inches:
        inv_note = " (shrimp and snails not counted)" if len(fish_in) < 2 else ""
        result = f"{inches:g} in of adult fish{inv_note}, {gpi:.1f} gal per inch"
    else:
        result = "Invertebrates only; bioload is light"
    rows.append(("Tank size",
                 f"{A} alone: {a['min_tank_gal']} gal; {B} alone: {b['min_tank_gal']} gal; together: {tank} gal",
                 f"{calc} = {result}", ""))
    if inches and gpi < 1.5:
        notes.append(f"At the {tank}-gallon minimum the starting groups give only {gpi:.1f} gallons per adult inch. "
                     "Go one tank size up, or keep the groups at the minimum and change 30–50% of the water twice a week.")
    elif inches and gpi < 2:
        notes.append(f"{gpi:.1f} gallons per adult inch is workable but tight for {tank} gallons: plan on a weekly "
                     "30–50% water change and filtration rated for at least 5× the tank volume per hour.")
    elif inches:
        spare = round(tank / 2 - inches)
        if spare >= 3:
            notes.append(f"At a conservative 2 gallons per inch, {tank} gallons leaves about {spare} inches of adult fish "
                         "to spare beyond the starting groups, room for a larger school or a cleanup crew.")

    # Zones
    za, zb = a["zone"], b["zone"]
    if za == zb:
        ztext = f"Both use the {ZONE_TEXT[za]}"
        if ga + gb > 8:
            notes.append(f"Both species crowd the {ZONE_TEXT[za]}. With {ga + gb} fish in the same layer, add tall plants "
                         "or wood to break the space into separate territories.")
    else:
        ztext = f"{A}: {ZONE_TEXT[za]}; {B}: {ZONE_TEXT[zb]}"
    rows.append(("Swim zones", ztext, "Separate levels" if za != zb else "Shared level", ""))

    # Swallow risk
    level, sentence = swallow(a, b, sa, sb)
    rows.append(("Swallow risk", sentence, level, ""))

    # Feeding speed
    fa, fb = a["feed"], b["feed"]
    gap = abs(fa - fb)
    rows.append(("Feeding speed", f"{A}: {FEED_TEXT[fa]}; {B}: {FEED_TEXT[fb]}",
                 "Large gap" if gap == 2 else "Small gap" if gap == 1 else "Matched", ""))
    if gap:
        slow, fast = (a, b) if fa < fb else (b, a)
        where = "sinking food after lights-out" if slow["zone"] == "bottom" else "food at the other end of the tank while the faster fish eat"
        if gap == 2:
            notes.append(f"{fast['name']} will clear food before {slow['name']} reaches it. Feed {fast['name']} first, then "
                         f"give {slow['name']} {where}, and check its belly is rounded after meals.")
        else:
            notes.append(f"{fast['name']} eats a little faster than {slow['name']}; spread food across the surface so both get a share.")
    return rows, notes, {"marine": False, "level": level, "width": width, "gpi": gpi}


def render(sa, sb, page_tank):
    a, b = SPECIES[sa], SPECIES[sb]
    rows, notes, _ = analyse(sa, sb, page_tank)
    body = "".join(
        f"<tr><td>{html.escape(k, False)}</td><td>{html.escape(v, False)}</td><td>{html.escape(w, False)}</td></tr>" for k, v, w, _ in rows)
    lis = "".join(f"<li>{html.escape(n, False)}</li>" for n in notes)
    return (f'{START}\n    <div class="card quant">\n      <h2>{html.escape(a["name"])} and {html.escape(b["name"])} by the Numbers</h2>\n'
            f'      <table class="cmp-table"><caption class="sr-only">Calculated compatibility figures</caption>'
            f'<thead><tr><th scope="col">Measure</th><th scope="col">Calculation</th><th scope="col">Result</th></tr></thead>'
            f'<tbody>{body}</tbody></table>\n      <h3>What the numbers mean</h3><ul>{lis}</ul>\n    </div>\n{END}')


OVERVIEW = re.compile(r'(<div class="card">\s*<h2>Compatibility Overview</h2>.*?</table>\s*</div>)', re.S)


def apply(slug, dry=False):
    pair = split_slug(slug)
    if not pair:
        return "skip-unknown"
    p = COMPAT / slug / "index.html"
    t = p.read_text(encoding="utf-8")
    t = re.sub(r"\n" + re.escape(START) + r".*?" + re.escape(END), "", t, flags=re.S)
    m = OVERVIEW.search(t)
    if not m:
        return "skip-template"
    card = render(*pair, tank_from_page(t))
    new = t[:m.end()] + "\n" + card + t[m.end():]
    if not dry:
        p.write_text(new, encoding="utf-8")
    return "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--range")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    slugs = list(args.slugs)
    if args.sample:
        slugs += SAMPLE
    if args.all or args.range:
        lo, hi = (args.range.split("-") if args.range else ("a", "z"))
        slugs += sorted(d.name for d in COMPAT.iterdir() if "-and-" in d.name and lo <= d.name[0] <= hi)
    from collections import Counter
    res = Counter(apply(s, args.dry_run) for s in slugs)
    print(dict(res))


if __name__ == "__main__":
    main()
