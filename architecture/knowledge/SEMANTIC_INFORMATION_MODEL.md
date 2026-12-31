# Semantic Information Model

Document ID: SEP-KNOW-SEM-001

Artifact Type: SEMANTIC MODEL / ARCHITECTURE CONTRACT

Maturity Status: DESIGN

Authority Status: PROPOSED. This public SEP semantic contract is a sanitized synthesis of the reviewed UCKA research baseline. It is not a deployed ontology service, database schema, graph runtime or universal upper ontology.

Related architecture: [UCKA](../../projects/unified-computational-knowledge-architecture/README.md), [Knowledge Provenance](KNOWLEDGE_PROVENANCE_ARCHITECTURE.md), [Edge Data Fabric](../data/EDGE_DATA_FABRIC_ARCHITECTURE.md), [Measurement and Instrumentation](../cps/MEASUREMENT_AND_INSTRUMENTATION_REFERENCE.md).

## 1. Purpose and boundary

The semantic model defines how SEP distinguishes the things being described, observations about them, representations derived from sources, and the rules under which those representations may be interpreted or used. It provides shared vocabulary for knowledge records, CEA data models, engineering documentation, retrieval and model inputs. It does not prescribe one database, graph engine, serialization format or runtime.

Semantic identity is independent from storage identity, network addressing, file paths, display labels and embedding similarity. A representation may refer to a real entity without becoming that entity. A valid record may remain uncertain, disputed, incomplete or superseded.

## 2. Typed semantic record families

| Record family | Meaning | Minimum semantic question |
|---|---|---|
| Entity | Identifiable thing, system, actor, device, material or bounded object | Which thing is referred to, in which namespace and scope? |
| Phenomenon / Process | Occurrence, behavior, transformation or process | What happens or changes? |
| Concept | Abstract meaning used to classify or reason | What meaning is intended? |
| Identifier | Token assigned within a declared namespace | Which identifier is used, and who governs it? |
| Nomenclature | Governed names, labels, synonyms and naming rules | Which names are accepted? |
| Taxonomy / Classification | Organized classes and membership rules | Under which classification is an item grouped? |
| Attribute / Property | Typed characteristic with domain, unit and applicability | Which property is asserted and under what conditions? |
| Relation | Typed, directed or symmetric association | Which relation connects which typed endpoints? |
| Observation | Recorded act or result of observing a phenomenon, entity or state | What was observed, by whom or what, and when? |
| Measurement | Observation from a defined method/instrument, with units and quality | What quantity was measured, by which method and with what uncertainty? |
| State | Condition of an entity or process over an instant or interval | What condition holds, and for which interval? |
| Event | Occurrence, transition or meaningful change | What happened, where did it originate, and how is it ordered? |
| Action / Operation | Intent or operation with inputs, preconditions, authority and outcome | What is to be done or was done, under whose authority? |
| Model | Formal/computational representation with assumptions and validity domain | Which aspects of the referent are represented, and where is the model valid? |
| Rule / Constraint | Predicate, invariant, limit or condition in a declared scope | What must hold, and what decision follows if not? |
| Claim | Proposition that may be supported, contradicted or unresolved | What is asserted, by whom, when and with what evidence? |
| Source / Evidence | Original or derived artifact supporting interpretation or a claim | Which artifact supports the claim, and how is provenance preserved? |

These are distinct semantic roles, not a requirement for separate tables or classes. A record may participate in several relations, but its identity and primary type remain explicit.

## 3. Typed relation contract

A relation is not an untyped graph edge. A relation record should identify a stable identity or source-local key, governed predicate, typed subject/object references, direction and cardinality, scope/context, valid time where applicable, provenance/supporting sources, epistemic status and review/authority/lifecycle state.

Do not infer causation from temporal order, correlation, graph proximity or a generic `related_to` edge. Causal claims require an explicit causal predicate, mechanism or causal model, validity domain and supporting evidence. Unknown or disputed relations remain representable.

## 4. Minimum record envelope

The following is a design template, not a mandatory serialized schema for every domain object:

