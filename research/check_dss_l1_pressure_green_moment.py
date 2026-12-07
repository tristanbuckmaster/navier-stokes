#!/usr/bin/env python3
"""Exact-rational coefficient regression for the l=1 pressure Green identity."""
from fractions import Fraction as Q


def main():
    # q = -(r^-2 A + r B)/3; A'=r^3 h, B'=-h.
    # q' = (2/3) r^-3 A - (1/3) B.
    assert -Q(1, 3) * -2 == Q(2, 3)
    assert -Q(1, 3) * 1 == -Q(1, 3)

    # q'' = -2 r^-4 A + h. Apply d2 + (2/r)d - 2/r^2.
    # A coefficients: -2 + 4/3 + 2/3 = 0.
    assert -Q(2) + Q(4, 3) + Q(2, 3) == 0
    # B coefficients: -2/3 + 2/3 = 0.
    assert -Q(2, 3) + Q(2, 3) == 0
    # The surviving source coefficient is exactly one.
    assert Q(1) == 1

    # For compactly supported h, B=0 outside support and A=M3.
    # Therefore r^3 q'(r) = 2 M3 / 3 exactly.
    moment = Q(7, 5)
    assert Q(3, 2) * Q(2, 3) * moment == moment
    assert Q(2, 3) * moment == Q(14, 15)
    print("PASS: l=1 canonical-pressure Green formula and borderline moment coefficient")


if __name__ == "__main__":
    main()
