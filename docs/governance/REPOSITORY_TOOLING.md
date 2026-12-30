# Repository Tooling

Artifact Type: ENGINEERING REFERENCE

Maturity Status: DESIGN

This page documents the repository-level utilities used to maintain and publish the Sovereign Engineering Platform. The tools are maintenance and documentation utilities. They do not provide application runtime, infrastructure, OT write or physical actuator authority.

## Tool responsibilities

| Utility | Responsibility |
|---|---|
| `tools/build_wiki_source.py` | Stages canonical repository documentation and explicitly allowlisted public sources into the ignored `.wiki-src/` directory. Resolves source commits, verifies Git blob hashes, normalizes internal links and generates the published Directory Tree. |
| `tools/validate_navigation.py` | Validates the exact MkDocs navigation contract, required navigation features, local source routes, reader assets and the root Markdown allowlist. |
| `wiki-assets/brand.css` and `wiki-assets/book-layout.js` | Define the responsive three-column book reader: chapter navigation, current-chapter navigation and document reading area. The builder copies them into generated Pages assets. |

## Build sequence

Run the following commands from the repository root:

```bash
python tools/validate_navigation.py
python tools/build_wiki_source.py
mkdocs build --strict
```

The build requires the dependencies pinned in `requirements-wiki.txt` and network access to the GitHub API and raw public source files. The source builder imports only repositories explicitly registered in `wiki-sources.json` and verifies that each source is public at build time.

## Output ownership

- `.wiki-src/` is generated documentation staging.
- `site/` is the generated MkDocs site.
- Both directories are disposable build outputs. Do not edit them manually or commit them.
- The GitHub Pages workflow runs the validator, stages sources and executes `mkdocs build --strict`. Pull requests validate the site but do not deploy it.

## Change control

Changes to the global navigation must update `mkdocs.yml` and the mirrored navigation contract in `tools/validate_navigation.py` in the same commit. New repository pages must be placed under their owning directory, linked in the appropriate directory index, and included in global navigation only when they are stable entry points. The generated Directory Tree covers the complete staged publication hierarchy.
