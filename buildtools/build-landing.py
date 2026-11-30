#!/usr/bin/env python3
"""Publish the static Astro landing (landing/) into the MkDocs output.

The files in landing/ are the verbatim export of the new landing and assume
they are served from the site root: they reference "/assets/...", "/hosts",
"/developers", "/" and so on. This script copies them into _publish/ under a
configurable base path and rewrites those root-relative references so the
landing can be previewed at a sub-path before it replaces the MkDocs landing.

    LANDING_BASE=/landing/   (default) -> preview at https://gonka.ai/landing/
    LANDING_BASE=/           -> serve as the main landing at https://gonka.ai/

In preview mode the pages keep their "noindex, nofollow" robots meta so the
preview never shows up in search results. In root mode the noindex meta is
removed so the landing can be indexed. The export's robots.txt is never
published.

Links to documentation (/docs/...) and to absolute https:// URLs are left
untouched. Run this AFTER both mkdocs builds: mkdocs --clean wipes its
site_dir, so running it earlier would lose the copied files.
"""
from __future__ import annotations

import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "landing"
PUBLISH = ROOT / "_publish"

# Files in landing/ that are packaging notes, not part of the site.
# robots.txt in the export is "Disallow: /" (demo-only); publishing it at the
# root would block crawling of the whole site, docs included.
SKIP = {"README.txt", "SHA256SUMS.txt", "robots.txt"}

# Top-level paths owned by the landing. Only references starting with one of
# these (or "/" alone, or "/#anchor") are rebased.
OWNED = ("assets/", "developers", "hosts", "favicon.svg", "og.png")

# A root-relative reference: an opening quote or "(" followed by "/" and then
# either an owned path, an anchor, or the closing delimiter (bare "/").
# The quote may also be HTML-escaped (&quot;), e.g. inside inline style or
# data-* attributes.
REF = re.compile(
    r"""(?P<open>["'(]|&quot;)/(?P<rest>(?:%s)[^"')\s&]*|#[^"')\s&]*|(?=["')]|&quot;))"""
    % "|".join(re.escape(p) for p in OWNED)
)

# Robots meta in either attribute order (the pages are not consistent).
NOINDEX = re.compile(
    r'<meta (?:name="robots" content="noindex, nofollow"'
    r'|content="noindex, nofollow" name="robots")\s*/?>\s*'
)
NOINDEX_TAG = '<meta name="robots" content="noindex, nofollow">' 


def normalize_base(base: str) -> str:
    base = "/" + base.strip("/") + "/"
    return "/" if base == "//" else base


def rewrite(text: str, base: str, preview: bool) -> str:
    if base != "/":
        text = REF.sub(lambda m: f"{m['open']}{base}{m['rest']}", text)
    if not preview:
        text = NOINDEX.sub("", text)
    elif "<head>" in text and not NOINDEX.search(text):
        text = text.replace("<head>", "<head>" + NOINDEX_TAG, 1)
    return text


def main() -> int:
    base = normalize_base(os.environ.get("LANDING_BASE", "/landing/"))
    preview = base != "/"
    if not SRC.is_dir():
        print(f"missing {SRC}", file=sys.stderr)
        return 1
    if not PUBLISH.is_dir():
        print(f"missing {PUBLISH}; run the mkdocs builds first", file=sys.stderr)
        return 1

    dest = PUBLISH / base.strip("/") if preview else PUBLISH
    if preview and dest.exists():
        shutil.rmtree(dest)

    count = 0
    for src in sorted(SRC.rglob("*")):
        if src.is_dir():
            continue
        rel = src.relative_to(SRC)
        if rel.as_posix() in SKIP:
            continue
        out = dest / rel
        if not preview and out.exists() and rel.parts[0] != "assets":
            # In root mode the landing replaces the MkDocs landing pages
            # (index.html etc.); anything else colliding is unexpected.
            if rel.as_posix() not in {"index.html", "favicon.svg"}:
                print(f"refusing to overwrite {out}", file=sys.stderr)
                return 1
        out.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix in {".html", ".css"}:
            text = src.read_text(encoding="utf-8")
            out.write_text(rewrite(text, base, preview), encoding="utf-8")
        else:
            shutil.copy2(src, out)
        count += 1

    print(f"Landing: {count} files published at {base} ({'preview' if preview else 'live'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
