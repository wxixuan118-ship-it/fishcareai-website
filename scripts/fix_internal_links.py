#!/usr/bin/env python3
"""Rewrite internal links that point at 301s, noindex pages or 404s.

One-shot migration helper for the P0 internal-link cleanup. Run with --dry-run
first; it only touches <a href> values outside <script>/<style> blocks.

Usage:
    python3 scripts/fix_internal_links.py --dry-run
    python3 scripts/fix_internal_links.py
"""

from __future__ import annotations

import argparse
import html as html_mod
import posixpath
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE_HOSTS = {"www.fishcareai.com", "fishcareai.com"}
SKIP_DIRS = {
    "tmp", "reports", "docs", "node_modules", ".git", "admin", "backlinks",
    "data-pipeline", "scripts", "sitemaps", "assets", ".github", ".claude",
    ".vscode", ".workbuddy",
}

REWRITE = {
    # angelfish cluster subpages are noindex; point at the live pillar instead
    "/guides/angelfish-temperature/": "/guides/angelfish-care/",
    "/guides/are-angelfish-aggressive/": "/guides/angelfish-care/",
    "/guides/angelfish-plants/": "/guides/angelfish-care/",
    "/guides/angelfish-eggs-hatching/": "/guides/angelfish-care/",
    "/guides/angelfish-eggs-fertilized/": "/guides/angelfish-care/",
    "/guides/angelfish-different-types/": "/guides/angelfish-care/",
    "/guides/male-vs-female-angelfish/": "/guides/angelfish-care/",
    "/guides/angelfish-in-55-gallon-tank/": "/tank-sizes/55-gallon-fish-tank/",
    # shrimp / snail guides are noindex; use the live hub or the algae-eater guide
    "/guides/cherry-shrimp-care-guide/": "/compatibility/cherry-shrimp/",
    "/guides/amano-shrimp-care-guide/": "/guides/algae-eater-fish/",
    "/guides/nerite-snail-care-guide/": "/compatibility/nerite-snail/",
    "/guides/mystery-snail-care-guide/": "/compatibility/mystery-snail/",
    # noindex wiki stubs -> closest live page
    "/wiki/amano-shrimp/": "/guides/algae-eater-fish/",
    "/wiki/cherry-shrimp/": "/compatibility/cherry-shrimp/",
    "/wiki/nerite-snail/": "/compatibility/nerite-snail/",
    "/wiki/mystery-snail/": "/compatibility/mystery-snail/",
    "/wiki/seiryu-stone/": "/aquascaping/hardscape/",
    "/wiki/blue-green-algae/": "/guides/how-to-get-rid-of-algae-in-fish-tank/",
    # broken wiki -> guide links (404s)
    "/guides/angelfish-fish-care/": "/guides/angelfish-care/",
    "/guides/clownfish-fish-care/": "/guides/clownfish-care-guide/",
    "/guides/corydoras-fish-care/": "/guides/corydoras-care-guide/",
    "/guides/goldfish-fish-care/": "/guides/goldfish-care/",
    "/guides/neon-tetra-fish-care/": "/species/neon-tetra",
    "/guides/platy-fish-care/": "/species/platy",
    "/guides/swordtail-fish-care/": "/guides/swordtail-fish-care-and-breeding/",
    "/guides/zebra-fish-care/": "/guides/zebra-danio-fish-care/",
}

UNLINK = {
    "/wiki/ghost-shrimp/",
    "/wiki/african-dwarf-frog/",
    "/wiki/live-rock/",
}

SCRIPT_RE = re.compile(r"<(script|style|template|noscript)\b[^>]*>.*?</\1\s*>", re.S | re.I)
A_RE = re.compile(r"<a\b[^>]*>.*?</a\s*>", re.S | re.I)
HREF_RE = re.compile(r"""href\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>]+))""", re.I)


def normalize_path(path: str) -> str:
    if not path:
        return "/"
    if not path.startswith("/"):
        path = "/" + path
    trailing = path.endswith("/")
    norm = posixpath.normpath(re.sub(r"/{2,}", "/", path))
    if norm == ".":
        norm = "/"
    if trailing and norm != "/" and not norm.endswith("/"):
        norm += "/"
    return norm


def load_nginx(conf: Path):
    text = conf.read_text(encoding="utf-8", errors="ignore")
    exact, regexes = {}, []
    pattern = re.compile(r"location\s+(=|\^~|~\*?)?\s*([^\s{]+)\s*\{([^{}]*)\}", re.S)
    for m in pattern.finditer(text):
        mod, loc, body = m.group(1) or "", m.group(2), m.group(3)
        ret = re.search(r"return\s+(30[12])\s+([^;]+);", body)
        if not ret:
            continue
        target = ret.group(2).strip().strip('"').strip("'").split("#")[0]
        target = re.sub(r"\$(?:is_args|args|uri)\b", "", target)
        if mod == "=":
            exact[loc] = target
        elif mod in ("~", "~*"):
            try:
                regexes.append((re.compile(loc, re.I if mod == "~*" else 0), target))
            except re.error:
                pass
    return exact, regexes


