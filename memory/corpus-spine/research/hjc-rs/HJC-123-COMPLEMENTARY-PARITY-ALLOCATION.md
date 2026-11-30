# HJC-123 — Complementary parity allocation

.dlw

Simulation: extended HJC122 paired.py to enumerate every parity allocation, 0<=even<=13, 0<=odd<=14. Five spans, 1050 candidates, 5250 numerical assertions passed. Minimum ranks for thresholds 50/75/90/95/99 percent: 1/4096: 16/24/29/31/32; 1/1024:15/22/28/30/32; 1/32:14/21/27/29/32; 1/8:12/19/26/28/31; 1/2:12/19/23/26/30. At span 1/2 and 90% target, allocation 5 ancestral +9 even +9 odd. Kernel exact quadratic-field evaluation; float64 eigensolvers, 1e-12 threshold and tie tolerance, no interval certification. HJC104 profile unchanged. Results SHA256 dc6d26e4ad5097c69f9258c5617bca1f36879c4ed7f6832c53b9dbb2399bace0. Next shared parity budget across scales and phase freeze. Rust and Pages not updated.
