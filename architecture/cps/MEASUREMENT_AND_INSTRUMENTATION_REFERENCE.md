# Measurement and Instrumentation Reference

Artifact Type: CPS / CPBS MEASUREMENT ENGINEERING REFERENCE
Maturity Status: DESIGN / PROPOSED REFERENCE
Authority: NOT A CALIBRATION PROCEDURE, CERTIFICATION OR CONFORMITY ASSESSMENT
Document ID: SEP-METROLOGY-001
Version: 0.1.0
Review Date: 2026-12-30

## 1. Purpose and boundary

This reference defines the engineering boundary between a raw sensor reading, a calibrated measurement, a state estimate, an event interpretation and a control decision.

It applies to CEA/CPBS instrumentation, embedded acquisition, industrial telemetry and quantitative engineering experiments. It does not specify a particular sensor circuit, declare any installed instrument calibrated, or authorize automatic control.

## 2. Measurement chain

Describe the actual chain, not only the sensor model:

**MEASURAND / PROCESS → SENSOR / TRANSDUCER → ANALOG OR DIGITAL FRONT END → ACQUISITION → RAW READING → CALIBRATION / TRANSFORMATION → VALIDATION → MEASUREMENT RESULT → STATE ESTIMATE / DECISION**

For each stage identify its owner, input/output type, units, range, transformation, timestamp semantics, quality flags, rejection behavior, uncertainty and provenance.

Preserve raw readings separately from converted, filtered, normalized or estimated values. Never overwrite the raw acquisition with a compensated or smoothed value.

## 3. Measurement record

A material measurement should carry, where available:

| Field | Meaning |
|---|---|
| measurement_id | Unique sample identity |
| measurand | Quantity or physical property being observed |
| sensor_id / channel_id / zone_id | Instrument and installation identity |
| raw_value / raw_unit | Direct acquisition result and original unit |
| value / unit | Calibrated/converted result with canonical unit |
| observed_at | Physical observation time |
| acquired_at | Time the acquisition system received the sample |
| timezone / clock_basis | Time interpretation and synchronization limits |
| sequence | Per-source ordering independent of wall-clock correctness |
| calibration_id / status | Calibration model, reference and validity |
| instrument_model / firmware | Sensor and acquisition provenance |
| sampling / processing | Period, filter, firmware or transformation version |
| range / resolution | Declared operating and quantization properties |
| uncertainty | Estimate and method where relevant |
| quality | VALID / SUSPECT / INVALID / STALE / MISSING |
| diagnostics | Range, plausibility, health and channel flags |
| environment | Conditions that materially affect the measurement |
| raw_data_reference | Immutable reference to raw capture |

Display eligibility and control eligibility are separate. A diagnostic value can be displayed while marked invalid for process control.

A normalized measurement record should preserve raw and transformed values separately. The machine-readable DESIGN contract is [schemas/measurement-record.schema.json](../../schemas/measurement-record.schema.json). A representative record shape is:

```yaml
measurement_id: MEAS-PH-20261230-0042
measurand: pH
sensor_id: SNS-PH-01
raw_value: 512
raw_unit: ADC count
value: 6.1
unit: pH
observed_at: 2026-12-30T12:00:00Z
acquired_at: 2026-12-30T12:00:00.020Z
clock_basis: controller_clock_synchronized_to_edge
sequence: 42
calibration:
  calibration_id: CAL-PH-01
  revision: r3
  status: VALID
transformation_model: ph-calibration-r3
uncertainty:
  value: 0.05
  unit: pH
  method: reference-buffer characterization
quality: VALID
validity: VALID_FOR_DISPLAY_ONLY
freshness:
  age_ms: 20
  stale_after_ms: 5000
  status: FRESH
raw_data_reference: local://measurements/MEAS-PH-20261230-0042.raw
```

This is an illustrative schema example, not a measured sample or calibration claim. The record must keep physical observation time distinct from acquisition/receipt time, and source sequence distinct from wall-clock ordering. A value may be valid for display but not valid for control.

## 4. Calibration, adjustment, verification and validation

Do not use these terms as synonyms:

- **Calibration** establishes, under stated conditions, a relationship between reference values and instrument indications, including relevant uncertainty.
- **Adjustment** changes an instrument or system so that its indications or behavior meet selected requirements.
- **Verification** provides objective evidence that specified requirements or acceptance criteria have been met.
- **Validation** provides evidence that the measurement system or method is suitable for its intended use.
- **Characterization** determines behavior, response, range, drift, noise or other properties when acceptance limits may not yet be defined.

A calibration record alone does not prove that every later measurement is traceable or fit for every decision. A traceability claim needs a documented chain of comparisons/calibrations, with uncertainty contributed at relevant steps. Do not claim accreditation, certification, conformity or traceability without the corresponding documented basis and competent authority.

## 5. Units, transformations and uncertainty

For every material conversion:

1. Define the measurand, input/output variables and units.
2. Record the model equation, coefficient source and model version.
3. Define calibration points, references and applicable range.
4. Declare assumptions, environmental conditions and compensation.
5. Identify interpolation and extrapolation boundaries.
6. Preserve coefficient provenance and calibration history.
7. Estimate uncertainty and propagate it through material transformations.
8. Detect clipping, saturation, quantization and out-of-range conditions.

Keep resolution, repeatability, bias, drift, response time and uncertainty distinct. A datasheet specification is not an installed-system measurement. A calculated result is only as valid as its inputs and assumptions.

## 6. Quality and validity checks

For each channel, determine whether to check:

