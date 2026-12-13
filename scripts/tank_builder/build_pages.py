"""Tank Builder pages: writes /tools/tank-builder/ and the block on static /species/ pages.

Idempotent: everything on a species page sits between <!--tankbuilder*:start--> and :end markers
and is replaced on each run. Asset versions are content hashes. Run build_data.py first.
"""
import re, json, html, hashlib, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
e = html.escape
DATA = json.loads((R / "assets/fc-tank-data.js").read_text().split("=", 1)[1].rstrip(";\n"))
F, P = DATA["fish"], DATA["pairs"]
PRESETS = json.loads((R / "scripts/tank_builder/presets.json").read_text())
URL = "https://www.fishcareai.com/tools/tank-builder/"
UPDATED = ("2026-12-13", "December 13, 2026")

# species page slug: (key, plural, heading id the block goes in front of, (link text, href) under the tank mates)
# Left out: goldfish (one page, two body types with different tank sizes) and the species-app pages.
SPECIES = {
    "neon-tetra": ("neon", "neon tetras", "water"), "guppy": ("guppy", "guppies", "water"),
    "betta-fish": ("betta", "bettas", "water"), "angelfish": ("angel", "angelfish", "water"),
    "bolivian-ram": ("bolram", "Bolivian rams", "diet"), "bristlenose-pleco": ("bn", "bristlenose plecos", "water"),
    "bronze-cory": ("cory", "corydoras", "water"), "dwarf-gourami": ("dwarfg", "dwarf gouramis", "water"),
    "harlequin-rasbora": ("harlequin", "harlequin rasboras", "water"), "honey-gourami": ("honey", "honey gouramis", "tank-mates"),
    "kuhli-loach": ("kuhli", "kuhli loaches", "water"), "molly": ("molly", "mollies", "types"),
    "otocinclus": ("oto", "otocinclus", "water"), "platy": ("platy", "platies", "water"),
    "zebra-danio": ("zebra", "zebra danios", "water"),
}
ONE = {"bolram": "Bolivian ram", "cory": "corydoras"}


def v(name):
    return f"/assets/{name}?v=" + hashlib.sha256((R / "assets" / name).read_bytes()).hexdigest()[:10]


CSS = f'<link rel="stylesheet" href="{v("fc-tank.css")}">'
CORE = f'<script defer src="{v("fc-tank-data.js")}"></script><script defer src="{v("fc-tank.js")}"></script>'


def fits(k, o):
    """Same rule as suggest() in fc-tank.js, so a fish shown as good company never turns the light amber."""
    a, b = F[k], F[o]
    return (min(a["t"][1], b["t"][1]) - max(a["t"][0], b["t"][0]) >= 3
            and round(min(a["ph"][1], b["ph"][1]) - max(a["ph"][0], b["ph"][0]), 2) >= .35
            and (k == "yellowlab") == (o == "yellowlab"))


def mates(k):
    rows = []
    for o in F:
        if F[o]["hub"] == F[k]["hub"] or o == "commongf": continue
        a, b = sorted([F[k]["hub"], F[o]["hub"]]); p = P.get(f"{a}|{b}")
        if p: rows.append((p[1], p[0], o, p[2], f"/compatibility/{a}-and-{b}/"))
    pick = lambda lv, sign: sorted([x for x in rows if x[1] == lv], key=lambda x: sign * x[0])
    return [x for x in pick("good", -1) if fits(k, x[2])][:4], pick("warn", -1)[:4], pick("bad", 1)[:4]


def card(x, add):
    n, lv, o, why, u = x; f = F[o]
    img = (f'<img class="ph" src="{f["img"]}" alt="{e(f["n"])}" width="240" height="108" loading="lazy" decoding="async">' if f.get("img")
           else f'<span class="ph ftk-noimg" aria-hidden="true">{e(f["n"][0])}</span>')
    lab = f'Add {f["group"]}'
    btn = f'<button type="button" class="ftk-btn sm" data-add="{o}" data-label="{lab}">{lab}</button>' if add else ""
    reason = f'<span class="why">{e(why)}</span>' if lv != "good" else ""
    return (f'<article class="ftk-card">{img}<div class="bd"><a class="nm" href="{f.get("url", "/compatibility/" + f["hub"] + "/")}" data-mate="{o}">{e(f["n"])}</a>'
            f'<span class="sc"><span class="ftk-mark" data-lv="{lv}"></span>{n}/100</span>'
            f'<span class="kv">{f["t"][0]}–{f["t"][1]}°F · pH {f["ph"][0]:.1f}–{f["ph"][1]:.1f}<br>{f["adult"]:g} in adult</span>{reason}'
            f'<a class="pg" href="{u}" aria-label="{e(f["n"])} pair guide">Pair guide</a><span class="sp"></span>{btn}</div></article>')


