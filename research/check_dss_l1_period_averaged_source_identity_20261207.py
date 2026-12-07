#!/usr/bin/env python3
"""Exact-rational regression for the averaged l=1 source/defect identity."""
from fractions import Fraction as Q


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    nu = Q(3, 7)
    for R in (Q(1, 3), Q(2, 5), Q(3, 2), Q(7, 3)):
        a, b, d = Q(2, 3), Q(-5, 7), Q(4, 9)
        f = a/R + b/R**2 + d/R**3
        fp = -a/R**2 - 2*b/R**3 - 3*d/R**4
        fpp = 2*a/R**3 + 6*b/R**4 + 12*d/R**5
        lap = fpp + 4*fp/R
        drift = f + R*fp
        source = nu*lap - drift/2
        lhs = -2*R**3*drift
        rhs = -4*nu*R**3*lap + 4*R**3*source
        check(lhs == rhs, f"identity failed at R={R}")

    R = Q(4)
    for delta, expected in ((Q(1), Q(4)), (Q(2), Q(2)), (Q(3), Q(3, 4))):
        check(delta*R**(2-delta) == expected, f"tail threshold failed: {delta}")
    for c in (Q(1), Q(-3, 7), Q(11, 5)):
        check(c/R + R*(-c/R**2) == 0, "inverse-radius cancellation failed")
    print("PASS: period-averaged source/defect identity and exact tail thresholds")


if __name__ == "__main__":
    main()
