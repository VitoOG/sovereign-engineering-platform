# ERICA OS Runtime and Node Architecture

Artifact Type: SYSTEM ARCHITECTURE
Maturity Status: DESIGN / SOURCE-DERIVED RECONSTRUCTION
Implementation Status: MIXED BY COMPONENT; THIS DOCUMENT DOES NOT ASSERT A SINGLE DEPLOYED DISTRIBUTED RUNTIME

## 1. Purpose

This document consolidates the ERICA OS runtime boundaries, local inference roles, node responsibilities, task routing, context selection, workflow state, and execution policy into one architecture view.

It is an architecture and source-reconciliation artifact. It is not a declaration that all historical runtime generations are active, mutually compatible, or deployed as one system.

The governing priorities are reliability, simplicity, maintainability, cost, and performance, in that order. The default topology is local-first, observable, reproducible, and able to operate in a degraded state without silently changing authority.

## 2. System boundary

ERICA OS is the engineering operating and orchestration environment. It coordinates context, task state, model selection, tools, project workspaces, evidence capture, and verification.

It does not own every domain-specific state machine:

- ERICA OS owns task identity, workflow execution, context selection, and orchestration state.
- ERICA Library owns the source-to-knowledge lifecycle and approved knowledge lineage.
- The deterministic CPS controller owns local physical control, interlocks, and actuator authority.
- The model runtime executes inference requests but does not decide which external actions are authorized.
- The user remains the approval authority for persistent, destructive, externally visible, or safety-relevant changes.

A deployed component must be identified by repository revision, artifact digest, configuration, runtime process, and verification evidence. A project profile or architecture document is not runtime proof.

## 3. Logical decomposition

| Component | Responsibility | Required boundary |
|---|---|---|
| Model Registry | Exact model identity, weights digest, quantization, tokenizer, context limit, license state, hardware profile, evaluation claims | An alias is not an immutable model identity |
| Inference Adapter | Load/unload, health, streaming, cancellation, timeout, context accounting, resource telemetry, normalized errors | Executes a request; does not own task policy |
| Task Router | Selects a permitted model/worker for a task class | Uses explicit privacy, quality, availability, resource, and latency constraints |
| Context Manager | Loads system, role, project, evidence, and task context as separate bounded layers | Exposes selected sources and truncation |
| Workflow Orchestrator | Job identity, DAG/dependencies, queue, checkpoint, retry, cancellation, timeout, resource budget, result aggregation | One authoritative owner for each persistent task-state domain |
| Tool Router | Converts structured model proposals into typed tool requests | No generic unrestricted shell or implicit permissions |
| Policy Engine | Principal, scope, capability, approval, rate, size, and path validation | Deterministic and independent of model output |
| Evidence Recorder | Captures source revision, locator, command/test result, timestamps, hashes, and outcome | Analysis is not execution; execution is not acceptance |
| Recovery Manager | Last-known-good config, checkpoint restore, cancellation, rollback, degraded mode | Never promotes an unknown or failed state to success |

The separation between these components is a design target. It must not be used to imply that all components already exist in one integrated binary.

## 4. Node roles

The target environment is described by role, not by vendor-specific hardware identity.

| Node role | Primary responsibilities | Explicit non-responsibilities |
|---|---|---|
| Mobile ARM node | Offline-capable lightweight inference, operator interface, local notes, local project context, diagnostic access | Must not require a remote host to start a local session; no autonomous deployment or physical actuation |
| Primary workstation node | Larger local inference, repository analysis, builds, indexing, evaluation, development and integration | Must not silently become the only copy of user data or authoritative controller |
| Low-power edge node | Private connectivity, gateway, administration, health checks, bounded queues, backup coordination and lightweight services | Not assigned heavy token generation by default; not a shared-memory extension for another node |
| CPS controller node | Sensor acquisition, validation, deterministic state, control, interlocks, actuator outputs, local watchdog | No unrestricted LLM or network service in the safety-critical actuation path |

