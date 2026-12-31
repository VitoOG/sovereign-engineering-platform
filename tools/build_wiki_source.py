#!/usr/bin/env python3
"""Build a read-only Pages library from this repo and registered public sources."""
from __future__ import annotations
import concurrent.futures, hashlib, json, os, posixpath, re, shutil, sys, time
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / ".wiki-src"
MANIFEST = ROOT / "wiki-sources.json"
LOCAL_DIRS = ("architecture","case-studies","docs","evidence","experiments","measurements",
              "projects","protocols","schemas","scripts","tests")
LINK = re.compile(r"(!?)\[([^\]]+)\]\(([^)]+)\)")
FENCE = re.compile(r"^\s*(\x60{3,}|~{3,})")

def get_bytes(url, accept="*/*"):
    headers = {"User-Agent":"SEP-Wiki-Builder/1.0","Accept":accept}
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
        headers["X-GitHub-Api-Version"] = "2022-11-28"
    last = None
    for attempt in range(5):
        try:
            with urlopen(Request(url,headers=headers),timeout=45) as response:
                return response.read()
        except (HTTPError,URLError,TimeoutError) as exc:
            last = exc
            if getattr(exc,"code",None) not in (403,429,500,502,503,504,None) or attempt == 2:
                break
            time.sleep(2.0*(attempt+1))
    raise RuntimeError(f"GET failed: {url}: {last}") from last

def api(url):
    try:
        return json.loads(get_bytes(url,"application/vnd.github+json").decode("utf-8"))
    except (UnicodeDecodeError,json.JSONDecodeError) as exc:
        raise RuntimeError(f"Invalid GitHub API response: {url}") from exc

def git_blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()

def raw_url(repo,commit,path):
    return f"https://raw.githubusercontent.com/{repo}/{commit}/{quote(path,safe='/@:+,.-_()')}"

def blob_url(repo,commit,path):
    return f"https://github.com/{repo}/blob/{commit}/{quote(path,safe='/@:+,.-_()')}"

def tree_url(repo,commit,path=""):
    base=f"https://github.com/{repo}/tree/{commit}"
    return f"{base}/{quote(path,safe='/@:+,.-_()')}" if path else base

def site_path(slug,path):
    parts=list(PurePosixPath(path).parts)
    if parts[-1].casefold()=="readme.md": parts[-1]="index.md"
    if PurePosixPath(path).suffix.casefold()==".pdf": parts.insert(0,"files")
    return PurePosixPath("library",slug,*parts).as_posix()

def safe_write(path,data):
    try: path.resolve().relative_to(DEST.resolve())
    except ValueError as exc: raise RuntimeError(f"Outside staging root: {path}") from exc
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(data)

def snapshot(source,manifest):
    repo=source["repository"]
    owner,name=repo.split("/",1)
    root=f"https://api.github.com/repos/{owner}/{name}"
    info=api(root)
    if info.get("private") is True or info.get("visibility")!="public":
        raise RuntimeError(f"Source is not confirmed public: {repo}")
    branch=source.get("branch","main")
    ref=api(f"{root}/branches/{quote(branch,safe='')}")
    commit=ref.get("commit",{}).get("sha")
    tree_sha=ref.get("commit",{}).get("commit",{}).get("tree",{}).get("sha")
    if not commit or not tree_sha: raise RuntimeError(f"Cannot resolve {repo}@{branch}")
    tree=api(f"{root}/git/trees/{tree_sha}?recursive=1")
    if tree.get("truncated"): raise RuntimeError(f"Truncated Git tree: {repo}")
    exts={x.casefold() for x in source.get("include_extensions",[".md"])}
    skip_dirs={x.casefold() for x in manifest.get("exclude_path_segments",[])}
    skip_names={x.casefold() for x in manifest.get("exclude_file_names",[])}
    topic_re=re.compile(manifest.get("exclude_topic_pattern",r"(?!)"),re.I)
    max_size=int(source.get("max_file_bytes",524288))
    selected,skipped=[],0
    for item in tree.get("tree",[]):
        if item.get("type")!="blob" or item.get("mode")=="120000": continue
        path=item["path"]; parts=PurePosixPath(path).parts
        if PurePosixPath(path).suffix.casefold() not in exts: continue
        if any(p.startswith(".") or p.casefold() in skip_dirs for p in parts): skipped+=1
        elif parts[-1].casefold() in skip_names or topic_re.search(path): skipped+=1
        elif int(item.get("size",0))>max_size: skipped+=1
        else: selected.append(item)
    if not selected and not source.get("allow_empty",False):
        raise RuntimeError(f"No documents selected for {repo}")
    return {"source":source,"repo":repo,"commit":commit,"tree":tree["tree"],
            "selected":sorted(selected,key=lambda x:x["path"].casefold()),
            "skipped":skipped,"topic_re":topic_re}

