# CEA Multi-Loop SCADA Reference Implementation

Document ID: SEP-CEA-SCADA-001
Version: 0.1.0
Review Date: 2026-12-30

Artifact Type: CEA / CPBS SUPERVISORY CONTROL APPLICATION PROTOTYPE
Source ID: SRC-CEA-SCADA-001
Maturity Status: SOURCE CODE PRESENT / SIMULATION-ORIENTED PROTOTYPE / SECURITY AND TEST ACCEPTANCE OPEN
Execution Evidence: STATIC SOURCE REVIEW ONLY; NO TEST OR RUNTIME EXECUTION CLAIMED

## 1. System role and boundary

This project is a CEA supervisory-control application prototype with a browser dashboard, REST API, WebSocket event surface, multi-rate processing loops, state-transition model, sensor-processing layer, device registry/command queue, alerts, scenarios and audit-oriented records.

It is a separate application lineage. It is not the Smart Greenhouse Controller profile, the CEA Local Server, SW_Station firmware, or the deterministic embedded controller. Similar CEA domain objects do not imply shared firmware, schemas, device identities, physical interfaces or runtime state.

The reviewed implementation is simulation-oriented. It is not a commissioned SCADA installation and is not approved to command physical equipment.

## 2. Source-inspected software structure

| Layer | Observed implementation | Status |
|---|---|---|
| Operator UI | React/TypeScript application with dashboard and a visual system view | SOURCE PRESENT |
| API backend | NestJS application with REST controller and service | SOURCE PRESENT |
| Live event surface | Socket.IO/WebSocket gateway with device, state and scenario event handlers | SOURCE PRESENT |
| Multi-rate processing | Fast, medium and slow loop scheduler | SOURCE PRESENT |
| State model | Explicit system-state enumeration and transition engine | SOURCE PRESENT |
| Sensor processing | In-memory readings, validation/processing and derived status | SOURCE PRESENT |
| Device management | In-memory device registry and command queue | SOURCE PRESENT |
| Simulation | Synthetic device and sensor readings | SOURCE PRESENT |
| Alerts/scenarios | Application-level alert and scenario modules | SOURCE PRESENT |
| Audit-oriented records | Application audit module | SOURCE PRESENT; durability not established |
| Persistence | Container configuration declares database/cache services, but reviewed backend source does not establish application integration | NOT VERIFIED |
| Physical I/O drivers | No confirmed Modbus, MQTT, serial, GPIO or device driver adapter in the reviewed backend package/source | NOT PRESENT IN REVIEWED PATH |
| Tests/CI | No test source files or workflow found in the reviewed project tree | NOT FOUND |

## 3. Multi-rate loops and state model

The source describes three supervisory processing rates:

| Loop | Declared interval | Intended role |
|---|---:|---|
| Fast | 5 seconds | Frequent sensor/status processing and near-term control evaluation |
| Medium | 5 minutes | Process and cultivation-state evaluation |
| Slow | 1 hour | Longer-horizon trends and supervisory evaluation |

These are declared software loop periods, not verified end-to-end control latency or physical response guarantees.

The state model includes DAY, NIGHT, VEGETATIVE, GENERATIVE, STRESS, IDLE and EMERGENCY states, with explicit transition logic and transition-history fields.

The presence of named states and a transition table does not establish that the guards are complete, mutually exclusive, safe for every process, or proven against all concurrent event sequences. State ownership, persistence, restart recovery and version compatibility require separate validation.

## 4. Sensor and device path

The inspected source uses an in-memory sensor-processing and device-management path:

**SIMULATED / SUBMITTED READING → PROCESSING → IN-MEMORY STATE → APPLICATION EVENT / ALERT**

The device manager maintains device records and a command queue. In the reviewed execution path, processing a device command updates application-side device state/status and records command completion; no physical driver invocation or independent physical feedback path was identified.

A simulator produces generated sensor values. This supports UI, state and scenario development, but simulator output is not calibrated instrumentation or evidence of greenhouse conditions.

A repeated registration of the same climate-device identifier was found in the default device initialization path. Because the registry uses an identifier-keyed map, the later registration can replace the earlier record. This is a static source finding, not a reproduced runtime failure.

