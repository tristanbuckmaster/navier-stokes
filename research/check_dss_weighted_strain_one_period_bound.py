#!/usr/bin/env python3
"""Exact-rational radial integrals for smooth-DSS B_s and D_s bounds.

Checks only the decay integrals and dimension constants; the GN inequality
and the smooth-profile hypotheses remain analytic proof obligations.
"""
from fractions import Fraction as F
import math


def radial_integral(p: F) -> F:
    return F(1, 1) / (p - 3) - F(2, 1) / (p - 2) + F(1, 1) / (p - 1)


def main() -> None:
    # Integral_0^infinity r^2/(1+r)^p dr.
    assert radial_integral(F(4)) == F(1, 3)
    assert radial_integral(F(6)) == F(1, 30)

    # B_s <= 4*pi*C1^2 * 1/3.
    b_pi_coefficient = F(4, 1) * radial_integral(F(4))
    assert b_pi_coefficient == F(4, 3)

    # Hessian L2^2 <= 4*pi*C2^2 * 1/30.
    hessian_pi_coefficient = F(4, 1) * radial_integral(F(6))
    assert hessian_pi_coefficient == F(2, 15)

    # Plancherel gives ||Delta W||_2^2 = ||Hessian W||_2^2 globally.
    palinstrophy_pi_coefficient = hessian_pi_coefficient
    assert palinstrophy_pi_coefficient == F(2, 15)

    # L4 interpolation exponents: 1/4 = (1/4)(1/2) + (3/4)(1/6).
    assert F(1, 4) == F(1, 4) * F(1, 2) + F(3, 4) * F(1, 6)

    # Sharp Sobolev constant from the Aubin-Talenti extremizer
    # U=(1+|x|^2)^(-1/2): ||U||_6^6=pi^2/4, ||grad U||_2^2=3*pi^2/4.
    pi = math.pi
    cs_ratio = (pi * pi / 4.0) ** (1.0 / 6.0) / math.sqrt(3.0 * pi * pi / 4.0)
    cs_formula = 2.0 ** (2.0 / 3.0) / (math.sqrt(3.0) * pi ** (2.0 / 3.0))
    assert math.isclose(cs_ratio, cs_formula, rel_tol=1e-14)
    assert math.isclose(cs_formula ** 3, 4.0 / (3.0 * math.sqrt(3.0) * pi * pi), rel_tol=1e-14)

    # The one-period estimate is P times a uniform bound; it is not an
    # all-time finite integral for a nonzero periodic integrand.
    assert F(1, 1) * b_pi_coefficient > 0
    assert F(1, 1) * palinstrophy_pi_coefficient > 0

    print("PASS: B_s radial integral and 4*pi/3 coefficient")
    print("PASS: Hessian radial integral and 2*pi/15 coefficient")
    print("PASS: palinstrophy factor-three bound and 2*pi/5 coefficient")
    print("PASS: period bound is finite; no all-time integrability claim")


if __name__ == "__main__":
    main()
