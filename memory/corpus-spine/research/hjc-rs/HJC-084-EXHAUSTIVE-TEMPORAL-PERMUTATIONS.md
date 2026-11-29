# HJC-084 — Exhaustive temporal permutations

.dlw

Executed Python permutations.py twice with identical results: 314 explicit assertions, all 24 permutations of ABANDONED, INVALID, RESOLVED, TIMEOUT. 216 observations, 96 grants and returns, zero residual occupancy, one resolution per independent history. Reuses original HJC083 Hotel class without running or modifying original source. SHA256 canonical histories: 2b90fb1f21c2f782b8442a16429cceb0851f7e83a71b57e2e3feb37fe524e96a. Scheduling fixture explicitly changes non-expiry channel deadlines to 800 virtual ms, expiry channel retains 400 ms, so all outcome orders are reachable. This is not exhaustive scheduling at a uniform 400ms deadline. No physical timing or quantum claims. Eight development bounds closed; Rust not found in PATH; Pages unchanged. Next uniform-deadline reachable-state enumeration and Fibonacci complementary shadow. Report only.
