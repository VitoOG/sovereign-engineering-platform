#!/usr/bin/env python3
"""Validate build-time Mermaid SVG generation, intrinsic dimensions and source retention."""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "frontend" / "dist"
WIKI_SRC = ROOT / ".wiki-src"
TRANSLATIONS = ROOT / "translations" / "ru"
LAYOUT = ROOT / "frontend" / "src" / "layouts" / "PortalLayout.astro"
STYLES = ROOT / "frontend" / "src" / "styles" / "global.css"
PACKAGE = ROOT / "frontend" / "package.json"
ASTRO_CONFIG = ROOT / "frontend" / "astro.config.mjs"
CANONICAL_DOCS = [
    ROOT / "architecture" / "CANONICAL_ARCHITECTURE.md",
    ROOT / "translations" / "ru" / "architecture" / "CANONICAL_ARCHITECTURE.md",
]
MERMAID_FENCE = re.compile(
    r"(?m)^[ \t]{0,3}(?:\x60{3,}|~{3,})[ \t]*mermaid(?:[ \t][^\r\n]*)?\r?$",
    re.IGNORECASE,
)


class StaticMermaidCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.figure_depth = 0
        self.figures = 0
        self.images: list[dict[str, str]] = []
        self.sources: list[str] = []
        self._source_details = False
        self._source_code = False
        self._source_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        classes = set((attributes.get("class") or "").split())
        if tag == "figure" and attributes.get("data-diagram-renderer") == "static-svg":
            self.figure_depth += 1
            self.figures += 1
        if self.figure_depth and tag == "img" and "diagram-image" in classes:
            self.images.append({
                "src": attributes.get("src") or "",
                "width": attributes.get("width") or "",
                "height": attributes.get("height") or "",
                "alt": attributes.get("alt") or "",
            })
        if self.figure_depth and tag == "details" and "diagram-source" in classes:
            self._source_details = True
            self._source_parts = []
        elif self._source_details and tag == "code":
            self._source_code = True

    def handle_data(self, data: str) -> None:
        if self._source_details and self._source_code:
            self._source_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "code" and self._source_details:
            self._source_code = False
        elif tag == "details" and self._source_details:
            self.sources.append("".join(self._source_parts).strip())
            self._source_details = False
            self._source_code = False
            self._source_parts = []
        elif tag == "figure" and self.figure_depth:
            self.figure_depth -= 1


def source_diagram_count() -> int:
    if not WIKI_SRC.is_dir():
        raise RuntimeError(f"Staged source tree is missing: {WIKI_SRC}")
    count = 0
    for path in WIKI_SRC.rglob("*.md"):
        relative = path.relative_to(WIKI_SRC)
        if "_provenance" in relative.parts or relative.as_posix() == "index.md":
            continue
        count += len(MERMAID_FENCE.findall(path.read_text(encoding="utf-8")))
    if TRANSLATIONS.is_dir():
        for path in TRANSLATIONS.rglob("*.md"):
            relative = path.relative_to(TRANSLATIONS)
            if not (WIKI_SRC / PurePosixPath(relative.as_posix())).is_file():
                continue
            count += len(MERMAID_FENCE.findall(path.read_text(encoding="utf-8")))
    return count


def read_svg_dimensions(path: Path) -> tuple[int, int]:
    content = path.read_text(encoding="utf-8")
    root = re.search(r"<svg\b([^>]*)>", content, re.IGNORECASE)
    if not root:
        raise RuntimeError(f"Invalid SVG root: {path}")
    attrs = root.group(1)

    def attr(name: str) -> str | None:
        match = re.search(rf"\b{name}\s*=\s*['\"]([^'\"]+)['\"]", attrs, re.IGNORECASE)
        return match.group(1) if match else None

    view_box = attr("viewBox")
    if not view_box:
        raise RuntimeError(f"SVG has no viewBox: {path}")
    values = [float(value) for value in re.split(r"[\s,]+", view_box.strip()) if value]
    if len(values) != 4 or values[2] <= 0 or values[3] <= 0:
        raise RuntimeError(f"SVG has an invalid viewBox: {path}")

    width, height = attr("width"), attr("height")
    if not width or not height or not width.isdigit() or not height.isdigit():
        raise RuntimeError(f"SVG must carry numeric intrinsic width and height: {path}")
    if "max-width" in attrs.lower():
        raise RuntimeError(f"SVG root still contains a max-width constraint: {path}")
    return int(width), int(height)


