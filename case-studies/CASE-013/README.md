# CASE-013: Wishtoken Off-Chain Application Bootstrap

Artifact Type: SOFTWARE APPLICATION CASE STUDY

Maturity: IMPLEMENTED — PRIVATE for the bounded off-chain API/data slice; EXPERIMENT — PRIVATE for the pinned API test/CI run. Browser E2E, production security, payments and blockchain behavior are NOT VERIFIED / NOT IMPLEMENTED.

1. **Problem:** Establish a private-by-default application flow for creating, retrieving and symbolically releasing a user-authored wish before introducing payments, wallets or blockchain state.
2. **Context:** The reviewed source baseline uses a modular monolith with same-origin browser UI, FastAPI API, SQLAlchemy persistence and a signed anonymous browser session.
3. **Requirements:** Private ownership boundary, stable Wish ID, bounded input validation, explicit Wish lifecycle, durable persistence, append-style event record, idempotent release and clear off-chain semantics.
4. **Constraints:** Anonymous session is browser-scoped; no account recovery or cross-device identity. SQLite is the local default, PostgreSQL is a compatible deployment target. No payment or blockchain integration is present.
5. **Architecture:** Browser → same-origin HTTP → FastAPI → domain validation → SQLAlchemy → SQLite/PostgreSQL. Wish and WishEvent are separate records. External payment/wallet/blockchain adapters are future work only.
6. **Design:** Wish lifecycle is `ACTIVE → RELEASED`; repeated release requests return the existing released state and do not append another release event. Wish content remains off-chain and private by default.
7. **Implementation:** The private source baseline contains session handling, owner-scoped Wish CRUD, event persistence, migration, UI shell and API models. The source does not establish a deployed service.
8. **Tests:** API tests cover health/UI shell, anonymous session, private create/list, cross-session isolation, release idempotency and blank-input rejection. CI run `49176647732` completed migration, compile and pytest successfully on revision `72088413835edc8cdb8c30a2210d45489fb3f314`. The current main SHA `45ddeea9bf3a30a3d6e2cb866f3b445cc24ed758` is newer; exact-main CI was not observed in this review.
9. **Measurements:** No performance, load, availability, user adoption, conversion, payment or economic measurements are claimed.
10. **Failures and risks:** Anonymous-session loss means no recovery/cross-device identity. Production security still requires session revocation, abuse/rate controls, CSRF/origin policy, monitoring, retention/deletion and restore validation.
11. **Recovery:** Current release action is an application state transition only. There is no on-chain transaction/reorg recovery, payment reconciliation or external side-effect outbox in the reviewed implementation.
12. **Evidence:** Source ID SRC-WT-001 at reviewed main SHA; selected source files and test suite; CI run on the pinned predecessor commit. Source register records exact file blob SHAs.
13. **Limitations:** No payment provider, signed webhook, wallet, smart contract, mint, burn, NFT, token supply, public Wish Wall, QR/NFC or production deployment is implemented.
14. **Next Iteration:** Re-run CI on exact main, verify PostgreSQL and startup, harden identity/session lifecycle, add retention/deletion policy, then design payments as a separate idempotent/reconciled subsystem.
15. **Maturity:** Bounded off-chain implementation exists privately; software test result is pinned to a predecessor commit; production and blockchain maturity remain NOT VERIFIED / NOT IMPLEMENTED.
