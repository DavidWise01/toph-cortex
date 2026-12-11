# HJC-040 — Quantum Chrome Fibonacci complement

ROOT0 .dlw

Separate exploratory mathematical branch; HJC-039 adaptive resilience remains HOLD. Fibonacci seed (1,1), map (a,b)->(b,a+b), inverse (c,d)->(d-c,c), determinant -1. Q=a^2+ab-b^2 flips sign under map. Normalize (a,b) by hypot(a,b) for amplitude representation; normalization is nonlinear, not physical unitary dynamics. Executed local Python 100 pairs, 300 assertions: exact inverse, norm within 1e-14, abs(Q)=1. Final pair F100=354224848179261915075, F101=573147844013817084101, ratio 1.618033988749895, shadow probability .723606797749979, norm 1.0000000000000002. Limiting probability phi^2/(1+phi^2). No physical quantum experiment, Rust or Pages deployment. Report only. Phase V freeze not authorized. Next unitary dilation or generation-indexed rotations with explicit information accounting.

---

## v0+1 · 2026-12-11 · gloss, appended (the sealed text above is unchanged)

"Shadow probability" above is the projection weight of the normalised pair (a, b): the squared length of its shadow on the
a-axis, a² / (a² + b²). The accepted names are projection weight or squared direction cosine. It is not a probability in the
quantum (Born-rule) sense: nothing is measured, nothing collapses, and the pair is an ordinary real vector. Its limit
(5 + √5)/10 = φ²/(1 + φ²) = 0.7236067977… is checked in Node to every printed digit.

The same pair is also a real cut-and-project shadow: walk the square lattice under a line of slope 1/φ, cast each step onto that
line, and the long and short gaps fall in ratio φ, in the Fibonacci order. That walk is written in I-13 and run in the H1.1 VM
(DavidWise01/ledger, i13/shadow.i13): at every second Fibonacci length out to 2584 steps its counts are consecutive Fibonacci
numbers, and 3/5, 0.618 and 0.62 all fail by then. Its 2D form, the Penrose pentagrid, is i13/penrose.i13 in the same repo.
