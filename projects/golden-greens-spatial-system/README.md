# Golden Greens Spatial Product System

Artifact Type: PUBLIC APPLICATION PROFILE

Project Stage: MVP 0.1

Maturity Status: IMPLEMENTATION / EXPERIMENT (bounded to the public browser application and its recorded automated checks)

Public Source: https://github.com/VitoOG/golden-greens-spatial-system

Reviewed Source Revision: main at ad81004a91e2499b81a9c109e45f51a859a52f67 (2026-11-24)

Latest Observed CI Run: https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231 — completed successfully on 2026-11-24 for the reviewed revision.

## System Role

The Spatial Product System is a browser-based product configuration and conceptual spatial visualization application for the Golden Greens CEA domain. It helps represent product families, configurable dimensions and modules, reusable equipment concepts, and early-stage facility layouts.

Within the wider engineering ecosystem it is a design/configuration surface upstream of physical implementation. It is separate from the CEA controller, embedded firmware, SCADA/PLC runtime, and ERICA OS. No operational control authority is assigned to this application.

## Implemented Scope

The reviewed public repository describes and contains:

- 11 product families covering small growing systems, growrooms, multi-chamber configurations, container facilities, greenhouses, and an integrated campus concept.
- A browser-side catalog and component model.
- A WebGL scene with camera movement, object selection, and scene-layer visibility controls.
- Parameter editing for dimensions, chambers/modules, racks/beds, levels, and calculation inputs.
- Procedural conceptual geometry for structural frames, growing areas, lighting, tanks, mixing/pump equipment, irrigation, climate units, automation cabinets, edge/server equipment, laboratory, and logistics zones.
- Preliminary geometry-derived indicators for floor area, gross volume, growing surface, estimated LED load/energy, and air volume from configured air-change rate.
- Browser-side export of configuration passports (JSON), preliminary bills of materials (CSV), and scene geometry (OBJ/MTL).
- OpenSCAD component sources, a FreeCAD starter macro, schemas, examples, and reusable OBJ/MTL assets.

The application is a static browser project. Its rendering and calculations run client-side; a server-side application backend is not part of the reviewed MVP.

## Public Verification Evidence

The latest observed GitHub Actions run for the reviewed main-branch revision is successful:

- Catalog validation through the project's custom Python validator.
- Calculation-kernel and scene-generation tests.
- Spanish-localization tests.
- Required GitHub Pages entry-point checks.

The calculation test iterates across all 11 product families and asserts scene generation, non-negative finite preliminary indicators, report status, and OBJ face/material output. It also checks selected expected values for representative configurations.

The workflow and source are inspectable in the linked public repository. This supports an implementation claim for the bounded browser application and an experiment-backed claim for the automated calculation/scene checks at the cited revision. It does not imply independent review of the engineering assumptions.

Important qualification: the current Pages workflow does not execute the JSON Schema files as a schema-validation gate. The audit identifies the existing Python step as custom catalog validation. Historical local status notes mention additional asset/OpenSCAD checks, but these are not all part of the current CI workflow and are not promoted here as current CI evidence.

## Engineering Boundaries

The current calculation kernel provides first-pass indicators, not project-specific engineering sizing. The reviewed MVP does not establish:

- Photometric uniformity, fixture optics, thermal balance, HVAC/psychrometrics, or dehumidification sizing.
- Crop transpiration, complete water balance, hydraulic losses, pump duty/NPSH, or process safety.
- Electrical distribution/protection, structural capacity, foundations, fire design, or building-code compliance.
- Site survey coordinates, georeferencing, verified equipment connection points, or constraint-driven assembly.
- A procurement-ready bill of materials with validated vendor part numbers, quantities, pricing, lead times, and datasheet provenance.
- Fabrication-valid or manufacturing-released CAD geometry.

Browser/WebGL end-to-end behavior in a target browser and FreeCAD macro execution inside FreeCAD are not verified by the cited CI run. The project audit also records conceptual geometry that may contain intersecting or non-manifold solids; generated assets must not be sent directly to fabrication.

No physical prototype acceptance, commissioning, crop outcome, or measured facility-performance claim is made.

## Relationship to SEP and CEA

- Golden Greens Crop is the applied CEA / AgTech domain.
- The Spatial Product System is a separate public design/configuration application within that domain.
- The Smart Greenhouse Controller and deterministic controller remain separate control-oriented project profiles.
- ERICA OS remains a reusable engineering runtime and knowledge/workflow environment.
- SEP provides the cross-project architecture, layer contracts, evidence rules, and maturity governance.

The Spatial Product System does not replace deterministic control. Any future integration must use explicit versioned configuration, asset identity, engineering-unit, telemetry, and interface contracts. AI or visualization components must not directly actuate physical equipment.

## Next Verification Gates

1. Establish one authoritative, versioned catalog source and automated parity checks for all maintained representations.
2. Execute JSON Schema validation in CI, including negative fixtures.
3. Define units, tolerances, coordinate frames, stable component identities, and project-instance identities as versioned contracts.
4. Add geometric placement constraints, collision checks, and representative export validation.
5. Replace seed equipment values with source-backed vendor records and explicit uncertainty.
6. Develop separate deterministic engineering calculation modules with traceable assumptions and test vectors.
7. Verify browser behavior and CAD handoff in the target tools, preserving logs and generated artifacts.
8. Define and verify any future integration with CEA runtime, PLC/I/O mapping, SCADA topology, and telemetry contracts.

## Evidence and References

- [Public source repository](https://github.com/VitoOG/golden-greens-spatial-system)
- [Reviewed source commit](https://github.com/VitoOG/golden-greens-spatial-system/commit/ad81004a91e2499b81a9c109e45f51a859a52f67)
- [Successful CI run](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231)
- [Project README](https://github.com/VitoOG/golden-greens-spatial-system#readme)
- [Architecture and data-flow description](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/docs/ARCHITECTURE.md)
- [Engineering method and calculation boundary](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/docs/ENGINEERING_METHOD.md)
- [Technical audit](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/docs/TECHNICAL_AUDIT_EN.md)
- [CI workflow definition](https://github.com/VitoOG/golden-greens-spatial-system/blob/main/.github/workflows/pages.yml)
