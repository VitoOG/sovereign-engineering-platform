#!/usr/bin/env python3
"""Verify every Markdown target in the legacy MkDocs nav has a generated portal route."""
from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
NAV_CONFIG = ROOT / "mkdocs.yml"
SOURCE_ROOT = ROOT / ".wiki-src"
OUTPUT_ROOT = ROOT / "frontend" / "dist"
NAV_TARGET = re.compile(r":\s*([^\s#]+\.md)\s*$")


def extract_nav_paths(text: str) -> list[str]:
    paths: list[str] = []
    in_nav = False
    for line in text.splitlines():
        if not in_nav:
            if line.strip() == "nav:":
                in_nav = True
            continue
        if line and not line[0].isspace():
            break
        match = NAV_TARGET.search(line)
        if match:
            paths.append(match.group(1))
    if not in_nav:
        raise RuntimeError("mkdocs.yml does not contain a nav: block")
    if not paths:
        raise RuntimeError("No Markdown targets found in mkdocs.yml nav")
    return paths


def route_for_nav_path(value: str) -> str:
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or path.suffix.casefold() != ".md":
        raise RuntimeError(f"Unsafe or unsupported navigation path: {value}")
    parts = list(path.with_suffix("").parts)
    if parts and parts[-1].casefold() in {"readme", "index"}:
        parts.pop()
    route = PurePosixPath(*parts).as_posix() if parts else ""
    return "" if route == "." else route.strip("/")


def validate() -> tuple[int, int]:
    paths = extract_nav_paths(NAV_CONFIG.read_text(encoding="utf-8"))
    missing_sources: list[str] = []
    missing_routes: list[tuple[str, str]] = []
    unique_routes: set[str] = set()

    for value in paths:
        source = SOURCE_ROOT / PurePosixPath(value)
        if not source.is_file():
            missing_sources.append(value)
            continue
        route = route_for_nav_path(value)
        unique_routes.add(route)
        output = OUTPUT_ROOT / route / "index.html" if route else OUTPUT_ROOT / "index.html"
        if not output.is_file() or output.stat().st_size == 0:
            missing_routes.append((value, route or "/"))

    if missing_sources or missing_routes:
        for value in missing_sources:
            print(f"MISSING SOURCE: {value}", file=sys.stderr)
        for value, route in missing_routes:
            print(f"MISSING OUTPUT: {value} -> {route}", file=sys.stderr)
        raise RuntimeError(
            f"Legacy navigation coverage failed: {len(missing_sources)} source gaps, "
            f"{len(missing_routes)} output gaps across {len(paths)} nav entries."
        )

    print(
        f"Legacy navigation coverage passed: {len(paths)} nav entries, "
        f"{len(unique_routes)} unique routes, {len(paths) - len(unique_routes)} repeated nav entries."
    )
    return len(paths), len(unique_routes)


if __name__ == "__main__":
    try:
        validate()
    except Exception as exc:
        print(f"ERROR: legacy route validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
