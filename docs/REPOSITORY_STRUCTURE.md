# Repository Structure and Document Ownership

Artifact Type: GOVERNANCE SPECIFICATION

Maturity Status: DESIGN

## 1. Repository Role

Sovereign Engineering Platform (SEP) is the public cross-project architecture, engineering reference and evidence-governance repository. It defines shared concepts and contracts. It does not own every project's source code, live state, runtime, or private evidence.

The repository is documentation-first. A directory is an ownership boundary, not proof that the corresponding subsystem has been implemented.

## 2. Root Directory Contract

The repository root is an entry point and build boundary, not a general document store.

Allowed root files:

| File | Responsibility |
|---|---|
| `README.md` | GitHub repository landing page and navigation entry point |
| `.gitignore` | Generated files, local environments and working-state exclusions |
| `mkdocs.yml` | Legacy navigation input retained for Portal route-compatibility validation; not the production renderer |
| `requirements-wiki.txt` | Legacy MkDocs dependency lock retained during migration; not required by the Astro Portal |
| `wiki-sources.json` | Explicit allowlist and filtering policy for public source imports |

All technical Markdown must live under its owning directory. Do not add domain documents, duplicate architecture indexes, competency matrices, or operational notes to the root. The root Markdown allowlist is enforced by repository validation.

## 3. Canonical Directory Responsibilities

| Path | Responsibility | What belongs here |
|---|---|---|
| `architecture/` | Cross-project architecture contracts | Canonical system architecture, CPS/CEA decomposition, embedded/edge/network domains, data fabric, computational intelligence, knowledge, security, reliability, evidence and traceability |
| `projects/` | Project and subsystem profiles | Purpose, parent/child relationship, scope, maturity, source links, limitations and next gates |
| `case-studies/` | Structured engineering case records | Problem, requirements, constraints, architecture, implementation evidence, tests, failures, recovery and lessons |
| `docs/foundations/` | Foundational engineering concepts | Terminology, systems principles and foundational models |
| `docs/mathematics/`, `physics/`, `computing/`, `systems/`, `cybernetics/` | Scientific and systems domains | Domain reference documents and conceptual models |
| `docs/ai/`, `knowledge/`, `civilization/` | Intelligence, knowledge and system-of-systems references | Capability models, semantic knowledge, information and civilization-scale systems |
| `docs/cybersecurity/`, `infrastructure/` | Cross-domain engineering references | Defensive security and infrastructure architecture references |
| `docs/engineering/` | Engineering methods | Deterministic control, method engineering, system modeling, evidence gates, validation and commercialization frameworks |
| `docs/evidence/` | Evidence policy and claim mapping | Evidence model summaries, competency evidence matrix and claim qualification |
| `docs/governance/` | Repository and publication governance | Portal publishing guide, content-source policy, navigation compatibility and governance indexes |
| `docs/` | Shared documentation index and governance records | Repository structure, publication boundary, source integration and project candidate registers |
| `evidence/` | Evidence records and references | Sanitized, source-bound records that satisfy the evidence schema |
| `experiments/` | Experimental procedures and results | Hypothesis, setup, variables, procedure, result, limitations and linked evidence |
| `measurements/` | Measurement records | Instrument, calibration, conditions, units, precision, uncertainty and raw-data provenance |
| `tests/` | Reproducible verification assets | Fixtures, validators, conformance tests and recorded test outputs |
| `protocols/` | Interface and interoperability specifications | Message contracts, transport semantics, versioning and compatibility |
| `schemas/` | Machine-readable contracts | Versioned schemas for state, telemetry, commands, policy, evidence and recovery events |
| `scripts/` | Reusable engineering workflow scripts | Repeatable project or operator utilities |
| `tools/` | Repository maintenance utilities | Source staging, Portal content generation, route/link/locale/Mermaid validation and repository tooling; no application runtime authority |
| `frontend/` | Static Engineering Portal | Astro layouts, components, routes, styles, localized shells and generated static-site output |
| `translations/ru/` | Reviewed Russian document editions | Localized Markdown mapped to canonical document IDs and routes; unmatched or unreviewed content must not be treated as translated |
| `.github/workflows/` | Repository automation | CI validation, pull-request preview artifacts and GitHub Pages build/deployment workflows |

