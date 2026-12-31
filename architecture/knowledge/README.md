# Knowledge System Architecture

Artifact Type: SPEC

Maturity Status: DESIGN

Canonical terminology: [Terminology](../../docs/foundations/TERMINOLOGY.md).

## Architecture Entry Points

- [Knowledge Provenance Architecture](KNOWLEDGE_PROVENANCE_ARCHITECTURE.md) — source-to-knowledge lifecycle, provenance, immutable originals, review and retrieval projections.
- [Semantic Information Model](SEMANTIC_INFORMATION_MODEL.md) — typed record families, relation semantics, identity and the distinction between referents, observations, measurements, states, events, models, claims and evidence.
- [ERICA Library](../../projects/erica-library/README.md) — knowledge/evidence subsystem lineage.
- [Engineering Knowledge Hub](../../projects/engineering-knowledge-hub/README.md) — source discovery and commit-pinned reading interface.

The knowledge layer preserves source identity and builds reviewable, traceable representations that can support engineering reasoning, retrieval and governance. It does not own physical process state or command authority.

## Canonical Distinctions

Original source bytes, extracted content, normalized information, claims, evidence, approved knowledge and search/embedding/graph projections are distinct artifact classes.

A document, database row, embedding or generated summary is a representation, not the source object or the real-world entity described.

Search, RAG and graph navigation do not independently establish truth or authority. AI-generated classifications, relations and summaries remain candidates until reviewed against source, semantics, units, conflicts and evidence.

## Relationship to Data Fabric

Edge Data Fabric carries durable telemetry/events and bounded synchronization. Knowledge services preserve source objects and construct reviewed semantic records. A telemetry event may later be used as evidence but does not automatically become approved knowledge. See [Edge Data Fabric Architecture](../data/EDGE_DATA_FABRIC_ARCHITECTURE.md).

## Authority and Maturity

Knowledge and retrieval remain outside deterministic physical control. Any accepted change to process configuration requires review, versioning and the local policy/control path. This architecture is DESIGN-level and does not claim a complete deployed source-to-approved-knowledge pipeline.


## Canon Promotion and Review

- [Knowledge Canon Promotion Model](KNOWLEDGE_CANON_PROMOTION_MODEL.md) — source/claim/canon/implementation/evidence/seed states and explicit promotion gates.
- [Knowledge Provenance Architecture](KNOWLEDGE_PROVENANCE_ARCHITECTURE.md) — source preservation, typed records, provenance and rebuildable projections.
