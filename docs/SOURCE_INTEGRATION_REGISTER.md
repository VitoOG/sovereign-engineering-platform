# Source Integration Register

Artifact Type: CROSS-REPOSITORY SOURCE / PROVENANCE REGISTER

Review Date: 2026-12-30

Integration pass: CEA local server and Library code, ERICA runtime/node architecture, context-routing evidence, knowledge-canon lifecycle, and previously reviewed CEA, intelligence, security and engineering sources reconciled into SEP.

Maturity Status: INVENTORY / PARTIAL CONTENT REVIEW. This register records reviewed source snapshots and their intended integration into SEP. It is not a claim that every file in every repository has been read or that every private implementation was executed.

## 1. Integration policy

SEP integrates architecture, contracts, domain knowledge, engineering methods and evidence boundaries. It does not wholesale mirror the connected repositories.

Rules:
- Preserve each source repository as the authority for its own code and artifacts.
- Pin reviewed source revisions and, for key artifacts, blob SHA.
- Use stable Source IDs for private sources. The public register intentionally does not reveal private repository names or private file URLs.
- Distinguish content reviewed from README-only or metadata-only inventory.
- Distinguish static/source findings from executed tests and physical verification.
- Keep private implementation source, credentials, personal records and confidential security-research evidence outside public SEP.
- Do not merge project identities or source generations because filenames or labels match.
- Derived architecture is public and inspectable; the private source itself is not thereby public or independently reproducible.

## 2. Source catalogue

