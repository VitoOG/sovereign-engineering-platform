# Sovereign Engineering Platform

Engineering systems that operate in the real world.

This repository is the public engineering architecture and evidence framework for cyber-physical systems, sovereign infrastructure, deterministic control, local AI, observability, reliability, and engineering evolution. It is not itself a deployed product or a marketing portfolio. Some related engineering components are developed and maintained in private environments; their existence does not make them public, independently reproducible, or runtime-verified.

## Positioning

Viktors Simonenko

**Systems Integration Engineer**  
Systems engineering, cyber-physical systems architecture, and cross-layer integration.

Specialization areas include CPS/CPBS, embedded and deterministic control, OT/IT and edge integration, Linux infrastructure, networking, local AI, knowledge systems, observability, reliability, and engineering assurance.

Core message:

I engineer systems where hardware, software, networks, control logic, data, security, and intelligence operate as one coherent system.

## Canonical Pipeline

Authoritative version with telemetry taxonomy and feedback flow: [architecture/cps/CPS_CONTROL_LOOP.md](architecture/cps/CPS_CONTROL_LOOP.md). Summary only:

```mermaid
flowchart TD
    A[PHYSICAL WORLD] --> B[SENSORS]
    B --> C[ACQUISITION]
    C --> D[VALIDATION]
    D --> E[STATE ESTIMATION]
    E --> F[DETERMINISTIC CONTROL]
    F --> G[ACTUATION]
    G --> A
    E -.telemetry.-> H[OBSERVATORY / KNOWLEDGE]
    F -.telemetry.-> H
    H --> I[LOCAL AI / RECOMMENDATION]
    I --> J[POLICY VALIDATION]
    J --> F
```

AI/Recommendation never writes directly to Deterministic Control; it passes through Policy Validation per [architecture/security/AI_AUTHORITY_CONTRACT.md](architecture/security/AI_AUTHORITY_CONTRACT.md).

For a consolidated, evidence-labeled map across all subsystems (physical, embedded, edge, network, knowledge, intelligence, and the portable ARM64 engineering environment), see [architecture/SOVEREIGN_ENGINEERING_MAP.md](architecture/SOVEREIGN_ENGINEERING_MAP.md).

## Architectural Philosophy

- Local-first
- Deterministic
- Failure-first
- Recoverable
- Security-by-design
- Evidence-driven
- Physics-aware
- Systems-thinking

## Maturity Status vs Artifact Type

Every document in this repository declares two independent fields:

- **Maturity Status** (lifecycle stage of the claim/artifact): CONCEPT, HYPOTHESIS, DESIGN, IMPLEMENTATION, EXPERIMENT, MEASURED, VERIFIED. Unknown/unverifiable details are marked `[UNRESOLVED_SPEC: Requires Hardware/Code Verification]`.
- **Artifact Type** (what kind of thing the document is): SPEC, MODEL, POLICY, SCHEMA, FLAGSHIP ARCHITECTURE, DECLARED ZONE, etc. Artifact Type is never used as a substitute for Maturity Status.

See [architecture/evidence/EVIDENCE_MODEL.md](architecture/evidence/EVIDENCE_MODEL.md) for qualification criteria per level.

## 10 Core Questions

1. Who is Viktors Simonenko?
	Systems Integration Engineer focused on integrating physical and digital engineering domains.
2. What systems are engineered?
	Cyber-physical, edge, infrastructure, observability, security, and intelligence-enabled systems, with maturity classified per component. SEP architecture artifacts are primarily CONCEPT/DESIGN; a separately maintained public application has bounded IMPLEMENTATION/EXPERIMENT evidence.
3. What is the architectural philosophy?
	Deterministic control with evidence-driven evolution under explicit constraints.
4. What is ERICAOS?
	Flagship architecture for a local-first cyber-physical engineering runtime with mixed component maturity, including components labeled IMPLEMENTED — PRIVATE; see [projects/ericaos/README.md](projects/ericaos/README.md).
