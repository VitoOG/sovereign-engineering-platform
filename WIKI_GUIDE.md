# Engineering Wiki

The GitHub Pages site is a generated, read-only presentation layer for the
documentation already maintained in this repository.

## Source of truth

The tracked Markdown files remain canonical. The build stages the existing
documentation directories into the ignored `.wiki-src/` directory and maps
the repository's root `README.md` to the wiki homepage. It does not move,
rewrite, or duplicate source documents in Git.

The staging script is `tools/build_wiki_source.py`. Generated files in
`.wiki-src/` and `site/` must not be edited or committed.

## Local preview

Requires Python 3.12 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-wiki.txt
python tools/build_wiki_source.py
mkdocs serve
```

Open `http://127.0.0.1:8000/` to preview the wiki. To run the same strict
build used by CI:

```bash
mkdocs build --strict
```

## GitHub Pages

In the repository settings, set **Settings → Pages → Build and deployment →
Source → GitHub Actions**. This is a one-time repository setting.

After the workflow is merged into `main`, every push to `main` builds and
deploys the site. Pull requests run the strict build and link validation but
do not deploy.

Expected project URL:

https://vitoog.github.io/sovereign-engineering-platform/

## Site behavior

- Responsive navigation follows the repository's directory structure.
- Folder `README.md` files act as section landing pages.
- Full-text search runs in the browser.
- Mermaid diagrams are rendered as diagrams.
- Light/dark mode follows the visitor's system preference and can be changed.
- The green palette follows the engineering platform visual identity.

The publishing toolchain is pinned in `requirements-wiki.txt`. Material for
MkDocs is currently used as the stable renderer; review its announced
maintenance end date before future toolchain upgrades.
