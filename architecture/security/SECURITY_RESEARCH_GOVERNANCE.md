# Security Research Governance and Evidence Model

Artifact Type: SECURITY RESEARCH / ASSURANCE GOVERNANCE SPECIFICATION

Maturity Status: DESIGN / PROPOSED. This document consolidates generic governance and evidence principles from private research workbenches. It does not import target dossiers, candidate records, exploit material or engagement evidence, and it does not authorize testing.

## 1. Purpose and separation

This contract defines how security-related engineering research is classified, authorized, recorded and reviewed without collapsing hypothesis, evidence, execution, impact, disclosure and reward into one status.

Security research is a separate engineering workstream. It is not part of Algorithmic Seed Kernel, Seed NN, ERICA OS model execution or CPS actuation. Research automation and AI agents do not inherit authorization from a prompt, workflow, CI pass, tool installation or candidate priority.

## 2. Canonical record responsibilities

A governed research workspace should distinguish:
- **Source-of-truth charter:** declares the one canonical write authority and repository/record ownership.
- **Master candidate index:** one stable identity per candidate across the portfolio.
- **Execution view:** a filtered subset of eligible, currently active records; not a second master index.
- **Decision/event ledger:** append-only material state transitions and review decisions.
- **Case / hypothesis / experiment:** separate records with revision and provenance.
- **Evidence artifact:** immutable source-bound raw or derived artifact.
- **Scope / authorization record:** exact asset, policy revision, permitted activity, limits and expiry.
- **Migration archive:** immutable historical source snapshots and import mappings, never a parallel live ledger.
- **Method / standard:** approved versioned rule; imported reference material is not automatically adopted policy.

Stable identifiers must be unique. A collision, unresolved lineage or conflicting source is a HOLD condition, not permission to rename or merge records silently.

## 3. Independent state dimensions

The following axes MUST remain independent:

| Axis | Example states | Question |
|---|---|---|
| Claim | FACT / OBSERVED / INFERENCE / HYPOTHESIS / ASSUMPTION / UNKNOWN | What is asserted? |
| Evidence | IDEA / DOCUMENTED / STATIC_SUPPORTED / MODEL_REPRODUCED / TARGET_DATA_OBSERVED / LAB_REPRODUCED / IMPACT_CONFIRMED | What supports it? |
| Scope | NOT_CHECKED / IN_SCOPE_VERIFIED / OUT_OF_SCOPE / REVIEW_REQUIRED | Is the exact asset in scope? |
| Eligibility | UNKNOWN / ELIGIBLE / EXCLUDED / UNDER_REVIEW | Does the applicable program/policy admit the activity? |
| Authorization | NOT_CHECKED / HOLD / AUTHORIZED_BOUNDED / EXPIRED / REVOKED | Is this exact activity currently authorized? |
| Execution | NOT_RUN / OFFLINE_STATIC / LOCAL_SYNTHETIC / AUTHORIZED_TARGET_TEST / STOPPED | What actually ran? |
| Impact | UNVERIFIED / IMPACT_MODELLED / IMPACT_CONFIRMED | What consequence is demonstrated? |
| Novelty | UNKNOWN / REVIEW_REQUIRED / KNOWN_PRIOR_ART / NOVELTY_CLEARED | Is the root cause materially new? |
| Report | NOT_PREPARED / DRAFT / REVIEWED / APPROVED / SUBMITTED / TRIAGED | What disclosure stage exists? |
| Reward | UNKNOWN / PENDING / PAID / DECLINED / DISPUTED | What external disposition was received? |

No axis promotes another. NOT_RUN is not a negative result. BLOCKED is not SAFE. NO_EVIDENCE is not proof of absence. A report draft is not submission approval. An impact model is not impact confirmation.

## 4. Admission, transition and decision control

