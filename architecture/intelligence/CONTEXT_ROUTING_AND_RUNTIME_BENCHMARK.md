# Context Routing and Runtime Benchmark

Artifact Type: RUNTIME EVIDENCE / BENCHMARK PLAN
Maturity Status: HISTORICAL MEASUREMENT + PROPOSED TEST PLAN
Execution Status: ONE HISTORICAL FAILED REQUEST OBSERVED; COMPARATIVE BENCHMARK NOT EXECUTED

## 1. Purpose

This document records a bounded local inference observation and defines a reproducible procedure for evaluating context selection, role loading, and runtime performance.

The measurement is not a successful inference result. It is not a current device or service health report. It must not be used as evidence that an optimization has already improved performance.

## 2. Historical local inference observation

All values below refer to one captured local CPU inference request dated 2026-12-19. The source log is historical; the current state of the host, process, model, runtime, and configuration is unknown.

| Measurement | Captured value | Interpretation |
|---|---:|---|
| Submitted prompt estimate | 9,102 tokens | Reported request size before server-side context selection |
| Configured slot context | 8,192 tokens | Runtime log value; not the effective selected prompt length |
| Server-selected context | 4,098 tokens | The server reported a smaller selection limit |
| Prompt tokens processed | 4,096 tokens | Captured prefill interval |
| Prompt processing duration | 523.29 seconds | Historical wall-clock measurement |
| Approximate prefill rate | 7.83 tokens/second | 4,096 / 523.29 |
| Request outcome | HTTP 500 at 10 minutes | The request failed |
| Successful completion | Not observed | No successful end-to-end response is present in the captured run |

### Evidence classification

- FACT: a local CPU inference process was launched during the recorded session.
- FACT: the captured request experienced context truncation/selection and a long prompt-prefill interval.
- FACT: the captured request ended with HTTP 500 after the recorded timeout.
- FACT: the captured log does not contain a successful completion.
- UNVERIFIED: the same runtime configuration is active now.
- UNVERIFIED: the measured prefill rate represents current steady-state performance.
- UNVERIFIED: a prompt-cache improvement occurred; the captured first request had no demonstrated cache benefit.
- UNVERIFIED: role-based context routing was in the request path for this run.

The discrepancy between the configured slot context and the effective server-selected context is a diagnostic item. It must be resolved from the exact runtime arguments, request options, and full server/client logs before changing configuration.

## 3. Token and role-routing status

A modular role-loading design exists as a proposal. It recommends selecting only the role modules needed for a task, with unrelated roles inactive.

The proposal defines two modes:

| Mode | Proposed role budget | Proposed synthesis |
|---|---:|---|
| LOW POWER | One module maximum | No cross-role synthesis |
| BUILD | Up to three bounded modules | Only when the task requires it |

A measured before/after token reduction was not found in the reviewed evidence. Do not describe token optimization as quantitatively validated until the prompt versions, tokenizer, counts, task fixtures, quality rubric, and runtime measurements are recovered.

## 4. Benchmark design

Use the same model artifact, runtime build, host, tokenizer, temperature, output limit, context limit, prompt fixture, timeout, and measurement procedure for every comparison.

| Test | Prompt configuration | Purpose |
|---|---|---|
| B0 | Existing full context | Reproduce the baseline and failure mode |
| B1 | Minimum system envelope only | Measure fixed instruction overhead |
| B2 | System envelope plus one selected role | Validate lazy role loading |
| B3 | System envelope plus two selected roles | Validate bounded cross-domain use |
| B4 | System envelope plus role and evidence chunks | Measure retrieval/context overhead |
| B5 | Repeat B2 and B4 with stable prefixes | Measure cold/warm cache effects |

For every run capture:

- Model exact identifier, artifact digest, quantization, tokenizer and runtime build.
- Configuration revision, prompt hash, role list and source chunk locators.
- Input, retrieved, and output token counts.
- Prompt-evaluation and generation tokens per second.
- First-token latency and total wall-clock latency.
- HTTP status, normalized error, cancellation and timeout reason.
- CPU thread count and utilization, peak RSS, KV allocation and storage pressure.
- Context truncation, eviction and cache-hit information where exposed.
- Output correctness against the same fixed rubric.
- Evidence-reference retention and project-boundary compliance.
- Completion state and a reproducible result artifact.

Do not compare runs with changed hardware, model, quantization, runtime flags, prompt semantics, context budget, or generation settings as though they were one controlled experiment.

## 5. Acceptance criteria

A context or routing change is accepted only when:

1. Required instructions and evidence are not silently truncated.
2. The selected role set is deterministic for a fixed routing fixture.
3. Unrelated project context is not loaded.
4. Source references remain traceable after context reduction.
5. The task completes within the declared timeout.
6. Output quality does not materially regress against the baseline.
7. At least one resource or latency metric improves measurably.
8. Cancellation, timeout, offline operation, and backend failure produce explicit recoverable states.

A lower token count alone is not success. It can reflect missing constraints, missing evidence, or accidental context loss.

## 6. Routing objective: unresolved variables

A candidate routing objective is expressed as a weighted cost:

`J(a,t)=w_1 C(a,t)+w_2 L(a,t)+w_3 R(a,t)`

Before implementation:

- Define each cost and its unit.
- Clarify whether the risk term represents risk, reward, or reliability.
- Normalize measurements before combining them.
- Define hard constraints for privacy, resource ceiling, model availability, license and task quality.
- Record the weights and evaluation dataset with the routing version.
- Compare the objective against a deterministic rule-based baseline.

The formula is a candidate model, not a validated routing algorithm.

## 7. Recovery and diagnostic sequence

For a repeated timeout or no-output symptom:

1. OBSERVE the complete client/server log and exact request.
2. MEASURE prompt size, prefill rate, generation rate, memory, process state and timeout.
3. ISOLATE whether failure occurs in request construction, context selection, model load, prefill, generation, streaming, parsing, tool routing or UI presentation.
4. TEST each stage with a fixed minimal fixture.
5. FIX only the identified boundary.
6. VERIFY with repeated identical runs and a regression fixture.
7. Preserve the failed run as evidence; do not overwrite it with the successful rerun.

The visible symptom alone does not establish a model-quality defect.

## 8. Source provenance and limitations

This record is derived from a historical runtime audit dated 2026-12-23 that references the captured 2026-12-19 request. The source document and the underlying logs are not published in SEP.

No new local benchmark was executed as part of this documentation pass. No device names, model supplier names, private endpoint details, internal paths, or credentials are required to understand this result.

Related references:

- [ERICA OS Runtime and Node Architecture](ERICA_RUNTIME_AND_NODE_ARCHITECTURE.md)
- [Model Lifecycle and Inference Contract](MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md)
- [Engineering Method and Evidence Gates](../../docs/engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md)
