# Model Lifecycle and Inference Contract

Artifact Type: MODEL / INFERENCE INTERFACE SPECIFICATION

Maturity Status: DESIGN PROPOSAL FOR THE FULL INFERENCE / REGISTRY CONTRACT. A narrower Seed NN dataset/model/evaluation metadata, provenance and lifecycle package is implemented and CI-verified; no complete neural engine or production model registry is claimed.

## 1. Purpose and ownership

This contract defines the metadata and interface boundaries expected of a future neural-model engineering component. Seed NN owns model artifacts, neural computation, training/evaluation records and inference adapters. ERICA OS or another external orchestrator owns task routing, workflow state, permissions and agent missions. Smart Library owns source preservation and approved knowledge. CPS controllers own physical authority.

A model registry entry or model role does not grant capabilities to files, networks, tools or devices.

## 2. Immutable model identity

Every model version should declare:

| Field | Requirement |
|---|---|
| `model_id`, `version` | Stable logical identity and immutable version |
| `architecture_id` | Model family and architecture definition |
| `architecture_config_digest` | Digest of exact architecture/configuration |
| `weights_digest` | Digest of exact checkpoint/weight bytes |
| `artifact_uri` | Retrieval location; never a replacement for digest |
| `input_schema`, `output_schema` | Versioned request and result contracts |
| `preprocessing_id`, digest | Exact preprocessing configuration and version |
| `tokenizer_id`, digest | Required when text tokenization is used |
| `framework`, `runtime` | Serialization, framework and runtime versions |
| `quantization` | Method, precision and grouping/configuration |
| `device_capabilities` | Supported CPU/ARM/GPU/accelerator profiles |
| `resource_envelope` | Memory, context, concurrency, timeout and token limits |
| `provenance` | Source, revision, authorship/build lineage and license basis |
| `intended_use`, `prohibited_use` | Scope, assumptions and limitations |
| `evaluation_ref` | Exact protocol, data and evaluation record |
| `release_status` | Draft, built, trained, evaluated, reviewed, promoted, rejected or rolled back |

An alias such as `latest` is a mutable convenience pointer. Every inference record must resolve it to an exact model version and weights digest. A digest proves byte identity relative to that digest; it does not prove authorship, license, safety or scientific correctness.

## 3. Training and evaluation provenance

A training run should bind:
- dataset identity, version and digest;
- data access/license basis;
- preprocessing and feature pipeline identity;
- train/validation/test split identity and method;
- code commit and dependency/toolchain versions;
- architecture/configuration and initialization;
- random seed and determinism limitations;
- optimizer, loss, hyperparameters and stopping criterion;
- checkpoint identity and digest;
- hardware, precision and runtime;
- failures, skipped data and transformation lineage.

Train, validation and test roles must remain separate. Time-dependent, grouped or correlated data require split policies that prevent leakage. Do not tune a final decision threshold on the held-out test set.

### 3.1 Training Run record

A reproducible `TrainingRun` should bind the exact model and dataset identities to the execution that produced an artifact. Its DESIGN-level machine contract is [training-run.schema.json](../../schemas/training-run.schema.json). Minimum fields include run identity/status, model ID/version, dataset ID/version/digest, code revision, dependency-lock digest, preprocessing revision, split-policy identity, random seed (or explicit null), objective, optimizer, hyperparameters, hardware profile, runtime/framework versions, start/end timestamps, checkpoint digest, log reference and failure summary.

A run record proves what was requested or recorded, not that the resulting model is useful, unbiased or reproducible. It must not be reconstructed retroactively from a checkpoint without clearly marking unknown execution details.

A model-quality claim requires task-appropriate metrics, units/direction, uncertainty, subgroup analysis where relevant, baselines, repeated-run semantics and limitations. Throughput, latency, memory and energy values are measured fields only when an actual measurement record exists.

## 4. Inference request

A versioned request should contain:

```text
request_id
model_id / version OR alias with resolved identity
input_schema / payload_reference
preprocessing_id / digest
runtime / device constraints
deadline / timeout / resource_budget
data_residency / egress_constraints
caller_id / declared_use_context
correlation_id
```