| Source ID | Source class | Reviewed baseline | Content review | SEP disposition |
|---|---|---|---|---|
| SRC-CEA-ARCH-001 | Private CEA/CPBS source archive | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | CEA corpus map, static reconstruction audit, refactoring map, EDF v0.1 architecture/sync/command/verification, Golden Greens pilot execution package v0.2 (G0–G5), SERVER-0001, CPS Control Center and Industrial Runtime status | Integrated as CEA/CPBS architecture, source-quality findings, Edge Data Fabric, pilot execution gates and evidence boundaries. No source code copied. |
| SRC-CEA-MET-001 | Private CEA measurement/dosing requirements | `59c23f2fe5a950a9d5afa91d96beb397a3dc6985` | CEA architecture v0.2, project baseline/decision register, firmware target architecture and verification/acceptance plan | Integrated as SW_Station profile, Measurement/Dosing Contract and CASE-012. Firmware not present in reviewed tree; dosing not enabled/verified. |
| SRC-CEA-SCADA-001 | Private CEA supervisory-control application source | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | React/TypeScript UI, NestJS REST/WebSocket service, multi-rate loops, state engine, sensor processing, in-memory device manager and command queue, simulator, scenario/audit modules and deployment scaffold | Integrated as a separate simulation-oriented CEA application profile. Static review identified unauthenticated REST/WebSocket handlers, wildcard WebSocket origin, no physical device adapter, no durable state integration, and no test/CI files in the reviewed project tree. No production or hardware claim adopted. |
| SRC-ASK-001 | Private computational and knowledge architecture research archive | `c34479f165d16f3a742fd9d8c199e427beb08cb9` | UCKA conceptual architecture and canonical model 0.1.0, semantic information model, typed context/project/decision schemas, structural schema validator, ASK system context and roadmap, Smart Library lineage, project boundaries and maturity status | Integrated as a dedicated UCKA public architecture profile plus a separate ASK research boundary. UCKA is a conceptual system-of-systems model; no unified runtime or semantic platform is claimed. The reviewed validator performs structural checks, not full JSON Schema instance validation. No ASK source implementation or runnable tests are present in the inspected remote baseline. |
| SRC-EEI-001 | Private engineering workflow CLI source | `c34479f165d16f3a742fd9d8c199e427beb08cb9` | CLI, task engine, workspace store, policy/provider adapters, requirements, security/authority, operations, verification, unit/CLI E2E tests and CI. Exact main revision CI run `52275846318` passed: 19 package tests and 3 inventory utility tests on Python 3.12 | Integrated as a separate task/plan/evidence/report CLI profile. The package is CI-verified but target installation, provider interoperability, backup/restore, identity/security acceptance and real-world engineering validation remain open. No execution adapter or physical control exists. |
| SRC-SEEDNN-001 | Private neural-model engineering archive | `6b23992e30ddfccf44fb9c438799e1636089d90d` | README, architecture/data/lifecycle contracts, Python contract/provenance/lifecycle package, unit tests, project configuration and CI. Exact main revision CI run `52262017182` passed: 22 tests on Python 3.11 and 22 on Python 3.12 | Integrated as implemented contract/provenance/lifecycle foundation plus separate neural-engine design. Training, neural numerical engine, inference service and registry remain unimplemented; SEP RFC remains PROPOSED / NOT RATIFIED. |
| SRC-KNOW-001 | Private engineering knowledge discovery application | `a9d953d3c075c15569b618e7d2f2a2d8ef27fd11` | README: repository discovery, commit-pinned snapshots, provenance UI and current limitations | Integrated into knowledge-plane boundary. Not a complete private vault, semantic graph or full-text corpus engine. |
| SRC-PROMPT-001 | Private AI operating-core/profile and engineering method library | `e7e8c1d1335fb459c61c0f120ce983fc39af4fde` | README, profile hierarchy, system modeling, measurement/instrumentation, evidence engineering, AI/ML, semantic knowledge, prompt/skill engineering, method engineering and documentation-quality drafts reviewed at source-file level | Integrated independently authored SEP references for six-view system modeling, procedure/evidence gates, measurement validity, context composition and role/skill/tool boundaries. Upstream materials remain PROPOSED / NOT RATIFIED; no runtime permission or policy authority is inferred. |
| SRC-METHOD-001 | Private systems/security research method handbook | `8c3c1f264088a5bbc0c53970652da2344a74da26` | Documentation Quality Standard, Evidence and Execution Ledger, Experimental Design and Statistical Validation, plus architecture map | Integrated general documentation-quality, evidence provenance, independent-oracle, control and experiment-design principles. Private target dossiers and operational research details excluded. |
| SRC-SEC-001 | Private security research archive | `4b7f7b3a78fb3c85323bbeb4bdce88aa9dabb090` | README and source navigation excerpts | Separate security-research lineage; no target or finding content imported. |
| SRC-SEC-002 | Private bounty research workbench | README blob `a874c72b77d65a49cbf5cffe77b0456439e476ae` | README and repository role | Separate private research workbench. Target, program, candidate, evidence and engagement details excluded. |
| SRC-SEC-GOV-001 | Private research governance records | `d07d2abaa93a7c982ba6085c8c44363c3404260e` | Source-of-Truth Charter (DRAFT), Canonical Record Model (DRAFT), State Transition and Review Policy | Integrated a generic, non-operational governance synthesis. Source documents are draft/review material, not ratified SEP policy. No target or candidate data imported. |
| SRC-WT-001 | Private off-chain application prototype | Reviewed main `45ddeea9bf3a30a3d6e2cb866f3b445cc24ed758`; tested predecessor `72088413835edc8cdb8c30a2210d45489fb3f314` | API, SQLAlchemy model, migration, API tests, product specification, decision register and CI workflow. CI run `49176647732` passed on the tested predecessor revision; exact main head has no recorded run. | Integrated as separate off-chain application profile and CASE-013. No payments, wallet or blockchain implementation claimed. |
| SRC-WORK-001 | Private paid technical-task workspace | README blob `e3d5c70c8d7399f84475446797fb6c4bff8e941c` | README: task funding, scope, eligibility and payment gates | Operational work queue only; not an engineering platform component. |
| SRC-BUS-001 | Private business and industry learning system | `0e7c56e9af62996f62e01179218b513a75529815` | README, knowledge architecture and business capability gap map; domains/industry/topics taxonomy, three candidate models and validation principles | Integrated as a generic engineering-commercialization and validation method. Private curriculum and founder planning content not copied; no model is marked selected or validated. |
| SRC-DIAG-001 | Private sensor-diagnostic firmware artifact | Main `72380ee192bd11326d24bae93283dd619411563b`; blob `62d05ae981add4cc7a01dd4a91a56a83d8050f46` | Arduino Nano Every diagnostic sketch v0.3; DHT, two DS18x20 buses, CCS811 I2C discovery, non-blocking timing and channel-status output | Integrated as a diagnostic-only reference. No compile, upload, calibration or hardware execution is claimed. |
| SRC-WEB-001 | Public multilingual engineering website | `4d4583e8ee241fd680574945b515fb3ddf48409d` | README: static multilingual site, SEO, service presentation and experimental WebGL route | External public presentation surface; no runtime dependency added to SEP. |
| SRC-SPATIAL-001 | Public CEA spatial configurator | `ad81004a91e2499b81a9c109e45f51a859a52f67` | Public application profile and bounded CI evidence | Linked application and CASE-011; implementation evidence remains scoped to browser/software checks. |
| SRC-RESEARCH-001 | Public neural/quantum research note | Blob `ce796fe91b39a91f9ce38cb08f82e38e4458cf7f` | Introductory AI/ML, QC, QML, PQC and mathematical reference note | Secondary research note; UCKA canonical model is the higher-level architecture source. |
| SRC-CV-001 | Public professional-profile repository | Repository metadata; root README not present at inspected path | Repository metadata and CV publication role only | Professional profile source; not an architecture source. |
| SRC-STUDY-001 | Private study and academic planning archive | `2a6128d6947cb0bb3a65482041e6a54357341813` | Targeted review of the principal study note; non-platform academic planning content | Reviewed but intentionally excluded from SEP architecture; no personal planning detail copied. |
| SRC-MIG-001 | Private runtime architecture and migration records | `5c1974f3eafb7394d4a00ed41b62f13d34c4aad7` | Targeted review of source discovery, AI architecture reconciliation, historical runtime/token audit, distributed local environment proposal, and mobile runtime proposal; all remain derived/partial and several target designs are unimplemented | Integrated only the generic ERICA runtime/node, context-routing, and benchmark architecture. No private source names, device identifiers, local paths, or vendor details are published |
| SRC-CEA-SRV-001 | Private CEA local server and knowledge catalog source | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | Async HTTP/Unix-socket server, read-only Library routes, Markdown scanner, SQLite/FTS5 index engine, telemetry parser, control script, status/architecture records and test sources | Integrated as CEA Local Server Runtime profile. Source code present; API/index wiring, current live state, durable persistence, canonical device contract and hardware integration remain unverified |
| SRC-ERICA-ARCH-001 | Private ERICA knowledge and mathematical architecture artefacts | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | Editable knowledge architecture canvas and source-bounded mathematical model map | Integrated as source/claim/canon/evidence promotion model and routing/objective caveats. Maps and equations are not implementation or experiment evidence |

