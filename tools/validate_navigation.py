#!/usr/bin/env python3
"""Fail the documentation build if the global navigation contract drifts."""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "mkdocs.yml"

# Exact labels, order and routes are intentional. Add new documents to the
# generated per-source Contents pages and Directory Tree; change this contract
# only by design.
EXPECTED_NAV = [
    {"Start": "index.md"},
    {"Directory": "directory-tree.md"},
    {"Library": [
        {"Overview": "library/index.md"},
        {"CEA & CPBS": [
            {"CEA Source Archive": "library/cea-source-archive/index.md"},
            {"CEA Contents": "library/cea-source-archive/contents.md"},
            {"SW_Station": "library/sw-station/index.md"},
            {"SW_Station Contents": "library/sw-station/contents.md"},
            {"Spatial Product System": "library/spatial-product-system/index.md"},
            {"Spatial Contents": "library/spatial-product-system/contents.md"},
        ]},
        {"Engineering Software": [
            {"Engineering Knowledge Hub": "library/engineering-knowledge-hub/index.md"},
            {"Knowledge Hub Contents": "library/engineering-knowledge-hub/contents.md"},
            {"Multilingual Website": "library/engineering-website/index.md"},
            {"Website Contents": "library/engineering-website/contents.md"},
        ]},
        {"Commercialization": [
            {"Business Research": "library/business-research/index.md"},
            {"Business Contents": "library/business-research/contents.md"},
        ]},
        {"Research & Profile": [
            {"Neural & Quantum Research": "library/neural-quantum-research/index.md"},
            {"Research Contents": "library/neural-quantum-research/contents.md"},
            {"Professional Profile & CV": "library/professional-profile/index.md"},
            {"Profile Contents": "library/professional-profile/contents.md"},
        ]},
    ]},
    {"Architecture": [
        {"Overview": "architecture/README.md"},
        {"CPS Control Loop": "architecture/cps/CPS_CONTROL_LOOP.md"},
        {"Layer Contracts": "architecture/LAYER_CONTRACTS.md"},
        {"Evidence Model": "architecture/evidence/EVIDENCE_MODEL.md"},
        {"Failure & Recovery": "architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md"},
        {"AI Authority Contract": "architecture/security/AI_AUTHORITY_CONTRACT.md"},
        {"Threat Model": "architecture/security/THREAT_MODEL.md"},
        {"Traceability": "architecture/TRACEABILITY.md"},
    ]},
    {"Projects": [
        {"Overview": "projects/README.md"},
        {"ERICA OS": "projects/ericaos/README.md"},
        {"Smart Greenhouse": "projects/smart-greenhouse/README.md"},
        {"Golden Greens": "projects/golden-greens/README.md"},
        {"Industrial Runtime": "projects/industrial-runtime/README.md"},
        {"ERICA Library": "projects/erica-library/README.md"},
        {"Edge Data Fabric": "projects/edge-data-fabric/README.md"},
        {"Sovereign Mesh": "projects/sovereign-mesh/README.md"},
        {"Offline Knowledge Archive": "projects/offline-knowledge-archive/README.md"},
    ]},
    {"Case Studies": [
        {"Overview": "case-studies/README.md"},
        {"CASE-001 — ARM64 Workstation": "case-studies/CASE-001/README.md"},
        {"CASE-002 — ERICA OS": "case-studies/CASE-002/README.md"},
        {"CASE-003 — Deterministic Controller": "case-studies/CASE-003/README.md"},
        {"CASE-004 — Sovereign Mesh": "case-studies/CASE-004/README.md"},
        {"CASE-005 — Smart Greenhouse": "case-studies/CASE-005/README.md"},
        {"CASE-006 — Smart Warehouse": "case-studies/CASE-006/README.md"},
        {"CASE-007 — Observatory": "case-studies/CASE-007/README.md"},
        {"CASE-008 — Civilizational Model": "case-studies/CASE-008/README.md"},
        {"CASE-009 — CAR-TWIN": "case-studies/CASE-009/README.md"},
        {"CASE-010 — Industrial Runtime": "case-studies/CASE-010/README.md"},
    ]},
    {"Reference": [
        {"Foundations": [
            {"Documentation Overview": "docs/README.md"},
            {"Terminology": "docs/foundations/TERMINOLOGY.md"},
            {"Deterministic Control": "docs/engineering/DETERMINISTIC_CONTROL.md"},
            {"Project Candidate Register": "docs/PROJECT_CANDIDATE_REGISTER.md"},
        ]},
        {"SEP Source & Governance": [
            {"Repository Overview": "sep-overview.md"},
            {"Architecture": "ARCHITECTURE.md"},
            {"Competency Evidence Matrix": "COMPETENCY_EVIDENCE_MATRIX.md"},
            {"Qualification Map": "PROFESSIONAL_ENGINEERING_QUALIFICATION_MAP.md"},
            {"Portfolio Snapshot": "PORTFOLIO_MASTER_SNAPSHOT.md"},
            {"Wiki Guide": "WIKI_GUIDE.md"},
        ]},
    ]},
]

REQUIRED_FEATURES = {
    "navigation.tabs",
    "navigation.tabs.sticky",
    "navigation.sections",
    "navigation.expand",
    "navigation.path",
}
FORBIDDEN_FEATURES = {"navigation.prune"}


def main() -> int:
    data = yaml.load(CONFIG.read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    actual_nav = data.get("nav")
    if actual_nav != EXPECTED_NAV:
        print("ERROR: mkdocs.yml navigation differs from the locked contract.", file=sys.stderr)
        print("Update the navigation contract deliberately; content updates belong in source files.", file=sys.stderr)
        return 1

    features = set(data.get("theme", {}).get("features", []))
    missing = REQUIRED_FEATURES - features
    forbidden = FORBIDDEN_FEATURES & features
    if missing or forbidden:
        if missing:
            print(f"ERROR: required navigation features missing: {sorted(missing)}", file=sys.stderr)
        if forbidden:
            print(f"ERROR: incompatible navigation features enabled: {sorted(forbidden)}", file=sys.stderr)
        return 1

    print(f"PASS: locked global navigation ({len(EXPECTED_NAV)} top-level sections), labels, order and routes.")
    print("PASS: expanded navigation tree; no pruning.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
