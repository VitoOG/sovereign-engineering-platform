#!/usr/bin/env python3
"""Validate the registered SEP document metadata and its local traceability."""
from __future__ import annotations

import json
import sys
from pathlib import Path, PurePosixPath

from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "document-metadata.schema.json"
REGISTRY_PATH = ROOT / "docs" / "governance" / "document-metadata.registry.json"
SOURCE_REGISTER = ROOT / "docs" / "SOURCE_INTEGRATION_REGISTER.md"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    schema = load_json(SCHEMA_PATH)
    registry = load_json(REGISTRY_PATH)
    Draft7Validator.check_schema(schema)
    errors = sorted(Draft7Validator(schema).iter_errors(registry), key=lambda error: list(error.path))
    if errors:
        for error in errors:
            location = "/".join(str(part) for part in error.path) or "<root>"
            print(f"ERROR: metadata schema violation at {location}: {error.message}", file=sys.stderr)
        return 1

    source_text = SOURCE_REGISTER.read_text(encoding="utf-8")
    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    for record in registry["documents"]:
        document_id = record["document_id"]
        document_path = record["document_path"]
        if document_id in seen_ids:
            print(f"ERROR: duplicate document_id: {document_id}", file=sys.stderr)
            return 1
        if document_path in seen_paths:
            print(f"ERROR: duplicate document_path: {document_path}", file=sys.stderr)
            return 1
        seen_ids.add(document_id)
        seen_paths.add(document_path)

        relative = PurePosixPath(document_path)
        if relative.is_absolute() or ".." in relative.parts:
            print(f"ERROR: unsafe document path: {document_path}", file=sys.stderr)
            return 1
        target = (ROOT / Path(*relative.parts)).resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            print(f"ERROR: document path escapes repository: {document_path}", file=sys.stderr)
            return 1
        if not target.is_file():
            print(f"ERROR: registered document does not exist: {document_path}", file=sys.stderr)
            return 1

        for source_ref in record["source_refs"]:
            if f"| {source_ref} |" not in source_text:
                print(f"ERROR: unknown source_ref {source_ref} in {document_id}", file=sys.stderr)
                return 1
        for evidence_ref in record["evidence_refs"]:
            evidence_path = (ROOT / evidence_ref).resolve()
            try:
                evidence_path.relative_to(ROOT.resolve())
            except ValueError:
                print(f"ERROR: evidence path escapes repository: {evidence_ref}", file=sys.stderr)
                return 1
            if not evidence_path.is_file():
                print(f"ERROR: evidence record does not exist: {evidence_ref}", file=sys.stderr)
                return 1

    print(f"PASS: {len(registry['documents'])} registered metadata records validated.")
    print("PASS: repository paths, source references and evidence references are traceable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
