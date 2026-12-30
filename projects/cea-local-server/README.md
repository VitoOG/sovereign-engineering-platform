# CEA Local Server Runtime

Artifact Type: APPLIED CEA / CPS SERVER PROJECT
Parent Domain: [Golden Greens Crop](../golden-greens/README.md)
Maturity Status: MIXED — SOURCE CODE PRESENT; RUNTIME STATUS AND DOMAIN CONTRACTS REQUIRE RECONCILIATION
Public Repository Status: SANITIZED ARCHITECTURE AND EVIDENCE SUMMARY

## 1. System role

The CEA Local Server Runtime is a local-first server and knowledge-catalog prototype for controlled-environment and cyber-physical engineering work.

The inspected source contains a minimal asynchronous HTTP runtime, a local Unix-socket interface, read-only Markdown Library endpoints, a telemetry-frame parser, a Markdown source scanner, and a separate SQLite/FTS5 indexing engine.

This is a distinct application boundary. It is not the Smart Greenhouse controller, not the experimental event-driven runtime, and not the ERICA Library Go lineage. Similar names or mechanisms do not establish shared binaries, schemas, state, or deployment.

## 2. Source-inspected components

| Component | Source observation | Evidence status |
|---|---|---|
| Async HTTP runtime | Python asyncio stream server with loopback TCP and Unix-domain socket listeners | FILE-VERIFIED |
| Local health route | Read-only health response | FILE-VERIFIED; historical log records start/stop cycles |
| Static operator interface | Local static assets with restrictive response headers and path containment | FILE-VERIFIED |
| Library API | Read-only list, search and document-read routes | FILE-VERIFIED |
| Markdown source scanner | Frontmatter, headings, tags, wiki links, deterministic document ID and SHA-256 metadata | FILE-VERIFIED |
| Source-scope protection | Configured roots and exclusions; resolved-path containment; Markdown-only reads | FILE-VERIFIED |
| Telemetry parser | Fixed 24-field frame parser with null-sentinel and invalid-value handling | FILE-VERIFIED |
| SQLite Library index | Separate rebuildable index with metadata, content, links and optional FTS5 search | FILE-VERIFIED |
| Link resolution | Source-local path/name matching and unambiguous cross-source lookup | FILE-VERIFIED |
| Automated verification | Test source covers telemetry parsing, catalog rebuild, search, exclusions, links and backlinks | TEST SOURCE PRESENT; EXECUTION NOT ESTABLISHED |

## 3. Runtime/API boundary

The inspected server binds TCP to loopback and also creates a local Unix-domain socket.

The observed HTTP surface is GET-only:

| Route | Purpose |
|---|---|
| `/health` | Base health response |
| `/` | Base service response or local static entry |
| `/api/v1/library` | Enumerate visible Markdown document metadata |
| `/api/v1/library/search?q=...` | Lexical lookup over scanned document metadata |
| `/api/v1/library/document?source=...&path=...` | Read an allowed Markdown document |

The library read method checks the configured source identifier, resolves the requested path, rejects path escape, restricts reads to Markdown, and applies configured exclusions.

The inspected API has no write route. No external network bind, authenticated remote API, device-command route, or physical actuator route is established by the reviewed server code.

The server path does not show an authentication layer. Its current safety boundary is therefore local process/OS access, not an authenticated multi-user service contract. Do not expose it beyond its local boundary without a separate threat model and explicit authentication design.

## 4. Source catalog and search separation

Two related but separate code paths are present:

1. The server API imports the source scanner and performs a fresh scan for list/search requests.
2. A separate SQLite/FTS5 LibraryIndex can rebuild a local derived catalog, resolve wiki links, support backlinks, and fall back to a slower LIKE query when FTS5 is unavailable.

The reviewed HTTP server source does not instantiate or call the SQLite/FTS5 LibraryIndex. Therefore the existence of the indexing engine does not establish that the HTTP API is backed by it.

The original Markdown documents remain authoritative. The index is a rebuildable projection. Personal and excluded directory names, source roots, local filesystem paths and individual document contents are deliberately omitted from this public profile.

## 5. Telemetry boundary

The parser describes a fixed 24-field historical telemetry frame spanning environmental measurements, root-zone readings, gas-related values, and actuator/mode-related fields.

The parser source includes a null sentinel and handles invalid/non-finite values. Test files cover full frames, invalid values, missing fields, extra fields and null conversion.

This is a parser contract for a historical frame. It is not a validated current device protocol, a calibrated sensor specification, or evidence of live serial ingestion.

Canonical device identity, transport versioning, units, calibration provenance, timestamp semantics, stale-data handling, durable state, and hardware adapter contracts remain separate engineering gates.

## 6. Evidence and status reconciliation

The source documents disagree about maturity:

- The project overview and state record describe a minimal runtime and provisional Library API as implemented and historically locally health-checked.
- The architecture document still labels the runtime as not implemented and the architecture as pre-build.
- The checked-in runtime log contains start/stop messages but not a current process snapshot or a complete health-response capture.
- The reviewed test files establish test intent, not execution.

This public profile therefore uses the conservative classification:

**SOURCE CODE PRESENT / HISTORICAL LOCAL ACTIVATION REPORTED / CURRENT RUNTIME UNVERIFIED / CANONICAL DOMAIN CONTRACTS INCOMPLETE.**

No current listener, live service, production deployment, authenticated remote access, durable event store, hardware integration, commissioning or field outcome is claimed.

## 7. Reliability and safety requirements

Before any external exposure or hardware integration:

1. Reconcile project README, architecture, state, and topology documents into one versioned status record.
2. Define a versioned API contract and explicit error semantics.
3. Define authentication and per-principal read scope before remote exposure.
4. Bound request-line, header, response and document sizes.
5. Add explicit concurrency and timeout limits.
6. Define source-root permissions and revalidate symlink/path behavior.
7. Connect the SQLite index only through a defined API/service contract; retain rebuildability and atomic replacement.
8. Define the telemetry schema, units, calibration, sequence/time and stale-data policy.
9. Keep command intent, controller state and observed physical actuator state distinct.
10. Add durable persistence and recovery before assigning authority to state-changing events.
11. Verify with repeatable tests and, separately, a safe hardware bench before physical use.

The server remains an information and service layer. It does not replace deterministic local controllers or their independent safety interlocks.

## 8. Source provenance

The profile is based on a source-level review of the local server, telemetry parser, scanner, index engine, control script, architecture/state records and test sources at one pinned source revision.

Exact private source repository names, local host paths, source roots, personal folder names and file URLs are not published here.

Related references:

- [Smart Greenhouse Controller](../smart-greenhouse/README.md)
- [CEA / CPBS Reference Architecture](../../architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
- [Measurement and Dosing Contract](../../architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md)
- [Knowledge Provenance Architecture](../../architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
- [Source Integration Register](../../docs/SOURCE_INTEGRATION_REGISTER.md)
