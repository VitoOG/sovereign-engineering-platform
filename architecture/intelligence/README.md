# Intelligence Architecture

Artifact Type: SPEC

Maturity Status: DESIGN

Canonical authority contract: [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md). This document classifies responsibilities and interfaces; it does not replace the authority contract or claim an integrated runtime.

## 1. Purpose

The intelligence layer provides bounded reasoning, classification, planning, model-assisted analysis, and orchestration support to engineering workflows. It consumes validated state and source-grounded knowledge and produces recommendations or candidate outputs with provenance and uncertainty.

It is not the owner of physical process state, safety interlocks, or deterministic actuation authority.

## 2. Distinct Computational Responsibilities

| Responsibility | Suitable behavior | Authority boundary |
|---|---|---|
| Deterministic computation | Explicit algorithms, typed inputs, repeatable transformations, numerical evaluation | Output is reproducible only within defined inputs, implementation, and numeric constraints |
| Learned computation | Classification, prediction, ranking, anomaly candidates, learned representations | Output is probabilistic or model-dependent; it is not canonical truth |
| Model lifecycle | Model identity, dataset lineage, train/validation/test separation, evaluation, checkpoint identity, review, promotion, and rollback | Promotion requires explicit evaluation and approval; no autonomous promotion is implied |
| Reasoning and orchestration | Task decomposition, bounded specialist execution, model selection, result synthesis, and explanation | Orchestration does not grant tool permissions or actuation authority |
| Knowledge services | Source acquisition, extraction, semantic retrieval, and reviewed knowledge access | Retrieval results retain source provenance and review status |
| Policy and execution | Capability resolution, policy decisions, approved command creation, deterministic execution | Defined by the AI Authority Contract; physical control remains local and deterministic |

These are separate responsibilities even where a future implementation hosts them in one process or on one device.

## 3. Data and Decision Flow

`VALIDATED STATE / SOURCE MATERIAL → PROVENANCE-AWARE CONTEXT → DETERMINISTIC OR LEARNED COMPUTATION → ANALYSIS / RECOMMENDATION → POLICY VALIDATION → HUMAN OR DETERMINISTIC DECISION`

Not every output enters the physical control path. Reports, simulations, search results, and engineering advice may terminate at a human-facing interface.

Model outputs must retain, where applicable:

- Model and provider identity, version, weight/artifact digest, and runtime configuration.
- Input source identities, revisions, and relevant state timestamps.
- Dataset and evaluation lineage for learned models.
- Task class, constraints, resource budget, and selected worker.
- Output schema, uncertainty or confidence semantics, and validation status.
- Review decision and the provenance of any accepted downstream artifact.

## 4. Authority and Safety

AI or model output is advisory until accepted through the documented policy path. Prompts, role descriptions, model confidence, and agent orchestration are not security controls.

Prohibited direct paths include:

- LLM → GPIO
- LLM → relay
- LLM → pump or dosing
- LLM → safety-critical actuator

The local deterministic controller owns state transitions, interlocks, safe-state behavior, and actuation. Any proposed command must pass capability resolution, policy validation, and deterministic execution as defined in the [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md).

## 5. Integration Boundaries

- ERICA OS is an engineering/runtime and orchestration environment; it does not replace the deterministic CPS controller.
- A deterministic computational kernel is distinct from a probabilistic ML/DL model.
- Model contracts and evaluation lifecycle are distinct from a neural-network training or inference engine.
- Smart Library / knowledge services own source lineage and reviewed knowledge representations; they are not merely anonymous prompt context.
- CPS applications consume approved outputs through explicit, versioned interfaces. They do not inherit authority from a model or visualization client.

These are responsibility boundaries, not claims that the corresponding subsystems are currently integrated or deployed.

## 6. Maturity and Verification

This document is DESIGN-level. It defines architectural responsibilities and boundaries only. It does not claim:

- A unified deterministic and neural execution engine.
- A currently operational multi-model router or specialist swarm.
- A production model registry, training pipeline, or autonomous model promotion service.
- Enforced policy execution unless implementation and conformance tests are linked.
- Any direct model-to-actuator integration.

Future implementation claims require exact source revisions, versioned interfaces, repeatable tests, resource measurements, failure behavior, and evidence references. The layer remains subordinate to the [L0-L6 contracts](../LAYER_CONTRACTS.md).