def field(label, name, ph, opts=None, extra=""):
    s = f'<select name="{opts[0]}" aria-label="{opts[1]}">{opts[2]}</select>' if opts else ""
    return f'<label class="ftk-f"><span>{label}</span><span class="ftk-in"><input name="{name}" type="number" inputmode="decimal" step="any" placeholder="{ph}"{extra}>{s}</span></label>'


def block(k, plural):
    f = F[k]; good, care, bad = mates(k); n = f["group"]; one = ONE.get(k, f["n"].lower())
    who = plural if n > 1 else ("an " if one[0] in "aeiou" else "a ") + one
    lab = f"Add {n} {plural} to my tank" if n > 1 else f"Add {who} to my tank"
    if good: title, rows, note = f"Good company for {plural}", good, ""
    else: title, rows, note = f"Possible company for {who}, with care", care, f'<p class="ftk-hint" style="margin-bottom:12px">None of the {len(F)} species we compared is an easy match. These score highest, but watch them closely and have a spare tank ready.</p>'
    more = ("/guides/betta-fish-care/tank-mates/", "Read the full betta tank mates guide") if k == "betta" else (f"/compatibility/{f['hub']}/", f"See every {one} pairing we rate")
    avoid = f'\n  <h3>Avoid mixing with</h3>\n  <div class="ftk-cards">{"".join(card(x, False) for x in bad)}</div>' if bad else ""
    return f'''<!--tankbuilder:start-->
<section class="ftk ftk-species" data-species="{k}" aria-labelledby="ftk-h">
  <h2 id="ftk-h">Does your tank suit {who}?</h2>
  <p class="ftk-hint">Enter what you have. The answer updates as you type.</p>
  <div class="ftk-fit">{field("Tank size", "gal", "20", ("vu", "Volume unit", '<option value="gal">US gal</option><option value="L">litres</option>'), ' min="1"')}{field("Temperature", "temp", round(sum(f["t"]) / 2), ("tu", "Temperature unit", '<option value="F">°F</option><option value="C">°C</option>'))}{field("pH", "ph", "7.0", None, ' min="0" max="14"')}</div>
  <div class="ftk-fit-out" aria-live="polite"></div>
  <div class="ftk-cta"><button type="button" class="ftk-btn pri" data-add="{k}" data-label="{lab}">{lab}</button><span class="ftk-say" aria-live="polite"></span></div>
  <h3>{title}</h3>{note}
  <div class="ftk-cards">{"".join(card(x, True) for x in rows)}</div>{avoid}
  <a class="ftk-more" href="{more[0]}">{more[1]}</a>
</section>
<!--tankbuilder:end-->
'''


for slug, (k, plural, anchor) in SPECIES.items():
    p = R / "species" / slug / "index.html"; s = p.read_text()
    s = re.sub(r"(?s)<!--tankbuilder(-\w+)?:start-->.*?<!--tankbuilder(-\w+)?:end-->\n?", "", s)
    m = re.findall(rf'<h2 id="{anchor}"', s); assert len(m) == 1 and s.count("</head>") == 1 and s.count("</body>") == 1, slug
    s = s.replace(m[0], block(k, plural) + m[0])
    s = s.replace("</head>", f"<!--tankbuilder-head:start-->{CSS}<!--tankbuilder-head:end-->\n</head>")
    s = s.replace("</body>", f"<!--tankbuilder-js:start-->{CORE}<!--tankbuilder-js:end-->\n</body>")
    p.write_text(s)

