#!/usr/bin/env python3
"""Make /tools/fish-compatibility-checker/ agree with the pair pages.

The checker has its own 20-fish rules; the 3,000+ /compatibility/<a>-and-<b>/
pages come from the rescored generator (scripts/compat_rescore.py, gape model
in compat_quant.swallow). On 2026-12-07 the two disagreed on 83 of the 153
pairs both cover (e.g. the checker called guppy + molly "not compatible" and
oscar + guppy only "caution").

This script writes, between the PAIR_VERDICTS markers in the checker page:
  PAIR_VERDICTS  {"slugA|slugB": [status, summary, url]} taken from every live
                 pair page whose two fish are both in the checker
  FISH_LEN       adult length in inches per checker fish (compat_quant sizes),
                 used by the checker's gape rule for pairs without a page
Re-run after pair pages are rescored:  python3 scripts/build_compat_checker_verdicts.py
"""
import glob
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, 'scripts')
import add_engagement_blocks as eng  # noqa: E402  (is_live, FISH list, fish_match)
import compat_quant as q  # noqa: E402

CHECKER = 'tools/fish-compatibility-checker/index.html'
STATUS = {'✅ Compatible': 'good', '⚠️ Use Caution': 'warn', '❌ Not Compatible': 'bad'}
# checker slug -> compat_quant species slug (for adult length)
LEN_SRC = {'corydoras-catfish': 'corydoras', 'oscar-fish': 'oscar', 'rainbow-fish': 'bosemans-rainbowfish'}
LEN_EXTRA = {'endler-livebearer': 1.0}  # not in compat_quant; males ~0.8 in, females ~1.2 in


def summary(page):
    m = re.search(r'<h2[^>]*>Compatibility Overview</h2>\s*(?:<[^p][^>]*>\s*)*<p[^>]*>(.*?)</p>', page, re.S)
    if not m:
        return None
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', m.group(1)))).strip()
    parts = re.split(r'(?<=[.!?])\s+', t)
    out = parts[0]
    if len(parts) > 1 and len(out) + len(parts[1]) < 230:
        out += ' ' + parts[1]
    return out


def main():
    verdicts, missing = {}, []
    for f in sorted(glob.glob('compatibility/*-and-*/index.html')):
        path = eng.url_of(f)
        a, b = path.strip('/').split('/')[1].split('-and-', 1)
        ma, mb = eng.fish_match(a), eng.fish_match(b)
        if not (ma and mb) or ma == mb or not eng.is_live(path):
            continue
        page = open(f, encoding='utf-8').read()
        m = re.search(r'Verdict</td><td[^>]*>(.*?)</td>', page, re.S)
        st = STATUS.get(html.unescape(re.sub('<[^>]+>', '', m.group(1))).strip()) if m else None
        sm = summary(page)
        if not st or not sm:
            missing.append(path)
            continue
        verdicts['|'.join(sorted((ma, mb)))] = [st, html.escape(sm, quote=False), path]
    # Pairs whose page was retired (410) keep their last verdict, without a link.
    old = re.search(r'const PAIR_VERDICTS=(\{.*?\});\n', open(CHECKER, encoding='utf-8').read())
    removed = set(open('data-pipeline/compat_removed_pairs.txt', encoding='utf-8').read().split())
    for k, v in (json.loads(old.group(1)) if old else {}).items():
        if k not in verdicts and '-and-'.join(k.split('|')) in removed:
            verdicts[k] = v[:2]
    verdicts = dict(sorted(verdicts.items()))
    lens = {}
    for name, sl in eng.FISH:
        src = LEN_SRC.get(sl, sl)
        lens[sl] = LEN_EXTRA.get(sl) or q.SPECIES[src]['size']
    block = ('// PAIR_VERDICTS:start (scripts/build_compat_checker_verdicts.py; do not edit by hand)\n'
             f'const PAIR_VERDICTS={json.dumps(verdicts, ensure_ascii=False, separators=(",", ":"))};\n'
             f'const FISH_LEN={json.dumps(lens, separators=(",", ":"))};\n'
             '// PAIR_VERDICTS:end')
    s = open(CHECKER, encoding='utf-8').read()
    if '// PAIR_VERDICTS:start' in s:
        s = re.sub(r'// PAIR_VERDICTS:start.*?// PAIR_VERDICTS:end', lambda _: block, s, flags=re.S)
    else:
        anchor = 'function overlapScore('
        i = s.find(anchor)
        i = s.rfind('\n', 0, i) + 1
        s = s[:i] + block + '\n' + s[i:]
    open(CHECKER, 'w', encoding='utf-8').write(s)
    print(f'{len(verdicts)} pair verdicts, {len(lens)} lengths; skipped {len(missing)}: {missing[:5]}')


if __name__ == '__main__':
    main()
