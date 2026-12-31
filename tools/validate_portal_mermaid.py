#!/usr/bin/env python3
"""Verify build-time Mermaid SVG output, source preservation, and intrinsic dimensions."""
from __future__ import annotations

import math
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / "frontend"
DIST = FRONTEND / "dist"
DOC_ROOTS = (
    FRONTEND / "src" / "content" / "docs",
    FRONTEND / "src" / "content" / "ru",
)
LAYOUT = FRONTEND / "src" / "layouts" / "PortalLayout.astro"
STYLES = FRONTEND / "src" / "styles" / "global.css"
ASTRO_CONFIG = FRONTEND / "astro.config.mjs"
BASE_MATCH = re.search(r"""base:\s*["']([^"']+)["']""", ASTRO_CONFIG.read_text(encoding="utf-8"))
BASE_PATH = BASE_MATCH.group(1).rstrip("/") if BASE_MATCH else ""
TICK = chr(96)
FENCE = re.escape(TICK * 3)
MERMAID_FENCE = re.compile(
    r"^ {0,3}" + FENCE + r"[ \t]*mermaid[ \t]*\r?\n([\s\S]*?)^ {0,3}" + FENCE + r"[ \t]*$",
    re.I | re.M,
)


class DiagramCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.figures = 0
        self.images: list[str] = []
        self.sources: list[str] = []
        self._in_source = False
        self._in_code = False
        self._code_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        classes = set((values.get("class") or "").split())
        if tag == "figure" and "diagram-card" in classes:
            self.figures += 1
        if tag == "img" and "diagram-image" in classes:
            src = values.get("src")
            if src:
                self.images.append(src)
        if tag == "details" and "diagram-source" in classes:
            self._in_source = True
            self._code_parts = []
        if tag == "code" and self._in_source:
            self._in_code = True

    def handle_data(self, data: str) -> None:
        if self._in_source and self._in_code:
            self._code_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "code" and self._in_code:
            self._in_code = False
        if tag == "details" and self._in_source:
            self.sources.append("".join(self._code_parts))
            self._in_source = False
            self._code_parts = []


def validate_canonical_sources() -> None:
    canonical = (
        (ROOT / "architecture" / "CANONICAL_ARCHITECTURE.md", False),
        (ROOT / "translations" / "ru" / "architecture" / "CANONICAL_ARCHITECTURE.md", True),
    )
    for file, is_ru in canonical:
        content = file.read_text(encoding="utf-8")
        diagrams = re.findall(FENCE + r"mermaid\s*([\s\S]*?)" + FENCE, content)
        if len(diagrams) < 2:
            raise RuntimeError(f"Canonical architecture diagrams are missing: {file.relative_to(ROOT)}")
        flow = diagrams[0]
        required = (
            ("ФИЗИЧЕСКИЙ МИР", "ДАТЧИКИ", "СБОР ДАННЫХ", "ВАЛИДАЦИЯ", "ОЦЕНКА СОСТОЯНИЯ", "ДЕТЕРМИНИРОВАННОЕ УПРАВЛЕНИЕ", "ВОЗДЕЙСТВИЕ")
            if is_ru else
            ("PHYSICAL WORLD", "SENSORS", "ACQUISITION", "VALIDATION", "STATE ESTIMATION", "DETERMINISTIC CONTROL", "ACTUATION")
        )
        feedback = "физическая обратная связь" if is_ru else "physical feedback"
        if not all(token in flow for token in required) or feedback not in flow.lower():
            raise RuntimeError(f"Canonical physical control loop changed unexpectedly: {file.relative_to(ROOT)}")
        advisory = diagrams[1]
        advisory_required = (
            ("OBSERVATORY", "ЛОКАЛЬНЫЙ ИИ", "ИНЖЕНЕРНОЕ РЕШЕНИЕ", "ПРОВЕРКА ПОЛИТИКИ", "ДЕТЕРМИНИРОВАННОЕ УПРАВЛЕНИЕ")
            if is_ru else
            ("OBSERVATORY", "LOCAL AI", "ENGINEERING DECISION", "POLICY VALIDATION", "DETERMINISTIC CONTROL")
        )
        if not all(token in advisory for token in advisory_required):
            raise RuntimeError(f"Canonical telemetry/advisory path changed unexpectedly: {file.relative_to(ROOT)}")


def validate_svg(file: Path) -> None:
    try:
        root = ET.parse(file).getroot()
    except ET.ParseError as exc:
        raise RuntimeError(f"Invalid SVG XML: {file.name}: {exc}") from exc
    view_box = root.attrib.get("viewBox")
    if not view_box:
        raise RuntimeError(f"SVG has no viewBox: {file.name}")
    values = [float(value) for value in re.split(r"[\s,]+", view_box.strip()) if value]
    if len(values) != 4 or not all(math.isfinite(value) for value in values) or values[2] <= 0 or values[3] <= 0:
        raise RuntimeError(f"SVG has an invalid viewBox: {file.name}")
    try:
        width = float(root.attrib["width"])
        height = float(root.attrib["height"])
    except (KeyError, ValueError) as exc:
        raise RuntimeError(f"SVG root must have numeric intrinsic width/height: {file.name}") from exc
    if abs(width - math.ceil(values[2])) > 0.01 or abs(height - math.ceil(values[3])) > 0.01:
        raise RuntimeError(f"SVG intrinsic dimensions do not match viewBox: {file.name}")


