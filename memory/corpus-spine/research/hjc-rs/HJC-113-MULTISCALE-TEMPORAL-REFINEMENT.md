# HJC-113 — Multiscale temporal refinement

.dlw

Executed refine.py against frozen HJC104 results SHA256 a0ebe421cb42c8327804eacf4a0ebbb28cd6cf09e5678b689d20d5d7dc119436. Exact Fraction pairs in Q(sqrt(5)). Five spans 1/4096,1/1024,1/32,1/8,1/2; subdivision counts 1,2,4,8,16. All 4805 ordered cross-scale Gram numerators reconstructed exactly by summing finest-level entries; all 125 endpoint identities passed. Negative/zero/positive totals 1858/1200/1747. Source unchanged. Results SHA256 e35182bfb16d3976f15bcc2ec5fbe81f43b68749d299c7853793916ad0caa867. Endpoint norm decimals approximate; exact comparisons performed before normalization by W1. No Rust execution or Pages deployment. Next Haar detail decomposition and cross-scale energy. Simulation only.
