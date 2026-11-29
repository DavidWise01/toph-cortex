# HJC-066 — Worker-start failure and shutdown conservation

ROOT0 · .dlw

Executed Python drain.py component test: 29/29 assertions, 12 grants and returns, 24 allocation transitions, zero residual slots. Eight injected RuntimeError start failures close real socketpair endpoints and return reservations. Four actual worker threads admitted, saturation refused, four drain admissions refused, existing workers joined after disconnect/data/400ms receive timeout. All logged transitions conserve capacity. Historical HJC-057 file bytes unchanged, SHA256 c8ada53319cbf3e215201e3044dc4e2f713db6814c07cada38f0024808aa447b. Component uses socketpairs, not integrated UID socket service; no actual OS thread exhaustion, signal-driven shutdown or database transaction tested. No Rust or Pages update. External custody and HJC-039 HOLD. Next integrate drain and start-failure handling into authenticated service and test SIGTERM with active clients. Report only.
