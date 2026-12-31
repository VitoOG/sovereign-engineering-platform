#!/usr/bin/env python3
"""Stage suffix-based Russian translations into the generated MkDocs source tree.

English source documents remain canonical. Missing RU pages intentionally use the
configured English fallback; orphaned RU files fail the build so broken mappings
cannot silently ship.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / ".wiki-src"
TRANSLATIONS = ROOT / "translations" / "ru"
REPORT = ROOT / "wiki-i18n-coverage.json"


def main() -> int:
    if not DOCS.is_dir():
        raise SystemExit("ERROR: .wiki-src does not exist; run build_wiki_source.py first")
    if not TRANSLATIONS.is_dir():
        raise SystemExit("ERROR: translations/ru does not exist")

    staged = 0
    orphaned: list[str] = []
    translated_sources: set[str] = set()

    for source in sorted(TRANSLATIONS.rglob("*.md")):
        relative = source.relative_to(TRANSLATIONS)
        canonical = DOCS / relative
        target = canonical.with_name(f"{canonical.stem}.ru{canonical.suffix}")
        if not canonical.is_file():
            orphaned.append(relative.as_posix())
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        staged += 1
        translated_sources.add(relative.as_posix())

    if orphaned:
        details = "\n".join(f"  - {item}" for item in orphaned)
        raise SystemExit("ERROR: Russian translations have no matching English source:\n" + details)

    total = sum(1 for path in DOCS.rglob("*.md") if not path.name.endswith(".ru.md"))
    report = {
        "default_locale": "en",
        "locales": ["en", "ru"],
        "translation_files_staged": staged,
        "english_markdown_pages": total,
        "russian_page_files": staged,
        "coverage_percent": round((staged / total * 100), 2) if total else 0,
        "fallback_to_default": True,
        "canonical_language": "en",
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        "i18n: staged "
        f"{staged}/{total} Russian page files "
        f"({report['coverage_percent']}% explicit page coverage; English fallback enabled)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