The mobile node must remain useful offline. The workstation may be unavailable without invalidating local mobile state. The edge node may be unavailable without destroying the vault, source repositories, or local inference artifacts.

### 4.1 Logical topology

```mermaid
flowchart TB
    M[Mobile ARM node]
    W[Primary workstation node]
    E[Low-power edge node]
    K[Versioned configuration and source artifacts]
    L[Local knowledge and project data]
    R[Task router and workflow state]
    I[Selected inference adapter]
    P[Deterministic policy and tool executor]
    C[Local CPS controller]
    S[Independent safety interlocks]
    A[Physical actuators]

    K --> M
    K --> W
    L --> M
    L --> W
    E -. health, queue, private connectivity .-> M
    E -. health, queue, private connectivity .-> W
    M --> R
    W --> R
    R --> I
    I --> R
    R --> P
    P -. approved bounded proposal only .-> C
    C --> S
    S --> A

    classDef compute fill:#dbeafe,stroke:#1d4ed8,color:#1e3a8a
    classDef control fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef data fill:#f3f4f6,stroke:#6b7280,color:#111827
    class M,W,E,R,I,P compute
    class C,S,A control
    class K,L data
```

The diagram is a target topology. It does not imply a deployed network, shared memory, shared workflow database, or live connection to the CPS controller. The advisory proposal path is explicitly separated from deterministic control and safety.

### 4.2 Resource admission and disconnected modes

Each node should publish an observed resource profile before accepting a workload. Do not encode one assumed RAM, storage, accelerator or thermal budget for all hardware generations.

| Node role | Admission inputs | Disconnected-mode requirement |
|---|---|---|
| Mobile ARM node | Available RAM, swap policy, model size, context/KV estimate, storage headroom, thermal/battery state and foreground workload. | A selected local model and local project context remain usable without workstation, edge node or external network. |
| Primary workstation node | RAM/VRAM, CPU/GPU availability, storage, concurrent build/index workloads, thermal state and model/runtime identity. | Local tasks continue when mobile or edge infrastructure is unavailable; remote inference is never assumed to be local. |
| Low-power edge node | Memory, persistent storage, queue capacity, CPU load, service health and backup headroom. | Essential gateway/health/queue functions degrade explicitly when disconnected; they do not become a hidden inference dependency. |
| CPS controller node | Control-cycle deadline, memory/stack budget, watchdog margin, I/O timing and local sensor/actuator availability. | Deterministic control and independent protection continue without AI, Internet, workstation, edge services or general-purpose storage. |

A workload is admitted only after the selected node reports sufficient resources for that workload. Resource thresholds are configuration- and hardware-specific. Capture the selected backend, model digest, runtime, node profile and failure reason. Model loading is on-demand; resource failure returns a typed error or requires an explicit alternate selection. No silent model/node/provider failover is permitted.

## 5. Inference modes and routing

### 5.1 Local mode

Inference executes on the selected local node using a locally verified model artifact and runtime. It is the default for offline operation and data that should not leave the device.

Before loading a model, inspect available memory, process footprint, model size, target context, KV-cache estimate, free storage, thermal state, battery/resource budget, and foreground workload.

### 5.2 Remote mode

A request is sent to an explicitly selected remote inference endpoint through an authenticated private path. Each request records the selected backend, model identity, endpoint identity, latency, result state, and failure reason.

Remote inference is an explicit routing choice. It must not be represented as pooled RAM or a transparent extension of local memory.

### 5.3 Distributed mode

Splitting model execution or tensors across nodes is experimental and deferred. It requires a version-specific threat assessment, isolated network boundary, reproducible resource measurements, failure tests, and a demonstrated benefit over local or remote inference.

Distributed execution is not the initial default.

### 5.4 Fallback policy

Fallback must be explicit and observable. The runtime must not silently switch model, node, privacy domain, or provider when the selected backend fails.

