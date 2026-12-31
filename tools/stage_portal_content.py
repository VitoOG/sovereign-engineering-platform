#!/usr/bin/env python3
"""Stage canonical SEP Markdown as Astro content and publish local assets safely."""
from __future__ import annotations
import hashlib, json, posixpath, re, shutil, subprocess, sys
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
STAGE = ROOT / ".wiki-src"
FRONTEND = ROOT / "frontend"
DOCS_OUT = FRONTEND / "src" / "content" / "docs"
RU_DOCS_OUT = FRONTEND / "src" / "content" / "ru"
TRANSLATIONS_ROOT = ROOT / "translations" / "ru"
ASSETS_OUT = FRONTEND / "public" / "assets"
MANIFEST_OUT = FRONTEND / "src" / "data" / "portal-source-manifest.json"
BUILDER_MANIFEST = STAGE / "_provenance" / "external-sources.json"
METADATA_REGISTRY = ROOT / "docs" / "governance" / "document-metadata.registry.json"
LINK = re.compile(r"(!?)\[([^\]]+)\]\(([^)]+)\)")
FENCE = re.compile(r"^\s*(\x60{3,}|~{3,})")
UNSAFE_BLOCK = re.compile(r"<(script|iframe|object|embed|form)\b[^>]*>.*?</\1\s*>", re.I | re.S)
UNSAFE_SINGLE = re.compile(r"<(script|iframe|object|embed|base)\b[^>]*/?>", re.I)
EVENT_ATTRIBUTE = re.compile(r"""\s+on[a-z0-9_-]+\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)""", re.I)
STYLE_ATTRIBUTE = re.compile(r"""\s+style\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)""", re.I)
DANGEROUS_HTML_URL = re.compile(r"""(?i)(href|src)\s*=\s*(["'])\s*(?:javascript|vbscript|data):.*?\2""")
DANGEROUS_SCHEME = {"javascript", "vbscript", "data"}

def safe_remove_tree(path: Path, parent: Path) -> None:
    resolved = path.resolve()
    try:
        resolved.relative_to(parent.resolve())
    except ValueError as exc:
        raise RuntimeError(f"Refusing to remove path outside expected root: {path}") from exc
    if resolved.exists():
        shutil.rmtree(resolved)

def git_revision() -> str:
    try:
        value = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
        if re.fullmatch(r"[0-9a-f]{40}", value):
            return value
    except (OSError, subprocess.CalledProcessError):
        pass
    return "UNRESOLVED"

def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()

def document_route(relative_path: str) -> str:
    path = PurePosixPath(relative_path)
    if path.suffix.casefold() != ".md":
        raise ValueError(f"Not a Markdown path: {relative_path}")
    parts = list(path.with_suffix("").parts)
    if parts and parts[-1].casefold() in {"readme", "index"}:
        parts.pop()
    route = PurePosixPath(*parts).as_posix() if parts else ""
    return "" if route == "." else route.strip("/")

def collection_id(relative_path: str) -> str:
    route = document_route(relative_path)
    return route or "__root__"

def classify_kind(relative_path: str) -> str:
    parts = PurePosixPath(relative_path).parts
    if not parts:
        return "document"
    first = parts[0].casefold()
    second = parts[1].casefold() if len(parts) > 1 else ""
    mapping = {
        "architecture": "architecture", "projects": "project", "case-studies": "case-study",
        "evidence": "evidence", "experiments": "experiment", "measurements": "measurement",
        "protocols": "protocol", "schemas": "schema", "tests": "verification", "library": "external-reference",
    }
    if first == "docs":
        if second == "engineering":
            return "method"
        if second in {"knowledge", "foundations", "mathematics", "physics", "computing", "systems", "cybernetics"}:
            return "reference"
        if second == "governance":
            return "governance"
    return mapping.get(first, "document")