- Instrument and channel identity.
- Units and expected range.
- Calibration state, provenance and age.
- Sensor status and self-diagnostics.
- Timestamp validity and sample freshness.
- Noise, stability and physically plausible rate of change.
- Frozen/stuck values.
- Missing, duplicated, reordered or corrupted samples.
- Cross-sensor consistency where the physical model justifies comparison.
- Interference from power switching, actuators, communication or nearby channels.
- Uncertainty relative to the decision-specific tolerance.

Invalid, stale, uncalibrated or implausible data must be marked INVALID or UNKNOWN. Do not silently substitute zero, a nominal value or a last-known value without an explicitly designed stale-data policy.

A heartbeat proves communication activity only. It does not prove sensing-element health or measurement freshness.

## 7. Time and sampling

Keep separate:

- Clock resolution and clock accuracy.
- Sample interval and sensor response time.
- Computation time and end-to-end loop latency.
- Command duration and actual actuator operating time.
- Command acknowledgement and physical response time.

Use a monotonic clock for local intervals, timeouts and watchdogs. Use wall-clock time for audit and correlation, recording timezone and synchronization limitations. Set sampling, freshness and timeout budgets per sensor/process. Timestamp formatting to milliseconds does not make an instrument accurate to milliseconds.

## 8. Interaction and interference testing

Where channels or actuators can affect measurement integrity, test their interaction instead of assuming independence.

A characterization matrix may include:

| Test condition | Question |
|---|---|
| Each sensor alone | What is the individual baseline/noise/drift? |
| Sensors operating simultaneously | Is there cross-channel interference? |
| Time-multiplexed operation | Does scheduling reduce observed coupling? |
| Actuator switching during acquisition | Are there transient offsets or corrupted samples? |
| Shared vs. separate power | Does supply/reference behavior change? |
| Wiring/layout variant | Is coupling associated with electrical or physical layout? |
| Controlled physical condition and reference instrument | Does the instrument respond as expected within the measured conditions? |

Retain raw samples, distributions, offsets, noise, settling time, power conditions, instrument state and environment. Investigate the coupling mechanism before choosing filtering, isolation, scheduling or shielding. Do not prescribe a circuit topology without identifying the relevant path and validating the design.

## 9. Measurement, estimate, event and control are distinct

Keep separate:

1. Raw sensor reading.
2. Calibrated measurement result.
3. Filtered or fused result.
4. Estimated physical/process state.
5. Threshold/event interpretation.
6. Control decision.

A derived state estimate must be labelled and linked to its inputs and model. Do not silently substitute an estimate for direct measurement in a safety-critical decision.

## 10. Command status is not physical confirmation

Software command states may include:

- RECEIVED — request arrived.
- ACCEPTED — local command validation passed.
- EXECUTING — operation started.
- COMPLETED — local device logic finished.
- FAILED / TIMEOUT / INTERLOCKED — the local operation did not complete as expected.

These states do not prove the intended physical outcome. For material actions compare the expected process response with an appropriate independent measurement, such as flow, pressure, level, position, temperature or current.

**REQUEST → POLICY / RANGE VALIDATION → DETERMINISTIC EXECUTOR → DEVICE STATUS → PHYSICAL FEEDBACK → VERIFICATION → EVIDENCE**

No signal is not a valid signal. No ACK is not execution. No physical feedback is not success.

For CEA dosing, EC is a primary conductivity measurement and TDS is a derived display value, not a second independent sensor. Temperature compensation requires an identified and valid liquid-temperature source. Pump calibration, per-dose/cumulative limits, reagent identity and local interlocks remain independent control requirements.

## 11. Acceptance and experimental discipline

Define the measurement acceptance criterion before the test. Record expected result, tolerance, uncertainty budget or decision rule, raw data, deviations and environment.

If no acceptance criterion exists, use CHARACTERIZATION ONLY / INCONCLUSIVE. Do not create a PASS threshold after seeing the results.

Repeatability requires repeated measurements under defined conditions. Reproducibility requires a documented method and sufficient environment/instrument identity for another run. A single successful reading does not establish a stable measurement system.

## 12. Failure and recovery

For stale, invalid, missing, frozen, implausible or inconsistent measurements:

1. Mark the channel invalid/uncertain and retain raw evidence.
2. Prevent dependent calculations and decisions from treating it as valid.
3. Isolate the affected channel or process where defined.
4. Trigger specified degraded/safe behavior and a local alarm where applicable.
5. Check calibration, instrument health, wiring, environment and acquisition path.
6. Restore only after revalidation and state synchronization.
7. Record recovery and verification evidence.

Do not invent universal safe-state values or timeouts. They depend on the process, device and hazard analysis.

## 13. Application to the CEA architecture

This reference complements:

- [CEA / CPBS Reference Architecture](CEA_CPS_REFERENCE_ARCHITECTURE.md)
- [CEA Measurement and Liquid-Dosing Contract](MEASUREMENT_AND_DOSING_CONTRACT.md)
- [Sensor Diagnostic Firmware Reference](CEA_SENSOR_DIAGNOSTIC_REFERENCE.md)
- [CPS Control Loop](CPS_CONTROL_LOOP.md)
- [Engineering System Modeling and Method Reference](../../docs/engineering/SYSTEM_MODELING_AND_METHOD_ENGINEERING.md)

The project-specific measurement schema, calibration records, firmware contract and hardware verification results remain owned by their respective CEA subsystems. This document does not overwrite or replace them.

## 14. Source and maturity boundary

This reference synthesizes general measurement and instrumentation principles reviewed under SRC-PROMPT-001 with the CEA-specific measurement and dosing boundary already documented in SEP. The originating specialist profile was marked PROPOSED / NOT RATIFIED. This document is a technical reference, not a calibration service, accreditation, certification or conformity assessment.
