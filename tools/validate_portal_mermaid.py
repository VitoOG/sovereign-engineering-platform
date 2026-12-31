#!/usr/bin/env python3
"""Check that Mermaid source survives Markdown rendering and a local runtime is bundled."""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "frontend" / "dist"
LAYOUT = ROOT / "frontend" / "src" / "layouts" / "PortalLayout.astro"
STYLES = ROOT / "frontend" / "src" / "styles" / "global.css"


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
    styles = STYLES.read_text(encoding="utf-8")
    if 'import mermaid from "mermaid"' not in layout or "mermaid.render(" not in layout:
        raise RuntimeError("Portal layout does not contain the bundled Mermaid renderer.")
    if 'layout: "dagre"' not in layout or 'look: "classic"' not in layout:
        raise RuntimeError("Mermaid must explicitly use the classic Dagre layout and classic look to preserve the original SEP graph geometry.")
    if "rankSpacing: 18" not in layout or "nodeSpacing: 20" not in layout:
        raise RuntimeError("Mermaid node/rank spacing must be explicitly compact.")
    if "flowchart: {" not in layout or "useMaxWidth: true" not in layout or "sequence: { useMaxWidth: true }" not in layout:
        raise RuntimeError("Mermaid diagrams must scale proportionally to the document width.")
    if 'dataset.renderState = "pending"' not in layout or 'dataset.renderState = "rendered"' not in layout:
        raise RuntimeError("Mermaid renderer must expose pending and rendered states.")
    if 'className = "diagram-expand"' in layout or 'figure.classList.toggle("is-expanded")' in layout:
        raise RuntimeError("Mermaid diagram cards must not use a separate internal expand/scroll mode.")
    if 'canvas.dataset.orientation =' not in layout or 'viewBoxWidth / viewBoxHeight' not in layout:
        raise RuntimeError("Mermaid cards must classify the rendered SVG as portrait or landscape.")
    if 'split(" ").filter(Boolean).map(Number)' not in layout:
        raise RuntimeError("Mermaid viewBox dimensions must be parsed into numeric width and height values.")
    if 'svgElement.setAttribute("width", "100%")' not in layout or 'svgElement.setAttribute("height", "100%")' not in layout:
        raise RuntimeError("Mermaid SVG must fill the card viewport rather than determine the card height.")
    if 'setAttribute("preserveAspectRatio", "xMidYMid meet")' not in layout:
        raise RuntimeError("Mermaid SVG must preserve its aspect ratio while fitting the card.")
    canvas_rule = re.search(r"\.diagram-canvas\s*\{([^}]*)\}", styles)
    svg_rule = re.search(r"\.diagram-canvas svg\s*\{([^}]*)\}", styles)
    landscape_rule = re.search(r'\.diagram-canvas\[data-orientation="landscape"\]\s*\{([^}]*)\}', styles)
    if not canvas_rule or not svg_rule or not landscape_rule:
        raise RuntimeError("Mermaid card, SVG fit or landscape layout CSS rule is missing.")
    canvas_css = canvas_rule.group(1)
    svg_css = svg_rule.group(1)
    landscape_css = landscape_rule.group(1)
    if "height: clamp(360px, 54vh, 620px)" not in canvas_css or "overflow: hidden" not in canvas_css:
        raise RuntimeError("Portrait Mermaid diagrams must be fitted into a bounded card viewport.")
    if "height: clamp(220px, 32vh, 360px)" not in landscape_css:
        raise RuntimeError("Landscape Mermaid diagrams must use a shorter card viewport.")
    if "width: 100%" not in svg_css or "height: 100%" not in svg_css or "max-height: 100%" not in svg_css:
        raise RuntimeError("Mermaid SVG must fit both card dimensions and preserve the full viewBox.")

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
    if "height: clamp(280px, 48vh, 440px)" not in styles or "height: clamp(190px, 30vh, 300px)" not in styles:
        raise RuntimeError("Mobile Mermaid cards must use compact portrait and landscape heights.")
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
