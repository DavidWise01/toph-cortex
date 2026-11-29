# HJC-107 — Asymptotic spectral shadow

.dlw

Executed tail.py with mpmath 65-digit working precision on retained HJC104/HJC106 results; both source byte sequences unchanged. Exact rational slope checks: central jump -2, positive-side jump sum 1. Integration by parts proves |T(B)-1/(pi^2 B)| <= C/B^2, C=sum_j |a_j|/x_j/pi^3 approximately 62.90882829563667. Ten dyadic bandwidths 256 through 131072 passed positivity and remainder checks. At 131072 tail 7.737252995968714e-7, retention .9998641062642638, scaled tail .10141372246876112. Leading coefficient 1/pi^2. Numerical values are not certified intervals; analytic inequality is exact. Results SHA256 2d7f302370be18db8c6213a5b0562552aa14432267e7cff4af18f03efd4b1c9a. No independent language replay, Rust execution or Pages update. Next certified bandwidth selection and phase freeze. Simulation only.
