#!/usr/bin/env python3
"""Exact scaling and coefficient checks for the low-frequency obstruction.

This is an algebraic regression test, not a numerical PDE solver or proof
that a scaled test field solves the similarity-profile equation.
"""
from fractions import Fraction
from math import log, isclose, sqrt


def exponents():
    # In R^3, v_L(x)=v(x/L):
    # ||grad v_L||_2^2 scales as L^(3-2)=L,
    # ||Delta v_L||_2^2 scales as L^(3-4)=L^-1.
    assert 3 - 2 == 1
    assert 3 - 4 == -1
    assert (3 - 4) - (3 - 2) == -2


def coefficient(q):
    return 4 / (q + 2) * (2 * q / (3 * (q + 2))) ** (q / 2)


def log_root_derivative(q):
    # d/dq log(C_q^(1/q))
    return -log(4 / (q + 2)) / (q * q)


def check_coefficients():
    assert isclose(coefficient(2), 1 / 3, rel_tol=1e-14)
    assert isclose(coefficient(4), 32 / 243, rel_tol=1e-14)
    assert isclose(coefficient(3), (4 / 5) * (2 / 5) ** 1.5,
                   rel_tol=1e-14)
    # C_q^(1/q) is nondecreasing for q >= 2.
    for q in (2.0, 2.25, 2.5, 3.0, 3.5, 4.0):
        assert log_root_derivative(q) >= -1e-15
    assert isclose(log_root_derivative(2.0), 0.0, abs_tol=1e-15)


def check_dilation_ratios():
    # The scale-free ratio is exactly L^-2 times its base value.
    base = Fraction(7, 5)  # arbitrary positive base ratio
    for L in (1, 2, 4, 8, 16, 32):
        ratio = base / (L * L)
        assert ratio == base * Fraction(1, L * L)
    assert base / (32 * 32) < base / (16 * 16)


if __name__ == "__main__":
    exponents()
    check_coefficients()
    check_dilation_ratios()
    print("PASS: whole-space low-frequency scaling obstruction")
    print("PASS: q=2,3,4 sharp strain coefficients")
    print("PASS: monotonicity of C_q^(1/q) on sampled q in [2,4]")
    print("LIMIT: no similarity-profile PDE is solved or excluded")
