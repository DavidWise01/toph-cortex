# HJC-077 — Sovereign intent identity

.dlw

Executed Python resolve.py: 29/29 assertions. Reuses HJC-075/060 historical authenticated request verification. Durable intent binds UUID, token, issuance head and verified observation digest. Three newly generated Ed25519 test recovery keys sign domain-separated ABORT certificate binding intent digest and issuance head. Six invalid certificate cases refused and unchanged; 32 concurrent resolution requests yield one RESOLVED and 31 REPLAY; old certificate cannot resolve second unique intent; second signed abort succeeds. Four SQL mutation attempts refused; issuance prefix unchanged; no commitments or telemetry added. Recovery component only, not integrated with HJC-076 commitment or socket service; keys supplied by caller, not durable trusted configuration, same process custody. No actual crash test this turn; no Rust compiler or Pages deployment. Production HOLD. Next persistent recovery authority pin and cross-database identity binding.
