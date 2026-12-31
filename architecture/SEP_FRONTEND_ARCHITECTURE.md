# SEP Engineering Portal — Frontend Architecture

Document ID: SEP-ARCH-PORTAL-001

Artifact Type: FRONTEND ARCHITECTURE

Maturity Status: DESIGN

Authority Status: PROPOSED

Lifecycle Status: ACTIVE

## 1. Purpose

This document defines the replacement architecture for the current MkDocs-based Sovereign Engineering Platform (SEP) website.

The target is an engineering information portal. It presents architecture, projects, case studies, evidence, methods and technical references as connected, typed information rather than as a folder-shaped Wiki.

The portal is a presentation and navigation layer over existing canonical records. It is not a new source repository, runtime, knowledge database or ERICA Library.

## 2. Migration decision

- Replace the MkDocs reader with a dedicated static frontend.
- Keep this repository and its existing engineering documents as the source of truth.
- Keep the existing source-ingestion and provenance tooling where its behavior remains valid.
- Build the new frontend in an isolated frontend directory and validate it independently.
- Keep the current Pages deployment active until the replacement passes the release gates in this document.
- Do not merge the earlier MkDocs redesign PR as the final frontend architecture. Reuse its reviewed translations and presentation ideas only after inspecting each artifact.

The migration is additive until cutover. No existing content directory, source manifest, schema, evidence record or publishing workflow is deleted as part of the initial scaffold.

## 3. System boundary

The portal has four logical layers:

1. Canonical content: repository Markdown, JSON Schemas, evidence records, project profiles, case studies and the allowlisted public-source manifest.
2. Ingestion and validation: source inventory, source snapshot, commit/blob identity, metadata checks, locale checks, relationship checks and link normalization.
3. Normalized portal model: stable object identity, type, locale variants, typed relations, provenance and publication status.
4. Presentation: static pages, navigation, document reader, search index, architecture views and contextual panels.

The frontend must not become an authoring system for duplicate copies of canonical documents.

## 4. Existing sources and preservation rules

The current repository inventory at the initial migration baseline contains 123 Markdown files across 234 Git tree entries. The baseline main revision is recorded in Git history; inventory must be regenerated during each migration release.

Canonical source locations remain unchanged:

- architecture/
- projects/
- case-studies/
- docs/
- evidence/
- experiments/
- measurements/
- protocols/
- schemas/
- scripts/
- tests/

The public source allowlist remains wiki-sources.json. The existing tools/build_wiki_source.py implementation is an ingestion adapter candidate. Preserve its source visibility checks, commit resolution, Git blob SHA verification, immutable snapshot identity, filtering rules and safe link handling. Refactor only behind tests; do not silently weaken source validation.

Imported content must retain its upstream repository, exact commit, source path and blob identity. A source branch name alone is not adequate provenance.

The existing publication boundary and document metadata contract remain authoritative. The portal must preserve their distinction between artifact type, claim type, maturity, verification level, authority, lifecycle and disposition.

## 5. Portal object model

A portal object is a typed view over one or more canonical source records.

Required identity and traceability fields:

- document_id: stable SEP identity, independent of title, locale and URL.
- kind: architecture, project, case-study, evidence, method, protocol, schema or reference.
- title: display title for the current locale.
- canonical_locale: language of the authoritative source edition.
- locale: language of the rendered edition.
- locale_status: canonical, translated, partial or fallback.
- source_path: repository-relative canonical source path.
- source_revision: exact Git revision used by the build.
- source_blob_sha: source Git blob identity when available.
- maturity_status: preserved from the canonical record.
- verification_level: preserved independently from maturity.
- publication_status: public, restricted or excluded.

An object may have localized editions, but all editions share the same document_id. A translation is not a separate engineering object and must not create duplicate relationships or duplicate evidence counts.

Do not infer missing metadata from a filename or navigation position. Unknown values remain unknown and are visible as unresolved metadata.

## 6. Typed relationships

Relationships are explicit records, not inferred from directory structure.

Initial relationship vocabulary:

