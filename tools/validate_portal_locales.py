#!/usr/bin/env python3
"""Verify Russian document editions and explicit fallback state in static output."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "frontend" / "dist"
MANIFEST = ROOT / "frontend" / "src" / "data" / "portal-source-manifest.json"


def route_file(route: str) -> Path:
    relative = Path(route) if route else Path()
    return DIST / "ru" / relative / "index.html"


def validate() -> tuple[int, int]:
    if not MANIFEST.is_file():
        raise RuntimeError(f"Portal manifest missing: {MANIFEST}")
    if not DIST.is_dir():
        raise RuntimeError(f"Portal build output missing: {DIST}")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    documents = manifest.get("documents", {})
    translations = manifest.get("translations", {})
    total = int(manifest.get("documents_total", len(documents)))
    translated = int(manifest.get("translation_total", len(translations)))
    fallback = int(manifest.get("translation_fallback_total", total - translated))

    if total != len(documents):
        raise RuntimeError(f"Manifest total mismatch: {total} != {len(documents)}")
    if translated != len(translations):
        raise RuntimeError(f"Translation count mismatch: {translated} != {len(translations)}")
    if translated + fallback != total:
        raise RuntimeError(f"Locale coverage is inconsistent: translated={translated}, fallback={fallback}, total={total}")
    if translated == 0:
        raise RuntimeError("No Russian document translations were staged.")

    failures: list[str] = []
    translated_checked = fallback_checked = 0

    for document_id, metadata in documents.items():
        route = str(metadata.get("route", ""))
        output = route_file(route)
        if not output.is_file() or output.stat().st_size == 0:
            failures.append(f"{document_id}: missing RU page {output.relative_to(DIST)}")
            continue
        html = output.read_text(encoding="utf-8", errors="replace")
        is_translated = document_id in translations
        marker = 'data-translation-state="translated"' if is_translated else 'data-translation-state="fallback"'
        if marker not in html:
            failures.append(f"{document_id}: RU page is missing explicit locale marker {marker}")
            continue
        if is_translated:
            translated_checked += 1
            if 'class="translation-notice"' in html:
                failures.append(f"{document_id}: translated page incorrectly displays fallback notice")
        else:
            fallback_checked += 1

    if failures:
        for failure in failures[:100]:
            print(f"LOCALE ERROR: {failure}", file=sys.stderr)
        raise RuntimeError(f"Russian locale validation failed: {len(failures)} page errors.")

    coverage = round(translated / total * 100, 2) if total else 0
    print(
        f"Russian locale validation passed: {translated_checked}/{total} translated "
        f"({coverage}%), {fallback_checked} explicitly marked fallback pages."
    )
    return translated_checked, fallback_checked


if __name__ == "__main__":
    try:
        validate()
    except Exception as exc:
        print(f"ERROR: Russian locale validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
