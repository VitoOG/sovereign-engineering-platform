# Engineering Method and Evidence Gates

Artifact Type: CROSS-CUTTING ENGINEERING METHOD

Maturity Status: DESIGN / PROPOSED SEP STANDARD. This synthesis derives reusable method-quality and evidence practices from source repositories; it is not a ratified external standard, certification or permission grant.

## 1. Purpose

An engineering method is a bounded decision procedure, not an essay or an unordered checklist. It must let an operator determine applicability, authority, preconditions, procedure, expected observations, evidence, stop/recovery behavior and what the result does not establish.

The quality objective is repeatable decisions with bounded risk, not document length, tool count, coverage claims or impressive-looking outputs.

The detailed companion reference is [System Modeling and Method Engineering](SYSTEM_MODELING_AND_METHOD_ENGINEERING.md), which defines six system views, state/invariant modeling, path feasibility, simulation levels and consequential procedure-step contracts.

## 2. Required method record

Every substantial method should identify:

| Element | Required information |
|---|---|
| Identity | Stable ID, title, version, owner, status, as-of date |
| Purpose | Decision or technical outcome supported |
| Applicability | Target classes and conditions |
| Exclusions | Cases where the method is inapplicable or insufficient |
| Authority boundary | What it cannot authorize or certify |
| Inputs | Source records, environment, target identity, dependencies |
| Preconditions | State that must be established before execution |
| Procedure | Ordered steps and decision points |
| Expected observation | Observable result and independent oracle |
| Evidence | Raw/derived records and provenance |
| Failure behavior | Hold, stop, isolate, degrade, escalate or recover |
| Exit criteria | Completed, blocked, failed, inconclusive and terminal states |
| Limitations | Sampling, instrumentation, model, environment and coverage limits |
| References | Primary sources, exact revision and checked date |

## 3. Consequential step contract

Each consequential step should define:
- stable step ID;
- preconditions;
- bounded action;
- expected observation;
- evidence artifact;
- acceptance/decision rule;
- failure response;
- recovery or rollback;
- explicit non-claim.

A command block is an implementation of a procedure, not the procedure itself. State platform, privilege, network effects, mutations, resource limits and cleanup. State-changing operations require a baseline, recovery point, abort condition and post-action verification.

## 4. Evidence dimensions

Do not compress evidence quality into one hash or maturity label.

| Dimension | Review question |
|---|---|
| Provenance | Where did the artifact come from, and how was it acquired? |
| Identity | Which source revision, target, device, build or data object does it represent? |
| Integrity | Do bytes match the recorded digest after acquisition/transfer? |
| Authenticity | Why should the source/origin be trusted? |
| Completeness | What was omitted, sampled, truncated, lost or unavailable? |
| Transformation lineage | Which parser, tool, version, parameters and parent artifacts produced it? |
| Temporal quality | Event/collection/ingest time, timezone, precision, clock offset and order limits |
| Confidentiality | Classification, access, retention, redaction and publication authorization |
| Reproducibility | Can an independent reviewer recreate extraction or analysis from preserved inputs? |

A hash proves byte equality against a digest, not truth, origin, completeness or correct interpretation. A source URL does not prove the deployed target uses the source revision. A parser exit code does not prove all records were understood.

Preserve raw evidence unchanged; transform on derived copies linked to the parent artifact.

## 5. Independent state axes

Keep these dimensions separate:

- Claim: FACT / OBSERVED / INFERENCE / HYPOTHESIS / ASSUMPTION / UNKNOWN.
- Document authority: CANONICAL / APPROVED / DERIVED / REFERENCE / PROPOSED.
- Lifecycle: DRAFT / REVIEW_REQUIRED / ACTIVE / SUPERSEDED / HISTORICAL.
- Evidence: UNVERIFIED / SOURCE_VERIFIED / STATIC_VERIFIED / EXECUTED / MEASURED / INDEPENDENTLY_REVIEWED.
- Authorization: NOT_CHECKED / NOT_AUTHORIZED / AUTHORIZED_BOUNDED / EXPIRED / REVOKED.
- Implementation: CONCEPT / DESIGN / PROTOTYPE / TESTED / DEPLOYED / OPERATIONALLY_VERIFIED.
- Disposition: OPEN / ACCEPTED / REJECTED / DUPLICATE / INCONCLUSIVE / CLOSED.

