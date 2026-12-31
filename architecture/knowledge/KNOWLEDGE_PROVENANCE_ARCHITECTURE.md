# Knowledge Provenance Architecture

Artifact Type: KNOWLEDGE / DATA GOVERNANCE ARCHITECTURE

Maturity Status: DESIGN. This document consolidates the UCKA semantic model and the separate Smart Library / ERICA Library / Engineering Knowledge Hub lineages. It does not claim a complete deployed knowledge pipeline.

## 1. Purpose and scope

The knowledge plane preserves source identity and builds reviewable, typed representations that can support engineering reasoning, retrieval and governance.

It is distinct from:
- telemetry/event transport and durable synchronization;
- the deterministic computational kernel;
- learned model execution;
- agent task/workflow state;
- project-specific operational configuration.

The original source remains authoritative for its own content. SEP records the shared architecture and governance rules; it does not become an alternative private knowledge database.

## 2. Source-to-knowledge lifecycle

`SOURCE REGISTRY → READ-ONLY ACQUISITION → ORIGINAL OBJECT PRESERVATION → HASH / REVISION / PROVENANCE → FORMAT-AWARE EXTRACTION → NORMALIZATION → ENTITY / CLAIM / MODEL CANDIDATES → VALIDATION / REVIEW → APPROVED KNOWLEDGE → SEARCH / GRAPH / RETRIEVAL PROJECTIONS`

Each stage has a distinct artifact class and status. A parser output, normalized record, embedding or generated summary is not approved knowledge merely because it exists.

## 3. Semantic record classes

Preserve the distinctions defined by the UCKA information model:
- Entity;
- Phenomenon / Process;
- Nomenclature;
- Taxonomy / Classification;
- Attribute / Property;
- Typed Relation;
- State;
- Event;
- Action / Operation;
- Observation;
- Measurement;
- Model;
- Rule / Constraint;
- Claim;
- Source / Evidence.

Entity identity is not a database key. A name is not an identity. Taxonomy classifies; nomenclature governs canonical names and synonyms. An observation may be qualitative; a measurement additionally requires a measurand, method, units, time and quality. A phenomenon is not its measurement. State is not event. A model is not its referent. A claim is not evidence. Unknown, conflicting and superseded records remain representable.

The detailed shared semantics, typed-relation requirements and CEA examples are defined in the [Semantic Information Model](SEMANTIC_INFORMATION_MODEL.md).

## 4. Minimum provenance envelope

A derived knowledge record should preserve, where applicable:

| Field | Purpose |
|---|---|
| `source_id` | Stable identity of repository/file/object/measurement |
| `source_revision` | Commit, version, capture time or observation interval |
| `content_digest` | Byte identity for the referenced artifact |
| `source_locator` | Line/page/section/record/media locator |
| `artifact_type` | Original, extraction, normalization, claim, evidence, summary, embedding, etc. |
| `extraction_method`, version | Parser/tool and exact version |
| `transformation_lineage` | Parent and derived artifact relations |
| `schema_version` | Record contract version |
| `producer_identity` | Human/device/process identity where known |
| `review_state` | Candidate, accepted, rejected, conflicted, unresolved, superseded |
| `review_decision` | Authority, reviewer and timestamp |
| `uncertainty`, conflicts | Explicit unknowns and alternate evidence |

A hash verifies byte identity relative to the digest; it does not establish origin authenticity, completeness, calibration, truth or interpretation correctness.

## 5. Original objects, metadata and projections

- Preserve original source bytes independently from extracted/normalized copies.
- Metadata and source locators retain authoritative lineage.
- Search indexes, embeddings, caches and graph views are rebuildable projections.
- Approval is a separate state transition from successful acquisition or parser execution.
- Ingestion must be idempotent for a fixed source revision and transformation version.
- Failed, partial, contradictory and low-confidence extractions remain visible with their limitations.
- Backup/restore must preserve both source objects and the metadata needed to reconstruct derived views.

## 6. Smart Library / ERICA Library lineage

The inspected sources show related but distinct implementation generations:
- historical Smart Library candidate;
- ERICA Library v1 architecture and Shredder extraction component;
- Knowledge Forge downstream consolidation candidate;
- Knowledge Graph as a proposed relationship layer;
- historical Knowledge Graph Navigator candidate;
- SERVER-0001 library and catalog lineage;
- current Go Library claims recorded in historical ERICA source material;
- Engineering Knowledge Hub as a repository discovery/reading layer.

Do not assume these names refer to one identical codebase. Pin each generation by repository/path/revision/blob, inspect schemas and behavior, and compare before migration or reuse. Shredder is an extraction stage, not a separate library database. Knowledge Forge consumes ingestion output; it is not automatically the raw-source collector. A graph navigator is not proof of a canonical knowledge graph runtime.

## 7. Engineering Knowledge Hub relationship

The reviewed Hub README describes:
- three-pane Explorer/Notebook/Overview UI;
- Markdown wiki notes;
- public repository explorer;
- commit-pinned file snapshots;
- global search across notes, repository names and file paths;
- provenance panel with repository/path/commit/tree/blob/snapshot state;
- explicit relationship records (currently empty in that source snapshot).

It also explicitly states that private-vault access, OAuth/backend, private repository indexing, full-text search across every source snapshot and in-browser editing are not implemented. Therefore this should be treated as a discovery and reading surface with provenance, not as the authoritative private knowledge store.

## 8. Retrieval, embeddings and AI boundary

Retrieval relevance is not truth. Every retrieved chunk/record should retain its source identity, revision/digest, locator and transformation. An embedding additionally identifies the exact embedding model/version/weights digest, preprocessing/chunker and vector dimensions/format.

AI may propose entities, relations, classifications, summaries and candidate records. These remain unreviewed and untrusted until their source, semantics, units, contradictions and evidence are assessed. Retrieval or generated context does not grant runtime capabilities and cannot authorize physical changes.

## 9. Separation from Edge Data Fabric

Knowledge provenance and operational data transport solve different problems:

- EDF transports durable telemetry/events and bounded commands between nodes.
- Knowledge services preserve source objects and construct reviewed semantic records.
- A telemetry event may later be referenced as evidence, but it does not automatically become approved knowledge.
- A knowledge record may inform a later configuration proposal, but it cannot write controller configuration without review, versioning and a separate deployment gate.

## 10. Source provenance

- SRC-ASK-001 baseline `c34479f165d16f3a742fd9d8c199e427beb08cb9`, UCKA canonical model blob `3c32067f243e8ba504ca2b88691846fd7b7b6747`.
- SRC-KNOW-001 baseline `a9d953d3c075c15569b618e7d2f2a2d8ef27fd11`, README blob `3e3e52044640164e4262aecbbfcb2e00686cac84`.
- SEP ERICA Library source profile at the current cleanup branch commit; historical private source lineages remain separately pinned in the profile.
- Source integration details: [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md).
