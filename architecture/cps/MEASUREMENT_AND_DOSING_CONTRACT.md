# CEA Measurement and Liquid-Dosing Contract

Artifact Type: DOMAIN INTERFACE / SAFETY REQUIREMENTS

Maturity Status: DESIGN. The SW_Station firmware specification and acceptance plan are proposals; this document does not claim that firmware, pump calibration, automatic dosing or hardware tests exist.

## 1. Scope and source authority

This contract consolidates the bounded measurement-and-dosing domain recorded in `vitoldsvisvaldis-bit/SW_Station`. It covers pH, conductivity, liquid temperature, four independent peristaltic pump channels, calibration, local state, telemetry and acceptance gates.

It is not a recipe optimizer, agronomic model, physical wiring specification, firmware implementation or permission to enable automatic dosing.

Canonical project profile: [SW_Station](../../projects/sw-station/README.md). Parent domain: [Golden Greens Crop](../../projects/golden-greens/README.md).

## 2. Measurement semantics

EC is the primary conductivity measurement. TDS is a derived display value computed using an explicitly declared conversion factor; it is not a second independent sensor measurement. Temperature compensation requires an identified and valid liquid-temperature source. A nominal 25 °C assumption must not be hidden inside a claim of compensated measurement.

pH and EC are separate measurement channels with separate calibration and error models. A shared solution does not establish that the instruments are electrically or metrically independent; interaction and pump-noise tests are required.

### 2.1 Measurement envelope

A measurement eligible for control should carry:

| Field | Meaning |
|---|---|
| `measurement_id` | Unique sample identity |
| `sensor_id`, `channel_id`, `zone_id` | Source and installation identity |
| `value`, `unit` | Value with canonical engineering unit |
| `timestamp_utc` | Wall-clock observation time and stated precision |
| `monotonic_sequence` | Per-source ordering; independent of wall-clock correctness |
| `quality` | `VALID`, `SUSPECT`, `INVALID`, `STALE`, `MISSING` |
| `calibration_id`, `calibration_status` | Calibration lineage and validity |
| `source_protocol`, `firmware_version` | Acquisition provenance |
| `range_check`, `diagnostic_flags` | Validation outcome |
| `sampling_period`, `processing_version` | Acquisition/filtering context |

Display eligibility and control eligibility are separate. A diagnostic value may be displayed while marked invalid for process control.

Missing, stale, invalid, uncalibrated or implausible input must inhibit any dependent automatic dosing decision. It must not be replaced with zero or a nominal value.

## 3. Pump-channel model

Each physical pump is independently identified and calibrated. Manufacturer catalogue flow is reference information, not a runtime calibration constant.

Required per-channel data include:
- physical pump and driver identity;
- verified voltage/current rating and output polarity;
- reagent identity, concentration and material compatibility;
- measured flow and calibration method;
- calibration date, fluid, tubing, voltage and hydraulic conditions;
- minimum repeatable pulse;
- approved single-dose and cumulative-dose limits;
- independent maximum runtime;
- enable/commissioning state.

Unknown identity, reagent mapping, calibration or limits means the channel is not eligible for automatic dosing.

### 3.1 Pump state machine

`UNKNOWN → PRIME_REQUIRED → PRIMING → READY → DOSING → SETTLING → READY`

Any reset, invalid configuration, timeout, unexpected power loss or interlock failure transitions to `FAULT` or a separately specified service state.

- `READY` is never inferred merely from process restart.
- PRIME requires a safe, labeled destination or return path and explicit procedure.
- Without a flow sensor, the controller estimates delivered volume from calibrated run time; it does not prove that the requested volume physically arrived.
- The initial operating strategy is sequential dosing; simultaneous channel operation requires a separate interference and hazard review.
- A dose in progress or settling blocks a new dose unless a verified procedure explicitly allows it.

## 4. Command contract

A dose request is a bounded request, not an output toggle.

Required fields:

