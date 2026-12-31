#!/usr/bin/env python3
"""Validate SEP's global navigation contract and repository layout."""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "mkdocs.yml"

# Mirrored from mkdocs.yml. Update both together for deterministic navigation.
EXPECTED_NAV = yaml.load(
    r"""
- Start: index.md
- Directory: directory-tree.md
- Library:
    - Overview: library/index.md
    - CEA & CPBS:
        - Spatial Product System: library/spatial-product-system/index.md
        - Spatial Contents: library/spatial-product-system/contents.md
    - Engineering Software:
        - Multilingual Website: library/engineering-website/index.md
        - Website Contents: library/engineering-website/contents.md
    - Research & Profile:
        - Neural & Quantum Research: library/neural-quantum-research/index.md
        - Research Contents: library/neural-quantum-research/contents.md
        - Professional Profile & CV: library/professional-profile/index.md
        - Profile Contents: library/professional-profile/contents.md
- Foundations:
    - Overview: docs/foundations/README.md
    - Systems Engineering Manifesto: docs/foundations/SYSTEMS_ENGINEERING_MANIFESTO.md
    - Terminology: docs/foundations/TERMINOLOGY.md
    - Mathematics: docs/mathematics/README.md
    - Physics: docs/physics/README.md
    - Computing: docs/computing/README.md
    - Systems Theory: docs/systems/README.md
    - Cybernetics: docs/cybernetics/README.md
    - Cybersecurity Reference: docs/cybersecurity/README.md
    - Infrastructure Reference: docs/infrastructure/README.md
    - AI & Capability:
        - AI Overview: docs/ai/README.md
        - Capability System: docs/ai/CAPABILITY_SYSTEM.md
    - Knowledge Foundations:
        - Knowledge Overview: docs/knowledge/README.md
        - Common Rule Language: docs/knowledge/COMMON_RULE_LANGUAGE.md
    - Civilization:
        - Overview: docs/civilization/README.md
        - Civilizational System Model: docs/civilization/CIVILIZATIONAL_SYSTEM_MODEL.md
- Architecture:
    - Overview: architecture/README.md
    - Canonical System Architecture: architecture/CANONICAL_ARCHITECTURE.md
    - System Map: architecture/SOVEREIGN_ENGINEERING_MAP.md
    - Layer Contracts: architecture/LAYER_CONTRACTS.md
    - CPS & CEA:
        - CPS Overview: architecture/cps/README.md
        - CPS Control Loop: architecture/cps/CPS_CONTROL_LOOP.md
        - CEA / CPBS Reference: architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md
        - Measurement & Dosing: architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md
        - Measurement & Instrumentation: architecture/cps/MEASUREMENT_AND_INSTRUMENTATION_REFERENCE.md
        - Sensor Diagnostics: architecture/cps/CEA_SENSOR_DIAGNOSTIC_REFERENCE.md
    - Embedded & Edge:
        - Embedded: architecture/embedded/README.md
        - Edge: architecture/edge/README.md
        - Network: architecture/network/README.md
        - Observability: architecture/observability/README.md
        - Reliability & Recovery: architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md
    - Data:
        - Data Architecture: architecture/data/README.md
        - Edge Data Fabric: architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md
    - Intelligence:
        - Intelligence Overview: architecture/intelligence/README.md
        - Computational Intelligence: architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md
        - Model Lifecycle & Inference: architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md
        - ERICA Runtime & Nodes: architecture/intelligence/ERICA_RUNTIME_AND_NODE_ARCHITECTURE.md
        - Context Routing Benchmark: architecture/intelligence/CONTEXT_ROUTING_AND_RUNTIME_BENCHMARK.md
        - Context Profiles & Tools: architecture/intelligence/CONTEXT_PROFILE_AND_TOOL_CONTRACT.md
    - Knowledge:
        - Knowledge Architecture: architecture/knowledge/README.md
        - Knowledge Provenance: architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md
        - Semantic Information Model: architecture/knowledge/SEMANTIC_INFORMATION_MODEL.md
        - Knowledge Canon Promotion: architecture/knowledge/KNOWLEDGE_CANON_PROMOTION_MODEL.md
    - Security:
        - Security Overview: architecture/security/README.md
        - AI Authority Contract: architecture/security/AI_AUTHORITY_CONTRACT.md
        - Security Research Governance: architecture/security/SECURITY_RESEARCH_GOVERNANCE.md
        - Threat Model: architecture/security/THREAT_MODEL.md
    - Evidence Architecture:
        - Evidence Model: architecture/evidence/EVIDENCE_MODEL.md
        - Traceability: architecture/TRACEABILITY.md
    - Evolution: architecture/evolution/README.md
- Projects:
    - Overview: projects/README.md
    - Applied CEA & AgTech:
        - Golden Greens: projects/golden-greens/README.md
        - Smart Greenhouse: projects/smart-greenhouse/README.md
        - CEA Local Server: projects/cea-local-server/README.md
        - CEA Multi-Loop SCADA: projects/cea-multi-loop-scada/README.md
        - SW_Station: projects/sw-station/README.md
        - Spatial Product System: projects/golden-greens-spatial-system/README.md
    - ERICA OS & Knowledge:
        - ERICA OS: projects/ericaos/README.md
        - Engineering Intelligence: projects/ericaos-engineering-intelligence/README.md
        - ERICA Library: projects/erica-library/README.md
        - Engineering Knowledge Hub: projects/engineering-knowledge-hub/README.md
        - Offline Knowledge Archive: projects/offline-knowledge-archive/README.md
        - Knowledge Graph Navigator: projects/knowledge-graph-navigator/README.md
    - Computation & AI:
        - UCKA: projects/unified-computational-knowledge-architecture/README.md
        - Algorithmic Seed Kernel: projects/algorithmic-seed-kernel/README.md
        - Seed NN: projects/seed-neural-engine/README.md
        - AI Model Routing: projects/ai-model-routing/README.md
        - Experimental Agent Lab: projects/experimental-agent-lab/README.md
    - Infrastructure & Systems:
        - ARM64 Workstation: projects/arm64-workstation/README.md
        - Alpine Edge Node: projects/alpine-edge-node/README.md
        - Sovereign Mesh: projects/sovereign-mesh/README.md
        - Observatory: projects/observatory/README.md
        - Edge Data Fabric: projects/edge-data-fabric/README.md
        - Industrial Runtime: projects/industrial-runtime/README.md
        - Deterministic Controller: projects/deterministic-controller/README.md
        - CAR-TWIN: projects/car-twin/README.md
        - ERICA Swarm: projects/erica-swarm/README.md
    - Adjacent Prototypes:
        - WishToken: projects/wishtoken/README.md
        - Security Engineering: projects/security-engineering/README.md
- Case Studies:
    - Overview: case-studies/README.md
    - CASE-001: case-studies/CASE-001/README.md
    - CASE-002: case-studies/CASE-002/README.md
    - CASE-003: case-studies/CASE-003/README.md
    - CASE-004: case-studies/CASE-004/README.md
    - CASE-005: case-studies/CASE-005/README.md
    - CASE-006: case-studies/CASE-006/README.md
    - CASE-007: case-studies/CASE-007/README.md
    - CASE-008: case-studies/CASE-008/README.md
    - CASE-009: case-studies/CASE-009/README.md
    - CASE-010: case-studies/CASE-010/README.md
    - CASE-011: case-studies/CASE-011/README.md
    - CASE-012: case-studies/CASE-012/README.md
    - CASE-013: case-studies/CASE-013/README.md
- Engineering:
    - Evidence & Claims:
        - Evidence Policy: docs/evidence/README.md
        - Competency Evidence Matrix: docs/evidence/COMPETENCY_EVIDENCE_MATRIX.md
        - Evidence Artifacts: evidence/README.md
        - Sanitized Security Research Portfolio: docs/SECURITY_RESEARCH_PORTFOLIO.md
        - Evidence Model: architecture/evidence/EVIDENCE_MODEL.md
        - Traceability: architecture/TRACEABILITY.md
    - Experiments, Measurements & Tests:
        - Experiments: experiments/README.md
        - Measurements: measurements/README.md
        - Test Assets: tests/README.md
    - Protocols & Schemas:
        - Protocols: protocols/README.md
        - Schema Index: schemas/README.md
    - Engineering Methods:
        - Method & Evidence Gates: docs/engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md
        - CEA Pilot Execution & Commissioning: docs/engineering/CEA_PILOT_EXECUTION_AND_COMMISSIONING.md
        - System Modeling & Method Engineering: docs/engineering/SYSTEM_MODELING_AND_METHOD_ENGINEERING.md
        - Deterministic Control: docs/engineering/DETERMINISTIC_CONTROL.md
        - Commercialization & Validation: docs/engineering/ENGINEERING_COMMERCIALIZATION_AND_VALIDATION.md
    - Governance & Publishing:
        - Governance Overview: docs/governance/README.md
        - Documentation Overview: docs/README.md
        - Repository Structure: docs/REPOSITORY_STRUCTURE.md
        - Publication Boundary: docs/PUBLICATION_BOUNDARY.md
        - Source Integration Register: docs/SOURCE_INTEGRATION_REGISTER.md
        - Document Metadata Contract: docs/governance/DOCUMENT_METADATA_CONTRACT.md
        - Project Candidate Register: docs/PROJECT_CANDIDATE_REGISTER.md
        - Wiki Guide: docs/governance/WIKI_GUIDE.md
        - SEP Repository Overview: sep-overview.md
    - Tooling:
        - Scripts: scripts/README.md
        - Repository Tooling: docs/governance/REPOSITORY_TOOLING.md
""",
    Loader=yaml.BaseLoader,
)

