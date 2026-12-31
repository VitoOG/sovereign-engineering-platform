# Repository Tooling

Artifact Type: ENGINEERING REFERENCE

Maturity Status: DESIGN

This page documents the repository-level utilities used to maintain the Sovereign Engineering Platform (SEP) content model and publish the static Engineering Portal. These utilities prepare and validate documentation. They do not provide application runtime, infrastructure runtime, OT write authority or physical actuator authority.

## Tool responsibilities

| Utility | Responsibility |
|---|---|
| `tools/build_wiki_source.py` | Stages canonical repository documentation and explicitly allowlisted public sources into the ignored `.wiki-src/` input tree. Resolves exact source commits, verifies Git blob hashes, applies publication filters, normalizes source links and emits external-source provenance. |
| `tools/stage_portal_content.py` | Converts the staged canonical Markdown and reviewed `translations/ru/` editions into the Astro content collections; copies allowed assets; rewrites locale-aware internal links; creates the document/provenance manifest; keeps unknown metadata explicit. |
| `tools/validate_portal_links.py` | Checks generated HTML local `href` and `src` targets against the GitHub Pages base path and generated files. |
| `tools/validate_portal_mermaid.py` | Verifies that staged Mermaid fences are converted into valid static SVG assets with intrinsic dimensions, that generated pages preserve the Mermaid source, and that every SVG reference resolves. |
| `tools/validate_portal_locales.py` | Verifies that every canonical document has a Russian route and an explicit translated or English-fallback state; checks manifest counts and translation coverage. |
| `tools/validate_portal_routes.py` | Checks that every Markdown target in the legacy MkDocs navigation is represented by a generated Portal route. This is a migration-compatibility check, not a production MkDocs build. |
| `frontend/scripts/render-mermaid.mjs` | Runs the pinned Mermaid CLI during content preparation, writes static SVG assets under `frontend/public/assets/diagrams/`, and replaces generated Mermaid fences with image markup plus a collapsible source block. |
| `frontend/src/layouts/PortalLayout.astro` | Owns the responsive three-column reader shell and document context rail; it does not render Mermaid in the browser. |
| `frontend/src/content.config.ts` | Defines the canonical English and Russian content collections. Locale editions share document IDs and retain separate source/provenance records. |
| `.github/workflows/pages.yml` | Runs tests, builds the static Astro Portal, validates links, static Mermaid SVGs, locales and legacy routes, checks the generated diagrams in desktop/mobile Chromium, then deploys `frontend/dist` to GitHub Pages from `main`. |
| `.github/workflows/portal-preview.yml` | Runs the same portal validations and desktop/mobile Chromium checks for pull requests, then uploads the static preview and browser screenshots without deploying production. |

## Build sequence

The production workflow is authoritative. Its equivalent local sequence from the repository root is:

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

The frontend uses the pinned Node.js runtime and locked npm dependency graph declared for the Astro project. The pinned Mermaid CLI and Puppeteer are build/test dependencies: the preparation step converts Mermaid fences to static SVG before Astro compiles the pages; the browser bundle does not load Mermaid. Content staging requires Python 3.12 and, when refreshing external public sources, access to the GitHub API and raw public source files. Only repositories explicitly registered in `wiki-sources.json` are imported; source visibility is checked at build time.

The production static site is generated at `frontend/dist/`. GitHub Pages deploys that directory under the repository base path. Mermaid diagrams are rendered at build time as static SVG files; normal document rendering only loads those SVG images and does not execute Mermaid or request a Mermaid CDN.

## Source and output ownership

- `.wiki-src/` is generated input staging for canonical and allowlisted public-source Markdown.
- `frontend/src/content/docs/` and `frontend/src/content/ru/` are generated content collections. Edit canonical source files and reviewed translations, not the staged copies.
- `frontend/public/assets/` is generated asset staging, including pre-rendered Mermaid SVGs under `assets/diagrams/`.
- `frontend/src/data/portal-source-manifest.json` is generated identity/provenance metadata.
- `frontend/dist/` is the generated static Portal.
- These generated directories are disposable build outputs. Do not edit them manually or commit them.

## Change control

Changes to canonical documents, translations, external-source policy, route generation or content normalization must update the relevant staging tests and validation gates in the same reviewable change. Changes to required public routes must update the route smoke tests. Changes to the Mermaid build step must preserve the source disclosure, validate SVG XML and intrinsic dimensions, and pass the desktop/mobile browser checks. Changes to translation staging must preserve shared document identity, locale-aware internal links and explicit fallback state.

The generated Portal is a read-only presentation layer. The canonical repository documents and explicitly allowlisted public source repositories remain the sources of truth.
