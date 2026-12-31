# CASE-012: CEA Measurement and Liquid-Dosing Engineering Baseline

Artifact Type: ENGINEERING BASELINE / VERIFICATION PLAN

Maturity: DESIGN / PRELIMINARY. The source repositories contain architecture, decisions, firmware target requirements and a verification plan. The reviewed SW_Station tree does not contain the referenced firmware source. No hardware, HIL, automatic dosing or field result is claimed.

1. **Problem:** Establish a bounded pH/EC/temperature measurement and liquid-dosing subsystem without mixing measurement, chemistry, host orchestration and physical output authority.
2. **Context:** The Golden Greens applied CEA domain has historical greenhouse controller/firmware generations and a separate SW_Station measurement/dosing requirements repository. The latter is the current bounded requirements source for this subsystem.
3. **Requirements:** Separate pH and EC measurement chains; measured liquid temperature; calibration and quality metadata; four individually identified pump channels; PRIME/READY/DOSE/SETTLING/FAULT states; local output OFF and hard timeouts; auditable telemetry and explicit verification.
4. **Constraints:** Exact board/MCU, pH module/electrode, temperature probe, ADC reference, pump drivers, wiring, reagent mapping, solution volume and accepted operating limits remain unresolved in the reviewed repository baseline.
5. **Architecture:** Sensor acquisition and validation remain separate from pump actuation. The MCU/firmware owns local validity, state, limits and outputs. A host may submit bounded targets but cannot toggle pump pins. Hardware protections are independent of network/server/AI.
6. **Design:** EC is the primary conductivity value; TDS is derived. Temperature compensation requires measured liquid temperature. Per-pump calibration is required. The initial operation is sequential and non-blocking. Automatic dosing is inhibited when measurement, calibration, reagent mapping, pump state or configured limits are invalid or missing.
7. **Implementation:** The inspected SW_Station main tree documents the target architecture and decision baseline but does not contain the Arduino source files named by its README. The firmware contract is a design specification only.
8. **Tests:** The upstream plan defines T0 inventory, T1 I/O safety, T2 sensor calibration, T3 measurement interaction, T4 pump calibration, T5 PRIME/DOSE state machine, T6 controlled dosing and T7 fault injection/recovery. The plan was inspected; execution results were not supplied in the reviewed source artifacts.
9. **Measurements:** No pump calibration, pH/EC accuracy, interference characterization, dosing repeatability or field measurements are claimed.
10. **Failures and risks:** The historical CEA corpus includes nutrient-calculator unit/scale/convergence/validation defects and stale/missing sensor-data risks. The historical models are not eligible to command dosing.
11. **Recovery:** Reset, power loss, host loss, invalid config, stale sensor or watchdog event must leave pump outputs OFF. Recovery requires revalidation and explicit PRIME/READY process; do not auto-resume.
12. **Evidence:** SW_Station main revision `59c23f2`; architecture v0.2, decision register, firmware target specification and verification plan are pinned in the project profile and Measurement/Dosing Contract.
13. **Limitations:** No hardware execution, HIL, independent electrical design review, chemistry acceptance, commissioning or automatic dosing is verified.
14. **Next Iteration:** Complete T0 inventory; pin firmware source and board; establish units/schema; characterize each sensor and pump; execute bounded bench/fault tests; record raw data and acceptance results.
15. **Maturity:** DESIGN / PRELIMINARY. Automatic dosing NOT ENABLED / NOT VERIFIED.

## Reference mathematics and evidence status

A cross-repository source review identified a separate non-actuating CEA reference-mathematics module and seven associated unit-test cases. The source tests were inspected but were not executed as part of this SEP integration. No PASS result is claimed, and no calculator code has been copied into this repository. Before public reuse, the formulas require independent reference vectors, dimensional checks, mass/charge balance where applicable, solver verification and a reviewed source/publication decision.

The system-level CEA pilot sequence is documented separately in [CEA Pilot Execution and Commissioning](../../docs/engineering/CEA_PILOT_EXECUTION_AND_COMMISSIONING.md). It does not replace this subsystem's T0–T7 qualification gates.
