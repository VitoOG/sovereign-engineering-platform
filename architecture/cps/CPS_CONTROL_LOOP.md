# CPS Control Loop

Artifact Type: SPEC
Maturity Status: DESIGN

This document supersedes prior informal telemetry-direction statements. See [docs/foundations/TERMINOLOGY.md](../../docs/foundations/TERMINOLOGY.md) for term definitions.

## Canonical Flow

```mermaid
flowchart TD
    PW[PHYSICAL WORLD] --> SN[SENSORS]
    SN --> AQ[ACQUISITION]
    AQ --> VA[VALIDATION]
    VA --> SE[STATE ESTIMATION]
    SE --> DC[DETERMINISTIC CONTROL]
    DC --> AC[ACTUATION]
    AC --> PW
```

Telemetry is not a single point in this loop. It is emitted by multiple stages concurrently with their normal function:

```mermaid
flowchart TD
    SN[SENSORS] -->|Sensor Telemetry| OBS[OBSERVATORY]
    AQ[ACQUISITION] -->|Acquisition Telemetry| OBS
    VA[VALIDATION] -->|Validation Telemetry| OBS
    SE[STATE ESTIMATION] -->|State Telemetry| OBS
    DC[DETERMINISTIC CONTROL] -->|Control Telemetry| OBS
    DC -->|Actuator Command Telemetry| OBS
    AC[ACTUATION] -->|Actuator Feedback Telemetry| OBS
    SVC[SYSTEM / SERVICES] -->|System Telemetry| OBS
    SEC[SECURITY LAYER] -->|Security Telemetry| OBS
    AI[AI / AGENT] -->|AI Telemetry| OBS
```

## Telemetry Taxonomy

| Telemetry Class | Emitted By | Describes |
|---|---|---|
| Sensor Telemetry | Sensors | Raw physical readings |
| Acquisition Telemetry | Acquisition | Sampling rate, dropped samples, timing |
| Validation Telemetry | Validation | Accept/reject decisions, out-of-range flags |
| State Telemetry | State Estimation | Current state or state estimate values |
| Control Telemetry | Deterministic Control | FSM state, active policy, control timing |
| Actuator Command Telemetry | Deterministic Control | Commands issued to actuators |
| Actuator Feedback Telemetry | Actuation / Sensors | Confirmed physical effect of a command |
| System/Service Telemetry | Edge services | Process health, resource usage |
| Security Telemetry | Security layer | AuthN/AuthZ events, policy denials |
| AI/Agent Telemetry | AI/Agent | Requests, plans, capability resolutions |

## Feedback Flow

Actuator Feedback Telemetry is re-observed as a new Sensor Telemetry cycle. It closes the loop by allowing State Estimation to confirm whether Actuation produced the expected physical result. This is a closed-loop correction path, not a separate architecture.

```mermaid
flowchart LR
    AC[ACTUATION] --> PW[PHYSICAL WORLD]
    PW --> SN[SENSORS]
    SN --> FT[Feedback Telemetry]
    FT --> SE[STATE ESTIMATION]
```

## State Ownership

- State Estimation owns the computed State/State Estimate for its scope.
- Deterministic Control reads State/State Estimate; it does not own it.
- No layer may silently substitute a State Estimate for directly verified State in a safety-critical decision without explicit labeling.

### State Derivation (Design)

```mermaid
flowchart TD
    RAW[Raw Sensor Reading] --> VA[Validation:\nrange/consistency check]
    VA -->|reject| REJ[Discarded / Flagged]
    VA -->|accept| FUS[State Estimation:\nfusion / filtering]
    PRIOR[Prior State] --> FUS
    FUS --> SEST{Direct measurement\navailable?}
    SEST -->|yes| STATE[STATE\nauthoritative, measured]
    SEST -->|no, inferred| ESTIM[STATE ESTIMATE\nlabeled as inferred]
    STATE --> DC[DETERMINISTIC CONTROL]
    ESTIM --> DC
```

Per [schemas/state.schema.json](../../schemas/state.schema.json), records where `kind === STATE_ESTIMATE` must carry a `derivedFrom` field; this diagram illustrates that requirement structurally.

## Telemetry Ownership

- Each telemetry class is owned (i.e., authoritative source) by exactly one producing stage, per the taxonomy table above.
- Observatory aggregates but does not own; see [architecture/observability/README.md](../observability/README.md).

## Control Authority

- Only Deterministic Control may issue Actuator Command Telemetry / commands to Actuation.
- AI/Agent may only produce recommendations that enter the AI Authority Contract; see [architecture/security/AI_AUTHORITY_CONTRACT.md](../security/AI_AUTHORITY_CONTRACT.md).
- [UNRESOLVED_SPEC: Requires Hardware/Code Verification] — concrete command transport mechanism (protocol, bus, addressing) is not yet specified.

## Failure Boundaries

- A failure in Acquisition or Validation must not propagate an unvalidated value into State Estimation; the boundary contract is: Validation either passes a value through or emits a rejection Event, never a silently-defaulted value.
- A failure in Deterministic Control must trigger the Failure and Recovery Model; see [architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md](../reliability/FAILURE_AND_RECOVERY_MODEL.md).
- [UNRESOLVED_SPEC: Requires Hardware/Code Verification] — exact fault-detection thresholds per sensor/actuator class.

## Trust Boundaries

- Sensors/Acquisition/Validation/State Estimation/Deterministic Control/Actuation are considered inside the local deterministic trust boundary (L0-L1/L2).
- AI/Agent and Knowledge layers (L4-L5) are outside the deterministic trust boundary and can only reach Actuation through the AI Authority Contract.
- See [architecture/security/THREAT_MODEL.md](../security/THREAT_MODEL.md) for full trust-boundary enumeration.


## Applied CEA / CPBS Instantiation

The generic CPS loop is instantiated for CEA in [CEA / CPBS Reference Architecture](CEA_CPS_REFERENCE_ARCHITECTURE.md). It separates sensing, validated state, deterministic local control, physical actuation, edge coordination, server/application and advisory intelligence.

For liquid dosing, the corresponding measurement, calibration, pump-state and interlock contract is [Measurement and Dosing Contract](MEASUREMENT_AND_DOSING_CONTRACT.md). A remote server or AI model may request or recommend a bounded change, but the local controller remains responsible for checking current measurements, calibration, state, limits and interlocks before any output.

The [Edge Data Fabric Architecture](../data/EDGE_DATA_FABRIC_ARCHITECTURE.md) governs durable telemetry/event synchronization. Its command lane is not an alternate control loop: delivery acknowledgement does not prove that the local controller accepted a command or that the physical process reached the intended state.

All three documents remain DESIGN-level references; they do not establish an integrated greenhouse, firmware enforcement, HIL or field commissioning.