```yaml
record_id: namespace-scoped stable record identity
record_type: Entity | Phenomenon | Measurement | State | Event | ...
schema_name: governed record contract name
schema_version: 1
namespace: owning semantic namespace
label: human-readable display label
identifiers: []
valid_time: null
transaction_time: null
epistemic_status: OBSERVED | INFERRED | ASSUMED | HYPOTHESIS | UNKNOWN
authority_status: PROPOSED | APPROVED | CANONICAL
source_refs: []
relation_refs: []
supersedes: []
limitations: []
```

Domain-specific records add typed fields. Measurement fields belong to the [Measurement Record contract](../../schemas/measurement-record.schema.json). Transport identity and delivery metadata belong to the [Event Envelope schema](../../schemas/event-envelope.schema.json), not to the underlying semantic event alone.

## 5. Distinctions that must not collapse

| Distinction | Rule |
|---|---|
| Entity vs representation | A document, database row, graph node, image, embedding or summary may represent an entity; it is not the entity. |
| Identity vs identifier | An identifier is a token within a namespace. A changed label or storage key does not automatically create a new real-world entity. |
| Entity vs phenomenon | A pump is an entity; cavitation is a phenomenon that may occur in or around it. |
| Nomenclature vs taxonomy | Nomenclature governs names; taxonomy governs classification and class membership. |
| Observation vs measurement | An observation may be qualitative. A measurement additionally requires measurand, method, unit semantics, time and quality. |
| Phenomenon vs measurement | A pressure reading is evidence about a process, not the hydraulic process itself. |
| State vs event | A state describes a condition; an event records an occurrence or transition. |
| Action vs outcome | A request or accepted command does not prove execution or physical effect. |
| Model vs referent | A model is an abstraction with assumptions and a validity domain, not the world it describes. |
| Claim vs evidence | A proposition is not its supporting artifact. Evidence can support, weaken or contradict a claim. |
| Actual vs possible vs permitted | Existence, capability and authorization are separate properties. A possible action is not necessarily permitted. |
| Correlation vs causation | Association does not establish a causal mechanism. |

## 6. CEA example

| Record | Type | Example interpretation |
|---|---|---|
| Pump P-01 | Entity | Individually identified pump in one installation. |
| Cavitation | Phenomenon | Hydraulic phenomenon that may affect the pump and flow path. |
| Pressure reading | Measurement | Time-bounded value with unit, sensor, calibration, uncertainty and validity. |
| Pump stopped | State | State estimate for a defined interval, supported by feedback or marked unconfirmed. |
| Pump fault detected | Event | Fault transition with source, boot identity, sequence and provenance. |
| Stop request | Action | Intent with issuer, authority, preconditions and expiry. |
| Hydraulic equation | Model | Representation valid only under its assumptions and operating domain. |
| Maximum pressure | Rule / Constraint | Scoped limit with unit, source and defined response when exceeded. |

A command acknowledgement cannot be substituted for an observed stop state. A displayed pressure value cannot be used as control-valid when its measurement record is stale or invalid.

## 7. Relationship to SEP architecture

- UCKA owns the system-of-systems conceptual model and separation between representation, evidence, computation and authority.
- Knowledge Provenance owns source identity, transformations, claims, review and the boundary between approved knowledge and retrieval projections.
- Edge Data Fabric owns transport envelopes, source sequencing, durable delivery and synchronization semantics.
- Measurement Engineering owns measurands, instruments, calibration, units, uncertainty, quality and freshness.
- Model Lifecycle owns dataset, model, training-run, evaluation and promotion records.
- CPS controllers own validated physical state, deterministic control and bounded actuation. Knowledge and AI records do not grant physical authority.

Information Geography, Anchor / Beacon / Matrix indexing and related addressing ideas remain research tracks. This document does not establish an implemented addressing protocol or canonical graph runtime.

## 8. Maturity and source boundary

This is a DESIGN-level semantic contract. It does not prove that a common ontology store, knowledge graph, information-addressing runtime or end-to-end semantic ingestion pipeline exists.

Source basis: SRC-ASK-001, reviewed UCKA canonical model 0.1.0 and associated semantic information model. Public SEP publishes a sanitized architecture synthesis only. The originating research baseline remains a conceptual model, not an implementation specification.
