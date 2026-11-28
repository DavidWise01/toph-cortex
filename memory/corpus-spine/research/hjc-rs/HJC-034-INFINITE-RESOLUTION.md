# HJC-034 — Analytical infinite-resolution limit

ROOT0 · .dlw

For HJC-033 let u=1/a,v=r/a, a=2r²+5r/2. Gap squared =4-4u-8v+4u²+4uv+4v². Thus gap=2-1/r+O(r^-2), amplitude tends to 3/4, and 720-degree infidelity =3π²/r²+O(r^-3). Local Python limit.py executed 19 radii 2^2..2^20, 48 assertions passed, including direct versus rationalized gap evaluation for nine radii. At r=1048576, N=2097153, logical addresses 9223385231000600577, loss 2.6929020211554273e-11, scaled loss 29.608770847218842, ratio to 3π² .9999985694783191. No allocation of large grids; constant-dimensional analytical model only. Convergence at fixed revolution boundaries, not uniform in angle: limiting fidelity 1-(3/4)sin²(theta). No physical scalability, native Rust or Pages qualification. Phase V 2/8. Next reciprocal coupling with energy accounting. Append only.