The SEP repository itself is the destination and cross-project architecture authority; it is not counted as an external source.

## 3. Key reviewed source artifacts

### CEA / CPBS

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-CEA-ARCH-001 | CEA corpus map | `ffb3300c8a6e2f30b814a8e4c9e60e704907f888` |
| SRC-CEA-ARCH-001 | Static reconstruction audit, 2026-12-24 | `820d241b24a06d577655c8a07bc34e26c644e295` |
| SRC-CEA-ARCH-001 | Refactoring map, 2026-12-24 | `0150335bbdc1b73b7ef024541748504efa34363f` |
| SRC-CEA-ARCH-001 | Golden Greens pilot execution plan v0.2 | `c3cee42d26985b0376c8b3065a1cf1e63b53cd6e` |
| SRC-CEA-ARCH-001 | Golden Greens pilot system architecture v0.2 | `fc92650e0ccfa229634052c06a1c32b1f16c6019` |
| SRC-CEA-ARCH-001 | Golden Greens requirements and interface register v0.2 | `795a84c362fc1f9433b33a6b127cb9ffa1ab32e7` |
| SRC-CEA-ARCH-001 | Golden Greens preliminary failure and verification plan v0.2 | `c0382ee747164e358f977da2a75ab2f0ee014a2d` |
| SRC-CEA-ARCH-001 | EDF v0.1 concept/status | `508f7c7fa50808ce9a63015744476f7db79ad8a1` |
| SRC-CEA-ARCH-001 | EDF v0.1 reference architecture | `e8733dfac8948b9e80016a069aba3661be0f7d24` |
| SRC-CEA-ARCH-001 | EDF sync mechanics | `3a02daf9d37b865ef10a4dcf76535dbe9e771be6` |
| SRC-CEA-ARCH-001 | EDF command and safety model | `0b795373379071f20ea3e85ee67b6d52e43fa263` |
| SRC-CEA-ARCH-001 | EDF verification plan | `8535598c19124c3d622cbf70337359eb963a5632` |
| SRC-CEA-MET-001 | CEA system architecture baseline | `85f5806c7119c9cca41bf0ec384f5e7ce246567b` |
| SRC-CEA-MET-001 | Project baseline and decisions | `d44841737eaeb77a408cb6b71fadd6471357ecfc` |
| SRC-CEA-MET-001 | Firmware target architecture | `704ccd07f4a857cc6d21cf0e19b12a6bc7d1c98e` |
| SRC-CEA-MET-001 | Verification and acceptance plan | `8e6c365f57ce83e177ab78e9494d43c3a2536a97` |
| SRC-DIAG-001 | CEA Sensor Diagnostic Firmware v0.3 | `62d05ae981add4cc7a01dd4a91a56a83d8050f46` |

