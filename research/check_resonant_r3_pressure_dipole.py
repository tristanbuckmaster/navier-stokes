#!/usr/bin/env python3
"""Exact rational regression for the Riesz-normalized pressure dipole example.

This validates the polynomial angular integral in the note. It does not
establish the far-field expansion or the Newtonian multipole theorem.
"""
from fractions import Fraction


def integrate_minus1_to1(coefficients: dict[int, Fraction]) -> Fraction:
    total = Fraction(0)
    for degree, coefficient in coefficients.items():
        if degree % 2 == 0:
            total += coefficient * Fraction(2, degree + 1)
    return total


def main() -> None:
    # For psi(mu)=mu+P_2(mu), f=9 mu^2+2 mu-3 and
    # X_z=(1+3 mu)(1-mu^2). The integrand is
    # 2 f X_z + mu*(f^2 + (1+3mu)^2*(1-mu^2)).
    integrand = {
        5: Fraction(18),
        4: Fraction(0),
        3: Fraction(26),
        2: Fraction(30),
        1: Fraction(-4),
        0: Fraction(-6),
    }
    integral = integrate_minus1_to1(integrand)
    assert integral == Fraction(8)

    # dOmega = 2*pi dmu after azimuthal integration:
    # M_z = -2*pi*integral, so M_z/(4*pi) = -integral/2.
    q1_cosine_coefficient = -integral / 2
    assert q1_cosine_coefficient == Fraction(-4)

    # Direct boundary-moment integrand, using
    # M_z = integral (mu*N_A,r - f*A_z) dOmega, reduces to
    # -180 mu^5 -75 mu^4 +110 mu^3 +24 mu^2 -10 mu +3.
    direct_moment = {
        5: Fraction(-180),
        4: Fraction(-75),
        3: Fraction(110),
        2: Fraction(24),
        1: Fraction(-10),
        0: Fraction(3),
    }
    direct_integral = integrate_minus1_to1(direct_moment)
    assert direct_integral == Fraction(-8)
    assert direct_integral == -integral

    print("PASS: exact pressure-dipole example gives M_z/(4*pi) = -4")


if __name__ == "__main__":
    main()
