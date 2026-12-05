#!/usr/bin/env python3
"""Rebuild the <main> of marine compatibility hubs (/compatibility/<species>/) from scripts/mcompat_*.py.

Keeps each page's head/CSS, keeps the compatibility scores from the existing pair links, lists every pair page
that exists on disk, fixes the pair count in title/description/hero, and adds BreadcrumbList, ItemList and FAQPage JSON-LD.
Safe to rerun.

Usage: python3 scripts/enrich_marine_compat_hubs.py [slug ...]
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from marine_compat_data import PAIRS, SPECIES  # noqa: E402
from mcompat_stocking import STOCKING  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
COMPAT = ROOT / "compatibility"
SITE = "https://www.fishcareai.com"
REVIEWED = "December 2026"


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def label(slug: str) -> str:
    return SPECIES.get(slug, {}).get("name") or " ".join(w.capitalize() for w in slug.split("-"))


def existing_scores(text: str) -> dict[str, tuple[str, str]]:
    out = {}
    for href, color, score in re.findall(r'<a class="pair" href="/compatibility/([^"]+)/">.*?<b style="color:(#[0-9A-Fa-f]+)">([^<]+)</b>', text):
        out[href] = (color, score)
    return out


def pair_pages(slug: str) -> list[str]:
    return sorted(p.name for p in COMPAT.iterdir() if p.is_dir() and "-and-" in p.name and slug in p.name.split("-and-")
                  and (p / "index.html").exists())


def score_of(pair: str, scores: dict) -> tuple[str, str]:
    if pair in scores:
        return scores[pair]
    t = (COMPAT / pair / "index.html").read_text(encoding="utf-8")
    m = re.search(r"(\d+)/100", t)
    n = int(m.group(1)) if m else 0
    lab = "Compatible" if n >= 75 else "Use Caution" if n >= 50 else "Not Compatible"
    col = "#27AE60" if n >= 75 else "#F39C12" if n >= 50 else "#E74C3C"
    return col, f"{n}/100 · {lab}"


def build(slug: str) -> None:
    sp = SPECIES[slug]
    path = COMPAT / slug / "index.html"
    text = path.read_text(encoding="utf-8")
    scores = existing_scores(text)
    pairs = pair_pages(slug)
    rows = []
    for pair in pairs:
        a, b = pair.split("-and-")
        other = b if a == slug else a
        col, sc = score_of(pair, scores)
        n = int(sc.split("/")[0])
        note = PAIRS.get(frozenset((slug, other)), "")
        rows.append((n, other, pair, col, sc, note))
    rows.sort(key=lambda r: (-r[0], r[1]))
    name = sp["name"]
    count = len(rows)

    table = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in sp["table"])
    best = "".join(f"<li>{esc(x)}</li>" for x in sp["best"])
    avoid = "".join(f"<li>{esc(x)}</li>" for x in sp["avoid"])
    links = "".join(
        f'<a class="pair" href="/compatibility/{p}/"><span><strong>{esc(name)} + {esc(label(o))}</strong>'
        + (f"<small>{esc(note)}</small>" if note else "")
        + f'</span><b style="color:{c}">{esc(s)}</b></a>' for _, o, p, c, s, note in rows)
    stocking = ""
    if STOCKING.get(slug):
        stocking = (f'<section class="card"><h2>Example {esc(name.lower())} stocking plans</h2><ul>'
                    + "".join(f"<li><strong>{esc(tk)}:</strong> {esc(fish)}. {esc(note)}</li>" for tk, fish, note in STOCKING[slug])
                    + "</ul></section>")
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in sp["faq"])

    main = f"""<main class="hub">
<section class="card"><h2>{esc(name)} care baseline</h2><p>{esc(sp['baseline'])} <em>({esc(sp['sci'])})</em></p><table class="cmp-table">{table}</table></section>
<section class="card"><h2>How the {esc(name.lower())} behaves with tankmates</h2><p>{esc(sp['behavior'])}</p></section>
<section class="card"><h2>Best tank mates for a {esc(name.lower())}</h2><ul>{best}</ul></section>
<section class="card"><h2>Tank mates to avoid</h2><ul>{avoid}</ul></section>
<section class="card"><h2>Corals and invertebrates</h2><p>{esc(sp['inverts'])}</p></section>
{stocking}
<section class="card"><h2>Adding a {esc(name.lower())} to an established tank</h2><p>{esc(sp['adding'])}</p></section>
<h2>{esc(name)} compatibility guides ({count})</h2>
<p>Scores compare water needs, size, temperament and diet for each pairing. Open a guide for the full comparison.</p>
{links}
<section class="card faq"><h2>{esc(name)} tank mate questions</h2>{faq_html}</section>
<p style="color:var(--mu);font-size:.85rem">Last reviewed: {REVIEWED}. Tank sizes and temperaments reflect commonly published husbandry data; individual fish vary, so watch any new pairing closely for the first weeks.</p>
</main>"""
    text = re.sub(r'<main class="hub">.*?</main>', lambda _: main, text, count=1, flags=re.S)

    title = f"{name} Tank Mates: {count} Compatibility Guides | FishCare AI"
    desc = f"{name} tank mates: best and worst pairings, reef safety and how to add it to your tank, plus {count} compatibility guides with scores."
    text = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", text, count=1, flags=re.S)
    text = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc)}">', text, count=1)
    text = re.sub(r'(<p style="color:#dceef8">)[^<]*(</p>)',
                  lambda m: f"{m.group(1)}All {count} pair guides, sorted by compatibility score, plus tank mate advice for the {esc(name.lower())}.{m.group(2)}",
                  text, count=1)

    url = f"{SITE}/compatibility/{slug}/"
    schema = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Compatibility", "item": SITE + "/compatibility/"},
            {"@type": "ListItem", "position": 3, "name": f"{name} Tank Mates", "item": url}]},
        {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": f"{name} + {label(o)}", "url": f"{SITE}/compatibility/{p}/"}
            for i, (_, o, p, _c, _s, _n) in enumerate(rows)]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sp["faq"]]},
    ]
    text = re.sub(r'<script type="application/ld\+json" data-hub="1">.*?</script>', "", text, flags=re.S)
    ld = "".join(f'<script type="application/ld+json" data-hub="1">{json.dumps(s, separators=(",", ":"))}</script>' for s in schema)
    text = text.replace("</head>", ld + "</head>", 1)
    if ".pair small{" not in text:
        text = text.replace("</style>", ".pair small{display:block;color:var(--mu);font-weight:400;font-size:.84rem;margin-top:3px}.hub>h2{margin:28px 0 6px}</style>", 1)
    path.write_text(text, encoding="utf-8")
    print(f"{slug}: {count} pairs")


if __name__ == "__main__":
    for s in sys.argv[1:] or sorted(SPECIES):
        build(s)