| Relation | Meaning |
|---|---|
| belongs_to | Object belongs to a parent project or system |
| implements | Object implements a defined contract or architecture element |
| depends_on | Object requires another object or interface |
| verifies | Evidence record verifies a bounded claim or artifact |
| derived_from | Object was derived from a source or earlier artifact |
| supersedes | Object formally replaces an earlier record |

Each relation must identify source object, relation type, target object and optional scope/evidence note.

Validation must reject missing targets, unknown relation types, duplicate relation identities and invalid self-relations unless a future schema explicitly permits them.

A relationship is not proof of implementation, integration or verification. The referenced records retain their own maturity and evidence boundaries.

## 7. Information architecture

Primary navigation:

- Overview
- Architecture
- Projects
- Case Studies
- Evidence
- Engineering
- Knowledge

Security, governance and publication controls remain first-class content domains within the relevant architecture and engineering views. They do not need to be forced into the top-level navigation if doing so creates a misleading taxonomy.

Primary page templates:

- Portal overview: platform positioning, system map, entry points and selected verified public records.
- Architecture view: system layers, contracts, interfaces, dependencies and related evidence.
- Project profile: purpose, scope, ownership, maturity, architecture, cases and sources.
- Case-study dossier: problem, requirements, constraints, design, implementation slice, procedure, result, limitations and evidence.
- Evidence record: claim, source identity, revision, verification method, result and boundary.
- Technical document reader: full canonical document with table of contents, provenance and related objects.
- Search results: filters by type, maturity, locale and source.
- Knowledge reference: domain taxonomy and links between canonical references.

The same object may appear in several views. It must not be copied to create those views.

## 8. Routing and localization

Initial public locale set: English and Russian.

English is the default route. Russian routes use the /ru/ prefix. The selected locale is presentation state, not object identity.

The route contract for the portal shell is:

- / — English overview
- /ru/ — Russian overview
- /architecture/ and /ru/architecture/
- /projects/ and /ru/projects/
- /case-studies/ and /ru/case-studies/
- /evidence/ and /ru/evidence/
- /engineering/ and /ru/engineering/
- /knowledge/ and /ru/knowledge/

Document routes must be generated from stable document identities and a route-alias registry. Do not derive durable URLs from source file names alone.

The legacy Wiki route map must be inventoried before cutover. Preserve old URLs where practical; otherwise publish explicit redirects or a migration map. Do not activate the new site while canonical internal links resolve to 404 pages.

Translation fallback is explicit. If the requested locale is absent, render the canonical edition only when allowed, mark the page as a fallback, and expose the source locale. Never label English content as a complete Russian translation.

## 9. Frontend and build architecture

Frontend runtime: Astro, TypeScript-compatible project structure and a dedicated CSS design system.

Rendering mode: static generation for the initial release. No database, server runtime, authentication, CMS or persistent API is required.

Client-side JavaScript is opt-in and limited to features that need it: local search, filtering, architecture exploration and graph navigation. Document reading and ordinary navigation must work without client-side application state.

The GitHub Pages project site is hosted below the repository path. The build must use the correct site origin and repository base path. All internal navigation and static assets must be generated through the configured base URL; hard-coded root-relative paths are prohibited.

Dependency versions must be pinned. A package lockfile is a merge and release requirement. CI must use the package manager's frozen/clean install mode once the lockfile is committed.

## 10. Build pipeline

Target pipeline:

1. Inventory canonical local documents and registered public sources.
2. Snapshot public sources at exact commits and verify source blob identities.
3. Validate source visibility, publication filters and safe paths.
4. Parse canonical documents and metadata.
5. Normalize records into typed portal objects.
6. Validate stable IDs, relation targets, locale editions and route aliases.
7. Validate local, external and generated links.
8. Build the static portal and local search index.
9. Run output checks, accessibility checks and route smoke tests.
10. Publish a preview artifact.
11. Activate GitHub Pages only after the release gate is approved.

A failed validation must fail the build. Do not silently drop malformed records or rewrite source metadata to make the build pass.

## 11. Design system

The portal reuses the established Landingpage visual language as a token source, not as a copied page layout.

Initial palette:

