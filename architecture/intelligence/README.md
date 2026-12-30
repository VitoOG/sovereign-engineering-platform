# Intelligence Architecture

Artifact Type: SPEC

Maturity Status: DESIGN

Canonical authority contract: [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md).

## Architecture Entry Points

- [Unified Computational Knowledge Architecture (UCKA)](../../projects/unified-computational-knowledge-architecture/README.md) — umbrella system-of-systems model; the intelligence/computation architecture below is one projection of that wider model.

- [Computational and Intelligence Architecture](COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md) — UCKA umbrella, ASK deterministic kernel research, Seed NN neural-model engineering, ERICA OS orchestration and CPS authority boundaries.
- [Model Lifecycle and Inference Contract](MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md) — immutable model identity, training/evaluation provenance, inference request/result and bounded fallback.
- [ERICA OS Runtime and Node Architecture](ERICA_RUNTIME_AND_NODE_ARCHITECTURE.md) — local/mobile/remote node roles, on-demand sessions, task routing, context, tools and recovery.
- [Context Routing and Runtime Benchmark](CONTEXT_ROUTING_AND_RUNTIME_BENCHMARK.md) — historical inference failure evidence and proposed B0–B5 controlled benchmark.
- [Context Profile and Tool Contract](CONTEXT_PROFILE_AND_TOOL_CONTRACT.md) — context layers, role/skill/tool separation, policy boundary and evaluation lifecycle.
- [ERICA Model Routing](../../projects/ai-model-routing/README.md) — model selection and orchestration profile.
- [Seed NN](../../projects/seed-neural-engine/README.md) — CI-verified dataset/model/evaluation contracts and lifecycle foundation; neural numerical engine and training backend remain unimplemented.
- [Algorithmic Seed Kernel](../../projects/algorithmic-seed-kernel/README.md) — deterministic computational substrate research.

AI role: reasoning, classification, task analysis, orchestration support, candidate generation and explanation.

Not AI role: canonical source authority, safety interlocks, unvalidated state promotion, policy bypass or direct physical actuation.

## Separation of Responsibilities

- UCKA is an umbrella architecture model, not an executable.
- ASK researches a minimal deterministic computational substrate; its inspected remote source workspace contains no runnable ASK implementation.
- Seed NN has a CI-verified contract/provenance/lifecycle foundation; the neural numerical engine and integration RFC remain unimplemented/unratified.
- ERICA OS owns external runtime/orchestration and task workflow.
- Smart Library / ERICA Library owns source and approved knowledge lineage.
- Local deterministic CPS controllers own physical actuation and independent safety.

These are responsibility boundaries, not claims that the subsystems are integrated.
