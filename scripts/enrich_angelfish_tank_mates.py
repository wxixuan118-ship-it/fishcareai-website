"""Rebuild the body of guides/angelfish-tank-mates/ (Task 13).

Keeps the nav, head and share/cite block; replaces the article content before
<!--sharecite:start-->, adds FAQPage JSON-LD and bumps dateModified. Idempotent.
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "guides" / "angelfish-tank-mates" / "index.html"
TODAY = "2026-12-05"


def pair(slug):
    for s in (f"angelfish-and-{slug}", f"{slug}-and-angelfish"):
        if (ROOT / "compatibility" / s).is_dir():
            return f"/compatibility/{s}/"
    return None


def name_link(name, slug):
    url = pair(slug)
    return f'<a href="{url}">{html.escape(name)}</a>' if url else html.escape(name)


TABLE = [
    ("Corydoras", "corydoras", "Bottom", "Excellent", "Groups of 6+; sterbai cories handle the warm temperatures best."),
    ("Bristlenose pleco", "bristlenose-pleco", "Bottom", "Excellent", "Stays under 5 inches and grazes algae without bothering fins."),
    ("Black skirt tetra", "black-skirt-tetra", "Middle", "Good", "Keep 8+ so they school instead of nipping."),
    ("Lemon tetra", "lemon-tetra", "Middle", "Fair", "Add as adults: juveniles are small enough for a grown angelfish to eat."),
    ("Rummy-nose tetra", "rummy-nose-tetra", "Middle", "Good", "Add as adults; tolerate the same warm, soft water."),
    ("Congo tetra", "congo-tetra", "Middle", "Good", "Large, peaceful tetras for 55 gallons or more."),
    ("Harlequin rasbora", "harlequin-rasbora", "Middle", "Fair", "Add as adults; young or slim fish can still be swallowed."),
    ("Kuhli loach", "kuhli-loach", "Bottom", "Good", "Nocturnal and hidden; needs sand and cover."),
    ("Bolivian ram", "bolivian-ram", "Bottom", "Good", "A hardy dwarf cichlid that tolerates the same conditions."),
    ("Pearl and moonlight gouramis", "moonlight-gourami", "Top", "Fair", "Peaceful, but watch for competition at the surface."),
    ("Keyhole cichlid", "keyhole-cichlid", "Middle", "Fair", "Shy and peaceful; needs caves in a larger tank."),
    ("Discus", "discus", "Middle", "Caution", "Same water but angelfish outcompete discus for food."),
]

AVOID = [
    ("Neon tetras and ember tetras", "neon-tetra", "Small adults fit in an angelfish's mouth and are often eaten."),
    ("Tiger barbs and serpae tetras", "tiger-barb", "Fast fin nippers that target long angelfish fins."),
    ("Guppies", "guppy", "Males and fry are eaten, and their long fins attract nipping."),
    ("Goldfish", "goldfish", "Need cooler water and produce heavy waste."),
    ("Oscars and Texas cichlids", "oscar", "Too large and aggressive; they bully or eat angelfish."),
    ("Cherry shrimp", "cherry-shrimp", "Small shrimp are eaten; only dense moss gives a colony a chance."),
]

PLANS = [
    ("29–30 gallons (tall)", "1 angelfish, 8 lemon or black skirt tetras, 6 corydoras, 1 bristlenose pleco", "Best for a single angelfish; a pair needs more space."),
    ("55 gallons", "2–4 juvenile angelfish (rehome extras when a pair forms), 10 rummy-nose tetras, 8 sterbai corydoras, 1 bristlenose pleco", "Plenty of tall plants and driftwood give each angel a territory."),
    ("75 gallons or more", "1 pair or a group of 5–6 angelfish, 12 congo or lemon tetras, 8 corydoras, a group of kuhli loaches, 1 bristlenose pleco, 1 Bolivian ram", "Use tall decor in several areas so a spawning pair does not claim the whole tank."),
]

FAQ = [
    ("Can angelfish live with neon tetras?", "Sometimes when the angelfish are small and the neons are adults, but adult angelfish often eat neons. Larger tetras such as lemon, black skirt or rummy-nose tetras are safer."),
    ("Can angelfish live with bettas?", "It is not recommended. Both have long fins and claim the upper part of the tank, and fights or fin damage are common."),
    ("Can angelfish live with mollies?", "Sometimes, but mollies prefer harder, more alkaline water. They can work in a large, established tank with moderately hard water."),
    ("Can angelfish live with other cichlids?", "Only with peaceful dwarf or medium cichlids such as Bolivian rams and keyhole cichlids, with enough territory. Avoid large or aggressive cichlids."),
    ("How many angelfish should I keep together?", "Either one angelfish or a group of five or more in a large tank. Two or three often leads to one fish being bullied."),
    ("What size tank do angelfish need?", "At least 29–30 gallons, preferably tall, for one angelfish and small companions; 55 gallons or more for a group."),
]


def build():
    t = PAGE.read_text()
    a = t.index("<h1>Best Angelfish Tank Mates</h1>") + len("<h1>Best Angelfish Tank Mates</h1>")
    # The share strip (scripts/share-cite.mjs) sits right after the H1; keep it.
    if t[a:].lstrip().startswith("<!--sharecite:start-->"):
        a = t.index("<!--sharecite:end-->", a) + len("<!--sharecite:end-->")
    b = t.index("</main>", a)
    keep_fig = re.search(r"<figure>.*?</figure>", t[a:b], re.S).group(0)

    rows = "".join(
        f'<tr><td>{name_link(n, s)}</td><td>{z}</td><td>{r}</td><td>{html.escape(note)}</td></tr>'
        for n, s, z, r, note in TABLE)
    avoid = "".join(f'<li>{name_link(n, s)}: {html.escape(why)}</li>' for n, s, why in AVOID)
    plans = "".join(f"<li><strong>{html.escape(tank)}:</strong> {html.escape(fish)}. {html.escape(note)}</li>" for tank, fish, note in PLANS)
    faq = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(ans)}</p>" for q, ans in FAQ)

    body = f"""
