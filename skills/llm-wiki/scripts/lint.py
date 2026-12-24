#!/usr/bin/env python3
"""Mechanical lint for an llm-wiki directory.

Usage: python3 lint.py [WIKI_DIR]   (default: wiki)

Reports, one finding per line as `path: message`:
  - relative links to files that don't exist
  - #anchors that match no heading in the target page (GitHub slug rules)
  - raw/*.md files that no sources/*.md page links to
  - pages that their folder's README.md doesn't link to

Skips link checks inside raw/ (raw text is immutable). Exits 1 if anything
is found, 0 if the wiki is clean.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"(?<!!)\[(?:[^\[\]]|\[[^\]]*\])*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")


def strip_fences(text):
    """Blank fenced code blocks so headings and links inside them are ignored."""
    out, fenced = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
            out.append("")
            continue
        out.append("" if fenced else line)
    return out


def slug(heading):
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # links -> text
    text = re.sub(r"<[^>]+>", "", text)  # html tags
    text = text.replace("`", "").replace("*", "")
    text = re.sub(r"(?<!\w)_|_(?!\w)", "", text)  # _emphasis_ markers
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(path, cache={}):
    if path not in cache:
        seen, found = {}, set()
        for line in strip_fences(path.read_text(encoding="utf-8")):
            m = HEADING.match(line)
            if not m:
                continue
            base = slug(m.group(2))
            n = seen.get(base, 0)
            seen[base] = n + 1
            found.add(base if n == 0 else f"{base}-{n}")
        cache[path] = found
    return cache[path]


def links(path):
    for lineno, line in enumerate(strip_fences(path.read_text(encoding="utf-8")), 1):
        line = re.sub(r"`[^`]*`", "", line)
        for pattern in (LINK, IMAGE):
            for m in pattern.finditer(line):
                yield lineno, m.group(1)


def main():
    wiki = Path(sys.argv[1] if len(sys.argv) > 1 else "wiki").resolve()
    if not (wiki / "README.md").is_file():
        sys.exit(f"{wiki}: no README.md; pass the wiki directory")
    raw = wiki / "raw"
    pages = sorted(p for p in wiki.rglob("*.md") if raw not in p.parents)
    findings = []
    linked = set()

    for page in pages:
        rel = page.relative_to(wiki)
        for lineno, target in links(page):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue  # http:, mailto:, etc.
            file_part, _, anchor = target.partition("#")
            dest = (page.parent / unquote(file_part)).resolve() if file_part else page
            linked.add(dest)
            if not dest.exists():
                findings.append(f"{rel}:{lineno}: missing file {target}")
            elif anchor and dest.suffix == ".md" and anchor.lower() not in anchors(dest):
                findings.append(f"{rel}:{lineno}: no heading for #{anchor} in {dest.relative_to(wiki) if wiki in dest.parents else dest}")

    sources = wiki / "sources"
    from_sources = set()
    for page in sources.glob("*.md"):
        for _, target in links(page):
            file_part = target.partition("#")[0]
            if file_part and not re.match(r"^[a-z][a-z0-9+.-]*:", file_part, re.I):
                from_sources.add((page.parent / unquote(file_part)).resolve())
    for raw_file in sorted(raw.glob("*.md")):
        if raw_file not in from_sources:
            findings.append(f"{raw_file.relative_to(wiki)}: no sources/ page links to it")

    root_targets = {
        (wiki / unquote(t.partition("#")[0])).resolve()
        for _, t in links(wiki / "README.md")
    }

    missing_area_indexes = set()
    checked_areas = set()
    for page in pages:
        if page.name == "README.md" or page.parent == sources or page.parent == wiki:
            continue
        index = page.parent / "README.md"
        if not index.is_file():
            if page.parent not in missing_area_indexes:
                missing_area_indexes.add(page.parent)
                findings.append(f"{page.parent.relative_to(wiki)}: missing README.md")
            continue
        if page.parent not in checked_areas:
            checked_areas.add(page.parent)
            if index not in root_targets and page.parent not in root_targets:
                findings.append(f"{index.relative_to(wiki)}: missing from README.md")
        if not any(
            (index.parent / unquote(t.partition("#")[0])).resolve() == page
            for _, t in links(index)
        ):
            findings.append(f"{page.relative_to(wiki)}: missing from {index.relative_to(wiki)}")

    for page in pages:
        if page.parent == wiki and page.name not in ("README.md", "AGENTS.md"):
            if page not in root_targets:
                findings.append(f"{page.relative_to(wiki)}: missing from README.md")

    print("\n".join(findings) if findings else "clean")
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