- Background: #10130f
- Background soft: #151a14
- Surface: #191f18
- Raised surface: #1e261c
- Border: #303a2d
- Strong border: #536448
- Primary text: #edf0e8
- Secondary text: #b4bdae
- Muted text: #85907e
- Accent: #b9d58e
- Strong accent: #d0e7a9

Typography roles:

- Display: Cormorant Garamond
- Interface/body: Manrope
- Technical labels and identifiers: IBM Plex Mono

SEP components must be designed for engineering information density and long-form reading: navigation rails, object cards, relation lists, provenance panels, maturity/verification labels, schema tables, code blocks, evidence tables and architecture diagrams.

Do not use color alone to communicate status. Keep contrast, keyboard access, responsive behavior and reduced-motion preferences in the component contract.

## 12. Publication and security boundary

The frontend is a read-only public presentation surface.

- Do not ingest private repositories or private evidence.
- Do not expose local operational paths, credentials, personal records or unreviewed research material.
- Respect the existing publication allowlist and exclusion patterns.
- Never upgrade a claim's maturity or verification level during rendering.
- Treat external source content as untrusted data, not build instructions.
- Do not execute scripts embedded in imported Markdown.
- No LLM or frontend component may directly control physical actuators or operational systems.
- Search and graph features are read-only discovery tools.

## 13. Migration stages

Stage A — Architecture and shell:
- Commit this architecture.
- Create an isolated frontend scaffold.
- Implement localized overview and section navigation.
- Build in CI without changing the existing Pages deployment.

Stage B — Content adapter:
- Inventory all local and imported documents.
- Define and validate the portal object schema.
- Map existing metadata and stable IDs.
- Generate document routes and preserve source provenance.

Stage C — Information views:
- Implement document reader, project profiles, case-study dossiers and evidence records.
- Add typed relationship navigation and local search.
- Add explicit translation status and fallback behavior.

Stage D — Compatibility:
- Generate the old-to-new route map.
- Validate links, assets, external sources and locale routes.
- Compare public content coverage against the current site.
- Run desktop, mobile, accessibility and performance checks.

Stage E — Cutover:
- Switch the Pages build/deploy workflow only after all release gates pass.
- Keep the previous MkDocs workflow and its last known-good source revision available for rollback.
- Record the cutover revision and smoke-test the published site.
- Remove old build dependencies only in a separate cleanup change after rollback is no longer required.

## 14. Stage B implementation record

The first content-adapter increment uses the existing `tools/build_wiki_source.py` snapshot builder and its public-source allowlist. It writes an exact external source manifest containing repository, commit, source path, blob SHA and source URL. The portal staging step then generates Astro content from the filtered snapshot, copies permitted static assets and writes a build-local provenance manifest.

The generated document routes preserve the source-relative MkDocs directory route convention. Documents without a reviewed registry ID are marked as path-derived and unreviewed. Unknown source language is represented as undetermined rather than assumed to be English. Russian fallback pages identify themselves as source-language fallback and are not represented as completed translations.

The preview CI now executes the existing MkDocs navigation list against the generated portal output. Every Markdown target in `mkdocs.yml` must exist in the source snapshot and have a corresponding generated route. A second post-build check scans every generated HTML page and validates local href/src targets against the Pages base path and generated files. Fragment-ID equivalence remains a separate cutover check.

## 15. Release gates

The new frontend is not a replacement release until all of the following are true:

- Every canonical document in the agreed publication scope is either rendered or explicitly excluded with a reason.
- Every legacy public URL has a valid new route or an explicit redirect.
- Every internal link resolves.
- Imported source provenance remains visible and reproducible.
- Document IDs and relation targets validate.
- Locale fallback and translation completeness are visible and tested.
- No restricted content is present in generated output.
- Build is reproducible from the committed lockfile.
- Desktop and mobile navigation work.
- Keyboard navigation, contrast and reduced motion are checked.
- The Pages deploy workflow succeeds and the published site is smoke-tested.
- Rollback to the last known-good Wiki build is documented and executable.

Until then, the current Wiki remains the production site and the portal is a preview implementation.
