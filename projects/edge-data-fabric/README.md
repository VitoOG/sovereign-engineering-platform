# Edge Data Fabric

Artifact Type: SHARED INFRASTRUCTURE / DATA-PLANE ARCHITECTURE

Project Status: DESIGN

Maturity Status: DESIGN PROPOSAL / NOT IMPLEMENTED AS AN INTEGRATED DATA-FABRIC RUNTIME

Parent architecture: [L0-L6 contracts](../../architecture/LAYER_CONTRACTS.md)

## System Role

Edge Data Fabric is the data-plane architecture for durable local acquisition, event recording, synchronization and query across device nodes, an edge gateway and central engineering services.

It is distinct from:
- Sovereign Mesh (connectivity, identity-aware access and constrained network paths);
- Observatory (telemetry interpretation, state construction and health/failure signals);
- ERICA Library / Smart Library (source preservation, extraction, provenance and approved knowledge);
- deterministic control (local physical state, interlocks and actuation).

It is not a production runtime, broker cluster, distributed database or physical control plane.

## Six Logical Lanes

| Lane | Responsibility | Authority |
|---|---|---|
| Telemetry | Device measurements and observed states | Source/device identity, units, quality and timestamps retained |
| Event | Append-only records of state transitions and occurrences | Stable event identity and provenance |
| Synchronization | Durable delivery between edge and central stores | Delivery state and acknowledgement |
| Query / analytics | Read views, dashboards, reports and aggregates | Rebuildable projections, not primary event facts |
| Command | Bounded expiring requests toward devices | Separate restricted path; local controller remains authoritative |
| Knowledge / artifact | Versioned documents, firmware/config bundles, formulas and reports | Git/object store/content identity, not mixed into telemetry streams |

The lanes may share a process or transport but must preserve separate schemas, ownership, retention and failure semantics.

## Minimum First Deployment

The source proposal recommends one edge application/process with internal modules:
1. serial or fieldbus adapter;
2. parser and schema validator;
3. raw-frame preservation;
4. canonical event/measurement envelope;
5. SQLite event log;
6. durable outbox;
7. bounded batch-sync agent;
8. health/status endpoint.

Do not begin with distributed multi-master databases, CRDT-based control merging, Kubernetes or a mandatory broker cluster. Add MQTT when multiple live subscribers or fan-out justify it. WebSocket is transient UI delivery, not a durable queue. File-sync tools are for documents and artifacts, not active SQLite files.

## Delivery Semantics

The target guarantee is **at-least-once delivery with idempotent processing**, not exactly-once transport.

- Persist the event locally before network delivery.
- Create event/outbox rows transactionally.
- Use unique `event_id` and receiver-side deduplication.
- Commit to central durable storage before returning application-level Persisted ACK.
- Close an edge outbox row only for an acknowledged ID.
- Replay pending events without changing their identity.

Outbox states: `PENDING → IN_FLIGHT → ACKED`; additional `RETRY_WAIT`, `REJECTED`, `QUARANTINED`. Lease expiry recovers abandoned IN_FLIGHT rows.

Received, Persisted, Processed and Replicated/Backed-up acknowledgements are distinct. Retry transient network/429/5xx errors with bounded backoff and jitter; quarantine permanent schema/auth failures with a visible reason. Never silently delete pending events.

## Source and State Contract

Events preserve event ID/type/schema version, source node/device/channel and boot identity, source sequence, event time semantics, value/unit, quality/calibration, config/firmware revision, receive/ingest time and provenance.

Current state, alarms and dashboards are projections or additional events. They do not overwrite immutable source records.

Per-source cursors and event-level acknowledgement are required where sources progress independently. Replay rebuilds projections from the immutable event log when possible. Clock skew is recorded; per-source sequence remains distinct from wall-clock ordering.

## Command Boundary

Telemetry describes observations. Commands request a change. They must not be represented by an unrestricted generic JSON endpoint.

A command requires unique identity, allowlisted action, bounded schema-validated parameters, issue/expiry time, issuer/authorization context, expected state/config revision and correlation ID. Repeated IDs must not cause repeated physical execution; expired commands are rejected. Stale remote commands must not queue offline and execute unexpectedly after reconnection.

The data fabric does not own command authority. The local MCU/controller may reject requests based on process state and interlocks. See [Measurement and Dosing Contract](../../architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md) and [AI Authority Contract](../../architecture/security/AI_AUTHORITY_CONTRACT.md).

## Verification Requirements

Candidate fault tests include serial disconnect, edge restart before sync, central outage, response loss after central commit, sync-agent crash with leased rows, broker restart if present, clock skew, disk exhaustion, invalid/expired credentials, repeated command ID and expired command.

An end-to-end trace should reconcile:

`MCU FRAME → RAW FRAME → EVENT ID → OUTBOX → BATCH → CENTRAL EVENT → PROJECTION → UI / EXPORT`

Backup acceptance requires restore into a separate staging store, integrity checks, event count/identity reconciliation, outbox review and controlled replay.

## Current Maturity

The reviewed private `formulas/CEA/EDGE-DATA-FABRIC/releases/v0.1` source is a design/requirements package. It does not demonstrate an integrated durable edge runtime, live connectors, measured throughput, operational retention or successful fault-injection campaign.

## Source Provenance

Private source `vitoldsvisvaldis-bit/formulas`, main `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc`:
- `00_CONCEPT_AND_STATUS.md`: `508f7c7fa50808ce9a63015744476f7db79ad8a1`
- `01_REFERENCE_ARCHITECTURE.md`: `e8733dfac8948b9e80016a069aba3661be0f7d24`
- `03_SYNC_MECHANICS.md`: `3a02daf9d37b865ef10a4dcf76535dbe9e771be6`
- `05_COMMAND_AND_SAFETY.md`: `0b795373379071f20ea3e85ee67b6d52e43fa263`
- `09_VERIFICATION_PLAN.md`: `8535598c19124c3d622cbf70337359eb963a5632`