## 5. Inference result

A response should contain:

```text
request_id
resolved_model_id / version
weights_digest
backend / runtime / device / configuration
output_schema / payload_reference
uncertainty_semantics, only when defined for this task
measured_timing / resource_usage, only when actually collected
warnings / truncation / fallback / failure metadata
provenance / evaluation_reference
```

Unknown or malformed outputs are rejected or marked invalid, not silently coerced to valid domain state.

## 6. Adapter contract

Every adapter must define supported formats/operators, unsupported-feature behavior, numeric precision, memory/context limits, timeout/cancellation/concurrency, device selection, fallback conditions, deterministic/reproducibility limits, logging/provenance and data egress.

The initial reference path should be a simple CPU backend. ARM/edge/GPU support must be added only with compatibility declarations and measurements. A llama.cpp/Ollama/ONNX/PyTorch adapter is an external backend, not evidence that a native Seed NN engine exists.

## 7. Router and fallback ownership

Task routing and provider fallback belong to ERICA OS or an external orchestrator, not the neural math core.

Selection may consider task contract, schema, measured task quality, data locality, allowed egress, device resources, deadline, concurrency and model lifecycle status.

Fallback is allowed only for a declared failure class and an eligible alternative. It must never:
- move private data to an unapproved provider;
- bypass model approval or output-schema checks;
- expand caller capabilities;
- convert failed authorization into ALLOW;
- invoke an actuator or bypass deterministic validation.

Record original selection, failure class, fallback selection, retry count and final outcome.

## 8. Model promotion and rollback

A future release lifecycle should distinguish construction, training, evaluation, review, promotion, rejection, supersession and rollback. A successful training job or single metric does not equal promotion.

Promotion requires an explicit decision record binding the exact artifact digest, evaluation protocol/results, intended use, limitations, reviewer/approver and rollback target. The DESIGN-level [promotion-decision.schema.json](../../schemas/promotion-decision.schema.json) captures this decision record. `PROMOTE` is an approval decision only; it does not deploy the model, grant tool permissions or authorize physical actuation. Rollback restores a previously accepted artifact/configuration; it does not merely move an alias.

These are target states; no autonomous promotion service is claimed.

## 9. Authority and safety

Model output is an estimate or proposal. Prompts, confidence values, model registry records or a successful inference response do not grant execution authority.

No model exposes direct GPIO/relay/pump/dosing/heating/valve or safety-interlock control. Any physical action must follow the separately governed path:

`INTENT → CAPABILITY RESOLUTION → POLICY VALIDATION → HUMAN APPROVAL WHEN REQUIRED → APPROVED COMMAND → DETERMINISTIC EXECUTOR → PHYSICAL FEEDBACK → EVIDENCE`

The local deterministic controller and independent safety mechanism remain authoritative.

The machine-readable [Training Run schema](../../schemas/training-run.schema.json) and [Promotion Decision schema](../../schemas/promotion-decision.schema.json) are DESIGN contracts. The private Seed NN package currently supplies a narrower DatasetManifest / ModelManifest / EvaluationReport and lifecycle foundation; the additional schemas do not claim those records or a training engine are implemented there.

## 10. Provenance and maturity

Source: SRC-SEEDNN-001 baseline `6b23992e30ddfccf44fb9c438799e1636089d90d`, integration RFC artifact `docs/SEP-ARCHITECTURE-INTEGRATION.md` (RFC v1.0.0-DRAFT, 2026-12-28, PROPOSED / NOT IMPLEMENTED / NOT RATIFIED).

This document is a derived design reference. A narrower Python baseline is implemented: DatasetManifest, ModelManifest and EvaluationReport validation; SHA-256 byte/file helpers; and explicit candidate lifecycle transitions with digest-reference requirements. CI run 52262017182 passed 22 tests on Python 3.11 and 22 on Python 3.12 at the reviewed source revision. The baseline does not provide training, neural numerical computation, an inference adapter/server, registry service, model-quality evaluation execution, identity/signature enforcement or autonomous deployment. The RFC remains unratified.
