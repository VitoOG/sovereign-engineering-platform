# Edge Data Fabric Architecture

Artifact Type: DATA-PLANE ARCHITECTURE

Maturity Status: DESIGN PROPOSAL. The source package is a requirements/reference design, not an integrated or production data-fabric runtime.

## 1. Purpose and system boundary

Edge Data Fabric (EDF) describes the movement, durable recording, synchronization and query of engineering data between device nodes, an edge gateway and central engineering services.

It is distinct from:
- **Sovereign Mesh:** network identity, connectivity, segmentation and constrained access;
- **Observatory:** telemetry ingestion, derived operational state and failure-detection signals;
- **ERICA Library / Smart Library:** preservation, extraction, provenance, reviewed knowledge and retrieval;
- **Deterministic Controller:** ownership of real-time state transitions, local permissives, safety and physical actuation.

EDF is a data-plane candidate. It is not a controller, network identity system, general document repository or authorization engine.

## 2. Six logical lanes

| Lane | Direction / content | Authority |
|---|---|---|
| Telemetry | Device measurements and observed states | Source/device identity and quality are retained |
| Event | Append-only records of state transitions and occurrences | Immutable event identity and provenance |
| Synchronization | Durable delivery between edge and central stores | Delivery state and acknowledgement |
| Query / analytics | Read views, dashboards, reports and derived aggregates | Rebuildable projections, not primary event facts |
| Command | Bounded, expiring requests toward a device | Separate restricted path; local controller remains authoritative |
| Knowledge / artifact | Versioned documents, firmware/config bundles, formulas and reports | Git/object store with content identity; not mixed into telemetry streams |

The lanes may share a transport or process, but they must retain different schemas, authorities, retention rules and failure semantics.

## 3. Minimum edge architecture

The proposed first deployment is one edge application/process with internal modules:

1. serial or fieldbus adapter;
2. parser and schema validator;
3. raw-frame preservation;
4. canonical event/measurement envelope;
5. SQLite event log;
6. durable outbox;
7. bounded batch-sync agent;
8. health/status endpoint.

Do not begin with a distributed database, Kubernetes, CRDT or mandatory broker cluster. Add MQTT only when real fan-out or multiple live subscribers justify it. WebSocket is a transient UI delivery mechanism, not a durable queue. Git/Syncthing/rclone-style transfer is for files and artifacts; do not synchronize an active SQLite database file as if it were a distributed DB.

## 4. Delivery semantics: at-least-once plus idempotent processing

The target guarantee is:

- source writes the event locally before attempting network delivery;
- edge creates a durable outbox row in the same local transaction as the event;
- sync agent sends bounded batches;
- receiver validates the envelope and inserts into the central event store under a unique `event_id`;
- receiver commits durable storage before returning application-level persisted acknowledgement;
- sender marks only acknowledged IDs as ACKED;
- retries may deliver the same event again; receiver returns `already_persisted` without creating another logical event.

Do not claim exactly-once transport. The reliability model is at-least-once delivery with an idempotent consumer and durable deduplication.

### 4.1 Outbox states

`PENDING → IN_FLIGHT → ACKED`

Additional states: `RETRY_WAIT`, `REJECTED`, `QUARANTINED`.

Required bookkeeping includes `event_id`, creation time, attempt count, next retry time, lease owner/expiry, last error, acknowledgement time and batch/correlation ID. On process restart, expired IN_FLIGHT leases are made eligible for retry.

### 4.2 Acknowledgement levels

Do not collapse these into one generic success boolean:

1. **Received:** the receiving process obtained the bytes.
2. **Persisted:** the event was durably committed.
3. **Processed:** downstream projections/analytics were updated.
4. **Replicated / backed up:** a secondary or backup copy was confirmed.

Only Persisted acknowledgement closes the sender outbox. Backup and replication are separate evidence and recovery workflows.

## 5. Retry, quarantine and replay

- Use bounded exponential backoff with jitter for transient network, 429 and server errors.
- Schema, authentication and permanent 4xx failures should be rejected or quarantined with a reason; do not retry forever.
- Do not silently delete pending events when retry counts grow.
- Preserve raw payload/frame and parser error for invalid inputs, subject to retention and data policy.
- Maintain per-source sequence/cursor and event-level acknowledgement; a single global watermark is insufficient when sources have independent progress.
- Rebuild projections from the immutable event log where possible.
- Replay must preserve original event identity and distinguish replay time from event time.

Retry intervals and queue limits are deployment parameters to be characterized, not constants invented in this architecture.

