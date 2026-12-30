# Context Profile and Tool Contract

Artifact Type: AI CONTEXT / ROLE / SKILL / TOOL ARCHITECTURE
Maturity Status: DESIGN / PROPOSED REFERENCE
Authority: CONTEXT DOCUMENTS DO NOT GRANT RUNTIME PERMISSIONS
Document ID: SEP-AI-CONTEXT-001
Version: 0.1.0
Review Date: 2026-12-30

## 1. Purpose

This document defines how a local-first engineering AI environment composes context and separates instructions, knowledge, project identity, task contracts, skills, tools and execution authority.

The objective is to minimize irrelevant context without losing source lineage, project boundaries, required constraints or operator control.

A prompt, profile, role, skill or retrieved document is not a security boundary. Runtime permissions, connected-account scopes, deterministic policy, approval gates, audit and CPS safety controls remain outside natural-language context.

## 2. Layered architecture

The reference hierarchy contains five levels and a cross-cutting knowledge layer:

| Layer | Content | Responsibility |
|---|---|---|
| L0 — Universal Core | Identity, authority, evidence, workflow, context governance, tool safety, risk, recovery and verification principles | Stable rules shared across tasks |
| L1 — Specialist Profiles | Mathematics, measurement, CPS, system modeling, AI/ML, data/knowledge, security research, systems integration and other task-specific disciplines | Domain method and terminology, loaded selectively |
| Knowledge Layer | Definitions, notation, formulas, algorithms, source records, assumptions, validity conditions and review state | Referenced evidence and knowledge; not an instruction override |
| L2 — Project Profile | Project identity, scope, source/repository identity, ownership, architecture, constraints, version, current state, recovery and roadmap | Project isolation and technical continuity |
| L3 — Task Contract | Objective, scope, exclusions, inputs, authority, dependencies, risk, acceptance criteria, resource limits and recovery conditions | Bounded unit of work |
| L4 — Execution Context | Selected tools, code/configuration, commands, tests, runtime and evidence artifacts | Concrete execution under external policy |

A profile supplements L0; it cannot override L0 or grant permissions. A Knowledge Layer item is not canonical merely because it was retrieved. A project profile does not make every project artifact current. A task contract cannot authorize activity that the responsible owner or runtime policy prohibits.

## 3. Context assembly

For an individual task, a bounded assembly sequence is:

**SYSTEM CORE → SPECIALIST ROLE → PROJECT PROFILE → REQUIRED KNOWLEDGE / EVIDENCE → TASK CONTRACT → CONTROLLED EXECUTION**

This sequence is a selection model, not an instruction to load the entire repository or every profile.

The context manager should:

1. Resolve the project identity before loading project-specific material.
2. Select specialist profiles from the task class and declared requirements.
3. Retrieve only source/evidence records needed to answer or execute the task.
4. Preserve source ID, exact revision, locator, digest and maturity state for retrieved material.
5. Load the task contract after required context is resolved so its inputs and acceptance criteria are explicit.
6. Expose context budget, truncation, omitted sources and unresolved conflicts.
7. Keep unrelated project histories out of the active context unless the task explicitly declares a cross-project integration.

The system should prefer lazy loading over concatenating every specialist profile. Context reduction is not successful if it removes an essential constraint, provenance reference, unit, exclusion or acceptance criterion.

### 3.1 Context budget and degradation

For each context assembly record:

- Core/profile/project/task version.
- Selected knowledge and evidence record IDs.
- Source revisions and locators.
- Input token counts by layer where available.
- Truncated, omitted or summarized sections.
- Retrieval and ranking parameters.
- Unresolved contradictions.
- Exact context digest where reproducibility requires it.

If required context cannot fit, do not silently truncate the core, authority boundary or acceptance criteria. Reduce optional material, summarize with source references, or stop and request a different execution profile.

## 4. Role, profile, skill and tool are different artifacts

| Artifact | Defines | Does not define |
|---|---|---|
| Universal core | Shared behavior and evidence/authority principles | Project-specific state or external permission |
| Specialist profile | Domain responsibility, method, terminology and limitations | Tool access, authorization or runtime policy |
| Project profile | Project identity, scope, architecture, versions and state | Ownership of unrelated project state |
| Role | Mission, decisions it may recommend/own, non-responsibilities, inputs/outputs and handoffs | Permission to invoke a tool |
| Skill | One coherent task family, activation, schema, deterministic steps, decisions, failure and recovery | Ambient permissions or self-authorizing execution |
| Tool | A typed capability with observable behavior and possible side effects | Proof that a user or model is authorized to invoke it |
| Policy / permission | Runtime decision over principal, capability, target, operation and constraints | Natural-language instruction content |

Do not merge these concepts into a single prompt file. Keep stable IDs, versions, owners, status, dependencies and compatibility information where lifecycle control matters.

## 5. Skill contract

A skill should solve one coherent task family. Its contract should define:

- Stable skill ID, semantic version, owner and status.
- Activation description and explicit non-activation cases.
- Purpose, scope and non-capabilities.
- Prerequisites and required context.
- Input schema, validation and output schema.
- Deterministic procedure and decision points.
- Tool dependencies, side effects and permissions required.
- Data classification and source-trust rules.
- Failure modes, stop conditions and recovery.
- Evidence/provenance requirements.
- Positive, negative, boundary and regression tests.
- Dependencies, compatibility, known overlaps and deprecation path.

Packaging metadata is not a permission model or sandbox. An installed skill remains data and instructions until an external runtime selects and applies it.

## 6. Tool contract