A candidate or research case requires:
1. stable identity and exact source/asset binding;
2. a scoped claim or invariant and a falsifiable hypothesis;
3. source revision, relevant file identity and provenance;
4. strongest falsifier or negative control;
5. exact scope and eligibility review;
6. authorization and operator approval before any target interaction;
7. bounded procedure, expected observation and stop conditions;
8. immutable evidence and a reviewed decision before state promotion.

The master index is a current projection. The decision ledger is the event history. Each material update must cite a decision ID and supporting evidence. Historical records remain historical; a newer timestamp alone does not supersede a reviewed decision.

## 5. Source binding and evidence integrity

A source locator is not a binding. Exact source binding requires repository/tree/commit identity, repository-relative path, expected file digest, and a relation between the artifact and the relevant build/deployment where that relation is material.

Keep raw evidence unchanged. Derived artifacts must identify parent source, transformation, tool/version, time basis, precision, and reviewer. A hash proves byte equality against a digest, not origin authenticity, semantic truth, completeness, reachability, deployment or impact.

Preserve original timestamps/timezones and distinguish source time, event time, collection time, analysis time and import time.

## 6. Authorization and execution boundary

Before target interaction, establish current written authorization and exact permitted scope for the asset, account, method and activity. Define rate/side-effect limits, data handling, stop conditions and human operator approval. If any gate is missing, remain at the offline/static or synthetic stage.

Tool availability, a previous authorization, a CI result, candidate priority or an AI-generated plan is not authorization. Expired, revoked, ambiguous or incomplete scope means HOLD. Stop conditions override the test plan; retain the actual stop reason and evidence.

This document does not provide exploitation procedures or authorize tests against third-party systems.

## 7. Promotion and disclosure

- HYPOTHESIS does not become a finding without relevant reproducible evidence, an independent oracle and appropriately measured impact.
- Source-level behavior is distinct from deployment identity, reachability and target impact.
- DRAFT does not become APPROVED without technical, scope and eligibility review.
- APPROVED does not become SUBMITTED without explicit human submission.
- SUBMITTED does not become TRIAGED or PAID until external disposition is received.
- Negative results, expected behavior, duplicates, prior art, scope exclusions and inconclusive outcomes remain recorded.

Publication clearance is a separate decision from technical correctness. Sanitized methodology may be public; target identifiers, candidate rows, reports, evidence locators, confidential chronology and operational details remain private unless specifically cleared.

## 8. Automation and AI boundaries

Automation may validate schemas, check identifier uniqueness, compare source hashes, assemble bounded local evidence, flag missing gates and generate review queues. It must not autonomously:
- grant authorization or expand scope;
- promote a hypothesis to confirmed impact;
- merge conflicting candidate identities;
- approve or submit a report;
- change a reward or disclosure state;
- perform unapproved target interaction.

An agent or model can assist with classification and review, but its output remains a proposal until accepted through the human-governed decision chain.

## 9. Maturity and non-claims

This is a DESIGN-level governance specification. It does not claim that a universal research state engine, candidate-screening engine or automated policy enforcer is implemented in SEP. It does not claim any specific vulnerability or assessment result.

The private source references that informed this synthesis remain separate from ASK, Seed NN and CPS implementation. See [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md).

## 10. Provenance

Derived from:
- SRC-SEC-GOV-001, private source-of-truth charter blob `8f36aec60245012c888948ac81fcdc7137fb6579`;
- SRC-SEC-GOV-001, private canonical record model blob `983b4ec90af31562bbacb56772a1a8a1afcaee05`;
- SRC-SEC-GOV-001, private state transition policy blob `a4963f83ec857b51da11eba4f950b2914c9c6c5e`;
- SRC-METHOD-001, documentation quality standard blob `9e0ee5cb05c913db02a030469e9e06b7cd0d3a48`;
- SRC-METHOD-001, method-quality and evidence-ledger references listed in the [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md).

The source documents are drafts/reference material. This SEP synthesis is not a ratification of their repository-specific policies.