### CEA multi-loop SCADA prototype

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-CEA-SCADA-001 | Project README | `7d66e6b2cd4a02b093021224020b8945bd00c939` |
| SRC-CEA-SCADA-001 | Architecture | `287d05e821f6d8a615dd93d26590438df5125b24` |
| SRC-CEA-SCADA-001 | Implementation summary | `8d3d5749e71abbfe8fc9b25760e6dd87e64e4be8` |
| SRC-CEA-SCADA-001 | Backend package manifest | `d12374884eb0cc6f58341693abeeae44be2cd0ec` |
| SRC-CEA-SCADA-001 | Core types and state contracts | `1650c3a5a3603773da47189919fa9ee8f27a86e1` |
| SRC-CEA-SCADA-001 | Multi-rate loop controller | `6ac5d4d9dcbc164215703a16314653a46df3f050` |
| SRC-CEA-SCADA-001 | Supervisory system initialization | `a12c1dae3fed28b2f36c914b02aca3274bcd0316` |
| SRC-CEA-SCADA-001 | Device manager and command queue | `cd1c34ba03be5a308d2cd0a93ada1023250b1b7a` |
| SRC-CEA-SCADA-001 | Sensor processor | `6097613c280a239cfdf45d7eda4d934f9f2507c4` |
| SRC-CEA-SCADA-001 | State engine | `270889f5183a4e7b8508188ef50f9b0659c274d6` |
| SRC-CEA-SCADA-001 | Device simulator | `f7f700599fff8d131cd6000439442bfcf150e080` |
| SRC-CEA-SCADA-001 | REST controller | `96886d718dbf7aa75dbf86669502c072b6a262d8` |
| SRC-CEA-SCADA-001 | WebSocket gateway | `acc2c6823db775b5818dcb5f8aa99e9b03e6d935` |
| SRC-CEA-SCADA-001 | Scenario engine | `c67ff9f759d26b09fe316ff359b4a92bc24c5d6e` |
| SRC-CEA-SCADA-001 | Audit module | `d889c7dfd4195e4cbd2c97be2975d9be36411eb4` |
| SRC-CEA-SCADA-001 | Frontend application | `db52d1fe05db2732603a31c853d31b5428dee395` |
| SRC-CEA-SCADA-001 | Frontend visual system component | `cfc6efafb81a5437388ff75e119fc1531411ed49` |
| SRC-CEA-SCADA-001 | Container topology | `dcf52589d5e9dbec97b31844abea7ea50175b1c3` |
| SRC-CEA-SCADA-001 | Nginx configuration | `3c2b6c695c16cd7327359b80f4c92d4b03afeeeb` |
| SRC-CEA-SCADA-001 | Frontend package manifest | `751c259a232936ad87510bef31aab62156c597ca` |
| SRC-CEA-SCADA-001 | Environment example template | `964bd1319f15d7ed4808d617ae8caae676d318a3` |

