# Algorithmic Seed Kernel (ASK)

Artifact Type: COMPUTATIONAL SUBSTRATE RESEARCH PROFILE

Parent Architecture: [Unified Computational Knowledge Architecture (UCKA)](../unified-computational-knowledge-architecture/README.md) / [Computational and Intelligence Architecture](../../architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)

Maturity Status: RESEARCH / CONCEPT. The inspected remote source snapshot contains architecture and evidence records, not a published runnable ASK implementation.

Source ID: SRC-ASK-001 (private source; repository identity is not published in this profile)

Reviewed main revision: `c34479f165d16f3a742fd9d8c199e427beb08cb9`

## UCKA Position

ASK is one bounded computational domain inside UCKA. It is not the whole architecture and does not absorb semantic knowledge, Information Geography, learned models, runtime orchestration, distributed transport or domain-specific CPS control. The umbrella conceptual model and its current research boundaries are described in [UCKA](../unified-computational-knowledge-architecture/README.md).

## System Role

Algorithmic Seed Kernel investigates a compact, inspectable computational core built from explicit primitives, composition rules, state transitions and deterministic evaluation.

The working hypothesis is that a small computational substrate may provide reusable mechanisms across heterogeneous domains. This has not been demonstrated as a working cross-device runtime or production CPS implementation.

## Intended Responsibility

Candidate responsibilities:
- typed input/output values and explicit errors;
- deterministic primitive operations and composition;
- explicit state and state-transition semantics;
- bounded evaluation and resource behavior;
- invariant and constraint checks;
- stable serialization/replay behavior;
- reproducible builds and direct tests.

The exact primitive set, formal Seed definition, state model, composition semantics, execution model and learning boundary remain open research questions.

## Explicit Exclusions

ASK is not:
- a neural network or LLM runtime;
- Smart Library or a document ingestion/search platform;
- a knowledge graph or semantic database;
- ERICA OS or agent orchestration;
- a network/transport stack or distributed device runtime;
- an operating system, PLC, safety controller or direct actuator controller.

Domain models, calibration coefficients, taxonomies, source ingestion, prompts and hardware adapters remain outside the minimal kernel unless a specific primitive is shown to be universal, typed and required by the kernel contract.

## Repository Evidence

The pinned SRC-ASK-001 baseline documents:
- research and project architecture;
- UCKA Canonical Model 0.1.0;
- source and local workspace evidence;
- ERICAOS reconstruction records kept as contextual/non-canonical material.

The project-status record explicitly states that no ASK source file, Cargo manifest or runnable ASK test suite is present in the inspected remote tree. The local baseline is directory-level evidence only; canonical local source lineage and reproducible native build remain unresolved.

No implementation, training, benchmark, distributed runtime or autonomous learning result is claimed here.

## Relationship to Other Systems

- UCKA is the umbrella conceptual architecture.
- Smart Library / ERICA Library owns knowledge preservation and provenance.
- Seed NN is a separate neural-model engineering component.
- ERICA OS is a separate operating and orchestration environment.
- CPS applications consume bounded computational results through their own deterministic contracts.

These are architectural relationships, not evidence of integrated software.

## Next Verification Gates

1. Inspect the authoritative local ASK source tree and pin its exact commit/working-tree identity.
2. Reconcile Python, Rust/native and assembly generations.
3. Define the minimal typed primitive and state-transition contracts.
4. Build from a clean checkout with pinned toolchain/dependencies.
5. Run direct unit/conformance tests and preserve outputs.
6. Verify deterministic replay and resource bounds.
7. Keep domain adapters, source ingestion and physical I/O outside the minimal core.

## Provenance

- SRC-ASK-001 baseline: `c34479f165d16f3a742fd9d8c199e427beb08cb9`.
- UCKA Canonical Model 0.1.0: blob `3c32067f243e8ba504ca2b88691846fd7b7b6747`.
- Project status: blob `9474db557f765bc8082a49b7caa1f57e1f6df015`.
- Repository boundaries: blob `c7fbccf81f03cb9d06edd99e33838f6b217ee361`.

This public profile is a derived research summary. It does not expose private local source or claim remote implementation.
