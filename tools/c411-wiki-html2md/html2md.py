#!/usr/bin/env python3
"""Convert saved C411 wiki pages (docs/c411-wiki/html) to Markdown (docs/c411-wiki/md).

pandoc gfm (no raw HTML, no wrapping), plus fixes for the wiki's markup:
  - a <th> row inside <tbody> becomes the real table header (else pandoc adds an empty one)
  - line breaks in table cells are kept as <br> (else pandoc drops the table as "[TABLE]")
  - a trailing line break in a heading is dropped
  - hard line breaks "\\" become two trailing spaces
  - literal "\\n" inside code blocks become real newlines
  - links to saved wiki pages point to the local .md, other site links to https://c411.org
  - empty icon links are dropped, and so are the blank runs they leave

Usage:
  python tools/c411-wiki-html2md/html2md.py cat-audio description-nfo
  python tools/c411-wiki-html2md/html2md.py --all
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

WIKI = Path(__file__).resolve().parents[2] / "docs" / "c411-wiki"
HTML_DIR, MD_DIR = WIKI / "html", WIKI / "md"
SITE = "https://c411.org"
BR = "BRPLACEHOLDER"


def fix_table(m):
    t = m.group(0)
    t = re.sub(r"<tbody([^>]*)>\s*(<tr>(?:(?!</tr>).)*?<th.*?</tr>)", r"<thead>\2</thead><tbody\1>",
               t, count=1, flags=re.S)
    return re.sub(r"<br\s*/?>", BR, t)


def fix_link(m, saved):
    text, url = m.group(1).strip(), m.group(2)
    wiki = re.match(r"(?:https?://c411\.org)?/wiki/([\w-]+)(#.*)?$", url)
    if wiki:
        page, anchor = wiki.group(1), wiki.group(2) or ""
        url = f"{page}.md{anchor}" if page in saved else f"{SITE}/wiki/{page}{anchor}"
    elif url.startswith("/"):
        url = SITE + url
    return f"[{text}]({url})" if text else ""


def convert(html, saved):
    html = re.sub(r"<br\s*/?>\s*(</h[1-6]>)", r"\1", html)
    html = re.sub(r"<table.*?</table>", fix_table, html, flags=re.S)
    md = subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm-raw_html", "--wrap=none"],
        input=html, capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout.replace("\r\n", "\n").replace(BR, "<br>")

    out, in_code = [], False
    for line in md.split("\n"):
        if line.startswith("```"):
            in_code = not in_code
            out.append(line)
        elif in_code:
            out.extend(line.replace("\\\\n", "\n").replace("\\n", "\n").split("\n"))
        else:
            line = re.sub(r"\\$", "  ", line)
            line = re.sub(r"(!\[[^\]]*\]\()/", rf"\1{SITE}/", line)
            out.append(re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", lambda m: fix_link(m, saved), line))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def main():
    parser = argparse.ArgumentParser(description="Convert saved C411 wiki pages to Markdown.")
    parser.add_argument("pages", nargs="*", help="Page names (e.g. cat-audio) or paths to .html files")
    parser.add_argument("--all", action="store_true", help="Convert every page in docs/c411-wiki/html")
    args = parser.parse_args()
    if not shutil.which("pandoc"):
        sys.exit("pandoc not found: install it from https://pandoc.org/installing.html")

    saved = {p.stem for p in HTML_DIR.glob("*.html")}
    pages = sorted(saved) if args.all else [Path(p).stem for p in args.pages]
    if not pages:
        parser.error("give page names, or --all")
    for page in pages:
        src = HTML_DIR / f"{page}.html"
        if not src.exists():
            sys.exit(f"Not found: {src}")
        dst = MD_DIR / f"{page}.md"
        dst.write_text(convert(src.read_text(encoding="utf-8"), saved), encoding="utf-8", newline="\n")
        print(f"{src.name} -> {dst.relative_to(WIKI.parents[1])}")


if __name__ == "__main__":
    main()
