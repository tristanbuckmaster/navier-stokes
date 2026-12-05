#!/usr/bin/env python3
"""Exact-rational algebra for the periodic-profile strain lower bound."""
from fractions import Fraction as F


def main() -> None:
    # f(r) = (nu*r + 1/4) / r^(3/4), r > 0.
    # r^(7/4) f'(r) = (nu*r)/4 - 3/16.
    # The unique stationary point is r = 3/(4*nu).
    nu = F(2, 3)
    r_star = F(3, 4) / nu
    derivative_numerator = nu * r_star / 4 - F(3, 16)
    assert derivative_numerator == 0

    # At r_star, nu*r_star + 1/4 = 1, hence
    # f(r_star) = r_star^(-3/4) = (4*nu/3)^(3/4).
    numerator = nu * r_star + F(1, 4)
    assert numerator == 1
    base = F(4, 3) * nu
    assert base == F(8, 9)

    left = r_star / 2
    right = 2 * r_star
    dleft = nu * left / 4 - F(3, 16)
    dright = nu * right / 4 - F(3, 16)
    assert dleft < 0 < dright

    print("nu =", nu)
    print("minimizer r* = 3/(4 nu) =", r_star)
    print("minimum base (4 nu / 3) =", base)
    print("PASS: exact-rational optimization of the strain lower-bound factor")


if __name__ == "__main__":
    main()
