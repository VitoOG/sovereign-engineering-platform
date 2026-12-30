# Repository Tooling

This directory contains utilities for maintaining and publishing the Sovereign Engineering Platform repository.

## Tools

- [Wiki source builder](build_wiki_source.py) stages local documentation and explicitly allowlisted public sources into the ignored `.wiki-src/` directory. It pins source commits, verifies Git blob hashes, normalizes internal links and generates the Directory Tree.
- [Navigation validator](validate_navigation.py) enforces the global MkDocs navigation contract, validates local source routes and keeps Markdown documents out of the repository root.

## Execution

Run the navigation validator before building the documentation:

```bash
python tools/validate_navigation.py
python tools/build_wiki_source.py
mkdocs build --strict
```

The builder requires the dependencies in `requirements-wiki.txt` and network access to the GitHub API and raw public source files. It does not query private repositories.