def validate() -> tuple[int, int]:
    if not DIST.is_dir():
        raise RuntimeError(f"Portal output missing: {DIST}")
    if not BASE_PATH:
        raise RuntimeError("Astro base path is not configured.")

    layout = LAYOUT.read_text(encoding="utf-8")
    styles = STYLES.read_text(encoding="utf-8")
    if "mermaid.render(" in layout or 'import mermaid from "mermaid"' in layout:
        raise RuntimeError("Client-side Mermaid rendering must be removed from PortalLayout.")
    if ".diagram-image" not in styles or "width: auto !important" not in styles or "max-width: none !important" not in styles:
        raise RuntimeError("Static Mermaid images must retain intrinsic dimensions in the portal stylesheet.")
    if "overflow-x: auto" not in styles:
        raise RuntimeError("Diagram canvas must expose horizontal scrolling.")
    if not (FRONTEND / "scripts" / "render-mermaid.mjs").is_file():
        raise RuntimeError("Build-time Mermaid renderer script is missing.")
    if not (FRONTEND / "scripts" / "verify-mermaid-browser.mjs").is_file():
        raise RuntimeError("Desktop/mobile browser verification script is missing.")

    for root in DOC_ROOTS:
        if not root.is_dir():
            continue
        for markdown in root.rglob("*.md"):
            content = markdown.read_text(encoding="utf-8")
            if MERMAID_FENCE.search(content):
                raise RuntimeError(f"Unrendered Mermaid fence remains in staged content: {markdown.relative_to(FRONTEND)}")

    svg_dir = DIST / "assets" / "diagrams"
    svg_files = sorted(svg_dir.glob("*.svg")) if svg_dir.is_dir() else []
    if not svg_files:
        raise RuntimeError("No build-time Mermaid SVG files were copied into the static output.")
    for svg in svg_files:
        validate_svg(svg)

    pages = sorted(DIST.rglob("*.html"))
    references: set[str] = set()
    figures = 0
    source_blocks = 0
    failures: list[str] = []
    for page in pages:
        parser = DiagramCollector()
        parser.feed(page.read_text(encoding="utf-8", errors="replace"))
        figures += parser.figures
        if parser.figures != len(parser.images) or parser.figures != len(parser.sources):
            failures.append(f"{page.relative_to(DIST)}: figure/image/source counts do not match")
        for source in parser.sources:
            if not source.strip():
                failures.append(f"{page.relative_to(DIST)}: empty preserved Mermaid source")
            else:
                source_blocks += 1
        for src in parser.images:
            image_path = unquote(urlsplit(src).path)
            prefix = BASE_PATH + "/assets/diagrams/"
            if not image_path.startswith(prefix):
                failures.append(f"{page.relative_to(DIST)}: diagram image is outside the configured base path: {src}")
                continue
            references.add(Path(image_path[len(prefix):]).name)

    generated_names = {file.name for file in svg_files}
    missing = references - generated_names
    unreferenced = generated_names - references
    if missing:
        failures.append("Missing SVG artifacts referenced by HTML: " + ", ".join(sorted(missing)[:20]))
    if unreferenced:
        failures.append("Generated SVGs not referenced by any page: " + ", ".join(sorted(unreferenced)[:20]))
    if not figures or not source_blocks:
        failures.append("No static diagram figures with preserved Mermaid sources were found.")
    if figures != source_blocks:
        failures.append("Rendered figure count does not equal preserved source count.")

    bundles = list((DIST / "_astro").glob("*.js")) if (DIST / "_astro").is_dir() else []
    if any("mermaid.render(" in bundle.read_text(encoding="utf-8", errors="ignore") for bundle in bundles):
        failures.append("Client JavaScript still contains the Mermaid renderer.")

    validate_canonical_sources()

    if failures:
        for failure in failures[:100]:
            print("MERMAID ERROR: " + failure, file=sys.stderr)
        raise RuntimeError(f"Mermaid validation failed: {len(failures)} errors.")

    print(
        f"Mermaid static validation passed: {len(svg_files)} intrinsic SVG assets, "
        f"{figures} HTML diagram instances across {len(pages)} pages, "
        f"{source_blocks} preserved Mermaid source blocks."
    )
    return len(svg_files), figures


if __name__ == "__main__":
    try:
        validate()
    except Exception as exc:
        print(f"ERROR: Mermaid validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
