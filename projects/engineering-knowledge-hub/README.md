# Engineering Knowledge Hub

Artifact Type: ENGINEERING KNOWLEDGE DISCOVERY APPLICATION PROFILE

Maturity Status: MIXED. The reviewed repository documents a public-source discovery/reading application and its provenance model. Full-text corpus indexing and authenticated private-vault access are not implemented in the reviewed baseline.

Source ID: SRC-KNOW-001 (private source; repository identity is not published in this profile)

Reviewed main revision: `a9d953d3c075c15569b618e7d2f2a2d8ef27fd11`

## System Role

Engineering Knowledge Hub is an Obsidian-inspired discovery, reading and relationship layer over GitHub repositories. It is not the authoritative source of engineering files and not the canonical Smart Library / ERICA Library runtime.

The repository README describes:
- Explorer / Notebook / Overview workspace;
- Markdown wiki notes;
- public repository explorer;
- commit-pinned file snapshots;
- search over wiki text, repository names and indexed paths;
- document outlines and backlinks from explicit links;
- provenance view carrying repository, path, source commit, tree SHA, blob SHA and snapshot status.

## Provenance and Source Boundary

Git repositories remain authoritative for source code, models and engineering artifacts. Hub-managed notes provide curated context and must not silently replace upstream files.

Only explicitly registered public repositories are intended for static public catalog/snapshots. Private repositories and identifiers are excluded from public artifacts. A browser-only client must not hold GitHub tokens.

The reviewed README explicitly describes the Private Vault as a proposed/status view only: no OAuth flow, backend API, private repository index or private reader is implemented.

## Known Limitations

- Search does not perform full-text indexing across every source snapshot.
- Relationship records are explicit; the reviewed relationships registry is empty, so no semantic graph is inferred.
- Notes are edited through Git; there is no in-browser write/sync editor.
- Tabs are session-local and not persisted as a personal workspace.
- No authenticated private-vault implementation exists.

## Relationship to Smart Library / ERICA Library

The Hub is a discovery and reading surface. Smart Library / ERICA Library owns a broader knowledge lifecycle: original-source preservation, extraction, normalization, evidence review, approved knowledge and provenance. The Hub may present selected public source material, but it must not be treated as the original-object store, canonical knowledge database or private vault.

## Provenance

- SRC-KNOW-001 baseline: `a9d953d3c075c15569b618e7d2f2a2d8ef27fd11`.
- README blob: `3e3e52044640164e4262aecbbfcb2e00686cac84`.

This profile is a derived summary of the reviewed README and does not claim that every repository path or runtime feature was independently tested.
