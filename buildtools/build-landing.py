#!/usr/bin/env python3
"""Publish the static landing (landing/) into the MkDocs output.

The files in landing/ are the export of the new gonka.ai landing (developed
by TheSoul under governance proposal #63). They assume they are served from
the site root: they reference "/assets/...", "/hosts", "/zh/", "/" and so on.
This script copies them into _publish/ and, for the preview, rewrites those
root-relative references onto a sub-path.

    LANDING_BASE=/landing/  (default) preview at https://gonka.ai/landing/
                            and /landing/zh/; / and /zh/ keep the MkDocs
                            landing. Every page is noindex.
    LANDING_BASE=/          live: landing/index.html replaces / and
                            landing/zh/index.html replaces /zh/. The two
                            homepages become indexable (canonical, hreflang,
                            absolute og:image/og:url); /landing/* redirects to
                            the new URLs. Other pages (the older /developers
                            and /hosts) stay noindex until they are updated
                            and linked from the homepage.

Links to /docs/, /disclaimer/, /zh/disclaimer/ and absolute URLs are never
rewritten, and <script> bodies are left alone. The export's robots.txt
(Disallow: /) is never published.

Run this AFTER both mkdocs builds: mkdocs --clean wipes its site_dir.
"""
from __future__ import annotations

import os
import re
import shutil
import sys
from pathlib import Path

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "landing"
PUBLISH = ROOT / "_publish"
SITE = "https://gonka.ai"

# Files in landing/ that are packaging notes, not part of the site.
# robots.txt in the export is "Disallow: /" (demo-only); publishing it at the
# root would block crawling of the whole site, docs included.
SKIP = {"README.txt", "SHA256SUMS.txt", "robots.txt"}

# Marks a preview directory written by this script, so a rerun only ever
# deletes its own output.
MARKER = ".landing-preview"

# Preview base: one lowercase path segment that MkDocs does not use.
BASE_RE = re.compile(r"^/[a-z0-9][a-z0-9-]*/$")
RESERVED = {"docs", "zh", "assets", "images", "stylesheets", "search",
            "developers", "hosts", "disclaimer", "javascripts"}

# Homepages that become indexable in live mode.
HOMEPAGES = {"index.html": "/", "zh/index.html": "/zh/"}

# Top-level paths owned by the landing (regex fragments, boundary-anchored).
# Only references starting with one of these, "/" alone or "/#anchor" are
# rebased. "/zh/disclaimer/" stays a MkDocs page.
_END = r"""(?=[/"'#?)&]|$)"""
OWNED = (
    r"assets/", r"developers" + _END, r"hosts" + _END,
    r"favicon\.svg", r"og\.png", r"zh/(?!disclaimer)",
)
# A root-relative reference: an opening quote, "(" or &quot; followed by "/".
REF = re.compile(
    r"""(?P<open>["'(]|&quot;)/(?P<rest>(?:%s)[^"')\s&]*|#[^"')\s&]*|(?=["')]|&quot;))"""
    % "|".join(OWNED)
)
# Script bodies (not the opening tag, whose src= must be rebased).
SCRIPT = re.compile(r"(?<=<script)(\b[^>]*>)(.*?)(?=</script>)", re.S | re.I)

# Robots meta in either attribute order (the pages are not consistent).
NOINDEX = re.compile(
    r'<meta (?:name="robots" content="noindex, nofollow"'
    r'|content="noindex, nofollow" name="robots")\s*/?>\s*'
)
NOINDEX_TAG = '<meta name="robots" content="noindex, nofollow">'
OG_IMAGE = re.compile(r'content="/og\.png"')

HREFLANG = (
    f'<link rel="alternate" hreflang="en" href="{SITE}/">'
    f'<link rel="alternate" hreflang="zh" href="{SITE}/zh/">'
    f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
)


def fail(msg: str) -> int:
    print(f"build-landing: {msg}", file=sys.stderr)
    return 1