# ── /tools/tank-builder/ ─────────────────────────────────────────────────────
src = (R / "tools/fish-tank-stocking-calculator/index.html").read_text()
nav = re.search(r'(?s)<nav class="nb.*?</nav>', src)[0]
foot = re.search(r'(?s)<footer class="ft">.*?</footer>', src)[0]
base = re.search(r"(?s)<style>(.*?)</style>", src)[1]
theme = "".join(re.findall(r'<link rel="(?:stylesheet|preconnect)"[^>]*>', src[: src.find("</head>")]))
compl = re.search(r'<script defer src="/assets/site-compliance\.js[^>]*></script>', src)[0]
scene = re.search(r'/assets/tank-scene\.js[^"]*', src)[0]
TITLE = "Fish Tank Builder: Plan Fish, Stocking and Water"
DESC = "Free fish tank builder. Add fish to a virtual aquarium and see at once whether they get along, share the same water and fit your tank size."
FAQ = [
    ("Is the tank builder free?", "Yes. There is no account and nothing to install. Your tank is saved in your own browser, so it is there when you come back on the same device."),
    ("How many fish can I add?", f"As many as you like, from {len(F)} common freshwater fish, shrimp and snails. The stocking bar shows when the waste they make would be more than the tank and filter can handle."),
    ("Why does a fish turn the light red?", "Red means something has to change: the tank is below that fish's minimum, two species are rated Not Compatible, there is no temperature or pH that suits everyone, or the tank is overstocked. Each problem comes with a button that fixes it."),
    ("Can I trust a green light?", "Green means the plan passes every check we run. It is not a promise. Individual fish differ, some shops sell fish under the wrong name, and a tank still has to be cycled before anything goes in."),
    ("Why is the temperature range narrower than on the species page?", "The builder only accepts values that suit every source we publish for that fish, then narrows the range again to what all the fish in your tank share. Staying inside it keeps everyone comfortable."),
    ("Can I share my tank?", "Yes. Use Copy link to this tank. Whoever opens it sees your plan, and their own saved tank is not touched unless they choose to replace it."),
]
ld = [
    {"@context": "https://schema.org", "@type": "WebApplication", "name": "Fish Tank Builder", "url": URL, "applicationCategory": "UtilityApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript", "description": DESC, "image": "https://www.fishcareai.com/assets/tool-cards/tank-builder-tool-card.png", "dateModified": UPDATED[0], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
     "featureList": [f"{len(F)} freshwater fish, shrimp and snails", "Stocking level from adult size and waste", "Pair-by-pair compatibility with reasons", "Shared temperature and pH range", "Water change and filter flow guidance", f"{len(PRESETS)} ready-made tank setups", "Shareable tank link"]},
    {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate([("Home", "https://www.fishcareai.com/"), ("Tools", "https://www.fishcareai.com/tools/"), ("Fish Tank Builder", URL)])]},
    {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]


def sel(i, label, opts):
    return f'<label class="ftk-f"><span>{label}</span><span class="ftk-in"><select id="{i}">' + "".join(f'<option value="{a}">{b}</option>' for a, b in opts) + "</select></span></label>"