def download(snap):
    def one(item):
        data=get_bytes(raw_url(snap["repo"],snap["commit"],item["path"]))
        if item.get("sha") and git_blob_sha(data)!=item["sha"]:
            raise RuntimeError(f"Git blob SHA mismatch: {snap['repo']}/{item['path']}")
        return item["path"],data
    result={}
    # Keep raw.githubusercontent.com below its shared backend connection ceiling.
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures={pool.submit(one,item):item["path"] for item in snap["selected"]}
        for future in concurrent.futures.as_completed(futures):
            path=futures[future]
            try: result[path]=future.result()[1]
            except Exception as exc: raise RuntimeError(f"Cannot fetch {snap['repo']}/{path}: {exc}") from exc
    return result

def rewrite_links(text,repo,commit,source_path,current_site,file_map,all_files,all_dirs,topic_re):
    output=[]; fenced=False; fence_char=""; fence_len=0
    for line in text.splitlines(keepends=True):
        marker=FENCE.match(line)
        if marker:
            value=marker.group(1)
            if not fenced: fenced,fence_char,fence_len=True,value[0],len(value)
            elif value[0]==fence_char and len(value)>=fence_len: fenced=False
            output.append(line); continue
        if fenced: output.append(line); continue
        def replace(m):
            image,label,raw=bool(m.group(1)),m.group(2),m.group(3).strip()
            bits=raw.split(None,1); target=bits[0]; suffix=" "+bits[1] if len(bits)>1 else ""
            parsed=urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path: return m.group(0)
            path=unquote(parsed.path)
            resolved=posixpath.normpath(path.lstrip("/") if path.startswith("/") else posixpath.join(posixpath.dirname(source_path),path))
            if topic_re.search(resolved):
                return f"{label} (not mirrored in this public library)"
            candidates=[resolved]
            if resolved in all_dirs: candidates += [posixpath.join(resolved,"README.md"),posixpath.join(resolved,"readme.md")]
            if resolved in ("",".",".."): candidates.append("README.md")
            if not image:
                for candidate in candidates:
                    if candidate in file_map and candidate.casefold().endswith(".md"):
                        rel=posixpath.relpath(file_map[candidate],posixpath.dirname(current_site))
                        url=quote(rel,safe="/-._~()")
                        if parsed.query: url+="?"+parsed.query
                        if parsed.fragment: url+="#"+parsed.fragment
                        return f"[{label}]({url}{suffix})"
            if resolved.startswith("../") or resolved in ("",".",".."): url=tree_url(repo,commit)
            elif image and resolved in all_files: url=raw_url(repo,commit,resolved)
            elif resolved in all_dirs or path.endswith("/"): url=tree_url(repo,commit,resolved)
            else: url=blob_url(repo,commit,resolved)
            if parsed.query: url+="?"+parsed.query
            if parsed.fragment: url+="#"+parsed.fragment
            return f"{m.group(1)}[{label}]({url}{suffix})"
        output.append(LINK.sub(replace,line))
    return "".join(output)

def write_source_contents(snap,file_map):
    """Create a compact, directory-grouped table of contents for one source."""
    source=snap["source"]
    repo=snap["repo"]
    commit=snap["commit"]
    slug=source["slug"]
    source_url=f"https://github.com/{repo}"
    groups={}
    for item in snap["selected"]:
        path=item["path"]
        ext=PurePosixPath(path).suffix.casefold()
        if ext not in (".md",".pdf"):
            continue
        parent=PurePosixPath(path).parent.as_posix()
        group="Repository overview" if parent=="." else parent
        groups.setdefault(group,[]).append(path)

    lines=[
        f"# {source['title']} — Contents",
        "",
        f"**Repository:** [{repo}]({source_url})  ",
        f"**Revision:** [{commit[:12]}]({source_url}/commit/{commit})  ",
        f"**Documents:** {sum(len(v) for v in groups.values())}",
        "",
        "[Repository overview](./) · [Open source repository](" + source_url + ")",
        "",
        "This is the table of contents for the read-only Pages reader. Each document is rendered as a page; its footer identifies the exact GitHub source file and commit.",
        "",
    ]
    for group in sorted(groups,key=lambda value:(value!="Repository overview",value.casefold())):
        lines.extend([f"## {group}", ""])
        for path in sorted(groups[group],key=lambda value:value.casefold()):
            destination=file_map[path]
            relative=posixpath.relpath(destination,f"library/{slug}")
            label=PurePosixPath(path).name
            if label.casefold()=="readme.md":
                label=PurePosixPath(path).parent.name or source["title"]
            lines.append(f"- [{label}]({quote(relative,safe='/-._~()')})")
        lines.append("")
    safe_write(DEST/"library"/slug/"contents.md","\n".join(lines).encode("utf-8"))


