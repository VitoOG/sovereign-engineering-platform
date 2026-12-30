# Source Integration Register

Artifact Type: CROSS-REPOSITORY SOURCE / PROVENANCE REGISTER

Maturity Status: INVENTORY / PARTIAL CONTENT REVIEW. This register records reviewed repository snapshots and their intended integration into SEP. It is not a claim that every file in every repository has been read or that every private implementation was executed.

## 1. Integration policy

SEP integrates architecture, contracts, domain knowledge, engineering methods and evidence boundaries. It does not wholesale mirror the connected repositories.

Rules:
- Preserve each repository as the source of truth for its own code and artifacts.
- Pin source commit and, for key reviewed documents, blob SHA.
- Distinguish content reviewed from README-only or metadata-only inventory.
- Distinguish source-level/static findings from tests actually executed and physical validation.
- Keep private implementation source, credentials, personal records and confidential security-research evidence outside public SEP.
- Do not merge project identities or source generations because filenames or labels match.
- A private source can inform a public derived architecture only after review; the derivative remains explicitly non-publicly reproducible.

## 2. Reviewed source families

| Repository | Reviewed baseline | Content reviewed in this integration | SEP disposition |
|---|---|---|---|
| `vitoldsvisvaldis-bit/formulas` (private) | `183a6d83bec4b87bc7d3a2fa0fe74da4f77028bc` | CEA corpus map, static reconstruction audit, refactoring map, EDF v0.1 architecture/sync/command/verification documents, SERVER-0001 and prototype architecture, CPS Control Center architecture, Industrial Runtime status | Integrated as CEA/CPBS reference architecture, measurement/dosing requirements, EDF architecture and evidence findings. No source code copied. |
| `vitoldsvisvaldis-bit/SW_Station` (private) | `59c23f2fe5a950a9d5afa91d96beb397a3dc6985` | CEA architecture v0.2, project baseline/decision register, firmware target architecture, verification and acceptance plan | Integrated as a bounded measurement/dosing subsystem and project profile. Firmware not present in the reviewed tree; auto-dosing remains unimplemented/unverified. |
| `VitoOG/AIKERNEL` (private) | `c34479f165d16f3a742fd9d8c199e427beb08cb9` | ASK README, project status, repository architecture, ASK context, semantic information model, UCKA canonical model 0.1.0 | Integrated as a UCKA/ASK architecture boundary. ASK source and runnable tests are absent from this remote tree at the reviewed baseline. |
| `VitoGoldenGreens/000_ML_DL_AI_ERICAOS_SEED_NN` (private) | `6b23992e30ddfccf44fb9c438799e1636089d90d` | README and SEP integration RFC v1.0.0-DRAFT | Integrated as proposed model lifecycle/inference contracts. RFC is not implemented or ratified; no neural engine is claimed. |
| `vitoldsvisvaldis-bit/engineering-knowledge-hub` (private) | `a9d953d3c075c15569b618e7d2f2a2d8ef27fd11` | README: repository discovery, commit-pinned snapshots, provenance UI and explicit current limits | Integrated into knowledge-plane boundary. Not a complete private vault, semantic graph or full-text corpus engine. |
| `VitoGoldenGreens/PROMPTS` (private) | `e7e8c1d1335fb459c61c0f120ce983fc39af4fde` | README: proposed operating core, profile hierarchy, method/evidence/semantic/measurement standards | General method/evidence principles synthesized. Drafts are not promoted to canon and do not confer runtime authority. |
| `vitoldsvisvaldis-bit/recon-refactoring` (private) | `8c3c1f264088a5bbc0c53970652da2344a74da26` | README, architecture map, method-quality/assurance standard | General method contract, independent state axes and evidence dimensions synthesized. Security targets, candidate records and operational research details excluded. |
| `vitoldsvisvaldis-bit/recon` (private) | `4b7f7b3a78fb3c85323bbeb4bdce88aa9dabb090` | README and source navigation excerpts | Separate security-research lineage; no target or finding content imported. |
| `vitoldsvisvaldis-bit/BB` (private) | Current README snapshot; blob `a874c72b77d65a49cbf5cffe77b0456439e476ae` | Bounty Research Workbench role, scope-first evidence workflow and status boundaries | Boundary only. All target, program, candidate, evidence and engagement details excluded. |
| `vitoldsvisvaldis-bit/WT` (private) | Current README snapshot; blob `0f735b2dd15095e3cf60db580b396aab3a937e93` | Wishtoken prototype status, architecture summary and reported CI import failure | Separate consumer application, not a SEP subsystem. No product implementation copied. |
| `vitoldsvisvaldis-bit/work` (private) | Current README snapshot; blob `e3d5c70c8d7399f84475446797fb6c4bff8e941c` | Paid technical task workflow and funding/scope gates | Operational work queue only; not an engineering platform component. |
| `vitoldsvisvaldis-bit/busines-` (private) | Current README snapshot; blob `3166c9bb2f4e2f1bcee7db7d96d20f5a58c204ec` | Business learning system, three candidate models and validation principles | Commercial context only. No model is marked selected or validated. |
| `vitoldsvisvaldis-bit/docs` (private) | Reviewed file blob `62d05ae981add4cc7a01dd4a91a56a83d8050f46` | Arduino Nano Every diagnostic sketch v0.3 | Diagnostic reference only; not merged into production firmware and no hardware execution is claimed. |
| `VitoOG/Landingpage` (public) | `4d4583e8ee241fd680574945b515fb3ddf48409d` | README: multilingual static site, SEO, service presentation and experimental WebGL route | External public presentation surface; no runtime dependency added to SEP. |
| `VitoOG/golden-greens-spatial-system` (public) | `ad81004a91e2499b81a9c109e45f51a859a52f67` | Public application profile and bounded CI evidence previously reviewed | Linked application and CASE-011; implementation evidence remains scoped to browser/software checks. |
| `VitoOG/-` (public) | Research note blob `ce796fe91b39a91f9ce38cb08f82e38e4458cf7f` | Neural/quantum discipline map and introductory formula references | Secondary research note; UCKA canonical model is the higher-level architecture source. |
| `VitoOG/CV` (public) | Public repository listed; root README not present at inspected path | Repository metadata and CV publication role | Professional profile source only; not a systems architecture source. |
| `vitoldsvisvaldis-bit/study` (private) | Root README not found during targeted retrieval | No substantive content review completed | UNASSESSED; not integrated. |
| `vitoldsvisvaldis-bit/MIGRATION-PC-TO-PI` (private) | Root README and guessed MIGRATION_INDEX path not found | Prior migration context exists in conversation memory, but no current canonical file was retrieved in this pass | UNASSESSED in this source pass; do not infer current repository content. |

