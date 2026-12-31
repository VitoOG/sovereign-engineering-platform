# Tests

Artifact Type: TEST INDEX

Maturity Status: DESIGN / TEST IMPLEMENTATION

The repository test suite validates machine-readable design contracts and selected negative cases. `test_contract_schemas.py` covers the Event Envelope, Measurement Record, Training Run, Promotion Decision and registered Document Metadata schemas using positive and negative fixtures.

The tests establish schema and registry conformance only. They do not establish measurement accuracy, chemistry-model validity, model quality, producer interoperability, durable event delivery, hardware behavior or physical safety. Test results are valid only for the exact revision and CI run in which they execute.

The GitHub Actions workflow runs the schema test suite and the document metadata traceability validator.