<p>Choosing angelfish tank mates is a balance of adult size, temperament, swimming level and water chemistry. Angelfish (<em>Pterophyllum scalare</em>) are calm and graceful as juveniles, but they are South American cichlids that grow to about 6 inches long and 8 inches tall. Adults eat fish that fit in their mouths, and a bonded pair defends its spawning site. This guide explains how to judge a tankmate, lists the most reliable choices and the fish to avoid, and gives example stocking plans for common tank sizes.</p>
{keep_fig}
<div class="card"><h2>Quick answer</h2><ul><li>Best starting choices: medium tetras such as lemon, black skirt and rummy-nose tetras, corydoras, bristlenose plecos and kuhli loaches.</li><li>Avoid tiny fish that fit in an adult angelfish's mouth, fin nippers, and large or aggressive cichlids.</li><li>Use at least a 29–30-gallon tall tank for one angelfish and 55 gallons or more for a group.</li></ul></div>
<h2>How to judge a tankmate</h2>
<ul><li><strong>Mouth size:</strong> an adult angelfish can swallow any fish under about 1.5 inches long or with a slim body. Choose companions that are deep-bodied or at least 2 inches as adults.</li><li><strong>Fin nipping:</strong> long ventral fins and tall dorsal fins are targets for barbs, serpae tetras and some danios.</li><li><strong>Temperament:</strong> angelfish are slow and do not compete well with fast, boisterous fish at feeding time.</li><li><strong>Swimming level:</strong> angelfish use the middle and upper water, so bottom dwellers and fast midwater schools spread the load.</li><li><strong>Water:</strong> angelfish do best at 76‒82°F, pH 6.5–7.5 and soft to moderately hard water.</li></ul>
<h2>Best angelfish tank mates</h2>
<table class="card" style="width:100%;border-collapse:collapse"><thead><tr><th style="text-align:left">Fish</th><th style="text-align:left">Zone</th><th style="text-align:left">Rating</th><th style="text-align:left">Notes</th></tr></thead><tbody>{rows}</tbody></table>
<p>Medium tetras are usually the best schooling companions. They are too large to eat and calm enough not to nip when kept in groups of eight or more. Corydoras and bristlenose plecos use the bottom of the tank, eat leftover food and never compete with angelfish for space. For a second centerpiece, a Bolivian ram or keyhole cichlid adds interest without challenging the angels.</p>
<h2>Fish to avoid</h2>
<ul>{avoid}</ul>
<p>Do not rely on a compatibility chart alone. Individual angelfish vary, and the same fish may behave differently once it reaches adult size or starts spawning.</p>
<h2>Example stocking plans</h2>
<ul>{plans}</ul>
<h2>Introduction and monitoring</h2>
<p>Quarantine new fish for two to four weeks. Add small, peaceful fish before the angelfish, or add the angelfish as juveniles at the same time as the community, so the companions are already established and large enough when the angels mature. Rearrange decor before adding new fish to break up existing territories, and provide sight breaks with tall plants such as Amazon swords and vallisneria and vertical driftwood.</p>
<p>Watch breathing, feeding and fin condition for two weeks after each addition. If a pair begins spawning and chases everything away from a leaf or slate, move the pair to a breeding tank or move the bullied fish rather than waiting for injuries.</p>
<h2>Keeping angelfish together</h2>
<p>Angelfish are social, but small groups are the hardest to manage. One angelfish on its own does well in a community tank. A group of five or six in 55–75 gallons spreads aggression. Two or three often ends with one fish being chased constantly, especially once a pair forms. When a pair bonds in a group, consider moving them to their own tank.</p>
<h2>FAQ</h2>{faq}
<p class="card"><a href="/guides/angelfish-care/">Read the complete angelfish care pillar guide →</a> · <a href="/compatibility/angelfish/">See all angelfish compatibility guides →</a></p>
<p style="font-size:.85rem">Last reviewed {TODAY}</p>
"""
    t = t[:a] + body + t[b:]
    t = re.sub(r'<script type="application/ld\+json" data-guide="1">.*?</script>', "", t, flags=re.S)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in FAQ]}
    t = t.replace("<style>", '<script type="application/ld+json" data-guide="1">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script><style>", 1)
    t = re.sub(r'"dateModified":"[0-9-]+"', f'"dateModified":"{TODAY}"', t)
    if "th,td{" not in t:
        t = t.replace("li{margin:8px 0}</style>", "li{margin:8px 0}th,td{padding:8px;border-bottom:1px solid #23627e;vertical-align:top}</style>", 1)
    PAGE.write_text(t)


if __name__ == "__main__":
    build()
