# Intelligence Architecture

Artifact Type: SPEC

Maturity Status: DESIGN

Canonical authority contract: [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md).

## Architecture Entry Points

- [Computational and Intelligence Architecture](COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md) — UCKA umbrella, ASK deterministic kernel research, Seed NN neural-model engineering, ERICA OS orchestration and CPS authority boundaries.
- [Model Lifecycle and Inference Contract](MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md) — immutable model identity, training/evaluation provenance, inference request/result and bounded fallback.
- [ERICA Model Routing](../../projects/ai-model-routing/README.md) — model selection and orchestration profile.
- [Seed NN](../../projects/seed-neural-engine/README.md) — proposed neural model engineering profile.
- [Algorithmic Seed Kernel](../../projects/algorithmic-seed-kernel/README.md) — deterministic computational substrate research.

AI role: reasoning, classification, task analysis, orchestration support, candidate generation and explanation.

Not AI role: canonical source authority, safety interlocks, unvalidated state promotion, policy bypass or direct physical actuation.

## Separation of Responsibilities

- UCKA is an umbrella architecture model, not an executable.
- ASK researches a minimal deterministic computational substrate; its inspected remote source workspace contains no runnable ASK implementation.
- Seed NN is a proposed neural-model engine; its RFC is not implemented or ratified.
- ERICA OS owns external runtime/orchestration and task workflow.
- Smart Library / ERICA Library owns source and approved knowledge lineage.
- Local deterministic CPS controllers own physical actuation and independent safety.

These are responsibility boundaries, not claims that the subsystems are integrated.