def markdown_title(text: str, fallback: str) -> str:
    match = re.search(r"(?m)^\s{0,3}#\s+(.+?)\s*#*\s*$", text)
    if match:
        title = re.sub(r"[*_\x60]", "", match.group(1)).strip()
        if title:
            return title
    return fallback.rsplit("/", 1)[-1].replace("-", " ").replace("_", " ") if fallback else "Untitled document"

def exact_field(text: str, field: str) -> str | None:
    match = re.search(rf"(?mi)^\s*{re.escape(field)}\s*:\s*(.*?)\s*$", text[:6000])
    return match.group(1).strip() if match else None

def route_url(route: str, base_path: str, locale: str = "en") -> str:
    locale_prefix = "/ru" if locale == "ru" else ""
    route_path = f"/{route}/" if route else "/"
    return base_path + locale_prefix + route_path

def resolve_relative_target(current_path: str, target_path: str, available_files: set[str], available_dirs: set[str]) -> str | None:
    if not target_path:
        return None
    decoded = unquote(target_path)
    if decoded.startswith("/"):
        resolved = posixpath.normpath(decoded.lstrip("/"))
    else:
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(current_path), decoded))
    if resolved in {"", "."}:
        resolved = posixpath.dirname(current_path) or "."
    if resolved == ".." or resolved.startswith("../"):
        return None
    if resolved in available_files:
        return resolved
    if resolved in available_dirs or not PurePosixPath(resolved).suffix:
        for index_name in ("README.md", "readme.md", "index.md"):
            candidate = posixpath.join(resolved, index_name)
            if candidate in available_files:
                return candidate
    return None

def rewrite_link_target(target: str, current_path: str, available_files: set[str], available_dirs: set[str], base_path: str, locale: str = "en") -> str:
    parsed = urlsplit(target)
    if parsed.scheme.casefold() in DANGEROUS_SCHEME:
        return "#"
    if parsed.scheme or parsed.netloc or not parsed.path:
        return target
    resolved = resolve_relative_target(current_path, parsed.path, available_files, available_dirs)
    if resolved is None:
        return target
    if resolved.casefold().endswith(".md"):
        new_path = route_url(document_route(resolved), base_path, locale)
    else:
        new_path = base_path + "/assets/" + quote(resolved, safe="/-._~()")
    return urlunsplit(("", "", new_path, parsed.query, parsed.fragment))

def sanitize_non_code_html(line: str) -> str:
    line = UNSAFE_BLOCK.sub("", line)
    line = UNSAFE_SINGLE.sub("", line)
    line = EVENT_ATTRIBUTE.sub("", line)
    line = STYLE_ATTRIBUTE.sub("", line)
    line = DANGEROUS_HTML_URL.sub(lambda m: f'{m.group(1)}="#"', line)
    return line

def rewrite_markdown(text: str, current_path: str, available_files: set[str], available_dirs: set[str], base_path: str, locale: str = "en") -> tuple[str, int]:
    output: list[str] = []
    fenced, fence_char, fence_len = False, "", 0
    unsafe_block: str | None = None
    rewritten = 0

    for line in text.splitlines(keepends=True):
        if unsafe_block:
            close = re.search(rf"</{re.escape(unsafe_block)}\s*>", line, re.I)
            if close is None:
                continue
            line = line[close.end():]
            unsafe_block = None
            if not line.strip():
                continue

        marker = FENCE.match(line)
        if marker:
            value = marker.group(1)
            if not fenced:
                fenced, fence_char, fence_len = True, value[0], len(value)
            elif value[0] == fence_char and len(value) >= fence_len:
                fenced = False
            output.append(line)
            continue
        if fenced:
            output.append(line)
            continue

        opening = re.search(r"<(script|iframe|object|embed|form|style)\b[^>]*>", line, re.I)
        if opening:
            tag = opening.group(1)
            closing = re.search(rf"</{re.escape(tag)}\s*>", line[opening.end():], re.I)
            if closing:
                line = line[:opening.start()] + line[opening.end() + closing.end():]
            else:
                line = line[:opening.start()]
                unsafe_block = tag
            if not line.strip():
                continue

        safe_line = sanitize_non_code_html(line)

        def replace(match: re.Match[str]) -> str:
            nonlocal rewritten
            raw = match.group(3).strip()
            bits = raw.split(None, 1)
            target = bits[0]
            suffix = " " + bits[1] if len(bits) > 1 else ""
            new_target = rewrite_link_target(target, current_path, available_files, available_dirs, base_path, locale)
            if new_target != target:
                rewritten += 1
            return f"{match.group(1)}[{match.group(2)}]({new_target}{suffix})"

        output.append(LINK.sub(replace, safe_line))

    if unsafe_block:
        raise RuntimeError(f"Unclosed active HTML block <{unsafe_block}> in {current_path}")
    return "".join(output), rewritten

