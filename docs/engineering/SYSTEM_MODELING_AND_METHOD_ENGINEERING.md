# System Modeling and Method Engineering

Artifact Type: CROSS-CUTTING ENGINEERING METHOD
Maturity Status: DESIGN / PROPOSED REFERENCE METHOD
Authority: NOT A RATIFIED EXTERNAL STANDARD OR EXECUTION AUTHORIZATION
Document ID: SEP-METHOD-001
Version: 0.1.0
Review Date: 2026-12-30

## 1. Purpose

This method defines a repeatable way to reconstruct, design, review and validate a technical system and the procedures used to change or test it.

It connects system boundaries, components, state, interfaces, flows, constraints, models, experiments, implementation, evidence and decisions. It is intended for systems engineering, software, embedded, OT/IT, data/AI, security assurance and cyber-physical work.

It does not replace project-specific safety analysis, operational authorization, legal/regulatory assessment, calibration procedures or domain acceptance criteria.

## 2. System model contract

A system model begins with an explicit identity and validity boundary. It should define:

- System-of-interest and the question the model is intended to answer.
- Exact identity of source revisions, builds, configurations, devices, models or datasets where applicable.
- Included and excluded components, actors, environment and external dependencies.
- Responsibility, state and decision ownership.
- Interfaces, protocols, schemas, units and timing.
- Information, control, authority, event and resource flows.
- States, events, transitions, guards, invariants and recovery behavior.
- Assumptions, unknowns, abstractions and omitted effects.
- Evidence supporting each material element.
- Conditions under which the model is valid or no longer useful.

A model element without evidence or rationale is an assumption. Keep it explicitly marked. Do not invent components merely to make a diagram look complete.

### 2.1 Reusable system model card

Use the following optional card to make system descriptions comparable across CPS, embedded, infrastructure, data and intelligence projects. Populate only fields that apply and mark unknown values explicitly. The card is a capture aid, not a replacement for the six views or for evidence records.

```text
SYSTEM_ID:
MODEL_VERSION:
SOURCE_REVISION:

SYSTEM_OF_INTEREST:
PURPOSE:
BOUNDARY:
VALIDITY_DOMAIN:
EXTERNAL_ACTORS:
DEPENDENCIES:

COMPONENTS:
INTERFACES:
STATE_OWNERSHIP:
INFORMATION_FLOWS:
CONTROL_FLOWS:
AUTHORITY_FLOWS:
EVENT_FLOWS:
RESOURCE_FLOWS:

INVARIANTS:
MATHEMATICAL_MODELS:
ASSUMPTIONS:
FAILURE_MODES:
RECOVERY:

REQUIREMENTS:
IMPLEMENTATION:
TESTS:
MEASUREMENTS:
EVIDENCE:
LIMITATIONS:
REVIEW_STATE:
```

The source revision must identify the exact model inputs or implementation snapshot being described. `IMPLEMENTATION`, `TESTS`, `MEASUREMENTS` and `EVIDENCE` are references, not statements of success; each referenced artifact retains its own maturity and verification level.

## 3. Six complementary system views

Use views to separate different questions about the same system. Link them with stable component, interface, requirement and evidence IDs. Do not force all concerns into a single diagram.

| View | Question | Typical content |
|---|---|---|
| Context | What system is being considered, and what surrounds it? | Actors, external systems, environment, dependencies and scope |
| Structure | What is it made of, and who owns each part? | Components, interfaces, responsibility, topology and trust boundaries |
| Behavior | How does it change over time? | States, events, transitions, guards, concurrency, timeout and recovery |
| Information | What data is represented and how does its meaning change? | Entities, types, schemas, validation, storage, transformation and disclosure |
| Authority | Who or what may decide or cause a change? | Principal, role, capability, policy, approvals, delegation and revocation |
| Resources | Which finite or conserved resources constrain operation? | Compute, memory, energy, bandwidth, availability, money, quota, material and process resources |

A privacy overlay may be added when personal data or identifiable behavior is in scope. It should identify data subjects, collection and disclosure paths, recipients, linkability, retention, access and deletion paths. It is a modeling aid, not a legal conclusion.

### 3.1 Independent flow types

Keep these flows distinct:

- Information flow: what data moves and how it is represented.
- Control flow: which component requests or causes an operation.
- Authority flow: which identity and capability permit the operation.
- Event flow: which occurrence is emitted, received, ordered or correlated.
- Resource flow: what capacity, value, energy or material is consumed or transferred.

A data path does not imply authority. A command acknowledgement does not prove execution. A successful software operation does not prove a physical outcome.