## 5. Network and authority boundary

The backend exposes REST endpoints and WebSocket event handlers for operations including device commands and state transitions.

In the reviewed controller/gateway paths:

- No authentication or authorization guard was identified.
- The WebSocket gateway configuration permits wildcard origin.
- Client-originated events can reach device-command and state-transition handlers.
- The reviewed code does not establish a per-principal capability check, target-specific command policy, command expiry/lease, anti-replay contract or independent physical interlock.

These are material blockers for any network exposure or physical-control role. The finding is bounded to the inspected files; it is not a complete penetration test or exhaustive security assessment.

Do not expose the current gateway beyond a controlled development environment. Do not connect its command handlers directly to real actuators.

## 6. Persistence and deployment reconciliation

The project contains container/deployment configuration for supporting services. The reviewed backend package and source do not show matching database/cache client integration or durable application repositories.

The project therefore cannot be described as having persistent device state, durable command history, a reliable event journal, or recoverable scenario execution based solely on the deployment scaffold.

Likewise, source-level audit records do not imply tamper-resistant or durable audit storage. Restart behavior, event ordering, idempotency, backup/restore and partial-failure recovery remain open.

## 7. Verification status

This review inspected the project README, architecture and implementation summary, backend package manifest, NestJS controllers/gateway/service, state and loop engines, device manager, sensor processor, simulator, scenario and audit modules, frontend entry points, Docker configuration and complete project tree at a pinned source revision.

The project tree contained no test source files and no CI workflow at that revision. Jest/test configuration in a package manifest is not evidence that tests exist or passed.

The upstream project narrative includes production-readiness, device-count, throughput and hardware-integration claims. Those claims were not corroborated by the reviewed source or independent measurements and are not adopted by this SEP profile.

No runtime build, automated test, load test, security test, device integration, hardware-in-the-loop, commissioning or field validation was performed in this review.

## 8. Required engineering gates before wider use

1. Reconcile system requirements, source documentation and actual code into one versioned status record.
2. Add authenticated principals and target/operation-specific authorization to REST and WebSocket paths.
3. Replace wildcard origins with an explicit allowlist; define secure transport, credential handling and session lifecycle.
4. Validate every event against versioned schemas, bounds, units, expiry and device identity.
5. Separate command request, authorization, queued state, driver acceptance, execution and independently observed physical effect.
6. Implement hardware drivers behind typed adapters with timeouts, retries, idempotency and fault isolation.
7. Keep local deterministic controller interlocks and watchdogs independent from the supervisory service.
8. Add durable state/event persistence, transaction boundaries, outbox/replay semantics and restart recovery.
9. Resolve duplicate device registration and add registry invariants.
10. Add deterministic unit, state-transition, concurrency, API, WebSocket, negative-security and recovery tests.
11. Validate in simulation first, then use an isolated hardware bench with independent measurement and explicit stop criteria.
12. Establish reproducible throughput/latency measurements before making capacity claims.

## 9. Relationship to the CEA architecture

The project is a supervisory application candidate. The target control authority remains:

**SENSORS → VALIDATION → EXPLICIT STATE → DETERMINISTIC LOCAL CONTROLLER → SAFETY INTERLOCKS → ACTUATORS → PHYSICAL FEEDBACK**

A future supervisory request may enter a deterministic policy/controller boundary. The SCADA service itself must not become the sole safety authority.

Related references:

- [CEA / CPBS Reference Architecture](../../architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
- [Measurement and Instrumentation Reference](../../architecture/cps/MEASUREMENT_AND_INSTRUMENTATION_REFERENCE.md)
- [Smart Greenhouse Controller](../smart-greenhouse/README.md)
- [CEA Local Server Runtime](../cea-local-server/README.md)
- [SW_Station](../sw-station/README.md)

## 10. Provenance

Source baseline: `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc`.

Key source artefacts are pinned under SRC-CEA-SCADA-001 in the [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md). The source code remains outside SEP. This public profile contains a sanitized architecture and evidence summary; it does not expose private source-repository names or internal source paths.
