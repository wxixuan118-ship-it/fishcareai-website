#!/usr/bin/env python3
"""Page registry + sitemap builder for www.fishcareai.com (static site).

One source of truth for every HTML page this repo serves:

    python3 scripts/seo_registry.py            # rebuild registry + sitemaps, print report
    python3 scripts/seo_registry.py --check    # rebuild nothing; exit 1 if the
                                               # committed sitemaps are stale or
                                               # an indexable page fails a check

What it does
  1. Walks every *.html file that the Docker image ships (honours .dockerignore).
  2. Resolves each file's public URL through nginx.conf the way nginx does
     (exact `=` match, longest prefix / `^~`, then regex locations in order), so
     redirected (301/308), gone (410), app-proxied and noindex URLs are known.
  3. Reads the on-page SEO fields (canonical, robots, title, description, H1,
     og, lang, hreflang, JSON-LD types).
  4. Marks a page indexable only if it is served 200, its canonical is itself,
     and nothing says noindex.
  5. Writes scripts/data/seo-registry.json and regenerates the sitemaps this
     repo owns from the indexable pages. lastmod is the date the page's bytes
     last changed: it is kept while the content hash is unchanged and set to
     today when the page changes.

URLs are never invented or rewritten here: a page's URL is whatever nginx
serves today (trailing slash for static pages, none for the species app).
The rules are recorded in URL_RULES so new pages and future locales follow them.

/species/* and /fish-health/* are owned by the species app (Next.js), which
publishes its own sitemaps; /identify/* by the fish-identification app. Static
pages served under those paths are left to the app sitemap when it already
lists them.
"""
from __future__ import annotations

import argparse
import datetime as dt
import fnmatch
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.fishcareai.com"
REGISTRY = ROOT / "scripts" / "data" / "seo-registry.json"
SITEMAP_DIR = ROOT / "sitemaps"
INDEX = ROOT / "sitemap.xml"
I18N = ROOT / "scripts" / "data" / "i18n.json"
TODAY = dt.date.today().isoformat()

# How URLs are formed, per owner. Do not change existing URLs: these rules
# describe what is live and indexed in GSC. Future locales add a /{locale}
# prefix in front of the same path (English stays unprefixed = x-default).
URL_RULES = {
    "static": "Directory pages end in '/': /guides/x/, /compatibility/a-and-b/, /calculators/x/",
    "species-app": "No trailing slash: /species/x, /fish-health/x, /fish-health/fish/x (x/ 308s to x)",
    "identify-app": "Index has a slash (/identify/); children have none (/identify/x)",
    "i18n": {
        "config": "scripts/data/i18n.json (locales, URL prefixes, translation groups); see docs/i18n.md",
        "pattern": "/{locale}{path} for every non-default locale; the English URL is unprefixed and is x-default",
        "hreflang": "written by scripts/i18n_hreflang.py only for pages with a translation; none for single-language pages",
    },
}


def i18n_config() -> tuple[str, dict]:
    if I18N.exists():
        cfg = json.loads(I18N.read_text())
        return cfg["default_locale"], cfg["locales"]
    return "en", {"en": {"prefix": ""}}


DEFAULT_LOCALE, LOCALES = i18n_config()


def locale_of(path: str) -> str:
    for code, loc in LOCALES.items():
        pre = loc.get("prefix") or ""
        if pre and (path == f"/{pre}/" or path.startswith(f"/{pre}/")):
            return code
    return DEFAULT_LOCALE

# Child sitemaps this repo generates, in index order. A page goes to the first
# group whose pattern matches its URL path.
GROUPS = [
    ("guides", ["/guides/*"]),
    ("wiki", ["/wiki/*"]),
    ("compatibility", ["/compatibility/*"]),
    ("static", ["*"]),
]
CHUNK = 2000  # URLs per compatibility sitemap file

# Sitemaps owned by other apps; listed in the index untouched.
EXTERNAL_SITEMAPS = [
    f"{SITE}/sitemaps/identify.xml",   # maintained by hand for /identify/*
    f"{SITE}/species/sitemap.xml",     # species app
    f"{SITE}/fish-health/sitemap.xml", # species app
]
APP_PREFIXES = ("/species", "/fish-health")

