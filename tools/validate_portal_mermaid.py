#!/usr/bin/env python3
"""Check that Mermaid source survives Markdown rendering and a local runtime is bundled."""
from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "frontend" / "dist"
LAYOUT = ROOT / "frontend" / "src" / "layouts" / "PortalLayout.astro"


class MermaidCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.sources: list[str] = []
        self._active = False
        self._parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "pre" and dict(attrs).get("data-language") == "mermaid":
            self._active = True
            self._parts = []

    def handle_data(self, data: str) -> None:
        if self._active:
            self._parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "pre" and self._active:
            self.sources.append("".join(self._parts).strip())
            self._active = False
            self._parts = []


def validate() -> tuple[int, int]:
    if not DIST.is_dir():
        raise RuntimeError(f"Portal output missing: {DIST}")
    layout = LAYOUT.read_text(encoding="utf-8")
    if 'import mermaid from "mermaid"' not in layout or "mermaid.render(" not in layout:
        raise RuntimeError("Portal layout does not contain the bundled Mermaid renderer.")

    pages = sorted(DIST.rglob("*.html"))
    total = 0
    failures: list[str] = []
    for page in pages:
        parser = MermaidCollector()
        parser.feed(page.read_text(encoding="utf-8", errors="replace"))
        for index, source in enumerate(parser.sources, start=1):
            total += 1
            if not source:
                failures.append(f"{page.relative_to(DIST)}: Mermaid block {index} is empty")
                continue
            if not any(token in source for token in ("flowchart", "graph ", "sequenceDiagram", "stateDiagram", "classDiagram", "erDiagram", "gantt", "mindmap", "journey", "pie ")):
                failures.append(f"{page.relative_to(DIST)}: Mermaid block {index} has no recognized diagram declaration")

    bundles = list((DIST / "_astro").glob("*.js")) if (DIST / "_astro").is_dir() else []
    bundled_runtime = any("mermaid" in file.read_text(encoding="utf-8", errors="ignore").lower() for file in bundles)
    if not bundled_runtime:
        failures.append("No generated local Astro JavaScript bundle contains the Mermaid renderer.")
    if not total:
        failures.append("No Mermaid diagrams were found in generated HTML.")

    if failures:
        for failure in failures[:100]:
            print(f"MERMAID ERROR: {failure}", file=sys.stderr)
        raise RuntimeError(f"Mermaid validation failed: {len(failures)} errors.")

    print(f"Mermaid validation passed: {total} diagram blocks preserved across {len(pages)} HTML pages; local renderer bundle found.")
    return total, len(pages)


if __name__ == "__main__":
    try:
        validate()
    except Exception as exc:
        print(f"ERROR: Mermaid validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