5. What is the CPS model?
	Physical-world control loop with multi-stage telemetry emission and a closed feedback path: see [architecture/cps/CPS_CONTROL_LOOP.md](architecture/cps/CPS_CONTROL_LOOP.md).
6. What is the engineering evidence model?
	A strict epistemic hierarchy from idea to validated result: see [architecture/evidence/EVIDENCE_MODEL.md](architecture/evidence/EVIDENCE_MODEL.md).
7. What systems have been implemented?
	SEP itself is an architecture and evidence framework, not an integrated deployed product. A separately maintained public browser application demonstrates a bounded implementation and automated software checks; see [Golden Greens Spatial Product System](projects/golden-greens-spatial-system/README.md) and [CASE-011](case-studies/CASE-011/README.md). Private implementation claims remain explicitly separated.
8. What can be independently verified?
	Public architecture can be inspected, and the linked Spatial Product System source and cited CI record can be inspected at the exact revision recorded in CASE-011. This does not establish physical, manufacturing, or end-to-end operational verification.
9. What remains experimental or unresolved?
	Items marked HYPOTHESIS, DESIGN, or `[UNRESOLVED_SPEC: Requires Hardware/Code Verification]` throughout architecture/ and case-studies/.
10. How does this architecture evolve?
	Through the engineering loop: observe, measure, validate, and update architecture with evidence, per [architecture/evolution/README.md](architecture/evolution/README.md) and [architecture/TRACEABILITY.md](architecture/TRACEABILITY.md).

## Evidence Policy

Do not invent benchmarks, deployments, customers, certifications, measurements, test results, or implementation status.

Allowed Maturity Status values:

- CONCEPT
- HYPOTHESIS
- DESIGN
- IMPLEMENTATION
- EXPERIMENT
- MEASURED
- VERIFIED
- `[UNRESOLVED_SPEC: Requires Hardware/Code Verification]`

## Repository Map

