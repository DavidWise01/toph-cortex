# HJC-041 — Quantum Chrome unitary shadow

ROOT0 · .dlw

Executed local Python 100 transitions, 500 assertions. For pair (a,b) and next (c,d)=(b,a+b), compute rotation angle atan2(ad-bc,ac+bd) using exact integer cross and dot. Cross=(-1)^(n-1). Real SO(2) rotation maps normalized pair to next; transpose reverses. Maximum forward and reverse errors both 2.482534153247273e-16. Final angle -1.3613872272626588e-42 radians, shadow probability .723606797749979. Tiny angles below floating-point state resolution are computed from integer ancestry, not resolved physical rotations. Generation-dependent operator, not a universal unitary Fibonacci update. HJC-039 remains HOLD. No physical experiment, Rust execution or Pages deployment. Report only. Next generation-register controlled unitary and distinguishability accounting.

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