## 4. State machines, temporal behavior and invariants

For each material state model define:

1. State names, semantics and the authoritative owner.
2. Initial, valid and invalid states.
3. Allowed transitions, preconditions and guards.
4. Events, ordering, concurrency and clock assumptions.
5. Retry, idempotency, expiry, replay and duplicate behavior.
6. Timeout, degraded, fault and recovery states.
7. Observable evidence for each material transition.

An invariant is a bounded, testable property. Record its stable ID, exact predicate, variables and units, assumptions, state/transition coverage, implementation mapping, test oracle, supporting evidence and known counterexamples.

Useful property classes include range, mutual exclusion, ordering, authorization, conservation, uniqueness, isolation, freshness, fail-safe behavior and consistency between representations.

A property shown in a diagram is not proven. A mathematical proof of an abstract model is not automatically proof of source code, deployed software, hardware or a real process. Each refinement step needs an explicit mapping and appropriate evidence.

## 5. Path feasibility and dependency reasoning

For each material edge in a workflow or architecture graph identify:

- Source and destination.
- Actor and required capability.
- Input and resource requirements.
- Guard, policy and state preconditions.
- Side effects and output state.
- Implementation reference and evidence.
- Reachability status and known limitations.

When evaluating a sequence, check whether all preconditions can hold together for the same actor, identity, state, resource set and temporal order.

Individually plausible edges may not compose into one executable path. A path in a graph is a model candidate, not proof that the implementation permits or can execute it.

## 6. Quantitative models and simulation

A quantitative model must identify variables, domains, units, equations, parameter sources, initial/boundary conditions, precision, numerical method, uncertainty, sensitivity, time basis and validity range.

Keep model and test levels separate:

| Level | What it can establish | What it does not establish by itself |
|---|---|---|
| Hand calculation | Narrow analytical result under declared assumptions | Runtime or process behavior |
| Spreadsheet/reference model | Arithmetic and scenario result | Correctness of the real system |
| Discrete-event simulation | Modeled queues, timing, ordering, load or races | Deployed timing behavior |
| State-machine simulation | Modeled transition and reachability properties | Implementation reachability |
| Network emulation | Behavior in a defined emulated topology | Behavior of an unmodeled production network |
| Software-in-the-loop | Software/controller interaction in the tested software environment | Hardware or physical performance |
| Hardware-in-the-loop | Behavior of the identified controller/device rig | Full field validity or other configurations |
| Physical/system measurement | Observation of the identified process and instruments | Universal behavior outside the measured conditions |

For every simulation or quantitative experiment preserve model/code revision, input dataset, random seed, parameters, environment, outputs, assumptions, independent oracle and validation status.

Model verification, calibration, model validation, implementation verification and system validation are different activities. Do not use one as a substitute for another.

## 7. Engineering method contract

A substantial method, playbook, experiment or procedure should identify:

| Element | Required information |
|---|---|
| Identity | Stable ID, title, version, status, owner and as-of date |
| Purpose | Decision or technical outcome supported |
| Applicability | System classes and conditions where it applies |
| Exclusions | Cases where it is inapplicable or insufficient |
| Authority boundary | What it does not authorize or certify |
| Inputs | Sources, records, environment, target identity and dependencies |
| Preconditions | State that must be established before action |
| System model | Boundary, actors, interfaces, variables and assumptions |
| Procedure | Ordered steps, branches and decision points |
| Evidence | Raw/derived records and provenance |
| Failure behavior | Hold, stop, isolate, degrade, escalate or recover |
| Exit criteria | Completed, blocked, failed, inconclusive and terminal states |
| Limitations | Sampling, instrumentation, model, environment and coverage limits |
| References | Primary sources, exact revision and checked date |

### 7.1 Consequential procedure-step contract

Each consequential step should define:

- Step ID and preconditions.
- Bounded action and expected observation.
- Evidence artifact and exact decision oracle.
- Failure response and stop condition.
- Recovery or rollback path.
- Explicit non-claim: what this step does not establish.

A command block is an implementation of a procedure, not the procedure itself. State platform, privilege, network effects, mutations, resource limits and cleanup. State-changing work requires a known baseline, suitable backup/recovery point, abort conditions and post-action verification.

## 8. Readiness and acceptance gates

Use risk-proportionate gates. A material blocker must not be averaged away by passing unrelated checks.

