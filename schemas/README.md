# Schemas

Artifact Type: SCHEMA INDEX

Maturity Status: DESIGN

Eleven DESIGN-level schemas are maintained here:

- [policy.schema.json](policy.schema.json)
- [command.schema.json](command.schema.json)
- [telemetry.schema.json](telemetry.schema.json)
- [state.schema.json](state.schema.json)
- [evidence.schema.json](evidence.schema.json)
- [recovery-event.schema.json](recovery-event.schema.json)
- [event-envelope.schema.json](event-envelope.schema.json) — transport-level event identity, source, time and payload boundary.
- [measurement-record.schema.json](measurement-record.schema.json) — raw/transformed values, calibration, quality, validity, freshness and uncertainty.
- [training-run.schema.json](training-run.schema.json) — reproducibility record for one model-training execution.
- [promotion-decision.schema.json](promotion-decision.schema.json) — reviewed model promotion/rejection/hold/rollback decision.
- [document-metadata.schema.json](document-metadata.schema.json) — independent metadata axes and evidence gating for registered documents.

These schemas define contracts, not deployed producers, validators in every subsystem, physical measurement accuracy, model quality or authority to execute commands. The GitHub Actions workflow runs the repository schema tests and metadata registry validator.
