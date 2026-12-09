# Public Portfolio Boundary

Artifact Type: POLICY

Maturity Status: DESIGN

## Purpose

This policy defines what may be represented in the public Sovereign Engineering Platform (SEP) and how public claims are qualified. SEP is an architecture, engineering-method, and evidence framework. It is not a mirror of private workspaces or a complete record of every engagement.

## Public Portfolio Layers

Keep three complementary public surfaces distinct:

1. **Professional website** — concise identity, selected capabilities, service descriptions, and contact path. It is a readable external presentation, not the technical source of truth.
2. **Sovereign Engineering Platform** — system architecture, contracts, evidence model, schemas, protocols, engineering methods, and maturity governance. It is not a deployed product or a marketing catalogue.
3. **Project repositories and case studies** — implementation details, tests, reproducible procedures, source revisions, limitations, and project-specific evidence.

A link between these surfaces expresses a relationship, not an assumption that they share a runtime, deployment, owner of state, or verification status.

## Public Surface

The public surface may contain:

- System architecture, requirements, interface contracts, schemas, engineering methods, and terminology.
- Sanitized project profiles and case studies with explicit scope and maturity.
- Links to public source repositories, pinned revisions, public tests, and workflow records.
- General engineering competencies supported by public artifacts.
- Limitations, unresolved specifications, verification gates, and explicit non-claims.

## Confidential and Private Work

Private source archives, exports, personal records, working inventories, internal manuscripts, customer material, and confidential research engagements remain outside the public portfolio.

A sanitized aggregate may describe the scale or broad domains of confidential work only when it has been explicitly reviewed for disclosure and does not permit target, program, customer, finding, or evidence identification. Aggregate records must state their snapshot date, source class (for example, internal register), and reproducibility boundary. Candidate counts must never be presented as confirmed vulnerability counts, completed tests, or report submissions.

For confidential security or investigative work, do not publish or link engagement names, targets, affected systems, vulnerability details, reproduction steps, evidence identifiers, timelines, reports, or operational methods. General competencies may be described only at the discipline level and must not enable reconstruction of a specific engagement.

A private artifact is not public evidence. Its existence, filename, repository, or internal maturity label must not be used to upgrade a public claim. A reviewed aggregate can communicate portfolio scale, but remains explicitly non-publicly reproducible and does not establish target-specific facts.

## Evidence and Maturity Rules

Every public implementation or verification claim must identify:

1. The public artifact or source repository.
2. The exact revision or release reviewed.
3. The test, workflow, measurement, or inspection record supporting the claim.
4. The boundary of what that evidence actually establishes.
5. Remaining limitations and unverified integration points.

Keep these states distinct:

- DESIGN — an architecture, model, contract, or specification exists.
- IMPLEMENTATION — inspectable code, configuration, or hardware exists.
- EXPERIMENT — a repeatable check has been executed and a result is available.
- MEASURED — a quantified result has an explicit method, conditions, units, and precision.
- VERIFIED — the relevant result has been independently reproduced or reviewed.

A successful unit-test or CI run does not establish physical accuracy, operational safety, production readiness, regulatory compliance, manufacturing readiness, or end-to-end integration unless those properties were specifically tested.

## External Public Source Repositories

A project may be maintained outside SEP and still be referenced as a public implementation example. In that case:

- Keep its code outside SEP unless a deliberate source-integration decision is made.
- Link the external repository and cite a stable commit or release.
- Record the date and exact workflow/test result inspected.
- Do not imply that the external project is a SEP subsystem runtime or that it is integrated with another project.
- Preserve separate ownership, lifecycle, and maturity boundaries.

## Publication Gate

Before adding or updating a public artifact:

- Inspect the complete content, metadata, generated output, filenames, screenshots, and links.
- Remove credentials, private paths, personal records, customer identifiers, and confidential engagement information.
- Check whether a source is actually public and whether its revision is stable.
- Review every implementation, test, measurement, certification, and deployment statement against its evidence.
- Validate internal links and Markdown structure.
- Preserve original private source artifacts; publish only a separately reviewed and sanitized derivative.

This policy does not certify a system, establish legal compliance, or authorize publication of material owned by another party.
