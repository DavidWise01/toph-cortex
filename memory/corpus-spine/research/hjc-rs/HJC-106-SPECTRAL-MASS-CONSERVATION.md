# HJC-106 — Spectral mass conservation

.dlw

Executed Python mass.py against HJC104 and HJC105 retained results. Both source files unchanged. Full even-extension slope-jump total variation J=12436/275 exactly, with central jump -2. Fourier inversion sum rule integral Lhat = L(0)=W1 follows integrability from slope-jump bound and continuity. Tail <= J/(2*pi^2*B), coefficient approximately 2.2909640723202047. Integrated 13 dyadic bandwidths using scipy sine integral and float64, all monotonicity and tail-bound assertions passed. B=4096 retention .9954795823583266, tail .000025737474023213886, rigorous bound .0005593174004688. Numerical retention is not a certified interval; analytic bound conservative. Results SHA256 748dbbe9644074ade9135187bce5b1a5c65a771c5e24f9373fd8864c91406a60. No independent language replay, Rust compilation or Pages deployment. Next sharper asymptotic tail from central slope jump and oscillatory remainder. Simulation only.
