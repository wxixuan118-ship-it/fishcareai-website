#!/usr/bin/env python3
"""Add species-specific health content to the generated /aquarium-fish-diseases/<species>-diseases/ hubs.

The block sits between <!-- enrich:start --> and <!-- enrich:end --> markers, so the script can be rerun
safely. It also removes internal wording ("currently indexed") from every hub and extends the FAQPage schema.

Usage:
  python3 scripts/enrich_disease_hubs.py                 # every species with data
  python3 scripts/enrich_disease_hubs.py adolfo-cory     # selected species
  python3 scripts/enrich_disease_hubs.py --clean-only    # wording cleanup on all hubs, no new content
  python3 scripts/enrich_disease_hubs.py --report        # word counts and shared-text ratio
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from disease_hub_data import COPPER_TEXT, GROUPS, PROFILES, SALT_TEXT, SPECIES  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
HUBS = ROOT / "aquarium-fish-diseases"
START, END = "<!-- enrich:start -->", "<!-- enrich:end -->"
REVIEWED = "December 2026"
SKIP = {"discus", "angelfish", "maroon-clownfish", "ocellaris-clownfish", "percula-clownfish", "tomato-clownfish"}  # hand-built hubs


def label(slug: str) -> str:
    return " ".join(w.capitalize() for w in slug.split("-"))


def f_to_c(f: float) -> int:
    return round((f - 32) * 5 / 9)


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def ich_temperature(sp: dict, name: str) -> str:
    lo, hi = sp["temp"]
    if sp.get("no_heat") or GROUPS[sp["group"]].get("no_heat"):
        return (f"Do not use heat to treat ich in {name}. Keep the water inside its normal {lo}–{hi}°F "
                f"({f_to_c(lo)}–{f_to_c(hi)}°C), add extra aeration and rely on a medication at a reduced dose instead.")
    if sp["group"] == "marine":
        return (f"Keep {name} at a steady {lo}–{hi}°F ({f_to_c(lo)}–{f_to_c(hi)}°C) during treatment. Raising the "
                "temperature does not cure marine ich, and warm water holds less oxygen while the gills are already damaged.")
    cap = min(hi + 3, 86)
    if hi <= 77:
        return (f"{name} prefers cooler water ({lo}–{hi}°F). For ich, raise the temperature no more than 1°F per day and "
                f"stop at {cap}°F ({f_to_c(cap)}°C); add an air stone, because warmer water holds less oxygen.")
    return (f"For ich, you can raise the temperature 1°F per day to about {cap}°F ({f_to_c(cap)}°C), just above "
            f"{name}'s normal range, and keep strong aeration. Do not go higher just to speed up the parasite cycle.")


def water_rows(sp: dict) -> list[tuple[str, str]]:
    lo, hi = sp["temp"]
    rows = [("Temperature", f"{lo}–{hi}°F ({f_to_c(lo)}–{f_to_c(hi)}°C)"), ("pH", f"{sp['ph'][0]:g}–{sp['ph'][1]:g}")]
    if sp.get("sg"):
        rows.append(("Specific gravity", f"{sp['sg'][0]:.3f}–{sp['sg'][1]:.3f}"))
    if sp.get("gh"):
        rows.append(("General hardness", f"{sp['gh'][0]}–{sp['gh'][1]} dGH"))
    rows += [
        ("Ammonia / nitrite", "0 ppm"),
        ("Nitrate", "below 20 ppm" if sp["group"] != "marine" else "below 10 ppm (fish-only systems tolerate up to about 20 ppm)"),
        ("Minimum tank", sp.get("tank_text") or f"{sp['tank']} US gallons ({round(sp['tank'] * 3.785)} L)"),
        ("Adult size", f"about {sp['size']:g} in ({round(sp['size'] * 2.54, 1):g} cm)"),
        ("Social needs", sp["social"]),
    ]
    return rows


def quarantine_size(sp: dict) -> int:
    if sp.get("qt"):
        return sp["qt"]
    return max(10, min(40, (sp["tank"] // 2 // 5) * 5 or 10))


def render(slug: str, sp: dict) -> tuple[str, list[dict]]:
    name = sp.get("name") or label(slug)
    g = GROUPS[sp["group"]]
    table = "".join(f"<tr><th scope=\"row\">{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in water_rows(sp))
    own = list(sp.get("diseases", []))
    problems = own + [p for p in g["problems"] if p[0] not in {t for t, _ in own}][:2]
    probs = "".join(f"<li><strong>{esc(t)}.</strong> {esc(d)}</li>" for t, d in problems)
    salt = SALT_TEXT[sp["salt"]].format(name=name)
    copper = COPPER_TEXT[sp["copper"]].format(name=name)
    q = quarantine_size(sp)
    lo, hi = sp["temp"]
    water_line = (f"salinity at {sp['sg'][0]:.3f}–{sp['sg'][1]:.3f}" if sp.get("sg") else
                  f"pH within {sp['ph'][0]:g}–{sp['ph'][1]:g}")
    faq = [
        (f"What water parameters keep {name} healthy?",
         f"{lo}–{hi}°F with {water_line}, zero ammonia and nitrite, and low nitrate."),
    ]
    mid = round((lo + hi) / 2)
    heater = (f"keeping the water at about {mid}°F (a heater is only needed if the room runs colder)" if hi <= 74
              else f"and a heater set to {mid}°F")
    faq_html = "".join(f"<h3>{esc(qn)}</h3><p>{esc(a)}</p>" for qn, a in faq)
    sci = f" (<em>{esc(sp['sci'])}</em>)" if sp.get("sci") else ""
    pr = PROFILES.get(slug)
    profile = ""
    if pr:
        rows = [("Where it comes from", pr["origin"]), ("What a healthy fish looks like", pr.get("healthy")),
                ("Tank setup that prevents problems", pr.get("setup")), ("What it eats", pr["diet"]),
                ("Early warning signs", pr["signs"]), ("Tankmate risks", pr["mates"]), ("Common keeping mistake", pr.get("mistake")),
                ("If it looks unwell", pr.get("first")), ("Breeding and fry", pr.get("breeding")), ("Lifespan", pr["life"])]
        rows = [(k, v) for k, v in rows if v]
        profile = (f'<section><h2>Everyday {esc(name)} care that prevents disease</h2><dl class="profile">'
                   + "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in rows) + "</dl></section>")
    block = f"""{START}