| Gate | Decision question | Possible result |
|---|---|---|
| Applicability | Does this method apply to the actual system? | APPLICABLE / NOT_APPLICABLE / INSUFFICIENT |
| Authority | Is this exact activity permitted by the responsible owner/policy? | AUTHORIZED_BOUNDED / BLOCKED_AUTHORITY |
| Scope | Are target, data, environment and operations bounded? | IN_SCOPE / OUT_OF_SCOPE / BLOCKED_SCOPE |
| Identity | Are exact source, build, device, model or data revisions pinned? | IDENTITY_PINNED / IDENTITY_INCOMPLETE |
| Safety/readiness | Are limits, isolation, resources, stop and recovery defined? | READY / BLOCKED_SAFETY / BLOCKED_READINESS |
| Model | Are boundaries, state, interfaces and assumptions sufficient? | MODEL_SUFFICIENT / MODEL_GAP |
| Test design | Is there a falsifiable claim, valid control and independent oracle? | TEST_DESIGNED / DESIGN_REJECTED |
| Execution | Did the planned procedure run under stated conditions? | COMPLETED / FAILED_TO_EXECUTE / ABORTED / NOT_RUN |
| Observation | What did the predeclared oracle observe? | EXPECTED / DEVIATION / INCONCLUSIVE / INVALID |
| Evidence | Are provenance, identity, integrity and limitations recorded? | EVIDENCE_REVIEWED / EVIDENCE_GAP |
| Impact/use | Is the intended-use consequence demonstrated? | SUPPORTED / UNKNOWN / NOT_ESTABLISHED |
| Independent review | Can another reviewer challenge/reproduce the material result? | REVIEWED / REVIEW_PENDING / REJECTED |
| Disposition | What final state and next action are accepted? | CLOSED / OPEN / BLOCKED / SUPERSEDED |

A blocked or unexecuted test is not a negative result. A harness failure is not falsification. A characterization without predeclared acceptance limits is not a PASS.

## 9. Evidence and documentation quality

Keep independent axes for:

- Claim type: FACT, REQUIREMENT, DESIGN, INFERENCE, ASSUMPTION, HYPOTHESIS, PROPOSAL or DECISION.
- Time: CURRENT, HISTORICAL, TARGET or SUPERSEDED.
- Verification: UNVERIFIED, FILE-VERIFIED, EXECUTED/TESTED, INDEPENDENTLY REPRODUCED or PUBLICLY REPRODUCIBLE.
- Maturity: DOCUMENTED, STATIC_SUPPORTED, MODEL_REPRODUCED, LOCAL_TESTED, RUNTIME_VERIFIED or FIELD_VALIDATED.
- Authority: PROPOSED, APPROVED, CANONICAL or NOT_AUTHORIZED.

Do not compress these into one status field. A hash supports integrity relative to that digest; it does not prove authenticity, completeness, calibration or truth. A CI pass proves only the checks actually executed.

A material document should have one primary responsibility, stable identity, version, authority, scope, limitations, source references and change/supersession semantics. Indexes and dashboards are derived views, not alternate writable sources of truth.

## 10. Change and method lifecycle

For substantive engineering changes use the project-approved controlled sequence, for example:

**INVENTORY → BASELINE → BACKUP / BRANCH → STAGE → BUILD → VERIFY → ACTIVATE → COMMIT**

A method or model is revised through a recorded decision. Preserve original evidence and historical snapshots; correct them through linked amendments rather than silent replacement. Update canonical links, project indexes and validation checks with the same change.

## 11. CPS / CPBS boundary

For cyber-physical systems the control chain remains:

**SENSORS → VALIDATION → STATE → DETERMINISTIC CONTROLLER → SAFETY INTERLOCKS → ACTUATORS**

AI/LLM components may analyze, estimate and recommend. They do not gain controller authority through a prompt, role profile, tool description, graph edge or model output. Physical action remains under the local deterministic controller and independent safety mechanisms.

## 12. Source and maturity boundary

This SEP reference is a synthesis of system-modeling, evidence, measurement, method-engineering and documentation-quality materials reviewed under SRC-PROMPT-001. The originating specialist profiles and standards were marked PROPOSED / NOT RATIFIED. This document does not ratify them or claim certification.

Related references:

- [Engineering Method and Evidence Gates](ENGINEERING_METHOD_AND_EVIDENCE_GATES.md)
- [Evidence Model](../../architecture/evidence/EVIDENCE_MODEL.md)
- [Failure and Recovery Model](../../architecture/reliability/FAILURE_AND_RECOVERY_MODEL.md)
- [CEA / CPBS Reference Architecture](../../architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
- [Measurement and Instrumentation Reference](../../architecture/cps/MEASUREMENT_AND_INSTRUMENTATION_REFERENCE.md)
