#!/usr/bin/env python3
"""Exact algebraic regression checks for the DSS r^-3 coefficient audit.

These checks validate homogeneity coefficients only; they do not solve the
Navier--Stokes profile equation or establish the assumed asymptotic expansion.
"""
from fractions import Fraction


def laplacian_radial_factor(alpha: Fraction) -> Fraction:
    return alpha * (alpha + 1)


def drift_factor(alpha: Fraction) -> Fraction:
    # 1/2 * (I + y . grad) on a homogeneous field of degree alpha.
    return (1 + alpha) / 2


def divergence_radial_factor(alpha: Fraction) -> Fraction:
    # div(r^alpha (A_r theta + A_T)) radial coefficient.
    return alpha + 2


def pressure_radial_factor(beta: Fraction) -> Fraction:
    # radial component of grad(r^beta Q): beta r^(beta-1) Q theta
    return beta


def main() -> None:
    minus_one = Fraction(-1)
    minus_two = Fraction(-2)
    minus_three = Fraction(-3)

    assert laplacian_radial_factor(minus_one) == 0
    assert drift_factor(minus_one) == 0
    assert drift_factor(minus_three) == -1

    assert divergence_radial_factor(minus_one) == 1
    assert divergence_radial_factor(minus_three) == -1

    # q = r^-2 Q: -grad q has radial coefficient +2 r^-3 Q theta.
    assert -pressure_radial_factor(minus_two) == 2

    # For alpha=-1, scalar/vector-Cartesian-component Laplacian is
    # r^-3 Delta_S A; for alpha=-3, it is r^-5(6 A + Delta_S A).
    assert minus_one * (minus_one + 1) == 0
    assert minus_three * (minus_three + 1) == 6

    print("PASS: exact r^-1/r^-3 homogeneity, pressure, drift, divergence checks")


if __name__ == "__main__":
    main()