def configured_base_path() -> str:
    text = ASTRO_CONFIG.read_text(encoding="utf-8")
    match = re.search(r'base\s*:\s*"([^"]+)"', text)
    if not match:
        raise RuntimeError("Unable to resolve Astro base path.")
    return match.group(1).rstrip("/")


def validate() -> tuple[int, int]:
    if not DIST.is_dir():
        raise RuntimeError(f"Portal output missing: {DIST}")

    layout = LAYOUT.read_text(encoding="utf-8")
    styles = STYLES.read_text(encoding="utf-8")
    package = json.loads(PACKAGE.read_text(encoding="utf-8"))
    base_path = configured_base_path()

    if 'import mermaid from "mermaid"' in layout or "mermaid.render(" in layout:
        raise RuntimeError("The page layout still contains a client-side Mermaid renderer.")
    if "diagram-canvas svg" in styles or "SEP_DIAGRAM_NATURAL_SIZE" in layout:
        raise RuntimeError("Legacy SVG CSS/sizing hooks remain in the portal frontend.")
    if "mermaid" in package.get("dependencies", {}):
        raise RuntimeError("Mermaid must not be a production/runtime frontend dependency.")
    dev_dependencies = package.get("devDependencies", {})
    if dev_dependencies.get("@mermaid-js/mermaid-cli") != "12.0.0" or dev_dependencies.get("mermaid") != "12.4.1" or dev_dependencies.get("puppeteer") != "25.19.0":
        raise RuntimeError("Build-time Mermaid CLI, Mermaid and Puppeteer versions must remain pinned.")

    card = re.search(r"\.diagram-card\s*\{([^}]*)\}", styles)
    canvas = re.search(r"\.diagram-canvas\s*\{([^}]*)\}", styles)
    image = re.search(r"\.doc-body\s+\.diagram-canvas\s+img\s*\{([^}]*)\}", styles)
    if not card or not canvas or not image:
        raise RuntimeError("Static Mermaid figure, scroll canvas or image CSS is missing.")
    if "border: 0" not in card.group(1) or "background: transparent" not in card.group(1):
        raise RuntimeError("Mermaid figure must not introduce a decorative shell.")
    if "overflow-x: auto" not in canvas.group(1) or "overflow-y: hidden" not in canvas.group(1):
        raise RuntimeError("Mermaid canvas must scroll horizontally without clipping vertically.")
    image_css = image.group(1)
    if "width: auto !important" not in image_css or "height: auto !important" not in image_css or "max-width: none !important" not in image_css:
        raise RuntimeError("Mermaid SVG images must preserve their intrinsic dimensions.")
    if "diagram-loading" in styles or "height: clamp(" in styles:
        raise RuntimeError("Legacy loading/fixed-height Mermaid presentation remains.")

    for canonical_doc in CANONICAL_DOCS:
        source = canonical_doc.read_text(encoding="utf-8")
        diagrams = re.findall(r"\x60{3}mermaid\s*([\s\S]*?)\x60{3}", source)
        if len(diagrams) < 2:
            raise RuntimeError(f"Canonical architecture diagrams are missing: {canonical_doc.relative_to(ROOT)}")
        for index in (0, 1):
            diagram = diagrams[index].strip()
            diagram_lines = diagram.splitlines()
            if not diagram_lines or diagram_lines[0].strip() != "flowchart TB":
                raise RuntimeError(f"Canonical diagram {index + 1} must use a simple top-to-bottom flow: {canonical_doc.relative_to(ROOT)}")
            if "subgraph " in diagram:
                raise RuntimeError(f"Canonical diagram {index + 1} must not use nested subgraphs: {canonical_doc.relative_to(ROOT)}")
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

    expected_assets = source_diagram_count()
    svg_assets = sorted((DIST / "assets" / "mermaid").rglob("*.svg"))
    if expected_assets != len(svg_assets):
        raise RuntimeError(f"Mermaid source/asset mismatch: {expected_assets} source blocks, {len(svg_assets)} generated SVG assets.")
    if not svg_assets:
        raise RuntimeError("No build-time Mermaid SVG assets were generated.")

    dimensions = {asset.resolve(): read_svg_dimensions(asset) for asset in svg_assets}
    pages = sorted(DIST.rglob("*.html"))
    failures: list[str] = []
    referenced_assets: set[Path] = set()
    image_references = 0
    figure_count = 0

    for page in pages:
        parser = StaticMermaidCollector()
        parser.feed(page.read_text(encoding="utf-8", errors="replace"))
        figure_count += parser.figures
        if len(parser.images) != parser.figures or len(parser.sources) != parser.figures:
            failures.append(f"{page.relative_to(DIST)}: every Mermaid figure must contain one SVG image and one source block.")
        if any(not source for source in parser.sources):
            failures.append(f"{page.relative_to(DIST)}: an empty Mermaid source block was emitted.")

        for image in parser.images:
            image_references += 1
            source = image["src"]
            if not source.startswith(base_path + "/"):
                failures.append(f"{page.relative_to(DIST)}: Mermaid image is outside the configured Astro base path: {source}")
                continue
            relative = unquote(urlsplit(source).path[len(base_path) + 1:])
            candidate = (DIST / PurePosixPath(relative)).resolve()
            try:
                candidate.relative_to(DIST.resolve())
            except ValueError:
                failures.append(f"{page.relative_to(DIST)}: Mermaid image path escapes the build directory: {source}")
                continue
            if candidate not in dimensions:
                failures.append(f"{page.relative_to(DIST)}: referenced Mermaid SVG does not exist: {source}")
                continue
            width, height = dimensions[candidate]
            if image["width"] != str(width) or image["height"] != str(height):
                failures.append(f"{page.relative_to(DIST)}: HTML image dimensions do not match intrinsic SVG dimensions: {source}")
            if not image["alt"].strip():
                failures.append(f"{page.relative_to(DIST)}: Mermaid image has no accessible alt text: {source}")
            referenced_assets.add(candidate)

    if not pages:
        failures.append("No generated HTML pages found.")
    if not figure_count or not image_references:
        failures.append("No static Mermaid figures were found in generated HTML.")
    if referenced_assets != set(dimensions):
        missing = sorted(str(path.relative_to(DIST)) for path in set(dimensions) - referenced_assets)
        failures.append("Generated Mermaid SVG assets are not referenced by any page: " + ", ".join(missing[:20]))

    bundles = list((DIST / "_astro").glob("*.js")) if (DIST / "_astro").is_dir() else []
    if any("mermaid" in bundle.read_text(encoding="utf-8", errors="ignore").lower() for bundle in bundles):
        failures.append("Mermaid renderer leaked into the client-side JavaScript bundle.")

    if failures:
        for failure in failures[:100]:
            print(f"MERMAID ERROR: {failure}", file=sys.stderr)
        raise RuntimeError(f"Static Mermaid validation failed: {len(failures)} errors.")

    print(
        f"Static Mermaid validation passed: {expected_assets} unique SVG assets, "
        f"{image_references} rendered image references across {len(pages)} HTML pages."
    )
    return expected_assets, len(pages)


if __name__ == "__main__":
    try:
        validate()
    except Exception as exc:
        print(f"ERROR: Static Mermaid validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
