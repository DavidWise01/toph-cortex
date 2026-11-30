# HJC-112 — Telescoping temporal conservation

.dlw

Executed conservation.py against retained HJC104 profile, using exact Fraction pairs in Q(sqrt(5)). Five widths and seven increment counts (1,3,9,18,36,72,128), all 35 exact telescoping identities and squared norm bounds passed. Source bytes unchanged. Identity n C_h(0)+2 sum_(k=1)^(n-1)(n-k) C_h(kh)=2-2K(0,nh). For n=128 and h=1/32, normalized diagonal 223.78456127047627, positive cross terms 220.82950798987295, negative cross terms -442.61406926035033, total exactly 2. Spectral filter 4 sin²(pi f h) Lhat(f)/W1 follows analytically by Fourier translation; no numerical spectral integration this turn. Results SHA256 095d0bfb973c5aed907af2da7aaa6b2902ac72d3aaaa535f19635e8572b89d54. No Rust execution or Pages deployment. Next multiscale increment refinement and exact cross-scale Gram relations. Simulation only.