### CEA local server and knowledge catalog

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-CEA-SRV-001 | Local server README / project status | `12dd5e2284a0bce918560c62420779088fe17c37` |
| SRC-CEA-SRV-001 | Local server architecture | `acec6a6d3c70400dcafc2deae623083589a9a465` |
| SRC-CEA-SRV-001 | Local server state record | `74b4ef9eeceee921e85c0a91fa41f8f3ca555b55` |
| SRC-CEA-SRV-001 | Local server topology | `5a3215cbd92ed41038b41eefdc77ef131b0409d4` |
| SRC-CEA-SRV-001 | Async HTTP server | `0a6b3bb5cbe1112f7eded91f38b2cdd66439189f` |
| SRC-CEA-SRV-001 | Telemetry parser | `670ced07ab1ade3a75b526e2754104cc157b9a65` |
| SRC-CEA-SRV-001 | Markdown source scanner | `21b1f2d5828f60c54d6d30444484c4ca73440c4b` |
| SRC-CEA-SRV-001 | SQLite / FTS5 Library index | `5d7ca785dd7b6d4828607ce8279d2d6886eda3a7` |
| SRC-CEA-SRV-001 | Local source reader | `faaee894ac4efabf8a07c6a2d35aa8b5ac19f760` |
| SRC-CEA-SRV-001 | Runtime control script | `751af33cfee380a5def73aacf813789f7d222158` |
| SRC-CEA-SRV-001 | Telemetry test source | `947d14d5c0e25bacb862ce75f89925ea9efdb205` |
| SRC-CEA-SRV-001 | Library index test source | `6485e3bef0514e1f4b815518f056f6f276035018` |

### ERICA runtime, knowledge and mathematical architecture

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-MIG-001 | Runtime and AI architecture reconciliation | `7d07054df76433372c28d8340f90d59de006d156` |
| SRC-MIG-001 | Historical runtime and token optimization audit | `f0a13820de013bbb6cd715713cbba658f9f5d511` |
| SRC-MIG-001 | Distributed local engineering environment proposal | `b98829b99abe21e7edaeea7775fb297dd63a66fa` |
| SRC-MIG-001 | Mobile runtime architecture proposal | `7a8f229687c6476f2013be8883f27b968900b194` |
| SRC-ERICA-ARCH-001 | Knowledge architecture canvas | `0e8fe91d79425378735e47e7a00c1854ccd0cea9` |
| SRC-ERICA-ARCH-001 | Mathematical model map | `515f559f4ee14adb0eea51974ed668733f1c4f6a` |


### UCKA / ASK conceptual architecture and semantic model

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-ASK-001 | UCKA Canonical Model 0.1.0 | `3c32067f243e8ba504ca2b88691846fd7b7b6747` |
| SRC-ASK-001 | Unified Computational Knowledge Architecture | `e1a66e41127c944173133206cac8ca6df3228a8c` |
| SRC-ASK-001 | ASK System Context | `b7481a97ccdf8d8d692ef31df0f7528249bf1dda` |
| SRC-ASK-001 | Information and Knowledge Model | `862173e88501b5b12bb04b636f243369f87b7b46` |
| SRC-ASK-001 | Smart Library Lineage | `202b1040daff9a99be5c9e484afe7f273c09c856` |
| SRC-ASK-001 | ASK Implementation Roadmap | `5cc8a0aae7e6227253ddd8998367fd5028eeb0ca` |
| SRC-ASK-001 | Project Boundaries and Non-Merger Rules | `9ae8c6c8b4e48eb891d860c7fb5822e247d87351` |
| SRC-ASK-001 | Project Status | `9474db557f765bc8082a49b7caa1f57e1f6df015` |
| SRC-ASK-001 | Context Record JSON Schema v1.0.0 | `881e6b7520186194b851332e220418ed8c1f7cf4` |
| SRC-ASK-001 | Project Record JSON Schema v1.0.0 | `a6655dc83eddbae49c4ed5d54a8f8b007485dca6` |
| SRC-ASK-001 | Decision Record JSON Schema v1.0.0 | `ae28a14773613b8f5ff0a1b1d62ab7f48d10cd09` |
| SRC-ASK-001 | Structural schema/context validator | `4a57fb207e98dfd0cd3f381ae388a76b9e895602` |
| SRC-ASK-001 | Decision Record Template | `40f62e2ac43029c9e6954d7943d5dd8157e801bb` |
| SEP | UCKA public architecture profile | `6e32a2cc0b68a845931a32cdb2109885a6c1b032` |

The conceptual sources describe separate domains and research tracks. Anchor, Beacon, Matrix Indexing, custom addressing and the recorded combinatorial expression remain open research items; no addressing protocol, mathematical interpretation or semantic-index implementation is claimed.


