# SW_Station — Measurement and Liquid-Dosing Subsystem

Artifact Type: APPLIED CEA SUBSYSTEM PROFILE

Parent Domain: [Golden Greens Crop](../golden-greens/README.md)

Maturity Status: DESIGN / PRELIMINARY ENGINEERING BASELINE. Firmware is NOT IMPLEMENTED / NOT VERIFIED in the reviewed repository tree. Automatic dosing is NOT ENABLED / NOT VERIFIED.

Source ID: SRC-CEA-MET-001 (private source; repository identity is not published in this profile)

Reviewed main revision: `59c23f2fe5a950a9d5afa91d96beb397a3dc6985`

## System Role

SW_Station is a bounded measurement and liquid-dosing subsystem for CEA nutrient solution. It covers pH, electrical conductivity, liquid temperature, calibration, four independently identified peristaltic pump channels, local interlocks and acceptance testing.

It is not the whole greenhouse controller, crop-steering engine, nutrient recipe optimizer, AI service or server-side control plane.

## Reviewed Scope

The project baseline describes:
- one analog pH measurement chain with a BNC electrode;
- one DFRobot Gravity TDS Meter V1.0 / SEN0244 conductivity chain, with TDS derived from EC;
- a separately identified liquid-temperature input for defensible compensation;
- four independent Kamoer NKP pump channels;
- controller firmware, calibration records, telemetry, safety interlocks and verification planning.

The exact physical board, pH module/electrode, temperature probe, ADC reference, pump drivers, reagent-to-channel mapping and hydraulic arrangement remain inputs to inventory. Catalogue pump flow values are not accepted as calibration coefficients.

## Architecture and Authority

The microcontroller is intended to own measurement validity, calibrated values, process state, dose limits, pump state machines, interlocks, fault latching and physical outputs. Host software may provide bounded target/configuration values and collect telemetry, but it must not toggle pump pins or bypass firmware limits.

The target firmware layers are HAL, acquisition, signal processing, state estimator, deterministic controller, pump manager, safety supervisor and telemetry. The proposed pump lifecycle is:

`UNKNOWN → PRIME_REQUIRED → PRIMING → READY → DOSING → SETTLING → READY`

Faults, power loss, reset, invalid configuration and timeout require outputs OFF and explicit recovery. A reset must not automatically resume a previously active pump.

## Frozen Engineering Decisions

The reviewed project decision register states:
- EC is the primary conductivity measurement; TDS is a derived representation.
- pH and EC are separately identifiable and calibratable.
- Temperature compensation requires measured liquid temperature.
- Each pump is calibrated independently.
- Dosing uses non-blocking timing and measured flow, not catalogue values.
- Pump outputs default OFF at boot, reset, watchdog event and fault.
- Invalid, stale, out-of-range or uncalibrated measurements inhibit automatic dosing.
- Maximum runtime and dose limits belong in firmware.
- Initial pump operation is sequential; RETRACT is deferred.
- No automatic dosing before hardware limits, reagent mapping and calibration are present.

## Known Source Gaps

The reviewed repository tree does not contain the Arduino source files named in its README (`IntegratedController.ino` and `Crop Steering Firmware.ino`). The firmware architecture is therefore a target specification, not an implemented controller. The acceptance plan is not evidence that its tests have been executed.

## Verification Plan

The upstream verification plan defines:
- T0 — hardware, electrical and fluid-path inventory;
- T1 — output OFF, reset, watchdog, malformed command and I/O safety;
- T2 — pH, EC and temperature calibration;
- T3 — cross-channel and pump-switching interference characterization;
- T4 — per-pump flow and pulse repeatability;
- T5 — PRIME/DOSE state-machine tests;
- T6 — controlled fluid dosing, mixing and remeasurement;
- T7 — fault injection and recovery.

These are planned gates, not PASS results. Where an acceptance threshold is unknown, the result must be CHARACTERIZATION ONLY. Automatic dosing remains disabled until applicable gates are completed and evidence is retained.

## SEP Integration

- [Measurement and Dosing Contract](../../architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md) is the cross-project contract.
- [CEA / CPBS Reference Architecture](../../architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md) defines the parent system decomposition.
- [CASE-012](../../case-studies/CASE-012/README.md) records the current engineering baseline and its acceptance gates.
- [Smart Greenhouse](../smart-greenhouse/README.md) remains the controller/backend child application; SW_Station is a bounded measurement/dosing subsystem.

## Source Provenance

- SRC-CEA-MET-001 baseline `59c23f2fe5a950a9d5afa91d96beb397a3dc6985`.
- CEA system architecture: blob `85f5806c7119c9cca41bf0ec384f5e7ce246567b`.
- Project baseline/decisions: blob `d44841737eaeb77a408cb6b71fadd6471357ecfc`.
- Firmware architecture: blob `704ccd07f4a857cc6d21cf0e19b12a6bc7d1c98e`.
- Verification and acceptance plan: blob `8e6c365f57ce83e177ab78e9494d43c3a2536a97`.

No source code or hardware artifacts have been copied into this public SEP profile.
