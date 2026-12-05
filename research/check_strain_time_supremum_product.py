#!/usr/bin/env python3
"""Exact-rational optimization for the profile time-supremum product bound."""
from fractions import Fraction as F


def f(r, nu):
    return (F(1, 4) + nu * r) ** 2 / r


def check_minimum():
    for nu in (F(1, 3), F(2, 3), F(1), F(5, 4), F(7, 3)):
        r_star = F(1, 4) / nu
        assert nu * r_star == F(1, 4)
        assert f(r_star, nu) == nu
        for factor in (F(1, 4), F(1, 2), F(3, 4), F(2), F(4), F(8)):
            assert f(r_star * factor, nu) >= nu
    return True


def check_sobolev_prefactor():
    # C_S^3 = 4/(3 sqrt(3) pi^2); the Q coefficient is C_S^3/3.
    # Its reciprocal is 9 sqrt(3) pi^2 / 4.
    # Check the rational factors exactly, leaving sqrt(3)*pi^2 symbolic.
    assert F(1, 3) * F(4, 3) == F(4, 9)
    assert F(9, 4) * F(4, 9) == 1


if __name__ == "__main__":
    check_minimum()
    check_sobolev_prefactor()
    print("PASS: exact-rational minimizer r*=1/(4 nu) and minimum nu")
    print("PASS: reciprocal Sobolev prefactor has rational factor 9/4")
    print("RESULT: sqrt(A_* B_*) >= (9 sqrt(3) pi^2 / 4) nu")
    print("SCOPE: conditional necessary profile bound; no blow-up theorem")