```text
command_id
target_device_id
action                  # allowlisted operation, e.g. PRIME or DOSE
parameters              # volume and unit, no ambiguous implicit unit
issued_at
expires_at              # TTL
issuer_id
authorization_context
expected_state_revision
configuration_revision
correlation_id
reason
idempotency_key
max_runtime_ms
max_single_dose
max_cumulative_dose
```

The implementation must define one unambiguous representation for batch volume and reagent mass. Do not reuse one field for total grams per batch and grams per litre. Conversion between total mass, concentration and solution volume must be explicit, dimensionally checked and tested.

A repeated `command_id` returns the previous result without repeating actuation. Expired requests are rejected. Offline queues must not cause stale commands to execute after connectivity returns.

## 5. Local authority and interlocks

The MCU/firmware retains authority over pump pins and local safety. The host may submit a bounded request but cannot directly toggle a pump output or change firmware hard limits.

At minimum, dosing is inhibited when:
- pH/EC or required temperature data is invalid or stale;
- calibration is missing, invalid or outside its allowed age;
- pump state is not READY;
- reagent assignment or compatibility is unknown;
- per-dose, cumulative-dose or runtime limits are absent;
- required tank-level/circulation interlocks are unavailable;
- a previous dose is still in mixing/settling;
- a fault latch is active;
- command identity, TTL, schema, parameter bounds or state preconditions fail.

The firmware must reject an unsafe request rather than silently clamp it. The rejection reason must be observable. Pump outputs must be electrically OFF at boot, reset, watchdog event and fault, with driver polarity verified from the actual hardware.

## 6. Scheduling and measurement interference

Use monotonic, non-blocking timing. Sensor acquisition, watchdog supervision and pump timeout must continue while a pump is active. Serial parsing or host availability must not block an independent output cutoff.

Characterization is required for:
- pH analog noise and drift;
- EC excitation effects on pH;
- pump switching and supply transients;
- ADC reference and analog-supply stability;
- liquid temperature and compensation;
- hydraulic bubbles, turbulence and stabilization after dosing.

Do not choose numeric sample periods, stale timeouts, settling intervals or acceptable error limits without recorded characterization and requirements.

## 7. Chemistry/calculation constraints

The 2026-12-24 CEA source audit found historical calculation defects including:
- EC conductivity scale mismatch;
- mixed total-batch mass and `g/L` semantics;
- solver output declaring convergence without an iterative solve;
- target EC not used by an optimization path;
- fertilizer product assays, hydrate state, molar mass and ion representation not consistently aligned;
- catalog/ion-map coverage mismatch;
- heuristic precipitation screening;
- validation paths where warnings could coexist with a `valid=true` result;
- unit inconsistency in solubility checks.

Therefore, the historical nutrient calculator is a source-reconstruction input, not a dosing authority. Its formula outputs must not be connected to live pumps. Rebuild the core with explicit chemical identity/grade/hydrate, mass balance, solution volume, ionic/charge balance, independent reference vectors, truthful convergence criteria, typed findings and fail-closed acceptance.

EC alone does not determine individual ion concentrations. TDS conversion does not establish a full nutrient composition.

### 7.1 Mathematical model assurance

Any calculation proposed for engineering decisions must define its variables, physical dimensions, canonical units, conversion rules, input domain, assumptions and validity range. Keep total batch mass, mass concentration (for example `g/L`), molar concentration, ionic equivalents, conductivity and solution volume distinct. Do not rely on variable names or display labels as unit definitions.

For fertilizer and reagent models, bind each product to an exact chemical identity, formula, hydrate state, assay/purity, molar mass and explicit ion mapping. Missing or conflicting product identity is a blocking condition, not a defaultable catalogue value. Record solution volume and relevant temperature/measurement conditions.

### 7.2 Independent reference and solver verification