### Seed NN contract and lifecycle foundation

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-SEEDNN-001 | Project README | `aaca76d4b7871130c12c23664116f36da080c2cc` |
| SRC-SEEDNN-001 | Architecture contract | `fb517283c4e942d7874ec18cf7f9f47b2c2d89f1` |
| SRC-SEEDNN-001 | Dataset/model/evaluation contracts | `9f40a7b0dee3c12171964e160e15993391924515` |
| SRC-SEEDNN-001 | Model lifecycle contract | `a21a0a43debad9f2fc75a72ff144e4148d0e83b3` |
| SRC-SEEDNN-001 | Python manifest and validation contracts | `9a5b150cc7070e75f982ce08fad2e4b3b9ab4989` |
| SRC-SEEDNN-001 | Python lifecycle implementation | `f38b18eacd14d66c629f02ac628f19811e511dbf` |
| SRC-SEEDNN-001 | Python provenance helpers | `78d50bd071db0e0d4390fd5928088da8fd134547` |
| SRC-SEEDNN-001 | Contract tests | `31d616e815ae5192ddee7ac617f731bba0c083a0` |
| SRC-SEEDNN-001 | Lifecycle tests | `79af919763a5ba10ba03c5faf23ca7bf45160fa8` |
| SRC-SEEDNN-001 | Provenance tests | `923e50533d2c1f5aedf4cc5cee2aa7b185e9fce9` |
| SRC-SEEDNN-001 | CI workflow | `a81d1b7b5a1a5886c9fda597049f73e3f0ead9a2` |
| SRC-SEEDNN-001 | Integration RFC v1.0.0-DRAFT | `6473129639f8507f16fddc715fde9c2ec82b51b6` |
| SRC-SEEDNN-001 | Python package/build configuration | `217a085935e1a17976fdd204d4a501368f1daf17` |

### ERICAOS Engineering Intelligence CLI

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-EEI-001 | Project README | `53ce4497584069f375cf3e02ede389a54b8bbdb0` |
| SRC-EEI-001 | Architecture | `2c14427d0ede6b1192675fca943d4522579843ca` |
| SRC-EEI-001 | Functional requirements and traceability | `699853380d6ae93a24688cef705a3a409f93787a` |
| SRC-EEI-001 | Security and authority model | `f86d4da1702eb9e07bf960fd4006c204fd1c5369` |
| SRC-EEI-001 | Operations and recovery | `579d0a9d1b56d3bb2d81ebde2b3ef424563ec060` |
| SRC-EEI-001 | Verification plan | `79c3d21cba76c453aeb7ec123068f63f1f74d915` |
| SRC-EEI-001 | Task state model | `19dc4e5e25d57ad5e63a111d651f394a308e6c4c` |
| SRC-EEI-001 | Workflow engine | `503e74518edba124b3e30465b462af407240cd81` |
| SRC-EEI-001 | Workspace store and evidence registration | `29d56a965b036220e0486ab16c419b7d3e97e35b` |
| SRC-EEI-001 | Policy module | `52cdb73cf97415b8547c9a7b257e36ab3fa784e9` |
| SRC-EEI-001 | Provider adapter | `e793c8adeeb8c8ffac0f25077f5b643105f05808` |
| SRC-EEI-001 | CLI | `a7a414f32b93b7ae8b031dae929b5cfcf36dbbb6` |
| SRC-EEI-001 | Workflow tests | `2423f3f408cfc65f52b5795363fde581d98874d1` |
| SRC-EEI-001 | Policy tests | `69223360a5cea2e37ebc608bae6ef116bedb875b` |
| SRC-EEI-001 | Provider tests | `9842ad222c2abb1eab978117949780ce5139dd69` |
| SRC-EEI-001 | CLI end-to-end test | `ecc9f2137be1219f1d91726fdac6ea8a862ec74e` |
| SRC-EEI-001 | CI workflow | `b8c9df972ab8484d95b54394d5b514ef6d96fe3b` |
| SRC-EEI-001 | Python package/build configuration | `36f646592f63e5864f6d0daa1e43565076d3b53e` |
| SRC-EEI-001 | Makefile validation and operator targets | `6314bb5ef0c9b790fa83d00776fc52f77b3f94fb` |

