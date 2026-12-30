# Engineering Wiki & Public Reading Library

The GitHub Pages site is a generated, read-only browser over the engineering documentation held in this repository and the public repositories explicitly allowlisted in `wiki-sources.json`. It is intended to behave like a searchable technical book, not a second source-of-truth repository.

## Source of truth and provenance

- Tracked Markdown files in this repository remain canonical for the Sovereign Engineering Platform.
- Public source repositories remain canonical for their own documents and artifacts.
- `wiki-sources.json` is the explicit allowlist of public repositories and allowed file types. At the 2026-12-30 review, the manifest contains four public sources: the Spatial Product System, the multilingual engineering website, a public research note, and the professional profile/CV source. Verify repository visibility again at every build.
- The builder confirms repository visibility is `public` at build time. It does not query or enumerate private repositories.
- Each imported file is fetched from a resolved commit SHA and checked against its Git blob SHA-1 before staging.
- Each imported Markdown page has a footer with the exact source repository, path, source commit and original GitHub file link.
- Links to other imported Markdown files become in-library navigation. Links to source code, excluded documents and assets remain links to the pinned GitHub revision.
- Source files are copied only into the ignored `.wiki-src/` build tree. No source repository is modified.

## Public scope

Only sources registered in `wiki-sources.json` are considered. Registration is explicit, not automatic.

Excluded:
- Every private repository and private-only artifact.
- Pentest, offensive security research, exploit research, responsible-disclosure and bug-bounty material.
- Hidden paths, GitHub workflow internals, generated deployment-workspace snapshots, files listed in the manifest exclusion rules and files above the per-source size limit.

General defensive/security architecture is retained when it is part of the systems engineering documentation and is not offensive testing material.

The public source registry currently contains only explicitly allowlisted public repositories. Private repositories are not mirrored, queried, or made public to satisfy the build.

## Updating the library

The workflow resolves each registered source branch to a commit on every build. It refreshes:
- on pushes to `main`;
- on pull requests (validation only, no deployment);
- daily at 04:17 UTC;
- manually through Actions → Engineering Wiki → Run workflow.

A failed source validation or strict MkDocs build blocks publication. If a registered repository changes visibility or cannot be read, the build fails rather than silently publishing an incomplete library.

## Local preview

Requires Python 3.12 or newer and network access to the GitHub API and raw public files.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-wiki.txt
python tools/build_wiki_source.py
mkdocs serve
```

Open `http://127.0.0.1:8000/`. To run the strict CI build:

```bash
mkdocs build --strict
```

Generated files in `.wiki-src/` and `site/` must not be edited or committed.

## GitHub Pages

Repository setting: **Settings → Pages → Build and deployment → Source → GitHub Actions**.

Published site:

https://vitoog.github.io/sovereign-engineering-platform/

Engineering Library index:

https://vitoog.github.io/sovereign-engineering-platform/library/

Directory Tree:

https://vitoog.github.io/sovereign-engineering-platform/directory-tree/

## Site behavior

- One locked global navigation tree defines the same top-level chapter labels, order and routes across the site. Its exact structure is checked by `tools/validate_navigation.py` in CI.
- Navigation labels use consistent English Title Case; product identifiers and acronyms retain their canonical spelling.
- Source updates change the generated per-collection **Contents** pages and **Directory Tree**, not the global navigation. New documents appear in the tree automatically.
- The **Directory** chapter opens a collapsible, hierarchical view of published folders and documents.
- Directory entries are generated from the staged publication set; the tree cannot expose private repositories or files filtered out by the publication rules.
- The left column lists the main chapters; the middle column shows pages and nested sections within the selected chapter.
- The wide right-hand column is reserved for the document itself, with a constrained reading measure and comfortable typography.
- On smaller screens, the chapter and section menus collapse into expandable panels above the document.
- The homepage is a short reading index rather than the full technical repository README.
- Each imported public repository has a generated, directory-grouped `contents.md` page.
- Source documents open as individual Pages pages; the contents pages provide the book-style table of contents.
- Full-text search covers the published Markdown corpus, including documents not pinned into the compact navigation.
- Mermaid architecture diagrams, light/dark mode, and the engineering platform green/gold palette.
- Imported documents show the exact GitHub repository, source path and immutable commit SHA.
- Pentest, offensive security research and bug-bounty material is excluded; private repositories are never queried or imported.

## Toolchain

The publishing toolchain is pinned in `requirements-wiki.txt`. Material for MkDocs is currently used as the renderer; its announced maintenance end date should be considered when planning a future migration.
