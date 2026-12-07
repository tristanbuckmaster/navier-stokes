# Closed-form detector radius for the (R^{-1/2}) tail remainder

**Date:** 2026-12-07 UTC  
**Parent:** `DSS_OPTIMAL_FINITE_SCALE_DETECTOR_RADIUS_20261207.md`.

For a tail exponent (eta=3/2), the full error budget is
[
E(R)=C_U R^{-1/2}+aR^{1/2}+bR^{-1/2}
=a\sqrt R+\frac{b+C_U}{\sqrt R}.
]
The unique minimizer is explicit:
[
\boxed{R_*=(b+C_U)/a,\qquad
E_*=2\sqrt{a(b+C_U)}.}
]
This is the exact three-term optimum, not the old two-term balance (b/a). It shows that for the (R^{-1/2}) candidate-tail remainder, the tail constant simply adds to the moving-tail coefficient before optimizing.

The (eta=2) case remains the positive-root cubic (a x^3-bx-2C_U=0), (R_*=x_*^2). The general (eta>1) characterization remains
[
a x_*^{2\beta-1}-b x_*^{2\beta-3}=2(\beta-1)C_U.
]

An exact-rational regression is provided in `check_dss_detector_radius_beta_3_2.py`.