# Files that are never pages.
SKIP_FILES = {
    "404.html", "offline.html", "__forms.html", "FishCare.html",
    "yandex_145192e7123377f7.html",
}


# ── nginx ───────────────────────────────────────────────────────────────────

class Loc:
    __slots__ = ("mod", "pat", "rx", "body")

    def __init__(self, mod: str, pat: str, body: str):
        self.mod, self.pat, self.body = mod, pat, body
        self.rx = re.compile(pat, re.I if mod == "~*" else 0) if mod in ("~", "~*") else None

    @property
    def action(self) -> tuple[str, str]:
        m = re.search(r"\breturn\s+(\d{3})(?:\s+([^;]+))?;", self.body)
        if m:
            return m.group(1), (m.group(2) or "").strip()
        if "proxy_pass" in self.body:
            return "proxy", re.search(r"proxy_pass\s+([^;]+);", self.body).group(1)
        if re.search(r'X-Robots-Tag\s+"[^"]*noindex', self.body):
            return "noindex-header", ""
        return "serve", ""


def parse_nginx(text: str) -> list[Loc]:
    text = re.sub(r"#[^\n]*", "", text)
    locs, i = [], 0
    pat = re.compile(r"\blocation\s+(=|\^~|~\*|~)?\s*(\S+)\s*\{")
    while True:
        m = pat.search(text, i)
        if not m:
            break
        depth, j = 1, m.end()
        while depth and j < len(text):
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
        locs.append(Loc(m.group(1) or "", m.group(2).strip('"'), text[m.end():j - 1]))
        i = m.end()  # nested locations are scanned too
    return locs


def match(locs: list[Loc], uri: str) -> Loc | None:
    for l in locs:
        if l.mod == "=" and l.pat == uri:
            return l
    best = None
    for l in locs:
        if l.mod in ("", "^~") and uri.startswith(l.pat):
            if best is None or len(l.pat) > len(best.pat):
                best = l
    if best is not None and best.mod == "^~":
        return best
    for l in locs:
        if l.rx is not None and l.rx.search(uri):
            return l
    return best


# ── pages ───────────────────────────────────────────────────────────────────

def dockerignored(rel: str, patterns: list[str]) -> bool:
    for p in patterns:
        p = p.rstrip("/")
        if fnmatch.fnmatch(rel, p) or rel.startswith(p + "/") or fnmatch.fnmatch(os.path.basename(rel), p):
            return True
    return False


def file_url(rel: str) -> str:
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel[: -len(".html")]


def first(rx: str, s: str) -> str:
    m = re.search(rx, s, re.I | re.S)
    return html.unescape(m.group(1).strip()) if m else ""


def meta(attr: str, name: str, s: str) -> str:
    for tag in re.findall(r"<meta\b[^>]*>", s, re.I):
        if re.search(rf'{attr}\s*=\s*["\']{re.escape(name)}["\']', tag, re.I):
            return html.unescape(first(r'content\s*=\s*["\']([^"\']*)', tag))
    return ""


def read_page(text: str) -> dict:
    head_end = text.lower().find("</head>")
    head = text[: head_end if head_end > 0 else 20000]
    visible = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<template\b.*?</template>", "", text, flags=re.S | re.I)
    canon = ""
    for tag in re.findall(r"<link\b[^>]*>", head, re.I):
        if re.search(r'rel\s*=\s*["\']canonical["\']', tag, re.I):
            canon = first(r'href\s*=\s*["\']([^"\']+)', tag)
            break
    alternates = []
    for tag in re.findall(r"<link\b[^>]*>", head, re.I):
        if re.search(r'rel\s*=\s*["\']alternate["\']', tag, re.I) and "hreflang" in tag.lower():
            alternates.append([first(r'hreflang\s*=\s*["\']([^"\']+)', tag),
                               first(r'href\s*=\s*["\']([^"\']+)', tag)])
    alternates.sort()
    hreflang = sorted({a[0] for a in alternates})
    types: set[str] = set()
    for block in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', text, re.S | re.I):
        types.update(re.findall(r'"@type"\s*:\s*"([^"]+)"', block))
    return {
        "title": first(r"<title[^>]*>(.*?)</title>", head),
        "description": meta("name", "description", head),
        "canonical": canon,
        "robots": meta("name", "robots", head).lower(),
        "lang": first(r"<html\b[^>]*\blang\s*=\s*[\"']([^\"']+)", text[:3000]),
        "hreflang": hreflang,
        "alternates": alternates,
        "h1": len(re.findall(r"<h1[\s>]", visible, re.I)),
        "og": bool(meta("property", "og:title", head)),
        "schema": sorted(types),
        "modified": meta("property", "article:modified_time", head)[:10]
        or first(r'"dateModified"\s*:\s*"(\d{4}-\d\d-\d\d)', text),
    }


