# Data Architecture

Artifact Type: ARCHITECTURE INDEX

Maturity Status: DESIGN

- [Edge Data Fabric Architecture](EDGE_DATA_FABRIC_ARCHITECTURE.md) defines the six data lanes, outbox/inbox delivery semantics, acknowledgements, retry/replay and command boundary.
- [Event Envelope Schema](../../schemas/event-envelope.schema.json) defines the transport-level event identity, producer sequence, source/receiver time, clock quality and domain payload.
- [Measurement Record Schema](../../schemas/measurement-record.schema.json) defines the domain-specific measurement representation. It is separate from the transport envelope.

Transport, measurement and semantic knowledge remain separate contracts. Receipt or persistence of an event does not establish the validity of a measurement, a state transition or a physical action.
