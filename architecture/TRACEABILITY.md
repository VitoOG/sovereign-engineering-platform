# Traceability

Artifact Type: SPEC
Maturity Status: DESIGN

Defines the mandatory traceability chain from Requirement to Verified Result. Links below point only to artifacts that exist in this repository today.

```mermaid
flowchart LR
    R[REQUIREMENT] --> D[DESIGN]
    D --> I[IMPLEMENTATION]
    I --> T[TEST]
    T --> M[MEASUREMENT]
    M --> E[EVIDENCE]
    E --> V[VERIFIED RESULT]
```

## Current Traceability Status

| Stage | Directory / Artifact | Current State |
|---|---|---|
| Requirement | Case study "Requirements" sections under [case-studies/](../case-studies/) | Present (textual) |
| Design | [architecture/](.), [docs/foundations/TERMINOLOGY.md](../docs/foundations/TERMINOLOGY.md), [schemas/](../schemas/) | Present |
| Implementation | No integrated SEP/CPS runtime implementation is claimed | External public application evidence is separate: Spatial Product System is linked at its own pinned revision; it is not embedded in SEP or integrated with physical control |
| Test | [tests/](../tests/) | Declared zone only, empty |
| Measurement | [measurements/](../measurements/) | Declared zone only, empty |
| Evidence | [evidence/](../evidence/), [CASE-011](../case-studies/CASE-011/README.md) | No native SEP evidence bundle; CASE-011 cites external public source/CI evidence with explicit limits |
| Verified Result | none | Not present |

## Source-derived design references

The CEA, measurement/dosing, Edge Data Fabric, UCKA/ASK/Seed NN, model lifecycle and knowledge-provenance documents are DESIGN or PROPOSED references derived from pinned source snapshots. They are not implementation, test, measurement or verified-result artifacts. The [Source Integration Register](../docs/SOURCE_INTEGRATION_REGISTER.md) records the exact source baseline and review coverage.

## Rule

A traceability link may only be created from a downstream stage to an upstream artifact that actually exists in the repository at the time of writing. Do not create forward-looking links that imply an Implementation, Test, Measurement, or Evidence artifact exists when it does not. Use plain text (e.g., "not yet implemented") instead of a link in that case.

## Per-Case Traceability

Each case study under [case-studies/](../case-studies/) must state its own traceability status using this same stage list, in its "Maturity" field, rather than duplicating this table.