### Computational / knowledge / model architecture

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-ASK-001 | UCKA Canonical Model 0.1.0 | `3c32067f243e8ba504ca2b88691846fd7b7b6747` |
| SRC-ASK-001 | ASK project status | `9474db557f765bc8082a49b7caa1f57e1f6df015` |
| SRC-ASK-001 | ASK repository boundaries | `c7fbccf81f03cb9d06edd99e33838f6b217ee361` |
| SRC-KNOW-001 | Engineering Knowledge Hub README | `3e3e52044640164e4262aecbbfcb2e00686cac84` |
| SRC-WT-001 | Product specification v0.1 | `b6f3e66a9b8f6eab7c15b8550d4d85b6f7e4ee99` |
| SRC-WT-001 | Technical baseline v0.1 | `cb263e01da4dfeb4bda49e7d5c63845a785af3fd` |
| SRC-WT-001 | Decision register | `06957233cd1c35032b9cd6edc973fa86c9adb3cb` |
| SRC-WT-001 | FastAPI route source | `c223b3f940bad09d86e4d3749205ec351edca5c6` |
| SRC-WT-001 | Wish / WishEvent models | `bed63ce70de42a4128c54caf30109301f23e3de4` |
| SRC-WT-001 | API test source | `897ed7795df5bf04274637f8cf090b857ee22e11` |
| SRC-WT-001 | Initial database migration | `8c3bd93e0ceeb91eb7a021be053fda4038611876` |
| SRC-BUS-001 | Knowledge architecture | `f657ed287775c6d66f27c841c79d6fbdcb2cb369` |
| SRC-BUS-001 | Business capability gap map | `ebd1aeedae18f0f29fc9ad4962f56e8040baff3a` |
| SRC-SEC-GOV-001 | Source-of-Truth Charter | `8f36aec60245012c888948ac81fcdc7137fb6579` |
| SRC-SEC-GOV-001 | Canonical Record Model | `983b4ec90af31562bbacb56772a1a8a1afcaee05` |
| SRC-SEC-GOV-001 | State Transition and Review Policy | `a4963f83ec857b51da11eba4f950b2914c9c6c5e` |
| SRC-PROMPT-001 | AI operating-core/profile README | `028061291ae86beee95260a96cc4b3832a5ff337` |
| SRC-METHOD-001 | Documentation Quality Standard | `9e0ee5cb05c913db02a030469e9e06b7cd0d3a48` |
| SRC-METHOD-001 | Evidence and Execution Ledger | `894c30b64d05fe6b658ad703b7b2cfef7c726d88` |
| SRC-METHOD-001 | Experimental Design and Statistical Validation | `8cad8d72170a923f6e54d8e7b5509bbca0e2cc7a` |
| SRC-METHOD-001 | Method Quality and Assurance Standard | `3ac4723d0728382b075002f0be9009e9a3752715` |


### Engineering method, system modeling and measurement profiles

| Source ID | Artifact | Blob SHA |
|---|---|---|
| SRC-PROMPT-001 | Profile hierarchy and context composition | `7e776fc6c9c0e530d1e2aedde52105d302a92bed` |
| SRC-PROMPT-001 | System modeling profile and six complementary views | `b24a4073824a5d538d68ffe19edfee5b1f8ec991` |
| SRC-PROMPT-001 | Measurement and instrumentation profile | `706a220c7c52af4a5f9da4eae59fe1a0a6df924a` |
| SRC-PROMPT-001 | Evidence engineering profile | `88ddd9bdb0dfbb94727d88934a0a96b9d7d4a132` |
| SRC-PROMPT-001 | Prompt and skill engineering standard | `f73d93deff504e9d1f3b33c1b400dbeb3d41189c` |
| SRC-PROMPT-001 | Method engineering standard | `762cbcc35521755bc18259033e11ca0a294b6e87` |
| SRC-PROMPT-001 | Documentation quality standard | `3c163f4ad290c36633a54c71613560af926dc1ca` |
| SRC-PROMPT-001 | AI/ML engineering profile | `290fa79fa2573f5fd2678fa21d40ce6b1e1efa4c` |
| SRC-PROMPT-001 | Semantic knowledge modeling profile | `c7686caea54512ff6a94d7dfc3fb19cfd047a4f9` |
| SEP | System Modeling and Method Engineering reference | `803137f791577259e7888288af0c0ef32edbcb3f` |
| SEP | Measurement and Instrumentation reference | `46fd97ee78419d18380bae5581e9c2126a4dd300` |
| SEP | Context Profile and Tool Contract | `60209af2bb47f81c6bae7cc9ae961d9ee58b8625` |

