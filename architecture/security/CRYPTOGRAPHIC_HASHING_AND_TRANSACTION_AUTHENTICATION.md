# Cryptographic Hashing, Proof of Work, and Transaction Authentication

Artifact Type: SPEC
Maturity Status: DESIGN

This document establishes the conceptual model and security-review requirements for cryptographic hashes, Proof of Work (PoW), and transaction authorization. It is an architecture and testing specification, not evidence that an implementation has been audited, penetrated, or verified.

## 1. Executive distinction

Three mechanisms are related but are not interchangeable:

| Mechanism | What it provides | What it does not provide by itself |
|---|---|---|
| Cryptographic hash (e.g. SHA-256) | A deterministic, fixed-length digest of input bytes; integrity comparison when the expected digest is trusted | Identity, authorization, secrecy, or proof that a sender owns an account |
| Proof of Work | Evidence that a participant performed work satisfying a network-defined difficulty condition | Permission to spend another account's assets or forge another user's signature |
| Digital signature | Authentication of a message under a private-key/public-key scheme, subject to correct protocol verification | Confidentiality; a signature does not encrypt the transaction |

A hash is not a password, private key, or signature. Discovering or copying a public transaction hash does not grant authority to submit, alter, or approve that transaction.

## 2. Hashes: checksum, digest, and cryptographic primitive

A hash function maps arbitrary-length input bytes to a fixed-length output:

`digest = H(input)`

For SHA-256, the digest is 256 bits (32 bytes, commonly displayed as 64 hexadecimal characters). The same exact input always produces the same digest. A changed input is expected to produce a different digest.

A conventional checksum such as CRC is primarily designed to detect accidental corruption. A cryptographic hash is designed to provide stronger security properties against deliberate manipulation:

- **Preimage resistance:** given a digest, it should be computationally infeasible to find an input that produces it.
- **Second-preimage resistance:** given one input, it should be computationally infeasible to find a different input with the same digest.
- **Collision resistance:** it should be computationally infeasible to find any two distinct inputs with the same digest.

For an ideal 256-bit hash, generic preimage search is on the order of (2^{256}) work, while generic collision search is on the order of (2^{128}) work because of the birthday bound. These are security estimates, not practical search recipes. They do not imply that every application using a hash is secure: implementation errors and incorrect authorization logic can invalidate the design without breaking SHA-256.

**Important distinction:** a digest can detect that data differs from an independently trusted reference digest. If an attacker can replace both the data and the stored digest, a plain hash does not authenticate the data. Use a message authentication code (MAC), a digital signature, or an authenticated protocol where the trust model requires authenticity.

## 3. What miners actually do

In a Proof-of-Work system, miners do not recover a secret SHA value and do not search for a digest that authorizes a user transaction.

Conceptually, a miner constructs a candidate block header and varies a nonce or other permitted input:

`candidate = H(block_header || nonce)`

The candidate is accepted as Proof of Work only when its numeric hash value satisfies the network's difficulty target, often represented conceptually as:

`numeric(candidate) <= target`

The miner repeats this process with different candidate inputs. The probability of success per attempt is determined by the target. The successful result demonstrates that the required search work was performed under the current consensus rules.

PoW is a consensus/resource mechanism. It is not a transaction signature, account credential, or authorization bypass. A valid block does not make an invalid transaction valid: transaction and state-transition rules still have to be checked by the network.

## 4. How transaction integrity and authorization are related

A typical signed-transaction design has distinct stages:

1. **Construct:** define the protocol-specific transaction fields, such as network/chain identifier, sender, recipient, asset, amount, fee, nonce, validity window, and operation data.
2. **Serialize:** encode the fields according to an unambiguous, protocol-defined format.
3. **Hash (where required):** compute the protocol-defined message digest or signing preimage.
4. **Sign:** the authorized signer creates a digital signature using a private key.
5. **Verify:** the verifier checks the signature and confirms that the recovered or supplied public-key identity is authorized for the requested operation.
6. **Validate state transition:** the protocol checks nonce/replay rules, balances or UTXO ownership, contract permissions, limits, and other state-dependent conditions.
7. **Execute and record:** only a transaction that passes the complete validation path may change state.

The exact algorithms and field formats vary by protocol. Some systems use SHA-256; Ethereum-family systems commonly use Keccak-256 for several protocol hashes and ECDSA/secp256k1 signatures; other systems use different constructions. Do not assume that a displayed transaction ID is the digest that was signed.

A transaction identifier is commonly a hash-derived reference to serialized transaction data. It helps identify or index a transaction. It is not, by itself, proof that the sender authorized it.

## 5. Why knowing a hash does not let someone forge a transaction

A public digest gives no general method for deriving the original private key, producing a valid signature, or changing the signed message while preserving its authorization.

If a transaction is signed correctly, changing a bound field — for example recipient, amount, chain identifier, contract, nonce, or call data — changes the signed message and should cause signature verification to fail. The exact guarantee depends on the protocol's signing format and on whether every security-relevant field is actually included.

The security boundary is therefore not “does the submitted SHA string match?” in isolation. It is the complete chain:

`canonical message -> protocol digest -> signature verification -> signer authorization -> replay/state checks -> execution`

