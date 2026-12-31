# Seed NN — Neural Model Engineering

Artifact Type: NEURAL MODEL ENGINEERING PROFILE

Parent Architecture: [Unified Computational and Intelligence Architecture](../../architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)

Source ID: SRC-SEEDNN-001 (private source; source identity and private URLs are not published)

Reviewed source revision: `6b23992e30ddfccf44fb9c438799e1636089d90d`

## Maturity Summary

| Area | Status | Evidence |
|---|---|---|
| Dataset/model/evaluation contracts | IMPLEMENTED | Python dataclasses and fail-closed validators are present |
| Provenance helpers | IMPLEMENTED | SHA-256 byte/file helpers; symlink and non-regular file rejection |
| Model candidate lifecycle | IMPLEMENTED | Explicit state-transition primitive with evidence references and rollback state |
| Automated contract tests | CI-VERIFIED | 22 tests pass on Python 3.11 and 22 on Python 3.12 |
| Neural numerical engine | NOT IMPLEMENTED | No tensor/graph/forward-pass or autodiff engine |
| Training backend and optimizer | NOT IMPLEMENTED | No training loop or optimizer implementation |
| Inference serving / model registry | NOT IMPLEMENTED | No service, registry, or deployed adapter |
| SEP integration RFC | DRAFT / PROPOSED / NOT RATIFIED | Architecture proposal only |

The implemented contracts and governance package are a real software foundation. They are not a neural network and must not be presented as one.

## System Role

Seed NN is a specialized neural-model engineering component. Its long-term role is to own learned numerical mechanisms and the lifecycle of models, datasets, training runs, checkpoints, evaluation and inference contracts.

It is distinct from ASK, the deterministic computational substrate research; ERICA OS, the engineering runtime and orchestration environment; ERICA Library, source preservation and approved knowledge; ERICAOS Engineering Intelligence, a separate task-governance CLI; and deterministic CPS controllers.

## Implemented Contract Foundation

The inspected v0.1.0 package currently provides three core contract groups.

### Dataset manifest

- Stable dataset ID and version.
- Source description and access/license basis.
- Preprocessing and schema metadata.
- Stable sample IDs for train, validation and test.
- Required non-empty splits and disjoint sample membership.
- SHA-256 format validation for the dataset digest.

The validator checks manifest structure and sample-ID overlap. It does not inspect feature content, prove labels, establish representativeness, or detect all temporal, subject, group, or preprocessing leakage.

### Model and evaluation manifests

- Model identity/version, architecture description, input/output schema, dataset lineage, objective, optimizer, intended use and limitations.
- Optional checkpoint digest with an explicit requirement mode for trained artifacts.
- Evaluation reports bound to model and dataset versions/digests, held-out `test` split, protocol, evaluator and finite metric values.

The architecture field is descriptive; the current package does not instantiate a computational graph. A structurally valid metric record is not proof of model quality or scientific validity.

### Provenance and lifecycle

- SHA-256 helpers for byte strings and regular files.
- Symlinks and non-regular file inputs rejected by the file-hashing helper.
- Candidate states: `DRAFT → TRAINED → EVALUATED → REVIEWED → PROMOTED`, with explicit `REJECTED` and `ROLLED_BACK` terminal states.
- Required evidence references for training, evaluation, review and promotion transitions.
- Event records contain actor, timestamp, reason and digest references.

The lifecycle primitive validates state order and digest syntax. It does not implement identity management, cryptographic signatures, access control, artifact registry, or deployment.

The extended public contract direction is `DatasetManifest → ModelManifest → TrainingRun → EvaluationReport → PromotionDecision`. Dataset, model and evaluation foundations are described above. The Training Run and Promotion Decision records added to SEP are DESIGN-level schemas, not implementations of a training engine or autonomous promotion service. See [training-run.schema.json](../../schemas/training-run.schema.json), [promotion-decision.schema.json](../../schemas/promotion-decision.schema.json) and the [Model Lifecycle and Inference Contract](../../architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md).

## CI Evidence

The exact reviewed source revision has a successful CI run:

- Workflow: Seed NN contract tests.
- Run number: 9 (run ID `52262017182`).
- Python 3.11: compile step passed; 22 unit tests passed.
- Python 3.12: compile step passed; 22 unit tests passed.

This verifies the checked-in contract/test scope at that revision. It does not validate a trained model, numerical kernels, a serving runtime, provider interoperability, device performance, or physical behavior.

## Proposed Neural Engine Scope

The 2026-12-28 integration RFC proposes future responsibilities: tensor semantics and numerical operators; computational graph and forward/backward execution; automatic differentiation; layers, losses, optimizers and a controlled training loop; native model package identity; inference adapters with declared hardware/runtime capabilities; reproducible evaluation and governed model release.

The RFC remains **PROPOSED / NOT IMPLEMENTED / NOT RATIFIED**. These items are future targets, not present capabilities.

## External Ownership Boundaries

| Capability | Owner |
|---|---|
| Task classification, model routing and workflow state | ERICA OS / external orchestrator |
| Engineering task contract, plan review and operator evidence workflow | ERICAOS Engineering Intelligence, separately scoped |
| Source registration, preservation, extraction and approved knowledge | ERICA Library |
| Deterministic computation research | ASK |
| Policy, authorization and tool permissions | External deterministic policy/runtime layer |
| Physical control and safety interlocks | Local deterministic CPS controller |
| Neural numerical computation and model lifecycle | Seed NN |

A model role or registry entry does not grant tool permissions. Retrieved content and model output remain untrusted until validated.

## Inference and CPS Authority

Inference may return a prediction, estimate or proposal. It must not directly invoke GPIO, relays, pumps, dosing, heating, valves or safety interlocks.

The permitted boundary is:

`MODEL OUTPUT → SCHEMA / DOMAIN VALIDATION → DETERMINISTIC POLICY → AUTHORIZED APPLICATION`

Any physical action remains under a local deterministic controller and independent safety mechanisms.

## Next Acceptance Gates

1. Select one bounded learning task and dataset.
2. Define target variable, units, schema, split method, leakage constraints and access basis.
3. Define a simple baseline and held-out evaluation protocol before selecting model complexity.
4. Implement a deterministic CPU reference path with numerical tests.
5. Add an end-to-end training/checkpoint record with reproducible inputs.
6. Implement exact model artifact identity and a typed inference request/result contract.
7. Add independent evaluation and explicit promotion/rollback review.
8. Measure performance only with repeatable, hardware-specific tests.

No production inference or CPU/ARM/GPU performance claim is made.

## Provenance

Key source artifacts are pinned under SRC-SEEDNN-001 in the [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md). The source code itself remains outside SEP; only sanitized architecture and evidence summaries are published.