## 4. Source-of-Truth Hierarchy

Use the following authority order:

1. **Canonical contract:** the designated document under `architecture/` or the relevant versioned schema.
2. **Project profile:** records project ownership, scope, status, relationships and links to canonical contracts.
3. **Case study:** records a bounded implementation or experiment and its evidence.
4. **Evidence artifact:** supports narrowly defined claims with source identity and provenance.
5. **Engineering Portal:** read-only presentation of this repository and explicitly allowlisted public sources.

The Portal is not an independent source of truth. Imported public documents retain their upstream repository and immutable source-commit references.

When two documents appear to define the same rule, the document explicitly designated as canonical takes precedence. Other documents must summarize and link to it rather than silently creating a competing definition.

## 5. Project, Subsystem, Capability and Case Study

- A **project** has an independently bounded purpose, owner, lifecycle and requirements.
- A **subsystem** belongs to a parent platform or project and does not become a second platform merely because it has a separate source repository.
- A **shared capability** may support multiple projects but has one authoritative implementation or evidence lineage where known.
- A **case study** records a specific engineering problem, implementation slice, experiment or investigation. It is not automatically a separate product.

Use parent/child links to prevent duplicate projects and duplicate evidence counting. A shared firmware artifact must not be presented as two independent implementations merely because it supports two case studies.

## 6. Evidence and Maturity

Classify each claim at the narrowest applicable component level. Do not assign one maturity level to an entire system when its components differ.

Every implementation, experiment, measurement or verification claim should identify the exact artifact or revision, procedure, observed result, limitations and evidence reference. A repository inventory, README assertion, file count, tool installation or CI configuration alone is not proof of successful execution.

Evidence must distinguish public reproducibility from private inspection. Private implementation evidence may be summarized only as explicitly private and must not raise public verification status.

## 7. Navigation and Publication

- The Astro application under `frontend/` owns production rendering, responsive layout, page routes and the localized document reader.
- `translations/ru/` contains reviewed Russian editions. English and Russian editions share a canonical document identity; the generated manifest records translation provenance and coverage.
- `wiki-sources.json` is an explicit allowlist, not a discovery mechanism. Only repositories confirmed public at build time may be registered.
- `tools/build_wiki_source.py` stages canonical source documents and permitted public snapshots, pins source commits and verifies Git blob hashes.
- `tools/stage_portal_content.py` generates locale-aware Astro content collections and the source/provenance manifest.
- `tools/validate_portal_links.py`, `validate_portal_mermaid.py`, `validate_portal_locales.py` and `validate_portal_routes.py` enforce post-build invariants.
- `mkdocs.yml` is retained as a legacy navigation input. It is used only to check route compatibility while the migration preserves existing document paths; it is not the production navigation renderer.
- Pull requests build a preview artifact and run release gates. Only the production workflow on `main` deploys the static `frontend/dist/` output to GitHub Pages.
- Private repositories must not be queried, copied, or made public to satisfy the Portal.

The builder preserves source provenance and publication exclusions. Generated staging and site output are build artifacts and must not be edited or committed.

See [Public Portfolio Boundary](PUBLICATION_BOUNDARY.md), [Source Integration Register](SOURCE_INTEGRATION_REGISTER.md) and [Engineering Portal Guide](governance/WIKI_GUIDE.md).

## 8. Change Control

For structural or publication changes use:

`PRECHECK → INVENTORY → BACKUP / RECOVERY POINT → STAGE → BUILD → VERIFY → ACTIVATE → COMMIT`

For Git changes, work on a dedicated branch, keep the diff reviewable, run the exact repository validators, inspect generated output and submit a pull request. Do not delete branches or rewrite history as part of routine documentation cleanup.
