#!/usr/bin/env python3
"""Check every local href/src in the generated SEP portal output."""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit
import posixpath

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "frontend" / "dist"
ASTRO_CONFIG = ROOT / "frontend" / "astro.config.mjs"


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if key.casefold() in {"href", "src"} and value:
                self.links.append(value.strip())

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)


def configured_base_path() -> str:
    text = ASTRO_CONFIG.read_text(encoding="utf-8")
    match = re.search(r"""base\s*:\s*["']([^"']+)["']""", text)
    if not match:
        raise RuntimeError("Unable to read Astro base path")
    base = match.group(1).rstrip("/")
    if not base.startswith("/"):
        raise RuntimeError(f"Astro base path must be root-prefixed: {base}")
    return base


def local_target(url: str, current_file: Path, base_path: str) -> Path | None:
    raw = url.strip()
    if not raw or raw.startswith("#") or raw.startswith("//"):
        return None

    parsed = urlsplit(raw)
    scheme = parsed.scheme.casefold()
    if scheme in {"http", "https", "mailto", "tel"} or parsed.netloc:
        return None
    if scheme in {"javascript", "vbscript", "data", "file"}:
        raise ValueError(f"Unsafe URL scheme: {raw}")
    if not parsed.path:
        return None

    url_path = unquote(parsed.path)
    if url_path == base_path or url_path == base_path + "/":
        relative = ""
    elif url_path.startswith(base_path + "/"):
        relative = url_path[len(base_path) + 1:]
    elif url_path.startswith("/"):
        raise ValueError(f"Root-relative link missing GitHub Pages base path {base_path}: {raw}")
    else:
        current_rel = current_file.relative_to(DIST).parent.as_posix()
        relative = posixpath.normpath(posixpath.join(current_rel, url_path))
        if relative == ".":
            relative = ""

    normalized = PurePosixPath(relative)
    if normalized.is_absolute() or ".." in normalized.parts:
        raise ValueError(f"Link escapes generated site: {raw}")

    target = DIST.joinpath(*normalized.parts)
    if parsed.path.endswith("/") or not target.suffix:
        target = target / "index.html"
    return target


def validate() -> tuple[int, int]:
    if not DIST.is_dir():
        raise RuntimeError(f"Build output is missing: {DIST}")
    base_path = configured_base_path()
    html_files = sorted(DIST.rglob("*.html"))
    failures: list[str] = []
    checked = 0

    for page in html_files:
        parser = LinkCollector()
        parser.feed(page.read_text(encoding="utf-8", errors="replace"))
        for url in parser.links:
            try:
                target = local_target(url, page, base_path)
                if target is None:
                    continue
                checked += 1
                try:
                    target.resolve().relative_to(DIST.resolve())
                except ValueError:
                    failures.append(f"{page.relative_to(DIST)}: target escapes dist: {url}")
                    continue
                if not target.is_file() or target.stat().st_size == 0:
                    failures.append(f"{page.relative_to(DIST)}: missing target {url}")
            except ValueError as exc:
                failures.append(f"{page.relative_to(DIST)}: {exc}")

    if failures:
        for item in failures[:100]:
            print(f"BROKEN LINK: {item}", file=sys.stderr)
        remaining = max(0, len(failures) - 100)
        raise RuntimeError(f"Generated link validation failed: {len(failures)} failures, {remaining} additional not shown.")

    print(f"Generated link validation passed: {len(html_files)} HTML pages, {checked} local href/src targets.")
    return len(html_files), checked


if __name__ == "__main__":
    try:
        validate()
    except Exception as exc:
        print(f"ERROR: generated link validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
