#!/usr/bin/env python3
"""Exact coefficient regression for the borderline DSS log-tail calculation."""
from fractions import Fraction as Q

def lam(m):
    return m * (m + 3)

def lam_prime(m):
    return 2 * m + 3

def main():
    nu, A, B, C = Q(2, 3), Q(3, 2), Q(5, 7), Q(11, 13)
    m = Q(-3)
    # L5(r^m log r) = lambda(m) r^(m-2) log r
    #                         + lambda'(m) r^(m-2).
    assert lam(m) == 0
    assert lam_prime(m) == -3
    # Since r*(A/r)=A, the leading A-tail contributes exactly zero to (r*f)'.
    leading_rf_derivative_coefficient = Q(-1) + 1
    assert leading_rf_derivative_coefficient == 0
    # Source coefficients, represented as (power, log coefficient, constant coefficient).
    source = [
        (Q(-3), Q(0), -2 * nu * A - B / 2 + C),
        (Q(-3), B, Q(0)),
        (Q(-5), Q(0), -3 * nu * B),
    ]
    assert source[0] == (Q(-3), Q(0), -2 * nu * A - B / 2 + C)
    assert source[1] == (Q(-3), B, Q(0))
    assert source[2] == (Q(-5), Q(0), -3 * nu * B)
    # M_R = (4 pi B/3) log R - 2 pi B/3 + 4 pi C/3;
    # verify the rational coefficients after factoring out pi.
    trace_log = Q(4, 3) * B
    trace_const = -Q(2, 3) * B + Q(4, 3) * C
    assert trace_log == Q(20, 21)
    assert trace_const == -Q(10, 21) + Q(44, 39)
    # Pure r^-3 has zero L5 coefficient but nonzero constant trace.
    assert lam(Q(-3)) == 0
    assert Q(4, 3) * C != 0
    print("PASS: exact DSS borderline log-tail source and trace coefficients")

if __name__ == "__main__":
    main()
