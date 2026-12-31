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
    if "rankSpacing: 22" not in layout or "nodeSpacing: 18" not in layout or "diagramPadding: 10" not in layout:
        raise RuntimeError("Mermaid node/rank spacing and diagram padding must remain compact.")
    if "flowchart: {" not in layout or "useMaxWidth: true" not in layout or "sequence: { useMaxWidth: true }" not in layout:
        raise RuntimeError("Mermaid diagrams must scale to the document column instead of forcing intrinsic page width.")
    if 'theme: "base"' not in layout or 'lineColor: "#c5df9d"' not in layout:
        raise RuntimeError("Mermaid must use the explicit high-contrast documentation palette.")
    if 'fontSize: "18px"' not in layout or "wrappingWidth: 210" not in layout or "minNodeWidth: 210" not in layout:
        raise RuntimeError("Mermaid nodes must keep readable labels without excessive minimum width.")
    if 'dataset.renderState = "pending"' not in layout or 'dataset.renderState = "rendered"' not in layout:
        raise RuntimeError("Mermaid renderer must expose pending and rendered states.")
    if 'className = "diagram-expand"' in layout or 'figure.classList.toggle("is-expanded")' in layout:
        raise RuntimeError("Mermaid diagram cards must not use a separate internal expand/scroll mode.")
    if 'className = "diagram-caption"' in layout or "figure.append(canvas, details)" not in layout:
        raise RuntimeError("Mermaid diagrams must not add a redundant full-width caption shell.")
    if 'svgElement.removeAttribute("height")' not in layout or 'svgElement.removeAttribute("width")' not in layout:
        raise RuntimeError("Mermaid SVG must not retain forced width/height attributes.")
    if 'source.includes("%% SEP_DIAGRAM_NATURAL_SIZE")' not in layout:
        raise RuntimeError("Canonical Mermaid diagrams must opt into intrinsic sizing.")
    if 'naturalWidth + "px"' not in layout or 'naturalHeight + "px"' not in layout or 'canvas.dataset.sizing = "intrinsic"' not in layout:
        raise RuntimeError("Intrinsic Mermaid diagrams must use their exact viewBox dimensions.")
    if 'viewBoxWidth > 720 || viewBoxHeight > 1400' not in layout:
        raise RuntimeError("Intrinsic Mermaid diagrams must reject oversized geometry instead of rendering microscopic labels.")
    if 'svgElement.style.setProperty("width", "100%", "important")' not in layout or 'svgElement.style.setProperty("max-width", "100%", "important")' not in layout:
        raise RuntimeError("Responsive Mermaid diagrams must still fit the document column.")
    if 'canvas.dataset.orientation =' in layout:
        raise RuntimeError("Diagram orientation must not force a fixed card aspect ratio.")
    card_rule = re.search(r"\.diagram-card\s*\{([^}]*)\}", styles)
    canvas_rule = re.search(r"\.diagram-canvas\s*\{([^}]*)\}", styles)
    svg_rule = re.search(r"\.diagram-canvas svg\s*\{([^}]*)\}", styles)
    if not card_rule or not canvas_rule or not svg_rule:
        raise RuntimeError("Mermaid frameless card, natural-height canvas or responsive SVG CSS rule is missing.")
    card_css = card_rule.group(1)
    canvas_css = canvas_rule.group(1)
    svg_css = svg_rule.group(1)
    if "border: 0" not in card_css or "background: transparent" not in card_css or "padding: 0" not in card_css:
        raise RuntimeError("Mermaid wrapper must not render as a large empty bordered panel.")
    if "padding: 0" not in canvas_css or "background: transparent" not in canvas_css:
        raise RuntimeError("Mermaid canvas must not add a padded dark shell around the graph.")
    if ".cluster rect" not in styles or "fill: transparent !important" not in styles or "stroke: transparent !important" not in styles:
        raise RuntimeError("Mermaid subgraph shells must remain visually unobtrusive.")
    if ".cluster-label text" not in styles or "font-weight: 600 !important" not in styles:
        raise RuntimeError("Mermaid group headings must remain distinct after cluster shells are removed.")
    if "overflow-x: auto" not in canvas_css or "overflow-y: hidden" not in canvas_css:
        raise RuntimeError("Mermaid canvas must provide horizontal scrolling without vertical clipping.")
    if "width: 100%" not in svg_css or "max-width: 100%" not in svg_css or "height: auto" not in svg_css:
        raise RuntimeError("Mermaid SVG must fit the reading column and preserve its aspect ratio.")
    if "height: clamp(" in styles or "data-orientation" in styles:
        raise RuntimeError("Mermaid cards must not use fixed height or orientation-specific scaling.")

    canonical_docs = [
        ROOT / "architecture" / "CANONICAL_ARCHITECTURE.md",
        ROOT / "translations" / "ru" / "architecture" / "CANONICAL_ARCHITECTURE.md",
    ]
    for canonical_doc in canonical_docs:
        source = canonical_doc.read_text(encoding="utf-8")
        diagrams = re.findall(r"```mermaid\s*([\s\S]*?)```", source)
        if len(diagrams) < 2:
            raise RuntimeError(f"Canonical architecture diagrams are missing: {canonical_doc.relative_to(ROOT)}")
        for index in (0, 1):
            diagram = diagrams[index].strip()
            diagram_lines = diagram.splitlines()
            if not diagram_lines or diagram_lines[0].strip() != "%% SEP_DIAGRAM_NATURAL_SIZE":
                raise RuntimeError(f"Canonical diagram {index + 1} must opt into intrinsic SVG sizing: {canonical_doc.relative_to(ROOT)}")
            if len(diagram_lines) < 3 or diagram_lines[1].strip() != "flowchart TB":
                raise RuntimeError(f"Canonical diagram {index + 1} must use a simple top-to-bottom flow: {canonical_doc.relative_to(ROOT)}")
            if "subgraph " in diagram:
                raise RuntimeError(f"Canonical diagram {index + 1} must not use nested subgraphs that inflate Dagre geometry: {canonical_doc.relative_to(ROOT)}")
        is_ru = "translations" in canonical_doc.parts
        physical_loop = diagrams[0]
        required_loop_nodes = (
            ("ФИЗИЧЕСКИЙ МИР", "ДАТЧИКИ", "СБОР ДАННЫХ", "ВАЛИДАЦИЯ", "ОЦЕНКА СОСТОЯНИЯ", "ДЕТЕРМИНИРОВАННОЕ УПРАВЛЕНИЕ", "ВОЗДЕЙСТВИЕ")
            if is_ru else
            ("PHYSICAL WORLD", "SENSORS", "ACQUISITION", "VALIDATION", "STATE ESTIMATION", "DETERMINISTIC CONTROL", "ACTUATION")
        )
        feedback_label = "физическая обратная связь" if is_ru else "physical feedback"
        if not all(node in physical_loop for node in required_loop_nodes) or feedback_label not in physical_loop.lower():
            raise RuntimeError(f"Canonical physical loop lost a required stage or feedback edge: {canonical_doc.relative_to(ROOT)}")
        advisory_path = diagrams[1]
        required_advisory_nodes = (
            ("OBSERVATORY", "ЛОКАЛЬНЫЙ ИИ", "ИНЖЕНЕРНОЕ РЕШЕНИЕ", "ПРОВЕРКА ПОЛИТИКИ", "ДЕТЕРМИНИРОВАННОЕ УПРАВЛЕНИЕ")
            if is_ru else
            ("OBSERVATORY", "LOCAL AI", "ENGINEERING DECISION", "POLICY VALIDATION", "DETERMINISTIC CONTROL")
        )
        if not all(node in advisory_path for node in required_advisory_nodes):
            raise RuntimeError(f"Canonical telemetry/advisory path lost a required stage: {canonical_doc.relative_to(ROOT)}")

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
                continue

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
