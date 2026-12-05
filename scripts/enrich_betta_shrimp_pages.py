"""Expand the betta + Amano shrimp and betta + ghost shrimp compatibility pages.

Replaces everything between the hero </header> and the "More Betta & Shrimp guides"
card, rewrites the FAQPage JSON-LD to match the visible FAQ, and bumps dateModified.
Idempotent: safe to rerun.
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "compatibility"
TODAY = "2026-12-05"

PAGES = {
    "betta-fish-and-amano-shrimp": {
        "sections": [
            ("Why this pairing can work", [
                "Amano shrimp (<em>Caridina multidentata</em>) grow to about 1.5–2 inches, with females slightly larger than males. That is roughly twice the length of a cherry shrimp and too large for most bettas to swallow whole. They are also fast, alert and spend much of the day picking algae off wood and plant leaves, so they are rarely out in the open for long.",
                "Size does not make them predator-proof. A territorial betta may still flare at, chase or bite an Amano shrimp, especially in a bare or small tank, and a freshly molted shrimp is soft and slow for several hours. Most problems happen in the first week, while the betta decides whether the shrimp are rivals, food or background.",
            ]),
            ("Shared water parameters", "table"),
            ("Recommended setup", [
                "<ul><li>Use at least a 10-gallon aquarium for one betta and 3–5 Amano shrimp; a 20-gallon long tank is safer because the shrimp can stay far from the betta's favorite spots.</li><li>Fill the tank with driftwood, moss, rocks and fine-leaved plants. Shrimp need cover to molt, and broken sight lines stop the betta patrolling the whole tank.</li><li>Keep the temperature around 76–78°F, which suits both animals. Bettas need warmer water than many shrimp, and Amanos stay active and long-lived in this range.</li><li>Use a sponge filter or a pre-filter sponge over the intake. Amano shrimp are strong climbers and can be pulled into an open intake or climb out of a gap in the lid.</li></ul>",
            ]),
            ("How to introduce them", [
                "Add the shrimp first and give them one to two weeks to learn the tank before the betta goes in. Drip-acclimate them over about an hour, because Amanos are sensitive to sudden changes in hardness and temperature. When you add the betta, feed it right away and watch the first few hours closely, then check again after lights-out, when many bettas investigate the shrimp.",
                "Some flaring and following is normal at first. A betta that keeps diving at the shrimp, picks at their legs or guards the area where they feed is not going to settle. Keep a cycled backup tank or a breeder box ready so you can separate them on the same day.",
            ]),
            ("Feeding, molting and breeding", [
                "Amano shrimp are bold eaters. They will grab sinking pellets and even steal food from a slow-feeding betta, so feed the betta at the surface first and drop a sinking wafer or shrimp pellet at the other end of the tank. In a tank with little algae, give the shrimp a small amount of blanched vegetables or algae wafers two or three times a week.",
                "Adults molt every few weeks and hide for a day afterward. Leave the empty shell in the tank; the shrimp eat it to recover minerals. Amano shrimp do not breed in freshwater: their larvae need brackish water to develop, so the colony will not grow, and you will not see shrimp fry for the betta to hunt.",
            ]),
            ("Medication warning", [
                "Many betta treatments are dangerous for shrimp. Copper-based medications kill Amano shrimp, and some fin rot and parasite treatments harm invertebrates as well. If the betta needs medication, move it to a separate hospital tank rather than treating the main tank, and avoid adding aquarium salt to a tank that holds shrimp.",
            ]),
        ],
        "table": [("Temperature", "76–80°F (24–27°C) works for both"), ("pH", "6.5–7.5"), ("General hardness", "5–15 dGH"), ("Adult shrimp size", "1.5–2 in (4–5 cm)"), ("Shrimp lifespan", "2–3 years"), ("Group size", "3–5 shrimp in 10 gallons")],
        "faq": [
            ("Can betta fish live with Amano shrimp?", "Sometimes. Amano shrimp are larger and more robust than dwarf shrimp, but an individual betta may still attack or harass them. Use dense cover and have a separate tank ready."),
            ("What tank size is best for betta fish and Amano shrimp?", "A planted aquarium of at least 10 gallons is a sensible starting point for one betta and 3–5 Amano shrimp. A 20-gallon long tank gives the shrimp more room to avoid the betta."),
            ("Will my betta eat Amano shrimp?", "An adult Amano is usually too large to swallow, but a betta can injure or kill one, especially right after a molt. Small juvenile Amanos sold in some stores are at higher risk."),
            ("Will Amano shrimp breed in my betta tank?", "No. Their larvae need brackish water, so Amano shrimp do not reproduce in a freshwater aquarium."),
            ("How can I reduce risk?", "Add driftwood, rocks, moss and shaded retreats before introducing the shrimp. Monitor closely and separate them for chasing, missing limbs or persistent hiding."),
        ],
    },
    "betta-fish-and-ghost-shrimp": {
        "sections": [
            ("Why the risk is high", [
                "Ghost shrimp are peaceful and inexpensive, but they are smaller and more exposed than Amano shrimp. A typical ghost shrimp (<em>Palaemonetes</em> species) reaches about 1.5 inches and is completely transparent, which makes it easy for a betta to stalk once it notices the shrimp moving. Bettas often nip antennae and legs, and small or freshly molted shrimp may be eaten outright.",
                "Ghost shrimp are often sold as feeders, kept in crowded tanks and shipped without much care. That means many arrive stressed, short-lived or carrying parasites, and some keepers treat them as disposable. A cheap shrimp still deserves a setup where it can survive, so plan the tank as you would for any tankmate.",
            ]),
            ("Check what you actually bought", [
                "“Ghost shrimp” is a store label rather than a single species. Most are harmless <em>Palaemonetes</em>, but batches sometimes include whisker shrimp (<em>Macrobrachium</em>), which grow larger and have long front claws, often with orange or blue bands near the joints. Whisker shrimp can grab sleeping fish at night, and a betta's long fins make an easy target. Look closely at the front legs: if the first pair is clearly longer and thicker than the rest, keep that shrimp in a separate tank.",
            ]),
            ("Shared water parameters", "table"),
            ("Recommended setup", [
                "<ul><li>Use at least a 10-gallon planted aquarium for one betta and a small group of 3–6 ghost shrimp; more space gives a safer buffer.</li><li>Add dense moss, wood, rocks and crevices before introduction so the shrimp can retreat and molt safely.</li><li>Keep the temperature around 76–78°F. Ghost shrimp tolerate a wide range, but the betta needs warm, stable water.</li><li>Use a sponge filter or cover the filter intake, because small ghost shrimp are easily pulled in.</li><li>Keep a cycled backup tank or a breeder box ready before you start.</li></ul>",
            ]),
            ("Quarantine and introduction", [
                "Because many ghost shrimp come from feeder tanks, quarantine new shrimp for one to two weeks in a separate container with a small sponge filter. Remove any that die in the first days, and watch for white, cloudy bodies or shrimp that stop moving, which are signs of stress or infection. Add the healthy shrimp to the main tank before the betta, or at least while the betta is distracted by food.",
                "Watch the first hours after introduction and check again after lights-out. Some bettas ignore ghost shrimp completely; others hunt them every day until none are left. If you see repeated chasing, missing antennae or shrimp hiding at the surface or behind the heater, separate them.",
            ]),
            ("Breeding and feeding", [
                "Ghost shrimp often carry eggs, and some species breed in freshwater. The larvae are tiny and free-swimming, and a betta will eat nearly all of them. If you want to raise ghost shrimp, move a berried female to a separate tank. Ghost shrimp scavenge leftover food, algae and detritus, but they still need a small sinking pellet or wafer a few times a week. Never rely on them as a cleanup crew in place of regular water changes.",
                "As with all invertebrates, copper medications and many parasite treatments kill ghost shrimp. Treat a sick betta in a separate hospital tank.",
            ]),
        ],
        "table": [("Temperature", "76–80°F (24–27°C) works for both"), ("pH", "6.5–8.0"), ("General hardness", "5–15 dGH"), ("Adult shrimp size", "about 1.5 in (4 cm)"), ("Shrimp lifespan", "about 1 year"), ("Group size", "3–6 shrimp in 10 gallons")],
        "faq": [
            ("Can betta fish live with ghost shrimp?", "Sometimes, but this is a high-risk pairing. Ghost shrimp may be harassed or eaten by a betta, and some shrimp sold under this name are actually other species."),
            ("What tank size is best for betta fish and ghost shrimp?", "Use a planted aquarium of at least 10 gallons for one betta and a small shrimp group, with dense cover and a separate backup tank."),
            ("Can ghost shrimp hurt a betta?", "True ghost shrimp are harmless. Whisker shrimp sold as ghost shrimp have long claws and can injure a sleeping betta, so check the front legs before adding them."),
            ("Do ghost shrimp breed in a betta tank?", "Some do, but the betta usually eats the larvae. Move a female carrying eggs to a separate tank if you want to raise them."),
            ("What should I do if the betta chases the shrimp?", "Separate the fish and shrimp immediately. Repeated chasing, injured antennae, missing limbs or constant hiding means the setup is not safe."),
        ],
    },
}


def render(d):
    out = []
    for title, body in d["sections"]:
        if body == "table":
            rows = "".join(f"<tr><th scope=\"row\">{html.escape(k)}</th><td>{html.escape(v)}</td></tr>" for k, v in d["table"])
            inner = f'<table class="params"><tbody>{rows}</tbody></table><p>Bettas need warm water around 78°F, so aim for the upper middle of the shrimp\'s range and keep it steady. Test ammonia and nitrite weekly; both shrimp and bettas react badly to spikes.</p>'
        else:
            inner = "".join(b if b.startswith("<ul") else f"<p>{b}</p>" for b in body)
        out.append(f'<section class="card"><h2>{html.escape(title)}</h2>{inner}</section>')
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in d["faq"])
    out.append(f'<section class="card"><h2>FAQ</h2>{faq}</section>')
    out.append(f'<p class="reviewed" style="font-size:.85rem;color:#4a6276">Last reviewed {TODAY}</p>')
    return "\n".join(out) + "\n"


def build(slug):
    p = ROOT / slug / "index.html"
    t = p.read_text()
    d = PAGES[slug]
    a = t.index("</header>") + len("</header>\n")
    b = t.index('<section class="card"><h2>More Betta')
    t = t[:a] + render(d) + t[b:]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]}
    t = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False, separators=(",", ":")) + "</script>", t, count=1, flags=re.S)
    t = re.sub(r'"dateModified":"[0-9-]+"', f'"dateModified":"{TODAY}"', t)
    if ".params" not in t:
        t = t.replace("</style>", ".params{width:100%;border-collapse:collapse}.params th,.params td{text-align:left;padding:8px;border-bottom:1px solid #e3eef6}</style>", 1)
    p.write_text(t)


if __name__ == "__main__":
    for s in sys.argv[1:] or PAGES:
        build(s)
