#!/usr/bin/env python3
"""Stage and normalize canonical Markdown sources for the MkDocs build.

Tracked Markdown files remain the source of truth. This script creates a
temporary, ignored documentation tree so MkDocs can publish files that live
across the repository without moving or duplicating them in Git.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote
import posixpath

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / ".wiki-src"

SOURCE_DIRECTORIES = (
    "architecture",
    "case-studies",
    "docs",
    "evidence",
    "experiments",
    "measurements",
    "projects",
    "protocols",
    "schemas",
    "scripts",
    "tests",
)
ASSET_SOURCE = ROOT / "wiki-assets" / "brand.css"
ASSET_DESTINATION = DEST / "stylesheets" / "brand.css"
MARKDOWN_LINK_TARGET = re.compile(r"(?<!!)(\]\()([^)]+)(\))")


def rewrite_internal_links() -> int:
    """Map directory links to their README section pages and root README to index."""
    changes = 0
    destination_root = DEST.resolve()

    for source_file in DEST.rglob("*.md"):
        original = source_file.read_text(encoding="utf-8")

        def replace_target(match: re.Match[str]) -> str:
            nonlocal changes
            raw_target = match.group(2).strip()
            target, separator, suffix = raw_target.partition(" ")
            if target.startswith("<") and target.endswith(">"):
                return match.group(0)

            path_part, fragment_separator, fragment = target.partition("#")
            if (
                not path_part
                or path_part.startswith(("/", "#"))
                or "://" in path_part
                or path_part.startswith(("mailto:", "tel:", "data:"))
            ):
                return match.group(0)

            candidate = (source_file.parent / unquote(path_part)).resolve()
            try:
                candidate.relative_to(destination_root)
            except ValueError:
                return match.group(0)

            # The root README is published as the site homepage (index.md).
            if candidate == destination_root / "README.md" and not candidate.exists():
                candidate = destination_root / "index.md"

            if candidate.is_dir() and (candidate / "README.md").is_file():
                candidate = candidate / "README.md"

            if not candidate.is_file():
                return match.group(0)

            relative_target = posixpath.relpath(
                candidate.relative_to(destination_root).as_posix(),
                source_file.parent.resolve().relative_to(destination_root).as_posix() or ".",
            )
            rewritten = relative_target
            if fragment_separator:
                rewritten += "#" + fragment
            if separator:
                rewritten += " " + suffix

            if rewritten != raw_target:
                changes += 1
                return match.group(1) + rewritten + match.group(3)
            return match.group(0)

        updated = MARKDOWN_LINK_TARGET.sub(replace_target, original)
        if updated != original:
            source_file.write_text(updated, encoding="utf-8")

    return changes


def main() -> int:
    missing = [name for name in SOURCE_DIRECTORIES if not (ROOT / name).is_dir()]
    if missing:
        print(f"ERROR: required documentation directories are missing: {', '.join(missing)}", file=sys.stderr)
        return 2

    readme = ROOT / "README.md"
    if not readme.is_file():
        print("ERROR: root README.md is required as the wiki landing page.", file=sys.stderr)
        return 2

    if not ASSET_SOURCE.is_file():
        print(f"ERROR: wiki theme asset is missing: {ASSET_SOURCE}", file=sys.stderr)
        return 2

    root_markdown = sorted(ROOT.glob("*.md"))
    if any(path.name.lower() == "index.md" for path in root_markdown):
        print("ERROR: root index.md conflicts with the generated README landing page.", file=sys.stderr)
        return 2

    if DEST.exists():
        shutil.rmtree(DEST)
    DEST.mkdir(parents=True)

    for name in SOURCE_DIRECTORIES:
        shutil.copytree(
            ROOT / name,
            DEST / name,
            ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"),
        )

    # The existing repository README becomes the Pages homepage. No source
    # document is edited or moved.
    shutil.copy2(readme, DEST / "index.md")

    for path in root_markdown:
        if path.name == "README.md":
            continue
        shutil.copy2(path, DEST / path.name)

    ASSET_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ASSET_SOURCE, ASSET_DESTINATION)

    rewritten_links = rewrite_internal_links()
    markdown_count = sum(1 for path in DEST.rglob("*.md") if path.is_file())
    file_count = sum(1 for path in DEST.rglob("*") if path.is_file())
    print(f"Wiki source staged at: {DEST}")
    print(f"Markdown pages: {markdown_count}")
    print(f"Total staged files: {file_count}")
    print(f"Internal links normalized for the site: {rewritten_links}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