A request should terminate with a typed error or enter a user-approved fallback path. The result must preserve the backend actually used.

## 6. On-demand session lifecycle

The mobile execution lifecycle is:

`IDLE → START_REQUEST → DEVICE_PRECHECK → CONFIG_SYNC → CONFIG_VALIDATE → RESOURCE_CHECK → MODEL_RESOLVE → MODEL_LOAD → ACTIVE_SESSION → CHECKPOINT → MODEL_UNLOAD → RELEASE_RESOURCES → IDLE`

Network synchronization is optional. When offline, the session may use the last-known-good local configuration and model artifacts.

Failure handling:

- Invalid configuration: reject activation and retain the last-known-good snapshot.
- Model identity or digest mismatch: refuse model load.
- Insufficient memory, thermal headroom, or storage: refuse the selected resource profile or require a user-selected lower profile.
- Runtime crash or process death: preserve the last durable checkpoint where possible and expose a recoverable error.
- Cancellation or shutdown: stop generation and release resources.
- Remote endpoint loss: terminate or follow an explicit user-approved route; do not silently fail over.

A user action initiates inference. A boot script or permanently resident model process is not required by the target design.

## 7. Context and role loading

Context is composed in bounded layers:

`SYSTEM CORE → ROLE → PROJECT PROFILE → EVIDENCE → TASK`

Each layer has a distinct purpose and source identity. The runtime loads only the layers required by the current task.

A recovered role-routing concept proposes:

- LOW POWER mode: at most one role module and no cross-role synthesis.
- BUILD mode: up to three separately bounded role modules.
- Lazy loading: role definitions are selected by task class rather than concatenating the entire role catalogue.
- Project isolation: unrelated project instructions are excluded unless the task explicitly crosses boundaries.
- Evidence-first retrieval: selected chunks retain source revision, digest, and locator.

These are design candidates. The role dispatcher and token savings have not been independently measured in this source review. See [Context Routing and Runtime Benchmark](CONTEXT_ROUTING_AND_RUNTIME_BENCHMARK.md).

## 8. Tool authority and execution boundary

Model output is untrusted input. The model may analyze, classify, explain, and propose structured tool requests. It does not possess ambient authority.

Required execution path:

`UNTRUSTED INPUT → MODEL PROPOSAL → SCHEMA VALIDATION → PRINCIPAL / SCOPE VALIDATION → POLICY DECISION → ARGUMENT / RESOURCE VALIDATION → APPROVAL WHEN REQUIRED → DETERMINISTIC EXECUTOR → RESULT VALIDATION → AUDIT RECORD`

Requirements:

- Register tools by stable identifier and version.
- Reject unknown tools and malformed arguments.
- Enforce per-tool path roots, size limits, timeouts, rate limits, and network allowlists.
- Treat repository content, documents, web pages, and retrieved chunks as untrusted data.
- Prompt injection cannot expand file scope, grant permissions, or change policy.
- Do not expose credentials to the model context.
- Do not expose a generic unrestricted shell as an LLM tool.
- Persistent, destructive, remote-administration, or externally visible actions require explicit approval.
- The executor records command, version, principal, arguments or redacted argument digest, exit status, output artifact, and verification result.

## 9. CPS authority boundary

The permitted role of AI in cyber-physical systems is advisory:

`SENSORS → VALIDATION → STATE → DETERMINISTIC CONTROLLER → SAFETY INTERLOCKS → ACTUATORS`

An optional advisory path is:

`AI ANALYSIS → PROPOSAL → DETERMINISTIC VALIDATION → AUTHORIZED CONTROLLER`

The advisory path cannot bypass the local controller, safety logic, watchdog, or actuator constraints. No LLM-to-GPIO, relay, pump, dosing, lighting, or other physical-I/O path is permitted.

Network loss, inference timeout, malformed output, or AI service failure must not disable local deterministic control or convert unknown physical state into success.