def write_home_page():
    """Generate a short library-oriented homepage instead of exposing the raw README."""
    lines=[
        "# Sovereign Engineering Library",
        "",
        "A readable browser for the public engineering documentation.",
        "",
        "The original GitHub repositories remain the source of truth. This Pages site is the reading, search and navigation layer.",
        "",
        "## Browse the library",
        "",
        "| Section | Contents |",
        "|---|---|",
        "| [Directory Tree](directory-tree.md) | Browse the complete published directory and document hierarchy. |",
        "| [Engineering Library](library/) | Selected public engineering applications, research notes, and professional profile. |",
        "| [Architecture](architecture/) | CPS control loop, layer contracts, evidence, reliability and authority boundaries. |",
        "| [Projects](projects/) | ERICA OS, Smart Greenhouse, Edge Data Fabric, runtime and related engineering projects. |",
        "| [Case Studies](case-studies/) | Evidence-labeled engineering case studies and maturity boundaries. |",
        "| [Foundations](docs/) | Terminology, engineering methods, systems concepts and reference material. |",
        "| [SEP source overview](sep-overview.md) | Original repository README and platform positioning. |",
        "",
        "## Reading and navigation",
        "",
        "- Use the left **Chapters** column to switch between the main sections.",
        "- Use the middle **In this chapter** column to open a page or subsection.",
        "- Read the selected document in the wide right-hand column; source and commit links remain at the bottom of imported pages.",
        "- Use search to find a term across the published documents.",
        "- On smaller screens, open the collapsed Chapters and In this chapter panels above the document.",
        "",
        "## Publication boundary",
        "",
        "Only repositories verified as public are imported. Private repositories are not queried or copied. Pentest, offensive security research and bug-bounty material is excluded. Source documents retain their own maturity and verification statements.",
        "",
    ]
    safe_write(DEST/"index.md","\n".join(lines).encode("utf-8"))


def write_directory_tree():
    """Generate a collapsible tree of the documents actually staged for publication."""
    root = {"dirs": {}, "files": []}
    published_files = [
        path for path in DEST.rglob("*")
        if path.is_file()
        and path != DEST / "directory-tree.md"
        and path.suffix.casefold() in (".md", ".pdf")
    ]
    for path in sorted(published_files, key=lambda value: value.relative_to(DEST).as_posix().casefold()):
        relative = PurePosixPath(path.relative_to(DEST).as_posix())
        node = root
        for part in relative.parts[:-1]:
            node = node["dirs"].setdefault(part, {"dirs": {}, "files": []})
        node["files"].append(relative)

    def label_for(path):
        name = path.name
        if name.casefold() == "readme.md":
            return "README"
        if name.casefold() == "index.md":
            return "Overview"
        if name.casefold() == "contents.md":
            return "Contents"
        if path.suffix.casefold() == ".pdf":
            return f"{path.stem} (PDF)"
        return path.stem

    def render_node(node, level=0):
        output = []
        prefix = "    " * level
        for path in sorted(node["files"], key=lambda value: value.as_posix().casefold()):
            href = quote(path.as_posix(), safe="/-._~()")
            output.append(f"{prefix}- [{label_for(path)}]({href})")
        for name, child in sorted(node["dirs"].items(), key=lambda item: item[0].casefold()):
            safe_name = name.replace("\\", "\\\\").replace('"', '\\"')
            output.append(f'{prefix}??? abstract "{safe_name}/"')
            output.extend(render_node(child, level + 1))
        return output

    def count_directories(node):
        return len(node["dirs"]) + sum(count_directories(child) for child in node["dirs"].values())

    folder_count = count_directories(root)
    lines = [
        "# Directory Tree",
        "",
        "Browse the published documentation by its actual folder structure. Expand a directory to reveal its subdirectories and documents; select a file to open its rendered page.",
        "",
        f"**Published documents:** {len(published_files)}  ",
        f"**Directories:** {folder_count}",
        "",
        "This tree is generated from the staged publication set on every build. It includes only files that passed the public-source allowlist and exclusion rules. Private repositories and excluded security-research material are not present.",
        "",
    ]
    lines.extend(render_node(root))
    if not published_files:
        raise RuntimeError("Directory tree cannot be empty: no published Markdown or PDF files found.")
    safe_write(DEST / "directory-tree.md", "\n".join(lines).encode("utf-8"))
    print(f"Directory tree generated: {folder_count} directories, {len(published_files)} documents")