def content_hash(text: str, info: dict) -> str:
    """Hash what a reader or crawler sees, so asset-version bumps (?v=), script
    changes and attribute tweaks don't move every page's lastmod."""
    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", " ", text, flags=re.S | re.I)
    body = html.unescape(re.sub(r"<[^>]+>", " ", body))
    key = "\n".join([info["title"], info["description"], info["canonical"], info["robots"],
                     " ".join(body.split())])
    return hashlib.sha256(key.encode()).hexdigest()[:16]


def owner(path: str) -> str:
    if path == "/species" or path.startswith(("/species/", "/fish-health")):
        return "species-app"
    if path.startswith("/identify"):
        return "identify-app"
    return "static"


def git_dates() -> dict[str, str]:
    """Last commit date per file, used once to seed lastmod when no registry exists."""
    try:
        out = subprocess.run(["git", "log", "--format=@%cs", "--name-only", "--no-renames", "--", "*.html"],
                             cwd=ROOT, capture_output=True, text=True, timeout=600).stdout
    except Exception:
        return {}
    dates: dict[str, str] = {}
    day = ""
    for line in out.splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line and line not in dates:
            dates[line] = day
    return dates


def build(prev: dict[str, dict], app_urls: set[str] | None) -> list[dict]:
    locs = parse_nginx((ROOT / "nginx.conf").read_text())
    ignore = [l.strip() for l in (ROOT / ".dockerignore").read_text().splitlines()
              if l.strip() and not l.startswith("#")] if (ROOT / ".dockerignore").exists() else []
    # Files served at a different URL through an exact `location = /x { try_files /x/index.html }`.
    aliases: dict[str, str] = {}
    for l in locs:
        m = re.search(r"try_files\s+(/\S+\.html)\s", l.body) if l.mod == "=" else None
        if m:
            aliases[m.group(1).lstrip("/")] = l.pat
    seed = {} if prev else git_dates()
    pages = []
    for dirpath, dirs, files in os.walk(ROOT):
        rd = os.path.relpath(dirpath, ROOT)
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d != "node_modules"
                         and not dockerignored(os.path.normpath(os.path.join(rd, d)), ignore))
        for f in sorted(files):
            if not f.endswith(".html"):
                continue
            rel = os.path.normpath(os.path.join(rd, f))
            if rel in SKIP_FILES or dockerignored(rel, ignore):
                continue
            raw = (ROOT / rel).read_bytes()
            text = raw.decode("utf-8", "replace")
            path = aliases.get(rel) or file_url(rel)
            info = read_page(text)
            loc = match(locs, path)
            act, arg = loc.action if loc else ("serve", "")
            status, reason = "served", ""
            if act in ("301", "302", "307", "308"):
                status, reason = "redirect", f"{act} → {arg.replace('$is_args$args', '')}"
            elif act == "410":
                status, reason = "gone", "410"
            elif act == "404":
                status, reason = "gone", "404"
            elif act == "proxy":
                status, reason = "app", "proxied to app; file not served"
            url = SITE + path
            if status == "served":
                if act == "noindex-header":
                    reason = "X-Robots-Tag noindex"
                elif "noindex" in info["robots"]:
                    reason = "meta robots noindex"
                elif not info["canonical"]:
                    reason = "no canonical"
                elif info["canonical"] != url:
                    reason = f"canonical → {info['canonical']}"
            indexable = status == "served" and not reason
            h = content_hash(text, info)
            old = prev.get(url)
            if old and old.get("hash") == h and old.get("lastmod"):
                lastmod = old["lastmod"]
            elif old and old.get("hash"):
                lastmod = TODAY  # content changed since the last registry run
            else:
                lastmod = old.get("lastmod") if old else None
                lastmod = lastmod or seed.get(rel) or info["modified"] or TODAY
            listed_by_app = app_urls is not None and owner(path) != "static" and url in app_urls
            pages.append({
                "url": url,
                "file": rel,
                "owner": owner(path),
                "section": path.strip("/").split("/")[0] or "home",
                "locale": locale_of(path),
                "status": status,
                "indexable": indexable,
                "reason": reason,
                "sitemap": None if not indexable or listed_by_app else group_of(path),
                "app_listed": listed_by_app,
                "lastmod": lastmod,
                "hash": h,
                **{k: info[k] for k in ("title", "description", "canonical", "robots", "lang",
                                        "hreflang", "alternates", "h1", "og", "schema")},
            })
    pages.sort(key=lambda p: p["url"])
    return pages


