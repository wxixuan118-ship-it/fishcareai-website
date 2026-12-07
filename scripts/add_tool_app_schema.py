#!/usr/bin/env python3
"""WebApplication JSON-LD for interactive tools that only declared a WebPage.

The quizzes under /tools/ run in the browser like the calculators, so they get
the same WebApplication node the calculators carry (free, any OS). Written
between <!--app-ld:--> and <!--/app-ld--> before </head>; idempotent. Name and
description come from the page's own <h1>/<title> and meta description.

    python3 scripts/add_tool_app_schema.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.fishcareai.com"
BLOCK = re.compile(r"<!--app-ld:-->.*?<!--/app-ld-->\n?", re.S)

TOOLS = {
    "/tools/fishkeeping-quiz/": ("EducationalApplication", ["10 beginner fishkeeping questions",
                                 "Explanation for every answer", "Links to the full care guide"]),
    "/tools/is-my-tank-ready-for-fish/": ("UtilityApplication", ["8-point tank readiness checklist",
                                          "Cycle and water test checks", "A fix for each item that is not ready"]),
    "/tools/which-fish-should-i-get/": ("UtilityApplication", ["5 questions about your tank and taste",
                                        "3 matched beginner fish", "Tank size and temperature for each fish"]),
}


def main() -> None:
    for path, (cat, features) in TOOLS.items():
        f = ROOT / path.strip("/") / "index.html"
        text = f.read_text(encoding="utf-8")
        base = BLOCK.sub("", text)
        title = re.search(r"<title[^>]*>(.*?)</title>", base, re.S).group(1)
        name = html.unescape(title).split(":")[0].split(" | ")[0].strip()
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', base).group(1))
        node = {
            "@context": "https://schema.org", "@type": "WebApplication", "name": name,
            "url": SITE + path, "applicationCategory": cat, "operatingSystem": "Any",
            "description": desc, "inLanguage": "en", "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "featureList": features,
            "publisher": {"@type": "Organization", "name": "FishCare AI", "url": SITE + "/"},
        }
        data = json.dumps(node, ensure_ascii=False).replace("</", "<\\/")
        blk = f'<!--app-ld:--><script type="application/ld+json">{data}</script><!--/app-ld-->\n'
        m = BLOCK.search(text)
        if m:  # replace in place so other head scripts don't reorder it
            new = text[:m.start()] + blk + text[m.end():]
        else:
            i = base.lower().find("</head>")
            new = base[:i] + blk + base[i:]
        if new != text:
            f.write_text(new, encoding="utf-8")
            print("updated", path)


if __name__ == "__main__":
    main()
