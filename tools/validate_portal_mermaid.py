#!/usr/bin/env python3
"""Check that Mermaid source survives Markdown rendering and a local runtime is bundled."""
from __future__ import annotations

import json
import re
import subprocess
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
    if 'svgElement.removeAttribute("height")' not in layout:
        raise RuntimeError("Mermaid SVG must not have a forced fixed height attribute.")
    if 'svgElement.setAttribute("width", "100%")' not in layout:
        raise RuntimeError("Mermaid SVG must use the full reader-column width.")
    if 'canvas.dataset.orientation =' in layout:
        raise RuntimeError("Diagram orientation must not force a fixed card aspect ratio.")
    canvas_rule = re.search(r"\.diagram-canvas\s*\{([^}]*)\}", styles)
    svg_rule = re.search(r"\.diagram-canvas svg\s*\{([^}]*)\}", styles)
    if not canvas_rule or not svg_rule:
        raise RuntimeError("Mermaid natural-height canvas or responsive SVG CSS rule is missing.")
    canvas_css = canvas_rule.group(1)
    svg_css = svg_rule.group(1)
    if "height: auto" not in canvas_css or "overflow: visible" not in canvas_css:
        raise RuntimeError("Mermaid canvas must follow natural SVG height and remain in document flow.")
    if "width: 100%" not in svg_css or "height: auto" not in svg_css or "max-height: none" not in svg_css:
        raise RuntimeError("Mermaid SVG must use the full content width and natural aspect ratio.")
    if "height: clamp(" in styles or "data-orientation" in styles:
        raise RuntimeError("Mermaid cards must not use fixed height or orientation-specific scaling.")

    pages = sorted(DIST.rglob("*.html"))
    total = 0
    failures: list[str] = []
    mermaid_sources: list[str] = []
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
            mermaid_sources.append(source)

    # Parse every retained Mermaid block with the exact Mermaid package installed
    # for the Portal build. Presence-only checks do not detect invalid graph syntax.
    node_script = r"""
import mermaid from "mermaid";
let input = "";
for await (const chunk of process.stdin) input += chunk;
const sources = JSON.parse(input);
mermaid.initialize({
  startOnLoad: false,
  securityLevel: "strict",
  theme: "dark",
  look: "classic",
  layout: "dagre",
  flowchart: { useMaxWidth: true, htmlLabels: false, curve: "linear" }
});
const errors = [];
for (let index = 0; index < sources.length; index += 1) {
  try {
    await mermaid.parse(sources[index]);
  } catch (error) {
    errors.push({ index: index + 1, message: String(error) });
  }
}
if (errors.length) {
  process.stderr.write(JSON.stringify(errors, null, 2) + "\\n");
  process.exitCode = 1;
} else {
  process.stdout.write("Parsed " + sources.length + " Mermaid source blocks with the pinned runtime.\\n");
}
"""
    parsed = subprocess.run(
        ["node", "--input-type=module", "-e", node_script],
        cwd=ROOT / "frontend",
        input=json.dumps(mermaid_sources, ensure_ascii=False),
        text=True,
        capture_output=True,
        check=False,
    )
    if parsed.returncode:
        raise RuntimeError("Mermaid syntax parsing failed with the pinned runtime:\\n" + parsed.stderr.strip())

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
