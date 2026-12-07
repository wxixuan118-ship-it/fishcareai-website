"""Apply the Dec 2026 goldfish page expansions (v1-v4) on top of the 2026-12-05
remote edits, leaving out sections and FAQs that duplicate what that pass added.

Run from a checkout of current main. Idempotent.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import expand_thin_goldfish_pages as v1  # noqa: E402
import expand_thin_goldfish_pages_v2 as v2  # noqa: E402
import expand_thin_goldfish_pages_v3 as v3  # noqa: E402
import expand_thin_goldfish_pages_v4 as v4  # noqa: E402

T = 'guides/telescope-goldfish-care/'
# Covered by the 2026-12-05 sections (#examples, #plan-2, #storage-2, #setup, #eye-injury-2, #new-fish, #new-fish-2)
DROP_SECTIONS = {
    T + 'tank-size': {'planning-table'},
    T + 'feeding': {'holidays'},
    T + 'swim-bladder': {'supportive-care'},
    T + 'diseases': {'quarantine-setup'},
    T + 'not-eating': {'new-fish', 'temperature'},
}
DROP_FAQ = {
    'Do baby telescope goldfish have protruding eyes?',
    'How long can a telescope goldfish go without food on holiday?',
    'Should I feed my telescope goldfish less in winter?',
    'Why is my telescope goldfish eating less in winter?',
}
# Remove the cooler-water subsection from the feeding life-stage section (covered by #storage-2)
STRIP = [re.compile(r'<h3>Cooler water</h3><p>.*?</p>', re.S)]


def filtered(rel, cfg):
    secs = []
    for sid, h, body in cfg['sections']:
        if sid in DROP_SECTIONS.get(rel, ()):
            continue
        for rx in STRIP:
            body = rx.sub('', body)
        secs.append((sid, h, body))
    return dict(cfg, sections=secs, faq=[f for f in cfg['faq'] if f[0] not in DROP_FAQ])


def add_faq_only(rel, faq):
    import html, json
    f = v1.R / rel / 'index.html'
    t = f.read_text()
    if not faq or f'<summary>{html.escape(faq[0][0])}</summary>' in t:
        return 'skip (faq present)'
    details = ''.join(f'<details open><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)
    t = t.replace('</section><section id="sources">', details + '</section><section id="sources">', 1)
    m = re.search(r'<script type="application/ld\+json">(\{[^<]*"FAQPage"[^<]*\})</script>', t)
    schema = json.loads(m.group(1))
    schema['mainEntity'] += [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]
    t = t[:m.start(1)] + json.dumps(schema) + t[m.end(1):]
    f.write_text(t)
    return 'faq added'


if __name__ == '__main__':
    by_file = {}
    for mod in (v1, v2, v3, v4):
        for rel, cfg in mod.PAGES.items():
            cfg = filtered(rel, cfg)
            if not cfg['sections']:
                print(mod.__name__, rel, add_faq_only(rel, cfg['faq']))
                by_file.setdefault(cfg['json'], []).append(cfg)
                continue
            print(mod.__name__, rel, v1.patch_html(rel, cfg))
            by_file.setdefault(cfg['json'], []).append(cfg)
    for rel in v2.PAGES:
        v2.bump_css(rel)
    v1.patch_json(by_file)
    v1.patch_sitemap(v1.PAGES)
    sm = v1.R / 'sitemaps/guides.xml'
    t = sm.read_text()
    loc = 'https://www.fishcareai.com/guides/goldfish-care/tank-mate-groups/'
    if loc not in t:
        anchor = '<loc>https://www.fishcareai.com/guides/goldfish-care/water-parameters/</loc>'
        i = t.index('</url>', t.index(anchor)) + len('</url>')
        t = t[:i] + f'\n  <url>\n    <loc>{loc}</loc>\n    <lastmod>{v1.NEW_DATE}</lastmod>\n  </url>' + t[i:]
        sm.write_text(t)