presets = "".join(f'<button type="button" data-pre="{i}"><strong>{e(p["name"])}</strong><span>{e(p["note"])}</span><em>' + ", ".join(f'{n} {e(F[k]["n"].lower())}' for k, n in p["fish"].items()) + "</em></button>" for i, p in enumerate(PRESETS))
page = f'''<!DOCTYPE html>
<html lang="en" data-adsense-content="true" class="fc-dark">
<head>
<meta charset="UTF-8"/>
<meta name="apple-itunes-app" content="app-id=6793299571">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{TITLE}</title>
<meta name="description" content="{DESC}"/>
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"/>
<link rel="canonical" href="{URL}"/>
<meta property="og:type" content="website"/>
<meta property="og:title" content="{TITLE}"/>
<meta property="og:description" content="{DESC}"/>
<meta property="og:url" content="{URL}"/>
<meta property="og:image" content="https://www.fishcareai.com/assets/tool-cards/tank-builder-tool-card.png"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="{TITLE}"/>
<meta name="twitter:description" content="{DESC}"/>
<meta name="twitter:image" content="https://www.fishcareai.com/assets/tool-cards/tank-builder-tool-card.png"/>
{"".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>" + chr(10) for x in ld)}<style>{base}</style>
{theme}{CSS}
{compl}
</head>
<body class="tools-dark-page" data-tank-builder>
{nav}
<main class="ftk ftk-page" id="main">
  <header class="ftk-top"><h1>Build your fish tank before you buy the fish</h1><p>Add fish and see straight away whether they get along, share the same water and fit your tank.</p></header>
  <noscript><p>The tank builder needs JavaScript. You can still look up any two fish in our <a href="/compatibility/">compatibility guides</a>.</p></noscript>
  <div class="ftk-shared" id="tb-shared" hidden><span>You are looking at a shared tank. Your own tank has not changed.</span><span><button type="button" class="ftk-btn sm pri" id="tb-keep">Use it as my tank</button> <button type="button" class="ftk-btn sm" id="tb-mine">Back to mine</button></span></div>
  <div class="ftk-cols" id="tb-main" style="scroll-margin-top:84px">
    <div>
      <div class="ftk-scene" id="tb-scene"></div><div class="ftk-cap" id="tb-cap"></div>
      <div class="ftk-set">
        <label class="ftk-f"><span>Tank size</span><span class="ftk-in"><input id="tb-gal" type="number" inputmode="decimal" min="1" step="any"><select id="tb-unit" aria-label="Volume unit"><option value="gal">US gal</option><option value="L">litres</option></select></span></label>
        {sel("tb-filter", "Filter", [("basic", "Basic"), ("good", "Right size"), ("advanced", "Oversized")])}
        {sel("tb-plants", "Live plants", [("none", "Few or none"), ("some", "Some"), ("heavy", "Heavily planted")])}
      </div>
      <section class="ftk-sec"><div class="ftk-hd"><h2>Fish in your tank</h2><button type="button" class="ftk-link" id="tb-clear">Empty tank</button></div>
        <ul class="ftk-list" id="tb-list"></ul>
        <div class="ftk-empty" id="tb-empty">No fish yet. Search below, or <a href="/tools/tank-builder/#setups">start from a ready-made setup</a>.</div>
        <div class="ftk-pick"><label class="ftk-f"><span>Add a fish, shrimp or snail</span><span class="ftk-in"><input id="tb-q" type="text" role="combobox" aria-expanded="false" aria-controls="tb-opts" aria-autocomplete="list" autocomplete="off" placeholder="Search {len(F)} species"></span></label><div class="ftk-opts" id="tb-opts" role="listbox" aria-label="Species" hidden></div></div>
      </section>
      <section class="ftk-sec" id="tb-issues-sec" hidden><div class="ftk-hd"><h2>What to change</h2></div><ul class="ftk-issues" id="tb-issues"></ul></section>
      <section class="ftk-sec" id="tb-sug-sec" hidden><div class="ftk-hd"><h2>Fish that would fit in</h2></div><div id="tb-sug-none" hidden></div><div class="ftk-cards" id="tb-sug"></div></section>
    </div>
    <aside class="ftk-side" id="tb-side" style="scroll-margin-top:130px" aria-label="Tank check"><div class="ftk-light" id="tb-light" aria-live="polite"></div><div id="tb-panel"></div><div class="ftk-acts" id="tb-acts"><button type="button" class="ftk-btn" id="tb-share">Copy link to this tank</button></div></aside>
  </div>
  <section class="ftk-sec" id="setups" style="scroll-margin-top:90px"><div class="ftk-hd"><h2>Start from a ready-made setup</h2></div><div class="ftk-presets" id="tb-presets">{presets}</div></section>
  <section class="ftk-sec ftk-how"><h2 style="margin-bottom:8px">How the tank check works</h2>
    <p>The builder runs four checks each time you change something, and the light shows the worst result.</p>
    <h3>Room and waste</h3>
    <p>Every fish counts at its adult size, not the size it is in the shop. The waste figures are the same ones our <a href="/tools/fish-tank-stocking-calculator/">stocking calculator</a> uses, adjusted for your filter and plants. Each species also has a minimum tank size that no filter can change.</p>
    <h3>Who gets along</h3>
    <p>Each pair takes its rating from our <a href="/compatibility/">compatibility guides</a>, which weigh temperament, adult size, swimming level and water needs. When a pair is rated Use Caution or Not Compatible, you see the main reason and a link to the full guide.</p>
    <h3>Shared water</h3>
    <p>The green bar is the temperature and pH range that suits every fish you added. If it is narrow, one warm week or a change in your tap water can push someone out of range. Test your water with the <a href="/tools/water-parameter-checker/">water parameter checker</a> before you settle on a list.</p>
    <h3>Group size</h3>
    <p>Schooling fish kept in twos and threes hide, fade and nip. The builder adds them in the smallest group that works and tells you when a group is too small.</p>
    <h3>What it cannot tell you</h3>
    <ul><li>Whether your tank is ready. Use the <a href="/tools/aquarium-cycle-tracker/">cycle tracker</a> and wait until ammonia and nitrite read zero.</li><li>How an individual fish will behave. Keep a spare tank or divider for any pairing marked amber.</li><li>Whether the shape suits. A tall, narrow tank gives schooling and bottom-dwelling fish less room than a long one of the same volume.</li></ul>
    <p>Add fish in two or three stages a few weeks apart, so the filter can grow into the load. Then set a routine with the <a href="/tools/water-change-schedule/">water change schedule</a>.</p>
  </section>
  <section class="ftk-sec ftk-how ftk-faq"><h2 style="margin-bottom:10px">Common questions</h2>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)}</section>
  <p class="ftk-cap">Updated {UPDATED[1]} · FishCare AI editorial team · <a href="/image-credits/">Image credits</a></p>
</main>
<div class="ftk ftk-mob"><span id="tb-mob-t"></span><button type="button" class="ftk-btn sm pri" id="tb-mob-b">See check</button></div>
<div class="ftk"><div class="ftk-undo" id="tb-undo" role="status" hidden><span id="tb-undo-t"></span><button type="button" id="tb-undo-b">Undo</button></div></div>
{foot}
<script>window.FC_TANK_PRESETS={json.dumps(PRESETS, ensure_ascii=False)};</script>
{CORE}<script defer src="{scene}"></script><script defer src="{v("fc-tank-builder.js")}"></script>
</body>
</html>
'''
(R / "tools/tank-builder").mkdir(parents=True, exist_ok=True)
(R / "tools/tank-builder/index.html").write_text(page)
print("built", len(SPECIES), "species blocks and /tools/tank-builder/")