<section class="species-health" data-enriched="{REVIEWED}"><h2>{esc(name)} health baseline</h2>
<p>{esc(name)}{sci} stays healthiest in stable water inside the ranges below. Test against these numbers before you decide a symptom is a disease.</p>
<table class="params"><tbody>{table}</tbody></table>
<p>{esc(sp['note'])}</p></section>
{profile}
<section><h2>Why {esc(name)} gets sick</h2><p>{esc(g['why'].format(name=name))}</p></section>
<section><h2>Common {esc(name)} health problems</h2><ul>{probs}</ul></section>
<section><h2>Medication, salt and temperature safety for {esc(name)}</h2><p>{esc(g['medication'])}</p>
<ul><li><strong>Salt:</strong> {esc(salt)}</li><li><strong>Copper:</strong> {esc(copper)}</li><li><strong>Heat:</strong> {esc(ich_temperature(sp, name))}</li></ul></section>
<section><h2>Quarantine and prevention plan</h2><ol><li>Set up a {q}-gallon ({round(q * 3.785)} L) quarantine tank with a cycled sponge filter, {heater}.</li>
<li>Match its {"salinity and " if sp.get("sg") else ""}pH to the display ({water_line}) and watch new {esc(name)} daily for at least four weeks.</li>
<li>{esc(g['quarantine'])} Remove activated carbon while medicating and never combine two medications unless the label says they are compatible.</li></ol>
<p>Contact an aquatic veterinarian for severe breathing difficulty, open ulcers, rapid decline or repeated deaths.</p>
<p class="count">Last reviewed: {REVIEWED}. Ranges reflect commonly published husbandry data for this species; individual fish and local strains can differ.</p></section>
<section><h2>More {esc(name)} questions</h2>{faq_html}</section>
{END}"""
    return block, [{"@type": "Question", "name": qn, "acceptedAnswer": {"@type": "Answer", "text": a}} for qn, a in faq]


SALT_SHORT = {"none": "avoid it.", "low": "only a light dose, at or below 0.5 g/L.", "moderate": "a short course at 1–2 g/L is usually tolerated.",
              "high": "well tolerated, up to about 3 g/L in a hospital tank.", "marine": "hyposalinity at 1.009–1.010 is an option outside reef tanks.",
              "brackish": "salt is part of its normal water; keep the specific gravity steady."}
COPPER_SHORT = {"avoid": "avoid it.", "reduced": "half doses only, with daily testing.", "standard": "standard therapeutic levels in a hospital tank."}


def clean(text: str) -> str:
    text = re.sub(r"Browse (\d+) currently indexed symptom and disease guides",
                  lambda m: f"Browse {m.group(1)} symptom and disease guide{'s' if m.group(1) != '1' else ''}", text)
    text = re.sub(r"Browse (\d+) indexed ", r"Browse \1 ", text)
    text = text.replace("1 symptom and disease guides", "1 symptom and disease guide")
    return text


def merge_faq(text: str, extra: list[dict]) -> str:
    def repl(m: re.Match) -> str:
        data = json.loads(m.group(1))
        if data.get("@type") != "FAQPage":
            return m.group(0)
        names = {q["name"] for q in extra}
        data["mainEntity"] = [q for q in data["mainEntity"] if q["name"] not in names] + extra
        return '<script type="application/ld+json">' + json.dumps(data, separators=(",", ":")) + "</script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, text, flags=re.S)


GENERIC_FAQ = {"How should I use these fish symptom guides?", "When should I seek professional help?"}


def strip_boilerplate(text: str) -> str:
    """Drop the generic checklist and FAQ shared by every generated hub; the species block replaces them."""
    text = re.sub(r"<section><h2>Frequently asked questions</h2><h3>How should I use these fish symptom guides\?</h3>.*?</section>", "", text, flags=re.S)
    text = re.sub(r"<h2>What to check before treatment</h2><ol>.*?</ol>", "<h2>Treatment guides and tracking</h2>", text, flags=re.S)

    def repl(m: re.Match) -> str:
        data = json.loads(m.group(1))
        if data.get("@type") != "FAQPage":
            return m.group(0)
        data["mainEntity"] = [q for q in data["mainEntity"] if q["name"] not in GENERIC_FAQ]
        return '<script type="application/ld+json">' + json.dumps(data, separators=(",", ":")) + "</script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, text, flags=re.S)


CSS = ".profile dt{color:#d8eaf5;font-weight:700;margin-top:12px}.profile dd{margin:4px 0 0;color:#c0ddf0;line-height:1.65}.params{width:100%;border-collapse:collapse;margin:14px 0}.params th,.params td{text-align:left;padding:9px 12px;border-bottom:1px solid #286198;color:#c0ddf0}.params th{color:#d8eaf5;width:38%}"


def enrich(slug: str) -> bool:
    path = HUBS / f"{slug}-diseases" / "index.html"
    if slug in SKIP or not path.exists():
        return False
    text = clean(path.read_text(encoding="utf-8"))
    if slug in SPECIES:
        block, faq = render(slug, SPECIES[slug])
        text = re.sub(re.escape(START) + ".*?" + re.escape(END), "", text, flags=re.S)
        anchor = '<div class="cta-box" data-app-cta="disease-hub"'
        if anchor not in text:
            raise SystemExit(f"{slug}: CTA anchor not found")
        text = text.replace(anchor, block + anchor, 1)
        text = merge_faq(text, faq)
        text = strip_boilerplate(text)
        if ".profile dt{" not in text:
            text = re.sub(r"\.params\{width.*?\.params th\{color:#d8eaf5;width:38%\}", "", text, count=1)
            text = text.replace("</style>", CSS + "</style>", 1)
    path.write_text(text, encoding="utf-8")
    return slug in SPECIES


def words(path: Path) -> list[str]:
    t = path.read_text(encoding="utf-8")
    m = re.search(r"<main>(.*?)</main>", t, re.S)
    body = re.sub(r"<script.*?</script>|<style.*?</style>", " ", m.group(1) if m else t, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", body)).split()


def report() -> None:
    from collections import Counter
    pages = {p.parent.name[:-9]: words(p) for p in sorted(HUBS.glob("*-diseases/index.html"))}
    shingles = {s: {" ".join(w[i:i + 8]) for i in range(len(w) - 7)} for s, w in pages.items()}
    freq = Counter(sh for v in shingles.values() for sh in v)
    print(f"{'species':34} words  shared8")
    for s, w in pages.items():
        sh = shingles[s]
        shared = sum(1 for x in sh if freq[x] > len(pages) * 0.5) / max(1, len(sh))
        print(f"{s:34} {len(w):5}  {shared:5.0%}{'  *' if s in SPECIES else ''}")


def main(argv: list[str]) -> None:
    if "--report" in argv:
        report()
        return
    targets = [a for a in argv if not a.startswith("--")]
    if "--clean-only" in argv or not targets:
        slugs = [p.parent.name[:-9] for p in HUBS.glob("*-diseases/index.html")]
    else:
        slugs = targets
    if "--clean-only" in argv:
        for s in slugs:
            p = HUBS / f"{s}-diseases" / "index.html"
            if s not in SKIP:
                p.write_text(clean(p.read_text(encoding="utf-8")), encoding="utf-8")
        print(f"cleaned {len(slugs)} hubs")
        return
    done = [s for s in slugs if enrich(s)]
    print(f"enriched {len(done)}: {', '.join(done)}")


if __name__ == "__main__":
    main(sys.argv[1:])
