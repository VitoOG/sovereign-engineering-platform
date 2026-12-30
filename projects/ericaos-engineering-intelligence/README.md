# ERICAOS Engineering Intelligence

Artifact Type: ENGINEERING WORKFLOW CLI / REFERENCE RUNTIME PROFILE

Source ID: SRC-EEI-001 (private source; source identity and private URLs are not published)

Reviewed source revision: `c34479f165d16f3a742fd9d8c199e427beb08cb9`

Version: 0.1.0

Runtime: Python >=3.11; no runtime package dependencies. The project build backend requires setuptools >=68.

## Maturity Summary

**CI-VERIFIED:** Reference CLI implementation present; target-environment acceptance remains open.

| Area | Status | Evidence |
|---|---|---|
| Local workspace CLI | IMPLEMENTED | Python command-line package and entry point |
| Task contract and lifecycle | IMPLEMENTED | Versioned task model, transition validation and history |
| Offline planning | IMPLEMENTED | Deterministic scaffold with explicit unknowns |
| Optional model-provider adapter | IMPLEMENTED | Bounded chat-completions request/response adapter; no endpoint test |
| Plan approval integrity | IMPLEMENTED | SHA-256 revalidation before approval and task start |
| Evidence register | IMPLEMENTED | Workspace confinement, symlink rejection, file digest and tamper recheck |
| Reports and workspace diagnostics | IMPLEMENTED | Markdown report, workspace validator and doctor command |
| Automated tests | CI-VERIFIED | 19 package/unit/end-to-end tests plus 3 inventory utility tests on Python 3.12 |
| External execution adapter | NOT IMPLEMENTED | No shell, arbitrary code, infrastructure or network mutation |
| Physical/OT actuation | NOT IMPLEMENTED | No actuator or OT protocol interface |
| Production deployment / security acceptance | NOT VERIFIED | Clean target install, provider, backup/restore and security review remain open |

## System Role

ERICAOS Engineering Intelligence is a local-first engineering task-governance and evidence workflow CLI. It converts an operator request into a structured task contract, an offline or AI-assisted plan proposal, explicit human plan acceptance, operator-controlled work state, registered evidence, operator acceptance attestations and a Markdown report.

It is a separately scoped reference runtime. It is not the ERICA OS production runtime, a general-purpose autonomous agent, an OS, a command executor, a security boundary for multiple users, or a CPS controller.

## Implemented Workflow

`NEW → PLANNED → APPROVED → IN_PROGRESS → VERIFIED`

An active task may be moved to `BLOCKED`; failed work is recorded as terminal in the v0.1.0 contract.

The CLI supports:
- workspace initialization without overwriting existing configuration;
- diagnostics and structural validation;
- task creation with objective, scope, exclusions, constraints, risk class and acceptance criteria;
- offline plan generation with explicit unknowns;
- optional model-assisted plan generation through a chat-completions-compatible adapter;
- human plan approval tied to the exact plan digest;
- operator-controlled start, evidence registration and acceptance recording;
- report generation and workspace validation.

Offline planning explicitly states that no target system, device, repository or measurement was inspected by the planner. A plan is a proposal, not proof of inspection or execution.

## Evidence and Integrity

The source implementation provides:
- local JSON configuration and task records;
- temporary-file writes followed by atomic replacement;
- plan artifact digest/size checks before approval and work start;
- workspace-relative evidence paths;
- rejection of traversal, symlinks and non-regular evidence files;
- SHA-256 evidence registration and revalidation before acceptance;
- report linkage to the task, acceptance criteria and evidence records.

Atomic file replacement is not a multi-file transaction. The workspace is intended for a single writer in this version. Backup and restore remain operator procedures.

A file hash establishes byte identity relative to a recorded digest; it does not prove that the evidence is authentic, calibrated, independently produced or correctly interpreted.

## AI Provider Boundary

The optional provider receives the engineering profiles and task contract and returns untrusted proposal text. The response cannot change task state, approval records, permissions or evidence. Provider errors fail the planning operation; no silent offline or alternate-provider fallback occurs.

Credentials are read from a named environment variable rather than stored in tracked workspace configuration. The request size is bounded by the adapter's response limit. No real model endpoint or provider interoperability test is claimed.

The current URL validator accepts HTTP and HTTPS. The code does not enforce HTTPS specifically for every non-loopback endpoint. Remote use therefore requires a separately controlled transport configuration and security review; do not treat the adapter as a hardened remote service.

## Safety and Authority Boundary

Risk classes A0–A4 are task metadata, not cryptographic permissions.

In v0.1.0:
- A0 is limited to read-only policy operations.
- A1 allows bounded local preparation from the explicit allowlist.
- A2/A3/A4 execution is denied by the policy module.
- Arbitrary shell, arbitrary code execution, destructive storage, network security mutation, external transactions, OT writes and physical actuation are prohibited.
- No model output is passed to a shell, tool executor, infrastructure API or actuator.

Plan approval means acceptance of the documented plan only. It is not execution authorization. The final verification status is `OPERATOR_ATTESTATION`, not independent automated validation.

Any future executor needs a separate allowlisted interface, least-privilege enforcement, sandboxing, explicit approval bound to target/operation/inputs/expiry, postcondition checks, audit, recovery and independent safety controls.

## CI Evidence

The exact reviewed source revision has a successful CI run:
- Main source revision: `c34479f165d16f3a742fd9d8c199e427beb08cb9`.
- Workflow run: `52275846318`, conclusion `success`.
- Package job: compile passed; 19 tests passed.
- Context-validation job: JSON-schema and local Markdown-link validation passed; inventory scripts compiled; 3 inventory utility tests passed.
- Runtime environment: Python 3.12.

The CI suite uses synthetic temporary workspaces and fixtures. It does not test a real engineering target, a provider endpoint, a deployed workspace, infrastructure, an OT network or a physical device.

## Operational Acceptance Still Required

Before project adoption:
1. Install in the intended environment and run `eii doctor` and `eii validate`.
2. Exercise a real local workflow using a backed-up workspace.
3. Test backup/restore and interrupted-write recovery.
4. Validate the selected provider endpoint, transport and data handling if AI planning is enabled.
5. Review workspace permissions, operator identity and retention.
6. Keep operator attestations distinct from independent verification.
7. Reassess the threat model before adding any read-only repository adapter or execution extension.

## Relationship to the Engineering Stack

- ERICA OS owns platform-level runtime, orchestration, context routing and recovery.
- ERICAOS Engineering Intelligence owns a bounded task/plan/evidence/report workflow.
- Seed NN owns learned-model engineering and model lifecycle artifacts.
- ASK owns deterministic computational substrate research.
- ERICA Library owns source preservation and approved knowledge.
- CPS controllers retain all physical authority.

These boundaries are intentional. The CLI does not merge into the ERICA OS runtime and does not become an execution agent by virtue of using a model provider.

## Provenance

Key source artifacts, tests and CI evidence are pinned under SRC-EEI-001 in the [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md). The source package remains in its originating engineering workspace; SEP contains only this sanitized project and evidence profile.
