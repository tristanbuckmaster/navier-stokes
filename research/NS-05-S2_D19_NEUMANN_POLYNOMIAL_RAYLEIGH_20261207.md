# NS-05-S2: exact polynomial Rayleigh certificate for the D19 constrained Neumann gap

**Task:** NS-05-S2 (child of NS-05)
**Base:** 360f4f1cd42dedf2db79d9d53e7be8ac4ff1d400
**Classification:** R2 exact-rational variational certificate
**Domain:** unit ball in R^3; divergence-free D19-equivariant polynomial vector fields
**Date:** 2026-12-07

## Result

Let Q=diag(1,1,-2), s=|x|^2, and q=x^T Qx. Define

```
F_0(x) = Qx,
F_n(x) = s^n Qx - (2n/(2n+3)) s^(n-1) q x,  n=1,...,4.
```

For each n, direct differentiation gives div(F_n)=0. Each field is D19-equivariant because Q commutes with the group generators and s,q are invariant scalars.

For the exact rational coefficient vector

```
a = (1, -44791159/10^8, 7754119/10^8,
     -668839/10^8, 31644/10^8),
v = sum_{n=0}^4 a_n F_n,
```

the Rayleigh quotient on the unit ball is exactly

```
integral |grad v|^2 / integral |v|^2
 = 146725476875285951048769827
   /32952245428124329089725135
 < 4452670068/10^9.
```

The pi factor cancels from numerator and denominator. This improves the earlier degree-seven trial bound and supplies an explicit exact rational upper certificate for the constrained variational infimum.

## Independent validation

`research/check_d19_neumann_polynomial_rayleigh_20261207.py` constructs all polynomial components from the definitions using only Python's standard library and `fractions.Fraction`. It:

1. checks each divergence polynomial is identically zero;
2. derives velocity and gradient Gram matrices by exact monomial integration over B_1;
3. uses the exact unit-ball moment formula for even monomials (odd moments vanish);
4. recomputes the exact quotient and checks the strict rational comparison.

Command:

```sh
python3 research/check_d19_neumann_polynomial_rayleigh_20261207.py
```

Observed output:

```
PASS: F_0,...,F_4 are exactly divergence-free
PASS: exact monomial moments reproduce the rational Gram quotient
Rayleigh = 146725476875285951048769827/32952245428124329089725135
Rayleigh < 1113167517/250000000
Scope: variational upper bound only; no DSS profile or blow-up proof.
```

## Dependencies and limitations

- The lower-bound side of the parent D19 spectral bracket depends on the separate scalar Neumann eigenvalue ordering and divergence-free defect calculation.
- This upper bound is a trial-field estimate, not an exact eigenvalue computation.
- It does not construct a nonzero DSS profile, verify the Alpöge–Buckmaster certificate, prove profile tracking or stable-manifold persistence, or establish finite-time blow-up.
- It sharpens one conditional spectral input only. The parent NS-05 nonlinear convergence and profile-existence obligations remain open.

## Evidence level

**R2:** the finite-dimensional polynomial identities, divergence constraints, moments, and Rayleigh quotient are independently reproduced with exact rational arithmetic. No interval certificate or formal Lean proof is claimed.
