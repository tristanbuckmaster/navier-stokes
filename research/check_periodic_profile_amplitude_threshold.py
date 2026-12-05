#!/usr/bin/env python3
"""Regression checks for the explicit peak-enstrophy profile threshold.

This checks the one-variable minimizer and the sharp Sobolev-constant
simplification. It does not certify a Navier--Stokes profile.
"""
from fractions import Fraction
from math import isclose, pi, sqrt


def sharp_sobolev_constant() -> float:
    """Sharp C_S in ||f||_6 <= C_S ||grad f||_2 on R^3."""
    return 2.0 ** (2.0 / 3.0) / (sqrt(3.0) * pi ** (2.0 / 3.0))


def threshold_from_minimizer(nu: float) -> float:
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    r = sqrt(3.0 / (4.0 * nu))
    c_s = sharp_sobolev_constant()
    return (nu * sqrt(r) + 0.25 * r ** (-1.5)) / (c_s ** 1.5)


def closed_form_threshold(nu: float) -> float:
    if nu <= 0:
        raise ValueError("viscosity must be positive")
    return sqrt(2.0) * pi * nu ** 0.75


def main() -> None:
    # The sharp Sobolev constant is attained by the Aubin--Talenti profile
    # f(x)=(1+|x|^2)^(-1/2).
    c_s = sharp_sobolev_constant()
    norm6 = (pi ** 2 / 4.0) ** (1.0 / 6.0)
    grad2 = sqrt(3.0 * pi ** 2 / 4.0)
    assert isclose(norm6 / grad2, c_s, rel_tol=1e-12, abs_tol=1e-12)
    assert isclose(c_s ** 1.5, 2.0 / (3.0 ** 0.75 * pi),
                   rel_tol=1e-12, abs_tol=1e-12)

    # Exact rational check of r_*^2 = 3/(4 nu).
    for nu in (Fraction(1, 2), Fraction(2, 3), Fraction(1), Fraction(7, 3)):
        r_star_squared = Fraction(3, 4) / nu
        assert nu * r_star_squared == Fraction(3, 4)

    for nu in (0.01, 0.1, 1.0, 2.0, 10.0, 100.0):
        r = sqrt(3.0 / (4.0 * nu))
        derivative = 0.5 * nu * r ** -0.5 - 0.375 * r ** -2.5
        assert isclose(derivative, 0.0, rel_tol=1e-12, abs_tol=1e-12)
        assert isclose(threshold_from_minimizer(nu),
                       closed_form_threshold(nu),
                       rel_tol=1e-12, abs_tol=1e-12)

    for invalid in (0.0, -1.0):
        try:
            threshold_from_minimizer(invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("nonpositive viscosity accepted")

    print("PASS: sharp-Sobolev peak-enstrophy threshold equals sqrt(2)*pi*nu^(3/4)")


if __name__ == "__main__":
    main()
