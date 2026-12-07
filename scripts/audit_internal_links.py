#!/usr/bin/env python3
"""Internal-link audit for fishcareai.com (static site + fish-ID pages).

Checks body links against the deployed reality:
  - targets that are noindex
  - targets that nginx 301/302s
  - targets that do not exist (404)
  - indexable pages with < 2 body inlinks (orphans)

Usage:
    python3 scripts/audit_internal_links.py [--out-dir DIR]

Writes internal-link-audit.json plus four CSV files.
"""

from __future__ import annotations

import argparse
import csv
import html as html_mod
import json
import posixpath
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

SITE_HOSTS = {"www.fishcareai.com", "fishcareai.com"}
SKIP_DIRS = {
    "tmp", "reports", "docs", "node_modules", ".git", "admin", "backlinks",
    "data-pipeline", "scripts", "sitemaps", "assets", ".github", ".claude",
    ".vscode", ".workbuddy",
}
ASSET_EXT = {
    ".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".svg", ".ico",
    ".css", ".js", ".mjs", ".json", ".xml", ".txt", ".pdf", ".zip",
    ".mp4", ".webm", ".woff", ".woff2", ".ttf", ".eot", ".map",
}
APP_ROUTE_RE = re.compile(r"^/(species(/[^/]+)?|fish-health(/fish/[^/]+|/[^/]+)?)/?$")
ROOT_VERIFY_RE = re.compile(r"^(yandex|google)[_-][^/]*\.html$", re.I)
# Utility pages that are noindex on purpose but must stay linked: app stores
# require the account-deletion page to be reachable from privacy and support.
NOINDEX_LINK_OK = {"/delete-account/"}
HUB_PATHS = {
    "/", "/species", "/species/", "/guides/", "/compatibility/",
    "/fish-health/", "/tools/", "/calculators/", "/identify/",
    "/tank-sizes/", "/tanks/", "/wiki/",
}

MAIN_RE = re.compile(r"<main\b[^>]*>(.*?)</main\s*>", re.S | re.I)
BODY_RE = re.compile(r"<body\b[^>]*>(.*?)</body\s*>", re.S | re.I)
SCRIPT_RE = re.compile(r"<(script|style|template|noscript)\b[^>]*>.*?</\1\s*>", re.S | re.I)
CHROME_RE = re.compile(r"<(nav|footer|header|aside)\b[^>]*>.*?</\1\s*>", re.S | re.I)
A_RE = re.compile(r"<a\b([^>]*)>(.*?)</a\s*>", re.S | re.I)
TAG_RE = re.compile(r"<[^>]+>")
META_RE = re.compile(r"<meta\b[^>]*>", re.I)
LINK_RE = re.compile(r"<link\b[^>]*>", re.I)
ATTR_RE = re.compile(
    r"""([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>]+))"""
)
LOC_RE = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>", re.I)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def parse_attrs(tag: str) -> dict:
    out = {}
    for m in ATTR_RE.finditer(tag):
        val = m.group(2)
        if val is None:
            val = m.group(3)
        if val is None:
            val = m.group(4)
        out[m.group(1).lower()] = val or ""
    return out


def normalize_path(path: str) -> str:
    if not path:
        return "/"
    if not path.startswith("/"):
        path = "/" + path
    had_slash = path.endswith("/")
    path = re.sub(r"/{2,}", "/", path)
    norm = posixpath.normpath(path)
    if norm == ".":
        norm = "/"
    if had_slash and norm != "/" and not norm.endswith("/"):
        norm += "/"
    return norm


def path_variants(url: str):
    yield url
    bare = url.rstrip("/") or "/"
    if url.endswith("/") and url != "/":
        yield bare
        yield url + "index.html"
    else:
        yield url + "/"
        if bare != "/":
            yield bare + ".html"
            yield bare + "/index.html"


def clean_text(raw: str) -> str:
    text = TAG_RE.sub(" ", raw)
    return re.sub(r"\s+", " ", html_mod.unescape(text)).strip()


def is_asset(path: str) -> bool:
    if path.startswith(("/assets/", "/_next/", "/api/")):
        return True
    return posixpath.splitext(path.rstrip("/"))[1].lower() in ASSET_EXT


def extract_links(content: str) -> list:
    out = []
    for m in A_RE.finditer(content):
        attrs = parse_attrs(m.group(1))
        href = attrs.get("href", "").strip()
        if href:
            out.append({"href": href, "text": clean_text(m.group(2))[:160]})
    return out


def parse_page(path: Path, url: str) -> dict:
    raw = read_text(path)
    canonical = ""
    for m in LINK_RE.finditer(raw):
        a = parse_attrs(m.group(0))
        if "canonical" in a.get("rel", "").lower():
            canonical = a.get("href", "")
            break
    robots = ""
    for m in META_RE.finditer(raw):
        a = parse_attrs(m.group(0))
        if a.get("name", "").lower() == "robots":
            robots = a.get("content", "")
            break

    main_m = MAIN_RE.search(raw)
    content = main_m.group(1) if main_m else ""
    if not content:
        body_m = BODY_RE.search(raw)
        content = body_m.group(1) if body_m else raw
    content = SCRIPT_RE.sub(" ", content)
    body = CHROME_RE.sub(" ", content)

    return {
        "file": str(path),
        "url": url,
        "canonical": canonical,
        "noindex": "noindex" in robots.lower(),
        "links": extract_links(body),
    }


def iter_html(root: Path):
    for path in sorted(root.rglob("*.html")):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        if len(rel.parts) == 1 and ROOT_VERIFY_RE.match(rel.name):
            continue
        yield path, rel