def load_external_manifest() -> dict[str, dict]:
    if not BUILDER_MANIFEST.is_file():
        return {}
    raw = json.loads(BUILDER_MANIFEST.read_text(encoding="utf-8"))
    by_site_path: dict[str, dict] = {}
    for source in raw.get("sources", []):
        for file in source.get("files", []):
            site_path = file.get("site_path")
            if site_path:
                by_site_path[site_path] = {
                    "repo": source["repository"], "commit": source["commit"], "slug": source["slug"],
                    "source_path": file["path"], "source_blob_sha": file.get("blob_sha"),
                    "source_size": file.get("size"), "source_url": file.get("source_url"),
                    "source_commit_url": source["commit_url"], "provenance_class": "external-public-snapshot",
                }
    return by_site_path

def load_metadata_registry() -> dict[str, dict]:
    if not METADATA_REGISTRY.is_file():
        return {}
    raw = json.loads(METADATA_REGISTRY.read_text(encoding="utf-8"))
    return {entry["document_path"]: entry for entry in raw.get("documents", [])}

def configured_base_path() -> str:
    config = (FRONTEND / "astro.config.mjs").read_text(encoding="utf-8")
    match = re.search(r"""base\s*:\s*["']([^"']+)["']""", config)
    if not match:
        raise RuntimeError("Unable to resolve Astro base path from astro.config.mjs")
    value = match.group(1).rstrip("/")
    if not value.startswith("/"):
        raise RuntimeError(f"Astro base path must be root-prefixed: {value}")
    return value

