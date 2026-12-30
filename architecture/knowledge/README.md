# Knowledge System Architecture

Artifact Type: SPEC

Maturity Status: DESIGN

Canonical terminology: [Terminology](../../docs/foundations/TERMINOLOGY.md). This document defines knowledge-system responsibilities at architecture level; it does not claim a deployed knowledge platform.

## 1. Purpose

The knowledge layer preserves source identity and builds reviewable, traceable representations that can support engineering reasoning, retrieval, and policy decisions. It must keep original source material distinct from extracted text, normalized information, claims, models, measurements, and approved knowledge.

A document, database row, embedding, summary, or model output is a representation. It is not the source object or the real-world entity it describes.

## 2. Source-to-Knowledge Lifecycle

`SOURCE REGISTRY → READ-ONLY ACQUISITION → ORIGINAL OBJECT PRESERVATION → HASH / REVISION / PROVENANCE → FORMAT-AWARE EXTRACTION → NORMALIZATION → ENTITY / CLAIM / MODEL CANDIDATES → VALIDATION / REVIEW → APPROVED KNOWLEDGE RECORDS → SEMANTIC RETRIEVAL`

The stages are logical responsibilities and may be implemented by separate services or local processes. Their separation must remain observable.

## 3. Required Distinctions

| Artifact | Meaning | Authority |
|---|---|---|
| Source object | Original file, repository revision, measurement, event, or physical observation | Immutable reference for derived records |
| Extracted content | Text, tables, media metadata, or typed blocks produced by a parser | Derived output; parser and version must be recorded |
| Normalized information | Structured representation with names, types, units, and relations | Reviewable representation, not yet accepted knowledge |
| Claim or model candidate | A proposition or explanatory structure inferred from sources or analysis | Candidate only; uncertainty and supporting sources required |
| Evidence record | A source-bound artifact supporting or challenging a defined claim | Supports a bounded claim within its stated limitations |
| Approved knowledge | A reviewed record accepted under an explicit review process | May inform later reasoning and policy within scope |
| Retrieval projection | Search index, embedding, cache, graph view, or other rebuildable projection | Never overrides original source or approved metadata |

## 4. Provenance Contract

A derived record should preserve, as applicable:

- Stable source identity and repository/file/object locator.
- Source revision, capture time, or measurement interval.
- Content digest or equivalent integrity reference.
- Extraction/parser name and version.
- Transformation steps and schema version.
- Parent and derived artifact relationships.
- Author or process identity, review state, and timestamps.
- Uncertainty, conflicting evidence, and unresolved fields.

If provenance is incomplete, the record must state that limitation instead of filling unknowns by inference.

## 5. Retrieval and AI Boundary

Search, embeddings, RAG, and graph navigation are retrieval mechanisms. They do not independently establish truth or authority.

AI may propose classifications, summaries, relations, and candidate knowledge records. Those outputs remain unreviewed candidates until source identity, semantic validity, units, contradictions, and evidence have been assessed. A retrieval result does not authorize an operational command.

For physical processes, knowledge and intelligence remain outside the deterministic real-time control authority. Any approved change to operating parameters follows the [AI Authority Contract](../security/AI_AUTHORITY_CONTRACT.md) and applicable local safety rules.

## 6. Consistency, Storage, and Recovery

- Original source bytes and authoritative metadata must be preserved independently of derived indexes.
- Search indexes, embeddings, caches, and graph projections must be rebuildable from retained source and transformation records.
- Ingestion should be idempotent for a fixed source revision and transformation version.
- Duplicate, reordered, stale, malformed, or partially acquired inputs must be represented explicitly.
- Review approval, source acquisition, parser success, and independent verification are separate state transitions.
- Backup and restore must include both authoritative source objects and the metadata needed to reconstruct derived views.

Concrete storage engines, retention periods, consistency guarantees, and performance targets remain deployment-specific and are not specified here.

## 7. Maturity and Verification

This is a DESIGN-level contract. It does not claim that a complete source-to-approved-knowledge pipeline, semantic graph, or retrieval-quality benchmark is deployed or verified.

A future implementation must provide versioned schemas, provenance tests, parser fixtures, idempotency and recovery tests, review-state conformance, retrieval evaluation, and restore verification.
