from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft7Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"
FIXTURES = ROOT / "tests" / "fixtures"


class ContractSchemaTests(unittest.TestCase):
    def load_json(self, path: Path):
        return json.loads(path.read_text(encoding="utf-8"))

    def validate_fixture(self, schema_name: str, fixture_name: str) -> None:
        schema = self.load_json(SCHEMAS / schema_name)
        fixture = self.load_json(FIXTURES / fixture_name)
        Draft7Validator.check_schema(schema)
        Draft7Validator(schema, format_checker=FormatChecker()).validate(fixture)

    def test_event_envelope_fixture(self):
        self.validate_fixture("event-envelope.schema.json", "event-envelope.valid.json")

    def test_measurement_record_fixture(self):
        self.validate_fixture("measurement-record.schema.json", "measurement-record.valid.json")

    def test_training_run_fixture(self):
        self.validate_fixture("training-run.schema.json", "training-run.valid.json")

    def test_promotion_decision_fixture(self):
        self.validate_fixture("promotion-decision.schema.json", "promotion-decision.valid.json")

    def test_event_sequence_must_be_non_negative(self):
        schema = self.load_json(SCHEMAS / "event-envelope.schema.json")
        fixture = self.load_json(FIXTURES / "event-envelope.invalid.json")
        validator = Draft7Validator(schema, format_checker=FormatChecker())
        self.assertFalse(validator.is_valid(fixture))

    def test_document_metadata_registry_matches_schema(self):
        schema = self.load_json(SCHEMAS / "document-metadata.schema.json")
        registry = self.load_json(ROOT / "docs" / "governance" / "document-metadata.registry.json")
        Draft7Validator.check_schema(schema)
        Draft7Validator(schema, format_checker=FormatChecker()).validate(registry)

    def test_verified_metadata_requires_evidence(self):
        schema = self.load_json(SCHEMAS / "document-metadata.schema.json")
        registry = self.load_json(ROOT / "docs" / "governance" / "document-metadata.registry.json")
        record = copy.deepcopy(registry["documents"][0])
        record["maturity_status"] = "VERIFIED"
        record["verification_level"] = "FILE-VERIFIED"
        record["evidence_refs"] = []
        validator = Draft7Validator(schema["definitions"]["document_metadata"])
        self.assertFalse(validator.is_valid(record))


if __name__ == "__main__":
    unittest.main()