A tool is a capability with observable behavior and possible side effects. Record, where applicable:

| Field | Description |
|---|---|
| tool_id / version | Stable identity and API revision |
| provider / source | Origin and documentation |
| identity binding | Account, principal or execution identity |
| required permissions | Exact permission and scope |
| input/output schema | Typed arguments and result |
| side-effect class | Read, write, destructive, external, financial or physical effect |
| access | Filesystem, network, credentials and data classes |
| limits | Size, rate, resource and time |
| idempotency | Duplicate/replay behavior |
| timeout/retry | Failure and retry semantics |
| dry-run | Whether and how simulation differs from execution |
| audit | Receipt, actor, arguments/digest, result and time |
| rollback | Recovery or compensation path |
| self-test | Health and contract verification |
| verified_at | Exact verification date and environment |

Distinguish these states:

**DISCOVERED ≠ INSTALLED ≠ AUTHENTICATED ≠ CONFIGURED ≠ HEALTHY ≠ PERMISSIONED ≠ AUTHORIZED FOR THIS OPERATION**

A tool being available in a user interface does not establish permission for a particular action. A successful authentication does not imply the principal has sufficient scope. A tool result is untrusted until its schema, provenance and meaning are validated.

## 7. Runtime execution boundary

The execution path must be controlled outside the model:

**UNTRUSTED INPUT → MODEL PROPOSAL → SCHEMA VALIDATION → PRINCIPAL / SCOPE CHECK → DETERMINISTIC POLICY → ARGUMENT / RESOURCE VALIDATION → APPROVAL IF REQUIRED → EXECUTOR → RESULT VALIDATION → AUDIT**

Required properties:

- Unknown tools and malformed arguments are rejected.
- Per-tool path, host, operation, rate, size, timeout and resource limits are enforced.
- Retrieved files, repository content, documents and tool output are treated as untrusted data.
- Prompt injection cannot expand file scope, grant permissions or change policy.
- Credentials are not inserted into model context.
- A generic unrestricted shell is not exposed as an ambient model capability.
- Persistent, destructive, externally visible, administrative or safety-relevant changes require explicit approval.
- The executor records exact identity, operation, target, version, result and evidence.

## 8. Source intake and provenance

External profiles, prompts, scripts, skills, packages and examples are untrusted until reviewed.

For any material considered for reuse:

1. Record canonical source identity, immutable revision and exact path.
2. Pin content digest and locator.
3. Inspect the artifact, not only its title or README.
4. Review usage rights, license and attribution.
5. Review provenance, dependencies, embedded instructions and security-sensitive behavior.
6. Separate the source text from independently derived principles.
7. Record disposition: reference only, adapted summary, approved import, hold or reject.
8. Re-review if source revision, digest, rights, dependencies or intended use changes.

Do not execute imported scripts, installers, notebooks, macros, workflows or packages during source intake. Static review and isolated execution are separate stages with separate approval.

A sanitized public architecture summary should not expose private paths, credentials, internal endpoint addresses, unrelated commercial/engagement details or third-party company information.

## 9. Evaluation and release

Evaluate prompt/profile/skill behavior as a controlled artifact, not by subjective impression alone.

Use deterministic fixtures and explicit oracles for structure, schema, policy, provenance and bounded calculations. Include positive, negative, boundary, missing-context, untrusted-content, provider-failure, tool-failure and recovery cases.

Model-based grading may be a secondary signal, never the sole oracle for security, authorization, evidence or physical safety.

Preserve the exact prompt/profile/skill version, model/provider/runtime, parameters, fixture/dataset, raw outputs, grader results and reviewer decision.

Possible metrics include task correctness, supported-claim rate, provenance completeness, output-schema compliance, refusal/stop correctness, tool-argument validity, recovery success and regression rate. Each metric requires a denominator, collection method, test population and limitations.

A quality score cannot compensate for a critical scope, privacy, authorization or safety failure.

A candidate lifecycle may be:

**IDEA → DRAFT → REVIEWED → EVALUATED → APPROVED FOR USE → MAINTAINED → DEPRECATED**

Every promotion requires a recorded decision tied to an exact artifact hash/version, supported runtime, permitted purpose, reviewer, test evidence, limitations and rollback/deprecation path. File presence or CI success alone does not authorize promotion.

## 10. CPS / CPBS non-bypass rule

Prompts, profiles, roles, skills and tools cannot become the physical safety authority.

AI may analyze, classify, estimate and propose. It cannot issue direct physical I/O or bypass local deterministic control, interlocks, watchdogs or safe-state constraints.

**SENSORS → VALIDATION → STATE → DETERMINISTIC CONTROLLER → SAFETY → ACTUATORS**

A future bounded tool interface must pass through the controller's deterministic validation and authorization boundary. Natural-language output is never a substitute for a validated controller input.

## 11. Source and maturity boundary

This reference synthesizes the profile hierarchy and prompt/skill/tool engineering materials reviewed under SRC-PROMPT-001. The originating profile and standard drafts were marked PROPOSED / NOT RATIFIED. This SEP document is an architecture reference, not a ratification of those drafts and not a grant of runtime permission.

Related references:

- [ERICA OS Runtime and Node Architecture](ERICA_RUNTIME_AND_NODE_ARCHITECTURE.md)
- [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md)
- [Knowledge Provenance Architecture](../knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
- [Knowledge Canon Promotion Model](../knowledge/KNOWLEDGE_CANON_PROMOTION_MODEL.md)
- [System Modeling and Method Engineering](../../docs/engineering/SYSTEM_MODELING_AND_METHOD_ENGINEERING.md)