def redirect_for(path, exact, regexes):
    if path in exact:
        return normalize_path(exact[path])
    for rx, target in regexes:
        m = rx.match(path)
        if not m:
            continue
        if "$" in target:
            def repl(mm):
                try:
                    return m.group(int(mm.group(1))) or ""
                except IndexError:
                    return ""
            target = re.sub(r"\$([0-9])", repl, target)
        return normalize_path(target)
    return None


def final_target(path, exact, regexes, seen=None):
    seen = seen or set()
    for _ in range(6):
        if path in seen:
            return path
        seen.add(path)
        nxt = redirect_for(path, exact, regexes)
        if not nxt or nxt == path:
            return path
        path = nxt
    return path


def variant_lookup(path, mapping):
    if path in mapping:
        return mapping[path]
    alt = path[:-1] if path.endswith("/") else path + "/"
    return mapping.get(alt)


def rewrite_document(doc, page_url, exact, regexes, stats, samples):
    def process(seg):
        def repl_anchor(m):
            anchor = m.group(0)
            hm = HREF_RE.search(anchor)
            if not hm:
                return anchor
            raw = hm.group(1) if hm.group(1) is not None else hm.group(2) if hm.group(2) is not None else hm.group(3)
            if not raw or raw.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                return anchor
            parts = urlsplit(raw)
            if parts.scheme and parts.scheme not in ("http", "https"):
                return anchor
            if parts.netloc and parts.netloc not in SITE_HOSTS:
                return anchor
            target = unquote(parts.path or "")
            if not target:
                return anchor
            target = normalize_path(target)

            new = variant_lookup(target, REWRITE)
            rule = "noindex-map"
            if new is None and target in UNLINK:
                new, rule = "", "unlink"
                stats[(rule, target)] += 1
            if new is None:
                final = final_target(target, exact, regexes)
                if final != target:
                    new, rule = final, "nginx-301"
            if new is None:
                return anchor

            if new == "" or new == page_url:
                stats[(rule + "|self" if new else rule, target)] += 1
                if len(samples) < 25:
                    samples.append(("UNLINK", page_url, target, ""))
                return m.group(0)[m.group(0).find(">") + 1:].rsplit("</a", 1)[0]

            suffix = ""
            if parts.query:
                suffix += "?" + parts.query
            if parts.fragment:
                suffix += "#" + parts.fragment
            value = ("https://www.fishcareai.com" + new if parts.scheme else new) + suffix
            stats[(rule, target)] += 1
            if len(samples) < 25:
                samples.append(("REWRITE", page_url, target, new))
            href = hm.group(0)
            cut = hm.start()
            return (anchor[:cut] + href[:hm.start(1) - cut] + value
                    + href[hm.end(1) - cut:] + anchor[hm.end():])

        return A_RE.sub(repl_anchor, seg)

    out, pos = [], 0
    for m in SCRIPT_RE.finditer(doc):
        out.append(process(doc[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(process(doc[pos:]))
    return "".join(out)


def main(argv=None):
    here = Path(__file__).resolve()
    site_root = here.parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-root", default=str(site_root))
    parser.add_argument("--identify-root",
                        default=str(site_root.parent / "fish-identification-project" / "public"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    root = Path(args.site_root)
    exact, regexes = load_nginx(root / "nginx.conf")

    stats = Counter()
    samples = []
    changed_files = 0

    def process_file(path, page_url):
        nonlocal changed_files
        doc = path.read_text(encoding="utf-8", errors="ignore")
        if "href" not in doc:
            return
        new_doc = rewrite_document(doc, page_url, exact, regexes, stats, samples)
        if new_doc != doc:
            changed_files += 1
            if not args.dry_run:
                path.write_text(new_doc, encoding="utf-8")

    for path in sorted(root.rglob("*.html")):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        process_file(path, normalize_path("/" + rel.as_posix().replace("index.html", "")))

    identify_root = Path(args.identify_root)
    if identify_root.exists():
        for path in sorted(identify_root.rglob("*.html")):
            rel = path.relative_to(identify_root)
            if rel.name == "index.html" and len(rel.parts) == 1:
                page_url = "/identify/"
            else:
                page_url = "/identify/" + rel.as_posix()
                if page_url.endswith("/index.html"):
                    page_url = page_url[: -len("index.html")]
                elif page_url.endswith(".html"):
                    page_url = page_url[: -len(".html")]
            process_file(path, normalize_path(page_url))

    print("files changed:", changed_files)
    for (rule, target), count in stats.most_common(40):
        print(f"  {count:4d}  {rule:18s} {target}")
    print("samples:")
    for kind, page, old, new in samples[:15]:
        print(f"  {kind} {page} : {old} -> {new or '(unlink)'}")
    if args.dry_run:
        print("dry run: nothing written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
