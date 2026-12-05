#!/usr/bin/env python3
"""Exact exponent checks for the explicit Sobolev strain threshold.

Each monomial is represented by rational exponents of (2, 3, pi, nu).
This verifies the algebraic constant reduction exactly; it is not a PDE
solver or a numerical verification of a self-similar profile.
"""
from fractions import Fraction as F


def monomial(two=0, three=0, pi=0, nu=0):
    return tuple(F(value) for value in (two, three, pi, nu))


def multiply(left, right):
    return tuple(a + b for a, b in zip(left, right))


def power(value, exponent):
    exponent = F(exponent)
    return tuple(item * exponent for item in value)


def divide(left, right):
    return multiply(left, power(right, F(-1)))


def check_sobolev_to_gn_constant():
    # C_S = 2^(2/3) 3^(-1/2) pi^(-2/3).
    c_s = monomial(F(2, 3), F(-1, 2), F(-2, 3), 0)
    optimizer_l6 = monomial(F(-1, 3), 0, F(1, 3), 0)
    optimizer_grad_l2 = monomial(-1, F(1, 2), 1, 0)
    assert divide(optimizer_l6, optimizer_grad_l2) == c_s
    c_gn = power(c_s, F(1, 2))
    assert c_gn == monomial(F(1, 3), F(-1, 4), F(-1, 3), 0)
    assert power(c_gn, 3) == monomial(1, F(-3, 4), -1, 0)
    return c_gn


def check_nonlinear_coefficient(c_gn):
    # K = C_GN^3 / (3 sqrt(3)) = 2 / (3^(9/4) pi).
    k = divide(power(c_gn, 3), monomial(0, F(3, 2), 0, 0))
    assert k == monomial(1, F(-9, 4), -1, 0)
    return k


def check_minimizer():
    # r_* = sqrt(3/(4 nu)) = 2^(-1) 3^(1/2) nu^(-1/2).
    r_star = monomial(-1, F(1, 2), 0, F(-1, 2))
    term_one = multiply(monomial(0, 0, 0, 1), power(r_star, F(1, 2)))
    term_two = multiply(monomial(-2, 0, 0, 0), power(r_star, F(-3, 2)))

    # At the minimizer, nu*r^(1/2) = 3*(1/4)*r^(-3/2).
    assert term_one == multiply(monomial(0, 1, 0, 0), term_two)

    minimum = multiply(monomial(2, 0, 0, 0), term_two)
    expected = monomial(F(3, 2), F(-3, 4), 0, F(3, 4))
    assert minimum == expected
    return minimum


def check_final_threshold(k, minimum):
    threshold = multiply(power(k, F(-1)), minimum)
    # 3 sqrt(6) pi nu^(3/4) = 2^(1/2) 3^(3/2) pi nu^(3/4).
    expected = monomial(F(1, 2), F(3, 2), 1, F(3, 4))
    assert threshold == expected


def main():
    c_gn = check_sobolev_to_gn_constant()
    k = check_nonlinear_coefficient(c_gn)
    minimum = check_minimizer()
    check_final_threshold(k, minimum)
    print("PASS: exact Aubin-Talenti -> GN -> nonlinear coefficient -> threshold algebra")
    print("Necessary threshold: max_s ||grad W(s)||_2 >= 3*sqrt(6)*pi*nu^(3/4)")


if __name__ == "__main__":
    main()
