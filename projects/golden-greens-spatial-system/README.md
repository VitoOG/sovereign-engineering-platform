# Golden Greens Spatial Product System

Artifact Type: PUBLIC APPLICATION PROFILE

Project Stage: MVP 0.1

Maturity Status: IMPLEMENTATION / EXPERIMENT, bounded to the public browser application and its recorded automated checks.

Public Source: https://github.com/VitoOG/golden-greens-spatial-system

Reviewed Source Revision: `ad81004a91e2499b81a9c109e45f51a859a52f67` (2026-11-24).

Observed CI Evidence: [GitHub Actions run 45381051231](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231), successful on 2026-11-24 for the reviewed source revision.

Live Application: https://vitoog.github.io/golden-greens-spatial-system/

## System Role

The Spatial Product System is a separately maintained browser-based product-configuration and conceptual spatial-visualization application for the Golden Greens CEA domain. It represents product families, configurable dimensions and modules, reusable equipment concepts, and early-stage facility layouts.

It is a design/configuration surface upstream of physical implementation. It is separate from the Smart Greenhouse Controller, deterministic embedded firmware, SCADA/PLC runtime, and ERICA OS. It has no physical control authority.

## Implemented Scope

The reviewed public repository contains:

- 11 product families spanning small growing systems, growrooms, multi-chamber configurations, container facilities, greenhouses, and an integrated campus concept.
- A browser-side catalog and component model.
- A WebGL scene with camera movement, object selection, and scene-layer visibility controls.
- Parameter editing for dimensions, chambers/modules, racks/beds, levels, and calculation inputs.
- Procedural conceptual geometry for structural frames, growing areas, lighting, tanks, mixing/pump equipment, irrigation, climate units, automation cabinets, edge/server equipment, laboratory, and logistics zones.
- Preliminary geometry-derived indicators for floor area, gross volume, growing surface, estimated LED load/energy, and air volume from configured air-change rate.
- Browser-side export of configuration passports (JSON), preliminary bills of materials (CSV), and scene geometry (OBJ/MTL).
- OpenSCAD component sources, a FreeCAD starter macro, schemas, examples, and reusable OBJ/MTL assets.

The MVP is a static browser project. Rendering and calculations run client-side; a server-side application backend is not part of the reviewed implementation.

## Public Verification Evidence

The cited successful workflow ran custom catalog validation, calculation/scene tests, Spanish-localization tests, and GitHub Pages entry-point checks. The calculation suite exercises the product families and selected expected-value cases.

This supports an implementation claim for the bounded browser application and an experiment-backed claim for the software checks at the cited revision. It does not establish independent validation of engineering assumptions or physical behavior. The workflow did not execute the JSON Schema files as a schema-validation gate.

## Engineering Boundaries and Non-Claims

The MVP does not establish:

- Photometric uniformity, fixture optics, thermal balance, HVAC/psychrometrics, or dehumidification sizing.
- Crop transpiration, complete water balance, hydraulic losses, pump duty/NPSH, or process safety.
- Electrical distribution/protection, structural capacity, foundations, fire design, or building-code compliance.
- Site survey coordinates, georeferencing, verified equipment connection points, or constraint-driven assembly.
- A procurement-ready bill of materials with validated vendor part numbers, quantities, pricing, lead times, and datasheet provenance.
- Fabrication-valid or manufacturing-released CAD geometry.

Browser/WebGL end-to-end behavior in a target browser and FreeCAD macro execution inside FreeCAD are not established by the cited CI run. The technical audit identifies conceptual geometry that may contain intersecting or non-manifold solids. Generated assets must not be sent directly to fabrication.

No physical prototype acceptance, commissioning, crop outcome, measured facility performance, or control-system integration is claimed.

## Relationship to the Engineering Ecosystem

- Golden Greens Crop is the applied CEA / AgTech domain.
- The Spatial Product System is a separate public design/configuration application within that domain.
- Smart Greenhouse Controller and deterministic controller remain separate control-oriented project profiles.
- ERICA OS is a reusable engineering runtime and knowledge/workflow environment.
- SEP provides cross-project architecture, layer contracts, evidence rules, and maturity governance.

Any future handoff to control or physical engineering systems requires separate versioned interfaces, validated engineering data, and verification. Visualization or AI components must not directly actuate physical equipment.

## Next Verification Gates

1. Establish one authoritative, versioned catalog source and automated parity checks across maintained representations.
2. Execute JSON Schema validation in CI, including negative fixtures.
3. Define units, tolerances, coordinate frames, stable component identities, and project-instance identities as versioned contracts.
4. Add geometric placement constraints, collision checks, and representative export validation.
5. Replace seed equipment values with source-backed vendor records and explicit uncertainty.
6. Develop separate deterministic engineering calculation modules with traceable assumptions and test vectors.
7. Verify browser behavior and CAD handoff in target tools, preserving logs and generated artifacts.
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
