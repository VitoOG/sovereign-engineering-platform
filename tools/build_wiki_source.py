#!/usr/bin/env python3
"""Stage the repository's canonical documentation for the MkDocs build.

The tracked Markdown files remain the source of truth. This script creates a
temporary, ignored documentation tree so MkDocs can publish files that live
across the repository without moving or duplicating them in Git.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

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

    markdown_count = sum(1 for path in DEST.rglob("*.md") if path.is_file())
    file_count = sum(1 for path in DEST.rglob("*") if path.is_file())
    print(f"Wiki source staged at: {DEST}")
    print(f"Markdown pages: {markdown_count}")
    print(f"Total staged files: {file_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
