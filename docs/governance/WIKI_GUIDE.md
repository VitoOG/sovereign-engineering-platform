# Engineering Portal & Public Reading Library

The GitHub Pages site is a generated, read-only Engineering Portal over the canonical engineering documentation in this repository and the public source repositories explicitly allowlisted in `wiki-sources.json`. It presents the material as a navigable engineering knowledge base; it is not a second source-of-truth repository and does not own project implementation state.

## Source of truth and provenance

- Tracked Markdown files in this repository remain canonical for the Sovereign Engineering Platform.
- Public source repositories remain canonical for their own documents and artifacts.
- `wiki-sources.json` is the explicit allowlist of public repositories and permitted file types. Only registered public sources are considered.
- The source builder confirms that each registered repository is public at build time. It does not enumerate private repositories.
- Each imported file is fetched from a resolved commit SHA and checked against its Git blob SHA-1 before staging.
- The external-source provenance manifest retains repository identity, path, source commit, blob SHA and original GitHub URL.
- Links to other imported Markdown files become Portal routes. Links to source code, excluded documents and external assets remain linked to the pinned GitHub revision where applicable.
- Source files are copied only into the ignored `.wiki-src/` build tree. No source repository is modified.
- Canonical English documents and reviewed Russian editions use one shared document identity. An available Russian translation renders as its own localized edition; otherwise the RU route explicitly reports English fallback. Fallback content is not counted as translated.

## Public scope

Only sources registered in `wiki-sources.json` are considered. Registration is explicit, not automatic.

Excluded:
- Every private repository and private-only artifact.
- Pentest, offensive security research, exploit research, responsible-disclosure and bug-bounty material.
- Hidden paths, GitHub workflow internals, generated deployment-workspace snapshots, files listed in manifest exclusion rules and files above the per-source size limit.

General defensive/security architecture is retained when it is part of systems engineering documentation and is not offensive testing material.

Private repositories are not mirrored, queried, enumerated or made public to satisfy the build. The presence of a public source allowlist does not replace content classification and publication review.

## Content pipeline

The publishing pipeline has distinct stages:

1. `tools/build_wiki_source.py` stages canonical repository documents and explicitly allowlisted public-source snapshots, pins source revisions, verifies Git blob hashes and emits provenance.
2. `tools/stage_portal_content.py` converts canonical Markdown and reviewed `translations/ru/` editions into Astro content collections, copies approved assets, rewrites locale-aware internal links and emits the document manifest.
3. `frontend/scripts/render-mermaid.mjs` runs the pinned Mermaid CLI during content preparation, converts Mermaid fences into static SVG files under `frontend/public/assets/diagrams/`, and keeps each original source in a collapsible disclosure.
4. The Astro frontend renders static routes for Overview, Architecture, Projects, Case Studies, Evidence, Engineering and Knowledge, including long-form document pages and their provenance/context rail.
5. The static output and the generated diagrams are validated before publication.

The generated site is a read-only presentation layer. The canonical repository documents and allowlisted public repositories remain the sources of truth.

## Validation and release gates

The CI pipeline validates:

- content staging and route identity;
- Markdown link rewriting, including locale-specific routes;
- generated local `href` and `src` targets;
- static SVG presence, XML validity, intrinsic `viewBox` dimensions, correct HTML references and preservation of each Mermaid source;
- desktop/mobile Chromium checks for loaded SVGs, intrinsic display dimensions and horizontal scrolling;
- Russian translation coverage and explicit translated/fallback state for every canonical document;
- compatibility with Markdown targets from the legacy `mkdocs.yml` navigation;
- required public routes.

A build failure blocks publication. Pull requests generate a preview artifact for review but do not deploy the production site. The production Pages workflow deploys the static `frontend/dist/` output from `main`.

## Local preview

Requires Python 3.12 or newer, the pinned Node.js runtime (22.23.4), npm and network access to the GitHub API and raw public source files when refreshing external snapshots.

From the repository root:

```bash
python3 -m unittest discover -s tests -p 'test_portal_*.py' -v
npm ci --prefix frontend
npm --prefix frontend run build
python3 tools/validate_portal_links.py
python3 tools/validate_portal_mermaid.py
node frontend/scripts/verify-mermaid-browser.mjs
python3 tools/validate_portal_locales.py
python3 tools/validate_portal_routes.py
```

Open the generated `frontend/dist/index.html` through a local static HTTP server. Do not edit generated files manually.

## Generated output ownership

- `.wiki-src/` is generated source staging.
- `frontend/src/content/docs/` is generated canonical English content.
- `frontend/src/content/ru/` is generated Russian content.
- `frontend/public/assets/` is generated asset staging, including static Mermaid SVGs under `assets/diagrams/`.
- `frontend/src/data/portal-source-manifest.json` is generated document identity/provenance metadata.
- `frontend/dist/` is the generated static Portal.

These directories are disposable build outputs. Edit canonical source files and reviewed translations, not the generated copies.

## GitHub Pages

Repository setting: **Settings → Pages → Build and deployment → Source → GitHub Actions**.

Published site:

https://vitoog.github.io/sovereign-engineering-platform/

The pull-request preview is distributed as a workflow artifact and is not a separate public deployment.

## Portal behavior

- The desktop reader uses a left navigation rail, central reading surface and right context/provenance rail.
- The mobile reader collapses into a compact navigation and single-column document view.
- The document reader displays identity, provenance, source revision, blob SHA, maturity/verification/authority metadata where available, and a table of contents.
- Architecture, Projects, Case Studies, Evidence, Engineering and Knowledge are navigable content domains, not claims that every described system is implemented.
- Mermaid diagrams are generated as static SVG during the build. The browser does not execute Mermaid; each diagram preserves its source in a collapsible disclosure and uses horizontal scrolling rather than CSS downscaling.
- The Russian homepage reports translation coverage from the generated build manifest. Every Russian document route is marked as a reviewed translation or English fallback.
- Full-text navigation is generated from the published corpus. The portal does not expose private repositories or files filtered out by publication rules.
- The interface uses the SEP dark/green palette and responsive long-form typography.

## Legacy navigation contract

`mkdocs.yml` is retained only as a migration-compatibility input while the Portal preserves its route coverage. `tools/validate_portal_routes.py` checks that all Markdown targets in that legacy navigation remain represented by Portal routes. MkDocs is no longer the production renderer or publishing toolchain.

## Toolchain

The frontend is built with Astro and the pinned dependency graph in `frontend/package-lock.json`. Node.js 22.23.4 and Python 3.12 are used by CI. Mermaid CLI and Puppeteer are build/test dependencies only; the published frontend serves static SVG files and has no Mermaid browser runtime or runtime CDN dependency.