A high state on one axis never promotes another. A passing test does not grant permission; a file existing does not prove that it runs; an approved document does not prove the implementation.

## 6. Change and execution lifecycle

Use the repository's transactional engineering pattern:

`PRECHECK → INVENTORY → BACKUP / RECOVERY POINT → STAGE → APPLY → INTEGRITY VERIFY → POST-CHANGE VERIFY → COMMIT`

For design/research work:

`QUESTION → SYSTEM MODEL → REQUIREMENTS / INVARIANTS → HYPOTHESIS → TEST DESIGN → CONTROLLED EXECUTION → OBSERVATION → EVIDENCE REVIEW → DECISION → VERSIONED UPDATE`

Each phase has explicit stop conditions. Missing identity, authority, required inputs, safety preconditions or rollback is a blocker. Unknowns remain UNKNOWN; do not fill them by inference.

## 7. Domain-specific hard gates

For physical/CPS work, safety and control authority remain local. AI output is advisory; the deterministic controller and independent protection own actuator access.

For scientific/engineering calculations, declare units, assumptions, boundary conditions, reference values, numerical tolerance and error behavior. A formula or code comment is not a validated physical model.

For security research and investigations, exact written scope and authorization must exist before testing. This SEP document imports only general governance and method-quality principles; it does not import target dossiers, candidate records, exploit procedures, evidence bundles or confidential research details.

For publication, source visibility, content classification, license/access basis, revision pins and full-artifact review are prerequisites. A public/private allowlist is not a security review by itself.

## 8. Review and acceptance

A method is ready for use only when its applicability, authority, inputs, steps, oracle, evidence, stop conditions, recovery and limitations are explicit. A substantive revision requires impact analysis, compatibility review, positive and negative checks, independent review where warranted and rollback.

This is a proposed SEP-wide method. Adoption as project policy requires a deliberate review/decision; it does not make the source repositories' draft standards canonical.

## 9. Provenance

Derived from:
- SRC-PROMPT-001 baseline `e7e8c1d1335fb459c61c0f120ce983fc39af4fde`, README blob `028061291ae86beee95260a96cc4b3832a5ff337` (proposed, not ratified);
- SRC-METHOD-001 baseline `8c3c1f264088a5bbc0c53970652da2344a74da26`, Method Engineering Quality and Assurance Standard blob `3ac4723d0728382b075002f0be9009e9a3752715` (proposed, not canon);
- SRC-CEA-ARCH-001 CEA source reconstruction and evidence rules.

See [Source Integration Register](../SOURCE_INTEGRATION_REGISTER.md).


## 10. Documentation quality and canonical ownership

A technical document should have one bounded responsibility and a declared authority status. A useful documentation architecture contains separate layers:
- repository/source-of-truth charter;
- canonical architecture and domain contracts;
- project profiles and implementation records;
- methods and verification plans;
- evidence and decision records;
- indexes and derived views.

For each document, declare stable identity, version, status, owner/authority, scope, exclusions, source references, dependencies, change history and review date where material. Use explicit normative terms consistently. Distinguish MUST/SHOULD/MAY from descriptions, proposals and observations.

A generated index, search view, candidate queue or dashboard is a projection. It must not become a second writable source of truth. Duplicate documents or competing canonical definitions require reconciliation; do not silently overwrite or merge them.

Repository quality gates should be automatable where deterministic: required metadata, stable-ID uniqueness, schema validation, internal-link/navigation checks, source-revision pins, controlled vocabularies, secret scanning and relevant unit/conformance tests. Automated validation checks structure and invariants; it does not replace semantic or safety review.

## 11. Experimental design and independent validation

An experiment should identify the research question, operational definitions, independent/dependent/control variables, confounders, hypothesis and falsifier, positive and negative controls, independent oracle, sampling rule, measurement quality, environment/source identity, raw evidence, deviations and terminal result.

For sampled or stochastic observations, preserve sample frame, sample size, exclusions, stopping rule, numerator/denominator and uncertainty. Use statistical inference only where its assumptions fit the data. A non-significant result is not proof of no effect; a synthetic mismatch is not proof of deployment or reachability.

A test result must distinguish PASS, FAIL, INCONCLUSIVE, BLOCKED and NOT_RUN from the effect on the hypothesis. Harness failure is not falsification. An expected observation without an independent oracle is not sufficient verification.

The supporting source methods are proposed / review-required references; this SEP document is a synthesis and does not ratify a private source standard.