def main() -> int:
    if not STAGE.is_dir():
        raise RuntimeError(".wiki-src is missing. Run tools/build_wiki_source.py before staging portal content.")
    base_path, revision = configured_base_path(), git_revision()
    external, registered = load_external_manifest(), load_metadata_registry()
    staged_markdown = sorted(
        path for path in STAGE.rglob("*.md")
        if path.is_file()
        and "_provenance" not in path.relative_to(STAGE).parts
        and path.relative_to(STAGE).as_posix() != "index.md"
    )
    if not staged_markdown:
        raise RuntimeError("No Markdown documents found in .wiki-src")
    available_files = {
        p.relative_to(STAGE).as_posix() for p in STAGE.rglob("*")
        if p.is_file() and "_provenance" not in p.relative_to(STAGE).parts
    }
    available_dirs = {
        p.relative_to(STAGE).as_posix() for p in STAGE.rglob("*")
        if p.is_dir() and "_provenance" not in p.relative_to(STAGE).parts
    }

    route_owners: dict[str, str] = {}
    for source in staged_markdown:
        relative = source.relative_to(STAGE).as_posix()
        route = document_route(relative)
        if route in route_owners:
            raise RuntimeError(f"Static route collision: {route or '/'}: {route_owners[route]} vs {relative}")
        route_owners[route] = relative

    safe_remove_tree(DOCS_OUT, FRONTEND / "src" / "content")
    safe_remove_tree(RU_DOCS_OUT, FRONTEND / "src" / "content")
    safe_remove_tree(ASSETS_OUT, FRONTEND / "public")
    DOCS_OUT.mkdir(parents=True, exist_ok=True)
    RU_DOCS_OUT.mkdir(parents=True, exist_ok=True)
    ASSETS_OUT.mkdir(parents=True, exist_ok=True)

    copied_assets = 0
    for source in sorted(STAGE.rglob("*")):
        if not source.is_file():
            continue
        relative = source.relative_to(STAGE).as_posix()
        if "_provenance" in PurePosixPath(relative).parts or source.suffix.casefold() == ".md":
            continue
        destination = ASSETS_OUT / PurePosixPath(relative)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        copied_assets += 1

    documents: dict[str, dict] = {}
    rewritten_links = registered_count = external_count = 0
    for source in staged_markdown:
        relative = source.relative_to(STAGE).as_posix()
        entry_id = collection_id(relative)
        original_text = source.read_text(encoding="utf-8")
        transformed, count = rewrite_markdown(original_text, relative, available_files, available_dirs, base_path)
        rewritten_links += count
        destination = DOCS_OUT / PurePosixPath(relative)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(transformed, encoding="utf-8")

        ext, meta = external.get(relative), registered.get(relative)
        if ext:
            source_path, source_repo, source_revision = ext["source_path"], ext["repo"], ext["commit"]
            source_blob_sha, source_url, commit_url = ext.get("source_blob_sha"), ext.get("source_url"), ext.get("source_commit_url")
            provenance_class, external_count = ext["provenance_class"], external_count + 1
        elif relative == "sep-overview.md":
            source_path, source_repo, source_revision = "README.md", "VitoOG/sovereign-engineering-platform", revision
            original = ROOT / source_path
            source_blob_sha = git_blob_sha(original.read_bytes()) if original.is_file() else None
            source_url = f"https://github.com/{source_repo}/blob/{revision}/{source_path}" if original.is_file() and revision != "UNRESOLVED" else None
            commit_url = f"https://github.com/{source_repo}/commit/{revision}" if revision != "UNRESOLVED" else None
            provenance_class = "local-canonical"
        elif not relative.startswith("library/") and (ROOT / PurePosixPath(relative)).is_file():
            source_path, source_repo, source_revision = relative, "VitoOG/sovereign-engineering-platform", revision
            original = ROOT / PurePosixPath(relative)
            source_blob_sha = git_blob_sha(original.read_bytes())
            source_url = f"https://github.com/{source_repo}/blob/{revision}/{source_path}" if revision != "UNRESOLVED" else None
            commit_url = f"https://github.com/{source_repo}/commit/{revision}" if revision != "UNRESOLVED" else None
            provenance_class = "local-canonical"
        else:
            source_path, source_repo, source_revision = relative, None, revision
            source_blob_sha, source_url, commit_url = git_blob_sha(source.read_bytes()), None, None
            provenance_class = "build-generated"

        if meta:
            registered_count += 1
        if entry_id in documents:
            raise RuntimeError(f"Duplicate document identity generated: {entry_id}")
        documents[entry_id] = {
            "id": entry_id,
            "object_key": f"SEP-DOC::{meta['document_id']}" if meta else f"path:{source_path}",
            "document_id": meta.get("document_id") if meta else None,
            "identity_status": "registered" if meta else "path-derived-unreviewed",
            "kind": classify_kind(relative),
            "artifact_type": (meta.get("artifact_type") if meta else None) or exact_field(original_text, "Artifact Type"),
            "claim_type": meta.get("claim_type") if meta else exact_field(original_text, "Claim Type"),
            "time_status": meta.get("time_status") if meta else exact_field(original_text, "Time Status"),
            "title": markdown_title(original_text, entry_id),
            "description": exact_field(original_text, "Description"),
            "canonical_locale": (meta.get("canonical_locale") if meta else None) or "und",
            "locale_status": "source-locale-unreviewed",
            "source_path": source_path,
            "staged_path": relative,
            "source_repo": source_repo,
            "source_revision": source_revision,
            "source_blob_sha": source_blob_sha,
            "source_url": source_url,
            "source_commit_url": commit_url,
            "provenance_class": provenance_class,
            "maturity_status": (meta.get("maturity_status") if meta else None) or exact_field(original_text, "Maturity Status"),
            "verification_level": meta.get("verification_level") if meta else None,
            "authority_status": meta.get("authority_status") if meta else None,
            "lifecycle_status": meta.get("lifecycle_status") if meta else None,
            "disposition": meta.get("disposition") if meta else None,
            "source_refs": meta.get("source_refs", []) if meta else [],
            "evidence_refs": meta.get("evidence_refs", []) if meta else [],
            "supersedes": meta.get("supersedes", []) if meta else [],
            "route": document_route(relative),
            "translation_status": "not-assessed",
        }

    translation_records: dict[str, dict] = {}
    translation_orphans: list[str] = []
    translation_routes: dict[str, str] = {}
    translation_files = sorted(TRANSLATIONS_ROOT.rglob("*.md")) if TRANSLATIONS_ROOT.is_dir() else []

    for source in translation_files:
        relative = source.relative_to(TRANSLATIONS_ROOT).as_posix()
        canonical = STAGE / PurePosixPath(relative)
        if not canonical.is_file():
            translation_orphans.append(relative)
            continue
        entry_id = collection_id(relative)
        if entry_id not in documents:
            translation_orphans.append(relative)
            continue
        if entry_id in translation_records:
            raise RuntimeError(f"Duplicate Russian translation identity: {entry_id}")
        route = document_route(relative)
        if route in translation_routes:
            raise RuntimeError(f"Russian translation route collision: {route}: {translation_routes[route]} vs {relative}")
        translation_routes[route] = relative

        original_text = source.read_text(encoding="utf-8")
        transformed, count = rewrite_markdown(
            original_text, relative, available_files, available_dirs, base_path, locale="ru"
        )
        rewritten_links += count
        destination = RU_DOCS_OUT / PurePosixPath(relative)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(transformed, encoding="utf-8")

        documents[entry_id]["translation_status"] = "translated-reviewed"
        translation_records[entry_id] = {
            "document_id": entry_id,
            "locale": "ru",
            "status": "translated-reviewed",
            "path": relative,
            "blob_sha": git_blob_sha(source.read_bytes()),
            "title": markdown_title(original_text, entry_id),
            "source_revision": revision,
        }

    if translation_orphans:
        details = "\\n".join(f"  - {item}" for item in translation_orphans)
        raise RuntimeError("Russian translations without a canonical source document:\\n" + details)

    translated_count = len(translation_records)
    total_documents = len(documents)
    translation_coverage = round((translated_count / total_documents * 100), 2) if total_documents else 0
    for entry_id, record in documents.items():
        if record["translation_status"] != "translated-reviewed":
            record["translation_status"] = "fallback"

    manifest = {
        "schema_version": "1.1", "build_revision": revision, "base_path": base_path,
        "documents_total": len(documents), "registered_documents": registered_count,
        "path_derived_documents": len(documents) - registered_count,
        "external_snapshot_documents": external_count, "assets_total": copied_assets,
        "rewritten_internal_links": rewritten_links,
        "translation_total": translated_count,
        "translation_fallback_total": total_documents - translated_count,
        "translation_coverage_percent": translation_coverage,
        "translations": translation_records,
        "documents": documents,
    }
    MANIFEST_OUT.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST_OUT.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"Portal content staged: {len(documents)} Markdown documents, {copied_assets} assets, "
        f"{rewritten_links} links normalized; {registered_count} registered IDs, "
        f"{len(documents)-registered_count} path-derived identities; {external_count} external source records; "
        f"{translated_count}/{total_documents} Russian translations ({translation_coverage}% coverage)."
    )
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: portal content staging failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
