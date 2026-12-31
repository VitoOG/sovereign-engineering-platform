# Document Metadata Contract

Document ID: SEP-GOV-META-001

Artifact Type: GOVERNANCE / METADATA CONTRACT

Maturity Status: DESIGN

Authority Status: PROPOSED. This contract supplements, rather than replaces, the existing `Artifact Type`, `Maturity Status`, Evidence Model and project-level status fields.

## 1. Purpose

SEP uses several independent questions to describe an engineering artifact. They must not be collapsed into a single compound status: what kind of artifact is it; what kind of claim does it make; when does the claim apply; how mature is the artifact or claim; what verification evidence supports it; what authority does the record have; where is it in its lifecycle; and what is the current disposition.

The machine-readable contract is [document-metadata.schema.json](../../schemas/document-metadata.schema.json). The initial controlled registry is [document-metadata.registry.json](document-metadata.registry.json).

## 2. Independent metadata axes

| Field | Purpose | Values / interpretation |
|---|---|---|
| `artifact_type` | Kind of record | SPEC, MODEL, POLICY, SCHEMA, CASE STUDY, METHOD, etc. |
| `claim_type` | Epistemic or normative character | FACT, OBSERVATION, INFERENCE, ASSUMPTION, HYPOTHESIS, DESIGN, REQUIREMENT, TARGET, MIXED. |
| `time_status` | Temporal applicability | CURRENT, HISTORICAL, TARGET, SUPERSEDED. |
| `maturity_status` | Lifecycle stage | CONCEPT, HYPOTHESIS, DESIGN, IMPLEMENTATION, EXPERIMENT, MEASURED, VERIFIED, ENGINEERING KNOWLEDGE, or NOT_APPLICABLE. See [Evidence Model](../../architecture/evidence/EVIDENCE_MODEL.md). |
| `verification_level` | Strength of inspection or execution evidence | CLAIMED, SELF-REPORTED, FILE-VERIFIED, EXECUTED / TESTED, PUBLIC-VERIFIED, UNRESOLVED. See [Evidence Model](../../architecture/evidence/EVIDENCE_MODEL.md). |
| `authority_status` | Whether the record is proposed or accepted as an authority | PROPOSED, APPROVED, CANONICAL, NOT_APPLICABLE. |
| `lifecycle_status` | Document lifecycle | DRAFT, ACTIVE, SUPERSEDED, ARCHIVED. |
| `disposition` | Current decision state | OPEN, BLOCKED, REFUTED, CLOSED, NOT_APPLICABLE. |

`Artifact Type`, `Maturity Status` and `Verification Level` remain separate. A record may be a SCHEMA at DESIGN maturity, FILE-VERIFIED as an inspected file, and still PROPOSED rather than APPROVED or CANONICAL.

## 3. Traceability

Every registered record carries a stable `document_id` and repository-relative `document_path`, a 40-character `reviewed_revision`, `source_refs` using stable IDs from the [Source Integration Register](../SOURCE_INTEGRATION_REGISTER.md), `supersedes` references to earlier SEP document IDs, and `evidence_refs` pointing to repository evidence, measurement or experiment records where applicable.

A hash or revision identifies an artifact version. It does not establish semantic correctness, authenticity, completeness or physical validity.

## 4. Evidence gate

Records marked MEASURED, VERIFIED or ENGINEERING KNOWLEDGE require evidence references and an execution/public-verification level. The validator rejects these maturity claims when the evidence reference is absent or the verification level is only CLAIMED, SELF-REPORTED, FILE-VERIFIED or UNRESOLVED.

DESIGN documents do not need a measurement result. Their design assumptions, source references and limitations must still be explicit.

## 5. Validation and adoption boundary

`tools/validate_metadata.py` validates the registered records, checks repository-relative paths and verifies that each `source_ref` exists in the source register. The contract test suite validates the JSON Schemas and representative positive and negative fixtures.

The current registry is an initial controlled subset. This implementation does not claim that every legacy Markdown page has been migrated or that every document in SEP has been audited for metadata consistency. New documents can be added to the registry as they are reviewed; legacy migration should be incremental and evidence-led.

## 6. Non-claims

The metadata validator does not determine whether a claim is true, whether a source is authentic, whether a measurement is calibrated, whether a physical system is safe, or whether a project is commercially viable. Those questions retain their domain-specific evidence and authority requirements.