A reference calculation must be checked against independently derived test vectors and dimensional analysis. Depending on the model, acceptance should include mass balance, ionic/charge balance, limiting cases, numerical bounds, precision/rounding behavior and negative input fixtures. For an iterative or inverse solver, record the residual, convergence criterion, iteration limit, termination reason and whether the returned candidate satisfies the actual target constraints.

A finite output or a `converged=true` flag is not proof of convergence. Reject or qualify results when the solver reaches its iteration limit, leaves the validity domain, returns non-finite values, has an unacceptable residual, violates a balance constraint, or reports warnings alongside an otherwise accepted result. Use typed outcomes such as `CONVERGED`, `NO_SOLUTION`, `MAX_ITERATIONS`, `OUT_OF_DOMAIN`, `NON_FINITE` and `INFEASIBLE` rather than one generic success boolean.

### 7.3 Eligibility for dosing

A calculation result remains advisory until its model, inputs, chemistry mapping, reference vectors, uncertainty and failure behavior have been independently reviewed. Even a verified calculator does not gain pump authority. Dosing eligibility additionally requires the approved controller contract, calibration and interlocks, bounded command semantics, physical feedback and the applicable T0–T7 verification evidence. No unverified calculation path may be connected to live dosing outputs.

## 8. Verification gates

The upstream SW_Station plan defines the following stages. They remain planned until a dated execution record is attached.

| Gate | Required scope |
|---|---|
| T0 | Hardware, labels, wiring, supply, driver polarity, reagent and tubing inventory |
| T1 | Output OFF at power-on/reset/watchdog/fault; malformed and stale command rejection |
| T2 | Independent pH, EC and temperature calibration with raw ADC/voltage evidence |
| T3 | Cross-channel, pump-switching and supply-interference characterization |
| T4 | Individual pump flow, pulse repeatability, startup delay and drip characterization |
| T5 | PRIME/DOSE state-machine, timeout and power-loss tests |
| T6 | Bounded controlled-fluid dosing, mixing, remeasurement and mass/volume reconciliation |
| T7 | Fault injection, degraded mode, recovery and explicit revalidation |

When a required acceptance threshold is not yet known, record `CHARACTERIZATION ONLY`, not PASS. Automatic dosing remains disabled until applicable gates pass and acceptance values are approved.

## 9. Evidence and non-claims

The inspected private CEA measurement/dosing source contains requirements, architecture and test-plan documentation. Its current Git tree does not contain the Arduino source files named by its README. This source condition prevents a claim of integrated firmware, buildable controller or hardware verification.

No numerical safety threshold, pump capacity, sensor accuracy, calibration tolerance, dosing volume, safe valve position or commissioning result is invented in SEP.

The separate [CEA Sensor Diagnostic Firmware Reference](CEA_SENSOR_DIAGNOSTIC_REFERENCE.md) covers a DHT/DS18x20/CCS811 diagnostic sketch. It does not provide pH/EC measurement, calibration, pump actuation or dosing authority and must not be used as evidence for SW_Station implementation.

## 10. Provenance

- SRC-CEA-MET-001 baseline `59c23f2fe5a950a9d5afa91d96beb397a3dc6985`
- `docs/engineering/CEA_GREENHOUSE_CPS_SYSTEM_ARCHITECTURE_RU.md`, blob `85f5806c7119c9cca41bf0ec384f5e7ce246567b`
- `docs/engineering/PROJECT_BASELINE_AND_DECISIONS.md`, blob `d44841737eaeb77a408cb6b71fadd6471357ecfc`
- `docs/firmware/FIRMWARE_ARCHITECTURE.md`, blob `704ccd07f4a857cc6d21cf0e19b12a6bc7d1c98e`
- `docs/validation/VERIFICATION_AND_ACCEPTANCE_PLAN.md`, blob `8e6c365f57ce83e177ab78e9494d43c3a2536a97`
- Related static audit: SRC-CEA-ARCH-001 / `CEA/RECONSTRUCTION_AUDIT_2026-12-24.md`, blob `820d241b24a06d577655c8a07bc34e26c644e295`