A system that treats a public digest as an authorization token is using the primitive incorrectly. Such a defect is an application-level authorization flaw; it is not evidence that SHA-256 has been reversed or cryptographically broken.

## 6. Hash-related design failures to review

The following are legitimate defensive review targets. Their presence must be demonstrated in the target code; none should be assumed from the use of a hash alone.

| Review area | Design question | Potential security consequence |
|---|---|---|
| Hash used as authorization | Does the application accept knowledge of a digest as proof of permission? | Broken access control / bearer-token exposure |
| Incomplete signed fields | Are recipient, amount, asset, chain, contract, nonce, and operation data all bound as required? | A signature may authorize a wider or different action than intended |
| Ambiguous serialization | Can distinct structured inputs serialize to identical bytes because boundaries or types are not encoded unambiguously? | Message-confusion or signature-domain defects |
| Missing domain separation | Is the signature bound to the intended protocol, chain, contract, and operation context? | Cross-context replay or signature reuse |
| Replay protection | Are nonces, sequence numbers, deadlines, and consumed authorizations checked atomically? | Reuse of a previously valid authorization |
| Weak or truncated digest | Is a non-cryptographic checksum or an unnecessarily short digest used for a security decision? | Increased collision or forgery risk |
| Incorrect signature verification | Is the signer identity recovered/checked correctly, including edge cases and malleability rules? | Unauthorized signer acceptance |
| Untrusted digest source | Can a party alter the payload and the reference digest together? | Integrity check without authenticity |
| Hash-construction misuse | Are keyed hashes, MACs, and plain hashes used according to their defined constructions? | Authentication or integrity failure |

A collision demonstration alone does not establish a transaction-forgery vulnerability. The review must show how the application consumes the collision and why that behavior crosses an authorization or state-integrity boundary.

## 7. Authorized penetration-test and bug-bounty methodology

Testing must remain inside the program's written scope and use local development environments, isolated forks, disposable accounts, or official testnets. Do not attempt to take funds, submit unauthorized transactions on production networks, or affect third-party users.

### 7.1 Inventory and trace

For each hash/signature call site, record:

- source function and call path;
- algorithm and digest length;
- exact input fields and serialization/encoding method;
- whether the digest is an identifier, integrity reference, commitment, signing preimage, cache key, or PoW value;
- where the digest is compared or consumed;
- which component verifies the signature and determines the authorized signer;
- nonce, replay, deadline, and chain/domain checks;
- the state transition that follows successful validation.

Follow data flow from untrusted input to the hash, then from the digest/signature result to the authorization decision and state mutation. A hash call by itself is not a finding.

### 7.2 Safe validation cases

Build tests in a local harness or testnet to establish that:

- changing each security-relevant transaction field invalidates a signature that was made for the original message;
- a signature from an unrelated test key is rejected;
- a signature for one chain, contract, or domain is not accepted in another domain where separation is required;
- a consumed nonce or authorization cannot be replayed;
- malformed, non-canonical, truncated, or ambiguous encodings are rejected;
- the verifier checks the intended signer and operation, not merely the presence of a digest;
- failed verification produces no state change.

Use property-based tests and protocol-provided reference vectors where available. Preserve the exact source revision, test command, test output, and environment in the evidence record.

### 7.3 Bug-bounty evidence standard

A report should establish, without affecting real assets:

1. the in-scope affected component and exact source location;
2. the security invariant that should hold;
3. the observed behavior in a reproducible local/testnet test;
4. the specific authorization, replay, integrity, or state-transition boundary crossed;
5. the practical impact and its preconditions;
6. a regression test showing the expected rejection after remediation.

Do not label a result “SHA cracked,” “signature forged,” or “funds at risk” unless the evidence actually proves that precise claim. Prefer the narrowest technically accurate finding title.

## 8. Engineering requirements

A transaction-authentication design should, as applicable to its protocol:

- use a reviewed cryptographic hash and signature scheme with protocol-defined parameters;
- serialize messages unambiguously and consistently;
- bind signatures to the intended protocol/domain and all security-relevant fields;
- verify the signature against the intended signer and authorization policy;
- enforce replay protection and state-dependent checks atomically;
- fail closed on malformed encodings, invalid signatures, and unknown algorithms;
- separate transaction identifiers from authorization credentials;
- log enough provenance for investigation without exposing private keys or secrets;
- maintain test vectors and negative tests for invalid signer, altered fields, wrong domain, and replay.

## 9. Maturity and non-claims

Maturity Status: DESIGN.

This document does not claim that the repository contains a blockchain implementation, a vulnerable transaction verifier, a successful SHA attack, a transaction forgery, a penetration-test result, or a bug-bounty finding. Any implementation-specific conclusion requires source inspection and reproducible evidence, classified under the repository's Evidence Model.

## 10. References

- NIST FIPS 180-4, Secure Hash Standard: https://csrc.nist.gov/pubs/fips/180-4/upd1/final
- Bitcoin Developer Guide, Block Chain: https://developer.bitcoin.org/devguide/block_chain.html
- Ethereum EIP-712, Typed structured data hashing and signing: https://eips.ethereum.org/EIPS/eip-712
