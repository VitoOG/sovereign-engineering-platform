# Governance and Publishing

This directory contains operating guidance for the public SEP repository and its generated documentation site.

## Canonical governance documents

- [Repository Structure and Document Ownership](../REPOSITORY_STRUCTURE.md) defines directory ownership and the root-file contract.
- [Public Portfolio Boundary](../PUBLICATION_BOUNDARY.md) defines what may be published and how claims are qualified.
- [Source Integration Register](../SOURCE_INTEGRATION_REGISTER.md) records anonymized source IDs, commit/blob provenance, review scope and integration disposition.
- [Document Metadata Contract](DOCUMENT_METADATA_CONTRACT.md) defines independent metadata axes and the registered-record validator.
- [Project Candidate Register](../PROJECT_CANDIDATE_REGISTER.md) records project and subsystem admission history.
- [Wiki Guide](WIKI_GUIDE.md) describes the source-to-Pages publishing pipeline.
- [Repository Tooling](REPOSITORY_TOOLING.md) documents the maintenance and publishing utilities.

## Navigation architecture

- `mkdocs.yml` is the authoritative runtime configuration for the global navigation.
- `tools/validate_navigation.py` locks the intended tree, checks every local route and enforces the root Markdown allowlist.
- The generated Directory Tree supplements the global navigation with the complete staged folder hierarchy.
- Generated `.wiki-src/` and `site/` outputs are disposable build artifacts and are never edited manually.

## Change discipline

Structural changes must update source paths, internal links, MkDocs navigation, the validator and the builder contract in one reviewable commit. Do not use the generated Wiki as a second source of truth.
