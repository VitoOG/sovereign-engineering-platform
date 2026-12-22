# sovereign-engineering-platform

Engineering systems that operate in the real world.

This repository is the public engineering architecture and evidence framework for cyber-physical systems, sovereign infrastructure, deterministic control, local AI, observability, reliability, and engineering evolution. It is not itself a deployed product or a marketing portfolio. Some related engineering components are developed and maintained in private environments; their existence does not make them public, independently reproducible, or runtime-verified.

## Positioning

Viktors Simonenko
Systems Architect & Cyber-Physical Systems Engineer

Core discipline: Systems Engineering & Integration.

Professional website and service catalogue: [Landingpage source repository](https://github.com/VitoOG/Landingpage), maintained as a separate public presentation surface.

Specialization areas include cyber-physical systems, embedded and deterministic control, industrial and edge integration, Linux infrastructure, local AI, knowledge systems, observability, reliability, engineering assurance, Web3 protocol security, and cross-domain cybersecurity research.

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

## Applied Engineering Project Example

### Golden Greens Spatial Product System

The [Golden Greens Spatial Product System](projects/golden-greens-spatial-system/README.md) is a separately maintained public browser application for parametric CEA product configuration and conceptual spatial visualization. Its source is maintained in the [public project repository](https://github.com/VitoOG/golden-greens-spatial-system), not inside this SEP repository.

The reviewed MVP 0.1 revision includes 11 product families, a WebGL scene, preliminary geometry-derived indicators, and JSON / CSV / OBJ export. Its automated validation workflow passed for revision [ad81004](https://github.com/VitoOG/golden-greens-spatial-system/commit/ad81004a91e2499b81a9c109e45f51a859a52f67) in [CI run 45381051231](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231) on 2026-11-24.

This is evidence of a bounded browser application and its automated checks. It is not evidence of fabrication-ready CAD, complete engineering calculations, physical commissioning, or integration with deterministic control. See [CASE-011](case-studies/CASE-011/README.md).

## Maturity Status vs Artifact Type

Every document in this repository declares two independent fields:

- **Maturity Status** (lifecycle stage of the claim/artifact): CONCEPT, HYPOTHESIS, DESIGN, IMPLEMENTATION, EXPERIMENT, MEASURED, VERIFIED. Unknown/unverifiable details are marked `[UNRESOLVED_SPEC: Requires Hardware/Code Verification]`.
- **Artifact Type** (what kind of thing the document is): SPEC, MODEL, POLICY, SCHEMA, FLAGSHIP ARCHITECTURE, DECLARED ZONE, etc. Artifact Type is never used as a substitute for Maturity Status.

See [architecture/evidence/EVIDENCE_MODEL.md](architecture/evidence/EVIDENCE_MODEL.md) for qualification criteria per level.

## 10 Core Questions

1. Who is Viktors Simonenko?
	Systems architect focused on integrating physical and digital engineering domains.
2. What systems are engineered?
	Cyber-physical, edge, infrastructure, observability, security, and intelligence-enabled systems — with maturity classified per component; public repository artifacts are primarily CONCEPT/DESIGN.
3. What is the architectural philosophy?
	Deterministic control with evidence-driven evolution under explicit constraints.
4. What is ERICAOS?
	Flagship architecture for a local-first cyber-physical engineering runtime with mixed component maturity, including components labeled IMPLEMENTED — PRIVATE; see [projects/ericaos/README.md](projects/ericaos/README.md).
5. What is the CPS model?
	Physical-world control loop with multi-stage telemetry emission and a closed feedback path: see [architecture/cps/CPS_CONTROL_LOOP.md](architecture/cps/CPS_CONTROL_LOOP.md).
6. What is the engineering evidence model?
	A strict epistemic hierarchy from idea to validated result: see [architecture/evidence/EVIDENCE_MODEL.md](architecture/evidence/EVIDENCE_MODEL.md).
7. What systems have been implemented?
	SEP itself remains an architecture and evidence framework, not an integrated deployed product. A separately maintained public application demonstrates bounded implementation and CI-tested behavior; see [CASE-011](case-studies/CASE-011/README.md). Private implementation claims remain explicitly separated.
8. What can be independently verified?
	Public architecture can be inspected, and the linked Spatial Product System source and its recorded CI run can be inspected at the cited revision. This does not establish physical, manufacturing, or end-to-end operational verification.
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
- AI authority contract: [architecture/security/AI_AUTHORITY_CONTRACT.md](architecture/security/AI_AUTHORITY_CONTRACT.md)
- Failure and recovery model: [architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md](architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md)
- Threat model: [architecture/security/THREAT_MODEL.md](architecture/security/THREAT_MODEL.md)
- Evidence model: [architecture/evidence/EVIDENCE_MODEL.md](architecture/evidence/EVIDENCE_MODEL.md)
- Traceability: [architecture/TRACEABILITY.md](architecture/TRACEABILITY.md)
- Imported project candidate register and manifesto-domain inventory: [docs/PROJECT_CANDIDATE_REGISTER.md](docs/PROJECT_CANDIDATE_REGISTER.md)
- Public / private publication boundary: [docs/PUBLICATION_BOUNDARY.md](docs/PUBLICATION_BOUNDARY.md)
- Sanitized Web3 and cybersecurity research portfolio: [docs/SECURITY_RESEARCH_PORTFOLIO.md](docs/SECURITY_RESEARCH_PORTFOLIO.md)
- Systems manifesto: [SYSTEMS_ENGINEERING_MANIFESTO.md](SYSTEMS_ENGINEERING_MANIFESTO.md)
- Civilizational model: [CIVILIZATIONAL_SYSTEM_MODEL.md](CIVILIZATIONAL_SYSTEM_MODEL.md)
- Competency matrix: [COMPETENCY_EVIDENCE_MATRIX.md](COMPETENCY_EVIDENCE_MATRIX.md)
- Machine-readable schemas: [schemas](schemas)
- Foundations and domain docs: [docs](docs)
- Layered architecture: [architecture](architecture)
- Flagship and related projects: [projects](projects)
- Structured case studies: [case-studies](case-studies)
- Declared zones (currently empty): [tests](tests), [experiments](experiments), [measurements](measurements), [evidence](evidence)

## Final Portfolio Message

This is not a collection of scripts, and it is not a claim of deployed capability.

It is an engineering specification and evidence framework for understanding, designing, and — once implemented and measured — operating, observing, and evolving real-world systems.

From physical laws to software architecture.
From sensors to intelligence.
From infrastructure to civilization-scale systems.
From observation to validated engineering change.
