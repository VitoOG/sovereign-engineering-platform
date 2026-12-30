# Unified Computational and Intelligence Architecture

Artifact Type: CROSS-PROJECT COMPUTATIONAL ARCHITECTURE

Maturity Status: DESIGN / RESEARCH BASELINE. UCKA is a documented architecture model; ASK source implementation is not present in the inspected remote baseline; Seed NN has a CI-verified contract/provenance/lifecycle foundation but its neural engine and integration RFC remain unimplemented/unratified; ERICA OS is a separate runtime lineage.

## 1. Purpose

This document defines the computational and intelligence projection of the broader [Unified Computational Knowledge Architecture (UCKA)](../../projects/unified-computational-knowledge-architecture/README.md). UCKA also covers observation, provenance, semantic knowledge, Information Geography, mathematical methods, cybernetics, distributed infrastructure and domain applications; this document concentrates on the boundaries among deterministic computation, learned computation, knowledge and runtime orchestration.

This document reconciles the computational and intelligence-related architectures across SEP, AIKERNEL, Seed NN and ERICA OS without collapsing their identities.

The central rule is to separate:
- knowledge representation and provenance;
- deterministic computation;
- learned/probabilistic computation;
- runtime/orchestration;
- policy and authorization;
- physical control and independent safety.

A useful capability is not automatically part of the kernel, a model engine, the knowledge store or the runtime.

## 2. UCKA: umbrella architecture

The Unified Computational Knowledge Architecture (UCKA) is a system-of-systems model for representing, organizing, validating, computing over, learning from and acting upon information about heterogeneous domains while preserving identity, provenance, explicit state and bounded authority.

The current UCKA model defines a conceptual flow:

`REALITY / DOMAIN SYSTEMS → OBSERVATION / SOURCE ACQUISITION → EVIDENCE + PROVENANCE → SEMANTIC REPRESENTATION / KNOWLEDGE → MATHEMATICAL MODELS + COMPUTATIONAL METHODS → DETERMINISTIC COMPUTATION (ASK) + LEARNED / PROBABILISTIC METHODS (ML/DL) → POLICY / ORCHESTRATION → DOMAIN SYSTEMS / CPS / HUMAN INTERFACES → FEEDBACK / EVIDENCE`

This is not a required serial deployment pipeline and not evidence that these domains are integrated in software.

UCKA is not one executable, database, neural model, operating system, controller or universal formula. It is an architecture map of separately governed responsibilities.

## 3. Semantic information model

The information model must distinguish:

| Category | Meaning | Example |
|---|---|---|
| Entity | Identifiable thing, system, device, agent, material, location or abstract object | pH probe, greenhouse zone |
| Phenomenon / process | Occurrence, behavior, effect or evolving process | evaporation, pressure drop |
| Nomenclature | Governed names, identifiers, symbols, synonyms and naming rules | canonical parameter name and unit |
| Taxonomy | Scoped classification system | sensor → chemical sensor → pH sensor |
| Relation | Typed connection between records/concepts | installed_in, measures, depends_on |
| Attribute / property | Typed characteristic | range, material, rated voltage |
| State | Versioned/time-bounded condition | pump=OFF, zone=STALE |
| Event | Identified occurrence | measurement_received, command_rejected |
| Action / operation | Requested or performed transformation | sample, calculate, calibrate |
| Measurement / observation | Method-, instrument-, unit- and time-dependent observation | EC sample with calibration |
| Model | Formal representation of behavior or a domain | thermal or ionic model |
| Rule / constraint | Validity, transition or permission condition | maximum pressure |
| Claim | Proposition with source and epistemic status | proposed relationship |
| Evidence / source | Artifact supporting or challenging a claim | source file, test result, measurement record |

Entity is not representation. Phenomenon is not measurement. Nomenclature is not taxonomy. Event is not state. Correlation is not causal mechanism. Observed, possible and permitted states must not be conflated. Unknown, disputed, incomplete and contradictory states must remain representable.

## 4. Distinct architecture owners

### 4.1 Smart Library / ERICA Library — knowledge plane

Owns source registry, original-object preservation, format-aware extraction, normalization, typed knowledge candidates, provenance, review and approved knowledge. Search, embeddings and graph views are rebuildable projections, not authority. See [Knowledge Provenance Architecture](../knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md).

### 4.2 ASK — deterministic computational substrate research

Algorithmic Seed Kernel investigates a compact, typed, inspectable core for primitive operations, composition, explicit state transitions, bounded evaluation and deterministic replay.

Candidate properties:
- typed inputs/outputs and explicit errors;
- deterministic output for fixed inputs, parameters and version;
- explicit state and transition semantics;
- bounded resource behavior;
- invariant/constraint checks;
- stable serialization/replay;
- no arbitrary shell, filesystem, network or actuator authority.

ASK is not a neural network, LLM runtime, document ingester, knowledge graph, agent framework, network stack, operating system or PLC. The inspected AIKERNEL remote repository is a research/evidence workspace; no ASK source implementation or runnable test suite was present at the pinned review baseline. Local source references require separate lineage/build/test reconciliation before a canonical implementation can be selected.

### 4.3 Seed NN — neural model engineering

Seed NN is a specialized neural-model engineering component. Its proposed ownership includes model/dataset/training-run/checkpoint/evaluation/inference contracts, neural numerical primitives, model package identity, inference adapters, reproducible evaluation and model release lifecycle.