## 6. Event and measurement envelope

A canonical event should identify:
- event ID and event type/schema version;
- source node/device/channel and boot/session identity;
- source sequence and event timestamp semantics;
- observed value/unit where applicable;
- quality/validity and calibration identity;
- configuration and firmware revision;
- receive/ingest time, correlation ID and provenance;
- raw frame or source-artifact reference where available.

Current state, alarms and dashboards are projections or additional events. They must not overwrite the append-only source record.

The machine-readable transport contract is [schemas/event-envelope.schema.json](../../schemas/event-envelope.schema.json). It separates the stable `event_id`, producer identity (`node_id`, `device_id`, `boot_id`, `sequence`), producer event time, first receiver time, clock synchronization/uncertainty and the domain payload. `occurred_at` may be null when the producer has no defensible wall clock; `received_at` is set by the first receiver and must not be substituted for producer time. Sequence is scoped to a producer boot/session and does not establish a global total order.

The envelope does not replace a domain measurement schema. Measurement payloads should reference the [Measurement Record schema](../../schemas/measurement-record.schema.json) or a versioned domain-specific contract. Event and measurement records remain immutable source facts; current state is a separately derived projection.

## 7. Command lane and physical authority

Telemetry is information about observed behavior. A command is a request to change behavior. They must not share an unrestricted generic endpoint.

A command must carry a unique command ID, fixed allowlisted action, bounded schema-validated parameters, issue/expiry time, issuer and authorization context, expected state/config revision, correlation ID and reason. The execution result is a separate lifecycle event.

Repeated command IDs must not cause repeated physical execution. Expired commands are rejected. Pending remote commands must not accumulate while offline and surprise the system when connectivity returns.

The proposed path is:

`UI / AI ADVISOR → POLICY + API VALIDATION → EDGE COMMAND GATE → MCU PARSER → LOCAL STATE MACHINE → INTERLOCK / SAFETY → ACTUATOR`

The MCU/local controller may reject any command based on local state or safety conditions. No server, edge service, AI or remote operator may bypass independent hardware protection.

## 8. Failure and recovery cases

The upstream verification plan identifies the following scenarios as mandatory candidates for testing:

- serial cable removal and reconnect;
- edge process restart before synchronization;
- central node offline while edge continues to collect;
- HTTP response lost after central commit;
- sync agent killed with IN_FLIGHT rows;
- MQTT restart if MQTT is deployed;
- node clock skew;
- storage exhaustion;
- invalid/expired credentials;
- repeated command ID;
- command arriving after expiry;
- simultaneous loss of central workstation, mesh and AI.

Expected local behavior is source-dependent: edge persists observations within its storage budget; MCU retains independent local control/safety; remote commands are blocked when the authority path is unavailable. Disk-full behavior, retention and alarm thresholds require a deployment decision and test.

## 9. Verification and acceptance

A complete event trace should be auditable:

`MCU FRAME → RAW FRAME → EVENT ID → OUTBOX ROW → HTTP BATCH → CENTRAL EVENT → MEASUREMENT PROJECTION → UI / EXPORT`

At each stage compare identity, value, units, source, timestamp, sequence, schema and status. Backup acceptance requires restore into a separate staging store, integrity checks, event-ID/count comparison, outbox-state review and controlled replay.

This architecture has no demonstrated end-to-end implementation, measured throughput, retention validation or production deployment in the source materials reviewed.

## 10. Provenance

Source: SRC-CEA-ARCH-001, baseline `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc`.

- `CEA/EDGE-DATA-FABRIC/releases/v0.1/00_CONCEPT_AND_STATUS.md`, blob `508f7c7fa50808ce9a63015744476f7db79ad8a1`
- `CEA/EDGE-DATA-FABRIC/releases/v0.1/01_REFERENCE_ARCHITECTURE.md`, blob `e8733dfac8948b9e80016a069aba3661be0f7d24`
- `CEA/EDGE-DATA-FABRIC/releases/v0.1/03_SYNC_MECHANICS.md`, blob `3a02daf9d37b865ef10a4dcf76535dbe9e771be6`
- `CEA/EDGE-DATA-FABRIC/releases/v0.1/05_COMMAND_AND_SAFETY.md`, blob `0b795373379071f20ea3e85ee67b6d52e43fa263`
- `CEA/EDGE-DATA-FABRIC/releases/v0.1/09_VERIFICATION_PLAN.md`, blob `8535598c19124c3d622cbf70337359eb963a5632`