def resolve_base() -> str | None:
    """Return "/" (live), a validated preview base, or None if invalid."""
    raw = os.environ.get("LANDING_BASE", "").strip()
    if raw in ("", "/landing/", "/landing"):
        return "/landing/"  # unset or empty never means live
    if raw == "/":
        return "/"
    base = raw if raw.endswith("/") else raw + "/"
    if not BASE_RE.match(base) or base.strip("/") in RESERVED:
        return None
    return base


def rebase(text: str, base: str) -> str:
    """Rewrite root-relative references onto base, outside <script> bodies."""
    sub = lambda s: REF.sub(lambda m: f"{m['open']}{base}{m['rest']}", s)
    # split() yields: text, tag-rest, body, text, tag-rest, body, ...
    parts = SCRIPT.split(text)
    for i, part in enumerate(parts):
        if i % 3 != 2:  # leave script bodies alone
            parts[i] = sub(part)
    return "".join(parts)


def set_noindex(text: str) -> str:
    if NOINDEX.search(text) or "<head>" not in text:
        return text
    return text.replace("<head>", "<head>" + NOINDEX_TAG, 1)


def rewrite(text: str, rel: str, base: str) -> str:
    if base != "/":
        return set_noindex(rebase(text, base))
    if rel not in HOMEPAGES:
        return set_noindex(text)
    url = SITE + HOMEPAGES[rel]
    text = NOINDEX.sub("", text)
    text = OG_IMAGE.sub(f'content="{SITE}/og.png"', text)
    head = f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">'
    return text.replace("</head>", head + HREFLANG + "</head>", 1)


def main() -> int:
    base = resolve_base()
    if base is None:
        return fail(f"invalid LANDING_BASE {os.environ.get('LANDING_BASE')!r}: "
                    "use / or a single unused path segment like /landing/")
    live = base == "/"
    if not SRC.is_dir():
        return fail(f"missing {SRC}")
    if not (PUBLISH / "index.html").is_file():
        return fail(f"missing {PUBLISH}/index.html; run the mkdocs builds first")

    dest = PUBLISH if live else PUBLISH / base.strip("/")
    if not live and dest.exists():
        if not (dest / MARKER).is_file():
            return fail(f"{dest} exists and was not written by this script")
        shutil.rmtree(dest)

    files = [p for p in sorted(SRC.rglob("*"))
             if p.is_file() and p.relative_to(SRC).as_posix() not in SKIP]

    if live:
        # The landing may replace the MkDocs homepages and favicon; anything
        # else that already exists means a name clash with MkDocs output.
        replaceable = set(HOMEPAGES) | {"favicon.svg"}
        for src in files:
            rel = src.relative_to(SRC).as_posix()
            if (dest / rel).exists() and rel not in replaceable:
                return fail(f"refusing to overwrite {dest / rel}")

    for src in files:
        rel = src.relative_to(SRC).as_posix()
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix in {".html", ".css"}:
            text = src.read_text(encoding="utf-8")
            if src.suffix == ".html":
                text = rewrite(text, rel, base)
            elif base != "/":
                text = rebase(text, base)
            out.write_text(text, encoding="utf-8")
        else:
            shutil.copy2(src, out)

    if live:
        # Keep links to the old preview URLs working after the switch.
        sys.path.insert(0, str(ROOT / "buildtools"))
        from importlib import import_module
        stub_html = import_module("generate-redirects").stub_html
        for rel in [f.relative_to(SRC).as_posix() for f in files]:
            if rel.endswith("index.html"):
                page = rel[: -len("index.html")]
                stub = PUBLISH / "landing" / page / "index.html"
                stub.parent.mkdir(parents=True, exist_ok=True)
                stub.write_text(stub_html("/" + page), encoding="utf-8")
    else:
        (dest / MARKER).write_text("written by buildtools/build-landing.py\n")

    print(f"Landing: {len(files)} files published at {base} ({'live' if live else 'preview'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