REQUIRED_FEATURES = {
    "navigation.sections",
    "navigation.expand",
    "navigation.indexes",
    "navigation.path",
}
FORBIDDEN_FEATURES = {"navigation.tabs", "navigation.tabs.sticky", "navigation.prune"}
GENERATED_ROUTES = {"index.md", "directory-tree.md", "sep-overview.md"}


def walk_nav(nodes):
    for entry in nodes:
        if not isinstance(entry, dict) or len(entry) != 1:
            raise ValueError(f"Invalid navigation entry: {entry!r}")
        for label, target in entry.items():
            if isinstance(target, str):
                yield label, target
            elif isinstance(target, list):
                yield from walk_nav(target)
            else:
                raise ValueError(f"Invalid navigation target for {label!r}: {target!r}")


def main() -> int:
    root_markdown = {path.name for path in ROOT.glob("*.md")}
    if root_markdown != {"README.md"}:
        unexpected = sorted(root_markdown - {"README.md"})
        missing = sorted({"README.md"} - root_markdown)
        if unexpected:
            print(f"ERROR: root Markdown must be filed under an owned directory: {unexpected}", file=sys.stderr)
        if missing:
            print("ERROR: required root README.md is missing.", file=sys.stderr)
        return 1

    data = yaml.load(CONFIG.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    actual_nav = data.get("nav")
    if actual_nav != EXPECTED_NAV:
        print("ERROR: mkdocs.yml navigation differs from the locked contract.", file=sys.stderr)
        print("Update mkdocs.yml and EXPECTED_NAV together.", file=sys.stderr)
        return 1

    top_labels = [next(iter(item)) for item in actual_nav]
    expected_top = ["Start", "Directory", "Library", "Foundations", "Architecture", "Projects", "Case Studies", "Engineering"]
    if top_labels != expected_top:
        print(f"ERROR: unexpected top-level navigation order: {top_labels}", file=sys.stderr)
        return 1

    routes = list(walk_nav(actual_nav))
    missing_routes = sorted({
        route for _, route in routes
        if route not in GENERATED_ROUTES
        and not route.startswith("library/")
        and not (ROOT / route).is_file()
    })
    if missing_routes:
        print("ERROR: navigation references missing source pages:", file=sys.stderr)
        for route in missing_routes:
            print(f"  - {route}", file=sys.stderr)
        return 1

    features = set(data.get("theme", {}).get("features", []))
    missing_features = REQUIRED_FEATURES - features
    forbidden_features = FORBIDDEN_FEATURES & features
    if missing_features or forbidden_features:
        if missing_features:
            print(f"ERROR: required navigation features missing: {sorted(missing_features)}", file=sys.stderr)
        if forbidden_features:
            print(f"ERROR: incompatible navigation features enabled: {sorted(forbidden_features)}", file=sys.stderr)
        return 1

    extra_css = set(data.get("extra_css", []))
    extra_javascript = set(data.get("extra_javascript", []))
    if "stylesheets/brand.css" not in extra_css:
        print("ERROR: book reader stylesheet is not registered in mkdocs.yml.", file=sys.stderr)
        return 1
    if "javascripts/book-layout.js" not in extra_javascript:
        print("ERROR: book reader layout script is not registered in mkdocs.yml.", file=sys.stderr)
        return 1
    missing_assets = [
        path for path in ("brand.css", "book-layout.js")
        if not (ROOT / "wiki-assets" / path).is_file()
    ]
    if missing_assets:
        print(f"ERROR: book reader source assets are missing: {missing_assets}", file=sys.stderr)
        return 1

    print(f"PASS: locked global navigation ({len(actual_nav)} top-level sections, {len(routes)} routes).")
    print("PASS: every repository-backed navigation route exists.")
    print("PASS: root contains only README.md as Markdown.")
    print("PASS: two-level book reader assets and configuration are present.")

    layout_script = (ROOT / "wiki-assets" / "book-layout.js").read_text(encoding="utf-8")
    if "sep-book-gutter" in layout_script:
        print("ERROR: obsolete spacer column remains in the book reader DOM.", file=sys.stderr)
        return 1
    if "const hasSectionNav = Boolean(selectedChildren && selectedChildren.children.length)" not in layout_script:
        print("ERROR: section navigation must be conditional on available child pages.", file=sys.stderr)
        return 1
    if "book.classList.add(\"has-section-nav\")" not in layout_script:
        print("ERROR: reader does not mark pages that require a second navigation rail.", file=sys.stderr)
        return 1
    if "book.append(chapters.panel, reader)" not in layout_script:
        print("ERROR: reader must render a single navigation rail when no child pages exist.", file=sys.stderr)
        return 1
    if "book.append(chapters.panel, section.panel, reader)" not in layout_script:
        print("ERROR: reader DOM order must be chapter navigation, section navigation, then document.", file=sys.stderr)
        return 1

    stylesheet = (ROOT / "wiki-assets" / "brand.css").read_text(encoding="utf-8")
    required_layout_rules = (
        "grid-template-columns: 11.75rem minmax(0, 1fr);",
        "grid-template-columns: 11.75rem 14rem minmax(0, 1fr);",
        "grid-template-columns: 10.5rem 12.5rem minmax(0, 1fr);",
        ".md-content__inner { width: 100%; max-width: none; margin: 0; padding: 0; }",
        "--sep-header-bg: #1b242b;",
        ".sep-status {",
    )
    missing_layout_rules = [rule for rule in required_layout_rules if rule not in stylesheet]
    if missing_layout_rules:
        print(f"ERROR: graphite reader layout rules are missing: {missing_layout_rules}", file=sys.stderr)
        return 1
    if "84ch" in stylesheet or ".sep-book-gutter" in stylesheet:
        print("ERROR: obsolete narrow reader width or spacer column remains in the stylesheet.", file=sys.stderr)
        return 1

    projects_index = (ROOT / "projects" / "README.md").read_text(encoding="utf-8")
    if "reviewed firmware source absent" in projects_index or "current runtime unverified" in projects_index:
        print("ERROR: project maturity notes remain embedded in plain list prose.", file=sys.stderr)
        return 1
    if "sep-status--review" not in projects_index or "sep-status--unverified" not in projects_index:
        print("ERROR: compact project maturity labels are missing.", file=sys.stderr)
        return 1
    print("PASS: conditional chapter navigation, graphite theme, and explicit maturity labels.")
    print("PASS: expanded navigation tree; no pruning.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