def import_source(snap):
    source,repo,commit=snap["source"],snap["repo"],snap["commit"]; slug=source["slug"]
    data_map=download(snap)
    all_files={x["path"] for x in snap["tree"] if x.get("type")=="blob"}
    all_dirs={x["path"] for x in snap["tree"] if x.get("type")=="tree"}
    file_map={x["path"]:site_path(slug,x["path"]) for x in snap["selected"]}
    if len(set(file_map.values()))!=len(file_map): raise RuntimeError(f"Path collision: {repo}")
    md_count=binary_count=0
    for item in snap["selected"]:
        path=item["path"]; dest=DEST/file_map[path]
        if PurePosixPath(path).suffix.casefold()==".md":
            try: text=data_map[path].decode("utf-8-sig")
            except UnicodeDecodeError as exc: raise RuntimeError(f"Non-UTF-8 Markdown: {repo}/{path}") from exc
            text=rewrite_links(text,repo,commit,path,file_map[path],file_map,all_files,all_dirs,snap["topic_re"])
            text+=(f"\n\n---\n\n**Source file:** [{repo}/{path}]({blob_url(repo,commit,path)})  \n"
                   f"**Source commit:** [{commit[:12]}](https://github.com/{repo}/commit/{commit})  \n"
                   "**Publication:** read-only rendering; the upstream repository remains authoritative.\n")
            safe_write(dest,text.encode("utf-8")); md_count+=1
        else:
            safe_write(dest,data_map[path]); binary_count+=1
    source_url=f"https://github.com/{repo}"
    if "README.md" not in data_map:
        lines=[f"# {source['title']}","",source.get("summary",""),"",
               f"**Source repository:** [{repo}]({source_url})  ",
               f"**Source revision:** [{commit[:12]}](https://github.com/{repo}/commit/{commit})  ",
               "**Publication:** read-only rendering of public source files.","",
               "[Open table of contents](contents.md)",""]
        if source.get("live_url"): lines += [f"**Live application:** [Open]({source['live_url']})",""]
        safe_write(DEST/"library"/slug/"index.md","\n".join(lines).encode())
    write_source_contents(snap,file_map)
    return {"repository":repo,"slug":slug,"title":source["title"],
            "category":source.get("category","Other"),"summary":source.get("summary",""),
            "commit":commit,"markdown":md_count,"binary":binary_count,"skipped":snap["skipped"],
            "source_url":source_url,"live_url":source.get("live_url")}

def write_external_source_manifest(snapshots):
    """Persist exact upstream commit and Git blob identities for every selected source file."""
    sources = []
    for snap in snapshots:
        source = snap["source"]
        sources.append({
            "repository": snap["repo"],
            "slug": source["slug"],
            "title": source["title"],
            "commit": snap["commit"],
            "commit_url": f"https://github.com/{snap['repo']}/commit/{snap['commit']}",
            "files": [
                {
                    "path": item["path"],
                    "site_path": site_path(source["slug"], item["path"]),
                    "blob_sha": item.get("sha"),
                    "size": item.get("size"),
                    "source_url": blob_url(snap["repo"], snap["commit"], item["path"]),
                }
                for item in snap["selected"]
            ],
        })
    payload = {"schema_version": "1.0", "sources": sources}
    safe_write(
        DEST / "_provenance" / "external-sources.json",
        json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8"),
    )

def write_library_index(results):
    categories={}
    for item in results:
        categories.setdefault(item["category"],[]).append(item)
    lines=[
        "# Engineering Library","",
        "Choose a source collection below. Each collection has a repository overview and a directory-grouped contents page; individual documents open as normal Pages pages.","",
        "**Source of truth:** GitHub. **Reader:** this Pages site. Every imported page carries its source file and immutable commit link.","",
        "**Publication boundary:** only repositories verified as public are imported. Private sources are not queried or copied. Pentest, offensive security research and bug-bounty materials are excluded.","",
        "## Collections","",
    ]
    for category,items in categories.items():
        lines.extend([f"### {category}",""])
        for item in items:
            lines.append(f"#### [{item['title']}](./{item['slug']}/)")
            lines.append(item["summary"])
            lines.append(f"[Browse contents](./{item['slug']}/contents.md) · [GitHub source]({item['source_url']}) · [commit {item['commit'][:12]}]({item['source_url']}/commit/{item['commit']})")
            if item.get("live_url"):
                lines.append(f"[Live application]({item['live_url']})")
            lines.append("")
    safe_write(DEST/"library"/"index.md","\n".join(lines).encode("utf-8"))

