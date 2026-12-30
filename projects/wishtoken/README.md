# Wishtoken — Off-Chain Product Application

Artifact Type: SEPARATELY SCOPED APPLICATION PROFILE

Project Status: MIXED MATURITY

Maturity Status: IMPLEMENTED — PRIVATE (bounded off-chain application slice); EXPERIMENT — PRIVATE (API test suite and CI on a pinned predecessor commit). Production, payments and blockchain integration are NOT VERIFIED / NOT IMPLEMENTED.

Source ID: SRC-WT-001

Reviewed source baseline: `45ddeea9bf3a30a3d6e2cb866f3b445cc24ed758`.

Tested source revision: `72088413835edc8cdb8c30a2210d45489fb3f314` (ancestor of reviewed main).

Observed CI: run `49176647732`, completed successfully on 2026-12-13. The workflow completed dependency installation, Alembic migration, Python compilation and pytest. The tested revision is not the exact reviewed main head; no workflow run was found for the exact main SHA during this review.

## System Role

Wishtoken is a separate consumer-facing application prototype for creating, privately keeping and symbolically releasing a user-authored wish. It is not a blockchain, wallet, token issuance engine, payment processor, SEP subsystem or CEA application.

The reviewed implementation is a modular monolith:
- same-origin HTML/CSS/vanilla JavaScript frontend;
- FastAPI application and REST endpoints;
- SQLAlchemy persistence model and Alembic migration;
- SQLite local default and PostgreSQL-compatible connection configuration;
- signed, anonymous, HttpOnly session cookie;
- owner-scoped Wish and WishEvent records.

No code from the private application is copied into SEP.

## Implemented Off-Chain Slice

The reviewed source contains:
- anonymous browser-session creation and reuse;
- UUID-based Wish identity;
- create, list and retrieve operations scoped to the current session owner;
- private-by-default Wish storage;
- event records for `wish.created` and `wish.released`;
- symbolic off-chain release that is idempotent for a repeated request;
- explicit `blockchain_status = not_connected` and `blockchain_burn = not_implemented` semantics;
- input validation for blank content and a bounded 500-character payload;
- database health endpoint and initial migration.

The API code filters every Wish read by `owner_id`. The current model also constrains visibility to private and status to active/released.

## Test Evidence and Limits

The API test source covers:
- health endpoint and product shell;
- anonymous session creation and HttpOnly cookie;
- private Wish creation and listing;
- isolation between two anonymous sessions;
- release idempotency and single event creation;
- rejection of blank text;
- rejection of a private endpoint without a session.

The CI run on tested revision `72088413835edc8cdb8c30a2210d45489fb3f314` completed all configured steps successfully: dependency install, migration, compile and pytest.

This establishes a bounded private software-test result for that revision. It does not establish:
- browser E2E behavior in target browsers;
- production deployment or runtime operation;
- security review of anonymous-session abuse, CSRF, revocation or account recovery;
- cross-device identity or recovery;
- data retention/deletion policy;
- payment settlement, refund or webhook reconciliation;
- wallet signing, minting, burning, NFT or token behavior;
- smart-contract security or on-chain state reconciliation.

The repository README retains an older “CI failure” note. The later pinned CI run is green on the stated predecessor revision; the exact current main head was not independently re-run in this source review.

## Product and Data Boundaries

- Wish text is stored off-chain and private by default.
- Anonymous session identity is browser-scoped and does not provide account recovery or cross-device identity.
- A symbolic release event is an application state change, not a financial or blockchain operation.
- Product pricing, including the discussed `$0.50` hypothesis, is not active or charged by the reviewed implementation.
- WT currency, NFT semantics, token supply, mint/burn rules, chain selection, payment provider and fee ownership remain open product decisions.
- No token value, yield, return or wish-fulfilment promise is part of the engineering scope.

## Relationship to SEP

Wishtoken is maintained as a separate application. SEP can provide reusable design references for:
- [Edge Data Fabric](../../architecture/data/EDGE_DATA_FABRIC_ARCHITECTURE.md) if future asynchronous payment/chain operations require durable outbox and reconciliation;
- [Knowledge Provenance](../../architecture/knowledge/KNOWLEDGE_PROVENANCE_ARCHITECTURE.md) for source and decision records;
- [Engineering Method and Evidence Gates](../../docs/engineering/ENGINEERING_METHOD_AND_EVIDENCE_GATES.md) for change, test and release traceability;
- [Security Research Governance](../../architecture/security/SECURITY_RESEARCH_GOVERNANCE.md) for bounded authorization and evidence discipline where applicable.

These are reusable design references, not an assertion that the app is integrated with SEP's runtime or data plane.

## Next Verification Gates

1. Re-run the exact current main revision's CI and local startup procedure.
2. Validate clean-database migration and PostgreSQL behavior.
3. Review session lifecycle, signing secret, revocation, CSRF/origin policy, abuse limits and data deletion.
4. Define persistent identity/recovery before cross-device account features.
5. Keep payment provider, signed webhooks, idempotency and reconciliation as a separate integration.
6. Finalize token/asset semantics only after product and economic decisions; do not encode open decisions as contract constants.
7. Perform a separate security review before any payment, wallet or blockchain production integration.

## Provenance

Source ID SRC-WT-001:
- reviewed main `45ddeea9bf3a30a3d6e2cb866f3b445cc24ed758`;
- tested revision `72088413835edc8cdb8c30a2210d45489fb3f314`;
- README blob `0f735b2dd15095e3cf60db580b396aab3a937e93`;
- product specification blob `cb263e01da4dfeb4bda49e7d5c63845a785af3fd`;
- technical baseline blob `cb263e01da4dfeb4bda49e7d5c63845a785af3fd` is the project baseline file; see source register for path-specific pins;
- API source blob `c223b3f940bad09d86e4d3749205ec351edca5c6`;
- Wish/WishEvent models blob `bed63ce70de42a4128c54caf30109301f23e3de4`;
- API test source blob `897ed7795df5bf04274637f8cf090b857ee22e11`;
- initial migration blob `8c3bd93e0ceeb91eb7a021be053fda4038611876`;
- CI workflow run `49176647732` on tested revision.

This profile describes a private, bounded off-chain application and its historical CI evidence. It does not establish production readiness or blockchain functionality.
