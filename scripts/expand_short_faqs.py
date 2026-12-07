#!/usr/bin/env python3
"""Bring pages with 1-2 FAQs up to 4, keeping visible FAQ == FAQPage JSON-LD.

Each new question is appended to the page's visible FAQ in the markup that page
already uses (<details>/<summary> or <h3>/<p>) and to its FAQPage node. The
goldfish and telescope clusters are mirrored into data-pipeline/*-cluster.json
so their generators keep the questions. /calculators/ had FAQ JSON-LD with no
visible FAQ; it gets a visible section built from the full list.

Idempotent: a question already in the page's FAQPage is skipped.

    python3 scripts/expand_short_faqs.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GOLDFISH = {
    "behaviour": [
        ("Why is my goldfish flashing against decorations?",
         "An occasional flick can be normal, but repeated flashing usually means the skin or gills are irritated. Test ammonia, nitrite and nitrate first, then look closely for white spots, excess mucus or redness."),
        ("Why does my goldfish keep jumping?",
         "Jumping is often an attempt to escape poor conditions such as low oxygen, ammonia, a sudden temperature change or a tank mate that is chasing it. Fit a secure lid and check the water straight away."),
        ("Is it normal for goldfish to chase each other?",
         "In spring, males often chase females as part of spawning. Chasing that tears fins, keeps a fish from eating or never stops needs more space, a divider or separate housing."),
    ],
    "bloating-dropsy": [
        ("Is a bloated goldfish always suffering from dropsy?",
         "No. A swollen belly can come from a large meal, a female carrying eggs, internal disease or fluid build-up. Dropsy describes fluid retention, often with scales lifting like a pinecone, and is a sign of serious internal illness rather than a single disease."),
        ("Can a goldfish recover from dropsy?",
         "Some fish recover when the cause is found and treated early, ideally with an aquatic vet. Once the scales are raised and the body is badly swollen, the outlook is often poor, so act on early swelling."),
        ("Should I move a bloated goldfish to a separate tank?",
         "A clean, cycled hospital tank makes it easier to watch the fish, feed it and give any treatment, and keeps tank mates from picking at it. Match the temperature and water quality of the main tank."),
    ],
    "bottom-sitting": [
        ("Why is my goldfish sitting at the bottom of the tank?",
         "Bottom-sitting is usually a stress signal. Poor water quality, low temperature, low oxygen, illness and buoyancy problems are the common causes, so test ammonia, nitrite, nitrate and temperature first."),
        ("Do goldfish rest on the bottom at night?",
         "Goldfish slow down and often hover low in the tank at night with their fins held normally. A fish that clamps its fins, stays down all day or struggles to rise needs a closer look."),
        ("Is bottom-sitting a swim bladder problem?",
         "Sometimes. A fish that cannot lift off the bottom or tips over may have a buoyancy problem, while one that swims normally when disturbed is more often reacting to its environment."),
    ],
    "feeding": [
        ("How often should I feed my goldfish?",
         "Most adult goldfish do well on one or two small meals a day that they finish within a couple of minutes. Feed less when the water is cool, because their metabolism slows."),
        ("Can goldfish eat vegetables?",
         "Yes. Blanched, skinned peas and soft greens such as spinach, lettuce or courgette are useful plant foods alongside a complete goldfish staple. Remove leftovers within a few hours."),
        ("How long can goldfish go without food?",
         "A healthy adult in a stable, mature tank can usually manage several days without food, which is safer than overfeeding with a holiday block. For longer trips, use an automatic feeder or a sitter with pre-portioned meals."),
    ],
    "gasping": [
        ("Why is my goldfish gasping at the surface?",
         "Repeated gulping at the surface usually points to low dissolved oxygen, ammonia or nitrite poisoning, warm water or gill disease. Treat it as urgent: test the water and increase surface movement now."),
        ("How can I add oxygen to a goldfish tank quickly?",
         "Add an air stone or raise surface agitation from the filter outflow, do a partial water change with dechlorinated water at the same temperature, and pause feeding until the fish settles."),
        ("Is it normal for goldfish to come to the surface at feeding time?",
         "Yes. Goldfish often pick at the surface when they expect food. Gasping is different: the fish stays at the surface taking repeated gulps when no food is present."),
    ],
    "injuries": [
        ("Do goldfish fins grow back?",
         "Torn fins usually regrow over several weeks in clean water, and new growth is often clear at first. Fins that keep shortening, with white or bloody edges, suggest fin rot rather than a simple tear."),
        ("How should I care for a goldfish with a wound?",
         "Keep the water very clean, remove sharp decorations and separate the fish if others pick at it. Watch for fuzzy growth or spreading redness, and get advice before using medication."),
        ("Will a goldfish's missing scales grow back?",
         "Scales usually grow back, although the new ones may differ slightly in colour or shape. Good water quality and gentle tank mates help the area heal."),
    ],
    "lifespan": [
        ("What usually causes goldfish to die young?",
         "Poor water quality in a tank that is too small or not cycled, often combined with overfeeding, is the most common reason. Chilling, overheating and untreated disease follow close behind."),
        ("Do fancy goldfish live as long as common goldfish?",
         "Often not. The rounded body shapes of fancy varieties can bring buoyancy and digestive problems, but well-kept fancy goldfish still commonly live for many years."),
        ("How can I help my goldfish live longer?",
         "Give it adult-sized housing, a mature filter, regular partial water changes, a varied diet fed in small amounts and stable temperatures, and act early when its behaviour changes."),
    ],
    "not-eating": [
        ("Why has my goldfish stopped eating?",
         "The usual causes are poor water quality, cold water, stress after a move, bullying, constipation or illness. Test the water first, because most appetite problems start there."),
        ("How long can a goldfish refuse food before I should worry?",
         "Skipping one meal is rarely serious. If a goldfish refuses food for more than a day or two, or shows other signs such as clamped fins or gasping, investigate straight away."),
        ("Do goldfish eat less in winter?",
         "Yes. In cool water their metabolism slows and they need much less food. Pond keepers usually stop feeding once the water stays below about 10°C (50°F)."),
    ],
    "pond": [
        ("How deep should a goldfish pond be?",
         "Where winters freeze, give at least part of the pond a depth of about 60 cm (2 feet) or more so the fish have water that stays unfrozen. Colder regions need deeper zones."),
        ("Do goldfish in a pond need a filter?",
         "A stocked pond usually needs filtration and some water movement. Plants help, but they rarely handle the waste of several goldfish on their own."),
        ("Should I feed pond goldfish in winter?",
         "Reduce feeding as the water cools and stop once it stays below about 10°C (50°F). Restart slowly with small meals when the water warms in spring."),
    ],
    "size-growth": [
        ("How fast do goldfish grow?",
         "Growth is fastest in the first year or two when water quality, space and food are good, then slows. There is no fixed monthly rate, so plan housing for the adult size rather than the current size."),
        ("Why is my goldfish not growing?",
         "Persistently slow growth can follow small or overcrowded housing, poor water quality, cool temperatures, underfeeding or illness. Compare appetite and body condition over a few weeks."),
        ("Do fancy goldfish stay smaller than common goldfish?",
         "Usually. Many fancy varieties reach roughly 15–20 cm (6–8 inches), while common and comet goldfish can reach 25–30 cm (10–12 inches) or more."),
    ],
    "tank-setup": [
        ("What size tank does a goldfish need?",
         "As a conservative starting point, plan on 110–150 litres (30–40 US gallons) for a first fancy goldfish. Common and comet goldfish usually need much more space or a suitable pond."),
        ("Do goldfish need a heater?",
         "Usually not. Most goldfish do well at stable indoor temperatures of about 20–24°C (68–75°F). Stability matters more than warmth."),
        ("How long should I cycle a goldfish tank before adding fish?",
         "Cycling often takes four to eight weeks. Add fish once ammonia and nitrite read zero and nitrate is present, and confirm this with your own test results."),
    ],
    "water-parameters": [
        ("What temperature do goldfish need?",
         "A stable 20–24°C (68–75°F) is a practical indoor range for most goldfish. Avoid sudden swings, which stress fish more than a slightly cooler or warmer steady temperature."),
        ("What should ammonia and nitrite read in a goldfish tank?",
         "Both should read zero in a cycled tank. Any detectable ammonia or nitrite needs action, such as a partial water change and a check of the filter and feeding."),
        ("How often should I change the water in a goldfish tank?",
         "Most tanks do well with a weekly partial change of about 25–50% using dechlorinated, temperature-matched water. Let your nitrate readings guide the exact amount."),
    ],
}

TELESCOPE = {
    "": [
        ("How big do telescope goldfish get?",
         "A telescope can approach about 20 cm (8 inches) in body length, plus its fins, so plan housing for an adult of that size."),
        ("What size tank does a telescope goldfish need?",
         "Our planning allowance is around 30 US gallons for one telescope and 40–50 gallons for a compatible pair, with more space as the fish grow."),
    ],
    "color-change": [
        ("Why is my Black Moor turning orange?",
         "Many black telescopes lose some black pigment as they mature, revealing orange or bronze colour underneath. If the fish eats and behaves normally, this is usually a natural change."),
        ("Does lighting affect telescope goldfish colour?",
         "Lighting and diet can change how vivid the colours look, but they cannot stop a genetic colour change."),
    ],
    "lifespan": [
        ("What shortens a telescope goldfish's life?",
         "Poor water quality, cramped housing, eye injuries from sharp decor, overfeeding and competition with faster tank mates are the most common problems."),
        ("How can I tell if my telescope goldfish is getting old?",
         "Older fish may be less active, eat more slowly and take longer to recover from stress. Keep notes on weight, appetite and behaviour so changes are easier to spot."),
    ],
    "size-growth": [
        ("How fast do telescope goldfish grow?",
         "They grow fastest in the first year or two with good water quality and feeding, then slow down. Growth rates vary between individuals."),
        ("When do telescope goldfish reach full size?",
         "Many reach most of their adult size within about two to three years, though they can keep growing slowly after that."),
    ],
    "tank-mates": [
        ("Can telescope goldfish live with common goldfish?",
         "It is not ideal. Fast single-tail goldfish usually reach food first and can bump or damage a telescope's eyes."),
        ("Can telescope goldfish live with tropical fish?",
         "Generally no. Telescopes prefer cooler water than most tropical community fish, and their slow swimming and protruding eyes make them easy targets."),
    ],
    "types": [
        ("What is a butterfly telescope goldfish?",
         "A butterfly telescope has a tail that spreads out like butterfly wings when viewed from above. It is a tail type, not a separate species."),
        ("Is a Black Moor a telescope goldfish?",
         "Yes. A Black Moor is a black telescope-eye goldfish, so it needs the same eye-safe setup and gentle tank mates."),
    ],
    "water-parameters": [
        ("What temperature should a telescope goldfish tank be?",
         "A stable 20–23°C (68–74°F) is a practical starting range for indoor fancy goldfish. Avoid sudden swings."),
        ("How often should I change the water for telescope goldfish?",
         "A weekly partial water change of about 25–50% with dechlorinated, temperature-matched water suits most tanks. Use nitrate readings to fine-tune it."),
    ],
}

OTHER = {
    "guides/fish-care-chart": [
        ("How do I use a fish care chart?",
         "Use it to compare temperature, tank size, temperament and adult size before you buy, then confirm the details in the full species guide."),
        ("Can goldfish live with tropical fish?",
         "Generally no. Goldfish prefer cooler water than most tropical fish, produce a heavy waste load and can outgrow or eat smaller tank mates."),
    ],
    "guides/fish-care-kit": [
        ("What water test kit should a beginner buy?",
         "A liquid test kit that covers ammonia, nitrite, nitrate and pH is more reliable than paper strips, especially while a new tank cycles."),
        ("Do I need a quarantine tank in my kit?",
         "A small, cycled tank for new or sick fish helps stop disease spreading to the main aquarium and makes treatment easier."),
    ],
    "guides/how-to-take-care-of-a-fish-for-kids": [
        ("What is a good first fish for kids?",
         "Choose a hardy fish that suits a filtered, cycled tank an adult can maintain, such as a betta in a heated tank of 5 gallons or more. Avoid goldfish in small bowls."),
        ("How can kids help with water changes safely?",
         "Kids can check the thermometer, add measured water conditioner and write down test results, while an adult handles buckets, siphons and electrical equipment."),
    ],
    "tools/fishkeeping-quiz": [
        ("Is the fishkeeping quiz free?",
         "Yes. It is free, needs no sign-up and runs in your browser."),
        ("Do I need a test kit before getting fish?",
         "Yes. A test kit shows when a new tank has cycled and warns you about ammonia or nitrite before fish are harmed."),
    ],
}

CALC_UPDATE = {
    "What size tank do I need for fish?":
        "Tank size depends on the species. Betta fish need 5–10 gallons on their own; a first fancy goldfish needs about 30–40 gallons; oscars need 75–100 gallons; guppies need 10–20 gallons for a group. Use the species-specific calculators above for exact recommendations.",
}
CALC_NEW = [
    ("Are these tank size calculators free?",
     "Yes. All of the calculators are free, need no sign-up and run in your browser."),
    ("Does the calculator account for decorations and substrate?",
     "The recommendations are for the tank's rated size. Substrate, rock and wood displace water, so the real water volume is often 10–20% lower; allow for that when stocking and dosing medication."),
]


def faq_node(text: str):
    """Return (match, data, node) for the FAQPage script block."""
    for m in re.finditer(r'(<script[^>]*application/ld\+json[^>]*>)(.*?)(</script>)', text, re.S | re.I):
        try:
            d = json.loads(m.group(2))
        except Exception:
            continue
        nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
        for n in nodes:
            if isinstance(n, dict) and n.get("@type") == "FAQPage":
                return m, d, n
    return None, None, None


def dump(d, original: str) -> str:
    s = json.dumps(d, ensure_ascii=False, indent=2 if "\n" in original.strip() else None)
    return s.replace("</", "<\\/")


def add_ld(text: str, qas, update=None) -> tuple[str, list]:
    m, d, n = faq_node(text)
    if m is None:
        raise SystemExit("no FAQPage")
    have = {q["name"] for q in n["mainEntity"]}
    for q in n["mainEntity"]:
        if update and q["name"] in update:
            q["acceptedAnswer"]["text"] = update[q["name"]]
    new = [(q, a) for q, a in qas if q not in have]
    for q, a in new:
        n["mainEntity"].append({"@type": "Question", "name": q,
                                "acceptedAnswer": {"@type": "Answer", "text": a}})
    out = text[:m.start(2)] + dump(d, m.group(2)) + text[m.end(2):]
    return out, new


def details_html(new) -> str:
    return "".join(f"<details open><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in new)


def h3_html(new) -> str:
    return "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in new)


def add_details(text: str, new) -> str:
    i = text.find('<section id="faq">')
    j = text.find("</section>", i)
    k = text.rfind("</details>", i, j) + len("</details>")
    text = text[:k] + details_html(new) + text[k:]
    return text.replace('<section id="faq"><h2>Frequently asked question</h2>',
                        '<section id="faq"><h2>Frequently asked questions</h2>')


def add_h3(text: str, new, last_q: str) -> str:
    body = text.find("<body")
    i = text.find(f"<h3>{html.escape(last_q, quote=False)}</h3>", body)
    if i < 0:
        i = text.find(f"<h3>{last_q}</h3>", body)
    k = text.find("</p>", i) + len("</p>")
    return text[:k] + h3_html(new) + text[k:]


def mirror(cluster: Path, slug: str, qas) -> None:
    d = json.loads(cluster.read_text())
    for p in d["pages"]:
        if p["slug"] == slug:
            faq = p["faq"]
            if faq and isinstance(faq[0], str):
                faq = [faq]
            names = {q for q, _ in faq}
            faq += [[q, a] for q, a in qas if q not in names]
            p["faq"] = faq
    cluster.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")


def main() -> None:
    for base, cluster, data in (("guides/goldfish-care", "goldfish-cluster.json", GOLDFISH),
                                ("guides/telescope-goldfish-care", "telescope-cluster.json", TELESCOPE)):
        for slug, qas in data.items():
            f = ROOT / base / slug / "index.html"
            text = f.read_text(encoding="utf-8")
            text, new = add_ld(text, qas)
            if new:
                text = add_details(text, new)
                f.write_text(text, encoding="utf-8")
                print(f"{f.relative_to(ROOT)}: +{len(new)}")
            mirror(ROOT / "data-pipeline" / cluster, slug, qas)
    for path, qas in OTHER.items():
        f = ROOT / path / "index.html"
        text = f.read_text(encoding="utf-8")
        _, _, n = faq_node(text)
        last_q = n["mainEntity"][-1]["name"]
        text, new = add_ld(text, qas)
        if new:
            text = add_h3(text, new, last_q)
            f.write_text(text, encoding="utf-8")
            print(f"{path}: +{len(new)}")
    # /calculators/: schema only -> visible section from the full list.
    f = ROOT / "calculators" / "index.html"
    text = f.read_text(encoding="utf-8")
    text, new = add_ld(text, CALC_NEW, update=CALC_UPDATE)
    _, _, n = faq_node(text)
    if 'id="calculator-faq"' not in text:
        items = "".join(f"<h3>{html.escape(q['name'])}</h3><p>{html.escape(q['acceptedAnswer']['text'])}</p>"
                        for q in n["mainEntity"])
        sec = f'<section id="calculator-faq"><h2>Frequently asked questions</h2>{items}</section>'
        k = text.rfind("</section></div>", 0, text.find('<footer class="ft"'))
        text = text[:k + len("</section>")] + "\n" + sec + text[k + len("</section>"):]
    f.write_text(text, encoding="utf-8")
    print("calculators: visible FAQ", len(n["mainEntity"]))


if __name__ == "__main__":
    main()
