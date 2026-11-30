# HJC-126 — Common projection rank frontier

.dlw

Simulation only. Executed frontier.py extending HJC125 exact quadratic-field kernel and float64 parity eigensolvers. Six training geometries, all 210 parity budgets each, 1260 candidates across ranks 5..32. 6328 assertions passed. Best fixed worst-scale recovery ranks 5..10: .07609752,.13101490,.19283801,.23977185,.28023926,.3125. Independent scale-adaptive upper bounds: .07609752,.15555773,.21294455,.25,.28125,.3125. Ranks 10..32 numerically attain k/32; ranks 6..9 unresolved gaps, not proven unavoidable. Rank10 candidate mean-trained, 4 even and 1 odd adaptive directions plus 5 anchors. Source unchanged. Results SHA256 38d0c2ceeaedc8e3117f828a52127df9b305d8b34e426f3a8786b3d9115576c1. Finite candidate search, not exhaustive over Grassmannian; no certified intervals, Rust execution or Pages update. Next low-rank minimax optimization.
