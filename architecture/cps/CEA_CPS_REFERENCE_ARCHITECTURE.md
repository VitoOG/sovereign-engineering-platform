# CEA / CPBS Reference Architecture

Artifact Type: CROSS-PROJECT DOMAIN ARCHITECTURE

Maturity Status: DESIGN, derived from source-level reconstruction and requirements documents. No integrated greenhouse, field commissioning, or HIL result is claimed.

## 1. Purpose and ownership

This document consolidates the CEA/CPBS domain architecture found across the Golden Greens source corpus and the SW_Station engineering baseline. It defines the system decomposition and the contracts that SEP expects project profiles to respect.

It does not replace:
- the [L0-L6 Layer Contracts](../LAYER_CONTRACTS.md);
- the [CPS Control Loop](CPS_CONTROL_LOOP.md);
- the [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md);
- the [Measurement and Dosing Contract](MEASUREMENT_AND_DOSING_CONTRACT.md);
- project-owned hardware drawings, firmware, calibration records, or operating procedures.

The canonical applied domain is [Golden Greens Crop](../../projects/golden-greens/README.md). [Smart Greenhouse Controller](../../projects/smart-greenhouse/README.md) is a child application. [SW_Station](../../projects/sw-station/README.md) is a bounded measurement and liquid-dosing subsystem. The [Spatial Product System](../../projects/golden-greens-spatial-system/README.md) is a separate design/configuration application, not a control runtime.

## 2. Functional decomposition

The source architecture distinguishes physical/process zones from cross-cutting infrastructure.

| ID | Bounded context | Owns | Must not own |
|---|---|---|---|
| WTR | Water preparation | Source-water treatment, RO/permeate storage, water-quality observations and local protection | Nutrient recipe authority unless explicitly assigned |
| NUT | Nutrient preparation | Reagent identity, batch composition, mixing and bounded dosing sequence | Raw sensor acquisition or unbounded remote actuation |
| IRR | Irrigation / aeroponics | Delivery pressure/flow, irrigation schedule and local process constraints | Crop model identity or unrelated HVAC control |
| DRN | Drainage / recirculation | Drain collection, quality checks, treatment/return/discharge decisions | Silent reuse of unvalidated drainage |
| AIR | Climate / air handling | Temperature, humidity, ventilation, CO2 and equipment constraints | Nutrient dosing state |
| LGT | Lighting | Photoperiod, spectral channels, dimming and power limits | Direct interpretation of AI output as an electrical command |
| SEN | Measurement infrastructure | Sensor identity, acquisition, calibration, quality, freshness and diagnostics | Actuator operation |
| PWR | Power / actuator control | Electrical switching, local permissives, interlocks, watchdogs and bounded outputs | Remote policy or model authority |
| EDGE | Local coordination | Validated subsystem state, schedule, configuration distribution, buffering and audit | Sole ownership of hardware safety |
| SRV | Server / application | UI, history, analytics, reporting and operator workflow | Sole safety authority or direct I/O |

This decomposition is logical. Multiple responsibilities may share hardware only after failure independence, electrical isolation, timing, resource and maintenance implications have been assessed.

## 3. Authority hierarchy

The following hierarchy is mandatory for physical control:

1. **Independent hardware protection** owns any required hardwired emergency stop, electrical protection, thermal cut-outs, contactors and physical limits.
2. **Local deterministic controllers** own acquisition validity, local state machines, operating envelopes, output timing, watchdogs and safe/degraded behavior.
3. **Edge coordination** distributes authenticated, bounded, versioned requests and preserves local telemetry when disconnected.
4. **Server/application** provides operator-facing state, history, analytics and reviewed configuration proposals.
5. **AI/ML** may classify, forecast, explain and recommend. It cannot issue direct physical I/O or relax hard limits.

A server, mesh, workstation, phone, cloud service or AI runtime becoming unavailable must not remove independent local safety behavior.

## 4. Canonical data/control path

```text
PHYSICAL PROCESS
  -> SENSOR / DEVICE ACQUISITION
  -> VALIDATION (range, age, sequence, calibration, plausibility)
  -> EXPLICIT STATE (measured / inferred / unknown remain distinct)
  -> DETERMINISTIC LOCAL CONTROL
  -> PERMISSIVE / INTERLOCK / HARD LIMIT
  -> BOUNDED DEVICE COMMAND
  -> ACTUATOR
  -> PHYSICAL FEEDBACK / STATE RECONCILIATION
  -> EVENT + EVIDENCE
```

The observation path and command path are separate message classes. A telemetry frame cannot be treated as an actuator command; a queued command cannot be treated as observed process state.

## 5. Cross-cutting contracts

- Each physical value has a canonical unit, source identity, timestamp semantics, sequence or ordering context, quality, calibration reference and validity state.
- Missing, stale, invalid and unknown data remain explicit. They are never converted to zero or a nominal value for convenience.
- A state estimate must identify its model/source and must remain distinct from a measured channel.
- Every command is bounded by an allowlisted action, schema, parameter limits, issue/expiry time, issuer, correlation/idempotency identity and expected state/configuration revision.
- Receipt, acceptance, execution, physical effect and verification are different states.
- Local safety logic rejects unsafe requests even when a server or model recommends them.
- Project-specific safe states and numerical thresholds must come from equipment/process analysis and tests; SEP does not invent universal pump, heater, lighting or drain states.

