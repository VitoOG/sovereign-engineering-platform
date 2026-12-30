# Seed NN — Neural Model Engineering

Artifact Type: NEURAL MODEL ENGINEERING PROFILE

Parent Architecture: [Unified Computational and Intelligence Architecture](../../architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)

Maturity Status: DESIGN PROPOSAL / NOT RATIFIED. The reviewed source RFC is explicitly PROPOSED / NOT IMPLEMENTED / NOT RATIFIED.

Source ID: SRC-SEEDNN-001 (private source; repository identity is not published in this profile)

Reviewed main revision: `6b23992e30ddfccf44fb9c438799e1636089d90d`

## System Role

Seed NN is a specialized neural-model engineering component. Its intended role is to own neural numerical mechanisms and the lifecycle of models, datasets, training runs, checkpoints, evaluation and inference contracts.

It is not ASK, ERICA OS, a task router, agent platform, Smart Library, knowledge graph, model marketplace or CPS control plane.

## Proposed Seed NN Responsibilities

The 2026-12-28 RFC assigns Seed NN the following future responsibilities:
- model, dataset, training-run, checkpoint, evaluation and inference contracts;
- tensor semantics, operators, computation graph, automatic differentiation, layers, losses, optimizers and training;
- native model package format and immutable model/configuration identity;
- inference backend adapters with declared capabilities and resource envelopes;
- reproducible model evaluation;
- candidate/review/promotion/rejection/rollback lifecycle.

The RFC notes that most engine/backend/evaluation items remain future implementation targets. The current profile must not be interpreted as evidence that these components are implemented.

## External Ownership Boundaries

| Capability | Intended owner |
|---|---|
| Task classification, model routing, provider fallback | ERICA OS / external orchestrator |
| Agent mission and worker coordination | ERICA OS / agent runtime |
| Source registration, preservation, extraction and approved knowledge | Smart Library / ERICA Library |
| Policy, authorization and tool permissions | External runtime / policy layer |
| Physical control and safety interlocks | Local deterministic CPS controller |
| Neural computation and model lifecycle | Seed NN |

A model role or registry entry does not grant tool permissions. Retrieved content and model output are untrusted input until validated.

## Model Identity and Evaluation

Every model version should bind exact model/version, architecture/configuration digest, weight digest, preprocessing/tokenizer identity, input/output schemas, runtime/quantization/device requirements, resource envelope, provenance, intended/prohibited use and evaluation record.

Training, validation and test datasets remain distinct. A benchmark result must identify data/split/protocol/code/model/checkpoint/runtime/device/metrics and limitations. A training job or single metric does not equal promotion.

## Inference and Authority

Inference request/result contracts must record caller, request ID, exact model/checkpoint digest, schemas, resource/deadline/egress constraints, backend/device, warnings, failures and measured metrics only where actually measured.

The model may return prediction, estimate or proposal. It must not directly invoke GPIO, relays, pumps, dosing, heating, valves or safety interlocks. Physical action remains outside Seed NN and under the deterministic control and safety architecture.

## Implementation and Acceptance Status

The reviewed repository includes documentation and an RFC. No claim is made here of:
- a runnable native neural engine;
- a completed training loop;
- a production inference server;
- model registry service or model promotion automation;
- measured CPU/ARM/GPU performance;
- direct integration with ERICA OS or a CPS controller.

The next gate is to select one bounded learning task and dataset, define evaluation and acceptance before choosing complexity, implement a deterministic CPU reference path, then add model identity and inference interfaces.

## Provenance

- SRC-SEEDNN-001 baseline: `6b23992e30ddfccf44fb9c438799e1636089d90d`.
- RFC: `docs/SEP-ARCHITECTURE-INTEGRATION.md`, v1.0.0-DRAFT, 2026-12-28.

No source implementation or private data has been copied into SEP.
