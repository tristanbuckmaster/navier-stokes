#!/usr/bin/env python3
"""Exact-rational checks for the direct cubic enstrophy-gradient bound."""
from fractions import Fraction as F


def main() -> None:
    c1_squared = F(32, 81)  # (4*sqrt(2)/9)^2
    separate_c1_squared = F(8, 3)  # (2*sqrt(2/3))^2
    improvement_ratio_squared = F(4, 27)
    assert c1_squared / separate_c1_squared == improvement_ratio_squared

    # Exact pointwise sharpness witness:
    # S = diag(2,-1,-1), |S|^2=6; choose |K|^2=12 and omega
    # along the first eigenvector. Then |G|^2=18, |omega|^2=24,
    # omega.S.omega=48, and the squared ratio is 32/81.
    s_norm_sq = F(6)
    k_norm_sq = F(12)
    g_norm_sq = s_norm_sq + k_norm_sq
    omega_norm_sq = 2 * k_norm_sq
    production = F(2) * omega_norm_sq
    witness_ratio_squared = production**2 / g_norm_sq**3
    assert witness_ratio_squared == c1_squared

    # The one-dimensional maximization has t*=1/3 for m=1.
    # Squaring removes the square-root coefficient, leaving exact rationals.
    t_star = F(1, 3)
    objective_squared = lambda t: F(8, 3) * t * (1 - t) ** 2
    assert objective_squared(t_star) == c1_squared
    for j in range(101):
        t = F(j, 100)
        assert objective_squared(t) <= c1_squared, t

    # C_1^2 * C_S^3 = 128/(3^(11/2) * pi^2).
    # Separate the rational and sqrt(3) factors exactly.
    assert c1_squared * F(4, 3) == F(128, 243)
    assert 243 == 3**5

    # For p=3, interpolation between L2 and L6 uses theta=1/2.
    theta = F(1, 2)
    assert theta / 2 + (1 - theta) / 6 == F(1, 3)
    assert theta * 3 == F(3, 2)
    assert (1 - theta) * 3 == F(3, 2)

    print("PASS: exact cubic pointwise coefficient and improvement ratio")
    print("PASS: rational sharpness witness and maximizer grid")
    print("PASS: Sobolev coefficient factors and L2-L6 interpolation")


if __name__ == "__main__":
    main()
