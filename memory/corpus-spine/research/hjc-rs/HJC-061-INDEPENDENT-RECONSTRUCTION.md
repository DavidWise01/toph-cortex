# HJC-061 — Independent evidence reconstruction

ROOT0 · .dlw

Executed new Node.js replay.mjs against mounted HJC-057 ledger and HJC-060 public evidence. 56/56 assertions: 16 historical hashes, 16 transition rules, historical pin, issuance ancestry, three keys, exact canonical event, pinned head, reverse observation order, 18 per-root mutations (domain, challenge, count, head, issuance hash, signature). Native Node Ed25519 verifies all observations; no Python implementation imported. Reconstructed head 7aa050674e7d34c504554cec4acf0396ddac2f6bc9dafee3e0871ebeae7f2bfe. Separate implementation but shared fixtures and environment, not independent external witness. Bounded transport integration deferred to HJC-062. Rust and Pages not qualified. HJC-039 HOLD. Report only.
