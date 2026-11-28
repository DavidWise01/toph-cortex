# HJC-050 — Durable temporal memory

ROOT0 · .dlw

Actual Node execution durable.mjs: 15 expected outcomes passed. HJC-047 manifest bytes hashed against HJC-049 pins; new ephemeral Ed25519 signer and HJC-050/v1 domain. Single-writer storage uses temp write, file fsync, rename and directory fsync; read validates signed chain. Partial and pre-rename faults preserve original; post-rename state visible on reread; duplicate, skipped and wrong-parent signed branch refused; missing/corrupt committed file fails closed. Valid old snapshot restoration permits rollback, negative control reproduced. Final version 3, envelope head 5625485979291f2a0748345a6b8945b7ed42424dc6deb9040caa2d22bd715736. Simulated interruptions not actual power loss or subprocess restart; no concurrency qualification, external custody, native Rust, physical quantum execution or Pages deployment. HJC-039 remains HOLD. Next independently anchored highwater and same-parent equivocation protocol. Report only.