## 6. Source-derived findings and corrective requirements

The 2026-12-24 static source audit in `SRC-CEA-ARCH-001` (private CEA/CPBS source archive) found the following classes of defects in historical CEA generations:

| Source family | Static finding | SEP treatment |
|---|---|---|
| Crop Steering | Calendar eligibility can become biological readiness; missing metrics can default to zero; overrides lack bounded governance | Require explicit readiness predicates, missing-data states and authorized, typed overrides |
| Limiting Factor Engine | Hard-coded thresholds, proxies and placeholder trend prediction | Advisory research model only until calibrated and tested |
| Legacy control algorithms | Earlier copy has an uninitialized attribute and one-sided PID correction; a later copy addresses these specific defects | Treat source generations separately; test saturation, anti-windup, timing, reset and actuator mapping |
| Sensor pipeline | Serializer import defect, anomaly baseline contamination and incomplete stale/range/sequence validation | Require independent accepted-sample baseline and strict measurement validity |
| Nutrient Calculator | EC scaling, batch/g/L unit confusion, false convergence, ignored target EC, catalog/ion-map drift and fail-open validation paths | Rebuild mathematical core with unit-aware contracts, independent reference vectors and fail-closed validation |
| Industrial Runtime | In-memory event store and incomplete end-to-end integration | Prototype only; not a production SCADA/control plane |
| CPS Control Center | `SIMULATED` commands and synthetic state; no physical gateway/auth/RBAC | Operator demo only; never infer physical execution |

These are source-level/static findings, not claims that tests were run in this review or that faults were reproduced on equipment. Source paths and immutable references are recorded in [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md).

## 7. Relationship to the SEP layers

| SEP layer | CEA/CPBS projection |
|---|---|
| L0 Physical | Water, solution, crop, root zone, climate, lighting, drainage and energy processes |
| L1 Embedded | Sensor interfaces, local deterministic controller, pump/valve/lighting drivers, independent interlocks |
| L2 Edge | Protocol adapters, local event store, outbox, health, subsystem coordination |
| L3 Network | LAN/fieldbus/overlay transport and constrained management paths |
| L4 Data / Knowledge | Validated telemetry, event history, calibration records, provenance, reviewed process knowledge |
| L5 Intelligence | Advisory trend analysis, crop-response models, anomaly candidates, engineering recommendations |
| L6 Evolution | Controlled change, experiments, calibration, acceptance evidence and recovery learning |

## 8. Diagnostic firmware reference

A separate source artifact, [CEA Sensor Diagnostic Firmware Reference](CEA_SENSOR_DIAGNOSTIC_REFERENCE.md), records a Nano Every diagnostic sketch for DHT, two DS18x20 channels and CCS811. It is a diagnostic-only acquisition example, not a production control firmware or dosing implementation. Compilation, upload, calibration and hardware execution are not verified. Do not mix its pin map or channel semantics with SW_Station or the greenhouse deterministic controller.

## 9. Verification gates

Before a CEA subsystem is upgraded beyond DESIGN, the owning project must supply its exact source and hardware identity, versioned interfaces, units, calibration and validity rules, state/command contracts, reproducible tests, failure injection, recovery behavior and relevant measurement records.

For liquid dosing, see the dedicated [Measurement and Dosing Contract](MEASUREMENT_AND_DOSING_CONTRACT.md). For transport and persistence, see [Edge Data Fabric Architecture](../data/EDGE_DATA_FABRIC_ARCHITECTURE.md).

## 10. Source provenance

Reviewed source baselines (private source identities are represented by stable Source IDs; derived architectural summary only):

| Source | Revision / artifact | Blob SHA |
|---|---|---|
| `SRC-CEA-ARCH-001` (private CEA/CPBS source archive) | `CEA/README.md` | `ffb3300c8a6e2f30b814a8e4c9e60e704907f888` |
| `SRC-CEA-ARCH-001` (private CEA/CPBS source archive) | `CEA/RECONSTRUCTION_AUDIT_2026-12-24.md` | `820d241b24a06d577655c8a07bc34e26c644e295` |
| `SRC-CEA-ARCH-001` (private CEA/CPBS source archive) | `CEA/REFACTORING_MAP_2026-12-24.md` | `0150335bbdc1b73b7ef024541748504efa34363f` |
| `SRC-CEA-MET-001` (private CEA measurement/dosing requirements) | `docs/engineering/CEA_GREENHOUSE_CPS_SYSTEM_ARCHITECTURE_RU.md` | `85f5806c7119c9cca41bf0ec384f5e7ce246567b` |
| `SRC-CEA-MET-001` (private CEA measurement/dosing requirements) | `docs/engineering/PROJECT_BASELINE_AND_DECISIONS.md` | `d44841737eaeb77a408cb6b71fadd6471357ecfc` |

The repository revision pins and additional artifacts are listed in [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md).


## Separate supervisory application prototype

The [CEA Multi-Loop SCADA Reference Implementation](../../projects/cea-multi-loop-scada/README.md) is a separate simulation-oriented supervisory application prototype. Its reviewed device path is in-memory; no authenticated command boundary or physical driver was established. It is not a physical controller or independent safety authority.
