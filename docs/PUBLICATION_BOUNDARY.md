# Public Portfolio Boundary

Artifact Type: POLICY

Maturity Status: DESIGN

## Purpose

This policy defines the boundary between the public Sovereign Engineering Platform (SEP), separately maintained public project repositories, and private engineering workspaces. SEP is an architecture, engineering-method, and evidence framework. It is not a mirror of private repositories, a complete record of every engagement, or a deployed CPS runtime.

## Public Portfolio Surfaces

Keep three complementary surfaces distinct:

1. **Professional website** presents identity, selected capabilities, services, and contact information. It is not the technical source of truth.
2. **Sovereign Engineering Platform** defines cross-project architecture, layer contracts, schemas, protocols, evidence rules, engineering methods, and maturity governance.
3. **Project repositories and case studies** contain project-specific source, implementation details, tests, reproducible procedures, limitations, and evidence.

A link between surfaces expresses a documented relationship. It does not imply shared runtime, state ownership, deployment, integration, or verification.

## Permitted Public Content

- Architecture, requirements, interface contracts, schemas, methods, and terminology.
- Sanitized project profiles and case studies with explicit scope, revision, maturity, and limitations.
- Links to public source repositories, exact commits, publicly accessible tests, and workflow records.
- Competency statements supported by public artifacts.
- Explicit non-claims, unresolved requirements, and future verification gates.
- Sanitized summaries of private work only after a separate disclosure review and where the summary cannot identify confidential targets, customers, programs, findings, or evidence. The [Web3 Security Research & Cybersecurity Portfolio](SECURITY_RESEARCH_PORTFOLIO.md) is a dated, anonymized aggregate and does not expose target-level evidence.

## Private and Confidential Content

Do not publish private source archives, working exports, personal records, internal raw inventories, credentials, operational paths, customer information, confidential engagement material, or unreviewed research notes.

A private artifact is not public evidence. Its filename, repository, internal maturity label, or existence must not raise a public confidence rating. A sanitized aggregate may describe a dated internal register only where disclosure is explicitly reviewed, source class and snapshot date are stated, and the non-reproducibility boundary is clear. Candidate counts must never be represented as confirmed vulnerabilities, completed assessments, successful exploits, or submitted reports.

For security research and investigations, do not disclose target or program identities, affected assets, finding identifiers, vulnerability mechanics, reproduction instructions, PoCs, addresses, transaction hashes, private evidence locators, chronology, reports, rewards, or remediation details without explicit authorization and publication review.

## Evidence and Maturity Rules

Every public implementation or verification claim must identify:

1. The public source artifact.
2. The exact source revision or release.
3. The test, workflow, measurement, or inspection record supporting the claim.
4. The boundary of what that evidence establishes.
5. Remaining limitations and unverified interfaces.

Keep these states distinct:

- **CONCEPT / HYPOTHESIS:** an idea or proposition, not an established design.
- **DESIGN:** a documented architecture, model, contract, or specification.
- **IMPLEMENTATION:** inspectable code, configuration, or hardware exists.
- **EXPERIMENT:** a repeatable procedure was executed and a result recorded.
- **MEASURED:** a quantified result includes method, conditions, units, and precision.
- **VERIFIED:** the relevant result was independently reproduced or reviewed.

A successful unit test or CI run does not establish physical accuracy, operational safety, production readiness, manufacturing readiness, regulatory compliance, or end-to-end integration unless those properties were specifically tested.

## External Public Source Repositories

A project may be maintained outside SEP and referenced as a public implementation example. In that case:

- Keep its code outside SEP unless a separate source-integration decision is approved.
- Link the external repository and cite a stable commit or release.
- Record the date and exact test/workflow result inspected.
- Do not imply that the external project is a SEP runtime or integrated subsystem.
- Preserve separate ownership, lifecycle, state authority, and maturity boundaries.

## Publication Gate

Before a public artifact is added or updated:

- Inspect its complete content, metadata, generated output, filenames, screenshots, and links.
- Remove credentials, private paths, personal records, customer identifiers, and confidential engagement information.
- Confirm that every registered source is public at build time.
- Review implementation, test, measurement, certification, and deployment statements against their evidence.
- Validate internal links, navigation, Markdown structure, and generated content.
- Preserve original private artifacts; publish only a separately reviewed and sanitized derivative.

This policy is an engineering publication control. It does not certify a system, establish legal compliance, or authorize publication of material owned by another party.