def sync_public_library():
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    snapshots=[snapshot(s,manifest) for s in manifest.get("sources",[])]
    for snap in snapshots: print(f"Verified public source {snap['repo']} @ {snap['commit'][:12]} ({len(snap['selected'])} files)")
    results=[import_source(snap) for snap in snapshots]
    for item in results: print(f"Imported {item['repository']}: {item['markdown']} Markdown, {item['binary']} binary, {item['skipped']} filtered/oversized")
    if not results: raise RuntimeError("No public sources registered.")
    write_external_source_manifest(snapshots)
    write_library_index(results)
    write_directory_tree()
    return results

def rewrite_internal_links():
    changed=0; root=DEST.resolve(); target_only=re.compile(r"(?<!!)(\]\()([^)]+)(\))")
    for doc in DEST.rglob("*.md"):
        original=doc.read_text(encoding="utf-8")
        def replace(m):
            nonlocal changed
            raw=m.group(2).strip(); target,sep,title=raw.partition(" "); path,anchor_sep,anchor=target.partition("#")
            if not path or path.startswith(("/","#")) or "://" in path or path.startswith(("mailto:","tel:","data:")): return m.group(0)
            candidate=(doc.parent/unquote(path)).resolve()
            if candidate == root/"README.md" and not candidate.is_file():
                candidate = root/"index.md"
            try: candidate.relative_to(root)
            except ValueError: return m.group(0)
            if candidate.is_dir():
                for name in ("index.md","README.md"):
                    index=candidate/name
                    if index.is_file(): candidate=index; break
            if not candidate.is_file(): return m.group(0)
            relative=posixpath.relpath(candidate.relative_to(root).as_posix(),doc.parent.resolve().relative_to(root).as_posix() or ".")
            if anchor_sep: relative+="#"+anchor
            if sep: relative+=" "+title
            if relative!=raw: changed+=1; return m.group(1)+relative+m.group(3)
            return m.group(0)
        updated=target_only.sub(replace,original)
        if updated!=original: doc.write_text(updated,encoding="utf-8")
    return changed

def main():
    missing=[d for d in LOCAL_DIRS if not (ROOT/d).is_dir()]
    if missing: raise RuntimeError(f"Missing documentation directories: {', '.join(missing)}")
    required_assets = ("brand.css", "book-layout.js")
    missing_assets = [name for name in required_assets if not (ROOT/"wiki-assets"/name).is_file()]
    if not (ROOT/"README.md").is_file() or missing_assets:
        raise RuntimeError(f"README.md or required reader assets are missing: {missing_assets}")
    root_markdown={p.name for p in ROOT.glob("*.md")}
    unexpected=sorted(root_markdown-{"README.md"})
    if unexpected:
        raise RuntimeError(f"Root Markdown files must be moved under their owning directories: {', '.join(unexpected)}")
    if DEST.exists(): shutil.rmtree(DEST)
    DEST.mkdir(parents=True)
    for name in LOCAL_DIRS:
        shutil.copytree(ROOT/name,DEST/name,ignore=shutil.ignore_patterns("__pycache__",".DS_Store"))
    shutil.copy2(ROOT/"README.md",DEST/"sep-overview.md")
    write_home_page()
    (DEST/"stylesheets").mkdir(parents=True,exist_ok=True)
    shutil.copy2(ROOT/"wiki-assets"/"brand.css",DEST/"stylesheets"/"brand.css")
    (DEST/"javascripts").mkdir(parents=True,exist_ok=True)
    shutil.copy2(ROOT/"wiki-assets"/"book-layout.js",DEST/"javascripts"/"book-layout.js")
    imported=sync_public_library(); rewrites=rewrite_internal_links()
    print(f"Wiki Markdown pages: {sum(1 for p in DEST.rglob('*.md') if p.is_file())}")
    print(f"Staged files: {sum(1 for p in DEST.rglob('*') if p.is_file())}")
    print(f"Imported external Markdown pages: {sum(x['markdown'] for x in imported)}")
    print(f"Local links normalized: {rewrites}")
    return 0

if __name__=="__main__":
    try: raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: wiki build failed: {exc}",file=sys.stderr)
        raise SystemExit(1)