The source baseline contains an implemented Python contract/provenance/lifecycle package. Its CI passed 22 tests on Python 3.11 and 22 on Python 3.12 at the reviewed revision. This covers metadata validation, disjoint split IDs, finite evaluation metrics, SHA-256 helper behavior and lifecycle transitions. It does not establish a neural engine, tensor operators, autodiff, optimizer, training loop, inference server, model registry, model-quality benchmark or integrated runtime. The separate 2026-12-28 architecture integration RFC remains DRAFT / PROPOSED / NOT IMPLEMENTED / NOT RATIFIED.

See [Model Lifecycle and Inference Contract](MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md).

### 4.4 ERICA OS — operating and engineering runtime

ERICA OS is a separate runtime and engineering environment for project context, workflow state, agent/model orchestration, build/test operations, evidence governance, release and recovery. Historical generations and current components must be pinned independently. A model provider or prompt is not a runtime permission system.

### 4.5 ERICAOS Engineering Intelligence — task workflow utility

ERICAOS Engineering Intelligence is a separately scoped local CLI for task contracts, offline or model-assisted planning, human plan acceptance, operator-controlled work state, workspace-local evidence and reports. Its reference implementation is CI-verified (19 package tests and 3 inventory utility tests on Python 3.12), but clean target installation, provider interoperability, backup/restore and security acceptance remain open. It is not the ERICA OS core runtime, a shell/tool executor or a physical controller. Plan approval is not execution authorization; verification is an operator attestation. See [ERICAOS Engineering Intelligence profile](../../projects/ericaos-engineering-intelligence/README.md).

### 4.6 CPS / deterministic controller

The physical controller owns validated process state, local deterministic transitions, permissives, interlocks, safe-state behavior and actuator execution. UCKA, ASK, Seed NN, ERICA OS and the Knowledge layer do not acquire physical authority merely through a data or integration interface.

## 5. Deterministic computation versus ML/DL

| Dimension | Deterministic computation | Learned / probabilistic computation |
|---|---|---|
| Basis | Explicit algorithm, equations, parameters and typed inputs | Learned parameters and statistical/model assumptions |
| Reproducibility | Expected for fixed implementation/input/parameters within defined numeric semantics | Depends on data, weights, runtime, randomness and evaluation setup |
| Output | Computed value, state transition or rule result | Prediction, classification, ranking, estimate or proposal |
| Validation | Reference vectors, invariants, boundary/error tests | Dataset identity/splits, metrics, uncertainty, subgroup and robustness evaluation |
| Authority | May be part of a bounded deterministic application when reviewed and authorized | Advisory unless separately validated and passed through policy/authority gates |

A learned output is not a measurement, canonical fact, permission decision or actuator command. A deterministic algorithm is not automatically correct or safe; its domain, units, numeric error and assumptions still require validation.

## 6. Mathematical and domain models

Mathematical methods may include logic, algebra, linear algebra, calculus, probability/statistics, information theory, graph theory, numerical analysis, optimization, control theory, thermodynamics, physical/biological models and cryptographic operations.

Each method requires:
- input/output types and units/dimensions;
- domain and assumptions;
- boundary conditions;
- numeric precision and error behavior;
- deterministic or stochastic semantics;
- versioned parameters;
- invalid-input handling and test vectors.

CEA calibration curves, fertilizer chemistry, pump coefficients, biological weights, equipment ratings and process thresholds remain domain-specific. They must not be embedded as universal ASK constants.

## 7. Integration contract

- UCKA provides the cross-domain conceptual map.
- ASK computes deterministic primitives and explicit transitions.
- Seed NN exposes bounded learned-model interfaces and model lifecycle artifacts.
- Smart Library provides source-grounded, reviewed context.
- ERICA OS selects and orchestrates bounded tasks under policy.
- CPS applications consume approved, versioned configuration/proposals through explicit interfaces.
- Local deterministic controllers and independent hardware safety retain physical authority.

The flow for a learned proposal is:

`TASK CONTRACT → MODEL / ROUTER SELECTION → INFERENCE → SCHEMA + EVIDENCE VALIDATION → POLICY / HUMAN REVIEW → DOMAIN-SPECIFIC DETERMINISTIC ACCEPTANCE`

Not every output needs to reach a physical system. Some outputs terminate as reports, search results, simulations or human-facing recommendations.

## 8. Non-claims and next gates

No unified UCKA runtime, ASK kernel, ML/DL engine, neural training system, cross-platform model router, autonomous learning/promote workflow or direct CPS integration is claimed.

Before implementation:
1. pin ASK local source lineage and exact buildable revision;
2. define the minimal typed primitive/state contract independently of domain features;
3. choose one bounded Seed NN learning task and evaluation dataset before choosing complexity;
4. define immutable model package identity and reproducible evaluation;
5. specify the ERICA OS ↔ Seed NN inference interface and error/resource semantics;
6. validate Smart Library provenance schemas independently;
7. test all CPS integrations with the local controller and safety path outside model authority.

## 9. Provenance

- SRC-ASK-001 baseline `c34479f165d16f3a742fd9d8c199e427beb08cb9`
- `docs/canon/UCKA-CANONICAL-MODEL-0.1.0.md`, blob `3c32067f243e8ba504ca2b88691846fd7b7b6747`
- `README.md`, blob `eca7c55b65c8ba865b5c66f853399edf5c7b7a0f`
- `docs/PROJECT-STATUS.md`, blob `9474db557f765bc8082a49b7caa1f57e1f6df015`
- SRC-SEEDNN-001 baseline `6b23992e30ddfccf44fb9c438799e1636089d90d`
- `docs/SEP-ARCHITECTURE-INTEGRATION.md`, reviewed at that commit; DRAFT / NOT RATIFIED.
