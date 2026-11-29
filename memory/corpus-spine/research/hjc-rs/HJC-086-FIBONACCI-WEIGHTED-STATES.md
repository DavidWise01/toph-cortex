# HJC-086 — Fibonacci-weighted temporal state space

.dlw

Executed weighted.py and replay.mjs locally: 4482 Python assertions and 2178 Node assertions, 6660 total. Read HJC085 retained 384 schedules, verified history SHA256, counted 16 terminal outcome orders (ignoring channel labels). Exact product distribution counts[s]*a^2 and counts[s]*b^2 over 384*(a^2+b^2), 128 Fibonacci generations, 32 weighted states each, exact normalization and marginals. Node independently counted schedules and generated BigInt Fibonacci pairs, reproduced every row and SHA256 98feda6302a2412b26caa87106611eaa69cd9bf444a4411cee1f1290f439228c. Source unchanged. Equal schedule weights and independent Fibonacci component are modeling choices, not measured causal coupling. Rust not in PATH; Pages unchanged. Next nonseparable coupling with preserved marginals and exact admissible bounds. Simulation only.