## 3. Key reviewed source artifacts

### CEA / CPBS

- formulas `CEA/README.md`: `ffb3300c8a6e2f30b814a8e4c9e60e704907f888`
- formulas `CEA/RECONSTRUCTION_AUDIT_2026-12-24.md`: `820d241b24a06d577655c8a07bc34e26c644e295`
- formulas `CEA/REFACTORING_MAP_2026-12-24.md`: `0150335bbdc1b73b7ef024541748504efa34363f`
- formulas EDF `00_CONCEPT_AND_STATUS.md`: `508f7c7fa50808ce9a63015744476f7db79ad8a1`
- formulas EDF `01_REFERENCE_ARCHITECTURE.md`: `e8733dfac8948b9e80016a069aba3661be0f7d24`
- formulas EDF `03_SYNC_MECHANICS.md`: `3a02daf9d37b865ef10a4dcf76535dbe9e771be6`
- formulas EDF `05_COMMAND_AND_SAFETY.md`: `0b795373379071f20ea3e85ee67b6d52e43fa263`
- formulas EDF `09_VERIFICATION_PLAN.md`: `8535598c19124c3d622cbf70337359eb963a5632`
- SW_Station architecture: `85f5806c7119c9cca41bf0ec384f5e7ce246567b`
- SW_Station decision baseline: `d44841737eaeb77a408cb6b71fadd6471357ecfc`
- SW_Station firmware target spec: `704ccd07f4a857cc6d21cf0e19b12a6bc7d1c98e`
- SW_Station test plan: `8e6c365f57ce83e177ab78e9494d43c3a2536a97`

### Computational / knowledge / model architecture

- AIKERNEL UCKA Canonical Model 0.1.0: `3c32067f243e8ba504ca2b88691846fd7b7b6747`
- AIKERNEL project status: `9474db557f765bc8082a49b7caa1f57e1f6df015`
- Engineering Knowledge Hub README: `3e3e52044640164e4262aecbbfcb2e00686cac84`
- Seed NN RFC v1.0.0-DRAFT: pinned to main `6b23992e30ddfccf44fb9c438799e1636089d90d`
- PROMPTS README: `028061291ae86beee95260a96cc4b3832a5ff337`
- Recon method-quality standard: `3ac4723d0728382b075002f0be9009e9a3752715`

## 4. Coverage and remaining work

This is a targeted content review, not a line-by-line audit of every file or historical branch in all repositories. Content integration is limited to the reviewed artifacts above.

Not yet performed:
- complete traversal of every directory/file and historical branch in all repositories;
- execution of external repository tests or builds;
- hardware-in-the-loop, commissioning or field trials;
- complete local source-tree inspection for ASK/ERICAOS;
- a full Smart Library/ERICA Library generation and schema reconciliation;
- verification of the currently running state of any external service.

A repository omitted from the integrated architecture is not assumed to be empty. It is either out of SEP's architecture scope or remains explicitly unassessed.