def file_to_url(rel: Path) -> str:
    rel_s = rel.as_posix()
    if rel_s == "index.html":
        return "/"
    if rel_s.endswith("/index.html"):
        rel_s = rel_s[: -len("index.html")]
    return "/" + rel_s


def parse_nginx(conf: Path):
    text = read_text(conf)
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


def redirect_for(path: str, exact: dict, regexes: list):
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


def collect_pages(site_root: Path, identify_root: Path):
    pages = []
    for path, rel in iter_html(site_root):
        if rel.parts and rel.parts[0] in SKIP_DIRS:
            continue
        page = parse_page(path, file_to_url(rel))
        page["disk_url"] = page["url"]
        if page["canonical"]:
            cp = urlsplit(page["canonical"]).path
            if cp:
                page["url"] = normalize_path(unquote(cp))
        pages.append(page)

    if identify_root.exists():
        for path, rel in iter_html(identify_root):
            if rel.name == "index.html" and len(rel.parts) == 1:
                fallback = "/identify/"
            else:
                fallback = "/identify/" + rel.as_posix()
                if fallback.endswith("/index.html"):
                    fallback = fallback[: -len("index.html")]
                elif fallback.endswith(".html"):
                    fallback = fallback[: -len(".html")]
            page = parse_page(path, fallback)
            page["disk_url"] = page["url"]
            if page["canonical"]:
                cp = urlsplit(page["canonical"]).path
                if cp:
                    page["url"] = normalize_path(unquote(cp))
            pages.append(page)
    return pages


def audit(site_root: Path, identify_root: Path, assume_identify: bool = False):
    pages = collect_pages(site_root, identify_root)
    exact, regexes = parse_nginx(site_root / "nginx.conf")

    url_index = {}
    for page in pages:
        for key in path_variants(page["disk_url"]):
            url_index.setdefault(key, page)
    for page in pages:
        if redirect_for(page["disk_url"], exact, regexes):
            continue
        if page["url"] != page["disk_url"] and APP_ROUTE_RE.match(page["url"]):
            continue
        for key in path_variants(page["url"]):
            url_index.setdefault(key, page)

    rows = {"noindex": [], "redirect": [], "404": []}
    inlinks = defaultdict(set)

    for page in pages:
        for link in page["links"]:
            href = link["href"]
            if href.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
                continue
            parts = urlsplit(urljoin("https://www.fishcareai.com" + page["disk_url"], href))
            if parts.scheme not in ("http", "https") or parts.netloc not in SITE_HOSTS:
                continue
            target = normalize_path(unquote(parts.path or "/"))
            if target == page["url"] or is_asset(target):
                continue

            redir = redirect_for(target, exact, regexes)
            tpage = url_index.get(target)
            if redir:
                kind, detail = "redirect", redir
            elif tpage is not None and tpage["noindex"] and tpage["url"] not in NOINDEX_LINK_OK:
                kind, detail = "noindex", tpage["url"]
            elif tpage is not None:
                kind, detail = "ok", tpage["url"]
            elif APP_ROUTE_RE.match(target):
                kind, detail = "ok", target
            elif assume_identify and target.startswith("/identify/"):
                # CI checks out the website repo only; the fish-ID pages live
                # in a separate repo, so treat their paths as valid there.
                kind, detail = "ok", target
            else:
                kind, detail = "404", target

            if kind in rows:
                rows[kind].append({
                    "source": page["url"],
                    "source_file": page["file"],
                    "target": target,
                    "anchor": link["text"],
                    "resolved": detail,
                })
            if kind in ("ok", "noindex") and tpage is not None:
                inlinks[tpage["url"]].add(page["url"])

    orphans = []
    for page in pages:
        if page["noindex"] or page["url"] in HUB_PATHS:
            continue
        if redirect_for(page["disk_url"], exact, regexes):
            continue
        if len(inlinks.get(page["url"], ())) < 2:
            orphans.append({"url": page["url"], "inlinks": len(inlinks.get(page["url"], ())),
                            "file": page["file"]})

    return {"pages": pages, "rows": rows, "orphans": orphans}


def write_csv(path: Path, rows: list):
    fields = ["source", "source_file", "target", "anchor", "resolved"]
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main(argv=None):
    here = Path(__file__).resolve()
    site_root = here.parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-root", default=str(site_root))
    parser.add_argument("--identify-root",
                        default=str(site_root.parent / "fish-identification-project" / "public"))
    parser.add_argument("--out-dir", default=str(site_root / "reports" / "internal-link-audit"))
    parser.add_argument("--strict", action="store_true",
                        help="exit 1 when noindex/redirect/404 links are found")
    parser.add_argument("--assume-identify", action="store_true",
                        help="treat /identify/* as valid when that repo is not checked out")
    args = parser.parse_args(argv)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    result = audit(Path(args.site_root), Path(args.identify_root), args.assume_identify)
    rows = result["rows"]

    counts = {
        "pages": len(result["pages"]),
        "noindex_links": len(rows["noindex"]),
        "redirect_links": len(rows["redirect"]),
        "broken_links": len(rows["404"]),
        "orphans": len(result["orphans"]),
    }
    payload = {"counts": counts, **rows, "orphans": result["orphans"]}
    (out / "internal-link-audit.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    write_csv(out / "noindex-links.csv", rows["noindex"])
    write_csv(out / "redirect-links.csv", rows["redirect"])
    write_csv(out / "broken-links.csv", rows["404"])
    (out / "orphan-pages.csv").write_text(
        "url,inlinks,file\n" + "\n".join(
            "{},{},{}".format(o["url"], o["inlinks"], o["file"]) for o in result["orphans"]),
        encoding="utf-8")

    print(json.dumps(counts, indent=2))
    print("out:", out)
    if args.strict and (counts["noindex_links"] or counts["redirect_links"] or counts["broken_links"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
