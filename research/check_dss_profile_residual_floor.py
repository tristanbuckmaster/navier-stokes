#!/usr/bin/env python3
"""Exact-rational checks for the DSS nonlinear-viscous residual floor.

The continuum estimates are proved in DSS_PROFILE_NONLINEAR_VISCOUS_RESIDUAL_FLOOR.md.
This checker verifies the algebraic constants and the finite-dimensional
skew-plus-symmetric norm decomposition only.
"""
from fractions import Fraction


def check_constants() -> None:
    # Sharp Sobolev + Betchov coefficient:
    # (2^(2/3) * 3^(-1/2) * pi^(-2/3))^(3/2) / (3*sqrt(3))
    # = 2 * 3^(-9/4) * pi^(-1).
    sobolev_power_two_exponent = Fraction(2, 3) * Fraction(3, 2)
    sobolev_power_three_exponent = -Fraction(1, 2) * Fraction(3, 2)
    sobolev_power_pi_exponent = -Fraction(2, 3) * Fraction(3, 2)
    require(sobolev_power_two_exponent == 1, "Sobolev 2-exponent")
    require(sobolev_power_three_exponent == -Fraction(3, 4),
            "Sobolev 3-exponent")
    require(sobolev_power_pi_exponent == -1, "Sobolev pi-exponent")

    # Dividing by 3*sqrt(3) changes 3^(-3/4) to 3^(-9/4).
    strain_three_exponent = -Fraction(3, 4) - Fraction(3, 2)
    require(strain_three_exponent == -Fraction(9, 4),
            "Betchov/Sobolev strain coefficient")

    # X_c = C_str^(-1) * (4 nu / 3)^(3/4)
    # has coefficient sqrt(2) * 3^(3/2) = 3*sqrt(6), and nu exponent 3/4.
    inverse_strain_two_exponent = -1
    minimum_two_exponent = Fraction(3, 2)
    inverse_strain_three_exponent = Fraction(9, 4)
    minimum_three_exponent = -Fraction(3, 4)
    require(inverse_strain_two_exponent + minimum_two_exponent
            == Fraction(1, 2), "X_c power of 2")
    require(inverse_strain_three_exponent + minimum_three_exponent
            == Fraction(3, 2), "X_c power of 3")
    xc_viscosity_exponent = Fraction(3, 4)
    xc_squared_viscosity_exponent = 2 * xc_viscosity_exponent
    require(xc_squared_viscosity_exponent == Fraction(3, 2),
            "X_c squared viscosity exponent")

    # X_c^2 = 54*pi^2*nu^(3/2); the temporal gap is c=1/4.
    xc_squared_coefficient = 54
    temporal_gap_squared = Fraction(1, 16)
    residual_floor_squared = Fraction(xc_squared_coefficient) * temporal_gap_squared
    require(residual_floor_squared == Fraction(27, 8),
            "residual floor squared coefficient")
    require(Fraction(54, 16) == Fraction(27, 8),
            "equivalent exact residual coefficient")


def check_skew_decomposition() -> None:
    # For a skew matrix K, g.Kg=0, hence |(K+cI)g|^2=|Kg|^2+c^2|g|^2.
    g = [Fraction(3), Fraction(4)]
    K = [[Fraction(0), Fraction(-1)],
         [Fraction(1), Fraction(0)]]
    c = Fraction(1, 4)
    Kg = [sum(K[i][j] * g[j] for j in range(2)) for i in range(2)]
    Ag = [Kg[i] + c * g[i] for i in range(2)]
    dot = lambda a, b: sum(a[i] * b[i] for i in range(len(a)))
    require(dot(g, Kg) == 0, "skew cross term")
    require(dot(Ag, Ag) == dot(Kg, Kg) + c * c * dot(g, g),
            "skew-plus-symmetric square identity")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def check() -> None:
    check_constants()
    check_skew_decomposition()
    print("PASS: exact-rational enstrophy/residual constants")
    print("PASS: skew-plus-symmetric temporal dilation square identity")


if __name__ == "__main__":
    check()