def group_of(path: str) -> str:
    for name, pats in GROUPS:
        if any(fnmatch.fnmatch(path, p) for p in pats):
            return name
    return "static"


# ── sitemaps ────────────────────────────────────────────────────────────────

def urlset(entries: list[dict]) -> str:
    multi = any(p.get("alternates") for p in entries)
    ns = ' xmlns:xhtml="http://www.w3.org/1999/xhtml"' if multi else ""
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"{ns}>']
    for p in entries:
        alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{html.escape(c)}" href="{html.escape(h)}"/>'
                      for c, h in p.get("alternates") or [])
        out.append(f"  <url>\n    <loc>{html.escape(p['url'])}</loc>\n    <lastmod>{p['lastmod']}</lastmod>{alt}\n  </url>")
    out.append("</urlset>\n")
    return "\n".join(out)


def sitemap_files(pages: list[dict]) -> dict[str, str]:
    files: dict[str, str] = {}
    byg: dict[str, list[dict]] = {}
    for p in pages:
        if p["sitemap"]:
            byg.setdefault(p["sitemap"], []).append(p)
    index = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    order = ["static", "guides", "wiki", "compatibility"]
    for g in order:
        rows = byg.get(g, [])
        chunks = [rows[i:i + CHUNK] for i in range(0, len(rows), CHUNK)] if g == "compatibility" else [rows]
        for n, chunk in enumerate(chunks, 1):
            if not chunk:
                continue
            name = f"{g}-{n}.xml" if g == "compatibility" else f"{g}.xml"
            files[f"sitemaps/{name}"] = urlset(chunk)
            last = max(p["lastmod"] for p in chunk)
            index.append(f"  <sitemap>\n    <loc>{SITE}/sitemaps/{name}</loc>\n    <lastmod>{last}</lastmod>\n  </sitemap>")
    for ext in EXTERNAL_SITEMAPS:
        index.append(f"  <sitemap>\n    <loc>{ext}</loc>\n  </sitemap>")
    index.append("</sitemapindex>\n")
    files["sitemap.xml"] = "\n".join(index)
    return files


# ── checks ──────────────────────────────────────────────────────────────────

def problems(pages: list[dict]) -> list[str]:
    out = []
    titles: dict[str, list[str]] = {}
    for p in pages:
        if not p["indexable"]:
            continue
        u = p["url"]
        if not p["title"]:
            out.append(f"no <title>: {u}")
        else:
            titles.setdefault(p["title"].lower(), []).append(u)
        if not p["description"]:
            out.append(f"no meta description: {u}")
        if p["h1"] != 1:
            out.append(f"{p['h1']} visible <h1>: {u}")
        if not p["og"]:
            out.append(f"no og:title: {u}")
        if p["lang"] != p["locale"]:
            out.append(f"html lang={p['lang']!r} but URL locale is {p['locale']!r}: {u}")
        if not p["schema"]:
            out.append(f"no JSON-LD: {u}")
    # hreflang sets must be reciprocal and point at indexable pages.
    by_url = {p["url"]: p for p in pages}
    for p in pages:
        if not p["indexable"] or not p["alternates"]:
            continue
        mine = {tuple(a) for a in p["alternates"]}
        if not any(h == p["url"] for _, h in mine):
            out.append(f"hreflang set does not include the page itself: {p['url']}")
        for code, h in mine:
            q = by_url.get(h)
            if q is None or not q["indexable"]:
                out.append(f"hreflang {code} → non-indexable {h}: {p['url']}")
            elif {tuple(a) for a in q["alternates"]} != mine:
                out.append(f"hreflang not reciprocal with {h}: {p['url']}")
    for t, us in titles.items():
        if len(us) > 1:
            out.append(f"duplicate title ({len(us)}): {us[0]} …")
    return out


