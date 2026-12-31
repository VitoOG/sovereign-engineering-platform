# CEA Pilot Execution and Commissioning

Document ID: SEP-CEA-PILOT-001

Artifact Type: ENGINEERING EXECUTION METHOD

Maturity Status: DESIGN / PRELIMINARY

Source basis: SRC-CEA-ARCH-001, Golden Greens pilot execution package v0.2 dated 2026-10-23. The source artifacts remain private; this page is a sanitized public method summary.

Related cases: [CASE-005 Smart Greenhouse](../../case-studies/CASE-005/README.md), [CASE-012 CEA Measurement and Liquid-Dosing](../../case-studies/CASE-012/README.md).

## 1. Purpose

This method defines a gated route from documentary and physical inventory to a bounded CEA pilot and controlled cultivation experiment. It prevents software activity, component procurement or a controller demonstration from being mistaken for completion of the physical pilot.

The greenhouse / pilot installation is the validation object. Controller firmware, sensor services, dashboards and data pipelines are subsystems of that object.

## 2. Execution gates

| Gate | Objective | Required outputs | Exit condition |
|---|---|---|---|
| G0 — Establish facts | Reconcile source, software, hardware, site and asset facts without changing the system. | Source/revision register; hardware and component inventory; measured site/utility constraints; explicit unknowns and duplicates. | Critical source and physical assets are inventoried. Unknowns remain visible. No high-impact procurement or actuation depends on an assumption. |
| G1 — Freeze pilot envelope | Define the experiment and exact installation boundary. | Crop/cultivar and method; experiment question; cycle and endpoint; operating ranges with sources; footprint, utilities, drainage, access and budget boundary where supplied. | A written pilot envelope states what will be built, where, for which experiment and under which constraints. |
| G2 — Quantitative design | Calculate and reconcile physical, electrical, hydraulic, thermal, instrumentation and data requirements. | Design basis; calculations with units and source inputs; drawings; compatible component evidence; BOM; risk controls; unresolved-decision register. | No critical design value depends on an unmarked assumption. Unresolved hazards have explicit controls or block implementation. |
| G3 — Qualify subsystems | Verify selected subsystems independently before integration. | Reproducible firmware/software build; sensor and calibration records; driver/power qualification; water-path checks; communication, data-ingest and local-logging tests. | Applicable subsystem tests pass with traceable evidence. Failed tests remain recorded and tracked. |
| G4 — Integrated dry commissioning | Exercise the assembled installation before introducing a crop. | As-built configuration; commissioning checklist; injected-fault records; alarms and feedback; process-specific safe/degraded behavior; recovery evidence. | Commissioning record passes, critical safety defects are closed, and required degraded/recovery behavior is demonstrated. |
| G5 — Controlled cultivation experiment | Run the predeclared biological protocol and evaluate the predeclared endpoint. | Protocol; time-series and event provenance; water/energy/intervention log; plant observations; deviations; endpoint analysis and limitations. | The defined cycle is complete and the evidence separates measured outcomes, derived values, estimates, deviations and uncertainty. |

## 3. Gate rules

1. Gates are decision boundaries, not progress labels. Do not mark a gate passed because its documents exist.
2. A gate can remain OPEN or BLOCKED. Record the missing input, owner, decision and evidence required to reopen it.
3. Do not invent site dimensions, component ratings, crop targets, electrical loads, hydraulic values, acceptance thresholds or costs. Use TBD until measured or sourced.
4. G0 is read-only with respect to the physical system. Preserve candidate sources and configurations until a known-good baseline is identified.
5. G2 calculations must preserve units, assumptions, source references and validity ranges. Unresolved critical design inputs block implementation.
6. G3 qualification is subsystem-specific. A software build does not qualify a sensor, driver, water circuit or installed protection.
7. G4 is dry commissioning. Do not introduce the crop before applicable dry commissioning and recovery gates pass.
8. G5 criteria and endpoints must be defined before the experiment. Report data gaps, failures, negative outcomes and deviations, not only favorable results.

## 4. Evidence package

Each gate record should identify `gate_id`, system and configuration identity, source revisions, requirements, preconditions, decisions, open assumptions, evidence references, reviewer, timestamp, disposition and next gate conditions.

Each executed test or measurement must additionally identify the setup, instrument and calibration state where relevant, stimulus, expected result, actual result, pass/fail, deviations, raw-data references and recovery outcome. A planned test is not a test result.

## 5. Relationship to subsystem qualification

The G0–G5 sequence governs the full pilot. The [CEA Measurement and Liquid-Dosing Contract](../../architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md) separately defines T0–T7 qualification stages for the SW_Station measurement and dosing subsystem. The broader verification plan may use V0–V5 design, bench, physical, dry-commissioning and experiment-evaluation stages.

These sequences are related but not interchangeable:
- G0–G5 decide whether the pilot is ready to progress.
- T0–T7 qualify the specific measurement and liquid-dosing subsystem.
- V0–V5 organize verification activities and their evidence.

Passing one subsystem test does not pass the pilot gate that depends on it. Passing G3 does not prove G4 or G5.

## 6. Safety and authority

Essential control and protective behavior must remain independent of Internet connectivity, remote inference, analytics, dashboards and general-purpose AI. The controller and independent protection mechanisms retain physical authority.

Do not assume that a universal all-outputs-OFF condition is safe for every process. Define fail-safe or degraded behavior against the actual hazard, physical topology and operating state. Recovery requires explicit revalidation and must not silently resume an interrupted process.

## 7. Current evidence boundary

This page records an execution method only. It does not assert that G0–G5 have been executed or passed, that a site or equipment inventory has been completed, that a greenhouse has been commissioned, or that a cultivation cycle has been measured. CASE-005 and CASE-012 retain their separately stated implementation, test and measurement limitations.

Source provenance: SRC-CEA-ARCH-001, private source baseline `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc`, execution-plan artifact blob `c3cee42d26985b0376c8b3065a1cf1e63b53cd6e`. Private file paths and source content are not reproduced here.
