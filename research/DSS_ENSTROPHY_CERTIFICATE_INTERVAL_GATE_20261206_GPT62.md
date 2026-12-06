# Executable interval gate for the backward-DSS enstrophy identity

**Date:** 2026-12-06

This note turns the exact vorticity/enstrophy identity in
`DSS_VORTICITY_ENSTROPHY_RESIDUAL_STRAIN_BOUND_20261206_GPT62.md`
into a conservative exact-rational certificate check.

## Balance defect

For one relative-period (P), define
[
A_2=\int_0^P\!\int |\omega|^2,\quad
B_2=\int_0^P\!\int |\nabla\omega|^2,\quad
T=\int_0^P\!\int \omega^T S_W\omega,\quad
E=\int_0^P\!\int \omega\cdot\mathcal E(W).
]
The profile identity requires
[
D=\frac14 A_2+B_2-T-E=0.
]

The helper `dss_enstrophy_certificate_check.py` accepts outward-enclosing
`RationalInterval` values and computes an interval enclosure for (D)
using exact rational arithmetic.

- If (0\notin D), the supplied certified enclosures contradict the
  necessary identity.
- If (0\in D), the check is **not falsified**. This does not prove the
  identity, the profile equation, or existence of a profile; the interval
  bounds may simply be broad.

## Residual-corrected strain lower bound

For
[
A=\|\omega\|_{L^2},\quad
B=\|\nabla\omega\|_{L^2},\quad
C=\|\mathcal E(W)\|_{L^2},
]
the enstrophy identity implies
[
M=\operatorname*{ess,sup}_{s,y}\lambda_{\max}(S_W)
\ge \frac14+\frac{B^2}{A^2}-\frac{C}{A}.
]
Given nonnegative interval enclosures (A\in[A_-,A_+]),
(B\in[B_-,B_+]), (C\in[C_-,C_+]), the helper computes the
conservative rational lower bound
[
M\ge \frac14+\frac{B_-^2}{A_+^2}-\frac{C_+}{A_-},
\qquad A_->0.
]
A certified upper enclosure for (M) below this lower bound contradicts
the proposed profile/certificate data. Otherwise the condition is merely
not ruled out.

## Reproducibility

Run from the `research` directory:

```sh
python3 -B -m unittest -v test_dss_enstrophy_certificate_check
```

The tests cover exact balance, residual sign, contradiction detection,
the distinction between interval overlap and proof, nonnegative-input
requirements, and conservative strain-bound endpoint selection.

## Trust boundary

This code validates arithmetic on supplied intervals. It does not establish
that those intervals are rigorous enclosures. A future certificate adapter
must independently verify the quadrature, spatial tails, relative-period
matching, residual derivatives, and outward rounding before passing values
to this gate. No author certificate data are included here.