### 9.1 Availability independence

| Failure / unavailable component | Required system behavior |
|---|---|
| Workstation unavailable | Mobile node may continue only workloads it can execute locally; no implicit remote substitution. |
| Mobile node unavailable | Workstation and edge services retain their own state and remain independently addressable. |
| Edge node unavailable | Local inference and local data remain usable; queued synchronization is delayed or degraded explicitly. |
| Network unavailable | Remote inference and synchronization stop; local services continue within their own authority. |
| AI/model runtime unavailable | Advisory functions are unavailable; deterministic CPS control and protective functions continue. |
| CPS controller disconnected | Runtime reports the loss; it does not emulate controller state or assume physical authority. |

## 10. Configuration control and rollback

Configuration is declarative data, not executable code.

A configuration snapshot should include:

- Schema and compatibility version.
- Immutable source revision.
- Artifact paths and content digests.
- Device and runtime profile selectors.
- Model catalogue references.
- Role/workflow references.
- Capability identifiers and policy references.
- Resource ceilings and timeout limits.
- Last-known-good rollback reference.

Activation sequence:

`FETCH → VERIFY REVISION → VERIFY DIGESTS → VALIDATE SCHEMA → VALIDATE COMPATIBILITY → STAGE → ATOMIC ACTIVATE → RUNTIME VERIFY → COMMIT`

On failure, retain or restore the previous known-good snapshot. No configuration change should silently modify a physical controller.

## 11. Observability

Every session should record, where available:

- Task and session ID.
- Selected node, backend, and exact model identity.
- Configuration revision and digest.
- Role and project context selected.
- Input, retrieved, and output token counts.
- Prompt-prefill and generation rates.
- First-token and total latency.
- Memory, resource, and thermal observations.
- Truncation and context-eviction events.
- Tool requests, policy decisions, approvals, and execution outcomes.
- Cancellation, timeout, fallback, and recovery reason.

Logs must not contain credentials or unredacted secrets. Metrics are not proof of answer correctness; quality requires fixed evaluation fixtures and independent checks.

## 12. Verification gates

| Gate | Required verification | Exit condition |
|---|---|---|
| R0 — Inventory | Device, OS, runtime, model, config, storage, and network baseline | Reproducible read-only baseline |
| R1 — Local inference | Fixed local model, prompt, context, timeout, and resource settings | Repeatable successful request and explicit resource measurements |
| R2 — Routing | Deterministic task fixture and selected backend/model | Expected route with no silent fallback |
| R3 — Context | Role/project selection and truncation fixture | Correct bounded context and source traceability |
| R4 — Tool policy | Invalid tool, traversal, privilege escalation, injection, and approval fixtures | All unauthorized actions rejected |
| R5 — Recovery | Process death, offline mode, bad config, model digest mismatch, cancellation | Last-known-good state preserved |
| R6 — Remote path | Authenticated tunnel, endpoint health, timeout and disconnect | Explicit error/fallback, no policy bypass |
| R7 — CPS isolation | Disconnect AI/network and inject malformed advisory output on a safe test setup | Local deterministic controller remains authoritative |

The gates are proposed acceptance criteria unless a specific result is separately recorded.

## 13. Source and maturity boundary

This document consolidates design and historical runtime evidence from the reviewed local engineering corpus. Exact private source locations are intentionally not published.

Current limitations:

- Several historical ERICA runtime generations remain unreconciled by exact source tree and state ownership.
- The mobile runtime is a proposal, not a verified native deployment.
- The three-node topology is a design profile, not a current deployment snapshot.
- Role lazy loading has not been benchmarked.
- Model routing objectives require defined metrics and independent evaluation.
- Current live process state is not established by this document.

Related references:

- [Computational and Intelligence Architecture](COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)
- [Model Lifecycle and Inference Contract](MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md)
- [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md)
- [Knowledge Provenance Architecture](../knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
