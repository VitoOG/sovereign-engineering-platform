# Repository Structure and Document Ownership

Artifact Type: GOVERNANCE SPECIFICATION

Maturity Status: DESIGN

## 1. Repository Role

Sovereign Engineering Platform is the public cross-project architecture and engineering-governance repository. It defines shared concepts and contracts. It does not own every project's source code, live state, runtime, or private evidence.

The repository uses a documentation-first structure. A directory is an ownership boundary, not proof that the corresponding subsystem has been implemented.

## 2. Canonical Directory Responsibilities

| Path | Responsibility | What belongs here |
|---|---|---|
| `architecture/` | Cross-project architecture contracts | CPS/CEA decomposition, measurement and dosing, Edge Data Fabric, layer contracts, computational intelligence, model lifecycle, knowledge provenance, security, reliability, evidence and traceability |
| `projects/` | Project and subsystem profiles | Purpose, parent/child relationship, scope, maturity, source links, limitations, next gates |
| `case-studies/` | Structured engineering case records | Problem, requirements, constraints, architecture, implementation evidence, tests, failures, recovery, lessons |
| `docs/foundations/` | Shared concepts and terminology | Definitions, naming, system boundaries, foundational models |
| `docs/` | Governance and engineering reference | Publication policy, repository structure, source integration register, evidence-gated methods, source candidate register and domain documentation |
| `schemas/` | Machine-readable contracts | Versioned JSON Schemas for state, telemetry, commands, evidence, and recovery events |
| `evidence/` | Evidence records and references | Sanitized, source-bound records that satisfy the evidence schema |
| `experiments/` | Experimental procedures and results | Hypothesis, setup, variables, procedure, result, limitations, linked evidence |
| `measurements/` | Measurement records | Instrument, calibration, conditions, units, precision, uncertainty, raw-data provenance |
| `tests/` | Reproducible verification assets | Fixtures, validators, conformance tests, and recorded test outputs |
| `protocols/` | Interface and interoperability specifications | Message contracts, transport semantics, versioning, compatibility |
| `tools/` | Repository maintenance utilities | Wiki generation and validation tools; no application runtime authority |
| `wiki-assets/` | Documentation presentation assets | CSS and static visual assets used by the read-only Pages reader |
| `.github/workflows/` | Repository automation | CI validation and GitHub Pages build/deployment workflows |

Root-level Markdown files should be limited to the repository entry point and top-level canonical indexes or models. Detailed domain documentation belongs in the relevant owned directory.

## 3. Source-of-Truth Hierarchy

Use the following authority order:

1. **Canonical contract:** the designated document under `architecture/` or the relevant versioned schema.
2. **Project profile:** records project ownership, scope, status, relationships, and links to canonical contracts.
3. **Case study:** records a bounded implementation or experiment and its evidence.
4. **Evidence artifact:** supports one or more narrowly defined claims with source identity and provenance.
5. **Wiki rendering:** read-only presentation of this repository and explicitly allowlisted public sources.

The Wiki is not an independent source of truth. Imported public documents retain their upstream repository and immutable source-commit references.

When two documents appear to define the same rule, the document explicitly designated as canonical takes precedence. Other documents must summarize and link to it rather than silently creating a competing definition.

## 4. Project, Subsystem, Capability, and Case Study

- A **project** has an independently bounded purpose, owner, lifecycle, and requirements.
- A **subsystem** belongs to a parent platform or project and does not become a second platform merely because it has a separate source repository.
- A **shared capability** may support multiple projects but has one authoritative implementation or evidence lineage where known.
- A **case study** records a specific engineering problem, implementation slice, experiment, or investigation. It is not automatically a separate product.

Use parent/child links to prevent duplicate projects and duplicate evidence counting. A shared firmware artifact must not be presented as two independent implementations merely because it supports two case studies.

## 5. Evidence and Maturity

Classify each claim at the narrowest applicable component level. Do not assign one maturity level to an entire system when its components differ.

Every implementation, experiment, measurement, or verification claim should identify the exact artifact or revision, procedure, observed result, limitations, and evidence reference. A repository inventory, README assertion, file count, tool installation, or CI configuration alone is not proof of successful execution.

Evidence must distinguish public reproducibility from private inspection. Private implementation evidence may be summarized only as explicitly private and must not raise public verification status.

## 6. Naming and Change Control

- Use stable, descriptive directory and file names.
- Use one canonical document per contract or policy.
- Keep project identifiers and acronyms consistent with the terminology register.
- Give versioned schemas and interface contracts explicit versions.
- Do not create a new project profile solely to represent a renamed, historical, or partially overlapping implementation generation.
- Preserve historical records as historical; do not silently update old snapshots to appear current.

For structural or publication changes use:

`PRECHECK → INVENTORY → BACKUP / RECOVERY POINT → STAGE → BUILD → VERIFY → ACTIVATE → COMMIT`

For Git changes, work on a dedicated branch, keep the diff bounded, run the exact repository validators, inspect generated output, and submit a reviewable pull request. Do not delete branches or rewrite history as part of routine documentation cleanup.

## 7. Wiki Publication Boundary

`wiki-sources.json` is an explicit allowlist, not a discovery mechanism. Only repositories confirmed public at build time may be registered. Private repositories must not be queried, copied, or made public to satisfy the Wiki.

The builder must pin source commits, verify Git blob hashes, preserve source footers, and exclude prohibited security-research material. The generated `.wiki-src/` and `site/` trees are build artifacts and must not be edited or committed.

See [Public Portfolio Boundary](PUBLICATION_BOUNDARY.md), [Source Integration Register](SOURCE_INTEGRATION_REGISTER.md) and [Wiki Guide](../WIKI_GUIDE.md).
