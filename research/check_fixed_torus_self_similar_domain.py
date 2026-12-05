#!/usr/bin/env python3
"""Exact rational checks of backward similarity on a fixed physical torus."""
from fractions import Fraction as F
from math import isqrt

def sqrt_fraction(q: F) -> F:
    if q <= 0:
        raise ValueError("positive ratio required")
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    if a*a != q.numerator or b*b != q.denominator:
        raise ValueError("ratio is not a rational square")
    return F(a, b)

def main() -> None:
    L, T, nu = F(3, 2), F(5, 4), F(2, 3)
    samples = [(F(1), F(1, 4)), (F(1), F(1, 9)),
               (F(4), F(1)), (F(9, 4), F(1, 4))]
    for tau1, tau2 in samples:
        ell1_sq, ell2_sq = L*L/tau1, L*L/tau2
        lattice_ratio = sqrt_fraction(ell2_sq/ell1_sq)
        nonlinear_ratio = sqrt_fraction(tau2/tau1)
        diffusion_ratio = tau2/tau1
        assert lattice_ratio == sqrt_fraction(tau1/tau2)
        assert nonlinear_ratio == 1/lattice_ratio
        assert diffusion_ratio == nonlinear_ratio*nonlinear_ratio
        assert lattice_ratio != 1
    # Fixed-reference-torus equation coefficients:
    # alpha(tau)=sqrt(tau)/L, beta(tau)=nu*tau/L^2.
    tau1, tau2 = F(1), F(1, 4)
    alpha_ratio = sqrt_fraction(tau2/tau1)
    beta_ratio = tau2/tau1
    assert alpha_ratio == F(1, 2)
    assert beta_ratio == F(1, 4)
    assert nu > 0 and L > 0 and T > 0
    print("PASS: rescaled physical torus period is L/sqrt(tau)")
    print("PASS: fixed-reference nonlinear coefficient scales as sqrt(tau)")
    print("PASS: fixed-reference viscosity coefficient scales as tau")
    print("SCOPE: exact coordinate scaling only; no general torus blow-up exclusion")

if __name__ == "__main__":
    main()
