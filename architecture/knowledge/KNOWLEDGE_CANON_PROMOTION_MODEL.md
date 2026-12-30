# Knowledge Canon Promotion Model

Artifact Type: KNOWLEDGE GOVERNANCE / STATE TRANSITION MODEL
Maturity Status: DESIGN
Implementation Status: NOT CLAIMED AS DEPLOYED

## 1. Purpose

This model defines how source material becomes reviewed engineering knowledge without allowing a parser, search index, generated summary, model output, or unverified implementation to silently become canonical.

It complements the [Knowledge Provenance Architecture](KNOWLEDGE_PROVENANCE_ARCHITECTURE.md). It is not a replacement knowledge database, a model architecture, or an executable workflow.

## 2. Canonical lifecycle

`SOURCE → CLAIM → CANON REVIEW → IMPLEMENTATION → TEST / EVIDENCE → SEED RELEASE`

These states are distinct. Transitions require explicit acceptance criteria and retain the original source.

| State | Meaning | Required evidence | Authority |
|---|---|---|---|
| SOURCE | Immutable source artifact, observation, measurement, or external reference | Locator, revision/time, digest, acquisition method and scope | Source owner |
| CLAIM | Atomic extracted statement, definition, requirement, or candidate relation | Exact source locator, extraction method, uncertainty and applicable context | Extractor proposes; reviewer assesses |
| CANON CANDIDATE | A proposed stable definition, rule, contract or architecture decision | Supporting and contradicting claims, scope, units, alternatives and unresolved questions | Human/domain authority reviews |
| CANON | Approved, versioned meaning or engineering decision | Named decision authority, rationale, status, effective version, supersession policy | Explicit approval only |
| IMPLEMENTATION | A source-controlled artifact that claims to implement a canonical contract | Code/config revision, design traceability, build inputs and declared scope | Implementation owner |
| TEST / EVIDENCE | Independent result showing a specific property under defined conditions | Test identity, environment, exact revision, method, oracle, output, timestamp and limitations | Verification authority |
| SEED RELEASE | A bounded, reproducible package of accepted knowledge, models or mechanisms eligible for downstream use | All required canon, implementation, evidence and release gates | Explicit release decision |

The final SEED RELEASE state is a controlled downstream artifact. It is not synonymous with a neural model, an LLM, an embedding, or an automatically generated summary.

## 3. No automatic promotion

The following transitions are prohibited:

- A source file does not become CANON because it is recent, large, or located in a preferred directory.
- A claim does not become CANON because it appears repeatedly in documents or model responses.
- A search result or retrieved chunk does not establish truth.
- A hash verifies byte identity relative to that digest; it does not prove authenticity, completeness, calibration, or correctness.
- A generated architecture map does not prove implementation.
- A passing unit test does not prove physical commissioning or production reliability.
- A deployed service does not prove that its architecture documentation is current.
- A model-generated answer does not become a reviewed knowledge record without source and semantic review.

No state promotion is inferred from filenames, directory names, timestamps, similarity scores, embedding proximity, or AI confidence.

## 4. Claim and evidence record

A candidate claim should carry, where applicable:

| Field | Description |
|---|---|
| claim_id | Stable identifier |
| claim_text | Atomic statement, without bundling independent claims |
| claim_type | Fact, requirement, definition, inference, hypothesis, decision or result |
| source_id | Stable source identity |
| source_revision | Commit, version, measurement interval or capture timestamp |
| content_digest | Digest of the source artifact |
| source_locator | Page, line, heading, record or media interval |
| extraction_method | Parser, reviewer or acquisition procedure |
| scope | Project, device, model, environment and applicability |
| units | Explicit units and dimensional interpretation |
| status | Candidate, accepted, rejected, conflicted, unresolved or superseded |
| confidence_basis | Evidence basis, not an unexplained numeric score |
| supports / contradicts | Links to other claims and evidence |
| review_decision | Reviewer/authority, rationale and timestamp |

Claims should remain atomic enough that a single piece of evidence can support or contradict them independently.

## 5. Canon decision record

A CANON decision should include:

- Decision ID and version.
- Exact approved statement or contract.
- Scope and non-scope.
- Definitions, units, constraints and invariants.
- Supporting and contradictory evidence.
- Alternatives considered and why they were not selected.
- Decision authority and timestamp.
- Effective date and compatibility implications.
- Review date or supersession condition.
- Links to implementation and verification evidence.

A canonical decision is versioned. It is not rewritten in place to conceal historical disagreement. Superseded definitions remain discoverable with their validity interval.

## 6. Implementation and verification gates

### Implementation gate

Before code or configuration is marked as an implementation of CANON:

1. Pin the canonical decision version.
2. Define traceable requirements and acceptance criteria.
3. Identify the implementation repository and exact revision.
4. Verify configuration and dependency inputs.
5. Preserve rollback and compatibility information.
6. Separate implemented components from placeholders and stubs.

### Verification gate

Before a result is marked as evidence:

1. State the exact property being tested.
2. Pin the implementation revision and environment.
3. Select an independent oracle or reference where possible.
4. Capture command, test, procedure, output and exit status.
5. Preserve failed, partial and inconclusive runs.
6. State what was not tested.
7. Prevent a software-only result from implying hardware or biological outcome.

### Seed release gate

A release is eligible only when required canon decisions are approved, implementation links are pinned, verification evidence meets the declared scope, unresolved critical contradictions are dispositioned, and the release can be reproduced or its non-reproducible dependency is explicit.

## 7. Contradictions and uncertainty

Conflicting sources must remain visible until resolved.

Recommended states:

- UNRESOLVED: insufficient evidence to choose.
- CONFLICTED: credible sources disagree.
- SUPERSEDED: valid only for a prior time or version.
- REJECTED: reviewed and not accepted, with rationale.
- ACCEPTED: accepted for a defined scope and interval.

Do not collapse historical runtime state, current runtime observation, target design, and canonical decision into one status.

## 8. Knowledge plane boundary

The lifecycle above governs engineering claims and decisions. It does not replace operational data transport, job orchestration, controller state, or model lifecycle.

- Edge data transport preserves telemetry and event delivery.
- ERICA OS owns task and workflow state.
- ERICA Library preserves source objects, extraction, provenance, review and retrieval.
- Deterministic CPS controllers own physical control state.
- Model engineering owns training/evaluation/model artifact lifecycle.
- SEP publishes architecture, traceability and sanitized evidence summaries.

A retrieval system may display candidate and canonical records together only when their state labels remain explicit.

## 9. Source provenance

This model is based on the source-to-claim-to-canon-to-implementation-to-evidence lifecycle and the separation between source, claim, canonical decision, test, and downstream seed artifact.

It is a public architecture proposal. No automatic promotion service, canonical graph database, or end-to-end release engine is claimed.

Related references:

- [Knowledge Provenance Architecture](KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
- [Computational and Intelligence Architecture](../intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)
- [Evidence Model](../evidence/EVIDENCE_MODEL.md)
- [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md)
