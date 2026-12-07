# NS-07-S22: Theorem 1.1 tracking audit and BKM dependency reconciliation

Date: 2026-12-07
Task: NS-07-S22
Parent: NS-07-S21 / PR #1112 (merged)
Base main: fd03f0d1f1d19048015df7f9c9aa712bc2db4818
Evidence: R2 for the source-to-similarity scaling identity; paper theorem remains conditional on exact profile existence.

## 1. Finding

The Alpoge-Buckmaster manuscript already proves the same-trajectory homogeneous-H1 tracking estimate used by NS-07-S21. Theorem 1.1, equation (1.6), states for its constructed physical solution u and associated profile solution u_* that

    ||grad_x (u(t)-u_*(t))||_2 <= C (1-t)^(kappa-1/4),
    0 < kappa < 1/4.

This is stronger than the qualitative convergence assumed by NS-07-S21. It is part of the paper's profile-to-solution stability theorem, conditional on existence of the exact DSS profile. It is not an independent missing PDE estimate.

## 2. Exact similarity-variable conversion

Set tau=1-t, s=-log(tau), y=x/sqrt(tau), and write

    u(t,x)   = tau^(-1/2) U(s,y),
    u_*(t,x) = tau^(-1/2) W(s,y).

Then

    grad_x (u-u_*) = tau^(-1) grad_y (U-W),
    dx = tau^(3/2) dy.

Consequently,

    ||grad_x (u-u_*)||_(L2_x)
      = tau^(-1/4) ||grad_y (U-W)||_(L2_y).

Substitution into (1.6) gives

    ||grad_y (U-W)||_2 <= C tau^kappa = C exp(-kappa s).

For a general blow-up time T, use s=log(T/tau); the right side is C T^kappa exp(-kappa s), with T^kappa absorbed into C. The exponent is exact: the physical gradient error has scale tau^(kappa-1/4), while the profile gradient has scale tau^(-1/4), so their relative homogeneous-H1 error is O(tau^kappa).

## 3. Consequences for existing research

1. The tracking hypothesis in NS-07-S21 follows directly from Theorem 1.1 once the exact profile hypotheses are met.
2. The eventual (1-epsilon) local-curl and BKM lower bounds in NS-07-S21 therefore require no additional same-trajectory tracking theorem.
3. Theorem 1.1 also supplies the smooth finite-energy initial-data reconstruction and the physical-time blow-up conclusion, conditional on the exact profile. These are not separate unknown implications after the profile is established.
4. The quantitative constants C and kappa exist in the paper theorem. Extracting certified numerical values is still necessary only for explicit numerical thresholds, not for qualitative convergence.

## 4. Remaining proof boundary

This audit does not prove the exact profile exists. The profile-existence theorem still depends on the missing Appendix B numerical certificate and its interval verification. The public Lean development does not encode the full quantitative tracking rate and convergence statement of Theorem 1.1; the paper/Lean correspondence and a clean formal rebuild remain separate audit tasks.

Thus the principal unforced blow-up gate remains certificate-to-exact-profile existence, not the profile-to-solution tracking estimate.

## 5. Source and validation

Source: Alpoge--Buckmaster, *Finite-time blow-up for the Navier-Stokes equations*, pinned upstream revision ad53419de079eb8f95f60313473374624a348546. Paper: https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/paper/finite-time-blow-up-navier-stokes.pdf (Theorem 1.1 and equation (1.6)). Formalization status: https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/README.md; the README explicitly notes that the formalized statements omit the paper's quantitative rate/convergence conclusion.

Run:

    python3 -B research/check_ns07_s22_theorem11_tracking.py

The checker verifies only the exact scaling exponents. It does not verify the stable-manifold proof, the numerical certificate, profile existence, or the full blow-up theorem.
