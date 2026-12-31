# Projects Map

This directory contains canonical public profiles for independently scoped engineering projects, bounded subsystem lineages, applied R&D domains, research directions and selected adjacent application prototypes.

## Applied R&D and engineering applications

- [Golden Greens Crop — CEA / AgTech R&D](golden-greens/README.md) — applied CEA domain.
  - [Smart Greenhouse Controller](smart-greenhouse/README.md) — controller/backend child application.
  - [Deterministic Cyber-Physical Controller](deterministic-controller/README.md) — shared embedded/control capability.
  - [SW_Station](sw-station/README.md): bounded pH/EC measurement and liquid-dosing subsystem. <span class="sep-status sep-status--review">Source review: firmware not present</span>
  - [CEA Local Server Runtime](cea-local-server/README.md): local asynchronous server, Markdown catalog and telemetry-parser prototype. <span class="sep-status sep-status--unverified">Current runtime: unverified</span>
  - [CEA Multi-Loop SCADA](cea-multi-loop-scada/README.md): separate NestJS/React supervisory-control prototype with a simulated device path. <span class="sep-status sep-status--open">Security / hardware acceptance: open</span>
  - [Golden Greens Spatial Product System](golden-greens-spatial-system/README.md): separate public browser configurator. <span class="sep-status sep-status--boundary">Separate from control runtime and CAD/CAE release</span>
- [CAR-TWIN — Digital Twin Capture](car-twin/README.md) — capture, motion, camera, dataset and reconstruction application.
- [Industrial Runtime](industrial-runtime/README.md) — isolated event-driven runtime / simulation research.

## ERICA OS platform and subsystem lineage

- [ERICA OS](ericaos/README.md) — flagship local-first engineering runtime and orchestration environment.
  - [ERICA Library](erica-library/README.md) — knowledge, extraction, provenance and evidence subsystem lineage.
  - [ERICA Swarm](erica-swarm/README.md) — historical advisory/orchestration candidate; no separate task authority assumed.
  - [ERICA Model Routing](ai-model-routing/README.md) — task-to-model routing and specialist runtime boundary.
  - [Knowledge Graph Navigator](knowledge-graph-navigator/README.md) — historical knowledge-navigation candidate.
  - [Engineering Knowledge Hub](engineering-knowledge-hub/README.md) — repository discovery and provenance UI; not the canonical Library store.
- [Observatory](observatory/README.md) — observability architecture profile; no implementation claim.
- [Sovereign Mesh](sovereign-mesh/README.md) — private-network architecture and tooling inventory.
- [Portable ARM64 Engineering Workstation](arm64-workstation/README.md) — private device/tooling profile.
- [Alpine Edge Node](alpine-edge-node/README.md) — Raspberry Pi / Alpine private infrastructure node.

## Engineering workflow tooling

- [ERICAOS Engineering Intelligence](ericaos-engineering-intelligence/README.md) — implemented local task, plan, approval, evidence and reporting CLI; CI-verified reference runtime, not an execution agent or production ERICA OS core.

## Computational research and model engineering

- [Unified Computational Knowledge Architecture (UCKA)](unified-computational-knowledge-architecture/README.md): umbrella system-of-systems model for information, knowledge, mathematical computation, deterministic and learned methods, runtime and CPS. <span class="sep-status">Conceptual model</span>
- [Algorithmic Seed Kernel](algorithmic-seed-kernel/README.md): research into a minimal deterministic computational substrate. <span class="sep-status sep-status--review">Runnable source not present in reviewed remote baseline</span>
- [Seed NN](seed-neural-engine/README.md): dataset/model/evaluation contracts, provenance helpers and lifecycle foundation with CI-verified checks. <span class="sep-status sep-status--open">Neural engine and training backend not implemented; integration RFC unratified</span>

## Adjacent application prototypes

- [Wishtoken](wishtoken/README.md) — separately scoped off-chain application prototype. It is not an ERICA OS, SEP or blockchain subsystem.

## Cross-cutting engineering and research

- [Security Engineering](security-engineering/README.md) — DevSecOps, IT/OT assurance, threat modelling, scoped research governance and evidence practice.
- [Offline Knowledge Archive](offline-knowledge-archive/README.md) — digital preservation and disconnected knowledge access.
- [Experimental Game and Agent Engineering](experimental-agent-lab/README.md) — research direction for bounded agent simulation and evaluation.
- [SEP Edge Data Fabric](edge-data-fabric/README.md) — data-plane architecture; separate from mesh identity, observability and knowledge storage.

## Inventory and admission register

The [Imported Project Candidate Register](../docs/PROJECT_CANDIDATE_REGISTER.md) preserves the historical 2026-11-13 candidate inventory and its provisional dispositions. The [Source Integration Register](../docs/SOURCE_INTEGRATION_REGISTER.md) records the later source reviews that informed the architecture documents and project profiles in this repository.

The registers preserve source lineage and prevent duplicate project/platform creation. A profile or source inventory does not imply active development, implementation maturity or verification.
