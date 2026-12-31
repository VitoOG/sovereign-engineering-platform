# SOVEREIGN ENGINEERING PLATFORM

Cyber-Physical Systems · Sovereign Edge · Deterministic Control · Local AI · Engineering Evolution

Artifact Type: SPEC (consolidated map)
Maturity Status: DESIGN (this map itself; component maturities below are individually sourced)

> Engineering systems that operate in the real world.

This document consolidates the cross-subsystem technology and maturity picture. It does not redefine any canonical contract; it links to the authoritative document for each. Per [architecture/evidence/EVIDENCE_MODEL.md](evidence/EVIDENCE_MODEL.md), narrative descriptions of a runtime (however detailed) are not themselves Evidence. Every row below is labeled by its actual basis: **file-verified** (an artifact was inspected directly), **public-source / CI-backed** (an external public revision and workflow are linked), **design document** (a canonical specification exists in this repository), or **self-reported** (described in supplied text, not independently inspected).

Inventory is not architecture. Architecture is not implementation. Implementation is not operation. Operation is not verification. Verification requires evidence.

---

## OUTPUT A — Architecture Audit

| Layer | System | Technology | Function | Artifact | Maturity | Evidence | Verification |
|---|---|---|---|---|---|---|---|
| L0 Physical | Golden Greens Crop / CEA + aquaponics | Sensors (pH, TDS/EC, DHT, DS18B20, gas), pumps, lighting, dosing | Controlled-environment agriculture, biological process control | Private implementation artifacts; controller service and embedded firmware (source not published here) | IMPLEMENTED — PRIVATE (control/telemetry layer); CONCEPT/R&D (biological/agronomic outcome) | File-verified (control code and firmware); self-reported (agronomic outcome claims) | Control-system source inspected directly; no agronomic/yield measurement inspected or found; see [case-studies/CASE-005](../case-studies/CASE-005/README.md) |
| L0 Physical | Data-center waste-heat integration | Thermal exchange concept | Reuse of waste heat for CEA/aquaponics | Architecture text only | CONCEPT | Self-reported | Not independently verified |
| L1 Embedded | ATmega4809 firmware (`IntegratedController.ino`) | C/C++, ADC, PWM, UART, non-blocking `millis()` scheduling | Sensor acquisition, pH/EC/VPD calculation, actuator control | Private codebase, source opened and read directly | IMPLEMENTED — PRIVATE | File-verified | Firmware source inspected directly (pH calibration table, Nernst compensation, VPD formula present); not verified: on-hardware behavior, calibration accuracy; see [case-studies/CASE-003](../case-studies/CASE-003/README.md) |
| L2 Edge | Raspberry Pi 4, Debian, systemd | Edge supervision | Service restart/recovery, local orchestration | Private systemd unit artifacts (exact local paths omitted) | IMPLEMENTED (unit files exist) | File-verified | Verified: unit files inspected; **not verified**: unit is installed/enabled/running on any host |
| L2 Edge | Arduino bridge | Python, Flask, Flask-SocketIO, pyserial | Serial telemetry bridge, reconnect logic | Private Arduino bridge source (not published in SEP) | IMPLEMENTED | File-verified | Verified: source inspected; **not verified**: deployed/running against real hardware |
| L2 Edge | CoreAgent | Python, asyncio | Agent runtime, model routing, memory, project ingestion | Private CoreAgent source (not published in SEP) | IMPLEMENTED — PRIVATE; tests exist and have been run | File-verified, test-verified | Source + `.pytest_cache/` + a persisted log (`5 passed, 8 warnings`) inspected directly; **not verified**: production deployment, measured performance |
| L2 Edge | Industrial Event Runtime Simulator (FSM slice) | Python, typed FSM | Transition guards, history, metrics | Private implementation workspace; project-level status remains Initial Scaffold | IMPLEMENTED — PRIVATE (FSM slice only) | Test-verified (FSM only) | A persisted pytest log recorded `8 passed` for `tests/test_fsm.py`; the surrounding event-sourcing/observability/simulator layers are explicitly not implemented per the project's own README |
| L3 Network | Sovereign mesh (WireGuard/Headscale/Tailscale) | Overlay networking | Private connectivity, segmentation | `headscale`/`tailscale`/`tailscaled` binaries confirmed present in a private Termux/Debian environment; `tailscaled.service` listed `enabled` on a separate Raspberry Pi host | DESIGN / CONCEPT (no mesh config or topology found) | Self-reported (raw transcript) for binaries; file-verified for the Raspberry Pi unit-state listing | Explicit checks found no running mesh process and no listening socket in the Termux/Debian environment; "enabled" on the Raspberry Pi does not establish it was running; see [case-studies/CASE-004](../case-studies/CASE-004/README.md) |
| L4 Data/Knowledge | Obsidian knowledge base, anchors, RAG ingestion | Markdown + embeddings | Engineering knowledge retention | Private documentation and knowledge-ingestion components (not published in SEP) | DESIGN (structure), IMPLEMENTED (ingestion code) | File-verified (code only) | Verified: ingestion/embedding source files exist; **not verified**: populated knowledge base content, retrieval quality |
| L5 Intelligence | Local inference (llama.cpp/llama-server, Qwen2.5-0.5B GGUF) | ARM NEON, GGUF | Local reasoning/recommendation | Model file + systemd unit | IMPLEMENTED | File-verified | Verified: model file and unit file present; **not verified**: throughput/latency figures, that the service is currently running |
| L5 Intelligence | AI authority boundary (recommendation -> validation -> deterministic control) | Policy gate | Prevents uncontrolled AI actuation | [architecture/security/AI_AUTHORITY_CONTRACT.md](security/AI_AUTHORITY_CONTRACT.md) | DESIGN | Design document | No enforcement code found in either the public repository or the inspected private-environment files |
| L6 Evolution | Engineering Evolution Loop | Observe->Knowledge->RAG->AI->Analysis->Change->Validation->Deploy | Continuous validated improvement | [architecture/evolution/README.md](evolution/README.md) | DESIGN | Design document | Not implemented in either environment |
| Cross-cutting — Applied design/configuration | Golden Greens Spatial Product System | JavaScript, WebGL, catalog data, procedural scene generation, preliminary calculation kernel, JSON/CSV/OBJ export | Browser-based parametric CEA product configuration and conceptual spatial visualization | Separate public application; reviewed source revision [ad81004](https://github.com/VitoOG/golden-greens-spatial-system/commit/ad81004a91e2499b81a9c109e45f51a859a52f67) | IMPLEMENTATION (application); EXPERIMENT (bounded automated checks) | Public source plus successful CI run [45381051231](https://github.com/VitoOG/golden-greens-spatial-system/actions/runs/45381051231) | CI checks cover catalog, calculation/scene generation, Spanish localization, and Pages entry points; browser E2E, FreeCAD runtime, physical design validity, and fabrication readiness are not verified |
| Cross-cutting | Portable ARM64 Engineering Node (Termux + PRoot Debian 13) | Toolchains: clang/LLVM, radare2, nmap/tshark, nuclei/ffuf, Go, Rust, Python, solc/slither | Portable development/security/diagnostics environment | See [projects/arm64-workstation/README.md](../projects/arm64-workstation/README.md) | IMPLEMENTED — PRIVATE (device exists); component maturity mixed | File-verified (two real audit report files, including an actually-executed Nmap scan); self-reported (raw transcript) for the fuller package inventory | A real localhost Nmap scan and ADB invocation were file-verified; explicit `ps`/`ss` checks in the raw transcript confirm nginx, sshd, headscale, tailscaled, named, and suricata were installed but **not running** at capture time |
| Cross-cutting | Web3 & Distributed-Protocol Security Research | Protocol source review; authorization/signature context; asset accounting; lifecycle invariants; execution evidence; bounded local/synthetic validation | Evidence-led protocol security research | Private workstreams; sanitized aggregate in [SECURITY_RESEARCH_PORTFOLIO.md](../docs/SECURITY_RESEARCH_PORTFOLIO.md) | PRIVATE PRACTICE — MIXED MATURITY | Private reviews and validation records are not independently reproducible from SEP | 2026-12-09 snapshot: 36 candidate records across 13 anonymized groupings; not 36 confirmed vulnerabilities or completed assessments |
| Cross-cutting | Cybersecurity Engineering Assurance | Application/API, identity, cloud/network, Linux/container, supply-chain, mobile/firmware/OT/CPS, reverse engineering/DFIR, AI/agent systems | Scoped security assurance, threat modelling and evidence-led validation | [Security Engineering](../projects/security-engineering/README.md) and sanitized [research portfolio](../docs/SECURITY_RESEARCH_PORTFOLIO.md) | DESIGN / PRIVATE PRACTICE — MIXED MATURITY | Public architecture and practice taxonomy; private execution maturity varies by workstream | Coverage taxonomy is not proof that every domain or technique has been executed; no target-specific findings are published |
| Cross-cutting | Security/network observability | Suricata, Zeek, Wazuh, nmap, tcpdump | Network defense, diagnostics | Referenced only | CONCEPT / tooling roadmap | Self-reported | Not independently verified |

The separate Spatial Product System is included as a public application example; it is not an integrated SEP component or a control-authority subsystem. Other contradictions and evidence qualifications remain governed by [COMPETENCY_EVIDENCE_MATRIX.md](../docs/evidence/COMPETENCY_EVIDENCE_MATRIX.md). The recurring risk pattern is narrative text (chat-pasted "canon" documents) asserting IMPLEMENTED/VERIFIED status for items with no inspectable artifact; this audit only upgrades a row when a real file was opened and read by this assistant.

---

## OUTPUT B — Master Map (Design)

```mermaid
flowchart TB
    subgraph L6[L6 - ENGINEERING EVOLUTION - DESIGN]
        EVO[Observe -> Knowledge -> RAG -> Local AI -> Analysis -> Change -> Validation -> Deploy]
    end

    subgraph L5[L5 - INTELLIGENCE]
        AI[Local AI: llama-server + Qwen2.5-0.5B\nIMPLEMENTED - file-verified]
        AUTH[AI Authority Boundary\nDESIGN - unenforced]
        AGENT[CoreAgent runtime\nIMPLEMENTED - file-verified, tests run]
    end

    subgraph L4[L4 - DATA / KNOWLEDGE]
        KB[Obsidian / Anchors / Docs\nDESIGN structure]
        RAG[Embeddings / Ingestion code\nIMPLEMENTED - file-verified]
    end

    subgraph L3[L3 - NETWORK]
        MESH[Sovereign Mesh: WireGuard/Headscale/Tailscale\nDESIGN / CONCEPT - self-reported, not verified]
    end

    subgraph L2[L2 - EDGE]
        PI[Raspberry Pi 4 / systemd units\nIMPLEMENTED - file-verified unit files]
        BRIDGE[Arduino bridge - Flask/SocketIO/pyserial\nIMPLEMENTED - file-verified]
    end

    subgraph L1[L1 - EMBEDDED / DETERMINISTIC CONTROL]
        MCU[ATmega4809 firmware\nIMPLEMENTED - PRIVATE / FILE-VERIFIED]
    end

    subgraph L0[L0 - PHYSICAL]
        CEA[CEA biological / agronomic outcomes\nHYPOTHESIS - unmeasured]
    end

    subgraph ARM64[PORTABLE ARM64 ENGINEERING NODE - cross-cutting]
        TERMUX[Termux ARM64 userspace]
        DEBIAN[Nested Debian 13 via PRoot]
        DEVTOOL[Dev: clang/LLVM, Python, Rust, Go]
        NETTOOL[Network diagnostics: nmap, tshark, mtr]
        SECTOOL[Security: nuclei, ffuf, slither]
    end

    CEA -.->|physical integration / HIL unverified| MCU
    MCU -.->|serial integration not runtime-verified| BRIDGE
    PI -.->|bridge host / service runtime unverified| BRIDGE
    PI --> MESH
    PI --> AI
    AI --> AUTH
    AUTH -.->|target path; enforcement not implemented| MCU
    PI --> KB --> RAG --> AGENT --> EVO
    EVO -.->|policy-gated, not implemented| AUTH

    TERMUX --> DEBIAN
    DEBIAN --> DEVTOOL
    DEBIAN --> NETTOOL
    DEBIAN --> SECTOOL
    ARM64 -.->|manual, not automated| PI
    ARM64 -.->|manual, not automated| MESH
```

Legend (visual semantics used above):

- Solid arrow (`-->`): control or direct dependency relationship, as designed.
- Dashed arrow (`-.->`): unimplemented, manual, or unenforced relationship — explicitly not automated.
- `[IMPLEMENTED - file-verified]`: this assistant opened and read the actual artifact.
- `[DESIGN]`: a specification exists; no working implementation was found.
- `[CONCEPT / self-reported]`: described only in narrative text; no artifact was inspected.

Maturity boundary: file-verified private firmware and controller code do not establish end-to-end serial integration, hardware-in-the-loop behavior, commissioning, or biological/agronomic performance. Those remain unverified or unmeasured in [CASE-003](../case-studies/CASE-003/README.md) and [CASE-005](../case-studies/CASE-005/README.md).

## AI Authority Boundary (referenced, not redefined)

Canonical definition: [architecture/security/AI_AUTHORITY_CONTRACT.md](security/AI_AUTHORITY_CONTRACT.md). No uncontrolled LLM -> GPIO/relay/dosing/pump path is permitted in the design; no enforcement code for this boundary was found in the private engineering environment during this audit, so the boundary remains DESIGN-only in practice, not merely in the public repository.

## Sovereignty Boundary

LOCAL SYSTEM operation does not require cloud/public-internet availability, per architectural intent in [architecture/network/README.md](network/README.md). No deployed sovereign-mesh configuration was found to independently confirm this is operative today.

## Evidence Boundary

CLAIM -> IMPLEMENTATION -> TEST -> MEASUREMENT -> EVIDENCE -> VERIFICATION, per [architecture/evidence/EVIDENCE_MODEL.md](evidence/EVIDENCE_MODEL.md). The public Spatial Product System reaches IMPLEMENTATION for its bounded browser application and EXPERIMENT for its cited automated software checks. That evidence belongs to a separate public application, not to an integrated SEP runtime or physical CEA system. No physical performance, manufacturing, commissioning, or agronomic outcome is MEASURED or VERIFIED here.

## Handling of Imported Narrative Content

Per repository practice already established for related projects: chat-pasted or document-pasted descriptions of system state (however detailed, confident, or internally structured) are evidence-of-a-claim, not Evidence-of-a-fact. They are classified, and only file-verified or independently reproducible content is promoted to IMPLEMENTED/MEASURED/VERIFIED status in this repository. This rule applies retroactively to this map and prospectively to any future reconciliation pass.