- Canonical architecture: [ARCHITECTURE.md](ARCHITECTURE.md)
- Canonical terminology: [docs/foundations/TERMINOLOGY.md](docs/foundations/TERMINOLOGY.md)
- Layer contracts: [architecture/LAYER_CONTRACTS.md](architecture/LAYER_CONTRACTS.md)
- CEA / CPBS reference architecture: [architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md](architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
- Measurement and liquid-dosing contract: [architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md](architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md)
- CEA sensor diagnostic reference: [architecture/cps/CEA_SENSOR_DIAGNOSTIC_REFERENCE.md](architecture/cps/CEA_SENSOR_DIAGNOSTIC_REFERENCE.md)
- CEA sensor diagnostic reference: [architecture/cps/CEA_SENSOR_DIAGNOSTIC_REFERENCE.md](architecture/cps/CEA_SENSOR_DIAGNOSTIC_REFERENCE.md)
- Edge Data Fabric architecture: [architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md](architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md)
- UCKA / ASK / Seed NN boundaries: [architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md](architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)
- Model lifecycle and inference contract: [architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md](architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md)
- Knowledge provenance architecture: [architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md](architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
- Engineering method and evidence gates: [docs/engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md](docs/engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md)
- Engineering commercialization and validation: [docs/engineering/ENGINEERING_COMMERCIALIZATION_AND_VALIDATION.md](docs/engineering/ENGINEERING_COMMERCIALIZATION_AND_VALIDATION.md)
- Security research governance: [architecture/security/SECURITY_RESEARCH_GOVERNANCE.md](architecture/security/SECURITY_RESEARCH_GOVERNANCE.md)
- Adjacent off-chain application example: [Wishtoken](projects/wishtoken/README.md), [CASE-013](case-studies/CASE-013/README.md)
- Engineering commercialization and validation: [docs/engineering/ENGINEERING_COMMERCIALIZATION_AND_VALIDATION.md](docs/engineering/ENGINEERING_COMMERCIALIZATION_AND_VALIDATION.md)
- Security research governance: [architecture/security/SECURITY_RESEARCH_GOVERNANCE.md](architecture/security/SECURITY_RESEARCH_GOVERNANCE.md)
- Adjacent off-chain application example: [Wishtoken](projects/wishtoken/README.md), [CASE-013](case-studies/CASE-013/README.md)
- Cross-repository source integration register: [docs/SOURCE_INTEGRATION_REGISTER.md](docs/SOURCE_INTEGRATION_REGISTER.md)
- CEA / CPBS reference architecture: [architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md](architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
- Measurement and liquid-dosing contract: [architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md](architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md)
- Edge Data Fabric architecture: [architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md](architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md)
- UCKA / ASK / Seed NN boundaries: [architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md](architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)
- Model lifecycle and inference contract: [architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md](architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md)
- Knowledge provenance architecture: [architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md](architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
- Engineering method and evidence gates: [docs/engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md](docs/engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md)
- Cross-repository source integration register: [docs/SOURCE_INTEGRATION_REGISTER.md](docs/SOURCE_INTEGRATION_REGISTER.md)
- AI authority contract: [architecture/security/AI_AUTHORITY_CONTRACT.md](architecture/security/AI_AUTHORITY_CONTRACT.md)
- Failure and recovery model: [architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md](architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md)
- Threat model: [architecture/security/THREAT_MODEL.md](architecture/security/THREAT_MODEL.md)
- Evidence model: [architecture/evidence/EVIDENCE_MODEL.md](architecture/evidence/EVIDENCE_MODEL.md)
- Traceability: [architecture/TRACEABILITY.md](architecture/TRACEABILITY.md)
- Repository structure and document ownership: [docs/REPOSITORY_STRUCTURE.md](docs/REPOSITORY_STRUCTURE.md)
- Public/private publication policy: [docs/PUBLICATION_BOUNDARY.md](docs/PUBLICATION_BOUNDARY.md)
- Imported project candidate register and manifesto-domain inventory: [docs/PROJECT_CANDIDATE_REGISTER.md](docs/PROJECT_CANDIDATE_REGISTER.md)
- Public application example: [Golden Greens Spatial Product System](projects/golden-greens-spatial-system/README.md) and [CASE-011](case-studies/CASE-011/README.md)
- Systems manifesto: [SYSTEMS_ENGINEERING_MANIFESTO.md](SYSTEMS_ENGINEERING_MANIFESTO.md)
- Civilizational model: [CIVILIZATIONAL_SYSTEM_MODEL.md](CIVILIZATIONAL_SYSTEM_MODEL.md)
- Competency matrix: [COMPETENCY_EVIDENCE_MATRIX.md](COMPETENCY_EVIDENCE_MATRIX.md)
- Machine-readable schemas: [schemas](schemas)
- Foundations and domain docs: [docs](docs)
- Layered architecture: [architecture](architecture)
- Flagship and related projects: [projects](projects)
- Structured case studies: [case-studies](case-studies)
- Declared zones (currently empty): [tests](tests), [experiments](experiments), [measurements](measurements), [evidence](evidence)

## Public Application Example

The [Golden Greens Spatial Product System](projects/golden-greens-spatial-system/README.md) is a separately maintained public browser application for parametric CEA product configuration and conceptual spatial visualization. It is not a deterministic controller, SCADA runtime, manufacturing release, or ERICA OS subsystem. Its bounded implementation and software-check evidence are described in [CASE-011](case-studies/CASE-011/README.md).

## Repository Governance

The repository is organized by artifact responsibility. Canonical architecture contracts live under `architecture/`; project profiles under `projects/`; structured case studies under `case-studies/`; foundations and governance under `docs/`; and machine-readable contracts under `schemas/`. See [Repository Structure](docs/REPOSITORY_STRUCTURE.md) and [Publication Boundary](docs/PUBLICATION_BOUNDARY.md).

## Final Portfolio Message

This is not a collection of scripts, and it is not a claim of deployed capability.

It is an engineering specification and evidence framework for understanding, designing, and — once implemented and measured — operating, observing, and evolving real-world systems.

From physical laws to software architecture.
From sensors to intelligence.
From infrastructure to civilization-scale systems.
From observation to validated engineering change.
