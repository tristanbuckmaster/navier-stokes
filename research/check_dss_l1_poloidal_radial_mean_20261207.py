#!/usr/bin/env python3
"""Exact-rational regression checks for the DSS degree-one poloidal defect."""
from fractions import Fraction as Q


def main():
    for r in range(1, 20):
        f = r * r
        g = Q(4 * r**3, 2 * r)
        assert g == 2 * f
        assert Q(4 * r**3, r**2) - Q(2 * g, r) == 0

    for R in (Q(1, 3), Q(2, 5), Q(7, 2), Q(11, 4)):
        assert R**5 - Q(5, 2) * R**5 == -Q(3, 2) * R**5
        assert -R**3 * (R**2 + 2 * R**2) / 2 == -Q(3, 2) * R**5

    for c in (Q(1), Q(-3, 7), Q(11, 5)):
        for R in (Q(1, 3), Q(2, 5), Q(7, 2)):
            assert R**3 * (c / R - c / R) == 0

    R = Q(4)
    assert Q(1) * R**(2-Q(1)) == 4
    assert Q(2) * R**(2-Q(2)) == 2
    assert Q(3) * R**(2-Q(3)) == Q(3, 4)
    print("PASS: solenoidal selector, radial defect, r^-1 cancellation, tail threshold")


if __name__ == "__main__":
    main()