def load_app_urls(prev: dict[str, dict]) -> set[str] | None:
    """URLs the species app's own sitemaps list. If they can't be fetched, reuse
    the previous registry's decision so the output never depends on the network."""
    urls: set[str] = set()
    for sm in EXTERNAL_SITEMAPS[1:]:
        body, err = None, None
        for _ in range(3):
            try:
                req = urllib.request.Request(sm, headers={"User-Agent": "fishcareai-seo-registry"})
                body = urllib.request.urlopen(req, timeout=60).read().decode()
                break
            except Exception as e:
                err = e
        if body is None:
            if prev:
                print(f"warning: could not read {sm} ({err}); reusing the last registry's app list",
                      file=sys.stderr)
                return {u for u, p in prev.items() if p.get("app_listed")}
            print(f"warning: could not read {sm} ({err}); app-path static pages stay in static.xml",
                  file=sys.stderr)
            return None
        urls.update(re.findall(r"<loc>([^<]+)</loc>", body))
    return urls


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verify only; write nothing")
    ap.add_argument("--strict", action="store_true", help="exit 1 on page-level problems too")
    args = ap.parse_args()

    prev = {}
    if REGISTRY.exists():
        prev = {p["url"]: p for p in json.loads(REGISTRY.read_text())["pages"]}
    pages = build(prev, load_app_urls(prev))
    files = sitemap_files(pages)

    stale = [f for f, body in files.items()
             if not (ROOT / f).exists() or (ROOT / f).read_text() != body]
    old_children = {p.name for p in SITEMAP_DIR.glob("*.xml")} - {"identify.xml"}
    new_children = {Path(f).name for f in files if f.startswith("sitemaps/")}
    stale += [f"sitemaps/{n} (obsolete)" for n in sorted(old_children - new_children)]
    changed = sorted(p["url"] for p in pages
                     if prev.get(p["url"], {}).get("hash") != p["hash"]) + sorted(set(prev) - {p["url"] for p in pages})
    if changed:
        stale.append(f"{REGISTRY.relative_to(ROOT)} ({len(changed)} pages changed, e.g. {changed[0]})")

    issues = problems(pages)
    counts: dict[str, int] = {}
    for p in pages:
        k = "indexable" if p["indexable"] else (p["status"] if p["status"] != "served" else "not indexable")
        counts[k] = counts.get(k, 0) + 1
    print(f"{len(pages)} HTML files: " + ", ".join(f"{v} {k}" for k, v in sorted(counts.items())))
    print(f"{sum(1 for p in pages if p['sitemap'])} URLs in this repo's sitemaps")
    print(f"{len(issues)} page-level issues on indexable pages")
    for i in issues[:40]:
        print("  - " + i)
    if len(issues) > 40:
        print(f"  … {len(issues) - 40} more (see registry)")

    if args.check:
        if stale:
            print("STALE: run `python3 scripts/seo_registry.py` and commit:", *stale, sep="\n  ")
            return 1
        return 1 if (args.strict and issues) else 0

    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY.write_text(json.dumps({
        "site": SITE,
        "generated": TODAY,
        "url_rules": URL_RULES,
        "sitemaps": sorted(files),
        "external_sitemaps": EXTERNAL_SITEMAPS,
        "pages": pages,
    }, ensure_ascii=False, indent=1) + "\n")
    for f, body in files.items():
        (ROOT / f).write_text(body)
    for n in sorted(old_children - new_children):
        (SITEMAP_DIR / n).unlink()
    print(f"wrote {REGISTRY.relative_to(ROOT)} and {len(files)} sitemap files"
          + (f"; changed: {', '.join(stale)}" if stale else "; sitemaps unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