The originating profiles and standards are draft materials. SEP publishes independently authored engineering references and preserves the original authority boundary.


## 4. Integrated SEP artifacts

### CEA / CPBS and physical control
- [CEA / CPBS Reference Architecture](../architecture/cps/CEA_CPS_REFERENCE_ARCHITECTURE.md)
- [Measurement and Dosing Contract](../architecture/cps/MEASUREMENT_AND_DOSING_CONTRACT.md)
- [CEA Sensor Diagnostic Firmware Reference](../architecture/cps/CEA_SENSOR_DIAGNOSTIC_REFERENCE.md)
- [CASE-012 — CEA Measurement and Liquid-Dosing Baseline](../case-studies/CASE-012/README.md)
- [CEA Pilot Execution and Commissioning](engineering/CEA_PILOT_EXECUTION_AND_COMMISSIONING.md)
- [SW_Station profile](../projects/sw-station/README.md)

### Data, knowledge and intelligence
- [Edge Data Fabric Architecture](../architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md)
- [UCKA — Unified Computational Knowledge Architecture](../projects/unified-computational-knowledge-architecture/README.md)
- [Computational and Intelligence Architecture](../architecture/intelligence/COMPUTATIONAL_INTELLIGENCE_ARCHITECTURE.md)
- [Model Lifecycle and Inference Contract](../architecture/intelligence/MODEL_LIFECYCLE_AND_INFERENCE_CONTRACT.md)
- [Knowledge Provenance Architecture](../architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md)
- [Semantic Information Model](../architecture/knowledge/SEMANTIC_INFORMATION_MODEL.md)
- [ERICAOS Engineering Intelligence profile](../projects/ericaos-engineering-intelligence/README.md)
- [ERICA OS Runtime and Node Architecture](../architecture/intelligence/ERICA_RUNTIME_AND_NODE_ARCHITECTURE.md)
- [Context Routing and Runtime Benchmark](../architecture/intelligence/CONTEXT_ROUTING_AND_RUNTIME_BENCHMARK.md)
- [Knowledge Canon Promotion Model](../architecture/knowledge/KNOWLEDGE_CANON_PROMOTION_MODEL.md)
- [CEA Local Server Runtime](../projects/cea-local-server/README.md)
- [Algorithmic Seed Kernel profile](../projects/algorithmic-seed-kernel/README.md)
- [Seed NN profile](../projects/seed-neural-engine/README.md)
- [Engineering Knowledge Hub profile](../projects/engineering-knowledge-hub/README.md)

### Governance, methods and separate application profiles
- [Engineering Method and Evidence Gates](engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md)
- [System Modeling and Method Engineering](engineering/SYSTEM_MODELING_AND_METHOD_ENGINEERING.md)
- [Measurement and Instrumentation Reference](../architecture/cps/MEASUREMENT_AND_INSTRUMENTATION_REFERENCE.md)
- [Context Profile and Tool Contract](../architecture/intelligence/CONTEXT_PROFILE_AND_TOOL_CONTRACT.md)
- [Engineering Commercialization and Validation](engineering/ENGINEERING_COMMERCIALIZATION_AND_VALIDATION.md)
- [Document Metadata Contract](governance/DOCUMENT_METADATA_CONTRACT.md)
- [Security Research Governance](../architecture/security/SECURITY_RESEARCH_GOVERNANCE.md)
- [Wishtoken profile](../projects/wishtoken/README.md)
- [CASE-013 — Wishtoken Off-Chain Application](../case-studies/CASE-013/README.md)

## 5. Coverage and remaining work

This is a targeted content review, not a line-by-line audit of every file or historical branch in all repositories. Content integration is limited to the reviewed artifacts above.

Not yet performed:
- complete traversal of every directory/file and historical branch in all repositories;
- execution of external repository tests or builds;
- hardware-in-the-loop, commissioning or field trials;
- complete local source-tree inspection and generation reconciliation for ASK/ERICA OS;
- full execution of the CEA local server test suite and live runtime/API verification;
- full Smart Library/ERICA Library generation and schema reconciliation;
- verification of the currently running state of any external service;
- complete file-by-file and historical-branch review of all connected repositories;
- source-level review of repositories listed as README-only or still only partially assessed.

A source omitted from the integrated architecture is not assumed to be empty. It is either out of SEP's architecture scope or remains explicitly unassessed.
